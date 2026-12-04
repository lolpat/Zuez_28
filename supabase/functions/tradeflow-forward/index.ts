// tradeflow-forward: copies chosen TradeFlow (pvinsights.app) providers' signals into a Telegram room, with every
// status change (entry, TP1…TP5, break-even, stop loss, closed, cancelled) posted as a reply under the signal,
// and records each trade in public.signal_trades so OTM's results page counts it.
//
// It signs in to TradeFlow with the owner's member account (the same login as the app), reads GET /api/pv/snapshot
// (what the app itself reads), and compares it with what was posted last time (public.tf_signals).
// Which provider goes where is in public.tf_routes. The first run for a route starts from that moment: signals
// already on TradeFlow are not posted.
//
// POST { action: "run" }  from the schedule every 30 seconds, with header x-cron-secret; it checks every 5 seconds for 26 seconds
//
// Secrets (Supabase dashboard -> Edge Functions -> Secrets):
//   TF_USERNAME, TF_PASSWORD   the TradeFlow member login (typed there by the owner, never in chat or code)
//   TF_BOT_TOKEN               the Telegram bot that posts these signals (@TF_OTM_BOT, an admin of the VIP group
//                              allowed to post); falls back to TG_BOT_TOKEN. Messages from a bot are never seen by
//                              other bots, so the results bot does not count them twice: they are recorded here.
//   CRON_SECRET                the same value the other schedules use
// SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided by Supabase.
//
// TradeFlow allows 300 requests per 15 minutes; this checks every 5 seconds (180 per 15 minutes), plus a sign-in now and then.
// After a failed sign-in it waits 30 minutes before trying again, so a wrong password can't lock the account.
import { createClient } from "jsr:@supabase/supabase-js@2";
import { signalText, updates, outcome, tradeRow, tpsHit, isEnded, cookieFrom, providerIds, toMs, allRow } from "./logic.js";

const BASE = "https://pvinsights.app";
const USER = Deno.env.get("TF_USERNAME") ?? "";
const PASS = Deno.env.get("TF_PASSWORD") ?? "";
const TG = Deno.env.get("TF_BOT_TOKEN") || Deno.env.get("TG_BOT_TOKEN") || "";
const CRON_SECRET = Deno.env.get("CRON_SECRET") ?? "";
const UA = "Mozilla/5.0 (OTM signal relay)";
const RETRY_LOGIN_AFTER = 30 * 60e3;
const POLL_MS = 5000;    // how often one run checks TradeFlow
const RUN_MS = 26000;    // how long one run keeps checking (the schedule starts a new run every 30 seconds)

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

  // { action: "reply", code: "SIG-05450", text: "…" }: a one-off message from the owner under a posted signal
  // (e.g. a correction the owner approved); only under a signal this function posted
  if (body.action === "reply") {
    const { data: s } = await db.from("tf_signals").select("message_id, route_id").eq("code", body.code).not("message_id", "is", null).maybeSingle();
    const r = s && routes.find((x) => x.id === s.route_id);
    if (!s || !r || !body.text) return json({ ok: false, error: "no such posted signal, or no text" }, 400);
    const mid = await telegram(r.tg_chat, r.tg_topic, String(body.text).slice(0, 1000), s.message_id);
    return json({ ok: true, replied: body.code, message_id: mid });
  }

  // { action: "peek", codes: ["SIG-05445"] }: TradeFlow's own fields for those signals, to compare with what was posted
  if (body.action === "peek") {
    const snap = await snapshot();
    const want = new Set(body.codes ?? []);
    const sample = (k: string) => (Array.isArray(snap?.[k]) ? { n: snap[k].length, first: snap[k][0] } : snap?.[k]);
    return json({ ok: true, keys: Object.keys(snap ?? {}), signals: (snap?.signals ?? []).filter((s: any) => want.has(s.signal_code)),
      ...(body.full ? { providers: snap?.providers, live_providers: sample("live_providers"), providers_weekly: sample("providers_weekly"), providers_monthly: sample("providers_monthly"), alerts: sample("alerts"),
        span: (snap?.signals ?? []).map((s: any) => s.created_at).sort().filter((_: any, i: number, a: any[]) => i === 0 || i === a.length - 1),
        bysym: (snap?.signals ?? []).reduce((m: any, s: any) => (m[s.symbol] = (m[s.symbol] ?? 0) + 1, m), {}) } : {}) });
  }

  // { action: "run" }: check TradeFlow every POLL_MS for about RUN_MS, so the schedule (every 30 seconds) gives a
  // new signal on Telegram within about 5 seconds, while TradeFlow sees 12 requests a minute (180 per 15 minutes).
  const until = Date.now() + RUN_MS;
  let last: any = null, first = true;
  for (;;) {
    const t0 = Date.now();
    last = await runOnce(routes, first);
    first = false;
    if (Date.now() + POLL_MS > until) break;
    await new Promise((ok) => setTimeout(ok, Math.max(0, POLL_MS - (Date.now() - t0))));
  }
  return json(last);
});

// Every provider's signals and TradeFlow's own provider stats, saved once per run (every 30 seconds), so OTM ranks
// providers from what TradeFlow tracked, not from what was written in a chat.
async function record(snap: any) {
  const names = new Map([...providerIds(snap)].map(([n, id]) => [id, n]));
  const sigs: any[] = snap?.signals ?? [];
  const { data: have } = await db.from("tf_all").select("id,state,tps_hit,closed_at").in("id", sigs.map((s) => s.id));
  const h = new Map((have ?? []).map((x) => [x.id, x]));
  const rows = sigs.filter((s) => {
    const x = h.get(s.id);
    return !x || x.state !== s.state || x.tps_hit !== tpsHit(s) || !!x.closed_at !== (s.closed_at != null);
  }).map((s) => allRow(s, names.get(s.provider_id)));
  if (rows.length) await db.from("tf_all").upsert(rows);
  const day = new Date().toISOString().slice(0, 10), st: any[] = [];
  for (const [k, period] of [["providers", "90d"], ["providers_weekly", "week"], ["providers_monthly", "month"]]) {
    for (const p of snap?.[k] ?? []) if (p?.name && p?.stats) st.push({ day, period, provider: p.name, markets: p.markets_label ?? null, label: p.followers_label ?? null, stats: p.stats, updated_at: new Date().toISOString() });
  }
  if (st.length) await db.from("tf_provider_daily").upsert(st, { onConflict: "day,period,provider" });
  return rows.length;
}

async function runOnce(routes: any[], saveAll = false) {
  let snap: any;
  try { snap = await snapshot(); } catch (e) {
    const error = String((e as Error).message ?? e).slice(0, 300);
    await db.from("tf_routes").update({ last_run_at: new Date().toISOString(), last_error: error }).eq("enabled", true);
    return { ok: false, error };
  }
  const ids = providerIds(snap);
  const signals: any[] = snap?.signals ?? [];
  const out: unknown[] = [];
  let recorded: number | string = 0;
  if (saveAll) { try { recorded = await record(snap); } catch (e) { recorded = String((e as Error).message ?? e).slice(0, 200); } }

  for (const r of routes) {
    let posted = 0, replies = 0, error = "";
    try {
      const pid = ids.get(String(r.provider).toLowerCase());
      if (!pid) throw new Error(`provider "${r.provider}" not on TradeFlow right now`);
      if (!r.started_at) {
        r.started_at = new Date().toISOString();
        await db.from("tf_routes").update({ started_at: r.started_at }).eq("id", r.id);
      }
      const start = new Date(r.started_at).getTime();
      const mine = signals
        .filter((s) => s.provider_id === pid && (!r.symbols?.length || r.symbols.includes(s.symbol)))
        .sort((a, b) => (toMs(a.created_at) ?? 0) - (toMs(b.created_at) ?? 0));
      const { data: seen } = await db.from("tf_signals").select("*").eq("route_id", r.id).in("signal_id", mine.map((s) => s.id));
      const known = new Map((seen ?? []).map((x) => [x.signal_id, x]));

      for (const s of mine) {
        let row = known.get(s.id);
        if (!row) {
          // older than the route, already over when first seen, or the route takes no new signals (accept_new false,
          // e.g. after switching provider: its open trades still get their updates): remember it without posting
          if ((toMs(s.created_at) ?? 0) < start || isEnded(s) || r.accept_new === false) {
            await db.from("tf_signals").insert({ signal_id: s.id, route_id: r.id, code: s.signal_code, skipped: true, ...stateOf(s) });
            continue;
          }
          // claim it first, so two overlapping runs can never post the same signal twice
          const fresh = { state: "PENDING", tps_hit: 0, be: false, ended: false };
          const { error: taken } = await db.from("tf_signals").insert({ signal_id: s.id, route_id: r.id, code: s.signal_code, ...fresh });
          if (taken) continue;
          let mid: number;
          try { mid = await telegram(r.tg_chat, r.tg_topic, signalText(s)); } catch (e) {
            await db.from("tf_signals").delete().eq("signal_id", s.id);   // let the next run try again
            throw e;
          }
          await db.from("tf_signals").update({ message_id: mid }).eq("signal_id", s.id);
          if (r.room) await db.from("signal_trades").upsert(tradeRow(s, r.tg_chat, mid, r.room), { onConflict: "chat_id,message_id" });
          posted++;
          row = { ...fresh, message_id: mid };   // the same run may already show it active or past TP1: go on to the replies
        }
        if (row.skipped || !row.message_id) continue;
        const now = stateOf(s);
        if (now.state === row.state && now.tps_hit === row.tps_hit && now.be === row.be && now.ended === row.ended) continue;
        // move the stored state on only if no other run did it first; only the run that moved it posts the replies
        const { data: mine2 } = await db.from("tf_signals").update({ ...now, updated_at: new Date().toISOString() })
          .eq("signal_id", s.id).eq("state", row.state).eq("tps_hit", row.tps_hit).eq("be", row.be).eq("ended", row.ended).select("signal_id");
        if (!mine2?.length) continue;
        for (const m of updates(row, s)) { await telegram(r.tg_chat, r.tg_topic, m, row.message_id); replies++; }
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
  return { ok: true, signals: signals.length, ...(saveAll ? { recorded } : {}), routes: out };
}
