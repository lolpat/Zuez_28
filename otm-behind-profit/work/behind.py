"""OTM "Behind the profit": an original mindset Reel (people see one green screenshot and call it luck; nobody sees the
nights of backtesting, the blown accounts, the days he almost quit; he just kept showing up; every loss and every
comeback counted; one green trade weighs less than everything he carried; you never see the whole chart; still being
here is the win). OTM motivation look (like otm-time): dark page, glowing minimal symbols, phrase captions with the
spoken word in gold (mind.py), the Order the Market outro. EN Quentin / TH Patinya. Candles: up #2962ff, down white."""
import math
from otm import *
from mind import kw, lbl, pill, phrase_captions

MASS = "#0f1722"


def anim(sel, frm, to, t, d, ease="none"):
    tl(f'tl.fromTo("#{sel}", {frm}, {{...{to}, duration: {d:.3f}, ease: "{ease}", immediateRender: false}}, {t:.3f});')


def strike(s, x, y, en, th, size, t):
    """a red line through a centred label"""
    w = tw(L(en, th), round(size * 1.1) if TH() else size, 0 if TH() else 0.12) / 2 + 14
    p = s.path(f"M {x - w:.0f} {y} L {x + w:.0f} {y}", RED, 6); s.draw(p, t, 0.3)
    return p


def scenes():
    # 1  the green screenshot ... and the part under the water
    o, c = 0, K("see") - 0.1
    s = S(o, c, first=True)
    s.spot(540, 0.45, "61,220,151", 40, 240, 1240)
    cd = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 22px rgba(61,220,151,0.45))">'
               f'<rect x="290" y="470" width="500" height="250" rx="26" fill="#11161d" stroke="{GREEN}" stroke-width="3"/>'
               f'<text x="540" y="530" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" letter-spacing="3" fill="#7d838c">XAUUSD · BUY</text>'
               f'<text x="540" y="626" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="74" fill="{GREEN}">+$2,450</text>'
               f'<text x="540" y="682" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="22" letter-spacing="3" fill="#7d838c">CLOSED  ✓</text></g>', "cd")
    s.pop(cd, 0.25, 0.5, 0.6); cue(0.25, "whoosh-short_1", -26)
    t_w = K("h2") + 0.1
    wl = s.path("M 60 780 L 1020 780", LBLUE, 4, style="filter:drop-shadow(0 0 10px #7d9bff)"); s.draw(wl, t_w, 0.7)
    t_m = kw("h2", 5, 1)
    ms = s.raw(f'<path id="@ID@" d="M 300 790 L 780 790 L 930 990 L 860 1220 L 600 1310 L 300 1260 L 160 1030 Z" fill="{MASS}" '
               f'stroke="#2a3a52" stroke-width="3" style="opacity:0"/>', "ms")
    s.fade(ms, t_m, 0.6, y=40); cue(t_m, "swell_1", -24)
    qm = s.label(540, 1110, "?", 170, GREY, 0, 800, 0); s.pop(qm, kw("h2", 7, 2), 0.45, 0.4)
    wt = lbl(s, 540, 1215, "WHAT IT TOOK", "ผ่านอะไรมาบ้าง", 28, LBL, 0, 800, 0.2); s.fade(wt, kw("h2", 9, 2) + 0.2, 0.35)

    # 2  some people see one big win ... and call it luck
    o, c = K("see") - 0.1, K("nobody") - 0.1
    s = S(o, c)
    sp = lbl(s, 540, 500, "SOME PEOPLE SEE", "บางคนเห็นแค่", 28, GREY, 0, 800, 0.2); s.fade(sp, K("see") + 0.1, 0.35)
    s.spot(540, 0.45, "41,98,255", 40, 220, 1060)
    bc = big_candle(s, 540, 130, 590, 1000, 650, 1040, 0); s.pop(bc, kw("see", 3, 0) + 0.1, 0.5, 0.3, "50% 100%")
    cue(kw("see", 3, 0) + 0.1, "whoosh-short_2", -26)
    bw = pill(s, 540, 1120, "ONE BIG WIN", "ชนะครั้งใหญ่ครั้งเดียว", GOLD, "#0b0b0b", 32); s.pop(bw, kw("see", 5, 0) + 0.2, 0.35, 0.5)
    lk = lbl(s, 540, 1250, "= LUCK?", "= โชคดี?", 56, GREY, 0, 800, 0.08); s.fade(lk, kw("see", 11, 1), 0.4)

    # 3  under the water: nights of backtesting, blown accounts, days he almost quit
    o, c = K("nobody") - 0.1, K("not") - 0.1
    s = S(o, c)
    wl = s.path("M 60 560 L 1020 560", LBLUE, 4, drawn=True, style="opacity:0.8;filter:drop-shadow(0 0 10px #7d9bff)")
    tip = s.raw(f'<g id="@ID@"><path d="M 455 560 L 540 470 L 625 560 Z" fill="{GREEN}" fill-opacity="0.85" style="filter:drop-shadow(0 0 14px {GREEN})"/>'
                f'<text x="540" y="448" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="{GREEN}">+$2,450</text></g>', "tp")
    ms = s.raw(f'<path id="@ID@" d="M 400 566 L 680 566 L 960 840 L 900 1200 L 620 1320 L 250 1260 L 120 900 Z" fill="{MASS}" stroke="#2a3a52" stroke-width="3"/>', "ms")
    s.spot(540, 0.3, "125,155,255", 40, 280, 1300)
    t1 = kw("nobody", 3, 0)
    mn = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 14px rgba(232,194,106,0.6))"><circle cx="540" cy="650" r="34" fill="{GOLD}"/>'
               f'<circle cx="556" cy="638" r="30" fill="{MASS}"/></g>', "mn")
    s.pop(mn, t1, 0.4, 0.5); cue(t1, "whoosh-short_1", -28)
    nb = lbl(s, 540, 740, "NIGHTS OF BACKTESTING", "คืนที่นั่ง backtest", 30, WHITE, 0, 800, 0.08); s.fade(nb, t1 + 0.2, 0.35)
    nw = lbl(s, 540, 784, "NO ONE WATCHING", "ไม่มีใครมอง", 22, GREY, 0, 800, 0.2); s.fade(nw, kw("nobody", 7, 2), 0.35)
    t2 = K("blown") + 0.3
    for k in range(3):
        x = 400 + 140 * k; t = t2 + 0.25 * k
        a = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 55}" y="860" width="110" height="86" rx="12" fill="{RED}" fill-opacity="0.2" stroke="{RED}" stroke-width="3"/>'
                  f'<text x="{x}" y="917" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#ffffff">$</text></g>', "ac")
        s.pop(a, t, 0.3, 0.6)
        xm = xmark(s, x, 903, 26, RED, 6); s.draw(xm, t + 0.15, 0.25)
    cue(t2, "whoosh-short_2", -28)
    ba = lbl(s, 540, 1000, "BLOWN ACCOUNTS", "พอร์ตที่ล้างไป", 30, RED, 0, 800, 0.12); s.fade(ba, t2 + 0.4, 0.35)
    t3 = kw("quit", 2, 0)
    aq = lbl(s, 540, 1130, "DAYS HE ALMOST QUIT", "วันที่เกือบเลิก", 30, LBL, 0, 800, 0.12); s.fade(aq, t3, 0.35)
    pulse(aq, t3 + 0.5, 2, 0.3, 0.3)

    # 4  not the most talented, not the fastest ... he just kept showing up
    o, c = K("not") - 0.1, K("every") - 0.1
    s = S(o, c)
    mt = lbl(s, 540, 560, "MOST TALENTED", "เก่งที่สุด", 42, GREY, 0, 800, 0.12); s.fade(mt, K("not") + 0.1, 0.3)
    strike(s, 540, 546, "MOST TALENTED", "เก่งที่สุด", 42, kw("not", 4, 0) + 0.3)
    fs = lbl(s, 540, 670, "FASTEST", "เร็วที่สุด", 42, GREY, 0, 800, 0.12); s.fade(fs, kw("not", 5, 1) + 0.05, 0.3)
    strike(s, 540, 656, "FASTEST", "เร็วที่สุด", 42, kw("not", 8, 1) + 0.3)
    tk = kw("kept", 2, 0) + (0.3 if TH() else 0)
    s.spot(540, 0.4, "232,194,106", 40, 300, 1180)
    days = L(["MON", "TUE", "WED", "THU", "FRI", "MON", "TUE"], ["จ.", "อ.", "พ.", "พฤ.", "ศ.", "จ.", "อ."])
    for k in range(7):
        x = 540 + (k - 3) * 128
        b = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 52}" y="820" width="104" height="120" rx="16" fill="#151a21" stroke="#3a3f47" stroke-width="3"/>'
                  f'<text x="{x}" y="854" text-anchor="middle" font-family="{"Kanit" if TH() else "Montserrat"}" font-weight="800" font-size="20" letter-spacing="2" fill="#7d838c">{days[k]}</text></g>', "dy")
        s.fade(b, K("kept") + 0.05 * k, 0.25)
        ck = check(s, x, 900, 24, GOLD, 7); s.draw(ck, tk + 0.16 * k, 0.2)
    cue(tk, "swell_1", -26)
    su = pill(s, 540, 1060, "KEPT SHOWING UP", "กลับมาทุกวัน", GOLD, "#0b0b0b", 34); s.pop(su, tk + 1.2, 0.4, 0.5)
    cue(tk + 1.2, "bell_C5", -22)

    # 5  every loss written down, every fall, every comeback ... it all counted
    o, c = K("every") - 0.1, K("weight") - 0.1
    s = S(o, c)
    jn = s.raw('<g id="@ID@" style="opacity:0"><rect x="330" y="450" width="420" height="190" rx="18" fill="#151a21" stroke="#3a3f47" stroke-width="3"/></g>', "jn")
    s.fade(jn, K("every") + 0.05, 0.3)
    jt = lbl(s, 540, 492, "TRADE JOURNAL", "TRADE JOURNAL", 20, GREY, 0, 800, 0.2); s.fade(jt, K("every") + 0.1, 0.3)
    for k, (r_, w_) in enumerate([("−1R", 150), ("−0.5R", 110), ("−1R", 170)]):
        y = 540 + 38 * k; t = kw("every", 1, 0) + 0.15 + 0.3 * k
        r = s.raw(f'<text id="@ID@" x="370" y="{y}" font-family="Montserrat" font-weight="800" font-size="24" fill="{RED}" style="opacity:0">{r_}</text>', "jr")
        s.fade(r, t, 0.2)
        ln = s.path(f"M 490 {y - 8} L {490 + w_} {y - 8}", "#7d838c", 4); s.draw(ln, t + 0.05, 0.3)
    pts = [(110, 760), (250, 1080), (370, 880), (500, 1170), (640, 930), (770, 1190), (1000, 720)]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    tot = sum(seg)
    t0, t1 = kw("every", 5, 1), kw("every", 15, 3)
    d = "M " + " L ".join(f"{x} {y}" for x, y in pts)
    ln = s.path(d, WHITE, 6, style="filter:drop-shadow(0 0 10px rgba(255,255,255,0.4))"); s.draw(ln, t0, t1 - t0, "none")
    cue(t0, "whoosh-long_1", -28)
    acc, dots = 0.0, []
    for k in range(1, len(pts)):
        acc += seg[k - 1]
        x, y = pts[k]
        fall = pts[k][1] > pts[k - 1][1]
        dt = s.raw(f'<circle id="@ID@" cx="{x}" cy="{y}" r="15" fill="{RED if fall else GOLD}" style="opacity:0;filter:drop-shadow(0 0 10px {RED if fall else GOLD})"/>', "dt")
        s.pop(dt, t0 + (t1 - t0) * acc / tot - 0.05, 0.25, 0.3)
        dots.append(dt)
    for dt in dots:
        tl(f'tl.to("#{dt}", {{attr: {{fill: "{GOLD}"}}, filter: "drop-shadow(0 0 14px {GOLD})", duration: 0.3}}, {t1 + 0.1:.3f});')
    ac = pill(s, 540, 1275, "IT ALL COUNTED", "นับหมดทุกครั้ง", GOLD, "#0b0b0b", 34); s.pop(ac, t1 + 0.1, 0.4, 0.5)
    cue(t1 + 0.1, "bell_A4", -20)

    # 6  the scale: one green trade vs everything he carried
    o, c = K("weight") - 0.1, K("judge") - 0.1
    s = S(o, c)
    px, py, arm, pan_y = 540, 600, 300, 860
    s.raw(f'<g id="@ID@"><path d="M {px} {py} L {px} 1170 M {px - 150} 1170 L {px + 150} 1170" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/></g>', "st")
    beam = s.raw(f'<g id="@ID@"><line x1="{px - arm}" y1="{py}" x2="{px + arm}" y2="{py}" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>'
                 f'<circle cx="{px}" cy="{py}" r="16" fill="{GOLD}"/></g>', "bm")

    def pan(cx):
        return (f'<line x1="{cx}" y1="{py}" x2="{cx - 100}" y2="{pan_y}" stroke="#7d838c" stroke-width="3"/>'
                f'<line x1="{cx}" y1="{py}" x2="{cx + 100}" y2="{pan_y}" stroke="#7d838c" stroke-width="3"/>'
                f'<path d="M {cx - 115} {pan_y} L {cx + 115} {pan_y} Q {cx} {pan_y + 70} {cx - 115} {pan_y} Z" fill="#1b1e23" stroke="#ffffff" stroke-width="4"/>')
    lx, rx = px - arm, px + arm
    lp = s.raw(f'<g id="@ID@">{pan(lx)}</g>', "lp")
    tr = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 14px {GREEN})"><rect x="{lx - 70}" y="{pan_y - 58}" width="140" height="54" rx="27" fill="{GREEN}"/>'
               f'<text x="{lx}" y="{pan_y - 22}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" fill="#0b0b0b">+$2,450</text></g>', "tr")
    s.pop(tr, kw("weight", 2, 0) + 0.1, 0.35, 0.5)
    ltx = lbl(s, lx, pan_y + 110, "1 GREEN TRADE", "กำไรไม้เดียว", 24, GREEN, 0, 800, 0.1); s.fade(ltx, kw("weight", 3, 0) + 0.1, 0.3)
    rp = s.raw(f'<g id="@ID@">{pan(rx)}</g>', "rp")
    names = L(["NIGHTS", "LOSSES", "DOUBT", "PRESSURE"], ["คืนที่อดนอน", "ขาดทุน", "ความสงสัย", "แรงกดดัน"])
    tb = kw("weight", 7, 1) + (0.3 if TH() else 0)
    blocks = []
    for k, nm in enumerate(names):
        y = pan_y - 30 - 50 * k
        b = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{rx - 92}" y="{y - 22}" width="184" height="44" rx="8" fill="#2a2f37" stroke="#7d838c" stroke-width="2"/>'
                  f'<text x="{rx}" y="{y + 8}" text-anchor="middle" font-family="{"Kanit" if TH() else "Montserrat"}" font-weight="{700 if TH() else 800}" font-size="{23 if TH() else 21}" letter-spacing="{0 if TH() else 1.5}" fill="#c9ced6">{nm}</text></g>', "bk")
        s.fade(b, tb + 0.2 * k, 0.25, y=-30)
        blocks.append(b)
    rt1 = lbl(s, rx, pan_y + 110, "EVERYTHING", "ทุกอย่าง", 24, LBL, 0, 800, 0.1); s.fade(rt1, tb + 0.1, 0.3)
    rt2 = lbl(s, rx, pan_y + 145, "HE CARRIED", "ที่เขาแบกมา", 24, LBL, 0, 800, 0.1); s.fade(rt2, tb + 0.3, 0.3)
    tt = kw("weight", 9, 1) + (1.3 if TH() else 0.35)
    ang = 13
    dy = round(arm * math.sin(math.radians(ang)), 1); dx = round(arm * (1 - math.cos(math.radians(ang))), 1)
    tl(f'tl.to("#{beam}", {{rotation: {ang}, svgOrigin: "{px} {py}", duration: 0.9, ease: "back.out(1.4)"}}, {tt:.3f});')
    for g, sx, sy in [(lp, dx, -dy), (tr, dx, -dy), (ltx, dx, -dy), (rp, -dx, dy), (rt1, -dx, dy), (rt2, -dx, dy)] + [(b, -dx, dy) for b in blocks]:
        tl(f'tl.to("#{g}", {{x: {sx}, y: {sy}, duration: 0.9, ease: "back.out(1.4)"}}, {tt:.3f});')
    cue(tt, "swell_1", -22)

    # 7  don't judge by one result: one candle, then the whole chart
    o, c = K("judge") - 0.1, K("proud") - 0.1
    s = S(o, c)
    piv = [(0, 46), (5, 22), (10, 44), (15, 16), (20, 52), (24, 30), (29, 64), (33, 38), (38, 58)]
    cs = path_candles(piv, seed=11, noise=1.6, wick=1.6)
    cs.append((58, 92, 56.5, 90))
    ch = Chart(cs, x0=80, x1=1000, top=600, bot=1180, pmin=8, pmax=96, bwf=0.68)
    n = len(cs) - 1
    lx_, ly_ = ch.x(n), ch.y(74)
    grp = s.uid("cg"); rest = s.uid("cr"); last = s.uid("lc")
    s.items.append(f'<g id="{grp}"><g id="{rest}" style="opacity:0">{ch.candles(0, n)}</g>'
                   f'<g id="{last}" style="filter:drop-shadow(0 0 16px rgba(41,98,255,0.7))">{ch.candle(n, sw=3)}</g></g>')
    sc0 = 3.0
    tl(f'tl.set("#{grp}", {{scale: {sc0}, svgOrigin: "{lx_:.1f} {ly_:.1f}", x: {540 - lx_:.1f}, y: {880 - ly_:.1f}}}, {o:.3f});')
    tl(f'tl.fromTo("#{last}", {{opacity: 0}}, {{opacity: 1, duration: 0.4, immediateRender: false}}, {K("judge") + 0.05:.3f});')
    orl = lbl(s, 540, 500, "ONE RESULT", "ผลลัพธ์ครั้งเดียว", 34, WHITE, 0, 800, 0.16); s.fade(orl, kw("judge", 6, 0) + (0.8 if TH() else 0), 0.35)
    tz = kw("judge", 9, 1) + (0.6 if TH() else 0)
    tl(f'tl.to("#{grp}", {{scale: 1, x: 0, y: 0, duration: 1.4, ease: "power2.inOut"}}, {tz:.3f});')
    s.fade(rest, tz + 0.1, 0.8)
    out(orl, tz, 0.3)
    cue(tz, "whoosh-long_1", -24)
    wc = lbl(s, 540, 500, "THE WHOLE CHART", "กราฟทั้งเส้น", 34, GOLD, 0, 800, 0.16); s.fade(wc, tz + 1.0, 0.4)

    # 8  be proud of the road; still being here is the win
    o, c = K("proud") - 0.1, K("order") - 0.05
    s = S(o, c)
    s.spot(540, 0.45, "232,194,106", 40, 300, 1040)
    road = "M 540 1010 C 220 960 860 860 540 800 C 300 755 760 690 560 610"
    rd = s.path(road, "#2a2f37", 38); s.draw(rd, K("proud") + 0.05, 0.9)
    tg = kw("proud", 4, 0) + (0.6 if TH() else 0)
    gl = s.path(road, GOLD, 6, style=f"filter:drop-shadow(0 0 12px {GOLD})"); s.draw(gl, tg, 1.4, "power1.inOut")
    fl = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 16px {GOLD})"><line x1="560" y1="612" x2="560" y2="490" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
               f'<path d="M 563 492 L 650 520 L 563 548 Z" fill="{GOLD}"/></g>', "fl")
    s.pop(fl, tg + 1.3, 0.4, 0.4, "0% 100%"); cue(tg + 1.3, "bell_E5", -22)
    yh = lbl(s, 540, 1050 + 20, "THE ROAD YOU'RE ON", "ทางที่คุณเดินมา", 26, GREY, 0, 800, 0.2); s.fade(yh, tg + 0.2, 0.35)
    out(yh, K("win") + 0.4, 0.3)
    tw_ = kw("win", 1, 1)
    sh = s.label(540, 1160, L("STILL HERE", "ยังอยู่ตรงนี้"), 84, GOLD, 0, 800, 0.04); s.pop(sh, tw_, 0.45, 0.5)
    cue(tw_, "swell_1", -22)
    tn = lbl(s, 540, 1250, "= THE WIN", "= ชนะแล้ว", 46, WHITE, 0, 800, 0.1); s.fade(tn, kw("win", 5, 2) - 0.05, 0.35)
    cue(kw("win", 5, 2), "bell_A4", -20)


def build():
    for w in G["words"]:                                   # no quote marks in the captions
        w["text"] = w["text"].replace('"', "").replace("“", "").replace("”", "")
    scenes(); phrase_captions()
    outro(K("order") - 0.05)
    write()
