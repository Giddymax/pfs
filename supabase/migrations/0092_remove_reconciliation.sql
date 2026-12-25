-- Remove the retired cash reconciliation feature and its entries.
drop function if exists compute_reconciliation();
drop table if exists cash_reconciliations;
