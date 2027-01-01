// Member portal: dashboard, journal, tools, IB network, profile.
(function () {
  const I = window.OTMI18n, S = window.OTMStats, C = window.OTMCharts, cfg = window.OTM_CONFIG;
  const { t, fmt } = I;
  const esc = C.esc;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  const state = {
    store: null, me: null, accounts: [], trades: [], setups: [], days: [], desk: [], events: [], upline: null, downline: null, links: [], teamLinks: [],
    f: { account: "all", broker: "all", period: "month", side: "all", outcome: "all", symbol: "all" },
    eq: "cum", cal: null, shown: 25, timer: null, netQuery: "", lb: { period: "week", type: "live" }
  };

  const ICON = {
    signals: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M9.4 12a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0 -5.2 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7.5 7.5a6.4 6.4 0 0 0 0 9"/><path d="M16.5 7.5a6.4 6.4 0 0 1 0 9"/><path d="M4.6 4.6a10.5 10.5 0 0 0 0 14.8"/><path d="M19.4 4.6a10.5 10.5 0 0 1 0 14.8"/><path d="M9.4 12a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0 -5.2 0z"/></g></svg>',
    dashboard: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M5.5 3.5h3.5a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-3.5a2 2 0 0 1 -2 -2v-4a2 2 0 0 1 2 -2z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5.5 3.5h3.5a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-3.5a2 2 0 0 1 -2 -2v-4a2 2 0 0 1 2 -2z"/><path d="M15 3.5h3.5a2 2 0 0 1 2 2v1a2 2 0 0 1 -2 2h-3.5a2 2 0 0 1 -2 -2v-1a2 2 0 0 1 2 -2z"/><path d="M15 10.5h3.5a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-3.5a2 2 0 0 1 -2 -2v-6a2 2 0 0 1 2 -2z"/><path d="M5.5 13.5h3.5a2 2 0 0 1 2 2v3a2 2 0 0 1 -2 2h-3.5a2 2 0 0 1 -2 -2v-3a2 2 0 0 1 2 -2z"/></g></svg>',
    journal: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M5.7 3h1.1a1.2 1.2 0 0 1 1.2 1.2v15.6a1.2 1.2 0 0 1 -1.2 1.2h-1.1a1.2 1.2 0 0 1 -1.2 -1.2v-15.6a1.2 1.2 0 0 1 1.2 -1.2z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7.0 3h10.0a2.5 2.5 0 0 1 2.5 2.5v13.0a2.5 2.5 0 0 1 -2.5 2.5h-10.0a2.5 2.5 0 0 1 -2.5 -2.5v-13.0a2.5 2.5 0 0 1 2.5 -2.5z"/><path d="M8 3v18"/><path d="M11 16.5l2.3-3 2 1.6 2.2-3.4"/><path d="M11 7.5h5.5"/></g></svg>',
    leaderboard: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M7.5 3.5h9v5.5a4.5 4.5 0 0 1-9 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7.5 3.5h9v5.5a4.5 4.5 0 0 1-9 0z"/><path d="M7.5 5.5H4.5a3 3 0 0 0 3 4M16.5 5.5h3a3 3 0 0 1-3 4"/><path d="M12 13.5v3.5"/><path d="M8 21h8M9.2 21l.6-4h4.4l.6 4"/></g></svg>',
    wins: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M17 4.5h1a1 1 0 0 1 1 1v11.5a1 1 0 0 1 -1 1h-1a1 1 0 0 1 -1 -1v-11.5a1 1 0 0 1 1 -1z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 20.5h17"/><path d="M6 12h1a1 1 0 0 1 1 1v4a1 1 0 0 1 -1 1h-1a1 1 0 0 1 -1 -1v-4a1 1 0 0 1 1 -1z"/><path d="M11.5 8.5h1a1 1 0 0 1 1 1v7.5a1 1 0 0 1 -1 1h-1a1 1 0 0 1 -1 -1v-7.5a1 1 0 0 1 1 -1z"/><path d="M17 4.5h1a1 1 0 0 1 1 1v11.5a1 1 0 0 1 -1 1h-1a1 1 0 0 1 -1 -1v-11.5a1 1 0 0 1 1 -1z"/></g></svg>',
    indicator: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M16.3 6h1.4a0.8 0.8 0 0 1 0.8 0.8v4.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-4.4a0.8 0.8 0 0 1 0.8 -0.8z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4v3M7 14v3M12 7v2M12 15v2M17 3v3M17 12v3"/><path d="M6.3 7h1.4a0.8 0.8 0 0 1 0.8 0.8v5.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-5.4a0.8 0.8 0 0 1 0.8 -0.8z"/><path d="M11.3 9h1.4a0.8 0.8 0 0 1 0.8 0.8v4.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-4.4a0.8 0.8 0 0 1 0.8 -0.8z"/><path d="M16.3 6h1.4a0.8 0.8 0 0 1 0.8 0.8v4.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-4.4a0.8 0.8 0 0 1 0.8 -0.8z"/><path d="M3.5 20.5h17"/></g></svg>',
    tools: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M8.5 5.5h7a1 1 0 0 1 1 1v1.7999999999999998a1 1 0 0 1 -1 1h-7a1 1 0 0 1 -1 -1v-1.7999999999999998a1 1 0 0 1 1 -1z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7.6 2.8h8.8a2.6 2.6 0 0 1 2.6 2.6v13.2a2.6 2.6 0 0 1 -2.6 2.6h-8.8a2.6 2.6 0 0 1 -2.6 -2.6v-13.2a2.6 2.6 0 0 1 2.6 -2.6z"/><path d="M8.5 12.5h1M11.5 12.5h1M14.5 12.5h1M8.5 16h1M11.5 16h1M14.5 16h1"/></g></svg>',
    ibhq: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M15.2 9a1.8 1.8 0 1 0 3.6 0a1.8 1.8 0 1 0 -3.6 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7 3h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4v-10a4 4 0 0 1 4 -4z"/><path d="M7 16l3.2-4 2.8 2.2L17 9"/></g></svg>',
    network: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M9.5 5a2.5 2.5 0 1 0 5.0 0a2.5 2.5 0 1 0 -5.0 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9.5 5a2.5 2.5 0 1 0 5.0 0a2.5 2.5 0 1 0 -5.0 0z"/><path d="M2.8 19a2.2 2.2 0 1 0 4.4 0a2.2 2.2 0 1 0 -4.4 0z"/><path d="M9.8 19a2.2 2.2 0 1 0 4.4 0a2.2 2.2 0 1 0 -4.4 0z"/><path d="M16.8 19a2.2 2.2 0 1 0 4.4 0a2.2 2.2 0 1 0 -4.4 0z"/><path d="M12 7.5v9.3M12 12H5v4.8M12 12h7v4.8"/></g></svg>',
    desk: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M15.6 8.4l-2 5.2-5.2 2 2-5.2z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12a8.5 8.5 0 1 0 17.0 0a8.5 8.5 0 1 0 -17.0 0z"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2"/><path d="M15.6 8.4l-2 5.2-5.2 2 2-5.2z"/></g></svg>',
    trades: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M17.5 3l3 3.5h-6z"/><path class="ic-a" d="M17.5 21l-3-3.5h6z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h8M4 12h8M4 17h8"/><path d="M17.5 14.5V4.5"/><path d="M17.5 9.5v10"/></g></svg>',
    playbook: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M12.5 3h4.5v8l-2.25-1.7L12.5 11z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 5a2 2 0 0 1 2-2h12v15H7a2 2 0 0 0-2 2z"/><path d="M5 20a2 2 0 0 0 2 2h12v-4"/></g></svg>',
    diary: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M3.5 7.5a2.5 2.5 0 0 1 2.5-2.5h12a2.5 2.5 0 0 1 2.5 2.5V10h-17z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6.0 5h12.0a2.5 2.5 0 0 1 2.5 2.5v10.5a2.5 2.5 0 0 1 -2.5 2.5h-12.0a2.5 2.5 0 0 1 -2.5 -2.5v-10.5a2.5 2.5 0 0 1 2.5 -2.5z"/><path d="M8 3v4M16 3v4"/><path d="M7.5 14h3M7.5 17h6"/></g></svg>',
    share: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M6 7.5h8a2 2 0 0 1 2 2v1a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2v-1a2 2 0 0 1 2 -2z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7.5V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-2"/><path d="M6 7.5h8a2 2 0 0 1 2 2v9.5a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2v-9.5a2 2 0 0 1 2 -2z"/><path d="M7 17l2.2-2.6 2 1.5 2-2.7"/></g></svg>',
    prop: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M12 2.8l7.5 3v5.4c0 1-.15 2-.42 2.9H4.92A10 10 0 0 1 4.5 11.2V5.8z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.8l7.5 3v5.4c0 4.7-3.1 8.5-7.5 10-4.4-1.5-7.5-5.3-7.5-10V5.8z"/><path d="M8.7 12.2l2.3 2.3 4.4-4.8"/></g></svg>',
    profile: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M8.2 8a3.8 3.8 0 1 0 7.6 0a3.8 3.8 0 1 0 -7.6 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8.2 8a3.8 3.8 0 1 0 7.6 0a3.8 3.8 0 1 0 -7.6 0z"/><path d="M4.5 20.5c1.3-3.7 4.2-5.5 7.5-5.5s6.2 1.8 7.5 5.5"/></g></svg>'
  };
  // gold gradient the duotone icons fill with (one copy per page)
  if (!document.getElementById("otm-ic-g")) document.body.insertAdjacentHTML("afterbegin", '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs><linearGradient id="otm-ic-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--accent-hi)"/><stop offset=".55" style="stop-color:var(--accent)"/><stop offset="1" style="stop-color:var(--gold-deep)"/></linearGradient></defs></svg>');

  // ------------------------------------------------------------ helpers
  const money = (v, signed = true) => fmt.money(v, signed);
  const cls = (v) => (v > 0 ? "up" : v < 0 ? "down" : "");
  const pf = (v) => (v === Infinity ? "∞" : fmt.num(v, 2));
  const initials = (n) => String(n || "?").trim().split(/\s+/).map((w) => w[0]).slice(0, 2).join("").toUpperCase();
  const brokerName = (id) => (cfg.BROKERS.find((b) => b.id === id) || { name: id }).name;
  const isIB = () => state.me && (state.me.role === "ib" || state.me.role === "owner");
  const approved = () => state.me && state.me.status === "approved";
  const accName = (a) => `${brokerName(a.broker)} · ${a.account_number}${a.account_type === "demo" ? " · Demo" : ""}`;
  const dur = (mins) => { const h = Math.floor(mins / 60), m = Math.round(mins % 60); if (!h) return I.lang === "th" ? `${m} นาที` : `${m}m`; return I.lang === "th" ? `${h} ชม. ${m} นาที` : `${h}h ${m}m`; };

  function toast(msg) {
    const el = $("#toast"); el.textContent = msg; el.classList.add("show");
    clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.remove("show"), 2600);
    setTimeout(pulseOk, 0);   // pages often re-render right after the toast: tick the button on the new page
  }
  const fail = (e) => { okRec = null; toast(t("app.error", { msg: e && e.message ? e.message : String(e) })); };

  // ------------------------------------------------------------ button feedback
  // Doherty threshold: a save button answers at once (a spinner after 120 ms) while the save travels.
  // Pulse to confirm: when the save lands and the button is still on screen, it turns green with a tick.
  // The label and the icon swap with a short blur crossfade.
  const WRITE = /^(add|update|delete|save|set|import|sync|remove|ibSave)/;
  const SPIN = '<svg viewBox="0 0 24 24" class="btn__spin" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="40 100"/></svg>';
  const TICK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  let pressed = null, pressedAt = 0, okRec = null;
  const press = (b) => { if (b && b.classList.contains("btn")) { pressed = b; pressedAt = performance.now(); } };
  document.addEventListener("click", (e) => press(e.target.closest && e.target.closest(".btn")), true);
  document.addEventListener("submit", (e) => press(e.submitter || e.target.querySelector('[type="submit"]')), true);
  function btnFx(b, st) {
    if (!b.querySelector(":scope > .btn__lbl") || !b.querySelector(":scope > .btn__fx")) {
      const l = document.createElement("span"); l.className = "btn__lbl";
      while (b.firstChild) l.appendChild(b.firstChild);
      const fx = document.createElement("span"); fx.className = "btn__fx"; fx.setAttribute("aria-hidden", "true");
      b.append(l, fx);
    }
    b.querySelector(":scope > .btn__fx").innerHTML = st === "busy" ? SPIN : st === "ok" ? TICK : "";
    b.classList.toggle("is-busy", st === "busy"); b.classList.toggle("is-ok", st === "ok");
    if (st === "busy") b.setAttribute("aria-busy", "true"); else b.removeAttribute("aria-busy");
    if (st === "ok") { clearTimeout(b._okT); b._okT = setTimeout(() => btnFx(b, ""), 1500); }
  }
  // where the same button will be after the page re-renders
  const locate = (b) => b.id ? "#" + CSS.escape(b.id)
    : b.form && b.form.id ? `#${CSS.escape(b.form.id)} [type="submit"]`
    : b.dataset.copy != null ? `[data-copy="${CSS.escape(b.dataset.copy)}"]` : null;
  function pulseOk() {
    if (!okRec || performance.now() - okRec.at > 4000) { okRec = null; return; }
    const b = okRec.el.isConnected ? okRec.el : okRec.sel && document.querySelector(okRec.sel);
    if (!b || b.closest(".modal:not(.show)")) return;
    if (!b.classList.contains("is-ok")) btnFx(b, "ok");
  }
  function flashOk(b) { okRec = { el: b, sel: locate(b), at: performance.now() }; pulseOk(); }
  function watchStore(store) {
    return new Proxy(store, {
      get(o, k) {
        const f = o[k];
        if (typeof f !== "function") return f;
        if (typeof k !== "string" || !WRITE.test(k)) return f.bind(o);
        return (...args) => {
          const b = pressed && pressed.isConnected && performance.now() - pressedAt < 1500 ? pressed : null;
          const p = f.apply(o, args);
          if (!b || !p || typeof p.then !== "function") return p;
          pressed = null;
          const slow = setTimeout(() => btnFx(b, "busy"), 120);
          p.then(() => { clearTimeout(slow); btnFx(b, ""); okRec = { el: b, sel: locate(b), at: performance.now() }; setTimeout(pulseOk, 0); },
            () => { clearTimeout(slow); btnFx(b, ""); });
          return p;
        };
      }
    });
  }

  // ------------------------------------------------------------ modal
  let lastFocus = null, modalTimer = 0, lastPoint = null;
  document.addEventListener("pointerdown", (e) => { lastPoint = { x: e.clientX, y: e.clientY, at: performance.now() }; }, true);
  function openModal(title, html, onMount) {
    const m = $("#modal");
    clearTimeout(modalTimer);   // a popup opened right after another closes must not be wiped by that close
    lastFocus = document.activeElement;
    $("#modal-title").textContent = title;
    $("#modal-body").innerHTML = html;
    m.hidden = false;
    const box = $(".modal__box", m), from = lastPoint && performance.now() - lastPoint.at < 900 ? lastPoint : null;
    if (from && innerWidth >= 720 && !STILL.matches && box.animate) {
      // expand the same element: the popup grows out of the spot that was pressed
      const r = box.getBoundingClientRect(), y0 = r.top - 24;   // the box starts 24px low (CSS)
      const ox = Math.max(0, Math.min(r.width, from.x - r.left)), oy = Math.max(0, Math.min(r.height, from.y - y0));
      box.style.transition = "none";
      box.animate([{ transform: "scale(.86)", opacity: 0, transformOrigin: `${ox}px ${oy}px` }, { transform: "none", opacity: 1, transformOrigin: `${ox}px ${oy}px` }],
        { duration: 300, easing: "cubic-bezier(.23,1,.32,1)" }).finished.then(() => { box.style.transition = ""; }, () => { box.style.transition = ""; });
    }
    requestAnimationFrame(() => m.classList.add("show"));
    document.body.style.overflow = "hidden";
    if (onMount) onMount($("#modal-body"));
    const first = $("#modal-body input, #modal-body select, #modal-body textarea, #modal-body button");
    (first || $(".modal__x")).focus();
  }
  function closeModal() {
    const m = $("#modal"); m.classList.remove("show");
    modalTimer = setTimeout(() => { m.hidden = true; $("#modal-body").innerHTML = ""; }, 220);
    document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }

  // ------------------------------------------------------------ shell
  // [id, label key, menu group]
  const routes = () => {
    const r = [["dashboard", "app.dashboard", ""], ["signals", "app.signals", "sig"], ["desk", "app.desk", "sig"],
      ["journal", "app.jover", "jr"], ["trades", "app.trades", "jr"], ["playbook", "app.playbook", "jr"], ["diary", "app.diary", "jr"], ["share", "app.share", "jr"],
      ["prop", "app.prop", "tools"], ["leaderboard", "app.leaderboard", "tools"], ["wins", "app.wins", "tools"], ["tools", "app.tools", "tools"]];
    if (window.OTMIndicators && window.OTMIndicators.has()) r.splice(r.length - 1, 0, ["indicator", "app.indicator", "tools"]);
    if (isIB()) { r.splice(1, 0, ["ibhq", "app.ibhq", ""]); r.push(["network", "app.network", "tools"]); }
    r.push(["profile", "app.profile", "acc"]);
    return r;
  };
  // the member's setup checklist (dashboard card and the progress bar under their name)
  function setupSteps() {
    const m = state.me;
    const steps = [
      ["dash.step.ok", approved(), "#profile", "dash.step.ok.d"],
      ["dash.step.tg", !!m.telegram, "#profile", "dash.step.tg.d"],
      ["dash.step.acc", state.accounts.length > 0, "#profile", "dash.step.acc.d"],
      ["dash.step.import", state.trades.length > 0, "#journal", "dash.step.import.d"],
      ["dash.step.note", state.trades.some((x) => x.note || x.feeling || x.lesson || x.setup_id), "#trades", "dash.step.note.d"]
    ];
    if (isIB()) steps.push(["dash.step.share", (state.downline || []).length > 0, "#network", "dash.step.share.d"]);
    return steps;
  }
  function renderShell() {
    const m = state.me;
    const roleBadge = { member: "", ib: "badge--gold", owner: "badge--gold" }[m.role];
    const steps = setupSteps(), done = steps.filter((s) => s[1]).length;
    $("#me").innerHTML = `<a class="me__av" href="#profile" aria-label="${esc(m.full_name || m.email)}"><span class="avatar">${esc(initials(m.full_name))}</span></a>
      <div class="me__txt"><b>${esc(m.full_name || m.email)}</b><span class="me__meta"><span class="badge ${roleBadge}">${t("app.role." + m.role)}</span><small>${t("app.setup", { n: done, m: steps.length })}</small></span>
      <span class="me__bar" aria-hidden="true"><i style="width:${(done / steps.length) * 100}%"></i></span></div>`;
    const cur = currentRoute();
    const nav = $("#nav"), list = routes(), closed = navClosed();
    // the menu is rebuilt only when its items, language or open groups change, so the gold pill can glide
    const key = [document.documentElement.lang, list.map((r) => r[0]).join(), [...closed].join()].join("|");
    if (nav.dataset.key !== key) {
      nav.dataset.key = key;
      const link = ([id, k]) => `<a href="#${id}"${id === "ibhq" ? ' class="nav__hq"' : ""}>${ICON[id]}<span>${t(k)}</span>${id === "signals" ? '<em class="nav__live">LIVE</em>' : id === "ibhq" ? '<em class="nav__ib">IB</em>' : ""}</a>`;
      const groups = [];
      list.forEach((r) => { const last = groups[groups.length - 1]; if (last && last.g === r[2]) last.items.push(r); else groups.push({ g: r[2], items: [r] }); });
      nav.innerHTML = '<span class="nav__pill" aria-hidden="true"></span>' + groups.map(({ g, items }) => !g ? items.map(link).join("") :
        `<div class="nav__g${closed.has(g) ? " is-closed" : ""}" data-g="${g}"><button type="button" class="nav__grp" aria-expanded="${!closed.has(g)}" aria-controls="ng-${g}" aria-label="${esc(t("nav.grp.toggle", { g: t("app.grp." + g) }))}"><span>${t("app.grp." + g)}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8 10 4 4 4-4"/></svg></button>
          <div class="nav__sub" id="ng-${g}"><div class="nav__in">${items.map(link).join("")}</div></div></div>`).join("");
      nav.classList.add("has-pill");
      if (navRO) { navRO.disconnect(); navRO.observe(nav); $$(".nav__g", nav).forEach((g) => navRO.observe(g)); }
    }
    $$("a", nav).forEach((a) => { if (a.getAttribute("href") === "#" + cur) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
    pillTo(cur, false);
    $("#demo-badge").hidden = state.store.live;
    const r = routes().find(([id]) => id === cur);
    $("#page-title").textContent = r ? t(r[1]) : "";
    document.title = `${r ? t(r[1]) : ""} | Order The Market`;
    I.apply($(".sidebar"));
    // on phones the menu is an icon rail with the words hidden: keep a name on every control
    document.querySelectorAll(".sidebar__foot a, .sidebar__foot button").forEach((el) => {
      const s = el.querySelector("span"); if (s) { el.setAttribute("aria-label", s.textContent.trim()); el.title = s.textContent.trim(); }
    });
    I.apply($(".topbar"));
  }
  function currentRoute() {
    const h = location.hash.replace("#", "") || "dashboard";
    return routes().some(([id]) => id === h) ? h : "dashboard";
  }
  function setMenu(open) {
    $("#sidebar").classList.toggle("open", open);
    $("#scrim").classList.toggle("show", open);
    $("#menu-btn").setAttribute("aria-expanded", String(open));
  }

  function render() {
    clearInterval(state.timer);
    renderShell();
    const v = $("#view");
    const r = currentRoute();
    ({ dashboard, ibhq, signals, desk, journal, trades, playbook, diary, share, prop, leaderboard, wins, tools, network, profile, indicator })[r](v);
    v.focus({ preventScroll: true });
    if (r !== state.shownRoute) { state.shownRoute = r; if (!document.documentElement.classList.contains("intro")) enterView(v); }
  }

  // ---- side menu: groups that fold away, and a gold pill that glides to the open page ----
  const navClosed = () => { try { return new Set(JSON.parse(lsRaw("otm_nav_closed") || "[]")); } catch { return new Set(); } };
  const railNow = () => matchMedia("(max-width: 1023.98px)").matches || document.documentElement.classList.contains("nav-mini");
  function pillTo(id, glide) {
    const nav = $("#nav"), pill = nav && $(".nav__pill", nav);
    if (!pill) return;
    const a = nav.querySelector(`a[href="#${id}"]`);
    const hidden = !a || (!railNow() && a.closest(".nav__g.is-closed"));
    pill.style.opacity = hidden ? "0" : "1";
    if (hidden) return;
    const nr = nav.getBoundingClientRect(), ar = a.getBoundingClientRect();
    const top = ar.top - nr.top + nav.scrollTop, h = ar.height;
    // the list scrolls on short screens: bring the open page into view
    if (top < nav.scrollTop || top + h > nav.scrollTop + nav.clientHeight) nav.scrollTo({ top: Math.max(0, top - nav.clientHeight / 3), behavior: glide && !STILL.matches ? "smooth" : "auto" });
    const cs = getComputedStyle(pill), fromTop = parseFloat(cs.top) || 0, fromH = parseFloat(cs.height) || 0;
    pill.style.top = top + "px"; pill.style.height = h + "px";
    if (!glide || STILL.matches || !fromH || Math.abs(fromTop - top) < 2) return;
    // glide on transform only (no layout work per frame), short and interruptible
    pill.getAnimations().forEach((x) => x.cancel());
    pill.animate([{ transform: `translateY(${fromTop - top}px)` }, { transform: "none" }], { duration: 220, easing: "cubic-bezier(0.23, 1, 0.32, 1)" });
  }
  let navRO = null;
  function navGroups() {
    const nav = $("#nav");
    nav.addEventListener("click", (e) => {
      const b = e.target.closest(".nav__grp"); if (!b || railNow()) return;
      const g = b.parentElement.dataset.g, closed = navClosed();
      if (closed.has(g)) closed.delete(g); else closed.add(g);
      lsPut("otm_nav_closed", JSON.stringify([...closed]));
      b.parentElement.classList.toggle("is-closed", closed.has(g));
      b.setAttribute("aria-expanded", String(!closed.has(g)));
      nav.dataset.key = [document.documentElement.lang, routes().map((r) => r[0]).join(), [...closed].join()].join("|");
    });
    // keep the pill on its page while groups open and close or the menu folds
    // and show a soft fade at the bottom while more of the list is below
    const more = () => { nav.classList.toggle("has-more", nav.scrollHeight - nav.scrollTop - nav.clientHeight > 4); nav.classList.toggle("is-cut-top", nav.scrollTop > 4); };
    nav.addEventListener("scroll", more, { passive: true });
    if (window.ResizeObserver) { navRO = new ResizeObserver(() => { pillTo(currentRoute(), false); more(); }); navRO.observe(nav); }
    const note = $("#side-note");
    if (note) {
      if (lsRaw("otm_note_off") === "1") note.hidden = true;
      $("#side-note-x").addEventListener("click", () => { note.hidden = true; lsPut("otm_note_off", "1"); });
    }
  }
  // the panel's sides curve in a little; the clip and the hairline edge are drawn to its live size
  function curveSidebar() {
    const side = $("#sidebar"), frame = $("#side-frame"); if (!side || !frame || !window.ResizeObserver) return;
    const path = $("path", frame);
    const shape = (w, h, x0 = 0, y0 = 0) => {
      const r = w < 100 ? 20 : 26, b = Math.min(7, w * 0.045), m = y0 + h / 2, R = x0 + w, B = y0 + h;
      return `M${x0 + r} ${y0}H${R - r}Q${R} ${y0} ${R} ${y0 + r}Q${R - 2 * b} ${m} ${R} ${B - r}Q${R} ${B} ${R - r} ${B}H${x0 + r}Q${x0} ${B} ${x0} ${B - r}Q${x0 + 2 * b} ${m} ${x0} ${y0 + r}Q${x0} ${y0} ${x0 + r} ${y0}Z`;
    };
    new ResizeObserver(() => {
      const w = side.offsetWidth, h = side.offsetHeight; if (!w || !h) return;
      side.style.clipPath = `path("${shape(w, h)}")`;
      path.setAttribute("d", shape(w - 1, h - 1, 0.5, 0.5));
    }).observe(side);
  }

  // ---- motion: a page settles in card by card, its numbers count up, bars rise and lines draw ----
  const STILL = matchMedia("(prefers-reduced-motion: reduce)");
  const COUNT_SEL = ".kpi__val, .jt__val, .dlast__pips, .dlast__num b, .c-num, .dmc__score b, .lb-num, .bn-num, .gauge__num, .count";
  function countUp(root) {
    if (STILL.matches || !countOn) return;
    root.querySelectorAll(COUNT_SEL).forEach((el, i) => {
      if (el.dataset.counted || el.children.length) return;
      const txt = el.textContent, m = txt.match(/\d[\d,]*(\.\d+)?/);
      if (!m || txt.length > 28) return;
      const target = parseFloat(m[0].replace(/,/g, ""));
      if (!isFinite(target) || target === 0) return;
      el.dataset.counted = "1";
      const dec = m[1] ? m[1].length - 1 : 0, comma = m[0].includes(",");
      const pre = txt.slice(0, m.index), post = txt.slice(m.index + m[0].length);
      const show = (x) => (comma ? x.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }) : x.toFixed(dec));
      // timed by an empty Web Animation so it shares the page's animation clock
      const clock = el.animate([], { duration: 700 + Math.min(i, 6) * 40 });
      const step = () => {
        const p = clock.effect.getComputedTiming().progress;
        if (p === null) return;
        el.textContent = pre + show(target * (1 - Math.pow(1 - p, 3))) + post;
        if (p < 1) requestAnimationFrame(step);
      };
      el.textContent = pre + show(0) + post;
      requestAnimationFrame(step);
      clock.finished.then(() => { el.textContent = txt; }, () => { el.textContent = txt; });
    });
  }
  // numbers count up only the first time each page is opened in this visit; after that they show at once
  const seenViews = new Set();
  let countOn = true;
  function enterView(v) {
    if (STILL.matches) return;
    countOn = !seenViews.has(location.hash); seenViews.add(location.hash);
    if (!countOn) return;   // frequency of use: pages opened again in this visit appear instantly
    const parts = [];
    [...v.children].forEach((c) => { if (c.classList.contains("grid")) parts.push(...c.children); else parts.push(c); });
    parts.forEach((c, i) => { c.classList.add("v-in"); c.style.setProperty("--i", Math.min(i, 8)); });
    v.classList.remove("is-enter"); void v.offsetWidth; v.classList.add("is-enter");
    countUp(v);
    // pages that fill in a moment later (signals, prop firms) still get their numbers counted
    const mo = new MutationObserver((list) => list.forEach((r) => r.addedNodes.forEach((n) => { if (n.nodeType === 1) countUp(n.parentElement || n); })));
    mo.observe(v, { childList: true, subtree: true });
    const token = (enterView.n = (enterView.n || 0) + 1);
    const done = () => { if (token !== enterView.n) return; mo.disconnect(); v.classList.remove("is-enter"); v.querySelectorAll(".v-in").forEach((c) => c.classList.remove("v-in")); };
    const wait = v.animate([], { duration: 1000 });
    wait.finished.then(done, done);
  }
  // page change: swap straight away. Members change pages many times a day, so the old page doesn't
  // animate out; only the new page settles in (enterView)
  function leaveView(go) { go(); }
  // first open in this browser session: the cover opens from the centre once the portal is ready
  const T0 = performance.now();
  function intro() {
    const s = $("#splash"), html = document.documentElement;
    if (!s) return;
    if (!html.classList.contains("intro")) { s.remove(); return; }
    try { sessionStorage.setItem("otm_intro", "1"); } catch { /* blocked */ }
    const open = () => {
      const w = innerWidth, h = innerHeight, cx = w / 2, cy = h / 2, R = Math.hypot(w, h) / 2 + 4;
      const hole = (r) => `path(evenodd, "M0 0H${w}V${h}H0Z M${cx - r} ${cy}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0Z")`;
      s.classList.add("is-out");
      enterView($("#view"));
      const a = s.animate([{ clipPath: hole(0.5) }, { clipPath: hole(R) }], { duration: 950, delay: 120, easing: "cubic-bezier(.65,0,.25,1)", fill: "forwards" });
      const end = () => { html.classList.remove("intro"); s.remove(); };
      a.finished.then(end, end);
    };
    const wait = Math.max(0, 1300 - (performance.now() - T0));
    if (wait) s.animate([], { duration: wait }).finished.then(open, open); else open();
  }


  async function reload(what = ["accounts", "trades"]) {
    const st = state.store;
    const jobs = [];
    if (what.includes("accounts")) jobs.push(st.listAccounts().then((a) => { state.accounts = a; }));
    if (what.includes("trades")) jobs.push(st.listTrades().then((tr) => { state.trades = tr; }));
    if (what.includes("upline")) jobs.push(st.myUpline().then((u) => { state.upline = u; }));
    if (what.includes("downline") && isIB()) jobs.push(st.myDownline().then((d) => { state.downline = d; }), st.listTeamLinks().then((l) => { state.teamLinks = l; }));
    if (what.includes("links")) jobs.push(st.listMyLinks().then((l) => { state.links = l; }));
    // journal setups and diary days: a missing table must not stop the portal from opening
    if (what.includes("desk")) jobs.push(st.listDesk().then((x) => { state.desk = x || []; }, () => { state.desk = []; }), st.listEvents().then((x) => { state.events = x || []; }, () => { state.events = []; }), st.listRecord ? st.listRecord().then((x) => { state.record = x || []; }, () => { state.record = []; }) : Promise.resolve(), st.listSignalLog ? st.listSignalLog().then((x) => { state.sigLog = x || []; }, () => { state.sigLog = []; }) : Promise.resolve(), state.me && state.me.role === "owner" && st.newsxStatus ? st.newsxStatus().then((x) => { state.nx = x; }, () => { state.nx = null; }) : Promise.resolve());
    if (what.includes("setups")) jobs.push(st.listSetups().then((x) => { state.setups = x || []; }, () => { state.setups = []; }));
    if (what.includes("days")) jobs.push(st.listDays().then((x) => { state.days = x || []; }, () => { state.days = []; }));
    await Promise.all(jobs);
  }

  const riskNote = () => `<p class="risk-note">${t("app.risk")}</p>`;

  function statusCard() {
    if (approved()) return "";
    const rej = state.me.status === "rejected";
    return `<section class="card kpi--hero">
      <h3>${t(rej ? "rejected.title" : "pending.title")} <span class="badge ${rej ? "badge--bad" : "badge--warn"}">${t("net.status." + state.me.status)}</span></h3>
      <p class="muted" style="margin-top:8px">${t(rej ? "rejected.lead" : "pending.lead")}</p>
      ${!rej ? `<p style="margin-top:10px">${state.upline ? esc(t("pending.upline", { name: state.upline.full_name })) : t("pending.noupline")}</p>` : ""}
      <a class="btn btn--ghost btn--sm" style="margin-top:14px" href="${esc(cfg.TELEGRAM_URL)}" target="_blank" rel="noopener">${t("app.contact")}</a>
    </section>`;
  }

  // ------------------------------------------------------------ dashboard
  const SESSIONS = [
    { id: "sydney", name: "Sydney", tz: "Australia/Sydney", open: 7, close: 16 },
    { id: "tokyo", name: "Tokyo", tz: "Asia/Tokyo", open: 9, close: 18 },
    { id: "london", name: "London", tz: "Europe/London", open: 8, close: 17 },
    { id: "newyork", name: "New York", tz: "America/New_York", open: 8, close: 17 }
  ];
  function tzParts(tz, d) {
    const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23", weekday: "short", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric" }).formatToParts(d).map((x) => [x.type, x.value]));
    return { wd: p.weekday, h: +p.hour, m: +p.minute, offset: (Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute) - Math.floor(d.getTime() / 6e4) * 6e4) / 6e4 };
  }
  function marketClosed(now) {
    const ny = tzParts("America/New_York", now);
    const mins = ny.h * 60 + ny.m;
    return ny.wd === "Sat" || (ny.wd === "Fri" && mins >= 17 * 60) || (ny.wd === "Sun" && mins < 17 * 60);
  }
  // where each market sits on the map, and its country code for the list
  const PLACES = {
    sydney: { lon: 151.21, lat: -33.87, cc: "AU", side: "left" },
    tokyo: { lon: 139.69, lat: 35.69, cc: "JP", side: "left" },
    london: { lon: -0.13, lat: 51.51, cc: "GB", side: "right" },
    newyork: { lon: -74.0, lat: 40.71, cc: "US", side: "left" }
  };
  // a gold landmark for each market city in the market-hours card
  const LANDMARK = {
    sydney: '<path fill="url(#otm-ic-g)" d="M2 23.2h28v2.4H2z"/><path fill="url(#otm-ic-g)" d="M4.5 27.4h23M7.5 29.4h17" stroke="url(#otm-ic-g)" stroke-width="1" stroke-linecap="round" fill="none"/> <path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M4.6 23.2C4.8 16.2 8.6 10.3 15.4 7.6 13.2 12 12.6 17.4 13.2 23.2z"/> <path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M10.6 23.2C10.9 17.2 14 12.4 20.2 10.2 18.2 14 17.6 18.6 18.2 23.2z"/> <path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M15.8 23.2C16.3 18.4 19.3 14.6 24.8 13.2 23 16.2 22.5 19.6 23 23.2z"/> <path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M21.2 23.2C21.7 20.2 24 17.8 28.2 17.2 26.8 19.2 26.2 21.2 26.6 23.2z"/>',
    tokyo: '<path fill="url(#otm-ic-g)" d="M2.5 6.6Q16 9.6 29.5 6.6L28.9 9.6Q16 12.2 3.1 9.6z"/> <path fill="url(#otm-ic-g)" d="M5.2 10.8h21.6v2.1H5.2zM6.4 14.4h19.2v2H6.4z"/> <path fill="url(#otm-ic-g)" d="M15 11h2v3.6h-2zM8.6 11.2h2.5v16.3H8.6zM20.9 11.2h2.5v16.3h-2.5z"/> <path fill="url(#otm-ic-g)" d="M7.9 27.3h3.9v1.9H7.9zM20.2 27.3h3.9v1.9h-3.9z"/>',
    london: '<g transform="translate(16 0) scale(1.3 1) translate(-16 0)"><path fill="url(#otm-ic-g)" d="M16 1.6l.9 5h-1.8z"/><path fill="url(#otm-ic-g)" d="M13.3 11 16 6.2 18.7 11z"/> <path fill="url(#otm-ic-g)" d="M13 11h6v2.6h-6z"/><path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M13.3 11.6h5.4"/> <path fill="url(#otm-ic-g)" fill-rule="evenodd" d="M12.4 13.6h7.2v6.6h-7.2zM16 14.6a2.3 2.3 0 1 0 0 4.6 2.3 2.3 0 1 0 0-4.6z"/> <path d="M16 16.9v-1.4M16 16.9l1 .6" stroke="url(#otm-ic-g)" stroke-width=".8" stroke-linecap="round" fill="none"/> <path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M13 20.2h6v8h-6zM15 20.6v7.2M17 20.6v7.2"/> <path fill="url(#otm-ic-g)" d="M11.4 28.2h9.2v2.2h-9.2z"/></g>',
    newyork: '<g transform="translate(15 0) scale(1.28 1) translate(-15 0)"><path fill="url(#otm-ic-g)" d="M19.6 1.6c1.5 1.4 1.6 3 .4 4.2-.9-1-1.3-2.3-.4-4.2z"/> <path fill="url(#otm-ic-g)" d="M18.9 6h1.6l-1.1 7.2h-1.8z"/> <path d="M12.2 9.2l-1-1.6M13.3 8.5l-.5-1.8M14.6 8.2V6.4M15.9 8.5l.6-1.8M16.9 9.2l1.1-1.5" stroke="url(#otm-ic-g)" stroke-width=".9" stroke-linecap="round" fill="none"/> <circle fill="url(#otm-ic-g)" cx="14.6" cy="10.8" r="1.8"/> <path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M12.3 13C11.3 17 10.8 20.6 10.4 24h8.4c-.5-3.4-.8-7-.8-11-1.9-.8-3.9-.8-5.7 0z"/> <path fill="url(#otm-ic-g)" stroke="rgba(12,6,8,.72)" stroke-width=".8" d="M9.7 15.2l2.6-.6.8 3.6-2.6.6z"/> <path fill="url(#otm-ic-g)" d="M9.4 24h10.4l-.5 2H9.9z"/><path fill="url(#otm-ic-g)" d="M8.3 26h12.6v4H8.3z"/></g>'
  };
  const ICON_SUN = `<svg viewBox="0 0 24 24" width="16" height="16" class="ic" aria-hidden="true"><path class="ic-a" d="M8 12a4 4 0 1 0 8 0a4 4 0 1 0 -8 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 12a4 4 0 1 0 8 0a4 4 0 1 0 -8 0z"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></g></svg>`;
  const ICON_MOON = `<svg viewBox="0 0 24 24" width="16" height="16" class="ic" aria-hidden="true"><path class="ic-a" d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></g></svg>`;
  const hhmm = (mins) => { const m = ((Math.round(mins) % 1440) + 1440) % 1440; return String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0"); };

  // where the sun is overhead right now (declination and longitude, in degrees)
  function sunNow(d) {
    const start = Date.UTC(d.getUTCFullYear(), 0, 0), day = (d.getTime() - start) / 864e5;
    const B = (2 * Math.PI * (day - 81)) / 364;
    const eot = 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B); // minutes
    const utcH = d.getUTCHours() + d.getUTCMinutes() / 60 + d.getUTCSeconds() / 3600;
    const lon = (((-15 * (utcH - 12 + eot / 60)) + 540) % 360) - 180;
    const dec = 23.44 * Math.sin(B);
    return { lon, dec: Math.abs(dec) < 0.2 ? (dec < 0 ? -0.2 : 0.2) : dec };
  }

  function mapSvg(now, rows) {
    const M = window.OTM_WORLD;
    if (!M) return "";
    const X = (lon) => ((lon + 180) / 360) * M.w, Y = (lat) => ((M.top - lat) / 360) * M.w;
    const sun = sunNow(now), rad = Math.PI / 180;
    // night side: for each longitude, the latitude where the sun sets
    const pts = [];
    for (let lon = -180; lon <= 180; lon += 3) {
      const lat = Math.atan(-Math.cos((lon - sun.lon) * rad) / Math.tan(sun.dec * rad)) / rad;
      pts.push(`${X(lon).toFixed(1)},${Math.max(-20, Math.min(M.h + 20, Y(lat))).toFixed(1)}`);
    }
    const edge = sun.dec > 0 ? M.h + 20 : -20;
    const night = `M-2,${edge} L${pts.join(" L")} L${M.w + 2},${edge} Z`;
    const sx = X(sun.lon), sy = Y(sun.dec);
    const cities = rows.map((r) => {
      const pl = PLACES[r.s.id], x = X(pl.lon), y = Y(pl.lat), left = pl.side === "left";
      return `<g class="wmap__city ${r.open ? "is-open" : ""}">
          ${r.open ? `<circle class="wmap__pulse" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="7"/>` : ""}
          <circle class="wmap__dot" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.open ? 5 : 4}"/>
          <text x="${(x + (left ? -12 : 12)).toFixed(1)}" y="${(y + 5).toFixed(1)}" text-anchor="${left ? "end" : "start"}">${r.s.name}</text>
        </g>`;
    }).join("");
    return `<svg class="wmap" viewBox="0 0 ${M.w} ${M.h}" role="img" aria-label="${esc(t("dash.map"))}" preserveAspectRatio="xMidYMid slice">
        <defs>
          <filter id="wmap-soft" x="-5%" y="-10%" width="110%" height="120%"><feGaussianBlur stdDeviation="9"/></filter>
          <linearGradient id="wmap-sun" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" style="stop-color:var(--accent-hi)" stop-opacity="0"/><stop offset=".5" style="stop-color:var(--accent-hi)" stop-opacity=".85"/><stop offset="1" style="stop-color:var(--accent-hi)" stop-opacity="0"/>
          </linearGradient>
          <radialGradient id="wmap-glow"><stop offset="0" style="stop-color:var(--gold-pale)"/><stop offset=".35" style="stop-color:var(--accent)" stop-opacity=".55"/><stop offset="1" style="stop-color:var(--accent)" stop-opacity="0"/></radialGradient>
        </defs>
        <path class="wmap__land" d="${M.d}"/>
        <path class="wmap__night" d="${night}" filter="url(#wmap-soft)"/>
        <rect x="${(sx - 1).toFixed(1)}" y="0" width="2" height="${M.h}" fill="url(#wmap-sun)"/>
        <circle cx="${sx.toFixed(1)}" cy="${sy.toFixed(1)}" r="30" fill="url(#wmap-glow)"/>
        <circle cx="${sx.toFixed(1)}" cy="${sy.toFixed(1)}" r="4" fill="#FFF3CC"/>
        ${cities}
      </svg>`;
  }

  function hoursHtml() {
    const now = new Date();
    const localOff = -now.getTimezoneOffset();
    const weekend = marketClosed(now);
    const localNow = now.getHours() * 60 + now.getMinutes();
    const rows = SESSIONS.map((s) => {
      const p = tzParts(s.tz, now);
      const cur = p.h * 60 + p.m, o = s.open * 60, c = s.close * 60;
      const open = !weekend && cur >= o && cur < c;
      const until = open ? c - cur : (o - cur + 1440) % 1440;
      const startLocal = ((o - p.offset + localOff) % 1440 + 1440) % 1440;
      const len = c - o;
      const segs = startLocal + len <= 1440 ? [[startLocal, len]] : [[startLocal, 1440 - startLocal], [0, startLocal + len - 1440]];
      return { s, open, until, startLocal, len, segs };
    });
    const nOpen = rows.filter((r) => r.open).length;
    const soon = (r) => !weekend && !r.open && r.until <= 60;
    // share of each bar piece already used up (open markets only): the used part dims, the time left stays bright
    const segP = (r, i) => { if (!r.open) return 0; const done = r.len - r.until, from = i ? r.segs[0][1] : 0; return Math.max(0, Math.min(1, (done - from) / r.segs[i][1])); };
    const list = rows.map((r) => `<li class="mk ${r.open ? "is-open" : ""}${soon(r) ? " is-soon" : ""}">
        <span class="mk__icon">${LANDMARK[r.s.id] ? `<svg class="mk__lm" viewBox="0 0 32 32" aria-hidden="true">${LANDMARK[r.s.id]}</svg>` : r.open ? ICON_SUN : ICON_MOON}</span>
        <span class="mk__cc">${PLACES[r.s.id].cc}</span>
        <b class="mk__name">${r.s.name}</b>
        <span class="mk__state">${weekend ? t("dash.closed") : r.open ? t("dash.closesIn", { t: dur(r.until) }) : t("dash.opensIn", { t: dur(r.until) })}</span>
        <span class="mk__track" aria-hidden="true">${r.segs.map(([a, l], i) => `<i class="mk__seg" style="left:${(a / 14.4).toFixed(2)}%;width:${(l / 14.4).toFixed(2)}%;--p:${(segP(r, i) * 100).toFixed(1)}%"></i>`).join("")}<i class="mk__now" style="left:${(localNow / 14.4).toFixed(2)}%"></i></span>
        <span class="mk__range">${t("dash.localRange", { a: hhmm(r.startLocal), b: hhmm(r.startLocal + r.len) })}</span>
      </li>`).join("");
    return `<div class="market__head">
        <span class="market__icon"><svg viewBox="0 0 24 24" width="20" height="20" class="ic" aria-hidden="true"><path class="ic-a" d="M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0z"/><path d="M3 12h18"/><path d="M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/></g></svg></span>
        <div><h3>${t("dash.hours")}</h3><p class="card__sub">${t("dash.hours.local")}</p></div>
        <span class="badge ${nOpen ? "badge--gold" : ""}">${weekend ? t("dash.weekendShort") : nOpen ? t("dash.openCount", { n: nOpen }) : t("dash.allClosed")}</span>
      </div>
      <div class="market__body">
        <div class="market__map">${mapSvg(now, rows)}</div>
        <ul class="mk-list">${list}</ul><p class="mk-key" aria-hidden="true"><span><i class="mk-key__now"></i>${t("dash.key.now")}</span><span><i class="mk-key__left"></i>${t("dash.key.left")}</span><span><i class="mk-key__gone"></i>${t("dash.key.gone")}</span><span><i class="mk-key__hrs"></i>${t("dash.key.closed")}</span></p>
      </div>
      ${weekend ? `<p class="muted" style="font-size:.86rem;margin:12px 0 0">${t("dash.weekend")}</p>` : ""}`;
  }

  // dashboard: welcome, market hours + latest signal result, signal rooms, setup checklist, home-screen tip
  // room icons: line drawings in the same stroke style as the menu (no emoji)
  const ROOM_SVG = {
    swing: '<path class="ic-a" d="M21 7l-.4 6.2-5.8-5.8z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 17l5.5-5.5 4 4L20 8.5"/></g>',
    scalp: '<path class="ic-a" d="M13.5 2.5L4.5 14h7l-1 7.5 9-11.5h-7z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13.5 2.5L4.5 14h7l-1 7.5 9-11.5h-7z"/></g>',
    rr: '<path class="ic-a" d="M9.8 12a2.2 2.2 0 1 0 4.4 0a2.2 2.2 0 1 0 -4.4 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0z"/><path d="M6.8 12a5.2 5.2 0 1 0 10.4 0a5.2 5.2 0 1 0 -10.4 0z"/></g>',
    hype: '<path class="ic-a" d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0z"/><path d="M9.5 7.5h3.8a2.2 2.2 0 0 1 0 4.5H9.5zM9.5 12h4.4a2.25 2.25 0 0 1 0 4.5H9.5zM9.5 7.5v9M11 6v1.5M11 16.5V18"/></g>'
  };
  const roomIcon = (id, size = 20) => `<svg class="room-ic ic" viewBox="0 0 24 24" width="${size}" height="${size}" aria-hidden="true">${ROOM_SVG[id] || '<circle cx="12" cy="12" r="3" fill="currentColor"/>'}</svg>`;
  const pipsTxt = (v) => (v > 0 ? "+" : v < 0 ? "−" : "") + fmt.num(Math.abs(Math.round(v)), 0) + " pips";
  const shortDate = (iso) => fmt.date(iso + "T12:00:00", { day: "numeric", month: "short" });
  function homeTip() {
    let off = false; try { off = localStorage.getItem("otm_home_tip") === "off"; } catch { /* blocked */ }
    const standalone = matchMedia("(display-mode: standalone)").matches || navigator.standalone;
    if (off || standalone) return "";
    const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    const steps = ios ? ["dash.home.ios1", "dash.home.ios2", "dash.home.ios3"] : ["dash.home.and1", "dash.home.and2", "dash.home.and3"];
    return `<section class="card dhome" id="home-tip">
      <div class="dcard-h"><span class="dic dic--pink"><svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M9.3 5h5.4a1 1 0 0 1 1 1v9a1 1 0 0 1 -1 1h-5.4a1 1 0 0 1 -1 -1v-9a1 1 0 0 1 1 -1z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9.1 2.5h5.8a2.6 2.6 0 0 1 2.6 2.6v13.8a2.6 2.6 0 0 1 -2.6 2.6h-5.8a2.6 2.6 0 0 1 -2.6 -2.6v-13.8a2.6 2.6 0 0 1 2.6 -2.6z"/><path d="M10.5 18.5h3"/></g></svg></span>
        <div><h3>${t("dash.home.t")}</h3><p class="card__sub">${t("dash.home.d")}</p></div>
        <button class="btn btn--quiet btn--sm dhome__x" type="button" data-home-off>${t("dash.home.later")}</button></div>
      <ol class="dhome__steps">${steps.map((k) => `<li>${t(k)}</li>`).join("")}</ol>
    </section>`;
  }
  function roomsHtml(list) {
    if (!list || !list.length) return "";
    const stat = (r) => r.kind === "days" ? t("dash.room.days", { p: pipsTxt(r.net), g: r.green, d: r.days })
      : r.id === "rr" && r.rr ? t("dash.room.r", { r: (r.rr.total >= 0 ? "+" : "−") + fmt.num(Math.abs(r.rr.total), 1) })
      : t("dash.room.wr", { w: fmt.num(r.wr, 0), p: pipsTxt(r.total) });
    return `<div class="dsec"><h2>${t("dash.rooms")}</h2><a href="#signals">${t("dash.rooms.all")} →</a></div>
      <div class="drooms">${list.map((r) => `<a class="droom" href="#signals" data-room="${r.id}">
        <span class="droom__ic">${roomIcon(r.id)}</span>
        <span class="droom__txt"><b>${esc(r.name)}</b><small class="${r.kind === "days" ? (r.net >= 0 ? "up" : "down") : r.total >= 0 ? "up" : "down"}">${stat(r)}</small></span>
        <i class="droom__go" aria-hidden="true">→</i></a>`).join("")}</div>`;
  }
  function periodRows(list, per) {
    const SD = window.OTM_SIGDAY, today = SD.sigDay(Date.now());   // Thai days (GMT+7), as on the signals page
    const from = per === "week" ? SD.sigMonday(today) : per === "month" ? today.slice(0, 8) + "01" : today;
    const span = per === "day" ? shortDate(today) : `${shortDate(from)} – ${shortDate(today)}`;
    return (list || []).filter((r) => r.byDay).map((r) => {
      const rows = r.byDay.filter((x) => x.date >= from && x.date <= today);
      const pips = rows.reduce((a, x) => a + x.pips, 0);
      const n = rows.every((x) => x.n != null) ? rows.reduce((a, x) => a + x.n, 0) : null;
      const sl = rows.reduce((a, x) => a + (x.losses || 0), 0);
      const sub = !rows.length ? t("dash.per.none") : [n != null ? t("dash.latest.n", { n }) : "", sl ? t("dash.per.sl", { n: sl }) : ""].filter(Boolean).join(" · ");
      const rr = rows.filter((x) => x.r != null), R = rr.reduce((a, x) => a + x.r, 0);
      return `<li><span class="dlast__ic">${roomIcon(r.id, 18)}</span>
        <span>${esc(r.name)}<small>${sub}</small></span>${rows.length ? `<span class="dlast__num"><b class="${pips >= 0 ? "up" : "down"}">${pipsTxt(pips)}</b>${rr.length ? `<small class="${R >= 0 ? "up" : "down"}" title="${esc(t("dash.per.rTip", { n: rr.length }))}">${R >= 0 ? "+" : ""}${fmt.num(R, 1)}R</small>` : ""}</span>` : `<b class="muted">–</b>`}</li>`;
    }).join("") + `<li class="dlast__span"><small>${span}</small></li>`;
  }
  function latestHtml(list) {
    // newest closed signal across rooms: by day, then by the time the bot recorded it
    const when = (L) => L.date + "|" + (L.at || "");
    const pick = (list || []).filter((r) => r.last).sort((a, b) => when(b.last).localeCompare(when(a.last)) || (a.kind === "days") - (b.kind === "days"))[0];
    const hhmm = (iso) => { try { return new Date(iso).toLocaleTimeString(I.lang === "th" ? "th-TH" : "en-GB", { hour: "2-digit", minute: "2-digit" }); } catch (e) { return ""; } };
    const stamp = pick ? shortDate(pick.last.date) + (pick.last.at ? " · " + hhmm(pick.last.at) : "") : "";
    const head = `<div class="dcard-h"><span class="dic">${ICON.signals}</span><h3>${t("dash.latest")}</h3>${pick ? `<span class="badge badge--gold dcard-h__end">${stamp}</span>` : ""}</div>`;
    if (!pick) return head + `<p class="muted" style="margin-top:14px">${t("sig.soon")}</p>`;
    const L = pick.last;
    const what = pick.kind === "days" ? t("dash.latest.day") : `${esc(L.symbol)} ${esc(String(L.side).toUpperCase())}`;
    const sub = pick.kind === "days" ? t("dash.latest.dayd") : L.r != null ? t("dash.latest.rr", { r: fmt.num(L.r, 1) }) : "";
    return `${head}
      <p class="dlast__room">${roomIcon(pick.id, 14)} ${esc(pick.name.toUpperCase())} · ${what}</p>
      <b class="dlast__pips ${L.pips >= 0 ? "up" : "down"}">${pipsTxt(L.pips)}</b>
      ${sub ? `<p class="card__sub">${sub}</p>` : ""}
      <div class="dlast__per">
        <p class="dlast__cap">${t("dash.per.cap")}</p>
        <div class="seg seg--sm" role="group">${["day", "week", "month"].map((k) => `<button type="button" data-dper="${k}" aria-pressed="${(state.dashPer || "day") === k}">${t("dash.per." + k)}</button>`).join("")}</div>
      </div>
      <ul class="dlast__list" id="dlast-list">${periodRows(list, state.dashPer || "day")}</ul>
      <a class="btn btn--gold btn--sm dlast__go" href="#signals" data-room="${pick.id}">${t("dash.latest.all")} →</a>`;
  }
  function dashboard(v) {
    const m = state.me;
    const month = S.filterTrades(state.trades, { period: "month" });
    const st = S.compute(month);
    const all = S.compute(state.trades);
    const steps = setupSteps();
    const done = steps.filter((s) => s[1]).length;
    const next = steps.find((s) => !s[1]);

    v.innerHTML = `
      <div class="dhello"><p class="muted">${t("dash.welcome")},</p><h2>${esc(m.full_name || m.email)}</h2></div>
      ${statusCard()}
      <div class="grid grid--2 drow">
        <section class="card market market--compact" id="hours">${hoursHtml()}</section>
        <section class="card dlast" id="latest">${latestHtml(state.sigOverview)}</section>
      </div>
      <div id="rooms-strip">${roomsHtml(state.sigOverview)}</div>
      <section class="card dmc">
        <div class="dcard-h"><span class="dic"><svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M7.5 16.5c-1.5.3-2.8 1.6-3 3.5 1.9-.2 3.2-1.5 3.5-3z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4.5c2.5-1 4.5-1 5-.5s.5 2.5-.5 5l-6 6-4-4z"/><path d="M9 11L5.5 10 3.5 12l4 1.5M13 15l1 3.5-2 2-1.5-4"/><path d="M14.1 8.5a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0 -2.8 0z"/></g></svg></span>
          <div><h3>${t("dash.start")}</h3><p class="card__sub">${t("dash.start.sub")}</p></div>
          <div class="dmc__score"><b>${done}/${steps.length}</b><small>${t("dash.steps")}</small></div></div>
        <div class="dmc__bar" aria-hidden="true"><i style="width:${(done / steps.length) * 100}%"></i></div>
        <ul class="dmc__list">${steps.map(([k, ok, href, d]) => `<li class="${ok ? "done" : ""}"><i class="tick"></i><span>${ok ? `<b>${t(k)}</b>` : `<a href="${href}"><b>${t(k)}</b></a>`}<small>${t(d)}</small></span></li>`).join("")}</ul>
        ${next ? `<a class="btn btn--gold btn--sm" style="margin-top:16px" href="${next[2]}">${t(next[0])} →</a>` : ""}
      </section>
      ${homeTip()}
      <div class="grid grid--21">
        <section class="card kpi--hero">
          <h3>${t("dash.month")} <a class="btn btn--ghost btn--sm" href="#journal">${t("dash.toJournal")}</a></h3>
          ${st.count ? `<div class="score" style="margin-top:6px">${C.gauge(all.score, t("j.score"))}
            <div class="stack" style="--g:0">
              <div><span class="kpi__lbl">${t("j.total")}</span><span class="kpi__val ${cls(st.total)}">${money(st.total)}</span><span class="kpi__sub">${st.count} ${t("dash.trades")}</span></div>
              <div><span class="kpi__lbl">${t("j.wr")}</span><span class="kpi__val">${fmt.num(st.winRate, 1)}%</span></div>
            </div></div>` : `<p class="muted" style="margin-top:12px">${t("dash.noData")}</p>`}
        </section>
        <section class="card">
          <h3>${t("dash.upline")}</h3>
          ${state.upline ? `<div class="net-row__who" style="margin-top:14px"><span class="avatar">${esc(initials(state.upline.full_name))}</span><div><b>${esc(state.upline.full_name)}</b><small>${esc(state.upline.telegram || "")}</small></div></div>
            ${state.upline.telegram ? `<a class="btn btn--ghost btn--sm" style="margin-top:14px" target="_blank" rel="noopener" href="https://t.me/${esc(state.upline.telegram.replace(/^@/, ""))}">Telegram</a>` : ""}`
          : `<p class="muted" style="margin-top:10px">${t(m.role === "owner" ? "net.upline.none" : "pending.noupline")}</p>`}
        </section>
      </div>
      ${riskNote()}`;
    v.querySelectorAll("[data-room]").forEach((a) => a.addEventListener("click", () => { state.sigRoom = a.dataset.room; }));
    if (!v.dataset.dper) v.addEventListener("click", (e) => {
      const b = e.target.closest("[data-dper]"); if (!b || !state.sigOverview) return;
      state.dashPer = b.dataset.dper;
      b.parentElement.querySelectorAll("[data-dper]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
      const ul = $("#dlast-list"); if (ul) ul.innerHTML = periodRows(state.sigOverview, state.dashPer);
    });
    v.dataset.dper = "1";
    const off = v.querySelector("[data-home-off]");
    if (off) off.addEventListener("click", () => { try { localStorage.setItem("otm_home_tip", "off"); } catch { /* blocked */ } v.querySelector("#home-tip").remove(); });
    // signal rooms: computed once per visit (history + live bot results)
    if (!state.sigOverview && window.OTMSignals) {
      window.OTMSignals.overview().then((list) => {
        state.sigOverview = list;
        if (currentRoute() !== "dashboard") return;
        const L = $("#latest"), R = $("#rooms-strip");
        if (L) L.innerHTML = latestHtml(list);
        if (R) R.innerHTML = roomsHtml(list);
        v.querySelectorAll("[data-room]").forEach((a) => a.addEventListener("click", () => { state.sigRoom = a.dataset.room; }));
      }).catch(() => {});
    }
    state.timer = setInterval(() => { const h = $("#hours"); if (h) h.innerHTML = hoursHtml(); }, 30000);
  }

  // ------------------------------------------------------------ signal results (same view as the home page)
  function signals(v) {
    v.innerHTML = `<div class="view-head"><div><p class="muted">${t("sig.kicker")}</p><h2>${t("sig.title")}</h2></div></div>
      <div class="sig" data-signals></div>
      ${riskNote()}`;   // the per-signal chart section was taken off this page (owner, 27 Dec)
    const box = $("#sig-pos", v);
    let shown = "";
    if (window.OTMSignals) window.OTMSignals.render(v.querySelector("[data-signals]"), { room: state.sigRoom, onRoom: (room, from, to) => {
      if (!box || shown === room + "|" + from + "|" + to) return;
      box.hidden = room === "all";   // the position charts are per room
      if (room === "all") { shown = "all"; if (posCleanup) { posCleanup(); posCleanup = null; } box.innerHTML = ""; return; }
      shown = room + "|" + from + "|" + to; positions(box, room, from, to);
    } });
  }

  // each closed signal of a room, drawn as a position on gold candles
  let posCleanup = null;
  async function positions(box, room, from, to = "9999") {
    if (posCleanup) { posCleanup(); posCleanup = null; }
    box.innerHTML = `<div class="sp__head"><h3>${t("sp.title")}</h3><small class="muted">${t("sp.lead")}</small></div><p class="muted">${t("gc.loading")}</p>`;
    let list;
    try { list = await state.store.signalPositions(room); }
    catch (e) { box.innerHTML = `<div class="sp__head"><h3>${t("sp.title")}</h3></div><p class="muted">${t(e.message === "not-configured" ? "sp.notReady" : "sp.fail")}</p>`; return; }
    if (currentRoute() !== "signals") return;
    list = list.filter((p) => (!from || window.OTM_SIGDAY.sigDay(p.opened_at) >= from) && window.OTM_SIGDAY.sigDay(p.opened_at) <= to).sort((a, b) => b.opened_at.localeCompare(a.opened_at));
    if (!list.length) { box.innerHTML = `<div class="sp__head"><h3>${t("sp.title")}</h3></div><p class="muted">${t("sp.none")}</p>`; return; }
    const P = window.OTMPosChart, n2 = (x) => (x == null ? "–" : fmt.num(+x, 2));
    const when = (iso) => fmt.date(iso, { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
    const rr = (p) => (p.risk > 0 && p.pips != null ? p.pips / p.risk : null);
    const rrTxt = (r, sep = " : ") => (r == null ? "–" : r >= 0 ? `1${sep}${fmt.num(r, 1)}` : `${fmt.num(r, 1)}R`);   // a loss reads as −1.0R
    const held = (p) => { const m = Math.max(0, Math.round((Date.parse(p.closed_at) - Date.parse(p.opened_at)) / 60e3)), h = Math.floor(m / 60);
      return I.lang === "th" ? (h ? `${h} ชม. ${m % 60} น.` : `${m} นาที`) : (h ? `${h}h ${m % 60}m` : `${m}m`); };
    const zone = (p) => (p.entry2 != null && +p.entry2 !== +p.entry ? `${n2(Math.min(p.entry, p.entry2))} – ${n2(Math.max(p.entry, p.entry2))}` : n2(p.entry));
    let sel = list[0].id;
    const render = async () => {
      const p = list.find((x) => x.id === sel), ex = P.exitPrice(p), r = rr(p);
      box.innerHTML = `<div class="sp__head"><h3>${t("sp.title")}</h3><small class="muted">${t("sp.lead")}</small></div>
        <div class="sp__top"><span class="sp__side sp__side--${p.side}">${String(p.side).toUpperCase()}</span><b>XAUUSD</b><span class="muted">${when(p.opened_at)}</span>
          ${p.sample ? `<span class="badge badge--warn">${t("sp.sample")}</span>` : ""}<span class="muted sp__tf" id="sp-tf"></span></div>
        <div class="sp__chips">
          <div><span>Entry</span><b>${zone(p)}</b></div><div><span>SL</span><b class="down">${n2(p.sl)}</b></div>
          <div><span>${t("sp.exit")}</span><b class="gold">${n2(ex)}</b></div>
          <div><span>${t("sp.result")}</span><b class="${p.pips >= 0 ? "up" : "down"}">${p.pips > 0 ? "+" : ""}${fmt.num(p.pips, 0)} pips</b></div>
          <div><span>RR</span><b class="${r != null && r < 0 ? "down" : "gold"}">${rrTxt(r)}</b></div><div><span>${t("sp.held")}</span><b>${held(p)}</b></div>
        </div>
        <div class="sp__chart" id="sp-chart"><p class="muted sp__msg">${t("gc.loading")}</p></div>
        <p class="sp__note">${t("sp.note")}</p>
        <div class="sp__list" role="list">${list.map((x) => { const rx = rr(x); return `<button type="button" role="listitem" class="sp__row ${x.id === sel ? "is-on" : ""}" data-pos="${esc(x.id)}">
            <small>${when(x.opened_at)}</small><span class="sp__pill sp__pill--${x.side}">${String(x.side).toUpperCase()}</span>
            <small class="muted">Entry ${n2(x.entry)} · SL ${n2(x.sl)}</small>
            <b class="${x.pips >= 0 ? "up" : "down"}">${x.pips > 0 ? "+" : ""}${fmt.num(x.pips, 0)} pips</b><b class="${rx != null && rx < 0 ? "down" : "gold"}">${rx == null ? "" : rrTxt(rx, ":")}</b></button>`; }).join("")}</div>`;
      box.querySelectorAll("[data-pos]").forEach((b) => b.addEventListener("click", () => { sel = b.dataset.pos; render(); }));
      if (posCleanup) { posCleanup(); posCleanup = null; }
      try {
        const c = await state.store.signalCandles(p.id);
        if (sel !== p.id || currentRoute() !== "signals") return;
        const tf = $("#sp-tf", box); if (tf) tf.textContent = { "5min": "5m", "15min": "15m", "1h": "1H" }[c.tf] || "";
        const slPips = p.risk != null ? Math.round(p.risk) : null;
        posCleanup = await P.draw($("#sp-chart", box), p, c.candles, {
          exitLabel: `EXIT ${p.pips > 0 ? "+" : ""}${fmt.num(p.pips, 0)}`,
          slTag: `SL ${n2(p.sl)}${slPips != null ? ` · −${slPips} pips (1R)` : ""}`,
          exitTag: `${String(p.side).toUpperCase()} · ${t("sp.exit")} ${n2(ex)} · ${p.pips > 0 ? "+" : ""}${fmt.num(p.pips, 0)} pips${r != null ? ` · ${r >= 0 ? "RR " : ""}${rrTxt(r, ":")}` : ""}`,
        });
      } catch (e) {
        const m = $("#sp-chart", box); if (m) m.innerHTML = `<p class="muted sp__msg">${t(e.message === "not-configured" ? "sp.notReady" : e.message === "chart-lib" ? "gc.tvFail" : "sp.noCandles")}</p>`;
      }
    };
    render();
  }

  // ------------------------------------------------------------ journal

  const LIGHT = () => document.documentElement.classList.contains("light");
  // ------------------------------------------------------------ fold the side menu, and the page background (both kept per browser)
  const BG_PRESETS = ["none", "logo", "aurora", "silk", "gold", "crimson", "grid", "candles"];
  // the animated logo from the home page, drawn behind the portal; it is the default until a member picks another background
  const BG_DEFAULT = "logo";
  // phones get the still logo: the shining one redraws the whole mark every frame
  const TOUCH = matchMedia("(hover: none), (pointer: coarse)").matches;
  // and the background stops turning while the page is being scrolled, so scrolling gets the whole frame budget
  if (TOUCH) { let still = 0; addEventListener("scroll", () => { document.documentElement.classList.add("is-scrolling"); clearTimeout(still); still = setTimeout(() => document.documentElement.classList.remove("is-scrolling"), 220); }, { passive: true }); }
  const LOGO_BG = `<div class="orbit cosmos">
      <div class="cosmos__stars"></div><div class="cosmos__stars cosmos__stars--2"></div>
      <div class="orbit__ring orbit__ring--1"></div>
      <div class="cosmos__orb cosmos__orb--a"><i class="cosmos__planet cosmos__planet--gold"></i></div>
      <div class="cosmos__orb cosmos__orb--b"><i class="cosmos__planet cosmos__planet--red"></i><i class="cosmos__planet cosmos__planet--tiny"></i></div>
      <div class="cosmos__orb cosmos__orb--c"><i class="cosmos__planet cosmos__planet--spark"></i></div>
      <svg class="orbit__arc" viewBox="0 0 100 100"><defs><linearGradient id="arcg-bg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" style="stop-color:var(--accent-2)" stop-opacity="0"/><stop offset=".6" style="stop-color:var(--accent-2)"/><stop offset="1" style="stop-color:var(--accent-hi)"/></linearGradient></defs><path d="M10 62 A41 41 0 0 1 72 13" fill="none" stroke="url(#arcg-bg)" stroke-width="1.1" stroke-linecap="round"/><circle cx="72" cy="13" r="1.4" style="fill:var(--accent-hi)"/></svg>
      <div class="cosmos__rays"></div><div class="orbit__glow"></div>
      <img class="orbit__mark" src="assets/img/${TOUCH ? "mark.svg" : "mark-anim.svg"}" alt="" width="260" height="260">
    </div>`;
  const lsRaw = (k) => { try { return localStorage.getItem(k); } catch { return null; } };
  const lsPut = (k, v) => { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); return true; } catch { return false; } };
  function applyBg() {
    const el = $("#app-bg"); if (!el) return;
    const id = lsRaw("otm_bg") || BG_DEFAULT, img = id === "custom" ? lsRaw("otm_bg_img") : null;
    if (id === "logo") { if (!el.querySelector(".cosmos")) el.innerHTML = LOGO_BG; } else if (el.firstChild) el.innerHTML = "";
    el.className = "app-bg" + (id !== "none" && id !== "custom" ? " app-bg--" + id : "") + (img ? " app-bg--img" : "");
    el.style.backgroundImage = img ? `url("${img}")` : "";
    el.style.setProperty("--veil", String((+(lsRaw("otm_bg_veil") ?? 55)) / 100));
    document.documentElement.classList.toggle("has-bg", id !== "none" && (id !== "custom" || !!img));
    document.documentElement.classList.toggle("glass-clear", lsRaw("otm_glass") === "clear"); // frosted glass unless the member chose clear
  }
  // a gold name chip beside each icon while the menu is folded to its icon rail
  function railTips() {
    const tip = $("#nav-tip"), side = $("#sidebar"); if (!tip || !side) return;
    const narrow = matchMedia("(max-width: 1023.98px)");
    const isRail = () => narrow.matches || document.documentElement.classList.contains("nav-mini");
    const label = (el) => el.getAttribute("aria-label") || (el.querySelector(":scope > span") || el).textContent.trim();
    const show = (el) => {
      if (!isRail()) return hide();
      const r = el.getBoundingClientRect(), s = side.getBoundingClientRect();
      tip.textContent = label(el);
      tip.style.left = `${s.right + 12}px`; tip.style.top = `${r.top + r.height / 2}px`;
      tip.classList.add("show");
    };
    const hide = () => tip.classList.remove("show");
    const target = (e) => e.target.closest && e.target.closest("#sidebar .nav a, #sidebar .nav button, #sidebar .me__av");
    side.addEventListener("pointerover", (e) => { const el = target(e); if (el && e.pointerType === "mouse") show(el); });
    side.addEventListener("pointerout", (e) => { const el = target(e); if (el && !el.contains(e.relatedTarget)) hide(); });
    side.addEventListener("focusin", (e) => { const el = target(e); if (el && el.matches(":focus-visible")) show(el); });
    side.addEventListener("focusout", hide);
    side.addEventListener("scroll", hide, { passive: true });
    side.addEventListener("click", hide);
    $("#fold-btn").addEventListener("click", hide);
  }
  function setFold(mini) {
    document.documentElement.classList.toggle("nav-mini", mini);
    lsPut("otm_nav_mini", mini ? "1" : "0");
    const b = $("#fold-btn"); if (b) { const k = mini ? "nav.unfold" : "nav.fold"; b.setAttribute("aria-label", t(k)); b.title = t(k); b.setAttribute("aria-expanded", String(!mini)); }
  }
  // a photo the member picks: scaled to at most 1920px and kept as a JPEG in this browser
  const shrink = (file) => new Promise((ok, no) => {
    const url = URL.createObjectURL(file), im = new Image();
    im.onload = () => { const k = Math.min(1, 1920 / Math.max(im.width, im.height)), c = document.createElement("canvas");
      c.width = Math.round(im.width * k); c.height = Math.round(im.height * k); c.getContext("2d").drawImage(im, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url); ok(c.toDataURL("image/jpeg", .8)); };
    im.onerror = () => { URL.revokeObjectURL(url); no(new Error("img")); };
    im.src = url;
  });
  function bgModal() {
    const cur = lsRaw("otm_bg") || BG_DEFAULT, img = lsRaw("otm_bg_img"), veil = +(lsRaw("otm_bg_veil") ?? 55);
    openModal(t("bg.title"), `
      <p class="muted" style="margin:0 0 14px">${t("bg.d")}</p>
      <div class="bgp">${BG_PRESETS.map((id) => `<button type="button" class="bgp__t ${cur === id ? "is-on" : ""}" data-bg="${id}"><span class="bgp__sw app-bg--${id}"></span><span>${t("bg." + id)}</span></button>`).join("")}
        <button type="button" class="bgp__t ${cur === "custom" ? "is-on" : ""}" data-bg="custom" ${img ? "" : "hidden"}><span class="bgp__sw bgp__sw--img" style="${img ? `background-image:url('${img}')` : ""}"></span><span>${t("bg.custom")}</span></button>
        <label class="bgp__t bgp__up"><input type="file" accept="image/*" id="bg-file" class="sr-only"><span class="bgp__sw bgp__sw--add" aria-hidden="true">+</span><span>${t("bg.upload")}</span></label>
      </div>
      <div class="bgp__glass"><span>${t("bg.glass")}</span><div class="seg seg--sm" role="group" aria-label="${esc(t("bg.glass"))}">${["clear", "frost"].map((k) => `<button type="button" data-glass="${k}" aria-pressed="${(lsRaw("otm_glass") === "clear" ? "clear" : "frost") === k}">${t("bg.glass." + k)}</button>`).join("")}</div></div>
      <label class="field bgp__veil"><span>${t("bg.veil")} <b id="bg-veil-n">${veil}%</b></span><input type="range" min="0" max="90" step="5" value="${veil}" id="bg-veil"></label>
      <div class="pf-mbtns">${img ? `<button type="button" class="btn btn--ghost btn--sm" id="bg-del">${t("bg.remove")}</button>` : ""}<button type="button" class="btn btn--gold btn--sm" data-close>${t("bg.done")}</button></div>`, (box) => {
      const pick = (id) => { lsPut("otm_bg", id); applyBg(); $$("[data-bg]", box).forEach((b) => b.classList.toggle("is-on", b.dataset.bg === id)); };
      $$("[data-bg]", box).forEach((b) => b.addEventListener("click", () => pick(b.dataset.bg)));
      $$("[data-glass]", box).forEach((b) => b.addEventListener("click", () => {
        lsPut("otm_glass", b.dataset.glass); applyBg();
        $$("[data-glass]", box).forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        if (!document.documentElement.classList.contains("has-bg")) pick(BG_DEFAULT); // glass needs something behind it
      }));
      $("#bg-file", box).addEventListener("change", async (e) => {
        const f = e.target.files && e.target.files[0]; if (!f) return;
        try {
          const data = await shrink(f);
          if (!lsPut("otm_bg_img", data)) throw new Error("full");
          const c = $('[data-bg="custom"]', box); c.hidden = false; $(".bgp__sw", c).style.backgroundImage = `url('${data}')`;
          pick("custom");
        } catch { toast(t("bg.err")); }
      });
      const r = $("#bg-veil", box);
      r.addEventListener("input", () => { lsPut("otm_bg_veil", r.value); $("#bg-veil-n", box).textContent = r.value + "%"; applyBg(); });
      const d = $("#bg-del", box);
      if (d) d.addEventListener("click", () => { lsPut("otm_bg_img", null); if ((lsRaw("otm_bg") || "") === "custom") lsPut("otm_bg", "none"); applyBg(); closeModal(); });
    });
  }

  // ------------------------------------------------------------ journal side panel (checklist, note, recent trades)
  const greetKey = () => { const h = new Date().getHours(); return h >= 5 && h < 12 ? "jx.hi.morning" : h >= 12 && h < 17 ? "jx.hi.afternoon" : h >= 17 && h < 22 ? "jx.hi.evening" : "jx.hi.late"; };
  const dayOf = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const lsGet = (k, d) => { try { const x = localStorage.getItem(k); return x == null ? d : JSON.parse(x); } catch { return d; } };
  const lsSet = (k, x) => { try { localStorage.setItem(k, JSON.stringify(x)); } catch { /* private mode: not kept */ } };
  const CHECKS = ["signal", "news", "lot", "sl", "plan", "losses"];
  // a diary day (note, checklist, mood) lives in the database; notes written before that came from this browser
  const dayGet = (key) => state.days.find((d) => d.day === key) || { day: key, note: lsGet("otm_note_" + key, ""), checks: lsGet("otm_chk_" + key, []), mood: "" };
  async function daySave(key, patch) {
    const cur = dayGet(key), row = { note: cur.note || "", checks: cur.checks || [], mood: cur.mood || "", ...patch };
    const i = state.days.findIndex((d) => d.day === key), local = { ...cur, ...row, day: key };
    if (i >= 0) state.days[i] = local; else state.days.unshift(local);
    try { await state.store.saveDay(key, row); return true; } catch (err) { fail(err); return false; }
  }
  const moodChips = (cur, attr = "data-mood") => `<div class="chips dy-moods">${MOODS.map((m) => `<button type="button" class="chip" ${attr}="${m}" aria-pressed="${cur === m}">${t("mood." + m)}</button>`).join("")}</div>`;
  // each trade row opens its note; a small line shows the system / note already written
  const tradeLi = (x, sub) => {
    const su = x.setup_id && state.setups.find((s) => s.id === x.setup_id);
    const hint = su || x.note
      ? `<em class="jr-tr__n">${su ? `<i class="jr-tr__dot"></i>${esc(su.name)}` : ""}${su && x.note ? " · " : ""}${x.note ? esc(x.note.slice(0, 60)) : ""}</em>`
      : `<em class="jr-tr__n jr-tr__n--add">${t("note.add")}</em>`;
    return `<li><button type="button" class="jr-tr" data-tid="${esc(x.id)}"><span><b>${esc(x.symbol)}</b><small>${sub}</small>${hint}</span><span class="jr-side jr-side--${x.side}">${(x.side || "").toUpperCase()}</span><b class="${cls(S.net(x))}">${money(S.net(x))}</b><i class="jr-tr__chev" aria-hidden="true"></i></button></li>`;
  };
  // each button is wired once: the journal re-wires the view on every calendar redraw
  const wireTradeLis = (box, back) => $$("[data-tid]", box).forEach((b) => { if (b._tl) return; b._tl = true; b.addEventListener("click", () => {
    const tr = state.trades.find((x) => x.id === b.dataset.tid); if (!tr) return;
    closeModal(); noteModal(tr, back);
  }); });
  function journalRail(scoped) {
    const day = dayOf(new Date()), dd = dayGet(day), done = dd.checks || [], note = dd.note || "";
    const recent = scoped.slice().sort((a, b) => +new Date(b.close_time) - +new Date(a.close_time)).slice(0, 8);
    return `<aside class="jr__rail">
      <section class="card jr-box">
        <div class="jr-box__h"><h3>${t("jx.chk")}</h3><span class="badge" id="chk-n">${done.length}/${CHECKS.length}</span></div>
        <p class="muted jr-box__d">${t("jx.chk.d")}</p>
        <ul class="jr-chk">${CHECKS.map((k) => `<li><label><input type="checkbox" data-chk="${k}" ${done.includes(k) ? "checked" : ""}><span>${t("jx.chk." + k)}</span></label></li>`).join("")}</ul>
        <p class="jr-ready ${done.length === CHECKS.length ? "is-on" : ""}" id="chk-ready">${t("jx.chk.ready")}</p>
      </section>
      <section class="card jr-box">
        <div class="jr-box__h"><h3>${t("jx.note")}</h3><span class="muted jr-saved" id="note-saved" hidden>${t("jx.saved")}</span></div>
        ${moodChips(dd.mood)}
        <textarea class="input jr-note" id="day-note" rows="4" placeholder="${esc(t("jx.note.ph"))}">${esc(note)}</textarea>
        <a class="jr-more" href="#diary">${t("dy.open")} →</a>
      </section>
      <section class="card jr-box">
        <div class="jr-box__h"><h3>${t("jx.recent")}</h3></div>
        ${recent.length ? `<ul class="jr-recent">${recent.map((x) => tradeLi(x, fmt.dateTime(x.close_time))).join("")}</ul>` : `<p class="muted">${t("jx.recent.none")}</p>`}
      </section>
    </aside>`;
  }
  function wireRail(v) {
    const day = dayOf(new Date());
    $$("[data-chk]", v).forEach((c) => c.addEventListener("change", () => {
      const on = $$("[data-chk]", v).filter((x) => x.checked).map((x) => x.dataset.chk);
      daySave(day, { checks: on });
      $("#chk-n", v).textContent = `${on.length}/${CHECKS.length}`;
      $("#chk-ready", v).classList.toggle("is-on", on.length === CHECKS.length);
    }));
    $$("[data-mood]", v).forEach((b) => b.addEventListener("click", () => {
      const m = b.getAttribute("aria-pressed") === "true" ? "" : b.dataset.mood;
      $$("[data-mood]", v).forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.mood === m)));
      daySave(day, { mood: m });
    }));
    const n = $("#day-note", v); let tmr = null;
    if (n) n.addEventListener("input", () => {
      clearTimeout(tmr);
      tmr = setTimeout(async () => { if (await daySave(day, { note: n.value.slice(0, 4000) })) { const s2 = $("#note-saved", v); s2.hidden = false; setTimeout(() => { s2.hidden = true; }, 1200); } }, 600);
    });
  }
  // a calendar day: its trades and a note, and a button to filter the journal to that day
  function dayModal(key, scoped, showTrades) {
    const trades = scoped.filter((x) => dayOf(new Date(x.close_time)) === key);
    const net = trades.reduce((a, x) => a + S.net(x), 0), wins = trades.filter((x) => S.net(x) > 0).length;
    openModal(fmt.date(key + "T12:00:00", { weekday: "long", day: "numeric", month: "long", year: "numeric" }), `
      <div class="jr-day">
        <div class="jr-day__k"><div><span class="muted">${t("jx.day.net")}</span><b class="${cls(net)}">${money(net)}</b></div><div><span class="muted">${t("jx.day.trades")}</span><b>${trades.length}</b></div><div><span class="muted">${t("jx.day.wins")}</span><b>${trades.length ? wins + "/" + trades.length : "–"}</b></div></div>
        ${trades.length ? `<ul class="jr-recent">${trades.map((x) => tradeLi(x, fmt.dateTime(x.close_time) + " · " + fmt.num(+x.volume || 0, 2) + " lot")).join("")}</ul>` : `<p class="muted">${t("jx.day.none")}</p>`}
        <div class="field"><span>${t("jx.mood")}</span>${moodChips(dayGet(key).mood, "data-dm-mood")}</div>
        <label class="field"><span>${t("jx.day.note")}</span><textarea class="input jr-note" id="dm-note" rows="4" placeholder="${esc(t("jx.note.ph"))}">${esc(dayGet(key).note || "")}</textarea></label>
        <div class="pf-mbtns">${trades.length ? `<button type="button" class="btn btn--ghost btn--sm" id="dm-show">${t("jx.day.show")}</button>` : ""}<button type="button" class="btn btn--gold btn--sm" id="dm-save">${t("pf.save")}</button></div>
      </div>`, (box) => {
      let mood = dayGet(key).mood || "";
      $$("[data-dm-mood]", box).forEach((b) => b.addEventListener("click", () => { mood = mood === b.dataset.dmMood ? "" : b.dataset.dmMood; $$("[data-dm-mood]", box).forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.dmMood === mood))); }));
      $("#dm-save", box).addEventListener("click", async () => { if (await daySave(key, { note: $("#dm-note", box).value.slice(0, 4000), mood })) { closeModal(); toast(t("pf.saved")); render(); } });
      const sh = $("#dm-show", box); if (sh) sh.addEventListener("click", () => { closeModal(); showTrades(); });
      wireTradeLis(box, () => dayModal(key, scoped, showTrades));
    });
  }

  function journal(v) {
    if (!approved()) { v.innerHTML = statusCard() + riskNote(); return; }
    const f = state.f;
    if (!f.broker) f.broker = "all";
    if (f.account !== "all" && !state.accounts.some((a) => a.id === f.account)) f.account = "all";
    const accs = state.accounts.filter((a) => (f.account === "all" ? f.broker === "all" || a.broker === f.broker : a.id === f.account));
    const accIds = new Set(accs.map((a) => a.id));
    const scoped = state.trades.filter((x) => accIds.has(x.account_id));
    const fx = { ...f, account: "all" };
    const base = scoped;
    const symbols = [...new Set(base.map((x) => x.symbol))].sort();
    if (f.symbol !== "all" && !symbols.includes(f.symbol)) f.symbol = "all";
    const list = S.filterTrades(scoped, fx);
    const startBal = accs.reduce((s, a) => s + (+a.start_balance || 0), 0);
    const balance = startBal + base.reduce((s, x) => s + S.net(x), 0);
    // balance when the shown period starts: starting balance + everything closed before its first trade
    const firstT = list.length ? Math.min(...list.map((x) => +new Date(x.close_time))) : null;
    const openBal = startBal + (firstT ? base.filter((x) => +new Date(x.close_time) < firstT).reduce((s, x) => s + S.net(x), 0) : 0);
    const st = S.compute(list, openBal);
    const dayList = [...st.byDay.values()];
    const bestDay = dayList.length ? dayList.reduce((a, b) => (b.net > a.net ? b : a)) : null;
    const worstDay = dayList.length ? dayList.reduce((a, b) => (b.net < a.net ? b : a)) : null;
    const comm = list.reduce((sum, x) => sum + (+x.commission || 0), 0), swap = list.reduce((sum, x) => sum + (+x.swap || 0), 0);
    const peakEq = openBal + Math.max(0, ...st.curve.map((pt) => pt.value)), nowEq = openBal + st.total;
    const greenDays = dayList.filter((g) => g.net > 0).length, redDays = dayList.filter((g) => g.net < 0).length;
    const syms = [...st.bySymbol.values()].sort((a, b) => b.net - a.net);
    const symMax = Math.max(1, ...syms.map((g) => Math.abs(g.net)));
    const dayLbl = (g) => (g ? fmt.date(g.key + "T12:00:00", { weekday: "short", day: "numeric", month: "short" }) + " · " + t("j.cal.trades", { n: g.count }) : "");
    const JI = {
      wallet: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M4 7.5V17a2 2 0 0 0 2 2h13a1 1 0 0 0 1-1v-8H6.5A2.5 2.5 0 0 1 4 7.5z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7.5A2.5 2.5 0 0 1 6.5 5H18v4"/><path d="M4 7.5V17a2 2 0 0 0 2 2h13a1 1 0 0 0 1-1v-8H6.5A2.5 2.5 0 0 1 4 7.5z"/><path d="M15.6 14a0.9 0.9 0 1 0 1.8 0a0.9 0.9 0 1 0 -1.8 0z"/></g></svg>',
      target: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M9.8 12a2.2 2.2 0 1 0 4.4 0a2.2 2.2 0 1 0 -4.4 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12a8.5 8.5 0 1 0 17.0 0a8.5 8.5 0 1 0 -17.0 0z"/><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0z"/></g></svg>',
      coins: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M4 7a5 2.5 0 1 0 10 0a5 2.5 0 1 0 -10 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7a5 2.5 0 1 0 10 0a5 2.5 0 1 0 -10 0z"/><path d="M4 7v4c0 1.4 2.2 2.5 5 2.5s5-1.1 5-2.5V7"/><path d="M10 15.5c.9 1.1 2.8 1.9 5 1.9 2.8 0 5-1.1 5-2.5V11c0-1.4-2.2-2.5-5-2.5"/></g></svg>',
      pulse: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M18.4 12a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0 -3.2 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h4l2.5-6 4 12 2.5-6h5"/></g></svg>',
      up: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M21 7l-.4 6.2-5.8-5.8z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 16.5l6-6 4 4 6.5-6.5"/></g></svg>',
      down: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M21 17l-.4-6.2-5.8 5.8z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 7.5l6 6 4-4 6.5 6.5"/></g></svg>',
      cal: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M3.5 8a3 3 0 0 1 3-3h11a3 3 0 0 1 3 3v2h-17z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 5h11a3 3 0 0 1 3 3v9a3 3 0 0 1 -3 3h-11a3 3 0 0 1 -3 -3v-9a3 3 0 0 1 3 -3z"/><path d="M3.5 10h17M8 3v4M16 3v4"/></g></svg>',
      pie: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M15 3.9A8.5 8.5 0 0 1 20.1 9H15z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.5v8.5h8.5A8.5 8.5 0 1 1 12 3.5z"/><path d="M15 3.9A8.5 8.5 0 0 1 20.1 9H15z"/></g></svg>',
      bolt: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M13 3L5 13.5h6L10 21l8-10.5h-6z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 3L5 13.5h6L10 21l8-10.5h-6z"/></g></svg>',
      shield: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M12 3l7.5 3v5.6c0 1-.15 2-.42 2.9H4.92A10 10 0 0 1 4.5 11.6V6z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7.5 3v5.6c0 4.6-3.2 8.3-7.5 9.4-4.3-1.1-7.5-4.8-7.5-9.4V6z"/></g></svg>',
      list: '<svg viewBox="0 0 24 24" class="ic" aria-hidden="true"><path class="ic-a" d="M3.2 6.5a1.3 1.3 0 1 0 2.6 0a1.3 1.3 0 1 0 -2.6 0z"/><path class="ic-a" d="M3.2 12a1.3 1.3 0 1 0 2.6 0a1.3 1.3 0 1 0 -2.6 0z"/><path class="ic-a" d="M3.2 17.5a1.3 1.3 0 1 0 2.6 0a1.3 1.3 0 1 0 -2.6 0z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 6.5h12M8 12h12M8 17.5h12"/></g></svg>'
    };

    const tile = (tone, icon, lbl, val, sub, vcls = "") => `<div class="card jt jt--${tone}"><div class="jt__top"><span class="jt__lbl">${lbl}</span><span class="jt__ic">${JI[icon]}</span></div><span class="jt__val ${vcls}">${val}</span><span class="jt__sub">${sub}</span></div>`;
    const statCard = (icon, title, rows) => `<section class="card jst"><div class="jcard-h"><span class="jcard-ic">${JI[icon]}</span><h3>${title}</h3></div><ul>${rows.map(([k, val, c = ""]) => `<li><span>${k}</span><b class="${c}">${val}</b></li>`).join("")}</ul></section>`;
    const seg = (key, opts) => `<div class="seg" role="group">${opts.map(([val, lbl]) => `<button type="button" data-f="${key}" data-v="${val}" aria-pressed="${f[key] === val}">${t(lbl)}</button>`).join("")}</div>`;
    const sess = st.bestSession;

    v.innerHTML = `
      <div class="view-head jr-head">
        <div><p class="jr-kicker">Trading Journal</p><h2 class="jr-hello">${t(greetKey())}, <em>${esc((state.me.full_name || state.me.email || "").split(" ")[0])}</em></h2>
          <p class="muted jr-sub">${st.count ? t("jx.sub", { n: st.count, p: money(st.total) }) : t("jx.subEmpty")}</p></div>
        <div class="actions">
          <button class="btn btn--ghost" type="button" id="btn-import">${t("j.import")}</button>
          <button class="btn btn--ghost" type="button" id="btn-add">${t("j.add")}</button>
          <button class="btn btn--gold" type="button" id="acc-add" ${state.accounts.length >= maxAcc() ? "disabled" : ""}>+ ${t("prof.addAcc")}</button>
        </div>
      </div>
      <div class="brk-row" role="group" aria-label="${esc(t("acc.strip"))}">
        ${JORDER.map((bid) => {
          const b = cfg.BROKERS.find((x) => x.id === bid); if (!b) return "";
          const mine = state.accounts.filter((a) => a.broker === bid);
          const ids = new Set(mine.map((a) => a.id));
          const n = state.trades.filter((x) => ids.has(x.account_id)).length;
          const net = S.filterTrades(state.trades.filter((x) => ids.has(x.account_id)), fx).reduce((sum, x) => sum + S.net(x), 0);
          const on = f.broker === bid;
          return `<button type="button" class="brk ${on ? "is-on" : ""} ${mine.length ? "" : "is-empty"}" data-broker="${bid}" aria-pressed="${on}">
            <img src="${b.logo}" alt="${esc(b.name)}" width="96" height="38">
            <span class="brk__txt">${mine.length
              ? `<b>${t("brk.accounts", { n: mine.length })}</b><small>${t("j.cal.trades", { n })}${n ? ` · <span class="${cls(net)}">${money(net)}</span>` : ""}</small>`
              : `<b>${t("brk.none")}</b><small>+ ${t("prof.addAcc")}</small>`}</span>
            ${mine.some((a) => a.metaapi_id) ? `<i class="brk__sync" title="${esc(t("sync.ok"))}"></i>` : ""}
          </button>`;
        }).join("")}
      </div>
      ${f.broker !== "all" ? (() => {
        const mine = state.accounts.filter((a) => a.broker === f.broker);
        return `<div class="brk-accts">
          <button type="button" class="brk-acct ${f.account === "all" ? "is-on" : ""}" data-acc="all">${t("brk.allOf", { b: esc(brokerName(f.broker)) })}</button>
          ${mine.map((a) => `<span class="brk-acctw"><button type="button" class="brk-acct ${f.account === a.id ? "is-on" : ""}" data-acc="${a.id}">
              <b>${esc(a.account_number)}</b><small>${a.account_type === "demo" ? "Demo" : "Live"}</small>${a.metaapi_id ? `<i class="acc-chip__sync acc-chip__sync--${a.sync_status || "off"}"></i>` : ""}</button>
            <button type="button" class="acc-edit" data-manage="${a.id}" aria-label="${esc(t("acc.manage") + " " + accName(a))}" title="${esc(t("acc.manage"))}"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg></button></span>`).join("")}
          <button type="button" class="brk-acct brk-acct--clear" data-broker="all">✕ ${t("brk.showAll")}</button>
          <span class="brk-count">${t("acc.count", { n: state.accounts.length, m: maxAcc() })}</span>
        </div>`;
      })() : `<p class="brk-hint">${t("brk.hint", { n: state.accounts.length, m: maxAcc() })}</p>`}
      ${syncOn() && state.accounts.length ? (() => {
        const on = state.accounts.filter((a) => a.metaapi_id);
        const last = on.map((a) => a.last_sync_at).filter(Boolean).sort().pop();
        const bad = on.find((a) => a.sync_status === "error");
        const stuck = !bad && on.find((a) => a.sync_status === "connecting" && /DISCONNECTED/.test(a.sync_error || ""));
        return on.length
          ? `<div class="sync-bar ${bad || stuck ? "is-err" : ""}"><span class="sync-bar__dot" aria-hidden="true"></span><div><b>${t("sync.banner.on")}</b><small>${bad ? esc(syncErrText(bad.sync_error)) : stuck ? esc(t("sync.err.loginWait")) : last ? t("sync.last", { t: fmt.dateTime(last) }) : t("sync.connecting")}</small>${(() => {
            // balance and equity of the connected accounts, as the broker reported them
            const withInfo = on.filter((a) => a.info_at && a.balance != null);
            if (!withInfo.length) return "";
            const bal = withInfo.reduce((x, a) => x + +a.balance, 0), eq = withInfo.reduce((x, a) => x + +a.equity, 0);
            return `<span class="acc-figs"><span>${t("acc.balance")} <b>${money(bal, false)}</b></span><span>${t("acc.equity")} <b>${money(eq, false)}</b></span><span>${t("acc.float")} <b class="${cls(eq - bal)}">${money(eq - bal)}</b></span></span>`;
          })()}</div><button class="btn btn--ghost btn--sm" type="button" id="sync-now">${t("sync.now")}</button></div>`
          : `<div class="sync-bar is-off"><span class="sync-bar__dot" aria-hidden="true"></span><div><b>${t("sync.title")}</b><small>${t("sync.banner.off")}</small></div><button class="btn btn--gold btn--sm" type="button" id="sync-connect">${t("sync.connect")}</button></div>`;
      })() : ""}
      <div class="filters">
        ${seg("period", [["today", "j.p.today"], ["week", "j.p.week"], ["month", "j.p.month"], ["year", "j.p.year"], ["all", "j.p.all"], ["custom", "j.p.custom"]])}
        ${f.period === "custom" ? `<span class="range">
          <label><span>${t("j.from")}</span><input class="input" type="date" id="f-from" value="${esc(f.from || "")}" max="${esc(f.to || "")}"></label>
          <label><span>${t("j.to")}</span><input class="input" type="date" id="f-to" value="${esc(f.to || "")}" min="${esc(f.from || "")}"></label>
        </span>` : ""}
        ${seg("side", [["all", "j.side.all"], ["buy", "j.side.buy"], ["sell", "j.side.sell"]])}
        ${seg("outcome", [["all", "j.out.all"], ["win", "j.out.win"], ["loss", "j.out.loss"]])}
        <select class="input" id="sym-pick" aria-label="symbol"><option value="all">${t("j.sym.all")}</option>${symbols.map((s) => `<option ${f.symbol === s ? "selected" : ""}>${esc(s)}</option>`).join("")}</select>
      </div>

      <div class="jr"><div class="jr__main">
      <div class="jk">
        ${tile("gold", "wallet", t("j.balance"), money(balance, false), t("j.balance.sub"), "gold")}
        ${tile("rose", "target", t("j.wr"), st.count ? fmt.num(st.winRate, 1) + "%" : "–", t("j.wr.sub", { w: st.wins, l: st.losses }))}
        ${tile("amber", "coins", t("j.total"), money(st.total), t("j.total.sub", { n: st.count }), cls(st.total))}
        ${tile("red", "pulse", t("j.maxdd"), st.count ? "−" + fmt.num(st.maxDDPct, 2) + "%" : "–", st.count ? money(-st.maxDD) : "", st.maxDD ? "down" : "")}
        ${tile("green", "up", t("j.bestDay"), bestDay ? money(bestDay.net) : "–", dayLbl(bestDay), bestDay ? cls(bestDay.net) : "")}
        ${tile("red2", "down", t("j.worstDay"), worstDay ? money(worstDay.net) : "–", dayLbl(worstDay), worstDay ? cls(worstDay.net) : "")}
      </div>

      ${st.count ? `
      <section class="card jcal" id="cal-card"></section>
      <div class="grid jrow">
        <section class="card jbal">
          <div class="jcard-h"><span class="jcard-ic">${JI.wallet}</span><h3>${t("j.balChart")}</h3><span class="jcard-note">${t("j.bal.range", { a: money(openBal, false), b: money(nowEq, false) })}</span></div>
          <div id="eq-chart"></div>
        </section>
        <section class="card">
          <div class="jcard-h"><span class="jcard-ic">${JI.pie}</span><h3>${t("j.bySymbol")}</h3><span class="jcard-note">${t("j.sym.count", { n: syms.length })}</span></div>
          <div class="jsym">${syms.slice(0, 7).map((g) => `<div class="jsym__row">
              <span class="jsym__name">${esc(g.key)}<small>${g.count} · ${fmt.num(g.winRate, 0)}%</small></span>
              <span class="jsym__bar"><i class="${g.net >= 0 ? "is-up" : "is-down"}" style="width:${Math.max(3, (Math.abs(g.net) / symMax) * 100).toFixed(1)}%"></i></span>
              <b class="${cls(g.net)}">${money(g.net)}</b></div>`).join("")}</div>
        </section>
        <section class="card">
          <div class="jcard-h"><span class="jcard-ic">${JI.up}</span><h3>${t("j.dailyPL")}</h3><span class="jcard-note"><span class="up">${greenDays}W</span> / <span class="down">${redDays}L</span></span></div>
          <b class="jbig ${cls(st.total)}">${money(st.total)}</b>
          <div id="dpl"></div>
        </section>
      </div>
      <div class="jstats">
        ${statCard("bolt", t("j.quick"), [[t("j.s.total"), st.count], [t("j.s.wins"), st.wins, "up"], [t("j.s.losses"), st.losses, "down"], [t("j.streak"), st.bestStreak], [t("j.session"), sess ? t("j.session." + sess.key) : "–"]])}
        ${statCard("shield", t("j.risk"), [[t("j.s.ddpct"), st.count ? "−" + fmt.num(st.maxDDPct, 2) + "%" : "–", "down"], [t("j.s.dd"), money(-st.maxDD), st.maxDD ? "down" : ""], [t("j.s.peak"), money(peakEq, false)], [t("j.s.equity"), money(nowEq, false)], [t("j.s.start"), money(openBal, false)]])}
        ${statCard("target", t("j.perf"), [[t("j.s.avgWin"), money(st.avgWin), "up"], [t("j.s.avgLoss"), money(-st.avgLoss), st.avgLoss ? "down" : ""], [t("j.s.rr"), st.avgLoss ? fmt.num(st.avgWin / st.avgLoss, 2) : "–"], [t("j.s.comm"), money(comm), comm < 0 ? "down" : ""], [t("j.s.swap"), money(swap), cls(swap)]])}
        ${statCard("list", t("j.summary"), [[t("j.s.net"), money(st.total), cls(st.total)], [t("j.pf"), pf(st.profitFactor)], [t("j.exp"), money(st.expectancy), cls(st.expectancy)], [t("j.s.best"), st.best ? money(S.net(st.best)) : "–", "up"], [t("j.s.worst"), st.worst ? money(S.net(st.worst)) : "–", st.worst && S.net(st.worst) < 0 ? "down" : ""]])}
      </div>
      <div class="grid grid--3">
        <section class="card">
          <h3>${t("j.score")}</h3><p class="card__sub">${t("j.score.sub")}</p>
          <div class="score score--stack">${C.gauge(st.score, t("j.score"))}${C.radar(st.parts, Object.fromEntries(Object.keys(st.parts).map((k) => [k, t("j.part." + k)])))}</div>
        </section>
        <section class="card"><h3>${t("j.byDay")}</h3>${C.bars([0, 1, 2, 3, 4, 5, 6].filter((d) => d < 5 || st.byWeekday.has(d)).map((d) => { const g = st.byWeekday.get(d); return { label: t("wd." + d), value: g ? g.net : 0, sub: g ? fmt.num(g.winRate, 0) + "%" : "" }; }), { fmt: (x) => money(x), short: (x) => (x ? (x > 0 ? "+" : "−") + Math.abs(x).toFixed(0) : ""), label: t("j.byDay"), w: 300, h: 210 })}</section>
        <section class="card"><h3>${t("j.bySession")}</h3>${C.bars(["asia", "london", "newyork"].map((k) => { const g = st.bySession.get(k); return { label: t("j.session." + k), value: g ? g.net : 0, sub: g ? `${g.count} · ${fmt.num(g.winRate, 0)}%` : "" }; }), { fmt: (x) => money(x), short: (x) => (x ? (x > 0 ? "+" : "−") + Math.abs(x).toFixed(0) : ""), label: t("j.bySession"), w: 300, h: 210 })}</section>
      </div>
      <section class="card" id="daily-card"></section>
      <section class="card">
        <h3>${t("j.trades")} <span class="badge">${st.count}</span></h3>
        <div class="table-wrap"><table class="table table--click table--trades">
          <thead><tr><th>${t("j.col.date")}</th><th>${t("j.col.symbol")}</th><th>${t("j.col.side")}</th><th class="r">${t("j.col.lot")}</th><th class="r">${t("j.col.net")}</th><th class="r">${t("j.col.note")}</th></tr></thead>
          <tbody id="trade-rows"></tbody>
        </table></div>
        <div style="text-align:center;margin-top:14px"><button class="btn btn--quiet" type="button" id="more">${t("j.more")}</button></div>
      </section>`
      : `<section class="card empty"><h3>${t("j.empty.t")}</h3><p>${t("j.empty.d")}</p><div class="actions" style="margin-top:18px;justify-content:center">${syncOn() && state.accounts.length ? `<button class="btn btn--gold" type="button" id="btn-sync2">${t("sync.connect")}</button>` : ""}<button class="btn ${syncOn() && state.accounts.length ? "btn--ghost" : "btn--gold"}" type="button" id="btn-import2">${t("j.import")}</button></div></section>`}
      </div>${journalRail(scoped)}</div>
      ${riskNote()}`;
    wireRail(v);
    wireTradeLis(v);   // the rail's recent trades open their note, even when this period has none

    // controls
    $$("[data-f]", v).forEach((b) => b.addEventListener("click", () => {
      f[b.dataset.f] = b.dataset.v; state.shown = 25; state.daysShown = 31;
      if (b.dataset.v === "custom" && !f.from) { const d = new Date(); f.from = S.dayKey(new Date(d.getFullYear(), d.getMonth(), 1)); f.to = S.dayKey(d); }
      render();
    }));
    $$(".filters .seg", v).forEach((sg) => { const on = sg.querySelector('[aria-pressed="true"]'); if (on && sg.scrollWidth > sg.clientWidth) sg.scrollLeft = on.offsetLeft - 8; });
    const fFrom = $("#f-from", v), fTo = $("#f-to", v);
    if (fFrom) {
      const setRange = () => { f.from = fFrom.value; f.to = fTo.value; if (f.from && f.to && f.from > f.to) [f.from, f.to] = [f.to, f.from]; state.daysShown = 31; render(); };
      fFrom.addEventListener("change", setRange); fTo.addEventListener("change", setRange);
    }
    $$("[data-acc]", v).forEach((b) => b.addEventListener("click", () => { f.account = b.dataset.acc; state.cal = null; state.shown = 25; render(); }));
    $$("[data-broker]", v).forEach((b) => b.addEventListener("click", () => {
      const bid = b.dataset.broker;
      if (bid !== "all" && !state.accounts.some((a) => a.broker === bid)) { addAccountModal(bid, (a) => { f.broker = a.broker; f.account = a.id; state.cal = null; render(); }); return; }
      f.broker = bid === f.broker ? "all" : bid; f.account = "all"; state.cal = null; state.shown = 25; render();
    }));
    $("#acc-add", v).addEventListener("click", () => addAccountModal(f.broker !== "all" ? f.broker : null, (a) => { f.broker = a.broker; f.account = a.id; state.cal = null; render(); }));
    $$("[data-manage]", v).forEach((b) => b.addEventListener("click", () => manageAccountModal(b.dataset.manage)));
    $("#sym-pick", v).addEventListener("change", (e) => { f.symbol = e.target.value; render(); });
    $("#btn-import", v).addEventListener("click", importModal);
    const sn = $("#sync-now", v); if (sn) sn.addEventListener("click", () => runSyncNow(state.accounts.filter((a) => a.metaapi_id).map((a) => a.id), sn));
    const sc = $("#sync-connect", v); if (sc) sc.addEventListener("click", () => connectModal(null));
    const i2 = $("#btn-import2", v); if (i2) i2.addEventListener("click", importModal);
    const s2 = $("#btn-sync2", v); if (s2) s2.addEventListener("click", () => connectModal(null));
    $("#btn-add", v).addEventListener("click", () => addTradeModal());
    if (!st.count) return;

    // account balance line and daily P&L bars
    const dateFmt = (x) => fmt.date(x, { day: "numeric", month: "short" });
    const balPts = st.curve.length ? [{ x: st.curve[0].time, y: openBal }, ...st.curve.map((pt) => ({ x: pt.time, y: openBal + pt.value }))] : [];
    $("#eq-chart", v).innerHTML = C.line(balPts, { fmt: (x) => money(x, false), dateFmt, label: t("j.balChart"), w: 640, h: 300, fit: true });
    const lastDays = dayList.slice().sort((a, b) => a.key.localeCompare(b.key)).slice(-14);
    $("#dpl", v).innerHTML = C.bars(lastDays.map((g) => ({ label: String(+g.key.slice(8)), value: g.net, sub: "" })), { fmt: (x) => money(x), label: t("j.dailyPL"), w: 340, h: 190 });

    // daily summary: one row per trading day, newest first, with a running total
    const drawDaily = () => {
      const days = [...st.byDay.values()].sort((a, b) => a.key.localeCompare(b.key));
      let run = 0; days.forEach((g) => { run += g.net; g.cum = run; });
      const desc = days.slice().reverse(), shown = desc.slice(0, state.daysShown || 31);
      const tot = days.reduce((s, g) => ({ c: s.c + g.count, w: s.w + g.wins, l: s.l + g.losses, v: s.v + g.volume, n: s.n + g.net }), { c: 0, w: 0, l: 0, v: 0, n: 0 });
      const green = days.filter((g) => g.net > 0).length;
      $("#daily-card", v).innerHTML = `<h3>${t("j.daily")} <span class="badge">${t("j.daily.count", { n: days.length, g: green })}</span></h3>
        <p class="card__sub">${t("j.daily.sub")}</p>
        <div class="table-wrap"><table class="table table--click table--daily">
          <thead><tr><th>${t("j.col.day")}</th><th class="r">${t("j.col.trades")}</th><th class="r">${t("j.col.wl")}</th><th class="r">${t("j.col.wr")}</th><th class="r c-lot">${t("j.col.lot")}</th><th class="r">${t("j.col.net")}</th><th class="r c-cum">${t("j.col.cum")}</th></tr></thead>
          <tbody>${shown.map((g) => `<tr data-day="${g.key}" tabindex="0">
            <td>${fmt.date(g.key + "T12:00:00", { weekday: "short", day: "numeric", month: "short", year: "numeric" })}</td>
            <td class="r">${g.count}</td>
            <td class="r"><span class="up">${g.wins}</span> / <span class="down">${g.losses}</span></td>
            <td class="r">${fmt.num(g.winRate, 0)}%</td>
            <td class="r c-lot">${fmt.num(g.volume, 2)}</td>
            <td class="r ${cls(g.net)}"><b>${money(g.net)}</b></td>
            <td class="r c-cum ${cls(g.cum)}">${money(g.cum)}</td></tr>`).join("")}</tbody>
          <tfoot><tr><td>${t("j.daily.total")}</td><td class="r">${tot.c}</td><td class="r"><span class="up">${tot.w}</span> / <span class="down">${tot.l}</span></td><td class="r">${tot.c ? fmt.num((tot.w / tot.c) * 100, 0) : 0}%</td><td class="r c-lot">${fmt.num(tot.v, 2)}</td><td class="r ${cls(tot.n)}"><b>${money(tot.n)}</b></td><td class="r c-cum"></td></tr></tfoot>
        </table></div>
        ${desc.length > shown.length ? `<div style="text-align:center;margin-top:12px"><button class="btn btn--quiet" type="button" id="more-days">${t("j.more")}</button></div>` : ""}`;
      $$("#daily-card [data-day]", v).forEach((tr) => {
        const go = () => { f.period = "custom"; f.from = f.to = tr.dataset.day; state.shown = 25; render(); window.scrollTo({ top: 0, behavior: "smooth" }); };
        tr.addEventListener("click", go); tr.addEventListener("keydown", (e) => { if (e.key === "Enter") go(); });
      });
      const md = $("#more-days", v); if (md) md.addEventListener("click", () => { state.daysShown = (state.daysShown || 31) + 62; drawDaily(); });
    };
    drawDaily();

    // trading calendar: one month, Monday first, a total for each week on the right
    const calList = S.filterTrades(scoped, { ...fx, period: "all", from: null, to: null });
    if (!state.cal) { const last = list.length ? new Date(Math.max(...list.map((x) => +new Date(x.close_time)))) : new Date(); state.cal = new Date(last.getFullYear(), last.getMonth(), 1); }
    const calDays = S.compute(calList).byDay;
    // amounts in the calendar take the longest form that fits their cell: +$23,345.67, then +$23,346, then +$23.3K
    const sgn = (n) => (n > 0 ? "+" : n < 0 ? "−" : "");
    const amtForms = (n) => {
      const a = Math.abs(n), whole = sgn(n) + "$" + fmt.num(Math.round(a), 0);
      const k = a >= 1e6 ? fmt.num(a / 1e6, a >= 1e7 ? 1 : 2) + "M" : a >= 1000 ? fmt.num(a / 1000, a >= 1e5 ? 0 : 1) + "K" : fmt.num(Math.round(a), 0);
      return [money(n), whole, sgn(n) + "$" + k, sgn(n) + k];
    };
    const amt = (n) => `<span class="jc-amt" data-n="${n}">${money(n)}</span>`;
    // one form for the whole month, so the cells read alike: the longest one every cell can hold
    const fitAmounts = (root) => {
      if (!root || !root.isConnected) return;
      fitGroup($$(".jc-d .jc-amt", root)); fitGroup($$(".jc-tot .jc-amt", root));   // days and week totals each read alike
      // the win rate under each day goes when it doesn't fit (the day popup still shows it)
      const wr = $$(".jc-wr", root); wr.forEach((x) => { x.hidden = false; });
      if (wr.some((x) => x.parentElement.scrollWidth > x.parentElement.clientWidth)) wr.forEach((x) => { x.hidden = true; });
    };
    const fitGroup = (els) => {
      if (!els.length) return;
      const forms = els.map((el) => amtForms(+el.dataset.n));
      for (let lvl = 0; lvl < 4; lvl++) {
        els.forEach((el, i) => { el.textContent = forms[i][lvl]; });
        if (els.every((el) => el.parentElement.scrollWidth <= el.parentElement.clientWidth)) return;
      }
    };
    const drawCal = () => {
      const first = state.cal, y = first.getFullYear(), mo = first.getMonth();
      const lead = (first.getDay() + 6) % 7, nDays = new Date(y, mo + 1, 0).getDate();
      const today = S.dayKey(new Date());
      const inMonth = [...calDays.values()].filter((g) => g.key.startsWith(`${y}-${String(mo + 1).padStart(2, "0")}`));
      const mNet = inMonth.reduce((a, g) => a + g.net, 0), mN = inMonth.reduce((a, g) => a + g.count, 0), mG = inMonth.filter((g) => g.net > 0).length;
      const maxAbs = Math.max(1, ...inMonth.map((g) => Math.abs(g.net)));
      let cells = "", wk = { net: 0, n: 0, any: false };
      const slots = Math.ceil((lead + nDays) / 7) * 7;
      for (let i = 0; i < slots; i++) {
        const dn = i - lead + 1;
        if (dn < 1 || dn > nDays) cells += `<div class="jc-d jc-d--out" aria-hidden="true"></div>`;
        else {
          const k = S.dayKey(new Date(y, mo, dn)), g = calDays.get(k);
          if (g) { wk.net += g.net; wk.n += g.count; wk.any = true; }
          const a = g ? 0.1 + Math.min(1, Math.abs(g.net) / maxAbs) * 0.3 : 0;
          cells += g
            ? `<button type="button" class="jc-d ${g.net >= 0 ? "is-up" : "is-down"} ${k === today ? "is-today" : ""}" data-day="${k}" style="--a:${a.toFixed(2)}" title="${esc(`${fmt.date(k + "T12:00:00", { day: "numeric", month: "long" })}: ${money(g.net)} · ${t("j.cal.trades", { n: g.count })} · ${fmt.num(g.winRate, 0)}%`)}">
                <i>${dn}</i><b>${amt(g.net)}</b><small>${t("j.cal.trades", { n: g.count })}<span class="jc-wr"> · ${fmt.num(g.winRate, 0)}%</span></small></button>`
            : `<div class="jc-d ${k === today ? "is-today" : ""}"><i>${dn}</i></div>`;
        }
        if (i % 7 === 6) {
          cells += `<div class="jc-tot ${wk.any ? (wk.net >= 0 ? "is-up" : "is-down") : "is-empty"}">${wk.any ? `<b class="${cls(wk.net)}">${amt(wk.net)}</b><small>${t("j.cal.trades", { n: wk.n })}</small>` : `<b class="muted">–</b>`}</div>`;
          wk = { net: 0, n: 0, any: false };
        }
      }
      $("#cal-card", v).innerHTML = `
        <div class="jcal__head">
          <div class="jcard-h"><span class="jcard-ic">${JI.cal}</span><h3>${t("j.calendar")}</h3></div>
          <div class="jcal__nav">
            <button class="cal__nav" type="button" data-cal="-1" aria-label="previous month">‹</button>
            <b class="jcal__month">${fmt.date(first, { month: "long", year: "numeric" })}</b>
            <button class="cal__nav" type="button" data-cal="1" aria-label="next month">›</button>
            <button class="btn btn--quiet btn--sm" type="button" data-cal="0">${t("j.cal.today")}</button>
          </div>
          <div class="jcal__sum"><b class="${cls(mNet)}">${money(mNet)}</b><span>${t("j.cal.month", { n: mN, g: mG, d: inMonth.length })}</span></div>
        </div>
        <div class="jc-grid">
          ${[0, 1, 2, 3, 4, 5, 6].map((d) => `<span class="jc-wd">${t("wd." + d)}</span>`).join("")}<span class="jc-wd jc-wd--tot"><span class="jc-full">${t("j.cal.total")}</span><span class="jc-short">${t("j.cal.totalShort")}</span></span>
          ${cells}
        </div>`;
      fitAmounts($("#cal-card", v));
      if (document.fonts && document.fonts.status !== "loaded") document.fonts.ready.then(() => fitAmounts($("#cal-card", v)));   // the heading font is wider than its fallback
      $$("[data-cal]", v).forEach((b) => b.addEventListener("click", () => {
        const d = +b.dataset.cal; state.cal = d ? new Date(y, mo + d, 1) : new Date(new Date().getFullYear(), new Date().getMonth(), 1); drawCal();
      }));
      wireTradeLis(v);   // the rail's recent trades open their note too
      $$("#cal-card [data-day]", v).forEach((b) => b.addEventListener("click", () => dayModal(b.dataset.day, scoped, () => {
        f.period = "custom"; f.from = f.to = b.dataset.day; state.shown = 25; render();
        const tr = $("#trade-rows"); if (tr) tr.closest("section").scrollIntoView({ behavior: "smooth", block: "start" });
      })));
    };
    drawCal();
    // cells change width with the window: pick the form again
    if (window.ResizeObserver) { let rw = 0; const card = $("#cal-card", v); const ro = new ResizeObserver((es) => { if (!card.isConnected) { ro.disconnect(); return; } const w = Math.round(es[0].contentRect.width); if (w !== rw) { rw = w; fitAmounts(card); } }); ro.observe(card); }

    // trade rows
    const sorted = [...list].sort((a, b) => new Date(b.close_time) - new Date(a.close_time));
    const drawRows = () => {
      $("#trade-rows", v).innerHTML = sorted.slice(0, state.shown).map((x) => {
        const n = S.net(x), noted = x.note || x.feeling || x.lesson || (x.tags && x.tags.length);
        return `<tr data-id="${esc(x.id)}" tabindex="0">
          <td class="c-date">${fmt.dateTime(x.close_time)}</td><td class="c-sym">${esc(x.symbol)}</td>
          <td class="c-side side-${x.side}">${x.side === "buy" ? "Buy" : "Sell"}</td><td class="r c-lot">${fmt.num(x.volume, 2)}</td>
          <td class="r c-net ${cls(n)}">${money(n)}</td><td class="r c-note">${noted ? '<span class="dot" title="note"></span>' : '<span class="muted">+</span>'}</td></tr>`;
      }).join("");
      $("#more", v).hidden = state.shown >= sorted.length;
      $$("#trade-rows tr", v).forEach((tr) => {
        const open = () => noteModal(state.trades.find((x) => x.id === tr.dataset.id));
        tr.addEventListener("click", open);
        tr.addEventListener("keydown", (e) => { if (e.key === "Enter") open(); });
      });
    };
    $("#more", v).addEventListener("click", () => { state.shown += 50; drawRows(); });
    drawRows();
  }

  // ------------------------------------------------------------ journal section: trades, playbook, diary, share card
  const SETUP_COLORS = ["gold", "crimson", "green", "blue", "violet", "slate"];
  const MOODS = ["great", "good", "ok", "bad", "tilt"];
  const setupOf = (id) => (id && state.setups.find((s) => s.id === id)) || null;
  const safeUrl = (u) => { const s = String(u || "").trim(); return /^https:\/\/[^\s"'<>]+$/i.test(s) ? s : ""; };
  const reviewed = (x) => !!(x.note || x.feeling || x.lesson || x.setup_id || x.execution || (x.tags && x.tags.length));
  const PENCIL = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>';
  const CAM = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l1.6-2.5h6.8L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.2"/></svg>';
  // the trades of the account(s) picked in the journal (all accounts, one broker, or one account)
  function scopeOf() {
    const f = state.f;
    if (!f.broker) f.broker = "all";
    if (f.account !== "all" && !state.accounts.some((a) => a.id === f.account)) f.account = "all";
    const accs = state.accounts.filter((a) => (f.account === "all" ? f.broker === "all" || a.broker === f.broker : a.id === f.account));
    const ids = new Set(accs.map((a) => a.id));
    return { accs, scoped: state.trades.filter((x) => ids.has(x.account_id)) };
  }
  const accPick = () => {
    const f = state.f, brokers = [...new Set(state.accounts.map((a) => a.broker))];
    return `<select class="input jr-acc" id="acc-pick" aria-label="${esc(t("jx.acc"))}">
      <option value="all" ${f.account === "all" && f.broker === "all" ? "selected" : ""}>${t("jx.acc.all")}</option>
      ${brokers.length > 1 ? brokers.map((b) => `<option value="b:${esc(b)}" ${f.account === "all" && f.broker === b ? "selected" : ""}>${esc(t("jx.acc.broker", { b: brokerName(b) }))}</option>`).join("") : ""}
      ${state.accounts.map((a) => `<option value="${esc(a.id)}" ${f.account === a.id ? "selected" : ""}>${esc(accName(a))}</option>`).join("")}</select>`;
  };
  const segOf = (key, opts, attr = "data-f", cur = state.f[key]) => `<div class="seg" role="group">${opts.map(([val, lbl]) => `<button type="button" ${attr}="${key}" data-v="${val}" aria-pressed="${cur === val}">${t(lbl)}</button>`).join("")}</div>`;
  const PERIODS = [["today", "j.p.today"], ["week", "j.p.week"], ["month", "j.p.month"], ["year", "j.p.year"], ["all", "j.p.all"]];
  function wireFilters(v, after = render) {
    const f = state.f;
    const ap = $("#acc-pick", v);
    if (ap) ap.addEventListener("change", () => {
      const val = ap.value, a = state.accounts.find((x) => x.id === val);
      if (a) { f.account = a.id; f.broker = a.broker; } else { f.account = "all"; f.broker = val.startsWith("b:") ? val.slice(2) : "all"; }
      state.cal = null; state.shown = 25; render();
    });
    $$("[data-f]", v).forEach((b) => b.addEventListener("click", () => { f[b.dataset.f] = b.dataset.v; state.shown = 25; after(); }));
    $$("[data-fsel]", v).forEach((s) => s.addEventListener("change", () => { f[s.dataset.fsel] = s.value; state.shown = 25; after(); }));
    const fFrom = $("#f-from", v), fTo = $("#f-to", v);
    if (fFrom) {
      const setRange = () => { f.from = fFrom.value; f.to = fTo.value; if (f.from && f.to && f.from > f.to) [f.from, f.to] = [f.to, f.from]; after(); };
      fFrom.addEventListener("change", setRange); fTo.addEventListener("change", setRange);
    }
  }
  const headOf = (kicker, title, sub, actions = "") => `<div class="view-head jr-head"><div><p class="jr-kicker">${kicker}</p><h2 class="jr-title">${title}</h2><p class="muted jr-sub">${sub}</p></div>${actions ? `<div class="actions">${actions}</div>` : ""}</div>`;
  const pill = (s) => (s ? `<span class="st-pill st--${esc(s.color)}"><i></i>${esc(s.name)}</span>` : "");

  // ---- trades: every trade with its setup, tags, feeling and execution; a click opens the note
  function trades(v) {
    if (!approved()) { v.innerHTML = statusCard() + riskNote(); return; }
    const f = state.f;
    ["setup", "tag", "review"].forEach((k) => { if (!f[k]) f[k] = "all"; });
    if (f.setup !== "all" && f.setup !== "none" && !setupOf(f.setup)) f.setup = "all";
    const { scoped } = scopeOf();
    const tags = [...new Set(scoped.flatMap((x) => x.tags || []))].sort();
    if (f.tag !== "all" && !tags.includes(f.tag)) f.tag = "all";
    const symbols = [...new Set(scoped.map((x) => x.symbol))].sort();
    if (f.symbol !== "all" && !symbols.includes(f.symbol)) f.symbol = "all";
    const list = S.filterTrades(scoped, { ...f, account: "all" }).filter((x) =>
      (f.setup === "all" || (f.setup === "none" ? !x.setup_id : x.setup_id === f.setup)) &&
      (f.tag === "all" || (x.tags || []).includes(f.tag)) &&
      (f.review === "all" || (f.review === "done" ? reviewed(x) : !reviewed(x))))
      .sort((a, b) => +new Date(b.close_time) - +new Date(a.close_time));
    const st = S.compute(list, 0), nRev = list.filter(reviewed).length;
    const per = f.period === "custom" ? [...PERIODS, ["custom", "j.p.custom"]] : PERIODS;
    v.innerHTML = `
      ${headOf("Trading Journal", t("tl.title"), t("tl.sub"), `<button class="btn btn--ghost" type="button" id="btn-import">${t("j.import")}</button><button class="btn btn--gold" type="button" id="btn-add">${t("j.add")}</button>`)}
      <div class="filters">
        ${accPick()}
        ${segOf("period", per)}
        ${f.period === "custom" ? `<span class="range">
          <label><span>${t("j.from")}</span><input class="input" type="date" id="f-from" value="${esc(f.from || "")}"></label>
          <label><span>${t("j.to")}</span><input class="input" type="date" id="f-to" value="${esc(f.to || "")}"></label></span>` : ""}
        ${segOf("outcome", [["all", "j.out.all"], ["win", "j.out.win"], ["loss", "j.out.loss"]])}
        ${segOf("review", [["all", "tl.rev.all"], ["todo", "tl.rev.todo"], ["done", "tl.rev.done"]])}
        <select class="input" data-fsel="setup" aria-label="setup"><option value="all">${t("tl.setup.all")}</option><option value="none" ${f.setup === "none" ? "selected" : ""}>${t("tl.setup.none")}</option>${state.setups.map((s) => `<option value="${esc(s.id)}" ${f.setup === s.id ? "selected" : ""}>${esc(s.name)}</option>`).join("")}</select>
        ${tags.length ? `<select class="input" data-fsel="tag" aria-label="tag"><option value="all">${t("tl.tag.all")}</option>${tags.map((g) => `<option value="${esc(g)}" ${f.tag === g ? "selected" : ""}>#${esc(g)}</option>`).join("")}</select>` : ""}
        <select class="input" data-fsel="symbol" aria-label="symbol"><option value="all">${t("j.sym.all")}</option>${symbols.map((s) => `<option ${f.symbol === s ? "selected" : ""}>${esc(s)}</option>`).join("")}</select>
      </div>
      <div class="tl-sum">
        <div class="card tl-k"><span>${t("tl.k.trades")}</span><b>${st.count}</b></div>
        <div class="card tl-k"><span>Win rate</span><b>${st.count ? fmt.num(st.winRate, 1) + "%" : "–"}</b><small>${t("j.wr.sub", { w: st.wins, l: st.losses })}</small></div>
        <div class="card tl-k"><span>${t("j.total")}</span><b class="${cls(st.total)}">${money(st.total)}</b><small>${t("j.pf")} ${st.count ? pf(st.profitFactor) : "–"}</small></div>
        <div class="card tl-k tl-k--rev"><span>${t("tl.k.rev")}</span><b>${nRev}<small>/${list.length}</small></b><i class="tl-bar"><i style="width:${list.length ? ((nRev / list.length) * 100).toFixed(1) : 0}%"></i></i></div>
      </div>
      <section class="card tl-card">
        <div class="table-wrap"><table class="table table--click tl-table">
          <thead><tr><th>${t("j.col.date")}</th><th>${t("j.col.symbol")}</th><th>${t("j.col.side")}</th><th class="r">${t("j.col.lot")}</th><th>${t("tl.col.setup")}</th><th>${t("tl.col.tags")}</th><th>${t("tl.col.feel")}</th><th>${t("tl.col.exec")}</th><th class="r">${t("j.col.net")}</th></tr></thead>
          <tbody id="tl-rows"></tbody>
        </table></div>
        <div style="text-align:center;margin-top:14px"><button class="btn btn--quiet" type="button" id="more">${t("j.more")}</button></div>
      </section>
      ${riskNote()}`;
    wireFilters(v);
    $("#btn-import", v).addEventListener("click", importModal);
    $("#btn-add", v).addEventListener("click", () => addTradeModal());
    const drawRows = () => {
      const rows = list.slice(0, state.shown);
      $("#tl-rows", v).innerHTML = rows.length ? rows.map((x) => {
        const n = S.net(x), tg = x.tags || [], ex = +x.execution || 0;
        return `<tr data-id="${esc(x.id)}" tabindex="0" class="${reviewed(x) ? "" : "is-todo"}">
          <td class="c-date">${fmt.dateTime(x.close_time)}</td><td class="c-sym"><b>${esc(x.symbol)}</b></td>
          <td class="side-${x.side}">${x.side === "buy" ? "Buy" : "Sell"}</td><td class="r">${fmt.num(x.volume, 2)}</td>
          <td>${pill(setupOf(x.setup_id)) || '<span class="muted">–</span>'}</td>
          <td><span class="tl-tags">${tg.slice(0, 2).map((g) => `<span class="tl-tag">#${esc(g)}</span>`).join("")}${tg.length > 2 ? `<small class="muted">+${tg.length - 2}</small>` : ""}${!tg.length ? '<span class="muted">–</span>' : ""}</span></td>
          <td>${x.feeling ? `<span class="tl-feel tl-feel--${esc(x.feeling)}">${t("feel." + x.feeling)}</span>` : '<span class="muted">–</span>'}</td>
          <td class="tl-stars" aria-label="${ex}/5">${ex ? `<b>${"★".repeat(ex)}</b>${"★".repeat(5 - ex)}` : '<span class="muted">–</span>'}</td>
          <td class="r"><span class="tl-net">${safeUrl(x.shot) ? `<span class="tl-cam" title="${esc(t("tl.shot"))}">${CAM}</span>` : ""}<b class="${cls(n)}">${money(n)}</b></span></td></tr>`;
      }).join("") : `<tr class="tl-empty"><td colspan="9">${t("tl.none")}</td></tr>`;
      $("#more", v).hidden = state.shown >= list.length;
      $$("#tl-rows tr[data-id]", v).forEach((tr) => {
        const open = () => noteModal(state.trades.find((x) => x.id === tr.dataset.id));
        tr.addEventListener("click", open);
        tr.addEventListener("keydown", (e) => { if (e.key === "Enter") open(); });
      });
    };
    $("#more", v).addEventListener("click", () => { state.shown += 50; drawRows(); });
    drawRows();
  }

  // ---- playbook: the member's setups, their entry rules, and what each one really made
  function playbook(v) {
    if (!approved()) { v.innerHTML = statusCard() + riskNote(); return; }
    const { scoped } = scopeOf();
    const cards = state.setups.map((s) => { const tr = scoped.filter((x) => x.setup_id === s.id); return { s, tr, st: S.compute(tr, 0) }; });
    const none = scoped.filter((x) => !x.setup_id);
    const top = cards.filter((c) => c.st.count && c.st.total > 0).sort((a, b) => b.st.total - a.st.total)[0];
    const card = (c) => {
      const { s, tr, st } = c, last = tr.slice().sort((a, b) => +new Date(b.close_time) - +new Date(a.close_time)).slice(0, 12).reverse();
      const meta = [s.market, s.timeframe].filter(Boolean).map(esc).join(" · ");
      return `<article class="card pb st--${esc(s.color)}">
        <header class="pb__h"><span class="pb__dot" aria-hidden="true"></span><div class="pb__t"><h3>${esc(s.name)}</h3>${meta ? `<small>${meta}</small>` : ""}</div>
          ${c === top ? `<span class="badge badge--gold">${t("pb.best")}</span>` : ""}
          <button type="button" class="acc-edit" data-pb-edit="${esc(s.id)}" aria-label="${esc(t("pb.edit") + " " + s.name)}" title="${esc(t("pb.edit"))}">${PENCIL}</button></header>
        ${s.description ? `<p class="pb__d">${esc(s.description)}</p>` : ""}
        <div class="pb__k">
          <div><span>${t("pb.k.trades")}</span><b>${st.count}</b></div>
          <div><span>Win rate</span><b>${st.count ? fmt.num(st.winRate, 0) + "%" : "–"}</b></div>
          <div><span>${t("pb.k.net")}</span><b class="${cls(st.total)}">${st.count ? money(st.total) : "–"}</b></div>
          <div><span>${t("j.pf")}</span><b>${st.count ? pf(st.profitFactor) : "–"}</b></div>
        </div>
        ${last.length ? `<div class="pb__last" title="${esc(t("pb.last"))}"><small>${t("pb.last")}</small><span>${last.map((x) => `<i class="${S.net(x) >= 0 ? "is-up" : "is-down"}"></i>`).join("")}</span></div>` : ""}
        <div class="pb__rules"><p>${t("pb.rules")}</p>${(s.rules || []).length ? `<ol>${s.rules.map((r) => `<li>${esc(r)}</li>`).join("")}</ol>` : `<p class="muted">${t("pb.noRules")}</p>`}</div>
        <footer class="pb__f"><button type="button" class="btn btn--ghost btn--sm" data-pb-trades="${esc(s.id)}" ${st.count ? "" : "disabled"}>${t("pb.view")} →</button></footer>
      </article>`;
    };
    v.innerHTML = `
      ${headOf("Playbook", t("pb.title"), t("pb.sub"), `${state.accounts.length > 1 ? accPick() : ""}<button class="btn btn--gold" type="button" id="pb-add">+ ${t("pb.add")}</button>`)}
      ${cards.length ? `<div class="pb-grid">${cards.map(card).join("")}</div>`
        : `<section class="card empty"><h3>${t("pb.empty.t")}</h3><p>${t("pb.empty.d")}</p><div class="actions" style="margin-top:18px;justify-content:center"><button class="btn btn--gold" type="button" id="pb-add2">+ ${t("pb.add")}</button></div></section>`}
      ${none.length && cards.length ? `<section class="card pb-none"><div><b>${t("pb.none", { n: none.length })}</b><small class="muted">${t("pb.none.d")}</small></div><button type="button" class="btn btn--ghost btn--sm" data-pb-trades="none">${t("pb.tagNow")} →</button></section>` : ""}
      ${riskNote()}`;
    wireFilters(v);
    [$("#pb-add", v), $("#pb-add2", v)].forEach((b) => b && b.addEventListener("click", () => setupModal(null)));
    $$("[data-pb-edit]", v).forEach((b) => b.addEventListener("click", () => setupModal(setupOf(b.dataset.pbEdit))));
    $$("[data-pb-trades]", v).forEach((b) => b.addEventListener("click", () => {
      Object.assign(state.f, { setup: b.dataset.pbTrades, tag: "all", review: "all", period: "all", outcome: "all", symbol: "all" });
      location.hash = "#trades";
    }));
  }
  function setupModal(s) {
    const isNew = !s;
    const cur = s || { name: "", color: "gold", market: "", timeframe: "", description: "", rules: [] };
    let color = cur.color || "gold";
    openModal(t(isNew ? "pb.add" : "pb.edit"), `
      <form class="form-grid" id="pb-form">
        <label class="field"><span>${t("pb.f.name")}</span><input class="input" name="name" maxlength="60" required value="${esc(cur.name)}" placeholder="${esc(t("pb.f.name.ph"))}"></label>
        <div class="field"><span>${t("pb.f.color")}</span><div class="pb-colors">${SETUP_COLORS.map((c) => `<button type="button" class="pb-sw st--${c}" data-c="${c}" aria-pressed="${c === color}" aria-label="${c}"><i></i></button>`).join("")}</div></div>
        <div class="form-grid form-grid--2">
          <label class="field"><span>${t("pb.f.market")}</span><input class="input" name="market" maxlength="30" value="${esc(cur.market || "")}" placeholder="XAUUSD"></label>
          <label class="field"><span>${t("pb.f.tf")}</span><input class="input" name="timeframe" maxlength="20" value="${esc(cur.timeframe || "")}" placeholder="M15 / H1"></label>
        </div>
        <label class="field"><span>${t("pb.f.desc")}</span><textarea class="input" name="description" maxlength="400" rows="2" placeholder="${esc(t("pb.f.desc.ph"))}">${esc(cur.description || "")}</textarea></label>
        <label class="field"><span>${t("pb.f.rules")}</span><textarea class="input" name="rules" rows="5" placeholder="${esc(t("pb.f.rules.ph"))}">${esc((cur.rules || []).join("\n"))}</textarea></label>
        <div class="modal__foot" style="justify-content:space-between">
          ${isNew ? "<span></span>" : `<button type="button" class="btn btn--danger btn--sm" id="pb-del">${t("app.delete")}</button>`}
          <span style="display:flex;gap:10px"><button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit">${t("app.save")}</button></span>
        </div>
      </form>`, (box) => {
      $$("[data-c]", box).forEach((b) => b.addEventListener("click", () => { color = b.dataset.c; $$("[data-c]", box).forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.c === color))); }));
      $("#pb-form", box).addEventListener("submit", async (e) => {
        e.preventDefault();
        const fm = e.target, name = fm.name.value.trim();
        if (!name) { fm.name.focus(); return; }
        const row = { name: name.slice(0, 60), color, market: fm.market.value.trim().slice(0, 30), timeframe: fm.timeframe.value.trim().slice(0, 20),
          description: fm.description.value.trim().slice(0, 400), rules: fm.rules.value.split("\n").map((r) => r.trim()).filter(Boolean).slice(0, 15).map((r) => r.slice(0, 120)) };
        try {
          if (isNew) await state.store.addSetup(row); else await state.store.updateSetup(s.id, row);
          await reload(["setups"]); closeModal(); toast(t("app.saved")); render();
        } catch (err) { fail(err); }
      });
      const d = $("#pb-del", box);
      if (d) d.addEventListener("click", async () => {
        if (!d.dataset.armed) { d.dataset.armed = "1"; d.textContent = t("app.confirmDelete"); return; }
        try {
          await state.store.deleteSetup(s.id);
          state.trades.forEach((x) => { if (x.setup_id === s.id) x.setup_id = null; });
          await reload(["setups"]); closeModal(); toast(t("pb.deleted")); render();
        } catch (err) { fail(err); }
      });
    });
  }

  // ---- diary: today's checklist, mood and note, then every earlier day with its result
  function diary(v) {
    if (!approved()) { v.innerHTML = statusCard() + riskNote(); return; }
    const { scoped } = scopeOf();
    const byDay = S.compute(scoped, 0).byDay;
    const today = dayOf(new Date()), td = byDay.get(today), dToday = dayGet(today);
    const keys = new Set([...byDay.keys(), ...state.days.filter((d) => d.note || (d.checks || []).length || d.mood).map((d) => d.day)]);
    keys.delete(today);
    const all = [...keys].filter((k) => k < today).sort().reverse(), shown = all.slice(0, state.diaryShown || 21);
    const done = dToday.checks || [];
    // one compact row per day, grouped by week (Monday first) with the week's net
    const row = (k) => {
      const g = byDay.get(k), d = dayGet(k), ch = (d.checks || []).length, dt = new Date(k + "T12:00:00");
      const meta = [g ? t(g.count === 1 ? "dy.meta1" : "dy.meta", { n: g.count, w: g.wins, l: g.losses }) : t("dy.noTrades")];
      if (ch) meta.push(t("dy.chk", { n: ch, m: CHECKS.length }));
      return `<button type="button" class="dy-row ${g ? (g.net >= 0 ? "is-up" : "is-down") : ""}" data-dy="${k}">
        <span class="dy-row__d"><b>${dt.getDate()}</b><small>${fmt.date(dt, { weekday: "short" })}</small></span>
        <span class="dy-row__m"><span class="dy-row__meta">${meta.join(" · ")}</span>
          ${d.note ? `<span class="dy-row__note">${esc(d.note)}</span>` : `<span class="dy-row__note is-empty">+ ${t("dy.write")}</span>`}</span>
        <span class="dy-row__r"><b class="${g ? cls(g.net) : "muted"}">${g ? money(g.net) : "–"}</b>${d.mood ? `<span class="dy-mood dy-mood--${esc(d.mood)}">${t("mood." + d.mood)}</span>` : ""}</span>
      </button>`;
    };
    const weeks = [];
    shown.forEach((k) => {
      const ws = dayOf(S.weekStart(new Date(k + "T12:00:00")));
      let w = weeks[weeks.length - 1];
      if (!w || w.ws !== ws) weeks.push((w = { ws, keys: [] }));
      w.keys.push(k);
    });
    const week = (w) => {
      const a = new Date(w.ws + "T12:00:00"), b = new Date(a); b.setDate(b.getDate() + 6);
      const gs = w.keys.map((k) => byDay.get(k)).filter(Boolean), net = gs.reduce((x, g) => x + g.net, 0);
      return `<section class="card dy-week"><header class="dy-week__h"><span>${t("dy.week", { a: fmt.date(a, { day: "numeric", month: "short" }), b: fmt.date(b, { day: "numeric", month: "short", year: "numeric" }) })}</span>
        ${gs.length ? `<b class="${cls(net)}">${money(net)}</b>` : ""}</header><div class="dy-rows">${w.keys.map(row).join("")}</div></section>`;
    };
    v.innerHTML = `
      ${headOf("Trading Diary", t("dy.title"), t("dy.sub"), state.accounts.length > 1 ? accPick() : "")}
      <div class="dy">
        <section class="card dy-today">
          <div class="jr-box__h"><h3>${t("dy.today")} <small class="muted">${fmt.date(today + "T12:00:00", { weekday: "long", day: "numeric", month: "long" })}</small></h3><span class="muted jr-saved" id="note-saved" hidden>${t("jx.saved")}</span></div>
          <div class="jr-day__k"><div><span class="muted">${t("jx.day.net")}</span><b class="${td ? cls(td.net) : ""}">${td ? money(td.net) : "–"}</b></div><div><span class="muted">${t("jx.day.trades")}</span><b>${td ? td.count : 0}</b></div><div><span class="muted">${t("jx.day.wins")}</span><b>${td ? td.wins + "/" + td.count : "–"}</b></div></div>
          <div class="dy-today__in"><div>
          <p class="dy-lbl">${t("jx.mood")}</p>
          <div class="chips dy-moods">${MOODS.map((m) => `<button type="button" class="chip" data-mood="${m}" aria-pressed="${dToday.mood === m}">${t("mood." + m)}</button>`).join("")}</div>
          <div class="jr-box__h dy-lbl"><span>${t("jx.chk")}</span><span class="badge" id="chk-n">${done.length}/${CHECKS.length}</span></div>
          <ul class="jr-chk">${CHECKS.map((k) => `<li><label><input type="checkbox" data-chk="${k}" ${done.includes(k) ? "checked" : ""}><span>${t("jx.chk." + k)}</span></label></li>`).join("")}</ul>
          <p class="jr-ready ${done.length === CHECKS.length ? "is-on" : ""}" id="chk-ready">${t("jx.chk.ready")}</p>
          </div><div class="dy-today__note">
          <p class="dy-lbl">${t("jx.note")}</p>
          <textarea class="input jr-note" id="day-note" rows="6" placeholder="${esc(t("jx.note.ph"))}">${esc(dToday.note || "")}</textarea>
          </div></div>
        </section>
        <section class="dy-past">
          <h3 class="dy-h">${t("dy.past")} <span class="badge">${all.length}</span></h3>
          ${shown.length ? weeks.map(week).join("") : `<p class="muted">${t("dy.empty")}</p>`}
          ${all.length > shown.length ? `<div style="text-align:center;margin-top:12px"><button class="btn btn--quiet" type="button" id="dy-more">${t("j.more")}</button></div>` : ""}
        </section>
      </div>
      ${riskNote()}`;
    wireFilters(v);
    wireRail(v);
    $$("[data-dy]", v).forEach((b) => b.addEventListener("click", () => dayModal(b.dataset.dy, scoped, () => {
      Object.assign(state.f, { period: "custom", from: b.dataset.dy, to: b.dataset.dy, setup: "all", tag: "all", review: "all" });
      location.hash = "#trades";
    })));
    const mo = $("#dy-more", v); if (mo) mo.addEventListener("click", () => { state.diaryShown = (state.diaryShown || 21) + 42; render(); });
  }

  // ---- share card: a 1080 x 1350 image of the member's own results, drawn on a canvas
  const SH_THEMES = {
    maroon: { bg: ["#2b0207", "#420000", "#14030a"], ink: "#f8ecd2", mute: "rgba(248,236,210,.62)", line: "rgba(248,236,210,.14)", gold: ["#f7e6a6", "#d9b866", "#a8823e"], up: "#9be3b0", down: "#ff8f9f", card: "rgba(255,240,210,.06)" },
    ivory: { bg: ["#fbf8f2", "#f1e9dc", "#e7dccb"], ink: "#2a1410", mute: "rgba(42,20,16,.58)", line: "rgba(42,20,16,.12)", gold: ["#c9a35a", "#a8823e", "#7a5a26"], up: "#1f8a4c", down: "#b0213a", card: "rgba(66,0,0,.045)" },
    noir: { bg: ["#16120f", "#0b0a0b", "#1c1410"], ink: "#f3ece0", mute: "rgba(243,236,224,.58)", line: "rgba(243,236,224,.12)", gold: ["#f6e3a0", "#e2c06c", "#b78e4a"], up: "#8fdca8", down: "#ff8a99", card: "rgba(255,255,255,.05)" }
  };
  let markImg = null;
  const loadMark = () => markImg || (markImg = new Promise((ok) => { const im = new Image(); im.onload = () => ok(im); im.onerror = () => ok(null); im.src = "assets/img/mark.svg"; }));
  function share(v) {
    if (!approved()) { v.innerHTML = statusCard() + riskNote(); return; }
    const sh = state.share || (state.share = { period: "month", theme: "maroon", amount: true, wr: true, name: true, curve: true });
    const { scoped, accs } = scopeOf();
    v.innerHTML = `
      ${headOf("Share", t("sh.title"), t("sh.sub"))}
      <div class="sh">
        <div class="card sh__prev"><canvas id="sh-cv" width="1080" height="1350" role="img" aria-label="${esc(t("sh.title"))}"></canvas></div>
        <aside class="card sh__ctl">
          <div class="field"><span>${t("jx.acc")}</span>${accPick()}</div>
          <div class="field"><span>${t("sh.period")}</span>${segOf("period", PERIODS, "data-sp", sh.period)}</div>
          <div class="field"><span>${t("sh.style")}</span><div class="sh-themes">${Object.keys(SH_THEMES).map((k) => `<button type="button" class="sh-th sh-th--${k}" data-sh-th="${k}" aria-pressed="${sh.theme === k}"><i></i><span>${t("sh.th." + k)}</span></button>`).join("")}</div></div>
          <div class="field"><span>${t("sh.show")}</span><div class="sh-tgs">${["amount", "wr", "curve", "name"].map((k) => `<label class="sh-tg"><input type="checkbox" data-sh="${k}" ${sh[k] ? "checked" : ""}><span>${t("sh." + k)}</span></label>`).join("")}</div></div>
          <p class="muted sh-note">${t("sh.note")}</p>
          <div class="sh-btns"><button class="btn btn--gold" type="button" id="sh-dl">${t("sh.download")}</button><button class="btn btn--ghost" type="button" id="sh-copy">${t("sh.copy")}</button></div>
        </aside>
      </div>
      ${riskNote()}`;
    wireFilters(v);
    const cv = $("#sh-cv", v);
    const startBal = accs.reduce((a, x) => a + (+x.start_balance || 0), 0);
    const draw = async () => {
      const list = S.filterTrades(scoped, { period: sh.period });
      const firstT = list.length ? Math.min(...list.map((x) => +new Date(x.close_time))) : null;
      const openBal = startBal + (firstT ? scoped.filter((x) => +new Date(x.close_time) < firstT).reduce((a, x) => a + S.net(x), 0) : 0);
      const st = S.compute(list, openBal);
      try { await Promise.all([document.fonts.load('600 120px "Kanit"'), document.fonts.load('500 32px "IBM Plex Sans Thai"'), document.fonts.load('600 32px "IBM Plex Sans Thai"')]); } catch { /* system font */ }
      const mark = await loadMark();
      drawShare(cv, { st, openBal, list, mark }, sh);
    };
    $$("[data-sp]", v).forEach((b) => b.addEventListener("click", () => { sh.period = b.dataset.v; $$("[data-sp]", v).forEach((x) => x.setAttribute("aria-pressed", String(x === b))); draw(); }));
    $$("[data-sh-th]", v).forEach((b) => b.addEventListener("click", () => { sh.theme = b.dataset.shTh; $$("[data-sh-th]", v).forEach((x) => x.setAttribute("aria-pressed", String(x === b))); draw(); }));
    $$("[data-sh]", v).forEach((c) => c.addEventListener("change", () => { sh[c.dataset.sh] = c.checked; draw(); }));
    $("#sh-dl", v).addEventListener("click", () => cv.toBlob((b) => {
      if (!b) return;
      const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = `otm-pnl-${sh.period}-${dayOf(new Date())}.png`;
      document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    }, "image/png"));
    $("#sh-copy", v).addEventListener("click", async () => {
      try {
        if (!window.ClipboardItem || !navigator.clipboard || !navigator.clipboard.write) throw new Error("no");
        await navigator.clipboard.write([new ClipboardItem({ "image/png": new Promise((ok) => cv.toBlob(ok, "image/png")) })]);
        toast(t("sh.copied"));
      } catch { toast(t("sh.copyFail")); }
    });
    draw();
  }
  function drawShare(cv, d, sh) {
    const T = SH_THEMES[sh.theme] || SH_THEMES.maroon, W = cv.width, H = cv.height, P = 88;
    const x = cv.getContext("2d"), st = d.st;
    const HEAD = '"Kanit", "IBM Plex Sans Thai", system-ui, sans-serif', BODY = '"IBM Plex Sans Thai", system-ui, sans-serif';
    const font = (w, s, f = BODY) => { x.font = `${w} ${s}px ${f}`; };
    const gold = (y0, y1) => { const g = x.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, T.gold[0]); g.addColorStop(.55, T.gold[1]); g.addColorStop(1, T.gold[2]); return g; };
    const round = (x0, y0, w, h, r) => { x.beginPath(); x.moveTo(x0 + r, y0); x.arcTo(x0 + w, y0, x0 + w, y0 + h, r); x.arcTo(x0 + w, y0 + h, x0, y0 + h, r); x.arcTo(x0, y0 + h, x0, y0, r); x.arcTo(x0, y0, x0 + w, y0, r); x.closePath(); };
    const fit = (text, max, w, s, f) => { let z = s; font(w, z, f); while (x.measureText(text).width > max && z > 20) { z -= 4; font(w, z, f); } return z; };
    x.textBaseline = "alphabetic"; x.textAlign = "left";
    // background: a soft three-stop wash, a faint chart grid and a glow behind the number
    const bg = x.createLinearGradient(0, 0, W, H); bg.addColorStop(0, T.bg[0]); bg.addColorStop(.5, T.bg[1]); bg.addColorStop(1, T.bg[2]);
    x.fillStyle = bg; x.fillRect(0, 0, W, H);
    x.strokeStyle = T.line; x.lineWidth = 1; x.globalAlpha = .45;
    for (let gx = P; gx < W; gx += 112) { x.beginPath(); x.moveTo(gx + .5, 0); x.lineTo(gx + .5, H); x.stroke(); }
    for (let gy = 40; gy < H; gy += 112) { x.beginPath(); x.moveTo(0, gy + .5); x.lineTo(W, gy + .5); x.stroke(); }
    x.globalAlpha = 1;
    const glow = x.createRadialGradient(W * .3, 430, 10, W * .3, 430, 560); glow.addColorStop(0, sh.theme === "ivory" ? "rgba(206,172,92,.22)" : "rgba(229,33,80,.16)"); glow.addColorStop(1, "rgba(0,0,0,0)");
    x.fillStyle = glow; x.fillRect(0, 0, W, H);
    // header: mark, wordmark, period chip
    if (d.mark) x.drawImage(d.mark, P, 78, 76, 76);
    font(600, 34, HEAD); x.fillStyle = T.ink; x.fillText("Order The Market", P + 96, 112);
    font(500, 22); x.fillStyle = T.mute; x.fillText("TRADING JOURNAL", P + 97, 146);
    const lbl = t("j.p." + sh.period);
    font(600, 26); const lw = x.measureText(lbl).width + 52;
    round(W - P - lw, 84, lw, 60, 30); x.fillStyle = T.card; x.fill(); x.strokeStyle = T.line; x.lineWidth = 2; x.stroke();
    x.fillStyle = T.ink; x.textAlign = "center"; x.fillText(lbl, W - P - lw / 2, 123); x.textAlign = "left";
    // the headline number: net in dollars, or the return when the amount is hidden
    const roi = d.openBal > 0 ? (st.total / d.openBal) * 100 : null;
    const pctTxt = roi == null ? "" : (roi > 0 ? "+" : roi < 0 ? "−" : "") + fmt.num(Math.abs(roi), 2) + "%";
    const big = !st.count ? "–" : sh.amount ? money(st.total) : (pctTxt || "–");
    font(500, 30); x.fillStyle = T.mute; x.fillText(t(sh.amount || !st.count ? "sh.c.net" : "sh.c.ret"), P, 300);
    const bz = fit(big, W - P * 2, 600, 168, HEAD);
    x.fillStyle = st.total < 0 ? T.down : gold(330, 330 + bz); x.fillText(big, P - 4, 310 + bz * .86);
    let y = 310 + bz * .86 + 64;
    font(500, 34);
    if (!st.count) { x.fillStyle = T.mute; x.fillText(t("sh.c.none"), P, y); }
    else if (sh.amount && pctTxt) { x.fillStyle = st.total < 0 ? T.down : T.up; x.fillText(pctTxt, P, y); const pw = x.measureText(pctTxt).width; x.fillStyle = T.mute; x.fillText(" " + t("sh.c.ofBal"), P + pw, y); }
    else if (st.count) { x.fillStyle = T.mute; x.fillText(t("sh.c.trades") + " " + st.count, P, y); }
    // balance curve
    const cTop = 640, cBot = 930;
    if (sh.curve && st.curve.length > 1) {
      const pts = [0, ...st.curve.map((p) => p.value)], lo = Math.min(0, ...pts), hi = Math.max(0, ...pts), span = hi - lo || 1;
      const px = (i) => P + (i / (pts.length - 1)) * (W - P * 2), py = (val) => cBot - ((val - lo) / span) * (cBot - cTop);
      x.strokeStyle = T.line; x.setLineDash([6, 8]); x.lineWidth = 2; x.beginPath(); x.moveTo(P, py(0)); x.lineTo(W - P, py(0)); x.stroke(); x.setLineDash([]);
      const area = x.createLinearGradient(0, cTop, 0, cBot); area.addColorStop(0, st.total < 0 ? "rgba(255,120,140,.28)" : (sh.theme === "ivory" ? "rgba(168,130,62,.28)" : "rgba(238,216,117,.26)")); area.addColorStop(1, "rgba(0,0,0,0)");
      x.beginPath(); pts.forEach((val, i) => (i ? x.lineTo(px(i), py(val)) : x.moveTo(px(i), py(val)))); x.lineTo(px(pts.length - 1), cBot); x.lineTo(P, cBot); x.closePath(); x.fillStyle = area; x.fill();
      x.beginPath(); pts.forEach((val, i) => (i ? x.lineTo(px(i), py(val)) : x.moveTo(px(i), py(val))));
      x.strokeStyle = st.total < 0 ? T.down : gold(cTop, cBot); x.lineWidth = 6; x.lineJoin = "round"; x.lineCap = "round"; x.stroke();
      const lx = px(pts.length - 1), ly = py(pts[pts.length - 1]);
      x.beginPath(); x.arc(lx, ly, 11, 0, Math.PI * 2); x.fillStyle = st.total < 0 ? T.down : T.gold[1]; x.fill();
    }
    // stat boxes
    const days = [...st.byDay.values()], best = days.length ? days.reduce((a, b) => (b.net > a.net ? b : a)) : null;
    const boxes = [[t("sh.c.trades"), st.count ? String(st.count) : "–"]];
    if (sh.wr) boxes.push([t("sh.c.wr"), st.count ? fmt.num(st.winRate, 0) + "%" : "–"]);
    boxes.push([t("sh.c.pf"), st.count ? pf(st.profitFactor) : "–"]);
    boxes.push(sh.amount ? [t("sh.c.best"), best && best.net > 0 ? money(best.net) : "–"] : [t("sh.c.days"), days.length ? days.filter((g) => g.net > 0).length + "/" + days.length : "–"]);
    const gap = 20, bw = (W - P * 2 - gap * (boxes.length - 1)) / boxes.length, by = 990, bh = 150;
    boxes.forEach(([k, val], i) => {
      const bx = P + i * (bw + gap);
      round(bx, by, bw, bh, 26); x.fillStyle = T.card; x.fill(); x.strokeStyle = T.line; x.lineWidth = 2; x.stroke();
      font(500, 24); x.fillStyle = T.mute; x.fillText(k, bx + 26, by + 52);
      fit(val, bw - 52, 600, 46, HEAD); x.fillStyle = T.ink; x.fillText(val, bx + 26, by + 116);
    });
    // footer: name and range, slogan
    const range = d.list.length ? `${fmt.date(Math.min(...d.list.map((q) => +new Date(q.close_time))), { day: "numeric", month: "short" })} – ${fmt.date(Math.max(...d.list.map((q) => +new Date(q.close_time))), { day: "numeric", month: "short", year: "numeric" })}` : fmt.date(new Date(), { day: "numeric", month: "short", year: "numeric" });
    font(500, 26); x.fillStyle = T.mute;
    const who = sh.name ? (state.me.full_name || "").trim() : "";
    x.fillText(who ? `${t("sh.c.by")} ${who}` : range, P, 1218);
    if (who) { x.textAlign = "right"; x.fillText(range, W - P, 1218); x.textAlign = "left"; }
    x.strokeStyle = T.line; x.lineWidth = 2; x.beginPath(); x.moveTo(P, 1250); x.lineTo(W - P, 1250); x.stroke();
    font(600, 26, HEAD); x.fillStyle = gold(1270, 1300); x.fillText("Your success is our mission", P, 1296);
    font(500, 22); x.fillStyle = T.mute; x.textAlign = "right"; x.fillText(t("sh.c.risk"), W - P, 1296); x.textAlign = "left";
  }

  // ------------------------------------------------------------ News Direction: today's direction, next big news, calendar, intraday + swing signal
  // which kind of news an event is (for its short Thai/English description), in order of how much it moves gold
  const EV_KINDS = [["fomc", /fomc|federal funds/i], ["nfp", /non-farm/i], ["cpi", /\bcpi\b/i], ["fed", /fed chair|powell/i], ["pce", /\bpce\b/i],
    ["ppi", /\bppi\b/i], ["gdp", /\bgdp\b/i], ["unemp", /unemployment rate/i], ["ahe", /average hourly/i], ["retail", /retail sales/i],
    ["ism", /\bism\b/i], ["jolts", /jolts/i], ["adp", /\badp\b/i], ["claims", /unemployment claims|jobless/i]];
  const evKind = (title) => (EV_KINDS.find(([, r]) => r.test(title || "")) || ["other"])[0];
  const EV_CODE = { fomc: "FOMC", nfp: "NFP", cpi: "CPI", fed: "FED", pce: "PCE", ppi: "PPI", gdp: "GDP", unemp: "UR", ahe: "AHE", retail: "RETAIL", ism: "ISM", jolts: "JOLTS", adp: "ADP", claims: "CLAIMS" };
  const evCode = (title) => EV_CODE[evKind(title)] || String(title || "USD").split(/\s+/)[0].slice(0, 7).toUpperCase();
  const evRank = (e) => { const i = EV_KINDS.findIndex(([k]) => k === evKind(e.title)); return i < 0 ? 99 : i; };
  const deskOf = (k) => (state.desk || []).find((d) => d.kind === k) || { kind: k, side: "", status: "none", title: "", note: "" };
  const isOwner = () => state.me && state.me.role === "owner";
  const ARROW = { buy: '<path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/>', sell: '<path d="M12 5v14M5.5 12.5 12 19l6.5-6.5"/>', neutral: '<path d="M5 12h14M14 7l5 5-5 5"/>', "": '<path d="M7 12h10"/>' };
  const num = (x) => (x == null || x === "" || isNaN(+x) ? "–" : fmt.num(+x, +x % 1 ? 2 : 0));
  const resBadge = (r) => `<span class="dk-res dk-res--${r}">${r === "win" ? "✓" : "✗"} ${t("desk.rec." + r)}</span>`;
  const biasChips = (e) => `${e.usd_bias ? `<span class="dk-chip dk-chip--${e.usd_bias === "bull" ? "up" : "down"}">${e.usd_bias === "bull" ? "▲" : "▼"} ${t("desk.usd." + e.usd_bias)}</span>` : ""}${e.gold_bias ? `<span class="dk-chip dk-chip--${e.gold_bias}">XAUUSD <b>${e.gold_bias === "buy" ? "BUY" : "SELL"}</b></span>` : ""}`;

  function desk(v) {
    if (!approved()) { v.innerHTML = statusCard() + riskNote(); return; }
    const now = Date.now(), own = isOwner();
    const events = (state.events || []).slice().sort((a, b) => +new Date(a.at) - +new Date(b.at));
    const upcoming = events.filter((e) => +new Date(e.at) > now);
    // the next release; several at the same minute (NFP, unemployment, earnings) count as one, led by the one
    // the team has given a view on, then by the biggest. The card counts only releases that carry a view (the ones
    // NewsX follows), so it names the same next event NewsX does; with no view anywhere it falls back to any release
    const withView = upcoming.filter((e) => e.usd_bias || e.gold_bias);
    const nextAt = withView.length ? withView[0].at : upcoming.length ? upcoming[0].at : null;
    const viewed = (e) => (e.usd_bias || e.gold_bias ? 0 : 1);
    const same = nextAt ? upcoming.filter((e) => +new Date(e.at) === +new Date(nextAt)).sort((a, b) => viewed(a) - viewed(b) || evRank(a) - evRank(b)) : [];
    const nx = same[0];
    const dir = deskOf("direction"), dside = dir.side || "";
    const editBtn = (attr, label) => (own ? `<button type="button" class="acc-edit dk-edit" ${attr} aria-label="${esc(label)}" title="${esc(label)}">${PENCIL}</button>` : "");
    const when = (iso, o = { weekday: "long", day: "numeric", month: "short" }) => `${fmt.date(iso, o)} · ${new Intl.DateTimeFormat(I.lang === "th" ? "th-TH" : "en-GB", { hour: "2-digit", minute: "2-digit" }).format(new Date(iso))}`;

    const hm = (iso) => new Intl.DateTimeFormat(I.lang === "th" ? "th-TH" : "en-GB", { hour: "2-digit", minute: "2-digit" }).format(new Date(iso));

    // a signal: side and the three levels in one big row, reason underneath; an empty slot folds to one line
    const sigCard = (kind) => {
      const d = deskOf(kind), on = d.side === "buy" || d.side === "sell";
      if (!on) return `<section class="card dk-sig is-off">
        <div class="dk-sig__h"><span class="dk-k">${t("desk." + kind)}</span><span class="dk-status dk-status--none">${t("desk.st.none")}</span>${editBtn(`data-desk-edit="${kind}"`, t("desk.edit"))}</div>
        <p class="dk-wait">${t("desk.notOut.d")}</p></section>`;
      const risk = d.entry != null && d.sl != null ? Math.abs(+d.entry - +d.sl) : 0, reward = d.entry != null && d.tp != null ? Math.abs(+d.tp - +d.entry) : 0;
      return `<section class="card dk-sig dk-sig--${d.side}">
        <div class="dk-sig__h"><span class="dk-k">${t("desk." + kind)}</span>
          <span class="dk-status dk-status--${esc(d.status || "none")}">${t("desk.st." + (d.status || "none"))}</span>${editBtn(`data-desk-edit="${kind}"`, t("desk.edit"))}</div>
        <div class="dk-sig__body">
          <div class="dk-sig__side"><b>${d.side === "buy" ? "BUY" : "SELL"}</b><span>XAUUSD</span></div>
          <div class="dk-lv">
            <div><span>ENTRY</span><b>${num(d.entry)}</b></div>
            <div class="dk-lv--tp"><span>TP</span><b>${num(d.tp)}</b></div>
            <div class="dk-lv--sl"><span>SL</span><b>${num(d.sl)}</b></div>
          </div>
        </div>
        <div class="dk-sig__f">
          ${d.note ? `<p class="dk-why"><span class="dk-k">${t("desk.why")}</span> ${esc(d.note)}</p>` : "<span></span>"}
          <span class="dk-sig__meta">${risk && reward ? `<b>RR 1 : ${fmt.num(reward / risk, 1)}</b>` : ""}${d.updated_at ? `<small>${t("desk.upd", { t: fmt.dateTime(d.updated_at) })}</small>` : ""}</span>
        </div>
      </section>`;
    };

    // calendar: one card per release with a big date, the stripe shows the team's gold view; past ones dim
    const today = dayOf(new Date());
    // the other releases of the same news (statement, projections, press conference; y/y and core of CPI; jobs
    // numbers that come with NFP) fold away under the one that matters most; the main release's view covers them
    const subRow = (s) => {
      const past = +new Date(s.at) <= now, own = s.usd_bias || s.gold_bias;
      return `<li class="dk-sub ${past ? "is-past" : ""}">
        <em>${hm(s.at)}</em>
        <span class="dk-sub__m"><b>${esc(s.title)}</b>${s.forecast || s.previous ? `<small>${t("desk.fc")} ${esc(s.forecast || "–")} · ${t("desk.pv")} ${esc(s.previous || "–")}</small>` : ""}</span>
        <span class="dk-sub__b">${own ? biasChips(s) : ""}</span>
        ${editBtn(`data-ev-edit="${esc(s.id)}"`, t("desk.ev.edit"))}
      </li>`;
    };
    const evRow = (e, subs = []) => {
      const past = +new Date(e.at) <= now, kd = evKind(e.title), d = new Date(e.at), isToday = dayOf(d) === today;
      const view = e.gold_bias === "buy" ? "buy" : e.gold_bias === "sell" ? "sell" : "none";
      return `<div class="dk-ev dk-ev--${view} ${past ? "is-past" : ""} ${e === nx ? "is-next" : ""}">
        <span class="dk-ev__d ${isToday ? "is-today" : ""}"><b>${d.getDate()}</b><small>${isToday ? t("desk.today") : fmt.date(d, { month: "short" })}</small><em>${hm(e.at)}</em></span>
        <span class="dk-ev__m">
          <b class="dk-ev__ti">${esc(e.title)}</b>
          <small>${kd !== "other" ? t("desk.ev." + kd) : "USD"} · ${fmt.date(d, { weekday: "long" })}</small>
          ${e.forecast || e.previous ? `<small class="dk-ev__fp">${t("desk.fc")} <b>${esc(e.forecast || "–")}</b> · ${t("desk.pv")} <b>${esc(e.previous || "–")}</b></small>` : ""}
          ${e.note ? `<small class="dk-ev__note">${esc(e.note)}</small>` : ""}
          <span class="dk-ev__b">${biasChips(e) || `<span class="dk-chip">${past ? t("desk.out") : t("desk.viewSoon")}</span>`}${e.result ? resBadge(e.result) : ""}</span>
          ${subs.length ? `<details class="dk-more"><summary><span class="dk-more__s">${t("desk.more.show", { n: subs.length })}</span><span class="dk-more__h">${t("desk.more.hide", { n: subs.length })}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><ul class="dk-subs">${subs.map(subRow).join("")}</ul></details>` : ""}
        </span>
        ${editBtn(`data-ev-edit="${esc(e.id)}"`, t("desk.ev.edit"))}
      </div>`;
    };
    // one card per news: same family within 6 hours; the lead is the one with the team's view, then the headline number
    const FAMILY = { unemp: "nfp", ahe: "nfp" };
    const LEAD = [/federal funds/i, /^cpi m\/m/i, /^core cpi m\/m/i, /non-farm/i, /^ppi m\/m/i, /^core pce/i, /gdp/i];
    const leadRank = (e) => { const i = LEAD.findIndex((r) => r.test(e.title || "")); return i < 0 ? 99 : i; };
    const groups = [];
    for (const e of events) {
      const k = evKind(e.title), f = FAMILY[k] || k;
      const g = f !== "other" && groups.find((x) => x.f === f && Math.abs(+new Date(x[0].at) - +new Date(e.at)) < 6 * 36e5);
      if (g) g.push(e); else { const n = [e]; n.f = f; groups.push(n); }
    }
    groups.forEach((g) => g.sort((a, b) => viewed(a) - viewed(b) || leadRank(a) - leadRank(b) || evRank(a) - evRank(b) || +new Date(a.at) - +new Date(b.at)));
    groups.sort((a, b) => Math.min(...a.map((e) => +new Date(e.at))) - Math.min(...b.map((e) => +new Date(e.at))));
    const cd = nx ? +new Date(nx.at) - now : 0;

    // track record: was the gold view right? one line per news; the owner also sees past views still waiting for a result
    const rec = state.record || [], done = rec.filter((e) => e.result === "win" || e.result === "loss");
    const sameNews = (a, b) => { const fa = FAMILY[evKind(a.title)] || evKind(a.title), fb = FAMILY[evKind(b.title)] || evKind(b.title); return fa !== "other" && fa === fb && Math.abs(+new Date(a.at) - +new Date(b.at)) < 6 * 36e5; };
    const pend = [];
    if (own) for (const e of rec) {
      if (e.result || !e.gold_bias || +new Date(e.at) > now || done.some((d) => sameNews(d, e))) continue;
      const i = pend.findIndex((p) => sameNews(p, e));
      if (i < 0) pend.push(e); else if (leadRank(e) < leadRank(pend[i])) pend[i] = e;
    }
    const wins = done.filter((e) => e.result === "win").length, losses = done.length - wins;
    let streak = 0; for (const e of done) { if (e.result !== "win") break; streak++; }
    const recItem = (e) => { const d = new Date(e.at); return `<li class="dk-rec__i is-${e.result || "pend"}">
      <span class="dk-rec__d"><b>${d.getDate()}</b><small>${fmt.date(d, { month: "short" })}</small></span>
      <span class="dk-rec__m"><b>${esc(evCode(e.title))}</b><small>${esc(e.title)}</small>${e.result_note ? `<small class="dk-rec__note">${esc(e.result_note)}</small>` : ""}</span>
      <span class="dk-rec__b">${biasChips(e)}</span>
      ${e.result ? resBadge(e.result) : `<span class="dk-res dk-res--pend">${t("desk.rec.pend")}</span>`}
      ${own ? `<span class="dk-rec__own">${["win", "loss"].map((r) => `<button type="button" class="dk-rb dk-rb--${r}" data-res="${r}" data-id="${esc(e.id)}" aria-pressed="${e.result === r}" title="${esc(t("desk.rec.mark." + r))}" aria-label="${esc(t("desk.rec.mark." + r))}">${r === "win" ? "✓" : "✗"}</button>`).join("")}</span>` : ""}
    </li>`; };
    const recCard = done.length || pend.length ? `<section class="card dk-rec">
      <div class="dk-cal__h"><div><h3>${t("desk.rec")}</h3><p class="muted">${t("desk.rec.d")}</p></div></div>
      ${done.length ? `<div class="dk-rec__stats">
        <div class="is-win"><b>${wins}</b><span>${t("desk.rec.win")}</span></div>
        <div class="is-loss"><b>${losses}</b><span>${t("desk.rec.loss")}</span></div>
        <div><b>${Math.round((wins * 100) / done.length)}%</b><span>${t("desk.rec.rate")}</span></div>
        <div><b>${streak}</b><span>${t("desk.rec.streak")}</span></div>
      </div>` : ""}
      <ul class="dk-rec__list">${[...pend, ...done.slice(0, 12)].map(recItem).join("")}</ul>
    </section>` : "";

    // signal record: every intraday / swing signal and how it ended (a database trigger logs them; the owner can correct)
    const slog = state.sigLog || [], sDone = slog.filter((l) => l.status === "tp" || l.status === "sl");
    // pips, as NewsX counts them (gold: 1.00 in price = 10 pips); its history carries pips, a typed signal its levels
    const pts = (l) => { const p = l.pips != null ? Math.abs(+l.pips) : l.entry == null ? null : l.status === "tp" && l.tp != null ? Math.abs(l.tp - l.entry) * 10 : l.status === "sl" && l.sl != null ? Math.abs(l.entry - l.sl) * 10 : null;
      return p == null ? null : l.status === "tp" ? p : l.status === "sl" ? -p : null; };
    const ptsTxt = (n) => (n > 0 ? "+" : n < 0 ? "−" : "") + Math.abs(Math.round(n * 10) / 10);
    const sTp = sDone.filter((l) => l.status === "tp").length, sSl = sDone.length - sTp, sNet = sDone.reduce((a, l) => a + (pts(l) || 0), 0);
    const sBadge = (l) => { const p = pts(l);
      if (l.status === "tp") return `<span class="dk-res dk-res--win">✓ TP${p != null ? " " + ptsTxt(p) + " pips" : ""}</span>`;
      if (l.status === "sl") return `<span class="dk-res dk-res--loss">✗ SL${p != null ? " " + ptsTxt(p) + " pips" : ""}</span>`;
      return `<span class="dk-res dk-res--pend">${t(l.status === "void" ? "desk.slog.void" : l.status === "closed" ? "desk.slog.be" : "desk.st." + l.status)}</span>`; };
    const sItem = (l) => { const d = new Date(l.opened_at), cls = l.status === "tp" ? "win" : l.status === "sl" ? "loss" : "pend";
      return `<li class="dk-rec__i is-${cls}">
      <span class="dk-rec__d"><b>${d.getDate()}</b><small>${fmt.date(d, { month: "short" })}</small></span>
      <span class="dk-rec__m"><b>${t("desk." + l.kind)}</b><small>${[l.tp != null ? "TP " + l.tp : "", l.sl != null ? "SL " + l.sl : ""].filter(Boolean).join(" · ")}</small></span>
      <span class="dk-rec__b"><span class="dk-chip dk-chip--${l.side}">${l.side.toUpperCase()}${l.entry != null ? ` <b>${esc(String(l.entry))}</b>` : ""}</span></span>
      ${sBadge(l)}
      ${own ? `<span class="dk-rec__own">${[["tp", "TP"], ["sl", "SL"], ["closed", "BE"]].map(([r, lb]) => `<button type="button" class="dk-rb dk-rb--${r === "tp" ? "win" : r === "sl" ? "loss" : "be"}" data-slres="${r}" data-id="${esc(l.id)}" aria-pressed="${l.status === r}" aria-label="${esc(t("desk.slog.mark", { s: lb }))}" title="${esc(t("desk.slog.mark", { s: lb }))}">${lb}</button>`).join("")}</span>` : ""}
    </li>`; };
    const sigRecCard = `<section class="card dk-rec dk-rec--sig">
      <div class="dk-cal__h"><div><h3>${t("desk.slog")}</h3><p class="muted">${t("desk.slog.d")}</p></div></div>
      ${sDone.length ? `<div class="dk-rec__stats">
        <div class="is-win"><b>${sTp}</b><span>${t("desk.st.tp")}</span></div>
        <div class="is-loss"><b>${sSl}</b><span>${t("desk.st.sl")}</span></div>
        <div><b>${Math.round((sTp * 100) / sDone.length)}%</b><span>${t("desk.slog.rate")}</span></div>
        <div class="${sNet > 0 ? "is-win" : sNet < 0 ? "is-loss" : ""}"><b>${ptsTxt(sNet)}</b><span>${t("desk.slog.pts")}</span></div>
      </div>` : ""}
      ${slog.length ? `<ul class="dk-rec__list">${slog.slice(0, 20).map(sItem).join("")}</ul>` : `<p class="muted dk-rec__none">${t("desk.slog.none")}</p>`}
    </section>`;

    v.innerHTML = `
      ${headOf("News Direction", t("desk.title"), t("desk.sub"))}
      <div class="dk-top">
        <section class="card dk-dir dk-dir--${dside || "none"}">
          <div class="dk-dir__h"><span class="dk-k">${t("desk.dir")}</span>${editBtn('data-desk-edit="direction"', t("desk.edit"))}</div>
          <div class="dk-dir__main">
            <span class="dk-arrow" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${ARROW[dside] || ARROW[""]}</svg></span>
            <div><b class="dk-dir__side">${dside ? t("desk.side." + dside) : t("desk.noDir")}</b><span class="dk-dir__sym">XAUUSD</span></div>
          </div>
          ${dir.title ? `<p class="dk-dir__title">${esc(dir.title)}</p>` : ""}
          ${dir.note ? `<p class="dk-dir__note">${esc(dir.note)}</p>` : ""}
          <div class="dk-scale" aria-hidden="true">${["buy", "neutral", "sell"].map((k) => `<span class="dk-scale--${k} ${dside === k ? "is-on" : ""}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${ARROW[k]}</svg><small>${t("desk.scale." + k)}</small></span>`).join("")}</div>
          <div class="dk-foot"><span>${dside && dir.updated_at ? t("desk.upd", { t: fmt.dateTime(dir.updated_at) }) : t("desk.noDir.d")}</span></div>
        </section>
        <section class="card dk-next">
          <div class="dk-dir__h"><span class="dk-k">${t("desk.next")}</span>${nx ? `<div class="dk-cd" id="dk-cd" aria-live="off">${["d", "h", "m", "s"].map((u) => `<span><b data-u="${u}">00</b><small>${t("desk.cd." + u)}</small></span>`).join("")}</div>` : ""}</div>
          ${nx ? `
          <div class="dk-dir__main">
            <span class="dk-arrow dk-arrow--news" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9.5 2.5h5M12 2.5V5"/></svg></span>
            <div><b class="dk-dir__side dk-next__c">${esc(evCode(nx.title))}</b><span class="dk-dir__sym">${fmt.date(nx.at, { weekday: "short", day: "numeric", month: "short" })} · ${hm(nx.at)}</span></div>
          </div>
          <p class="dk-dir__title">${esc(nx.title)}</p>
          <p class="dk-dir__note">${evKind(nx.title) !== "other" ? t("desk.ev." + evKind(nx.title)) : "USD"}</p>
          <div class="dk-views">
            <div class="dk-view dk-view--usd-${nx.usd_bias || "none"}"><span>${t("desk.view.usd")}</span><b>${nx.usd_bias ? (nx.usd_bias === "bull" ? "▲ " : "▼ ") + t("desk.usdS." + nx.usd_bias) : t("desk.viewSoon")}</b></div>
            <div class="dk-view dk-view--gold-${nx.gold_bias || "none"}"><span>${t("desk.view.gold")} XAUUSD</span><b>${nx.gold_bias ? (nx.gold_bias === "buy" ? "↑ BUY" : "↓ SELL") : t("desk.viewSoon")}</b></div>
          </div>
          <div class="dk-foot">
            <span>${t("desk.fc")} <b>${esc(nx.forecast || "–")}</b> · ${t("desk.pv")} <b>${esc(nx.previous || "–")}</b></span>
          </div>` : `<p class="dk-wait">${t("desk.noNext")}</p>`}
        </section>
      </div>
      <div class="dk-sigs">${sigCard("intraday")}${sigCard("swing")}</div>
      ${recCard}
      ${sigRecCard}
      <section class="card dk-cal">
        <div class="dk-cal__h"><div><h3>${t("desk.cal")}</h3><p class="muted">${t("desk.cal.d")}</p></div>${own ? `<button type="button" class="btn btn--ghost btn--sm" id="ev-add">+ ${t("desk.ev.add")}</button>` : ""}</div>
        ${events.length ? `<div class="dk-evs">${groups.map((g) => evRow(g[0], g.slice(1).sort((a, b) => +new Date(a.at) - +new Date(b.at)))).join("")}</div>` : `<p class="muted" style="padding:8px 0">${t("desk.cal.none")}</p>`}
        <p class="dk-src">${t("desk.src")}</p>
        ${own && state.nx ? `<p class="dk-sync${state.nx.login_error || state.nx.last_error ? " is-bad" : ""}">${state.nx.login_error || state.nx.last_error ? t("desk.nx.bad", { e: esc(state.nx.login_error || state.nx.last_error) }) : state.nx.pulled_at ? t("desk.nx.ok", { t: fmt.dateTime(state.nx.pulled_at) }) : t("desk.nx.wait")}</p>` : ""}
      </section>
      <p class="risk-note">${t("desk.risk")}</p>`;

    // countdown to the next release; when it lands, the page moves on to the one after
    if (nx) {
      const end = +new Date(nx.at), box = $("#dk-cd", v);
      const tick = () => {
        const s = Math.max(0, Math.floor((end - Date.now()) / 1000)), parts = { d: Math.floor(s / 86400), h: Math.floor((s % 86400) / 3600), m: Math.floor((s % 3600) / 60), s: s % 60 };
        $$("[data-u]", box).forEach((b) => { b.textContent = String(parts[b.dataset.u]).padStart(2, "0"); });
        if (!s) { clearInterval(state.timer); setTimeout(render, 1500); }
      };
      tick(); if (cd > 0) state.timer = setInterval(tick, 1000);
    }
    $$("[data-desk-edit]", v).forEach((b) => b.addEventListener("click", () => deskModal(b.dataset.deskEdit)));
    $$("[data-ev-edit]", v).forEach((b) => b.addEventListener("click", () => eventModal((state.events || []).find((e) => e.id === b.dataset.evEdit))));
    const ea = $("#ev-add", v); if (ea) ea.addEventListener("click", () => eventModal(null));
    // owner: correct how a signal ended
    $$("[data-slres]", v).forEach((b) => b.addEventListener("click", async () => {
      if (b.getAttribute("aria-pressed") === "true") return;
      b.disabled = true;
      try { await state.store.updateSignalLog(b.dataset.id, { status: b.dataset.slres, closed_at: new Date().toISOString() }); await reload(["desk"]); render(); } catch (err) { b.disabled = false; fail(err); }
    }));
    // owner: mark a view right or wrong; pressing the marked one again clears it
    $$("[data-res]", v).forEach((b) => b.addEventListener("click", async () => {
      const e = (state.record || []).find((x) => x.id === b.dataset.id), r = e && e.result === b.dataset.res ? "" : b.dataset.res;
      b.disabled = true;
      try { await state.store.updateEvent(b.dataset.id, { result: r, result_by: r ? "owner" : "" }); await reload(["desk"]); render(); } catch (err) { b.disabled = false; fail(err); }
    }));
  }

  // the owner posts the direction or a signal
  function deskModal(kind) {
    const d = deskOf(kind), isDir = kind === "direction";
    let side = d.side || "";
    const sides = isDir ? ["buy", "sell", "neutral"] : ["buy", "sell"];
    const val = (x) => (x == null ? "" : esc(String(x)));
    openModal(t("desk.edit") + " · " + t(isDir ? "desk.dir" : "desk." + kind), `
      <form class="form-grid" id="dk-form" novalidate>
        <div class="field"><span>${t("desk.f.side")}</span><div class="chips" id="dk-side">${sides.map((s) => `<button type="button" class="chip" data-s="${s}" aria-pressed="${side === s}">${t("desk.side." + s)}</button>`).join("")}<button type="button" class="chip" data-s="" aria-pressed="${!side}">${t(isDir ? "desk.f.clear" : "desk.notOut")}</button></div></div>
        ${isDir ? `<label class="field"><span>${t("desk.f.title")}</span><input class="input" name="title" maxlength="80" value="${val(d.title)}" placeholder="${esc(t("desk.f.title.ph"))}"></label>`
        : `<label class="field"><span>${t("desk.f.status")}</span><select class="input" name="status">${["none", "waiting", "active", "tp", "sl", "closed"].map((s) => `<option value="${s}" ${d.status === s ? "selected" : ""}>${t("desk.st." + s)}</option>`).join("")}</select></label>
        <div class="form-grid form-grid--3">
          <label class="field"><span>Entry</span><input class="input" name="entry" inputmode="decimal" value="${val(d.entry)}"></label>
          <label class="field"><span>TP</span><input class="input" name="tp" inputmode="decimal" value="${val(d.tp)}"></label>
          <label class="field"><span>SL</span><input class="input" name="sl" inputmode="decimal" value="${val(d.sl)}"></label>
        </div>`}
        <label class="field"><span>${t("desk.f.note")}</span><textarea class="input" name="note" maxlength="600" rows="3" placeholder="${esc(t(isDir ? "desk.f.note.dir" : "desk.f.note.sig"))}">${esc(d.note || "")}</textarea></label>
        <div class="modal__foot"><button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit">${t("desk.f.post")}</button></div>
      </form>`, (box) => {
      $$("#dk-side [data-s]", box).forEach((b) => b.addEventListener("click", () => { side = b.dataset.s; $$("#dk-side [data-s]", box).forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.s === side))); }));
      $("#dk-form", box).addEventListener("submit", async (e) => {
        e.preventDefault();
        const fm = e.target, n = (x) => { const s = String(x || "").trim().replace(",", "."); return s === "" || isNaN(+s) ? null : +s; };
        const row = isDir ? { side, title: fm.title.value.trim().slice(0, 80), note: fm.note.value.trim().slice(0, 600), status: "none" }
          : { side, status: side ? fm.status.value : "none", entry: side ? n(fm.entry.value) : null, tp: side ? n(fm.tp.value) : null, sl: side ? n(fm.sl.value) : null, note: fm.note.value.trim().slice(0, 600) };
        try { await state.store.saveDesk(kind, row); await reload(["desk"]); closeModal(); toast(t("desk.posted")); render(); } catch (err) { fail(err); }
      });
    });
  }

  // the owner adds a later event by hand, or gives an event the team's view
  function eventModal(ev) {
    const isNew = !ev, auto = ev && ev.source === "ff";
    const cur = ev || { title: "", at: "", forecast: "", previous: "", usd_bias: "", gold_bias: "", note: "" };
    let usd = cur.usd_bias || "", gold = cur.gold_bias || "";
    const local = (iso) => { if (!iso) return ""; const d = new Date(iso); return new Date(d.getTime() - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 16); };
    const seg = (id, opts, curV) => `<div class="chips" id="${id}">${opts.map(([v2, l]) => `<button type="button" class="chip" data-b="${v2}" aria-pressed="${curV === v2}">${l}</button>`).join("")}</div>`;
    openModal(t(isNew ? "desk.ev.add" : "desk.ev.edit"), `
      <form class="form-grid" id="ev-form" novalidate>
        <label class="field"><span>${t("desk.f.evTitle")}</span><input class="input" name="title" maxlength="120" required value="${esc(cur.title)}" ${auto ? "readonly" : ""} placeholder="CPI y/y"></label>
        <div class="form-grid form-grid--3">
          <label class="field"><span>${t("desk.f.when")}</span><input class="input" type="datetime-local" name="at" value="${local(cur.at)}" ${auto ? "readonly" : ""} required></label>
          <label class="field"><span>${t("desk.fc")}</span><input class="input" name="forecast" maxlength="20" value="${esc(cur.forecast || "")}" ${auto ? "readonly" : ""}></label>
          <label class="field"><span>${t("desk.pv")}</span><input class="input" name="previous" maxlength="20" value="${esc(cur.previous || "")}" ${auto ? "readonly" : ""}></label>
        </div>
        ${auto ? `<p class="muted" style="margin:-6px 0 0;font-size:.82rem">${t("desk.f.auto")}</p>` : ""}
        <div class="field"><span>${t("desk.view.usd")}</span>${seg("ev-usd", [["", t("desk.view.none")], ["bull", "▲ " + t("desk.usd.bull")], ["bear", "▼ " + t("desk.usd.bear")]], usd)}</div>
        <div class="field"><span>${t("desk.view.gold")}</span>${seg("ev-gold", [["", t("desk.view.none")], ["buy", "Buy"], ["sell", "Sell"]], gold)}</div>
        <label class="field"><span>${t("desk.f.note")}</span><textarea class="input" name="note" maxlength="400" rows="2">${esc(cur.note || "")}</textarea></label>
        <div class="modal__foot" style="justify-content:space-between">
          ${isNew || auto ? "<span></span>" : `<button type="button" class="btn btn--danger btn--sm" id="ev-del">${t("app.delete")}</button>`}
          <span style="display:flex;gap:10px"><button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit">${t("app.save")}</button></span>
        </div>
      </form>`, (box) => {
      const wire = (id, set) => $$(`#${id} [data-b]`, box).forEach((b) => b.addEventListener("click", () => { set(b.dataset.b); $$(`#${id} [data-b]`, box).forEach((x) => x.setAttribute("aria-pressed", String(x === b))); }));
      wire("ev-usd", (x) => { usd = x; }); wire("ev-gold", (x) => { gold = x; });
      $("#ev-form", box).addEventListener("submit", async (e) => {
        e.preventDefault();
        const fm = e.target, title = fm.title.value.trim(), at = fm.at.value;
        if (!title) { fm.title.focus(); return; }
        if (!at) { fm.at.focus(); return; }
        const row = { usd_bias: usd, gold_bias: gold, note: fm.note.value.trim().slice(0, 400) };
        if (!auto) Object.assign(row, { title: title.slice(0, 120), at: new Date(at).toISOString(), forecast: fm.forecast.value.trim(), previous: fm.previous.value.trim() });
        try { if (isNew) await state.store.addEvent(row); else await state.store.updateEvent(ev.id, row); await reload(["desk"]); closeModal(); toast(t("app.saved")); render(); } catch (err) { fail(err); }
      });
      const d = $("#ev-del", box);
      if (d) d.addEventListener("click", async () => {
        if (!d.dataset.armed) { d.dataset.armed = "1"; d.textContent = t("app.confirmDelete"); return; }
        try { await state.store.deleteEvent(ev.id); await reload(["desk"]); closeModal(); render(); } catch (err) { fail(err); }
      });
    });
  }

  // ------------------------------------------------------------ client profit (member wins)
  function wins(v) {
    const n = window.OTMWins ? window.OTMWins.count() : 0;
    v.innerHTML = `
      <div class="view-head"><div><h2>Client Profit</h2><p class="muted" style="margin:4px 0 0">${t("wins.page.sub")}</p></div></div>
      <section class="card wins-card"><div class="wins" data-wins></div></section>
      <section class="card">
        <h3>${t("wins.all")} <span class="badge">${t("wins.count", { n })}</span></h3>
        <div class="wins-grid" data-wins-grid style="margin-top:14px"></div>
      </section>
      <p class="risk-note">${t("wins.note")}</p>`;
    window.OTMWins.marquee($("[data-wins]", v));
    window.OTMWins.grid($("[data-wins-grid]", v));
  }

  // ------------------------------------------------------------ leaderboard
  const ROOMS = ["swing", "scalping", "highrr"];
  const roomTag = (k) => ROOMS.includes(k) ? `<span class="room-tag room-tag--${k}">${t("lb.room." + k)}</span>` : `<span class="muted">–</span>`;
  const FLAME = '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor" aria-hidden="true"><path d="M12.6 2.5c.4 3-1.4 4.6-2.8 6.1C8.4 10.1 7 11.7 7 14.3A5 5 0 0 0 12 19.5a5 5 0 0 0 5-5.2c0-2.3-1.2-3.6-2-4.6-.2 1.3-.8 2.2-1.7 2.6.6-3.6-.2-7.2-.7-9.8z"/></svg>';
  function lbParts(r) {
    const wr = r.trades ? (r.wins / r.trades) * 100 : 0;
    const pfv = r.gross_loss ? r.gross_win / r.gross_loss : (r.gross_win ? Infinity : 0);
    const avgW = r.wins ? r.gross_win / r.wins : 0, avgL = r.losses ? r.gross_loss / r.losses : 0;
    const wl = avgL ? avgW / avgL : (avgW ? Infinity : 0);
    const sc = (v, lo, hi) => Math.max(0, Math.min(100, ((v - lo) / (hi - lo)) * 100));
    const score = (sc(wr, 30, 70) + (pfv === Infinity ? 100 : sc(pfv, 1, 3)) + (wl === Infinity ? 100 : sc(wl, 0.5, 2.5))) / 3;
    const tier = r.trades < 3 ? "rookie" : score >= 75 ? "platinum" : score >= 55 ? "gold" : score >= 35 ? "silver" : "bronze";
    return { wr, pfv, wl, tier };
  }
  function lbReset(period) {
    const { end } = S.lbPeriod(period);
    if (!end) return "";
    const s = Math.max(0, Math.floor((end - Date.now()) / 1000)), d = Math.floor(s / 86400), h = Math.floor((s % 86400) / 3600), m = Math.floor((s % 3600) / 60), sec = s % 60;
    const two = (n) => String(n).padStart(2, "0");
    return t("lb.resets", { t: `${d ? d + (I.lang === "th" ? " วัน " : "d ") : ""}${h}${I.lang === "th" ? " ชม. " : "h "}${two(m)}${I.lang === "th" ? " น. " : "m "}${two(sec)}${I.lang === "th" ? " วิ" : "s"}` });
  }

  // metal palettes for 1st / 2nd / 3rd: [shadow, base, light, highlight]
  const METAL = { 1: ["#6e4f12", "#c89f3a", "#f6e4a6", "#fff6d6"], 2: ["#5c6069", "#b4b8c1", "#eef0f4", "#ffffff"], 3: ["#5a2e14", "#b06a3b", "#f0b38a", "#ffe1c9"] };
  // Podium banners: gold / silver / bronze artwork (made in ChatGPT for the owner, background removed),
  // all three aligned on one canvas so the place number sits in the medallion's centre.
  const BANNER = { 1: "gold", 2: "silver", 3: "bronze" };
  // The trader's name sits in the medallion; their profit sits on the cloth below the diamond rule.
  function bannerSvg(place, name, net) {
    return `<img class="bn-img" src="assets/img/banner-${BANNER[place]}.webp" alt="${place}" width="520" height="1005" decoding="async">`
      + `<span class="bn-ov bn-name" data-y=".373"><span>${esc(name || "")}</span></span><span class="bn-ov bn-n" data-y=".655"><span>${esc(net || "")}</span></span>`;
  }
  // shrink each medallion name until it fits on one line inside the circle
  function fitBannerNames(root) {
    $$(".bn-n", root).forEach((box) => {
      const inner = box.firstElementChild; if (!inner) return;
      const w = box.clientWidth; let fs = w * 0.2; inner.style.fontSize = fs + "px";
      while (fs > 8 && inner.scrollWidth > w) inner.style.fontSize = (fs *= 0.93) + "px";
    });
    $$(".bn-name", root).forEach((box) => {
      const inner = box.firstElementChild; if (!inner) return;
      const w = box.clientWidth, set = (v) => { inner.style.fontSize = v + "px"; };
      let fs = w * 0.3;
      inner.classList.remove("is-2l"); set(fs);
      while (fs > Math.max(8, w * 0.13) && inner.scrollWidth > w) set(fs *= 0.92);
      if (inner.scrollWidth > w && /\s/.test(inner.textContent.trim())) {   // several words: use two lines
        inner.classList.add("is-2l"); fs = w * 0.2; set(fs);
        while (fs > 8 && (inner.scrollWidth > w || inner.scrollHeight > w * 0.62)) set(fs *= 0.92);
      }
    });
  }
  // Flutter: each banner is redrawn on a canvas in thin horizontal strips, every strip nudged sideways
  // by a travelling wave that is zero at the rod and grows toward the hem, with a little light and shade
  // on the folds. The crown, rod, name and profit stay still. Off-screen, hidden tabs and reduced motion: no animation.
  function waveBanners(root) {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const ROD = 0.15, STRIP = 2;
    const items = $$(".pod__banner", root).map((box, i) => {
      const img = $(".bn-img", box); if (!img) return null;
      const cv = document.createElement("canvas"); cv.className = "bn-cv"; cv.setAttribute("aria-hidden", "true");
      box.insertBefore(cv, img);
      return { box, img, cv, ctx: cv.getContext("2d"), lag: 0, w: 0, h: 0, d: 1, ready: false };
    }).filter(Boolean);
    if (!items.length) return;
    // one wind from the left: each banner gets the same gust a moment after the one to its left
    const size = (it) => { const r = it.img.getBoundingClientRect(); it.d = Math.min(2, window.devicePixelRatio || 1);
      it.lag = ((r.left + r.width / 2) / Math.max(1, window.innerWidth)) * 1.6;
      it.w = Math.round(r.width * it.d); it.h = Math.round(r.height * it.d); it.cv.width = it.w; it.cv.height = it.h; };
    items.forEach((it) => { const go = () => { size(it); it.ready = true; it.box.classList.add("is-waving"); };
      if (it.img.complete && it.img.naturalWidth) go(); else it.img.addEventListener("load", go, { once: true }); });
    const ro = new ResizeObserver(() => items.forEach((it) => { if (it.ready) size(it); }));
    items.forEach((it) => ro.observe(it.box));
    let onScreen = true; const io = new IntersectionObserver((es) => { onScreen = es[es.length - 1].isIntersecting; }); io.observe(root);
    // sideways shift (canvas px) and fold slope at height k (0 = rod, 1 = hem)
    // the cloth leans downwind (to the right) and ripples; ripples travel from the rod down to the hem
    const wave = (it, k, t) => {
      const e = Math.pow(k, 1.15), a = it.w * 0.03 * e, p1 = t * 0.0022 - it.lag - k * 7.5, gust = 0.75 + 0.25 * Math.sin(t * 0.0006 - it.lag);
      return [a * gust * (0.6 + 0.4 * Math.sin(p1)), e * Math.cos(p1)];
    };
    let last = 0;
    const frame = (t) => {
      if (!root.isConnected) { ro.disconnect(); io.disconnect(); return; }
      if (t - last < 32) { requestAnimationFrame(frame); return; }   // slow cloth: about 30 frames a second is plenty
      last = t;
      if (onScreen && !document.hidden) items.forEach((it) => {
        if (!it.ready || !it.w) return;
        const { ctx, w, h, img } = it, iw = img.naturalWidth, ih = img.naturalHeight, top = Math.round(h * ROD);
        ctx.clearRect(0, 0, w, h);
        ctx.globalCompositeOperation = "source-over";
        ctx.drawImage(img, 0, 0, iw, ih * ROD, 0, 0, w, top);
        const shades = [];
        for (let y = top; y < h; y += STRIP) {
          const k = (y - top) / (h - top), [dx, slope] = wave(it, k, t), squeeze = 1 - 0.018 * Math.abs(slope);
          ctx.drawImage(img, 0, (y / h) * ih, iw, (STRIP / h) * ih, (w - w * squeeze) / 2 + dx, y, w * squeeze, STRIP + 0.6);
          shades.push([y, slope]);
        }
        ctx.globalCompositeOperation = "source-atop";       // shade only the banner's own pixels
        for (const [y, sl] of shades) {
          ctx.fillStyle = sl > 0 ? `rgba(0,0,0,${(0.16 * sl).toFixed(3)})` : `rgba(255,240,220,${(-0.06 * sl).toFixed(3)})`;
          ctx.fillRect(0, y, w, STRIP + 0.6);
        }
      });
      requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }
  // small eight-point star medal for the top three rows
  // Table ranks 1-3: crowned shield badges (the owner's artwork, background removed)
  function rowMedal(place) {
    return `<img class="lb-medal" src="assets/img/rank-${BANNER[place]}.webp" width="181" height="200" alt="${place}" decoding="async">`;
  }

  async function leaderboard(v) {
    if (!approved()) { v.innerHTML = statusCard() + riskNote(); return; }
    const L = state.lb, m = state.me;
    const seg = (key, opts) => `<div class="seg" role="group">${opts.map(([val, lbl]) => `<button type="button" data-lb="${key}" data-v="${val}" aria-pressed="${L[key] === val}">${t(lbl)}</button>`).join("")}</div>`;
    v.innerHTML = `
      <div class="view-head lb-head">
        <div class="lb-title"><span class="lb-title__icon">${ICON.leaderboard}</span>
          <div><h2>${t("app.leaderboard")}</h2><p class="muted">${t("lb.sub")}${L.period !== "all" ? ` · <span id="lb-reset" class="lb-reset">${lbReset(L.period)}</span>` : ""}</p></div></div>
        <div class="lb-controls">
          ${seg("type", [["live", "lb.live"], ["demo", "lb.demo"]])}
          ${seg("period", [["day", "lb.day"], ["week", "lb.week"], ["month", "lb.month"], ["all", "lb.all"]])}
        </div>
      </div>
      <div id="lb-body"><div class="loading"><img src="assets/img/mark.svg" alt="" width="56" height="56"></div></div>
      ${riskNote()}`;
    $$("[data-lb]", v).forEach((b) => b.addEventListener("click", () => { L[b.dataset.lb] = b.dataset.v; state.lbMore = false; render(); }));
    if (L.period !== "all") state.timer = setInterval(() => { const el = $("#lb-reset"); if (el) el.textContent = lbReset(L.period); }, 1000);

    let rows; const lbReq = state.lbReq = (state.lbReq || 0) + 1;   // a slower earlier answer must not overwrite this one
    try { rows = await state.store.leaderboard(L.period, L.type, false); }   // every trade counts; people whose trades come from MT5 carry the ✓ MT5 badge
    catch (err) { if (lbReq === state.lbReq && $("#lb-body", v)) $("#lb-body", v).innerHTML = `<p class="alert alert--err">${esc(err.message)}</p>`; return; }
    if (lbReq !== state.lbReq || currentRoute() !== "leaderboard" || !$("#lb-body", v)) return;

    // my own numbers for this period and account type (from my journal, whether or not I joined)
    const { start } = S.lbPeriod(L.period);
    const types = new Map(state.accounts.map((a) => [a.id, a.account_type || "live"]));
    const mine = S.compute(state.trades.filter((x) => types.get(x.account_id) === L.type && (!start || new Date(x.close_time) >= start)));
    const meRow = rows.find((r) => r.is_me);
    const field = rows.length ? rows[0].field_size : 0;
    const joined = m.leaderboard_opt_in !== false;   // ranked unless they chose to hide
    const myName = (m.leaderboard_name || "").trim() || String(m.full_name || "").split(" ")[0];

    const top = rows.filter((r) => r.rank <= 20), mineOutside = rows.find((r) => r.is_me && r.rank > 20);
    const shown = top.slice(0, state.lbMore ? 20 : 10);
    const inProfit = rows.length ? rows[0].in_profit || top.length : 0;
    const vBadge = `<span class="lb-ver" title="${esc(t("lb.verified.title"))}">✓ MT5</span>`;
    const F = window.OTMFlags;
    const avatar = (r, size = "") => F && F.ok(r.country) ? `<span class="lb-av lb-av--flag ${size}">${esc(initials(r.display_name))}${F.img(r.country, I.lang, "lb-flag")}</span>` : `<span class="lb-av ${size}">${esc(initials(r.display_name))}</span>`;
    const podium = rows.length ? [rows[1], rows[0], rows[2]].map((r, i) => {
      if (!r) return `<div class="pod pod--empty"></div>`;
      const place = [2, 1, 3][i], P = lbParts(r);
      return `<div class="pod pod--${place} ${r.is_me ? "is-me" : ""}">
          <div class="pod__banner">${bannerSvg(place, r.display_name, money(r.net))}</div>
          <div class="pod__plate">${(() => { const tags = [F && F.ok(r.country) ? F.img(r.country, I.lang, "pod__flag") : "", r.verified ? vBadge : "", r.is_me ? `<span class="lb-you">${t("lb.you")}</span>` : ""].filter(Boolean); return tags.length ? `<span class="pod__tags">${tags.join(" ")}</span>` : ""; })()}
          <span class="pod__line"><span>${fmt.num(P.wr, 0)}% WR</span>${r.return_pct != null ? `<i aria-hidden="true"></i><span>${r.return_pct >= 0 ? "+" : ""}${fmt.num(r.return_pct, 1)}%</span>` : ""}</span></div>
        </div>`;
    }).join("") : "";

    $("#lb-body", v).innerHTML = `
      <div class="kpis kpis--4">
        <div class="card kpi kpi--hero"><span class="kpi__lbl">${t("lb.myRank")}</span>
          <span class="kpi__val">${meRow ? "#" + meRow.rank : t("lb.unranked")}</span>
          <span class="kpi__sub">${meRow ? t("lb.of", { n: field }) : !joined ? t("lb.hiddenShort") : t("lb.needProfit")}${field ? ` · ${t("lb.profitable", { n: inProfit, f: field })}` : ""}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("j.total")}</span><span class="kpi__val ${cls(mine.total)}">${money(mine.total)}</span><span class="kpi__sub">${t("j.total.sub", { n: mine.count })}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("j.wr")}</span><span class="kpi__val">${mine.count ? fmt.num(mine.winRate, 1) + "%" : "–"}</span><span class="kpi__sub">${t("j.wr.sub", { w: mine.wins, l: mine.losses })}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("j.pf")}</span><span class="kpi__val">${mine.count ? pf(mine.profitFactor) : "–"}</span><span class="kpi__sub">${t("j.pf.sub")}</span></div>
      </div>
      ${rows.length ? `<section class="podium" aria-label="${esc(t("lb.top3"))}"><div class="podium__sparks" aria-hidden="true">${Array.from({ length: 14 }, (_, k) => `<i style="--x:${(k * 37) % 100}%;--d:${(k * 1.7) % 9}s;--s:${6 + (k % 4) * 2}s"></i>`).join("")}</div>${podium}</section>
      <section class="card lb-board">
        <h3>${t("lb.allTraders")} <span class="badge">${t("lb.topOf", { n: Math.min(20, inProfit), m: inProfit })}</span></h3>
        <div class="lb-scroll"><div class="lb-list" role="table" aria-label="${esc(t("lb.allTraders"))}">
          <div class="lb-tr lb-tr--head" role="row">
            <span role="columnheader">${t("lb.col.rank")}</span><span role="columnheader">${t("lb.col.trader")}</span><span role="columnheader" class="c-tier c-room">${t("lb.col.room")}</span>
            <span role="columnheader" class="c-num c-trades">${t("j.col.trades")}</span><span role="columnheader" class="c-num">${t("lb.col.profit")}</span><span role="columnheader" class="c-num c-ret">${t("lb.col.return")}</span>
            <span role="columnheader" class="c-num c-wr">${t("j.col.wr")}</span><span role="columnheader" class="c-num c-pf">P.Factor</span><span role="columnheader" class="c-num c-wl">${t("lb.col.wl")}</span><span role="columnheader" class="c-num c-streak">${t("lb.col.streak")}</span>
          </div>
          ${[...shown, ...(mineOutside ? [null, mineOutside] : [])].map((r) => { if (!r) return `<div class="lb-gap" role="row"><span role="cell">${t("lb.yourPlace")}</span></div>`; const P = lbParts(r); return `<div class="lb-tr ${r.rank <= 3 ? "lb-tr--" + r.rank : ""} ${r.is_me ? "is-me" : ""}" role="row">
            <span role="cell" class="c-rank">${r.rank <= 3 ? rowMedal(r.rank) : `<span class="lb-num">${String(r.rank).padStart(2, "0")}</span>`}</span>
            <span role="cell" class="c-who">${avatar(r)}<span class="c-who__txt"><b>${esc(r.display_name)}</b><small class="lb-sub">${fmt.num(P.wr, 0)}% WR · ${r.trades} ${t("dash.trades")}${r.room ? ` ${roomTag(r.room)}` : ""}</small></span>${r.verified ? `<span class="lb-ver lb-ver--dot" title="${esc(t("lb.verified.title"))}" aria-label="MT5">✓</span>` : ""}${r.is_me ? `<span class="lb-you">${t("lb.you")}</span>` : ""}</span>
            <span role="cell" class="c-tier c-room">${roomTag(r.room)}</span>
            <span role="cell" class="c-num c-trades">${r.trades}</span>
            <span role="cell" class="c-num c-net">${money(r.net)}</span>
            <span role="cell" class="c-num c-ret">${r.return_pct != null ? `${r.return_pct >= 0 ? "+" : ""}${fmt.num(r.return_pct, 1)}%` : "–"}</span>
            <span role="cell" class="c-num c-wr">${fmt.num(P.wr, 1)}%</span>
            <span role="cell" class="c-num c-pf">${pf(P.pfv)}</span>
            <span role="cell" class="c-num c-wl">${P.wl === Infinity ? "∞" : fmt.num(P.wl, 2)}</span>
            <span role="cell" class="c-num c-streak">${r.streak ? `<span class="lb-streak">${FLAME}${r.streak}</span>` : `<span class="muted">–</span>`}</span>
          </div>`; }).join("")}
        </div></div>
        ${top.length > 10 ? `<div class="lb-more"><button class="btn btn--ghost" type="button" id="lb-more" aria-expanded="${!!state.lbMore}">${state.lbMore ? t("lb.less") : t("lb.more", { n: top.length })}</button></div>` : ""}
      </section>` : `<section class="card empty"><h3>${t("lb.empty.t")}</h3><p>${t("lb.empty.d")}</p></section>`}
      <p class="muted lb-foot">${t("lb.foot")}</p>
      ${joined ? `<section class="card lb-me">
          <form id="lb-rename" class="lb-join__form"><label class="field" style="flex:1;min-width:180px"><span>${t("lb.name")}</span><input class="input" name="name" maxlength="30" value="${esc(myName)}"></label>
            ${F ? `<label class="field lb-country" style="flex:1;min-width:180px"><span>${t("lb.country")}</span><select class="input" name="country">${F.options(m.country || "", I.lang, t("lb.country.none"))}</select></label>` : ""}
            <label class="field" style="flex:1;min-width:160px"><span>${t("lb.room")}</span><select class="input" name="room"><option value="">${t("lb.room.none")}</option>${ROOMS.map((k) => `<option value="${k}" ${m.lb_room === k ? "selected" : ""}>${t("lb.room." + k)}</option>`).join("")}</select></label>
            <button class="btn btn--ghost" type="submit">${t("app.save")}</button>
            <button class="btn btn--quiet" type="button" id="lb-leave">${t("lb.hide")}</button></form>
          <p class="card__sub" style="margin-top:10px">${t("lb.auto.note")}</p>
        </section>` : `<p class="lb-hidden">${t("lb.hidden")} <button class="btn btn--quiet btn--sm" type="button" id="lb-show">${t("lb.show")}</button></p>`}`;

    const pod = $(".podium", v);
    if (pod) {
      fitBannerNames(pod);
      if (document.fonts && document.fonts.status !== "loaded") document.fonts.ready.then(() => fitBannerNames(pod));
      const pro = new ResizeObserver(() => { if (!pod.isConnected) { pro.disconnect(); return; } fitBannerNames(pod); }); pro.observe(pod);
      waveBanners(pod);
    }
    const mb = $("#lb-more", v);
    if (mb) mb.addEventListener("click", () => { state.lbMore = !state.lbMore; render(); });
    const saveLb = async (f, msg) => {
      try { state.me = await state.store.updateProfile(f); toast(msg); render(); } catch (err) { fail(err); }
    };
    const sh = $("#lb-show", v);
    if (sh) sh.addEventListener("click", () => saveLb({ leaderboard_opt_in: true }, t("lb.shown")));
    const rf = $("#lb-rename", v);
    if (rf) rf.addEventListener("submit", (e) => { e.preventDefault(); saveLb({ leaderboard_name: rf.name.value.trim().slice(0, 30), ...(rf.country ? { country: rf.country.value || null } : {}), ...(rf.room ? { lb_room: rf.room.value || null } : {}) }, t("app.saved")); });
    const lv = $("#lb-leave", v);
    if (lv) lv.addEventListener("click", () => {
      if (!lv.dataset.armed) { lv.dataset.armed = "1"; lv.textContent = t("lb.leaveConfirm"); return; }
      saveLb({ leaderboard_opt_in: false }, t("lb.left"));
    });
  }

  // ------------------------------------------------------------ automatic history (MT4/MT5)
  const syncOn = () => cfg.AUTO_SYNC !== false;
  const syncErrText = (code) => {
    const c = String(code || "").split(":")[0].trim();
    return ["bad-login", "bad-server", "password-change", "account-disabled", "slow", "not-configured", "missing", "not-approved", "too-soon", "too-many"].includes(c) ? t("sync.err." + c) : t("sync.err.generic", { msg: c || "?" });
  };
  function syncChip(a) {
    const s = a.sync_status || "off";
    const cls = s === "ok" ? "badge--ok" : s === "error" ? "badge--err" : s === "connecting" ? "badge--warn" : "";
    return `<span class="badge ${cls}">${t("sync." + s)}</span>`;
  }
  function syncLine(a) {
    if (a.sync_status === "error") return `<small class="sync-err">${esc(syncErrText(a.sync_error))}</small>`;
    // the terminal is deployed but the broker keeps refusing it: almost always the server name or the password
    if (a.sync_status === "connecting" && /DISCONNECTED/.test(a.sync_error || "")) return `<small class="sync-err">${esc(t("sync.err.loginWait"))}</small>`;
    // balance, equity and live/demo as the broker reported them on the last sync
    const info = a.info_at && a.balance != null ? `<span class="acc-figs"><span>${t("acc.balance")} <b>${money(+a.balance, false)}</b></span><span>${t("acc.equity")} <b>${money(+a.equity, false)}</b></span>
      <span>${t("acc.float")} <b class="${cls(+a.equity - +a.balance)}">${money(+a.equity - +a.balance)}</b></span>${a.broker_mode ? `<span class="badge ${a.broker_mode === "real" ? "badge--ok" : ""}">${t("acc.mode." + a.broker_mode)}</span>` : ""}</span>` : "";
    if (a.last_sync_at) return `${info}<small class="muted">${t("sync.last", { t: fmt.dateTime(a.last_sync_at) })}${a.consent_at ? " · " + t("acc.consent", { t: fmt.date(a.consent_at) }) : ""}</small>`;
    return info;
  }
  async function runSyncNow(ids, btn) {
    if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = t("sync.running"); }
    let added = 0, err = null;
    for (const id of ids) { try { added += (await state.store.syncNow(id)).added || 0; } catch (e) { err = e; } }
    await reload(["accounts", "trades"]);
    if (err) toast(syncErrText(err.message)); else toast(added ? t("sync.done", { n: added }) : t("sync.nothingNew"));
    render();
  }
  function connectModal(acc) {
    const choices = state.accounts.filter((a) => !a.metaapi_id);
    const pick = acc || choices[0] || state.accounts[0];
    if (!pick) { location.hash = "#profile"; return; }
    openModal(t("sync.modal.title"), `
      <form class="form-grid" id="sync-form" novalidate>
        <p class="muted" style="margin:0">${t("sync.modal.lead")}</p>
        ${acc ? `<p class="sync-acc"><b>${esc(accName(acc))}</b> <span class="badge">${esc(acc.platform || "MT5")}</span></p>`
              : `<label class="field"><span>${t("sync.account")}</span><select class="input" name="acc">${state.accounts.map((a) => `<option value="${a.id}" ${a.id === pick.id ? "selected" : ""}>${esc(accName(a))}</option>`).join("")}</select></label>`}
        <label class="field"><span>${t("sync.server")}</span><input class="input" name="server" value="${esc(pick.server || "")}" autocomplete="off" spellcheck="false" required><small>${t("sync.server.hint")}</small></label>
        <label class="field"><span>${t("sync.password")}</span><input class="input" name="password" type="password" autocomplete="off" required><small>${t("sync.password.hint")}</small></label>
        <p class="alert alert--gold" style="margin:0">${t("sync.master.warn")}</p>
        <label class="check"><input type="checkbox" name="agree"><span>${t("sync.agree")}</span></label>
        <p class="muted" style="font-size:.82rem;margin:0">${state.store.live ? t("sync.privacy") : t("sync.demoHint")}</p>
        <p class="muted" style="font-size:.82rem;margin:0">${t("sync.lbnote")}</p>
        <div id="sync-msg"></div>
        <div class="modal__foot"><button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit">${t("sync.submit")}</button></div>
      </form>`, (box) => {
      const F = $("#sync-form", box), msg = $("#sync-msg", box);
      if (F.acc) F.acc.addEventListener("change", () => { const a = state.accounts.find((x) => x.id === F.acc.value); F.server.value = (a && a.server) || ""; });
      F.addEventListener("submit", async (e) => {
        e.preventDefault();
        const id = acc ? acc.id : F.acc.value;
        F.server.setAttribute("aria-invalid", F.server.value.trim() ? "false" : "true");
        F.password.setAttribute("aria-invalid", F.password.value ? "false" : "true");
        if (!F.server.value.trim() || !F.password.value) { msg.innerHTML = `<p class="alert alert--err">${t("auth.err.required")}</p>`; return; }
        if (!F.agree.checked) { msg.innerHTML = `<p class="alert alert--err">${t("sync.err.agree")}</p>`; return; }
        const btn = $("button[type=submit]", F); btn.disabled = true;
        msg.innerHTML = `<p class="alert alert--gold"><span class="spin" aria-hidden="true"></span> ${t("sync.working")}</p>`;
        try {
          const r = await state.store.syncConnect(id, F.server.value.trim(), F.password.value);
          F.password.value = "";
          await reload(["accounts", "trades"]); closeModal();
          toast(r && r.status === "ok" ? t("sync.done", { n: r.added || 0 }) : t("sync.pending"));
          render();
        } catch (err) {
          btn.disabled = false; F.password.value = "";
          await reload(["accounts"]);
          // the request was cut off but the account was handed over: it keeps connecting on its own
          const now = state.accounts.find((x) => x.id === id);
          if (err.message === "slow" && now && now.metaapi_id && now.sync_status === "connecting") { closeModal(); toast(t("sync.pending")); render(); return; }
          msg.innerHTML = `<p class="alert alert--err">${esc(syncErrText(err.message))}</p>`;
        }
      });
    });
  }

  // IBs: until every live account is connected to MT5, signing in brings up a prompt to connect (at most once a day)
  function mt5Nudge() {
    if (!syncOn() || !state.me || state.me.role !== "ib" || state.me.status !== "approved" || /[?&]desk=1/.test(location.search)) return;
    const live = state.accounts.filter((a) => (a.account_type || "live") === "live");
    const off = live.filter((a) => !a.metaapi_id);
    if (live.length && !off.length) return;
    const key = "otm_mt5_nudge_" + state.me.id;
    if (Date.now() - (+lsRaw(key) || 0) < 20 * 3600e3) return;
    lsPut(key, String(Date.now()));
    openModal(t("nudge.title"), `
      <div class="nudge">
        <p>${live.length ? t("nudge.off", { n: off.length }) : t("nudge.none")}</p>
        <ul class="nudge__list"><li>${t("nudge.p1")}</li><li>${t("nudge.p2")}</li><li>${t("nudge.p3")}</li></ul>
        <div class="modal__foot"><button type="button" class="btn btn--quiet" data-close>${t("nudge.later")}</button><button class="btn btn--gold" type="button" id="nudge-go">${t("nudge.go")}</button></div>
      </div>`, (box) => {
      $("#nudge-go", box).addEventListener("click", () => { closeModal(); if (off.length) connectModal(off[0]); else addAccountModal(); });
    });
  }

  const maxAcc = () => cfg.MAX_ACCOUNTS || 10;
  const JORDER = ["puprime", "vtmarkets", "vantage"];
  // one form adds the account and connects it: broker, account number, server, investor password
  function addAccountModal(preset, after) {
    if (typeof preset === "function") { after = preset; preset = null; }
    if (state.accounts.length >= maxAcc()) { toast(t("acc.limit", { m: maxAcc() })); return; }
    const pick = preset || JORDER[0];
    const servers = (bid) => [...new Set([...((cfg.BROKERS.find((x) => x.id === bid) || {}).servers || []), ...state.accounts.filter((a) => a.broker === bid && a.server).map((a) => a.server)])];
    const withSync = syncOn();
    openModal(t("prof.addAcc"), `
      <form class="form-grid form-grid--2" id="acc-form" novalidate>
        <fieldset class="field span-2 broker-field"><legend>${t("auth.broker")}</legend>
          <div class="broker-pick" role="radiogroup">${JORDER.map((bid) => { const b = cfg.BROKERS.find((x) => x.id === bid); return b ? `<label class="broker-opt"><input type="radio" name="broker" value="${bid}" ${bid === pick ? "checked" : ""}><img src="${b.logo}" alt="${esc(b.name)}" width="150" height="60"></label>` : ""; }).join("")}</div></fieldset>
        <label class="field span-2"><span>${t("auth.account")}</span><input class="input" name="account_number" inputmode="numeric" autocomplete="off" required></label>
        <label class="field span-2"><span>${t("sync.server")}</span><input class="input" name="server" list="srv-list" autocomplete="off" spellcheck="false" placeholder="${esc(t("prof.server.ph"))}"><datalist id="srv-list"></datalist><small>${t("sync.server.hint")}</small></label>
        ${withSync ? `<label class="field span-2"><span>${t("sync.password")}</span><input class="input" name="password" type="password" autocomplete="off"><small>${t("add.pw.hint")}</small></label>
        <p class="alert alert--gold span-2" style="margin:0">${t("sync.master.warn")}</p>` : ""}
        <details class="span-2 add-more"><summary>${t("add.more")}</summary>
          <div class="form-grid form-grid--2" style="margin-top:10px">
            <label class="field"><span>${t("auth.platform")}</span><select class="input" name="platform"><option>MT5</option><option>MT4</option></select></label>
            <label class="field"><span>${t("prof.type")}</span><select class="input" name="account_type"><option value="live">Live</option><option value="demo">Demo</option></select></label>
            <label class="field span-2"><span>${t("prof.start")}</span><input class="input" name="start_balance" type="number" inputmode="decimal" value="0"><small>${t("add.start.hint")}</small></label>
          </div></details>
        <p class="muted span-2" style="font-size:.8rem;margin:0">${t("acc.count", { n: state.accounts.length, m: maxAcc() })}${withSync ? " · " + (state.store.live ? t("sync.privacy") : t("sync.demoHint")) : ""}</p>
        <div id="acc-msg" class="span-2"></div>
        <div class="modal__foot span-2"><button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit">${withSync ? t("add.submit") : t("app.save")}</button></div>
      </form>`, (box) => {
      const F = $("#acc-form", box), msg = $("#acc-msg", box);
      const fillServers = () => { const bid = F.broker.value; $("#srv-list", box).innerHTML = servers(bid).map((x) => `<option value="${esc(x)}">`).join(""); };
      fillServers();
      $$("input[name=broker]", box).forEach((r) => r.addEventListener("change", fillServers));
      let created = null; // the account is added once; a wrong password only retries the connection
      F.addEventListener("submit", async (e) => {
        e.preventDefault();
        const num = F.account_number.value.trim(), server = F.server.value.trim(), pw = F.password ? F.password.value : "";
        F.account_number.setAttribute("aria-invalid", num ? "false" : "true");
        if (!num) { msg.innerHTML = `<p class="alert alert--err">${t("auth.err.required")}</p>`; return; }
        if (pw && !server) { F.server.setAttribute("aria-invalid", "true"); msg.innerHTML = `<p class="alert alert--err">${t("sync.err.missing")}</p>`; return; }
        const btn = $("button[type=submit]", F); btn.disabled = true;
        try {
          if (!created) {
            created = await state.store.addAccount({ broker: F.broker.value, account_number: num, server, platform: F.platform.value, account_type: /demo/i.test(server) ? "demo" : F.account_type.value, start_balance: +F.start_balance.value || 0 });
            $$("input[name=broker], input[name=account_number]", box).forEach((x) => { x.disabled = true; });
          }
          if (pw) {
            msg.innerHTML = `<p class="alert alert--gold"><span class="spin" aria-hidden="true"></span> ${t("sync.working")}</p>`;
            const r = await state.store.syncConnect(created.id, server, pw);
            F.password.value = "";
            await reload(["accounts", "trades"]); closeModal();
            toast(r && r.status === "ok" ? t("sync.done", { n: r.added || 0 }) : t("sync.pending"));
          } else {
            await reload(["accounts"]); closeModal(); toast(t("add.noPw"));
          }
          const added = state.accounts.find((x) => x.id === created.id) || created;
          if (after) after(added); else render();
        } catch (err) {
          btn.disabled = false; if (F.password) F.password.value = "";
          const m = err.message;
          const text = m === "account-taken" ? t("prof.taken") : m === "account-limit" ? t("acc.limit", { m: maxAcc() }) : syncErrText(m);
          msg.innerHTML = `<p class="alert alert--err">${esc(text)}${created ? "<br>" + esc(t("add.retry")) : ""}</p>`;
          if (created) await reload(["accounts"]);
        }
      });
    });
  }

  // one place to look after an account: fix its details, automatic history, or remove it
  function manageAccountModal(id) {
    const a = state.accounts.find((x) => x.id === id);
    if (!a) return;
    const owner = state.me.role === "owner", linked = !!a.metaapi_id;
    const nTrades = state.trades.filter((x) => x.account_id === a.id).length;
    const b = cfg.BROKERS.find((x) => x.id === a.broker);
    openModal(t("acc.manage"), `
      <div class="mng-head">${b && b.logo ? `<img src="${b.logo}" alt="${esc(b.name)}" width="70" height="28">` : ""}
        <div><b>${esc(a.account_number)}</b><small>${esc(brokerName(a.broker))} · ${esc(a.platform || "MT5")} · ${a.account_type === "demo" ? "Demo" : "Live"} · ${t("j.cal.trades", { n: nTrades })}</small></div></div>

      <form class="form-grid form-grid--2" id="mng-form" novalidate>
        <h3 class="span-2 mng-h">${t("acc.details")}</h3>
        <label class="field"><span>${t("auth.broker")}</span><select class="input" name="broker" ${linked ? "disabled" : ""}>${cfg.BROKERS.map((x) => `<option value="${x.id}" ${x.id === a.broker ? "selected" : ""}>${x.name}</option>`).join("")}</select></label>
        <label class="field"><span>${t("auth.platform")}</span><select class="input" name="platform"><option ${a.platform !== "MT4" ? "selected" : ""}>MT5</option><option ${a.platform === "MT4" ? "selected" : ""}>MT4</option></select></label>
        <label class="field span-2"><span>${t("auth.account")}</span><input class="input" name="account_number" inputmode="numeric" value="${esc(a.account_number)}" ${linked ? "disabled" : ""} required>${linked ? `<small>${t("acc.numLocked")}</small>` : ""}</label>
        <label class="field"><span>${t("prof.server")}</span><input class="input" name="server" value="${esc(a.server || "")}" placeholder="${esc(t("prof.server.ph"))}" spellcheck="false"></label>
        <label class="field"><span>${t("prof.start")}</span><input class="input" name="start_balance" type="number" inputmode="decimal" value="${+a.start_balance || 0}"></label>
        ${owner ? `<label class="field span-2"><span>${t("prof.type")}</span><select class="input" name="account_type"><option value="live" ${a.account_type !== "demo" ? "selected" : ""}>Live</option><option value="demo" ${a.account_type === "demo" ? "selected" : ""}>Demo</option></select><small>${t("prof.type.owner")}</small></label>` : ""}
        <div id="mng-msg" class="span-2"></div>
        <div class="span-2" style="display:flex;justify-content:flex-end"><button class="btn btn--gold" type="submit">${t("acc.save")}</button></div>
      </form>

      ${syncOn() ? `<section class="mng-sec">
        <h3 class="mng-h">${t("sync.title")} ${syncChip(a)}</h3>
        ${syncLine(a) ? `<p style="margin:4px 0 0">${syncLine(a)}</p>` : ""}
        <div class="actions" style="margin-top:10px">${linked
          ? `<button class="btn btn--ghost btn--sm" type="button" id="mng-sync">${t("sync.now")}</button><button class="btn btn--ghost btn--sm" type="button" id="mng-relink">${t("acc.relink")}</button><button class="btn btn--quiet btn--sm" type="button" id="mng-unlink">${t("sync.disconnect")}</button>`
          : `<button class="btn btn--gold btn--sm" type="button" id="mng-link">${t("sync.connect")}</button>`}</div>
        ${linked ? `<p class="muted" style="font-size:.8rem;margin:8px 0 0">${t("acc.relink.hint")}</p>` : ""}
      </section>` : ""}

      <section class="mng-sec mng-danger">
        <h3 class="mng-h">${t("acc.remove")}</h3>
        <p class="muted" style="font-size:.84rem;margin:4px 0 10px">${t("acc.remove.d", { n: nTrades })}</p>
        <button class="btn btn--danger btn--sm" type="button" id="mng-del">${t("acc.remove")}</button>
      </section>`, (box) => {
      const F = $("#mng-form", box), msg = $("#mng-msg", box);
      F.addEventListener("submit", async (e) => {
        e.preventDefault();
        const num = linked ? a.account_number : F.account_number.value.trim();
        if (!num) { F.account_number.setAttribute("aria-invalid", "true"); return; }
        const patch = { platform: F.platform.value, server: F.server.value.trim(), start_balance: +F.start_balance.value || 0 };
        if (!linked) { patch.broker = F.broker.value; patch.account_number = num; }
        try {
          await state.store.updateAccount(a.id, patch);
          if (owner && F.account_type && F.account_type.value !== (a.account_type || "live")) await state.store.setAccountType(a.id, F.account_type.value);
          await reload(["accounts"]); closeModal(); toast(t("app.saved")); render();
        } catch (err) { msg.innerHTML = `<p class="alert alert--err">${err.message === "account-taken" ? t("prof.taken") : esc(err.message)}</p>`; }
      });
      const on = (sel, fn) => { const el = $(sel, box); if (el) el.addEventListener("click", fn); };
      on("#mng-link", () => { closeModal(); connectModal(a); });
      on("#mng-relink", () => { closeModal(); connectModal(a); });
      on("#mng-sync", (e) => { closeModal(); runSyncNow([a.id], null); });
      on("#mng-unlink", async (e) => {
        const btn = e.currentTarget;
        if (!btn.dataset.armed) { btn.dataset.armed = "1"; btn.textContent = t("sync.disconnectConfirm"); return; }
        btn.disabled = true;
        try { await state.store.syncDisconnect(a.id); await reload(["accounts"]); closeModal(); toast(t("sync.disconnected")); render(); }
        catch (err) { btn.disabled = false; toast(syncErrText(err.message)); }
      });
      on("#mng-del", async (e) => {
        const btn = e.currentTarget;
        if (!btn.dataset.armed) { btn.dataset.armed = "1"; btn.textContent = t("prof.removeConfirm"); return; }
        btn.disabled = true;
        try {
          if (a.metaapi_id) { try { await state.store.syncDisconnect(a.id); } catch (_) { /* removing the account matters more */ } }
          await state.store.deleteAccount(a.id);
          if (state.f.account === a.id) state.f.account = "all";
          state.cal = null;
          await reload(["accounts", "trades"]); closeModal(); toast(t("prof.removed")); render();
        } catch (err) { btn.disabled = false; fail(err); }
      });
    });
  }

  // link a broker client ID: the team checks it is under our IB, then it shows as connected
  function brokerIdModal(bid) {
    const b = cfg.BROKERS.find((x) => x.id === bid); if (!b) return;
    const l = state.links.find((x) => x.broker === bid);
    openModal(t("bid.modal", { b: b.name }), `
      <div class="mng-head"><img src="${b.logo}" alt="${esc(b.name)}" width="70" height="28"><div><b>${esc(b.name)}</b><small>${t("bid.modal.sub")}</small></div></div>
      <ol class="bid-steps">
        <li><b>${t("bid.s1")}</b><span>${t("bid.s1.d")}</span>
          <div class="bid-ref"><a class="btn btn--ghost btn--sm" href="${b.url}" target="_blank" rel="noopener sponsored">${t("brokers.open")}</a>${b.code ? `<span>${t("brokers.code")} <b>${esc(b.code)}</b></span>` : ""}</div></li>
        <li><b>${t("bid.s2")}</b><span>${t("bid.s2.d")}</span></li>
      </ol>
      <form class="form-grid" id="bid-form" novalidate>
        <label class="field"><span>${t("bid.field", { b: b.name })}</span><input class="input" name="cid" value="${esc(l ? l.client_id : "")}" autocomplete="off" spellcheck="false" maxlength="40" required><small>${t("bid.field.hint")}</small></label>
        <div id="bid-msg"></div>
        <div class="modal__foot">${l && l.status !== "verified" ? `<button type="button" class="btn btn--quiet" id="bid-del">${t("bid.cancel")}</button>` : `<button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button>`}<button class="btn btn--gold" type="submit">${t("bid.submit")}</button></div>
      </form>`, (box) => {
      const F = $("#bid-form", box), msg = $("#bid-msg", box);
      F.addEventListener("submit", async (e) => {
        e.preventDefault();
        const id = F.cid.value.trim();
        if (id.length < 3) { F.cid.setAttribute("aria-invalid", "true"); msg.innerHTML = `<p class="alert alert--err">${t("bid.err.short")}</p>`; return; }
        const btn = $("button[type=submit]", F); btn.disabled = true;
        try { await state.store.saveLink(bid, id); await reload(["links"]); closeModal(); toast(t("bid.sent")); render(); }
        catch (err) { btn.disabled = false; msg.innerHTML = `<p class="alert alert--err">${esc(err.message === "id-taken" ? t("bid.err.taken") : err.message)}</p>`; }
      });
      const del = $("#bid-del", box);
      if (del) del.addEventListener("click", async () => {
        if (!del.dataset.armed) { del.dataset.armed = "1"; del.textContent = t("prof.removeConfirm"); return; }
        try { await state.store.removeLink(l.id); await reload(["links"]); closeModal(); render(); } catch (err) { fail(err); }
      });
    });
  }

  const FEELINGS = ["calm", "focused", "confident", "anxious", "fomo", "revenge", "tired"];
  function noteModal(tr, back) {
    if (!tr) return;
    const n = S.net(tr);
    let tags = [...(tr.tags || [])], exec = tr.execution || 0, feel = tr.feeling || "";
    openModal(t("note.title"), `
      ${back ? `<button type="button" class="note-back" id="note-back"><i aria-hidden="true"></i>${t("note.back")}</button>` : ""}
      <p class="muted" style="margin-top:-8px"><b class="${tr.side === "buy" ? "side-buy" : "side-sell"}">${tr.side === "buy" ? "Buy" : "Sell"}</b> ${esc(tr.symbol)} · ${fmt.num(tr.volume, 2)} lot · ${fmt.dateTime(tr.open_time)} → ${fmt.dateTime(tr.close_time)} · <b class="${cls(n)}">${money(n)}</b></p>
      <form class="form-grid" id="note-form" style="margin-top:18px" novalidate>
        <div class="form-grid form-grid--2">
          <label class="field"><span>${t("note.setup")}</span><select class="input" name="setup"><option value="">${t("note.setup.none")}</option>${state.setups.map((s) => `<option value="${esc(s.id)}" ${tr.setup_id === s.id ? "selected" : ""}>${esc(s.name)}</option>`).join("")}<option value="__new">+ ${t("note.setup.new")}</option></select></label>
          <label class="field"><span>${t("note.shot")}</span><input class="input" name="shot" type="url" inputmode="url" maxlength="500" placeholder="https://www.tradingview.com/x/..." value="${esc(tr.shot || "")}"></label>
        </div>
        <label class="field" id="setup-new" hidden><span>${t("note.setup.newName")}</span><input class="input" name="setupNew" maxlength="60" placeholder="${esc(t("note.setup.newPh"))}"></label>
        ${safeUrl(tr.shot) ? `<a class="note-shot" href="${esc(safeUrl(tr.shot))}" target="_blank" rel="noopener noreferrer">${CAM} ${t("note.shot.open")}</a>` : ""}
        <label class="field"><span>${t("note.what")}</span><textarea class="input" name="note" placeholder="${esc(t("note.what.ph"))}">${esc(tr.note || "")}</textarea></label>
        <div class="field"><span>${t("note.feel")}</span><div class="chips" id="feel">${FEELINGS.map((k) => `<button type="button" class="chip" data-v="${k}" aria-pressed="${feel === k}">${t("feel." + k)}</button>`).join("")}</div></div>
        <div class="field"><span>${t("note.exec")}</span><div class="stars" id="stars">${[1, 2, 3, 4, 5].map((i) => `<button type="button" data-v="${i}" aria-label="${i}/5">★</button>`).join("")}</div></div>
        <div class="field"><span>${t("note.tags")}</span><div class="tags" id="tags"></div><input class="input" id="tag-in" placeholder="${esc(t("note.tags.ph"))}" enterkeyhint="done"></div>
        <label class="field"><span>${t("note.lesson")}</span><textarea class="input" name="lesson" placeholder="${esc(t("note.lesson.ph"))}">${esc(tr.lesson || "")}</textarea></label>
        <div class="modal__foot" style="justify-content:space-between">
          <button type="button" class="btn btn--danger btn--sm" id="del">${t("app.delete")}</button>
          <span style="display:flex;gap:10px"><button type="button" class="btn btn--quiet" id="note-cancel" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit">${t("app.save")}</button></span>
        </div>
      </form>`, (box) => {
      const drawStars = () => $$("#stars button", box).forEach((b) => b.classList.toggle("on", +b.dataset.v <= exec));
      const drawTags = () => {
        $("#tags", box).innerHTML = tags.map((g, i) => `<span class="tag">${esc(g)}<button type="button" data-i="${i}" aria-label="remove">×</button></span>`).join("");
        $$("#tags button", box).forEach((b) => b.addEventListener("click", () => { tags.splice(+b.dataset.i, 1); drawTags(); }));
      };
      $$("#feel .chip", box).forEach((b) => b.addEventListener("click", () => { feel = feel === b.dataset.v ? "" : b.dataset.v; $$("#feel .chip", box).forEach((c) => c.setAttribute("aria-pressed", String(c.dataset.v === feel))); }));
      $$("#stars button", box).forEach((b) => b.addEventListener("click", () => { exec = exec === +b.dataset.v ? 0 : +b.dataset.v; drawStars(); }));
      $("#tag-in", box).addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === ",") {
          e.preventDefault();
          const v = e.target.value.trim().replace(/,$/, "");
          if (v && !tags.includes(v) && tags.length < 12) tags.push(v.slice(0, 30));
          e.target.value = ""; drawTags();
        }
      });
      drawStars(); drawTags();
      const sel = $("select[name=setup]", box), nw = $("#setup-new", box);
      if (back) {
        // back to the day popup, without saving; cancel does the same
        const goBack = (e) => { e.preventDefault(); e.stopPropagation(); closeModal(); back(); };
        $("#note-back", box).addEventListener("click", goBack);
        $("#note-cancel", box).addEventListener("click", goBack);
      }
      sel.addEventListener("change", () => { nw.hidden = sel.value !== "__new"; if (!nw.hidden) nw.querySelector("input").focus(); });
      $("#note-form", box).addEventListener("submit", async (e) => {
        e.preventDefault();
        const pending = $("#tag-in", box).value.trim(); if (pending && !tags.includes(pending)) tags.push(pending.slice(0, 30));
        const shotRaw = e.target.shot.value.trim(), shot = safeUrl(shotRaw);
        if (shotRaw && !shot) { toast(t("note.shot.bad")); e.target.shot.focus(); return; }
        let setupId = e.target.setup.value || null;
        if (setupId === "__new") {
          const nm = e.target.setupNew.value.trim();
          if (!nm) { e.target.setupNew.focus(); return; }
          // a system typed here becomes a Playbook setup, so the Trades table and stats can group by it
          try { const row = await state.store.addSetup({ name: nm.slice(0, 60) }); await reload(["setups"]); setupId = row && row.id || (state.setups.find((x) => x.name === nm) || {}).id || null; } catch (err) { fail(err); return; }
        }
        const fields = { note: e.target.note.value.trim(), lesson: e.target.lesson.value.trim(), feeling: feel, execution: exec || null, tags, setup_id: setupId, shot };
        try { await state.store.updateTrade(tr.id, fields); Object.assign(tr, fields); closeModal(); toast(t("app.saved")); render(); if (back) back(); } catch (err) { fail(err); }
      });
      $("#del", box).addEventListener("click", async (e) => {
        const btn = e.currentTarget;
        if (!btn.dataset.armed) { btn.dataset.armed = "1"; btn.textContent = t("app.confirmDelete"); return; }
        try { await state.store.deleteTrade(tr.id); state.trades = state.trades.filter((x) => x.id !== tr.id); closeModal(); render(); } catch (err) { fail(err); }
      });
    });
  }

  function importModal() {
    if (!state.accounts.length) {
      openModal(t("imp.title"), `<p class="alert alert--gold">${t("imp.needAcc")}</p><div class="modal__foot"><a class="btn btn--gold" href="#profile" data-close>${t("prof.addAcc")}</a></div>`);
      return;
    }
    let parsed = null;
    openModal(t("imp.title"), `
      <p class="muted" style="font-size:.88rem;margin-top:-6px">${t("imp.how")}</p>
      <form class="form-grid" id="imp-form" style="margin-top:18px">
        <label class="field"><span>${t("imp.account")}</span><select class="input" name="acc">${state.accounts.map((a) => `<option value="${a.id}" ${state.f.account === a.id ? "selected" : ""}>${esc(accName(a))}</option>`).join("")}</select></label>
        <label class="field"><span>${t("imp.file")}</span><input class="input" type="file" name="file" accept=".html,.htm,.csv,text/html,text/csv"></label>
        <div id="imp-msg"></div>
        <div class="modal__foot"><button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit" disabled id="imp-go">${t("imp.go")}</button></div>
      </form>`, (box) => {
      const form = $("#imp-form", box), msg = $("#imp-msg", box), go = $("#imp-go", box);
      const check = () => {
        if (!parsed) return;
        const acc = state.accounts.find((a) => a.id === form.acc.value);
        const times = parsed.trades.map((x) => +new Date(x.close_time));
        let html = `<p class="alert alert--ok">${t("imp.found", { n: parsed.trades.length, from: fmt.date(Math.min(...times)), to: fmt.date(Math.max(...times)) })}</p>`;
        if (parsed.account_number && acc && parsed.account_number !== String(acc.account_number)) html += `<p class="alert alert--err" style="margin-top:10px">${esc(t("imp.mismatch", { file: parsed.account_number, acc: acc.account_number }))}</p>`;
        msg.innerHTML = html; go.disabled = false;
      };
      form.file.addEventListener("change", async () => {
        parsed = null; go.disabled = true; msg.innerHTML = "";
        const file = form.file.files[0]; if (!file) return;
        try { parsed = await window.OTMImporter.parseFile(file); check(); }
        catch { msg.innerHTML = `<p class="alert alert--err">${t("imp.none")}</p>`; }
      });
      form.acc.addEventListener("change", check);
      form.addEventListener("submit", async (e) => {
        e.preventDefault(); if (!parsed) return;
        go.disabled = true;
        try {
          const acc = state.accounts.find((a) => a.id === form.acc.value);
          if (acc && parsed.server && !acc.server) await state.store.updateAccount(acc.id, { server: parsed.server });
          const r = await state.store.importTrades(form.acc.value, parsed.trades);
          await reload(["accounts", "trades"]);
          state.f.account = form.acc.value; state.f.period = "all"; state.cal = null;
          closeModal(); toast(t("imp.done", { a: r.added, s: r.skipped })); render();
        } catch (err) { go.disabled = false; fail(err); }
      });
    });
  }

  function addTradeModal() {
    if (!state.accounts.length) return importModal();
    const now = new Date(); const local = (d) => new Date(d.getTime() - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 16);
    openModal(t("add.title"), `
      <form class="form-grid form-grid--2" id="add-form">
        <label class="field span-2"><span>${t("imp.account")}</span><select class="input" name="acc">${state.accounts.map((a) => `<option value="${a.id}">${esc(accName(a))}</option>`).join("")}</select></label>
        <label class="field"><span>${t("add.symbol")}</span><input class="input" name="symbol" value="XAUUSD" required style="text-transform:uppercase"></label>
        <label class="field"><span>${t("add.side")}</span><select class="input" name="side"><option value="buy">Buy</option><option value="sell">Sell</option></select></label>
        <label class="field"><span>${t("add.volume")}</span><input class="input" name="volume" type="number" step="0.01" min="0.01" value="0.01" inputmode="decimal" required></label>
        <label class="field"><span>${t("add.profit")}</span><input class="input" name="profit" type="number" step="0.01" inputmode="decimal" required></label>
        <label class="field"><span>${t("add.open")}</span><input class="input" name="open" type="datetime-local" value="${local(new Date(now - 36e5))}" required></label>
        <label class="field"><span>${t("add.close")}</span><input class="input" name="close" type="datetime-local" value="${local(now)}" required></label>
        <label class="field"><span>${t("add.openPrice")}</span><input class="input" name="open_price" type="number" step="any" inputmode="decimal"></label>
        <label class="field"><span>${t("add.closePrice")}</span><input class="input" name="close_price" type="number" step="any" inputmode="decimal"></label>
        <label class="field"><span>${t("add.commission")}</span><input class="input" name="commission" type="number" step="0.01" value="0" inputmode="decimal"></label>
        <label class="field"><span>${t("add.swap")}</span><input class="input" name="swap" type="number" step="0.01" value="0" inputmode="decimal"></label>
        <div class="modal__foot span-2"><button type="button" class="btn btn--quiet" data-close>${t("app.cancel")}</button><button class="btn btn--gold" type="submit">${t("app.save")}</button></div>
      </form>`, (box) => {
      $("#add-form", box).addEventListener("submit", async (e) => {
        e.preventDefault();
        const F = e.target;
        if (!F.profit.value || !F.symbol.value.trim()) { (F.profit.value ? F.symbol : F.profit).setAttribute("aria-invalid", "true"); return; }
        const n = (x) => (x.value === "" ? null : +x.value);
        const row = {
          account_id: F.acc.value, symbol: F.symbol.value.trim().toUpperCase(), side: F.side.value, volume: +F.volume.value || 0,
          open_time: new Date(F.open.value).toISOString(), close_time: new Date(F.close.value).toISOString(),
          open_price: n(F.open_price), close_price: n(F.close_price), commission: +F.commission.value || 0, swap: +F.swap.value || 0, profit: +F.profit.value
        };
        try { const saved = await state.store.addTrade(row); state.trades.push(saved); closeModal(); toast(t("app.saved")); render(); } catch (err) { fail(err); }
      });
    });
  }

  // ------------------------------------------------------------ tools
  const PIP = { EURUSD: 10, GBPUSD: 10, AUDUSD: 10, NZDUSD: 10, USDJPY: 6.4, XAUUSD: 10, BTCUSD: 10, NAS100: 1, US30: 1 };
  // gold chart: TradingView's free Advanced Chart widget (live prices and every timeframe come from TradingView),
  // with the current setup's levels in a panel next to it (the widget can't draw our own lines)
  function indicator(v) {
    v.innerHTML = `<div class="view-head"><div><p class="muted">${t("ind.kicker")}</p><h2>${t("gc.title")}</h2><p class="muted">${t("gc.lead")}</p></div></div>
      <section class="card lv" id="lv"><p class="muted">${t("gc.loading")}</p></section>
      <div class="gc-grid">
        <section class="card gc">
          <div class="gc__wrap"><div class="tradingview-widget-container gc__tv" id="gc-tv"><div class="tradingview-widget-container__widget"></div></div>
            <p class="gc__msg" id="gc-msg">${t("gc.loading")}</p></div>
          <p class="gc__attr"><a href="https://www.tradingview.com/symbols/XAUUSD/?exchange=OANDA" rel="noopener nofollow" target="_blank">${t("gc.attr")}</a></p>
        </section>
        <section class="card gc-lv" id="gc-levels"><p class="muted">${t("gc.loading")}</p></section>
      </div>
      <div class="ind-grid">${window.OTMIndicators.cards(t)}</div>`;
    const box = $("#gc-tv", v), msg = $("#gc-msg", v);
    let tz = "Etc/UTC"; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || tz; } catch (e) { /* keep UTC */ }
    const sc = document.createElement("script");
    sc.src = "https://s3.tradingview.com/external-embedding/embed-widget-advanced-chart.js"; sc.async = true;
    const CH = cfg.CHART || {};
    sc.textContent = JSON.stringify({
      autosize: true, symbol: CH.symbol || "OANDA:XAUUSD", interval: CH.interval || "15", timezone: tz,
      ...(Array.isArray(CH.studies) && CH.studies.length ? { studies: CH.studies } : {}), theme: LIGHT() ? "light" : "dark", style: "1",
      locale: I.lang === "th" ? "th_TH" : "en", backgroundColor: LIGHT() ? "rgba(255, 255, 255, 1)" : "rgba(11, 10, 11, 1)", gridColor: LIGHT() ? "rgba(60, 30, 20, 0.06)" : "rgba(255, 255, 255, 0.04)",
      allow_symbol_change: true, hide_side_toolbar: false, withdateranges: true, calendar: false, save_image: false,
      support_host: "https://www.tradingview.com",
    });
    sc.onerror = () => { if (msg) { msg.textContent = t("gc.tvFail"); msg.hidden = false; } };
    box.appendChild(sc);
    // the widget adds its own frame; hide the loading note once it's there
    const seen = new MutationObserver(() => { if (box.querySelector("iframe")) { msg.hidden = true; seen.disconnect(); } });
    seen.observe(box, { childList: true, subtree: true });

    liveSection(v);

    // the setup's levels
    const lv = $("#gc-levels", v), P = (x) => (x == null || !Number.isFinite(+x) ? null : fmt.num(+x, 2));
    state.store.chartSetup().catch(() => null).then((s) => {
      if (!lv || currentRoute() !== "indicator") return;
      if (!s) { lv.innerHTML = `<h3>${t("gc.levels")}</h3><p class="muted" style="margin-top:10px">${t("gc.noSetup")}</p>`; return; }
      const side = String(s.side).toLowerCase() === "sell" ? "sell" : "buy";
      const row = (k, val, cls = "") => val == null ? "" : `<li class="${cls}"><span>${k}</span><b>${val}</b></li>`;
      const entry = s.entry_lo != null && s.entry_hi != null && +s.entry_lo !== +s.entry_hi ? `${P(Math.min(s.entry_lo, s.entry_hi))} – ${P(Math.max(s.entry_lo, s.entry_hi))}` : P(s.entry_lo ?? s.entry_hi);
      const src = s.source === "candle2cash" ? "Candle2Cash" : s.source === "sample" ? t("gc.sampleSrc") : esc(s.source || "");
      lv.innerHTML = `<div class="gc-lv__head"><h3>${t("gc.levels")}</h3>${s.sample ? `<span class="badge badge--warn">${t("gc.sampleSetup")}</span>` : ""}</div>
        <p class="gc-lv__side gc-lv__side--${side}">XAUUSD · ${side.toUpperCase()}${s.tf ? ` <small>${esc(s.tf)}</small>` : ""}</p>
        <ul class="gc-lv__list">
          ${row(t("gc.entry"), entry, "is-entry")}${row("SL", P(s.sl), "is-sl")}
          ${row("TP1", P(s.tp1), "is-tp")}${row("TP2", P(s.tp2), "is-tp")}${row("TP3", P(s.tp3), "is-tp")}${row("Runner", P(s.runner), "is-run")}
        </ul>
        <p class="gc-lv__meta">${t("gc.from", { src })} · ${fmt.date(s.created_at, { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" })}</p>
        <p class="gc-lv__tip">${t("gc.tip")}</p>`;
    });
  }
  // the owner's live TradingView screen (YouTube Live, unlisted), shown to approved members
  const ytId = (u) => { const m = /(?:youtu\.be\/|[?&]v=|\/live\/|\/embed\/|\/shorts\/)([A-Za-z0-9_-]{11})/.exec(String(u || "")); return m ? m[1] : null; };
  function liveSection(v) {
    const box = $("#lv", v); if (!box) return;
    const owner = state.me && state.me.role === "owner";
    state.store.liveStream().catch(() => null).then((L) => {
      if (currentRoute() !== "indicator") return;
      L = L || { url: "", title: "", is_live: false };
      const id = ytId(L.url), on = !!(L.is_live && id);
      const player = on ? `<div class="lv__frame"><iframe src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&mute=1&playsinline=1&rel=0&modestbranding=1" title="${esc(L.title || t("lv.title"))}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe></div>
          <p class="lv__sub">${t("lv.muted")} · <a href="https://www.youtube.com/watch?v=${id}" target="_blank" rel="noopener">${t("lv.openYt")}</a></p>` : "";
      const form = owner ? `<form class="lv__form" id="lv-form">
          <label class="field"><span>${t("lv.url")}</span><input class="input" name="url" inputmode="url" placeholder="https://youtube.com/live/..." value="${esc(L.url || "")}"></label>
          <label class="field"><span>${t("lv.name")}</span><input class="input" name="title" maxlength="80" value="${esc(L.title || "")}" placeholder="${esc(t("lv.namePh"))}"></label>
          <div class="lv__btns"><button class="btn btn--gold btn--sm" type="submit" name="go" value="on">${t(on ? "lv.save" : "lv.start")}</button>
            ${L.is_live ? `<button class="btn btn--ghost btn--sm" type="button" id="lv-stop">${t("lv.stop")}</button>` : ""}</div>
          <p class="lv__err" id="lv-err" hidden></p>
          <p class="lv__help">${t("lv.help")}</p>
        </form>` : "";
      box.innerHTML = `<div class="lv__head"><h3>${on ? `<span class="lv__dot" aria-hidden="true"></span>${t("lv.live")}` : t("lv.title")}</h3>
          ${on && L.title ? `<span class="lv__name">${esc(L.title)}</span>` : ""}</div>
        ${on ? player : `<p class="muted">${t("lv.off")}</p>`}
        ${form}`;
      const f = $("#lv-form", v);
      if (f) f.addEventListener("submit", async (e) => {
        e.preventDefault();
        const url = f.url.value.trim(), err = $("#lv-err", v);
        if (!ytId(url)) { err.textContent = t("lv.bad"); err.hidden = false; return; }
        try { await state.store.setLiveStream({ url, title: f.title.value.trim().slice(0, 80), is_live: true }); toast(t("lv.started")); liveSection(v); } catch (x) { fail(x); }
      });
      const stop = $("#lv-stop", v);
      if (stop) stop.addEventListener("click", async () => {
        try { await state.store.setLiveStream({ is_live: false }); toast(t("lv.stopped")); liveSection(v); } catch (x) { fail(x); }
      });
    });
  }
  function tools(v) {
    v.innerHTML = `
      <div class="grid grid--2">
        <section class="card">
          <h3>${t("tools.lot")}</h3><p class="card__sub">${t("tools.lot.lead")}</p>
          <form class="form-grid form-grid--2" id="lot" style="margin-top:18px">
            <label class="field"><span>${t("tools.balance")}</span><input class="input" name="bal" type="number" inputmode="decimal" value="1000" min="0"></label>
            <label class="field"><span>${t("tools.risk")}</span><input class="input" name="risk" type="number" inputmode="decimal" value="1" step="0.1" min="0"></label>
            <label class="field"><span>${t("tools.symbol")}</span><select class="input" name="sym">${Object.keys(PIP).map((s) => `<option>${s}</option>`).join("")}</select></label>
            <label class="field"><span>${t("tools.sl")}</span><input class="input" name="sl" type="number" inputmode="decimal" value="30" min="0"></label>
            <label class="field span-2"><span>${t("tools.pipValue")}</span><input class="input" name="pip" type="number" inputmode="decimal" value="10" step="0.1" min="0"><small>${t("tools.pipValue.hint")}</small></label>
          </form>
          <div class="grid grid--2" style="margin-top:18px">
            <div class="card kpi"><span class="kpi__lbl">${t("tools.riskAmt")}</span><span class="kpi__val" id="lot-risk"></span></div>
            <div class="card kpi kpi--hero"><span class="kpi__lbl">${t("tools.lots")}</span><span class="kpi__val" id="lot-out"></span><span class="kpi__sub" id="lot-note"></span></div>
          </div>
        </section>
        <section class="card">
          <h3>${t("tools.compound")}</h3><p class="card__sub">${t("tools.compound.lead")}</p>
          <form class="form-grid form-grid--2" id="cmp" style="margin-top:18px">
            <label class="field"><span>${t("tools.start")}</span><input class="input" name="start" type="number" inputmode="decimal" value="1000" min="0"></label>
            <label class="field"><span>${t("tools.monthly")}</span><input class="input" name="rate" type="number" inputmode="decimal" value="5" step="0.5"></label>
            <label class="field"><span>${t("tools.deposit")}</span><input class="input" name="dep" type="number" inputmode="decimal" value="100" min="0"></label>
            <label class="field"><span>${t("tools.months")}</span><input class="input" name="months" type="number" inputmode="numeric" value="12" min="1" max="120"></label>
          </form>
          <div class="kpis cmp-out" id="cmp-out"></div>
          <div id="cmp-chart"></div>
          <p class="muted" style="font-size:.84rem">${t("tools.note")}</p>
        </section>
      </div>
      <section class="card pt" style="margin-top:18px">
        <div class="pt__head"><div><h3>${t("pt.title")}</h3><p class="card__sub">${t("pt.lead")}</p></div>
          <div class="seg seg--sm pt__presets" role="group" aria-label="${esc(t("pt.presets"))}">
            <button type="button" data-pt="25000,1,3,5">${t("pt.p25")}</button>
            <button type="button" data-pt="50000,1,3,5">${t("pt.p50")}</button>
            <button type="button" data-pt="100000,1,3,5">${t("pt.p100")}</button>
            <button type="button" data-pt="25000,0.5,3,5">${t("pt.p25safe")}</button></div></div>
        <div class="pt__read">
          <div class="pt__btns">
            <label class="btn btn--gold btn--sm"><input type="file" accept="image/*" id="pt-img" hidden>${t("pt.shot")}</label>
            <button type="button" class="btn btn--ghost btn--sm" id="pt-pastebtn">${t("pt.pasteBtn")}</button>
          </div>
          <textarea class="input pt__text" id="pt-text" rows="5" placeholder="${esc(t("pt.pastePh"))}" hidden></textarea>
          <p class="pt__status" id="pt-status" hidden></p>
          <div class="pt__sig" id="pt-sig" hidden></div>
        </div>
        <form class="form-grid pt__form" id="pt">
          <label class="field"><span>${t("tools.balance")}</span><input class="input" name="bal" type="number" inputmode="decimal" value="25000" min="0"></label>
          <label class="field"><span>${t("tools.risk")}</span><input class="input" name="risk" type="number" inputmode="decimal" value="1" step="0.1" min="0"></label>
          <label class="field"><span>${t("pt.maxOpen")}</span><input class="input" name="open" type="number" inputmode="decimal" value="3" step="0.5" min="0"></label>
          <label class="field"><span>${t("pt.daily")}</span><input class="input" name="daily" type="number" inputmode="decimal" value="5" step="0.5" min="0"></label>
          <label class="field"><span>${t("tools.symbol")}</span><select class="input" name="sym">${Object.keys(PIP).map((k) => `<option${k === "XAUUSD" ? " selected" : ""}>${k}</option>`).join("")}</select></label>
          <label class="field"><span>${t("pt.mySl")}</span><input class="input" name="sl" type="number" inputmode="decimal" value="38" min="0"></label>
          <label class="field"><span>${t("pt.spread")}</span><input class="input" name="spr" type="number" inputmode="decimal" value="6" step="0.5" min="0"><small>${t("pt.spread.hint")}</small></label>
        </form>
        <div class="kpis pt__kpis" id="pt-kpis"></div>
        <div class="table-wrap"><table class="table pt__tab"><thead><tr><th class="r">SL (pips)</th><th class="r">${t("pt.lots")}</th><th class="r pt__act">${t("pt.atRisk")}</th><th class="r">${t("pt.oneLot")}</th></tr></thead><tbody id="pt-rows"></tbody></table></div>
        <p class="muted" style="font-size:.84rem;margin-top:10px">${t("pt.formula")}</p>
      </section>${riskNote()}`;
    const pt = $("#pt", v);
    const calcPt = () => {
      const bal = +pt.bal.value || 0, risk = bal * (+pt.risk.value || 0) / 100, pip = PIP[pt.sym.value] || 10;
      const openCap = bal * (+pt.open.value || 0) / 100, dayCap = bal * (+pt.daily.value || 0) / 100;
      const spr = Math.max(0, +pt.spr.value || 0);                // spread (and slippage) on top of the signal's stop
      const lotsFor = (sl) => Math.floor((risk / ((sl + spr) * pip || Infinity)) * 100) / 100;
      const mine = +pt.sl.value || 0, usd0 = (x) => "$" + fmt.num(Math.round(x), 0);
      const sls = [...new Set([20, 25, 30, 35, 38, 40, 50, 60, 75, 100, 120, 140, mine].filter((x) => x > 0))].sort((a, b) => a - b);
      const maxOpen = risk > 0 ? Math.floor(openCap / risk + 1e-9) : 0, stopAfter = risk > 0 ? Math.max(1, Math.ceil(dayCap / risk) - 1) : 0;
      $("#pt-kpis", v).innerHTML = `<div class="card kpi"><span class="kpi__lbl">${t("tools.riskAmt")}</span><span class="kpi__val">${usd0(risk)}</span></div>
        <div class="card kpi kpi--hero"><span class="kpi__lbl">${t("pt.yourLots", { sl: fmt.num(mine, mine % 1 ? 1 : 0) })}</span><span class="kpi__val">${mine ? fmt.num(lotsFor(mine), 2) : "–"}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("pt.maxTrades")}</span><span class="kpi__val">${maxOpen}</span><span class="kpi__sub">${t("pt.maxTrades.d", { cap: usd0(openCap) })}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("pt.stop")}</span><span class="kpi__val">${stopAfter}</span><span class="kpi__sub">${t("pt.stop.d", { cap: usd0(dayCap) })}</span></div>`;
      $("#pt-rows", v).innerHTML = sls.map((sl) => {
        const l = lotsFor(sl), one = (sl + spr) * pip, over = one > openCap || one > dayCap;
        return `<tr class="${sl === mine ? "is-mine" : ""}"><td class="r">${fmt.num(sl, sl % 1 ? 1 : 0)}</td><td class="r"><b>${l >= 0.01 ? fmt.num(l, 2) : "–"}</b></td><td class="r pt__act">${usd0(l * (sl + spr) * pip)}</td>
          <td class="r ${over ? "down" : "muted"}">${usd0(one)}${over ? ` <small>${t("pt.tooBig")}</small>` : ""}</td></tr>`;
      }).join("");
    };
    pt.addEventListener("input", calcPt);

    // ---- read a signal from a screenshot or its text, then fill in the stop loss
    const P = window.OTMParse, status = $("#pt-status", v), sigBox = $("#pt-sig", v), txt = $("#pt-text", v);
    const say = (k, bad) => { status.textContent = k ? t(k) : ""; status.hidden = !k; status.classList.toggle("down", !!bad); };
    // SL distance in the units the table uses: gold pips (price × 10), BTC pips (10 points), index points
    const dist = (sym, a, b) => Math.abs(a - b) * (sym === "XAUUSD" ? 10 : sym === "BTCUSD" ? 0.1 : 1);
    const showSig = (sig) => {
      const sym = sig.symbol in PIP ? sig.symbol : "XAUUSD";
      const far = sig.entry2 != null && sig.sl != null && Math.abs(sig.entry2 - sig.sl) > Math.abs((sig.entry ?? sig.entry2) - sig.sl) ? sig.entry2 : sig.entry;
      sigBox.innerHTML = `<p class="pt__got">${t("pt.got")} <b>${esc(sym)} ${esc(sig.side.toUpperCase())}</b></p>
        <div class="form-grid pt__fix">
          <label class="field"><span>${t(far == null ? "pt.myEntry" : "pt.entry")}</span><input class="input" name="e" type="number" inputmode="decimal" step="any" value="${far ?? ""}" placeholder="${esc(t("pt.myEntryPh"))}"></label>
          <label class="field"><span>Stop loss</span><input class="input" name="s" type="number" inputmode="decimal" step="any" value="${sig.sl ?? ""}"></label>
        </div>
        <p class="pt__hint">${t(far == null ? "pt.nowHint" : "pt.checkHint")}</p>`;
      sigBox.hidden = false;
      pt.sym.value = sym;
      const upd = () => {
        const e = +sigBox.querySelector('[name="e"]').value, s = +sigBox.querySelector('[name="s"]').value;
        if (e > 0 && s > 0) { pt.sl.value = Math.round(dist(sym, e, s) * 10) / 10; calcPt(); say("pt.done"); }
        else if (sig.risk && !(e > 0)) { pt.sl.value = sig.risk; calcPt(); say("pt.fromText"); }
        else say(far == null ? "pt.needEntry" : "pt.needSl", true);
      };
      sigBox.querySelectorAll("input").forEach((i) => i.addEventListener("input", upd));
      upd();
      pt.scrollIntoView({ behavior: "smooth", block: "nearest" });
    };
    const read = (text) => {
      const sig = P && P.parseSignal(text, "rr");
      if (!sig) { sigBox.hidden = true; say("pt.noSig", true); return; }
      showSig(sig);
    };
    $("#pt-pastebtn", v).addEventListener("click", () => { txt.hidden = false; txt.focus(); });
    txt.addEventListener("input", () => { if (txt.value.trim().length > 12) read(txt.value); });
    // photos: recognised in the browser (Tesseract, loaded only when someone picks a picture); nothing is uploaded
    let tess = null;
    const loadTess = () => tess || (tess = new Promise((ok, no) => {
      if (window.Tesseract) return ok(window.Tesseract);
      const sc = document.createElement("script"); sc.src = "https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js";
      sc.onload = () => ok(window.Tesseract); sc.onerror = () => { tess = null; no(new Error("ocr")); }; document.head.appendChild(sc);
    }));
    // larger, grey, dark text on light: Telegram's dark mode reads much better this way
    const prep = (file) => new Promise((ok, no) => {
      const img = new Image(); img.onload = () => {
        const k = Math.min(3, Math.max(1, 1600 / img.width)), c = document.createElement("canvas");
        c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
        const g = c.getContext("2d"); g.drawImage(img, 0, 0, c.width, c.height);
        const d = g.getImageData(0, 0, c.width, c.height), a = d.data; let sum = 0;
        for (let i = 0; i < a.length; i += 4) { const y = 0.299 * a[i] + 0.587 * a[i + 1] + 0.114 * a[i + 2]; a[i] = a[i + 1] = a[i + 2] = y; sum += y; }
        if (sum / (a.length / 4) < 128) for (let i = 0; i < a.length; i += 4) a[i] = a[i + 1] = a[i + 2] = 255 - a[i];
        g.putImageData(d, 0, 0); URL.revokeObjectURL(img.src); ok(c);
      };
      img.onerror = no; img.src = URL.createObjectURL(file);
    });
    const readImage = async (file) => {
      if (!file || !/^image\//.test(file.type)) return;
      say("pt.reading"); sigBox.hidden = true;
      try {
        const [T, canvas] = await Promise.all([loadTess(), prep(file)]);
        const { data } = await T.recognize(canvas, "eng");
        txt.value = data.text.trim(); txt.hidden = false;
        read(data.text);
      } catch (e) { say("pt.ocrFail", true); txt.hidden = false; }
    };
    $("#pt-img", v).addEventListener("change", (e) => { readImage(e.target.files[0]); e.target.value = ""; });
    // a screenshot pasted straight into the box (Ctrl+V / long-press Paste)
    txt.addEventListener("paste", (e) => {
      const f = [...(e.clipboardData?.files || [])].find((x) => /^image\//.test(x.type));
      if (f) { e.preventDefault(); readImage(f); }
    });
    v.querySelectorAll("[data-pt]").forEach((b) => b.addEventListener("click", () => {
      const [bal, risk, open, daily] = b.dataset.pt.split(","); pt.bal.value = bal; pt.risk.value = risk; pt.open.value = open; pt.daily.value = daily; calcPt();
    }));
    calcPt();
    const lot = $("#lot", v), cmp = $("#cmp", v);
    lot.sym.addEventListener("change", () => { lot.pip.value = PIP[lot.sym.value]; calcLot(); });
    const calcLot = () => {
      const riskAmt = (+lot.bal.value || 0) * (+lot.risk.value || 0) / 100;
      const lots = riskAmt / ((+lot.sl.value || 0) * (+lot.pip.value || 0) || Infinity);
      const floored = Math.floor(lots * 100) / 100;
      $("#lot-risk", v).textContent = money(riskAmt, false);
      $("#lot-out", v).textContent = floored >= 0.01 ? fmt.num(floored, 2) : "0.00";
      $("#lot-note", v).textContent = floored < 0.01 && riskAmt > 0 ? t("tools.lots.min") : "";
    };
    const calcCmp = () => {
      let bal = +cmp.start.value || 0; const r = (+cmp.rate.value || 0) / 100, dep = +cmp.dep.value || 0, n = Math.min(120, Math.max(1, +cmp.months.value || 1));
      const pts = [{ x: 0, y: bal }]; let deposited = bal;
      for (let i = 1; i <= n; i++) { bal = bal * (1 + r) + dep; deposited += dep; pts.push({ x: i, y: bal }); }
      $("#cmp-out", v).innerHTML = `<div class="card kpi kpi--hero"><span class="kpi__lbl">${t("tools.final")}</span><span class="kpi__val">${money(bal, false)}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("tools.profit")}</span><span class="kpi__val ${cls(bal - deposited)}">${money(bal - deposited)}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("tools.deposited")}</span><span class="kpi__val">${money(deposited, false)}</span></div>`;
      $("#cmp-chart", v).innerHTML = C.line(pts, { fmt: (x) => money(x, false), dateFmt: (x) => (I.lang === "th" ? `เดือน ${x}` : `Month ${x}`), label: t("tools.compound"), w: 520, h: 260 });
    };
    lot.addEventListener("input", calcLot); cmp.addEventListener("input", calcCmp);
    calcLot(); calcCmp();
  }


  // ------------------------------------------------------------ prop firm challenge tracker
  // Firm presets. Members can change every number when they add an account.
  // t2 = 0 is a one-step program (evaluation, then funded). dd: "static" = max loss is a fixed line under the starting
  // size; "eod_lock" = the line trails the highest end-of-day balance and locks at the starting balance once it gets
  // there. cons = the evaluation's consistency limit (best day ÷ total profit, %). micro = futures contract limit by size.
  // addons: the firm sells "remove consistency" and "remove daily loss", which set those rules to 0.
  const PROP_FIRMS = [
    { id: "fn", firm: "FundedNext", program: "Stellar 2-Step", t1: 8, t2: 5, daily: 5, max: 10, min: 5, cap: 3 },
    { id: "ftmo", firm: "FTMO", program: "2-Step", t1: 10, t2: 5, daily: 5, max: 10, min: 4, cap: 0 },
    { id: "fp", firm: "FundingPips", program: "2-Step", t1: 8, t2: 5, daily: 5, max: 10, min: 3, cap: 0 },
    { id: "goat", firm: "Goat Funded Trader", program: "2-Step", t1: 10, t2: 5, daily: 3, max: 8, min: 0, cap: 0 },
    { id: "alphaflex", firm: "AlphaFunded", program: "Futures One-Step Flex", t1: 6, t2: 0, daily: 3, max: 5, min: 0, cap: 0, dd: "eod_lock", cons: 50, market: "futures", addons: true,
      micro: { 50000: 40, 100000: 80, 150000: 120, 300000: 150, 450000: 150 } },
    { id: "other", firm: "", program: "", t1: 8, t2: 5, daily: 5, max: 10, min: 0, cap: 0 }
  ];
  const PROP_SIZES = [5000, 6000, 10000, 15000, 25000, 50000, 100000, 150000, 200000, 300000, 450000];
  const presetOf = (a) => PROP_FIRMS.find((p) => p.firm && p.firm === a.firm && p.program === a.program);
  const nextPhaseOf = (a) => (a.phase === "p1" && +a.target2_pct > 0 ? "p2" : "funded");
  // stop-loss presets for the next-lot calculator: the OTM rooms' usual stops
  const PROP_SL = [["swing", 200], ["rr", 35], ["scalp", 40]];
  // most prop firms start a new trading day at midnight server time (GMT+2 in winter)
  const propDay = () => new Date(Date.now() + 2 * 3600e3).toISOString().slice(0, 10);
  const usd = (v, signed) => (signed && v > 0 ? "+" : v < 0 ? "−" : "") + "$" + fmt.num(Math.abs(Math.round(v)), 0);
  function propCalc(a, slPips, spread, riskPct) {
    const S = +a.size, bal = +a.balance, ps = +(a.phase_start ?? S), dayStart = +(a.day_start ?? bal);
    const target = a.phase === "p1" ? +a.target1_pct : a.phase === "p2" ? +a.target2_pct : null;
    const targetAmt = target ? (S * target) / 100 : null, profit = bal - ps;
    const dailyAmt = (S * a.daily_pct) / 100, dayFloor = dayStart - dailyAmt, maxAmt = (S * a.max_pct) / 100;
    // max loss line: fixed under the starting size, or trailing the best end-of-day balance of this phase until it
    // reaches the starting balance, where it stays (today's start is yesterday's close)
    const eod = a.dd_mode === "eod_lock", mine = (a.log || []).filter((e) => e.phase === a.phase);
    const peak = eod ? Math.max(ps, dayStart, ...mine.map((e) => +e.bal)) : S;
    const maxFloor = eod ? Math.min(S, peak - maxAmt) : S - maxAmt, locked = eod && maxFloor >= S;
    const dayRoom = dailyAmt > 0 ? bal - dayFloor : Infinity, maxRoom = bal - maxFloor, room = Math.min(dayRoom, maxRoom);
    // consistency (evaluation only): the best day's profit may be at most cons% of the phase's total profit
    const consPct = a.phase !== "funded" ? +a.consistency_pct || 0 : 0;
    let best = 0;
    if (consPct) { let prev = ps; for (const e of mine) { best = Math.max(best, +e.bal - prev); prev = +e.bal; } best = Math.max(best, bal - dayStart); }
    const consScore = consPct && profit > 0 ? (best / profit) * 100 : 0, consNeed = consScore > consPct ? (best * 100) / consPct - profit : 0;
    const daysDone = (a.log || []).filter((e) => e.phase === a.phase && e.trades > 0).length + (a.trades_today > 0 ? 1 : 0);
    // next size: the member's risk per trade, never more than 90% of today's room or the funded risk cap.
    // gold CFD: $10 a pip per lot, in 0.01 lots; gold futures: micro gold (MGC) is $1 a pip, whole contracts, up to the limit
    const fut = a.market === "futures", minLot = fut ? 1 : 0.01;
    const perLot = (slPips + spread) * (fut ? 1 : 10);
    let budget = Math.min((S * riskPct) / 100, room * 0.9);
    if (a.phase === "funded" && +a.risk_cap_pct > 0) budget = Math.min(budget, (S * a.risk_cap_pct) / 100);
    let lot = fut ? Math.max(0, Math.floor(budget / perLot)) : Math.max(0, Math.floor((budget / perLot) * 100) / 100);
    if (fut && +a.max_micro > 0) lot = Math.min(lot, +a.max_micro);
    const oneLoss = lot * perLot, more = oneLoss > 0 ? Math.floor(room / oneLoss) : 0;
    let state = "ok";
    if (room <= 0) state = "out"; else if (a.losses_today >= 2) state = "stop"; else if (lot < minLot || more < 1) state = "low"; else if (more < 2) state = "warn";
    return { S, bal, profit, target, targetAmt, dailyAmt, dayLoss: Math.max(0, dayStart - bal), dayRoom, maxRoom, room, maxAmt, maxFloor, eod, locked, peak, consPct, best, consScore, consNeed, fut, minLot, daysDone, lot, oneLoss, more, state };
  }
  // carry the account into the prop firm's new day: log yesterday, today's start = last balance, counters to 0
  async function propRollover(list) {
    const today = propDay();
    for (const a of list) {
      if (a.day === today) continue;
      const log = (a.log || []).slice(-120);
      if (a.day) log.push({ d: a.day, bal: +a.balance, trades: a.trades_today || 0, losses: a.losses_today || 0, phase: a.phase });
      const f = { day: today, day_start: +a.balance, losses_today: 0, trades_today: 0, log };
      try { Object.assign(a, await state.store.updateProp(a.id, f)); } catch { Object.assign(a, f); }
    }
  }
  // the rules of each preset challenge, in % and in dollars for a chosen size: what passing takes, phase by phase
  function propRules(ui) {
    const firms = window.OTM_PROP_RULES || [];
    if (!firms.length) return "";
    const F = firms.find((f) => f.id === ui.rf) || firms.find((f) => f.id === "alphafunded") || firms[0];
    const P = F.programs.find((p) => p.id === ui.rp) || F.programs[0];
    const sizes = P.sizes;
    const Z = sizes.includes(+ui.rs) ? +ui.rs : sizes.includes(50000) ? 50000 : sizes[Math.floor((sizes.length - 1) / 2)];
    const U = P.usd ? P.usd[Z] || {} : null;
    const lang = I.lang === "en" ? "en" : "th";
    // Everything as % of the account size; futures programs state dollars, turned into % here.
    const pc = (d) => (d == null ? null : (d / Z) * 100);
    const R = U
      ? { steps: U.target && P.kind !== "direct" ? [pc(U.target)] : [], first: P.kind === "direct" ? pc(U.target) : null,
          daily: pc(U.daily), fdaily: pc(U.fdaily != null ? U.fdaily : U.daily), max: pc(U.max), fmax: pc(U.max) }
      : { steps: P.steps || [], first: null, daily: P.daily, fdaily: P.funded && "daily" in P.funded ? P.funded.daily : P.daily,
          max: P.max, fmax: P.funded && P.funded.max != null ? P.funded.max : P.max };
    const rng = (v, f) => (Array.isArray(v) ? f(v[0]) + "–" + f(v[1]) : f(v));
    const amt = (v) => rng(v, (x) => usd((Z * x) / 100));
    const pct = (v) => rng(v, (x) => String(+x.toFixed(2))) + "%";
    const lo = (v) => (Array.isArray(v) ? v[0] : v);
    const money = (n) => (P.cur || "$") + (n % 1 ? n.toFixed(2) : fmt.num(n, 0));
    const cell = (items) => items.length ? items.map(([b, s], i) => `${b ? `<b${i ? ' class="pf-rules__b2"' : ""}>${b}</b>` : ""}${s ? `<small>${s}</small>` : ""}`).join("") : `<span class="muted">–</span>`;
    const dailyCell = (d) => d == null ? `<span class="muted">${t("pf.r.none")}</span>` : cell([[amt(d), pct(d) + (P.dailySoft ? " · " + t("pf.r.soft") : "")]]);
    const lineTxt = (m) => {
      const a = usd(Z - (Z * m) / 100);
      const k = P.maxType === "eod" ? "pf.r.trail" : P.maxType === "intraday" ? "pf.r.trailI" : "pf.r.floor";
      return t(k, { a }) + (P.lock && P.maxType !== "static" ? " · " + t("pf.r.lock") : "");
    };
    const maxCell = (m) => m == null ? `<span class="muted">${t("pf.r.none")}</span>` : cell([[amt(m), pct(m) + (P.maxType ? " · " + lineTxt(m) : "")]]);
    const evalPh = P.kind === "2step" ? ["p1", "p2"] : P.kind === "1step" ? ["p1"] : [];
    const rows = evalPh.map((ph, i) => {
      const tg = R.steps[i];
      const other = [];
      if (P.cons && i === 0) other.push([usd((Z * lo(tg) * P.cons) / 10000), t("pf.r.consD", { p: P.cons })]);
      if (P.minDays) other.push(["", t("pf.r.days", { n: P.minDays })]);
      return `<tr><th scope="row">${t("pf.phase." + ph)}</th>
        <td>${tg != null ? `<b class="gold">${amt(tg)}</b><small>${pct(tg)} · ${t("pf.r.reach", { a: rng(tg, (x) => usd(Z + (Z * x) / 100)) })}</small>` : `<span class="muted">–</span>`}</td>
        <td>${dailyCell(R.daily)}</td><td>${maxCell(R.max)}</td><td>${cell(other)}</td></tr>`;
    });
    const fOther = [];
    if (P.consFunded) fOther.push(["", t("pf.r.consF", { p: P.consFunded })]);
    if (P.payDays) fOther.push(["", t("pf.r.payDays", { n: P.payDays })]);
    if (P.cap) fOther.push([amt(P.cap), t("pf.r.cap", { p: P.cap })]);
    if (P.split) fOther.push(["", t("pf.r.split", { s: esc(P.split) })]);
    rows.push(`<tr><th scope="row">${t(evalPh.length ? "pf.phase.funded" : "pf.r.instRow")}</th>
      <td>${R.first ? `<b class="gold">${amt(R.first)}</b><small>${t("pf.r.first")}</small>` : `<span class="muted">${t("pf.r.noTarget")}</span>`}</td>
      <td>${dailyCell(R.fdaily)}</td><td>${maxCell(R.fmax)}</td><td>${cell(fOther)}</td></tr>`);
    const evalDaily = evalPh.length ? R.daily : R.fdaily;
    const steps = [
      P.kind === "2step" ? t("pf.r.s2", { a: amt(R.steps[0]), b: amt(R.steps[1]) })
        : P.kind === "1step" ? t("pf.r.s1", { a: amt(R.steps[0]) })
        : R.first ? t("pf.r.sDirect", { a: amt(R.first) }) : t("pf.r.sInst"),
      evalDaily == null ? (R.fdaily != null ? t("pf.r.sDailyF", { a: amt(R.fdaily) }) : t("pf.r.sNoDaily"))
        : t(P.dailySoft ? "pf.r.sSoft" : "pf.r.sDaily", { a: amt(evalDaily) }),
      R.max != null ? t(P.maxType === "eod" ? "pf.r.sTrail" : P.maxType === "intraday" ? "pf.r.sTrailI" : P.maxType === "static" ? "pf.r.sFloor" : "pf.r.sMax", { a: usd(Z - (Z * R.max) / 100), b: amt(R.max) })
        + (P.lock && P.maxType !== "static" ? " " + t("pf.r.sLock") : "") : "",
      P.minDays ? t("pf.r.sDays", { n: P.minDays }) : "",
      P.contracts && P.contracts[Z] ? t("pf.r.sContracts", { c: esc(P.contracts[Z]) }) : "",
      P.payDays ? t("pf.r.sPay", { n: P.payDays }) : "",
      P.cap ? t("pf.r.sCap", { a: amt(P.cap), p: P.cap }) : "",
      P.split ? t("pf.r.sSplit", { s: esc(P.split) }) : "",
      P.note ? esc(P.note[lang]) : "",
    ].filter(Boolean);
    // Price box: the price of the chosen size, how it is paid, the refund if any, and every size's price to compare.
    const payKey = P.priceNote === "/mo" ? "pf.p.monthly" : P.priceNote === "from" ? "pf.p.options" : P.kind === "direct" || P.kind === "instant" ? "pf.p.onceFunded" : "pf.p.once";
    const priceBox = (() => {
      const link = P.src ? `<a href="${esc(P.src)}" target="_blank" rel="noopener">${t("pf.r.src", { f: esc(F.firm) })}</a>` : "";
      const cur = P.cur === "€" ? `<p class="muted">${t("pf.p.eur")}</p>` : "";
      if (P.price && P.price[Z] != null) {
        const all = Object.keys(P.price).map(Number).sort((a, b) => a - b);
        return `<div class="pf-price">
          <div class="pf-price__main"><small>${t("pf.p.title", { a: usd(Z) })}</small>
            <b>${money(P.price[Z])}${P.priceNote === "/mo" ? `<span>${t("pf.p.perMo")}</span>` : ""}</b>
            <p>${t(payKey)}</p>${P.priceInfo ? `<p class="pf-price__refund">${esc(P.priceInfo[lang])}</p>` : ""}${cur}</div>
          ${all.length > 1 ? `<div class="pf-price__all"><small>${t("pf.p.all")}</small><ul>${all.map((z) => `<li${z === Z ? ' class="is-on"' : ""}><button type="button" data-rsz="${z}"><span>$${fmt.num(z / 1000, z % 1000 ? 1 : 0)}K</span><b>${money(P.price[z])}</b></button></li>`).join("")}</ul></div>` : ""}
        </div>`;
      }
      const site = F.site ? `<a href="${esc(F.site)}" target="_blank" rel="noopener">${t("pf.p.site", { f: esc(F.firm) })}</a>` : link;
      const promo = F.promo ? `<p class="muted">${esc(F.promo[lang])}</p>` : "";
      if (P.priceFrom) return `<div class="pf-price"><div class="pf-price__main"><small>${t("pf.p.titleAny")}</small>
          <b><span class="pf-price__from">${t("pf.p.fromLbl")}</span>${money(P.priceFrom)}</b><p>${t("pf.p.fromTxt", { f: esc(F.firm) })} ${site}</p>${P.priceInfo ? `<p class="pf-price__refund">${esc(P.priceInfo[lang])}</p>` : ""}${cur}</div></div>`;
      return `<div class="pf-price pf-price--none"><div class="pf-price__main"><small>${t("pf.p.titleAny")}</small>
          <p>${t("pf.p.none", { f: esc(F.firm) })} ${site}</p>${promo}</div></div>`;
    })();
    // Consistency: how much of the total profit one day may be. Explained with this account's own dollars.
    const tgt1 = R.steps.length ? (Z * lo(R.steps[0])) / 100 : 0;
    const consPanel = (() => {
      const has = !!(P.cons || P.consFunded);
      const chip = (label, v) => `<span class="pf-cons__chip ${v ? "is-on" : ""}"><small>${label}</small><b>${v ? v + "%" : t("pf.r.none")}</b></span>`;
      const parts = [];
      if (P.cons && tgt1) {
        const cap = (tgt1 * P.cons) / 100, big = Math.round((cap * 1.4) / 100) * 100 || Math.round(cap * 1.4);
        parts.push(`<p>${t("pf.c.eval", { p: P.cons, t: usd(tgt1), a: usd(cap) })}</p>`);
        parts.push(`<p>${t("pf.c.eg", { d: usd(big), n: usd((big * 100) / P.cons), m: usd((big * 100) / P.cons - tgt1) })}</p>`);
      } else if (evalPh.length) parts.push(`<p>${t("pf.c.evalNone")}</p>`);
      if (P.consFunded) {
        const pay = Math.max(100, Math.round((Z * 0.02) / 100) * 100);
        parts.push(`<p>${t("pf.c.funded", { p: P.consFunded, w: usd(pay), a: usd((pay * P.consFunded) / 100) })}</p>`);
      } else parts.push(`<p>${t("pf.c.fundedNone")}</p>`);
      const calcP = P.cons && tgt1 ? P.cons : P.consFunded;
      const calc = calcP ? `<div class="pf-cons__calc" data-p="${calcP}" data-t="${P.cons && tgt1 ? tgt1 : 0}">
          <label><span>${t("pf.c.calc")}</span><input class="input" id="pf-cons-day" type="number" inputmode="decimal" min="0" step="50" placeholder="${Math.round(tgt1 || Z * 0.01)}"></label>
          <p class="pf-cons__out" id="pf-cons-out" aria-live="polite">${t("pf.c.calcHint", { p: calcP })}</p></div>` : "";
      return `<div class="pf-cons">
          <h4 class="pf-rules__h4">${t("pf.c.title")}</h4>
          <p class="muted">${t("pf.c.what")}</p>
          <div class="pf-cons__chips">${evalPh.length ? chip(t("pf.c.inEval"), P.cons) : ""}${chip(t("pf.c.inFunded"), P.consFunded)}</div>
          ${parts.join("")}${has ? `<p class="muted">${t("pf.c.net")}</p>` : ""}${calc}
        </div>`;
    })();
    const tags = [P.limited ? `<span class="badge">${t("pf.r.limited")}</span>` : "", F.unverified ? `<span class="badge badge--warn">${t("pf.r.unv")}</span>` : ""].join("");
    return `<section class="card pf-rules" aria-labelledby="pf-rules-h">
        <div class="pf-rules__head"><h3 id="pf-rules-h">${t("pf.r.title")}</h3><p class="muted">${t("pf.r.lead")}</p></div>
        <div class="pf-rules__pick">
          <label class="pf-rules__sel"><span>${t("pf.f.firm")}</span><select class="input" id="pf-rf">${firms.map((f) => `<option value="${f.id}" ${f.id === F.id ? "selected" : ""}>${esc(f.firm)}</option>`).join("")}</select></label>
          <label class="pf-rules__sel"><span>${t("pf.r.prog")}</span><select class="input" id="pf-rp">${F.programs.map((p) => `<option value="${p.id}" ${p.id === P.id ? "selected" : ""}>${esc(p.name)}</option>`).join("")}</select></label>
          <label class="pf-rules__sel"><span>${t("pf.f.size")}</span><select class="input" id="pf-rs">${sizes.map((z) => `<option value="${z}" ${z === Z ? "selected" : ""}>$${fmt.num(z / 1000, z % 1000 ? 1 : 0)}K</option>`).join("")}</select></label>
        </div>
        <p class="pf-rules__prog"><b>${esc(F.firm)}</b> · ${esc(P.name)} · ${t("pf.r.size", { a: usd(Z) })} ${tags}</p>
        ${priceBox}
        ${P.sizesKnown === false ? `<p class="muted pf-rules__note">${t("pf.r.sizesEx")}</p>` : ""}
        <div class="pf-rules__wrap"><table class="pf-rules__t">
          <thead><tr><th scope="col">${t("pf.f.phase")}</th><th scope="col">${t("pf.target")}</th><th scope="col">${t("pf.daily")}</th><th scope="col">${t("pf.max")}</th><th scope="col">${t("pf.r.other")}</th></tr></thead>
          <tbody>${rows.join("")}</tbody></table></div>
        ${consPanel}
        <h4 class="pf-rules__h4">${t(evalPh.length ? "pf.r.how" : "pf.r.howInst")}</h4>
        <ol class="pf-rules__steps">${steps.map((x) => `<li>${x}</li>`).join("")}</ol>
        <p class="muted pf-rules__note">${F.unverified ? t("pf.r.unvNote") + " " : ""}${t("pf.r.note")}${P.src ? ` <a href="${esc(P.src)}" target="_blank" rel="noopener">${t("pf.r.src", { f: esc(F.firm) })}</a>` : ""}</p>
      </section>`;
  }
  async function prop(v) {
    v.innerHTML = `<div class="loading"><img src="assets/img/mark.svg" alt="" width="56" height="56"></div>`;
    let list = [];
    try { list = await state.store.listProp(); await propRollover(list); } catch (e) { fail(e); }
    if (currentRoute() !== "prop") return;
    const ui = state.propUi || (state.propUi = { sl: "swing", custom: 30, spread: 6, risk: 2 });
    const slPips = ui.sl === "custom" ? +ui.custom || 1 : PROP_SL.find((x) => x[0] === ui.sl)[1];
    const bar = (pct, cls2, label) => `<div class="pf-bar ${cls2}" role="img" aria-label="${esc(label)}"><i style="width:${Math.max(0, Math.min(100, pct))}%"></i></div>`;
    const card = (a) => {
      const c = propCalc(a, slPips, ui.spread, ui.risk);
      const phaseTxt = t("pf.phase." + a.phase);
      const st = { ok: ["ok", t("pf.st.ok", { n: c.more })], warn: ["warn", t("pf.st.warn")], low: ["warn", t("pf.st.low")], stop: ["bad", t("pf.st.stop")], out: ["bad", t("pf.st.out")] }[c.state];
      const recent = (a.log || []).slice(-10);
      return `<section class="card pf-card" data-id="${a.id}">
        <header class="pf-head">
          <div><h3>${esc(a.firm)} <span class="pf-size">$${fmt.num(+a.size, 0)}</span></h3>
            <p class="muted">${esc([a.program, a.label].filter(Boolean).join(" · "))}</p></div>
          <div class="pf-head__r"><span class="badge badge--gold">${phaseTxt}</span>
            <button type="button" class="btn btn--quiet btn--sm" data-pf="menu" aria-label="${esc(t("pf.manage"))}">⋯</button></div>
        </header>
        <p class="pf-status pf-status--${st[0]}">${st[1]}</p>
        <div class="pf-bal">
          <div><span class="muted">${t("pf.balance")}</span><b>$${fmt.num(c.bal, 2)}</b><small class="${cls(c.profit)}">${usd(c.profit, true)} ${t("pf.thisPhase")}</small></div>
          <form class="pf-upd" data-pf="bal"><label class="sr-only" for="pf-b-${a.id}">${t("pf.newBal")}</label>
            <input class="input" id="pf-b-${a.id}" name="bal" type="number" inputmode="decimal" step="0.01" placeholder="${esc(t("pf.newBal"))}">
            <button class="btn btn--gold btn--sm" type="submit">${t("pf.save")}</button></form>
        </div>
        <div class="pf-rows">
          ${c.target ? `<div class="pf-row"><span>${t("pf.target")} ${a.phase === "p1" ? a.target1_pct : a.target2_pct}%</span><b>${usd(Math.max(0, c.profit))} / ${usd(c.targetAmt)}</b>${bar((c.profit / c.targetAmt) * 100, "pf-bar--up", t("pf.target"))}</div>` : ""}
          ${c.dailyAmt > 0 ? `<div class="pf-row"><span>${t("pf.daily")} ${a.daily_pct}%</span><b>${t("pf.used", { a: usd(c.dayLoss), b: usd(c.dailyAmt) })}</b>${bar((c.dayLoss / c.dailyAmt) * 100, "pf-bar--risk", t("pf.daily"))}<small>${t("pf.roomToday", { a: usd(Math.max(0, c.dayRoom)) })}</small></div>` : `<div class="pf-row"><span>${t("pf.daily")}</span><b>${t("pf.noRule")}</b></div>`}
          <div class="pf-row"><span>${t("pf.max")} ${a.max_pct}%${c.eod ? " · EOD" : ""}</span><b>${t("pf.floor", { a: "$" + fmt.num(c.maxFloor, 0) })}</b>${bar((1 - c.maxRoom / c.maxAmt) * 100, "pf-bar--risk", t("pf.max"))}<small>${t("pf.roomMax", { a: usd(Math.max(0, c.maxRoom)) })}${c.eod ? " · " + (c.locked ? t("pf.eodLocked") : t("pf.eodTrail", { a: "$" + fmt.num(c.S + c.maxAmt, 0) })) : ""}</small></div>
          ${c.consPct ? `<div class="pf-row"><span>${t("pf.cons", { p: c.consPct })}</span><b>${c.profit > 0 ? fmt.num(c.consScore, 1) + "%" : "–"}</b>${bar((c.consScore / c.consPct) * 100, c.consScore > c.consPct ? "pf-bar--risk" : "pf-bar--up", t("pf.cons", { p: c.consPct }))}<small>${c.profit > 0 ? t("pf.consBest", { a: usd(c.best) }) + " · " + (c.consNeed > 0 ? t("pf.consNeed", { a: usd(c.consNeed) }) : t("pf.consOk")) : t("pf.consHow", { p: c.consPct })}</small></div>` : a.phase !== "funded" && (presetOf(a) || {}).cons ? `<div class="pf-row"><span>${t("pf.cons", { p: presetOf(a).cons }).replace(/\s*≤.*$/, "")}</span><b>${t("pf.noRule")}</b></div>` : ""}
          ${c.fut && +a.max_micro > 0 ? `<div class="pf-row"><span>${t("pf.contracts")}</span><b>${fmt.num(Math.floor(+a.max_micro / 10), 0)} Mini / ${fmt.num(+a.max_micro, 0)} Micro</b></div>` : ""}
          ${a.min_days > 0 && a.phase !== "funded" ? `<div class="pf-row"><span>${t("pf.days")}</span><b>${Math.min(c.daysDone, a.min_days)} / ${a.min_days}</b>${bar((c.daysDone / a.min_days) * 100, "pf-bar--up", t("pf.days"))}</div>` : ""}
        </div>
        <div class="pf-today">
          <div><span class="muted">${t("pf.today")}</span><b>${t("pf.todayCount", { n: a.trades_today || 0, l: a.losses_today || 0 })}</b></div>
          <div class="pf-btns"><button type="button" class="btn btn--ghost btn--sm" data-pf="win">${t("pf.win")}</button>
            <button type="button" class="btn btn--ghost btn--sm pf-loss" data-pf="loss">${t("pf.loss")}</button>
            <button type="button" class="btn btn--quiet btn--sm" data-pf="undo" aria-label="${esc(t("pf.undo"))}">↺</button></div>
        </div>
        <div class="pf-next">
          <span class="muted">${t(c.fut ? "pf.nextMgc" : "pf.nextLot", { sl: slPips, sp: ui.spread })}</span>
          <b class="${c.lot >= c.minLot && c.state !== "stop" && c.state !== "out" ? "gold" : "down"}">${c.lot >= c.minLot ? (c.fut ? fmt.num(c.lot, 0) + " MGC" : fmt.num(c.lot, 2)) : "–"}</b>
          <small>${c.lot >= c.minLot ? t("pf.nextLot.d", { a: usd(c.oneLoss) }) : t("pf.noLot")}</small>
        </div>
        ${recent.length ? `<div class="pf-log" aria-label="${esc(t("pf.log"))}">${recent.map((e, i) => { const prev = i ? recent[i - 1].bal : (+a.phase_start || +a.size); const d = e.bal - prev; return `<span class="${d >= 0 ? "up" : "down"}" title="${esc(e.d + " " + usd(d, true))}"><i style="height:${Math.min(100, 12 + (Math.abs(d) / (a.size * 0.02)) * 88)}%"></i></span>`; }).join("")}</div>` : ""}
      </section>`;
    };
    v.innerHTML = `
      <div class="pf-top">
        <div><h2 class="pf-title">${t("pf.title")}</h2><p class="muted">${t("pf.lead")}</p></div>
        <button type="button" class="btn btn--gold" id="pf-add">${t("pf.add")}</button>
      </div>
      <section class="card pf-calc">
        <div class="pf-calc__row">
          <div class="seg seg--sm" role="group" aria-label="${esc(t("pf.slFor"))}">${[...PROP_SL.map((x) => x[0]), "custom"].map((k) => `<button type="button" data-sl="${k}" aria-pressed="${ui.sl === k}">${t("pf.sl." + k)}</button>`).join("")}</div>
          ${ui.sl === "custom" ? `<label class="pf-mini">SL <input class="input" id="pf-cust" type="number" inputmode="decimal" value="${ui.custom}" min="1"> pips</label>` : ""}
          <label class="pf-mini">${t("pf.risk")} <input class="input" id="pf-risk" type="number" inputmode="decimal" value="${ui.risk}" step="0.25" min="0.1" max="5"> %</label>
          <label class="pf-mini">${t("pf.spread")} <input class="input" id="pf-spr" type="number" inputmode="decimal" value="${ui.spread}" step="1" min="0"> pips</label>
        </div>
        <p class="muted pf-calc__note">${t("pf.calcNote")}</p>
      </section>
      ${list.length ? `<div class="pf-grid">${list.map(card).join("")}</div>` : `<section class="card empty"><h3>${t("pf.empty.t")}</h3><p class="muted">${t("pf.empty.d")}</p><button type="button" class="btn btn--gold" id="pf-add2">${t("pf.add")}</button></section>`}
      ${propRules(ui)}
      <p class="muted pf-foot">${t("pf.foot")}</p>`;
    const redraw = () => prop(v);
    const rf = $("#pf-rf", v); if (rf) rf.addEventListener("change", () => { ui.rf = rf.value; ui.rp = null; redraw(); });
    const rp = $("#pf-rp", v); if (rp) rp.addEventListener("change", () => { ui.rp = rp.value; redraw(); });
    const rs = $("#pf-rs", v); if (rs) rs.addEventListener("change", () => { ui.rs = +rs.value; redraw(); });
    v.querySelectorAll("[data-rsz]").forEach((b) => b.addEventListener("click", () => { ui.rs = +b.dataset.rsz; redraw(); }));
    const cd = $("#pf-cons-day", v), co = $("#pf-cons-out", v);
    if (cd && co) cd.addEventListener("input", () => {
      const box = cd.closest(".pf-cons__calc"), p = +box.dataset.p, tg = +box.dataset.t, d = +cd.value;
      if (!(d > 0)) { co.innerHTML = t("pf.c.calcHint", { p }); return; }
      const need = (d * 100) / p;
      co.innerHTML = tg ? (need <= tg ? t("pf.c.okEval", { d: usd(d), t: usd(tg) }) : t("pf.c.moreEval", { d: usd(d), n: usd(need), m: usd(need - tg) }))
        : t("pf.c.outFunded", { d: usd(d), n: usd(need) });
    });
    const save = async (a, f) => { try { Object.assign(a, await state.store.updateProp(a.id, f)); } catch (e) { fail(e); } redraw(); };
    v.querySelectorAll("[data-sl]").forEach((b) => b.addEventListener("click", () => { ui.sl = b.dataset.sl; redraw(); }));
    [["#pf-cust", "custom"], ["#pf-risk", "risk"], ["#pf-spr", "spread"]].forEach(([sel, k]) => { const el = $(sel, v); if (el) el.addEventListener("change", () => { ui[k] = Math.max(0, +el.value || 0); redraw(); }); });
    [$("#pf-add", v), $("#pf-add2", v)].forEach((b) => b && b.addEventListener("click", () => propModal(null, redraw)));
    v.querySelectorAll(".pf-card").forEach((el) => {
      const a = list.find((x) => x.id === el.dataset.id);
      el.querySelector('[data-pf="bal"]').addEventListener("submit", (e) => { e.preventDefault(); const n = +e.target.bal.value; if (n > 0) save(a, { balance: n }); });
      el.querySelector('[data-pf="win"]').addEventListener("click", () => save(a, { trades_today: (a.trades_today || 0) + 1 }));
      el.querySelector('[data-pf="loss"]').addEventListener("click", () => save(a, { trades_today: (a.trades_today || 0) + 1, losses_today: (a.losses_today || 0) + 1 }));
      el.querySelector('[data-pf="undo"]').addEventListener("click", () => save(a, { trades_today: 0, losses_today: 0 }));
      el.querySelector('[data-pf="menu"]').addEventListener("click", () => propModal(a, redraw));
    });
  }
  // add or manage a prop account
  function propModal(a, after) {
    const editing = !!a, f0 = a || {};
    const preset = editing ? PROP_FIRMS.find((p) => p.firm === f0.firm) || PROP_FIRMS[PROP_FIRMS.length - 1] : PROP_FIRMS[0];
    const num = (name, val, step = "0.5") => `<input class="input" name="${name}" type="number" inputmode="decimal" step="${step}" value="${val}">`;
    openModal(editing ? t("pf.manage") : t("pf.add"), `
      <form class="form-grid form-grid--2" id="pf-form" novalidate>
        <label class="field"><span>${t("pf.f.firm")}</span><select class="input" name="preset">${PROP_FIRMS.map((p) => `<option value="${p.id}" ${p === preset ? "selected" : ""}>${p.firm || t("pf.f.other")}</option>`).join("")}</select></label>
        <label class="field"><span>${t("pf.f.name")}</span><input class="input" name="firm" value="${esc(f0.firm ?? preset.firm)}" required></label>
        <label class="field"><span>${t("pf.f.program")}</span><input class="input" name="program" value="${esc(f0.program ?? preset.program)}"></label>
        <label class="field"><span>${t("pf.f.label")}</span><input class="input" name="label" value="${esc(f0.label || "")}" placeholder="${esc(t("pf.f.label.ph"))}"></label>
        <label class="field"><span>${t("pf.f.size")}</span><select class="input" name="size">${PROP_SIZES.map((n) => `<option value="${n}" ${+(f0.size || (preset.micro ? 50000 : 25000)) === n ? "selected" : ""}>$${fmt.num(n, 0)}</option>`).join("")}</select></label>
        <label class="field"><span>${t("pf.f.phase")}</span><select class="input" name="phase">${["p1", "p2", "funded"].map((p) => `<option value="${p}" ${(f0.phase || "p1") === p ? "selected" : ""}>${t("pf.phase." + p)}</option>`).join("")}</select></label>
        <label class="field"><span>${t("pf.f.balance")}</span>${num("balance", f0.balance ?? "", "0.01")}<small>${t("pf.f.balance.h")}</small></label>
        <label class="field"><span>${t("pf.f.dayStart")}</span>${num("day_start", f0.day_start ?? "", "0.01")}<small>${t("pf.f.dayStart.h")}</small></label>
        <fieldset class="span-2 pf-addons" ${preset.addons ? "" : "hidden"}><legend>${t("pf.f.addons")}</legend>
          <label class="check"><input type="checkbox" name="no_cons" ${editing && preset.addons && +f0.consistency_pct === 0 ? "checked" : ""}> <span>${t("pf.f.noCons")}</span></label>
          <label class="check"><input type="checkbox" name="no_daily" ${editing && preset.addons && +f0.daily_pct === 0 ? "checked" : ""}> <span>${t("pf.f.noDaily")}</span></label>
          <small class="muted">${t("pf.f.addons.h")}</small></fieldset>
        <details class="span-2 add-more" ${editing ? "" : "open"}><summary>${t("pf.f.rules")}</summary>
          <div class="form-grid form-grid--2" style="margin-top:10px">
            <label class="field"><span>${t("pf.f.t1")}</span>${num("target1_pct", f0.target1_pct ?? preset.t1)}</label>
            <label class="field"><span>${t("pf.f.t2")}</span>${num("target2_pct", f0.target2_pct ?? preset.t2)}</label>
            <label class="field"><span>${t("pf.f.daily")}</span>${num("daily_pct", f0.daily_pct ?? preset.daily)}<small>${t("pf.f.daily.h")}</small></label>
            <label class="field"><span>${t("pf.f.max")}</span>${num("max_pct", f0.max_pct ?? preset.max)}</label>
            <label class="field"><span>${t("pf.f.min")}</span>${num("min_days", f0.min_days ?? preset.min, "1")}</label>
            <label class="field"><span>${t("pf.f.cap")}</span>${num("risk_cap_pct", f0.risk_cap_pct ?? preset.cap)}<small>${t("pf.f.cap.h")}</small></label>
            <label class="field"><span>${t("pf.f.dd")}</span><select class="input" name="dd_mode">${["static", "eod_lock"].map((m) => `<option value="${m}" ${(f0.dd_mode ?? preset.dd ?? "static") === m ? "selected" : ""}>${t("pf.dd." + m)}</option>`).join("")}</select></label>
            <label class="field"><span>${t("pf.f.cons")}</span>${num("consistency_pct", f0.consistency_pct ?? preset.cons ?? 0, "1")}<small>${t("pf.f.cons.h")}</small></label>
            <label class="field"><span>${t("pf.f.market")}</span><select class="input" name="market">${["cfd", "futures"].map((m) => `<option value="${m}" ${(f0.market ?? preset.market ?? "cfd") === m ? "selected" : ""}>${t("pf.mk." + m)}</option>`).join("")}</select></label>
            <label class="field"><span>${t("pf.f.micro")}</span>${num("max_micro", f0.max_micro ?? (preset.micro ? preset.micro[+(f0.size || 50000)] || 0 : 0), "1")}<small>${t("pf.f.micro.h")}</small></label>
          </div>
          <p class="muted" style="font-size:.84rem;margin-top:8px">${t("pf.f.check")}</p></details>
        <p class="lv__err span-2" id="pf-err" hidden></p>
        <div class="span-2 pf-mbtns">
          ${editing ? `<button type="button" class="btn btn--ghost btn--sm" id="pf-next">${t("pf.nextPhase")}</button><button type="button" class="btn btn--quiet btn--sm pf-del" id="pf-del">${t("pf.delete")}</button>` : ""}
          <button class="btn btn--gold" type="submit">${t("pf.save")}</button>
        </div>
      </form>`, (box) => {
      const fm = $("#pf-form", box);
      const pick = () => PROP_FIRMS.find((x) => x.id === fm.preset.value);
      const sizeLimit = () => { const p = pick(); if (p.micro) fm.max_micro.value = p.micro[+fm.size.value] || 0; };
      fm.preset.addEventListener("change", () => {
        const p = pick();
        fm.firm.value = p.firm; fm.program.value = p.program;
        Object.entries({ target1_pct: p.t1, target2_pct: p.t2, daily_pct: p.daily, max_pct: p.max, min_days: p.min, risk_cap_pct: p.cap, dd_mode: p.dd || "static", consistency_pct: p.cons || 0, market: p.market || "cfd", max_micro: 0 }).forEach(([k, val]) => { fm[k].value = val; });
        if (p.micro && !p.micro[+fm.size.value]) fm.size.value = String(Object.keys(p.micro)[0]);
        sizeLimit();
        fm.no_cons.checked = fm.no_daily.checked = false;
        fm.querySelector(".pf-addons").hidden = !p.addons;
      });
      fm.no_cons.addEventListener("change", () => { fm.consistency_pct.value = fm.no_cons.checked ? 0 : pick().cons || 0; });
      fm.no_daily.addEventListener("change", () => { fm.daily_pct.value = fm.no_daily.checked ? 0 : pick().daily; });
      fm.size.addEventListener("change", sizeLimit);
      fm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const size = +fm.size.value, bal = +fm.balance.value || size, err = $("#pf-err", box);
        if (!fm.firm.value.trim()) { err.textContent = t("pf.f.needFirm"); err.hidden = false; return; }
        const rec = { firm: fm.firm.value.trim().slice(0, 60), program: fm.program.value.trim().slice(0, 60), label: fm.label.value.trim().slice(0, 60), size, phase: fm.phase.value,
          target1_pct: +fm.target1_pct.value || 0, target2_pct: +fm.target2_pct.value || 0, daily_pct: fm.daily_pct.value.trim() === "" ? 5 : Math.max(0, +fm.daily_pct.value || 0), max_pct: +fm.max_pct.value || 10,
          min_days: Math.max(0, Math.round(+fm.min_days.value || 0)), risk_cap_pct: +fm.risk_cap_pct.value || 0, balance: bal, day_start: +fm.day_start.value || bal,
          dd_mode: fm.dd_mode.value === "eod_lock" ? "eod_lock" : "static", consistency_pct: Math.max(0, Math.min(100, +fm.consistency_pct.value || 0)),
          market: fm.market.value === "futures" ? "futures" : "cfd", max_micro: Math.max(0, Math.round(+fm.max_micro.value || 0)) };
        try {
          if (editing) await state.store.updateProp(a.id, rec);
          else await state.store.addProp({ ...rec, phase_start: size, day: propDay() });
          closeModal(); toast(t("pf.saved")); after();
        } catch (x) { err.textContent = x.message; err.hidden = false; }
      });
      const nx = $("#pf-next", box);
      if (nx) nx.addEventListener("click", async () => {
        const next = nextPhaseOf(a);
        // a new phase is a fresh account at the starting size
        try { await state.store.updateProp(a.id, { phase: next, phase_start: +a.size, balance: +a.size, day_start: +a.size, losses_today: 0, trades_today: 0 }); closeModal(); toast(t("pf.phase." + next)); after(); } catch (x) { fail(x); }
      });
      const del = $("#pf-del", box);
      if (del) del.addEventListener("click", async () => {
        if (del.dataset.sure !== "1") { del.dataset.sure = "1"; del.textContent = t("pf.deleteSure"); return; }
        try { await state.store.deleteProp(a.id); closeModal(); after(); } catch (x) { fail(x); }
      });
    });
  }

  // ------------------------------------------------------------ IB network
  // IB HQ: the whole network on one screen with a timeline (js/ibhq.js); IBs and the owner only
  function ibhq(v) {
    if (!window.OTMIBHQ) { v.innerHTML = `<p class="empty">${t("hq.empty")}</p>`; return; }
    window.OTMIBHQ.render(v, { t, esc, money, fmtDate: (d) => fmt.date(d), initials, brokerName, list: state.downline || [], store: state.store,
      me: state.me, goNetwork: (q) => { state.netQuery = q; location.hash = "#network"; } });
  }

  function network(v) {
    const me = state.me, list = state.downline || [];
    const owner = me.role === "owner";
    const link = location.href.replace(/app\.html.*$/, "") + "register.html?ref=" + encodeURIComponent(me.referral_code || "");
    const pend = list.filter((u) => u.status === "pending");
    const teamNet = list.reduce((s, u) => s + (+u.net_profit || 0), 0);
    const byId = new Map(list.map((u) => [u.id, u]));
    const upName = (u) => (u.upline_id === me.id ? me.full_name : byId.get(u.upline_id) ? byId.get(u.upline_id).full_name : "");

    // depth-first order so each person sits under their upline
    const kids = new Map();
    list.forEach((u) => { const k = byId.has(u.upline_id) ? u.upline_id : "root"; if (!kids.has(k)) kids.set(k, []); kids.get(k).push(u); });
    const ordered = []; const walk = (k, d) => (kids.get(k) || []).forEach((u) => { ordered.push({ u, d }); walk(u.id, d + 1); });
    walk("root", 0);

    const row = ({ u, d }) => {
      const st = { pending: "badge--warn", approved: "badge--ok", rejected: "badge--bad" }[u.status];
      return `<div class="net-row" data-search="${esc([u.full_name, u.email, u.telegram, u.accounts].join(" ").toLowerCase())}">
        <div class="net-row__who">
          <span class="net-indent">${"<i></i>".repeat(Math.min(d, 6))}</span>
          <span class="avatar">${esc(initials(u.full_name))}</span>
          <div><b>${esc(u.full_name || u.email)} ${u.role !== "member" ? `<span class="badge badge--gold">${t("app.role." + u.role)}</span>` : ""}</b>
          <small>${esc(u.telegram || "")} · ${esc(u.email || "")}</small></div>
        </div>
        <div class="net-row__meta"><span class="badge ${st}">${t("net.status." + u.status)}</span>${u.status === "approved" ? (u.synced ? `<span class="badge badge--ok">${t("net.mt5On")}</span>` : u.role === "ib" ? `<span class="badge badge--warn">${t("net.mt5Off")}</span>` : "") : ""}<span>${esc((u.brokers || "").split(",").filter(Boolean).map(brokerName).join(", "))} ${esc(u.accounts || "")}</span><span>${t("net.joined", { d: fmt.date(u.created_at) })}</span>${(state.teamLinks || []).filter((l) => l.user_id === u.id).map((l) => `<span class="badge ${l.status === "verified" ? "badge--ok" : l.status === "rejected" ? "badge--bad" : "badge--warn"}">${esc(brokerName(l.broker))} ${l.status === "verified" ? "✓" : l.status === "rejected" ? "✗" : "…"} ${esc(l.client_id)}</span>`).join("")}${upName(u) ? `<span>${esc(t("net.under", { name: upName(u) }))}</span>` : ""}</div>
        <div class="net-row__meta">${u.trade_count ? `<span>${u.trade_count} ${t("dash.trades")}</span><b class="${cls(u.net_profit)}">${money(+u.net_profit)}</b><span>${t("net.wr", { v: fmt.num(u.win_rate || 0, 0) })}</span>` : `<span>${t("net.noTrades")}</span>`}</div>
        <div class="net-row__act">
          ${u.status !== "approved" ? `<button class="btn btn--gold btn--sm" data-st="approved" data-id="${u.id}">${t("net.approve")}</button>` : ""}
          ${u.status === "pending" ? `<button class="btn btn--quiet btn--sm" data-st="rejected" data-id="${u.id}">${t("net.reject")}</button>` : ""}
          ${owner && u.status === "approved" ? `<button class="btn btn--ghost btn--sm" data-role="${u.role === "ib" ? "member" : "ib"}" data-id="${u.id}">${t(u.role === "ib" ? "net.makeMember" : "net.makeIb")}</button>` : ""}
        </div>
      </div>`;
    };

    v.innerHTML = `
      <div class="view-head"><h2>${t("app.network")}</h2></div>
      <div class="stack" id="ib-reports"></div>
      <div class="grid grid--2">
        <section class="card">
          <h3>${t("net.upline")}</h3>
          ${state.upline ? `<div class="net-row__who" style="margin-top:14px"><span class="avatar">${esc(initials(state.upline.full_name))}</span><div><b>${esc(state.upline.full_name)}</b><small>${esc(state.upline.telegram || "")}</small></div></div>` : `<p class="muted" style="margin-top:10px">${t("net.upline.none")}</p>`}
          <p class="muted" style="font-size:.86rem;margin-top:14px">${t(owner ? "net.rule.owner" : "net.rule")}</p>
        </section>
        <section class="card kpi--hero">
          <h3>${t("net.code")}</h3>
          <div class="code-box"><span class="code">${esc(me.referral_code || "")}</span><button class="btn btn--ghost btn--sm" type="button" data-copy="${esc(me.referral_code || "")}">${t("app.copy")}</button></div>
          <p class="kpi__lbl" style="margin-top:14px">${t("net.link")}</p>
          <div class="code-box"><span class="code-link">${esc(link)}</span><button class="btn btn--ghost btn--sm" type="button" data-copy="${esc(link)}">${t("app.copy")}</button></div>
        </section>
      </div>
      <div class="kpis" style="grid-template-columns:repeat(2,1fr)">
        <div class="card kpi"><span class="kpi__lbl">${t("net.total")}</span><span class="kpi__val">${list.length}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("net.pending")}</span><span class="kpi__val">${pend.length}</span></div>
        <div class="card kpi"><span class="kpi__lbl">${t("net.ibs")}</span><span class="kpi__val">${list.filter((u) => u.role === "ib").length}</span>${(() => { const ibs = list.filter((u) => u.role === "ib" && u.status === "approved"); return ibs.length ? `<span class="kpi__sub">${t("net.ibMt5", { c: ibs.filter((u) => u.synced).length, n: ibs.length })}</span>` : ""; })()}</div>
        <div class="card kpi"><span class="kpi__lbl">${t("net.net")}</span><span class="kpi__val ${cls(teamNet)}">${money(teamNet)}</span></div>
      </div>
      ${(() => {
        const people = new Map(list.map((u) => [u.id, u]));
        const waiting = (state.teamLinks || []).filter((l) => l.status === "pending" && people.has(l.user_id));
        return waiting.length ? `<section class="card"><h3>${t("bid.review")} <span class="badge badge--warn">${waiting.length}</span></h3><p class="card__sub">${t("bid.review.sub")}</p>
          <ul class="bid-review">${waiting.map((l) => { const u = people.get(l.user_id), b = cfg.BROKERS.find((x) => x.id === l.broker); return `<li>
            <span class="avatar">${esc(initials(u.full_name))}</span>
            <div class="bid-review__who"><b>${esc(u.full_name || u.email)}</b><small>${esc(u.telegram || u.email || "")} · ${fmt.date(l.created_at)}</small></div>
            ${b ? `<img src="${b.logo}" alt="${esc(b.name)}" width="70" height="28">` : ""}
            <code class="bid-code">${esc(l.client_id)}</code>
            <div class="bid-review__act"><button class="btn btn--gold btn--sm" type="button" data-link-st="verified" data-link="${l.id}">✓ ${t("bid.verify")}</button><button class="btn btn--quiet btn--sm" type="button" data-link-st="rejected" data-link="${l.id}">${t("bid.reject")}</button></div>
          </li>`; }).join("")}</ul></section>` : "";
      })()}
      ${pend.length ? `<section class="card"><h3>${t("net.pendingList")} <span class="badge badge--warn">${pend.length}</span></h3>${pend.map((u) => row({ u, d: 0 })).join("")}</section>` : ""}
      <section class="card">
        <h3>${t("net.tree")} <span class="badge">${list.length}</span></h3>
        <input class="input" id="net-q" type="search" style="margin-top:12px" placeholder="${esc(t("net.search"))}" value="${esc(state.netQuery)}">
        <div id="net-list">${ordered.length ? ordered.map(row).join("") : `<p class="empty">${t("net.empty")}</p>`}</div>
      </section>`;
    const kpiGrid = $(".kpis", v); if (matchMedia("(min-width: 900px)").matches) kpiGrid.style.gridTemplateColumns = "repeat(4,1fr)";

    $$("[data-copy]", v).forEach((b) => b.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(b.dataset.copy); toast(t("app.copied")); flashOk(b); } catch { const r = document.createRange(); const el = b.previousElementSibling; if (el) { r.selectNodeContents(el); getSelection().removeAllRanges(); getSelection().addRange(r); } }
    }));
    const q = $("#net-q", v);
    const filter = () => { state.netQuery = q.value; const s = q.value.trim().toLowerCase(); $$("#net-list .net-row", v).forEach((r) => { r.hidden = s && !r.dataset.search.includes(s); }); };
    q.addEventListener("input", filter); filter();
    $$("[data-st]", v).forEach((b) => b.addEventListener("click", async () => {
      b.disabled = true;
      try { await state.store.setMemberStatus(b.dataset.id, b.dataset.st); await reload(["downline"]); render(); } catch (err) { b.disabled = false; fail(err); }
    }));
    $$("[data-link-st]", v).forEach((b) => b.addEventListener("click", async () => {
      b.disabled = true;
      try { await state.store.setLinkStatus(b.dataset.link, b.dataset.linkSt); await reload(["downline"]); toast(t(b.dataset.linkSt === "verified" ? "bid.verified.t" : "bid.rejected.t")); render(); }
      catch (err) { b.disabled = false; fail(err); }
    }));
    $$("[data-role]", v).forEach((b) => b.addEventListener("click", async () => {
      b.disabled = true;
      try { await state.store.setMemberRole(b.dataset.id, b.dataset.role); await reload(["downline"]); render(); } catch (err) { b.disabled = false; fail(err); }
    }));
    // reports from the broker's IB portal (js/ibreports.js)
    if (window.OTMIB) window.OTMIB.render($("#ib-reports", v), {
      store: state.store, links: () => state.teamLinks || [], people: () => new Map((state.downline || []).map((u) => [u.id, u])),
      onConfirm: () => reload(["downline"])
    });
  }

  // ------------------------------------------------------------ profile
  // choose a new password: from the profile page, or straight after opening a reset-password email link
  function passwordModal(recovery) {
    openModal(t(recovery ? "pw.title.reset" : "pw.title"), `
      <form class="form-grid" id="pw-form" novalidate>
        ${recovery ? `<p class="alert alert--gold">${t("pw.reset.lead")}</p>` : ""}
        <label class="field"><span>${t("pw.new")}</span><input class="input" name="pw" type="password" autocomplete="new-password" minlength="8" required><small>${t("auth.password.hint")}</small></label>
        <label class="field"><span>${t("pw.again")}</span><input class="input" name="pw2" type="password" autocomplete="new-password" minlength="8" required></label>
        <p class="alert alert--err" id="pw-err" role="alert" hidden></p>
        <div class="modal__foot"><button class="btn btn--ghost" type="button" data-close>${t(recovery ? "pw.later" : "app.cancel")}</button>
          <button class="btn btn--gold" type="submit">${t("pw.save")}</button></div>
      </form>`, (box) => {
      const f = $("#pw-form", box), err = $("#pw-err", box);
      const say = (k) => { err.textContent = t(k); err.hidden = false; };
      setTimeout(() => f.pw.focus(), 50);
      f.addEventListener("submit", async (e) => {
        e.preventDefault(); err.hidden = true;
        const pw = f.pw.value;
        if (pw.length < 8) return say("pw.err.len");
        if (!/[a-z]/i.test(pw) || !/\d/.test(pw)) return say("auth.err.pwMix");
        if (pw !== f.pw2.value) return say("pw.err.match");
        const btn = f.querySelector('[type="submit"]'); btn.disabled = true;
        try { await state.store.updatePassword(pw); closeModal(); toast(t("pw.done")); }
        catch (x) { btn.disabled = false; say(x.message === "pw-same" ? "pw.err.same" : x.message === "pw-weak" ? "auth.err.pwWeak" : "pw.err.fail"); }
      });
    });
  }

  function profile(v) {
    const m = state.me;
    v.innerHTML = `
      <div class="view-head"><h2>${t("app.profile")}</h2></div>
      ${statusCard()}
      <div class="grid grid--2">
        <section class="card">
          <h3>${t("prof.title")}</h3>
          <form class="form-grid" id="prof" style="margin-top:16px">
            <label class="field"><span>${t("auth.name")}</span><input class="input" name="full_name" value="${esc(m.full_name || "")}" autocomplete="name"></label>
            <label class="field"><span>${t("auth.email")}</span><input class="input" value="${esc(m.email || "")}" disabled></label>
            <label class="field"><span>${t("auth.telegram")}</span><input class="input" name="telegram" value="${esc(m.telegram || "")}" placeholder="@"><small>${t("auth.telegram.hint")}</small></label>
            ${window.OTMFlags ? `<label class="field"><span>${t("lb.country")}</span><select class="input" name="country">${window.OTMFlags.options(m.country || "", I.lang, t("lb.country.none"))}</select><small>${t("prof.country.hint")}</small></label>` : ""}
            <label class="field"><span>${t("prof.lang")}</span><select class="input" name="language"><option value="th" ${I.lang === "th" ? "selected" : ""}>ไทย</option><option value="en" ${I.lang === "en" ? "selected" : ""}>English</option></select></label>
            <button class="btn btn--gold" type="submit" style="justify-self:start">${t("app.save")}</button>
          </form>
          <div class="pw-row"><div><b>${t("pw.label")}</b><small>${t("pw.label.d")}</small></div>
            <button class="btn btn--ghost btn--sm" type="button" id="pw-change">${t("pw.change")}</button></div>
        </section>
        <div class="pcol">
          <section class="card">
            <h3>${t("prof.accounts")} <button class="btn btn--ghost btn--sm" type="button" id="add-acc" ${state.accounts.length >= maxAcc() ? "disabled" : ""}>+ ${t("prof.addAcc")}</button></h3>
            ${state.accounts.length ? `<ul class="pacc">${JORDER.flatMap((bid) => state.accounts.filter((a) => a.broker === bid)).map((a) => { const b = cfg.BROKERS.find((x) => x.id === a.broker); return `<li>
                ${b && b.logo ? `<img src="${b.logo}" alt="${esc(b.name)}" width="64" height="26">` : `<span class="badge">${esc(brokerName(a.broker))}</span>`}
                <div class="pacc__txt"><b>${esc(a.account_number)} <span class="badge">${esc(a.platform || "MT5")}</span>${a.account_type === "demo" ? ` <span class="badge badge--warn">Demo</span>` : ""}</b>
                  <small>${esc(a.server || t("pacc.noServer"))} · ${t("prof.start")} ${money(+a.start_balance || 0, false)}</small></div>
                <button class="btn btn--ghost btn--sm" type="button" data-manage="${a.id}">${t("acc.edit")}</button></li>`; }).join("")}</ul>
              <p class="muted" style="font-size:.8rem;margin:10px 0 0">${t("acc.count", { n: state.accounts.length, m: maxAcc() })} · ${t("pacc.hint")}</p>`
            : `<p class="muted" style="margin-top:12px">${t("prof.noAcc")}</p>`}
          </section>
          <section class="card">
            <h3>${t("conn.title")}</h3><p class="card__sub">${t("bid.sub")}</p>
            <ul class="pconn">${JORDER.map((bid) => {
              const b = cfg.BROKERS.find((x) => x.id === bid); if (!b) return "";
              const l = state.links.find((x) => x.broker === bid);
              const st = !l ? "none" : l.status;
              const line = st === "verified" ? t("bid.id", { id: esc(l.client_id) })
                : st === "pending" ? t("bid.pending.d", { id: esc(l.client_id), d: fmt.date(l.created_at) })
                : st === "rejected" ? t("bid.rejected.d", { id: esc(l.client_id) }) : t("bid.none.d");
              const act = st === "verified" ? `<span class="bid-ok">${t("bid.connected")}</span>`
                : st === "pending" ? `<button class="btn btn--quiet btn--sm" type="button" data-bid="${bid}">${t("acc.edit")}</button>`
                : `<button class="btn btn--gold btn--sm" type="button" data-bid="${bid}">${t("conn.connect")}</button>`;
              return `<li class="pconn__row is-${st}">
                <img src="${b.logo}" alt="${esc(b.name)}" width="84" height="34">
                <div class="pconn__txt"><b>${st === "verified" ? `<span class="bid-tick" aria-hidden="true">✓</span>` : `<i class="pconn__dot" aria-hidden="true"></i>`}${t("bid." + st)}</b><small>${line}</small></div>
                ${act}</li>`;
            }).join("")}</ul>
          </section>
        </div>
      </div>
      ${!state.store.live ? `<section class="card"><h3>${t("prof.demoReset")}</h3><p class="card__sub">${t("prof.demoReset.d")}</p><button class="btn btn--ghost btn--sm" style="margin-top:12px" type="button" id="demo-reset">${t("prof.demoReset")}</button></section>` : ""}
      ${riskNote()}`;
    $("#prof", v).addEventListener("submit", async (e) => {
      e.preventDefault();
      let tg = e.target.telegram.value.trim(); if (tg && !tg.startsWith("@")) tg = "@" + tg;
      try {
        state.me = await state.store.updateProfile({ full_name: e.target.full_name.value.trim(), telegram: tg, language: e.target.language.value, ...(e.target.country ? { country: e.target.country.value || null } : {}) });
        if (e.target.language.value !== I.lang) I.setLang(e.target.language.value); else render();
        toast(t("app.saved"));
      } catch (err) { fail(err); }
    });
    $$("[data-start]", v).forEach((inp) => inp.addEventListener("change", async () => {
      try { await state.store.updateAccount(inp.dataset.start, { start_balance: +inp.value || 0 }); await reload(["accounts"]); toast(t("app.saved")); } catch (err) { fail(err); }
    }));
    $$("[data-del-acc]", v).forEach((b) => b.addEventListener("click", async () => {
      if (!b.dataset.armed) { b.dataset.armed = "1"; b.textContent = t("prof.removeConfirm"); return; }
      b.disabled = true;
      try {
        await state.store.deleteAccount(b.dataset.delAcc);
        if (state.f.account === b.dataset.delAcc) state.f.account = "all";
        await reload(["accounts", "trades"]); toast(t("prof.removed")); render();
      } catch (err) { b.disabled = false; fail(err); }
    }));
    $("#pw-change", v).addEventListener("click", () => passwordModal(false));
    $("#add-acc", v).addEventListener("click", () => addAccountModal());
    $$("[data-manage]", v).forEach((b) => b.addEventListener("click", () => manageAccountModal(b.dataset.manage)));
    $$("[data-sync-connect]", v).forEach((b) => b.addEventListener("click", () => connectModal(state.accounts.find((a) => a.id === b.dataset.syncConnect))));
    $$("[data-sync-now]", v).forEach((b) => b.addEventListener("click", () => runSyncNow([b.dataset.syncNow], b)));
    $$("[data-sync-off]", v).forEach((b) => b.addEventListener("click", async () => {
      if (!b.dataset.armed) { b.dataset.armed = "1"; b.textContent = t("sync.disconnectConfirm"); return; }
      b.disabled = true;
      try { await state.store.syncDisconnect(b.dataset.syncOff); await reload(["accounts"]); toast(t("sync.disconnected")); render(); }
      catch (err) { b.disabled = false; toast(syncErrText(err.message)); }
    }));
    $$("[data-acc-type]", v).forEach((sel) => sel.addEventListener("change", async () => {
      try { await state.store.setAccountType(sel.dataset.accType, sel.value); await reload(["accounts"]); toast(t("prof.typeSaved")); render(); }
      catch (err) { fail(err); }
    }));
    $$("[data-bid]", v).forEach((b) => b.addEventListener("click", () => brokerIdModal(b.dataset.bid)));
    const dr = $("#demo-reset", v);
    if (dr) dr.addEventListener("click", async () => { await state.store.resetDemo(); location.reload(); });
  }

  // ------------------------------------------------------------ boot
  document.addEventListener("DOMContentLoaded", async () => {
    if (window.__deskHost) { document.documentElement.classList.remove("i18n-wait"); return; }   // the portal runs in the scaled inner frame (see app.html)
    if (/[?&]desk=1/.test(location.search)) document.querySelectorAll("[data-top]").forEach((x) => { x.target = "_parent"; });
    I.apply();
    $$("[data-telegram]").forEach((a) => { a.href = cfg.TELEGRAM_URL; a.target = "_blank"; a.rel = "noopener"; });
    $$("[data-lang-toggle]").forEach((b) => b.addEventListener("click", () => I.setLang(I.lang === "th" ? "en" : "th")));
    const themeBtn = $("#theme-btn");
    const themeLabel = () => { if (!themeBtn) return; const k = document.documentElement.classList.contains("light") ? "theme.dark" : "theme.light"; themeBtn.setAttribute("aria-label", t(k)); themeBtn.title = t(k); };
    const themeMeta = () => { const m = document.querySelector('meta[name="theme-color"]'); if (m) m.content = getComputedStyle(document.documentElement).getPropertyValue("--bg").trim() || "#0b0a0b"; };
    if (themeBtn) themeBtn.addEventListener("click", () => {
      const light = document.documentElement.classList.toggle("light");
      try { localStorage.setItem("otm_theme", light ? "light" : "dark"); } catch { /* not kept */ }
      themeLabel(); themeMeta();
      render();                                          // charts read colours when drawn
    });
    themeLabel(); themeMeta();
    applyBg(); setFold(document.documentElement.classList.contains("nav-mini"));
    $("#fold-btn").addEventListener("click", () => setFold(!document.documentElement.classList.contains("nav-mini")));
    railTips(); navGroups(); curveSidebar();
    $("#bg-btn").addEventListener("click", bgModal);
    document.addEventListener("otm:pal", () => { if (state.me) render(); });   // charts read colours when drawn
    document.addEventListener("otm:lang", () => { if (state.me) render(); setFold(document.documentElement.classList.contains("nav-mini")); });
    $("#menu-btn").addEventListener("click", () => setMenu(!$("#sidebar").classList.contains("open")));
    $("#scrim").addEventListener("click", () => setMenu(false));
    $("#nav").addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
    $("#modal").addEventListener("click", (e) => { if (e.target.id === "modal" || e.target.closest("[data-close]")) closeModal(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") { if (!$("#modal").hidden) closeModal(); else setMenu(false); } });
    // keyboard users stay inside an open popup: Tab wraps from the last control to the first and back
    document.addEventListener("keydown", (e) => {
      const m = $("#modal");
      if (e.key !== "Tab" || m.hidden) return;
      const f = [...m.querySelectorAll('a[href], button:not([disabled]), input:not([disabled]):not([type="hidden"]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])')].filter((x) => x.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (!m.contains(document.activeElement)) { e.preventDefault(); first.focus(); }
      else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    $("#view").setAttribute("tabindex", "-1");

    try {
      state.store = watchStore(await window.OTMStore.init());
      state.me = await state.store.getSession();
      if (!state.me) { location.replace("login.html"); return; }
      let saved = null; try { saved = localStorage.getItem("otm_lang"); } catch { /* blocked */ }
      if (state.me.language && !saved) I.setLang(state.me.language);
      await reload(["accounts", "trades", "upline", "downline", "links", "setups", "days", "desk"]);
    } catch (err) {
      $("#view").innerHTML = `<p class="alert alert--err">${esc(t("app.error", { msg: err.message }))}</p>`;
      intro();
      return;
    }
    $("#signout").addEventListener("click", async () => { await state.store.signOut(); (/[?&]desk=1/.test(location.search) ? window.parent : window).location.href = "login.html"; });
    window.addEventListener("hashchange", () => { pillTo(currentRoute(), true); leaveView(() => { state.shown = 25; render(); window.scrollTo(0, 0); }); });
    render();
    intro();
    if (state.store.recovery) setTimeout(() => passwordModal(true), document.documentElement.classList.contains("intro") ? 1800 : 400);
    else setTimeout(mt5Nudge, document.documentElement.classList.contains("intro") ? 1800 : 600);
  });
})();
