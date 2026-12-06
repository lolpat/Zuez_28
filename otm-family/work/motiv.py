"""OTM "The other side of the door" (en / th), OTM motivation look: for the families of traders. Dark page, glowing
minimal symbols, phrase captions with the spoken word in gold (mind.phrase_captions), the Order the Market outro.
Story: dinner, the phone shows the chart, "Good day?" "Down a little.", silence; this one is for the people at that
table; a red day isn't a bad day, breaking the plan is; ask "Did you stick to your plan?" not "How much did you make?";
no second scoreboard at home; talk rules on a calm day (money to trade, max monthly loss, bills money apart); support
won't move the market but can steady the hand that trades it. Technique learned from a Thai story TikTok the trader
shared; script, drawings and voice are our own. Voice only (no music, no sound effects). Candles: up #2962ff, down white."""
import math
from otm import *
from mind import lbl, pill, phrase_captions


def FWx(key, en, th, span=40):
    """time of the first word at/after mark `key` containing en / th (Thai words matched across a short joined window)"""
    sub = (th if TH() else en).lower()
    i0 = G["marks"][key]; ws = G["words"]
    for i in range(i0, min(len(ws), i0 + span)):
        acc = ""
        for j in range(i, min(len(ws), i + 6)):
            acc += ws[j]["text"].strip().lower()
            if sub in acc: return W(j if sub in ws[j]["text"].lower() else i)
    print("FWx fallback", key, sub)
    return K(key)


def bubble(s, x, y, w, en, th, fill, tcol, right, size=34):
    txt = L(en, th)
    fam, fw = ("Kanit", 700) if TH() else ("Montserrat", 800)
    fs = size + (4 if TH() else 0)
    while tw(txt, fs, 0.02) > w - 70: fs -= 2
    tail = (f'M {x + w - 46} {y + 90} L {x + w - 10} {y + 120} L {x + w - 84} {y + 90} Z' if right
            else f'M {x + 46} {y + 90} L {x + 10} {y + 120} L {x + 84} {y + 90} Z')
    return s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x}" y="{y}" width="{w}" height="96" rx="30" fill="{fill}" stroke="#3a3f47" stroke-width="2"/>'
                 f'<path d="{tail}" fill="{fill}"/><text x="{x + w / 2}" y="{y + 60}" text-anchor="middle" font-family="{fam}" '
                 f'font-weight="{fw}" font-size="{fs}" letter-spacing="0.02em" fill="{tcol}">{txt}</text></g>', "bb")


def person(s, x, y, col=GOLD, sc=1.0):
    r = 34 * sc
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 14px {col})"><circle cx="{x}" cy="{y}" r="{r:.1f}" fill="none" stroke="{col}" stroke-width="6"/>'
                 f'<path d="M {x - 62 * sc:.1f} {y + 120 * sc:.1f} Q {x - 62 * sc:.1f} {y + 52 * sc:.1f} {x:.1f} {y + 52 * sc:.1f} Q {x + 62 * sc:.1f} {y + 52 * sc:.1f} {x + 62 * sc:.1f} {y + 120 * sc:.1f}" '
                 f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/></g>', "pp")


def loop(s, cx, cy, r, col, w=6):
    ex, ey = cx + r * 0.5, cy - r * 0.866
    p = s.path(f"M {cx + r} {cy} A {r} {r} 0 1 1 {ex:.1f} {ey:.1f}", col, w, style=f"filter:drop-shadow(0 0 12px {col})")
    hd = s.raw(f'<polygon id="@ID@" points="{ex + 26:.1f},{ey + 6:.1f} {ex - 8:.1f},{ey - 20:.1f} {ex - 4:.1f},{ey + 22:.1f}" fill="{col}" style="opacity:0"/>', "lh")
    return p, hd


def scenes():
    fam = "Kanit" if TH() else "Montserrat"

    # 1  dinner: a plate, the phone face up with the chart; "Good day?" "Down a little." ... silence
    o, c = 0, K("turn") - 0.1
    s = S(o, c, first=True)
    s.spot(540, 0.5, "232,194,106", 40, 240, 1180)
    tm = lbl(s, 540, 470, "DINNER  ·  9:40 PM", "มื้อเย็น  ·  สามทุ่มสี่สิบ", 26, GREY, 0, 700, 0.3); s.fade(tm, 0.2, 0.4)
    pl = s.raw('<g id="@ID@" style="opacity:0"><circle cx="400" cy="760" r="150" fill="none" stroke="#ffffff" stroke-width="5"/>'
               '<circle cx="400" cy="760" r="105" fill="none" stroke="#7d838c" stroke-width="3"/>'
               '<path d="M 210 640 L 210 880 M 590 640 L 590 880" stroke="#7d838c" stroke-width="5" stroke-linecap="round"/></g>', "pl")
    s.fade(pl, 0.3, 0.4)
    ph = s.raw('<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 26px rgba(41,98,255,0.7))"><rect x="700" y="620" width="170" height="290" rx="26" fill="#0d1220" stroke="#2962ff" stroke-width="5"/></g>', "ph")
    s.fade(ph, 0.6, 0.4)
    ys = [(860, 820), (820, 840), (840, 790), (790, 760), (760, 775), (775, 730), (730, 750)]
    for k, (yo, yc) in enumerate(ys):
        x = 726 + 20 * k; col = UP if yc < yo else DOWN
        cd = s.raw(f'<g id="@ID@" style="opacity:0"><line x1="{x}" y1="{min(yo, yc) - 10}" x2="{x}" y2="{max(yo, yc) + 10}" stroke="{col}" stroke-width="2"/>'
                   f'<rect x="{x - 6}" y="{min(yo, yc)}" width="12" height="{max(4, abs(yc - yo))}" fill="{col}"/></g>', "pc")
        s.fade(cd, 0.8 + 0.08 * k, 0.2)
    t_e = K("h2")
    tl(f'tl.to("#{ph}", {{scale: 1.08, transformOrigin: "785px 765px", duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut"}}, {t_e + 0.2:.3f});')
    ey = s.raw('<g id="@ID@" style="opacity:0"><path d="M 735 560 Q 785 520 835 560 Q 785 600 735 560 Z" fill="none" stroke="#ffffff" stroke-width="4"/>'
               '<circle cx="785" cy="560" r="12" fill="#ffffff"/></g>', "ey")
    s.fade(ey, t_e + 0.1, 0.3)
    out(ey, K("ask") - 0.2, 0.25)
    b1 = bubble(s, 110, 1000, 430, "GOOD DAY?", "วันนี้เป็นไงบ้าง?", "#1b1e23", WHITE, False); s.fade(b1, FWx("ask", "good", "วันนี้") , 0.35, y=14)
    b2 = bubble(s, 540, 1130, 430, "DOWN A LITTLE.", "ติดลบนิดหน่อย", "#2a0e12", RED, True); s.fade(b2, FWx("h3", "down", "ติดลบ"), 0.35, y=14)
    t_q = K("h4")
    for i in (pl, ph, b1, b2):
        tl(f'tl.to("#{i}", {{opacity: 0.25, duration: 0.8}}, {t_q + 0.3:.3f});')
    out(tm, t_q + 0.2, 0.3)
    for k in range(3):
        d = s.raw(f'<circle id="@ID@" cx="{470 + 70 * k}" cy="440" r="14" fill="#7d838c" style="opacity:0"/>', "dt")
        s.fade(d, t_q + 0.5 + 0.2 * k, 0.2)
    qt = lbl(s, 540, 530, "SILENCE", "เงียบ", 30, GREY, 0, 800, 0.3); s.fade(qt, t_q + 1.1, 0.4)

    # 2  this one isn't for him: it's for the people at that table
    o, c = K("turn") - 0.1, K("truth") - 0.1
    s = S(o, c)
    s.spot(540, 0.5, "232,194,106", 40, 240, 1180)
    dr = s.raw('<g id="@ID@" style="opacity:0"><rect x="400" y="560" width="280" height="460" rx="8" fill="none" stroke="#ffffff" stroke-width="6"/>'
               '<circle cx="640" cy="800" r="10" fill="#ffffff"/></g>', "dr")
    s.fade(dr, K("turn") + 0.1, 0.35)
    nf = lbl(s, 540, 480, "NOT FOR THE TRADER", "ไม่ได้ทำให้เทรดเดอร์", 30, GREY, 0, 800, 0.2); s.fade(nf, K("turn") + 0.2, 0.35)
    t2 = K("turn2")
    out(dr, t2, 0.3); out(nf, t2, 0.3)
    for k, (x, sc) in enumerate(((330, 1.0), (540, 1.15), (750, 0.8))):
        p = person(s, x, 700 if sc != 0.8 else 740, GOLD, sc); s.fade(p, t2 + 0.15 + 0.2 * k, 0.35, y=14)
    tb = s.raw('<line id="@ID@" x1="200" y1="900" x2="880" y2="900" stroke="#ffffff" stroke-width="6" stroke-linecap="round" style="opacity:0"/>', "tb")
    s.fade(tb, t2 + 0.1, 0.35)
    ft = lbl(s, 540, 1010, "FOR THE PEOPLE AT THE TABLE", "สำหรับคนที่นั่งโต๊ะเดียวกัน", 32, GOLD, 0, 800, 0.12); s.fade(ft, t2 + 0.6, 0.4)

    # 3  what families never see: plan followed, still red; red day != bad day; breaking the plan is
    o, c = K("truth") - 0.1, K("two") - 0.1
    s = S(o, c)
    hd = lbl(s, 540, 480, "WHAT MOST FAMILIES NEVER SEE", "สิ่งที่คนในบ้านไม่เคยเห็น", 30, WHITE, 0, 800, 0.16); s.fade(hd, K("truth") + 0.1, 0.35)
    t_r = K("t2")
    cardp = s.raw('<rect id="@ID@" x="140" y="560" width="380" height="360" rx="22" fill="#14171c" stroke="#3a3f47" stroke-width="2" style="opacity:0"/>', "cp")
    s.fade(cardp, t_r, 0.3)
    pt = lbl(s, 330, 615, "THE PLAN", "แผน", 26, GREY, 0, 800, 0.2); s.fade(pt, t_r + 0.05, 0.3)
    parts = []
    for k in range(4):
        y = 690 + 62 * k
        bx = s.raw(f'<rect id="@ID@" x="190" y="{y - 22}" width="40" height="40" rx="8" fill="none" stroke="#7d838c" stroke-width="3" style="opacity:0"/>', "cb")
        s.fade(bx, t_r + 0.1, 0.2)
        ln = s.raw(f'<line id="@ID@" x1="260" y1="{y - 2}" x2="470" y2="{y - 2}" stroke="#3a3f47" stroke-width="10" stroke-linecap="round" style="opacity:0"/>', "cl")
        s.fade(ln, t_r + 0.1, 0.2)
        ck = check(s, 210, y - 2, 16, GOLD, 6); s.draw(ck, t_r + 0.4 + 0.25 * k, 0.25)
        parts += [bx, ln, ck]
    t_red = FWx("t2", "red", "แดง")
    dc = s.raw('<rect id="@ID@" x="560" y="560" width="380" height="360" rx="22" fill="#14171c" stroke="#3a3f47" stroke-width="2" style="opacity:0"/>', "cp")
    s.fade(dc, t_red - 0.4, 0.3)
    dt = lbl(s, 750, 615, "THE DAY", "ผลวันนี้", 26, GREY, 0, 800, 0.2); s.fade(dt, t_red - 0.35, 0.3)
    dv = s.label(750, 790, L("RED", "แดง"), 96, RED, 0, 800, 0.04); s.pop(dv, t_red, 0.4, 0.5)
    t3 = K("t3")
    for i in [cardp, dc, pt, dt, dv] + parts: out(i, t3 - 0.15, 0.25)
    p1 = s.label(540, 720, L("RED DAY ≠ BAD DAY", "วันที่แดง ≠ วันที่แย่"), 64, WHITE, 0, 800, 0.03); s.pop(p1, t3 + 0.1, 0.45, 0.5)
    t_b = FWx("t3", "breaking", "ทิ้งแผน")
    p2 = pill(s, 540, 860, "BAD DAY = BREAKING THE PLAN", "วันที่แย่ = วันที่ทิ้งแผน", RED, "#ffffff", 34); s.pop(p2, t_b, 0.4, 0.5)

    # 4  change one question: "How much did you make?" grades the market; "Did you stick to your plan?" grades him
    o, c = K("two") - 0.1, K("bag") - 0.1
    s = S(o, c)
    hd = lbl(s, 540, 480, "CHANGE ONE QUESTION", "เปลี่ยนคำถามข้อเดียว", 30, GOLD, 0, 800, 0.2); s.fade(hd, K("two") + 0.1, 0.35)
    t1, t2_, t3_ = K("a1"), K("a2"), K("a3")
    q1 = bubble(s, 90, 570, 760, "HOW MUCH DID YOU MAKE?", "วันนี้ได้เท่าไหร่?", "#1b1e23", WHITE, False); s.fade(q1, t1, 0.35, y=14)
    q2 = bubble(s, 230, 830, 760, "DID YOU STICK TO YOUR PLAN?", "วันนี้ทำตามแผนไหม?", GOLD, "#111111", True); s.fade(q2, t2_, 0.35, y=14)
    tl(f'tl.to("#{q1}", {{opacity: 0.4, duration: 0.4}}, {t3_ + 0.2:.3f});')
    x1 = xmark(s, 900, 618, 24, RED, 8); s.draw(x1, t3_ + 0.2, 0.3)
    g1 = lbl(s, 470, 760, "GRADES THE MARKET", "ให้คะแนนตลาด", 30, RED, 0, 800, 0.14); s.fade(g1, t3_ + 0.3, 0.3)
    t_h = FWx("a3", "second", "ที่สอง")
    c2 = check(s, 180, 878, 24, GOLD, 8); s.draw(c2, t_h + 0.2, 0.3)
    g2 = lbl(s, 610, 1020, "GRADES HIM", "ให้คะแนนตัวเขา", 34, GOLD, 0, 800, 0.14); s.fade(g2, t_h + 0.3, 0.3)

    # 5  he replays every loss at night; no second scoreboard at home
    o, c = K("bag") - 0.1, K("rules") - 0.1
    s = S(o, c)
    s.spot(540, 0.35, "120,140,255", 40, 220, 1100)
    mn = s.raw('<path id="@ID@" d="M 600 520 A 70 70 0 1 0 660 620 A 55 55 0 1 1 600 520 Z" fill="#c9ced6" style="opacity:0;filter:drop-shadow(0 0 18px rgba(201,206,214,0.6))"/>', "mn")
    s.fade(mn, K("bag") + 0.1, 0.4)
    lp, lh = loop(s, 540, 800, 150, RED, 7); s.draw(lp, K("bag") + 0.3, 0.7, "power1.inOut"); s.pop(lh, K("bag") + 0.95, 0.2, 0.5)
    t_end = K("bag2") - 0.1
    tl(f'tl.to("#{lp}", {{rotation: 360, svgOrigin: "540 800", duration: {max(0.5, t_end - K("bag") - 1.0):.3f}, ease: "none"}}, {K("bag") + 1.0:.3f});')
    tl(f'tl.to("#{lh}", {{rotation: 360, svgOrigin: "540 800", duration: {max(0.5, t_end - K("bag") - 1.0):.3f}, ease: "none"}}, {K("bag") + 1.0:.3f});')
    rl = lbl(s, 540, 812, "EVERY LOSS", "ทุกการขาดทุน", 30, WHITE, 0, 800, 0.1); s.fade(rl, K("bag") + 0.5, 0.3)
    rp = lbl(s, 540, 1020, "REPLAYED AT NIGHT", "คิดซ้ำทุกคืน", 28, RED, 0, 800, 0.2); s.fade(rp, FWx("bag", "replays", "คิดซ้ำ") + 0.1, 0.3)
    tb2 = K("bag2")
    for i in (lp, lh, rl, rp, mn): out(i, tb2 - 0.1, 0.25)
    sb = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="300" y="620" width="480" height="260" rx="20" fill="#14171c" stroke="#ffffff" stroke-width="5"/>'
               f'<text x="540" y="690" text-anchor="middle" font-family="{fam}" font-weight="800" font-size="{28 if not TH() else 30}" letter-spacing="3" fill="#7d838c">{L("HOME SCOREBOARD", "กระดานคะแนนที่บ้าน")}</text>'
               f'<text x="540" y="820" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="96" fill="#ffffff">0 : 1</text></g>', "sb")
    s.fade(sb, tb2 + 0.1, 0.35, y=14)
    xs = xmark(s, 540, 750, 150, RED, 10); s.draw(xs, FWx("bag2", "scoreboard", "กระดานคะแนน") + 0.2, 0.35)
    ns = lbl(s, 540, 1000, "HE DOESN'T NEED A SECOND ONE", "เขาไม่ต้องการอีกอัน", 30, WHITE, 0, 800, 0.1); s.fade(ns, FWx("bag2", "scoreboard", "กระดานคะแนน") + 0.4, 0.3)

    # 6  worried about money? talk rules, not results, on a calm day: 3 rules
    o, c = K("rules") - 0.1, K("end") - 0.1
    s = S(o, c)
    s.spot(540, 0.4, "232,194,106", 40, 240, 1180)
    wq = lbl(s, 540, 600, "WORRIED ABOUT THE MONEY?", "กังวลเรื่องเงิน?", 36, WHITE, 0, 800, 0.08); s.fade(wq, K("rules") + 0.1, 0.35)
    fr = lbl(s, 540, 680, "THAT'S FAIR", "เป็นเรื่องปกติ", 28, GREY, 0, 800, 0.2); s.fade(fr, FWx("rules", "fair", "ปกติ"), 0.3)
    t0 = K("r0")
    out(wq, t0 - 0.1, 0.25); out(fr, t0 - 0.1, 0.25)
    hd = pill(s, 540, 500, "TALK RULES, NOT RESULTS", "คุยเรื่องกติกา ไม่ใช่กำไร", GOLD, "#0b0b0b", 34); s.pop(hd, t0 + 0.1, 0.4, 0.5)
    cm = lbl(s, 540, 590, "ON A CALM DAY, NOT AFTER A LOSS", "ตอนใจเย็น ไม่ใช่หลังขาดทุน", 26, GREY, 0, 800, 0.12); s.fade(cm, FWx("r0", "calm", "ใจเย็น"), 0.3)
    items = [("WHICH MONEY CAN BE TRADED", "เงินก้อนไหนเอามาเทรดได้"), ("MAX LOSS IN A MONTH", "ขาดทุนสูงสุดต่อเดือน"),
             ("BILLS MONEY KEPT APART", "เงินค่าใช้จ่ายในบ้าน แยกไว้")]
    for k, ((en, th), t) in enumerate(zip(items, (K("r1"), K("r2"), K("r3")))):
        y = 720 + 130 * k
        g = (f'<g id="@ID@" style="opacity:0"><rect x="70" y="{y - 50}" width="940" height="100" rx="22" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.15" stroke-width="2"/>'
             f'<circle cx="130" cy="{y}" r="30" fill="{GOLD}"/><text x="130" y="{y + 12}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="32" fill="#111">{k + 1}</text>'
             f'<text x="185" y="{y + 12}" font-family="{fam}" font-weight="{700 if TH() else 800}" font-size="{37 if TH() else 32}" fill="#ffffff">{L(en, th)}</text></g>')
        i = s.raw(g, "rw"); s.fade(i, t, 0.35, y=14)

    # 7  support won't move the market, but it can steady the hand that trades it; send this to someone at home
    o, c = K("end") - 0.1, K("order") - 0.05
    s = S(o, c)
    s.spot(540, 0.45, "232,194,106", 40, 260, 1240)
    ml = lbl(s, 540, 500, "THE MARKET", "ตลาด", 28, GREY, 0, 800, 0.3); s.fade(ml, K("end") + 0.1, 0.3)
    C = path_candles([(0, 50), (3, 58), (5, 52), (8, 62), (10, 56), (13, 66)], seed=31, noise=0.8, wick=0.8)
    ch = Chart(C, 14, 190, 890, 560, 820, 46, 70, 0.6)
    gr = s.raw(f'<g id="@ID@" style="opacity:0">' + ch.candles() + "</g>", "mc"); s.fade(gr, K("end") + 0.2, 0.4)
    t_mv = FWx("end", "move", "ขยับ")
    xm = xmark(s, 540, 690, 90, RED, 9); s.draw(xm, t_mv + 0.1, 0.3)
    nm = lbl(s, 540, 890, "SUPPORT WON'T MOVE IT", "กำลังใจขยับตลาดไม่ได้", 28, WHITE, 0, 800, 0.12); s.fade(nm, t_mv + 0.2, 0.3)
    t2e = K("end2")
    for i in (ml, gr, xm, nm): out(i, t2e - 0.1, 0.25)
    jag = "M 160 760 " + " ".join(f"L {160 + 38 * k} {760 + (-70 if k % 2 else 70) * (1 - k / 20)}" for k in range(1, 21))
    jp = s.path(jag, RED, 5, style="filter:drop-shadow(0 0 10px rgba(255,77,94,0.6))"); s.draw(jp, t2e + 0.05, 0.5, "none")
    out(jp, t2e + 0.9, 0.3)
    st = s.path("M 160 760 L 920 760", GOLD, 7, style=f"filter:drop-shadow(0 0 14px {GOLD})"); s.draw(st, t2e + 0.9, 0.6)
    sh = s.label(540, 900, L("A STEADY HAND", "มือที่นิ่งขึ้น"), 64, GOLD, 0, 800, 0.04); s.pop(sh, FWx("end2", "steady", "นิ่ง") + 0.1, 0.45, 0.5)
    t_s = K("send")
    for i in (st, sh): out(i, t_s - 0.1, 0.25)
    hs = s.raw('<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 16px rgba(232,194,106,0.6))">'
               f'<path d="M 400 790 L 540 660 L 680 790 L 680 960 L 400 960 Z" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linejoin="round"/>'
               f'<rect x="510" y="870" width="60" height="90" fill="none" stroke="{GOLD}" stroke-width="6"/></g>', "hs")
    s.pop(hs, t_s + 0.1, 0.45, 0.5)
    sp = pill(s, 540, 1060, "SEND THIS TO SOMEONE AT HOME", "ส่งให้คนที่บ้านดู", WHITE, "#0b0b0b", 30); s.pop(sp, t_s + 0.4, 0.4, 0.5)


def build():
    for w in G["words"]:                                   # no quote marks in the captions
        w["text"] = w["text"].replace('"', "").replace("“", "").replace("”", "")
    scenes(); phrase_captions()
    outro(K("order") - 0.05)
    write()
