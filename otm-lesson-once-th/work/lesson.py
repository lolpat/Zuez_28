"""OTM "Learn each lesson once": an original mindset Reel (a trader blew three accounts; the problem is not the losses
but the repeats; the market pays for an edge you can repeat; stop, review the last 50 trades, fix the one repeated
mistake). OTM motivation look (like otm-time): dark page, glowing minimal symbols, phrase captions with the spoken word
in gold (from mind.py), the Order the Market outro. EN Quentin / TH Patinya (the same voices as otm-mentor-ep1)."""
import random
from otm import *
from mind import kw, lbl, pill, phrase_captions


def loop(s, cx, cy, r, col, w=6):
    """an almost-closed circular arrow (the repeat loop)"""
    ex, ey = cx + r * 0.5, cy - r * 0.866
    p = s.path(f"M {cx + r} {cy} A {r} {r} 0 1 1 {ex:.1f} {ey:.1f}", col, w, style=f"filter:drop-shadow(0 0 12px {col})")
    hd = s.raw(f'<polygon id="@ID@" points="{ex + 26:.1f},{ey + 6:.1f} {ex - 8:.1f},{ey - 20:.1f} {ex - 4:.1f},{ey + 22:.1f}" fill="{col}" style="opacity:0"/>', "lh")
    return p, hd


def scenes():
    # 1  a message: "I've blown three accounts"
    o, c = 0, K("ask") - 0.1
    s = S(o, c, first=True)
    s.spot(540, 0.5, "232,194,106", 40, 240, 1180)
    nm = lbl(s, 540, 500, "A MESSAGE LAST NIGHT", "ข้อความเมื่อคืน", 26, GREY, 0, 700, 0.3); s.fade(nm, 0.2, 0.4)
    bb = s.raw('<g id="@ID@" style="opacity:0"><rect x="170" y="560" width="740" height="130" rx="34" fill="#1b1e23" stroke="#3a3f47" stroke-width="2"/>'
               '<path d="M 210 690 L 190 730 L 250 690 Z" fill="#1b1e23"/></g>', "bb")
    s.fade(bb, 0.4, 0.4, y=14)
    bt = lbl(s, 540, 638, "“I'VE BLOWN 3 ACCOUNTS”", "“ผมล้างพอร์ตมา 3 รอบแล้ว”", 34, WHITE, 0, 800, 0.04); s.fade(bt, K("h2") + 0.05, 0.3)
    cue(0.4, "whoosh-short_1", -26)
    for k in range(3):
        x = 270 + 270 * k; t = K("h2") + 0.3 + 0.4 * k
        cd = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 105}" y="800" width="210" height="190" rx="18" fill="none" stroke="#ffffff" stroke-width="4"/>'
                   f'<text x="{x}" y="850" text-anchor="middle" font-family="{"Kanit" if TH() else "Montserrat"}" font-weight="800" font-size="22" letter-spacing="2" fill="#7d838c">{L("ACCOUNT", "พอร์ต")} {k + 1}</text>'
                   f'<text x="{x}" y="935" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="50" fill="#ffffff">$</text></g>', "ac")
        s.fade(cd, 0.6 + 0.15 * k, 0.3)
        rd = s.raw(f'<rect id="@ID@" x="{x - 105}" y="800" width="210" height="190" rx="18" fill="{RED}" fill-opacity="0.28" stroke="{RED}" stroke-width="4" style="opacity:0"/>', "rd")
        s.fade(rd, t, 0.25)
        xm = xmark(s, x, 960, 22, RED, 7); s.draw(xm, t + 0.05, 0.25)
        cue(t, "whoosh-short_2", -28)
    nf = lbl(s, 540, 1130, "NOT MADE FOR THIS?", "ไม่เหมาะกับการเทรด?", 30, GREY, 0, 800, 0.12); s.fade(nf, kw("h2", 4, 1) + 0.1, 0.4)

    # 2  one question: what did the first account teach you?  ... no answer
    o, c = K("ask") - 0.1, K("prob") - 0.1
    s = S(o, c)
    oq = lbl(s, 540, 520, "ONE QUESTION", "คำถามข้อเดียว", 28, GOLD, 0, 800, 0.3); s.fade(oq, K("ask") + 0.1, 0.35)
    s.spot(540, 0.45, "232,194,106", 40, 240, 1000)
    qm = s.label(540, 860, "?", 260, GOLD, 0, 800, 0); s.pop(qm, K("ask") + 0.3, 0.5, 0.4)
    tl(f'tl.to("#{qm}", {{opacity: 0, duration: 0.3}}, {K("q") - 0.1:.3f});')
    qp = pill(s, 540, 760, "WHAT DID ACCOUNT 1 TEACH YOU?", "พอร์ตแรก สอนอะไรคุณ?", GOLD, "#0b0b0b", 32); s.pop(qp, K("q") + 0.1, 0.4, 0.6)
    cue(K("q") + 0.1, "bell_C5", -22)
    for k in range(3):
        d = s.raw(f'<circle id="@ID@" cx="{470 + 70 * k}" cy="1010" r="14" fill="#7d838c" style="opacity:0"/>', "dt")
        s.fade(d, K("silent") + 0.15 * k, 0.2)
    na = lbl(s, 540, 1110, "NO ANSWER", "ตอบไม่ได้", 28, GREY, 0, 800, 0.3); s.fade(na, K("silent") + 0.5, 0.4)

    # 3  the real problem: not the losses, the repeats (x3)
    o, c = K("prob") - 0.1, K("mkt") - 0.1
    s = S(o, c)
    rp = lbl(s, 540, 500, "THE REAL PROBLEM", "ปัญหาจริงๆ", 30, WHITE, 0, 800, 0.2); s.fade(rp, K("prob") + 0.1, 0.35)
    ls = lbl(s, 540, 600, "LOSSES", "การขาดทุน", 40, GREY, 0, 800, 0.1); s.fade(ls, kw("prob", 4, 1), 0.3)
    st = s.path("M 390 588 L 690 588", RED, 6); s.draw(st, kw("prob", 6, 1) + 0.3, 0.35)
    lp, lh = loop(s, 540, 900, 170, RED, 7); s.draw(lp, kw("prob", 7, 2), 0.7, "power1.inOut"); s.pop(lh, kw("prob", 7, 2) + 0.65, 0.2, 0.5)
    tl(f'tl.to("#{lp}", {{rotation: 360, svgOrigin: "540 900", duration: {c - kw("prob", 7, 2) - 0.8:.3f}, ease: "none"}}, {kw("prob", 7, 2) + 0.8:.3f});')
    tl(f'tl.to("#{lh}", {{rotation: 360, svgOrigin: "540 900", duration: {c - kw("prob", 7, 2) - 0.8:.3f}, ease: "none"}}, {kw("prob", 7, 2) + 0.8:.3f});')
    sm = lbl(s, 540, 890, "SAME", "ผิดพลาด", 34, WHITE, 0, 800, 0.1); s.fade(sm, kw("prob", 7, 2) + 0.4, 0.3)
    sm2 = lbl(s, 540, 935, "MISTAKE", "เดิม", 34, WHITE, 0, 800, 0.1); s.fade(sm2, kw("prob", 7, 2) + 0.4, 0.3)
    rl = lbl(s, 540, 1130, "THE REPEATS", "การทำซ้ำ", 30, RED, 0, 800, 0.2); s.fade(rl, kw("prob", 8, 2) + 0.1, 0.3)
    cue(kw("prob", 7, 2), "swell_1", -24)
    t3 = kw("prob", 12, 4)
    for k in range(3):
        p = s.pill(380 + 160 * k, 1220, f"×{k + 1}", RED, "#fff", 30); s.pop(p, t3 + 0.45 * k, 0.3, 0.5)
        cue(t3 + 0.45 * k, "bell_G4", -26)

    # 4  the market doesn't pay for screen time; it pays for an edge you can repeat + discipline
    o, c = K("mkt") - 0.1, K("stop") - 0.1
    s = S(o, c)
    hp = lbl(s, 540, 500, "THE MARKET PAYS FOR", "ตลาดจ่ายให้กับ", 28, WHITE, 0, 800, 0.2); s.fade(hp, K("mkt") + 0.1, 0.35)
    mon = s.raw('<g id="@ID@" style="opacity:0"><rect x="160" y="620" width="300" height="190" rx="14" fill="none" stroke="#ffffff" stroke-width="5"/>'
                '<line x1="310" y1="810" x2="310" y2="860" stroke="#ffffff" stroke-width="5"/><line x1="240" y1="862" x2="380" y2="862" stroke="#ffffff" stroke-width="5"/>'
                '<circle cx="310" cy="715" r="52" fill="none" stroke="#7d838c" stroke-width="4"/><path d="M 310 715 L 310 682 M 310 715 L 335 728" stroke="#7d838c" stroke-width="5" stroke-linecap="round"/></g>', "mo")
    s.fade(mon, K("mkt") + 0.3, 0.35)
    stl = lbl(s, 310, 930, "SCREEN TIME", "นั่งเฝ้าจอ", 28, GREY, 0, 800, 0.16); s.fade(stl, kw("mkt", 6, 1), 0.3)
    xs = xmark(s, 310, 715, 80, RED, 9); s.draw(xs, kw("mkt", 6, 1) + 0.5, 0.3); cue(kw("mkt", 6, 1) + 0.5, "whoosh-short_1", -26)
    te = kw("edge", 5, 1)
    s.spot(770, 0.4, "232,194,106", 40, 200, 960)
    el, eh = loop(s, 770, 730, 95, GOLD, 6); s.draw(el, te, 0.6, "power1.inOut"); s.pop(eh, te + 0.55, 0.2, 0.5)
    ed = s.label(770, 752, "EDGE", 52, GOLD, 0, 800, 0.04); s.pop(ed, te + 0.1, 0.4, 0.5)
    rc = lbl(s, 770, 880, "YOU CAN REPEAT", "ที่ทำซ้ำได้", 26, GOLD, 0, 800, 0.14); s.fade(rc, kw("edge", 7, 2), 0.3)
    cue(te + 0.1, "bell_C5", -22)
    dp = pill(s, 770, 990, "+ DISCIPLINE", "+ วินัย", WHITE, "#0b0b0b", 30); s.pop(dp, kw("edge", 11, 3) + 0.1, 0.35, 0.5)
    cue(kw("edge", 11, 3) + 0.1, "bell_E5", -22)

    # 5  so stop: pause; cut size or demo
    o, c = K("stop") - 0.1, K("s2") - 0.1
    s = S(o, c)
    pts = " ".join(f"{540 + 150 * math.cos(math.radians(22.5 + 45 * k)):.1f},{720 + 150 * math.sin(math.radians(22.5 + 45 * k)):.1f}" for k in range(8))
    oc = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 22px rgba(255,77,77,0.55))"><polygon points="{pts}" fill="{RED}"/>'
               f'<text x="540" y="{738 if not TH() else 742}" text-anchor="middle" font-family="{"Kanit" if TH() else "Montserrat"}" font-weight="800" font-size="{52 if not TH() else 54}" letter-spacing="3" fill="#ffffff">{L("PAUSE", "หยุดก่อน")}</text></g>', "oc")
    s.pop(oc, kw("stop", 1, 0) + 0.05, 0.45, 0.5); cue(kw("stop", 1, 0) + 0.05, "swell_1", -22)
    a = pill(s, 330, 1010, "SIZE ↓", "LOT ↓", "#1b1e23", WHITE, 36); s.pop(a, kw("stop", 5, 1) + 0.1, 0.35, 0.5)
    orr = lbl(s, 540, 1022, "OR", "หรือ", 28, GREY, 0, 800, 0.1); s.fade(orr, kw("stop", 8, 3), 0.3)
    b = pill(s, 750, 1010, "DEMO", "DEMO", "#1b1e23", WHITE, 36); s.pop(b, kw("stop", 12, 4) - 0.1, 0.35, 0.5)
    cue(kw("stop", 5, 1) + 0.1, "bell_G4", -26); cue(kw("stop", 12, 4) - 0.1, "bell_G4", -26)

    # 6  your last 50 trades: find the one repeated mistake, fix only that
    o, c = K("s2") - 0.1, K("end") - 0.1
    s = S(o, c)
    hl_ = lbl(s, 540, 520, "YOUR LAST 50 TRADES", "50 เทรดล่าสุด", 30, WHITE, 0, 800, 0.2); s.fade(hl_, K("s2") + 0.1, 0.35)
    r = random.Random(7)
    kinds = ["w" if r.random() < 0.45 else "l" for _ in range(50)]
    same = [i for i, k in enumerate(kinds) if k == "l"][::2][:9]
    t_find, t_fix = kw("s3", 2, 0), kw("s3", 7, 1)
    for i, k in enumerate(kinds):
        x, y = 157 + (i % 10) * 78, 600 + (i // 10) * 78
        col = UP if k == "w" else "#3a3f47"
        sq = s.raw(f'<rect id="@ID@" x="{x}" y="{y}" width="64" height="64" rx="12" fill="{col}" style="opacity:0"/>', "sq")
        s.fade(sq, K("s2") + 0.4 + 0.025 * i, 0.15)
        if i in same:
            tl(f'tl.set("#{sq}", {{attr: {{fill: "{RED}"}}}}, {t_find + 0.3:.3f});')
            tl(f'tl.set("#{sq}", {{attr: {{fill: "{GOLD}"}}}}, {t_fix + 0.1:.3f});')
    cue(K("s2") + 0.4, "whoosh-long_1", -26)
    sp = pill(s, 540, 1110, "THE SAME MISTAKE × 9", "ความผิดพลาดเดิม × 9", RED, "#fff", 30); s.pop(sp, t_find + 0.4, 0.35, 0.5)
    cue(t_find + 0.4, "bell_G4", -22)
    out(sp, t_fix - 0.05, 0.2)
    fx = pill(s, 540, 1110, "FIX THAT. ONLY THAT.", "แก้แค่นั้นพอ", GOLD, "#0b0b0b", 30); s.pop(fx, t_fix + 0.1, 0.35, 0.5)
    ck = check(s, 540, 1215, 30, GOLD, 8); s.draw(ck, t_fix + 0.4, 0.3); cue(t_fix + 0.1, "bell_A4", -20)

    # 7  don't quit, stop repeating; learn each lesson once, then move on
    o, c = K("end") - 0.1, K("order") - 0.05
    s = S(o, c)
    q = lbl(s, 300, 600, "QUIT", "เลิกเทรด", 44, GREY, 0, 800, 0.1); s.fade(q, K("end") + 0.1, 0.3)
    xq = s.path("M 200 588 L 400 588", RED, 6); s.draw(xq, kw("end", 4, 0) + 0.1, 0.3)
    rl, rh = loop(s, 780, 580, 55, RED, 5); s.draw(rl, kw("end", 5, 1), 0.4); s.pop(rh, kw("end", 5, 1) + 0.35, 0.2, 0.5)
    rt = lbl(s, 780, 690, "REPEATING", "ทำผิดซ้ำ", 28, RED, 0, 800, 0.12); s.fade(rt, kw("end", 8, 1) + 0.1, 0.3)
    xr = xmark(s, 780, 580, 50, RED, 8); s.draw(xr, kw("end", 9, 1) + 0.3, 0.3); cue(kw("end", 9, 1) + 0.3, "whoosh-short_1", -26)
    s.spot(540, 0.45, "232,194,106", 40, 260, 1240)
    ls_ = s.label(540, 930, L("1 LESSON", "1 บทเรียน"), 92, GOLD, 0, 800, 0.04); s.pop(ls_, K("end2") + 0.1, 0.45, 0.5)
    ot = lbl(s, 540, 1010, "= ONE TIME", "= ครั้งเดียว", 40, WHITE, 0, 800, 0.1); s.fade(ot, kw("end2", 3, 0) - 0.1, 0.3)
    cue(K("end2") + 0.1, "bell_A4", -18)
    ar = arrow(s, 380, 1150, 700, 1150, GOLD, 7, 28); show_arrow(s, ar, kw("end2", 5, 1), 0.45)
    mo = lbl(s, 540, 1230, "MOVE ON", "แล้วไปต่อ", 30, GOLD, 0, 800, 0.2); s.fade(mo, kw("end2", 5, 1) + 0.3, 0.3)


def build():
    for w in G["words"]:                                   # no quote marks in the captions
        w["text"] = w["text"].replace('"', "").replace("“", "").replace("”", "")
    scenes(); phrase_captions()
    outro(K("order") - 0.05)
    write()
