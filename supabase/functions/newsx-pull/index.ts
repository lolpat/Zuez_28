// newsx-pull: copies NewsX AI (newsxai.netlify.app) into OTM's News Direction page.
//   signals/xauusd-today -> desk_posts 'direction'      (on by default)
//   events/*  bias+signal -> econ_events usd_bias / gold_bias on the matching release (on by default)
//   signals/daily         -> desk_posts 'intraday'      (off until newsx_sync.sync_intraday = true)
//   signals/swing         -> desk_posts 'swing'         (off until newsx_sync.sync_swing = true)
//   dailySignalHistory / swingSignalHistory -> desk_signal_log (every closed signal, TP/SL and pips)
//   events/* reviewOutcome + reviewText    -> econ_events result / result_note on that day's release
//
// It signs in with the owner's NewsX member login (Firebase email + password) and reads the same Firestore documents
// the NewsX app reads. A value is written only when NewsX changes it, so an edit made by hand in OTM stays until
// NewsX posts something new. If the sign-in fails, nothing in OTM is cleared; the error is kept in newsx_sync and it
// waits 60 minutes before trying again, so a wrong password can't lock the account.
//
// POST { action: "run" }  from the schedule every 15 minutes, with header x-cron-secret
//
// Secrets (Supabase dashboard -> Edge Functions -> Secrets), typed there by the owner, never in chat or code:
//   NEWSX_EMAIL, NEWSX_PASSWORD   the NewsX login
//   CRON_SECRET                   the same value the other schedules use
// SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided by Supabase.
import { createClient } from "jsr:@supabase/supabase-js@2";
import { fields, directionRow, signalRow, eventViews, key, historyRow, reviewOf, dayWindow, docId } from "./logic.js";

// NewsX's public web config (it is in the page source of the NewsX app; it is not a secret)
const FIREBASE_KEY = "AIzaSyAYoiOrn3RCxmEQyJOieunRsyaXFg0draE";
const PROJECT = "newsx-ai";
const ORIGIN = "https://newsxai.netlify.app";
const DOCS = `https://firestore.googleapis.com/v1/projects/${PROJECT}/databases/(default)/documents`;
const EMAIL = Deno.env.get("NEWSX_EMAIL") ?? "";
const PASS = Deno.env.get("NEWSX_PASSWORD") ?? "";
const CRON_SECRET = Deno.env.get("CRON_SECRET") ?? "";
const RETRY_LOGIN_AFTER = 60 * 60e3;

const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const web = { Origin: ORIGIN, Referer: ORIGIN + "/" };

async function state() {
  const { data } = await db.from("newsx_sync").select("*").eq("id", 1).maybeSingle();
  return data ?? { id: 1, sync_direction: true, sync_events: true, sync_intraday: false, sync_swing: false, seen: {}, login_error_at: null };
}

async function signIn(s: any): Promise<string> {
  if (!EMAIL || !PASS) throw new Error("NEWSX_EMAIL / NEWSX_PASSWORD are not set in Supabase secrets");
  if (s.login_error_at && Date.now() - Date.parse(s.login_error_at) < RETRY_LOGIN_AFTER) throw new Error(`waiting after a failed sign-in: ${s.login_error}`);
  const r = await fetch(`https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=${FIREBASE_KEY}`, {
    method: "POST", headers: { "Content-Type": "application/json", ...web },
    body: JSON.stringify({ email: EMAIL, password: PASS, returnSecureToken: true }),
  });
  const body = await r.json().catch(() => ({}));
  if (!r.ok || !body.idToken) {
    const code = body?.error?.message || `HTTP ${r.status}`;
    const why = /INVALID_LOGIN_CREDENTIALS|INVALID_PASSWORD|EMAIL_NOT_FOUND/.test(code) ? "email or password not accepted"
      : /TOO_MANY_ATTEMPTS/.test(code) ? "NewsX paused sign-ins for a while (too many attempts)"
      : /USER_DISABLED/.test(code) ? "the NewsX account is disabled" : `sign-in failed (${code})`;
    await db.from("newsx_sync").upsert({ id: 1, login_error: why, login_error_at: new Date().toISOString() });
    throw new Error(why);
  }
  await db.from("newsx_sync").upsert({ id: 1, login_error: null, login_error_at: null });
  return body.idToken;
}

async function get(path: string, token: string) {
  const r = await fetch(`${DOCS}/${path}`, { headers: { Authorization: `Bearer ${token}`, ...web } });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(`NewsX ${path}: ${r.status === 403 ? "not allowed for this account (plan?)" : "HTTP " + r.status}`);
  return r.json();
}

async function run() {
  const s = await state();
  const seen: Record<string, string> = { ...(s.seen || {}) };
  const token = await signIn(s);
  const changed: string[] = [];

  // the three posts
  const posts: [string, boolean, string, (d: any) => any][] = [
    ["direction", s.sync_direction, "signals/xauusd-today", directionRow],
    ["intraday", s.sync_intraday, "signals/daily", (d) => signalRow("intraday", d)],
    ["swing", s.sync_swing, "signals/swing", (d) => signalRow("swing", d)],
  ];
  for (const [kind, on, path, map] of posts) {
    if (!on) continue;
    const doc = await get(path, token);
    if (!doc) continue;
    const row = map(fields(doc));
    const k = key(row);
    if (seen[kind] === k) continue;               // NewsX unchanged: leave OTM as it is (a hand edit stays)
    const { kind: _k, ...set } = row;
    const { error } = await db.from("desk_posts").update({ ...set, updated_at: new Date().toISOString(), updated_by: null }).eq("kind", kind);
    if (error) throw new Error(`desk_posts ${kind}: ${error.message}`);
    seen[kind] = k; changed.push(kind);
  }

  // the calendar view on each release
  if (s.sync_events) {
    const list = await get("events?pageSize=50", token);
    for (const v of eventViews(list?.documents || [], Date.now())) {
      const k = key([v.at, v.usd_bias, v.gold_bias]);
      if (seen["ev:" + v.id] === k) continue;
      const at = Date.parse(v.at);
      // NewsX moved this event: drop the row this function added at the old time (never a Forex Factory row)
      let prevAt = 0;
      try { prevAt = Date.parse(JSON.parse(seen["ev:" + v.id] || "[]")[0] || ""); } catch { prevAt = 0; }
      if (prevAt && Math.abs(prevAt - at) > 3 * 3600e3 && prevAt > Date.now()) {
        const { error: ed } = await db.from("econ_events").delete().eq("source", "manual").eq("title", v.titles[0]).eq("at", new Date(prevAt).toISOString());
        if (ed) throw new Error(`econ_events: ${ed.message}`);
      }
      const { data: rows, error } = await db.from("econ_events").select("id, title, at")
        .in("title", v.titles).gte("at", new Date(at - 3 * 3600e3).toISOString()).lte("at", new Date(at + 3 * 3600e3).toISOString());
      if (error) throw new Error(`econ_events: ${error.message}`);
      if (rows && rows.length) {
        const { error: e2 } = await db.from("econ_events").update({ usd_bias: v.usd_bias, gold_bias: v.gold_bias, updated_at: new Date().toISOString() }).in("id", rows.map((r: any) => r.id));
        if (e2) throw new Error(`econ_events: ${e2.message}`);
      } else if (v.insert) {
        const { error: e3 } = await db.from("econ_events").upsert(
          { at: v.at, title: v.titles[0], currency: "USD", impact: "High", source: "manual", usd_bias: v.usd_bias, gold_bias: v.gold_bias, updated_at: new Date().toISOString() },
          { onConflict: "title,at" });
        if (e3) throw new Error(`econ_events: ${e3.message}`);
      } else continue;                                 // not in the calendar yet: try again next run
      seen["ev:" + v.id] = k; changed.push(v.id);
    }
  }

  // signal history: every closed daily and swing signal, kept in OTM after NewsX archives it
  // a history NewsX won't serve (plan, renamed collection) is noted but doesn't stop the rest of the sync
  let warn: string | null = null;
  for (const [kind, coll] of [["intraday", "dailySignalHistory"], ["swing", "swingSignalHistory"]]) {
    let list: any;
    try { list = await get(`${coll}?pageSize=100&orderBy=postedAt%20desc`, token); } catch (e) { warn = String((e as Error)?.message || e).slice(0, 200); continue; }
    const rows = (list?.documents || []).map((d: any) => historyRow(kind, docId(d), fields(d))).filter(Boolean);
    const k = key(rows);
    if (!rows.length || seen["hist:" + kind] === k) continue;
    const { data: fixed, error: e1 } = await db.from("desk_signal_log").select("nx_id").eq("by_owner", true).in("nx_id", rows.map((r: any) => r.nx_id));
    if (e1) throw new Error(`desk_signal_log: ${e1.message}`);
    const skip = new Set((fixed || []).map((r: any) => r.nx_id));   // the owner corrected these: leave them
    const put = rows.filter((r: any) => !skip.has(r.nx_id));
    if (put.length) {
      const { error: e2 } = await db.from("desk_signal_log").upsert(put, { onConflict: "nx_id" });
      if (e2) throw new Error(`desk_signal_log: ${e2.message}`);
    }
    seen["hist:" + kind] = k; changed.push("hist:" + kind);
  }

  // news results: was the gold view right? written on the lead release of that day (not over an owner's mark)
  if (s.sync_events) {
    const list = await get("events?pageSize=50", token);
    for (const v of (list?.documents || []).map(reviewOf).filter(Boolean) as any[]) {
      const k = key([v.day, v.result, v.note]);
      if (seen["rv:" + v.id] === k) continue;
      const [from, to] = dayWindow(v.day);
      const { data: rows, error } = await db.from("econ_events").select("id, title, result_by").in("title", v.titles).gte("at", from).lt("at", to);
      if (error) throw new Error(`econ_events: ${error.message}`);
      const lead = (rows || []).sort((a: any, b: any) => v.titles.indexOf(a.title) - v.titles.indexOf(b.title))[0];
      if (!lead) continue;                               // that release is not in the calendar: try again next run
      if (lead.result_by !== "owner") {
        const { error: e2 } = await db.from("econ_events").update({ result: v.result, result_note: v.note, result_by: "newsx", updated_at: new Date().toISOString() }).eq("id", lead.id);
        if (e2) throw new Error(`econ_events: ${e2.message}`);
      }
      seen["rv:" + v.id] = k; changed.push("rv:" + v.id);
    }
  }

  const now = new Date().toISOString();
  await db.from("newsx_sync").upsert({ id: 1, seen, pulled_at: now, last_error: warn, ...(changed.length ? { last_change_at: now } : {}) });
  return { ok: true, changed, warn };
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "POST only" }, 405);
  if (!CRON_SECRET || req.headers.get("x-cron-secret") !== CRON_SECRET) return json({ error: "forbidden" }, 403);
  try {
    return json(await run());
  } catch (e) {
    const msg = String((e as Error)?.message || e).slice(0, 300);
    await db.from("newsx_sync").upsert({ id: 1, last_error: msg, pulled_at: new Date().toISOString() });
    return json({ ok: false, error: msg }, 200);
  }
});
