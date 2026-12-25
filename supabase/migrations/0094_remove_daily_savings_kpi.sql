-- Remove the retired Overview KPI preference from stored settings.
update settings
set value = value - 'total_susu', updated_at = now()
where key = 'overview_kpi' and jsonb_typeof(value) = 'object';
