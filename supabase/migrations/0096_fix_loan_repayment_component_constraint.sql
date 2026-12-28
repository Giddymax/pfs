-- CHECK constraints run before the existing AFTER trigger can allocate
-- principal and interest. Supply a valid provisional split for inserts and
-- amount edits. The AFTER trigger then recalculates the contractual split
-- across all repayments in payment order, as defined in 0090.
create or replace function initialize_loan_repayment_components()
returns trigger
language plpgsql
set search_path = public
as $$
begin
  new.principal_component := new.amount;
  new.interest_component := 0;
  return new;
end;
$$;

drop trigger if exists loan_repayments_initialize_components on loan_repayments;
create trigger loan_repayments_initialize_components
  before insert or update of amount, loan_id on loan_repayments
  for each row execute function initialize_loan_repayment_components();
