"""OTM STRATEGIES bonus episode: Quarterly Theory (en / th). Time moves in cycles of four quarters (range, trap, real
move, continue or reverse); the day starts at the daily open (18:00 New York), four 6-hour quarters, each split into four
90-minute micro quarters (drawn with a Gann box of 4 equal columns); trade the key level in Q3 / Q4 after the trap; time
is a filter, not a signal. Idea from a carousel the trader shared (ideas only: our own script, drawings and voice; no
words, images, logos or characters reused). Synthetic XAUUSD candles (up #2962ff, down white), no trade prices.
Voice only. Ends on the Order the Market outro."""
from otm import *
from story import panel
from pro import hl

QC = ["#9aa3ad", RED, GOLD, "#4f7bff"]              # quarter colours: range / trap / real move / continue-reverse
QN = [("RANGE", "สร้างกรอบ"), ("TRAP", "กับดัก"), ("REAL MOVE", "วิ่งจริง"), ("CONTINUE / REVERSE", "ไปต่อ / กลับตัว")]


def FW(key, en, th, span=60):
    """time of the first word at/after mark `key` containing en / th; inside a long Thai chunk the time is placed in
    proportion to where the match sits in the chunk"""
    sub = (th if TH() else en).lower()
    i0 = G["marks"][key]; ws = G["words"]
    for i in range(i0, min(len(ws), i0 + span)):
        t = ws[i]["text"].strip().lower(); k = t.find(sub)
        if k >= 0:
            return round(ws[i]["start"] + (ws[i]["end"] - ws[i]["start"]) * k / max(1, len(t)) + LEAD, 3)
    print("FW fallback", key, sub)
    return K(key)


def tag(s):
    return s.label(540, 300, L("XAUUSD  ·  STRATEGIES  ·  BONUS", "XAUUSD  ·  STRATEGIES  ·  ตอนพิเศษ"), 26, GOLD, 1, 700, 0.2)


def cells(s, x0, x1, y0, y1, n=4, col=WHITE, fop=0.06, sw=2):
    """a row of n equal cells (the Gann box look): returns the ids of the cells"""
    w = (x1 - x0) / n; ids = []
    for k in range(n):
        ids.append(rbox(s, x0 + w * k, y0, x0 + w * (k + 1), y1, col, fop, 0.75, sw))
    return ids


def clock(s, x, y, r, col=GOLD):
    g = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 14px {col})"><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="6"/>'
              + "".join(f'<line x1="{x + (r - 16) * math.sin(a * math.pi / 6):.1f}" y1="{y - (r - 16) * math.cos(a * math.pi / 6):.1f}" '
                        f'x2="{x + (r - 6) * math.sin(a * math.pi / 6):.1f}" y2="{y - (r - 6) * math.cos(a * math.pi / 6):.1f}" stroke="{col}" stroke-width="4"/>' for a in range(12))
              + f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - r * 0.5:.1f}" stroke="{col}" stroke-width="7" stroke-linecap="round"/></g>', "ck")
    hand = s.raw(f'<line id="@ID@" x1="{x}" y1="{y}" x2="{x}" y2="{y - r * 0.78:.1f}" stroke="{col}" stroke-width="5" stroke-linecap="round" style="opacity:0"/>', "hd")
    return g, hand


def line(s, pts, col=WHITE, w=6):
    return s.path("M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts), col, w, style="filter:drop-shadow(0 0 8px rgba(255,255,255,0.3))")


def ep():
    # 1  where vs when
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    tag(s)
    t_wh = FW("hook", "where", "ตรงไหน"); t_wn = FW("hook", "when", "เมื่อไหร่")
    p1 = s.pill(540, 560, L("WHERE?", "เข้าตรงไหน?"), "#1b1e23", WHITE, 44, 0, False); s.pop(p1, t_wh, 0.4, 0.5)
    ck, hd = clock(s, 540, 880, 150)
    s.fade(ck, t_wn - 0.2, 0.35); s.fade(hd, t_wn - 0.2, 0.35)
    tl(f'tl.to("#{hd}", {{rotation: 720, svgOrigin: "540 880", duration: 3.0, ease: "power1.inOut"}}, {t_wn - 0.1:.3f});')
    p2 = s.pill(540, 1150, L("WHEN?", "เข้าเมื่อไหร่?"), GOLD, "#0b0b0b", 48); s.pop(p2, t_wn, 0.45, 0.5)
    captions(s, [(0.1, L("MOST TRADERS ASK: WHERE?", "ส่วนใหญ่ถามแค่: ตรงไหน?"), WHITE), (t_wn - 0.1, L("THE BEST ALSO ASK: WHEN?", "มือโปรถามต่อ: เมื่อไหร่?"), GOLD)], c, 1452)

    # 2  quarterly theory: every cycle = 4 quarters
    o, c = K("what") - 0.1, K("q1") - 0.1
    s = S(o, c)
    tag(s)
    t1 = s.label(540, 520, "QUARTERLY", 76, WHITE, 0, 800, 0.04); s.pop(t1, o + 0.2, 0.45, 0.5)
    t2 = s.label(540, 610, "THEORY", 76, GOLD, 0, 800, 0.04); s.pop(t2, o + 0.4, 0.45, 0.5)
    t_4 = FW("what", "four", "สี่")
    cl = cells(s, 140, 940, 800, 920, 4, WHITE, 0.06, 3)
    for k, i in enumerate(cl): s.fade(i, t_4 - 0.6 + 0.15 * k, 0.3, y=10)
    for k in range(4):
        q = s.label(240 + 200 * k, 875, f"Q{k + 1}", 44, QC[k], 0, 800, 0.04); s.pop(q, t_4 + 0.15 * k, 0.35, 0.5)
    cy = s.label(540, 1010, L("1 CYCLE = 4 QUARTERS", "1 รอบ = 4 QUARTER"), 34, WHITE, 0, 800, 0.1); s.fade(cy, t_4 + 0.6)
    captions(s, [(o + 0.1, L("TIME MOVES IN CYCLES", "เวลาเดินเป็นรอบ"), WHITE), (t_4 - 0.1, L("EVERY CYCLE: 4 QUARTERS", "ทุกรอบ: 4 ช่วง"), GOLD)], c, 1452)

    # 3  the four quarters: range, trap, real move, continue or reverse
    o, c = K("q1") - 0.1, K("day") - 0.1
    s = S(o, c)
    tag(s)
    hd_ = s.label(540, 450, L("THE 4 QUARTERS", "4 QUARTER"), 50, WHITE, 1, 800, 0.04)
    x0, w = 100, 220
    cl = cells(s, x0, x0 + 4 * w, 1000, 1070, 4, WHITE, 0.05, 2)
    for i in cl: s.fade(i, o + 0.1, 0.3)
    segs = [[(100, 800), (140, 760), (175, 835), (215, 765), (250, 840), (285, 770), (320, 810)],
            [(320, 810), (360, 790), (400, 860), (440, 845), (480, 930), (510, 840), (540, 830)],
            [(540, 830), (580, 760), (610, 790), (660, 660), (690, 690), (740, 590), (760, 600)],
            [(760, 600), (800, 560), (830, 600), (870, 540), (905, 575), (945, 520), (980, 545)]]
    rg = rbox(s, 100, 760, 320, 840, WHITE, 0.0, 0.6, 2, 0, "8 6")
    lw = s.raw('<line id="@ID@" x1="100" y1="840" x2="560" y2="840" stroke="#9aa3ad" stroke-width="2" stroke-dasharray="6 6" style="opacity:0"/>', "lw")
    for k, key in enumerate(("q1", "q2", "q3", "q4")):
        t = K(key)
        hi = rbox(s, x0 + w * k, 1000, x0 + w * (k + 1), 1070, QC[k], 0.35, 0.95, 3); s.fade(hi, t, 0.3)
        if k < 3: out(hi, K(("q2", "q3", "q4")[k]) - 0.05, 0.25, 0.35)
        ql = s.label(x0 + w * k + w / 2, 1046, f"Q{k + 1}", 30, WHITE, 0, 800, 0.04); s.fade(ql, t)
        nm = QN[k]; fs = 22 if k == 3 else 24
        nl = s.label(x0 + w * k + w / 2, 1120, L(*nm), fs, QC[k], 0, 800, 0.04); s.fade(nl, t + 0.15)
        p = line(s, segs[k], QC[k] if k else WHITE); s.draw(p, t + 0.1, 1.0 if k != 1 else 1.3, "power1.inOut")
        if k == 0: s.fade(rg, t + 0.5, 0.3)
        if k == 1:
            s.fade(lw, t + 0.2, 0.3)
            rs = ring(s, 480, 930, 22, RED); s.pop(rs, FW("q2", "liquidity", "liquidity"), 0.35, 0.3)
            gl = s.label(480, 985, L("GRABS LIQUIDITY", "กวาด LIQUIDITY"), 18, RED, 0, 800, 0.06); s.fade(gl, FW("q2", "liquidity", "liquidity") + 0.1)
    captions(s, [(K("q1") - 0.1, L("Q1: A RANGE", "Q1: สร้างกรอบ"), WHITE), (K("q2") - 0.1, L("Q2: THE TRAP (FAKE MOVE)", "Q2: กับดัก (หลอก)"), RED),
                 (K("q3") - 0.1, L("Q3: THE REAL MOVE", "Q3: วิ่งจริง"), GOLD), (K("q4") - 0.1, L("Q4: CONTINUE OR REVERSE", "Q4: ไปต่อ หรือกลับตัว"), "#8fb0ff")], c, 1452)

    # 4  the day: 18:00 New York, four 6-hour quarters
    o, c = K("day") - 0.1, K("box") - 0.1
    s = S(o, c)
    tag(s)
    hd_ = s.label(540, 450, L("1 DAY  ·  NEW YORK TIME", "1 วัน  ·  เวลานิวยอร์ก"), 44, WHITE, 0, 800, 0.04); s.pop(hd_, o + 0.15, 0.4, 0.6)
    t_6 = FW("day", "6", "หกโมงเย็น")
    bar = rbox(s, 100, 720, 980, 820, WHITE, 0.06, 0.8, 3); s.fade(bar, o + 0.3, 0.35)
    st = s.label(100, 690, "18:00", 26, GOLD, 0, 800, 0.04); s.pop(st, t_6, 0.35, 0.5)
    en_ = s.label(980, 690, "18:00", 26, GOLD, 0, 800, 0.04); s.fade(en_, t_6 + 0.3)
    op_ = s.pill(320, 900, L("DAILY OPEN: 6 PM NEW YORK", "เปิดแท่ง DAILY: 18:00 นิวยอร์ก"), GOLD, "#0b0b0b", 26); s.pop(op_, t_6 + 0.1, 0.4, 0.5)
    if TH():
        tt = s.label(540, 960, "= 06:00 เวลาไทย (ช่วงหน้าหนาว)", 26, GREY, 0, 700, 0.04); s.fade(tt, FW("day", "ไทย", "ไทย") - 0.3)
    t_sp = K("split")
    out(op_, t_sp - 0.1, 0.25)
    if TH(): out(tt, t_sp - 0.1, 0.25)
    for k, hh in enumerate(("00:00", "06:00", "12:00")):
        dv = s.raw(f'<line id="@ID@" x1="{320 + 220 * k}" y1="720" x2="{320 + 220 * k}" y2="820" stroke="#ffffff" stroke-width="3" style="opacity:0"/>', "dv"); s.fade(dv, t_sp + 0.3 + 0.2 * k)
        hl_ = s.label(320 + 220 * k, 690, hh, 24, WHITE, 0, 800, 0.04); s.fade(hl_, t_sp + 0.35 + 0.2 * k)
    sess = [("ASIA", "ASIA"), ("LONDON", "LONDON"), ("NY AM", "NY เช้า"), ("NY PM", "NY บ่าย")]
    for k in range(4):
        ql = s.label(210 + 220 * k, 785, f"Q{k + 1}", 34, QC[k], 0, 800, 0.04); s.pop(ql, t_sp + 1.0 + 0.15 * k, 0.35, 0.5)
        sl = s.label(210 + 220 * k, 870, L(*sess[k]), 22, GREY, 0, 800, 0.06); s.fade(sl, t_sp + 1.2 + 0.15 * k)
    sx = s.pill(540, 1000, L("6 HOURS EACH", "ช่วงละ 6 ชั่วโมง"), WHITE, "#0b0b0b", 30); s.pop(sx, FW("split", "six", "หกชั่วโมง"), 0.4, 0.5)
    captions(s, [(o + 0.1, L("START WITH THE DAY", "เริ่มจากรอบวัน"), WHITE), (t_6 - 0.1, L("GOLD'S DAY OPENS 6 PM NEW YORK", "ทองเปิดวันตอน 18:00 นิวยอร์ก"), GOLD),
                 (t_sp - 0.1, L("24 HOURS = 4 QUARTERS", "24 ชั่วโมง = 4 QUARTER"), WHITE)], c, 1452)

    # 5  draw it with a Gann box (4 equal columns over one day), then micro quarters of 90 minutes
    o, c = K("box") - 0.1, K("rule") - 0.1
    s = S(o, c)
    tag(s)
    hd_ = s.label(540, 450, L("DRAW IT: GANN BOX", "วิธีตี: GANN BOX"), 46, WHITE, 0, 800, 0.04); s.pop(hd_, o + 0.15, 0.4, 0.6)
    C = path_candles([(0, 62), (4, 64), (8, 58), (11, 61), (13, 55), (17, 66), (20, 68), (23, 65)], seed=311, noise=0.7, wick=0.9)
    ch = Chart(C, 24, 100, 980, 640, 1080, 50, 72, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, -1), (o + 0.2, 23)], o)
    t_c = FW("box", "four", "สี่ช่อง")
    gb = rbox(s, 100, 640, 980, 1080, GOLD, 0.05, 0.9, 3)
    tl(f'tl.fromTo("#{gb}", {{opacity: 1, attr: {{width: 0}}}}, {{attr: {{width: 880}}, duration: 0.9, ease: "power2.out", immediateRender: false}}, {t_c - 0.4:.3f});')
    for k in range(3):
        dv = s.raw(f'<line id="@ID@" x1="{320 + 220 * k}" y1="640" x2="{320 + 220 * k}" y2="1080" stroke="{GOLD}" stroke-width="3" style="opacity:0"/>', "dv"); s.fade(dv, t_c + 0.2 + 0.15 * k)
    for k, lv in enumerate(("0", "0.25", "0.5", "0.75", "1")):
        ll = s.label(100 + 220 * k, 1115, lv, 22, GOLD, 0, 800, 0.04); s.fade(ll, t_c + 0.5)
    for k in range(4):
        ql = s.label(210 + 220 * k, 680, f"Q{k + 1}", 30, QC[k], 0, 800, 0.04); s.fade(ql, t_c + 0.7 + 0.1 * k)
    t_m = K("micro")
    mb = cells(s, 320, 540, 560, 610, 4, WHITE, 0.08, 2)
    for k, i in enumerate(mb): s.fade(i, t_m + 0.3 + 0.12 * k, 0.3, y=-8)
    hq = rbox(s, 320, 640, 540, 1080, WHITE, 0.10, 0.0, 0); s.fade(hq, t_m + 0.1, 0.3)
    ml = s.label(560, 595, L("MICRO QT", "MICRO QT"), 22, WHITE, 0, 800, 0.08, "start"); s.fade(ml, t_m + 0.7)
    mp = s.pill(540, 1200, L("4 MICRO QUARTERS · 90 MIN EACH", "4 MICRO QUARTER · ช่วงละ 90 นาที"), WHITE, "#0b0b0b", 26); s.pop(mp, FW("micro", "ninety", "เก้าสิบ"), 0.4, 0.5)
    captions(s, [(o + 0.1, L("GANN BOX: 4 EQUAL COLUMNS", "GANN BOX: 4 ช่องเท่ากัน"), GOLD), (t_c + 0.6, L("STRETCH IT OVER ONE DAY", "ลากคลุมหนึ่งวันเต็ม"), WHITE),
                 (t_m - 0.1, L("THEN SPLIT EACH QUARTER AGAIN", "แล้วแบ่งแต่ละ QUARTER อีกรอบ"), WHITE)], c, 1452)

    # 6  the rule: Q1 / Q2 range and traps, Q3 / Q4 the window, only at your key level
    o, c = K("rule") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s)
    hd_ = s.label(540, 450, L("THE RULE", "กฎ"), 54, WHITE, 0, 800, 0.04); s.pop(hd_, o + 0.15, 0.4, 0.6)
    cl = cells(s, 100, 980, 600, 720, 4, WHITE, 0.05, 2)
    for i in cl: s.fade(i, o + 0.2, 0.3)
    for k in range(4):
        ql = s.label(210 + 220 * k, 676, f"Q{k + 1}", 38, QC[k], 0, 800, 0.04); s.fade(ql, o + 0.3)
    t_12 = FW("rule", "one", "หนึ่ง")
    dim = rbox(s, 100, 600, 540, 720, "#9aa3ad", 0.18, 0.9, 3); s.fade(dim, t_12, 0.3)
    dl = s.label(320, 780, L("RANGE & TRAPS", "กรอบ & กับดัก"), 28, "#9aa3ad", 0, 800, 0.08); s.fade(dl, t_12 + 0.2)
    t_34 = K("rule2")
    win = rbox(s, 540, 600, 980, 720, GOLD, 0.3, 1.0, 4); s.fade(win, t_34, 0.35)
    tl(f'tl.to("#{win}", {{attr: {{"fill-opacity": 0.12}}, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut"}}, {t_34 + 0.4:.3f});')
    wl = s.label(760, 780, L("HIGH-PROBABILITY WINDOW", "ช่วงโอกาสสูง"), 26, GOLD, 0, 800, 0.06); s.fade(wl, t_34 + 0.2)
    t_kl = FW("rule2", "key", "key")
    t_pl = t_34 + 1.0
    kl = s.raw(f'<line id="@ID@" x1="100" y1="960" x2="980" y2="960" stroke="{GOLD}" stroke-width="4" style="opacity:0"/>', "kl"); s.fade(kl, t_pl, 0.3)
    kt = s.label(980, 940, "KEY LEVEL", 24, GOLD, 0, 800, 0.08, "end"); s.fade(kt, t_pl + 0.1)
    pr = line(s, [(120, 860), (220, 900), (300, 880), (420, 940), (520, 915), (640, 990), (700, 960), (760, 900), (880, 840), (960, 820)], WHITE, 5)
    s.draw(pr, t_pl + 0.2, 1.4, "power1.inOut")
    rr = ring(s, 680, 975, 26, GOLD); s.pop(rr, t_pl + 1.3, 0.35, 0.3)
    op_ = s.pill(540, 1120, L("ONLY AT YOUR KEY LEVEL", "ต้องอยู่ที่ KEY LEVEL เท่านั้น"), GOLD, "#0b0b0b", 30); s.pop(op_, min(t_kl - 0.2, t_pl + 1.6), 0.4, 0.5)
    captions(s, [(o + 0.1, L("Q1 & Q2: MOSTLY RANGE AND TRAPS", "Q1 & Q2: กรอบและกับดัก"), WHITE), (t_34 - 0.1, L("Q3 & Q4: THE HIGH-PROBABILITY WINDOW", "Q3 & Q4: ช่วงโอกาสสูง"), GOLD)], c, 1452)

    # 7  example: daily Q2, micro quarters inside; micro Q2 sweeps the key level (trap); micro Q3 turns + CHoCH = entry idea
    o, c = K("ex") - 0.1, K("filter") - 0.1
    s = S(o, c)
    tag(s)
    hd_ = s.label(540, 450, L("EXAMPLE", "ตัวอย่าง"), 50, WHITE, 0, 800, 0.04); s.pop(hd_, o + 0.15, 0.4, 0.6)
    C = [(62, 63.6, 61.2, 63.0), (63.0, 64.0, 61.8, 62.0), (62.0, 62.8, 60.6, 61.0), (61.0, 63.2, 60.4, 62.8), (62.8, 63.8, 61.6, 62.2),
         (62.2, 62.6, 59.4, 59.8), (59.8, 60.4, 57.6, 58.2), (58.2, 58.6, 55.0, 57.8), (57.8, 60.6, 57.4, 59.4), (59.4, 59.8, 57.6, 58.0),
         (58.0, 61.8, 57.8, 61.4), (61.4, 61.8, 59.8, 60.2), (60.2, 63.6, 60.0, 63.2), (63.2, 65.6, 62.8, 65.2), (65.2, 66.2, 64.4, 65.8),
         (65.8, 67.8, 65.4, 67.4), (67.4, 68.0, 66.0, 66.6), (66.6, 69.4, 66.2, 69.0), (69.0, 70.2, 68.2, 68.8), (68.8, 70.8, 68.4, 70.4)]
    ch = Chart(C, 20, 100, 980, 540, 1000, 52, 72, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    t_mq = FW("ex", "micro", "micro")
    t_sw, t_tr = FW("ex2", "sweeps", "กวาด"), FW("ex2", "trap", "กับดัก")
    t_tu, t_ch = FW("ex3", "turns", "กลับตัว"), FW("ex3", "change", "choch")
    t_en, t_st = FW("ex3", "entry", "จุดเข้า"), FW("ex3", "stop", "stop")
    reveal(rid, ch, [(o + 0.1, -1), (o + 0.2, 4), (K("ex2") - 0.1, 4), (t_sw + 0.4, 7), (t_tu - 0.2, 9), (t_ch + 0.3, 10), (t_st + 0.6, 14), (c - 1.2, 19)], o)
    db = rbox(s, 100, 1080, 980, 1130, WHITE, 0.06, 0.8, 2); s.fade(db, o + 0.3, 0.3)
    dbl = s.label(540, 1116, L("DAILY Q2", "DAILY Q2"), 26, RED, 0, 800, 0.08); s.fade(dbl, o + 0.4)
    mq = cells(s, 100, 980, 1020, 1062, 4, WHITE, 0.06, 2)
    for k, i in enumerate(mq): s.fade(i, t_mq + 0.1 * k, 0.3, y=-8)
    for k in range(4):
        ml = s.label(210 + 220 * k, 1050, L(f"MICRO Q{k + 1}", f"MICRO Q{k + 1}"), 20, QC[k], 0, 800, 0.06); s.fade(ml, t_mq + 0.3 + 0.1 * k)
    kl = hline(s, ch, 57.0, -0.5, 19.5, GOLD, 4, ""); s.fade(kl, o + 0.5, 0.3)
    kt = s.label(ch.x(19.5), ch.y(57.0) - 14, "KEY LEVEL", 20, GOLD, 0, 800, 0.08, "end"); s.fade(kt, o + 0.6)
    h2 = rbox(s, 320, 540, 540, 1062, RED, 0.10, 0.0, 0); s.fade(h2, K("ex2") - 0.05, 0.3)
    rs = ring(s, ch.x(7), ch.y(55.0), 22, RED); s.pop(rs, t_sw + 0.4, 0.35, 0.3)
    tp = s.pill(ch.x(7), ch.y(55.0) + 62, L("TRAP: SWEEP", "กับดัก: กวาด"), RED, "#ffffff", 22); s.pop(tp, t_tr, 0.35, 0.5)
    out(h2, K("ex3") - 0.1, 0.25)
    h3 = rbox(s, 540, 540, 760, 1062, GOLD, 0.10, 0.0, 0); s.fade(h3, K("ex3") - 0.05, 0.3)
    cl_ = hline(s, ch, 60.6, 8, 11.5, WHITE, 3, "8 6"); s.fade(cl_, t_ch - 0.1, 0.3)
    ct = s.label(ch.x(8) - 6, ch.y(60.6) - 12, "CHoCH", 22, WHITE, 0, 800, 0.06, "end"); s.fade(ct, t_ch)
    rc = ring(s, ch.x(10), ch.y(61.4), 18, WHITE); s.pop(rc, t_ch + 0.3, 0.3, 0.3)
    ea = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M {ch.x(11) + 46:.0f} {ch.y(59.8):.0f} L {ch.x(11) + 14:.0f} {ch.y(59.8):.0f}" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>'
               f'<polygon points="{ch.x(11) + 8:.0f},{ch.y(59.8):.0f} {ch.x(11) + 26:.0f},{ch.y(59.8) - 10:.0f} {ch.x(11) + 26:.0f},{ch.y(59.8) + 10:.0f}" fill="{GREEN}"/></g>', "ea")
    s.fade(ea, t_en, 0.3)
    et = s.label(ch.x(11) + 54, ch.y(59.8) + 8, L("ENTRY IDEA", "จุดเข้า"), 20, GREEN, 0, 800, 0.06, "start"); s.fade(et, t_en + 0.1)
    sl = hline(s, ch, 54.3, 6.5, 13.5, RED, 3, "8 6"); s.fade(sl, t_st, 0.3)
    stt = s.label(ch.x(13.5) + 8, ch.y(54.3) + 7, L("STOP BELOW THE SWEEP", "STOP ใต้จุดกวาด"), 18, RED, 0, 800, 0.06, "start"); s.fade(stt, t_st + 0.1)
    out(rs, t_st - 0.1, 0.25); out(tp, t_st - 0.1, 0.25)
    captions(s, [(o + 0.1, L("PRICE IS IN DAILY Q2", "ราคาอยู่ใน DAILY Q2"), WHITE), (t_mq - 0.1, L("DRAW THE MICRO QUARTERS INSIDE", "ตี MICRO QUARTER ข้างใน"), WHITE),
                 (K("ex2") - 0.1, L("MICRO Q2: SWEEP = THE TRAP", "MICRO Q2: กวาด = กับดัก"), RED), (K("ex3") - 0.1, L("MICRO Q3: IT TURNS + CHoCH", "MICRO Q3: กลับตัว + CHoCH"), GOLD),
                 (t_en - 0.1, L("LOOK FOR THE ENTRY HERE", "หาจุดเข้าตรงนี้"), GREEN)], c, 1452)

    # 8  time is a filter, not a signal: right time + right place, then confirmation
    o, c = K("filter") - 0.1, K("save") - 0.1
    s = S(o, c)
    tag(s)
    ck, hd = clock(s, 540, 600, 90)
    s.fade(ck, o + 0.2, 0.35); s.fade(hd, o + 0.2, 0.35)
    tl(f'tl.to("#{hd}", {{rotation: 360, svgOrigin: "540 600", duration: 2.4, ease: "power1.inOut"}}, {o + 0.3:.3f});')
    t_fl, t_sg = FW("filter", "filter", "ตัวกรอง"), FW("filter", "signal", "สัญญาณ")
    f1 = s.label(540, 800, L("TIME = A FILTER", "เวลา = ตัวกรอง"), 52, GOLD, 0, 800, 0.04); s.pop(f1, t_fl, 0.4, 0.5)
    f2 = s.label(540, 870, L("NOT A SIGNAL", "ไม่ใช่สัญญาณ"), 34, GREY, 0, 800, 0.1); s.fade(f2, t_sg)
    t_nk = K("filter2")
    nk = s.pill(540, 980, L("NO KEY LEVEL = NO TRADE", "ไม่มี KEY LEVEL = ไม่เทรด"), RED, "#ffffff", 30); s.pop(nk, t_nk, 0.4, 0.5)
    t_rt = FW("filter2", "time", "ถูกเวลา")
    e1 = s.pill(300, 1110, L("RIGHT TIME", "ถูกเวลา"), "#1b1e23", GOLD, 28, 0, False); s.pop(e1, t_rt, 0.35, 0.5)
    pl = s.label(540, 1122, "+", 50, WHITE, 0, 800, 0); s.pop(pl, t_rt + 0.3, 0.3, 0.5)
    e2 = s.pill(780, 1110, L("RIGHT PLACE", "ถูกที่"), "#1b1e23", GOLD, 28, 0, False); s.pop(e2, FW("filter2", "place", "ถูกที่"), 0.35, 0.5)
    t_cf = FW("filter2", "confirmation", "ยืนยัน")
    cf = s.pill(540, 1230, L("THEN WAIT FOR CONFIRMATION", "แล้วรอการยืนยัน"), GREEN, "#0b0b0b", 30); s.pop(cf, t_cf - 0.2, 0.4, 0.5)
    captions(s, [(o + 0.1, L("TIME IS A FILTER, NOT A SIGNAL", "เวลาเป็นตัวกรอง ไม่ใช่สัญญาณ"), GOLD), (t_nk - 0.1, L("NO KEY LEVEL, NO TRADE", "ไม่มี KEY LEVEL ไม่เทรด"), RED)], c, 1452)

    # 9  save this
    o, c = K("save") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s)
    hd_ = s.label(540, 480, L("SAVE THIS", "เซฟไว้เลย"), 56, GOLD, 0, 800, 0.04); s.pop(hd_, o + 0.15, 0.4, 0.6)
    items = [("Q1 RANGE · Q2 TRAP · Q3 REAL MOVE · Q4", "Q1 กรอบ · Q2 กับดัก · Q3 วิ่งจริง · Q4", WHITE),
             ("DAY = 18:00 NEW YORK · 6 H A QUARTER", "1 วัน = 18:00 นิวยอร์ก · QUARTER ละ 6 ชม.", WHITE),
             ("KEY LEVEL IN Q3 / Q4, AFTER THE TRAP", "KEY LEVEL ใน Q3 / Q4 หลังกับดัก", GOLD)]
    from story import rows
    rows(s, items, [K("s1"), K("s2"), K("s3")], y0=680, dy=150, size=26)
    ed = s.label(540, 1160, L("EDUCATIONAL ONLY · NOT A SIGNAL", "เพื่อการศึกษาเท่านั้น · ไม่ใช่สัญญาณเทรด"), 22, GREY, 0, 700, 0.1); s.fade(ed, K("s3") + 0.8)
    outro(K("order") - 0.05)
