// Signal results: one tab per signal room, every figure computed from the room's trade log
// in js/signals-data.js. No numbers are typed in by hand.
(function (root) {
  // Signal days are Thai calendar days (GMT+7), the same day the leaderboard uses.
  const sigDay = (t) => new Date(+new Date(t) + 7 * 3600e3).toISOString().slice(0, 10);
  const sigMonday = (day) => { const d = new Date(day + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() - ((d.getUTCDay() + 6) % 7)); return d.toISOString().slice(0, 10); };
  root.OTM_SIGDAY = { sigDay, sigMonday };
  const cfg = root.OTM_CONFIG || {};
  const live = !!(cfg.SUPABASE_URL && cfg.SUPABASE_ANON_KEY);
  const t = (k, v) => root.OTMI18n.t(k, v);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const num = (v, d = 0) => Number(v).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  const sgn = (v, d = 0) => (v > 0 ? "+" : v < 0 ? "−" : "") + num(Math.abs(v), d);
  const nb = (d) => String(d).replace(/-/g, "\u2011"); // keep dates on one line
  const usd = (v) => (v >= 0 ? "+$" : "−$") + num(Math.abs(v));
  // closed signals from the bot with their prices (entry, SL), used by the day / week / month lists
  let liveRows = root.OTM_SIGNALS_LIVE || [];

  // ---------------------------------------------------------------- sample data (demo preview only)
  function sample(room, k) {
    let s = 7919 + k * 101;
    const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
    const shape = [
      { n: 70, win: 0.7, tp: [180, 520], sl: [90, 220] },
      { n: 160, win: 0.74, tp: [25, 90], sl: [30, 70] },
      { n: 60, win: 0.45, tp: [300, 900], sl: [80, 160] },
      { n: 80, win: 0.62, tp: [120, 600], sl: [80, 300] }
    ][k];
    const syms = Object.keys(room.pipValue || { XAUUSD: 10 });
    const out = [], now = new Date();
    for (let i = 0; i < shape.n; i++) {
      const d = new Date(now.getTime() - (1 + rnd() * 58) * 864e5);
      const w = rnd() < shape.win, r = w ? shape.tp : shape.sl;
      const pips = Math.round(r[0] + rnd() * (r[1] - r[0])) * (w ? 1 : -1);
      out.push([d.toISOString().slice(0, 10), syms[Math.floor(rnd() * syms.length)], rnd() < 0.55 ? "buy" : "sell", pips]);
    }
    return out;
  }

  // ---------------------------------------------------------------- the numbers
  function compute(room, deduct) {
    const tr = room.trades.slice().sort((a, b) => a[0].localeCompare(b[0]));
    const wins = tr.filter((x) => x[3] > 0), losses = tr.filter((x) => x[3] < 0);
    const gw = wins.reduce((s, x) => s + x[3], 0), gl = -losses.reduce((s, x) => s + x[3], 0);
    const total = gw - gl;
    // streaks and average run lengths
    let best = 0, worst = 0, run = 0, sign = 0; const winRuns = [], lossRuns = [];
    const close = () => { if (sign > 0) winRuns.push(run); else if (sign < 0) lossRuns.push(run); };
    for (const x of tr) {
      const sg = x[3] > 0 ? 1 : x[3] < 0 ? -1 : 0;
      if (!sg) continue;
      if (sg === sign) run++; else { close(); sign = sg; run = 1; }
      if (sg > 0) best = Math.max(best, run); else worst = Math.max(worst, run);
    }
    close();
    const avg = (a) => (a.length ? a.reduce((s, v) => s + v, 0) / a.length : 0);
    // best day
    const byDay = new Map(); tr.forEach((x) => byDay.set(x[0], (byDay.get(x[0]) || 0) + x[3]));
    let bestDay = null; for (const [d, v] of byDay) if (!bestDay || v > bestDay[1]) bestDay = [d, v];
    // months
    const byMonth = new Map();
    for (const x of tr) {
      const m = x[0].slice(0, 7), g = byMonth.get(m) || { m, n: 0, w: 0, l: 0, pips: 0, r: 0, rn: 0 };
      g.n++; g.pips += x[3]; if (x[3] > 0) g.w++; else if (x[3] < 0) g.l++;
      if (x[4] > 0) { g.r += x[3] / x[4]; g.rn++; }
      byMonth.set(m, g);
    }
    // money if you had followed every signal at a fixed lot, after the spread/commission deduction
    const pv = room.pipValue || {};
    const dollars1 = tr.reduce((s, x) => s + x[3] * (pv[x[1]] ?? 10), 0) * (1 - deduct);
    // reward to risk: R = pips / risk (risk = entry to SL); only trades whose signal had a usable entry and SL
    const R = tr.filter((x) => x[4] > 0).map((x) => x[3] / x[4]), RW = R.filter((v) => v > 0);
    const rr = R.length ? { n: R.length, total: R.reduce((a, v) => a + v, 0), avg: R.reduce((a, v) => a + v, 0) / R.length,
      win: RW.length ? RW.reduce((a, v) => a + v, 0) / RW.length : 0, best: Math.max(...R) } : null;
    return {
      rr,
      n: tr.length, w: wins.length, l: losses.length, wr: tr.length ? (wins.length / tr.length) * 100 : 0,
      pf: gl ? gw / gl : (gw ? Infinity : 0), total, best, worst, avgW: avg(winRuns), avgL: avg(lossRuns),
      bestDay, months: [...byMonth.values()].sort((a, b) => b.m.localeCompare(a.m)),
      lots: [0.01, 0.1, 0.5, 1].map((lot) => [lot, dollars1 * lot]),
      from: tr.length ? tr[0][0] : null, to: tr.length ? tr[tr.length - 1][0] : null
    };
  }

  // rooms recorded per day from the weekly summaries: [date, pips won, pips lost, stop losses, signals]
  function computeDays(room, deduct) {
    const ds = room.days.slice().sort((a, b) => a[0].localeCompare(b[0]));
    const won = ds.reduce((s, d) => s + d[1], 0), lost = ds.reduce((s, d) => s + d[2], 0), net = won - lost;
    const sls = ds.reduce((s, d) => s + d[3], 0);
    const green = ds.filter((d) => d[1] - d[2] > 0).length;
    const withSig = ds.filter((d) => d[4] != null), signals = withSig.reduce((s, d) => s + d[4], 0);
    // weeks, keyed by their Monday
    const monday = (iso) => { const d = new Date(iso + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() - ((d.getUTCDay() + 6) % 7)); return d.toISOString().slice(0, 10); };
    const weeks = new Map();
    for (const d of ds) { const k = monday(d[0]), g = weeks.get(k) || { k, net: 0, sl: 0 }; g.net += d[1] - d[2]; g.sl += d[3]; weeks.set(k, g); }
    const wl = [...weeks.values()].sort((a, b) => a.k.localeCompare(b.k));
    let run = 0, noSl = 0; for (const w of wl) { run = w.sl ? 0 : run + 1; noSl = Math.max(noSl, run); }
    let dRun = 0, dBest = 0; for (const d of ds) { dRun = d[1] - d[2] > 0 ? dRun + 1 : 0; dBest = Math.max(dBest, dRun); }
    const bestWeek = wl.reduce((a, b) => (!a || b.net > a.net ? b : a), null);
    const bestDay = ds.reduce((a, d) => (!a || d[1] - d[2] > a[1] ? [d[0], d[1] - d[2]] : a), null);
    const byMonth = new Map();
    for (const d of ds) {
      const m = d[0].slice(0, 7), g = byMonth.get(m) || { m, days: 0, won: 0, lost: 0, sl: 0, weeks: new Set() };
      g.days++; g.won += d[1]; g.lost += d[2]; g.sl += d[3]; g.weeks.add(monday(d[0])); byMonth.set(m, g);
    }
    const pv = (room.pipValue && Object.values(room.pipValue)[0]) || 10;
    return {
      days: ds.length, weeks: wl.length, won, lost, net, sls, green, pf: lost ? won / lost : Infinity,
      signals, sigDays: withSig.length, noSl, dBest, bestWeek, bestDay, avgWeek: wl.length ? net / wl.length : 0,
      months: [...byMonth.values()].map((g) => ({ ...g, pips: g.won - g.lost, weeks: g.weeks.size })).sort((a, b) => b.m.localeCompare(a.m)),
      lots: [0.01, 0.1, 0.5, 1].map((lot) => [lot, net * pv * lot * (1 - deduct)]),
      from: ds.length ? ds[0][0] : null, to: ds.length ? ds[ds.length - 1][0] : null
    };
  }

  // ---------------------------------------------------------------- room badges (drawn, no images)
  function badge(room) {
    if (room.all) return `<svg class="sig-medal sig-medal--all" viewBox="0 0 48 40" width="40" height="34" aria-hidden="true">
      ${[["#5a2e14", "#b06a3b", "#f0b38a", 34], ["#5c6069", "#b4b8c1", "#eef0f4", 14], ["#6e4f12", "#c89f3a", "#f6e4a6", 24]].map(([a, b, c, x], i) => `
      <defs><radialGradient id="sga${i}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="${c}"/><stop offset=".6" stop-color="${b}"/><stop offset="1" stop-color="${a}"/></radialGradient></defs>
      <circle cx="${x}" cy="${i === 2 ? 18 : 24}" r="${i === 2 ? 13 : 11}" fill="url(#sga${i})" stroke="${a}"/>`).join("")}
    </svg>`;
    if (room.hype) return `<span class="sig-hype">HYPE</span>`;
    const pal = { 1: ["#6e4f12", "#c89f3a", "#f6e4a6"], 2: ["#5c6069", "#b4b8c1", "#eef0f4"], 3: ["#5a2e14", "#b06a3b", "#f0b38a"] }[room.medal] || ["#555", "#999", "#ddd"];
    const id = "sgm" + room.id;
    return `<svg class="sig-medal" viewBox="0 0 40 46" width="34" height="40" aria-hidden="true">
      <defs><radialGradient id="${id}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="${pal[2]}"/><stop offset=".6" stop-color="${pal[1]}"/><stop offset="1" stop-color="${pal[0]}"/></radialGradient></defs>
      <path d="M12 0h7l-3 14h-7zM28 0h-7l3 14h7z" style="fill:var(--accent-2)" opacity=".85"/>
      <circle cx="20" cy="28" r="15" fill="url(#${id})" stroke="${pal[0]}"/>
      <circle cx="20" cy="28" r="10.5" fill="none" stroke="${pal[2]}" stroke-opacity=".6"/>
      <text x="20" y="33" text-anchor="middle" fill="#2a1a08" style="font:700 14px var(--font-head)">${room.medal}</text>
    </svg>${room.flash ? `<span class="sig-flash" aria-hidden="true"><svg viewBox="0 0 24 24" width="13" height="13" fill="currentColor"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg></span>` : ""}`;
  }

  // ---------------------------------------------------------------- page
  function render(el, opts = {}) {
    if (!el) return;
    const D = root.OTM_SIGNALS || { rooms: [] };
    const hasData = (r) => (r.trades && r.trades.length) || (r.days && r.days.length);
    // the room history, plus the bot's closed results after it (a saved copy first, then the fresh ones when connected)
    const build = (rows) => { const rs = D.rooms.map((r, k) => hasData(r) ? { ...r, real: true } : { ...r, real: false, trades: live ? [] : sample(r, k) }); mergeLive(rs, rows); return rs; };
    let rooms = build(liveRows);
    // cur = -1 is every room together, the default unless a room was asked for
    let cur = opts.room && opts.room !== "all" ? Math.max(0, rooms.findIndex((r) => r.id === opts.room)) : -1;
    const ALL = () => ({ id: "all", all: true, real: true, name: t("sig.all.name"), source: [...new Set(realRooms().flatMap((r) => Object.keys(r.pipValue || {})))].join(", ") });
    const curRoom = () => (cur < 0 ? ALL() : rooms[cur]);
    const realRooms = () => rooms.filter((r) => r.real);
    // period filter (signal days are Thai days, GMT+7, like the leaderboard; weeks start on Monday)
    let per = opts.per || "all";
    let dayPick = "", monthPick = opts.month || "";
    const periodFrom = (p) => {
      if (p === "all") return "";
      const today = sigDay(Date.now());
      if (p === "day") return dayPick || today;
      if (p === "month") return (monthPick || today.slice(0, 7)) + "-01";
      return sigMonday(today);
    };
    const periodTo = (p) => (p === "day" ? dayPick : p === "month" && monthPick ? monthPick + "-31" : "9999");
    const inPer = (r) => { const f = periodFrom(per); return f ? { ...r, trades: (r.trades || []).filter((x) => x[0] >= f), days: r.days ? r.days.filter((x) => x[0] >= f) : r.days } : r; };
    const perSeg = () => `<div class="sig-per"><div class="seg seg--sm" role="group" aria-label="${esc(t("sig.per"))}">${["all", "day", "week", "month"].map((k) => `<button type="button" data-per="${k}" aria-pressed="${per === k}">${t("sig.per." + k)}</button>`).join("")}</div></div>`;
    const perNone = () => `<p class="sig-soon">${t("sig.per.none")}</p>`;
    const months = (m) => new Date(m + "-15T12:00:00").toLocaleDateString(root.OTMI18n.lang === "th" ? "th-TH" : "en-GB", { month: "long", year: "numeric" });
    const mgo = (m) => `<button type="button" class="sig-mgo" data-mgo="${m}">${months(m)}</button>`;
    // one card under the room's numbers: what the numbers above don't already say, then the "if you had followed" money
    const stat = (label, value, cls = "", sub = "") => ({ label, value, cls, sub });
    const shortD = (d) => new Date(d + "T12:00:00Z").toLocaleDateString(root.OTMI18n.lang === "th" ? "th-TH" : "en-GB", { day: "numeric", month: "short", year: "2-digit", timeZone: "UTC" });
    const tradeStats = (s) => [
      stat(t("sig.pips"), sgn(s.total), s.total >= 0 ? "up" : "down"),
      ...(s.rr ? [stat(t("sig.rr.total"), sgn(s.rr.total, 1) + "R", "gold"), stat(t("sig.rr.win"), "1:" + num(s.rr.win, 1), "gold")] : []),
      stat(t("sig.winStreak"), s.best, "gold"), stat(t("sig.lossStreak"), s.worst),
      ...(s.bestDay ? [stat(t("sig.bestDayL"), sgn(s.bestDay[1]), "up", shortD(s.bestDay[0]))] : [])].concat([{ lots: s.lots }]);
    const daysStats = (s) => [
      stat(t("sig.d.won"), sgn(s.won), "up"), stat(t("sig.d.lost"), s.lost ? sgn(-s.lost) : "0", "down"),
      stat(t("sig.d.avgWeek"), sgn(s.avgWeek)), ...(s.bestWeek ? [stat(t("sig.d.bestWeek"), sgn(s.bestWeek.net), "up")] : []),
      stat(t("sig.d.noSl"), s.noSl, "gold"), ...(s.bestDay ? [stat(t("sig.bestDayL"), sgn(s.bestDay[1]), "up", shortD(s.bestDay[0]))] : [])].concat([{ lots: s.lots }]);
    const summary = (list) => { const lots = list.pop().lots, D = root.OTM_SIGNALS || {};
      return `<section class="card sig-sum">
        <dl class="sig-stats">${list.map((x) => `<div><dt>${x.label}</dt><dd class="${x.cls}">${x.value}${x.sub ? `<small>${x.sub}</small>` : ""}</dd></div>`).join("")}</dl>
        <div class="sig-follow"><h4>${t("sig.benefit")} <small>${t("sig.benefit.d", { p: num((D.deduct ?? 0.15) * 100) })}</small></h4>
          <ul>${lots.map(([lot, v]) => `<li><span>${lot} lot</span><b class="${v >= 0 ? "up" : "down"}">${usd(v)}</b></li>`).join("")}</ul></div></section>`; };
    const draw = () => {
      const r0 = curRoom();
      if (per !== "all") return drawList(r0);
      if (r0.all) return drawAll();
      if (r0.days && r0.days.length) return drawDays(inPer(r0));
      const r = inPer(r0), isSample = !r.real && !live;
      const s = compute(r, D.deduct ?? 0.15);
      const bars = s.months.slice().reverse();
      el.innerHTML = `
        ${tabs()}
        ${perSeg()}
        ${isSample ? `<div class="sig-sample"><b>${t("sig.sample.t")}</b> ${t("sig.sample.d")}</div>` : ""}
        <div class="sig-head card">
          <span class="sig-head__b">${badge(r)}</span>
          <div><h3>${esc(r.name)}</h3><small>${t("sig.source", { s: esc(r.source || "") })}${s.from ? ` · ${t("sig.range", { a: shortD(s.from), b: shortD(s.to) })}` : ""}</small></div>
          ${isSample ? `<span class="sig-pill">${t("sig.sample.pill")}</span>` : ""}
        </div>
        ${s.n ? `
        <div class="sig-kpis">
          <div><b>${s.n}</b><span>${t("sig.k.trades")}</span></div>
          <div><b class="gold">${num(s.wr, 0)}%</b><span>${t("sig.k.wr")}</span></div>
          <div><b class="gold">${s.w}</b><span>${t("sig.k.tp")}</span></div>
          <div><b>${s.l}</b><span>${t("sig.k.sl")}</span></div>
          <div><b class="gold">${s.pf === Infinity ? "∞" : num(s.pf, 2)}</b><span>${t("sig.k.pf")}</span></div>
        </div>
        ${summary(tradeStats(s))}
        <div class="sig-row2">
          <section class="card sig-card"><h4>${t("sig.monthly")}</h4>
            <div class="table-wrap"><table class="table sig-mtab"><thead><tr><th>${t("sig.col.month")}</th><th class="r">${t("sig.col.trades")}</th><th class="r">Win%</th><th class="r">TP</th><th class="r">SL</th>${s.rr ? `<th class="r">R</th>` : ""}<th class="r">Pips</th></tr></thead>
            <tbody>${s.months.map((g) => `<tr><td>${mgo(g.m)}</td><td class="r">${g.n}</td><td class="r gold">${num((g.w / g.n) * 100, 0)}%</td><td class="r">${g.w}</td><td class="r">${g.l}</td>${s.rr ? `<td class="r">${g.rn ? sgn(g.r, 1) : "–"}</td>` : ""}<td class="r ${g.pips >= 0 ? "up" : "down"}">${sgn(g.pips)}</td></tr>`).join("")}</tbody></table></div></section>
          <section class="card sig-card"><h4>${t("sig.byMonth")}</h4>
            ${root.OTMCharts ? root.OTMCharts.bars(bars.map((g) => ({ label: bars.length > 7 ? new Date(g.m + "-15T12:00:00").toLocaleDateString(root.OTMI18n.lang === "th" ? "th-TH" : "en-GB", { month: "short" }) : months(g.m).replace(/\s*\d{4}$/, ""), value: g.pips, sub: bars.length > 7 ? "" : String(g.m.slice(0, 4)) })), { fmt: (x) => sgn(x) + " pips", short: (x) => (Math.abs(x) >= 1000 ? sgn(x / 1000, 1) + "k" : sgn(x)), label: t("sig.byMonth"), w: 420, h: 230 }) : ""}</section>
        </div>` : per !== "all" && (r0.trades || []).length ? perNone() : `<p class="sig-soon">${t("sig.soon")}</p>`}
        ${r.real && (r.unresolved || r.cancelled) ? `<p class="sig-note">${t("sig.unres", { n: r.unresolved || 0, c: r.cancelled || 0 })}</p>` : ""}
        <p class="sig-note">${t("sig.note")}</p>`;
      wire();
    };
    // the room name and its numbers share one compact card
    const combineTop = () => {
      const h = el.querySelector(".sig-head"), k = h && h.nextElementSibling;
      if (!h || !k || !k.classList.contains("sig-kpis")) return;
      const box = document.createElement("div"); box.className = "card sig-top";
      h.classList.remove("card"); h.replaceWith(box); box.append(h, k);
    };
    const wire = () => {
      combineTop();
      if (opts.onRoom) opts.onRoom(curRoom().id, periodFrom(per), periodTo(per));
      el.querySelectorAll("[data-room]").forEach((b) => b.addEventListener("click", () => { cur = +b.dataset.room; draw(); }));
      el.querySelectorAll("[data-per]").forEach((b) => b.addEventListener("click", () => { per = b.dataset.per; if (per !== "day") dayPick = ""; draw(); }));
      el.querySelectorAll("[data-day]").forEach((b) => b.addEventListener("click", () => { dayPick = b.dataset.day; draw(); }));
      // pick a month: the arrows, the list, or a month in the monthly table
      el.querySelectorAll("[data-month]").forEach((b) => b.addEventListener("click", () => { monthPick = b.dataset.month; draw(); }));
      el.querySelectorAll("[data-mgo]").forEach((b) => b.addEventListener("click", () => { per = "month"; monthPick = b.dataset.mgo; draw(); el.scrollIntoView({ behavior: "smooth", block: "start" }); }));
      el.querySelectorAll("[data-pop]").forEach((b) => b.addEventListener("click", () => openPop(b.dataset.pop)));
      el.querySelectorAll("[data-more]").forEach((b) => b.addEventListener("click", () => {
        const list = b.parentElement, on = !list.classList.contains("is-all");
        list.classList.toggle("is-all", on); b.setAttribute("aria-expanded", String(on));
        if (!on) list.scrollIntoView({ block: "nearest" });
      }));
      const ms = el.querySelector(".sig-month__pick"); if (ms) ms.addEventListener("change", () => { monthPick = ms.value; draw(); });
    };

    // ---- day / week / month: how many signals and each one with its prices
    const L = () => (root.OTMI18n.lang === "th" ? "th-TH" : "en-GB");
    const dayName = (d, short) => new Date(d + "T12:00:00Z").toLocaleDateString(L(), { weekday: "short", day: "numeric", month: "short", ...(short ? {} : { year: "numeric" }), timeZone: "UTC" });
    const hhmm = (iso) => new Date(iso).toLocaleTimeString(L(), { hour: "2-digit", minute: "2-digit" });
    const px = (v) => (v == null ? "–" : num(v, Number(v) % 1 ? 2 : 0).replace(/(\.\d)0$/, "$1"));
    // every signal of a room: [{ d, at, side, symbol, pips, risk, entry, entry2, sl }] or day summaries { d, sum: true, pips, n, sl }
    const itemsOf = (r) => {
      if (r.all) return realRooms().flatMap((rm) => itemsOf(rm).map((x) => ({ ...x, room: rm, risk: rm.days && rm.days.length ? null : x.risk })))
        .sort((a, b) => (a.d + (a.at || "")).localeCompare(b.d + (b.at || "")));
      const mine = liveRows.filter((x) => x.room === r.id && x.pips != null);
      const liveDays = new Set(mine.map((x) => sigDay(x.opened_at)));
      const used = new Set();
      const fromLive = (x) => ({ d: sigDay(x.opened_at), at: x.opened_at, side: x.side, symbol: x.symbol, pips: Number(x.pips), risk: x.risk == null ? null : Number(x.risk),
        entry: x.entry, entry2: x.entry2, sl: x.sl });
      const out = [];
      if (r.days && r.days.length) {
        for (const g of r.days) if (!liveDays.has(g[0])) out.push({ d: g[0], sum: true, pips: g[1] - g[2], n: g[4], sl: g[3] });
        for (const x of mine) out.push(fromLive(x));
      } else {
        for (const x of r.trades || []) {
          // attach prices from the bot: same opening time, or the same day, side and result
          const m = mine.find((y, i) => !used.has(i) && (x[5] ? y.opened_at === x[5] : sigDay(y.opened_at) === x[0] && y.side === x[2] && Math.round(y.pips) === Math.round(x[3])));
          if (m) used.add(mine.indexOf(m));
          out.push(m ? fromLive(m) : { d: x[0], at: x[5] || "", side: x[2], symbol: x[1], pips: x[3], risk: x[4] ?? null });
        }
      }
      return out.sort((a, b) => (a.d + (a.at || "")).localeCompare(b.d + (b.at || "")));
    };
    // ---- week / month: one fold per day (latest open), and for a month a calendar above it
    const thead = (showR, time) => `<thead><tr><th>${t(time ? "sig.l.time" : "sig.l.when")}</th><th>${t("sig.l.side")}</th><th class="r">${t("sig.l.entry")}</th><th class="r">${showR ? "Pips · R" : "Pips"}</th></tr></thead>`;
    const byDayOf = (rows) => { const m = new Map(); for (const x of rows) { if (!m.has(x.d)) m.set(x.d, []); m.get(x.d).push(x); } return new Map([...m.entries()].sort((a, b) => b[0].localeCompare(a[0]))); };
    const dayStat = (xs) => ({ n: xs.reduce((a, x) => a + (x.sum ? x.n || 0 : 1), 0), nU: xs.some((x) => x.sum && x.n == null), w: xs.filter((x) => !x.sum && x.pips > 0).length,
      l: xs.reduce((a, x) => a + (x.sum ? x.sl : x.pips < 0 ? 1 : 0), 0), net: xs.reduce((a, x) => a + x.pips, 0) });
    const dayLine = (s) => (s.nU ? t("sig.l.sumNoN", { sl: s.l }) : `${t(s.n === 1 ? "sig.g.n1" : "sig.g.n", { n: s.n })} · TP ${s.w} · SL ${s.l}`);
    const SHOW_DAYS = 7;
    const dayFolds = (rows) => { const days = [...byDayOf(rows)]; return `<div class="sig-dg-list">${days.map(([d, xs], i) => { const s = dayStat(xs);
      return `<button type="button" class="sig-dg${i >= SHOW_DAYS ? " is-more" : ""}" data-pop="${d}"><span class="sig-dg__d">${dayName(d, true)}</span><span class="sig-dg__m">${dayLine(s)}</span>
        <b class="sig-dg__p ${s.net >= 0 ? "up" : "down"}">${sgn(s.net)}</b><i class="sig-dg__chev" aria-hidden="true"></i></button>`; }).join("")}
      ${days.length > SHOW_DAYS ? `<button type="button" class="sig-more" data-more aria-expanded="false"><span>${t("sig.g.more", { n: days.length - SHOW_DAYS })}</span><span>${t("sig.g.less")}</span><i class="sig-more__chev" aria-hidden="true"></i></button>` : ""}</div>`; };
    // ---- a day's signals in a popup (a sheet from the bottom on phones), closed with the X, the backdrop or Esc
    let pop = { days: new Map(), row: null, showR: false };
    const openPop = (d) => {
      const dlg = el.querySelector(".sig-pop"), xs = pop.days.get(d); if (!dlg || !xs) return;
      const keys = [...pop.days.keys()], i = keys.indexOf(d), newer = keys[i - 1], older = keys[i + 1], s = dayStat(xs);
      dlg.innerHTML = `<div class="sig-pop__head">
          <button type="button" class="sig-pop__nav" ${older ? `data-pop-go="${older}"` : "disabled"} aria-label="${esc(t("sig.l.prev"))}">‹</button>
          <div class="sig-pop__t"><b id="sig-pop-title">${dayName(d)}</b><small>${dayLine(s)}</small></div>
          <button type="button" class="sig-pop__nav" ${newer ? `data-pop-go="${newer}"` : "disabled"} aria-label="${esc(t("sig.l.next"))}">›</button>
          <button type="button" class="sig-pop__x" data-pop-x aria-label="${esc(t("sig.pop.close"))}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>
        <div class="sig-pop__sum"><span>${t("sig.pips")}</span><b class="${s.net >= 0 ? "up" : "down"}">${sgn(s.net)}</b></div>
        <div class="sig-pop__body">${xs.every((x) => x.sum) ? `<p class="muted sig-pop__note">${t("sig.pop.sumOnly")}</p>`
          : `<div class="table-wrap"><table class="table sig-ltab">${thead(pop.showR, true)}<tbody>${xs.slice().reverse().map((x) => pop.row(x, true)).join("")}</tbody></table></div>`}</div>`;
      dlg.setAttribute("aria-labelledby", "sig-pop-title");
      el.querySelectorAll(".sig-cal__c[data-pop]").forEach((c) => c.classList.toggle("is-sel", c.dataset.pop === d));
      dlg.querySelectorAll("[data-pop-go]").forEach((b) => b.addEventListener("click", () => openPop(b.dataset.popGo)));
      dlg.querySelector("[data-pop-x]").addEventListener("click", () => dlg.close());
      if (!dlg.open) { dlg.showModal(); document.documentElement.classList.add("sig-pop-open"); }
      dlg.querySelector("[data-pop-x]").focus({ preventScroll: true });
    };
    const popShell = () => `<dialog class="sig-pop"></dialog>`;
    const wirePop = () => {
      const dlg = el.querySelector(".sig-pop"); if (!dlg) return;
      dlg.addEventListener("close", () => document.documentElement.classList.remove("sig-pop-open"));
      dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });   // a tap on the backdrop
    };
    const kfmt = (v) => (Math.abs(v) >= 1000 ? sgn(v / 1000, 1) + "k" : sgn(v));
    const calendar = (rows) => {
      const gs = byDayOf(rows), m = monthPick, y = +m.slice(0, 4), mo = +m.slice(5, 7);
      const lead = (new Date(Date.UTC(y, mo - 1, 1)).getUTCDay() + 6) % 7, nd = new Date(Date.UTC(y, mo, 0)).getUTCDate();
      const wd = [0, 1, 2, 3, 4, 5, 6].map((i) => new Date(Date.UTC(2024, 0, 1 + i, 12)).toLocaleDateString(L(), { weekday: root.OTMI18n.lang === "th" ? "narrow" : "short", timeZone: "UTC" }));
      let cells = "";
      for (let i = 0; i < lead; i++) cells += `<span class="sig-cal__c sig-cal__c--pad" aria-hidden="true"></span>`;
      for (let d = 1; d <= nd; d++) {
        const k = m + "-" + String(d).padStart(2, "0"), xs = gs.get(k);
        if (!xs) { cells += `<span class="sig-cal__c sig-cal__c--off"><i>${d}</i></span>`; continue; }
        const s = dayStat(xs);
        cells += `<button type="button" class="sig-cal__c ${s.net >= 0 ? "is-up" : "is-down"}" data-pop="${k}" aria-label="${esc(dayName(k) + ": " + sgn(s.net) + " pips")}">
          <i>${d}</i><b>${kfmt(s.net)}</b><small>${s.nU ? "&nbsp;" : t("sig.cal.n", { n: s.n })}</small></button>`;
      }
      return `<section class="card sig-card sig-cal"><h4>${t("sig.cal.title")}</h4>
        <div class="sig-cal__w" aria-hidden="true">${wd.map((x) => `<span>${x}</span>`).join("")}</div><div class="sig-cal__g">${cells}</div></section>`;
    };
    const drawList = (r) => {
      const all = itemsOf(r), dates = [...new Set(all.map((x) => x.d))].sort();
      const today = sigDay(Date.now());
      if (per === "day" && !dayPick) dayPick = dates.includes(today) || !dates.length ? today : dates[dates.length - 1];
      // months that have signals, newest last; the current month is always offered
      const mList = [...new Set([...dates.map((d) => d.slice(0, 7)), today.slice(0, 7)])].sort();
      if (per === "month" && (!monthPick || !mList.includes(monthPick))) monthPick = dates.some((d) => d.startsWith(today.slice(0, 7))) || !dates.length ? today.slice(0, 7) : dates[dates.length - 1].slice(0, 7);
      const from = periodFrom(per), to = periodTo(per);
      const rows = all.filter((x) => x.d >= from && x.d <= to);
      const showR = r.all ? rows.some((x) => x.risk > 0) : !(r.days && r.days.length);
      const tag = (x) => (r.all && x.room ? `<small class="sig-l__room">${esc(x.room.name)}</small>` : "");
      const n = rows.reduce((a, x) => a + (x.sum ? x.n || 0 : 1), 0), nUnknown = rows.some((x) => x.sum && x.n == null);
      const w = rows.filter((x) => !x.sum && x.pips > 0).length, l = rows.reduce((a, x) => a + (x.sum ? x.sl : x.pips < 0 ? 1 : 0), 0);
      const net = rows.reduce((a, x) => a + x.pips, 0);
      const rs = rows.filter((x) => !x.sum && x.risk > 0), R = rs.reduce((a, x) => a + x.pips / x.risk, 0);
      const prev = per === "day" ? dates.filter((d) => d < dayPick).pop() : null, next = per === "day" ? dates.find((d) => d > dayPick) : null;
      const nav = per === "day" ? `<div class="sig-day">
          <button type="button" class="sig-day__b" ${prev ? `data-day="${prev}"` : "disabled"} aria-label="${esc(t("sig.l.prev"))}">‹</button>
          <b>${dayName(dayPick)}${dayPick === today ? ` · ${t("sig.per.day")}` : ""}</b>
          <button type="button" class="sig-day__b" ${next ? `data-day="${next}"` : "disabled"} aria-label="${esc(t("sig.l.next"))}">›</button></div>`
        : per === "month" ? (() => { const i = mList.indexOf(monthPick), pm = mList[i - 1], nm = mList[i + 1];
          return `<div class="sig-day sig-month">
          <button type="button" class="sig-day__b" ${pm ? `data-month="${pm}"` : "disabled"} aria-label="${esc(t("sig.m.prev"))}">‹</button>
          <label class="sig-month__wrap"><span class="sr-only">${t("sig.m.pick")}</span><select class="sig-month__pick">${mList.slice().reverse().map((m) => `<option value="${m}"${m === monthPick ? " selected" : ""}>${months(m)}${m === today.slice(0, 7) ? ` · ${t("sig.m.now")}` : ""}</option>`).join("")}</select></label>
          <button type="button" class="sig-day__b" ${nm ? `data-month="${nm}"` : "disabled"} aria-label="${esc(t("sig.m.next"))}">›</button></div>`; })() : "";
      const row = (x, nd) => x.sum
        ? `<tr><td>${per === "day" || nd ? "–" : dayName(x.d, true)}</td><td colspan="2" class="muted">${x.n == null ? t("sig.l.sumNoN", { sl: x.sl }) : t("sig.l.sum", { n: x.n })}${tag(x)}</td><td class="r ${x.pips >= 0 ? "up" : "down"}"><b>${sgn(x.pips)}</b></td></tr>`
        : `<tr><td>${per === "day" || nd ? "" : `<span class="sig-l__d">${dayName(x.d, true)}</span> `}${x.at ? hhmm(x.at) : ""}</td>
            <td><span class="sig-side sig-side--${x.side}">${(x.side || "").toUpperCase()}</span>${(x.room || r).id === "hype" && x.symbol ? ` <small>${esc(x.symbol)}</small>` : ""}${tag(x)}</td>
            <td class="r">${x.entry == null ? (x.sl != null ? t("sig.l.market") : "–") : px(x.entry) + (x.entry2 != null && Number(x.entry2) !== Number(x.entry) ? "–" + px(x.entry2) : "")}${x.sl != null ? `<small class="sig-l__sl">SL ${px(x.sl)}</small>` : ""}</td>
            <td class="r ${x.pips >= 0 ? "up" : "down"}"><b>${sgn(x.pips)}</b>${showR && x.risk > 0 ? `<small class="sig-l__r">${sgn(x.pips / x.risk, 1)}R</small>` : ""}</td></tr>`;
      el.innerHTML = `
        ${tabs()}
        ${perSeg()}
        ${nav}
        <div class="sig-head card">
          <span class="sig-head__b">${badge(r)}</span>
          <div><h3>${esc(r.name)}</h3><small>${t("sig.source", { s: esc(r.source || "") })}</small></div>
        </div>
        ${rows.length ? `
        <div class="sig-kpis">
          <div><b>${nUnknown ? "–" : n}</b><span>${t("sig.l.n")}</span></div>
          <div><b class="gold">${w || (rows.some((x) => x.sum) ? "–" : 0)}</b><span>${t("sig.k.tp")}</span></div>
          <div><b>${l}</b><span>${t("sig.k.sl")}</span></div>
          <div><b class="${net >= 0 ? "gold" : ""}">${sgn(net)}</b><span>${t("sig.pips")}</span></div>
          ${showR && rs.length ? `<div><b class="gold">${sgn(R, 1)}R</b><span>${t("sig.rr")}</span></div>` : ""}
        </div>
        ${per === "month" ? calendar(rows) : ""}
        <section class="card sig-card sig-l">
          <h4>${nUnknown ? t("sig.l.titleDays", { n: rows.length }) : t("sig.l.title", { n })}</h4>
          ${per === "day" ? `<div class="table-wrap"><table class="table sig-ltab">${thead(showR, true)}<tbody>${rows.slice().reverse().map((x) => row(x)).join("")}</tbody></table></div>`
            : dayFolds(rows)}
        </section>${per === "day" ? "" : popShell()}` : perNone()}
        <p class="sig-note">${t("sig.l.note")}</p>`;
      pop = { days: byDayOf(rows), row, showR };
      document.documentElement.classList.remove("sig-pop-open");
      wirePop();
      wire();
    };
    const tabs = () => `<div class="sig-tabs sig-tabs--all" role="tablist" aria-label="${esc(t("sig.rooms"))}">
          <button type="button" role="tab" class="sig-tab sig-tab--all ${cur < 0 ? "is-on" : ""}" aria-selected="${cur < 0}" data-room="-1">
            <span class="sig-tab__b">${badge({ all: true })}</span><span>${t("sig.all.name")}</span></button>${rooms.map((x, i) => `
          <button type="button" role="tab" class="sig-tab ${i === cur ? "is-on" : ""}" aria-selected="${i === cur}" data-room="${i}">
            <span class="sig-tab__b">${badge(x)}</span><span>${esc(x.name)}</span></button>`).join("")}</div>`;
    // every room together: totals by day and month, each room side by side, and the money summed
    const drawAll = () => {
      const rs = realRooms(), items = itemsOf({ all: true });
      if (!items.length) { el.innerHTML = `${tabs()}${perSeg()}<p class="sig-soon">${t("sig.soon")}</p>`; return wire(); }
      const dd = D.deduct ?? 0.15, today = sigDay(Date.now()), mNow = today.slice(0, 7), wFrom = periodFrom("week");
      const sum = (xs) => xs.reduce((a, x) => a + x.pips, 0);
      const days = byDayOf(items), mons = new Map();
      for (const x of items) { const m = x.d.slice(0, 7), g = mons.get(m) || { m, pips: 0, by: new Map() }; g.pips += x.pips; g.by.set(x.room, (g.by.get(x.room) || 0) + x.pips); mons.set(m, g); }
      const ml = [...mons.values()].sort((a, b) => b.m.localeCompare(a.m)), bars = ml.slice().reverse();
      const total = sum(items), month = sum(items.filter((x) => x.d.startsWith(mNow))), week = sum(items.filter((x) => x.d >= wFrom));
      const dayNets = [...days.values()].map(sum), greenDays = dayNets.filter((v) => v > 0).length;
      const bestM = ml.reduce((a, g) => (!a || g.pips > a.pips ? g : a), null);
      const bestD = [...days].reduce((a, [d, xs]) => { const v = sum(xs); return !a || v > a[1] ? [d, v] : a; }, null);
      const from = items[0].d, to = items[items.length - 1].d;
      // each room's own headline numbers
      const per1 = rs.map((r) => {
        const own = items.filter((x) => x.room === r), i = rooms.indexOf(r);
        if (r.days && r.days.length) { const s = computeDays(r, dd); return { r, i, net: sum(own), month: sum(own.filter((x) => x.d.startsWith(mNow))), sub: opts.public ? t("sig.pub.daysSub", { n: s.days }) : t("sig.all.greenSub", { p: num((s.green / Math.max(1, s.days)) * 100, 0), n: s.days }), lots: s.lots, rr: null }; }
        const s = compute(r, dd); return { r, i, net: sum(own), month: sum(own.filter((x) => x.d.startsWith(mNow))), sub: t("sig.all.wrSub", { p: num(s.wr, 0), n: s.n }), lots: s.lots, rr: s.rr };
      });
      const lots = [0.01, 0.1, 0.5, 1].map((lot, k) => [lot, per1.reduce((a, p) => a + p.lots[k][1], 0)]);
      const topNow = per1.filter((p) => p.month).reduce((a, p) => (!a || p.month > a.month ? p : a), null);
      const best = (g) => [...g.by].reduce((a, b) => (!a || b[1] > a[1] ? b : a), null);
      el.innerHTML = `
        ${tabs()}
        ${perSeg()}
        <div class="sig-head card">
          <span class="sig-head__b">${badge({ all: true })}</span>
          <div><h3>${t("sig.all.name")}</h3><small>${t("sig.all.src", { n: rs.length })} · ${t("sig.range", { a: shortD(from), b: shortD(to) })}</small></div>
        </div>
        <div class="sig-kpis">
          <div><b class="${total >= 0 ? "gold" : ""}">${sgn(total)}</b><span>${t("sig.pips")}</span></div>
          <div><b class="${month >= 0 ? "gold" : ""}">${sgn(month)}</b><span>${t("sig.all.month")}</span></div>
          <div><b>${sgn(week)}</b><span>${t("sig.all.week")}</span></div>
          ${opts.public
            ? `<div><b>${ml.filter((g) => g.pips > 0).length} / ${ml.filter((g) => g.pips < 0).length}</b><span>${t("sig.pub.months")}</span></div>
          <div><b>${greenDays} / ${dayNets.length - greenDays}</b><span>${t("sig.pub.days")}</span></div>`
            : `<div><b class="gold">${ml.filter((g) => g.pips > 0).length}/${ml.length}</b><span>${t("sig.all.greenM")}</span></div>
          <div><b class="gold">${num((greenDays / Math.max(1, dayNets.length)) * 100, 0)}%</b><span>${t("sig.d.green")}</span></div>`}
        </div>
        <section class="card sig-card sig-cmp"><h4>${t("sig.all.cmp")}</h4>
          <div class="sig-cmp__head" aria-hidden="true"><span></span><span>${t("sig.all.colNow")}</span><span>RR</span><span>${t("sig.pips")}</span></div>
          ${per1.map((p) => `<button type="button" class="sig-cmp__r" data-room="${p.i}">
            <span class="sig-cmp__b">${badge(p.r)}</span>
            <span class="sig-cmp__n"><b>${esc(p.r.name)}</b><small>${p.sub}</small></span>
            <span class="sig-cmp__m ${p.month > 0 ? "up" : p.month < 0 ? "down" : "muted"}">${p.month ? sgn(p.month) : "–"}</span>
            <span class="sig-cmp__rr ${p.rr ? "gold" : "muted"}" title="${p.rr ? esc(t("sig.all.rrTip", { n: p.rr.n, w: num(p.rr.win, 1) })) : ""}">${p.rr ? `${sgn(p.rr.total, Math.abs(p.rr.total) >= 100 ? 0 : 1)}R<small>1:${num(p.rr.win, 1)}</small>` : "–"}</span>
            <b class="sig-cmp__p ${p.net >= 0 ? "up" : "down"}">${sgn(p.net)}</b><i class="sig-dg__chev" aria-hidden="true"></i></button>`).join("")}
        </section>
        <div class="sig-row2">
          <section class="card sig-card"><h4>${t("sig.monthly")}</h4>
            <div class="table-wrap"><table class="table sig-mtab sig-mtab--all"><thead><tr><th>${t("sig.col.month")}</th><th>${t("sig.all.colBest")}</th><th class="r">Pips</th></tr></thead>
            <tbody>${ml.map((g) => { const b = best(g); return `<tr><td>${mgo(g.m)}</td><td class="muted">${b ? `${esc(b[0].name)} <small class="${b[1] >= 0 ? "up" : "down"}">${sgn(b[1])}</small>` : "–"}</td><td class="r ${g.pips >= 0 ? "up" : "down"}"><b>${sgn(g.pips)}</b></td></tr>`; }).join("")}</tbody></table></div></section>
          <section class="card sig-card"><h4>${t("sig.byMonth")}</h4>
            ${root.OTMCharts ? root.OTMCharts.bars(bars.map((g) => ({ label: bars.length > 7 ? new Date(g.m + "-15T12:00:00").toLocaleDateString(L(), { month: "short" }) : months(g.m).replace(/\s*\d{4}$/, ""), value: g.pips, sub: bars.length > 7 ? "" : String(g.m.slice(0, 4)) })), { fmt: (x) => sgn(x) + " pips", short: kfmt, label: t("sig.byMonth"), w: 420, h: 230 }) : ""}</section>
        </div>
        <p class="sig-note">${t("sig.all.note")}</p>`;
      wire();
    };
    // a room recorded from its weekly summaries
    const drawDays = (r) => {
      if (!r.days.length) {
        el.innerHTML = `${tabs()}${perSeg()}<div class="sig-head card"><span class="sig-head__b">${badge(r)}</span><div><h3>${esc(r.name)}</h3><small>${t("sig.source", { s: esc(r.source || "") })}</small></div></div>${perNone()}`;
        return wire();
      }
      const s = computeDays(r, D.deduct ?? 0.15), bars = s.months.slice().reverse(), pf = s.pf === Infinity ? "∞" : num(s.pf, 1);
      el.innerHTML = `
        ${tabs()}
        ${perSeg()}
        <div class="sig-head card">
          <span class="sig-head__b">${badge(r)}</span>
          <div><h3>${esc(r.name)}</h3><small>${t("sig.source", { s: esc(r.source || "") })} · ${t("sig.range", { a: shortD(s.from), b: shortD(s.to) })}</small></div>
        </div>
        <div class="sig-kpis">
          <div><b class="gold">${sgn(s.net)}</b><span>${t("sig.d.net")}</span></div>
          <div><b>${s.days}</b><span>${t("sig.d.days")}</span></div>
          ${opts.public ? `<div><b>${s.green} / ${s.days - s.green}</b><span>${t("sig.pub.days")}</span></div>` : `<div><b class="gold">${num((s.green / s.days) * 100, 0)}%</b><span>${t("sig.d.green")}</span></div>`}
          <div><b>${s.sls}</b><span>${t("sig.d.sl")}</span></div>
          <div><b class="gold">${pf}</b><span>${t("sig.k.pf")}</span></div>
        </div>
        ${summary(daysStats(s))}
        <div class="sig-row2">
          <section class="card sig-card"><h4>${t("sig.monthly")}</h4>
            <div class="table-wrap"><table class="table sig-mtab"><thead><tr><th>${t("sig.col.month")}</th><th class="r">${t("sig.d.colDays")}</th><th class="r">SL</th><th class="r">${t("sig.d.colWon")}</th><th class="r">${t("sig.d.colLost")}</th><th class="r">${t("sig.d.colNet")}</th></tr></thead>
            <tbody>${s.months.map((g) => `<tr><td>${mgo(g.m)}</td><td class="r">${g.days}</td><td class="r">${g.sl}</td><td class="r up">${sgn(g.won)}</td><td class="r down">${g.lost ? sgn(-g.lost) : "0"}</td><td class="r gold"><b>${sgn(g.pips)}</b></td></tr>`).join("")}</tbody></table></div></section>
          <section class="card sig-card"><h4>${t("sig.byMonth")}</h4>
            ${root.OTMCharts ? root.OTMCharts.bars(bars.map((g) => ({ label: months(g.m).replace(/\s*\d{4}$/, "").slice(0, 3), value: g.pips, sub: "" })), { fmt: (x) => sgn(x) + " pips", short: (x) => (Math.abs(x) >= 1000 ? sgn(x / 1000, 0) + "k" : sgn(x)), label: t("sig.byMonth"), w: 460, h: 230 }) : ""}</section>
        </div>
        <p class="sig-note">${t("sig.d.note")}</p>`;
      wire();
    };
    draw();
    document.addEventListener("otm:lang", draw);
    // live results from the Telegram bot (closed trades only), added after the last day already in signals-data.js
    if (live) fetchLive().then((rows) => { liveRows = rows || []; rooms = build(liveRows); draw(); }).catch(() => {});
  }

  async function fetchLive() {
    const res = await fetch(`${cfg.SUPABASE_URL}/rest/v1/signal_results?select=room,opened_at,symbol,side,status,pips,risk,entry,entry2,sl&order=opened_at.asc&limit=20000`,
      { headers: { apikey: cfg.SUPABASE_ANON_KEY, Authorization: `Bearer ${cfg.SUPABASE_ANON_KEY}` } });
    if (!res.ok) throw new Error("signal_results " + res.status);
    return res.json();
  }

  // Appends the bot's closed trades that are newer than each room's static history. Returns true if anything changed.
  function mergeLive(rooms, rows) {
    let changed = false;
    for (const r of rooms) {
      const mine = (rows || []).filter((x) => x.room === r.id && x.pips != null);
      const last = [...(r.days || []), ...(r.real ? r.trades || [] : [])].reduce((m, x) => (x[0] > m ? x[0] : m), "");
      const fresh = mine.filter((x) => sigDay(x.opened_at) > last);
      if (!fresh.length) continue;
      if (r.days && r.days.length) {
        const by = new Map();
        for (const x of fresh) {
          const d = sigDay(x.opened_at), g = by.get(d) || [d, 0, 0, 0, 0, ""];
          if (x.pips > 0) g[1] += x.pips; else if (x.pips < 0) { g[2] += -x.pips; g[3]++; }
          g[4]++; if (x.opened_at > g[5]) g[5] = x.opened_at; by.set(d, g);
        }
        r.days = [...r.days, ...by.values()];
      } else {
        r.trades = [...(r.real ? r.trades : []), ...fresh.map((x) => [sigDay(x.opened_at), x.symbol, x.side, Math.round(x.pips), x.risk, x.opened_at])];
        r.real = true;
      }
      changed = true;
    }
    return changed;
  }

  // Short summary per room for the member dashboard: headline numbers and the most recent closed result.
  // Rooms without real data are left out; live bot results are merged in when the site is connected.
  async function overview() {
    const D = root.OTM_SIGNALS || { rooms: [] };
    const rooms = D.rooms.filter((r) => (r.trades && r.trades.length) || (r.days && r.days.length)).map((r) => ({ ...r, real: true }));
    let rows = root.OTM_SIGNALS_LIVE || [];
    if (live) { try { rows = await fetchLive(); } catch (e) { /* the saved copy */ } }
    mergeLive(rooms, rows);
    return rooms.map((r) => {
      const base = { id: r.id, name: r.name, medal: r.medal, hype: !!r.hype, flash: !!r.flash };
      if (r.days && r.days.length) {
        const s = computeDays(r, D.deduct ?? 0.15), d = r.days.reduce((a, x) => (x[0] > a[0] ? x : a));
        const day = { date: d[0], pips: d[1] - d[2], n: d[4] ?? null, at: d[5] || "" };
        const byDay = r.days.map((x) => ({ date: x[0], pips: x[1] - x[2], n: x[4] ?? null, wins: null, losses: x[3] }));
        return { ...base, kind: "days", net: s.net, green: s.green, days: s.days, day, byDay,
          last: { date: d[0], pips: d[1] - d[2], at: d[5] || "" } };
      }
      // the latest closed trade (by time when the bot recorded it), and the total of its day
      const key = (y) => y[0] + "|" + (y[5] || "");
      const s = compute(r, D.deduct ?? 0.15), x = r.trades.reduce((a, y) => (key(y) >= key(a) ? y : a));
      const same = r.trades.filter((y) => y[0] === x[0]);
      const day = { date: x[0], pips: same.reduce((t, y) => t + y[3], 0), n: same.length, at: x[5] || "" };
      const byDay = r.trades.map((y) => ({ date: y[0], pips: y[3], n: 1, wins: y[3] > 0 ? 1 : 0, losses: y[3] < 0 ? 1 : 0, r: y[4] > 0 ? y[3] / y[4] : null }));
      return { ...base, kind: "trades", wr: s.wr, total: s.total, n: s.n, rr: s.rr, day, byDay,
        last: { date: x[0], symbol: x[1], side: x[2], pips: x[3], r: x[4] > 0 ? x[3] / x[4] : null, at: x[5] || "" } };
    });
  }

  root.OTMSignals = { render, compute, mergeLive, overview, badge };
})(window);
