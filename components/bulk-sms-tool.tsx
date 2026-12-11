"use client";

import { useEffect, useState } from "react";
import { AlertTriangle, Loader2, MessageSquareText, Send, Users, X } from "lucide-react";
import { Card } from "@/components/ui";

type Audience = "opted_in" | "all";
type Counts = { optedIn: number; all: number; missingPhone: number };
type SendResult = { total: number; sent: number; failed: number };

export function BulkSmsTool({ smsEnabled }: { smsEnabled: boolean }) {
  const [open, setOpen] = useState(false);
  const [audience, setAudience] = useState<Audience>("opted_in");
  const [message, setMessage] = useState("");
  const [counts, setCounts] = useState<Counts | null>(null);
  const [loadingCounts, setLoadingCounts] = useState(false);
  const [sending, setSending] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<SendResult | null>(null);

  useEffect(() => {
    if (!open || counts) return;
    let cancelled = false;
    setLoadingCounts(true);
    fetch("/api/sms/bulk")
      .then(async (res) => {
        const json = await res.json().catch(() => ({}));
        if (!res.ok) throw new Error(json.error ?? "Could not load client counts");
        if (!cancelled) setCounts(json as Counts);
      })
      .catch((err: unknown) => {
        if (!cancelled) setError(err instanceof Error ? err.message : "Could not load client counts");
      })
      .finally(() => {
        if (!cancelled) setLoadingCounts(false);
      });
    return () => { cancelled = true; };
  }, [open, counts]);

  async function sendBulkMessage() {
    setSending(true);
    setError(null);
    setResult(null);
    try {
      const res = await fetch("/api/sms/bulk", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ audience, message }),
      });
      const json = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(json.error ?? "Could not send the bulk message");
      setResult(json as SendResult);
      setMessage("");
      setCounts(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not send the bulk message");
    } finally {
      setSending(false);
    }
  }

  const recipientCount = counts ? (audience === "all" ? counts.all : counts.optedIn) : 0;

  return (
    <>
      <Card>
        <div className="flex flex-col gap-4 px-5 py-5 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="flex items-center gap-2 text-[15px] font-semibold text-[#0033AA]">
              <MessageSquareText size={17} /> Bulk client message
            </h2>
            <p className="mt-1 text-[12.5px] text-[#0A2240]/55">
              Write a custom SMS and choose whether it goes to opted-in clients or every client with a phone number.
            </p>
          </div>
          <button
            type="button"
            onClick={() => { setError(null); setResult(null); setOpen(true); }}
            className="inline-flex shrink-0 items-center justify-center gap-2 rounded-md bg-[#0033AA] px-4 py-2.5 text-[13px] font-semibold text-white hover:bg-[#002884]"
          >
            <Users size={15} /> Compose message
          </button>
        </div>
      </Card>

      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center overflow-y-auto bg-[#061B3A]/55 px-4 py-6">
          <div role="dialog" aria-modal="true" aria-labelledby="bulk-sms-title" className="my-auto w-full max-w-xl rounded-xl bg-white shadow-2xl">
            <div className="flex items-start justify-between border-b border-[#0033AA]/10 px-5 py-4">
              <div>
                <h3 id="bulk-sms-title" className="text-[17px] font-semibold text-[#0A2240]">Compose bulk SMS</h3>
                <p className="mt-1 text-[12px] text-[#0A2240]/55">Messages are sent individually and recorded in SMS history.</p>
              </div>
              <button type="button" onClick={() => setOpen(false)} aria-label="Close" className="rounded p-1 text-[#0A2240]/50 hover:bg-[#0A2240]/5">
                <X size={19} />
              </button>
            </div>

            <div className="space-y-5 px-5 py-5">
              {!smsEnabled && (
                <div className="rounded-md border border-amber-300 bg-amber-50 px-3.5 py-3 text-[12.5px] text-amber-900">
                  Turn on the global SMS switch in Settings before sending messages.
                </div>
              )}

              <fieldset>
                <legend className="mb-2 text-[13px] font-semibold text-[#0A2240]">Choose recipients</legend>
                <div className="grid gap-2 sm:grid-cols-2">
                  <AudienceOption
                    checked={audience === "opted_in"}
                    onSelect={() => { setAudience("opted_in"); setResult(null); }}
                    title="SMS opted in"
                    description={loadingCounts ? "Loading count…" : `${counts?.optedIn ?? "—"} clients with phone numbers`}
                  />
                  <AudienceOption
                    checked={audience === "all"}
                    onSelect={() => { setAudience("all"); setResult(null); }}
                    title="All clients"
                    description={loadingCounts ? "Loading count…" : `${counts?.all ?? "—"} clients with phone numbers`}
                  />
                </div>
              </fieldset>

              {audience === "all" && (
                <div className="flex gap-2 rounded-md border border-amber-300 bg-amber-50 px-3.5 py-3 text-[12px] leading-5 text-amber-900">
                  <AlertTriangle size={16} className="mt-0.5 shrink-0" />
                  <p>This includes clients who opted out of SMS. Use this audience only when you are authorized to contact them.</p>
                </div>
              )}

              <label className="block">
                <span className="mb-1.5 block text-[13px] font-semibold text-[#0A2240]">Your message</span>
                <textarea
                  value={message}
                  onChange={(event) => setMessage(event.target.value)}
                  maxLength={1000}
                  rows={5}
                  placeholder="Write the message you want clients to receive…"
                  className="w-full resize-y rounded-md border border-[#0033AA]/20 px-3.5 py-3 text-[13.5px] text-[#0A2240] outline-none focus:border-[#0062E1]"
                />
                <span className="mt-1 block text-right text-[11px] text-[#0A2240]/45">{message.length}/1,000 characters</span>
              </label>

              {counts && counts.missingPhone > 0 && (
                <p className="text-[11.5px] text-[#0A2240]/50">{counts.missingPhone} client{counts.missingPhone === 1 ? "" : "s"} without a phone number will be skipped.</p>
              )}
              {error && <p role="alert" className="rounded-md bg-red-50 px-3.5 py-2.5 text-[12.5px] text-red-800">{error}</p>}
              {result && (
                <p role="status" className="rounded-md bg-emerald-50 px-3.5 py-2.5 text-[12.5px] text-emerald-800">
                  Message finished: {result.sent} sent, {result.failed} failed, {result.total} total.
                </p>
              )}

              <div className="flex flex-col-reverse gap-2 border-t border-[#0033AA]/8 pt-4 sm:flex-row sm:items-center sm:justify-between">
                <span className="text-[12px] text-[#0A2240]/55">
                  {loadingCounts ? "Loading recipients…" : `${recipientCount} recipient${recipientCount === 1 ? "" : "s"}`}
                </span>
                <div className="flex justify-end gap-2">
                  <button type="button" onClick={() => setOpen(false)} className="rounded-md px-4 py-2 text-[13px] font-medium text-[#0A2240]/70 hover:bg-[#0A2240]/5">Close</button>
                  <button
                    type="button"
                    onClick={sendBulkMessage}
                    disabled={sending || !smsEnabled || !message.trim() || loadingCounts || recipientCount === 0}
                    className="inline-flex items-center gap-2 rounded-md bg-[#0033AA] px-4 py-2 text-[13px] font-semibold text-white hover:bg-[#002884] disabled:cursor-not-allowed disabled:opacity-50"
                  >
                    {sending ? <Loader2 size={15} className="animate-spin" /> : <Send size={15} />}
                    {sending ? "Sending…" : `Send to ${recipientCount}`}
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </>
  );
}

function AudienceOption({ checked, onSelect, title, description }: { checked: boolean; onSelect: () => void; title: string; description: string }) {
  return (
    <button
      type="button"
      role="radio"
      aria-checked={checked}
      onClick={onSelect}
      className={`rounded-md border px-3.5 py-3 text-left transition-colors ${checked ? "border-[#0033AA] bg-[#0033AA]/[0.04]" : "border-[#0033AA]/15 hover:bg-[#0033AA]/[0.025]"}`}
    >
      <span className="block text-[13px] font-semibold text-[#0A2240]">{title}</span>
      <span className="mt-1 block text-[11.5px] text-[#0A2240]/55">{description}</span>
    </button>
  );
}
