import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";
import { createAdminClient } from "@/lib/supabase/admin";
import { getSettings } from "@/lib/settings/cache";
import { sendSms } from "@/lib/sms/arkesel";
import type { Profile } from "@/lib/types";

export const maxDuration = 300;

type SmsClient = { id: string; full_name: string; phone: string | null; sms_opt_in: boolean };

async function authorizeAdmin() {
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return { response: NextResponse.json({ error: "Not authenticated" }, { status: 401 }) };

  const { data: profile } = await supabase.from("profiles").select("*").eq("id", user.id).single<Profile>();
  if (!profile || profile.role !== "admin" || !profile.is_active) {
    return { response: NextResponse.json({ error: "Only an active admin can send bulk SMS" }, { status: 403 }) };
  }

  return { userId: user.id };
}

async function loadClients(): Promise<{ clients: SmsClient[]; error: boolean }> {
  const admin = createAdminClient();
  const clients: SmsClient[] = [];
  const pageSize = 1000;
  for (let from = 0; ; from += pageSize) {
    const { data, error } = await admin
      .from("clients")
      .select("id, full_name, phone, sms_opt_in")
      .order("full_name")
      .range(from, from + pageSize - 1);
    if (error) return { clients: [], error: true };
    const page = (data ?? []) as SmsClient[];
    clients.push(...page);
    if (page.length < pageSize) break;
  }
  return { clients, error: false };
}

export async function GET() {
  const auth = await authorizeAdmin();
  if ("response" in auth) return auth.response;

  const { clients, error } = await loadClients();
  if (error) return NextResponse.json({ error: "Could not load client counts" }, { status: 500 });

  const withPhone = clients.filter((client) => client.phone?.trim());
  return NextResponse.json({
    optedIn: withPhone.filter((client) => client.sms_opt_in).length,
    all: withPhone.length,
    missingPhone: clients.length - withPhone.length,
  });
}

export async function POST(request: Request) {
  const auth = await authorizeAdmin();
  if ("response" in auth) return auth.response;

  const body = await request.json().catch(() => null);
  const message = typeof body?.message === "string" ? body.message.trim() : "";
  const audience = body?.audience;
  if (!message) return NextResponse.json({ error: "Write a message before sending" }, { status: 400 });
  if (message.length > 1000) return NextResponse.json({ error: "Messages must be 1,000 characters or fewer" }, { status: 400 });
  if (audience !== "opted_in" && audience !== "all") {
    return NextResponse.json({ error: "Choose opted-in clients or all clients" }, { status: 400 });
  }

  const settings = await getSettings();
  if (!settings.sms.sms_enabled || !settings.sms.sms_client_enabled) {
    return NextResponse.json({ error: "Enable global SMS and client SMS in Settings before sending" }, { status: 409 });
  }

  const { clients: allClients, error } = await loadClients();
  if (error) return NextResponse.json({ error: "Could not load clients" }, { status: 500 });
  const clients = allClients
    .filter((client) => client.phone?.trim())
    .filter((client) => audience === "all" || client.sms_opt_in);

  let nextIndex = 0;
  let sent = 0;
  let failed = 0;
  const worker = async () => {
    while (nextIndex < clients.length) {
      const index = nextIndex++;
      const client = clients[index];
      const status = await sendSms({
        to: client.phone!.trim(),
        message,
        event: "admin_bulk_message",
        recipientType: "client",
        relatedClientId: client.id,
      });
      if (status === "sent") sent++;
      else failed++;
    }
  };
  await Promise.all(Array.from({ length: Math.min(8, clients.length) }, () => worker()));

  return NextResponse.json({ total: clients.length, sent, failed, audience });
}
