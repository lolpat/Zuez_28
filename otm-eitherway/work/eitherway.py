"""OTM short "You lose either way" (EN otm-eitherway / TH otm-eitherway-th).
Two traders take the same bad trade: one loses $50, the other the whole account. The second refused to lose small.
A loss is built into every trade; a stop can be right AND the move can still come; traders wait for a strategy version
that never loses (it doesn't exist); where most go wrong (moving, then removing the stop); a challenge CTA; and the
closing reframe: the choice was never losing vs not losing, it was a little on purpose or a lot by accident.
Techniques (a glowing figure in a spotlight among grey ones, a version counter, a balance with two honest sides, an
"A or B" pair where the impossible option dissolves into dust, a false-choice reframe as the close) were learned from a
motion-graphics explainer the trader shared; script, drawings and voice are our own."""
import math, random
from otm import *
from pause_caps import capline

TOP_Y = 470
GOLDC = "#f2c75c"
LINE = "rgba(255,255,255,0.85)"
FY = 1150                      # floor for the figures
rng = random.Random(11)


def FW(key, en, th, n=0):
    sub = L(en, th); i0 = G["marks"][key]
    for i in range(i0, len(G["words"])):
        if sub.lower() in G["words"][i]["text"].lower():
            if n == 0:
                return W(i)
            n -= 1
    raise KeyError((key, sub))


def txt(s, x, y, en, th, size=28, col=WHITE, weight=800, anchor="middle", sp=0.06):
    return s.label(x, y, L(en, th), size, col, 0, weight, sp, anchor)


def card(s, x, y, w, h, col=LINE, dash="", fill="rgba(255,255,255,0.035)", rx=22):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return s.raw(f'<rect id="@ID@" x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" '
                 f'stroke-width="2.5" {d} style="opacity:0;filter:drop-shadow(0 0 10px rgba(255,255,255,0.18))"/>', "cd")


def fig(s, x, sc=0.9, col=WHITE, gy=FY, glow=True):
    g = f"filter:drop-shadow(0 0 16px {col}88);" if glow else ""
    return s.raw(f'<g transform="translate({x},{gy}) scale({sc})"><g id="@ID@" style="opacity:0;{g}">'
                 f'<circle cx="0" cy="-158" r="31" fill="{col}"/><path d="M -48 0 L -48 -66 Q -48 -116 0 -116 Q 48 -116 48 -66 L 48 0 Z" fill="{col}"/></g></g>', "f")


def floor(s, t):
    f = s.raw(f'<path id="@ID@" d="M 120 {FY} L 960 {FY}" stroke="rgba(255,255,255,0.25)" stroke-width="2" stroke-dasharray="10 10" style="opacity:0"/>', "fl")
    s.fade(f, t, 0.4)


def counter_at(s, x, y, steps, size=56, col=WHITE, anchor="middle"):
    """steps: [(time, text)]; the first text shows from the start."""
    i = s.label(x, y, steps[0][1], size, col, 0, 800, 0.02, anchor)
    for t, v in steps[1:]:
        tl(f'tl.set("#{i}", {{textContent: "{v}"}}, {t:.3f});')
    return i


def dust(s, x, y, w, h, t, col=WHITE, n=40):
    """the box breaks into drifting dust and is gone"""
    for _ in range(n):
        px, py = x + rng.uniform(-w / 2, w / 2), y + rng.uniform(-h / 2, h / 2)
        d = s.raw(f'<circle id="@ID@" cx="{px:.0f}" cy="{py:.0f}" r="{rng.uniform(2, 4.5):.1f}" fill="{col}" style="opacity:0"/>', "du")
        dx, dy = rng.uniform(-90, 90), rng.uniform(-150, -30)
        tt = t + rng.uniform(0, 0.25)
        tl(f'tl.set("#{d}", {{opacity: 0.9}}, {tt:.3f});')
        tl(f'tl.to("#{d}", {{x: {dx:.0f}, y: {dy:.0f}, opacity: 0, duration: {rng.uniform(1.0, 1.6):.2f}, ease: "power1.out"}}, {tt:.3f});')


def grid():
    VIDS.append('<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.03) 1px,transparent 1px),'
                'linear-gradient(90deg,rgba(255,255,255,0.03) 1px,transparent 1px);background-size:60px 60px;background-position:30px 30px"></div>')


def hl(s, y, x0, x1, col, dash="14 10", w=3):
    return s.raw(f'<line id="@ID@" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" style="opacity:0"/>', "hl")


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  same bad trade: one loses $50, the other the whole account. What did the second refuse to do?
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    floor(s, 0.1)
    for x in (300, 780):
        sp = s.spot(x, 0, top=30, bot=130, gy=FY); s.fade(sp, 0.15, 0.5)
    f1 = fig(s, 300); s.fade(f1, 0.2, 0.5)
    f2 = fig(s, 780); s.fade(f2, 0.3, 0.5)
    st = s.pill(540, TOP_Y, L("SAME BAD TRADE", "เข้าไม้ผิดเหมือนกัน"), "rgba(12,14,18,0.85)", WHITE, 30, 0, False); s.pop(st, 0.1, 0.4, 0.7)
    t50 = FW("hook", "fifty", "ห้าสิบ")
    l1 = txt(s, 300, 640, "LOSS", "ขาดทุน", 22, LBL, 700); s.fade(l1, t50 - 0.3)
    v1 = s.label(300, 715, "−$50", 58, GOLDC, 0, 800, 0.02); s.pop(v1, t50, 0.4, 0.5)
    tw_ = FW("hook", "whole", "ทั้งพอร์ต")
    l2 = txt(s, 780, 640, "LOSS", "ขาดทุน", 22, LBL, 700); s.fade(l2, tw_ - 0.9)
    vals = (50, 120, 200, 350, 500, 650, 800, 1000)
    v2 = counter_at(s, 780, 715, [(0, "−$50")] + [(tw_ - 0.6 + 0.09 * k, f"−${v:,}") for k, v in enumerate(vals[1:], 1)], 58, RED)
    s.fade(v2, tw_ - 0.8, 0.3)
    ac = s.pill(780, 790, L("WHOLE ACCOUNT", "ทั้งพอร์ต"), RED, WHITE, 22); s.pop(ac, tw_ + 0.15, 0.35, 0.6)
    rf = fig(s, 780, col=RED); s.fade(rf, tw_ + 0.15, 0.5, 0.75)
    il = txt(s, 540, 1235, "ILLUSTRATIVE", "ตัวอย่างประกอบ", 18, GREY, 700, "middle", 0.14); s.fade(il, t50)
    tr = K("refuse")
    st2 = s.pill(540, TOP_Y, L("SAME TRADE. SAME MISTAKE.", "เทรดเดียวกัน พลาดเหมือนกัน"), "rgba(12,14,18,0.85)", WHITE, 30, 0, False)
    out(st, tr - 0.1, 0.2); s.pop(st2, tr, 0.35, 0.8)
    qm = s.label(780, 905, "?", 120, GOLDC, 0, 800, 0); s.pop(qm, FW("refuse", "refuse", "ไม่ยอม"), 0.45, 0.3)
    tl(f'tl.to("#{qm}", {{y: -8, duration: 0.8, yoyo: true, repeat: 3, ease: "sine.inOut"}}, {FW("refuse", "refuse", "ไม่ยอม") + 0.5:.3f});')

    # 2  the reveal: lose small. The first one simply took the stop.
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    rv = s.pill(540, TOP_Y, L("LOSE SMALL", "ยอมแพ้เล็ก ๆ"), GOLDC, "#1a1208", 36); s.pop(rv, o + 0.15, 0.4, 0.6)
    en = hl(s, 700, 180, 900, LINE); s.fade(en, o + 0.3)
    el = txt(s, 900, 680, "ENTRY", "ENTRY", 20, LBL, 700, "end"); s.fade(el, o + 0.3)
    sl = hl(s, 870, 180, 900, RED); s.fade(sl, o + 0.4)
    sll = txt(s, 900, 905, "STOP", "STOP", 20, RED, 700, "end"); s.fade(sll, o + 0.4)
    ts = FW("reveal", "stop", "stop")
    pr = s.path("M 180 700 L 260 672 L 330 735 L 400 715 L 470 800 L 540 778 L 610 870", WHITE, 5)
    s.draw(pr, o + 0.4, min(1.4, max(0.6, ts - o - 0.6)), "power1.inOut")
    dot = s.raw(f'<circle id="@ID@" cx="610" cy="870" r="12" fill="{GOLDC}" style="opacity:0;filter:drop-shadow(0 0 10px {GOLDC})"/>', "dt"); s.pop(dot, ts - 0.1, 0.35, 0.3)
    gh = s.path("M 610 870 L 680 930 L 750 900 L 820 1010 L 890 1080", "rgba(255,255,255,0.25)", 4); s.draw(gh, ts + 0.3, 1.0)
    ok = s.pill(540, 1110, L("STOP TAKEN · −$50 · DONE", "โดน STOP · −$50 · จบ"), "rgba(12,14,18,0.9)", GOLDC, 26, 0, False); s.pop(ok, ts + 0.1, 0.4, 0.6)

    # 3  most traders want a strategy that never loses, so every stop feels like something broke
    o, c = K("belief") - 0.1, K("built") - 0.1
    s = S(o, c)
    floor(s, o + 0.1)
    sp = s.spot(380, 0, top=30, bot=130, gy=FY); s.fade(sp, o + 0.15, 0.5)
    for x in (170, 610, 870):
        g_ = fig(s, x, 0.75, "#5b6068", glow=False); s.fade(g_, o + 0.2, 0.5)
    f_ = fig(s, 380); s.fade(f_, o + 0.2, 0.5)
    for k, (bx, by, r) in enumerate(((440, 880, 8), (480, 830, 12))):
        b = s.raw(f'<circle id="@ID@" cx="{bx}" cy="{by}" r="{r}" fill="none" stroke="{WHITE}" stroke-width="3" style="opacity:0"/>', "bb"); s.fade(b, o + 0.5 + 0.1 * k)
    bub = s.raw(f'<ellipse id="@ID@" cx="680" cy="700" rx="210" ry="105" fill="rgba(255,255,255,0.04)" stroke="{WHITE}" stroke-width="3" style="opacity:0"/>', "bu")
    s.pop(bub, o + 0.7, 0.4, 0.6)
    tn = FW("belief", "never", "ไม่เคยแพ้")
    w1 = txt(s, 680, 690, "NEVER LOSES", "ไม่เคยแพ้", 34, GOLDC); s.fade(w1, min(tn - 0.2, o + 1.0))
    w2 = txt(s, 680, 740, "100% WIN RATE", "ชนะ 100%", 24, LBL, 700); s.fade(w2, min(tn + 0.2, o + 1.4))
    th = FW("belief", "stop", "stop")
    hit = s.pill(380, 600, L("SL HIT", "โดน SL"), RED, WHITE, 26); s.pop(hit, th, 0.35, 0.5)
    cr = s.path("M 600 610 L 650 680 L 625 705 L 700 790", RED, 5); s.draw(cr, th + 0.15, 0.3)
    tb = FW("belief", "broken", "พัง")
    br = txt(s, 680, 860, "SOMETHING'S BROKEN?", "ระบบพัง?", 30, RED); s.fade(br, tb - 0.15)
    tl(f'tl.to("#{bub}", {{opacity: 0.4, duration: 0.3}}, {tb:.3f});')

    # 4  a loss is not a mistake: it's built into every trade; no setup knows the next candle
    o, c = K("built") - 0.1, K("imagine") - 0.1
    s = S(o, c)
    hd = s.label(540, 560, L("LOSS ≠ MISTAKE", "แพ้ ≠ ทำผิด"), 54, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    tb = FW("built", "built", "ทุกเทรด")
    cand = []
    for k in range(5):
        x = 160 + 190 * k
        cd = card(s, x, 830, 160, 240, LINE, "", "rgba(255,255,255,0.03)", 18); s.pop(cd, tb - 0.2 + 0.12 * k, 0.35, 0.6)
        q = s.label(x, 840, "?", 72, LBL, 0, 800, 0); s.fade(q, tb - 0.1 + 0.12 * k)
        ch = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 34}" y="904" width="68" height="34" rx="10" fill="{RED}" fill-opacity="0.18" stroke="{RED}" stroke-width="2"/>'
                   f'<text x="{x}" y="928" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="20" fill="{RED}">SL</text></g>', "sl")
        s.fade(ch, tb + 0.1 + 0.12 * k)
        cand.append(q)
    bp = s.pill(540, 1040, L("BUILT INTO EVERY TRADE", "อยู่ในทุกเทรดอยู่แล้ว"), GOLDC, "#1a1208", 28); s.pop(bp, tb + 0.4, 0.4, 0.6)
    tc = FW("built", "candle", "แท่งเทียน")
    for q in cand:
        tl(f'tl.to("#{q}", {{fill: "{GOLDC}", duration: 0.3}}, {tc - 0.2:.3f});')
    nk = txt(s, 540, 1140, "NO SETUP KNOWS THE NEXT CANDLE", "ไม่มี SETUP ไหนรู้แท่งถัดไป", 24, LBL, 700); s.fade(nk, tc - 0.3)

    # 5  imagine: stop hit, then price turns and runs to the target
    o, c = K("imagine") - 0.1, K("honest") - 0.1
    s = S(o, c)
    tp = hl(s, 620, 180, 900, GOLDC); s.fade(tp, o + 0.3)
    tpl = txt(s, 180, 600, "TARGET", "เป้า", 20, GOLDC, 700, "start"); s.fade(tpl, o + 0.3)
    en = hl(s, 800, 180, 900, LINE); s.fade(en, o + 0.35)
    enl = txt(s, 180, 780, "ENTRY", "ENTRY", 20, LBL, 700, "start"); s.fade(enl, o + 0.35)
    sl = hl(s, 940, 180, 900, RED); s.fade(sl, o + 0.4)
    sll = txt(s, 180, 975, "STOP", "STOP", 20, RED, 700, "start"); s.fade(sll, o + 0.4)
    th = FW("imagine", "hit", "โดน")
    p1 = s.path("M 180 800 L 250 780 L 310 850 L 370 830 L 430 940", WHITE, 5); s.draw(p1, max(o + 0.5, th - 0.8), 0.8, "power1.in")
    xm = xmark(s, 430, 940, 22, RED, 6); s.draw(xm, th, 0.3)
    hp = s.pill(430, 1030, L("STOPPED OUT", "โดน STOP"), RED, WHITE, 24); s.pop(hp, th + 0.05, 0.35, 0.6)
    tt = FW("imagine", "turns", "กลับตัว"); tg = FW("imagine", "target", "เป้า")
    p2 = s.path("M 430 940 L 500 880 L 560 900 L 640 790 L 700 810 L 790 690 L 880 620", GOLDC, 5, style="filter:drop-shadow(0 0 8px rgba(242,199,92,0.6))")
    s.draw(p2, tt - 0.1, max(0.8, tg - tt + 0.2), "power1.inOut")
    flag = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {GOLDC})"><path d="M 880 620 V 540" stroke="{GOLDC}" stroke-width="4"/>'
                 f'<path d="M 880 540 L 940 556 L 880 572 Z" fill="{GOLDC}"/></g>', "fg")
    s.pop(flag, tg + 0.1, 0.4, 0.4, "0% 100%")

    # 6  both honest: your stop wasn't wrong, the move wasn't wrong; no rule gives you both
    o, c = K("honest") - 0.1, K("why") - 0.1
    s = S(o, c)
    post = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 8px rgba(255,255,255,0.35))">'
                 f'<path d="M 540 720 V 1120 M 470 1130 H 610" stroke="{WHITE}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M 250 720 H 830" stroke="{WHITE}" stroke-width="5" stroke-linecap="round"/><circle cx="540" cy="720" r="12" fill="{WHITE}"/>'
                 f'<path d="M 250 720 L 170 900 M 250 720 L 330 900 M 830 720 L 750 900 M 830 720 L 910 900" stroke="rgba(255,255,255,0.6)" stroke-width="2"/>'
                 f'<path d="M 150 900 Q 250 970 350 900 Z" fill="rgba(255,255,255,0.08)" stroke="{WHITE}" stroke-width="3"/>'
                 f'<path d="M 730 900 Q 830 970 930 900 Z" fill="rgba(255,255,255,0.08)" stroke="{WHITE}" stroke-width="3"/></g>', "sc")
    s.fade(post, o + 0.2, 0.5)
    a1 = txt(s, 250, 1030, "YOUR STOP", "STOP ของคุณ", 28, WHITE); s.fade(a1, o + 0.3)
    a2 = txt(s, 830, 1030, "THE MOVE", "ราคาที่วิ่งไป", 28, GOLDC); s.fade(a2, FW("honest", "move", "ราคาที่วิ่ง") - 0.2)
    c1 = check(s, 250, 860, 22, GREEN, 6); s.draw(c1, FW("honest", "wrong", "ไม่ได้ผิด") - 0.1, 0.35)
    c2 = check(s, 830, 860, 22, GREEN, 6); s.draw(c2, FW("honest", "wrong", "ไม่ได้ผิด", 1) - 0.1, 0.35)
    bt = s.pill(540, TOP_Y, L("BOTH TRUE", "จริงทั้งคู่"), GREEN, "#06140d", 34); s.pop(bt, FW("honest", "true", "จริงทั้งคู่") - 0.1, 0.4, 0.6)
    nr = txt(s, 540, 1210, "NO RULE GETS YOU BOTH", "ไม่มีกฎไหนได้ทั้งสองอย่าง", 30, LBL); s.fade(nr, FW("honest", "rule", "กฎ") - 0.1)

    # 7  why move the stop? waiting for version 6, version 8 of a strategy that never loses. It doesn't exist.
    o, c = K("why") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 540, "WHY MOVE THE STOP?", "ทำไมยังเลื่อน STOP?", 44, WHITE); s.pop(hd, o + 0.2, 0.4, 0.6)
    floor(s, o + 0.1)
    sp = s.spot(260, 0, top=30, bot=120, gy=FY); s.fade(sp, o + 0.2, 0.5)
    f_ = fig(s, 260, 0.85); s.fade(f_, o + 0.25, 0.5)
    tv = K("versions")
    dc = card(s, 720, 850, 330, 400, LINE, "", "rgba(255,255,255,0.04)", 20); s.pop(dc, tv + 0.1, 0.4, 0.7)
    dl = s.raw(f'<g id="@ID@" style="opacity:0">' + "".join(f'<rect x="600" y="{770 + 34 * k}" width="{240 - 40 * (k % 2)}" height="10" rx="5" fill="rgba(255,255,255,0.22)"/>' for k in range(4)) + "</g>", "dl")
    s.fade(dl, tv + 0.25)
    vl = txt(s, 600, 720, "STRATEGY", "ระบบ", 22, LBL, 700, "start"); s.fade(vl, tv + 0.2)
    t6, t8 = FW("versions", "six", "หก"), FW("versions", "eight", "แปด")
    t0 = tv + 0.3
    steps = [(0, "v1")] + [(t0 + (t6 - t0) * k / 5, f"v{k + 1}") for k in range(1, 6)] + [((t6 + t8) / 2, "v7"), (t8, "v8")]
    vc = counter_at(s, 840, 722, steps, 44, GOLDC, "end"); s.fade(vc, t0)
    nl = s.pill(720, 980, L("NEVER LOSES", "ไม่เคยแพ้"), GOLDC, "#1a1208", 24); s.pop(nl, FW("versions", "never", "ไม่เคยแพ้") - 0.1, 0.4, 0.6)
    bub = s.raw(f'<path id="@ID@" d="M 330 900 Q 420 860 520 860" fill="none" stroke="rgba(255,255,255,0.5)" stroke-width="3" stroke-dasharray="6 8" style="opacity:0"/>', "bu")
    s.fade(bub, tv + 0.3)
    tn = K("never")
    te = FW("never", "exist", "ไม่มีอยู่จริง")
    for i in (dc, dl, vl, vc, nl, bub):
        out(i, te - 0.1, 0.25)
    dust(s, 720, 850, 330, 400, te - 0.1, GOLDC, 46)
    xx = xmark(s, 720, 850, 60, RED, 8); s.draw(xx, te + 0.1, 0.35)
    ne = s.pill(720, 980, L("DOES NOT EXIST", "ไม่มีอยู่จริง"), RED, WHITE, 26); s.pop(ne, te + 0.15, 0.4, 0.6)
    tl(f'tl.to("#{f_}", {{opacity: 0.55, duration: 0.5}}, {tn:.3f});')

    # 8  where most traders go wrong: move the stop, remove it, wait... $50 becomes the whole account
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 520, "WHERE MOST TRADERS GO WRONG", "จุดที่เทรดเดอร์ส่วนใหญ่พลาด", 38, RED); s.pop(hd, o + 0.2, 0.4, 0.6)
    en = hl(s, 680, 160, 920, LINE); s.fade(en, o + 0.3)
    enl = txt(s, 160, 662, "ENTRY", "ENTRY", 20, LBL, 700, "start"); s.fade(enl, o + 0.3)
    tm, tr_, tw2, tt = FW("wrong", "move", "เลื่อน"), FW("wrong", "remove", "แล้วก็เอา"), FW("wrong", "wait", "รอให้"), K("turns")
    twh = FW("turns", "whole", "ทั้งพอร์ต")
    sl = s.raw(f'<line id="@ID@" x1="160" y1="770" x2="920" y2="770" stroke="{RED}" stroke-width="3" stroke-dasharray="14 10" style="opacity:0"/>', "sl")
    s.fade(sl, o + 0.4)
    sll = s.label(920, 760, "STOP", 20, RED, 0, 700, 0.06, "end"); s.fade(sll, o + 0.4)
    for k, (y, t) in enumerate(((860, tm), (960, tm + 0.6))):
        tl(f'tl.to("#{sl}", {{attr: {{y1: {y}, y2: {y}}}, duration: 0.35, ease: "power2.inOut"}}, {t:.3f});')
        tl(f'tl.to("#{sll}", {{attr: {{y: {y - 10}}}, duration: 0.35, ease: "power2.inOut"}}, {t:.3f});')
    out(sl, tr_ + 0.1, 0.3); out(sll, tr_ + 0.1, 0.3)
    ns = s.pill(780, 860, L("NO STOP", "ไม่มี STOP"), "#2a0e12", RED, 22, 0, False); s.pop(ns, tr_ + 0.2, 0.35, 0.6)
    p1 = s.path("M 160 680 L 240 660 L 300 740 L 360 720 L 420 765", WHITE, 5); s.draw(p1, o + 0.5, max(0.6, tm - o - 0.6))
    p2 = s.path("M 420 765 L 480 750 L 540 850", WHITE, 5); s.draw(p2, tm + 0.1, 0.5)
    p3 = s.path("M 540 850 L 600 830 L 660 950", WHITE, 5); s.draw(p3, tm + 0.7, 0.5)
    p4 = s.path("M 660 950 L 720 935 L 780 1040 L 840 1020 L 920 1140", RED, 5); s.draw(p4, tw2, max(0.8, twh - tw2), "power1.in")
    wt = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 720 1000 V 760" stroke="rgba(255,255,255,0.45)" stroke-width="3" stroke-dasharray="8 8"/>'
               f'<path d="M 704 780 L 720 756 L 736 780" fill="none" stroke="rgba(255,255,255,0.45)" stroke-width="3"/></g>', "wt")
    s.fade(wt, tw2, 0.4)
    wl = txt(s, 740, 800, "COME BACK…?", "กลับมาสิ…?", 24, LBL, 700, "start"); s.fade(wl, tw2 + 0.1)
    steps = [(0, "−$50"), (tm + 0.1, "−$120"), (tm + 0.7, "−$300"), (tw2 + 0.3, "−$450"), (tw2 + 0.7, "−$600"), (tt + 0.1, "−$800"), (twh, "−$1,000")]
    lc = counter_at(s, 160, 1230, steps, 50, RED, "start"); s.fade(lc, o + 0.5)
    lt = txt(s, 160, 1170, "LOSS", "ขาดทุน", 20, LBL, 700, "start"); s.fade(lt, o + 0.5)
    wa = s.pill(820, 1215, L("WHOLE ACCOUNT", "ทั้งพอร์ต"), RED, WHITE, 24); s.pop(wa, twh + 0.05, 0.4, 0.6)

    # 9  challenge: set your stop before you enter; don't touch it; comment: have you ever moved a stop?
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hd = s.pill(540, TOP_Y, L("NEXT TRADE", "เทรดไม้ถัดไป"), GOLDC, "#1a1208", 32); s.pop(hd, o + 0.2, 0.4, 0.6)
    cd = card(s, 540, 790, 720, 330); s.fade(cd, o + 0.3, 0.4)
    te = FW("challenge", "enter", "ก่อนเข้า")
    r1 = txt(s, 250, 735, "SET THE STOP BEFORE ENTRY", "ตั้ง STOP ก่อนเข้า", 32, WHITE, 800, "start"); s.fade(r1, te - 0.6)
    k1 = check(s, 840, 723, 20, GREEN, 6); s.draw(k1, te + 0.1, 0.3)
    tt_ = FW("challenge", "touch", "แตะ")
    r2 = txt(s, 250, 865, "DON'T TOUCH IT", "อย่าไปแตะมัน", 32, WHITE, 800, "start"); s.fade(r2, tt_ - 0.5)
    lk = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 8px {GOLDC})"><rect x="818" y="850" width="44" height="36" rx="6" fill="none" stroke="{GOLDC}" stroke-width="4"/>'
               f'<path d="M 826 850 V 838 A 14 14 0 0 1 854 838 V 850" fill="none" stroke="{GOLDC}" stroke-width="4"/></g>', "lk")
    s.pop(lk, tt_, 0.4, 0.4)
    tc = K("comment")
    bub = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 230 1040 h 620 a 26 26 0 0 1 26 26 v 70 a 26 26 0 0 1 -26 26 h -430 l -40 34 v -34 h -150 '
                f'a 26 26 0 0 1 -26 -26 v -70 a 26 26 0 0 1 26 -26 z" fill="{WHITE}"/></g>', "bb")
    s.pop(bub, tc, 0.45, 0.5)
    bt = txt(s, 540, 1114, "HAVE YOU EVER MOVED A STOP?", "คุณเคยเลื่อน STOP ไหม?", 30, "#111", 800); s.fade(bt, tc + 0.2)

    # 10  the choice was never losing vs not losing: a little on purpose, or a lot by accident
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    bA = card(s, 310, 790, 260, 260, WHITE); s.pop(bA, o + 0.2, 0.4, 0.7)
    iA = s.path("M 310 735 V 845 M 270 805 L 310 845 L 350 805", WHITE, 6); s.draw(iA, o + 0.35, 0.4)
    lA = txt(s, 310, 975, "LOSING", "แพ้", 30, WHITE); s.fade(lA, o + 0.3)
    orl = txt(s, 540, 800, "OR", "หรือ", 26, GREY, 700); s.fade(orl, o + 0.35)
    tn = FW("close", "not", "ไม่แพ้")
    bB = card(s, 770, 790, 260, 260, LBL, "12 10", "rgba(255,255,255,0.01)"); s.pop(bB, tn - 0.25, 0.4, 0.7)
    lB = txt(s, 770, 975, "NOT LOSING", "ไม่แพ้", 30, LBL); s.fade(lB, tn - 0.2)
    ta = FW("close", "always", "มันอยู่ระหว่าง")
    out(bB, ta - 0.6, 0.2); out(lB, ta - 0.6, 0.2)
    dust(s, 770, 790, 260, 260, ta - 0.6, LBL, 40)
    xb = xmark(s, 770, 790, 50, RED, 7); s.draw(xb, ta - 0.45, 0.3)
    out(xb, ta + 0.6, 0.3)
    tp_ = FW("close", "purpose", "แบบตั้งใจ")
    tl(f'tl.to("#{bA}", {{attr: {{stroke: "{GOLDC}"}}, duration: 0.4}}, {ta:.3f});')
    tl(f'tl.to("#{iA}", {{stroke: "{GOLDC}", duration: 0.4}}, {ta:.3f});')
    out(lA, ta, 0.2)
    sA = s.raw(f'<rect id="@ID@" x="250" y="820" width="120" height="26" rx="6" fill="{GOLDC}" fill-opacity="0.3" stroke="{GOLDC}" stroke-width="3" style="opacity:0"/>', "ba")
    tl(f'tl.to("#{iA}", {{opacity: 0, duration: 0.3}}, {tp_ - 0.6:.3f});')
    s.pop(sA, tp_ - 0.4, 0.4, 0.3, "50% 100%")
    a1 = txt(s, 310, 975, "A LITTLE", "แพ้นิดเดียว", 30, GOLDC); s.fade(a1, ta + 0.1)
    a2 = txt(s, 310, 1020, "ON PURPOSE", "แบบตั้งใจ", 26, GOLDC, 700); s.fade(a2, tp_ - 0.1)
    tA = FW("close", "accident", "ไม่ได้ตั้งใจ")
    tlot = FW("close", "lot", "แพ้หนัก")
    bC = card(s, 770, 790, 260, 260, RED, "", "rgba(255,77,94,0.06)"); s.pop(bC, min(tlot - 0.2, tp_ + 0.45), 0.4, 0.7)
    sC = s.raw(f'<rect id="@ID@" x="710" y="690" width="120" height="156" rx="6" fill="{RED}" fill-opacity="0.25" stroke="{RED}" stroke-width="3" style="opacity:0"/>', "bc")
    s.pop(sC, tlot, 0.45, 0.3, "50% 100%")
    c1 = txt(s, 770, 975, "A LOT", "แพ้หนัก", 30, RED); s.fade(c1, tlot)
    c2 = txt(s, 770, 1020, "BY ACCIDENT", "แบบไม่ได้ตั้งใจ", 26, RED, 700); s.fade(c2, tA - 0.1)

    outro(K("order") - 0.05)
