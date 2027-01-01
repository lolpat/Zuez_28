// Partner indicator cards (affiliate links). Used by the home page and the portal.
(function (root) {
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const ICON = '<svg viewBox="0 0 24 24" width="26" height="26" class="ic" aria-hidden="true"><path class="ic-a" d="M16.3 6h1.4a0.8 0.8 0 0 1 0.8 0.8v4.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-4.4a0.8 0.8 0 0 1 0.8 -0.8z"/><g class="ic-s" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4v3M7 14v3M12 7v2M12 15v2M17 3v3M17 12v3"/><path d="M6.3 7h1.4a0.8 0.8 0 0 1 0.8 0.8v5.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-5.4a0.8 0.8 0 0 1 0.8 -0.8z"/><path d="M11.3 9h1.4a0.8 0.8 0 0 1 0.8 0.8v4.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-4.4a0.8 0.8 0 0 1 0.8 -0.8z"/><path d="M16.3 6h1.4a0.8 0.8 0 0 1 0.8 0.8v4.4a0.8 0.8 0 0 1 -0.8 0.8h-1.4a0.8 0.8 0 0 1 -0.8 -0.8v-4.4a0.8 0.8 0 0 1 0.8 -0.8z"/><path d="M3.5 20.5h17"/></g></svg>';
  const EXT = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>';
  function cards(t) {
    const list = (root.OTM_CONFIG && root.OTM_CONFIG.INDICATORS) || [];
    return list.map((x) => {
      const ready = x.url && /^https:\/\//.test(x.url);
      return `<article class="ind-card">
        <div class="ind-card__head"><span class="ind-card__ic">${ICON}</span>
          <div><h3>${esc(x.name)}</h3><p class="ind-card__by">${t("ind.by", { n: esc(x.by) })}</p></div>
          ${x.platforms ? `<span class="ind-card__plat">${esc(x.platforms)}</span>` : ""}</div>
        <p class="ind-card__desc">${t("ind." + x.id + ".desc")}</p>
        <ul class="ind-card__pts"><li>${t("ind.pt.own")}</li><li>${t("ind.pt.whop")}</li></ul>
        ${ready ? `<a class="btn btn--gold ind-card__go" href="${esc(x.url)}" target="_blank" rel="sponsored noopener">${t("ind.go")} ${EXT}</a>`
                : `<button class="btn btn--ghost ind-card__go" type="button" disabled>${t("ind.soon")}</button>`}
        <p class="ind-card__note">${t("ind.note", { n: esc(x.by) })}</p>
      </article>`;
    }).join("");
  }
  root.OTMIndicators = { cards, has: () => !!((root.OTM_CONFIG && root.OTM_CONFIG.INDICATORS) || []).length };
})(window);
