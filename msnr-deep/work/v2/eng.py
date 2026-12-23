"""MSNR DEEP DIVE v2 engine: chart panels where every spoken sentence (a [mark]) gets a chart action, word-synced
subtitles, and the page wrapper (content scaled into the TikTok / Reels safe box, like OTM_TIKTOK=1).
Design space is the usual 1080x1920; write() wraps all scenes in translate(2,-120) scale(0.9):
  tag y 320 (-> 168), section pill y 430, charts y 500-1200, subtitles y 1352 (-> 57 %), extra y 1430-1640."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import otm
from otm import *          # S, tl, cue, K, KE, L, TH, G, colours, big_candle, ring, xmark, check, arrow, rbox, tw, out
from deep import hl, grow, fit, Box

TOT = 12
EP = {}
FLIP = False        # mirror every panel top-to-bottom (Classic V from Classic A, SBR from RBS)
DIM = "#3a3f47"


def T(m, off=0.0):
    """time of mark m (+ off); missing marks raise"""
    return K(m, off)


# ------------------------------------------------------------------------------------------------ candles
def mk(closes, start=None, w=2.0, hi=None, lo=None):
    """OHLC from a list of closes: each candle opens at the previous close; hi/lo: {index: price} wick overrides"""
    hi, lo = hi or {}, lo or {}
    out_, prev = [], (start if start is not None else closes[0] - 3)
    for i, c in enumerate(closes):
        o = prev
        h = hi.get(i, max(o, c) + w); l = lo.get(i, min(o, c) - w)
        out_.append((o, max(h, o, c), min(l, o, c), c)); prev = c
    return out_


class P:
    """a chart panel: index 0..n-1 across x0..x1, price pmin..pmax up y1..y0. Every drawing method takes the time it
    appears and returns its id(s); self.ids keeps all of them (for clear())."""
    def __init__(self, s, x0, x1, y0, y1, n, pmin=0, pmax=100, t=None, title=None, frame=True, col="#ffffff", tcol=GREY):
        self.s, self.x0, self.x1, self.y0, self.y1, self.n, self.pmin, self.pmax = s, x0, x1, y0, y1, n, pmin, pmax
        self.ids, self.cids = [], {}
        if frame and t is not None:
            f = rbox(s, x0 - 22, y0 - 26, x1 + 22, y1 + 26, col, 0.035, 0.18, 2); s.fade(f, t, 0.35); self.ids.append(f)
            self.frame = f
        if title and t is not None:
            tt = s.label(x0 - 6, y0 - 40, title, fit(title, 22, x1 - x0), tcol, 0, 700, 0.12, "start"); s.fade(tt, t + 0.1)
            self.ids.append(tt); self.title = tt

    def x(self, i): return self.x0 + (self.x1 - self.x0) * (i + 0.5) / self.n
    def y(self, p):
        if FLIP: p = self.pmin + self.pmax - p
        return self.y1 - (self.y1 - self.y0) * (p - self.pmin) / (self.pmax - self.pmin)
    @property
    def cw(self): return min(70, (self.x1 - self.x0) / self.n * 0.56)

    def keep(self, *ids):
        self.ids += [i for i in ids if i]
        return ids[0] if len(ids) == 1 else ids

    def cs(self, cands, t, dt=0.1, i0=0, glow=True, op=1):
        """candles at index i0.., appearing one after another from t; returns ids (also in self.cids by index)"""
        ids = []
        for k, (o, h, l, c) in enumerate(cands):
            i = i0 + k
            col = UP if (c >= o) != FLIP else DOWN
            g = big_candle(self.s, round(self.x(i), 1), round(self.cw, 1), round(self.y(h), 1), round(self.y(o), 1),
                           round(self.y(c), 1), round(self.y(l), 1), 0, col, glow)
            self.s.fade(g, t + k * dt, 0.25, op); ids.append(g); self.cids[i] = g
        self.ids += ids
        return ids

    def closeline(self, closes, t, col=GOLD, d=1.0, i0=0, w=5):
        pts = " L ".join(f"{self.x(i0 + k):.1f} {self.y(c):.1f}" for k, c in enumerate(closes))
        p = self.s.path("M " + pts, col, w, style=f"filter:drop-shadow(0 0 8px {col})")
        self.s.draw(p, t, d)
        return self.keep(p)

    def poly(self, pts, t, col=WHITE, d=1.0, w=5, dash=""):
        """a swing path through (index, price) points, drawn over d seconds"""
        dd = " L ".join(f"{self.x(i):.1f} {self.y(p):.1f}" for i, p in pts)
        st = f"stroke-dasharray:{dash};" if dash else ""
        pid = self.s.path("M " + dd, col, w, style=st)
        if dash: self.s.fade(pid, t, d)
        else: self.s.draw(pid, t, d)
        return self.keep(pid)

    def line(self, p, i0, i1, col, t, label=None, side="right", dash="", w=4, d=0.5, size=22, lcol=None, above=True):
        """a level: grows from index i0 to i1 (floats allowed; i1 may be past the last candle)"""
        xa, xb = self.x(i0) - self.cw * 0.6, self.x(i1)
        ln = grow(self.s, xa, xb, self.y(p), col, t, w, dash, d)
        ids = [ln]
        if FLIP: above = not above
        if label:
            yy = self.y(p) + (-14 if above else 32)
            if side == "right":
                tx = self.s.label(xb, yy, label, fit(label, size, 420), lcol or col, 0, 800, 0.06, "end")
            elif side == "left":
                tx = self.s.label(xa, yy, label, fit(label, size, 420), lcol or col, 0, 800, 0.06, "start")
            else:
                tx = self.s.label((xa + xb) / 2, yy, label, fit(label, size, 420), lcol or col, 0, 800, 0.06)
            self.s.fade(tx, t + d * 0.6, 0.3); ids.append(tx)
        self.ids += ids
        return ids

    def ring(self, i, p, t, r=26, col=GOLD):
        c = ring(self.s, self.x(i), self.y(p), r, col); self.s.pop(c, t, 0.4, 0.4)
        return self.keep(c)

    def xm(self, i, p, t, r=22, dx=0):
        m = xmark(self.s, self.x(i) + dx, self.y(p), r, RED, 7); self.s.draw(m, t, 0.3)
        return self.keep(m)

    def ok(self, i, p, t, r=22, dx=0):
        m = check(self.s, self.x(i) + dx, self.y(p), r, GOLD, 7); self.s.draw(m, t, 0.3)
        return self.keep(m)

    def arr(self, i0, p0, i1, p1, t, col=GOLD, w=5, head=20):
        a = arrow(self.s, self.x(i0), self.y(p0), self.x(i1), self.y(p1), col, w, head); show_arrow(self.s, a, t)
        self.ids += list(a)
        return a

    def zone(self, p0, p1, i0, i1, col, t, fop=0.18, dash=""):
        z = rbox(self.s, self.x(i0) - self.cw * 0.6, self.y(max(p0, p1)), self.x(i1), self.y(min(p0, p1)), col, fop, 0.9, 2.5, 0, dash)
        self.s.fade(z, t, 0.35)
        return self.keep(z)

    def txt(self, i, p, text, t, col=WHITE, size=24, anchor="middle", dy=0, dx=0, maxw=420, weight=800):
        if FLIP and dy: dy = -dy + (12 if dy < 0 else -12)
        tx = self.s.label(self.x(i) + dx, self.y(p) + dy, text, fit(text, size, maxw), col, 0, weight, 0.06, anchor)
        self.s.fade(tx, t, 0.3, y=8)
        return self.keep(tx)

    def chip(self, i, p, text, t, fill=GOLD, tcol="#111", size=20, dy=0, dx=0):
        if FLIP: dy = -dy
        c = self.s.pill(self.x(i) + dx, self.y(p) + dy, text, fill, tcol, size, 0, False); self.s.pop(c, t, 0.35, 0.6)
        return self.keep(c)

    def vline(self, i, t, col=GREY, dash="8 8", w=2, label=None):
        v = self.s.raw(f'<line id="@ID@" x1="{self.x(i):.1f}" y1="{self.y0 - 10:.1f}" x2="{self.x(i):.1f}" y2="{self.y1 + 10:.1f}" '
                       f'stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" style="opacity:0"/>', "vl")
        self.s.fade(v, t, 0.3)
        ids = [v]
        if label:
            ids.append(self.txt(i, self.pmax, label, t, col, 18, dy=-4))
        self.ids += [v]
        return v

    def clear(self, t, d=0.3, ids=None):
        for i in (ids if ids is not None else self.ids):
            out(i, t, d)

    def dim(self, ids, t, to=0.25, d=0.4):
        for i in ids:
            tl(f'tl.to("#{i}", {{opacity: {to}, duration: {d}}}, {t:.3f});')

    def recolor(self, i, col, t, d=0.3):
        tl(f'tl.to("#{i}", {{attr: {{stroke: "{col}"}}, duration: {d}}}, {t:.3f});')


def pulse_(i, t, n=2):
    otm.pulse(i, t, n, 0.35, 0.3)


def swap(s, a, b, t):
    """fade a out, b in"""
    out(a, t, 0.25); s.fade(b, t + 0.2, 0.3)


# ------------------------------------------------------------------------------------------------ scene chrome
def tag(s):
    return s.label(540, 322, L(f"MSNR DEEP DIVE  ·  {EP['n']}/{TOT}", f"MSNR เจาะลึก  ·  {EP['n']}/{TOT}"), 26, GOLD, 1, 700, 0.2)


def head(s, text, t, fill=WHITE):
    p = s.pill(540, 432, text, fill, "#0b0b0b", 28); s.pop(p, t, 0.4, 0.5)
    return p


def section(o, c, en, th, fill=WHITE):
    s = S(o, c)
    tag(s); head(s, L(en, th), o + 0.15, fill)
    subs(s, o, c)
    cue(o + 0.05, "whoosh-short_1", -26)
    return s


def wrong_right(s, t, x=(130, 520, 560, 950), y0=600, y1=1120, n=7, pmin=0, pmax=100):
    """two panels: WRONG (red) on the left, RIGHT (gold) on the right; returns (left, right) panels"""
    a = P(s, x[0], x[1], y0, y1, n, pmin, pmax, t, None, True, RED)
    b = P(s, x[2], x[3], y0, y1, n, pmin, pmax, t, None, True, GOLD)
    la = s.pill((x[0] + x[1]) / 2, y0 - 62, L("WRONG", "ผิด"), RED, "#fff", 24, 0, False); s.pop(la, t + 0.1, 0.35, 0.6)
    lb = s.pill((x[2] + x[3]) / 2, y0 - 62, L("RIGHT", "ถูก"), GOLD, "#111", 24, 0, False); s.pop(lb, t + 0.2, 0.35, 0.6)
    a.ids.append(la); b.ids.append(lb)
    return a, b


def note(s, text, t, y=1470, col=GOLD, size=30):
    i = s.label(540, y, text, fit(text, size, 860), col, 0, 800, 0.06); s.fade(i, t, 0.35, y=10)
    return i


# ------------------------------------------------------------------------------------------------ subtitles
def _chunks():
    ws = G["words"]; ch, cur, n = [], [], 0
    for k, w in enumerate(ws):
        txt = w["text"]
        cur.append(k)
        n += len(txt) + 1
        thai = any(0x0E00 <= ord(c) <= 0x0E7F for c in txt)
        lim = 22 if thai else 24
        end = txt[-1:] in ".,:;?!" or n >= lim or len(cur) >= (2 if thai else 4)
        if k + 1 < len(ws) and ws[k + 1]["start"] - w["end"] > 0.35: end = True
        if k + 1 in G["marks"].values(): end = True
        if end:
            ch.append(cur); cur, n = [], 0
    if cur: ch.append(cur)
    return ch


def subs(s, o, c, y=CAP_Y):
    """word-synced subtitles for the chunks that start inside [o, c): white, the word being spoken turns gold"""
    ws = G["words"]
    if "CH" not in G: G["CH"] = _chunks()
    chs = G["CH"]
    for n_, idx in enumerate(chs):
        t0 = W(idx[0]) - 0.05
        if not (o <= t0 < c): continue
        t1 = W(chs[n_ + 1][0]) - 0.08 if n_ + 1 < len(chs) else WE(idx[-1]) + 0.4
        t1 = min(t1, c - 0.05, WE(idx[-1]) + 1.2)
        text = " ".join(ws[k]["text"] for k in idx)
        thai = TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text)
        fam, wt, k_ = ("Kanit", 700, 1.1) if thai else ("Montserrat", 800, 1.0)
        size = fit(text.upper() if not thai else text, 46, 900)
        spans, sids = "", []
        for j, k in enumerate(idx):
            sid = s.uid("sw"); sids.append((sid, W(k)))
            word = ws[k]["text"] if thai else ws[k]["text"].upper()
            spans += f'<tspan id="{sid}" fill="#ffffff">{word}{"" if j == len(idx) - 1 else " "}</tspan>'
        g = s.raw(f'<text id="@ID@" x="540" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="{wt}" font-size="{round(size * k_)}" '
                  f'letter-spacing="{0 if thai else 0.02}em" stroke="#000" stroke-width="9" stroke-linejoin="round" paint-order="stroke" '
                  f'style="opacity:0">{spans}</text>', "sb")
        tl(f'tl.set("#{g}", {{opacity: 1}}, {t0:.3f});')
        tl(f'tl.set("#{g}", {{opacity: 0}}, {t1:.3f});')
        for sid, tw_ in sids:
            tl(f'tl.set("#{sid}", {{attr: {{fill: "{GOLD}"}}}}, {tw_:.3f});')
            tl(f'tl.set("#{sid}", {{attr: {{fill: "#ffffff"}}}}, {tw_ + 0.45:.3f});')


# ------------------------------------------------------------------------------------------------ page
def write():
    """otm.write with every scene wrapped into the safe box (translate(2,-120) scale(0.9)) and the corner mark moved"""
    otm.write()
    p = f"{G['ROOT']}/index.html"
    h = open(p).read()
    a = h.index('<g id="dust">'); b = h.index("</svg>")
    dust_end = h.index("</g>", a) + 4
    h = h[:dust_end] + '\n<g transform="translate(2,-120) scale(0.9)">' + h[dust_end:b] + "</g>\n      " + h[b:]
    h = h.replace("#mark { position: absolute; left: 495px; top: 1560px; width: 90px;", "#mark { position: absolute; left: 447.5px; top: 1284px; width: 81px;")
    open(p, "w").write(h)


# ------------------------------------------------------------------------------------------------ the worked example
def example(s, cs, lvl, touch, entry, stop, tgt, mk_, sell=True, pmin=34, pmax=78, n=16, band=None, lvl_i=3, tgt_i=7,
            lab_lvl=("FRESH LEVEL", "ระดับที่ยังเฟรช"), lab_tgt=("NEXT FRESH LEVEL", "ระดับเฟรชถัดไป"),
            lab_stop=("STOP · WICK TIP + SPREAD", "SL · ปลายไส้ + สเปรด"), lab_conf=None, d1_cs=None, ltf=None, rr=True, d1_lab=None):
    """D1 storyline inset (top left), 4H main chart, 1H confirmation inset (top right), entry / stop / target / boxes.
    cs: main candles (the last one is the touch candle at index `touch`); lvl: level price (or band=(lo, hi));
    mk_: {step: mark} for steps htf, level, conf, entry, stop, target, rr (a missing step is skipped)."""
    def T_(k, off=0.0):
        if k not in mk_: return None
        v = mk_[k]
        return T(v[0], v[1] + off) if isinstance(v, tuple) else T(v, off)
    up = not sell
    if "htf" in mk_:
        d = P(s, 160, 480, 560, 700, 8, 45, 86, T_("htf"), L("D1 · STORYLINE", "D1 · สตอรี่ไลน์"))
        d.cs(d1_cs or (mk([80, 74, 76, 66, 68, 58, 60, 50], start=82, w=1.5) if sell else mk([50, 56, 54, 64, 62, 72, 70, 80], start=48, w=1.5)),
             T_("htf", 0.1), 0.05, glow=False)
        dl = d1_lab or (("DOWN", "ขาลง", RED) if sell else ("UP", "ขาขึ้น", UP))
        d.arr(0.3, 84 if sell else 47, 7.3, 54 if sell else 80, T_("htf", 0.7), dl[2], 5, 18)
        d.chip(5.5 if sell else 2.0, 80, L(dl[0], dl[1]), T_("htf", 1.0), dl[2], "#fff", 18)
    t0 = T_("level") or T_("htf")
    m = P(s, 170, 910, 800, 1180, n, pmin, pmax, t0 - 0.6, "XAUUSD 4H  ·  " + L("EXAMPLE ONLY", "ตัวอย่างเท่านั้น"))
    m.cs(cs[:touch], t0 - 0.5, 0.04)
    if band:
        lv = [m.zone(band[0], band[1], lvl_i, n - 0.2, GOLD, t0, 0.28)]
        lt = m.txt(n - 2.2, band[1] if sell else band[0], L(*lab_lvl), t0 + 0.4, GOLD, 20, dy=(-14 if not up else 30))
        lv.append(lt)
    else:
        lv = m.line(lvl, lvl_i, n - 0.2, GOLD, t0, L(*lab_lvl), w=4, above=sell, size=20)
    lt_ = m.line(tgt, tgt_i, n - 0.2, LBLUE, t0 + 0.4, L(*lab_tgt), w=4, above=not sell, size=20)
    tt = T_("touch") or t0 + 1.0
    m.cs(cs[touch:touch + 1], tt, 0, touch)
    hi_lo = cs[touch][1] if sell else cs[touch][2]
    m.ring(touch, hi_lo, tt + 0.5, 20)
    if "conf" in mk_:
        h = P(s, 590, 910, 560, 700, 6, 55 if sell else 56, 75 if sell else 80, T_("conf"), L("1H · CONFIRMATION", "1H · สัญญาณยืนยัน"))
        lt2 = ltf or ([(62, 65, 61, 64), (64, 68, 63, 67), (67, 71, 66, 70), (70, 73.5, 69, 71), (71, 72, 63, 63.5)] if sell else
                      [(71, 72, 68, 69), (69, 70, 65, 66), (66, 67, 62, 63), (63, 64, 59.5, 62), (62, 71, 61.5, 70.5)])
        h.cs(lt2[:4], T_("conf", 0.1), 0.08, glow=False)
        h.cs([lt2[4]], T_("conf", 0.8), 0, 4)
        h.zone(min(lt2[3][2], lt2[4][2]) - 0.5, max(lt2[3][1], lt2[4][1]) + 0.5, 3, 4.5, GOLD, T_("conf", 1.1), 0.12)
        lc = lab_conf or (("BEARISH ENGULFING", "แท่งกลืนกินขาลง") if sell else ("BULLISH ENGULFING", "แท่งกลืนกินขาขึ้น"))
        h.chip(1.6, 57.5 if sell else 78, L(*lc), T_("conf", 1.3), GOLD, "#111", 16)
        con = s.raw(f'<line id="@ID@" x1="{m.x(touch):.0f}" y1="{m.y(hi_lo) + (-26 if sell else 26):.0f}" x2="{h.x(3.5):.0f}" y2="{h.y1 + 28:.0f}" '
                    f'stroke="{GOLD}" stroke-width="2" stroke-dasharray="6 6" style="opacity:0"/>', "cn")
        s.fade(con, T_("conf", 0.4), 0.3, 0.7)
    if "entry" in mk_:
        if not band: out(lv[1], T_("entry", -0.1))
        else: out(lv[1], T_("entry", -0.1))
        m.line(entry, touch + 0.4, n - 0.2, WHITE, T_("entry"), L("ENTRY · NEXT OPEN", "เข้า · ราคาเปิดถัดไป"), above=not sell, size=20)
    if "stop" in mk_:
        m.line(stop, touch + 0.4, n - 0.2, RED, T_("stop"), L(*lab_stop), above=sell, size=20)
        m.zone(entry, stop, touch + 0.4, n - 0.2, RED, T_("stop", 0.5), 0.22)
    if "target" in mk_:
        m.zone(tgt, entry, touch + 0.4, n - 0.2, UP, T_("target", 0.2), 0.12)
        pulse_(lt_[0], T_("target", 0.4))
    if rr and "rr" in mk_:
        note(s, L("RISK : REWARD  ≥  1 : 2", "ความเสี่ยง : ผลตอบแทน  ≥  1 : 2"), T_("rr"), 1470, GOLD, 34)
    return m


def tiles(s, specs, y0=620, y1=980, xs=((160, 360), (440, 640), (720, 920))):
    """recap tiles: specs = [(mark, candles, pmin, pmax, draw(p, t), (top_en, top_th), (bot_en, bot_th))]"""
    for k, ((x0, x1), spec) in enumerate(zip(xs, specs)):
        key, cs, pmin, pmax, fn, top, bot = spec[:7]
        t = T(key)
        p = P(s, x0, x1, y0, y1, spec[7] if len(spec) > 7 else max(1, len(cs)), pmin, pmax, t, None, True, GOLD)
        if cs: p.cs(cs, t + 0.1, 0.08, glow=False)
        if fn: fn(p, t)
        a1 = s.label((x0 + x1) / 2, y1 + 70, L(*top), fit(L(*top), 26, 240), WHITE, 0, 800, 0.04); s.fade(a1, t + 0.2)
        a2 = s.label((x0 + x1) / 2, y1 + 106, L(*bot), fit(L(*bot), 26, 240), GOLD, 0, 800, 0.04); s.fade(a2, t + 0.3)
        num = s.label((x0 + x1) / 2, y0 - 30, str(k + 1), 30, GOLD, 0, 800); s.fade(num, t)


def next_up(s, tn):
    if EP.get("nxt"):
        a = s.label(540, 1180, L(f"NEXT  ·  {EP['n'] + 1}/{TOT}", f"ตอนต่อไป  ·  {EP['n'] + 1}/{TOT}"), 26, GREY, 0, 700, 0.2); s.fade(a, tn)
        b = s.label(540, 1250, L(*EP["nxt"]), fit(L(*EP["nxt"]), 56, 860), GOLD, 0, 800, 0.04); s.pop(b, tn + 0.2, 0.4, 0.6)
    else:
        b = s.label(540, 1230, L("SERIES COMPLETE  ·  12/12", "จบซีรีส์  ·  12/12"), 44, GOLD, 0, 800, 0.06); s.pop(b, tn + 0.2, 0.4, 0.6)
    cue(tn, "whoosh-long_1", -24)


def pick(s, t_pick, t_p2, text=("PICK ONE RULE · KEEP IT", "เลือกกฎเดียว · ใช้ให้สม่ำเสมอ"), y=1225):
    note(s, L("NO SOURCE SHOWS A TESTED WIN RATE", "ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว"), t_pick, 1470, GREY, 24)
    p = s.pill(540, y, L(*text), GOLD, "#111", 28); s.pop(p, t_p2, 0.4, 0.5)
    cue(t_p2, "swell_1", -24)


def wr_step(s, a, b, t, title, n_prev=None):
    """caption line under a wrong/right pair; fades the previous one"""
    if n_prev: out(n_prev, t - 0.1)
    n_ = s.label(540, 1210, L(*title), fit(L(*title), 30, 860), WHITE, 0, 800, 0.06); s.fade(n_, t)
    return n_


def gap_cs(pairs):
    """explicit candles that need not connect: [(o, h, l, c), ...] (returned unchanged, for readability)"""
    return list(pairs)
