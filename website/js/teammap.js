// Team map: the IB's network drawn as a branching map. Left, the IB; next, the groups (the IB's own
// direct team and every sub-IB under them, at any depth); then a fan of the people in the chosen group;
// right, the details of whoever is picked. A search box finds anyone by name, email or Telegram, so it
// still works with thousands of people: the fan renders 60 at a time and only visible rows get lines.
// On phones the lines are dropped and the columns stack.
(function (root) {
  const PAGE = 60;
  const ROOT = "~root"; // the IB themself; user ids are UUIDs, so this key cannot clash
  const WIDE = matchMedia("(min-width: 1180px)");
  const STILL = matchMedia("(prefers-reduced-motion: reduce)");

  function render(el, ctx) {
    const { t, esc, money, fmtDate, initials, brokerName } = ctx;
    const me = ctx.me || {};
    const list = (ctx.list || []).filter((u) => u && u.id && u.id !== me.id);
    const byId = new Map(list.map((u) => [u.id, u]));
    const kids = new Map();
    list.forEach((u) => { const k = byId.has(u.upline_id) ? u.upline_id : ROOT; if (!kids.has(k)) kids.set(k, []); kids.get(k).push(u); });
    kids.forEach((a) => a.sort((x, y) => (y.role === "ib") - (x.role === "ib") || String(x.full_name || x.email).localeCompare(String(y.full_name || y.email))));
    const teamMemo = new Map();
    const team = (id) => {
      if (teamMemo.has(id)) return teamMemo.get(id);
      const out = [], seen = new Set([id]);
      const walk = (k) => (kids.get(k) || []).forEach((u) => { if (seen.has(u.id)) return; seen.add(u.id); out.push(u); walk(u.id); });
      walk(id); teamMemo.set(id, out); return out;
    };
    const depthOf = (u) => { let d = 1, p = u; while (p && byId.has(p.upline_id) && p.upline_id !== p.id && d < 50) { d++; p = byId.get(p.upline_id); } return d; };
    const ibs = list.filter((u) => u.role === "ib" || u.role === "owner").sort((a, b) => team(b.id).length - team(a.id).length);
    const groups = [{ id: ROOT, name: t("tm.direct"), sub: me.full_name || "" }].concat(ibs.map((u) => ({ id: u.id, name: u.full_name || u.email, sub: u.email || "", u })));
    const nameOf = (id) => (id === ROOT ? me.full_name || t("tm.you") : (byId.get(id) || {}).full_name || "");
    const hay = (u) => [u.full_name, u.email, u.telegram, u.accounts].join(" ").toLowerCase();

    const S = { group: ROOT, pick: null, q: "", shown: PAGE, fresh: true };

    el.innerHTML = `
      <section class="card tm" aria-labelledby="tm-title">
        <div class="tm__head">
          <div><h3 id="tm-title">${t("tm.title")}</h3><p class="tm__sub">${t("tm.sub", { n: list.length, i: ibs.length })}</p></div>
          <label class="tm__search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>
            <input type="search" id="tm-q" placeholder="${esc(t("tm.search"))}" aria-label="${esc(t("tm.search"))}" autocomplete="off"></label>
        </div>
        <div class="tm__body" id="tm-body">
          <svg class="tm__wires" id="tm-wires" aria-hidden="true"></svg>
          <div class="tm__root" id="tm-root">
            <span class="tm-orb" aria-hidden="true"><i></i><b>${esc(initials(me.full_name || "OTM"))}</b></span>
            <b class="tm__rootname">${esc(me.full_name || t("tm.you"))}</b>
            <span class="tm__rootn">${t("tm.teamAll", { n: list.length })}</span>
          </div>
          <div class="tm__groups" id="tm-groups" role="listbox" aria-label="${esc(t("tm.groups"))}"></div>
          <div class="tm__fan" id="tm-fan"></div>
          <aside class="tm__detail" id="tm-detail" aria-live="polite"></aside>
        </div>
      </section>`;

    const $ = (s) => el.querySelector(s);
    const body = $("#tm-body"), wires = $("#tm-wires"), gBox = $("#tm-groups"), fan = $("#tm-fan"), det = $("#tm-detail");

    // ---- groups column -------------------------------------------------------
    function paintGroups() {
      const s = S.q;
      const hits = s ? new Map() : null;
      if (s) list.forEach((u) => { if (hay(u).includes(s)) { const g = byId.has(u.upline_id) ? u.upline_id : ROOT; hits.set(g, (hits.get(g) || 0) + 1); } });
      const shown = groups.filter((g) => !s || hits.has(g.id) || (g.u && hay(g.u).includes(s)) || g.id === S.group);
      gBox.innerHTML = shown.map((g) => {
        const n = (kids.get(g.id) || []).length, all = g.id === ROOT ? list.length : team(g.id).length;
        const hit = hits && hits.get(g.id);
        return `<button type="button" class="tm-group${g.id === S.group ? " is-on" : ""}" role="option" aria-selected="${g.id === S.group}" data-g="${esc(g.id)}">
          <span class="tm-group__n">${n}</span>
          <span class="tm-group__t"><b>${esc(g.name)}</b><small>${g.id === ROOT ? t("tm.directSub") : t("tm.groupSub", { d: depthOf(g.u), n: all })}</small></span>
          ${hit ? `<em class="tm-group__hit">${hit}</em>` : ""}
        </button>`;
      }).join("") || `<p class="tm__none">${t("tm.noGroup")}</p>`;
    }

    // ---- fan column ----------------------------------------------------------
    function people() {
      if (S.q) return list.filter((u) => hay(u).includes(S.q));
      return kids.get(S.group) || [];
    }
    function paintFan() {
      const all = people(), rows = all.slice(0, S.shown);
      const head = S.q ? t("tm.results", { n: all.length }) : t("tm.inGroup", { name: nameOf(S.group), n: all.length });
      fan.innerHTML = `<p class="tm__fanhead">${esc(head)}</p>
        <div class="tm__fanlist${S.fresh && !STILL.matches ? " is-fresh" : ""}" id="tm-fanlist">${rows.map((u, i) => {
          const sub = team(u.id).length;
          return `<button type="button" class="tm-p${S.pick === u.id ? " is-on" : ""}" data-p="${esc(u.id)}" style="--i:${Math.min(i, 14)}">
            <span class="avatar">${esc(initials(u.full_name))}</span>
            <span class="tm-p__t"><b>${esc(u.full_name || u.email)}</b><small>${esc(S.q ? t("tm.under", { name: nameOf(byId.has(u.upline_id) ? u.upline_id : ROOT) }) : u.email || "")}</small></span>
            <span class="tm-p__meta">${u.role === "ib" ? `<em class="tm-tag">IB${sub ? " · " + sub : ""}</em>` : ""}<i class="tm-dot tm-dot--${esc(u.status || "pending")}" title="${esc(t("net.status." + (u.status || "pending")))}"></i></span>
          </button>`; }).join("") || `<p class="tm__none">${t(S.q ? "tm.noHit" : "tm.emptyGroup")}</p>`}
        ${all.length > rows.length ? `<button type="button" class="btn btn--quiet btn--sm tm__more" data-more>${t("tm.more", { n: all.length - rows.length })}</button>` : ""}</div>`;
      $("#tm-fanlist").addEventListener("scroll", wire, { passive: true });
      S.fresh = false;
    }

    // ---- detail panel --------------------------------------------------------
    function stat(lbl, val, cls = "") { return `<div class="tm-stat"><span>${lbl}</span><b class="${cls}">${val}</b></div>`; }
    function paintDetail() {
      const u = S.pick ? byId.get(S.pick) : S.group !== ROOT ? byId.get(S.group) : null;
      if (!u) {
        const net = list.reduce((s, x) => s + (+x.net_profit || 0), 0);
        det.innerHTML = `<p class="tm-d__kick">${t("tm.overview")}</p><h4 class="tm-d__name">${esc(me.full_name || t("tm.you"))}</h4>
          <div class="tm-stats">${stat(t("tm.direct"), (kids.get(ROOT) || []).length)}${stat(t("hq.subibs"), ibs.length)}${stat(t("tm.pending"), list.filter((x) => x.status === "pending").length)}${stat(t("tm.teamNet"), money(net), net >= 0 ? "pos" : "neg")}</div>
          <p class="tm-d__hint">${t("tm.hint")}</p>`;
        return;
      }
      const tm = team(u.id), tmNet = tm.reduce((s, x) => s + (+x.net_profit || 0), 0);
      const isIb = u.role === "ib" || u.role === "owner";
      const brokers = (u.brokers || "").split(",").filter(Boolean).map(brokerName).join(", ");
      det.innerHTML = `<p class="tm-d__kick">${isIb ? "Sub-IB" : t("app.role." + (u.role || "member"))} · ${t("tm.level", { d: depthOf(u) })}</p>
        <div class="tm-d__who"><span class="avatar">${esc(initials(u.full_name))}</span><div><h4 class="tm-d__name">${esc(u.full_name || u.email)}</h4>
          <span class="tm-chip tm-chip--${esc(u.status || "pending")}">${t("net.status." + (u.status || "pending"))}</span></div></div>
        <dl class="tm-d__list">
          ${u.email ? `<div><dt>Email</dt><dd>${esc(u.email)}</dd></div>` : ""}
          ${u.telegram ? `<div><dt>Telegram</dt><dd>${esc(u.telegram)}</dd></div>` : ""}
          ${brokers || u.accounts ? `<div><dt>${t("tm.broker")}</dt><dd>${esc(brokers)} ${esc(u.accounts || "")}</dd></div>` : ""}
          <div><dt>${t("tm.joined")}</dt><dd>${fmtDate(u.created_at)}</dd></div>
          <div><dt>${t("tm.upline")}</dt><dd>${esc(nameOf(byId.has(u.upline_id) ? u.upline_id : ROOT))}</dd></div>
        </dl>
        <div class="tm-stats">
          ${u.trade_count ? stat(t("dash.trades"), u.trade_count) + stat("Win", Math.round(+u.win_rate || 0) + "%") + stat("P/L", money(+u.net_profit), +u.net_profit >= 0 ? "pos" : "neg") : stat(t("dash.trades"), "0")}
          ${isIb ? stat(t("tm.teamSize"), tm.length) + stat(t("tm.teamNet"), money(tmNet), tmNet >= 0 ? "pos" : "neg") : ""}
        </div>
        <div class="tm-d__act">
          ${isIb && S.group !== u.id ? `<button type="button" class="btn btn--gold btn--sm" data-open="${esc(u.id)}">${t("tm.openTeam")}</button>` : ""}
          <button type="button" class="btn btn--ghost btn--sm" data-net="${esc(u.email || u.full_name || "")}">${t("tm.inNetwork")}</button>
        </div>`;
    }

    // ---- wires ---------------------------------------------------------------
    let raf = 0;
    function wire() { if (!raf) raf = requestAnimationFrame(drawWires); }
    function drawWires() {
      raf = 0;
      if (!document.body.contains(el)) return;
      const fl = $("#tm-fanlist");
      if (!WIDE.matches || !fl) { wires.innerHTML = ""; if (fl) fl.querySelectorAll(".tm-p").forEach((p) => (p.style.transform = "")); return; }
      const B = body.getBoundingClientRect();
      wires.setAttribute("viewBox", `0 0 ${B.width} ${B.height}`);
      const inside = (r, box) => r.top + r.height / 2 > box.top && r.top + r.height / 2 < box.bottom;
      const curve = (x1, y1, x2, y2, cls) => { const dx = Math.max(24, (x2 - x1) * 0.55); return `<path class="${cls}" d="M${x1.toFixed(1)} ${y1.toFixed(1)}C${(x1 + dx).toFixed(1)} ${y1.toFixed(1)} ${(x2 - dx).toFixed(1)} ${y2.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}"/>`; };
      const orb = $(".tm-orb").getBoundingClientRect();
      const ox = orb.right - B.left, oy = orb.top + orb.height / 2 - B.top;
      const GB = gBox.getBoundingClientRect();
      let out = "", from = null;
      gBox.querySelectorAll(".tm-group").forEach((g) => {
        const r = g.getBoundingClientRect(); if (!inside(r, GB)) return;
        const on = g.classList.contains("is-on");
        out += curve(ox, oy, r.left - B.left, r.top + r.height / 2 - B.top, on ? "is-on" : "");
        if (on) from = [r.right - B.left, r.top + r.height / 2 - B.top];
      });
      // the fan bows out in the middle, like a hand of cards
      const FB = fl.getBoundingClientRect(), mid = FB.top + FB.height / 2, half = Math.max(1, FB.height / 2);
      if (S.q) from = [GB.right - B.left + 8, GB.top + GB.height / 2 - B.top];
      fl.querySelectorAll(".tm-p").forEach((p) => {
        p.style.transform = "";
        const r = p.getBoundingClientRect(); if (!inside(r, FB)) return;
        const k = Math.max(-1, Math.min(1, (r.top + r.height / 2 - mid) / half));
        const dx = Math.round(34 * (1 - k * k));
        p.style.transform = `translateX(${dx}px)`;
        if (from) out += curve(from[0], from[1], r.left + dx - B.left, r.top + r.height / 2 - B.top, p.classList.contains("is-on") ? "is-pick" : "is-fan");
      });
      wires.innerHTML = out;
    }

    // ---- events --------------------------------------------------------------
    function paint() { paintGroups(); paintFan(); paintDetail(); wire(); }
    el.addEventListener("click", (e) => {
      const g = e.target.closest("[data-g]");
      if (g) { S.group = g.dataset.g; S.pick = null; S.shown = PAGE; S.fresh = true; if (S.q) { S.q = ""; $("#tm-q").value = ""; } paint(); return; }
      const p = e.target.closest("[data-p]");
      if (p) { S.pick = p.dataset.p; fan.querySelectorAll(".tm-p").forEach((x) => x.classList.toggle("is-on", x === p)); paintDetail(); wire(); if (!WIDE.matches) det.scrollIntoView({ block: "nearest", behavior: STILL.matches ? "auto" : "smooth" }); return; }
      if (e.target.closest("[data-more]")) { const sc = $("#tm-fanlist").scrollTop; S.shown += PAGE; paintFan(); $("#tm-fanlist").scrollTop = sc; wire(); return; }
      const o = e.target.closest("[data-open]");
      if (o) { S.group = o.dataset.open; S.pick = null; S.shown = PAGE; S.fresh = true; S.q = ""; $("#tm-q").value = ""; paint(); gBox.querySelector(".is-on")?.scrollIntoView({ block: "nearest" }); return; }
      const n = e.target.closest("[data-net]");
      if (n && ctx.goNetwork) ctx.goNetwork(n.dataset.net);
    });
    let qt = 0;
    $("#tm-q").addEventListener("input", (e) => {
      clearTimeout(qt);
      qt = setTimeout(() => { S.q = e.target.value.trim().toLowerCase(); S.shown = PAGE; S.fresh = true; paint(); }, 120);
    });
    gBox.addEventListener("scroll", wire, { passive: true });
    if (window.ResizeObserver) new ResizeObserver(wire).observe(body);
    WIDE.addEventListener("change", wire);

    paint();
  }

  root.OTMTeamMap = { render };
})(window);
