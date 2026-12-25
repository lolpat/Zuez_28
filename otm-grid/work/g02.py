"""OTM GRID 2: why 97% of day traders lose. The post vs what it hides, the 97% crowd, who is on the other side
(sliced orders, HFT fixing mispricing), the math (trend grows with t, noise with sqrt t: illustrative numbers),
alpha decay, and what to do. Original drawings; numbers labelled as examples where they are."""
import random
from geng import *
from eng import P, mk

R = random.Random(22)
N_ROW = 10
CX, Y0, DX, DY = 540, 690, 44, 25


def crowd(s, t):
    ids, tiles = {}, ""
    for r in range(N_ROW):
        for c in range(N_ROW):
            x, y = CX + (c - r) * DX, Y0 + (c + r) * DY
            tiles += f'<path d="M {x} {y - DY} L {x + DX} {y} L {x} {y + DY} L {x - DX} {y} Z" fill="#111418" stroke="#2c323a" stroke-width="1.5"/>'
    tg = s.raw(f'<g id="@ID@" style="opacity:0">{tiles}</g>', "tl"); s.fade(tg, t, 0.6)
    order = sorted(((r, c) for r in range(N_ROW) for c in range(N_ROW)), key=lambda rc: rc[0] + rc[1])
    for k, (r, c) in enumerate(order):
        x, y = CX + (c - r) * DX, Y0 + (c + r) * DY + 6
        ids[(r, c)] = person(s, x, y, 1.3, FIG, t + 0.3 + k * 0.01)
    return ids


def title(s, text, t, y=470, col=WHITE, size=46):
    i = s.label(540, y, text, size, col, 0, 800, 0.02); s.fade(i, t, 0.4, y=10)
    return i


def post(o, c):
    s = S(o, c, first=True)
    series(s)
    eng.subs(s, o, c)
    # the post: a phone card with a big green number
    card = s.raw('<g id="@ID@" style="opacity:0"><rect x="300" y="470" width="480" height="400" rx="34" fill="#12161b" stroke="#3a4048" stroke-width="3"/>'
                 '<path d="M 350 800 L 410 780 L 460 790 L 520 740 L 580 752 L 640 690 L 700 660 L 730 640" stroke="#2ec27e" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>', "cd")
    s.fade(card, o + 0.1, 0.4, y=20)
    lb = s.label(540, 540, L("TODAY'S P&L", "กำไรวันนี้"), 26, GREY, 0, 700, 0.14); s.fade(lb, o + 0.3)
    num = s.label(540, 630, "+$4,820", 92, "#2ec27e", 0, 800, 0.0); s.pop(num, o + 0.4, 0.45, 0.5)
    fig = person(s, 860, 1180, 3.2, GOLD, o + 0.5)
    tl(f'tl.to("#{fig}", {{y: -26, duration: 0.25, yoyo: true, repeat: 3, ease: "power1.out"}}, {o + 0.9:.3f});')
    eg = s.pill(540, 930, L("LOOKS EASY", "ดูง่ายมาก"), "#2a2f36", "#c9ced6", 28, 0, False); s.pop(eg, T("hook", 2.2), 0.35, 0.6)
    # h2: what the post doesn't show
    t2 = T("h2", 0.1)
    out(eg, t2 - 0.1); out(fig, t2)
    hd = s.pill(540, 960, L("WHAT THE POST DOESN'T SHOW", "สิ่งที่โพสต์ไม่ได้บอก"), RED, "#fff", 26); s.pop(hd, t2, 0.4, 0.5)
    rows = (("LOSING DAYS", "วันที่ขาดทุน"), ("FEES & SPREAD", "ค่าธรรมเนียม & สเปรด"), ("THE OTHER 300 DAYS", "อีก 300 วันที่เหลือ"))
    for k, (en, th) in enumerate(rows):
        y = 1050 + k * 66
        i = s.raw(f'<g id="@ID@" style="opacity:0"><text x="200" y="{y}" font-family="{FONT()}" font-weight="800" font-size="30" fill="#c9ced6">{L(en, th)}</text>'
                  f'<rect x="640" y="{y - 26}" width="240" height="32" rx="8" fill="#2a2f36"/></g>', "rw")
        s.fade(i, t2 + 0.4 + k * 0.3, 0.3)
    cue(t2, "whoosh-short_1", -26)


def study(o, c):
    s = S(o, c)
    series(s)
    ids = crowd(s, o + 0.05)
    num, lab = counter(s, "100", L("DAY TRADERS · 300+ DAYS", "เดย์เทรดเดอร์ · 300 วันขึ้นไป"), o + 0.2)
    eng.subs(s, o, c)
    ch = s.pill(540, 1215, L("BRAZIL · FUTURES · 2013-2015", "บราซิล · ฟิวเจอร์ส · 2013-2015"), WHITE, "#111", 22, 0, False); s.pop(ch, o + 0.6, 0.35, 0.6)
    src = s.label(540, 1268, "CHAGUE, DE LOSSO & GIOVANNETTI (2019)", 18, GREY, 0, 700, 0.1); s.fade(src, o + 0.9)
    keep = [(9, 0), (4, 6), (7, 8)]
    reds = [rc for rc in ids if rc not in keep]; R.shuffle(reds)
    t0 = T("s2", -0.1); span = max(1.2, T("s3", -0.4) - t0 - 0.4)
    for k, rc in enumerate(reds):
        tl(f'tl.to("#{ids[rc]}", {{attr: {{fill: "{RED}"}}, duration: 0.2}}, {t0 + span * k / len(reds):.3f});')
    count_up(num, 0, 97, t0, span, "%"); set_text(lab, L("LOST MONEY", "ขาดทุน"), t0)
    cue(t0, "swell_1", -24)
    tw_ = T("s3")
    for rc, i in ids.items():
        if rc != (4, 6): tl(f'tl.to("#{i}", {{opacity: 0.28, duration: 0.5}}, {tw_:.3f});')
    g = ids[(4, 6)]
    tl(f'tl.to("#{g}", {{attr: {{fill: "{GOLD}"}}, duration: 0.3}}, {tw_ + 0.1:.3f});')
    x, y = CX + 2 * DX, Y0 + 10 * DY
    beam = s.spot(x, 0, "232,194,106", 22, 80, y + 10); s.fade(beam, tw_ + 0.2, 0.5)
    tl(f'tl.to("#{g}", {{scale: 2.4, transformOrigin: "50% 100%", duration: 0.5, ease: "back.out(1.6)"}}, {tw_ + 0.2:.3f});')
    set_text(num, L("1 IN 100", "1 ใน 100"), tw_ + 0.1); set_text(lab, L("EARNED MORE THAN MINIMUM WAGE", "ได้มากกว่าค่าแรงขั้นต่ำ"), tw_ + 0.1)


def who(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    floor(s, o)
    tt = title(s, L("WHO'S ON THE OTHER SIDE?", "ใครอยู่อีกฝั่งของเทรดคุณ?"), o + 0.1, size=44)
    you = person(s, 260, 1120, 3.2, FIG, o + 0.2)
    yl = s.label(260, 1175, L("YOU", "คุณ"), 28, LBL, 0, 800, 0.1); s.fade(yl, o + 0.4)
    them = person(s, 820, 1120, 4.6, "#2a2f36", o + 0.5)
    q = s.label(820, 940, "?", 120, GOLD, 0, 800, 0); s.pop(q, o + 0.8, 0.4, 0.4)
    tb = T("big")
    for i in (you, yl, them, q): out(i, tb - 0.1)
    # big: one giant order
    blk = s.raw('<g id="@ID@" style="opacity:0"><rect x="320" y="560" width="440" height="220" rx="18" fill="#2962ff"/></g>', "bk")
    s.pop(blk, tb + 0.1, 0.4, 0.6)
    bl = s.label(540, 690, L("1 BIG ORDER", "ออเดอร์ก้อนใหญ่"), 44, WHITE, 0, 800, 0.04); s.fade(bl, tb + 0.3)
    fl = s.label(540, 830, L("A BIG FUND", "กองทุนใหญ่"), 28, LBL, 0, 700, 0.14); s.fade(fl, tb + 0.3)
    # b2: sliced into many tiny orders that drip onto the tape
    t2 = T("b2")
    for i in (blk, bl, fl): out(i, t2, 0.2)
    pieces = []
    for r in range(5):
        for k in range(10):
            x0, y0 = 330 + k * 43, 570 + r * 42
            i = s.raw(f'<rect id="@ID@" x="{x0}" y="{y0}" width="36" height="34" rx="5" fill="#2962ff" style="opacity:0"/>', "pc")
            pieces.append((i, x0, y0))
    for i, x0, y0 in pieces: tl(f'tl.set("#{i}", {{opacity: 1}}, {t2:.3f});')
    order = list(range(len(pieces))); R.shuffle(order)
    for n, idx in enumerate(order):
        i, x0, y0 = pieces[idx]
        tx = 140 + n * 16.5 - x0; ty = 1060 - y0
        tl(f'tl.to("#{i}", {{x: {tx:.1f}, y: {ty:.1f}, scaleX: 0.36, scaleY: 0.7, duration: 0.45, ease: "power2.in"}}, {t2 + 0.3 + n * 0.035:.3f});')
    tape = s.label(540, 1140, L("THOUSANDS OF TINY ORDERS", "ออเดอร์เล็กๆ นับพัน"), 28, LBL, 0, 800, 0.1); s.fade(tape, t2 + 1.2)
    # then a 5-min chart: where's the footprint?
    t3 = t2 + 2.6
    out(tt, t3 - 0.2)
    ch = P(s, 170, 910, 520, 920, 22, 46, 70, t3, L("5-MIN CHART", "กราฟ 5 นาที"))
    closes = [55, 53, 57, 54, 58, 56, 52, 55, 59, 57, 54, 56, 60, 58, 55, 57, 61, 59, 56, 58, 62, 60]
    ch.cs(mk(closes, w=2.5), t3 + 0.1, 0.05)
    ch.chip(10.5, 68, L("BIG FUND'S FOOTPRINT?  HIDDEN", "รอยเท้ารายใหญ่?  มองไม่เห็น"), min(c - 0.8, t3 + 1.6), "#2a2f36", "#fff", 22)


def hft(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    ch = P(s, 150, 930, 540, 920, 30, 30, 80, o, L("PRICE vs FAIR VALUE", "ราคา เทียบ มูลค่าที่ควรเป็น"))
    ch.line(60, 0, 29, GREY, o + 0.2, L("FAIR VALUE", "มูลค่าที่ควรเป็น"), dash="10 8", size=20)
    pts = [60, 61, 59, 60, 62, 60, 59, 61, 60, 59, 60, 61, 60, 59, 61, 60, 59, 60, 61, 44, 43]
    ch.closeline(pts, o + 0.4, WHITE, 1.4, w=5)
    ch.chip(19, 37, L("MISPRICED", "ราคาเพี้ยน"), o + 1.9, RED, "#fff", 22)
    # the fix: a gold snap back, faster than anything
    tf = o + 2.6
    snap = ch.poly([(20, 43), (20.6, 60), (29, 60)], tf, GOLD, 0.25, 6)
    srv = s.raw('<g id="@ID@" style="opacity:0">' + "".join(
        f'<rect x="780" y="{960 + k * 46}" width="160" height="36" rx="6" fill="#15191e" stroke="#4a515b" stroke-width="2"/>'
        f'<circle cx="800" cy="{978 + k * 46}" r="5" fill="#2ec27e"/><line x1="820" y1="{978 + k * 46}" x2="920" y2="{978 + k * 46}" stroke="#3a4048" stroke-width="3"/>'
        for k in range(4)) + '</g>', "sv")
    s.fade(srv, o + 1.0, 0.4)
    sl = s.label(860, 1170, L("HFT · NEXT TO EXCHANGE", "HFT · ติดตลาด"), 20, LBL, 0, 700, 0.1); s.fade(sl, o + 1.2)
    us = s.label(540, 1010, "0.000004 s", 60, GOLD, 0, 800, 0.02); s.pop(us, tf + 0.2, 0.35, 0.5)
    cue(tf, "whoosh-short_1", -26)
    # h3: your candle has barely started
    t3 = T("h3")
    bar = s.raw('<g id="@ID@" style="opacity:0"><rect x="150" y="1110" width="560" height="34" rx="17" fill="#1a1f25" stroke="#3a4048" stroke-width="2"/></g>', "br")
    s.fade(bar, t3, 0.3)
    fill = s.raw('<rect id="@ID@" x="150" y="1110" width="560" height="34" rx="17" fill="#7d838c" style="opacity:0;transform-box:fill-box;transform-origin:0% 50%;transform:scaleX(0.02)"/>', "bf")
    s.fade(fill, t3, 0.3)
    tl(f'tl.to("#{fill}", {{scaleX: 0.07, duration: {max(1.0, c - t3 - 0.3):.2f}, ease: "none"}}, {t3:.3f});')
    bl = s.label(150, 1090, L("YOUR 5-MIN CANDLE", "แท่งเทียน 5 นาทีของคุณ"), 24, LBL, 0, 700, 0.1, "start"); s.fade(bl, t3 + 0.1)
    left = s.label(430, 1205, L("4:59 LEFT", "เหลือ 4:59"), 30, WHITE, 0, 800, 0.04); s.fade(left, t3 + 0.3)


def math(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    hd = s.pill(540, 470, L("THE MATH", "คณิตศาสตร์"), GOLD, "#111", 28); s.pop(hd, o + 0.1, 0.4, 0.5)
    f = s.label(540, 600, L("MOVE = TREND + NOISE", "ราคาขยับ = เทรนด์ + นอยส์"), 54, WHITE, 0, 800, 0.02); s.fade(f, T("m2", 0.1), 0.4, y=10)
    t3 = T("m3")
    a = s.label(330, 690, L("TREND ∝ t", "เทรนด์ ∝ t"), 40, GOLD, 0, 800, 0.02); s.fade(a, t3 + 0.1)
    b = s.label(750, 690, L("NOISE ∝ √t", "นอยส์ ∝ √t"), 40, RED, 0, 800, 0.02); s.fade(b, T("m3", 1.8))
    # m4: bars, each pair scaled to its own noise
    t4 = T("m4")
    base = 1130; H = 300
    groups = ((L("1 YEAR", "1 ปี"), "8%", "16%", 0.5, 330), (L("5 MIN", "5 นาที"), "0.0004%", "0.11%", 1 / 280, 750))
    for k, (name, tv, nv, frac, gx) in enumerate(groups):
        tk = t4 + (0 if k == 0 else 1.0)
        for j, (val, h, col) in enumerate(((tv, max(3, H * frac), GOLD), (nv, H, RED))):
            x = gx - 80 + j * 100
            r = s.raw(f'<rect id="@ID@" x="{x}" y="{base - h:.1f}" width="70" height="{h:.1f}" rx="6" fill="{col}" '
                      f'style="opacity:0;transform-box:fill-box;transform-origin:50% 100%"/>', "bar")
            tl(f'tl.fromTo("#{r}", {{opacity: 1, scaleY: 0}}, {{scaleY: 1, duration: 0.5, ease: "power2.out", immediateRender: false}}, {tk + j * 0.15:.3f});')
            v = s.label(x + 35, base - h - 16, val, 24, col, 0, 800, 0.02); s.fade(v, tk + 0.4 + j * 0.15)
        nm = s.label(gx - 10, base + 44, name, 30, WHITE, 0, 800, 0.08); s.fade(nm, tk)
    lg = s.label(540, 1218, L("TREND  ·  NOISE   (EXAMPLE: 8% TREND, 16% VOLATILITY A YEAR)", "เทรนด์  ·  นอยส์   (ตัวอย่าง: เทรนด์ 8%, ผันผวน 16% ต่อปี)"), 18, GREY, 0, 700, 0.06)
    s.fade(lg, t4 + 0.4)
    x280 = s.pill(750, 760, L("NOISE ≈ 280× TREND", "นอยส์ ≈ 280 เท่าของเทรนด์"), RED, "#fff", 26); s.pop(x280, t4 + 1.8, 0.4, 0.5)
    # m5: paying the spread each time
    t5 = T("m5")
    for i in (a, b): out(i, t5 - 0.1)
    for k in range(6):
        sp = s.pill(190 + k * 140, 690, L("−spread", "−สเปรด"), "#3a1d22", "#ff8b96", 20, 0, False)
        s.pop(sp, t5 + 0.9 + k * 0.22, 0.25, 0.5)
    cue(t5 + 0.9, "whoosh-short_1", -28)


def decay(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    ch = P(s, 150, 930, 540, 930, 24, 30, 90, o, L("PRICE", "ราคา"))
    down = [84, 81, 82, 78, 75, 76, 72, 69, 70, 66, 63, 64]
    ch.cs(mk(down, start=86, w=2), o + 0.1, 0.06)
    ch.line(45, 0, 23, GOLD, o + 0.6, L("THE LEVEL", "ระดับที่ทุกคนรอ"), dash="12 8", size=20)
    t2 = T("d2")
    crowd_ = [person(s, 200 + k * 85, 1140, 1.9, FIG, t2 + k * 0.08) for k in range(9)]
    for k in range(5):
        z = ch.zone(46 + k * 3.2, 48.6 + k * 3.2, 12 + k * 0.2, 23, "#2ec27e", t2 + 0.4 + k * 0.18, 0.22)
    turn = [60, 57, 55, 58, 61, 60, 64, 67, 66, 70, 73, 72]
    ch.cs(mk(turn, start=64, w=2), t2 + 1.4, 0.07, i0=12)
    ch.chip(8, 52, L("TURNS BEFORE THE LEVEL", "กลับตัวก่อนถึงระดับ"), t2 + 2.2, "#2a2f36", "#fff", 20)
    t3 = T("d3")
    for i in crowd_: out(i, t3 - 0.1)
    for k, h in enumerate((120, 84, 58, 38, 22, 12)):
        x = 220 + k * 110
        r = s.raw(f'<rect id="@ID@" x="{x}" y="{1190 - h}" width="64" height="{h}" rx="6" fill="#2ec27e" style="opacity:0"/>', "eb")
        s.fade(r, t3 + k * 0.12, 0.3, y=10)
    el = s.label(890, 1170, L("EDGE PER TRADE", "ความได้เปรียบต่อเทรด"), 20, LBL, 0, 700, 0.1); s.fade(el, t3 + 0.4)
    ad = s.pill(540, 470, L("ALPHA DECAY", "อัลฟ่าดีเคย์"), GOLD, "#111", 32); s.pop(ad, t3 + 0.2, 0.4, 0.5)
    cue(t3, "swell_2", -26)


def cta(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    hd = title(s, L("IF YOU STILL TRADE", "ถ้ายังจะเทรด"), o + 0.1)
    items = (("ZOOM OUT", "ซูมออก"), ("KEEP COSTS LOW", "คุมค่าใช้จ่าย"), ("SIZE SMALL", "ใช้ไซส์เล็ก"), ("COUNT EVERY TRADE", "นับทุกเทรด"))
    t2 = T("c2"); span = max(2.0, t2 - o - 1.0)
    for k, (en, th) in enumerate(items):
        y = 580 + k * 96; tk = o + 0.5 + span * k / 4
        row = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="220" y="{y - 38}" width="640" height="76" rx="16" fill="#14181d" stroke="#3a4048" stroke-width="2"/>'
                    f'<circle cx="275" cy="{y}" r="20" fill="{GOLD}"/><path d="M 265 {y} L 273 {y + 9} L 287 {y - 9}" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<text x="320" y="{y + 12}" font-family="{FONT()}" font-weight="800" font-size="34" fill="#fff">{L(en, th)}</text></g>', "ck")
        s.fade(row, tk, 0.3, y=10)
    # c2: careful with anyone selling certainty
    sign = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 540 960 L 640 1130 L 440 1130 Z" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<text x="540" y="1112" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="90" fill="{GOLD}">!</text></g>', "sg")
    s.pop(sign, t2 + 0.1, 0.4, 0.5)
    tg = s.pill(540, 1200, L("“100% SURE” FOR SALE", "ขาย “ความแน่นอน 100%”"), "#2a2f36", "#fff", 26, 0, False); s.pop(tg, t2 + 0.6, 0.35, 0.5)
    x = s.raw(f'<g id="@ID@" style="opacity:0">{xm_svg(540, 1200, 300, 24)}</g>', "x"); s.pop(x, t2 + 1.3, 0.3, 0.5)
    cue(t2, "whoosh-short_1", -26)


def build():
    k = lambda m: K(m) - 0.1
    post(0, k("study"))
    study(k("study"), k("who"))
    who(k("who"), k("hft"))
    hft(k("hft"), k("math"))
    math(k("math"), k("decay"))
    decay(k("decay"), k("cta"))
    cta(k("cta"), k("order"))
    outro(k("order"))
