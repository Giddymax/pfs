import { describe, expect, it } from "vitest";
import { fetchAllPages } from "../../lib/export/paginate";

describe("fetchAllPages", () => {
  it("collects every row even when the server caps pages below the requested size", async () => {
    const source = [1, 2, 3, 4, 5];
    const offsets: number[] = [];
    const result = await fetchAllPages<number>(async (from) => {
      offsets.push(from);
      return { data: source.slice(from, from + 2), error: null };
    }, 3);
    expect(result).toEqual({ data: source, error: null });
    expect(offsets).toEqual([0, 2, 4, 5]);
  });

  it("returns an error instead of exporting a partial result", async () => {
    const result = await fetchAllPages<number>(async (from) =>
      from === 0 ? { data: [1], error: null } : { data: null, error: { message: "Query failed" } },
    );
    expect(result).toEqual({ data: null, error: { message: "Query failed" } });
  });
});
