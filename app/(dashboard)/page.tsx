import { redirect } from "next/navigation";
import { ArrowUpFromLine, Banknote, HandCoins, Landmark, Layers, PiggyBank, Wallet } from "lucide-react";
import type { ReactNode } from "react";
import { createClient } from "@/lib/supabase/server";
import { getSettings } from "@/lib/settings/cache";
import { computeAccountSummary } from "@/lib/finance/account-summary";
import { PageHeader } from "@/components/ui";
import { formatGHS } from "@/lib/loan";
import type { Profile } from "@/lib/types";

export default async function OverviewPage() {
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) redirect("/login");

  const { data: profile } = await supabase
    .from("profiles").select("role, restricted_pages").eq("id", user.id)
    .single<Pick<Profile, "role" | "restricted_pages">>();
  if (profile?.role !== "admin" || profile.restricted_pages?.includes("overview")) redirect("/clients");

  const settings = await getSettings();
  const savedComponents = settings.overview_kpi?.total_revenue?.components;
  const revenueComponents = {
    interest: savedComponents?.interest ?? true,
    commission: savedComponents?.commission ?? true,
    susu_fees: savedComponents?.susu_fees ?? true,
    card_fees: savedComponents?.card_fees ?? true,
    sms_fees: savedComponents?.sms_fees ?? true,
    processing_fees: savedComponents?.processing_fees ?? true,
  };
  const {
    totalSavings, combinedTotal, totalWithdrawals, withdrawalPrincipal,
    revenueWithdrawals, loansDisbursed, loanPrincipalRepayments, accountBalance,
    cashAtHand, cashAtBank,
  } = await computeAccountSummary(supabase, revenueComponents);

  return (
    <div>
      <PageHeader
        eyebrow="Overview"
        title="Good to see you back"
        description="A snapshot of accounts and cash position."
      />
      <div className="mb-8 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        <SummaryCard label="Total Savings" value={totalSavings} hint="Total Savings deposits before withdrawals and deductions" color="#0D9488" icon={<PiggyBank size={17} />} />
        <SummaryCard label="Combined Account Total" value={combinedTotal} hint="Total deposits across account products" color="#EA580C" icon={<Layers size={17} />} />
        <SummaryCard label="External Withdrawals and Fees" value={totalWithdrawals} hint={`Transactional Withdrawals ${formatGHS(withdrawalPrincipal)} + Revenue Withdrawals ${formatGHS(revenueWithdrawals)}`} color="#B3432B" icon={<ArrowUpFromLine size={17} />} />
        <SummaryCard label="Transactional Withdrawals" value={withdrawalPrincipal} hint="External withdrawal principal, excluding fees and linked loan repayments" color="#C2410C" icon={<ArrowUpFromLine size={17} />} />
        <SummaryCard label="Revenue Withdrawals" value={revenueWithdrawals} hint="Commission + Susu fees + SMS fees + processing fees" color="#DB2777" icon={<HandCoins size={17} />} />
        <SummaryCard label="Account Balance" value={accountBalance} hint={`Combined Account Total ${formatGHS(combinedTotal)} − External Withdrawals and Fees ${formatGHS(totalWithdrawals)} − Loans Disbursed ${formatGHS(loansDisbursed)} + Principal Repaid ${formatGHS(loanPrincipalRepayments)}`} color="#9333EA" icon={<Wallet size={17} />} />
        <SummaryCard label="Cash at Hand" value={cashAtHand} hint="Account Balance minus Cash at Bank" color="#D97706" icon={<Banknote size={17} />} />
        <SummaryCard label="Cash at Bank" value={cashAtBank} hint="Recorded bank balance within Account Balance" color="#1D4ED8" icon={<Landmark size={17} />} />
      </div>
    </div>
  );
}

function SummaryCard({ label, value, hint, color, icon }: {
  label: string;
  value: number;
  hint: string;
  color: string;
  icon: ReactNode;
}) {
  return (
    <div className="group relative overflow-hidden rounded-2xl border border-[#0033AA]/8 bg-white p-5 shadow-[0_1px_2px_rgba(10,34,64,0.05)] transition-all duration-200 hover:-translate-y-0.5 hover:shadow-[0_10px_28px_rgba(10,34,64,0.09)]">
      <span className="absolute inset-x-0 top-0 h-[3px]" style={{ backgroundColor: color }} />
      <span className="flex h-10 w-10 items-center justify-center rounded-xl" style={{ color, backgroundColor: `${color}14` }}>{icon}</span>
      <p className="mt-4 text-[10.5px] font-semibold uppercase tracking-[0.14em] text-[#0A2240]/45">{label}</p>
      <p className="mt-1.5 break-words text-[1.65rem] font-bold tabular-nums leading-none text-[#0A2240] sm:text-[1.9rem]">{formatGHS(value)}</p>
      <p className="mt-2 text-[11.5px] leading-snug text-[#0A2240]/45">{hint}</p>
    </div>
  );
}
