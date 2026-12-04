-- Loan repayments now debit the client's Savings account as a normal
-- withdrawal. The loan repayment and account withdrawal are committed in
-- one database transaction and share an automatically generated schedule
-- note. Monthly scheduled deductions use the same RPC.

alter table loan_repayments
  add column if not exists source_transaction_id uuid references transactions(id) on delete set null;

create unique index if not exists loan_repayments_source_transaction_uidx
  on loan_repayments (source_transaction_id)
  where source_transaction_id is not null;

comment on column loans.repayment_account_id is
  'Active Savings account belonging to the client, used for monthly and manually recorded loan repayments.';

-- Point every active loan at a valid Savings repayment account. This also
-- repairs null, closed, and Daily Susu pointers where the client has an
-- active Savings account. If none exists, leave it unset for an admin to
-- assign before the next scheduled collection.
update loans l
set repayment_account_id = (
  select a.id
  from accounts a
  where a.client_id = l.client_id
    and a.product_type = 'savings'
    and a.status = 'active'
  order by a.created_at, a.id
  limit 1
)
where l.status = 'active'
  and not exists (
    select 1 from accounts active_savings
    where active_savings.id = l.repayment_account_id
      and active_savings.client_id = l.client_id
      and active_savings.product_type = 'savings'
      and active_savings.status = 'active'
  );

update loans
set next_due_date = (current_date + interval '1 month')::date
where status = 'active'
  and repayment_account_id is not null
  and next_due_date is null;

-- A loan can only be activated with an active Savings account selected for
-- repayments. Processing fees retain their existing rule and can still be
-- deducted from either an eligible Savings or Daily Susu account.
create or replace function activate_loan(
  p_loan_id uuid,
  p_activated_by uuid,
  p_repayment_account_id uuid
)
returns loans
language plpgsql
security definer
set search_path = public
as $$
declare
  v_loan loans%rowtype;
  v_account accounts%rowtype;
  v_repay_account accounts%rowtype;
begin
  if not is_admin() then
    raise exception 'Only an admin can activate a loan';
  end if;

  select * into v_loan from loans where id = p_loan_id for update;
  if not found then raise exception 'Loan not found'; end if;
  if v_loan.status <> 'pending' then
    raise exception 'Only a pending loan can be activated (current status: %)', v_loan.status;
  end if;
  if p_repayment_account_id is null then
    raise exception 'A Savings repayment account is required to activate a loan';
  end if;

  select * into v_repay_account from accounts where id = p_repayment_account_id;
  if not found or v_repay_account.client_id <> v_loan.client_id then
    raise exception 'Repayment account must belong to this loan''s client';
  end if;
  if v_repay_account.product_type <> 'savings' then
    raise exception 'Loan repayments must be deducted from a Savings account';
  end if;
  if v_repay_account.status <> 'active' then
    raise exception 'Repayment account must be active';
  end if;

  update loans
  set status = 'active',
      disbursement_date = current_date,
      due_date = (current_date + (tenor_months || ' months')::interval)::date,
      current_balance = total_repayable,
      repayment_account_id = p_repayment_account_id,
      next_due_date = (current_date + interval '1 month')::date,
      updated_at = now()
  where id = p_loan_id
  returning * into v_loan;

  if v_loan.processing_fee > 0 then
    select * into v_account
    from accounts
    where client_id = v_loan.client_id
      and status = 'active'
      and product_type in ('savings', 'susu')
      and balance >= v_loan.processing_fee
    order by created_at, id
    limit 1
    for update;

    if not found then
      raise exception 'Cannot deduct processing fee of GHS %.2f: client has no active Savings or Daily Susu account with sufficient balance', v_loan.processing_fee;
    end if;

    insert into transactions (account_id, client_id, type, amount, fee, bal_after, notes, recorded_by)
    values (
      v_account.id, v_loan.client_id, 'fee', v_loan.processing_fee, 0,
      v_account.balance - v_loan.processing_fee,
      'Loan processing fee - ' || v_loan.loan_code, p_activated_by
    );

    update accounts set balance = balance - v_loan.processing_fee where id = v_account.id;
  end if;

  return v_loan;
end;
$$;

create or replace function set_loan_repayment_account(
  p_loan_id uuid,
  p_account_id uuid
)
returns loans
language plpgsql
security definer
set search_path = public
as $$
declare
  v_loan loans%rowtype;
  v_account accounts%rowtype;
begin
  if not is_admin() then
    raise exception 'Only an admin can set a loan''s repayment account';
  end if;
  select * into v_loan from loans where id = p_loan_id for update;
  if not found then raise exception 'Loan not found'; end if;
  if v_loan.status <> 'active' then
    raise exception 'Only an active loan can have a repayment account set (current status: %)', v_loan.status;
  end if;

  select * into v_account from accounts where id = p_account_id;
  if not found or v_account.client_id <> v_loan.client_id then
    raise exception 'Repayment account must belong to this loan''s client';
  end if;
  if v_account.product_type <> 'savings' then
    raise exception 'Loan repayments must be deducted from a Savings account';
  end if;
  if v_account.status <> 'active' then
    raise exception 'Repayment account must be active';
  end if;

  update loans
  set repayment_account_id = p_account_id,
      next_due_date = coalesce(next_due_date, (current_date + interval '1 month')::date),
      updated_at = now()
  where id = p_loan_id
  returning * into v_loan;
  return v_loan;
end;
$$;

-- Single atomic path for a manual or scheduled repayment. The chosen amount
-- cannot exceed the amount owed. A transaction note always names the loan
-- and scheduled due date; client-entered notes/methods are not accepted.
create or replace function record_loan_repayment_from_savings(
  p_loan_id uuid,
  p_amount numeric,
  p_payment_date date,
  p_recorded_by uuid
)
returns table (
  repayment_id uuid,
  remaining_balance numeric,
  loan_status text,
  client_id uuid,
  client_full_name text,
  client_phone text,
  overpayment_amount numeric,
  withdrawal_transaction_id uuid
)
language plpgsql
security definer
set search_path = public
as $$
declare
  v_loan loans%rowtype;
  v_account accounts%rowtype;
  v_txn transactions%rowtype;
  v_payment record;
  v_schedule_date date;
  v_payment_date date;
  v_notes text;
begin
  if not is_admin() then
    raise exception 'Only an admin can record a Savings withdrawal for a loan repayment';
  end if;
  if p_amount is null or p_amount <= 0 then
    raise exception 'Amount must be greater than zero';
  end if;

  select * into v_loan from loans where id = p_loan_id for update;
  if not found then raise exception 'Loan not found'; end if;
  if v_loan.status <> 'active' then
    raise exception 'Repayments can only be recorded against an active loan (current status: %)', v_loan.status;
  end if;
  if p_amount > v_loan.current_balance then
    raise exception 'Repayment cannot exceed the outstanding balance of GHS %', v_loan.current_balance;
  end if;

  if v_loan.repayment_account_id is not null then
    select * into v_account from accounts where id = v_loan.repayment_account_id for update;
    if not found or v_account.client_id <> v_loan.client_id or v_account.product_type <> 'savings' or v_account.status <> 'active' then
      v_account := null;
    end if;
  end if;
  if v_account.id is null then
    select * into v_account
    from accounts
    where client_id = v_loan.client_id
      and product_type = 'savings'
      and status = 'active'
    order by created_at, id
    limit 1
    for update;
    if not found then
      raise exception 'Client has no active Savings account for this loan repayment';
    end if;
    update loans set repayment_account_id = v_account.id where id = v_loan.id;
  end if;

  v_payment_date := coalesce(p_payment_date, current_date);
  v_schedule_date := coalesce(v_loan.next_due_date, v_payment_date);
  v_notes := format('Loan repayment for schedule due %s - %s', to_char(v_schedule_date, 'YYYY-MM-DD'), v_loan.loan_code);

  select * into v_txn from record_withdrawal(
    v_account.id,
    p_amount,
    p_recorded_by,
    v_notes,
    v_payment_date::timestamptz,
    0
  );

  select * into v_payment from record_loan_repayment(
    v_loan.id,
    p_amount,
    v_payment_date,
    'account_deduction',
    v_notes,
    p_recorded_by
  );

  update loan_repayments
  set source_transaction_id = v_txn.id
  where id = v_payment.repayment_id;

  return query select
    v_payment.repayment_id,
    v_payment.remaining_balance,
    v_payment.loan_status,
    v_payment.client_id,
    v_payment.client_full_name,
    v_payment.client_phone,
    0::numeric,
    v_txn.id;
end;
$$;

-- The monthly batch now calls the same atomic debit-and-repay RPC. Susu
-- accounts are excluded; every scheduled withdrawal note is generated by
-- record_loan_repayment_from_savings() from that loan's next due date.
create or replace function process_due_loan_repayments(p_processed_by uuid)
returns table (
  loan_id uuid,
  loan_code text,
  client_full_name text,
  account_number text,
  due_amount numeric,
  collected numeric,
  new_arrears numeric,
  new_status text
)
language plpgsql
security definer
set search_path = public
as $$
declare
  v_loan loans%rowtype;
  v_account accounts%rowtype;
  v_client clients%rowtype;
  v_due numeric(12, 2);
  v_available numeric(12, 2);
  v_will_complete boolean;
begin
  if not is_admin() then
    raise exception 'Only an admin can process due loan repayments';
  end if;

  for v_loan in
    select * from loans
    where status = 'active'
      and repayment_account_id is not null
      and next_due_date is not null
      and next_due_date <= current_date
    order by next_due_date
    for update
  loop
    select * into v_account from accounts where id = v_loan.repayment_account_id for update;
    if not found or v_account.status <> 'active' or v_account.product_type <> 'savings' then
      continue;
    end if;

    v_due := least(v_loan.monthly_installment + v_loan.arrears, v_loan.current_balance);
    v_available := least(coalesce(v_account.balance, 0), v_due);

    if v_available > 0 then
      perform record_loan_repayment_from_savings(v_loan.id, v_available, current_date, p_processed_by);
    end if;

    v_will_complete := (v_loan.current_balance - v_available) <= 0;
    if v_will_complete then
      update loans set arrears = 0, next_due_date = null, updated_at = now() where id = v_loan.id;
    else
      update loans
      set arrears = v_due - v_available,
          next_due_date = (v_loan.next_due_date + interval '1 month')::date,
          updated_at = now()
      where id = v_loan.id;
    end if;

    select * into v_client from clients where id = v_loan.client_id;
    loan_id := v_loan.id;
    loan_code := v_loan.loan_code;
    client_full_name := v_client.full_name;
    account_number := v_account.account_number;
    due_amount := v_due;
    collected := v_available;
    new_arrears := case when v_will_complete then 0 else v_due - v_available end;
    new_status := case when v_will_complete then 'completed' else v_loan.status end;
    return next;
  end loop;
end;
$$;

-- Keep the account debit and loan balance synchronized when an admin edits
-- or deletes a repayment created by the new RPC.
create or replace function edit_loan_repayment(
  p_repayment_id uuid,
  p_amount numeric,
  p_payment_date date,
  p_method text,
  p_notes text
)
returns loan_repayments
language plpgsql
security definer
set search_path = public
as $$
declare
  v_repayment loan_repayments%rowtype;
  v_loan loans%rowtype;
  v_sum numeric(12, 2);
  v_new_balance numeric(12, 2);
  v_new_status text;
  v_txn transactions%rowtype;
begin
  if not is_admin() then raise exception 'Only an admin can edit a loan repayment'; end if;
  if p_amount is null or p_amount <= 0 then raise exception 'Amount must be greater than zero'; end if;
  select * into v_repayment from loan_repayments where id = p_repayment_id for update;
  if not found then raise exception 'Repayment not found'; end if;
  select * into v_loan from loans where id = v_repayment.loan_id for update;
  if not found then raise exception 'Loan not found'; end if;

  if v_repayment.source_transaction_id is not null then
    select coalesce(sum(amount), 0) into v_sum
    from loan_repayments where loan_id = v_loan.id and id <> v_repayment.id;
    if p_amount > greatest(0, v_loan.total_repayable - v_sum) then
      raise exception 'Edited repayment cannot exceed the remaining loan balance';
    end if;
    select * into v_txn from edit_transaction(v_repayment.source_transaction_id, p_amount, auth.uid());
    if p_payment_date is not null then
      perform edit_transaction_datetime(v_repayment.source_transaction_id, p_payment_date::timestamptz, auth.uid());
    end if;
    update loan_repayments
    set amount = p_amount,
        payment_date = coalesce(p_payment_date, payment_date),
        method = 'account_deduction',
        notes = v_txn.notes
    where id = p_repayment_id
    returning * into v_repayment;
  else
    update loan_repayments
    set amount = p_amount,
        payment_date = coalesce(p_payment_date, payment_date),
        method = coalesce(p_method, method),
        notes = p_notes
    where id = p_repayment_id
    returning * into v_repayment;
  end if;

  select coalesce(sum(amount), 0) into v_sum from loan_repayments where loan_id = v_loan.id;
  v_new_balance := greatest(0, v_loan.total_repayable - v_sum);
  v_new_status := case when v_new_balance <= 0 then 'completed' when v_loan.status = 'completed' then 'active' else v_loan.status end;
  update loans set current_balance = v_new_balance, status = v_new_status, updated_at = now() where id = v_loan.id;
  return v_repayment;
end;
$$;

create or replace function delete_loan_repayment(p_repayment_id uuid)
returns void
language plpgsql
security definer
set search_path = public
as $$
declare
  v_repayment loan_repayments%rowtype;
  v_loan loans%rowtype;
  v_sum numeric(12, 2);
  v_new_balance numeric(12, 2);
  v_new_status text;
begin
  if not is_admin() then raise exception 'Only an admin can delete a loan repayment'; end if;
  select * into v_repayment from loan_repayments where id = p_repayment_id for update;
  if not found then raise exception 'Repayment not found'; end if;
  select * into v_loan from loans where id = v_repayment.loan_id for update;
  if not found then raise exception 'Loan not found'; end if;

  if v_repayment.source_transaction_id is not null then
    perform delete_transaction(v_repayment.source_transaction_id, auth.uid());
  end if;
  delete from loan_repayments where id = p_repayment_id;

  select coalesce(sum(amount), 0) into v_sum from loan_repayments where loan_id = v_loan.id;
  v_new_balance := greatest(0, v_loan.total_repayable - v_sum);
  v_new_status := case when v_new_balance <= 0 then 'completed' when v_loan.status = 'completed' then 'active' else v_loan.status end;
  update loans set current_balance = v_new_balance, status = v_new_status, updated_at = now() where id = v_loan.id;
end;
$$;

-- Deleting a loan from the admin screen also reverses every linked Savings
-- withdrawal before loan_repayments cascade away. This keeps account and loan
-- ledgers aligned for the existing direct loan-delete flow.
create or replace function reverse_loan_repayment_withdrawals_before_delete()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
declare
  v_source_transaction_id uuid;
  v_reversed_at timestamptz;
begin
  if not is_admin() then
    raise exception 'Only an admin can delete a loan with repayments';
  end if;

  for v_source_transaction_id, v_reversed_at in
    select lr.source_transaction_id, t.reversed_at
    from loan_repayments lr
    join transactions t on t.id = lr.source_transaction_id
    where lr.loan_id = old.id
  loop
    if v_reversed_at is null then
      perform delete_transaction(v_source_transaction_id, auth.uid());
    end if;
  end loop;
  return old;
end;
$$;

drop trigger if exists loans_reverse_repayment_withdrawals_before_delete on loans;
create trigger loans_reverse_repayment_withdrawals_before_delete
  before delete on loans
  for each row execute function reverse_loan_repayment_withdrawals_before_delete();

-- All app repayment entry points now use the atomic Savings-debit RPC.
-- Prevent direct client calls from inserting a repayment without its matching
-- account withdrawal. SECURITY DEFINER functions above can still call this
-- function as its owner.
revoke execute on function record_loan_repayment(uuid, numeric, date, text, text, uuid)
  from public, anon, authenticated;
