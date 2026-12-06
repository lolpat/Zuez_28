// Small hand-made SVG charts in the brand colours. No chart library needed.
(function (root) {
  const NS = "http://www.w3.org/2000/svg";
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let gid = 0;

  // gold crescent gauge for a 0-100 score (the site's signature arc)
  function gauge(score, label) {
    const r = 70, cx = 90, cy = 90, a0 = Math.PI * 0.8, a1 = Math.PI * 2.2;
    const pt = (a) => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
    const arc = (from, to) => { const [x0, y0] = pt(from), [x1, y1] = pt(to); return `M${x0.toFixed(2)},${y0.toFixed(2)} A${r},${r} 0 ${to - from > Math.PI ? 1 : 0} 1 ${x1.toFixed(2)},${y1.toFixed(2)}`; };
    const v = Math.max(0, Math.min(100, score));
    const id = "g" + ++gid;
    return `<svg class="gauge" viewBox="0 0 180 160" role="img" aria-label="${esc(label)} ${v}">
      <defs><linearGradient id="${id}" x1="0" y1="1" x2="1" y2="0"><stop offset="0" style="stop-color:var(--accent-2)"/><stop offset=".55" style="stop-color:var(--accent-hi)"/><stop offset="1" style="stop-color:var(--gold-deep)"/></linearGradient></defs>
      <path d="${arc(a0, a1)}" fill="none" stroke="var(--line)" stroke-width="10" stroke-linecap="round"/>
      ${v > 0 ? `<path class="gauge__val" pathLength="1" d="${arc(a0, a0 + (a1 - a0) * (v / 100))}" fill="none" stroke="url(#${id})" stroke-width="10" stroke-linecap="round"/>` : ""}
      <text x="90" y="98" text-anchor="middle" class="gauge__num">${v}</text>
      <text x="90" y="122" text-anchor="middle" class="gauge__lbl">/ 100</text>
    </svg>`;
  }

  // six-axis radar
  function radar(parts, labels) {
    const keys = Object.keys(parts), n = keys.length, cx = 150, cy = 118, R = 82;
    const pt = (i, v) => { const a = -Math.PI / 2 + (i / n) * Math.PI * 2; return [cx + R * (v / 100) * Math.cos(a), cy + R * (v / 100) * Math.sin(a)]; };
    const ring = (v) => keys.map((_, i) => pt(i, v).map((x) => x.toFixed(1)).join(",")).join(" ");
    const shape = keys.map((k, i) => pt(i, Math.max(4, parts[k])).map((x) => x.toFixed(1)).join(",")).join(" ");
    const lbl = keys.map((k, i) => {
      const [x, y] = pt(i, 122);
      const anchor = Math.abs(x - cx) < 8 ? "middle" : x > cx ? "start" : "end";
      return `<text x="${x.toFixed(1)}" y="${(y + 4).toFixed(1)}" text-anchor="${anchor}" class="radar__lbl">${esc(labels[k])} <tspan class="radar__v">${Math.round(parts[k])}</tspan></text>`;
    }).join("");
    return `<svg class="radar" viewBox="-104 -6 508 248" role="img" aria-label="radar">
      ${[25, 50, 75, 100].map((v) => `<polygon points="${ring(v)}" fill="none" stroke="var(--line)" stroke-width="1"/>`).join("")}
      ${keys.map((_, i) => { const [x, y] = pt(i, 100); return `<line x1="${cx}" y1="${cy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}" stroke="var(--line)"/>`; }).join("")}
      <polygon points="${shape}" style="fill:rgba(var(--accent-rgb),.2)" style="stroke:var(--accent)" stroke-width="2" stroke-linejoin="round"/>
      ${lbl}
    </svg>`;
  }

  // line + area chart. points: [{x: Date|string, y: number}]
  function line(points, opts = {}) {
    const W = opts.w || 900, H = opts.h || 280, P = { l: 84, r: 14, t: 14, b: 28 };
    if (points.length < 2) points = points.length ? [{ x: points[0].x, y: 0 }, points[0]] : [{ x: Date.now(), y: 0 }, { x: Date.now(), y: 0 }];
    const ys = points.map((p) => p.y);
    let min = Math.min(0, ...ys), max = Math.max(0, ...ys);
    if (opts.fit) { const lo = Math.min(...ys), hi = Math.max(...ys), pad = (hi - lo) * 0.12 || Math.abs(hi) * 0.02 || 1; min = lo - pad; max = hi + pad; }
    const span = max - min || 1;
    const X = (i) => P.l + (i / (points.length - 1)) * (W - P.l - P.r);
    const Y = (v) => P.t + (1 - (v - min) / span) * (H - P.t - P.b);
    const d = points.map((p, i) => `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(p.y).toFixed(1)}`).join("");
    const floor = opts.fit ? min : Math.max(min, 0);
    const area = `${d}L${X(points.length - 1).toFixed(1)},${Y(floor).toFixed(1)}L${X(0).toFixed(1)},${Y(floor).toFixed(1)}Z`;
    const id = "l" + ++gid;
    const ticks = [max, (max + min) / 2, min].map((v) => `<text x="${P.l - 8}" y="${(Y(v) + 4).toFixed(1)}" text-anchor="end" class="axis">${esc(opts.fmt ? opts.fmt(v) : v.toFixed(0))}</text><line x1="${P.l}" x2="${W - P.r}" y1="${Y(v).toFixed(1)}" y2="${Y(v).toFixed(1)}" stroke="var(--line)" stroke-dasharray="${v === 0 ? "" : "3 5"}"/>`).join("");
    const dl = (i) => opts.dateFmt ? opts.dateFmt(points[i].x) : "";
    return `<svg class="linechart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(opts.label || "chart")}">
      <defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--accent)" stop-opacity=".32"/><stop offset="1" style="stop-color:var(--accent)" stop-opacity="0"/></linearGradient></defs>
      ${ticks}
      <path d="${area}" fill="url(#${id})"/>
      <path class="line__stroke" pathLength="1" d="${d}" fill="none" style="stroke:var(--accent)" stroke-width="2.5" stroke-linejoin="round"/>
      <text x="${P.l}" y="${H - 6}" class="axis">${esc(dl(0))}</text>
      <text x="${W - P.r}" y="${H - 6}" text-anchor="end" class="axis">${esc(dl(points.length - 1))}</text>
    </svg>`;
  }

  // vertical bars, green up / red down. items: [{label, value, sub}]
  function bars(items, opts = {}) {
    const W = opts.w || 640, H = opts.h || 220;
    const vals = items.map((i) => i.value), max = Math.max(0, ...vals), min = Math.min(0, ...vals), span = max - min || 1;
    const bw = (W - 24) / Math.max(1, items.length);
    const short = (v) => (opts.short ? String(opts.short(v)) : "");
    const lw = (str) => str.length * 7 + 4;   // 12px digits are about 7 units wide
    const crowded = items.some((it) => lw(short(it.value)) > bw);
    const P = { l: 12, r: 12, t: crowded ? 50 : 24, b: 54 };
    const Y = (v) => P.t + (1 - (v - min) / span) * (H - P.t - P.b);
    const zero = Y(0);
    // value labels: each takes the lowest row above (or below) its bar where it touches no other label;
    // if none is free within three rows it is left off and stays in the bar's tooltip
    const placed = [];
    const geo = items.map((it, i) => {
      const x = P.l + i * bw + bw * 0.2, w = bw * 0.6, y = Math.min(Y(it.value), zero), h = Math.max(2, Math.abs(Y(it.value) - zero));
      const txt = short(it.value), cx = x + w / 2, half = lw(txt) / 2;
      let ly = null;
      if (txt) for (let k = 0; k < 3 && ly === null; k++) {
        const ty = it.value >= 0 ? y - 6 - k * 13 : y + h + 13 + k * 13;
        const box = [cx - half, ty - 11, cx + half, ty + 2];
        if (box[1] < 0 || box[3] > H - 32) continue;
        if (!placed.some((q) => box[0] < q[2] && q[0] < box[2] && box[1] < q[3] && q[1] < box[3])) { placed.push(box); ly = ty; }
      }
      return { it, x, w, y, h, txt, cx, ly };
    });
    return `<svg class="barchart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(opts.label || "bars")}">
      <line x1="${P.l}" x2="${W - P.r}" y1="${zero}" y2="${zero}" stroke="var(--line)"/>
      ${geo.map(({ it, x, w, y, h, txt, cx, ly }) => {
        const cls = it.value > 0 ? "bar--up" : it.value < 0 ? "bar--down" : "bar--flat";
        return `<rect class="${cls}" x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="3"><title>${esc(it.label)}: ${esc(opts.fmt ? opts.fmt(it.value) : it.value)}</title></rect>
          ${ly !== null ? `<text x="${cx.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="middle" class="bar__v">${esc(txt)}</text>` : ""}
          <text x="${cx.toFixed(1)}" y="${H - 20}" text-anchor="middle" class="axis axis--strong">${esc(it.label)}</text>
          <text x="${cx.toFixed(1)}" y="${H - 6}" text-anchor="middle" class="axis">${esc(it.sub || "")}</text>`;
      }).join("")}
    </svg>`;
  }

  root.OTMCharts = { gauge, radar, line, bars, esc };
})(window);
