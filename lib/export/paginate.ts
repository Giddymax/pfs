// Supabase limits the number of rows returned per request. Fetch successive
// ranges until the entire result set has been collected.
export async function fetchAllPages<T>(
  fetchPage: (from: number, to: number) => PromiseLike<{
    data: T[] | null;
    error: { message: string } | null;
  }>,
  pageSize = 1000,
): Promise<{ data: T[]; error: null } | { data: null; error: { message: string } }> {
  const rows: T[] = [];
  for (let from = 0; ; ) {
    const { data, error } = await fetchPage(from, from + pageSize - 1);
    if (error) return { data: null, error };
    rows.push(...(data ?? []));
    if (!data?.length) return { data: rows, error: null };
    // A server may enforce a smaller limit than the requested page size.
    from += data.length;
  }
}
