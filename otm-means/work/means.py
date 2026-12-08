"""OTM "Live below your means" (en / th), OTM motivation look. Idea from a Thai talking-head clip the trader shared
(live below your means; conspicuous consumption); our own script, voice (Quentin / Patinya) and animation: dark page,
glowing minimal symbols, phrase captions with the spoken word in gold (mind.phrase_captions), the Order the Market
outro. No footage, images, words-for-word lines or audio from the clip. Voice only (no music, no sound effects)."""
from otm import *
from mind import lbl, pill, phrase_captions


def FWx(key, en, th, span=40):
    """time of the first word at/after mark `key` that contains en / th; inside a long Thai chunk the time is placed
    in proportion to where the match sits in the chunk"""
    sub = (th if TH() else en).lower()
    i0 = G["marks"][key]; ws = G["words"]
    for i in range(i0, min(len(ws), i0 + span)):
        t = ws[i]["text"].strip().lower(); k = t.find(sub)
        if k >= 0:
            return round(ws[i]["start"] + (ws[i]["end"] - ws[i]["start"]) * k / max(1, len(t)) + LEAD, 3)
    print("FWx fallback", key, sub)
    return K(key)


def figure(s, x, y, col, kind="", sc=1.0, glow=True):
    """a glowing person: head + shoulders; kind 'horns' (red horns) or 'halo' (gold ring above the head)"""
    r = 40 * sc
    g = (f'<g id="@ID@" style="opacity:0;{"filter:drop-shadow(0 0 16px " + col + ")" if glow else ""}">'
         f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="none" stroke="{col}" stroke-width="6"/>'
         f'<path d="M {x - 74 * sc:.1f} {y + 150 * sc:.1f} Q {x - 74 * sc:.1f} {y + 62 * sc:.1f} {x:.1f} {y + 62 * sc:.1f} Q {x + 74 * sc:.1f} {y + 62 * sc:.1f} {x + 74 * sc:.1f} {y + 150 * sc:.1f}" '
         f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
    if kind == "horns":
        g += (f'<path d="M {x - 26 * sc:.1f} {y - 30 * sc:.1f} Q {x - 46 * sc:.1f} {y - 62 * sc:.1f} {x - 30 * sc:.1f} {y - 86 * sc:.1f} Q {x - 22 * sc:.1f} {y - 58 * sc:.1f} {x - 10 * sc:.1f} {y - 38 * sc:.1f}" fill="{col}"/>'
              f'<path d="M {x + 26 * sc:.1f} {y - 30 * sc:.1f} Q {x + 46 * sc:.1f} {y - 62 * sc:.1f} {x + 30 * sc:.1f} {y - 86 * sc:.1f} Q {x + 22 * sc:.1f} {y - 58 * sc:.1f} {x + 10 * sc:.1f} {y - 38 * sc:.1f}" fill="{col}"/>')
    if kind == "halo":
        g += f'<ellipse cx="{x}" cy="{y - 62 * sc:.1f}" rx="{42 * sc:.1f}" ry="{11 * sc:.1f}" fill="none" stroke="{GOLD}" stroke-width="5"/>'
    if kind == "collar":
        g += f'<rect x="{x - 14 * sc:.1f}" y="{y + 60 * sc:.1f}" width="{28 * sc:.1f}" height="{14 * sc:.1f}" fill="#ffffff"/>'
    return s.raw(g + "</g>", "fg")


def bubble(s, x, y, w, en, th, fill, tcol, right, size=32):
    txt = L(en, th)
    fam, fw = ("Kanit", 700) if TH() else ("Montserrat", 800)
    fs = size + (4 if TH() else 0)
    while tw(txt, fs, 0.02) > w - 60: fs -= 2
    tail = (f'M {x + w - 46} {y + 86} L {x + w - 14} {y + 114} L {x + w - 84} {y + 86} Z' if right
            else f'M {x + 46} {y + 86} L {x + 14} {y + 114} L {x + 84} {y + 86} Z')
    return s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x}" y="{y}" width="{w}" height="90" rx="28" fill="{fill}" stroke="#3a3f47" stroke-width="2"/>'
                 f'<path d="{tail}" fill="{fill}"/><text x="{x + w / 2}" y="{y + 57}" text-anchor="middle" font-family="{fam}" '
                 f'font-weight="{fw}" font-size="{fs}" letter-spacing="0.02em" fill="{tcol}">{txt}</text></g>', "bb")


def bulb(s, x, y, col, sc=1.0):
    """a light bulb (the mind)"""
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 22px {col})">'
                 f'<path d="M {x - 70 * sc:.1f} {y:.1f} A {80 * sc:.1f} {80 * sc:.1f} 0 1 1 {x + 70 * sc:.1f} {y:.1f} Q {x + 40 * sc:.1f} {y + 50 * sc:.1f} {x + 36 * sc:.1f} {y + 90 * sc:.1f} '
                 f'L {x - 36 * sc:.1f} {y + 90 * sc:.1f} Q {x - 40 * sc:.1f} {y + 50 * sc:.1f} {x - 70 * sc:.1f} {y:.1f} Z" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M {x - 30 * sc:.1f} {y + 110 * sc:.1f} L {x + 30 * sc:.1f} {y + 110 * sc:.1f} M {x - 24 * sc:.1f} {y + 130 * sc:.1f} L {x + 24 * sc:.1f} {y + 130 * sc:.1f}" stroke="{col}" stroke-width="6" stroke-linecap="round"/></g>', "bl")


def tiptoe(s, x, y, col=WHITE):
    """a person standing on tiptoes: head, shoulders, two thin legs ending on the toes, heels lifted"""
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 14px {col})">'
                 f'<circle cx="{x}" cy="{y}" r="40" fill="none" stroke="{col}" stroke-width="6"/>'
                 f'<path d="M {x - 74} {y + 150} Q {x - 74} {y + 62} {x} {y + 62} Q {x + 74} {y + 62} {x + 74} {y + 150}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M {x - 26} {y + 150} L {x - 22} {y + 300} L {x - 12} {y + 330} M {x + 26} {y + 150} L {x + 22} {y + 300} L {x + 32} {y + 330}" '
                 f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>', "tt")


def bag(s, x, y, col, sc=1.0):
    """a shopping bag"""
    w, h = 150 * sc, 170 * sc
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 18px {col})">'
                 f'<path d="M {x - w / 2:.1f} {y:.1f} L {x + w / 2:.1f} {y:.1f} L {x + w / 2 + 14 * sc:.1f} {y + h:.1f} L {x - w / 2 - 14 * sc:.1f} {y + h:.1f} Z" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M {x - 36 * sc:.1f} {y:.1f} L {x - 36 * sc:.1f} {y - 30 * sc:.1f} A {36 * sc:.1f} {36 * sc:.1f} 0 0 1 {x + 36 * sc:.1f} {y - 30 * sc:.1f} L {x + 36 * sc:.1f} {y:.1f}" fill="none" stroke="{col}" stroke-width="6"/></g>', "bg")


def eye(s, x, y, sc=1.0, col=WHITE):
    return s.raw(f'<g id="@ID@" style="opacity:0"><path d="M {x - 60 * sc:.1f} {y} Q {x} {y - 46 * sc:.1f} {x + 60 * sc:.1f} {y} Q {x} {y + 46 * sc:.1f} {x - 60 * sc:.1f} {y} Z" fill="none" stroke="{col}" stroke-width="4"/>'
                 f'<circle cx="{x}" cy="{y}" r="{15 * sc:.1f}" fill="{col}"/></g>', "ey")


def scenes():
    # 1  live below your means: whoever stands on tiptoes can't stand for long
    o, c = 0, K("term") - 0.1
    s = S(o, c, first=True)
    s.spot(540, 0.45, "232,194,106", 40, 240, 1200)
    t1 = s.label(540, 470, L("LIVE BELOW", "ใช้ชีวิตให้ต่ำกว่า"), 64, WHITE, 0, 800, 0.04); s.pop(t1, 0.15, 0.45, 0.5)
    t2 = s.label(540, 550, L("YOUR MEANS", "ฐานะ"), 64, GOLD, 0, 800, 0.04); s.pop(t2, 0.35, 0.45, 0.5)
    tp = tiptoe(s, 540, 700); s.fade(tp, K("tall") + 0.1, 0.4, y=16)
    t_tip = FWx("tall", "tiptoe", "เขย่ง")
    tl(f'tl.to("#{tp}", {{rotation: 5, transformOrigin: "50% 100%", duration: 0.28, yoyo: true, repeat: 7, ease: "sine.inOut"}}, {t_tip:.3f});')
    gl = s.raw('<line id="@ID@" x1="380" y1="1032" x2="700" y2="1032" stroke="#7d838c" stroke-width="4" style="opacity:0"/>', "gl"); s.fade(gl, K("tall") + 0.1, 0.4)
    cs = pill(s, 540, 1130, "CAN'T STAND FOR LONG", "ยืนได้ไม่นาน", RED, "#ffffff", 30); s.pop(cs, FWx("tall", "long", "ไม่นาน"), 0.4, 0.5)

    # 2  conspicuous consumption: buying not for need but to be seen
    o, c = K("term") - 0.1, K("salary") - 0.1
    s = S(o, c)
    s.spot(540, 0.45, "232,194,106", 40, 240, 1200)
    t_cc = FWx("term", "conspicuous", "conspicuous")
    hd = lbl(s, 540, 430, "ECONOMISTS CALL IT", "นักเศรษฐศาสตร์เรียกว่า", 24, GREY, 0, 800, 0.2); s.fade(hd, K("term") + 0.1, 0.35)
    cc = s.pill(540, 510, "CONSPICUOUS CONSUMPTION", GOLD, "#0b0b0b", 32); s.pop(cc, t_cc, 0.45, 0.5)
    bg = bag(s, 540, 720, WHITE, 1.2); s.fade(bg, K("why") + 0.05, 0.4, y=14)
    t_nd = FWx("why", "need", "จำเป็น")
    nd = lbl(s, 540, 1000, "NOT BECAUSE YOU NEED IT", "ไม่ใช่เพราะจำเป็น", 28, GREY, 0, 800, 0.1); s.fade(nd, t_nd, 0.3)
    t_ot = FWx("why", "other", "คนอื่น")
    for k, (ex, ey_) in enumerate([(300, 700), (780, 700), (250, 880), (830, 880)]):
        e = eye(s, ex, ey_, 0.8); s.pop(e, t_ot + 0.08 * k, 0.35, 0.5)
    bs = pill(s, 540, 1110, "BUYING TO BE SEEN", "ซื้อเพื่อให้คนอื่นเห็น", WHITE, "#0b0b0b", 30); s.pop(bs, t_ot + 0.4, 0.4, 0.5)

    # 3  earning 3k, living like 10k: the gap is debt
    o, c = K("salary") - 0.1, K("proof") - 0.1
    s = S(o, c)
    s.spot(540, 0.4, "232,194,106", 40, 260, 1200)
    base = 1120
    ax = s.raw(f'<line id="@ID@" x1="250" y1="{base}" x2="830" y2="{base}" stroke="#7d838c" stroke-width="4" style="opacity:0"/>', "ax"); s.fade(ax, K("salary") + 0.05, 0.3)
    b1 = s.raw(f'<rect id="@ID@" x="300" y="{base - 200}" width="180" height="200" rx="10" fill="#2962ff" style="opacity:0;filter:drop-shadow(0 0 16px rgba(41,98,255,0.6))"/>', "b1")
    b2 = s.raw(f'<rect id="@ID@" x="600" y="{base - 600}" width="180" height="600" rx="10" fill="{RED}" style="opacity:0;filter:drop-shadow(0 0 16px rgba(255,77,94,0.6))"/>', "b2")
    t_in = K("salary") + 0.1; t_lv = FWx("salary", "living", "ใช้ชีวิต")
    for b, t in ((b1, t_in), (b2, t_lv)):
        tl(f'tl.fromTo("#{b}", {{opacity: 1, scaleY: 0, transformOrigin: "50% 100%"}}, {{scaleY: 1, duration: 0.6, ease: "power2.out", immediateRender: false}}, {t:.3f});')
    l1 = lbl(s, 390, base + 50, "INCOME 3K", "รายได้ 30K", 26, "#8fb0ff", 0, 800, 0.08); s.fade(l1, t_in + 0.2, 0.3)
    l2 = lbl(s, 690, base + 50, "LIFESTYLE 10K", "ใช้ชีวิตแบบ 100K+", 26, RED, 0, 800, 0.08); s.fade(l2, t_lv + 0.2, 0.3)
    gp = s.raw(f'<g id="@ID@" style="opacity:0"><line x1="300" y1="{base - 600}" x2="580" y2="{base - 600}" stroke="#ffffff" stroke-width="3" stroke-dasharray="10 8"/>'
               f'<line x1="390" y1="{base - 590}" x2="390" y2="{base - 214}" stroke="#ffffff" stroke-width="4"/>'
               f'<polygon points="380,{base - 588} 400,{base - 588} 390,{base - 604}" fill="#ffffff"/><polygon points="380,{base - 216} 400,{base - 216} 390,{base - 200}" fill="#ffffff"/></g>', "gp")
    s.fade(gp, t_lv + 0.8, 0.35)
    gd = pill(s, 390, base - 400, "GAP = DEBT", "ส่วนต่าง = หนี้", WHITE, "#0b0b0b", 26); s.pop(gd, t_lv + 1.0, 0.4, 0.5)

    # 4  you don't owe anyone proof of success
    o, c = K("proof") - 0.1, K("not") - 0.1
    s = S(o, c)
    s.spot(540, 0.45, "232,194,106", 40, 240, 1200)
    sc_ = s.label(540, 560, L("SUCCESS", "ความสำเร็จ"), 76, GOLD, 0, 800, 0.04); s.pop(sc_, K("proof") + 0.1, 0.45, 0.5)
    ne = s.label(540, 680, "≠", 90, RED, 0, 800, 0); s.pop(ne, FWx("proof", "proof", "พิสูจน์"), 0.35, 0.5)
    t_st = FWx("proof", "success", "สิ่งของ")
    bg = bag(s, 540, 800, WHITE, 1.0); s.fade(bg, t_st - 0.2, 0.35)
    st = lbl(s, 540, 1060, "STUFF", "สิ่งของ", 40, WHITE, 0, 800, 0.12); s.fade(st, t_st, 0.3)
    np_ = pill(s, 540, 1160, "NO PROOF OWED", "ไม่ต้องพิสูจน์ให้ใครดู", WHITE, "#0b0b0b", 28); s.pop(np_, t_st + 0.4, 0.4, 0.5)

    # 5  below your means is not living poorly: don't trade your future for an image today
    o, c = K("not") - 0.1, K("rule") - 0.1
    s = S(o, c)
    s.spot(540, 0.45, "232,194,106", 40, 260, 1220)
    nb = lbl(s, 540, 440, "BELOW YOUR MEANS ≠ LIVING POORLY", "ต่ำกว่าฐานะ ≠ ลำบาก", 30, WHITE, 0, 800, 0.08); s.fade(nb, K("not") + 0.2, 0.35)
    t_f = K("future")
    sf_ = figure(s, 540, 720, GOLD, "", 1.0); s.fade(sf_, K("not") + 0.3, 0.4, y=12)
    sg = s.raw('<line id="@ID@" x1="400" y1="880" x2="680" y2="880" stroke="#7d838c" stroke-width="4" style="opacity:0"/>', "sg"); s.fade(sg, K("not") + 0.3, 0.4)
    sl = lbl(s, 540, 950, "FEET FLAT ON THE GROUND", "ยืนเต็มเท้า มั่นคง", 28, GOLD, 0, 800, 0.12); s.fade(sl, FWx("not", "poorly", "ลำบาก"), 0.35)
    for i in (sf_, sg, sl): out(i, t_f - 0.15, 0.25)
    sc = s.raw('<g id="@ID@" style="opacity:0"><path d="M 540 780 L 500 1000 L 580 1000 Z" fill="none" stroke="#7d838c" stroke-width="5" stroke-linejoin="round"/>'
               '<line x1="420" y1="1000" x2="660" y2="1000" stroke="#7d838c" stroke-width="5"/></g>', "sc")
    s.fade(sc, t_f, 0.35)
    beam = s.raw(f'<g id="@ID@" style="opacity:0"><line x1="260" y1="780" x2="820" y2="780" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
                 f'<line x1="290" y1="780" x2="290" y2="840" stroke="#ffffff" stroke-width="3"/><line x1="790" y1="780" x2="790" y2="840" stroke="#ffffff" stroke-width="3"/>'
                 f'<path d="M 210 840 L 370 840 Q 290 900 210 840 Z" fill="none" stroke="#ffffff" stroke-width="5"/>'
                 f'<path d="M 710 840 L 870 840 Q 790 900 710 840 Z" fill="{GOLD}" stroke="{GOLD}" stroke-width="5"/>'
                 f'<circle cx="540" cy="780" r="10" fill="#ffffff"/></g>', "bm")
    s.fade(beam, t_f, 0.35)
    li = lbl(s, 290, 960, "AN IMAGE TODAY", "ภาพลักษณ์วันนี้", 24, WHITE, 0, 800, 0.08); s.fade(li, t_f + 0.2, 0.3)
    lf = lbl(s, 790, 960, "YOUR FUTURE", "อนาคตทางการเงิน", 24, GOLD, 0, 800, 0.08); s.fade(lf, t_f + 0.2, 0.3)
    t_w = FWx("future", "future", "อนาคต") + 0.3
    tl(f'tl.to("#{beam}", {{rotation: 9, svgOrigin: "540 780", duration: 0.8, ease: "power2.inOut"}}, {t_w:.3f});')
    tl(f'tl.to("#{li}", {{y: -88, duration: 0.8, ease: "power2.inOut"}}, {t_w:.3f});')
    tl(f'tl.to("#{lf}", {{y: 88, duration: 0.8, ease: "power2.inOut"}}, {t_w:.3f});')
    dt = pill(s, 540, 1160, "DON'T TRADE YOUR FUTURE", "อย่าเอาอนาคตไปแลก", GOLD, "#0b0b0b", 30); s.pop(dt, FWx("future", "image", "ภาพลักษณ์") + 0.2, 0.4, 0.5)

    # 6  never spend money you don't have / on a life you can't afford yet / to impress people who won't pay your debts
    o, c = K("rule") - 0.1, K("order") - 0.05
    s = S(o, c)
    s.spot(540, 0.4, "255,77,94", 40, 260, 1220)
    nv = pill(s, 540, 470, "NEVER", "อย่า", RED, "#ffffff", 40); s.pop(nv, K("rule") + 0.05, 0.4, 0.5)
    rows = [("rule", "SPEND MONEY YOU DON'T HAVE", "ใช้เงินที่ยังไม่มี"), ("buy", "BUY A LIFE YOU CAN'T AFFORD YET", "ซื้อชีวิตที่ยังเอื้อมไม่ถึง"),
            ("show", "TO IMPRESS PEOPLE WHO WON'T PAY YOUR DEBTS", "เพื่อโชว์คนที่ไม่เคยจ่ายหนี้ให้คุณ")]
    for k, (key, en, th) in enumerate(rows):
        y = 640 + k * 170; t = K(key) + 0.1
        xm = xmark(s, 150, y - 12, 22, RED, 7); s.draw(xm, t, 0.3)
        txt = L(en, th); fs = 30
        while tw(txt, fs + (3 if TH() else 0), 0.04) > 820 and fs > 20: fs -= 1
        r = s.label(200, y, txt, fs, WHITE, 0, 800, 0.04, "start"); s.fade(r, t + 0.05, 0.3)
    br = lbl(s, 540, 1180, "STAND FLAT. STAND LONG.", "ยืนเต็มเท้า แล้วจะยืนได้นาน", 30, GOLD, 0, 800, 0.12); s.fade(br, K("show") + 1.6, 0.4)


def build():
    scenes(); phrase_captions()
    outro(K("order") - 0.05)
    write()
