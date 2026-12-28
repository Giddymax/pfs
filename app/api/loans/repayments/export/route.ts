import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";
import { xlsxResponse } from "@/lib/export/xlsx";
import { fetchAllPages } from "@/lib/export/paginate";

interface RepaymentExportRow {
  id: string;
  amount: number;
  payment_date: string;
  created_at: string;
  principal_component: number;
  interest_component: number;
  method: string;
  notes: string | null;
  loan: {
    loan_code: string;
    client: { full_name: string; client_code: string } | null;
  } | null;
}

export async function GET() {
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Not authenticated" }, { status: 401 });

  const { data: repayments, error } = await fetchAllPages<RepaymentExportRow>(async (start, end) => {
    const result = await supabase
      .from("loan_repayments")
      .select("id, amount, payment_date, created_at, principal_component, interest_component, method, notes, loan:loans!inner(loan_code, client:clients(full_name, client_code))")
      .order("created_at", { ascending: false })
      .order("id", { ascending: false })
      .range(start, end);
    return { data: result.data as unknown as RepaymentExportRow[] | null, error: result.error };
  });
  if (error) return NextResponse.json({ error: error.message }, { status: 400 });

  const rows = repayments.map((repayment) => {
    const timestamp = new Date(repayment.created_at);
    return {
      "Timestamp": timestamp.toLocaleString("en-GB"),
      "Payment Date": repayment.payment_date,
      "Loan Code": repayment.loan?.loan_code ?? "",
      "Client Name": repayment.loan?.client?.full_name ?? "",
      "Client Code": repayment.loan?.client?.client_code ?? "",
      "Repayment Amount (GHS)": Number(repayment.amount),
      "Principal Paid (GHS)": Number(repayment.principal_component),
      "Interest Accrued (GHS)": Number(repayment.interest_component),
      "Method": repayment.method,
      "Notes": repayment.notes ?? "",
    };
  });

  return xlsxResponse(rows, {
    sheetName: "Loan Repayments",
    filename: `loan-repayments-${new Date().toISOString().slice(0, 10)}.xlsx`,
    colWidths: [22, 14, 16, 26, 14, 22, 20, 22, 18, 42],
  });
}
