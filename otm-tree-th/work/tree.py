"""OTM short "Plant the tree" (EN otm-tree / TH otm-tree-th).
Two people save the same $200 a month; one starts at 20, one waits until 40. Same habit, about five times the result.
The difference is the start date: time is the real edge. You don't need money or connections, you need time and a little
obsession. Illustrative maths: $200/month at 8% to age 65 is about $1M from 20 and about $190K from 40. In trading: fail
early, fail cheap. Wrong: trying to skip the time; fast guaranteed returns are a reason to run. Challenge: pay yourself
first and learn on small size. Close: the best time to plant a tree was twenty years ago; the second best is now.
Techniques (two savers on one timeline, a curve that pulls away, the tree-and-shade close) were learned from a
"millionaire at 20" short the trader shared. That clip names real people; we use none of them. Script, drawings and voice
are our own, and the numbers are labelled illustrative (no promise of returns)."""
import math
from motlib import *


def fv(years, pm=200, r=0.08):
    i = r / 12; n = int(round(years * 12))
    return pm * ((1 + i) ** n - 1) / i


def tree_g(s, x, gy, sc=1.0):
    """simple tree: trunk + three round canopy blobs, grows from the ground (scale from bottom)"""
    return s.raw(f'<g transform="translate({x},{gy})"><g id="@ID@" style="opacity:0"><g transform="scale({sc})">'
                 f'<path d="M -14 0 L -10 -150 L 10 -150 L 14 0 Z" fill="#8a6a3a"/>'
                 f'<circle cx="0" cy="-230" r="100" fill="{GOLDC}" fill-opacity="0.9"/><circle cx="-80" cy="-180" r="70" fill="{GOLDC}" fill-opacity="0.75"/>'
                 f'<circle cx="80" cy="-180" r="70" fill="{GOLDC}" fill-opacity="0.75"/></g></g></g>', "tr")


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  same $200 a month; one starts at 20, one waits until 40. Same habit, why five times more?
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    floor(s, 0.1)
    fa = fig(s, 330, 0.8); s.fade(fa, 0.2, 0.3)
    fb = fig(s, 750, 0.8); s.fade(fb, 0.3, 0.3)
    t2 = FWs("hook", "hundred", "สองร้อย")
    for x in (330, 750):
        p = s.pill(x, 640, L("$200 / MONTH", "$200 / เดือน"), "#2a2d33", WHITE, 24, glow=False); s.pop(p, t2 - 0.1, 0.35, 0.6)
    ta = FWs("hook", "twenty", "ยี่สิบ")
    aa = big(s, 330, 790, L("AGE 20", "อายุ 20"), 56, GOLDC); s.pop(aa, ta - 0.1, 0.4, 0.6)
    tl(f'tl.to("#{fa}", {{fill: "{GOLDC}", duration: 0.4}}, {ta:.3f});')
    tb = FWs("hook", "forty", "สี่สิบ")
    ab = big(s, 750, 790, L("AGE 40", "อายุ 40"), 56, LBL); s.pop(ab, tb - 0.1, 0.4, 0.6)
    tw_ = FWs("hook", "waits", "รอจน")
    wl = txt(s, 750, 860, "WAITS…", "รอ…", 24, GREY); s.fade(wl, tw_)
    th_ = K("what", 0.1)
    sh = note_chip(s, 540, 560, 300, "SAME HABIT", "นิสัยเดียวกัน", LBL, 22); s.fade(sh, th_)
    t5 = FWs("what", "five", "ห้าเท่า")
    fx = s.pill(540, 1220, L("WHY 5× MORE?", "ทำไมได้มากกว่า 5 เท่า?"), WHITE, "#111", 30); s.pop(fx, t5 - 0.2, 0.4, 0.6)

    # 2  the start date. time is the real edge (a seedling appears)
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    sd = big(s, 540, 620, L("THE START DATE", "วันที่เริ่มต้น"), 72, WHITE); s.pop(sd, o + 0.1, 0.45, 0.6)
    floor(s, o)
    te = FWs("reveal", "edge", "edge")
    tr = tree_g(s, 540, FY, 1.0)
    tl(f'tl.fromTo("#{tr}", {{opacity: 1, scale: 0.15, transformOrigin: "50% 100%"}}, {{scale: 1, duration: 2.5, ease: "power1.inOut"}}, {o + 0.6:.3f});')
    ed = s.pill(540, 710, L("TIME IS THE REAL EDGE", "เวลาคือ EDGE ที่แท้จริง"), GOLDC, "#1a1208", 30); s.pop(ed, te - 0.2, 0.4, 0.6)

    # 3  you don't need money or connections; you need time and a little obsession
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 560, "TO START, YOU NEED…", "ก่อนเริ่ม ต้องมี…", 30, LBL); s.fade(hd, o + 0.2)
    tm = FWs("belief", "money", "เงิน")
    tc = FWs("belief", "connections", "เส้นสาย")
    for k, (en, th, t) in enumerate([("MONEY", "เงินก้อน", tm), ("CONNECTIONS", "เส้นสาย", tc + (0.3 if TH() else 0))]):
        y = 660 + 100 * k
        n = note_chip(s, 540, y, 380, en, th, LBL, 26); s.fade(n, t - 0.1)
    tdn = FWs("belief", "don't", "ไม่จริง")
    for k in range(2):
        sl = s.path(f"M 340 {660 + 100 * k} H 740", RED, 5); s.draw(sl, tdn + 0.1 * k, 0.3)
    tt = FWs("belief", "time", "คือเวลา")
    a = s.pill(540, 900, L("TIME", "เวลา"), GOLDC, "#1a1208", 34); s.pop(a, tt - 0.1, 0.4, 0.6)
    to_ = FWs("belief", "obsession", "หมกมุ่น")
    b = s.pill(540, 990, L("+ A LITTLE OBSESSION", "+ ความหมกมุ่นนิดหน่อย"), WHITE, "#111", 28); s.pop(b, to_ - 0.1, 0.4, 0.6)

    # 4  proof: $200/month at 8%: from 20 -> ~$1M at 65; from 40 -> ~$190K. 20 years late, over $800K gone (illustrative)
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    x0, x1, yb, yt = 190, 890, 1000, 640
    top = fv(45)
    X = lambda age: x0 + (x1 - x0) * (age - 20) / 45
    Y = lambda v: yb - (yb - yt) * v / top
    ax = s.path(f"M {x0} {yt - 20} V {yb} H {x1 + 20}", "rgba(255,255,255,0.5)", 3); s.draw(ax, o + 0.1, 0.5)
    for age in (20, 40, 65):
        lb = s.label(X(age), yb + 40, str(age), 24, LBL, 0, 700); s.fade(lb, o + 0.3)
    il = txt(s, 540, 560, "$200/MONTH AT 8% · ILLUSTRATIVE", "$200/เดือน ที่ 8% · ตัวอย่างประกอบ", 22, GREY, 700); s.fade(il, o + 0.2)
    ta = FWs("proof", "twenty", "เริ่มตอนยี่สิบ")
    A = poly(s, [(X(20 + k * 0.5), Y(fv(k * 0.5))) for k in range(91)], GOLDC, 6, "filter:drop-shadow(0 0 8px rgba(242,199,92,0.6))"); s.draw(A, ta - 0.1, 2.0, "power1.in")
    tm = FWs("proof", "million", "หนึ่งล้าน")
    va = s.pill(X(65) - 90, Y(fv(45)) - 10, "≈ $1,000,000", GOLDC, "#1a1208", 26); s.pop(va, tm - 0.1, 0.4, 0.6)
    tb = FWs("proof", "forty", "เริ่มตอนสี่สิบ")
    B = poly(s, [(X(40 + k * 0.5), Y(fv(k * 0.5))) for k in range(51)], LBL, 6); s.draw(B, tb - 0.1, 1.4, "power1.in")
    tn = FWs("proof", "ninety", "แสนเก้าหมื่น")
    vb = s.pill(X(65) - 90, Y(fv(25)) - 50, "≈ $190,000", "#2a2d33", WHITE, 26, glow=False); s.pop(vb, tn - 0.1, 0.4, 0.6)
    tg = FWs("proof", "gone", "แปดแสน")
    gp = s.path(f"M {X(65) + 10} {Y(fv(45)) + 20} V {Y(fv(25)) - 10}", RED, 5); s.draw(gp, tg - 0.3, 0.4)
    gl = s.pill(560, 860, L("20 YEARS LATE: −$800K+", "ช้าไป 20 ปี: −$800K+"), RED, WHITE, 28); s.pop(gl, tg - 0.1, 0.4, 0.6)

    # 5  trading: fail early, fail cheap. small account blown at 20 = lesson; at 45 it could cost your house
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    tq = FWs("question", "cheap", "พลาดให้ถูก")
    hd = s.pill(540, 570, L("FAIL EARLY, FAIL CHEAP", "พลาดให้เร็ว พลาดให้ถูก"), GOLDC, "#1a1208", 32); s.pop(hd, tq - 0.4, 0.4, 0.6)
    tl_ = FWs("question", "lesson", "บทเรียน")
    ca = card(s, 300, 820, 340, 300, GOLDC); s.fade(ca, tl_ - 0.6)
    la = txt(s, 300, 720, "AGE 20 · SMALL ACCOUNT", "อายุ 20 · พอร์ตเล็ก", 22, LBL); s.fade(la, tl_ - 0.5)
    ba = bar(s, 300, 900, 60, 50, RED); grow(ba, tl_ - 0.4, 0.4)
    lb = s.pill(300, 940, L("A LESSON", "บทเรียน"), GOLDC, "#1a1208", 26); s.pop(lb, tl_ - 0.1, 0.35, 0.6)
    th2 = FWs("question", "house", "บ้าน")
    cb = card(s, 780, 820, 340, 300, RED); s.fade(cb, th2 - 0.8)
    lc = txt(s, 780, 720, "AGE 45 · BIG ACCOUNT", "อายุ 45 · พอร์ตใหญ่", 22, LBL); s.fade(lc, th2 - 0.7)
    hs = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 720 900 V 830 L 780 780 L 840 830 V 900 Z" fill="none" stroke="{RED}" stroke-width="5"/>'
               f'<rect x="768" y="860" width="24" height="40" fill="{RED}"/></g>', "hs")
    s.pop(hs, th2 - 0.3, 0.4, 0.5)
    lh = s.pill(780, 940, L("YOUR HOUSE", "บ้านทั้งหลัง"), RED, WHITE, 26); s.pop(lh, th2 - 0.05, 0.35, 0.6)

    # 6  wrong: trying to skip the time. fast, guaranteed returns -> run. real wealth: boring, patient, slow
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    ts = FWs("wrong", "skip", "ข้ามเวลา")
    sk = txt(s, 540, 620, "SKIPPING THE TIME", "พยายามข้ามเวลา", 34, WHITE); s.fade(sk, ts - 0.1)
    tg = FWs("wrong", "guaranteed", "การันตี")
    for k, (en, th) in enumerate([("“FAST RETURNS”", "“รวยเร็ว”"), ("“GUARANTEED”", "“การันตีผลตอบแทน”")]):
        n = note_chip(s, 330 + 420 * k, 730, 340, en, th, RED, 24); s.pop(n, tg - 0.5 + 0.4 * k, 0.35, 0.5)
    tr_ = FWs("wrong", "run", "หนีเลย")
    rn = s.pill(540, 830, L("RUN", "หนีเลย"), RED, WHITE, 34); s.pop(rn, tr_ - 0.1, 0.35, 0.6)
    tbo = FWs("wrong", "boring", "น่าเบื่อ")
    rw = txt(s, 540, 950, "REAL WEALTH", "ความมั่งคั่งจริง ๆ", 26, LBL); s.fade(rw, tbo - 0.6)
    for k, (en, th, we, wt) in enumerate([("BORING", "น่าเบื่อ", "boring", "น่าเบื่อ"), ("PATIENT", "อดทน", "patient", "อดทน"), ("SLOW", "ช้า", "slow", "และช้า")]):
        t = FWs("wrong", we, wt)
        p = s.pill(300 + 240 * k, 1030, L(en, th), GOLDC, "#1a1208", 26); s.pop(p, t - 0.1, 0.35, 0.6)

    # 7  challenge: pay yourself first, before clothes and nights out; learn on small size. comment the day you start
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "PAY YOURSELF FIRST", "จ่ายให้ตัวเองก่อน")
    rows = [("1. YOU", "1. ตัวคุณ", GOLDC, o + 0.5), ("2. CLOTHES", "2. เสื้อผ้า", GREY, FWs("challenge", "clothes", "เสื้อผ้า")),
            ("3. NIGHTS OUT", "3. ออกไปเที่ยว", GREY, FWs("challenge", "nights", "เที่ยว"))]
    for k, (en, th, col, t) in enumerate(rows):
        n = note_chip(s, 540, 650 + 85 * k, 400, en, th, col, 26); s.fade(n, t - 0.1)
    tsm = FWs("challenge", "small", "ไม้เล็ก")
    sm = s.pill(540, 920, L("LEARN ON SMALL SIZE", "ฝึกด้วยไม้เล็ก ๆ"), GOLDC, "#1a1208", 28); s.pop(sm, tsm - 0.1, 0.4, 0.6)
    comment(s, K("comment"), "THE DAY YOU START?", "คุณจะเริ่มวันไหน?", 1100)

    # 8  best time to plant a tree: 20 years ago; second best: now. In 20 years, shade or regret?
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o)
    t20 = FWs("close", "ago", "ยี่สิบปีก่อน")
    l1 = txt(s, 540, 560, "BEST TIME: 20 YEARS AGO", "ดีที่สุด: 20 ปีก่อน", 32, LBL); s.fade(l1, t20 - 0.4)
    tnw = FWs("close", "now", "ตอนนี้")
    l2 = s.pill(540, 630, L("SECOND BEST: NOW", "ดีรองลงมา: ตอนนี้"), GOLDC, "#1a1208", 32); s.pop(l2, tnw - 0.1, 0.4, 0.6)
    tr = tree_g(s, 600, FY, 1.0)
    tl(f'tl.fromTo("#{tr}", {{opacity: 1, scale: 0.12, transformOrigin: "50% 100%"}}, {{scale: 1, duration: 2.2, ease: "power1.inOut"}}, {tnw + 0.2:.3f});')
    tsh = FWs("shade", "shade", "ร่มไม้")
    sh = s.raw(f'<ellipse id="@ID@" cx="600" cy="{FY}" rx="200" ry="22" fill="#000" fill-opacity="0.5" style="opacity:0"/>', "sh"); s.fade(sh, tsh - 0.3)
    f = fig(s, 520, 0.7); s.fade(f, tsh - 0.2, 0.3)
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.4}}, {tsh + 0.2:.3f});')
    tp = FWs("shade", "planted", "ไม่ได้ปลูก")
    q = s.pill(540, 1220, L("SHADE, OR REGRET?", "ร่มไม้ หรือความเสียดาย?"), WHITE, "#111", 30); s.pop(q, tp - 0.3, 0.4, 0.6)

    outro(K("order") - 0.05)
