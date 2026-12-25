-- Retire the Telecom app while preserving transaction history under an archive name.
create or replace function cleanup_staff_ledger_before_delete()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
declare
  v_txn              record;
  v_payment          record;
  v_affected_account uuid;
  v_affected_accounts uuid[] := '{}';
begin
  -- PFS transactions (savings + susu deposits/withdrawals/fees) this staff
  -- member personally recorded.
  for v_txn in
    select id, account_id from transactions where recorded_by = old.id
  loop
    -- A susu claim's payout can point at this transaction — detach it
    -- (don't delete the claim: it's the client's record, not the staff's).
    update susu_claims set transaction_id = null where transaction_id = v_txn.id;

    -- Linked susu contribution row, if this was a susu payment.
    select id, cycle_id into v_payment from susu_payments where transaction_id = v_txn.id;
    if found then
      delete from susu_payments where id = v_payment.id;
      perform recompute_susu_cycle_internal(v_payment.cycle_id);
    end if;

    if not (v_txn.account_id = any(v_affected_accounts)) then
      v_affected_accounts := array_append(v_affected_accounts, v_txn.account_id);
    end if;

    delete from transactions where id = v_txn.id;
  end loop;

  -- Susu payments recorded by this staff with no linked transaction row
  -- (shouldn't normally happen — every contribution flow inserts both
  -- together — but handled defensively so nothing is left half-cleaned).
  for v_payment in
    select id, cycle_id, account_id from susu_payments where recorded_by = old.id
  loop
    delete from susu_payments where id = v_payment.id;
    perform recompute_susu_cycle_internal(v_payment.cycle_id);
    if not (v_payment.account_id = any(v_affected_accounts)) then
      v_affected_accounts := array_append(v_affected_accounts, v_payment.account_id);
    end if;
  end loop;

  -- Recalculate every account touched above, now that its transaction
  -- history has changed.
  foreach v_affected_account in array v_affected_accounts loop
    perform recalculate_account_internal(v_affected_account);
  end loop;

  -- Company bank ledger — self-validated by check_bank_balance_non_negative()
  -- (security definer since 0067); raises and aborts this whole deletion if
  -- removing these rows would retroactively take cash-at-bank negative.
  delete from bank_transactions where recorded_by = old.id;

  return old;
end;
$$;
alter table if exists public.telecom_transactions rename to archived_mobile_money_transactions;

update profiles set restricted_pages = array_remove(array_remove(restricted_pages, 'telecom_performance'), 'momo_performance') where restricted_pages && array['telecom_performance', 'momo_performance']::text[];
