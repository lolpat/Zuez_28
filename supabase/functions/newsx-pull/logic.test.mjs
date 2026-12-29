// node supabase/functions/newsx-pull/logic.test.mjs
import assert from "node:assert/strict";
import { fields, directionRow, signalRow, nextAt, eventViews, num, tidy } from "./logic.js";

const s = (x) => ({ stringValue: x });
const doc = (id, f) => ({ name: `projects/newsx-ai/databases/(default)/documents/events/${id}`, fields: f });

// Firestore values
assert.deepEqual(fields({ fields: { a: s("x"), b: { integerValue: "5" }, c: { doubleValue: 1.5 } } }), { a: "x", b: 5, c: 1.5 });

// direction
assert.deepEqual(directionRow({ direction: "sell", note: "M15 -H1 Sell Trend" }),
  { kind: "direction", side: "sell", status: "none", entry: null, tp: null, sl: null, title: "M15 – H1 Sell Trend", note: "" });
assert.equal(directionRow({ direction: "pending" }).side, "");
assert.equal(tidy("H1-H4 Buy"), "H1 – H4 Buy");

// signals
assert.equal(num("4,180.5"), 4180.5); assert.equal(num("4180-4185"), 4180); assert.equal(num(""), null);
const d = signalRow("intraday", { direction: "buy", entry: "4180", tp: "4200", sl: "4170", status: "hit_tp", note: "London", reason: "OB retest" });
assert.deepEqual(d, { kind: "intraday", side: "buy", status: "tp", entry: 4180, tp: 4200, sl: 4170, title: "", note: "London · OB retest" });
assert.equal(signalRow("intraday", { direction: "waiting_next", entry: "1" }).status, "none");
assert.equal(signalRow("intraday", { direction: "waiting_next", entry: "1" }).entry, null);
assert.equal(signalRow("swing", { direction: "sell", entry: "4300" }).status, "active");

// calendar: 7 Dec 2026 02:00 UTC
const now = Date.parse("2026-12-07T02:00:00Z");
assert.equal(new Date(nextAt("fomc", {}, now)).toISOString(), "2026-12-09T19:00:00.000Z");
assert.equal(new Date(nextAt("cpi", {}, now)).toISOString(), "2026-12-10T13:30:00.000Z");
assert.equal(new Date(nextAt("ppi", {}, now)).toISOString(), "2026-12-15T13:30:00.000Z");
assert.equal(new Date(nextAt("gdp", {}, now)).toISOString(), "2026-12-23T13:30:00.000Z");
assert.equal(new Date(nextAt("nfp", {}, now)).toISOString(), "2027-01-08T13:30:00.000Z");  // NewsX moves Jan 2027 to the 8th (New Year)
assert.equal(new Date(nextAt("cpi", { nextDate: "2026-12-11", nextTime: "21:30" }, now)).toISOString(), "2026-12-11T13:30:00.000Z");
assert.equal(new Date(nextAt("cpi", { nextDate: "2026-12-01", nextTime: "21:30" }, now)).toISOString(), "2026-12-10T13:30:00.000Z"); // past override ignored

const views = eventViews([
  doc("cpi", { bias: s("bear"), signal: s("buy") }),
  doc("ppi", { bias: s("bull"), signal: s("sell") }),
  doc("ism", { bias: s("pending"), signal: s("pending") }),
  doc("other", { bias: s("bull"), signal: s("sell") }),
], now);
assert.deepEqual(views.map((v) => [v.id, v.at, v.usd_bias, v.gold_bias]), [
  ["cpi", "2026-12-10T13:30:00.000Z", "bear", "buy"],
  ["ppi", "2026-12-15T13:30:00.000Z", "bull", "sell"],
]);
const nfp = eventViews([doc("nfp", { bias: s("bear"), signal: s("buy") })], now)[0];
assert.equal(nfp.insert, true);                               // rule-computed dates are copied too (mirror NewsX)
assert.equal(views[0].insert, true);
assert.equal(eventViews([doc("nfp", { bias: s("bear"), signal: s("buy"), nextDate: s("2027-01-08"), nextTime: s("21:30") })], now)[0].insert, true);
// NFP overrides: Jan 2027 is the 8th (New Year's Day is the first Friday), Oct 2027 the 8th
assert.equal(nextAt("nfp", {}, Date.parse("2026-12-29T18:00:00Z")), Date.parse("2027-01-08T13:30:00Z"));
assert.equal(nextAt("nfp", {}, Date.parse("2027-09-20T00:00:00Z")), Date.parse("2027-10-08T12:30:00Z"));
assert.equal(nextAt("ism", {}, Date.parse("2026-12-29T18:00:00Z")), Date.parse("2027-01-01T15:00:00Z"));
console.log("newsx-pull logic: all tests pass");

// history and reviews
import { historyRow, reviewOf, dayWindow } from "./logic.js";
const ts = (x) => ({ timestampValue: x });
const h = historyRow("swing", "abc", fields({ fields: { direction: s("sell"), entry: s("3928"), tp: s("3877"), sl: s("3970"), status: s("hit_tp"), pips: s("510"), postedAt: ts("2026-12-09T14:00:00Z") } }));
assert.deepEqual([h.nx_id, h.side, h.entry, h.tp, h.sl, h.pips, h.status, h.opened_at], ["swing:abc", "sell", 3928, 3877, 3970, 510, "tp", "2026-12-09T14:00:00.000Z"]);
assert.equal(historyRow("intraday", "x", { direction: "", postedAt: "2026-12-09T14:00:00Z" }), null);
const real = historyRow("intraday", "r", fields({ fields: { postedAt: ts("2026-12-10T04:00:00Z"), direction: s("sell"), pips: { integerValue: "400" }, status: s("hit_tp") } }));
assert.deepEqual([real.entry, real.pips, real.status, real.side], [null, 400, "tp", "sell"]);   // the shape NewsX really stores
assert.equal(historyRow("intraday", "y", { direction: "buy", entry: "4100", status: "be", postedAt: "2026-12-09T14:00:00Z" }).status, "closed");
const r = reviewOf(doc("cpi", { reviewDate: s("2026-12-10"), reviewOutcome: s("correct"), reviewText: s("Gold <b>rallied</b>") }));
assert.deepEqual([r.result, r.note, r.day], ["win", "Gold rallied", "2026-12-10"]);
assert.equal(reviewOf(doc("cpi", { reviewDate: s("2026-12-10") })), null);
assert.deepEqual(dayWindow("2026-12-10"), ["2026-12-09T16:00:00.000Z", "2026-12-10T16:00:00.000Z"]);
console.log("newsx-pull history: all tests pass");
