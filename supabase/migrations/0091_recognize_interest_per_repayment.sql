-- Recognize loan interest as it is collected with each repayment rather than
-- waiting for the loan's final installment. Interest components are
-- allocated and stored by 0090_loan_repayment_principal_interest.sql.
create or replace function compute_collected_loan_interest()
returns numeric
language sql
stable
security definer
set search_path = public
as $$
  select coalesce(sum(interest_component), 0)
  from loan_repayments;
$$;
