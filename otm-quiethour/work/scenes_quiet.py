"""OTM 'The quiet hour' (landscape 16:9, voice-free: on-screen text + music, usual dark-gold OTM look).
Our own script and line drawings. Techniques learned from a reference clip (references/helloworld-price-of-success.md):
a one-word chapter title over every beat, a simple line-art figure, two colours with a fixed meaning
(gold = building, warm grey = fun now), small counters that carry the story, a two-line chart. Nothing copied."""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-streak/work")
from scenes_streakw import *       # S, tl, cue, K, L, TH, g, out, W_, DIM, FAINT, subs_w, outro_w, star_svg, colours
from geng import set_text

WARM, BULB = "#8d7a68", "#c9965a"          # "fun now": warm grey figures, soft warm bulbs


def tag(s):
    i = s.label(90, 70, L("OTM  ·  MINDSET", "OTM  ·  ข้อคิด"), 26, GOLD, 0, 700, 0.2, "start"); s.fade(i, s.o + 0.1, 0.4)


def chapter(s, text, t, prev=None):
    """the one-word chapter title at the top of the beat (replaces the previous one)"""
    if prev:
        for i in prev: out(i, t - 0.05, 0.2)
    a = s.label(960, 196, text, 60, W_, 0, 800, 0.18); s.fade(a, t, 0.35, y=-14)
    b = s.path("M 910 232 L 1010 232", GOLD, 5); tl(f'tl.set("#{b}", {{opacity: 1}}, {t:.3f});'); s.draw(b, t + 0.1, 0.4)
    cue(t, "whoosh-short_3", -30)
    return (a, b)


def _p(pts, x, y, k):
    return " ".join(f"{c} {x + dx * k:.1f} {y + dy * k:.1f}" for c, dx, dy in pts)


def seated(x, y, k=1.0, col=W_, glow=True):
    """line-art figure on a chair at a desk with a laptop, facing right; (x, y) = floor under the chair"""
    sw = 6
    fig = _p((("M", -20, -120), ("L", -5, -230)), x, y, k)                                   # torso
    legs = _p((("M", -20, -120), ("L", 60, -120), ("L", 60, 0)), x, y, k)
    arm = _p((("M", -5, -205), ("L", 45, -165), ("L", 110, -162)), x, y, k)
    chair = _p((("M", -75, -235), ("L", -62, -112), ("L", 20, -112), ("M", -55, -112), ("L", -55, 0), ("M", 12, -112), ("L", 12, 0)), x, y, k)
    desk = _p((("M", 80, -150), ("L", 330, -150), ("M", 100, -150), ("L", 100, 0), ("M", 310, -150), ("L", 310, 0)), x, y, k)
    lap = _p((("M", 120, -152), ("L", 215, -152), ("L", 245, -250)), x, y, k)
    halo = (f'<circle cx="{x + 200 * k:.1f}" cy="{y - 205 * k:.1f}" r="{95 * k:.1f}" fill="url(#qglow)"/>' if glow else "")
    return (halo +
            f'<path d="{chair}" fill="none" stroke="{DIM}" stroke-width="{sw * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{desk}" fill="none" stroke="{DIM}" stroke-width="{sw * k:.1f}" stroke-linecap="round"/>'
            f'<path d="{fig} {legs} {arm}" fill="none" stroke="{col}" stroke-width="{sw * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{x + 2 * k:.1f}" cy="{y - 262 * k:.1f}" r="{26 * k:.1f}" fill="none" stroke="{col}" stroke-width="{sw * k:.1f}"/>'
            f'<path d="{lap}" fill="none" stroke="{GOLD}" stroke-width="{sw * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def stander(x, y, k=1.0, col=WARM, arms_up=False):
    sw = 5 * k
    arm = (f"M {x} {y - 130 * k:.1f} L {x - 34 * k:.1f} {y - 178 * k:.1f} M {x} {y - 130 * k:.1f} L {x + 34 * k:.1f} {y - 178 * k:.1f}" if arms_up else
           f"M {x} {y - 130 * k:.1f} L {x - 30 * k:.1f} {y - 82 * k:.1f} M {x} {y - 130 * k:.1f} L {x + 30 * k:.1f} {y - 82 * k:.1f}")
    return (f'<circle cx="{x}" cy="{y - 172 * k:.1f}" r="{22 * k:.1f}" fill="none" stroke="{col}" stroke-width="{sw:.1f}"/>'
            f'<path d="M {x} {y - 150 * k:.1f} L {x} {y - 70 * k:.1f} M {x} {y - 70 * k:.1f} L {x - 26 * k:.1f} {y} M {x} {y - 70 * k:.1f} L {x + 26 * k:.1f} {y} {arm}" '
            f'fill="none" stroke="{col}" stroke-width="{sw:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def party(x, y, k=1.0):
    """three warm-grey figures under a string of soft bulbs"""
    xs = [x - 110 * k, x, x + 110 * k]
    out_ = "".join(stander(xx, y, k, WARM, arms_up=(n == 1)) for n, xx in enumerate(xs))
    y0 = y - 260 * k
    out_ += (f'<path d="M {x - 200 * k:.1f} {y0:.1f} Q {x:.1f} {y0 + 60 * k:.1f} {x + 200 * k:.1f} {y0:.1f}" fill="none" stroke="{DIM}" stroke-width="{3 * k:.1f}"/>')
    for n in range(7):
        f = n / 6; bx = x - 200 * k + 400 * k * f; by = y0 + 60 * k * 2 * f * (1 - f) * 2 * 0.5 + 8 * k
        out_ += f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{7 * k:.1f}" fill="{BULB}" opacity="0.85"/>'
    return out_


def defs(s):
    s.raw('<defs id="@ID@"><radialGradient id="qglow"><stop offset="0" stop-color="rgb(232,194,106)" stop-opacity="0.38"/>'
          '<stop offset="1" stop-color="rgb(232,194,106)" stop-opacity="0"/></radialGradient></defs>', "df")


def strike(s, x0, x1, y, t, col=GOLD):
    p = s.path(f"M {x0} {y} L {x1} {y}", col, 6); tl(f'tl.set("#{p}", {{opacity: 1}}, {t:.3f});'); s.draw(p, t, 0.35)
    cue(t, "tick-crisp_2", -30)
    return p


def hook(o, c):
    s = S(o, c, first=True); defs(s); tag(s); subs_w(s, o, c)
    ch = chapter(s, L("LUCKY?", "โชคดี?"), o + 0.15)
    sp = s.spot(960, 0, "232,194,106", 46, 210, 840); s.fade(sp, o + 0.1, 0.5)
    fg = g(s, stander(960, 840, 2.3, W_), "fg"); s.fade(fg, o + 0.15, 0.4, y=16)
    stars = []
    for n, (x, y, r) in enumerate(((780, 420, 18), (1150, 390, 24), (1210, 560, 14), (720, 600, 12))):
        st = g(s, star_svg(x, y, r, GOLD), "st"); s.pop(st, o + 0.5 + n * 0.12, 0.35, 0.3); stars.append(st)
    cue(o + 0.5, "pop_1", -30)
    lk = s.pill(1460, 470, L("LUCK", "โชค"), W_, "#0b0b0b", 40); s.pop(lk, o + 0.9, 0.4, 0.5)
    # reveal: not luck, quiet
    tR = K("reveal")
    ch = chapter(s, L("QUIET", "เงียบ"), tR, ch)
    strike(s, 1380, 1540, 470, tR + 0.25, RED)
    for st in stars: out(st, tR + 0.2, 0.4)
    tl(f'tl.to("#{sp}", {{opacity: 0.25, duration: 0.6}}, {tR:.3f});')
    mn = g(s, f'<path d="M 520 330 A 60 60 0 1 0 580 420 A 46 46 0 1 1 520 330 Z" fill="{GOLD}"/>', "mn"); s.fade(mn, tR + 0.4, 0.5)
    qh = s.pill(1460, 590, L("QUIET HOURS", "ชั่วโมงเงียบ ๆ"), GOLD, "#111", 40); s.pop(qh, tR + 0.8, 0.4, 0.5)
    cue(tR + 0.8, "swell_1", -26)


def alone(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    ch = chapter(s, L("9 PM", "สามทุ่ม"), o + 0.1)
    ph = g(s, f'<rect x="300" y="330" width="210" height="380" rx="28" fill="none" stroke="{DIM}" stroke-width="5"/>'
              f'<path d="M 375 352 L 435 352" stroke="{DIM}" stroke-width="5" stroke-linecap="round"/>', "ph"); s.fade(ph, o + 0.1, 0.4)
    bubs = []
    for n, (x, w) in enumerate(((330, 140), (370, 110), (330, 150))):
        b = g(s, f'<rect x="{x}" y="{400 + n * 80}" width="{w}" height="54" rx="20" fill="#2a2e33"/>', "bb"); s.pop(b, o + 0.35 + n * 0.25, 0.3, 0.5)
        bubs.append(b); cue(o + 0.35 + n * 0.25, "pop_2", -32)
    gl = s.label(405, 770, L("GROUP CHAT", "แชตกลุ่ม"), 28, DIM, 0, 800, 0.12); s.fade(gl, o + 0.3, 0.4)
    tX = o + 1.9
    for b in bubs: out(b, tX, 0.3)
    tl(f'tl.to("#{ph}", {{opacity: 0.35, duration: 0.4}}, {tX:.3f});')
    off = s.pill(405, 520, L("OFF", "ปิด"), W_, "#0b0b0b", 34); s.pop(off, tX + 0.1, 0.4, 0.5); cue(tX + 0.1, "click_1", -24)
    # one hour at the desk
    tD = K("desk")
    ch = chapter(s, L("ONE HOUR", "หนึ่งชั่วโมง"), tD, ch)
    fg = g(s, seated(800, 860, 1.25, W_), "sd"); s.fade(fg, tD + 0.1, 0.5, y=20)
    ck = g(s, f'<circle cx="1560" cy="470" r="120" fill="none" stroke="{W_}" stroke-width="6"/>'
              f'<path d="M 1560 470 L 1490 470 M 1560 470 L 1560 380" stroke="{W_}" stroke-width="7" stroke-linecap="round"/>', "ck")
    s.fade(ck, o + 0.3, 0.4)
    arc = s.path("M 1560 335 A 135 135 0 1 1 1559.9 335", GOLD, 8); tl(f'tl.set("#{arc}", {{opacity: 1}}, {tD + 0.3:.3f});')
    span = max(1.5, c - tD - 0.8); s.draw(arc, tD + 0.3, span, "none")
    tm = s.label(1560, 680, "21:00", 54, W_, 0, 800, 0.04); s.fade(tm, o + 0.3, 0.4)
    for n, v in enumerate(("21:15", "21:30", "21:45", "22:00")):
        set_text(tm, v, tD + 0.3 + span * (n + 1) / 4)
    tl(f'tl.to("#{tm}", {{fill: "{GOLD}", duration: 0.3}}, {tD + 0.3 + span:.3f});')


def days(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    ch = chapter(s, L("BUILD", "สร้าง"), o + 0.1)
    fg = g(s, seated(500, 860, 1.15, W_), "sd"); s.fade(fg, o + 0.1, 0.4)
    cal = g(s, f'<rect x="1230" y="310" width="340" height="320" rx="22" fill="#0b0b0b" stroke="{W_}" stroke-width="6"/>'
               f'<path d="M 1230 380 L 1570 380" stroke="{W_}" stroke-width="5"/>'
               f'<path d="M 1310 290 L 1310 330 M 1490 290 L 1490 330" stroke="{W_}" stroke-width="8" stroke-linecap="round"/>', "cl")
    s.fade(cal, o + 0.1, 0.4)
    dl = s.label(1400, 360, L("DAY", "วันที่"), 28, GOLD, 0, 800, 0.2); s.fade(dl, o + 0.2, 0.4)
    num = s.label(1400, 560, "1", 150, W_, 0, 800, 0); s.fade(num, o + 0.2, 0.3)
    trk = g(s, f'<rect x="1180" y="770" width="440" height="22" rx="11" fill="{FAINT}"/>', "tk"); s.fade(trk, o + 0.2, 0.4)
    bar = s.raw(f'<rect id="@ID@" x="1180" y="770" width="440" height="22" rx="11" fill="{GOLD}" style="opacity:0"/>', "br")
    tl(f'tl.set("#{bar}", {{opacity: 1, scaleX: 0.02, transformOrigin: "0% 50%"}}, {o + 0.2:.3f});')
    n1 = s.label(1400, 715, L("NOTHING", "ไม่มีอะไร"), 34, DIM, 0, 800, 0.14); s.fade(n1, o + 0.6, 0.4)
    t30 = K("day30")
    for k in range(2, 31): set_text(num, str(k), t30 + 0.6 * (k - 2) / 28)
    cue(t30, "tick-crisp_1", -30)
    tl(f'tl.to("#{bar}", {{scaleX: 0.06, duration: 0.6, ease: "power1.out"}}, {t30:.3f});')
    out(n1, t30, 0.2)
    n2 = s.label(1400, 715, L("STILL NOTHING", "ยังไม่มีอะไร"), 34, DIM, 0, 800, 0.14); s.fade(n2, t30 + 0.3, 0.4)
    t90 = K("day90")
    for k in range(31, 91, 2): set_text(num, str(k), t90 + 0.7 * (k - 31) / 60)
    set_text(num, "90", t90 + 0.72)
    cue(t90, "tick-crisp_2", -30)
    tl(f'tl.to("#{bar}", {{scaleX: 0.2, duration: 0.8, ease: "power2.out"}}, {t90:.3f});')
    out(n2, t90, 0.2)
    w = s.pill(1400, 715, L("ONE SMALL WIN", "ชนะเล็ก ๆ หนึ่งครั้ง"), GOLD, "#111", 34); s.pop(w, t90 + 0.8, 0.4, 0.5)
    cue(t90 + 0.8, "pop_1", -24)
    tl(f'tl.to("#{num}", {{fill: "{GOLD}", duration: 0.3}}, {t90 + 0.8:.3f});')


def cost(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    chapter(s, L("THE PRICE", "ราคาที่จ่าย"), o + 0.1)
    pt = g(s, party(470, 830, 1.45), "pt"); s.fade(pt, o + 0.2, 0.5)
    me = g(s, seated(1330, 870, 0.85, GOLD), "me"); s.fade(me, o + 0.4, 0.5)
    for key, y, en, th in (("p1", 380, "FRIDAY NIGHTS OUT", "คืนวันศุกร์ที่ออกไปเที่ยว"), ("p2", 490, 'BEING THE "FUN ONE"', 'การเป็นคน "สนุก" ของกลุ่ม')):
        t = K(key)
        p = s.pill(1330, y, L(en, th), "#2a2e33", "#d6d9de", 36, 0, False); s.pop(p, t + 0.05, 0.4, 0.6); cue(t, "whoosh-short_1", -30)
        hw = tw(L(en, th), round(36 * (1.1 if TH() else 1)), 0 if TH() else 0.06) / 2 + 30
        strike(s, round(1330 - hw), round(1330 + hw), y, t + 0.9)


def chart(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    ch = chapter(s, L("WORTH IT?", "คุ้มไหม?"), o + 0.1)
    qm = s.label(960, 640, "?", 260, GOLD, 0, 800, 0); s.pop(qm, o + 0.3, 0.5, 0.4); cue(o + 0.3, "swell_2", -26)
    tC = K("curve")
    out(qm, tC - 0.1, 0.25)
    ch = chapter(s, L("TWO LINES", "สองเส้น"), tC, ch)
    ax = s.path("M 420 330 L 420 820 L 1500 820", DIM, 4, drawn=True, style="opacity:0"); s.fade(ax, tC, 0.4)
    a1 = s.label(420, 868, L("TODAY", "วันนี้"), 26, DIM, 0, 800, 0.14, "start"); s.fade(a1, tC + 0.1, 0.4)
    a2 = s.label(1500, 868, L("YEARS LATER", "หลายปีต่อมา"), 26, DIM, 0, 800, 0.14, "end"); s.fade(a2, tC + 0.1, 0.4)
    nt = s.label(1830, 150, L("ILLUSTRATION · NOT REAL DATA", "ภาพประกอบ · ไม่ใช่ข้อมูลจริง"), 22, DIM, 0, 700, 0.12, "end"); s.fade(nt, tC + 0.3, 0.4)
    fun = s.path("M 420 640 C 560 610 640 655 780 638 S 1000 612 1140 642 S 1380 650 1500 636", BULB, 6)
    tl(f'tl.set("#{fun}", {{opacity: 1}}, {tC + 0.3:.3f});'); s.draw(fun, tC + 0.3, 1.0)
    fl = s.label(1520, 646, L("FUN NOW", "สนุกตอนนี้"), 30, BULB, 0, 800, 0.1, "start"); s.fade(fl, tC + 1.2, 0.4)
    tB = K("build")
    bd = s.path("M 420 812 C 820 805 1080 780 1260 690 S 1440 470 1500 330", GOLD, 8)
    tl(f'tl.set("#{bd}", {{opacity: 1}}, {tB:.3f});'); s.draw(bd, tB, 1.6, "power1.in")
    bl = s.label(1520, 340, L("BUILDING", "สร้างตัว"), 34, GOLD, 0, 800, 0.1, "start"); s.fade(bl, tB + 1.5, 0.4)
    cue(tB + 1.2, "swell_1", -26)
    tW = K("wrong")
    ch = chapter(s, L("THE FLAT PART", "ช่วงเส้นแบน"), tW, ch)
    tQ = K("quit")
    bx = s.path("M 436 590 L 1150 590 L 1150 812 L 436 812 Z", RED, 4, style="stroke-dasharray:14 10;opacity:0")
    s.fade(bx, tQ, 0.4)
    ql = s.label(793, 560, L("MOST PEOPLE QUIT HERE", "คนส่วนใหญ่ยอมแพ้ตรงนี้"), 32, W_, 0, 800, 0.1); s.pop(ql, tQ + 0.1, 0.4, 0.5)
    cue(tQ + 0.1, "land_1", -24)
    rg = g(s, f'<circle cx="1330" cy="610" r="34" fill="none" stroke="{GOLD}" stroke-width="5"/>', "rg"); s.pop(rg, tQ + 1.3, 0.4, 0.3)
    pulse(rg, tQ + 1.7, 3, 0.3)


def cta(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    chapter(s, L("TONIGHT", "คืนนี้"), o + 0.1)
    ck = g(s, f'<circle cx="620" cy="500" r="150" fill="none" stroke="{W_}" stroke-width="6"/>'
              f'<path d="M 620 500 L 530 500 M 620 500 L 620 385" stroke="{W_}" stroke-width="8" stroke-linecap="round"/>', "ck")
    s.fade(ck, o + 0.1, 0.4)
    arc = s.path("M 620 330 A 170 170 0 1 1 619.9 330", GOLD, 10); tl(f'tl.set("#{arc}", {{opacity: 1}}, {o + 0.4:.3f});'); s.draw(arc, o + 0.4, 1.6, "none")
    hl = s.label(620, 760, L("1 HOUR", "1 ชั่วโมง"), 44, GOLD, 0, 800, 0.08); s.fade(hl, o + 1.6, 0.4)
    tG = K("guard")
    xs, ys = [1180 + 90 * (k % 6) for k in range(30)], [380 + 82 * (k // 6) for k in range(30)]
    ring = g(s, "".join(f'<circle cx="{x}" cy="{y}" r="24" fill="none" stroke="{FAINT}" stroke-width="4"/>' for x, y in zip(xs, ys)), "rg")
    s.fade(ring, tG, 0.4)
    span = min(2.2, max(1.0, c - tG - 1.0))
    for k, (x, y) in enumerate(zip(xs, ys)):
        d = g(s, f'<circle cx="{x}" cy="{y}" r="24" fill="{GOLD}"/>', "dd")
        tl(f'tl.fromTo("#{d}", {{opacity: 0}}, {{opacity: 1, duration: 0.1, immediateRender: false}}, {tG + 0.3 + span * k / 29:.3f});')
    for q in range(5): cue(tG + 0.3 + span * q / 5, "tick-crisp_1" if q % 2 else "tick-crisp_2", -32)
    dl = s.label(1405, 840, L("30 DAYS", "30 วัน"), 44, GOLD, 0, 800, 0.08); s.fade(dl, tG + 0.3 + span, 0.4)


def choose(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    chapter(s, L("YOUR CHOICE", "คุณเลือก"), o + 0.1)
    l = s.path("M 960 900 C 900 800 640 760 560 660", DIM, 7, style="stroke-dasharray:16 14;opacity:0;"); s.fade(l, o + 0.3, 0.5)
    r = s.path("M 960 900 C 1020 800 1280 760 1360 660", GOLD, 8); tl(f'tl.set("#{r}", {{opacity: 1}}, {o + 0.3:.3f});'); s.draw(r, o + 0.3, 0.8)
    a = g(s, party(560, 560, 0.85), "pa"); s.fade(a, o + 0.5, 0.4)
    al = s.pill(560, 620, L("FUN NOW", "สนุกตอนนี้"), "#2a2e33", "#d6d9de", 34, 0, False); s.pop(al, o + 0.6, 0.4, 0.5)
    b = g(s, seated(1290, 560, 0.7, GOLD) + star_svg(1500, 300, 26, GOLD), "pb"); s.fade(b, o + 0.9, 0.4)
    bl = s.pill(1360, 620, L("A DIFFERENT LIFE", "ชีวิตที่ต่างไป"), GOLD, "#111", 34); s.pop(bl, o + 1.0, 0.4, 0.5)
    cue(o + 0.3, "whoosh-short_1", -26); cue(o + 1.0, "pop_1", -26)


def wide_chunks():
    """landscape subtitles: whole short sentences on one line (up to 7 words / 40 letters EN, 3 phrases TH)"""
    ws = G["words"]; ch, cur, n = [], [], 0
    for k, w in enumerate(ws):
        txt = w["text"]; cur.append(k); n += len(txt) + 1
        thai = any(0x0E00 <= ord(c) <= 0x0E7F for c in txt)
        end = txt[-1:] in ".?!" or n >= (34 if thai else 40) or len(cur) >= (3 if thai else 7)
        if k + 1 in G["marks"].values(): end = True
        if end: ch.append(cur); cur, n = [], 0
    if cur: ch.append(cur)
    return ch


def build():
    G["CH"] = wide_chunks()
    k = lambda m: K(m) - 0.1
    hook(0, k("alone"))
    alone(k("alone"), k("day1"))
    days(k("day1"), k("cost"))
    cost(k("cost"), k("q"))
    chart(k("q"), k("cta"))
    cta(k("cta"), k("choose"))
    choose(k("choose"), k("order"))
    outro_w(k("order"))
