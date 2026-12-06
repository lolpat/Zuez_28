// Site colour themes. A visitor picks one from any [data-pal-btn] button; the choice is kept per
// browser and applied before paint by the one-line script in each page's <head> (html[data-pal]).
// The colours themselves live in css/style.css under "colour themes".
(function (root) {
  const KEY = "otm_pal";
  const PALS = [
    { id: "otm", name: "Order The Market", sw: ["#5a0217", "#8a0b24", "#e52150", "#a8832c", "#dcb84a", "#f6e4a6"] },
    { id: "emerald", name: "Midnight Emerald", sw: ["#071d16", "#0e3b2e", "#174d38", "#2e7d5b", "#5ebe97", "#d6f7e8"] },
    { id: "arctic", name: "Arctic Ice", sw: ["#0b2a3d", "#104e6f", "#1e7ea0", "#4db6d6", "#a9e4f7", "#e6f8ff"] },
    { id: "rose", name: "Dusty Rose", sw: ["#381a27", "#6e2d40", "#98546d", "#c27c92", "#e7a9ba", "#f7e4e9"] },
    { id: "teal", name: "Teal Ocean", sw: ["#062c30", "#0b6b6e", "#0fa3a8", "#2ed4c7", "#82ece4", "#d9faf6"] }
  ];
  const html = document.documentElement;
  const t = (k) => (root.OTMI18n ? root.OTMI18n.t(k) : k);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const current = () => html.getAttribute("data-pal") || "otm";

  function themeMeta() {
    const m = document.querySelector('meta[name="theme-color"]');
    if (m) m.content = getComputedStyle(html).getPropertyValue("--bg").trim() || m.content;
  }
  function set(id, keep = true) {
    if (!PALS.some((p) => p.id === id)) id = "otm";
    if (id === "otm") html.removeAttribute("data-pal"); else html.setAttribute("data-pal", id);
    if (keep) { try { localStorage.setItem(KEY, id); } catch { /* not kept */ } }
    themeMeta();
    document.querySelectorAll(".palp__o").forEach((b) => b.setAttribute("aria-checked", String(b.dataset.pal === id)));
    document.dispatchEvent(new CustomEvent("otm:pal", { detail: id }));
  }

  // ---- the picker: a small panel under the button (a sheet from the bottom on phones)
  let panel = null, opener = null;
  const stack = (sw) => `<span class="palp__stack" aria-hidden="true">${sw.map((c) => `<i style="background:${c}"></i>`).join("")}</span>`;
  function build() {
    panel = document.createElement("div");
    panel.className = "palp"; panel.setAttribute("role", "dialog"); panel.setAttribute("aria-modal", "false");
    panel.setAttribute("aria-labelledby", "palp-t");
    panel.innerHTML = `<div class="palp__head"><b id="palp-t">${esc(t("pal.title"))}</b><small>${esc(t("pal.note"))}</small></div>
      <div class="palp__list" role="radiogroup" aria-labelledby="palp-t">${PALS.map((p) => `
        <button type="button" class="palp__o" role="radio" data-pal="${p.id}" aria-checked="${p.id === current()}">
          ${stack(p.sw)}<span class="palp__n"><b>${esc(p.name)}</b><small>${esc(t("pal." + p.id))}</small></span><i class="palp__ok" aria-hidden="true"></i></button>`).join("")}</div>`;
    panel.querySelectorAll(".palp__o").forEach((b) => b.addEventListener("click", () => set(b.dataset.pal)));
    document.body.appendChild(panel);
  }
  function place() {
    if (!panel || !opener) return;
    if (innerWidth <= 560) { panel.style.left = panel.style.top = ""; return; }   // the sheet sits at the bottom
    const r = opener.getBoundingClientRect(), w = panel.offsetWidth;
    panel.style.left = Math.max(12, Math.min(innerWidth - w - 12, r.right - w)) + "px";
    panel.style.top = r.bottom + 10 + "px";
  }
  function open(btn) {
    if (panel) panel.remove();
    opener = btn; build(); place();
    requestAnimationFrame(() => panel.classList.add("is-open"));
    btn.setAttribute("aria-expanded", "true");
    const on = panel.querySelector('.palp__o[aria-checked="true"]'); if (on) on.focus({ preventScroll: true });
  }
  function close(focusBack) {
    if (!panel) return;
    const p = panel; panel = null; p.classList.remove("is-open"); setTimeout(() => p.remove(), 200);
    if (opener) { opener.setAttribute("aria-expanded", "false"); if (focusBack) opener.focus({ preventScroll: true }); }
  }
  function wire() {
    document.querySelectorAll("[data-pal-btn]").forEach((b) => {
      if (b.dataset.palWired) return; b.dataset.palWired = "1";
      b.setAttribute("aria-haspopup", "dialog"); b.setAttribute("aria-expanded", "false");
      b.addEventListener("click", (e) => { e.stopPropagation(); panel && opener === b ? close() : open(b); });
    });
    label();
  }
  function label() {
    document.querySelectorAll("[data-pal-btn]").forEach((b) => { b.setAttribute("aria-label", t("pal.btn")); b.title = t("pal.btn"); });
  }
  document.addEventListener("click", (e) => { if (panel && !panel.contains(e.target)) close(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && panel) close(true); });
  addEventListener("resize", place);
  addEventListener("scroll", () => { if (panel && innerWidth > 560) close(); }, { passive: true });
  document.addEventListener("otm:lang", () => { label(); if (panel) { const b = opener; close(); open(b); } });
  // another tab (or the portal's inner frame) changed it
  addEventListener("storage", (e) => { if (e.key === KEY) set(e.newValue || "otm", false); });

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", () => { wire(); themeMeta(); });
  else { wire(); themeMeta(); }
  root.OTMPalette = { set, list: PALS, current, wire };
})(window);
