"""Scenes for MSNR DEEP DIVE (msnr-deep-ep1..12, Thai: -th). One template, driven by the spec in eps.py:
  1 hook: title + the level's shape        2 definition (candles / rows / flow / trendline / wick)
  3 counts vs doesn't (two panels)         4 fresh vs unfresh (two panels / roadblocks / position)
  5 how it's used (example chart / timeframe stacks / cards / rows)
  6 common mistakes                        7 teachers disagree + "pick one rule"
  8 recap card (save this) + next          9 outro (Order the Market, handles, disclaimer)
Same look as the MSNR series (black, candles up #2962ff / down white, gold levels). Charts are synthetic illustrations,
not real prices. Stops and targets are labelled as examples."""
from otm import *
from msnr import nx, ny, title_block, diagram
from story import panel

TOT = 12
EP = {}


# ------------------------------------------------------------------------------------------------ small helpers
def hl(s, x0, x1, y, col, w=3, dash="", op=0):
    return s.raw(f'<line id="@ID@" x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="{w}" '
                 + (f'stroke-dasharray="{dash}" ' if dash else "") + f'style="opacity:{op}"/>', "hl")


def grow(s, x0, x1, y, col, t, w=4, dash="", d=0.6):
    """a horizontal line that grows from x0 to x1"""
    i = s.raw(f'<line id="@ID@" x1="{x0:.1f}" y1="{y:.1f}" x2="{x0:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="{w}" '
              + (f'stroke-dasharray="{dash}" ' if dash else "") + 'style="opacity:1"/>', "gl")
    tl(f'tl.to("#{i}", {{attr: {{x2: {x1:.1f}}}, duration: {d}, ease: "power2.out"}}, {t:.3f});')
    return i


def fit(text, size, maxw):
    thai = TH() and any(0x0E00 <= ord(c) <= 0x0E7F for c in text)
    k = 1.1 if thai else 1.0
    while size > 16 and tw(text, size * k, 0 if thai else 0.06) > maxw:
        size -= 1
    return size


def lab(s, x, y, text, size, col, maxw=860, anchor="middle", weight=800):
    return s.label(x, y, text, fit(text, size, maxw), col, 0, weight, 0.06, anchor)


def caps(s, keys, end, y=CAP_Y):
    """captions for the marks in keys (spec caps), each until the next one"""
    c = EP["caps"]; items = []
    for k in keys:
        ck = "defn" if k == "def" else k
        if ck in c and k in G["marks"]:
            items.append((K(k) - 0.1, L(*c[ck])))
    for n, (t, text) in enumerate(items):
        t_end = items[n + 1][0] if n + 1 < len(items) else end
        i = s.label(540, y, text, fit(text, 32, 860), WHITE, 0, 800, 0.06)
        s.fade(i, t, 0.3, y=10)
        tl(f'tl.to("#{i}", {{opacity: 0, duration: 0.15}}, {t_end - 0.18:.3f});')


def tag(s):
    return s.label(540, 300, L(f"MSNR DEEP DIVE  ·  {EP['n']}/{TOT}", f"MSNR เจาะลึก  ·  {EP['n']}/{TOT}"), 26, GOLD, 1, 700, 0.2)


def head(s, text, t, y=470, fill=WHITE):
    p = s.pill(540, y, text, fill, "#0b0b0b", 28); s.pop(p, t, 0.4, 0.5)
    return p


class Box:
    """price box: index 0..n-1 across x0..x1, price pmin..pmax up y1..y0"""
    def __init__(self, x0, x1, y0, y1, n, pmin=0, pmax=100):
        self.x0, self.x1, self.y0, self.y1, self.n, self.pmin, self.pmax = x0, x1, y0, y1, n, pmin, pmax
    def x(self, i): return self.x0 + (self.x1 - self.x0) * (i + 0.5) / self.n
    def y(self, p): return self.y1 - (self.y1 - self.y0) * (p - self.pmin) / (self.pmax - self.pmin)


def draw_cs(s, bx, cs, t, dt=0.22, w=None, glow=True):
    w = w or min(100, (bx.x1 - bx.x0) / bx.n * 0.55)
    ids = []
    for i, (o, h, l, c) in enumerate(cs):
        col = UP if c >= o else DOWN
        g = big_candle(s, round(bx.x(i), 1), round(w, 1), round(bx.y(h), 1), round(bx.y(o), 1), round(bx.y(c), 1), round(bx.y(l), 1), 0, col, glow)
        s.fade(g, t + i * dt, 0.3); ids.append(g)
    return ids


def okmark(s, x, y, good, t, r=16):
    m = (check(s, x, y, r, GOLD, 5) if good else xmark(s, x, y, r, RED, 5)); s.draw(m, t, 0.3)
    return m


def checkrows(s, items, times, y0=700, dy=140, size=34, mark="check"):
    for k, ((en, th), t) in enumerate(zip(items, times)):
        yy = y0 + dy * k
        text = L(en, th)
        fs = fit(text, size, 740)
        thai = TH() and any(0x0E00 <= ord(c) <= 0x0E7F for c in text)
        g = (f'<g id="@ID@" style="opacity:0"><rect x="70" y="{yy - 50}" width="940" height="100" rx="22" fill="#ffffff" fill-opacity="0.05" '
             f'stroke="#ffffff" stroke-opacity="0.15" stroke-width="2"/>')
        if mark == "check":
            g += f'<path d="M 112 {yy} L 126 {yy + 15} L 152 {yy - 16}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
        elif mark == "x":
            g += f'<path d="M 114 {yy - 17} L 148 {yy + 17} M 148 {yy - 17} L 114 {yy + 17}" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
        else:
            g += (f'<circle cx="131" cy="{yy}" r="30" fill="{GOLD}"/><text x="131" y="{yy + 12}" text-anchor="middle" font-family="Montserrat" '
                  f'font-weight="800" font-size="32" fill="#111">{mark[k] if isinstance(mark, (list, tuple)) else k + 1}</text>')
        fam = "Kanit" if thai else "Montserrat"
        g += (f'<text x="185" y="{yy + fs * 0.36:.0f}" font-family="{fam}" font-weight="{700 if thai else 800}" font-size="{round(fs * (1.1 if thai else 1))}" '
              f'letter-spacing="{0 if thai else 0.02}em" fill="{WHITE}">{text}</text></g>')
        i = s.raw(g, "rw"); s.fade(i, t, 0.35, y=14)
        cue(t, ["tick-crisp_1", "tick-crisp_2", "tick-crisp_3"][k % 3], -22)


def spread(t0, t1, n, pad=0.3):
    if n == 1: return [t0 + pad]
    return [t0 + pad + (t1 - t0 - 2 * pad) * k / (n - 1) for k in range(n)]


# ------------------------------------------------------------------------------------------------ drawings
def wick_candle(s, cx, t, up_wick=True, scale=1.0, ce_t=None, label=True, short=False):
    """a candle with a long (or short) wick and its 50% (CE) line"""
    k = scale
    if up_wick:
        yh, yo, yc, yl = 660, 1100, 930, 1130          # bearish: open low? no: body from 930 (top) to 1100 (bottom)
        if short: yh = 880
        top_body, tip = 930, yh
        g = big_candle(s, cx, 90 * k, yh, 930, 1100, 1130, 0, DOWN)
    else:
        yh, yl = 640, 1180
        if short: yl = 940
        top_body, tip = 870, yl
        g = big_candle(s, cx, 90 * k, 640, 670, 870, yl, 0, UP)
    s.fade(g, t, 0.35)
    mid = (top_body + tip) / 2
    if ce_t is not None:
        br = s.path(f"M {cx + 70} {tip} L {cx + 84} {tip} L {cx + 84} {top_body} L {cx + 70} {top_body}", GREY, 3); s.draw(br, ce_t, 0.5)
        ln = hl(s, cx - 120, cx + 150, mid, GOLD if not short else GREY, 4, "10 6"); s.fade(ln, ce_t + 0.5, 0.3)
        if label:
            tx = s.label(cx + 100, mid - 14, "CE 50%", 26, GOLD if not short else GREY, 0, 800, 0.06, "start"); s.fade(tx, ce_t + 0.6)
        cue(ce_t + 0.5, "whoosh-short_2", -24)
    return g, mid


def pos_draw(s, t_stop, t_tp, x0=180, x1=900):
    """a short position example: level (entry), stop box above the reaction wick, target box down to the next level"""
    bx = Box(x0, x1, 660, 1180, 9)
    cs = [(40, 52, 38, 50), (50, 62, 48, 60), (60, 70, 58, 68), (68, 76, 66, 72), (72, 74, 60, 62), (62, 64, 52, 54), (54, 56, 44, 46), (46, 48, 34, 36), (36, 38, 26, 30)]
    lv = hl(s, x0 - 40, x1 + 40, bx.y(72), GOLD, 4); s.fade(lv, t_stop - 1.2, 0.3)
    lt = s.label(x0 - 40, bx.y(72) - 16, L("FRESH LEVEL · ENTRY", "ระดับเฟรช · ENTRY"), 22, GOLD, 0, 800, 0.06, "start"); s.fade(lt, t_stop - 1.1)
    draw_cs(s, bx, cs[:5], t_stop - 1.0, 0.12, 50, False)
    sl = rbox(s, bx.x(4) - 30, bx.y(72), x1 + 40, bx.y(80), RED, 0.25, 0.9, 2.5); s.fade(sl, t_stop, 0.4)
    st = s.label(x1 + 30, bx.y(80) - 14, L("EXAMPLE STOP · BEYOND THE WICK", "ตัวอย่าง SL · เลยไส้เทียน"), 22, RED, 0, 800, 0.06, "end"); s.fade(st, t_stop + 0.1)
    draw_cs(s, bx, cs, t_tp, 0.1, 50, False)
    tg = hl(s, x0 - 40, x1 + 40, bx.y(30), LBLUE, 3, "12 8"); s.fade(tg, t_tp, 0.3)
    tp = rbox(s, bx.x(4) - 30, bx.y(72), x1 + 40, bx.y(30), UP, 0.25, 0.9, 2.5); s.fade(tp, t_tp + 0.2, 0.4)
    tt = s.label(x1 + 30, bx.y(30) + 40, L("EXAMPLE TARGET · NEXT FRESH LEVEL", "ตัวอย่างเป้า · ระดับเฟรชถัดไป"), 22, LBLUE, 0, 800, 0.06, "end"); s.fade(tt, t_tp + 0.3)
    cue(t_stop, "whoosh-short_1", -24); cue(t_tp, "whoosh-short_3", -24)


# ------------------------------------------------------------------------------------------------ scenes
def sc_hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    title_block(s, EP["title"], L(*EP["sub"]))
    h = EP.get("hero")
    if h:
        diagram(s, h["pts"], 0.6, 1.6, (h["lvl"], 0.0, 1.0, h["txt"], 1.8))
        if "tline" in h:
            (u0, v0), (u1, v1) = h["tline"]
            tln = s.path(f"M {nx(u0):.1f} {ny(v0):.1f} L {nx(u1):.1f} {ny(v1):.1f}", LBLUE, 4, style="stroke-dasharray:1 1.2;stroke-dashoffset:1.1;")
            s.draw(tln, 2.4, 0.7)
    elif EP["n"] == 9:
        wick_candle(s, 540, 0.5, True, 1.0, 1.4)
    else:
        pos_draw(s, 1.6, 3.0)
    caps(s, ["hook"], c)


def sc_def(o, c):
    s = S(o, c)
    tag(s)
    head(s, L("DEFINITION", "นิยาม"), o + 0.2)
    d = EP["defn"]; kd = d["kind"]
    t1, t2 = K("def"), K("def2")
    if kd == "candles":
        cs = d["cs"]
        bx = Box(200, 880, 640, 1170, len(cs))
        draw_cs(s, bx, cs, t1 + 0.3, 0.25)
        tl_ = t2 if "x" in d else t1 + 0.4 + 0.25 * len(cs)
        if "band" in d:
            b0, b1 = d["band"]
            bd = rbox(s, 150, bx.y(b1), 930, bx.y(b0), GOLD, 0.18, 0.0, 0); s.fade(bd, tl_, 0.4)
        grow(s, 150, 930, bx.y(d["lvl"]), GOLD, tl_, 5)
        r = ring(s, bx.x(d["ring"][0]), bx.y(d["ring"][1]), 20, GOLD); s.pop(r, tl_ + 0.3, 0.35, 0.3)
        lt = lab(s, 540, 1222, L(*d["lt"]), 30, GOLD); s.fade(lt, tl_ + 0.4)
        cue(tl_, "whoosh-short_2", -24)
        if "lvl2" in d:
            l2 = hl(s, 150, 930, bx.y(d["lvl2"]), GREY, 3, "12 8"); s.fade(l2, t1 + 1.6, 0.3)
            l2t = s.label(930, bx.y(d["lvl2"]) - 12, "A", 26, GREY, 0, 800, 0.06, "end"); s.fade(l2t, t1 + 1.7)
        if "x" in d:
            xi, xp = d["x"]
            xm = xmark(s, bx.x(xi), bx.y(xp), 20, RED, 6); s.draw(xm, t2 + 1.0, 0.3)
            xt = s.label(bx.x(xi) + 40, bx.y(xp) + 8, L(*d["xt"]), 26, RED, 0, 800, 0.06, "start"); s.fade(xt, t2 + 1.1)
        if "box2" in d:
            i0, i1 = d["box2"]
            eb = rbox(s, bx.x(i0) - 60, bx.y(60), bx.x(i1) + 60, bx.y(14), GOLD, 0.0, 1, 3, 0, "8 6"); s.fade(eb, t2 + 0.3, 0.3)
        for rk, col in (("ring2", RED if d.get("red2") else GOLD), ("ring3", GOLD)):
            if rk in d:
                rr = ring(s, bx.x(d[rk][0]), bx.y(d[rk][1]), 18, col)
                s.pop(rr, t2 + (0.4 if rk == "ring2" else 1.6), 0.35, 0.3)
        if "t2" in d:
            p2 = s.pill(540, 1286, L(*d["t2"]), "#1a1a1a", GOLD, 24); s.pop(p2, t2 + 0.5, 0.35, 0.5)
            cue(t2 + 0.5, "pop_2", -22)
    elif kd == "gap3":
        # three gap definitions, one candle chart each, swapped in as the voice names them
        t3, tv = K("def3"), K("valid")
        PH = [
            (t1, t2, [(30, 52, 28, 50), (56, 76, 54, 74), (74, 86, 72, 84)], 50, (50, 56), (0, 50), False,
             ("V1: CLOSE 1 ≠ OPEN 2 · SAME COLOUR", "V1: CLOSE 1 ≠ OPEN 2 · สีเดียวกัน"), None),
            (t2, t3, [(72, 76, 48, 50), (58, 80, 56, 78), (78, 88, 76, 86)], 50, (50, 58), (0, 50), False,
             ("V2: OPENS AWAY · LEVEL = LAST CLOSE", "V2: เปิดห่าง · ระดับ = CLOSE ก่อนหน้า"), None),
            (t3, tv, [(30, 52, 28, 50), (50, 72, 48, 70), (70, 82, 68, 80)], 50, None, (0, 50), True,
             ("V3: CLOSE 1 = OPEN 2", "V3: CLOSE 1 = OPEN 2"),
             ("SOME: ONLY WHEN IT OPENS AWAY (WEEKLY OPEN)", "บางคน: นับเมื่อเปิดห่าง (เช่น เปิดสัปดาห์)")),
        ]
        bx = Box(200, 880, 640, 1170, 3)
        for k, (ta, tb, cs, lvl, band, rg, wk, txt, note) in enumerate(PH):
            ids = draw_cs(s, bx, cs, ta + 0.3, 0.22)
            tl_ = ta + 0.4 + 0.22 * len(cs)
            if band:
                bd = rbox(s, 150, bx.y(band[1]), 930, bx.y(band[0]), GOLD, 0.18, 0.0, 0); s.fade(bd, tl_, 0.4); ids.append(bd)
            ids.append(grow(s, 150, 930, bx.y(lvl), GOLD, tl_, 5))
            r = ring(s, bx.x(rg[0]), bx.y(rg[1]), 20, GOLD); s.pop(r, tl_ + 0.3, 0.35, 0.3); ids.append(r)
            if wk:   # a new-week divider between candle 1 and 2
                xd = (bx.x(0) + bx.x(1)) / 2
                dv = s.raw(f'<line id="@ID@" x1="{xd:.1f}" y1="600" x2="{xd:.1f}" y2="1190" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8" style="opacity:0"/>', "hl")
                s.fade(dv, tl_ + 0.5, 0.3); ids.append(dv)
                wl = s.label(xd + 14, 625, L("NEW WEEK", "สัปดาห์ใหม่"), 22, GREY, 0, 800, 0.08, "start"); s.fade(wl, tl_ + 0.6); ids.append(wl)
            lt = lab(s, 540, 1222, L(*txt), 30, GOLD); s.fade(lt, tl_ + 0.4); ids.append(lt)
            cue(tl_, "whoosh-short_2", -24)
            if note:
                p2 = s.pill(540, 1286, L(*note), "#1a1a1a", GOLD, 24); s.pop(p2, tl_ + 2.2, 0.35, 0.5); ids.append(p2)
            if k < len(PH) - 1:
                for i in ids:
                    out(i, tb - 0.35, 0.25)
    elif kd == "rows":
        checkrows(s, d["items"], spread(t2, K("valid"), len(d["items"]), 0.6), 700, 150, 34, mark="num")
        sub = lab(s, 540, 620, L("DAILY / WEEKLY LINE CHART", "กราฟเส้น รายวัน / รายสัปดาห์"), 26, GREY); s.fade(sub, t2)
    elif kd == "flow":
        items = d["items"]; times = spread(t1, t2 + 0.6, len(items), 0.4)
        for k, ((en, th), t) in enumerate(zip(items, times)):
            yy = 640 + 100 * k
            w_ = s.label(540, yy, en, 50, GOLD if k in (0, 1) else WHITE, 0, 800, 0.05); s.pop(w_, t, 0.35, 0.6)
            cue(t, ["tick-crisp_1", "tick-crisp_2", "tick-crisp_3"][k % 3], -22)
            if k < len(items) - 1:
                ch = s.path(f"M 525 {yy + 22} L 540 {yy + 38} L 555 {yy + 22}", GREY, 3); s.draw(ch, t + 0.2, 0.2)
    elif kd == "trend":
        lv = grow(s, nx(0.0), nx(1.0), ny(0.62), GOLD, t1 + 0.6, 5, "16 10")
        lt = s.label(nx(0.0), ny(0.62) - 16, L("FRESH LEVEL", "ระดับเฟรช"), 26, GOLD, 0, 800, 0.08, "start"); s.fade(lt, t1 + 0.9)
        pts = [(0, 0.1), (0.15, 0.4), (0.27, 0.25), (0.45, 0.68), (0.57, 0.42), (0.72, 0.8), (0.86, 0.6)]
        diagram(s, pts, t1 + 1.0, 1.6, None, False)
        tln = s.path(f"M {nx(0.05):.1f} {ny(0.105):.1f} L {nx(1.0):.1f} {ny(0.705):.1f}", LBLUE, 4, style="stroke-dasharray:1 1.2;stroke-dashoffset:1.1;")
        s.draw(tln, t2 + 0.2, 0.8)
        tt = s.label(nx(0.12), ny(0.24) + 46, "TRENDLINE", 24, LBLUE, 0, 800, 0.08, "start"); s.fade(tt, t2 + 0.6)
        r = ring(s, nx(0.86), ny(0.6), 22, GOLD); s.pop(r, t2 + 1.4, 0.35, 0.3)
        p2 = s.pill(540, 1286, L("CONFLUENCE: LINE MEETS A FRESH LEVEL", "จุดบรรจบ: เส้นตัดกับระดับเฟรช"), "#1a1a1a", GOLD, 24); s.pop(p2, t2 + 1.6, 0.35, 0.5)
        cue(t2 + 1.4, "whoosh-short_2", -24)
    elif kd == "wick":
        wick_candle(s, 360, t1 + 0.3, True, 1.0, t2 + 0.3)
        tb = (t2 + K("valid")) / 2
        wick_candle(s, 740, tb, False, 1.0, tb + 0.5)
        u1 = s.label(360, 1222, L("UPPER WICK", "ไส้บน"), 26, GREY, 0, 800, 0.08); s.fade(u1, t2 + 0.4)
        u2 = s.label(740, 1222, L("LOWER WICK", "ไส้ล่าง"), 26, GREY, 0, 800, 0.08); s.fade(u2, tb + 0.4)
        p2 = s.pill(540, 1286, L("BODY EDGE → TIP, HALFWAY", "ขอบเนื้อเทียน → ปลายไส้ ครึ่งทาง"), "#1a1a1a", GOLD, 24); s.pop(p2, t2 + 1.2, 0.35, 0.5)
    caps(s, ["def", "def2", "def3"], c)


def mini_panel(s, x0, cs, lvl, t, ring_at=None, ring_col=GOLD, lcol=GOLD, txt=None, good=None, lvl_label=None):
    pn = panel(s, x0, 620, 450, 560); s.fade(pn, t, 0.3)
    lo_, hi_ = min(min(x[2] for x in cs), lvl), max(max(x[1] for x in cs), lvl)
    pad = (hi_ - lo_) * 0.18
    bx = Box(x0 + 40, x0 + 410, 680, 1140, len(cs) + 0.6, lo_ - pad, hi_ + pad)
    ln = hl(s, x0 + 20, x0 + 430, bx.y(lvl), lcol, 4, "12 8"); s.fade(ln, t + 0.1, 0.3)
    if lvl_label:
        ll = s.label(x0 + 425, bx.y(lvl) - 12, lvl_label, 20, lcol, 0, 800, 0.06, "end"); s.fade(ll, t + 0.2)
    draw_cs(s, bx, cs, t + 0.2, 0.18, 52, False)
    if ring_at:
        r = ring(s, bx.x(ring_at[0]), bx.y(ring_at[1]), 16, ring_col); s.pop(r, t + 0.3 + 0.18 * len(cs), 0.35, 0.3)
    if txt:
        tx = lab(s, x0 + 225, 1222, txt, 26, GOLD if good else WHITE, 430); s.fade(tx, t + 0.5)
    if good is not None:
        okmark(s, x0 + 225, 1278, good, t + 0.7)
    return bx


def sc_valid(o, c):
    s = S(o, c)
    tag(s)
    head(s, L("WHEN IT COUNTS", "นับเมื่อไหร่"), o + 0.2)
    v = EP["valid"]; kv = v["kind"]
    ta, tb = K("valid") + 0.3, K("invalid") + 0.2
    if kv == "wb":
        W_ = WB_RES if v["res"] else WB_SUP
        mini_panel(s, 70, W_["a"], W_["lvl"], ta, W_["ra"], RED, txt=L(*v["ta"]), good=False)
        mini_panel(s, 560, W_["b"], W_["lvl"], tb, W_["rb"], GOLD, txt=L(*v["tb"]), good=True)
    elif kv == "custom_qm":
        a = [(60, 62, 38, 40), (40, 58, 38, 56), (56, 66, 54, 64), (64, 66, 48, 50), (50, 52, 30, 32), (32, 40, 26, 30)]
        b = EP["defn"]["cs"]
        mini_panel(s, 70, a, 40, ta, (4, 32), RED, txt=L(*v["ta"]), good=False, lvl_label="V")
        mini_panel(s, 560, b, 40, tb, (6, 68), GOLD, txt=L(*v["tb"]), good=True, lvl_label="QM")
    elif kv == "custom_tl":
        for x0, t, good, txt in ((70, ta, True, v["ta"]), (560, tb, False, v["tb"])):
            pn = panel(s, x0, 620, 450, 560); s.fade(pn, t, 0.3)
            def P(u, w): return (x0 + 30 + 390 * u, 1130 - 440 * w)
            if good:
                pts = [(0, 0.15), (0.18, 0.55), (0.3, 0.33), (0.52, 0.8), (0.66, 0.51), (0.85, 0.95)]
                tl0, tl1 = (0, 0.15), (1, 0.75)
                touches = [(0, 0.15), (0.3, 0.33), (0.66, 0.51)]
            else:
                pts = [(0, 0.15), (0.2, 0.55), (0.32, 0.34), (0.55, 0.7), (0.75, 0.25), (0.95, 0.1)]
                tl0, tl1 = (0, 0.15), (1, 0.75)
                touches = [(0.69, 0.56)]
            d = "M " + " L ".join(f"{P(*p)[0]:.1f} {P(*p)[1]:.1f}" for p in pts)
            pp = s.path(d, WHITE, 5); s.draw(pp, t + 0.2, 1.0)
            a_, b_ = P(*tl0), P(*tl1)
            ln = s.path(f"M {a_[0]:.1f} {a_[1]:.1f} L {b_[0]:.1f} {b_[1]:.1f}", LBLUE, 3, style="stroke-dasharray:1 1.2;stroke-dashoffset:1.1;"); s.draw(ln, t + 0.4, 0.6)
            for k, tp in enumerate(touches):
                r = ring(s, *P(*tp), 14, GOLD if good else RED); s.pop(r, t + 1.0 + 0.3 * k, 0.3, 0.3)
            tx = lab(s, x0 + 225, 1222, L(*txt), 26, GOLD if good else WHITE, 430); s.fade(tx, t + 0.5)
            okmark(s, x0 + 225, 1278, good, t + 0.7)
    elif kv == "custom_wick":
        for x0, t, good, txt, short in ((70, ta, True, v["ta"], False), (560, tb, False, v["tb"], True)):
            pn = panel(s, x0, 620, 450, 560); s.fade(pn, t, 0.3)
            wick_candle(s, x0 + 190, t + 0.2, True, 0.8, t + 0.6, False, short)
            tx = lab(s, x0 + 225, 1222, L(*txt), 26, GOLD if good else WHITE, 430); s.fade(tx, t + 0.5)
            okmark(s, x0 + 225, 1278, good, t + 0.9)
    elif kv == "rows":
        checkrows(s, v["items"], [K("valid") + 1.2, (K("valid") + K("invalid")) / 2 + 0.6, K("invalid") + 0.2], 700, 150, 32, mark="num")
    caps(s, ["valid", "invalid"], c)


def sc_fresh(o, c):
    s = S(o, c)
    tag(s)
    f = EP["fresh"]; kf = f.get("kind", "pair")
    tf, tu = K("fresh") + 0.2, K("unfresh") + 0.2
    if kf == "pair":
        head(s, L("FRESH  VS  UNFRESH", "FRESH  กับ  UNFRESH"), o + 0.2)
        # resistance level at 70, price below it; mirror for support
        fa = [(40, 48, 38, 46), (46, 50, 30, 34), (34, 44, 32, 42), (42, 58, 40, 56), (56, 64, 54, 62), (62, 63, 50, 52)]
        fb = [(40, 48, 38, 46), (46, 50, 30, 34), (34, 44, 32, 42), (42, 58, 40, 56), (56, 70.5, 54, 60), (60, 62, 48, 50)]
        lvl, ra, rb = 70, (4, 64), (4, 70.5)
        if not f["res"]:
            fa, fb, lvl, ra, rb = [(100 - o_, 100 - l_, 100 - h_, 100 - c_) for o_, h_, l_, c_ in fa], [(100 - o_, 100 - l_, 100 - h_, 100 - c_) for o_, h_, l_, c_ in fb], 30, (4, 36), (4, 29.5)
        ta_ = L(*f["ta"]) if "ta" in f else L("FRESH · NO TOUCH", "FRESH · ยังไม่แตะ")
        tb_ = L(*f["tb"]) if "tb" in f else L("UNFRESH · WICK TOUCHED", "UNFRESH · ไส้เทียนแตะแล้ว")
        mini_panel(s, 70, fa, lvl, tf, ra, GOLD, GOLD, ta_, True)
        mini_panel(s, 560, fb, lvl, tu, rb, RED, GREY, tb_, False)
        cue(tu + 0.9, "whoosh-short_1", -24)
    elif kf == "road":
        head(s, L("TARGET  ·  ROADBLOCKS", "เป้า  ·  สิ่งกีดขวาง"), o + 0.2)
        tg = grow(s, 150, 930, 700, GOLD, tf, 5)
        tt = s.label(930, 684, L("FRESH TARGET (STORYLINE)", "เป้า: ระดับเฟรช (สตอรี่ไลน์)"), 24, GOLD, 0, 800, 0.06, "end"); s.fade(tt, tf + 0.3)
        p = s.path("M 170 1150 L 300 1060 L 380 1100 L 520 960 L 600 1000 L 720 860 L 800 900 L 910 720", WHITE, 6, style="filter:drop-shadow(0 0 8px rgba(255,255,255,0.3));")
        s.draw(p, tf + 0.2, 1.6)
        for y, x in ((960, 520), (860, 720)):
            r_ = hl(s, x - 60, 930, y, GREY, 3, "10 8"); s.fade(r_, tu, 0.3)
            rr = ring(s, x, y, 16, RED); s.pop(rr, tu + 0.4, 0.3, 0.3)
        rt = lab(s, 540, 1222, L("LOWER-TF OPPOSITE LEVELS = ROADBLOCKS", "ระดับตรงข้ามใน TF เล็ก = สิ่งกีดขวาง"), 26, GREY); s.fade(rt, tu + 0.5)
    elif kf == "pos":
        head(s, L("STOP  ·  TARGET  (EXAMPLE)", "SL  ·  เป้า  (ตัวอย่าง)"), o + 0.2)
        pos_draw(s, tf + 0.3, tu + 0.3)
        ex = s.pill(540, 1286, L("EXAMPLE ONLY · NOT A SIGNAL", "ตัวอย่างเท่านั้น · ไม่ใช่สัญญาณ"), "#1a1a1a", GREY, 22); s.pop(ex, tu + 1.0, 0.35, 0.5)
    caps(s, ["fresh", "unfresh"], c)


def example_chart(u):
    """synthetic XAUUSD 4H path for the 'how it's used' chart; dir -1 = sell from resistance, +1 = buy from support"""
    d = u["dir"]
    if u.get("flip"):
        piv = [(0, 32), (4, 60), (8, 45), (12, 74), (15, 66), (17, 60.4), (25, 86), (27, 84)]
        C = path_candles(piv, seed=11, noise=1.0, wick=1.1)
        C[3] = (52, 61, 51, 60); C[4] = (60, 62, 50, 51)          # the A level (close 60)
        C[11] = (60, 70, 59, 69)                                  # body close above it
        lvl, wick, tgt, ri, bi = 60, 60.4, 82, 17, 11
        C[17] = (63, 64, 60.4, 62.5); C[18] = (62.5, 67, 61.5, 66)
    else:
        piv = [(0, 40), (3, 52), (6, 71), (11, 44), (14, 55), (17, 67.3), (24, 43), (27, 47)]
        C = path_candles(piv, seed=5, noise=1.0, wick=1.1)
        C[5] = (58, 68, 57, 67); C[6] = (67, 71, 60, 61)          # the A level (close 67), wick to 71
        lvl, wick, tgt, ri, bi = 67, 71, 46, 17, None
        if u.get("ce"):
            C[5] = (56, 62, 55, 61); C[6] = (61, 84, 59, 60)      # long upper wick: CE = 72
            lvl, wick = 72, 84
            C[17] = (66, 72.3, 65, 67)
    if d == 1 and not u.get("flip"):
        C = [(100 - o, 100 - l, 100 - h, 100 - c) for o, h, l, c in C]
        lvl, wick, tgt = 100 - lvl, 100 - wick, 100 - tgt
    if d == -1 and u.get("flip"):
        C = [(100 - o, 100 - l, 100 - h, 100 - c) for o, h, l, c in C]
        lvl, wick, tgt = 100 - lvl, 100 - wick, 100 - tgt
    return C, lvl, wick, tgt, ri, bi


def sc_use(o, c):
    s = S(o, c)
    tag(s)
    u = EP["use"]; ku = u["kind"]
    tu, ts, tt = K("use"), K("stop"), K("target")
    if ku == "chart":
        head(s, L("HOW IT'S USED  ·  XAUUSD 4H", "ใช้ยังไง  ·  XAUUSD 4H"), o + 0.2)
        C, lvl, wick, tgt, ri, bi = example_chart(u)
        lo, hi = min(x[2] for x in C), max(x[1] for x in C)
        ch = Chart(C, 29, 70, 770, 600, 1180, lo - 8, hi + 8, 0.64)
        rid = candles_clip(s, ch)
        mid = tu + (ts - tu) * 0.55
        reveal(rid, ch, [(tu, -1), (tu + 0.1, 8), (tu + 1.8, 14), (mid, ri), (ts, ri + 1), (tt + 0.2, ri + 1), (tt + 1.6, 28)], tu)
        up = (u["dir"] == 1)
        sp = s.pill(230, 560, L("STORYLINE ↑", "STORYLINE ↑") if up else L("STORYLINE ↓", "STORYLINE ↓"), LBLUE, "#111", 24); s.pop(sp, tu + 0.3, 0.35, 0.5)
        i0 = 3 if u.get("flip") else 5
        lv = hl(s, ch.x(i0), ch.x(28), ch.y(lvl), GOLD, 4); s.fade(lv, tu + 0.9, 0.35)
        lt = s.label(ch.x(10), ch.y(lvl) + (44 if not up else -16), u["lv"], 24, GOLD, 0, 800, 0.06, "start"); s.fade(lt, tu + 1.0)
        if bi is not None:
            br = ring(s, ch.x(bi), ch.y(C[bi][3]), 16, LBLUE); s.pop(br, tu + 1.4, 0.3, 0.3)
        if u.get("tline"):
            x_a, y_a = ch.x(6), ch.y(C[6][2] if up else C[6][1])
            x_b, y_b = ch.x(ri), ch.y(C[ri][2] if up else C[ri][1])
            k_ = (y_b - y_a) / (x_b - x_a); x_c = ch.x(26)
            tln = s.path(f"M {x_a:.1f} {y_a:.1f} L {x_c:.1f} {y_a + k_ * (x_c - x_a):.1f}", LBLUE, 3, style="stroke-dasharray:1 1.2;stroke-dashoffset:1.1;")
            s.draw(tln, mid - 0.4, 0.7)
        rr = ring(s, ch.x(ri), ch.y(lvl), 18, GOLD); s.pop(rr, mid, 0.35, 0.3)
        cf = s.pill(min(ch.x(ri), 760), ch.y(lvl) + (90 if up else -80), L("CONFIRM ON A LOWER TF", "รอยืนยันใน TF เล็ก"), "#1a1a1a", WHITE, 20, 0, False); s.pop(cf, mid + 0.3, 0.35, 0.5)
        out(cf, ts, 0.3)
        cue(mid, "whoosh-short_2", -24)
        x0, x1 = ch.x(ri + 1) - 10, ch.x(28) + 10
        stop_p = wick + (2.5 if not up else -2.5)
        sl = rbox(s, x0, ch.y(lvl), x1, ch.y(stop_p), RED, 0.28, 0.9, 2.5); s.fade(sl, ts + 0.2, 0.4)
        stl = s.label(975, (ch.y(stop_p) + ch.y(lvl)) / 2 + 8, L("EXAMPLE STOP", "ตัวอย่าง SL"), 22, RED, 0, 800, 0.06, "end"); s.fade(stl, ts + 0.3)
        tgl = hl(s, ch.x(8), x1, ch.y(tgt), LBLUE, 3, "12 8"); s.fade(tgl, tt + 0.1, 0.3)
        tp = rbox(s, x0, ch.y(lvl), x1, ch.y(tgt), UP, 0.25, 0.9, 2.5); s.fade(tp, tt + 0.3, 0.4)
        ttl = s.label(975, ch.y(tgt) + 8, L("EXAMPLE TARGET", "ตัวอย่างเป้า"), 22, LBLUE, 0, 800, 0.06, "end"); s.fade(ttl, tt + 0.4)
        cue(ts + 0.2, "whoosh-short_1", -24); cue(tt + 0.3, "whoosh-short_3", -24)
        ex = s.pill(540, 1260, L("EXAMPLE ONLY · NOT A SIGNAL", "ตัวอย่างเท่านั้น · ไม่ใช่สัญญาณ"), "#1a1a1a", GREY, 22, 0, False); s.pop(ex, tt + 1.0, 0.35, 0.5)
        caps(s, ["use", "stop", "target"], c)
    elif ku == "stack":
        head(s, L("TIMEFRAME STACKS", "ลำดับไทม์เฟรม"), o + 0.2)
        cols = [(300, tu + 1.0, L("STACK 1", "แบบที่ 1"), [("W1", L("STORY", "เรื่องราว")), ("D1", L("MAP", "แผนที่")), ("H4", L("LEVELS", "ระดับ")), ("H1", L("CONFIRM", "ยืนยัน"))]),
                (780, ts + 0.3, L("STACK 2", "แบบที่ 2"), [("D1", L("DIRECTION", "ทิศทาง")), ("H4", L("LEVELS", "ระดับ")), ("M30", L("ENTRY", "จุดเข้า"))])]
        for cx, t, name, rows_ in cols:
            nm = s.label(cx, 600, name, 30, GOLD, 0, 800, 0.1); s.fade(nm, t)
            for k, (tf_, what) in enumerate(rows_):
                yy = 680 + 120 * k
                g = (f'<g id="@ID@" style="opacity:0"><rect x="{cx - 200}" y="{yy}" width="400" height="96" rx="20" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.18" stroke-width="2"/>'
                     f'<text x="{cx - 170}" y="{yy + 60}" font-family="Montserrat" font-weight="800" font-size="34" fill="{GOLD}">{tf_}</text></g>')
                gi = s.raw(g, "st"); s.fade(gi, t + 0.25 * k, 0.3, y=10)
                wt = s.label(cx + 170, yy + 60, what, 30, WHITE, 0, 800, 0.04, "end"); s.fade(wt, t + 0.25 * k + 0.1)
                cue(t + 0.25 * k, "tick-crisp_2", -24)
        p = s.pill(540, 1262, L("TARGET = THE STORYLINE LEVEL", "เป้า = ระดับของสตอรี่ไลน์"), GOLD, "#111", 26); s.pop(p, tt + 0.3, 0.4, 0.5)
        caps(s, ["use", "stop", "target"], c)
    elif ku in ("cards", "rows"):
        head(s, L("THREE VIEWS", "สามมุมมอง") if ku == "cards" else L("FILTERS", "ตัวกรอง"), o + 0.2)
        checkrows(s, u["items"], [tu + 0.4, ts + 0.2, tt + 0.2], 700, 150, 34, mark="num")
        caps(s, ["use", "stop", "target"], c)


def sc_mist(o, c):
    s = S(o, c)
    tag(s)
    hd = s.label(540, 560, L("COMMON MISTAKES", "ข้อผิดพลาดที่พบบ่อย"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    checkrows(s, EP["mist"], [K("m1") + 0.6, K("m2") + 0.1, K("m3") + 0.1], 720, 150, 32, mark="x")


def sc_dis(o, c):
    s = S(o, c)
    tag(s)
    hd = s.label(540, 560, L("TEACHERS DISAGREE", "แต่ละคนสอนต่างกัน"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    items = EP["dis"]
    td, t2, tp = K("disagree"), K("d2"), K("pick")
    times = [td + 1.0, t2 + 0.1] if len(items) == 2 else [td + 0.6, t2 + 0.1, t2 + (tp - t2) * 0.5]
    if EP["n"] == 3: times = [td + 0.4, td + 0.9, td + 1.4]
    checkrows(s, items, times, 720, 150, 32, mark=[chr(65 + k) for k in range(len(items))])
    y = 720 + 150 * len(items) + 40
    p = s.pill(540, y, L("PICK ONE RULE · KEEP IT", "เลือกกฎเดียว · ใช้ให้สม่ำเสมอ"), GOLD, "#111", 30); s.pop(p, tp + 0.1, 0.4, 0.5)
    cue(tp + 0.1, "pop_1", -20)
    nt = s.label(540, y + 80, L("NO SOURCE SHOWS A TESTED WIN RATE", "ไม่มีแหล่งไหนแสดงวินเรทที่ผ่านการทดสอบ"), 22, GREY, 0, 700, 0.1); s.fade(nt, tp + 0.8)


def sc_recap(o, c):
    s = S(o, c)
    tag(s)
    p = s.pill(540, 470, L("SAVE THIS", "เซฟไว้เลย"), GOLD, "#111", 32); s.pop(p, o + 0.2, 0.4, 0.5)
    t_ = s.label(540, 585, EP["title"], 60, WHITE, 0, 800, 0.04); s.fade(t_, o + 0.3)
    tr, tn = K("recap"), K("next")
    checkrows(s, EP["recap"], spread(tr + 0.6, tn, 3, 0.1), 720, 140, 32)
    if EP.get("nxt"):
        a = s.label(540, 1170, L(f"NEXT  ·  {EP['n'] + 1}/{TOT}", f"ตอนต่อไป  ·  {EP['n'] + 1}/{TOT}"), 26, GREY, 0, 700, 0.2); s.fade(a, tn)
        b = s.label(540, 1250, L(*EP["nxt"]), fit(L(*EP["nxt"]), 56, 860), GOLD, 0, 800, 0.04); s.pop(b, tn + 0.2, 0.4, 0.6)
    else:
        b = s.label(540, 1230, L("SERIES COMPLETE  ·  12/12", "จบซีรีส์  ·  12/12"), 40, GOLD, 0, 800, 0.06); s.pop(b, tn + 0.2, 0.4, 0.6)
    cue(tn, "whoosh-long_1", -24)


def build(spec):
    EP.clear(); EP.update(spec)
    k = lambda m: K(m) - 0.1
    sc_hook(0, k("def"))
    sc_def(k("def"), k("valid"))
    sc_valid(k("valid"), k("fresh"))
    sc_fresh(k("fresh"), k("use"))
    sc_use(k("use"), k("m1"))
    sc_mist(k("m1"), k("disagree"))
    sc_dis(k("disagree"), k("recap"))
    sc_recap(k("recap"), k("order"))
    outro(k("order"))


from eps import WB_RES, WB_SUP   # noqa: E402
