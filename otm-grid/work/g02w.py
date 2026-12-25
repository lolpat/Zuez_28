"""OTM GRID 2, landscape 16:9 (1920x1080): why 97% of day traders lose. Same voice, marks and facts as g02.py,
scenes laid out for the wide frame (visual left / numbers right). Original drawings."""
import random
from gwide import *
from eng import P, mk

R = random.Random(22)
N_ROW = 10
CX, Y0, DX, DY = 560, 250, 50, 28


def crowd(s, t):
    ids, tiles = {}, ""
    for r in range(N_ROW):
        for c in range(N_ROW):
            x, y = CX + (c - r) * DX, Y0 + (c + r) * DY
            tiles += f'<path d="M {x} {y - DY} L {x + DX} {y} L {x} {y + DY} L {x - DX} {y} Z" fill="#101613" stroke="#26332c" stroke-width="1.5"/>'
    tg = s.raw(f'<g id="@ID@" style="opacity:0">{tiles}</g>', "tl"); s.fade(tg, t, 0.6)
    order = sorted(((r, c) for r in range(N_ROW) for c in range(N_ROW)), key=lambda rc: rc[0] + rc[1])
    for k, (r, c) in enumerate(order):
        x, y = CX + (c - r) * DX, Y0 + (c + r) * DY + 6
        ids[(r, c)] = person(s, x, y, 1.5, FIG, t + 0.3 + k * 0.01)
    return ids


def head(s, text, t, x=960, y=150, col=WHITE, size=54):
    i = s.label(x, y, text, size, col, 0, 800, 0.02); s.fade(i, t, 0.4, y=10)
    return i


def post(o, c):
    s = S(o, c, first=True)
    series_w(s); subs_w(s, o, c)
    floor_w(s, o)
    card = s.raw('<g id="@ID@" style="opacity:0"><rect x="300" y="160" width="560" height="460" rx="38" fill="#111814" stroke="#34433a" stroke-width="3"/>'
                 '<path d="M 360 560 L 430 535 L 490 548 L 560 490 L 630 505 L 700 430 L 770 395 L 810 370" stroke="#2ec27e" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>', "cd")
    s.fade(card, o + 0.1, 0.4, y=20)
    lb = s.label(580, 240, L("TODAY'S P&L", "กำไรวันนี้"), 30, GREY, 0, 700, 0.14); s.fade(lb, o + 0.3)
    num = s.label(580, 345, "+$4,820", 108, "#2ec27e", 0, 800, 0.0); s.pop(num, o + 0.4, 0.45, 0.5)
    fig = person(s, 1000, 880, 3.6, GOLD, o + 0.5)
    tl(f'tl.to("#{fig}", {{y: -30, duration: 0.25, yoyo: true, repeat: 3, ease: "power1.out"}}, {o + 0.9:.3f});')
    eg = s.pill(580, 690, L("LOOKS EASY", "ดูง่ายมาก"), "#26302b", "#c9ced6", 32, 0, False); s.pop(eg, T("hook", 2.2), 0.35, 0.6)
    t2 = T("h2", 0.1)
    out(eg, t2 - 0.1); out(fig, t2)
    hd = s.pill(1440, 230, L("WHAT THE POST DOESN'T SHOW", "สิ่งที่โพสต์ไม่ได้บอก"), RED, "#fff", 30); s.pop(hd, t2, 0.4, 0.5)
    rows = (("LOSING DAYS", "วันที่ขาดทุน"), ("FEES & SPREAD", "ค่าธรรมเนียม & สเปรด"), ("THE OTHER 300 DAYS", "อีก 300 วันที่เหลือ"))
    for k, (en, th) in enumerate(rows):
        y = 350 + k * 100
        i = s.raw(f'<g id="@ID@" style="opacity:0"><text x="1080" y="{y}" font-family="{FONT()}" font-weight="800" font-size="38" fill="#c9ced6">{L(en, th)}</text>'
                  f'<rect x="1540" y="{y - 32}" width="280" height="40" rx="10" fill="#26302b"/></g>', "rw")
        s.fade(i, t2 + 0.4 + k * 0.3, 0.3)
    cue(t2, "whoosh-short_1", -26)


def study(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    ids = crowd(s, o + 0.05)
    num, lab = counter_w(s, "100", L("DAY TRADERS · 300+ DAYS", "เดย์เทรดเดอร์ · 300 วันขึ้นไป"), o + 0.2)
    ch = s.pill(1440, 640, L("BRAZIL · FUTURES · 2013-2015", "บราซิล · ฟิวเจอร์ส · 2013-2015"), WHITE, "#111", 26, 0, False); s.pop(ch, o + 0.6, 0.35, 0.6)
    src = s.label(1440, 700, "CHAGUE, DE LOSSO & GIOVANNETTI (2019)", 22, GREY, 0, 700, 0.1); s.fade(src, o + 0.9)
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
    beam = s.spot(x, 0, "232,194,106", 24, 90, y + 10); s.fade(beam, tw_ + 0.2, 0.5)
    tl(f'tl.to("#{g}", {{scale: 2.4, transformOrigin: "50% 100%", duration: 0.5, ease: "back.out(1.6)"}}, {tw_ + 0.2:.3f});')
    set_text(num, L("1/100", "1/100"), tw_ + 0.1); set_text(lab, L("EARNED MORE THAN MINIMUM WAGE", "ได้มากกว่าค่าแรงขั้นต่ำ"), tw_ + 0.1)


def who(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    floor_w(s, o)
    tt = head(s, L("WHO'S ON THE OTHER SIDE OF YOUR TRADE?", "ใครอยู่อีกฝั่งของเทรดคุณ?"), o + 0.1)
    you = person(s, 480, 860, 4.0, FIG, o + 0.2)
    yl = s.label(480, 920, L("YOU", "คุณ"), 32, LBL, 0, 800, 0.1); s.fade(yl, o + 0.4)
    them = person(s, 1440, 860, 6.0, "#25302a", o + 0.5)
    q = s.label(1440, 600, "?", 150, GOLD, 0, 800, 0); s.pop(q, o + 0.8, 0.4, 0.4)
    tb = T("big")
    for i in (you, yl, them, q): out(i, tb - 0.1)
    blk = s.raw('<g id="@ID@" style="opacity:0"><rect x="660" y="280" width="600" height="280" rx="22" fill="#2962ff"/></g>', "bk")
    s.pop(blk, tb + 0.1, 0.4, 0.6)
    bl = s.label(960, 440, L("1 BIG ORDER", "ออเดอร์ก้อนใหญ่"), 58, WHITE, 0, 800, 0.04); s.fade(bl, tb + 0.3)
    fl = s.label(960, 620, L("A BIG FUND", "กองทุนใหญ่"), 34, LBL, 0, 700, 0.14); s.fade(fl, tb + 0.3)
    t2 = T("b2")
    for i in (blk, bl, fl): out(i, t2, 0.2)
    pieces = []
    for r in range(5):
        for k in range(12):
            x0, y0 = 670 + k * 49, 290 + r * 54
            i = s.raw(f'<rect id="@ID@" x="{x0}" y="{y0}" width="42" height="46" rx="6" fill="#2962ff" style="opacity:0"/>', "pc")
            pieces.append((i, x0, y0))
    for i, x0, y0 in pieces: tl(f'tl.set("#{i}", {{opacity: 1}}, {t2:.3f});')
    order = list(range(len(pieces))); R.shuffle(order)
    for n, idx in enumerate(order):
        i, x0, y0 = pieces[idx]
        tx = 180 + n * 26 - x0; ty = 820 - y0
        tl(f'tl.to("#{i}", {{x: {tx:.1f}, y: {ty:.1f}, scaleX: 0.42, scaleY: 0.6, duration: 0.45, ease: "power2.in"}}, {t2 + 0.3 + n * 0.03:.3f});')
    tape = s.label(960, 900, L("THOUSANDS OF TINY ORDERS", "ออเดอร์เล็กๆ นับพัน"), 32, LBL, 0, 800, 0.1); s.fade(tape, t2 + 1.2)
    t3 = t2 + 2.6
    out(tt, t3 - 0.2)
    ch = P(s, 260, 1660, 170, 680, 34, 46, 70, t3, L("5-MIN CHART", "กราฟ 5 นาที"))
    closes = [55, 53, 57, 54, 58, 56, 52, 55, 59, 57, 54, 56, 60, 58, 55, 57, 61, 59, 56, 58, 62, 60, 57, 59, 63, 61, 58, 60, 64, 62, 59, 61, 65, 63]
    ch.cs(mk(closes, w=2.5), t3 + 0.1, 0.035)
    ch.chip(16.5, 68.5, L("BIG FUND'S FOOTPRINT?  HIDDEN", "รอยเท้ารายใหญ่?  มองไม่เห็น"), min(c - 0.8, t3 + 1.6), "#26302b", "#fff", 26)


def hft(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    ch = P(s, 140, 1240, 170, 700, 30, 30, 80, o, L("PRICE vs FAIR VALUE", "ราคา เทียบ มูลค่าที่ควรเป็น"))
    ch.line(60, 0, 29, GREY, o + 0.2, L("FAIR VALUE", "มูลค่าที่ควรเป็น"), dash="10 8", size=24)
    pts = [60, 61, 59, 60, 62, 60, 59, 61, 60, 59, 60, 61, 60, 59, 61, 60, 59, 60, 61, 44, 43]
    ch.closeline(pts, o + 0.4, WHITE, 1.4, w=5)
    ch.chip(19, 37, L("MISPRICED", "ราคาเพี้ยน"), o + 1.9, RED, "#fff", 26)
    tf = o + 2.6
    ch.poly([(20, 43), (20.6, 60), (29, 60)], tf, GOLD, 0.25, 6)
    srv = s.raw('<g id="@ID@" style="opacity:0">' + "".join(
        f'<rect x="1440" y="{200 + k * 62}" width="300" height="48" rx="8" fill="#111814" stroke="#44524a" stroke-width="2"/>'
        f'<circle cx="1470" cy="{224 + k * 62}" r="7" fill="#2ec27e"/><line x1="1500" y1="{224 + k * 62}" x2="1710" y2="{224 + k * 62}" stroke="#34433a" stroke-width="4"/>'
        for k in range(5)) + '</g>', "sv")
    s.fade(srv, o + 1.0, 0.4)
    sl = s.label(1590, 540, L("HFT · NEXT TO THE EXCHANGE", "HFT · ตั้งติดตลาด"), 26, LBL, 0, 700, 0.1); s.fade(sl, o + 1.2)
    us = s.label(1590, 660, "0.000004 s", 76, GOLD, 0, 800, 0.02); s.pop(us, tf + 0.2, 0.35, 0.5)
    cue(tf, "whoosh-short_1", -26)
    t3 = T("h3")
    bar = s.raw('<g id="@ID@" style="opacity:0"><rect x="140" y="800" width="1100" height="40" rx="20" fill="#151b18" stroke="#34433a" stroke-width="2"/></g>', "br")
    s.fade(bar, t3, 0.3)
    fill = s.raw('<rect id="@ID@" x="140" y="800" width="1100" height="40" rx="20" fill="#7d838c" style="opacity:0;transform-box:fill-box;transform-origin:0% 50%;transform:scaleX(0.02)"/>', "bf")
    s.fade(fill, t3, 0.3)
    tl(f'tl.to("#{fill}", {{scaleX: 0.07, duration: {max(1.0, c - t3 - 0.3):.2f}, ease: "none"}}, {t3:.3f});')
    bl = s.label(140, 780, L("YOUR 5-MIN CANDLE", "แท่งเทียน 5 นาทีของคุณ"), 28, LBL, 0, 700, 0.1, "start"); s.fade(bl, t3 + 0.1)
    left = s.label(1590, 834, L("4:59 LEFT", "เหลือ 4:59"), 44, WHITE, 0, 800, 0.04); s.fade(left, t3 + 0.3)


def math(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    hd = s.pill(960, 90, L("THE MATH", "คณิตศาสตร์"), GOLD, "#111", 30); s.pop(hd, o + 0.1, 0.4, 0.5)
    f = s.label(960, 220, L("MOVE = TREND + NOISE", "ราคาขยับ = เทรนด์ + นอยส์"), 76, WHITE, 0, 800, 0.02); s.fade(f, T("m2", 0.1), 0.4, y=10)
    t3 = T("m3")
    a = s.label(560, 330, L("TREND ∝ t", "เทรนด์ ∝ t"), 50, GOLD, 0, 800, 0.02); s.fade(a, t3 + 0.1)
    b = s.label(1360, 330, L("NOISE ∝ √t", "นอยส์ ∝ √t"), 50, RED, 0, 800, 0.02); s.fade(b, T("m3", 1.8))
    t4 = T("m4"); base = 820; H = 360
    groups = ((L("1 YEAR", "1 ปี"), "8%", "16%", 0.5, 640), (L("5 MIN", "5 นาที"), "0.0004%", "0.11%", 1 / 280, 1280))
    for k, (name, tv, nv, frac, gx) in enumerate(groups):
        tk = t4 + (0 if k == 0 else 1.0)
        for j, (val, h, col) in enumerate(((tv, max(3, H * frac), GOLD), (nv, H, RED))):
            x = gx - 110 + j * 130
            r = s.raw(f'<rect id="@ID@" x="{x}" y="{base - h:.1f}" width="96" height="{h:.1f}" rx="8" fill="{col}" '
                      f'style="opacity:0;transform-box:fill-box;transform-origin:50% 100%"/>', "bar")
            tl(f'tl.fromTo("#{r}", {{opacity: 1, scaleY: 0}}, {{scaleY: 1, duration: 0.5, ease: "power2.out", immediateRender: false}}, {tk + j * 0.15:.3f});')
            v = s.label(x + 48, base - h - 18, val, 30, col, 0, 800, 0.02); s.fade(v, tk + 0.4 + j * 0.15)
        nm = s.label(gx - 15, base + 50, name, 36, WHITE, 0, 800, 0.08); s.fade(nm, tk)
    lg = s.label(960, 915, L("GOLD = TREND · RED = NOISE  (EXAMPLE: 8% TREND, 16% VOLATILITY A YEAR)", "ทอง = เทรนด์ · แดง = นอยส์  (ตัวอย่าง: เทรนด์ 8%, ผันผวน 16% ต่อปี)"), 22, GREY, 0, 700, 0.06)
    s.fade(lg, t4 + 0.4)
    x280 = s.pill(1640, 560, L("NOISE ≈ 280× TREND", "นอยส์ ≈ 280 เท่า"), RED, "#fff", 30); s.pop(x280, t4 + 1.8, 0.4, 0.5)
    t5 = T("m5")
    for i in (a, b): out(i, t5 - 0.1)
    for k in range(7):
        sp = s.pill(420 + k * 180, 330, L("−spread", "−สเปรด"), "#3a1d22", "#ff8b96", 26, 0, False)
        s.pop(sp, t5 + 0.9 + k * 0.2, 0.25, 0.5)
    cue(t5 + 0.9, "whoosh-short_1", -28)


def decay(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    ch = P(s, 140, 1280, 170, 700, 24, 30, 90, o, L("PRICE", "ราคา"))
    down = [84, 81, 82, 78, 75, 76, 72, 69, 70, 66, 63, 64]
    ch.cs(mk(down, start=86, w=2), o + 0.1, 0.06)
    ch.line(45, 0, 23, GOLD, o + 0.6, L("THE LEVEL EVERYONE WATCHES", "ระดับที่ทุกคนรอ"), dash="12 8", size=24)
    t2 = T("d2")
    crowd_ = [person(s, 220 + k * 120, 900, 2.3, FIG, t2 + k * 0.08) for k in range(9)]
    for k in range(5):
        ch.zone(46 + k * 3.2, 48.6 + k * 3.2, 12 + k * 0.2, 23, "#2ec27e", t2 + 0.4 + k * 0.18, 0.22)
    turn = [60, 57, 55, 58, 61, 60, 64, 67, 66, 70, 73, 72]
    ch.cs(mk(turn, start=64, w=2), t2 + 1.4, 0.07, i0=12)
    ch.chip(8, 52, L("TURNS BEFORE THE LEVEL", "กลับตัวก่อนถึงระดับ"), t2 + 2.2, "#26302b", "#fff", 24)
    t3 = T("d3")
    for k, h in enumerate((300, 210, 145, 95, 55, 28)):
        x = 1390 + k * 75
        r = s.raw(f'<rect id="@ID@" x="{x}" y="{700 - h}" width="56" height="{h}" rx="6" fill="#2ec27e" style="opacity:0"/>', "eb")
        s.fade(r, t3 + k * 0.12, 0.3, y=10)
    el = s.label(1595, 750, L("EDGE PER TRADE", "ความได้เปรียบต่อเทรด"), 26, LBL, 0, 700, 0.1); s.fade(el, t3 + 0.4)
    ad = s.pill(1595, 330, L("ALPHA DECAY", "อัลฟ่าดีเคย์"), GOLD, "#111", 40); s.pop(ad, t3 + 0.2, 0.4, 0.5)
    cue(t3, "swell_2", -26)


def cta(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    head(s, L("IF YOU STILL TRADE", "ถ้ายังจะเทรด"), o + 0.1, x=560, y=190)
    items = (("ZOOM OUT", "ซูมออก"), ("KEEP COSTS LOW", "คุมค่าใช้จ่าย"), ("SIZE SMALL", "ใช้ไซส์เล็ก"), ("COUNT EVERY TRADE", "นับทุกเทรด"))
    t2 = T("c2"); span = max(2.0, t2 - o - 1.0)
    for k, (en, th) in enumerate(items):
        y = 320 + k * 120; tk = o + 0.5 + span * k / 4
        row = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="180" y="{y - 46}" width="760" height="92" rx="18" fill="#111814" stroke="#34433a" stroke-width="2"/>'
                    f'<circle cx="245" cy="{y}" r="25" fill="{GOLD}"/><path d="M 233 {y} L 242 {y + 11} L 259 {y - 11}" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<text x="300" y="{y + 15}" font-family="{FONT()}" font-weight="800" font-size="42" fill="#fff">{L(en, th)}</text></g>', "ck")
        s.fade(row, tk, 0.3, y=10)
    sign = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 1420 180 L 1560 420 L 1280 420 Z" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linejoin="round"/>'
                 f'<text x="1420" y="395" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="130" fill="{GOLD}">!</text></g>', "sg")
    s.pop(sign, t2 + 0.1, 0.4, 0.5)
    tg = s.pill(1420, 540, L("“100% SURE” FOR SALE", "ขาย “ความแน่นอน 100%”"), "#26302b", "#fff", 34, 0, False); s.pop(tg, t2 + 0.6, 0.35, 0.5)
    x = s.raw(f'<g id="@ID@" style="opacity:0">{xm_svg(1420, 540, 380, 26)}</g>', "x"); s.pop(x, t2 + 1.3, 0.3, 0.5)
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
    outro_w(k("order"))
