// Pure helpers for newsx-pull (no network, no database): turn NewsX's Firestore documents into OTM rows.
// NewsX times are GMT+8; OTM stores UTC.

// Firestore REST value -> plain JS
export function val(v) {
  if (!v || typeof v !== "object") return null;
  if ("stringValue" in v) return v.stringValue;
  if ("integerValue" in v) return Number(v.integerValue);
  if ("doubleValue" in v) return v.doubleValue;
  if ("booleanValue" in v) return v.booleanValue;
  if ("timestampValue" in v) return v.timestampValue;
  if ("nullValue" in v) return null;
  if ("mapValue" in v) return fields(v.mapValue);
  if ("arrayValue" in v) return (v.arrayValue.values || []).map(val);
  return null;
}
export function fields(doc) {
  const out = {};
  for (const [k, v] of Object.entries((doc && doc.fields) || {})) out[k] = val(v);
  return out;
}
export const docId = (doc) => String(doc.name || "").split("/").pop();

const clip = (s, n) => String(s ?? "").replace(/\s+/g, " ").trim().slice(0, n);
// "4180", "4,180.5", "4180-4185" -> 4180 / 4180.5 / 4180 ; anything else -> null
export function num(x) {
  if (typeof x === "number") return Number.isFinite(x) ? x : null;
  const m = String(x ?? "").replace(/,/g, "").match(/\d+(?:\.\d+)?/);
  return m ? Number(m[0]) : null;
}
// "M15 -H1 Sell Trend" -> "M15 – H1 Sell Trend" (the dash OTM uses)
export const tidy = (s) => clip(s, 200).replace(/\s*[-–]\s*(?=[A-Z]\d)/g, " – ");

// signals/xauusd-today -> desk_posts 'direction'
export function directionRow(d) {
  const side = d.direction === "sell" ? "sell" : d.direction === "buy" ? "buy" : "";
  return { kind: "direction", side, status: "none", entry: null, tp: null, sl: null, title: clip(tidy(d.note), 80), note: "" };
}

const STATUS = { running: "active", hit_tp: "tp", hit_sl: "sl", be: "closed", closed: "closed", waiting: "waiting" };
// signals/daily -> 'intraday', signals/swing -> 'swing'
export function signalRow(kind, d) {
  const side = d.direction === "sell" ? "sell" : d.direction === "buy" ? "buy" : "";
  if (!side) return { kind, side: "", status: "none", entry: null, tp: null, sl: null, title: "", note: "" };
  const note = [clip(d.note, 300), clip(d.reason, 290)].filter(Boolean).join(" · ").slice(0, 600);
  return { kind, side, status: STATUS[d.status] || "active", entry: num(d.entry), tp: num(d.tp), sl: num(d.sl), title: "", note };
}

// ---------------------------------------------------------------- calendar
// which Forex Factory titles (the rows OTM already has) each NewsX event covers; the first is used for a new row
export const TITLES = {
  fomc: ["Federal Funds Rate"],
  cpi: ["CPI m/m", "CPI y/y", "Core CPI m/m"],
  ppi: ["PPI m/m", "Core PPI m/m"],
  gdp: ["Final GDP q/q"],
  nfp: ["Non-Farm Employment Change", "Unemployment Rate", "Average Hourly Earnings m/m"],
  ism: ["ISM Manufacturing PMI"],
};

// NewsX's own release schedule (GMT+8), copied from its app; NFP and ISM are computed the way it computes them
export const SCHEDULE = {
  fomc: ["2026-12-10 03:00", "2027-01-28 03:00", "2027-03-18 02:00", "2027-04-29 02:00", "2027-06-10 02:00", "2027-07-29 02:00", "2027-09-16 02:00", "2027-10-28 02:00", "2027-12-09 03:00"],
  cpi: ["2026-12-10 21:30", "2027-01-13 21:30", "2027-02-11 21:30", "2027-03-10 21:30", "2027-04-13 20:30", "2027-05-12 20:30", "2027-06-10 20:30", "2027-07-14 20:30", "2027-08-11 20:30", "2027-09-14 20:30", "2027-10-14 20:30", "2027-11-10 21:30", "2027-12-10 21:30"],
  ppi: ["2026-12-15 21:30", "2027-01-14 21:30", "2027-02-12 21:30", "2027-03-12 21:30", "2027-04-14 20:30", "2027-05-13 20:30", "2027-06-11 20:30", "2027-07-15 20:30", "2027-08-10 20:30", "2027-09-10 20:30", "2027-10-15 20:30", "2027-11-12 21:30", "2027-12-15 21:30"],
  gdp: ["2026-12-23 21:30", "2027-03-31 20:30", "2027-06-25 20:30", "2027-09-30 20:30", "2027-12-22 21:30"],
};
const at8 = (date, time) => Date.parse(`${date}T${time}:00+08:00`);
const pad = (n) => String(n).padStart(2, "0");
function usDST(ms) {
  const y = new Date(ms).getUTCFullYear();
  const mar = 1 + ((7 - new Date(Date.UTC(y, 2, 1)).getUTCDay()) % 7) + 7;
  const nov = 1 + ((7 - new Date(Date.UTC(y, 10, 1)).getUTCDay()) % 7);
  return ms >= Date.UTC(y, 2, mar, 7) && ms < Date.UTC(y, 10, nov, 6);
}
function monthly(now, dayOf, dstTime, stdTime) {
  const d0 = new Date(now);
  for (let i = 0; i < 6; i++) {
    const day = dayOf(d0.getUTCFullYear(), d0.getUTCMonth() + i);
    const date = `${day.getUTCFullYear()}-${pad(day.getUTCMonth() + 1)}-${pad(day.getUTCDate())}`;
    const ms = at8(date, usDST(day.getTime()) ? dstTime : stdTime);
    if (ms > now) return ms;
  }
  return null;
}
// BLS moves some jobs reports off the first Friday; NewsX lists those months and the date wins (copied from its app)
export const NFP_OVERRIDES = { "2027-01": "2027-01-08", "2027-10": "2027-10-08" };
const firstFriday = (y, m) => {
  const n = new Date(Date.UTC(y, m, 1)), o = NFP_OVERRIDES[`${n.getUTCFullYear()}-${pad(n.getUTCMonth() + 1)}`];
  if (o) return new Date(`${o}T00:00:00Z`);
  const d = new Date(Date.UTC(y, m, 1)); while (d.getUTCDay() !== 5) d.setUTCDate(d.getUTCDate() + 1); return d;
};
const firstBusinessDay = (y, m) => { const d = new Date(Date.UTC(y, m, 1)); while (d.getUTCDay() === 0 || d.getUTCDay() === 6) d.setUTCDate(d.getUTCDate() + 1); return d; };

// when NewsX's next occurrence of this event is (UTC ms), the way its app decides: a future admin override wins
export function nextAt(id, base, now) {
  if (/^\d{4}-\d{2}-\d{2}$/.test(base.nextDate || "")) {
    const ms = at8(base.nextDate, /^\d{2}:\d{2}$/.test(base.nextTime || "") ? base.nextTime : "21:30");
    if (ms > now) return ms;
  }
  if (id === "nfp") return monthly(now, firstFriday, "20:30", "21:30");
  if (id === "ism") return monthly(now, firstBusinessDay, "22:00", "23:00");
  for (const s of SCHEDULE[id] || []) { const [d, t] = s.split(" "); const ms = at8(d, t); if (ms > now) return ms; }
  return null;
}

// events collection -> [{ id, at (ISO), usd_bias, gold_bias, titles }], only events NewsX has a view on
export function eventViews(docs, now) {
  const out = [];
  for (const doc of docs) {
    const id = docId(doc), base = fields(doc);
    if (!TITLES[id]) continue;
    const usd = base.bias === "bull" || base.bias === "bear" ? base.bias : "";
    const gold = base.signal === "buy" || base.signal === "sell" ? base.signal : "";
    if (!usd || !gold) continue;
    const ms = nextAt(id, base, now);
    if (!ms) continue;
    // every event NewsX has a view on goes into the calendar at NewsX's own time, the rule-computed NFP and ISM
    // dates included, so OTM's News Direction shows exactly what NewsX shows (owner's choice, 29 Dec 2026)
    const insert = true;
    out.push({ id, at: new Date(ms).toISOString(), usd_bias: usd, gold_bias: gold, titles: TITLES[id], insert });
  }
  return out;
}

// a short fingerprint of what NewsX said, so a value is written only when NewsX changes it
export const key = (o) => JSON.stringify(o);

// ---------------------------------------------------------------- history
// dailySignalHistory / swingSignalHistory doc { postedAt, direction, status, pips } -> desk_signal_log row (null when unreadable)
const HIST = { hit_tp: "tp", hit_sl: "sl" };
export function historyRow(kind, id, d) {
  const side = d.direction === "sell" ? "sell" : d.direction === "buy" ? "buy" : "";
  const entry = num(d.entry), opened = Date.parse(d.postedAt || "");
  if (!side || !Number.isFinite(opened)) return null;          // NewsX history has no entry/TP/SL, only pips
  const closed = Date.parse(d.closedAt || d.updatedAt || "");
  return {
    nx_id: `${kind}:${id}`, kind, side, entry, tp: num(d.tp), sl: num(d.sl), pips: num(d.pips),
    status: HIST[d.status] || "closed", opened_at: new Date(opened).toISOString(),
    closed_at: new Date(Number.isFinite(closed) ? closed : opened).toISOString(),
  };
}

// events doc -> the result NewsX wrote for one release: { id, day (GMT+8 date), result, note } or null
export function reviewOf(doc) {
  const id = docId(doc), b = fields(doc);
  if (!TITLES[id] || !/^\d{4}-\d{2}-\d{2}$/.test(b.reviewDate || "")) return null;
  const result = b.reviewOutcome === "correct" ? "win" : b.reviewOutcome === "wrong" ? "loss" : "";
  const note = clip(String(b.reviewText || "").replace(/<[^>]*>/g, " "), 400);
  if (!result && !note) return null;
  return { id, day: b.reviewDate, result, note, titles: TITLES[id] };
}
// the UTC window of one GMT+8 calendar day
export const dayWindow = (day) => { const s = at8(day, "00:00"); return [new Date(s).toISOString(), new Date(s + 864e5).toISOString()]; };
