import type { createClient } from "@/lib/supabase/server";
import { fetchAllPages } from "./paginate";

export function fetchPeriodTransactions<T>(
  supabase: Awaited<ReturnType<typeof createClient>>,
  from: string,
  to: string,
  type?: "deposit" | "withdrawal",
) {
  return fetchAllPages<T>(async (start, end) => {
    let query = supabase.rpc("list_period_transactions", { p_from: from, p_to: to })
      .is("reversed_at", null);
    if (type) query = query.eq("type", type);
    const result = await query
      .order("created_at", { ascending: false })
      .order("id", { ascending: false })
      .range(start, end);
    return { data: result.data as unknown as T[] | null, error: result.error };
  });
}
