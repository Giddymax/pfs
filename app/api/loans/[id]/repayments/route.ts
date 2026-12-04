import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";
import { getSettings } from "@/lib/settings/cache";
import { shouldSendAdminSms, shouldSendClientSms } from "@/lib/sms/gating";
import { sendSms } from "@/lib/sms/arkesel";
import { smsTemplates } from "@/lib/sms/templates";

interface RepaymentResult {
  repayment_id: string;
  remaining_balance: number;
  loan_status: string;
  client_id: string;
  client_full_name: string;
  client_phone: string;
  overpayment_amount: number;
  withdrawal_transaction_id: string;
}

export async function POST(request: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const supabase = await createClient();

  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Not authenticated" }, { status: 401 });

  const body = await request.json().catch(() => null);
  const amount = Number(body?.amount);
  const paymentDate = typeof body?.payment_date === "string" ? body.payment_date : null;

  if (!Number.isFinite(amount) || amount <= 0) {
    return NextResponse.json({ error: "Amount must be greater than zero" }, { status: 400 });
  }

  const { data, error } = await supabase
    .rpc("record_loan_repayment_from_savings", {
      p_loan_id: id,
      p_amount: amount,
      p_payment_date: paymentDate,
      p_recorded_by: user.id,
    })
    .single<RepaymentResult>();

  if (error) return NextResponse.json({ error: error.message }, { status: 400 });

  await notifyRepayment(supabase, data, amount);
  return NextResponse.json({
    repayment: data,
    withdrawal_transaction_id: data.withdrawal_transaction_id,
  });
}

async function notifyRepayment(supabase: Awaited<ReturnType<typeof createClient>>, repayment: RepaymentResult, amount: number) {
  const { data: client } = await supabase
    .from("clients")
    .select("sms_opt_in")
    .eq("id", repayment.client_id)
    .maybeSingle<{ sms_opt_in: boolean }>();

  const settings = await getSettings();

  if (client && shouldSendClientSms("payment", client, settings)) {
    await sendSms({
      to: repayment.client_phone,
      message: smsTemplates.loanRepaymentReceivedClient(repayment.client_full_name, amount, repayment.remaining_balance),
      event: "loan_repayment_received_client",
      recipientType: "client",
      relatedClientId: repayment.client_id,
    });
  }

  if (shouldSendAdminSms(settings)) {
    await sendSms({
      to: settings.sms.company_tel!,
      message: smsTemplates.loanRepaymentReceivedAdmin(repayment.client_full_name, amount, repayment.remaining_balance),
      event: "loan_repayment_received_admin",
      recipientType: "admin",
      relatedClientId: repayment.client_id,
    });
  }
}
