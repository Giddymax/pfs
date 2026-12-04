-- Persist the principal/interest split for each repayment. The total payment
-- remains the withdrawal amount; components are informational allocations
-- used for reporting and must add back to that gross payment exactly.
alter table loan_repayments
  add column if not exists principal_component numeric(12, 2),
  add column if not exists interest_component numeric(12, 2);

-- Allocate flat-rate interest proportionally across cumulative repayments.
-- The final installment receives any rounding remainder, capped at the
-- contract interest, so total allocated interest never exceeds the loan's
-- stated interest and principal + interest always equals the payment.
with cumulative as (
  select
    lr.id,
    lr.loan_id,
    lr.amount,
    lr.payment_date,
    lr.created_at,
    l.total_interest,
    l.total_repayable,
    sum(lr.amount) over (
      partition by lr.loan_id
      order by lr.payment_date, lr.created_at, lr.id
      rows between unbounded preceding and current row
    ) as cumulative_paid
  from loan_repayments lr
  join loans l on l.id = lr.loan_id
), cumulative_interest as (
  select
    id,
    loan_id,
    amount,
    payment_date,
    created_at,
    least(
      total_interest,
      case when total_repayable > 0
        then round(least(cumulative_paid, total_repayable) * total_interest / total_repayable, 2)
        else 0
      end
    ) as interest_to_date
  from cumulative
), allocations as (
  select
    id,
    loan_id,
    amount,
    greatest(0, interest_to_date - coalesce(lag(interest_to_date) over (
      partition by loan_id order by payment_date, created_at, id
    ), 0)) as interest_part
  from cumulative_interest
)
update loan_repayments lr
set interest_component = a.interest_part,
    principal_component = lr.amount - a.interest_part
from allocations a
where a.id = lr.id;

alter table loan_repayments
  alter column principal_component set not null,
  alter column principal_component set default 0,
  alter column interest_component set not null,
  alter column interest_component set default 0;

alter table loan_repayments
  drop constraint if exists loan_repayments_components_match_amount;
alter table loan_repayments
  add constraint loan_repayments_components_match_amount
  check (principal_component + interest_component = amount);

comment on column loan_repayments.principal_component is
  'Principal portion of this gross repayment; principal_component + interest_component = amount.';
comment on column loan_repayments.interest_component is
  'Flat-rate interest portion of this repayment, allocated proportionally with final-payment rounding capped at contract interest.';

create or replace function recalculate_loan_repayment_components(p_loan_id uuid)
returns void
language plpgsql
security definer
set search_path = public
as $$
begin
  with cumulative as (
    select
      lr.id,
      lr.amount,
      l.total_interest,
      l.total_repayable,
      sum(lr.amount) over (
        partition by lr.loan_id
        order by lr.payment_date, lr.created_at, lr.id
        rows between unbounded preceding and current row
      ) as cumulative_paid
    from loan_repayments lr
    join loans l on l.id = lr.loan_id
    where lr.loan_id = p_loan_id
  ), cumulative_interest as (
    select
      id,
      amount,
      least(
        total_interest,
        case when total_repayable > 0
          then round(least(cumulative_paid, total_repayable) * total_interest / total_repayable, 2)
          else 0
        end
      ) as interest_to_date
    from cumulative
  ), allocations as (
    select
      id,
      amount,
      greatest(0, interest_to_date - coalesce(lag(interest_to_date) over (
        order by payment_date, created_at, id
      ), 0)) as interest_part
    from (
      select ci.*, lr.payment_date, lr.created_at
      from cumulative_interest ci
      join loan_repayments lr on lr.id = ci.id
    ) ordered
  )
  update loan_repayments lr
  set interest_component = a.interest_part,
      principal_component = lr.amount - a.interest_part
  from allocations a
  where lr.id = a.id;

  update transactions t
  set notes = format(
    '%s (GHS %s principal + GHS %s interest)',
    regexp_replace(
      coalesce(nullif(btrim(lr.notes), ''), 'Loan repayment'),
      ' \(GHS [0-9]+(\.[0-9]{2})? principal \+ GHS [0-9]+(\.[0-9]{2})? interest\)$',
      ''
    ),
    to_char(lr.principal_component, 'FM999999999990.00'),
    to_char(lr.interest_component, 'FM999999999990.00')
  )
  from loan_repayments lr
  where lr.loan_id = p_loan_id
    and lr.source_transaction_id = t.id;
end;
$$;

revoke execute on function recalculate_loan_repayment_components(uuid)
  from public, anon, authenticated;

create or replace function maintain_loan_repayment_components()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if tg_op = 'DELETE' then
    perform recalculate_loan_repayment_components(old.loan_id);
    return old;
  end if;

  if tg_op = 'UPDATE' and old.loan_id is distinct from new.loan_id then
    perform recalculate_loan_repayment_components(old.loan_id);
  end if;
  perform recalculate_loan_repayment_components(new.loan_id);
  return new;
end;
$$;

drop trigger if exists loan_repayments_maintain_components on loan_repayments;
create trigger loan_repayments_maintain_components
  after insert or delete or update of loan_id, amount, payment_date, source_transaction_id on loan_repayments
  for each row execute function maintain_loan_repayment_components();

-- Refresh generated breakdown notes for repayments created before this
-- migration; the schedule wording from loan_repayments.notes remains intact.
update loan_repayments
set source_transaction_id = source_transaction_id
where source_transaction_id is not null;
