"use client";

import { useState, type FormEvent } from "react";
import { useRouter } from "next/navigation";
import { Loader2, Plus, X } from "lucide-react";
import { toISODate, formatGHS } from "@/lib/loan";

export function RecordRepaymentForm({
  loanId,
  suggestedAmount,
  currentBalance,
  repaymentAccountNumber,
  scheduleDueDate,
  onRecorded,
}: {
  loanId: string;
  suggestedAmount: number;
  currentBalance: number;
  repaymentAccountNumber: string | null;
  scheduleDueDate: string | null;
  onRecorded?: () => void;
}) {
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const [amount, setAmount] = useState(String(suggestedAmount));
  const [paymentDate, setPaymentDate] = useState(toISODate(new Date()));
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const amountNum = Number(amount);

  function handleClose() {
    setOpen(false);
    setError(null);
  }

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    setError(null);
    if (!Number.isFinite(amountNum) || amountNum <= 0) {
      setError("Enter a repayment amount greater than zero.");
      return;
    }
    if (amountNum > currentBalance) {
      setError("The withdrawal cannot exceed the outstanding loan balance.");
      return;
    }

    setSubmitting(true);
    try {
      const res = await fetch(`/api/loans/${loanId}/repayments`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ amount: amountNum, payment_date: paymentDate }),
      });
      const json = await res.json();
      if (!res.ok) throw new Error(json.error ?? "Could not record this repayment. Try again.");

      router.refresh();
      onRecorded?.();
      handleClose();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not record this repayment. Try again.");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <>
      <button
        type="button"
        onClick={() => {
          setAmount(String(suggestedAmount));
          setPaymentDate(toISODate(new Date()));
          setOpen(true);
        }}
        className="inline-flex items-center gap-2 rounded-md bg-[#0033AA] px-4 py-2.5 text-[13px] font-semibold text-white transition-colors hover:bg-[#002884]"
      >
        <Plus size={15} />
        Record repayment
      </button>

      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-[#061B3A]/50 px-4 animate-fade-in">
          <div className="max-h-[90dvh] w-full max-w-sm overflow-y-auto rounded-xl bg-white p-6 shadow-xl">
            <div className="mb-5 flex items-start justify-between">
              <div>
                <h3 className="text-[15px] font-semibold text-[#0033AA]">Withdraw Savings repayment</h3>
                <p className="mt-0.5 text-[12.5px] text-[#0A2240]/45">The withdrawal and loan repayment are recorded together.</p>
              </div>
              <button type="button" onClick={handleClose} aria-label="Close" className="text-[#0A2240]/35 hover:text-[#0A2240]">
                <X size={18} />
              </button>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              {error && (
                <div className="rounded-md border border-[#B3432B]/25 bg-[#B3432B]/[0.06] px-3.5 py-2.5 text-[12.5px] text-[#963522]">
                  {error}
                </div>
              )}

              <div className="rounded-md border border-[#0033AA]/10 bg-[#0033AA]/[0.03] px-3.5 py-3 text-[12px] leading-relaxed text-[#0A2240]/65">
                <p>Withdrawal source: active Savings account{repaymentAccountNumber ? ` ${repaymentAccountNumber}` : " selected automatically"}.</p>
                <p className="mt-1">Schedule due {scheduleDueDate ? new Date(`${scheduleDueDate}T00:00:00`).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }) : "date assigned from the loan schedule"}. Withdrawal notes are generated automatically.</p>
              </div>

              <label className="block">
                <span className="mb-1.5 block text-[12.5px] font-medium text-[#0033AA]/75">
                  Amount (GHS) <span className="ml-1 font-normal text-[#0A2240]/40">Outstanding: {formatGHS(currentBalance)}</span>
                </span>
                <input
                  type="number"
                  min="0.01"
                  max={currentBalance}
                  step="0.01"
                  title="Repayment amount in GHS"
                  value={amount}
                  onChange={(e) => setAmount(e.target.value)}
                  className="w-full rounded-md border border-[#0033AA]/15 bg-white px-3.5 py-2.5 text-[14px] outline-none transition-colors focus:border-[#0062E1]"
                />
              </label>

              <label className="block">
                <span className="mb-1.5 block text-[12.5px] font-medium text-[#0033AA]/75">Payment date</span>
                <input
                  type="date"
                  value={paymentDate}
                  onChange={(e) => setPaymentDate(e.target.value)}
                  className="w-full rounded-md border border-[#0033AA]/15 bg-white px-3.5 py-2.5 text-[14px] outline-none transition-colors focus:border-[#0062E1]"
                />
              </label>

              <div className="flex justify-end gap-2.5 pt-1">
                <button type="button" onClick={handleClose} className="rounded-md px-4 py-2 text-[13px] font-medium text-[#0A2240]/55 hover:text-[#0A2240]">
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={submitting}
                  className="inline-flex items-center gap-2 rounded-md bg-[#0033AA] px-5 py-2 text-[13px] font-semibold text-white transition-colors hover:bg-[#002884] disabled:opacity-60"
                >
                  {submitting && <Loader2 size={14} className="animate-spin" />}
                  {submitting ? "Saving…" : "Withdraw and repay"}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </>
  );
}
