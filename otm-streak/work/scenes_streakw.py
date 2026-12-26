"""OTM 'the losing streak' (landscape 16:9, black-and-white line style: white strokes on black over a faint dot grid).
Our own script and drawings. All numbers come from probability math (40% win rate, win = +2, loss = -1;
chance of a run of 6+ losses somewhere in 100 trades = 87.3%, 8+ = 49.0%, exact dynamic-programming result)."""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-fish/work"); sys.path.insert(0, f"{REPO}/otm-grid/work")
from scenes_worm import *            # S, tl, cue, K, L, TH, colours, out, person, eng, g, check_svg
from gwide import subs_w, outro_w

W_, DIM, FAINT = "#ffffff", "#6b7078", "#2a2e33"


def tag_w(s):
    i = s.label(90, 70, L("OTM  ·  TRADING MINDSET", "OTM  ·  ข้อคิดเทรด"), 26, W_, 0, 700, 0.2, "start"); s.fade(i, s.o + 0.1, 0.4)


def dot(x, y, r=26, kind="empty"):
    """trade token: win = filled white circle; loss = hollow circle with an X; empty = faint ring"""
    if kind == "win":
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W_}"/>'
    if kind == "loss":
        d = r * 0.42
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W_}" stroke-width="4"/>'
                f'<path d="M {x - d:.1f} {y - d:.1f} L {x + d:.1f} {y + d:.1f} M {x + d:.1f} {y - d:.1f} L {x - d:.1f} {y + d:.1f}" stroke="{W_}" stroke-width="4" stroke-linecap="round"/>')
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{FAINT}" stroke-width="3"/>'


def tok(s, x, y, r, kind, t, sfx=None):
    i = g(s, dot(x, y, r, kind), "tk"); s.pop(i, t, 0.3, 0.3)
    if sfx: cue(t, sfx, -30)
    return i


def hook(o, c):
    s = S(o, c, first=True)
    tag_w(s); subs_w(s, o, c)
    xs = [420 + 120 * k for k in range(10)]
    ring = g(s, "".join(dot(x, 470, 34) for x in xs), "rg"); s.fade(ring, o + 0.05, 0.5)
    span = max(2.0, K("reveal") - o - 1.6)
    ts = []
    for k in range(6):
        t = o + 0.5 + span * k / 6
        ts.append(tok(s, xs[k], 470, 34, "loss", t, "tick-crisp_1" if k % 2 == 0 else "tick-crisp_2"))
    lb = s.label(960, 600, L("6 LOSSES IN A ROW", "แพ้ 6 ไม้ติด"), 46, W_, 0, 800, 0.08); s.fade(lb, o + 0.5 + span * 5 / 6 + 0.2, 0.4)
    q = s.pill(960, 760, L("QUIT THE SYSTEM", "เลิกใช้ระบบ"), W_, "#0b0b0b", 40); s.pop(q, o + 0.5 + span + 0.2, 0.4, 0.5)
    cue(o + 0.5 + span + 0.2, "land_1", -24)


def tenwins(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    cue(o, "whoosh-short_1", -26)
    hd = s.label(960, 210, L("THE SAME SYSTEM, 10 TRADES", "ระบบเดิม 10 ไม้"), 44, W_, 0, 800, 0.08); s.fade(hd, o + 0.1, 0.4)
    xs = [420 + 120 * k for k in range(10)]
    order = ["loss", "win", "loss", "loss", "win", "loss", "win", "loss", "loss", "win"]
    tF = K("four")
    toks = [tok(s, x, 360, 34, kd, tF + 0.08 * k, None) for k, (x, kd) in enumerate(zip(xs, order))]
    cue(tF, "pop_1", -26)
    wl = s.label(960, 460, L("4 WINS  ·  6 LOSSES", "ชนะ 4  ·  แพ้ 6"), 40, DIM, 0, 800, 0.1); s.fade(wl, tF + 0.9, 0.4)
    tM = K("math")
    bw = g(s, f'<rect x="720" y="580" width="120" height="200" fill="{W_}"/><path d="M 680 780 L 1240 780" stroke="{DIM}" stroke-width="3"/>', "bw")
    s.fade(bw, tM, 0.5, y=40)
    l1 = s.label(780, 562, L("WIN +2", "ชนะ +2"), 38, W_, 0, 800, 0.04); s.fade(l1, tM + 0.3, 0.4)
    bl = g(s, f'<rect x="1080" y="780" width="120" height="100" fill="none" stroke="{W_}" stroke-width="4" stroke-dasharray="10 8"/>', "bl")
    s.fade(bl, tM + 0.8, 0.5)
    l2 = s.label(1140, 760, L("LOSS −1", "แพ้ −1"), 38, DIM, 0, 800, 0.04); s.fade(l2, tM + 1.0, 0.4)
    ex = s.label(1830, 150, L("EXAMPLE NUMBERS · NOT A PROMISE", "ตัวเลขตัวอย่าง · ไม่ใช่คำสัญญา"), 22, DIM, 0, 700, 0.12, "end"); s.fade(ex, tM + 0.3, 0.4)


def sums(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    cue(o, "whoosh-short_2", -26)
    tT = K("ten")
    for k in range(4):
        b = g(s, f'<rect x="{360 + k * 90}" y="{460}" width="70" height="140" fill="{W_}"/>', "wb"); s.fade(b, tT + 0.15 * k, 0.3, y=30)
    p8 = s.label(555, 690, "+8", 110, W_, 0, 800, 0); s.pop(p8, tT + 0.8, 0.4, 0.5)
    tS = K("six")
    for k in range(6):
        b = g(s, f'<rect x="{1080 + k * 80}" y="{530}" width="60" height="70" fill="none" stroke="{W_}" stroke-width="4" stroke-dasharray="8 6"/>', "lb"); s.fade(b, tS + 0.1 * k, 0.3)
    m6 = s.label(1310, 690, "−6", 110, DIM, 0, 800, 0); s.pop(m6, tS + 0.8, 0.4, 0.5)
    tN = K("net")
    eq = s.label(960, 860, L("= +2 EVERY 10 TRADES", "= +2 ทุก 10 ไม้"), 64, GOLD, 0, 800, 0.04); s.pop(eq, tN + 0.1, 0.45, 0.5)
    cue(tN, "swell_1", -24)
    tQ = K("streak")
    q = s.label(960, 300, L("SO WHY DID 6 IN A ROW FEEL LIKE PROOF?", "แล้วทำไม แพ้ 6 ไม้ติด ถึงรู้สึกว่าระบบพัง?"), 44, W_, 0, 800, 0.04); s.fade(q, tQ, 0.4)


def hundred(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    cue(o, "whoosh-short_1", -26)
    x0, y0, sp = 300, 190, 68
    grid = g(s, "".join(dot(x0 + sp * (k % 10), y0 + sp * (k // 10), 20) for k in range(100)), "gd"); s.fade(grid, o + 0.1, 0.5)
    import random
    rnd = random.Random(7)
    kinds = ["win" if rnd.random() < 0.4 else "loss" for _ in range(100)]
    for k in range(43, 49): kinds[k] = "loss"            # the 6-in-a-row run (row 5, cols 4-9)
    kinds[42] = kinds[49] = "win"
    fill = max(1.5, K("p6") - o - 0.6)
    for k in range(100):
        i = g(s, dot(x0 + sp * (k % 10), y0 + sp * (k // 10), 20, kinds[k]), "gt")
        tl(f'tl.fromTo("#{i}", {{opacity: 0}}, {{opacity: 1, duration: 0.15, immediateRender: false}}, {o + 0.4 + fill * k / 100:.3f});')
    cue(o + 0.4, "tick_1", -30)
    lb0 = s.label(606, 930 - 40, L("100 TRADES", "100 ไม้"), 32, DIM, 0, 800, 0.12); s.fade(lb0, o + 0.6, 0.4)
    t6 = K("p6")
    hl = g(s, f'<rect x="{x0 + sp * 3 - 34}" y="{y0 + sp * 4 - 34}" width="{sp * 6}" height="68" rx="34" fill="none" stroke="{GOLD}" stroke-width="5"/>', "hl")
    s.pop(hl, t6, 0.4, 0.8)
    n6 = s.label(1470, 430, "87%", 150, W_, 0, 800, 0); s.pop(n6, t6 + 0.3, 0.45, 0.5)
    l6 = s.label(1470, 495, L("CHANCE OF 6 LOSSES IN A ROW", "โอกาสเจอ แพ้ 6 ไม้ติด"), 30, GOLD, 0, 800, 0.08); s.fade(l6, t6 + 0.5, 0.4)
    cue(t6 + 0.3, "swell_2", -24)
    t8 = K("p8")
    n8 = s.label(1470, 680, "49%", 110, DIM, 0, 800, 0); s.pop(n8, t8 + 0.1, 0.4, 0.5)
    l8 = s.label(1470, 735, L("8 IN A ROW · A COIN FLIP", "แพ้ 8 ไม้ติด · ครึ่งต่อครึ่ง"), 28, DIM, 0, 800, 0.08); s.fade(l8, t8 + 0.3, 0.4)


def normal(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    cue(o, "whoosh-short_2", -26)
    cal = g(s, f'<rect x="780" y="250" width="360" height="330" rx="22" fill="none" stroke="{W_}" stroke-width="5"/>'
               f'<path d="M 780 330 H 1140 M 860 220 V 280 M 1060 220 V 280" stroke="{W_}" stroke-width="5" stroke-linecap="round"/>'
               + "".join(f'<circle cx="{830 + 65 * (k % 5)}" cy="{375 + 60 * (k // 5)}" r="9" fill="{DIM}"/>' for k in range(15)), "cal")
    s.fade(cal, o + 0.1, 0.5, y=20)
    ok = g(s, f'<circle cx="1140" cy="580" r="54" fill="#000" stroke="{GOLD}" stroke-width="6"/>'
              f'<path d="M 1114 582 L 1134 602 L 1170 562" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>', "ok")
    s.pop(ok, o + 1.4, 0.4, 0.4); cue(o + 1.4, "click-confirm_1", -22)
    lb = s.label(960, 740, L("NOT FAILURE · THE MATH, ON SCHEDULE", "ไม่ใช่ล้มเหลว · คณิตศาสตร์ ที่มาตามนัด"), 48, W_, 0, 800, 0.05); s.fade(lb, o + 1.0, 0.4)
    tY = K("you")
    for i in (cal, ok, lb): out(i, tY - 0.1)
    card = g(s, f'<rect x="660" y="230" width="600" height="440" rx="24" fill="none" stroke="{W_}" stroke-width="5"/>'
                + "".join(f'<rect x="720" y="{300 + 90 * k}" width="44" height="44" rx="8" fill="none" stroke="{DIM}" stroke-width="4"/>'
                          f'<rect x="790" y="{314 + 90 * k}" width="{380 - 60 * k}" height="16" rx="8" fill="{FAINT}"/>' for k in range(4)), "cd")
    s.fade(card, tY, 0.4, y=20)
    tA = K("ask")
    for k in range(4):
        ck = g(s, f'<path d="M 728 {322 + 90 * k} L 740 {334 + 90 * k} L 760 {308 + 90 * k}" fill="none" stroke="{W_}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>', "ck")
        s.fade(ck, tA + 0.2 + 0.15 * k, 0.2)
    q = s.pill(960, 780, L("DID I FOLLOW MY RULES?", "ฉันทำตามกฎไหม?"), W_, "#0b0b0b", 44); s.pop(q, tA, 0.4, 0.5)
    cue(tA, "pop_2", -24)


def wrong(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    cue(o, "whoosh-short_1", -26)
    hd = s.label(960, 190, L("WHERE MOST TRADERS GO WRONG", "จุดที่เทรดเดอร์ส่วนใหญ่พลาด"), 48, W_, 0, 800, 0.05); s.fade(hd, o + 0.1, 0.4)
    tS = K("switch")
    ba = g(s, f'<rect x="260" y="330" width="560" height="300" rx="22" fill="none" stroke="{W_}" stroke-width="5"/>', "ba"); s.fade(ba, tS, 0.4)
    la = s.label(540, 390, L("SYSTEM A", "ระบบ A"), 34, W_, 0, 800, 0.1); s.fade(la, tS + 0.1, 0.4)
    tks = [tok(s, 340 + 100 * k, 500, 30, "loss", tS + 0.3 + 0.12 * k, "tick-crisp_3" if k == 0 else None) for k in range(5)]
    l5 = s.label(540, 600, L("LAST 5 TRADES", "5 ไม้ล่าสุด"), 26, DIM, 0, 800, 0.12); s.fade(l5, tS + 0.9, 0.4)
    tJ = K("jump")
    ar = s.path("M 860 480 L 1060 480 M 1030 450 L 1060 480 L 1030 510", W_, 6, drawn=True, style="opacity:0"); s.fade(ar, tJ, 0.2); s.draw(ar, tJ, 0.4)
    bb = g(s, f'<rect x="1100" y="330" width="560" height="300" rx="22" fill="none" stroke="{DIM}" stroke-width="5" stroke-dasharray="14 10"/>', "bb"); s.fade(bb, tJ + 0.3, 0.4)
    lbb = s.label(1380, 490, L("SYSTEM B", "ระบบ B"), 34, DIM, 0, 800, 0.1); s.fade(lbb, tJ + 0.4, 0.4)
    tks += [tok(s, 400 + 120 * k, 760, 30, "win", tJ + 1.0 + 0.15 * k, None) for k in range(3)]
    lm = s.label(520, 840, L("THE WINS CAME… AFTER YOU LEFT", "ไม้ชนะมา… หลังคุณเปลี่ยนไปแล้ว"), 30, GOLD, 0, 800, 0.08); s.fade(lm, tJ + 1.5, 0.4)
    cue(tJ + 1.0, "pop_3", -26)
    tC = K("cta")
    for i in [hd, ba, la, l5, ar, bb, lbb, lm] + tks: out(i, tC - 0.1)
    s2 = S(tC - 0.05, c)
    ln = s2.path("M 360 560 L 1560 560", DIM, 4, style="opacity:0"); s2.fade(ln, tC, 0.4)
    m1 = g(s2, f'<circle cx="640" cy="560" r="22" fill="{GOLD}"/>', "m1"); s2.pop(m1, tC + 0.2, 0.35, 0.4)
    t1 = s2.label(640, 500, L("BEFORE THE STREAK", "ก่อนเจอช่วงแพ้"), 36, GOLD, 0, 800, 0.08); s2.fade(t1, tC + 0.3, 0.4)
    m2 = g(s2, f'<circle cx="1280" cy="560" r="22" fill="none" stroke="{DIM}" stroke-width="5"/>', "m2"); s2.pop(m2, tC + 0.8, 0.35, 0.4)
    t2 = s2.label(1280, 500, L("NOT DURING IT", "ไม่ใช่ระหว่างแพ้"), 36, DIM, 0, 800, 0.08); s2.fade(t2, tC + 0.9, 0.4)
    kn = s2.label(960, 340, L("KNOW YOUR NUMBERS", "รู้ตัวเลขของคุณ"), 64, W_, 0, 800, 0.06); s2.pop(kn, tC + 0.1, 0.45, 0.5)
    cue(tC + 0.2, "click_1", -24)


def build():
    k = lambda m: K(m) - 0.1
    hook(0, k("reveal"))
    tenwins(k("reveal"), k("ten"))
    sums(k("ten"), k("hundred"))
    hundred(k("hundred"), k("normal"))
    normal(k("normal"), k("wrong"))
    wrong(k("wrong"), k("order"))
    outro_w(k("order"))
