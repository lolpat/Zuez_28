// Public pages: landing, log in, register.
(function () {
  const { t, apply, setLang } = window.OTMI18n;
  const cfg = window.OTM_CONFIG;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  // gold gradient the duotone icons fill with (one copy per page)
  if (!document.getElementById("otm-ic-g")) document.body.insertAdjacentHTML("afterbegin", '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs><linearGradient id="otm-ic-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--accent-hi)"/><stop offset=".55" style="stop-color:var(--accent)"/><stop offset="1" style="stop-color:var(--gold-deep)"/></linearGradient></defs></svg>');

  function common() {
    apply();
    // phones: the background stops turning while the page is being scrolled, so scrolling gets the whole frame budget
    if (matchMedia("(hover: none), (pointer: coarse)").matches) {
      let still = 0;
      addEventListener("scroll", () => { document.documentElement.classList.add("is-scrolling"); clearTimeout(still); still = setTimeout(() => document.documentElement.classList.remove("is-scrolling"), 220); }, { passive: true });
    }
    // phones get the still logo behind the page: the shining one redraws the whole mark every frame
    if (matchMedia("(hover: none), (pointer: coarse)").matches) $$('.orbit__mark[src$="mark-anim.svg"]').forEach((m) => { m.src = "assets/img/mark.svg"; });
    $$("[data-lang-toggle]").forEach((b) => b.addEventListener("click", () => setLang(window.OTMI18n.lang === "th" ? "en" : "th")));
    $$("[data-telegram]").forEach((a) => { a.href = cfg.TELEGRAM_URL; a.target = "_blank"; a.rel = "noopener"; });
    $$("[data-signal]").forEach((a) => { if (cfg.SIGNAL_URL) { a.href = cfg.SIGNAL_URL; a.target = "_blank"; a.rel = "noopener"; } else a.hidden = true; });
    $$("[data-instagram]").forEach((a) => { if (cfg.INSTAGRAM_URL) { a.href = cfg.INSTAGRAM_URL; a.target = "_blank"; a.rel = "noopener"; } else a.hidden = true; });
    $$("[data-tg-handle]").forEach((el) => { if (cfg.TELEGRAM_HANDLE) el.textContent = cfg.TELEGRAM_HANDLE; });
    $$("[data-ig-handle]").forEach((el) => { if (cfg.INSTAGRAM_HANDLE) el.textContent = cfg.INSTAGRAM_HANDLE; });
    $$("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });

    // entrances
    if (!matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
      document.documentElement.classList.add("js-ready");
      const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
      $$(".reveal").forEach((el) => io.observe(el));
    }
  }

  // Home hero: the orbit is a fixed backdrop. It starts in the stage slot between the spread brand
  // name, then settles to the middle of the screen and dims as the page scrolls past the hero.
  function heroStage() {
    const slot = $(".hx-slot"), cos = $(".hero--stage .cosmos");
    if (!slot || !cos) return;
    const still = matchMedia("(prefers-reduced-motion: reduce)");
    let top0 = 0, tk = 0;
    const frame = () => {
      tk = 0;
      const w = slot.offsetWidth || 400, p = Math.min(1, scrollY / (w * 0.75));
      const drift = still.matches ? 0 : ((innerHeight - w) / 2 - top0) * p;
      cos.style.transform = drift ? `translate3d(0, ${drift.toFixed(1)}px, 0)` : "";
      cos.style.opacity = (1 - p * 0.78).toFixed(3);
    };
    const place = () => { top0 = slot.getBoundingClientRect().top + scrollY; cos.style.top = top0 + "px"; frame(); };
    addEventListener("scroll", () => { if (!tk) tk = requestAnimationFrame(frame); }, { passive: true });
    addEventListener("resize", place);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(place);
    place();
  }

  // Network total card (numbers from config, set by the owner); counts up once when it scrolls into view.
  function network() {
    const box = $("[data-network]"), n = cfg.NETWORK;
    const total = n ? (n.members ?? (n.clients || 0) + (n.ibs || 0)) : 0;
    if (!box || !(total > 0)) return;
    const fmt = (v) => Number(v).toLocaleString("en-US"), num = $("[data-net-total]", box);
    const sub = () => {
      $("[data-net-sub]", box).textContent = n.clients ? t("net.sub", { c: fmt(n.clients), i: fmt(n.ibs || 0) })
        : n.ibs ? t("net.subIb", { i: fmt(n.ibs) }) : "";
    };
    box.hidden = false; sub(); document.addEventListener("otm:lang", sub);
    $$("[data-net-fallback]").forEach((el) => { el.hidden = true; });   // the count takes the place of the "IB members only" line
    num.textContent = fmt(total);
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const run = () => {
      // an empty animation is the clock, so the count follows the page's own animation timing
      const D = 1400, clock = num.animate ? num.animate([], { duration: D }) : null, t0 = performance.now();
      const step = () => {
        const ms = clock ? clock.currentTime : performance.now() - t0;
        const p = Math.min(1, Math.max(0, (ms == null ? D : ms) / D)), e = 1 - Math.pow(1 - p, 3);
        num.textContent = fmt(Math.round(total * e)); if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); run(); } });
      io.observe(box);
    } else run();
  }

  // Telegram member counts: the real count read by the bot (public.group_members), else the dated fallback.
  function members() {
    const c = cfg.COMMUNITY; if (!c) return;
    const n = { vip: c.FALLBACK?.vip ?? null, free: c.FALLBACK?.free ?? null };
    const draw = () => $$("[data-members]").forEach((el) => {
      const v = n[el.dataset.members];
      el.hidden = !(v > 0);
      if (v > 0) $("[data-members-text]", el).textContent = t("members." + el.dataset.members, { n: Number(v).toLocaleString("en-US") });
    });
    draw(); document.addEventListener("otm:lang", draw);
    if (!cfg.SUPABASE_URL || !cfg.SUPABASE_ANON_KEY) return;
    fetch(`${cfg.SUPABASE_URL}/rest/v1/group_members?select=chat_id,members`, { headers: { apikey: cfg.SUPABASE_ANON_KEY, Authorization: `Bearer ${cfg.SUPABASE_ANON_KEY}` } })
      .then((r) => (r.ok ? r.json() : [])).then((rows) => {
        for (const r of rows) { if (r.chat_id === c.VIP_CHAT) n.vip = r.members; if (c.FREE_CHAT && r.chat_id === c.FREE_CHAT) n.free = r.members; }
        draw();
      }).catch(() => {});
  }

  // ------------------------------------------------------------ landing
  const usd = (n) => "$" + Number(n).toLocaleString("en-US");
  function bonusBox(x) {
    if (!x || (!x.first && !x.next)) return "";
    const cell = (key, pct, sub) => pct ? `<div class="bonus__cell">
        <span class="bonus__lbl" data-i18n="${key}"></span>
        <b class="bonus__pct">${pct}%</b>
        ${sub || ""}
      </div>` : "";
    // the small lines are always there (blank when a broker has no limit), so all three boxes line up
    const firstSub = x.firstMax ? `<small><span data-i18n="bonus.upto"></span> ${usd(x.firstMax)}</small>` : `<small aria-hidden="true">&nbsp;</small>`;
    return `<div class="bonus">
      <p class="bonus__kicker" data-i18n="bonus.kicker"></p>
      <div class="bonus__row">${cell("bonus.first", x.first, firstSub)}${cell("bonus.next", x.next, `<small aria-hidden="true">&nbsp;</small>`)}</div>
      <p class="bonus__cap">${x.cap ? `<span data-i18n="bonus.cap"></span> ${usd(x.cap)}` : `<span data-i18n="bonus.noCap"></span>`}</p>
    </div>`;
  }
  // partner indicators (affiliate cards)
  function indicators() {
    const sec = $("#indicators-sec"), box = $("#indicators");
    if (!sec || !box || !window.OTMIndicators || !window.OTMIndicators.has()) return;
    const draw = () => { box.innerHTML = window.OTMIndicators.cards(t); };
    sec.hidden = false; draw(); document.addEventListener("otm:lang", draw);
  }
  // broker panel: pick a broker at the top, see its bonus, code, link and what a deposit turns into
  function brokerPanel() {
    const box = $("#brokers");
    if (!box || !cfg.BROKERS.length) return;
    let cur = cfg.BROKERS[0].id;
    const shield = `<svg class="calc__icon" viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7.5 3v5.6c0 4.6-3.2 8.3-7.5 9.4-4.3-1.1-7.5-4.8-7.5-9.4V6z"/><path d="M8.6 12.2l2.4 2.4 4.5-4.8"/></svg>`;
    const ext = `<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>`;
    const draw = (focus) => {
      const b = cfg.BROKERS.find((o) => o.id === cur), x = b.bonus || {}, ready = b.url && b.url !== "#";
      const tiles = x.first ? [300, 500, 1000].map((d) => {
        const bonus = Math.min(d * x.first / 100, x.firstMax || Infinity);
        return `<div class="calc__tile">
            <span class="calc__dep">${usd(d)} <i aria-hidden="true">→</i></span>
            <b class="calc__bal">+${usd(bonus)}</b>
            <small data-i18n="calc.creditOnly"></small>
          </div>`;
      }).join("") : "";
      box.innerHTML = `
        <div class="bx-tabs" role="tablist" data-i18n-aria="calc.pick">
          ${cfg.BROKERS.map((o) => `<button type="button" role="tab" class="bx-tab" aria-selected="${o.id === cur}" data-b="${o.id}">
            ${o.logo ? `<img src="${o.logo}" alt="${o.name}" width="150" height="60">` : `<span class="bx-tab__name">${o.name}</span>`}
            ${o.bonus && o.bonus.first ? `<em>${o.bonus.first}%</em>` : ""}</button>`).join("")}
        </div>
        <div class="bx-body" role="tabpanel">
          <div class="bx-left">
            ${bonusBox(b.bonus)}
            ${b.code ? `<div class="broker__code"><span class="broker__codelbl" data-i18n="brokers.code"></span><b class="code0">${b.code}</b>
              <button class="btn btn--quiet btn--sm" type="button" data-copy="${b.code}" data-i18n="app.copy"></button></div>` : ""}
            ${ready ? `<a class="btn btn--gold bx-cta" href="${b.url}" target="_blank" rel="noopener sponsored">${x.first ? t("calc.cta", { name: b.name, pct: x.first }) : t("brokers.open")} ${ext}</a>`
                    : `<span class="badge" data-i18n="brokers.soon"></span>`}
          </div>
          <div class="bx-right">
            <div class="calc__head">${shield}<h3 data-i18n="calc.title"></h3></div>
            ${x.first ? `<p class="calc__lead">${t("calc.lead", { name: b.name, pct: x.first })}${x.firstMax ? " " + t("calc.max", { max: usd(x.firstMax) }) : ""}</p>` : ""}
            <ol class="calc__steps"><li data-i18n="calc.s1"></li><li data-i18n="calc.s2"></li><li data-i18n="calc.s3"></li></ol>
            ${tiles ? `<div class="calc__tiles">${tiles}</div>` : ""}
          </div>
        </div>`;
      apply(box);
      box.querySelectorAll("[data-b]").forEach((btn) => btn.addEventListener("click", () => { cur = btn.dataset.b; draw(true); }));
      box.querySelectorAll("[data-copy]").forEach((btn) => btn.addEventListener("click", async () => {
        try { await navigator.clipboard.writeText(btn.dataset.copy); } catch { const el = btn.previousElementSibling, r = document.createRange(); r.selectNodeContents(el); getSelection().removeAllRanges(); getSelection().addRange(r); return; }
        btn.textContent = t("app.copied");
        setTimeout(() => { btn.textContent = t("app.copy"); }, 1600);
      }));
      if (focus) box.querySelector(`[data-b="${cur}"]`).focus();
    };
    draw();
    document.addEventListener("otm:lang", () => draw());
  }
  // Tagline: each word (a phrase in Thai) lights up in reading order as the section crosses the screen.
  // One passive scroll listener, throttled to a frame; reduced motion shows the full text at once.
  function tagline() {
    const el = $("[data-tagline]");
    if (!el) return;
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let words = [], ticking = false;
    const split = () => {
      // spaces split English words; Thai has no spaces, so its copy marks phrase breaks with U+200B
      const txt = window.OTMI18n.t(el.dataset.tagline).trim();
      el.setAttribute("aria-label", txt.replace(/​/g, ""));
      const esc = (w) => w.replace(/[<&]/g, (c) => (c === "<" ? "&lt;" : "&amp;"));
      el.innerHTML = txt.split(/(\s+|​)/).map((w, i) => (i % 2 ? w : `<span class="tw" aria-hidden="true">${esc(w)}</span>`)).join("");
      words = [...el.querySelectorAll(".tw")];
      paint();
    };
    const paint = () => {
      ticking = false;
      if (still) { words.forEach((w) => w.classList.add("on")); return; }
      const r = el.getBoundingClientRect(), vh = innerHeight;
      // 0 when the text's top reaches 85% of the screen, 1 when its bottom reaches 45%
      const p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (vh * 0.4 + r.height)));
      const lit = Math.round(p * words.length);
      words.forEach((w, i) => w.classList.toggle("on", i < lit));
    };
    split();
    document.addEventListener("otm:lang", split);
    if (!still) addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(paint); } }, { passive: true });
  }

  // the endless wins marquee, and any clip playing in it, pause while the section is off screen
  function pauseOffscreen() {
    if (!("IntersectionObserver" in window)) return;
    const io = new IntersectionObserver((es) => es.forEach((e) => {
      e.target.classList.toggle("is-offscreen", !e.isIntersecting);
      e.target.querySelectorAll("video[autoplay]").forEach((v) => { if (e.isIntersecting) v.play().catch(() => {}); else v.pause(); });
    }), { rootMargin: "100px 0px" });
    $$(".wins-sec").forEach((el) => io.observe(el));
  }

  function landing() {
    pauseOffscreen();
    brokerPanel();
    indicators();
    network(); heroStage();
    members();
    tagline();
    if (window.OTMWins) window.OTMWins.marquee($("[data-wins]"));
    if (window.OTMSignals) window.OTMSignals.render($("[data-signals]"), { public: true });
    // sample journal card: a made-up month and equity line (labelled as samples on the card)
    const cal = $("#jx-cal"), eq = $("#jx-eq");
    if (cal) {
      let seed = 41; const rnd = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
      // each weekday gets a day number, a profit or loss in dollars and a trade count, like the real calendar
      const days = []; let net = 0, nTr = 0, nWin = 0;
      for (let i = 0; i < 35; i++) {
        const day = i + 1 <= 31 ? i + 1 : 0;
        if (!day || i % 7 > 4) { days.push({ day }); continue; }
        const up = rnd() < 0.72, amt = Math.round(up ? 18 + rnd() * 160 : -(12 + rnd() * 95)), n = 1 + Math.floor(rnd() * 5);
        const a = Math.min(0.42, 0.1 + Math.abs(amt) / 520);
        net += amt; nTr += n; if (up) nWin++;
        days.push({ day, amt, n, a });
      }
      const usd = (v) => (v > 0 ? "+" : v < 0 ? "−" : "") + "$" + Math.abs(v).toLocaleString("en-US");
      const drawCal = () => {
        const head = `<div class="jx-cal__sum"><b class="${net >= 0 ? "up" : "dn"}">${usd(net)}</b><span>${t("jx.calSum", { n: nTr, d: days.filter((x) => x.amt).length, g: nWin })}</span></div>`;
        cal.innerHTML = head + t("jx.days").split(",").map((d) => `<small>${d}</small>`).join("") + days.map((x) => {
          if (!x.day) return "<i></i>";
          if (x.amt == null) return `<i><span class="jx-d">${x.day}</span></i>`;
          return `<i class="${x.amt > 0 ? "g" : "r"}" style="--a:${x.a.toFixed(2)}"><span class="jx-d">${x.day}</span><b>${usd(x.amt)}</b><em>${t("jx.calTr", { n: x.n })}</em></i>`;
        }).join("");
      };
      drawCal(); document.addEventListener("otm:lang", drawCal);
      if (eq) {
        const N = 70, pts = []; let v = 10;
        for (let i = 0; i < N; i++) { v += 0.55 + Math.sin(i / 5) * 0.5 + (i > 28 && i < 40 ? -1.1 : 0) + (rnd() - 0.5) * 2.2; pts.push(v); }
        const lo = Math.min(...pts), hi = Math.max(...pts), Wd = 400, H = 130;
        const X = (i) => (i / (N - 1)) * (Wd - 8), Y = (y) => 8 + (1 - (y - lo) / (hi - lo)) * (H - 16);
        const d = pts.map((y, i) => `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(y).toFixed(1)}`).join("");
        eq.innerHTML = `<svg viewBox="0 0 ${Wd} ${H}"><defs><linearGradient id="jxg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--accent)" stop-opacity=".35"/><stop offset="1" style="stop-color:var(--accent)" stop-opacity="0"/></linearGradient></defs>
          <path d="${d}L${X(N - 1).toFixed(1)},${H}L0,${H}Z" fill="url(#jxg)"/><path d="${d}" fill="none" style="stroke:var(--accent)" stroke-width="2"/>
          <circle cx="${X(N - 1).toFixed(1)}" cy="${Y(pts[N - 1]).toFixed(1)}" r="4" style="fill:var(--accent-hi)"/></svg>`;
      }
    }
  }

  // ------------------------------------------------------------ auth
  function setError(form, msg) {
    const box = $(".form-msg", form);
    box.hidden = !msg; box.className = "alert alert--err form-msg"; box.textContent = msg || "";
  }
  function setOk(form, msg) {
    const box = $(".form-msg", form);
    box.hidden = false; box.className = "alert alert--ok form-msg"; box.textContent = msg;
  }
  // Say what's wrong right under the field, in words, not only with a red border.
  function fieldErr(el, msg) {
    const lab = el.closest("label") || el.parentElement;
    let box = lab.querySelector(".field-err");
    if (!box) {
      box = document.createElement("small"); box.className = "field-err"; box.id = `err-${el.name}`;
      box.setAttribute("aria-live", "polite"); lab.appendChild(box);
      el.addEventListener("input", () => { if (el.getAttribute("aria-invalid") === "true") fieldErr(el, ""); });
    }
    box.textContent = msg || ""; box.hidden = !msg;
    el.setAttribute("aria-invalid", msg ? "true" : "false");
    if (msg) el.setAttribute("aria-describedby", box.id); else el.removeAttribute("aria-describedby");
  }
  function fieldName(el) {
    const s = (el.closest("label")?.querySelector("span")?.textContent || el.name).trim();
    // "Full name" -> "full name", but keep "MT4/MT5 account number" and "Telegram username" as they are
    return window.OTMI18n.lang === "en" && /^[A-Z][a-z]/.test(s) && !/^Telegram/.test(s) ? s[0].toLowerCase() + s.slice(1) : s;
  }
  const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function require(form, names) {
    let first = null;
    names.forEach((n) => {
      const el = form.elements[n], v = String(el.value || "").trim();
      let msg = "";
      if (!v) msg = t("auth.err.fieldEmpty", { f: fieldName(el) });
      else if (el.type === "email" && !EMAIL.test(v)) msg = t("auth.err.email");
      fieldErr(el, msg);
      if (msg && !first) first = el;
    });
    if (first) first.focus();
    return !first;
  }
  const errText = (e) => e.message === "bad-login" ? t("auth.err.login") : e.message === "email-taken" ? t("auth.err.taken")
    : /weak|password should/i.test(e.message || "") ? t("auth.err.pwWeak") : t("auth.err.generic", { msg: e.message });

  async function authPages(store) {
    const demo = $("#demo-box");
    if (demo) {
      demo.hidden = store.live;
      $$("[data-demo]", demo).forEach((b) => b.addEventListener("click", async () => {
        await store.demoSignIn(b.dataset.demo);
        location.href = "app.html";
      }));
    }
    if (await store.getSession()) { if ($("#login-form") || $("#register-form")) location.replace("app.html"); }

    const login = $("#login-form");
    if (login) {
      login.addEventListener("submit", async (e) => {
        e.preventDefault(); setError(login, "");
        if (!require(login, ["email", "password"])) return setError(login, t("auth.err.someEmpty"));
        const btn = $("button[type=submit]", login); btn.disabled = true;
        try { await store.signIn(login.email.value.trim(), login.password.value); location.href = "app.html"; }
        catch (err) { setError(login, errText(err)); btn.disabled = false; }
      });
      $("#forgot").addEventListener("click", async () => {
        if (!require(login, ["email"])) return setError(login, "");
        try { await store.resetPassword(login.email.value.trim()); setOk(login, t("auth.sent")); }
        catch (err) { setError(login, errText(err)); }
      });
    }

    const reg = $("#register-form");
    if (reg) {
      const ref = new URLSearchParams(location.search).get("ref");
      if (ref) reg.referral_code.value = ref.toUpperCase();
      $("#broker-pick", reg).innerHTML = cfg.BROKERS.map((b) => `<label class="broker-opt">
          <input type="radio" name="broker" value="${b.id}">
          ${b.logo ? `<img src="${b.logo}" alt="${b.name}" width="150" height="60">` : `<span>${b.name}</span>`}
        </label>`).join("");
      $("#broker-pick", reg).addEventListener("change", () => { $("#broker-pick", reg).setAttribute("aria-invalid", "false"); setError(reg, ""); });
      apply(reg);
      reg.addEventListener("submit", async (e) => {
        e.preventDefault(); setError(reg, "");
        if (!require(reg, ["full_name", "email", "telegram"])) return setError(reg, t("auth.err.someEmpty"));
        const pick = $("#broker-pick", reg);
        pick.setAttribute("aria-invalid", reg.broker.value ? "false" : "true");
        if (!reg.broker.value) { pick.querySelector("input").focus(); return setError(reg, t("auth.err.broker")); }
        if (!require(reg, ["client_id", "password"])) return setError(reg, t("auth.err.someEmpty"));
        if (!/^[A-Za-z0-9-]{3,40}$/.test(reg.client_id.value.trim())) { fieldErr(reg.client_id, t("auth.err.uid")); reg.client_id.focus(); return setError(reg, ""); }
        if (reg.password.value.length < 8) { fieldErr(reg.password, t("auth.err.pwLen", { n: reg.password.value.length })); reg.password.focus(); return setError(reg, ""); }
        // Supabase requires letters and digits: say so here instead of after the round trip
        if (!/[a-z]/i.test(reg.password.value) || !/\d/.test(reg.password.value)) { fieldErr(reg.password, t("auth.err.pwMix")); reg.password.focus(); return setError(reg, ""); }
        if (!reg.agree.checked) return setError(reg, t("auth.err.agree"));
        const btn = $("button[type=submit]", reg); btn.disabled = true;
        let tg = reg.telegram.value.trim(); if (tg && !tg.startsWith("@")) tg = "@" + tg;
        try {
          const r = await store.signUp({
            full_name: reg.full_name.value.trim(), email: reg.email.value.trim(), password: reg.password.value,
            telegram: tg, broker: reg.broker.value,
            client_id: reg.client_id.value.trim().toUpperCase(), referral_code: reg.referral_code.value.trim().toUpperCase(),
            language: window.OTMI18n.lang
          });
          if (r.needsConfirm) { setOk(reg, t("auth.confirm")); btn.disabled = false; }
          else location.href = "app.html";
        } catch (err) { setError(reg, errText(err)); btn.disabled = false; }
      });
    }
  }

  document.addEventListener("DOMContentLoaded", async () => {
    if (window.__deskHost) return;   // phones in a preview frame: the page runs in the inner frame
    landing();
    common();
    if ($("#login-form") || $("#register-form")) {
      const store = await window.OTMStore.init();
      authPages(store);
    }
  });
})();
