import { describe, expect, it, vi } from "vitest";
import { fetchPeriodTransactions } from "../../lib/export/period-transactions";

describe("period transaction exports", () => {
  it("requests every page for the inclusive July–December period", async () => {
    const source = [
      { id: "a", created_at: "2026-06-30T23:59:59Z", type: "deposit", reversed_at: null },
      { id: "b", created_at: "2026-07-01T00:00:00Z", type: "deposit", reversed_at: null },
      { id: "c", created_at: "2026-09-12T12:00:00Z", type: "withdrawal", reversed_at: null },
      { id: "d", created_at: "2026-11-01T12:00:00Z", type: "deposit", reversed_at: "2026-11-02" },
      { id: "e", created_at: "2026-12-31T23:59:59Z", type: "deposit", reversed_at: null },
      { id: "f", created_at: "2027-01-01T00:00:00Z", type: "deposit", reversed_at: null },
    ];
    const rpc = vi.fn((_name: string, { p_from, p_to }: { p_from: string; p_to: string }) => {
      let rows = source.filter((row) => row.created_at.slice(0, 10) >= p_from && row.created_at.slice(0, 10) <= p_to);
      const query = {
        is() { rows = rows.filter((row) => !row.reversed_at); return this; },
        eq(_column: string, value: string) { rows = rows.filter((row) => row.type === value); return this; },
        order() { return this; },
        async range(start: number, end: number) {
          const sorted = [...rows].sort((a, b) => b.created_at.localeCompare(a.created_at) || b.id.localeCompare(a.id));
          return { data: sorted.slice(start, Math.min(end + 1, start + 2)), error: null };
        },
      };
      return query;
    });
    const client = { rpc } as unknown as Parameters<typeof fetchPeriodTransactions>[0];
    const result = await fetchPeriodTransactions<(typeof source)[number]>(client, "2026-07-01", "2026-12-31");
    expect(result.error).toBeNull();
    expect(result.data?.map((row) => row.id)).toEqual(["e", "c", "b"]);
    expect(rpc).toHaveBeenCalledTimes(3);
    for (const call of rpc.mock.calls) {
      expect(call).toEqual(["list_period_transactions", { p_from: "2026-07-01", p_to: "2026-12-31" }]);
    }
  });
});
