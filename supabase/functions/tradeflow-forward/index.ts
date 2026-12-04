// tradeflow-forward: copies chosen TradeFlow (pvinsights.app) providers' signals into a Telegram room, with every
// status change (entry, TP1…TP5, break-even, stop loss, closed, cancelled) posted as a reply under the signal,
// and records each trade in public.signal_trades so OTM's results page counts it.
//
// It signs in to TradeFlow with the owner's member account (the same login as the app), reads GET /api/pv/snapshot
// (what the app itself reads), and compares it with what was posted last time (public.tf_signals).
// Which provider goes where is in public.tf_routes. The first run for a route starts from that moment: signals
// already on TradeFlow are not posted.
//
// POST { action: "run" }  from the schedule, with header x-cron-secret
//
// Secrets (Supabase dashboard -> Edge Functions -> Secrets):
//   TF_USERNAME, TF_PASSWORD   the TradeFlow member login (typed there by the owner, never in chat or code)
//   TF_BOT_TOKEN               the Telegram bot that posts these signals (@TF_OTM_BOT, an admin of the VIP group
//                              allowed to post); falls back to TG_BOT_TOKEN. Messages from a bot are never seen by
//                              other bots, so the results bot does not count them twice: they are recorded here.
//   CRON_SECRET                the same value the other schedules use
// SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided by Supabase.
//
// TradeFlow allows 300 requests per 15 minutes; one run is one request (two when it has to sign in again).
// After a failed sign-in it waits 30 minutes before trying again, so a wrong password can't lock the account.
import { createClient } from "jsr:@supabase/supabase-js@2";
import { signalText, updates, outcome, tradeRow, tpsHit, isEnded, cookieFrom, providerIds, toMs } from "./logic.js";

const BASE = "https://pvinsights.app";
const USER = Deno.env.get("TF_USERNAME") ?? "";
const PASS = Deno.env.get("TF_PASSWORD") ?? "";
const TG = Deno.env.get("TF_BOT_TOKEN") || Deno.env.get("TG_BOT_TOKEN") || "";
const CRON_SECRET = Deno.env.get("CRON_SECRET") ?? "";
const UA = "Mozilla/5.0 (OTM signal relay)";
const RETRY_LOGIN_AFTER = 30 * 60e3;

const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });

async function session() {
  const { data } = await db.from("tf_session").select("*").eq("id", 1).maybeSingle();
  return data ?? { id: 1, cookie: null, login_error: null, login_error_at: null };
}

async function login(): Promise<string> {
  const s = await session();
  if (s.login_error_at && Date.now() - new Date(s.login_error_at).getTime() < RETRY_LOGIN_AFTER) {
    throw new Error(`waiting after a failed sign-in: ${s.login_error}`);
  }
  const r = await fetch(BASE + "/api/pv/login", {
    method: "POST", headers: { "Content-Type": "application/json", "User-Agent": UA },
    body: JSON.stringify({ username: USER, password: PASS }),
  });
  const cookie = cookieFrom(r.headers.getSetCookie?.() ?? []);
  if (!r.ok || !cookie) {
    const why = r.status === 401 ? "username or password not accepted" : r.status === 403 ? "member access not available for this account" : `sign-in failed (${r.status})`;
    await db.from("tf_session").upsert({ id: 1, cookie: null, login_error: why, login_error_at: new Date().toISOString() });
    throw new Error(why);
  }
  await db.from("tf_session").upsert({ id: 1, cookie, login_at: new Date().toISOString(), login_error: null, login_error_at: null });
  return cookie;
}

async function snapshot() {
  let cookie = (await session()).cookie ?? await login();
  for (let attempt = 0; attempt < 2; attempt++) {
    const r = await fetch(BASE + "/api/pv/snapshot", { headers: { Cookie: cookie, "User-Agent": UA, Accept: "application/json" } });
    if (r.status === 401 && attempt === 0) { cookie = await login(); continue; }   // the session ran out: sign in again once
    if (!r.ok) throw new Error(`snapshot ${r.status}`);
    return await r.json();
  }
  throw new Error("snapshot: not signed in");
}

async function telegram(chat: number, topic: number | null, text: string, replyTo?: number | null): Promise<number> {
  const r = await fetch(`https://api.telegram.org/bot${TG}/sendMessage`, {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      chat_id: chat, text, disable_web_page_preview: true,
      ...(topic && topic !== 1 ? { message_thread_id: topic } : {}),
      ...(replyTo ? { reply_parameters: { message_id: replyTo, allow_sending_without_reply: true } } : {}),
    }),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok || !j.ok) throw new Error(`telegram ${r.status}${j.description ? ": " + j.description : ""}`);
  return j.result.message_id;
}

const stateOf = (s: any) => ({ state: s.state, tps_hit: tpsHit(s), be: !!s.sl_moved_to_be, ended: isEnded(s) });

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "method" }, 405);
  if (!CRON_SECRET || req.headers.get("x-cron-secret") !== CRON_SECRET) return json({ error: "forbidden" }, 403);
  if (!USER || !PASS || !TG) return json({ error: "not-configured", missing: [!USER && "TF_USERNAME", !PASS && "TF_PASSWORD", !TG && "TF_BOT_TOKEN"].filter(Boolean) }, 503);

  const { data: routes } = await db.from("tf_routes").select("*").eq("enabled", true);
  if (!routes?.length) return json({ ok: true, routes: [] });

  // { action: "check" }: can the bot post where each route points? (asks Telegram, posts nothing)
  const body = await req.json().catch(() => ({}));
  if (body.action === "check") {
    const me = await (await fetch(`https://api.telegram.org/bot${TG}/getMe`)).json();
    const res = [];
    for (const r of routes) {
      const m = await (await fetch(`https://api.telegram.org/bot${TG}/getChatMember?chat_id=${r.tg_chat}&user_id=${me.result?.id}`)).json();
      const c = await (await fetch(`https://api.telegram.org/bot${TG}/getChat?chat_id=${r.tg_chat}`)).json();
      res.push({ provider: r.provider, bot: me.result?.username, chat: c.result?.title ?? c.description, status: m.result?.status ?? m.description,
        can_post: m.result?.status === "creator" || m.result?.status === "member" && c.result?.permissions?.can_send_messages !== false || m.result?.status === "administrator",
        can_manage_topics: m.result?.can_manage_topics ?? null });
    }
    return json({ ok: true, check: res });
  }

  let snap: any;
  try { snap = await snapshot(); } catch (e) {
    const error = String((e as Error).message ?? e).slice(0, 300);
    await db.from("tf_routes").update({ last_run_at: new Date().toISOString(), last_error: error }).eq("enabled", true);
    return json({ ok: false, error });
  }
  const ids = providerIds(snap);
  const signals: any[] = snap?.signals ?? [];
  const out: unknown[] = [];

  for (const r of routes) {
    let posted = 0, replies = 0, error = "";
    try {
      const pid = ids.get(String(r.provider).toLowerCase());
      if (!pid) throw new Error(`provider "${r.provider}" not on TradeFlow right now`);
      const start = r.started_at ? new Date(r.started_at).getTime() : Date.now();
      if (!r.started_at) await db.from("tf_routes").update({ started_at: new Date(start).toISOString() }).eq("id", r.id);
      const mine = signals
        .filter((s) => s.provider_id === pid && (!r.symbols?.length || r.symbols.includes(s.symbol)))
        .sort((a, b) => (toMs(a.created_at) ?? 0) - (toMs(b.created_at) ?? 0));
      const { data: seen } = await db.from("tf_signals").select("*").eq("route_id", r.id).in("signal_id", mine.map((s) => s.id));
      const known = new Map((seen ?? []).map((x) => [x.signal_id, x]));

      for (const s of mine) {
        const row = known.get(s.id);
        if (!row) {
          // older than the route, or already over when first seen: remember it without posting
          if ((toMs(s.created_at) ?? 0) < start || isEnded(s)) {
            await db.from("tf_signals").insert({ signal_id: s.id, route_id: r.id, code: s.signal_code, skipped: true, ...stateOf(s) });
            continue;
          }
          const mid = await telegram(r.tg_chat, r.tg_topic, signalText(s));
          await db.from("tf_signals").insert({ signal_id: s.id, route_id: r.id, code: s.signal_code, message_id: mid, state: "PENDING", tps_hit: 0, be: false, ended: false });
          if (r.room) await db.from("signal_trades").upsert(tradeRow(s, r.tg_chat, mid, r.room), { onConflict: "chat_id,message_id" });
          posted++;
          // the same run may already show it active or past TP1: post those as replies right away
          const msgs = updates({ state: "PENDING", tps_hit: 0, be: false, ended: false }, s);
          for (const m of msgs) { await telegram(r.tg_chat, r.tg_topic, m, mid); replies++; }
          await db.from("tf_signals").update({ ...stateOf(s), updated_at: new Date().toISOString() }).eq("signal_id", s.id);
          continue;
        }
        if (row.skipped || !row.message_id) continue;
        const now = stateOf(s);
        if (now.state === row.state && now.tps_hit === row.tps_hit && now.be === row.be && now.ended === row.ended) continue;
        for (const m of updates(row, s)) { await telegram(r.tg_chat, r.tg_topic, m, row.message_id); replies++; }
        await db.from("tf_signals").update({ ...now, updated_at: new Date().toISOString() }).eq("signal_id", s.id);
        if (r.room) {
          const o = outcome(s);
          await db.from("signal_trades").update({
            status: o.status, pips: o.pips, updated_at: new Date().toISOString(),
            closed_at: tradeRow(s, r.tg_chat, row.message_id, r.room).closed_at,
          }).eq("chat_id", r.tg_chat).eq("message_id", row.message_id);
        }
      }
    } catch (e) { error = String((e as Error).message ?? e).slice(0, 300); }
    await db.from("tf_routes").update({
      last_run_at: new Date().toISOString(), last_error: error || null,
      ...(posted || replies ? { last_sent_at: new Date().toISOString() } : {}),
    }).eq("id", r.id);
    out.push({ provider: r.provider, posted, replies, ...(error ? { error } : {}) });
  }
  return json({ ok: true, signals: signals.length, routes: out });
});
