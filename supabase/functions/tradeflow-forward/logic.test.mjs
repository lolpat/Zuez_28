// node supabase/functions/tradeflow-forward/logic.test.mjs
import assert from "node:assert/strict";
import { signalText, updates, outcome, tradeRow, tpsHit, cookieFrom, providerIds, isEnded, allRow } from "./logic.js";

const base = { id: "a1", signal_code: "SIG-05408", provider_id: "p9", symbol: "XAUUSD", direction: "SHORT", entry_type: "MARKET",
  entry_price: 3722, entry_range: null, sl_price: 3730, original_sl_price: 3730, sl_moved_to_be: false,
  tp_prices: [3716, 3710, 3704, 3698, 3692], be_after_tp1: true, state: "PENDING", tps_hit: 0,
  created_at: 1764816000000, closed_at: null, price_dp: 2 };
const at = (o) => ({ ...base, ...o });

const txt = signalText(base);
assert.match(txt, /^🔴 #XAUUSD SELL\n/);
assert.match(txt, /ENTRY: 3722\n🛑 SL: 3730/);
assert.match(txt, /🎯 TP1: 3716\nTP2: 3710/);
assert.doesNotMatch(txt, /SIG-|g_wolf|TradeFlow|demo/i);
assert.match(signalText(at({ entry_range: { start: 3720.5, end: 3725 }, direction: "LONG" })), /BUY\n\n📍 ENTRY: 3720.5–3725/);

// pending -> active -> TP2 -> BE moved -> closed at entry after TP2
const p0 = { state: "PENDING", tps_hit: 0, be: false, ended: false };
assert.deepEqual(updates(p0, at({ state: "ACTIVE" })), ["▶️ #XAUUSD entry reached, trade active"]);
assert.deepEqual(updates({ ...p0, state: "ACTIVE" }, at({ state: "TP2_HIT", tps_hit: 2 })),
  ["✅ #XAUUSD TP1 HIT +60 pips", "✅ #XAUUSD TP2 HIT +120 pips"]);
assert.deepEqual(updates({ state: "TP2_HIT", tps_hit: 2, be: false, ended: false }, at({ state: "TP2_HIT", tps_hit: 2, sl_moved_to_be: true })),
  ["🛡️ #XAUUSD SL moved to entry (break-even)"]);
const closed = at({ state: "CLOSED_BE", tps_hit: 2, sl_moved_to_be: true, closed_at: 1764819600000 });
assert.deepEqual(updates({ state: "TP2_HIT", tps_hit: 2, be: true, ended: false }, closed), ["🏁 #XAUUSD closed. Result +120 pips (TP2)"]);
assert.deepEqual(outcome(closed), { status: "win", pips: 120 });
assert.deepEqual(updates({ state: "CLOSED_BE", tps_hit: 2, be: true, ended: true }, closed), []);   // nothing new

// straight to stop loss
const sl = at({ state: "CLOSED_SL", closed_at: 1764819600000 });
assert.deepEqual(updates({ ...p0, state: "ACTIVE" }, sl), ["❌ #XAUUSD SL HIT -80 pips"]);
assert.deepEqual(outcome(sl), { status: "loss", pips: -80 });
// all five at once, full target
assert.equal(updates({ ...p0, state: "ACTIVE" }, at({ state: "TP5_HIT", tps_hit: 5, closed_at: 1 })).length, 6);
assert.deepEqual(outcome(at({ state: "TP5_HIT", tps_hit: 5, closed_at: 1 })), { status: "win", pips: 300 });
// cancelled before entry
assert.deepEqual(updates(p0, at({ state: "CANCELLED", closed_at: 1 })), ["🚫 #XAUUSD cancelled, entry not reached"]);
assert.equal(outcome(at({ state: "CANCELLED" })).status, "cancel");
// break-even with no TP
assert.deepEqual(outcome(at({ state: "BREAKEVEN_HIT", closed_at: 1 })), { status: "be", pips: 0 });
// open trade keeps its running best
assert.deepEqual(outcome(at({ state: "TP1_HIT", tps_hit: 1 })), { status: "open", pips: 60 });
assert.equal(tpsHit(at({ state: "TP3_HIT", tps_hit: [1, 2] })), 3);
assert.equal(isEnded(at({ state: "ACTIVE" })), false);

const row = tradeRow(sl, -100, 55, "scalp");
assert.equal(row.risk, 80); assert.equal(row.side, "sell"); assert.equal(row.status, "loss"); assert.equal(row.opened_at, new Date(1764816000000).toISOString());
assert.ok(row.closed_at);
assert.equal(tradeRow(base, -100, 55, "scalp").closed_at, null);

assert.equal(cookieFrom(["sid=abc; Path=/; HttpOnly", "pv=1; Secure"]), "sid=abc; pv=1");
assert.equal(providerIds({ providers: [{ id: "p9", name: "g_wolf" }], live_providers: [{ id: "p2", name: "fxedge" }] }).get("g_wolf"), "p9");
// NAS100 / BTCUSD: messages in points, recorded in OTM pips (10 points = 1 pip)
const nas = { ...base, symbol: "NAS100", direction: "LONG", entry_price: 26624, sl_price: 26544, original_sl_price: 26544, tp_prices: [26654, 26684], state: "ACTIVE" };
assert.deepEqual(updates({ state: "ACTIVE", tps_hit: 0, be: false, ended: false }, { ...nas, state: "TP1_HIT", tps_hit: 1 }), ["✅ #NAS100 TP1 HIT +30 points"]);
assert.deepEqual(updates({ state: "ACTIVE", tps_hit: 0, be: false, ended: false }, { ...nas, state: "CLOSED_SL", closed_at: 1 }), ["❌ #NAS100 SL HIT -80 points"]);
assert.deepEqual(outcome({ ...nas, state: "CLOSED_SL", closed_at: 1 }), { status: "loss", pips: -8 });
assert.equal(tradeRow({ ...nas, state: "CLOSED_WON", tps_hit: 2, closed_at: 1 }, -1, 2, "hype").pips, 6);
const btc = { ...base, symbol: "BTCUSD", entry_price: 64809, sl_price: 65409, original_sl_price: 65409, tp_prices: [64209], state: "ACTIVE" };
assert.deepEqual(updates({ state: "ACTIVE", tps_hit: 0, be: false, ended: false }, { ...btc, state: "CLOSED_WON", tps_hit: 1, closed_at: 1 }),
  ["✅ #BTCUSD TP1 HIT +600 points", "🏁 #BTCUSD closed. Result +600 points (TP1)"]);
assert.equal(tradeRow(btc, -1, 2, "hype").risk, 60);
// TradeFlow's event log: a revoked target does not count, and a withdrawn target that was posted gets a correction
const ev = (type, status) => ({ event_type: type, status });
const gold = { ...base, symbol: "XAUUSD", direction: "SHORT", entry_price: 3731, sl_price: 3738, original_sl_price: 3738, tp_prices: [3728, 3721, 3701, 3651, 3601], price_dp: 2 };
const live = { ...gold, state: "TP2_HIT", tps_hit: 3, events: [ev("OPENED", "CONFIRMED"), ev("ACTIVATED", "CONFIRMED"), ev("TP1_HIT", "CONFIRMED"), ev("TP2_HIT", "CONFIRMED"), ev("TP3_HIT", "REVOKED")] };
assert.equal(tpsHit(live), 2);
assert.equal(tpsHit({ ...live, events: [...live.events.slice(0, 4), ev("TP3_HIT", "PENDING")] }), 2);
assert.deepEqual(updates({ state: "TP2_HIT", tps_hit: 3, be: false, ended: false }, live),
  ["⚠️ #XAUUSD correction: TP3 was not reached (TradeFlow withdrew it). Counted at TP2 +100 pips."]);
assert.deepEqual(updates({ state: "ACTIVE", tps_hit: 1, be: false, ended: false }, live), ["✅ #XAUUSD TP2 HIT +100 pips"]);
assert.deepEqual(outcome(live), { status: "open", pips: 100 });
// every provider's row: R at the furthest confirmed target, and R if closed at TP1
const done = { ...live, state: "CLOSED_WON", closed_at: 1, events: live.events.slice(0, 4) };
const ar = allRow(done, "g_wolf");
assert.equal(ar.status, "win"); assert.equal(ar.pips, 100); assert.equal(ar.r, 1.43); assert.equal(ar.r_tp1, 0.43); assert.equal(ar.provider, "g_wolf");
const lost = allRow({ ...gold, state: "CLOSED_SL", closed_at: 1, events: [ev("ACTIVATED", "CONFIRMED")] }, "x");
assert.equal(lost.r, -1); assert.equal(lost.r_tp1, -1);
assert.equal(allRow(live, "g_wolf").r_tp1, null);
// INVALIDATED (a limit that expired before its entry): no "entry reached", counted as cancelled
const lim = { ...base, symbol: "BTCUSD", direction: "LONG", entry_type: "LIMIT", entry_price: 49200, sl_price: 47700, original_sl_price: 47700, tp_prices: [50700, 52200] };
const inv = { ...lim, state: "INVALIDATED", closed_at: null, events: [ev("OPENED", "CONFIRMED"), ev("INVALIDATED", "CONFIRMED")] };
assert.equal(isEnded(inv), true);
assert.deepEqual(outcome(inv), { status: "cancel", pips: null });
assert.deepEqual(updates({ state: "PENDING", tps_hit: 0, be: false, ended: false }, inv), ["🚫 #BTCUSD cancelled, entry not reached"]);
assert.deepEqual(updates({ state: "PENDING", tps_hit: 0, be: false, ended: false }, { ...lim, state: "ACTIVE", events: [ev("OPENED", "CONFIRMED"), ev("ACTIVATED", "CONFIRMED")] }), ["▶️ #BTCUSD entry reached, trade active"]);
assert.deepEqual(updates({ state: "PENDING", tps_hit: 0, be: false, ended: false }, { ...lim, state: "ACTIVE", events: [ev("OPENED", "CONFIRMED")] }), []);
assert.equal(allRow(inv, "kingfkg").status, "cancel");
console.log("tradeflow logic: all checks passed");
