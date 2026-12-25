-- Allow outstanding defaulted loans to receive payments and fix the
-- ambiguous client_id reference when a loan needs a Savings account fallback.
create or replace function record_loan_repayment(
  p_loan_id uuid,
  p_amount numeric,
  p_payment_date date,
  p_method text,
  p_notes text,
  p_recorded_by uuid
)
returns table (
  repayment_id uuid,
  remaining_balance numeric,
  loan_status text,
  client_id uuid,
  client_full_name text,
  client_phone text,
  overpayment_amount numeric
)
language plpgsql
security definer
set search_path = public
as $$
declare
  v_loan loans%rowtype;
  v_client clients%rowtype;
  v_repayment_id uuid;
  v_new_balance numeric(12, 2);
  v_new_status text;
begin
  if not is_staff_or_admin() then
    raise exception 'Only staff or admin can record a repayment';
  end if;
  if p_amount is null or p_amount <= 0 then
    raise exception 'Amount must be greater than zero';
  end if;

  select l.* into v_loan from loans l where l.id = p_loan_id for update;
  if not found then raise exception 'Loan not found'; end if;
  if v_loan.status not in ('active', 'defaulted') then
    raise exception 'Repayments require an active or defaulted loan (current status: %)', v_loan.status;
  end if;

  v_new_balance := greatest(0, v_loan.current_balance - p_amount);
  v_new_status := case when v_new_balance <= 0 then 'completed' else v_loan.status end;
  insert into loan_repayments (loan_id, amount, payment_date, method, notes, recorded_by)
  values (p_loan_id, p_amount, coalesce(p_payment_date, current_date), coalesce(p_method, 'cash'), p_notes, p_recorded_by)
  returning id into v_repayment_id;

  update loans l set current_balance = v_new_balance, status = v_new_status, updated_at = now()
  where l.id = p_loan_id;
  select c.* into v_client from clients c where c.id = v_loan.client_id;

  return query select v_repayment_id, v_new_balance, v_new_status,
    v_client.id, v_client.full_name, v_client.phone,
    greatest(0::numeric, p_amount - v_loan.current_balance);
end;
$$;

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
  v_payment_date date;
  v_notes text;
begin
  if not is_admin() then
    raise exception 'Only an admin can record a Savings withdrawal for a loan repayment';
  end if;
  if p_amount is null or p_amount <= 0 or p_amount <> round(p_amount, 2) then
    raise exception 'Amount must be positive and have no more than two decimal places';
  end if;
  select l.* into v_loan from loans l where l.id = p_loan_id for update;
  if not found then raise exception 'Loan not found'; end if;
  if v_loan.status not in ('active', 'defaulted') then
    raise exception 'Repayments require an active or defaulted loan (current status: %)', v_loan.status;
  end if;
  if p_amount > v_loan.current_balance then
    raise exception 'Repayment cannot exceed the outstanding balance of GHS %', v_loan.current_balance;
  end if;

  if v_loan.repayment_account_id is not null then
    select a.* into v_account from accounts a
    where a.id = v_loan.repayment_account_id and a.client_id = v_loan.client_id
      and a.product_type = 'savings' and a.status = 'active'
    for update;
  end if;
  if v_account.id is null then
    select a.* into v_account from accounts a
    where a.client_id = v_loan.client_id and a.product_type = 'savings' and a.status = 'active'
    order by (a.balance >= p_amount) desc, a.created_at, a.id
    limit 1 for update;
    if not found then
      raise exception 'Client has no active Savings account for this loan repayment';
    end if;
    update loans l set repayment_account_id = v_account.id where l.id = v_loan.id;
  end if;

  v_payment_date := coalesce(p_payment_date, current_date);
  v_notes := format('Loan repayment for schedule due %s - %s',
    to_char(coalesce(v_loan.next_due_date, v_payment_date), 'YYYY-MM-DD'), v_loan.loan_code);
  select * into v_txn from record_withdrawal(
    v_account.id, p_amount, p_recorded_by, v_notes, v_payment_date::timestamptz, 0
  );
  select * into v_payment from record_loan_repayment(
    v_loan.id, p_amount, v_payment_date, 'account_deduction', v_notes, p_recorded_by
  );
  update loan_repayments lr set source_transaction_id = v_txn.id where lr.id = v_payment.repayment_id;
  return query select v_payment.repayment_id, v_payment.remaining_balance, v_payment.loan_status,
    v_payment.client_id, v_payment.client_full_name, v_payment.client_phone, 0::numeric, v_txn.id;
end;
$$;
