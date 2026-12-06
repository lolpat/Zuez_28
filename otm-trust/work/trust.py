"""OTM "Dinner with Satan" (en / th), OTM motivation look: a short on blind trust, re-made from a quote clip the trader
shared (the quote is often attributed to Machiavelli; it is not in his writings, so the screen says "often attributed").
Same message and order as the clip, our own voice (Quentin / Patinya) and our own animation: dark page, glowing minimal
symbols, phrase captions with the spoken word in gold (mind.phrase_captions), the Order the Market outro. No paintings,
no footage or audio from the clip. Voice only (no music, no sound effects)."""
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


def scenes():
    # 1  dinner: Satan on one side, a priest on the other; "close your eyes and trust me"
    o, c = 0, K("guard") - 0.1
    s = S(o, c, first=True)
    s.spot(540, 0.45, "232,194,106", 40, 240, 1180)
    at = lbl(s, 540, 420, "OFTEN ATTRIBUTED TO MACHIAVELLI", "คำพูดที่มักอ้างว่าเป็นของ MACHIAVELLI", 22, GREY, 0, 700, 0.24); s.fade(at, 0.2, 0.4)
    tb = s.raw('<g id="@ID@" style="opacity:0"><line x1="140" y1="960" x2="940" y2="960" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
               '<line x1="220" y1="960" x2="220" y2="1090" stroke="#7d838c" stroke-width="5"/><line x1="860" y1="960" x2="860" y2="1090" stroke="#7d838c" stroke-width="5"/>'
               '<circle cx="540" cy="930" r="34" fill="none" stroke="#7d838c" stroke-width="4"/></g>', "tb")
    s.fade(tb, 0.3, 0.4)
    t_sa, t_pr = FWx("hook", "satan", "ซาตาน"), FWx("hook", "priest", "บาทหลวง")
    sat = figure(s, 300, 700, RED, "horns"); s.fade(sat, t_sa, 0.4, y=14)
    st = lbl(s, 300, 920, "SATAN", "ซาตาน", 26, RED, 0, 800, 0.2); s.fade(st, t_sa + 0.1, 0.3)
    pr = figure(s, 780, 700, GOLD, "collar"); s.fade(pr, t_pr, 0.4, y=14)
    pt = lbl(s, 780, 920, "A PRIEST", "บาทหลวง", 26, GOLD, 0, 800, 0.2); s.fade(pt, t_pr + 0.1, 0.3)
    t_cl = FWx("hook", "close", "หลับหู")
    bb = bubble(s, 420, 480, 600, "CLOSE YOUR EYES. TRUST ME.", "หลับหูหลับตา ไว้ใจฉัน", "#1b1e23", WHITE, True); s.fade(bb, t_cl, 0.35, y=14)

    # 2  with Satan at the table, at least you know to stay on guard
    o, c = K("guard") - 0.1, K("real") - 0.1
    s = S(o, c)
    s.spot(540, 0.4, "255,77,94", 40, 240, 1180)
    sat = figure(s, 540, 640, RED, "horns", 1.3); s.fade(sat, K("guard") + 0.1, 0.4)
    eye = s.raw('<g id="@ID@" style="opacity:0"><path d="M 400 1010 Q 540 900 680 1010 Q 540 1120 400 1010 Z" fill="none" stroke="#ffffff" stroke-width="6"/>'
                '<circle cx="540" cy="1010" r="34" fill="#ffffff"/><circle cx="540" cy="1010" r="14" fill="#0b0b0b"/></g>', "ey")
    t_g = FWx("guard", "guard", "ระวัง")
    s.pop(eye, t_g - 0.3, 0.4, 0.5)
    og = pill(s, 540, 1170, "YOU KNOW TO STAY ON GUARD", "รู้ล่วงหน้าว่าต้องระวังตัว", WHITE, "#0b0b0b", 30); s.pop(og, t_g + 0.1, 0.4, 0.5)

    # 3  the real danger: claims to speak for God, switches minds off, explains every harm as God's will or a test
    o, c = K("real") - 0.1, K("satan") - 0.1
    s = S(o, c)
    s.spot(540, 0.45, "232,194,106", 40, 240, 1180)
    rd = pill(s, 540, 440, "THE REAL DANGER", "ภัยที่แท้จริง", RED, "#ffffff", 34); s.pop(rd, K("real") + 0.1, 0.4, 0.5)
    t_gd = FWx("real", "god", "พระเจ้า")
    hf = figure(s, 540, 640, GOLD, "halo", 1.1); s.fade(hf, K("real") + 0.4, 0.4, y=14)
    cl = lbl(s, 540, 860, "“I SPEAK FOR GOD”", "“ฉันเป็นคนของพระเจ้า”", 30, GOLD, 0, 800, 0.1); s.fade(cl, t_gd, 0.3)
    t_sh = K("shut")
    for i in (hf, cl): out(i, t_sh - 0.1, 0.25)
    b_on = bulb(s, 540, 700, GOLD, 1.2); s.fade(b_on, t_sh, 0.2)
    b_off = bulb(s, 540, 700, "#3a3f47", 1.2)
    t_off = FWx("shut", "off", "ปิด")
    tl(f'tl.to("#{b_on}", {{opacity: 0, duration: 0.25}}, {t_off + 0.2:.3f});')
    s.fade(b_off, t_off + 0.2, 0.25)
    so = lbl(s, 540, 940, "MINDS SWITCHED OFF", "ปิดสมองตัวเอง", 30, GREY, 0, 800, 0.16); s.fade(so, t_off + 0.4, 0.3)
    t_hm = K("harm")
    for i in (b_off, so): out(i, t_hm - 0.1, 0.25)
    ck = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 16px rgba(255,77,94,0.6))">'
               f'<rect x="380" y="560" width="320" height="320" rx="24" fill="none" stroke="{RED}" stroke-width="6"/>'
               f'<path d="M 540 560 L 510 640 L 570 700 L 520 790 L 550 880" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/></g>', "hm")
    s.fade(ck, t_hm + 0.05, 0.35)
    hl_ = lbl(s, 540, 940, "EVERY HARM", "ความเสียหายทุกอย่าง", 30, RED, 0, 800, 0.16); s.fade(hl_, t_hm + 0.15, 0.3)
    t_w, t_t = FWx("harm", "will", "ประสงค์"), FWx("harm", "test", "ทดสอบ")
    p1 = pill(s, 330, 1060, "GOD'S WILL", "พระประสงค์", "#1b1e23", GOLD, 32); s.pop(p1, t_w, 0.35, 0.5)
    p2 = pill(s, 750, 1060, "A TEST", "บททดสอบ", "#1b1e23", GOLD, 32); s.pop(p2, t_t, 0.35, 0.5)

    # 4  even Satan would say: leave my name out of this
    o, c = K("satan") - 0.1, K("trust") - 0.1
    s = S(o, c)
    s.spot(540, 0.4, "255,77,94", 40, 240, 1180)
    sat = figure(s, 540, 720, RED, "horns", 1.3); s.fade(sat, K("satan") + 0.1, 0.4)
    t_lv = FWx("satan", "leave", "อย่าลาก")
    bb = bubble(s, 170, 470, 740, "LEAVE MY NAME OUT OF THIS.", "อย่าลากชื่อฉันไปเกี่ยวเลย", "#2a0e12", WHITE, False); s.fade(bb, t_lv, 0.35, y=14)

    # 5  trust should never mean shutting off your own mind
    o, c = K("trust") - 0.1, K("list") - 0.1
    s = S(o, c)
    s.spot(540, 0.5, "232,194,106", 40, 260, 1240)
    tr = s.label(540, 560, L("TRUST", "ไว้ใจ"), 92, WHITE, 0, 800, 0.04); s.pop(tr, K("trust") + 0.1, 0.45, 0.5)
    ne = s.label(540, 680, "≠", 90, RED, 0, 800, 0); s.pop(ne, FWx("trust", "never", "ไม่ควร"), 0.35, 0.5)
    t_m = FWx("trust", "mind", "สติปัญญา")
    bo = bulb(s, 540, 860, GOLD, 1.0); s.fade(bo, FWx("trust", "shutting", "ปิด") - 0.2, 0.3)
    xm = xmark(s, 540, 880, 110, RED, 9); s.draw(xm, t_m, 0.3)
    ml = lbl(s, 540, 1110, "SWITCHING OFF YOUR MIND", "ปิดสติปัญญาของตัวเอง", 32, WHITE, 0, 800, 0.12); s.fade(ml, t_m + 0.1, 0.3)

    # 6  whoever sits in front of you: priest, politician, billionaire, friend, or Satan himself -> keep your mind on
    o, c = K("list") - 0.1, K("order") - 0.05
    s = S(o, c)
    s.spot(540, 0.45, "232,194,106", 40, 260, 1240)
    who = [("PRIEST", "บาทหลวง", "priest", "บาทหลวง", "collar", WHITE), ("POLITICIAN", "นักการเมือง", "politician", "การเมือง", "", WHITE),
           ("BILLIONAIRE", "เศรษฐีพันล้าน", "billionaire", "เศรษฐี", "", WHITE), ("FRIEND", "เพื่อน", "friend", "เพื่อน", "", WHITE),
           ("SATAN", "ซาตาน", "satan", "ซาตาน", "horns", RED)]
    xs = [140, 340, 540, 740, 940]
    for k, ((en, th, ken, kth, kind, col), x) in enumerate(zip(who, xs)):
        t = FWx("list", ken, kth)
        f = figure(s, x, 720, col, kind, 0.72); s.fade(f, t, 0.3, y=12)
        n = lbl(s, x, 890, en, th, 22, col, 0, 800, 0.06); s.fade(n, t + 0.05, 0.3)
    hd = lbl(s, 540, 500, "WHOEVER SITS IN FRONT OF YOU", "ไม่ว่าคนตรงหน้าจะเป็นใคร", 28, GREY, 0, 800, 0.16); s.fade(hd, K("list") + 0.1, 0.35)
    t_end = FWx("list", "billionaire", "เศรษฐี") + 0.3
    kb = bulb(s, 540, 1040, GOLD, 0.6); s.fade(kb, t_end, 0.35)
    kp = pill(s, 540, 1250, "KEEP YOUR MIND ON", "อย่าปิดสติปัญญาของตัวเอง", GOLD, "#0b0b0b", 30); s.pop(kp, t_end + 0.2, 0.4, 0.5)


def build():
    for w in G["words"]:                                   # no quote marks in the captions
        w["text"] = w["text"].replace('"', "").replace("“", "").replace("”", "")
    scenes(); phrase_captions()
    outro(K("order") - 0.05)
    write()
