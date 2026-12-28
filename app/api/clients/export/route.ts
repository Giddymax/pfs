import { NextResponse } from "next/server";
import * as XLSX from "xlsx";
import { createClient } from "@/lib/supabase/server";
import type { Client } from "@/lib/types";
import { fetchAllPages } from "@/lib/export/paginate";

const ACCOUNT_TYPE_LABEL: Record<string, string> = {
  savings: "Savings",
  susu: "Savings(Daily)",
};

export async function GET() {
  const supabase = await createClient();

  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Not authenticated" }, { status: 401 });

  const { data: clients, error } = await fetchAllPages<Client>(async (start, end) => {
    const result = await supabase.from("clients").select("*")
      .order("created_at", { ascending: true }).order("id", { ascending: true }).range(start, end);
    return { data: result.data as unknown as Client[] | null, error: result.error };
  });

  if (error) return NextResponse.json({ error: error.message }, { status: 500 });

  // Fetch related rows in pages too, so clients beyond the first database
  // response retain their account and card-fee details.
  const accountTypeByClient = new Map<string, string>();
  const dailyContributionByClient = new Map<string, number>();
  const balanceByClient = new Map<string, number>();
  const clientsWithFees = new Set<string>();
  if (clients.length > 0) {
    type AccountDetail = { client_id: string; product_type: string; daily_contribution_amount: number | null; balance: number };
    type CardFee = { client_id: string; amount: number };
    const [{ data: accounts, error: accountError }, { data: cardFeeRows, error: feeError }] = await Promise.all([
      fetchAllPages<AccountDetail>(async (start, end) => {
        const result = await supabase.from("accounts")
          .select("client_id, product_type, daily_contribution_amount, balance")
          .order("created_at", { ascending: true }).order("id", { ascending: true }).range(start, end);
        return { data: result.data as unknown as AccountDetail[] | null, error: result.error };
      }),
      fetchAllPages<CardFee>(async (start, end) => {
        const result = await supabase.from("card_fees").select("client_id, amount")
          .order("id", { ascending: true }).range(start, end);
        return { data: result.data as unknown as CardFee[] | null, error: result.error };
      }),
    ]);
    if (accountError || feeError) return NextResponse.json({ error: (accountError ?? feeError)!.message }, { status: 500 });
    for (const acc of accounts ?? []) {
      accountTypeByClient.set(acc.client_id, acc.product_type);
      balanceByClient.set(acc.client_id, acc.balance);
      if (acc.product_type === "susu" && acc.daily_contribution_amount != null) {
        dailyContributionByClient.set(acc.client_id, acc.daily_contribution_amount);
      }
    }
    for (const r of cardFeeRows ?? []) {
      if ((r.amount ?? 0) > 0) clientsWithFees.add(r.client_id);
    }
  }

  const rows = (clients ?? []).map((c) => ({
    "Client Code": c.client_code,
    "Full Name": c.full_name,
    "Phone": c.phone,
    "Alt Phone": c.alt_phone ?? "",
    "Gender": c.gender ?? "",
    "Date of Birth": c.date_of_birth ?? "",
    "Ghana Card Number": c.ghana_card_number ?? "",
    "Occupation": c.occupation ?? "",
    "Residential Address": c.residential_address ?? "",
    "Town": c.town ?? "",
    "Next of Kin Name": c.next_of_kin_name ?? "",
    "Next of Kin Phone": c.next_of_kin_phone ?? "",
    "Client Type": clientsWithFees.has(c.id) ? "New" : "Old (Migrated)",
    "Account Type": ACCOUNT_TYPE_LABEL[accountTypeByClient.get(c.id) ?? ""] ?? "",
    "Daily Contribution": dailyContributionByClient.get(c.id) ?? "",
    "Balance": balanceByClient.get(c.id) ?? "",
    "Status": c.status,
    "SMS Opt-in": c.sms_opt_in ? "Yes" : "No",
    "Registered On": new Date(c.created_at).toLocaleDateString("en-GB"),
  }));

  const wb = XLSX.utils.book_new();
  const ws = XLSX.utils.json_to_sheet(rows);

  // Column widths
  ws["!cols"] = [
    { wch: 12 }, { wch: 28 }, { wch: 16 }, { wch: 16 }, { wch: 8 },
    { wch: 14 }, { wch: 20 }, { wch: 20 }, { wch: 30 }, { wch: 18 },
    { wch: 24 }, { wch: 18 }, { wch: 16 }, { wch: 16 }, { wch: 16 }, { wch: 14 }, { wch: 12 }, { wch: 10 }, { wch: 14 },
  ];

  XLSX.utils.book_append_sheet(wb, ws, "Clients");

  const buf = XLSX.write(wb, { type: "buffer", bookType: "xlsx" });

  const date = new Date().toISOString().slice(0, 10);
  return new NextResponse(buf, {
    headers: {
      "Content-Type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
      "Content-Disposition": `attachment; filename="clients-${date}.xlsx"`,
    },
  });
}
