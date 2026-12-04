// The parts of tradeflow-forward that don't talk to the network, so they can be tested with node.
//
// A TradeFlow signal (from GET /api/pv/snapshot) looks like:
//   { id, signal_code, provider_id, symbol, direction: "LONG"|"SHORT", entry_price, entry_range: {start,end}|null,
//     sl_price, original_sl_price, sl_moved_to_be, tp_prices: [..], be_after_tp1, state, tps_hit, created_at,
//     closed_at, price_dp, ... }
// state: PENDING, ACTIVE, TP1_HIT … TP5_HIT, SL_HIT, BREAKEVEN_HIT, CLOSED_WON, CLOSED_SL, CLOSED_BE, CANCELLED
// Pips follow OTM's rooms (what the results page counts): gold 1 pip = 0.10, BTCUSD / NAS100 1 pip = 10 points.
// Messages show gold in pips and BTCUSD / NAS100 in points, the way OTM's BTCUSD / NAS100 room words them.

export const PIP = { XAUUSD: 0.1, BTCUSD: 10, NAS100: 10, US30: 10, USOIL: 0.01 };
const pipOf = (sym) => PIP[sym] ?? 0.1;
const round1 = (n) => Math.round(n * 10) / 10;

// Some timestamps come as seconds, some as milliseconds
export const toMs = (t) => (t == null ? null : typeof t === "string" ? Date.parse(t) : t < 1e12 ? t * 1000 : t);

export const side = (s) => (s.direction === "LONG" ? "buy" : "sell");
export const entryOf = (s) => s.entry_price ?? s.entry_range?.start ?? null;
export const slOf = (s) => s.original_sl_price ?? s.sl_price;

// how many take-profits have been reached.
// When TradeFlow sends its event log, only CONFIRMED "TPn_HIT" events count: TradeFlow sometimes records a target
// and then revokes it ("Not credited"), and its state and tps_hit show the unconfirmed target in between.
// Without an event log: the larger of tps_hit (a number or a list) and the state's TPn.
export function tpsHit(s) {
  if (Array.isArray(s.events)) {
    let n = 0;
    for (const e of s.events) {
      const m = /^TP(\d)_HIT$/.exec(e?.event_type ?? "");
      if (m && e.status === "CONFIRMED") n = Math.max(n, +m[1]);
    }
    return n;
  }
  const fromField = Array.isArray(s.tps_hit) ? s.tps_hit.length : Number(s.tps_hit) || 0;
  const m = /^TP(\d)_HIT$/.exec(s.state ?? "");
  return Math.max(fromField, m ? +m[1] : 0, s.state === "CLOSED_WON" && !fromField ? 1 : 0);
}

export const pipsTo = (s, price) => round1(Math.abs(price - entryOf(s)) / pipOf(s.symbol));
export const riskPips = (s) => (entryOf(s) != null && slOf(s) != null ? pipsTo(s, slOf(s)) : null);
const inPips = (sym) => sym === "XAUUSD";
// a move from the entry as members read it: "60 pips" for gold, "600 points" for BTCUSD / NAS100
export const moveText = (s, price) => {
  const d = Math.abs(price - entryOf(s));
  return inPips(s.symbol) ? `${pipsTo(s, price)} pips` : `${Math.round(d * 100) / 100} points`;
};

// INVALIDATED: TradeFlow's "idea expired before entry activation" (outcome MISSED), the same as cancelled
const NOT_FILLED = new Set(["CANCELLED", "EXPIRED", "INVALIDATED"]);
const ENDED = new Set(["SL_HIT", "BREAKEVEN_HIT", "CLOSED_WON", "CLOSED_SL", "CLOSED_BE", ...NOT_FILLED]);
export const isEnded = (s) => ENDED.has(s.state) || s.closed_at != null;
// did the entry fill? With an event log, only a CONFIRMED "ACTIVATED" event says so
export const wasActive = (s) => Array.isArray(s.events)
  ? s.events.some((e) => e?.event_type === "ACTIVATED" && e.status === "CONFIRMED")
  : s.state !== "PENDING" && !NOT_FILLED.has(s.state);

// The result OTM records, the same rule as the other rooms: the furthest take-profit reached counts,
// a stop loss with no take-profit is a loss of the full risk, closed at entry with no take-profit is break-even.
export function outcome(s) {
  const n = tpsHit(s);
  const best = n > 0 && s.tp_prices?.[n - 1] != null ? pipsTo(s, s.tp_prices[n - 1]) : null;
  if (NOT_FILLED.has(s.state) || isEnded(s) && !wasActive(s)) return { status: "cancel", pips: null };
  if (!isEnded(s)) return { status: "open", pips: best };
  if (best != null) return { status: "win", pips: best };
  if (s.state === "SL_HIT" || s.state === "CLOSED_SL") return { status: "loss", pips: riskPips(s) == null ? null : -riskPips(s) };
  return { status: "be", pips: 0 };
}

const fmt = (s, p) => {
  if (p == null) return "–";
  const t = Number(p).toFixed(s.price_dp ?? 2);
  return t.includes(".") ? t.replace(/0+$/, "").replace(/\.$/, "") : t;   // 3720.50 -> 3720.5, 3722.00 -> 3722
};

// The signal as posted in the room: no provider or room name, no TradeFlow wording.
export function signalText(s) {
  const buy = side(s) === "buy";
  const e = s.entry_range ? `${fmt(s, s.entry_range.start)}–${fmt(s, s.entry_range.end)}` : fmt(s, s.entry_price);
  const lines = [
    `${buy ? "🟢" : "🔴"} #${s.symbol} ${buy ? "BUY" : "SELL"}${s.entry_type && /limit/i.test(s.entry_type) ? " LIMIT" : ""}`,
    "",
    `📍 ENTRY: ${e}`,
    `🛑 SL: ${fmt(s, slOf(s))}`,
    "",
    ...(s.tp_prices ?? []).map((p, i) => `${i === 0 ? "🎯 " : ""}TP${i + 1}: ${fmt(s, p)}`),
    "",
    "For educational purposes only. Not financial advice. Trade at your own risk.",
  ];
  return lines.join("\n");
}

// What happened between the last state we posted and now, as reply messages (oldest first).
// prev: { state, tps_hit, be, ended } as stored in public.tf_signals
export function updates(prev, s) {
  const out = [];
  const n0 = prev.tps_hit ?? 0, n = tpsHit(s);
  if (prev.state === "PENDING" && wasActive(s) && s.state !== "PENDING") out.push(`▶️ #${s.symbol} entry reached, trade active`);
  if (n < n0) {
    const p = n > 0 ? s.tp_prices?.[n - 1] : null;
    out.push(`⚠️ #${s.symbol} correction: TP${n0} was not reached (TradeFlow withdrew it). ${n > 0 ? `Counted at TP${n}${p != null ? ` +${moveText(s, p)}` : ""}.` : "No target reached yet."}`);
  }
  for (let k = n0 + 1; k <= n; k++) {
    const p = s.tp_prices?.[k - 1];
    out.push(`✅ #${s.symbol} TP${k} HIT${p != null ? ` +${moveText(s, p)}` : ""}`);
  }
  if (!prev.be && s.sl_moved_to_be && !isEnded(s)) out.push(`🛡️ #${s.symbol} SL moved to entry (break-even)`);
  if (isEnded(s) && !prev.ended) {
    const o = outcome(s);
    if (o.status === "cancel") out.push(`🚫 #${s.symbol} cancelled, entry not reached`);
    else if (o.status === "loss") out.push(`❌ #${s.symbol} SL HIT${slOf(s) != null ? ` -${moveText(s, slOf(s))}` : ""}`);
    else if (o.status === "be") out.push(`🛡️ #${s.symbol} closed at entry (break-even)`);
    else out.push(`🏁 #${s.symbol} closed. Result +${moveText(s, s.tp_prices[n - 1])} (TP${n})`);
  }
  return out;
}

// The row OTM's results read (public.signal_trades) for a posted signal
export function tradeRow(s, chat, messageId, room) {
  const o = outcome(s);
  const e = entryOf(s);
  return {
    chat_id: chat, message_id: messageId, room, opened_at: new Date(toMs(s.created_at) ?? Date.now()).toISOString(),
    symbol: s.symbol, side: side(s), entry: e, entry2: s.entry_range ? s.entry_range.end : null, sl: slOf(s),
    risk: riskPips(s), tps: s.tp_prices ?? null, status: o.status, pips: o.pips,
    closed_at: o.status === "open" || o.status === "cancel" ? null : new Date(toMs(s.closed_at) ?? Date.now()).toISOString(),
    updated_at: new Date().toISOString(),
  };
}

// Every provider's signal as recorded in public.tf_all (TradeFlow stats for all providers, not only the forwarded ones)
// r: result in R at the furthest confirmed target; r_tp1: in R if closed at TP1 (a loss is -1, break-even 0)
export function allRow(s, provider) {
  const o = outcome(s), risk = riskPips(s), n = tpsHit(s);
  const closed = o.status === "win" || o.status === "loss" || o.status === "be";
  const tp1 = s.tp_prices?.[0] != null && risk ? Math.round((pipsTo(s, s.tp_prices[0]) / risk) * 100) / 100 : null;
  return {
    id: s.id, code: s.signal_code ?? null, provider: provider ?? null, symbol: s.symbol, side: side(s),
    entry: entryOf(s), sl: slOf(s), tps: s.tp_prices ?? null, state: s.state ?? null, tps_hit: n,
    status: o.status, pips: o.pips,
    r: o.pips != null && risk ? Math.round((o.pips / risk) * 100) / 100 : null,
    r_tp1: !closed ? null : n >= 1 ? tp1 : o.status === "loss" ? -1 : 0,
    tf_result_pips: s.result_pips ?? null, tf_result_r: s.result_r ?? null, outcome_label: s.outcome_label ?? null,
    created_at: s.created_at != null ? new Date(toMs(s.created_at)).toISOString() : null,
    closed_at: s.closed_at != null ? new Date(toMs(s.closed_at)).toISOString() : null,
    events: s.events ?? null, updated_at: new Date().toISOString(),
  };
}

// The cookie header to send back, from a login response's Set-Cookie lines
export const cookieFrom = (setCookies) => setCookies.map((c) => c.split(";")[0].trim()).filter(Boolean).join("; ");

// Every provider the snapshot knows, as name (lower case) -> id
export function providerIds(snap) {
  const m = new Map();
  for (const k of ["providers", "live_providers", "providers_weekly", "providers_monthly"]) {
    for (const p of snap?.[k] ?? []) if (p?.id && p?.name) m.set(String(p.name).toLowerCase(), p.id);
  }
  return m;
}
