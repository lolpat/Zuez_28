// IB HQ: one screen with the whole network for an IB (and the owner). Every figure on the page is
// computed "as of" one day, and the timeline at the bottom moves that day: drag it back and the member
// count, the growth chart, the status ring, the broker split and the recent joins all show the network
// as it was then. Rebate and net deposit come from the broker IB reports the IB uploaded on the
// IB Network page (js/ibreports.js); without reports those parts invite an upload instead.
// Trading results (P/L, win rate) are only known as totals, so that card always shows today.
(function (root) {
  const DAY = 864e5;
  const RANGES = [["30", 30], ["90", 90], ["365", 365], ["all", 0]];
  const key = (d) => new Date(d).toISOString().slice(0, 10);
  const today0 = () => { const d = new Date(); d.setUTCHours(0, 0, 0, 0); return d.getTime(); };
  const STILL = matchMedia("(prefers-reduced-motion: reduce)");

  function render(el, ctx) {
    const { t, esc, money, fmtDate, initials, brokerName } = ctx;
    const people = (ctx.list || []).filter((u) => u.created_at);
    const num = (v) => Number(v || 0).toLocaleString("en-US");
    const usd = (v) => (v < 0 ? "−$" : "$") + Number(Math.abs(v || 0)).toLocaleString("en-US", { maximumFractionDigits: 0 });

    // ---- the day axis: from the first join (or 90 days back) to today
    const end = today0();
    const first = people.length ? Math.min(...people.map((u) => new Date(u.created_at).getTime())) : end - 90 * DAY;
    const start = Math.min(end - 30 * DAY, Math.floor(first / DAY) * DAY);
    const N = Math.round((end - start) / DAY) + 1;
    const dayAt = (i) => start + i * DAY;
    const idxOf = (ms) => Math.max(0, Math.min(N - 1, Math.floor((ms - start) / DAY)));

    const joins = new Array(N).fill(0);
    people.forEach((u) => { joins[idxOf(new Date(u.created_at).getTime())]++; });
    const joinedIdx = new Map(people.map((u) => [u.id, idxOf(new Date(u.created_at).getTime())]));

    // ---- report series (filled once the reports load)
    let rebate = null, netdep = null;
    const S = { asOf: N - 1, range: "90", tab: "members", playing: 0 };
    try { const r = localStorage.getItem("otm_hq_range"); if (RANGES.some(([k]) => k === r)) S.range = r; } catch { /* blocked */ }

    const cum = (arr) => { const out = new Array(arr.length); let s = 0; arr.forEach((v, i) => { s += v; out[i] = s; }); return out; };
    const joinsCum = cum(joins);
    const sum = (arr, a, b) => { let s = 0; for (let i = Math.max(0, a); i <= b; i++) s += arr[i]; return s; };
    const windowOf = () => { const r = RANGES.find(([k]) => k === S.range)[1]; return [r ? Math.max(0, S.asOf - r + 1) : 0, S.asOf]; };
    const rangeLabel = () => t("hq.range." + S.range);

    el.innerHTML = `
      <div class="hq">
        <header class="hq__head">
          <div><h2>${t("app.ibhq")}</h2><p class="hq__sub">${t("hq.sub")}</p></div>
          <div class="hq__ranges" role="group" aria-label="${esc(t("hq.rangeLbl"))}">${RANGES.map(([k]) => `<button type="button" data-range="${k}">${t("hq.range." + k)}</button>`).join("")}</div>
        </header>
        <div class="hq__kpis" id="hq-kpis"></div>
        <div class="hq__main">
          <section class="card hq-card hq-growth">
            <div class="hq-card__h"><h3 id="hq-g-title"></h3><div class="hq-tabs" id="hq-tabs" role="tablist"></div></div>
            <div class="hq-growth__nums" id="hq-g-nums"></div>
            <div class="hq-chart" id="hq-chart"></div>
          </section>
          <div class="hq__side">
            <section class="card hq-card"><div class="hq-card__h"><h3>${t("hq.status")}</h3></div><div id="hq-status"></div></section>
            <section class="card hq-card"><div class="hq-card__h"><h3>${t("hq.brokers")}</h3></div><div id="hq-brokers"></div></section>
          </div>
        </div>
        <div id="hq-map"></div>
        <div class="hq__lists">
          <section class="card hq-card"><div class="hq-card__h"><h3>${t("hq.recent")}</h3><a class="hq-more" href="#network">${t("hq.toNetwork")} →</a></div><ul class="hq-feed" id="hq-feed"></ul></section>
          <section class="card hq-card"><div class="hq-card__h"><h3>${t("hq.top")}</h3><span class="hq-now">${t("hq.now")}</span></div><div id="hq-top"></div></section>
        </div>
        <div class="hq-time" id="hq-time">
          <button class="hq-time__play" type="button" id="hq-play" aria-label="${esc(t("hq.play"))}"></button>
          <div class="hq-time__track">
            <svg class="hq-time__hist" id="hq-hist" preserveAspectRatio="none" aria-hidden="true"></svg>
            <div class="hq-time__fill" id="hq-fill"></div>
            <input class="hq-time__range" id="hq-range" type="range" min="0" max="${N - 1}" step="1" value="${N - 1}" aria-label="${esc(t("hq.timeline"))}">
          </div>
          <div class="hq-time__date"><b id="hq-date"></b><small id="hq-ago"></small></div>
          <button class="hq-time__live" type="button" id="hq-live"><i aria-hidden="true"></i>${t("hq.live")}</button>
        </div>
      </div>`;

    const $ = (s) => el.querySelector(s);

    // ---- pieces --------------------------------------------------------------
    function spark(vals, cls = "") {
      if (vals.length < 2) return "";
      const W = 120, H = 34, max = Math.max(...vals), min = Math.min(...vals), sp = max - min || 1;
      const pts = vals.map((v, i) => `${((i / (vals.length - 1)) * W).toFixed(1)},${(H - 3 - ((v - min) / sp) * (H - 6)).toFixed(1)}`);
      return `<svg class="hq-spark ${cls}" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true"><polyline points="${pts.join(" ")}"/></svg>`;
    }
    const thin = (arr, a, b, n = 40) => { const out = [], step = Math.max(1, Math.ceil((b - a + 1) / n)); for (let i = a; i <= b; i += step) out.push(arr[Math.min(b, i + step - 1)]); return out; };

    function kpis() {
      const [a, b] = windowOf(), visible = people.filter((u) => joinedIdx.get(u.id) <= b);
      const tiles = [];
      const total = joinsCum[b], fresh = sum(joins, a, b);
      tiles.push(`<div class="card hq-kpi hq-kpi--lead"><span class="hq-kpi__l">${t("hq.members")}</span><b class="hq-kpi__v">${num(total)}</b>
        <span class="hq-kpi__d ${fresh ? "up" : ""}">${fresh ? "+" : ""}${num(fresh)} · ${rangeLabel()}</span>${spark(thin(joinsCum, a, b))}</div>`);
      const pend = visible.filter((u) => u.status === "pending").length;
      tiles.push(`<a class="card hq-kpi" href="#network"><span class="hq-kpi__l">${t("hq.pending")}</span><b class="hq-kpi__v ${pend ? "is-warn" : ""}">${num(pend)}</b>
        <span class="hq-kpi__d">${pend ? t("hq.pending.go") : t("hq.pending.none")}</span></a>`);
      const ibs = visible.filter((u) => u.role === "ib").length;
      tiles.push(`<div class="card hq-kpi"><span class="hq-kpi__l">${t("hq.subibs")}</span><b class="hq-kpi__v">${num(ibs)}</b>
        <span class="hq-kpi__d">${t("hq.subibs.d", { n: num(visible.length - ibs) })}</span></div>`);
      if (rebate) {
        const r = sum(rebate, a, b);
        tiles.push(`<div class="card hq-kpi"><span class="hq-kpi__l">${t("hq.rebate")}</span><b class="hq-kpi__v hq-gold">${usd(r)}</b>
          <span class="hq-kpi__d">${rangeLabel()}</span>${spark(thin(cum(rebate), a, b), "is-gold")}</div>`);
      } else {
        tiles.push(`<a class="card hq-kpi hq-kpi--empty" href="#network"><span class="hq-kpi__l">${t("hq.rebate")}</span><b class="hq-kpi__v">—</b>
          <span class="hq-kpi__d">${t("hq.noReport")} →</span></a>`);
      }
      if (netdep) {
        const d = sum(netdep, a, b);
        tiles.push(`<div class="card hq-kpi"><span class="hq-kpi__l">${t("hq.netdep")}</span><b class="hq-kpi__v ${d >= 0 ? "up" : "down"}">${usd(d)}</b>
          <span class="hq-kpi__d">${rangeLabel()}</span>${spark(thin(cum(netdep), a, b))}</div>`);
      }
      $("#hq-kpis").innerHTML = tiles.join("");
    }

    function series() {
      if (S.tab === "rebate" && rebate) return { daily: rebate, fmt: usd, title: t("hq.g.rebate") };
      if (S.tab === "netdep" && netdep) return { daily: netdep, fmt: usd, title: t("hq.g.netdep") };
      S.tab = "members"; return { daily: joins, fmt: num, title: t("hq.g.members") };
    }

    function growth() {
      const tabs = [["members", t("hq.tab.members")]].concat(rebate ? [["rebate", t("hq.tab.rebate")]] : [], netdep ? [["netdep", t("hq.tab.netdep")]] : []);
      $("#hq-tabs").innerHTML = tabs.length > 1 ? tabs.map(([k, l]) => `<button type="button" role="tab" aria-selected="${S.tab === k}" data-tab="${k}">${l}</button>`).join("") : "";
      const s = series(), [a, b] = windowOf(), runAll = cum(s.daily);
      $("#hq-g-title").textContent = s.title;
      const inWin = sum(s.daily, a, b);
      $("#hq-g-nums").innerHTML = `<div><span>${t("hq.total")}</span><b>${s.fmt(runAll[b])}</b></div><div><span>${rangeLabel()}</span><b class="${inWin > 0 ? "up" : inWin < 0 ? "down" : ""}">${inWin > 0 ? "+" : ""}${s.fmt(inWin)}</b></div>`;

      // chart: daily bars + running total line, for the window ending at the timeline day
      const W = 760, H = 260, P = { l: 52, r: 10, t: 12, b: 26 };
      const n = b - a + 1, bw = (W - P.l - P.r) / n;
      const run = []; for (let i = a; i <= b; i++) run.push(runAll[i]);
      const dly = s.daily.slice(a, b + 1);
      const rMax = Math.max(1, ...run), rMin = Math.min(0, ...run), rSp = rMax - rMin || 1;
      const dMax = Math.max(1, ...dly.map(Math.abs));
      const X = (i) => P.l + (i + 0.5) * bw;
      const Y = (v) => P.t + (1 - (v - rMin) / rSp) * (H - P.t - P.b);
      const zero = H - P.b, barH = (H - P.t - P.b) * 0.42;
      const line = run.map((v, i) => `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join("");
      const area = `${line}L${X(n - 1).toFixed(1)},${Y(rMin).toFixed(1)}L${X(0).toFixed(1)},${Y(rMin).toFixed(1)}Z`;
      const barsSvg = dly.map((v, i) => {
        if (!v) return "";
        const h = Math.max(2, (Math.abs(v) / dMax) * barH);
        return `<rect class="${v < 0 ? "is-neg" : ""}" x="${(X(i) - Math.max(1, bw * 0.32)).toFixed(1)}" y="${(zero - h).toFixed(1)}" width="${Math.max(2, bw * 0.64).toFixed(1)}" height="${h.toFixed(1)}" rx="1.5"/>`;
      }).join("");
      const ticks = [rMax, (rMax + rMin) / 2, rMin].map((v) => `<line x1="${P.l}" x2="${W - P.r}" y1="${Y(v).toFixed(1)}" y2="${Y(v).toFixed(1)}"/><text x="${P.l - 8}" y="${(Y(v) + 4).toFixed(1)}" text-anchor="end">${esc(s.fmt(Math.round(v)))}</text>`).join("");
      const lbl = (i, anchor) => `<text x="${X(i).toFixed(1)}" y="${H - 6}" text-anchor="${anchor}">${esc(fmtDate(new Date(dayAt(a + i))))}</text>`;
      $("#hq-chart").innerHTML = `<svg class="hq-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(s.title)}">
          <defs><linearGradient id="hq-ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--accent)" stop-opacity=".30"/><stop offset="1" style="stop-color:var(--accent)" stop-opacity="0"/></linearGradient></defs>
          <g class="hq-svg__grid">${ticks}</g>
          <g class="hq-svg__bars">${barsSvg}</g>
          <path d="${area}" fill="url(#hq-ga)"/>
          <path class="hq-svg__line" d="${line}"/>
          <circle class="hq-svg__dot" cx="${X(n - 1).toFixed(1)}" cy="${Y(run[n - 1]).toFixed(1)}" r="4.5"/>
          <g class="hq-svg__x">${lbl(0, "start")}${lbl(n - 1, "end")}</g>
          <line class="hq-svg__hover" id="hq-hl" x1="0" x2="0" y1="${P.t}" y2="${zero}" visibility="hidden"/>
        </svg><div class="hq-tip" id="hq-tip" hidden></div>`;
      const svg = $("#hq-chart svg"), tip = $("#hq-tip"), hl = $("#hq-hl");
      const move = (e) => {
        const r = svg.getBoundingClientRect(), x = ((e.clientX - r.left) / r.width) * W;
        const i = Math.max(0, Math.min(n - 1, Math.floor((x - P.l) / bw)));
        hl.setAttribute("x1", X(i)); hl.setAttribute("x2", X(i)); hl.setAttribute("visibility", "visible");
        tip.hidden = false;
        tip.innerHTML = `<b>${esc(fmtDate(new Date(dayAt(a + i))))}</b><span>${t("hq.daily")} <em>${s.fmt(dly[i])}</em></span><span>${t("hq.total")} <em>${s.fmt(run[i])}</em></span>`;
        const px = (X(i) / W) * r.width;
        tip.style.transform = `translate(${Math.min(r.width - tip.offsetWidth - 4, Math.max(4, px + 12))}px, 8px)`;
      };
      svg.addEventListener("pointermove", move);
      svg.addEventListener("pointerleave", () => { tip.hidden = true; hl.setAttribute("visibility", "hidden"); });
    }

    function statusRing() {
      const b = S.asOf, vis = people.filter((u) => joinedIdx.get(u.id) <= b);
      const parts = [["approved", "var(--profit)"], ["pending", "var(--accent)"], ["rejected", "var(--loss)"]].map(([k, c]) => ({ k, c, n: vis.filter((u) => u.status === k).length }));
      const tot = parts.reduce((s, p) => s + p.n, 0), R = 42, L = 2 * Math.PI * R;
      let off = 0;
      const arcs = tot ? parts.filter((p) => p.n).map((p) => { const len = (p.n / tot) * L; const s = `<circle r="${R}" cx="55" cy="55" stroke="${p.c}" stroke-dasharray="${Math.max(0, len - 2).toFixed(2)} ${L.toFixed(2)}" stroke-dashoffset="${(-off).toFixed(2)}"/>`; off += len; return s; }).join("") : "";
      $("#hq-status").innerHTML = `<div class="hq-ring"><svg viewBox="0 0 110 110" aria-hidden="true"><circle class="hq-ring__bg" r="${R}" cx="55" cy="55"/>${arcs}</svg>
        <div class="hq-ring__c"><b>${num(tot)}</b><small>${t("hq.members")}</small></div></div>
        <ul class="hq-legend">${parts.map((p) => `<li><i style="background:${p.c}"></i>${t("net.status." + p.k)}<b>${num(p.n)}</b></li>`).join("")}</ul>`;
    }

    function brokers() {
      const b = S.asOf, counts = new Map();
      people.forEach((u) => { if (joinedIdx.get(u.id) > b) return; String(u.brokers || "").split(",").filter(Boolean).forEach((x) => counts.set(x, (counts.get(x) || 0) + 1)); });
      const rows = [...counts.entries()].sort((x, y) => y[1] - x[1]), max = Math.max(1, ...rows.map((r) => r[1]));
      $("#hq-brokers").innerHTML = rows.length ? `<ul class="hq-bars">${rows.map(([k, v]) => `<li><span>${esc(brokerName(k))}</span><b>${num(v)}</b><i><em style="transform:scaleX(${(v / max).toFixed(3)})"></em></i></li>`).join("")}</ul>`
        : `<p class="muted hq-none">${t("hq.brokers.none")}</p>`;
    }

    function feed() {
      const b = S.asOf;
      const rows = people.filter((u) => joinedIdx.get(u.id) <= b).sort((x, y) => new Date(y.created_at) - new Date(x.created_at)).slice(0, 7);
      const ago = (u) => { const d = b - joinedIdx.get(u.id); return d === 0 ? t("hq.ago.0") : t("hq.ago.n", { n: d }); };
      const st = { pending: "badge--warn", approved: "badge--ok", rejected: "badge--bad" };
      $("#hq-feed").innerHTML = rows.length ? rows.map((u) => `<li><span class="avatar">${esc(initials(u.full_name))}</span>
          <div class="hq-feed__who"><b>${esc(u.full_name || u.email)}</b><small>${esc([String(u.brokers || "").split(",").filter(Boolean).map(brokerName).join(", "), ago(u)].filter(Boolean).join(" · "))}</small></div>
          <span class="badge ${st[u.status] || ""}">${t("net.status." + u.status)}</span></li>`).join("")
        : `<li class="hq-none muted">${t("hq.empty")}</li>`;
    }

    function top() {
      const rows = people.filter((u) => u.trade_count > 0).sort((x, y) => (+y.net_profit || 0) - (+x.net_profit || 0)).slice(0, 6);
      $("#hq-top").innerHTML = rows.length ? `<table class="hq-table"><thead><tr><th>${t("hq.top.who")}</th><th>${t("dash.trades")}</th><th>Win</th><th>P/L</th></tr></thead><tbody>
        ${rows.map((u) => `<tr><td><span class="avatar">${esc(initials(u.full_name))}</span>${esc(u.full_name || u.email)}</td><td>${num(u.trade_count)}</td><td>${Math.round(u.win_rate || 0)}%</td><td class="${u.net_profit > 0 ? "up" : u.net_profit < 0 ? "down" : ""}">${money(+u.net_profit || 0)}</td></tr>`).join("")}</tbody></table>`
        : `<p class="muted hq-none">${t("hq.top.none")}</p>`;
    }

    // ---- timeline ------------------------------------------------------------
    const range = $("#hq-range"), fill = $("#hq-fill");
    function hist() {
      const svg = $("#hq-hist"), W = 1000, H = 40, buckets = Math.min(N, 160), per = N / buckets, vals = [];
      for (let k = 0; k < buckets; k++) vals.push(sum(joins, Math.floor(k * per), Math.min(N - 1, Math.floor((k + 1) * per) - 1)));
      const max = Math.max(1, ...vals), bw = W / buckets;
      svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
      svg.innerHTML = vals.map((v, k) => `<rect x="${(k * bw + bw * 0.18).toFixed(1)}" y="${(H - 3 - (v / max) * (H - 8)).toFixed(1)}" width="${(bw * 0.64).toFixed(1)}" height="${(3 + (v / max) * (H - 8)).toFixed(1)}" rx="1"/>`).join("");
    }
    function timeLabel() {
      const p = N > 1 ? S.asOf / (N - 1) : 1;
      fill.style.transform = `scaleX(${p.toFixed(4)})`;
      $("#hq-date").textContent = fmtDate(new Date(dayAt(S.asOf)));
      const back = N - 1 - S.asOf;
      $("#hq-ago").textContent = back ? t("hq.ago.n", { n: back }) : t("hq.today");
      $("#hq-time").classList.toggle("is-live", !back);
      $("#hq-play").classList.toggle("is-on", !!S.playing);
      $("#hq-play").setAttribute("aria-label", t(S.playing ? "hq.pause" : "hq.play"));
    }
    function paint() { kpis(); growth(); statusRing(); brokers(); feed(); timeLabel(); }

    let raf = 0;
    const setAsOf = (i) => { S.asOf = Math.max(0, Math.min(N - 1, i)); if (+range.value !== S.asOf) range.value = S.asOf; if (!raf) raf = requestAnimationFrame(() => { raf = 0; paint(); }); };
    range.addEventListener("input", () => { stop(); setAsOf(+range.value); });

    // play: walks from the start (or from where the playhead is) to today in about six seconds
    let t0 = 0, from = 0;
    function stop() { if (S.playing) { cancelAnimationFrame(S.playing); S.playing = 0; timeLabel(); } }
    function step(now) {
      if (!t0) t0 = now;
      const dur = Math.min(6000, Math.max(2500, (N - from) * 25)), p = Math.min(1, (now - t0) / dur);
      setAsOf(Math.round(from + (N - 1 - from) * p));
      if (p < 1 && document.body.contains(el)) S.playing = requestAnimationFrame(step); else { S.playing = 0; timeLabel(); }
    }
    $("#hq-play").addEventListener("click", () => {
      if (S.playing) return stop();
      from = S.asOf >= N - 1 ? 0 : S.asOf; t0 = 0;
      if (STILL.matches) { setAsOf(N - 1); return; }
      S.playing = requestAnimationFrame(step); timeLabel();
    });
    $("#hq-live").addEventListener("click", () => { stop(); setAsOf(N - 1); });
    // el is the shared #view: the last visit's listeners are dropped, and these drop themselves once HQ is gone
    if (el._hqAbort) el._hqAbort.abort();
    const ac = el._hqAbort = new AbortController(), hqRoot = $("#hq-play");
    const gone = () => { if (hqRoot && hqRoot.isConnected) return false; ac.abort(); return true; };
    el.addEventListener("keydown", (e) => {
      if (gone()) return;
      if (e.target.closest("input, textarea, select")) return;
      if (e.key === "ArrowLeft" || e.key === "ArrowRight") { stop(); setAsOf(S.asOf + (e.key === "ArrowLeft" ? -1 : 1)); }
    }, { signal: ac.signal });

    el.addEventListener("click", (e) => {
      if (gone()) return;
      const r = e.target.closest("[data-range]");
      if (r) { S.range = r.dataset.range; try { localStorage.setItem("otm_hq_range", S.range); } catch { /* blocked */ } syncRanges(); paint(); return; }
      const tb = e.target.closest("[data-tab]");
      if (tb) { S.tab = tb.dataset.tab; growth(); }
    }, { signal: ac.signal });
    const syncRanges = () => el.querySelectorAll("[data-range]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.range === S.range)));

    syncRanges(); hist(); paint(); top();
    if (root.OTMTeamMap) root.OTMTeamMap.render($("#hq-map"), ctx);

    // broker reports arrive a moment later
    if (ctx.store && ctx.store.ibLoad) ctx.store.ibLoad().then((D) => {
      if (!D || !document.body.contains(el)) return;
      const rb = new Array(N).fill(0), nd = new Array(N).fill(0);
      let hasRb = false, hasNd = false;
      const inAxis = (d) => { const ms = Date.parse(d + "T00:00:00Z"); return ms >= start && ms <= end ? idxOf(ms) : -1; };
      if ((D.rdaily || []).length) D.rdaily.forEach((r) => { const i = inAxis(r.day); if (i >= 0) { rb[i] += +r.rebate || 0; hasRb = true; } });
      else (D.rclient || []).forEach((r) => { const i = inAxis(r.day); if (i >= 0) { rb[i] += +r.rebate || 0; hasRb = true; } });
      (D.fund || []).forEach((r) => { const i = inAxis(r.day); if (i >= 0) { nd[i] += (+r.deposits || 0) - (+r.withdraw || 0); hasNd = true; } });
      rebate = hasRb ? rb : null; netdep = hasNd ? nd : null;
      if (rebate || netdep) paint();
    }, () => { /* no reports */ });
  }

  root.OTMIBHQ = { render };
})(window);
