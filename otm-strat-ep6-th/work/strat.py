"""Scenes for the OTM STRATEGIES series (otm-strat-epN, Thai otm-strat-epN-th, same file with LANG = "th").
Ep 0 maps every strategy the series covers (and the three jobs a strategy can do: WHERE / WHEN / ENTRY); ep 1..14
teach one each. Built on the CRT engine (work/otm.py). Original drawings and synthetic XAUUSD charts (candles up
#2962ff, down white, connected); example prices are illustrations, not a real trade. Thai visuals keep the trading
terms in English. Only the last episode ends on the Order the Market outro; the others end on the next-episode card."""
from otm import *
from msnr import title_block
from story import FW, panel, mini, pos_box, rows
from pro import hl

TOT = 14
CFG = dict(end0=True, start1=0.0, outro1=False)     # merged ep 0 + 1: end0=False, start1=<ep 1 start>, outro1=True
BLUEJ, GOLDJ, GREENJ = "#4f7bff", GOLD, GREEN          # job colours: WHERE / WHEN / ENTRY


def tag(s, n):
    txt = L("XAUUSD  ·  STRATEGIES  ·  START HERE", "XAUUSD  ·  STRATEGIES  ·  เริ่มที่นี่") if n == 0 else f"XAUUSD  ·  STRATEGIES  ·  EP {n}/{TOT}"
    return s.label(540, 300, txt, 26, GOLD, 1, 700, 0.2)


def next_ep(o, c, n, en, th, extra=None):
    s = S(o, c)
    a = s.label(540, 740, L(f"NEXT  ·  EP {n}/{TOT}", f"ตอนต่อไป  ·  EP {n}/{TOT}"), 30, GREY, 0, 700, 0.2); s.fade(a, o + 0.1)
    b = s.label(540, 880, L(en, th), 70, GOLD, 0, 800, 0.04); s.pop(b, o + 0.45, 0.4, 0.6)
    cue(o + 0.2, "whoosh-long_1", -22)
    return s


# ------------------------------------------------------------------------------------------- strategy icons (r ~ 50)
def icon(kind, x, y, col=WHITE):
    P = lambda d, w=4, c=col: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    def C(cx, top, bot, up=True, w=12):                 # a tiny candle body
        return f'<rect x="{cx - w / 2}" y="{top}" width="{w}" height="{bot - top}" fill="{UP if up else DOWN}"/>'
    X, Y = x, y
    if kind == "bos":
        return P(f"M {X-45} {Y+28} L {X-22} {Y-2} L {X-5} {Y+14} L {X+18} {Y-22} L {X+45} {Y-40}") + P(f"M {X-26} {Y-2} L {X+30} {Y-2}", 3, GOLD)
    if kind == "choch":
        return P(f"M {X-45} {Y-30} L {X-25} {Y+5} L {X-8} {Y-12} L {X+8} {Y+30} L {X+42} {Y-30}") + P(f"M {X-12} {Y-12} L {X+30} {Y-12}", 3, GOLD)
    if kind == "sweep":
        return P(f"M {X-45} {Y+12} L {X+45} {Y+12}", 3, GOLD) + C(X - 18, Y - 20, Y + 4, False) + f'<line x1="{X-18}" y1="{Y+4}" x2="{X-18}" y2="{Y+34}" stroke="#fff" stroke-width="3"/>' + C(X + 8, Y - 26, Y + 6, True) + C(X + 30, Y - 40, Y - 20, True)
    if kind == "sr":
        return P(f"M {X-45} {Y-26} L {X+45} {Y-26}", 3, GOLD) + P(f"M {X-45} {Y+26} L {X+45} {Y+26}", 3, GOLD) + P(f"M {X-40} {Y+24} L {X-22} {Y-24} L {X-4} {Y+24} L {X+14} {Y-24} L {X+34} {Y+24}")
    if kind == "sd":
        return f'<rect x="{X-45}" y="{Y+10}" width="90" height="22" fill="{GREEN}" fill-opacity="0.35"/><rect x="{X-45}" y="{Y-40}" width="90" height="20" fill="{RED}" fill-opacity="0.35"/>' + P(f"M {X-30} {Y-18} L {X-10} {Y+12} L {X+12} {Y-16} L {X+32} {Y+10}")
    if kind == "ob":
        return f'<rect x="{X-34}" y="{Y-2}" width="26" height="34" fill="none" stroke="{GOLD}" stroke-width="3"/>' + C(X - 21, Y + 2, Y + 28, False) + C(X + 2, Y - 18, Y + 20, True) + C(X + 22, Y - 40, Y - 12, True)
    if kind == "breaker":
        return f'<rect x="{X-40}" y="{Y-6}" width="80" height="20" fill="{GOLD}" fill-opacity="0.25" stroke="{GOLD}" stroke-width="2"/>' + P(f"M {X-40} {Y-36} L {X-14} {Y+32} L {X+10} {Y-2} L {X+40} {Y-38}")
    if kind == "fvg":
        return f'<rect x="{X-30}" y="{Y-12}" width="60" height="20" fill="{GREEN}" fill-opacity="0.3"/>' + C(X - 22, Y + 8, Y + 34, True) + C(X, Y - 30, Y + 22, True) + C(X + 22, Y - 42, Y - 12, True)
    if kind == "ifvg":
        return f'<rect x="{X-30}" y="{Y-12}" width="60" height="20" fill="{RED}" fill-opacity="0.35"/>' + C(X - 22, Y - 38, Y - 12, False) + C(X, Y - 24, Y + 30, False) + P(f"M {X+12} {Y+30} L {X+40} {Y-10}", 4, GOLD)
    if kind == "ote":
        return "".join(P(f"M {X-45} {Y+o} L {X+45} {Y+o}", 2, c) for o, c in ((-34, GREY), (6, GOLD), (18, GOLD), (36, GREY))) + P(f"M {X-40} {Y+36} L {X+20} {Y-34} L {X+38} {Y+12}")
    if kind == "breakout":
        return P(f"M {X-45} {Y-30} L {X+10} {Y-8}", 3, GOLD) + P(f"M {X-45} {Y+30} L {X+10} {Y+8}", 3, GOLD) + P(f"M {X-40} {Y+20} L {X-25} {Y-20} L {X-10} {Y+10} L {X+4} {Y-6} L {X+40} {Y-40}")
    if kind == "silver":
        return f'<circle cx="{X}" cy="{Y}" r="34" fill="none" stroke="#fff" stroke-width="4"/>' + P(f"M {X} {Y} L {X} {Y-22} M {X} {Y} L {X+16} {Y+8}", 4, GOLD)
    if kind == "po3":
        return P(f"M {X-45} {Y+4} L {X-30} {Y} L {X-18} {Y+6} L {X-6} {Y+2} L {X+4} {Y+34} L {X+20} {Y-10} L {X+44} {Y-40}") + f'<text x="{X+30}" y="{Y+34}" font-family="Montserrat" font-weight="800" font-size="18" fill="{GOLD}">AMD</text>'
    if kind == "crt":
        return f'<rect x="{X-38}" y="{Y-34}" width="22" height="62" fill="#fff"/>' + P(f"M {X-40} {Y-36} L {X+45} {Y-36} M {X-40} {Y+30} L {X+45} {Y+30}", 2, GOLD) + C(X + 6, Y + 10, Y + 26, True) + C(X + 28, Y - 30, Y + 12, True)
    if kind == "all":
        return f'<path d="M {X} {Y-38} L {X+11} {Y-12} L {X+40} {Y-12} L {X+17} {Y+6} L {X+26} {Y+34} L {X} {Y+18} L {X-26} {Y+34} L {X-17} {Y+6} L {X-40} {Y-12} L {X-11} {Y-12} Z" fill="{GOLD}"/>'
    return ""


# name (EN, TH), icon, job, keyword in [grid] (EN, TH)
GRID = [(("BOS", "BOS"), "bos", "when", ("structure", "structure")), (("CHoCH", "CHoCH"), "choch", "when", ("character", "character")),
        (("SWEEP", "SWEEP"), "sweep", "when", ("sweep", "sweep")), (("S & R", "S & R"), "sr", "where", ("support", "support")),
        (("SUPPLY / DEMAND", "SUPPLY / DEMAND"), "sd", "where", ("supply", "supply")),
        (("ORDER BLOCK", "ORDER BLOCK"), "ob", "where", ("order", "order")), (("BREAKER", "BREAKER"), "breaker", "where", ("breaker", "breaker")),
        (("FVG", "FVG"), "fvg", "entry", ("fair", "fair")), (("IFVG", "IFVG"), "ifvg", "entry", ("inverse", "inverse")),
        (("OTE", "OTE"), "ote", "entry", ("optimal", "optimal")), (("BREAKOUT", "BREAKOUT"), "breakout", "when", ("breakout", "breakout")),
        (("SILVER BULLET", "SILVER BULLET"), "silver", "when", ("silver", "silver")), (("POWER OF 3", "POWER OF 3"), "po3", None, ("power", "power")),
        (("CRT  ·  FULL SERIES", "CRT  ·  มีซีรีส์แล้ว"), "crt", None, None), (("ALL TOGETHER", "รวมทุกอย่าง"), "all", None, None)]


# ======================================================================================================== 0  the map
def ep0():
    o1, c1 = 0, K("series") - 0.1
    s = S(o1, c1, first=True)
    tag(s, 0)
    for k, (en, w, y) in enumerate((("FAIR VALUE GAP", "fair", 620), ("ORDER BLOCK", "order", 780), ("LIQUIDITY SWEEP", "sweep", 940))):
        p = s.pill(540, y, en, WHITE, "#0b0b0b", 40); s.pop(p, FW("hook", w, w) - 0.05, 0.35, 0.5)
        cue(FW("hook", w, w), "bell_C5", -26)
    rn = random.Random(5)
    names = ["BOS", "OTE", "IFVG", "S&D", "CRT", "BREAKER", "SILVER BULLET", "PO3", "CHoCH", "S&R"]
    for k, nm in enumerate(names):
        x, y = (rn.uniform(110, 250) if k % 2 else rn.uniform(830, 970)), rn.uniform(520, 1240)
        q = s.pill(x, y, nm, "#1b1e23", GREY, 22, 0, False)
        s.pop(q, K("lost") + 0.15 + 0.12 * k, 0.3, 0.4)
        tl(f'tl.to("#{q}", {{x: {rn.uniform(-120, 120):.0f}, y: {rn.uniform(-90, 90):.0f}, duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: 1}}, {K("lost") + 0.3 + 0.12 * k:.3f});')
    captions(s, [(0.1, L("SO MANY STRATEGIES", "กลยุทธ์มีเยอะมาก"), WHITE), (K("lost") - 0.1, L("JUMPING AROUND = MASTER NONE", "กระโดดไปมา = ไม่เก่งสักอัน"), RED)], c1)

    o2, c2 = K("series") - 0.1, K("next") - 0.1
    s = S(o2, c2)
    tag(s, 0)
    tt = s.label(540, 450, L("ONE BY ONE  ·  ON GOLD", "ทีละอัน  ·  บนทองคำ"), 48, WHITE, 0, 800, 0.04); s.pop(tt, o2 + 0.2, 0.4, 0.6)
    out(tt, K("jobs") - 0.2, 0.25)
    xs, ys = [120 + 210 * k for k in range(5)], [640, 900, 1160]
    rings = {"where": [], "when": [], "entry": []}
    for k, ((en, th), ic, job, kw) in enumerate(GRID):
        x, y = xs[k % 5], ys[k // 5]
        t = FW("grid", kw[0], kw[1]) if kw else (K("grid") + 9.0 if k == 13 else K("last") + 0.2)
        if k == 13: t = FW("grid", "power", "power") + 0.9
        base = "#2a2e35" if ic != "all" else GOLD
        g = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="{x}" cy="{y}" r="82" fill="#0e1014" stroke="{base}" stroke-width="3"/>{icon(ic, x, y)}'
                  f'<text x="{x}" y="{y + 118}" text-anchor="middle" font-family="{"Kanit" if TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in th) else "Montserrat"}" '
                  f'font-weight="800" font-size="19" letter-spacing="0.04em" fill="{GOLD if ic in ("all", "crt") else LBL}">{L(en, th)}</text></g>', "gc")
        s.pop(g, t, 0.35, 0.5)
        if job:
            col = {"where": BLUEJ, "when": GOLDJ, "entry": GREENJ}[job]
            r = s.raw(f'<circle id="@ID@" cx="{x}" cy="{y}" r="86" fill="none" stroke="{col}" stroke-width="6" style="opacity:0;filter:drop-shadow(0 0 12px {col})"/>', "jr")
            rings[job].append(r)
    if True:
        sp = s.spot(xs[4], 0, "232,194,106", 30, 120, ys[2] + 90); s.fade(sp, K("last") + 0.2, 0.5)
    cue(K("last") + 0.2, "swell_2", -22)
    for k, (job, en, th, col) in enumerate((("where", "WHERE", "ที่ไหน", BLUEJ), ("when", "WHEN", "เมื่อไหร่", GOLDJ), ("entry", "ENTRY", "จุดเข้า", GREENJ))):
        t = K(job)
        p = s.pill(250 + 290 * k, 450, L(en, th), col, "#0b0b0b" if col != BLUEJ else "#fff", 34); s.pop(p, t, 0.35, 0.5)
        for r in rings[job]: s.fade(r, t + 0.1, 0.35)
        cue(t, "bell_G4", -22)
    captions(s, [(o2 + 0.1, L("THE SERIES  ·  ONE EPISODE EACH", "ซีรีส์นี้  ·  ตอนละหนึ่งกลยุทธ์"), WHITE),
                 (K("jobs") - 0.1, L("EVERY STRATEGY HAS ONE JOB", "ทุกกลยุทธ์ มีหน้าที่หนึ่งอย่าง"), GOLD),
                 (K("stack") - 0.1, L("ONE OF EACH = A CLEAN TRADE", "อย่างละหนึ่ง = เทรดที่คลีน"), GREEN),
                 (K("last") - 0.1, L("LAST EPISODE: ALL TOGETHER", "ตอนสุดท้าย: รวมทุกอย่าง"), GOLD)], c2, 1352 + 40)

    if not CFG["end0"]:
        return
    s = next_ep(K("next") - 0.1, G["TOTAL"], 1, "BREAK OF STRUCTURE", "BREAK OF STRUCTURE")
    sv = s.label(540, 1060, L("SAVE THE SERIES  ·  FOLLOW", "เซฟซีรีส์ไว้  ·  กดติดตาม"), 34, WHITE, 0, 800, 0.1); s.fade(sv, K("go") + 0.1, 0.4)
    cue(K("go") + 0.1, "swell_1", -24)


# ======================================================================================================== 1  BOS
def zig(s, pts, t, d, col=WHITE, w=6):
    p = s.path("M " + " L ".join(f"{x} {y}" for x, y in pts), col, w, style="filter:drop-shadow(0 0 8px rgba(255,255,255,0.3))")
    s.draw(p, t, d, "power1.inOut")
    return p


def ep1():
    # 1  title
    o, c = CFG["start1"], K("struct") - 0.1
    s = S(o, c, first=(o == 0))
    tag(s, 1)
    s.label(540, 450, "BREAK OF STRUCTURE", 64, WHITE, 1, 800, 0.03)
    s.label(540, 530, L("EP 1  ·  LEARN THIS ONE FIRST", "EP 1  ·  ต้องรู้อันนี้ก่อน"), 34, GOLD, 1, 700, 0.14)
    zig(s, [(160, 1150), (330, 900), (430, 1010), (620, 760), (720, 870), (930, 620)], o + 0.4, 1.6)
    l1 = hl(s, 330, 760, 900, GOLD, 4, "14 10"); s.fade(l1, o + 1.0, 0.3)
    l2 = hl(s, 620, 960, 760, GOLD, 4, "14 10"); s.fade(l2, o + 1.5, 0.3)
    for x, y, t in ((560, 885, 1.2), (850, 745, 1.7)):
        b = s.label(x, y, "BOS", 26, GOLD, 0, 800, 0.1); s.fade(b, o + t, 0.3)
    captions(s, [(o + 0.1, L("MOST STRATEGIES USE IT", "เกือบทุกกลยุทธ์ใช้มัน"), WHITE)], c)

    # 2  structure: uptrend / downtrend
    o, c = K("struct") - 0.1, K("bos") - 0.1
    s = S(o, c)
    tag(s, 1)
    for k, (key, pts, labs, col, head) in enumerate((
            ("up", [(90, 1130), (180, 960), (240, 1040), (330, 860), (390, 950), (490, 720)],
             [(180, 960, "HH", -24), (240, 1040, "HL", 44), (330, 860, "HH", -24), (390, 950, "HL", 44), (490, 720, "HH", -24)], UP, L("UPTREND", "ขาขึ้น")),
            ("down", [(590, 720), (680, 890), (740, 810), (830, 990), (890, 910), (990, 1130)],
             [(680, 890, "LL", 44), (740, 810, "LH", -24), (830, 990, "LL", 44), (890, 910, "LH", -24), (990, 1130, "LL", 44)], RED, L("DOWNTREND", "ขาลง")))):
        t = K(key)
        pn = panel(s, 50 + 500 * k, 600, 480, 640); s.fade(pn, t, 0.3)
        h = s.label(290 + 500 * k, 670, head, 32, col, 0, 800, 0.12); s.fade(h, t + 0.1)
        zig(s, pts, t + 0.2, 1.4)
        for j, (x, y, txt, dy) in enumerate(labs):
            lb = s.label(x, y + dy, txt, 24, col if txt in ("HH", "LL") else LBL, 0, 800, 0.06); s.fade(lb, t + 0.4 + 0.22 * j, 0.25)
    captions(s, [(o + 0.1, L("READ THE STRUCTURE FIRST", "ดูโครงสร้างก่อน"), WHITE),
                 (K("up") - 0.1, L("UP: HIGHER HIGHS, HIGHER LOWS", "ขาขึ้น: HIGHER HIGH, HIGHER LOW"), LBLUE),
                 (K("down") - 0.1, L("DOWN: LOWER HIGHS, LOWER LOWS", "ขาลง: LOWER HIGH, LOWER LOW"), RED)], c)

    # 3  what a BOS is
    o, c = K("bos") - 0.1, K("close") - 0.1
    s = S(o, c)
    tag(s, 1)
    C = path_candles([(0, 40), (4, 56), (7, 48), (11, 66), (14, 58), (17, 75)], seed=4, noise=0.9, wick=1.4)
    ch = Chart(C, 20, 90, 990, 600, 1180, 34, 80, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.2, 10), (K("cont") + 0.2, 10), (K("cont") + 1.4, 17)], o)
    lv = hline(s, ch, 66, 11, 19, GOLD, 4); s.fade(lv, K("bos") + 0.6, 0.3)
    hh = s.label(ch.x(10.4), ch.y(66) - 14, L("LAST HIGH", "HIGH ล่าสุด"), 22, GOLD, 0, 800, 0.08, "end"); s.fade(hh, K("bos") + 0.7)
    up = None
    i_b = next(i for i in range(12, len(C)) if C[i][3] > 66)
    rg = ring(s, ch.x(i_b), ch.y(C[i_b][3]), 22, GREEN); s.pop(rg, K("cont") + 0.2 + 1.2 * (i_b - 10) / 7, 0.35, 0.3)
    bt = s.pill(ch.x(13), ch.y(66) - 46, "BOS", GOLD, "#0b0b0b", 26); s.pop(bt, K("cont") + 0.3 + 1.2 * (i_b - 10) / 7, 0.35, 0.5)
    cue(K("cont") + 0.3 + 1.2 * (i_b - 10) / 7, "bell_E5", -22)
    nr = s.label(540, 1250, L("NOT A REVERSAL", "ไม่ใช่สัญญาณกลับตัว"), 30, GREY, 0, 800, 0.1); s.fade(nr, K("notrev") + 0.1)
    xr = s.path("M 380 1240 L 700 1240", RED, 5); s.draw(xr, K("notrev") + 0.7, 0.3)
    tc = s.pill(540, 520, L("TREND STILL ALIVE", "เทรนด์ยังไปต่อ"), GREEN, "#0b0b0b", 32); s.pop(tc, FW("notrev", "alive", "ไปต่อ") - 0.2, 0.4, 0.5)
    captions(s, [(o + 0.1, L("BREAK THE LAST SWING, SAME DIRECTION", "ทะลุ SWING ล่าสุด ไปทางเดิม"), WHITE),
                 (K("cont") - 0.1, L("UPTREND: CLOSE ABOVE THE LAST HIGH", "ขาขึ้น: ปิดเหนือ HIGH ล่าสุด"), GOLD)], c, 1352 + 20)

    # 4  rule one: a body close, not a wick
    o, c = K("close") - 0.1, K("swing") - 0.1
    s = S(o, c)
    tag(s, 1)
    hd = s.label(540, 450, L("RULE 1  ·  A CANDLE CLOSE", "กฎข้อ 1  ·  ต้องปิดแท่ง"), 40, WHITE, 0, 800, 0.06); s.pop(hd, o + 0.2, 0.4, 0.6)
    for k, (x0, key, ok) in enumerate(((60, "close", True), (560, "wick", False))):
        t = K(key) + (0.3 if ok else 0.1)
        pn = panel(s, x0, 560, 460, 600); s.fade(pn, t, 0.3)
        lv = hl(s, x0 + 20, x0 + 440, 800, GOLD, 4, "12 8"); s.fade(lv, t + 0.1, 0.3)
        lt = s.label(x0 + 30, 786, "HIGH", 22, GOLD, 0, 800, 0.08, "start"); s.fade(lt, t + 0.15)
        a = big_candle(s, x0 + 150, 64, 820, 1000, 860, 1040, 0, UP, False); s.fade(a, t + 0.2, 0.3)
        b = (big_candle(s, x0 + 300, 64, 700, 860, 740, 880, 0, UP, False) if ok else big_candle(s, x0 + 300, 64, 690, 860, 830, 880, 0, UP, False))
        s.fade(b, t + 0.6, 0.3)
        mk = (check if ok else xmark)(s, x0 + 400, 640, 24, GREEN if ok else RED, 7); s.draw(mk, t + 1.0, 0.35)
        lb = s.label(x0 + 230, 1110, L("BODY CLOSES ABOVE  ·  BOS", "เนื้อเทียนปิดเหนือ  ·  BOS") if ok else L("WICK ONLY  ·  STOP HUNT", "แค่ไส้ทะลุ  ·  ล่า STOP LOSS"),
                     24, GREEN if ok else RED, 0, 800, 0.04); s.fade(lb, t + 1.0)
        cue(t + 1.0, "bell_C5" if ok else "whoosh-short_1", -22)
    captions(s, [(o + 0.1, L("IT HAS TO CLOSE", "ต้องปิดแท่ง"), WHITE), (K("wick") - 0.1, L("A WICK THAT SNAPS BACK DOESN'T COUNT", "ไส้ทะลุแล้วเด้งกลับ ไม่นับ"), RED)], c)

    # 5  rule two: the right high
    o, c = K("swing") - 0.1, K("tf") - 0.1
    s = S(o, c)
    tag(s, 1)
    hd = s.label(540, 450, L("RULE 2  ·  THE RIGHT HIGH", "กฎข้อ 2  ·  HIGH ที่ถูกตัว"), 40, WHITE, 0, 800, 0.06); s.pop(hd, o + 0.2, 0.4, 0.6)
    pts = [(90, 1150), (150, 1060), (175, 1085), (215, 1010), (245, 1045), (285, 990), (320, 1040), (400, 870), (600, 1060), (720, 900), (800, 760), (900, 640)]
    zig(s, pts, o + 0.3, 1.6)
    for k, (x, y) in enumerate(((150, 1060), (285, 990))):
        m = s.label(x, y - 26, L("MINOR", "ยอดเล็ก"), 20, GREY, 0, 800, 0.08); s.fade(m, K("small") + 0.1 + 0.3 * k)
        xm = xmark(s, x, y - 60, 12, RED, 5); s.draw(xm, K("small") + 0.4 + 0.3 * k, 0.25)
    lo_ = ring(s, 320, 1040, 22, LBLUE); s.pop(lo_, FW("small", "low", "low") + 0.1, 0.35, 0.3)
    ll = s.label(360, 1100, L("THE LOW THAT PUSHED", "LOW ที่ดันราคาจริง"), 22, LBLUE, 0, 800, 0.06); s.fade(ll, FW("small", "low", "low") + 0.2)
    hi_ = ring(s, 400, 870, 22, GOLD); s.pop(hi_, FW("small", "high", "high") + 0.1, 0.35, 0.3)
    lh = hl(s, 400, 960, 870, GOLD, 4, "14 10"); s.fade(lh, FW("small", "high", "high") + 0.2, 0.3)
    th_ = s.label(400, 840, L("THIS HIGH", "HIGH ตัวนี้"), 24, GOLD, 0, 800, 0.08); s.fade(th_, FW("small", "high", "high") + 0.2)
    bb = s.pill(760, 830, "BOS", GOLD, "#0b0b0b", 24); s.pop(bb, FW("small", "higher", "จริงๆ") + 0.3, 0.35, 0.5)
    captions(s, [(o + 0.1, L("NOT EVERY LITTLE BUMP", "ไม่ใช่ทุกยอดเล็กๆ"), WHITE), (K("small") + 1.2, L("USE THE MAJOR SWING", "ใช้ SWING หลัก"), GOLD)], c)

    # 6  rule three: the timeframe
    o, c = K("tf") - 0.1, K("use") - 0.1
    s = S(o, c)
    tag(s, 1)
    hd = s.label(540, 450, L("RULE 3  ·  THE TIMEFRAME", "กฎข้อ 3  ·  TIMEFRAME"), 40, WHITE, 0, 800, 0.06); s.pop(hd, o + 0.2, 0.4, 0.6)
    for k, (txt, ok, w) in enumerate((("1M", False, "one"), ("3M", False, "three"), ("5M", True, "five"), ("15M+", True, "fifteen"))):
        t = FW("tf", w, {"one": "หนึ่ง", "three": "สาม", "five": "ห้า", "fifteen": "สิบห้า"}[w])
        x = 180 + 240 * k
        p = s.pill(x, 640, txt, "#1b1e23" if not ok else GREEN, GREY if not ok else "#0b0b0b", 40, 0, False); s.pop(p, t, 0.35, 0.5)
        mk = (check if ok else xmark)(s, x, 760, 26, GREEN if ok else RED, 7); s.draw(mk, t + 0.3, 0.3)
    D1 = [(50 + 3 * ((i * 7) % 5) - 6 + i * 0.4, 0, 0, 0) for i in range(26)]
    nz = [(o_, o_ + 2.5, o_ - 2.5, o_ + (2 if i % 2 else -2)) for i, (o_, _, _, _) in enumerate(D1)]
    ch1, g1 = mini(s, nz, 60, 860, 460, 340, 35, 70); s.fade(g1, FW("tf", "fake", "หลอก"), 0.4)
    f1 = s.label(290, 1240, L("FAKE BREAKS EVERYWHERE", "ทะลุหลอกเต็มไปหมด"), 22, RED, 0, 800, 0.06); s.fade(f1, FW("tf", "fake", "หลอก") + 0.2)
    C2 = path_candles([(0, 40), (3, 52), (5, 47), (8, 60), (10, 55), (13, 68)], seed=2, noise=0.7, wick=1.2)
    ch2, g2 = mini(s, C2, 560, 860, 460, 340, 36, 72); s.fade(g2, FW("tf", "five", "ห้า") + 0.4, 0.4)
    f2 = s.label(790, 1240, L("CLEAN STRUCTURE", "โครงสร้างชัด"), 22, GREEN, 0, 800, 0.06); s.fade(f2, FW("tf", "five", "ห้า") + 0.6)
    captions(s, [(o + 0.1, L("LOW TIMEFRAMES LIE", "TIMEFRAME เล็ก หลอกเยอะ"), RED), (FW("tf", "five", "ห้า") - 0.1, L("USE 5M AND 15M, OR HIGHER", "ใช้ 5M กับ 15M หรือสูงกว่า"), GREEN)], c, 1352 + 20)

    # 7  how to use it: sweep -> BOS -> pullback entry
    o, c = K("use") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s, 1)
    C = path_candles([(0, 62), (4, 50), (7, 56), (10, 44), (11, 39), (14, 54), (16, 60), (19, 52), (23, 70)], seed=6, noise=0.8, wick=1.3)
    ch = Chart(C, 25, 90, 990, 560, 1200, 34, 76, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.2, 9), (K("sweep") + 0.1, 9), (K("sweep") + 1.0, 11), (FW("sweep", "break", "break"), 11), (FW("sweep", "break", "break") + 1.2, 16), (K("pull"), 16), (K("pull") + 1.6, 23)], o)
    sl = hline(s, ch, 44, 3, 13, RED, 3); s.fade(sl, o + 0.4, 0.3)
    sw = ring(s, ch.x(11), ch.y(39), 22, RED); s.pop(sw, K("sweep") + 1.0, 0.35, 0.3)
    p1 = s.pill(ch.x(11), ch.y(39) + 60, L("1  SWEEP", "1  SWEEP"), RED, "#fff", 22); s.pop(p1, K("sweep") + 1.1, 0.35, 0.5)
    bl = hline(s, ch, 56, 7, 17, GOLD, 4); s.fade(bl, FW("sweep", "break", "break") - 0.2, 0.3)
    p2 = s.pill(ch.x(12), ch.y(56) - 40, L("2  BOS", "2  BOS"), GOLD, "#0b0b0b", 22); s.pop(p2, FW("sweep", "break", "break") + 1.0, 0.35, 0.5)
    ch_x = s.pill(ch.x(16), ch.y(62) - 40, L("DON'T CHASE", "อย่าไล่"), "#1b1e23", RED, 20, 0, False); s.pop(ch_x, K("pull") + 0.1, 0.35, 0.5)
    zb = rbox(s, ch.x(17) - 30, ch.y(54), ch.x(22), ch.y(51), GREEN, 0.2, 0.8, 2.5); s.fade(zb, K("pull") + 1.0, 0.4)
    p3 = s.pill(ch.x(19), ch.y(51) + 46, L("3  PULLBACK ENTRY", "3  เข้าตอน PULLBACK"), GREEN, "#0b0b0b", 22); s.pop(p3, K("pull") + 1.2, 0.35, 0.5)
    lt = s.label(ch.x(19), ch.y(51) + 100, L("ZONES: LATER EPISODES", "โซน: ตอนถัดๆไป"), 20, GREY, 0, 700, 0.1); s.fade(lt, K("later") + 0.1)
    cue(K("sweep") + 1.0, "bell_G4", -22); cue(FW("sweep", "break", "break") + 1.0, "bell_E5", -22); cue(K("pull") + 1.2, "bell_C5", -22)
    captions(s, [(o + 0.1, L("HOW TO USE IT", "ใช้ยังไง"), WHITE), (K("sweep") - 0.1, L("SWEEP, THEN WAIT FOR THE BOS", "SWEEP แล้วรอ BOS"), GOLD),
                 (K("pull") - 0.1, L("ENTER ON THE PULLBACK", "เข้าตอน PULLBACK"), GREEN)], c, 1352 + 40)

    # 8  example on gold
    o, c = K("ex") - 0.1, K("next") - 0.1
    s = S(o, c)
    tag(s, 1)
    hp = s.pill(540, 450, L("GOLD  ·  EDUCATIONAL EXAMPLE", "ทองคำ  ·  ตัวอย่างเพื่อการศึกษา"), WHITE, "#0b0b0b", 26); s.pop(hp, o + 0.2, 0.4, 0.5)
    C = path_candles([(0, 3842), (4, 3866), (7, 3852), (11, 3880), (14, 3864), (17, 3889), (20, 3866), (24, 3900)], seed=9, noise=1.6, wick=2.2)
    ch = Chart(C, 27, 90, 900, 560, 1200, 3836, 3906, 0.62)
    rid = candles_clip(s, ch)
    t_b = FW("ex", "closed", "ปิด")
    reveal(rid, ch, [(o + 0.2, 14), (t_b - 0.2, 14), (t_b + 0.8, 17), (K("ex2"), 17), (K("ex2") + 1.2, 20), (K("ex2") + 2.4, 20), (K("ex2") + 3.6, 24)], o)
    lv = hline(s, ch, 3880, 11, 26, GOLD, 4); s.fade(lv, o + 0.6, 0.3)
    lt = s.label(990, ch.y(3880) + 8, "3,880", 24, GOLD, 0, 800, 0.04, "end"); s.fade(lt, o + 0.7)
    bt = s.pill(ch.x(13), ch.y(3880) - 44, "BOS", GOLD, "#0b0b0b", 24); s.pop(bt, t_b + 0.7, 0.35, 0.5); cue(t_b + 0.7, "bell_E5", -22)
    hl_ = ring(s, ch.x(20), ch.y(3866), 20, LBLUE); s.pop(hl_, K("ex2") + 1.2, 0.35, 0.3)
    hlt = s.label(ch.x(20), ch.y(3866) + 60, "HL", 24, LBLUE, 0, 800, 0.08); s.fade(hlt, K("ex2") + 1.3)
    tp, slb = pos_box(s, ch.x(20), 990, ch.y(3866), ch.y(3900), ch.y(3858), FW("ex2", "bought", "ซื้อ") + 0.1)
    e = s.label(990, ch.y(3866) - 8, L("BUY 3,866", "BUY 3,866"), 22, WHITE, 0, 800, 0.04, "end"); s.fade(e, FW("ex2", "bought", "ซื้อ") + 0.2)
    sl_ = s.label(990, ch.y(3858) + 28, "SL 3,858", 22, RED, 0, 800, 0.04, "end"); s.fade(sl_, FW("ex2", "stop", "stop") + 0.1)
    cue(FW("ex2", "bought", "ซื้อ") + 0.1, "bell_C5", -22)
    nt = s.label(540, 1260, L("* ILLUSTRATION, NOT A REAL TRADE", "* ภาพตัวอย่าง ไม่ใช่เทรดจริง"), 20, GREY, 1, 600, 0.06)
    captions(s, [(o + 0.1, L("LAST HIGH: 3,880", "HIGH ล่าสุด: 3,880"), GOLD), (t_b - 0.1, L("CLOSED ABOVE: BOS", "ปิดเหนือ: BOS"), GOLD),
                 (K("ex2") - 0.1, L("BUY THE PULLBACK, SL UNDER THE LOW", "ซื้อตอนย่อ SL ใต้ LOW"), GREEN)], c, 1352 + 40)

    if CFG["outro1"]:
        next_ep(K("next") - 0.1, K("order") - 0.05, 2, "CHANGE OF CHARACTER", "CHANGE OF CHARACTER")
        outro(K("order") - 0.05)
    else:
        next_ep(K("next") - 0.1, G["TOTAL"], 2, "CHANGE OF CHARACTER", "CHANGE OF CHARACTER")


# ======================================================================================================== ep 1 ending: remember + think along
def end1():
    """a short ending clip for ep 0 + 1: a 'save this' recap of the 3 BOS rules, a think-along quiz (downtrend, a close
    above the last lower high: BOS or CHoCH? the answer, CHoCH, opens ep 2), then the follow-for-more outro"""
    o, c = 0, K("quiz") - 0.1
    s = S(o, c, first=True)
    tag(s, 1)
    s.label(540, 450, L("SAVE THIS", "เซฟไว้"), 64, WHITE, 1, 800, 0.06)
    s.label(540, 530, L("BREAK OF STRUCTURE  ·  3 RULES", "BREAK OF STRUCTURE  ·  3 กฎ"), 30, GOLD, 1, 700, 0.14)
    rows(s, [("CLOSE, NOT WICK", "ต้องปิดแท่ง ไม่ใช่แค่ไส้", WHITE), ("THE MAJOR SWING, NOT EVERY BUMP", "ใช้ SWING หลัก ไม่ใช่ยอดเล็ก", WHITE),
             ("5M / 15M OR HIGHER", "5M / 15M ขึ้นไป", GOLD)], [K("r1"), K("r2"), K("r3")], y0=690, dy=150, size=32)
    sc = s.label(540, 1200, L("SCREENSHOT IT", "แคปเก็บไว้"), 26, GREY, 0, 700, 0.2); s.fade(sc, K("r3") + 0.8, 0.4)

    o, c = K("quiz") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s, 1)
    hd = s.label(540, 450, L("THINK ALONG", "คิดตาม"), 64, GOLD, 0, 800, 0.06); s.pop(hd, o + 0.15, 0.4, 0.6)
    C = path_candles([(0, 76), (3, 64), (5, 70), (9, 55), (11, 62), (14, 46), (16, 52)], seed=11, noise=0.8, wick=1.3)
    C += [(52, 53, 50.5, 51), (51, 64, 50.5, 63.5)]
    ch = Chart(C, 22, 70, 960, 600, 1120, 40, 80, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.2, 8), (K("q") + 0.2, 8), (K("q") + 1.8, 17), (K("q") + 2.6, 17), (K("q") + 3.1, 18)], o)
    for k, (i, p, t) in enumerate(((3, 64, "LL"), (5, 70, "LH"), (9, 55, "LL"), (11, 62, "LH"), (14, 46, "LL"))):
        lb = s.label(ch.x(i), ch.y(p) + (34 if t == "LL" else -16), t, 20, RED if t == "LL" else LBL, 0, 800, 0.06); s.fade(lb, K("q") + 0.3 + 0.12 * k)
    lv = hline(s, ch, 62, 11, 20, GOLD, 4); s.fade(lv, K("q") + 1.6, 0.3)
    lt = s.label(ch.x(12.2), ch.y(62) - 14, L("LAST LH", "LOWER HIGH ล่าสุด"), 22, GOLD, 0, 800, 0.06, "start"); s.fade(lt, K("q") + 1.7)
    rg = ring(s, ch.x(18), ch.y(63.5), 22, WHITE); s.pop(rg, K("q") + 3.2, 0.35, 0.3); cue(K("q") + 3.2, "bell_E5", -22)
    q = s.label(ch.x(18), ch.y(63.5) - 50, "?", 90, GOLD, 0, 800, 0); s.pop(q, K("ask") + 0.1, 0.4, 0.5)
    for k, (txt, x, key) in enumerate((("BOS", 330, FW("ask", "break", "break")), ("CHoCH", 750, FW("ask", "change", "change")))):
        p = s.pill(x, 1230, txt, "#1b1e23", WHITE, 40, 0, False); s.pop(p, key, 0.35, 0.5); cue(key, "bell_C5", -24)
    o_ = s.label(540, 1236, L("OR", "หรือ"), 30, GREY, 0, 800, 0.1); s.fade(o_, FW("ask", "change", "change") - 0.2)
    cm = s.label(540, 1320, L("COMMENT YOUR ANSWER  ·  ANSWER IN EP 2", "ตอบในคอมเมนต์  ·  เฉลยตอนหน้า"), 26, GOLD, 0, 800, 0.08); s.fade(cm, K("ans") + 0.1, 0.4)
    cue(K("ans") + 0.1, "swell_1", -24)
    outro(K("order") - 0.05)


# ======================================================================================================== 2  CHoCH
def quiz_chart_down(s, t0, t_close):
    """the ep 1 quiz chart: a downtrend (LH / LL), then a candle closes above the last lower high"""
    C = path_candles([(0, 76), (3, 64), (5, 70), (9, 55), (11, 62), (14, 46), (16, 52)], seed=11, noise=0.8, wick=1.3)
    C += [(52, 53, 50.5, 51), (51, 64, 50.5, 63.5)]
    ch = Chart(C, 22, 70, 960, 600, 1120, 40, 80, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(t0, 17), (t_close - 0.4, 17), (t_close + 0.2, 18)], t0 - 0.2)
    for k, (i, p, t) in enumerate(((3, 64, "LL"), (5, 70, "LH"), (9, 55, "LL"), (11, 62, "LH"), (14, 46, "LL"))):
        s.label(ch.x(i), ch.y(p) + (34 if t == "LL" else -16), t, 20, RED if t == "LL" else LBL, 1, 800, 0.06)
    lv = hline(s, ch, 62, 11, 20, GOLD, 4, op=1)
    s.label(ch.x(12.2), ch.y(62) - 14, L("LAST LH", "LOWER HIGH ล่าสุด"), 22, GOLD, 1, 800, 0.06, "start")
    return ch


def short_box(s, x0, x1, y_entry, y_tp, y_sl, t):
    tp = rbox(s, x0, y_entry, x1, y_tp, UP, 0.28, 0.0, 0); sl = rbox(s, x0, y_sl, x1, y_entry, GREY, 0.35, 0.0, 0)
    s.fade(tp, t, 0.4); s.fade(sl, t, 0.4)
    return tp, sl


def ep2():
    # 1  the answer to ep 1's quiz
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    tag(s, 2)
    hd = s.label(540, 450, L("LAST EPISODE'S QUESTION", "คำถามตอนที่แล้ว"), 44, WHITE, 1, 800, 0.04)
    ch = quiz_chart_down(s, 0.3, FW("hook", "closes", "ปิด") + 0.2)
    rg = ring(s, ch.x(18), ch.y(63.5), 22, WHITE); s.pop(rg, FW("hook", "closes", "ปิด") + 0.5, 0.35, 0.3)
    b1 = s.pill(330, 1230, "BOS", "#1b1e23", WHITE, 40, 0, False); s.pop(b1, FW("hook", "break", "break"), 0.35, 0.5)
    b2 = s.pill(750, 1230, "CHoCH", "#1b1e23", WHITE, 40, 0, False); s.pop(b2, FW("hook", "change", "change"), 0.35, 0.5)
    out(b1, K("answer") + 0.3, 0.3, 0.25)
    b3 = s.pill(750, 1230, "CHoCH", GREEN, "#0b0b0b", 40); s.pop(b3, K("answer") + 0.4, 0.4, 0.5)
    ck = check(s, 905, 1230, 22, GREEN, 7); s.draw(ck, K("answer") + 0.7, 0.3); cue(K("answer") + 0.4, "bell_A4", -18)
    captions(s, [(0.1, L("BOS OR CHoCH?", "BOS หรือ CHoCH?"), WHITE), (K("answer") - 0.1, L("ANSWER: CHANGE OF CHARACTER", "คำตอบ: CHANGE OF CHARACTER"), GREEN)], c, 1352 + 40)

    # 2  what it is: down and up
    o, c = K("what") - 0.1, K("seq") - 0.1
    s = S(o, c)
    tag(s, 2)
    s.label(540, 450, "CHANGE OF CHARACTER", 60, WHITE, 1, 800, 0.03)
    s.label(540, 525, L("THE FIRST BREAK AGAINST THE TREND", "ครั้งแรกที่ทะลุสวนเทรนด์"), 28, GOLD, 1, 700, 0.12)
    for k, (key, pts, lv, labs, col, head, txt) in enumerate((
            ("down", [(90, 700), (170, 880), (230, 800), (320, 990), (380, 910), (450, 1110), (490, 820)], (380, 910, 500),
             [(230, 800, "LH", -18), (380, 910, "LH", -18), (320, 990, "LL", 38), (450, 1110, "LL", 38)], RED, L("DOWNTREND", "ขาลง"), L("CLOSE ABOVE LAST LH", "ปิดเหนือ LH ล่าสุด")),
            ("up", [(590, 1110), (670, 930), (730, 1010), (820, 820), (880, 900), (950, 700), (990, 990)], (880, 900, 1000),
             [(730, 1010, "HL", 38), (880, 900, "HL", 38), (820, 820, "HH", -18), (950, 700, "HH", -18)], UP, L("UPTREND", "ขาขึ้น"), L("CLOSE BELOW LAST HL", "ปิดใต้ HL ล่าสุด")))):
        t = K(key)
        pn = panel(s, 50 + 500 * k, 600, 480, 640); s.fade(pn, t, 0.3)
        h = s.label(290 + 500 * k, 660, head, 30, col, 0, 800, 0.12); s.fade(h, t + 0.1)
        zig(s, pts, t + 0.2, 1.4)
        for j, (x, y, tx, dy) in enumerate(labs):
            lb = s.label(x, y + dy, tx, 22, LBL, 0, 800, 0.06); s.fade(lb, t + 0.3 + 0.15 * j, 0.25)
        x0, y0, x1 = lv
        ln = hl(s, x0, x1, y0, GOLD, 4, "12 8"); s.fade(ln, t + 1.2, 0.3)
        cp = s.pill(290 + 500 * k, 1180, "CHoCH", GOLD, "#0b0b0b", 26); s.pop(cp, t + 1.7, 0.35, 0.5)
        tt = s.label(290 + 500 * k, 1132, txt, 20, GOLD, 0, 800, 0.04); s.fade(tt, t + 1.8)
        cue(t + 1.7, "bell_E5", -22)
    captions(s, [(K("down") - 0.1, L("DOWN: FIRST CLOSE ABOVE THE LAST LH", "ขาลง: ปิดเหนือ LH ล่าสุด ครั้งแรก"), GOLD),
                 (K("up") - 0.1, L("UP: FIRST CLOSE BELOW THE LAST HL", "ขาขึ้น: ปิดใต้ HL ล่าสุด ครั้งแรก"), GOLD)], c, 1352 + 40)

    # 3  the usual order: BOS, BOS, CHoCH; a warning
    o, c = K("seq") - 0.1, K("close") - 0.1
    s = S(o, c)
    tag(s, 2)
    hd = s.label(540, 450, L("THE USUAL ORDER", "ลำดับที่เจอบ่อย"), 44, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    pts = [(80, 1150), (180, 980), (240, 1050), (360, 840), (420, 930), (560, 700), (640, 820), (720, 760), (840, 1060), (920, 980)]
    zig(s, pts, o + 0.4, 2.2)
    for x0, x1, y, lab, t in ((180, 420, 980, "BOS", FW("seq", "break", "break") + 0.3), (360, 620, 840, "BOS", FW("seq", "break", "break") + 1.5),
                              (640, 900, 820, "CHoCH", FW("seq", "change", "change") + 0.2)):
        col = GOLD if lab == "CHoCH" else LBL
        ln = hl(s, x0, x1, y, col, 4, "12 8"); s.fade(ln, t, 0.3)
        lb = s.pill((x0 + x1) / 2 + (40 if lab == "CHoCH" else 0), y + (50 if lab == "CHoCH" else -36), lab, col, "#0b0b0b", 24); s.pop(lb, t + 0.1, 0.35, 0.5)
        cue(t + 0.1, "bell_C5" if lab == "BOS" else "bell_E5", -24)
    wn = s.pill(540, 1260, L("A WARNING, NOT A GUARANTEE", "สัญญาณเตือน ยังไม่ใช่การยืนยัน"), "#2a1d0e", GOLD, 30, 0, False); s.pop(wn, K("warn") + 0.2, 0.4, 0.5)
    captions(s, [(o + 0.1, "BOS  ·  BOS  ·  CHoCH", GOLD), (K("warn") - 0.1, L("THE TREND MAY BE TURNING", "เทรนด์อาจกำลังเปลี่ยน"), WHITE)], c, 1352 + 40)

    # 4  rule 1: close, not wick
    o, c = K("close") - 0.1, K("swing") - 0.1
    s = S(o, c)
    tag(s, 2)
    hd = s.label(540, 450, L("RULE 1  ·  A CANDLE CLOSE", "กฎข้อ 1  ·  ต้องปิดแท่ง"), 42, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    for k, (x0, key, ok) in enumerate(((60, "close", True), (560, "wick", False))):
        t = K(key) + (0.3 if ok else 0.1)
        pn = panel(s, x0, 560, 460, 600); s.fade(pn, t, 0.3)
        lv = hl(s, x0 + 20, x0 + 440, 900, GOLD, 4, "12 8"); s.fade(lv, t + 0.1, 0.3)
        lt = s.label(x0 + 30, 935, L("LAST HL", "HL ล่าสุด"), 22, GOLD, 0, 800, 0.08, "start"); s.fade(lt, t + 0.15)
        a = big_candle(s, x0 + 150, 64, 660, 680, 860, 880, 0, DOWN, False); s.fade(a, t + 0.2, 0.3)
        b = (big_candle(s, x0 + 300, 64, 840, 860, 1010, 1040, 0, DOWN, False) if ok else big_candle(s, x0 + 300, 64, 840, 860, 880, 1040, 0, DOWN, False))
        s.fade(b, t + 0.6, 0.3)
        mk = (check if ok else xmark)(s, x0 + 400, 640, 24, GREEN if ok else RED, 7); s.draw(mk, t + 1.0, 0.35)
        lb = s.label(x0 + 230, 1110, L("BODY CLOSES BELOW  ·  CHoCH", "เนื้อเทียนปิดใต้  ·  CHoCH") if ok else L("WICK ONLY  ·  LIQUIDITY GRAB", "แค่ไส้  ·  ล่า LIQUIDITY"),
                     24, GREEN if ok else RED, 0, 800, 0.04); s.fade(lb, t + 1.0)
        cue(t + 1.0, "bell_C5" if ok else "whoosh-short_1", -22)
    captions(s, [(o + 0.1, L("SAME RULE: IT HAS TO CLOSE", "กฎเดิม: ต้องปิดแท่ง"), WHITE), (K("wick") - 0.1, L("A WICK THROUGH IT = LIQUIDITY GRAB", "ไส้ทะลุ = ล่า LIQUIDITY"), RED)], c)

    # 4b  rule 2: break a real swing (after the inducement is swept)
    o, c = K("swing") - 0.1, K("confirm") - 0.1
    s = S(o, c)
    tag(s, 2)
    hd = s.label(540, 450, L("RULE 2  ·  A REAL SWING", "กฎข้อ 2  ·  SWING จริง"), 42, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    pts = [(90, 640), (250, 1010), (380, 800), (450, 890), (500, 850), (610, 990), (700, 900), (800, 700)]
    zig(s, pts, K("idm") - 0.2, 3.0)
    sh = ring(s, 380, 800, 20, GOLD); s.pop(sh, K("idm") + 0.1, 0.35, 0.3)
    sht = s.label(380, 770, "SWING HIGH?", 22, GOLD, 0, 800, 0.06); s.fade(sht, K("idm") + 0.2)
    il = hl(s, 450, 700, 890, LBLUE, 4, "10 7"); s.fade(il, FW("idm", "inducement", "inducement") + 0.1, 0.3)
    it = s.label(700, 925, "IDM", 24, LBLUE, 0, 800, 0.1, "end"); s.fade(it, FW("idm", "inducement", "inducement") + 0.2)
    t_sw = K("idm") - 0.2 + 3.0 * 0.62
    sw = ring(s, 610, 990, 20, LBLUE); s.pop(sw, t_sw, 0.35, 0.3)
    swt = s.label(610, 1050, L("IDM SWEPT", "กวาด IDM แล้ว"), 22, LBLUE, 0, 800, 0.06); s.fade(swt, t_sw + 0.1)
    out(sht, t_sw + 0.2, 0.2)
    rl = hl(s, 380, 880, 800, GOLD, 5, "14 9"); s.fade(rl, t_sw + 0.3, 0.3)
    rt = s.label(380, 770, L("REAL SWING HIGH", "SWING HIGH จริง"), 22, GOLD, 0, 800, 0.06); s.fade(rt, t_sw + 0.35)
    cp = s.pill(840, 660, "CHoCH", GOLD, "#0b0b0b", 26); s.pop(cp, K("idm") + 2.9, 0.35, 0.5); cue(K("idm") + 2.9, "bell_E5", -22)
    tr = s.path("M 500 850 L 560 760", RED, 5, style="stroke-dasharray:10 8;opacity:0"); s.fade(tr, K("trap") + 0.1, 0.3)
    tx = xmark(s, 575, 740, 14, RED, 5); s.draw(tx, K("trap") + 0.4, 0.25)
    tp_ = s.pill(540, 1180, L("BREAK BEFORE THE SWEEP = OFTEN A TRAP", "ทะลุก่อนกวาด IDM = มักเป็นกับดัก"), "#2a0e12", RED, 24, 0, False); s.pop(tp_, K("trap") + 0.5, 0.35, 0.5)
    cue(K("trap") + 0.4, "whoosh-short_1", -24)
    captions(s, [(o + 0.1, L("BREAK A REAL SWING", "ทะลุ SWING จริง"), WHITE), (K("idm") - 0.1, L("IT COUNTS AFTER THE IDM IS SWEPT", "นับได้หลังกวาด IDM"), LBLUE),
                 (K("trap") - 0.1, L("BEFORE THAT: OFTEN A TRAP", "ก่อนนั้น: มักเป็นกับดัก"), RED)], c, 1352 + 40)

    # 4c  rule 3: confirmation, a BOS in the new direction
    o, c = K("confirm") - 0.1, K("mistake") - 0.1
    s = S(o, c)
    tag(s, 2)
    hd = s.label(540, 450, L("RULE 3  ·  WAIT FOR CONFIRMATION", "กฎข้อ 3  ·  รอการยืนยัน"), 40, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    pts = [(90, 640), (220, 900), (300, 820), (430, 1080), (540, 780), (630, 920), (800, 620)]
    zig(s, pts, o + 0.3, 2.6)
    l1 = hl(s, 300, 600, 820, GOLD, 4, "12 8"); s.fade(l1, o + 1.2, 0.3)
    p1 = s.pill(560, 870, "CHoCH", GOLD, "#0b0b0b", 24); s.pop(p1, o + 1.4, 0.35, 0.5)
    t_b = FW("bos2", "break", "break")
    l2 = hl(s, 540, 860, 780, GREEN, 4, "12 8"); s.fade(l2, t_b, 0.3)
    p2 = s.pill(860, 740, "BOS", GREEN, "#0b0b0b", 26); s.pop(p2, t_b + 0.2, 0.35, 0.5)
    cf = s.pill(540, 1180, L("CHoCH + BOS = CONFIRMED", "CHoCH + BOS = ยืนยันแล้ว"), GREEN, "#0b0b0b", 30); s.pop(cf, t_b + 0.8, 0.4, 0.5)
    cue(o + 1.4, "bell_C5", -24); cue(t_b + 0.2, "bell_E5", -22); cue(t_b + 0.8, "swell_1", -24)
    captions(s, [(o + 0.1, L("WAIT FOR CONFIRMATION", "รอการยืนยัน"), WHITE), (K("bos2") - 0.1, L("A BOS IN THE NEW DIRECTION", "BOS ในทิศทางใหม่"), GREEN)], c, 1352 + 40)

    # 5  the mistake: entering on the CHoCH candle; wait for the pullback
    o, c = K("mistake") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s, 2)
    C = path_candles([(0, 42), (4, 56), (6, 50), (10, 66), (12, 60), (15, 72), (18, 52), (21, 62), (25, 44)], seed=5, noise=0.8, wick=1.3)
    ch = Chart(C, 27, 70, 960, 560, 1200, 38, 78, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.2, 17), (K("wait"), 17), (K("wait") + 1.6, 21), (FW("wait", "then", "ค่อยเข้า"), 21), (FW("wait", "then", "ค่อยเข้า") + 1.6, 25)], o)
    lv = hline(s, ch, 60, 12, 26, GOLD, 4); s.fade(lv, o + 0.4, 0.3)
    s.label(ch.x(12), ch.y(60) + 34, L("LAST HL", "HL ล่าสุด"), 20, GOLD, 1, 800, 0.06)
    cp = s.pill(ch.x(17), ch.y(60) + 80, "CHoCH", GOLD, "#0b0b0b", 22); s.pop(cp, o + 0.6, 0.35, 0.5)
    ds = s.pill(ch.x(17), ch.y(48), L("DON'T SELL HERE", "อย่ารีบขายตรงนี้"), "#2a0e12", RED, 22, 0, False); s.pop(ds, K("mistake") + 1.0, 0.35, 0.5)
    xm = xmark(s, ch.x(17) - 120, ch.y(48), 14, RED, 5); s.draw(xm, K("mistake") + 1.3, 0.25)
    lh = ring(s, ch.x(21), ch.y(62), 20, LBLUE); s.pop(lh, K("wait") + 1.6, 0.35, 0.3)
    lht = s.label(ch.x(21), ch.y(62) - 30, "LH", 22, LBLUE, 0, 800, 0.08); s.fade(lht, K("wait") + 1.7)
    zb = rbox(s, ch.x(19.5), ch.y(63.5), ch.x(23), ch.y(59.5), GREEN, 0.18, 0.85, 2.5); s.fade(zb, FW("wait", "zone", "โซน") + 0.1, 0.35)
    zt = s.label(ch.x(21.2), ch.y(63.5) - 50, "OB  ·  FVG  ·  62–79%", 22, GREEN, 0, 800, 0.04); s.fade(zt, FW("wait", "order", "order") , 0.3)
    se = s.pill(ch.x(21.2), ch.y(52), L("SELL IN THE ZONE", "ขายในโซน"), GREEN, "#0b0b0b", 22); s.pop(se, FW("wait", "then", "ค่อยเข้า") , 0.35, 0.5)
    cue(K("mistake") + 1.0, "whoosh-short_2", -24); cue(FW("wait", "zone", "โซน") + 0.1, "bell_E5", -22)
    captions(s, [(o + 0.1, L("DON'T ENTER ON THE CHoCH CANDLE", "อย่าเข้าตรงแท่ง CHoCH"), RED), (K("wait") - 0.1, L("WAIT FOR THE PULLBACK INTO A ZONE", "รอย่อกลับเข้าโซน"), GREEN)], c, 1352 + 40)

    # 6  example on gold (short)
    o, c = K("ex") - 0.1, K("save") - 0.1
    s = S(o, c)
    tag(s, 2)
    hp = s.pill(540, 450, L("GOLD  ·  EDUCATIONAL EXAMPLE", "ทองคำ  ·  ตัวอย่างเพื่อการศึกษา"), WHITE, "#0b0b0b", 26); s.pop(hp, o + 0.2, 0.4, 0.5)
    C = path_candles([(0, 3818), (4, 3842), (7, 3832), (11, 3860), (13, 3840), (16, 3868), (19, 3834), (22, 3855), (26, 3824)], seed=8, noise=1.6, wick=2.2)
    ch = Chart(C, 29, 70, 880, 560, 1200, 3812, 3874, 0.62)
    rid = candles_clip(s, ch)
    t_b = FW("ex", "closed", "ปิด")
    reveal(rid, ch, [(o + 0.2, 16), (t_b - 0.3, 16), (t_b + 0.9, 19), (K("ex2"), 19), (K("ex2") + 1.4, 22), (K("ex2") + 3.0, 22), (K("ex2") + 4.6, 26)], o)
    lv = hline(s, ch, 3840, 13, 28, GOLD, 4); s.fade(lv, o + 0.6, 0.3)
    lt = s.label(990, ch.y(3840) - 10, "3,840", 24, GOLD, 0, 800, 0.04, "end"); s.fade(lt, o + 0.7)
    cp = s.pill(ch.x(15), ch.y(3840) + 44, "CHoCH", GOLD, "#0b0b0b", 24); s.pop(cp, t_b + 0.9, 0.35, 0.5); cue(t_b + 0.9, "bell_E5", -22)
    t_s = FW("ex2", "sold", "ขาย") + 0.1
    tp, slb = short_box(s, ch.x(22), 990, ch.y(3855), ch.y(3825), ch.y(3865), t_s)
    e = s.label(990, ch.y(3855) - 8, "SELL 3,855", 22, WHITE, 0, 800, 0.04, "end"); s.fade(e, t_s + 0.1)
    sl_ = s.label(990, ch.y(3865) - 8, "SL 3,865", 22, RED, 0, 800, 0.04, "end"); s.fade(sl_, FW("ex2", "stop", "stop") + 0.1)
    tp_ = s.label(990, ch.y(3825) + 28, "TP 3,825", 22, LBLUE, 0, 800, 0.04, "end"); s.fade(tp_, FW("ex2", "target", "เป้า") + 0.1)
    rr = s.pill(ch.x(18), ch.y(3819), "1 : 3", GREEN, "#0b0b0b", 26); s.pop(rr, FW("ex2", "one", "หนึ่งต่อ"), 0.35, 0.5)
    cue(t_s, "bell_C5", -22)
    s.label(540, 1260, L("* ILLUSTRATION, NOT A REAL TRADE", "* ภาพตัวอย่าง ไม่ใช่เทรดจริง"), 20, GREY, 1, 600, 0.06)
    captions(s, [(o + 0.1, L("LAST HL: 3,840", "HL ล่าสุด: 3,840"), GOLD), (t_b - 0.1, L("CLOSED BELOW: CHoCH", "ปิดใต้: CHoCH"), GOLD),
                 (K("ex2") - 0.1, L("REJECTED AT 3,855: SELL", "โดนปฏิเสธที่ 3,855: ขาย"), GREEN)], c, 1352 + 40)

    # 7  save this
    o, c = K("save") - 0.1, K("quiz") - 0.1
    s = S(o, c)
    tag(s, 2)
    s.label(540, 450, L("SAVE THIS", "เซฟไว้"), 64, WHITE, 1, 800, 0.06)
    s.label(540, 530, "CHANGE OF CHARACTER  ·  3 RULES" if not TH() else "CHANGE OF CHARACTER  ·  3 กฎ", 28, GOLD, 1, 700, 0.12)
    rows(s, [("FIRST BREAK AGAINST THE TREND, A CLOSE", "ทะลุสวนเทรนด์ครั้งแรก ต้องปิดแท่ง", WHITE), ("A REAL SWING, AFTER THE IDM SWEEP", "SWING จริง หลังกวาด IDM", WHITE),
             ("WAIT FOR THE BOS, THEN THE PULLBACK", "รอ BOS ยืนยัน แล้วเข้าตอน PULLBACK", GOLD)], [K("s1"), K("s2"), K("s3")], y0=690, dy=150, size=28)
    sc = s.label(540, 1200, L("SCREENSHOT IT", "แคปเก็บไว้"), 26, GREY, 0, 700, 0.2); s.fade(sc, K("s3") + 1.0, 0.4)

    # 8  think along: breakdown or liquidity sweep? (answer: sweep, ep 3)
    o, c = K("quiz") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s, 2)
    hd = s.label(540, 450, L("THINK ALONG", "คิดตาม"), 64, GOLD, 0, 800, 0.06); s.pop(hd, o + 0.15, 0.4, 0.6)
    C = path_candles([(0, 66), (3, 52), (6, 62), (9, 50.5), (12, 60), (14, 54)], seed=12, noise=0.8, wick=1.2)
    C += [(54, 55, 52.5, 53), (53, 54, 46, 53.8), (53.8, 58, 53, 57.5)]
    ch = Chart(C, 20, 70, 960, 600, 1120, 40, 72, 0.62)
    rid = candles_clip(s, ch)
    t_w = FW("q", "wicks", "ไส้")
    reveal(rid, ch, [(o + 0.2, 14), (t_w - 0.2, 14), (t_w + 0.8, 16), (FW("q", "closes", "ปิด"), 16), (FW("q", "closes", "ปิด") + 0.6, 17)], o)
    lv = hline(s, ch, 50.5, 9, 19, LBLUE, 4); s.fade(lv, K("q") + 0.2, 0.3)
    lt = s.label(ch.x(9), ch.y(50.5) + 34, L("OLD LOW", "LOW เก่า"), 22, LBLUE, 0, 800, 0.06, "start"); s.fade(lt, K("q") + 0.3)
    rg = ring(s, ch.x(16), ch.y(46), 22, WHITE); s.pop(rg, t_w + 0.8, 0.35, 0.3); cue(t_w + 0.8, "bell_E5", -22)
    q = s.label(ch.x(16), ch.y(46) + 110, "?", 90, GOLD, 0, 800, 0); s.pop(q, K("ask") + 0.1, 0.4, 0.5)
    for txt, x, key in ((L("BREAKDOWN", "BREAKDOWN"), 320, FW("ask", "breakdown", "breakdown")), ("SWEEP", 760, FW("ask", "sweep", "sweep"))):
        p = s.pill(x, 1230, txt, "#1b1e23", WHITE, 38, 0, False); s.pop(p, key, 0.35, 0.5); cue(key, "bell_C5", -24)
    o_ = s.label(540, 1236, L("OR", "หรือ"), 30, GREY, 0, 800, 0.1); s.fade(o_, FW("ask", "sweep", "sweep") - 0.2)
    cm = s.label(540, 1320, L("COMMENT YOUR ANSWER  ·  ANSWER IN EP 3", "ตอบในคอมเมนต์  ·  เฉลยตอนหน้า"), 26, GOLD, 0, 800, 0.08); s.fade(cm, K("ans") + 0.1, 0.4)
    cue(K("ans") + 0.1, "swell_1", -24)
    outro(K("order") - 0.05)


# ======================================================================================================== 3  liquidity sweep
def sweep_quiz_chart(s, t0, t_w, t_c):
    """ep 2's quiz chart: an old low, a candle wicks below it and closes back above"""
    C = path_candles([(0, 66), (3, 52), (6, 62), (9, 50.5), (12, 60), (14, 54)], seed=12, noise=0.8, wick=1.2)
    C += [(54, 55, 52.5, 53), (53, 54, 46, 53.8), (53.8, 58, 53, 57.5)]
    ch = Chart(C, 20, 70, 960, 600, 1120, 40, 72, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(t0, 14), (t_w - 0.2, 14), (t_w + 0.8, 16), (t_c, 16), (t_c + 0.6, 17)], t0 - 0.2)
    hline(s, ch, 50.5, 9, 19, LBLUE, 4, op=1)
    s.label(ch.x(9), ch.y(50.5) + 34, L("OLD LOW", "LOW เก่า"), 22, LBLUE, 1, 800, 0.06, "start")
    return ch


def fvg_index(C, i0, up=True):
    for i in range(i0, len(C) - 2):
        if up and C[i + 2][2] > C[i][1]: return i
        if not up and C[i + 2][1] < C[i][2]: return i
    return None


def ep3():
    # 1  the answer to ep 2's quiz
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    tag(s, 3)
    s.label(540, 450, L("LAST EPISODE'S QUESTION", "คำถามตอนที่แล้ว"), 44, WHITE, 1, 800, 0.04)
    ch = sweep_quiz_chart(s, 0.3, FW("hook", "wicks", "ไส้"), FW("hook", "closes", "ปิด"))
    rg = ring(s, ch.x(16), ch.y(46), 22, WHITE); s.pop(rg, FW("hook", "wicks", "ไส้") + 0.8, 0.35, 0.3)
    b1 = s.pill(320, 1230, "BREAKDOWN", "#1b1e23", WHITE, 38, 0, False); s.pop(b1, FW("hook", "breakdown", "breakdown"), 0.35, 0.5)
    b2 = s.pill(760, 1230, "SWEEP", "#1b1e23", WHITE, 38, 0, False); s.pop(b2, FW("hook", "sweep", "sweep"), 0.35, 0.5)
    out(b1, K("answer") + 0.3, 0.3, 0.25)
    b3 = s.pill(760, 1230, "SWEEP", GREEN, "#0b0b0b", 38); s.pop(b3, K("answer") + 0.4, 0.4, 0.5)
    ck = check(s, 900, 1230, 22, GREEN, 7); s.draw(ck, K("answer") + 0.7, 0.3); cue(K("answer") + 0.4, "bell_A4", -18)
    captions(s, [(0.1, L("BREAKDOWN OR SWEEP?", "BREAKDOWN หรือ SWEEP?"), WHITE), (K("answer") - 0.1, L("ANSWER: A LIQUIDITY SWEEP", "คำตอบ: LIQUIDITY SWEEP"), GREEN)], c, 1352 + 40)

    # 2  what liquidity is: BSL above highs, SSL below lows, equal highs / lows
    o, c = K("what") - 0.1, K("valid") - 0.1
    s = S(o, c)
    tag(s, 3)
    s.label(540, 450, "LIQUIDITY", 64, WHITE, 1, 800, 0.06)
    s.label(540, 525, L("WHERE THE STOPS PILE UP", "จุดที่ STOP LOSS กองกันอยู่"), 28, GOLD, 1, 700, 0.12)
    C = path_candles([(0, 58), (3, 70), (6, 60), (9, 70), (12, 50.5), (15, 62), (18, 50.5), (20, 56)], seed=21, noise=0.7, wick=1.1)
    ch = Chart(C, 22, 70, 960, 640, 1160, 42, 78, 0.62)
    s.raw('<g id="@ID@">' + ch.candles() + "</g>", "cg")
    lb = hline(s, ch, 70, 2, 21, LBLUE, 4); s.fade(lb, K("bsl"), 0.3)
    ls = hline(s, ch, 50.5, 11, 21, RED, 4); s.fade(ls, K("ssl"), 0.3)
    tb = s.label(ch.x(21), ch.y(70) - 14, L("BUY-SIDE LIQUIDITY", "BUY-SIDE LIQUIDITY"), 22, LBLUE, 0, 800, 0.06, "end"); s.fade(tb, K("bsl") + 0.1)
    ts = s.label(ch.x(21), ch.y(50.5) + 34, L("SELL-SIDE LIQUIDITY", "SELL-SIDE LIQUIDITY"), 22, RED, 0, 800, 0.06, "end"); s.fade(ts, K("ssl") + 0.1)
    for k, x in enumerate((ch.x(3), ch.x(6), ch.x(9))):
        a = s.pill(x, ch.y(70) - 60, "SL", "#16223f", LBLUE, 18, 0, False); s.fade(a, K("bsl") + 0.3 + 0.1 * k, 0.25)
    for k, x in enumerate((ch.x(12), ch.x(15), ch.x(18))):
        b = s.pill(x, ch.y(50.5) + 76, "SL", "#2a0e12", RED, 18, 0, False); s.fade(b, K("ssl") + 0.3 + 0.1 * k, 0.25)
    for i, p, col in ((3, 70, LBLUE), (9, 70, LBLUE), (12, 50.5, RED), (18, 50.5, RED)):
        r = ring(s, ch.x(i), ch.y(p), 18, col); s.pop(r, K("eq") + 0.2, 0.35, 0.3)
    eq = s.pill(540, 1240, L("EQUAL HIGHS / LOWS = THE MOST STOPS", "EQUAL HIGH / LOW = STOP เยอะสุด"), GOLD, "#0b0b0b", 26); s.pop(eq, K("eq") + 0.4, 0.35, 0.5)
    cue(K("bsl"), "bell_C5", -24); cue(K("ssl"), "bell_C5", -24); cue(K("eq") + 0.4, "bell_E5", -22)
    captions(s, [(o + 0.1, L("STOPS + PENDING ORDERS", "STOP LOSS + ออเดอร์ที่รออยู่"), WHITE), (K("bsl") - 0.1, L("ABOVE HIGHS: BSL", "เหนือ HIGH: BSL"), LBLUE),
                 (K("ssl") - 0.1, L("BELOW LOWS: SSL", "ใต้ LOW: SSL"), RED)], c, 1352 + 40)

    # 3  valid liquidity: the low's move broke the previous high
    o, c = K("valid") - 0.1, K("two") - 0.1
    s = S(o, c)
    tag(s, 3)
    hd = s.label(540, 450, L("NOT EVERY LOW COUNTS", "ไม่ใช่ทุก LOW ที่นับได้"), 44, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    pts = [(90, 1120), (230, 880), (300, 990), (420, 760), (480, 860), (550, 800), (620, 920), (780, 640), (900, 720)]
    zig(s, pts, o + 0.3, 2.2)
    for x0, x1, y in ((230, 440, 880), (420, 800, 760)):
        ln = hl(s, x0, x1, y, GREY, 3, "10 7"); s.fade(ln, K("valid2") + 0.1, 0.3)
    for k, (x, y, ok) in enumerate(((300, 990, True), (480, 860, False), (620, 920, True))):
        t = K("valid2") + 0.6 + 0.5 * k
        r = ring(s, x, y, 20, GREEN if ok else RED); s.pop(r, t, 0.35, 0.3)
        mk = (check if ok else xmark)(s, x, y + 62, 18, GREEN if ok else RED, 6); s.draw(mk, t + 0.15, 0.3)
        lb = s.label(x, y + 116, L("VALID", "นับได้") if ok else L("NOT VALID", "ไม่นับ"), 22, GREEN if ok else RED, 0, 800, 0.08); s.fade(lb, t + 0.2)
    nt = s.label(540, 1250, L("ITS MOVE MUST BREAK THE PREVIOUS HIGH", "แรงจาก LOW ต้องทะลุ HIGH ก่อนหน้า"), 26, GOLD, 0, 800, 0.06); s.fade(nt, K("valid2") + 2.2, 0.4)
    cue(K("valid2") + 0.6, "bell_C5", -24)
    captions(s, [(o + 0.1, L("IS THAT LOW REAL LIQUIDITY?", "LOW นั้นเป็น LIQUIDITY จริงไหม?"), WHITE), (K("valid2") - 0.1, L("ONLY IF IT BROKE THE PREVIOUS HIGH", "ต้องทะลุ HIGH ก่อนหน้าได้"), GOLD)], c, 1352 + 40)

    # 4  run vs sweep
    o, c = K("two") - 0.1, K("warn") - 0.1
    s = S(o, c)
    tag(s, 3)
    hd = s.label(540, 450, L("RUN  OR  SWEEP", "RUN  หรือ  SWEEP"), 52, WHITE, 0, 800, 0.06); s.pop(hd, o + 0.2, 0.4, 0.6)
    for k, (x0, key, run) in enumerate(((60, "run", True), (560, "sweep", False))):
        t = K(key) + 0.1
        pn = panel(s, x0, 560, 460, 600); s.fade(pn, t, 0.3)
        lv = hl(s, x0 + 20, x0 + 440, 820, LBLUE, 4, "12 8"); s.fade(lv, t + 0.1, 0.3)
        lt = s.label(x0 + 30, 806, "HIGH", 22, LBLUE, 0, 800, 0.08, "start"); s.fade(lt, t + 0.15)
        a = big_candle(s, x0 + 120, 56, 840, 900, 850, 910, 0, UP, False); s.fade(a, t + 0.3, 0.25)
        if run:
            b = big_candle(s, x0 + 230, 56, 715, 850, 730, 860, 0, UP, False)
            d = big_candle(s, x0 + 340, 56, 640, 730, 650, 745, 0, UP, False)
            fv = rbox(s, x0 + 200, 745, x0 + 420, 840, GREEN, 0.22, 0.8, 2); s.fade(fv, t + 1.4, 0.35)
            ft = s.label(x0 + 420, 800, "FVG", 22, GREEN, 0, 800, 0.08, "end"); s.fade(ft, t + 1.5)
            lab, col = L("CLOSES THROUGH + FVG", "ปิดทะลุ + มี FVG"), GREEN
        else:
            b = big_candle(s, x0 + 230, 56, 745, 850, 872, 880, 0, DOWN, False)
            d = big_candle(s, x0 + 340, 56, 865, 872, 980, 990, 0, DOWN, False)
            rg = ring(s, x0 + 230, 745, 20, RED); s.pop(rg, t + 0.9, 0.35, 0.3)
            lab, col = L("WICK THROUGH, CLOSES BACK", "ไส้ทะลุ แล้วปิดกลับ"), RED
        s.fade(b, t + 0.7, 0.3); s.fade(d, t + 1.1, 0.3)
        hh = s.label(x0 + 230, 630, "RUN" if run else "SWEEP", 36, col, 0, 800, 0.1); s.fade(hh, t + 0.1)
        lb = s.label(x0 + 230, 1110, lab, 22, col, 0, 800, 0.04); s.fade(lb, t + 1.3)
        cue(t + 0.7, "bell_C5" if run else "whoosh-short_1", -22)
    captions(s, [(K("run") - 0.1, L("RUN: CLOSES THROUGH, KEEPS GOING", "RUN: ปิดทะลุ แล้ววิ่งต่อ"), GREEN), (K("sweep") - 0.1, L("SWEEP: WICK THROUGH, SNAPS BACK", "SWEEP: ไส้ทะลุ แล้วเด้งกลับ"), RED)], c, 1352 + 40)

    # 5  a sweep is a warning: sweep -> CHoCH -> FVG / OB -> pullback entry
    o, c = K("warn") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s, 3)
    C = path_candles([(0, 72), (3, 60), (5, 66), (8, 54), (10, 60), (12, 54.2)], seed=31, noise=0.7, wick=1.1)
    C += [(54.2, 55.2, 48.5, 55.6), (55.6, 59.5, 55.2, 59.2), (59.2, 63.5, 58.6, 63.2), (63.2, 64, 60.4, 60.8), (60.8, 61.4, 57.6, 58.9), (58.9, 66, 58.6, 65.6), (65.6, 70, 65.2, 69.6)]
    ch = Chart(C, 22, 70, 960, 600, 1180, 44, 74, 0.62)
    connect(C)
    sw = 13; i_f = fvg_index(C, sw)
    rid = candles_clip(s, ch)
    t1, t2, t3 = K("steps"), FW("steps", "fair", "fair"), FW("steps", "pullback", "pullback")
    reveal(rid, ch, [(o + 0.2, 12), (K("warn") + 0.6, 12), (K("warn") + 1.2, 13), (t1, 13), (t1 + 1.0, 15), (t2 + 0.6, 15), (t2 + 2.2, 19)], o)
    ll = hline(s, ch, 54, 8, 14, RED, 3); s.fade(ll, o + 0.3, 0.3)
    p1 = s.pill(ch.x(13), ch.y(48.5) + 50, L("1  SWEEP", "1  SWEEP"), RED, "#fff", 22); s.pop(p1, K("warn") + 1.3, 0.35, 0.5)
    lh = hline(s, ch, 60, 10, 16, GOLD, 3); s.fade(lh, t1 - 0.2, 0.3)
    p2 = s.pill(ch.x(13.5), ch.y(60) - 40, L("2  CHoCH", "2  CHoCH"), GOLD, "#0b0b0b", 22); s.pop(p2, t1 + 1.0, 0.35, 0.5)
    if i_f is not None:
        fv = rbox(s, ch.x(i_f) - 12, ch.y(C[i_f + 2][2]), ch.x(21), ch.y(C[i_f][1]), GREEN, 0.2, 0.8, 2); s.fade(fv, t2 + 0.1, 0.35)
        p3 = s.pill(ch.x(19), ch.y(C[i_f][1]) + 46, L("3  FVG / OB", "3  FVG / OB"), GREEN, "#0b0b0b", 22); s.pop(p3, t2 + 0.2, 0.35, 0.5)
    p4 = s.pill(ch.x(17), ch.y(70) - 30, L("4  PULLBACK ENTRY", "4  เข้าตอน PULLBACK"), WHITE, "#0b0b0b", 22); s.pop(p4, min(t3, t2 + 1.8), 0.35, 0.5)
    wn = s.pill(540, 520, L("A SWEEP IS A WARNING, NOT AN ENTRY", "SWEEP = สัญญาณเตือน ยังไม่ใช่จุดเข้า"), "#2a1d0e", GOLD, 26, 0, False); s.pop(wn, o + 0.3, 0.4, 0.5)
    cue(K("warn") + 1.3, "bell_G4", -22); cue(t1 + 1.0, "bell_E5", -22); cue(t2 + 0.2, "bell_C5", -22); cue(min(t3, t2 + 1.8), "bell_A4", -20)
    captions(s, [(o + 0.1, L("DON'T ENTER ON THE SWEEP", "อย่าเข้าตรง SWEEP"), RED), (K("steps") - 0.1, L("CHoCH  ·  FVG / OB  ·  PULLBACK", "CHoCH  ·  FVG / OB  ·  PULLBACK"), GREEN)], c, 1352 + 40)

    # 6  gold example (long)
    o, c = K("ex") - 0.1, K("save") - 0.1
    s = S(o, c)
    tag(s, 3)
    hp = s.pill(540, 450, L("GOLD  ·  EDUCATIONAL EXAMPLE", "ทองคำ  ·  ตัวอย่างเพื่อการศึกษา"), WHITE, "#0b0b0b", 26); s.pop(hp, o + 0.2, 0.4, 0.5)
    C = path_candles([(0, 3858), (2, 3870), (5, 3838), (7, 3846), (10, 3810), (12, 3830), (15, 3810.3)], seed=33, noise=1.4, wick=2.0)
    C += [(3811, 3812, 3802, 3813), (3813, 3826, 3812, 3825), (3825, 3836, 3824, 3835), (3835, 3837, 3820, 3822), (3822, 3824, 3816.5, 3819), (3819, 3838, 3818, 3837), (3837, 3852, 3836, 3850), (3850, 3864, 3848, 3862)]
    connect(C)
    ch = Chart(C, 26, 70, 880, 560, 1200, 3796, 3876, 0.62)
    rid = candles_clip(s, ch)
    t_w = FW("ex", "wicked", "ไส้"); t_c = K("ex2"); t_b = FW("ex2", "bought", "ซื้อ")
    reveal(rid, ch, [(o + 0.2, 15), (t_w - 0.2, 15), (t_w + 0.6, 16), (t_c, 16), (t_c + 1.2, 18), (t_b - 0.4, 18), (t_b + 0.6, 20), (t_b + 4.0, 20), (t_b + 6.0, 23)], o)
    eq = hline(s, ch, 3810, 9, 17, RED, 3); s.fade(eq, o + 0.5, 0.3)
    et = s.label(ch.x(9), ch.y(3810) + 30, L("EQUAL LOWS 3,810", "EQUAL LOW 3,810"), 20, RED, 0, 800, 0.04, "start"); s.fade(et, o + 0.6)
    rg = ring(s, ch.x(16), ch.y(3802), 18, RED); s.pop(rg, t_w + 0.6, 0.35, 0.3)
    swt = s.label(ch.x(16), ch.y(3802) + 40, "3,802", 20, RED, 0, 800, 0.04); s.fade(swt, t_w + 0.7)
    lh = hline(s, ch, 3830, 12, 19, GOLD, 3); s.fade(lh, t_c - 0.2, 0.3)
    cp = s.pill(ch.x(15), ch.y(3830) - 36, "CHoCH", GOLD, "#0b0b0b", 22); s.pop(cp, t_c + 1.0, 0.35, 0.5); cue(t_c + 1.0, "bell_E5", -22)
    bl = hline(s, ch, 3870, 2, 25, LBLUE, 3); s.fade(bl, FW("ex2", "target", "เป้า"), 0.3)
    bt = s.label(990, ch.y(3870) - 10, "BSL 3,870", 22, LBLUE, 0, 800, 0.04, "end"); s.fade(bt, FW("ex2", "target", "เป้า") + 0.1)
    tp, slb = pos_box(s, ch.x(20), 990, ch.y(3818), ch.y(3870), ch.y(3800), t_b + 0.2)
    e = s.label(990, ch.y(3818) - 8, "BUY 3,818", 22, WHITE, 0, 800, 0.04, "end"); s.fade(e, t_b + 0.3)
    sl_ = s.label(990, ch.y(3800) + 28, "SL 3,800", 22, RED, 0, 800, 0.04, "end"); s.fade(sl_, FW("ex2", "stop", "stop") + 0.1)
    rr = s.pill(ch.x(13), ch.y(3856), "1 : 3", GREEN, "#0b0b0b", 26); s.pop(rr, FW("ex2", "about", "ประมาณ"), 0.35, 0.5)
    cue(t_b + 0.2, "bell_C5", -22)
    s.label(540, 1260, L("* ILLUSTRATION, NOT A REAL TRADE", "* ภาพตัวอย่าง ไม่ใช่เทรดจริง"), 20, GREY, 1, 600, 0.06)
    captions(s, [(o + 0.1, L("SWEEP OF THE EQUAL LOWS", "SWEEP EQUAL LOW"), RED), (t_c - 0.1, L("CHoCH, THEN BUY THE PULLBACK", "CHoCH แล้วซื้อตอนย่อ"), GREEN)], c, 1352 + 40)

    # 7  save this
    o, c = K("save") - 0.1, K("quiz") - 0.1
    s = S(o, c)
    tag(s, 3)
    s.label(540, 450, L("SAVE THIS", "เซฟไว้"), 64, WHITE, 1, 800, 0.06)
    s.label(540, 530, "LIQUIDITY SWEEP  ·  3 RULES" if not TH() else "LIQUIDITY SWEEP  ·  3 กฎ", 28, GOLD, 1, 700, 0.12)
    rows(s, [("LIQUIDITY: ABOVE HIGHS, BELOW LOWS", "LIQUIDITY: เหนือ HIGH และใต้ LOW", WHITE), ("WICK THROUGH + CLOSE BACK = SWEEP", "ไส้ทะลุ + ปิดกลับเข้ามา = SWEEP", WHITE),
             ("WAIT FOR THE CHoCH, THEN THE PULLBACK", "รอ CHoCH แล้วเข้าตอน PULLBACK", GOLD)], [K("s1"), K("s2"), K("s3")], y0=690, dy=150, size=28)
    sc = s.label(540, 1200, L("SCREENSHOT IT", "แคปเก็บไว้"), 26, GREY, 0, 700, 0.2); s.fade(sc, K("s3") + 1.0, 0.4)

    # 8  think along: support tested 3 times, stronger or weaker? (answer: weaker, ep 4)
    o, c = K("quiz") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s, 3)
    hd = s.label(540, 450, L("THINK ALONG", "คิดตาม"), 64, GOLD, 0, 800, 0.06); s.pop(hd, o + 0.15, 0.4, 0.6)
    C = path_candles([(0, 70), (3, 52), (6, 64), (9, 52.3), (12, 61), (15, 52.2), (17, 57)], seed=41, noise=0.7, wick=1.1)
    ch = Chart(C, 19, 70, 960, 600, 1120, 46, 74, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.2, 1), (K("q") + 0.2, 1), (K("q") + 3.0, 17)], o)
    sp = hline(s, ch, 52, 1, 18, GREEN, 4); s.fade(sp, K("q") + 0.2, 0.3)
    stt = s.label(ch.x(18), ch.y(52) + 34, "SUPPORT", 22, GREEN, 0, 800, 0.08, "end"); s.fade(stt, K("q") + 0.3)
    for k, i in enumerate((3, 9, 15)):
        tt = K("q") + 0.2 + 2.8 * i / 17
        r = ring(s, ch.x(i), ch.y(52), 20, WHITE); s.pop(r, tt, 0.3, 0.3)
        n = s.label(ch.x(i), ch.y(52) + 62, str(k + 1), 30, GOLD, 0, 800, 0); s.fade(n, tt + 0.05)
        cue(tt, "bell_C5", -26)
    q = s.label(540, 1160, "?", 90, GOLD, 0, 800, 0); s.pop(q, K("ask") + 0.1, 0.4, 0.5)
    for txt, x, key in ((L("STRONGER", "แข็งแรงขึ้น"), 300, FW("ask", "stronger", "แข็งแรง")), (L("WEAKER", "อ่อนแอลง"), 780, FW("ask", "weaker", "อ่อนแอ"))):
        p = s.pill(x, 1230, txt, "#1b1e23", WHITE, 38, 0, False); s.pop(p, key, 0.35, 0.5); cue(key, "bell_C5", -24)
    o_ = s.label(540, 1236, L("OR", "หรือ"), 30, GREY, 0, 800, 0.1); s.fade(o_, FW("ask", "weaker", "อ่อนแอ") - 0.2)
    cm = s.label(540, 1320, L("COMMENT YOUR ANSWER  ·  ANSWER IN EP 4", "ตอบในคอมเมนต์  ·  เฉลยตอนหน้า"), 26, GOLD, 0, 800, 0.08); s.fade(cm, K("ans") + 0.1, 0.4)
    cue(K("ans") + 0.1, "swell_1", -24)
    outro(K("order") - 0.05)


# ======================================================================================================== 4  support & resistance
def FWn(key, en, th, n=1, span=90):
    """like FW, but the n-th word at/after mark `key` that contains `en` / `th`"""
    sub = (th if TH() else en).lower()
    i0 = G["marks"][key]; ws = G["words"]; k = 0; i = i0
    while i < min(len(ws), i0 + span):
        acc = ""
        for j in range(i, min(len(ws), i + 6)):
            acc += ws[j]["text"].strip().lower()
            if sub in acc:
                k += 1
                if k == n: return W(j if sub in ws[j]["text"].lower() else i)
                i = j
                break
        i += 1
    print("FWn fallback", key, sub, n)
    return FW(key, en, th)


def ep4():
    # 1  the answer to ep 3's quiz: support tested 3 times gets weaker
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    tag(s, 4)
    s.label(540, 450, L("LAST EPISODE'S QUESTION", "คำถามตอนที่แล้ว"), 44, WHITE, 1, 800, 0.04)
    C = path_candles([(0, 70), (3, 52), (6, 64), (9, 52.3), (12, 61), (15, 52.2), (17, 57)], seed=41, noise=0.7, wick=1.1)
    ch = Chart(C, 19, 70, 960, 600, 1120, 46, 74, 0.62)
    rid = candles_clip(s, ch)
    t_s = FW("hook", "support", "แนวรับ")
    reveal(rid, ch, [(0.2, 1), (t_s, 1), (t_s + 2.6, 17)], 0)
    sp = hline(s, ch, 52, 1, 18, GREEN, 4); s.fade(sp, t_s, 0.3)
    stt = s.label(ch.x(18), ch.y(52) + 34, "SUPPORT", 22, GREEN, 0, 800, 0.08, "end"); s.fade(stt, t_s + 0.1)
    for k, i in enumerate((3, 9, 15)):
        tt = t_s + 2.6 * i / 17
        r = ring(s, ch.x(i), ch.y(52), 20, WHITE); s.pop(r, tt, 0.3, 0.3)
        n = s.label(ch.x(i), ch.y(52) + 62, str(k + 1), 30, GOLD, 0, 800, 0); s.fade(n, tt + 0.05)
        cue(tt, "bell_C5", -26)
    t_st, t_wk = FW("hook", "stronger", "แข็งแรง"), FW("hook", "weaker", "อ่อนแอ")
    b1 = s.pill(300, 1240, L("STRONGER", "แข็งแรงขึ้น"), "#1b1e23", WHITE, 38, 0, False); s.pop(b1, t_st, 0.35, 0.5)
    b2 = s.pill(780, 1240, L("WEAKER", "อ่อนแอลง"), "#1b1e23", WHITE, 38, 0, False); s.pop(b2, t_wk, 0.35, 0.5)
    out(b1, K("answer") + 0.3, 0.3, 0.25)
    b3 = s.pill(780, 1240, L("WEAKER", "อ่อนแอลง"), GREEN, "#0b0b0b", 38); s.pop(b3, K("answer") + 0.4, 0.4, 0.5)
    ck = check(s, 950, 1240, 22, GREEN, 7); s.draw(ck, K("answer") + 0.7, 0.3); cue(K("answer") + 0.4, "bell_A4", -18)
    t_sl = FW("answer", "stop", "stop")
    for k, i in enumerate(stop_chips(s, [ch.x(i) for i in (2, 5, 8, 11, 14, 17)], ch.y(52) + 118)):
        s.fade(i, t_sl + 0.08 * k, 0.25)
    captions(s, [(0.1, L("STRONGER OR WEAKER?", "แข็งแรงขึ้น หรือ อ่อนแอลง?"), WHITE), (K("answer") - 0.1, L("ANSWER: WEAKER", "คำตอบ: อ่อนแอลง"), GREEN),
                 (FW("answer", "every", "ทุกครั้ง") - 0.1, L("EVERY TOUCH USES UP THE BUYERS", "ทุกครั้งที่แตะ แรงซื้อถูกใช้ไป"), GOLD)], c, 1352 + 40)

    # 2  support = floor, resistance = ceiling; zones, not lines
    o, c = K("what") - 0.1, K("touch") - 0.1
    s = S(o, c)
    tag(s, 4)
    hd = s.label(540, 450, "SUPPORT & RESISTANCE", 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = path_candles([(0, 60), (3, 70), (6, 53), (9, 69.2), (12, 51.4), (15, 70.4), (18, 52.6), (20, 60)], seed=51, noise=0.7, wick=1.5)
    ch = Chart(C, 22, 70, 960, 620, 1180, 44, 78, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.2, -1), (o + 1.6, 20)], o)
    t_r = FW("what", "resistance", "resistance")
    l1 = hline(s, ch, 52.6, 0, 21, GREEN, 3, ""); s.fade(l1, K("what") + 0.3, 0.3)
    l2 = hline(s, ch, 69.2, 0, 21, RED, 3, ""); s.fade(l2, t_r + 0.1, 0.3)
    a = s.label(ch.x(21), ch.y(52.6) + 34, L("SUPPORT  ·  FLOOR", "SUPPORT  ·  พื้น"), 22, GREEN, 0, 800, 0.06, "end"); s.fade(a, K("what") + 0.4)
    b = s.label(ch.x(21), ch.y(70.6) - 14, L("RESISTANCE  ·  CEILING", "RESISTANCE  ·  เพดาน"), 22, RED, 0, 800, 0.06, "end"); s.fade(b, t_r + 0.2)
    t_z = K("zone")
    out(l1, t_z + 0.3, 0.3); out(l2, t_z + 0.3, 0.3)
    z1 = rbox(s, ch.x(0) - 12, ch.y(54.2), ch.x(21), ch.y(51.2), GREEN, 0.2, 0.8, 2); s.fade(z1, t_z + 0.4, 0.4)
    z2 = rbox(s, ch.x(0) - 12, ch.y(70.6), ch.x(21), ch.y(67.8), RED, 0.2, 0.8, 2); s.fade(z2, t_z + 0.4, 0.4)
    t_p = FW("zone", "poked", "ทะลุ")
    for i, p, col in ((15, 70.4, RED), (12, 51.4, GREEN)):
        r = ring(s, ch.x(i), ch.y(p), 18, col); s.pop(r, t_z + 0.1, 0.35, 0.3)
    zp = s.pill(540, 1250, L("A ZONE, NOT A LINE", "โซน ไม่ใช่เส้น"), GOLD, "#0b0b0b", 30); s.pop(zp, t_z + 0.6, 0.35, 0.5)
    cue(K("what") + 0.3, "bell_C5", -24); cue(t_r + 0.1, "bell_C5", -24); cue(t_z + 0.4, "swell_1", -24)
    captions(s, [(o + 0.1, L("SUPPORT: BUYERS STEPPED IN", "SUPPORT: เคยมีแรงซื้อ"), GREEN), (t_r - 0.1, L("RESISTANCE: SELLERS STEPPED IN", "RESISTANCE: เคยมีแรงขาย"), RED),
                 (t_z - 0.1, L("FROM THE WICKS TO THE BODIES", "จากไส้ ถึงเนื้อเทียน"), GOLD), (t_p - 0.3, L("A LINE GETS POKED THROUGH", "เส้นเดียว โดนไส้ทะลุตลอด"), WHITE)], c, 1352 + 40)

    # 3  2-3 touches = key level; the more it is tested, the more likely it breaks
    o, c = K("touch") - 0.1, K("wait") - 0.1
    s = S(o, c)
    tag(s, 4)
    hd = s.label(540, 450, L("KEY LEVEL", "KEY LEVEL"), 56, WHITE, 0, 800, 0.06); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = path_candles([(0, 52), (3, 70), (6, 58), (9, 69.6), (12, 60), (15, 70), (17, 63)], seed=61, noise=0.7, wick=1.1)
    C += [(63, 67, 62.5, 66.6), (66.6, 75.5, 66.2, 75), (75, 79, 74.5, 78.4)]
    ch = Chart(C, 22, 70, 960, 600, 1180, 48, 82, 0.62)
    rid = candles_clip(s, ch)
    t1, t2, tb = K("touch"), K("touch2"), FW("touch2", "breaks", "ทะลุ")
    reveal(rid, ch, [(o + 0.1, 1), (t1 + 0.1, 1), (t1 + 2.3, 17), (tb - 0.6, 17), (tb + 0.5, 20)], o)
    zr = rbox(s, ch.x(0) - 12, ch.y(70.2), ch.x(21), ch.y(68.4), RED, 0.2, 0.8, 2); s.fade(zr, t1, 0.35)
    for k, i in enumerate((3, 9, 15)):
        tt = t1 + 0.1 + 2.2 * i / 17
        r = ring(s, ch.x(i), ch.y(C[i][1]), 20, WHITE); s.pop(r, tt, 0.3, 0.3)
        n = s.label(ch.x(i), ch.y(70.2) - 46, str(k + 1), 30, GOLD, 0, 800, 0); s.fade(n, tt + 0.05)
        cue(tt, "bell_C5", -26)
    ob = s.pill(540, 1250, L("OBVIOUS TO EVERYONE", "ใครๆ ก็เห็น"), "#1b1e23", WHITE, 28, 0, False); s.pop(ob, t2 + 0.2, 0.35, 0.5)
    out(ob, tb - 0.3, 0.25)
    br = s.pill(540, 1250, L("MORE TESTS = MORE LIKELY TO BREAK", "ยิ่งทดสอบบ่อย ยิ่งมีโอกาสทะลุ"), GOLD, "#0b0b0b", 26); s.pop(br, tb - 0.1, 0.35, 0.5)
    rb = ring(s, ch.x(19), ch.y(75), 22, GOLD); s.pop(rb, tb + 0.4, 0.35, 0.3)
    cue(tb + 0.2, "whoosh-short_1", -22)
    captions(s, [(o + 0.1, L("2-3 TOUCHES = KEY LEVEL", "แตะ 2-3 ครั้ง = KEY LEVEL"), WHITE), (t2 - 0.1, L("THE MORE TESTS, THE WEAKER", "ยิ่งทดสอบ ยิ่งอ่อนแอ"), GOLD)], c, 1352 + 40)

    # 4  at the zone: don't rush; wait for a reaction + a close through the last swing (CHoCH)
    o, c = K("wait") - 0.1, K("flip") - 0.1
    s = S(o, c)
    tag(s, 4)
    C = path_candles([(0, 76), (3, 68), (5, 72), (8, 62), (10, 66), (13, 53.2)], seed=71, noise=0.7, wick=1.1)
    C += [(54, 58.2, 53.6, 57.8), (57.8, 60.2, 57, 59.4), (59.4, 60, 57.8, 58.3), (58.3, 67.4, 58, 67), (67, 70, 66.4, 69.4)]
    ch = Chart(C, 21, 70, 960, 600, 1180, 48, 80, 0.62)
    rid = candles_clip(s, ch)
    t_r, t_c = FW("wait2", "reaction", "เด้ง"), FW("wait2", "close", "ปิด")
    reveal(rid, ch, [(o + 0.2, 8), (K("wait") + 0.4, 8), (K("wait") + 1.4, 13), (t_r - 0.1, 13), (t_r + 0.6, 15), (t_c - 0.1, 15), (t_c + 0.9, 18)], o)
    zs = rbox(s, ch.x(0) - 12, ch.y(55.4), ch.x(20), ch.y(52.6), GREEN, 0.2, 0.8, 2); s.fade(zs, o + 0.3, 0.35)
    zt = s.label(ch.x(20), ch.y(52.6) + 32, "SUPPORT ZONE", 22, GREEN, 0, 800, 0.06, "end"); s.fade(zt, o + 0.4)
    dr = s.pill(540, 520, L("DON'T RUSH IN", "อย่าเพิ่งรีบเข้า"), "#2a0e12", RED, 30, 0, False); s.pop(dr, K("wait") + 0.9, 0.35, 0.5)
    rg = ring(s, ch.x(14), ch.y(57.8), 22, WHITE); s.pop(rg, t_r + 0.5, 0.35, 0.3)
    p1 = s.pill(ch.x(14), ch.y(52.6) + 84, L("1  REACTION", "1  เด้งจากโซน"), WHITE, "#0b0b0b", 22); s.pop(p1, t_r + 0.5, 0.35, 0.5)
    lh = hline(s, ch, 66, 10, 19, GOLD, 3); s.fade(lh, t_c - 0.2, 0.3)
    lt = s.label(ch.x(10), ch.y(66) - 14, L("LAST SWING", "SWING ล่าสุด"), 20, GOLD, 0, 800, 0.06, "start"); s.fade(lt, t_c - 0.1)
    p2 = s.pill(ch.x(17), ch.y(70) - 40, L("2  CLOSE THROUGH = CHoCH", "2  ปิดทะลุ = CHoCH"), GOLD, "#0b0b0b", 22); s.pop(p2, t_c + 0.9, 0.35, 0.5)
    cue(t_r + 0.5, "bell_C5", -22); cue(t_c + 0.9, "bell_E5", -22)
    captions(s, [(o + 0.1, L("PRICE REACHES THE ZONE", "ราคาถึงโซน"), WHITE), (K("wait2") - 0.1, L("WAIT: REACTION + CHoCH", "รอ: เด้ง + CHoCH"), GOLD)], c, 1352 + 40)

    # 5  role reversal: a broken level flips; enter on the retest
    o, c = K("flip") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s, 4)
    hd = s.label(540, 450, L("THE LEVEL FLIPS", "แนวสลับบทบาท"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    t_a = K("flip2"); t_b = FWn("flip2", "old", "รับเก่า", 2 if not TH() else 1); t_rt = FW("flip2", "retest", "retest"); t_bo = FW("flip2", "breakout", "breakout")
    for x0, up, t in ((60, True, K("flip") + 0.3), (560, False, t_b)):
        pn = panel(s, x0, 555, 460, 650); s.fade(pn, t - 0.1, 0.3)
        f = (lambda y: y) if up else (lambda y: 1760 - y)
        zb = rbox(s, x0 + 20, f(865), x0 + 440, f(895), GOLD, 0.22, 0.8, 2); s.fade(zb, t, 0.3)
        pts = [(x0 + 30, f(1120)), (x0 + 100, f(895)), (x0 + 150, f(1000)), (x0 + 210, f(893)), (x0 + 260, f(760)), (x0 + 300, f(720)), (x0 + 345, f(872)), (x0 + 430, f(680))]
        zig(s, pts, t + 0.1, 1.6)
        hh = s.label(x0 + 230, 605, L("RESISTANCE → SUPPORT", "RESISTANCE → SUPPORT") if up else L("SUPPORT → RESISTANCE", "SUPPORT → RESISTANCE"), 24, GREEN if up else RED, 0, 800, 0.04)
        s.fade(hh, t + 0.1)
        rr = ring(s, x0 + 345, f(872), 22, GREEN if up else RED); s.pop(rr, t_rt, 0.35, 0.3)
        et = s.label(x0 + 345, f(872) + (70 if up else -50), L("ENTRY", "จุดเข้า"), 22, GREEN if up else RED, 0, 800, 0.08); s.fade(et, t_rt + 0.1)
        bx = xmark(s, x0 + 235, f(826), 16, RED, 6); s.draw(bx, t_bo + 0.1, 0.3)
        cue(t, "whoosh-short_1", -22)
    ep_ = s.pill(540, 1260, L("ENTER ON THE RETEST", "เข้าตอน RETEST"), GOLD, "#0b0b0b", 30); s.pop(ep_, t_rt, 0.35, 0.5); cue(t_rt, "bell_E5", -22)
    captions(s, [(o + 0.1, L("A BROKEN LEVEL FLIPS", "แนวที่ถูกทะลุ จะสลับบทบาท"), WHITE), (t_rt - 0.2, L("RETEST, NOT THE BREAKOUT CANDLE", "RETEST ไม่ใช่ไล่แท่ง BREAKOUT"), GOLD)], c, 1352 + 40)

    # 6  gold example: 3 tests, breakout, retest of the zone, long
    o, c = K("ex") - 0.1, K("save") - 0.1
    s = S(o, c)
    tag(s, 4)
    hp = s.pill(540, 450, L("GOLD  ·  EDUCATIONAL EXAMPLE", "ทองคำ  ·  ตัวอย่างเพื่อการศึกษา"), WHITE, "#0b0b0b", 26); s.pop(hp, o + 0.2, 0.4, 0.5)
    C = path_candles([(0, 3878), (3, 3920), (6, 3898), (9, 3919.6), (12, 3902), (15, 3920), (17, 3909)], seed=81, noise=1.4, wick=2.0)
    C += [(3909, 3914, 3907, 3913), (3913, 3941, 3911, 3939), (3939, 3945, 3934, 3936), (3936, 3937, 3926, 3928), (3928, 3929, 3917.5, 3924),
          (3924, 3936, 3922, 3934), (3934, 3946, 3932, 3944), (3944, 3954, 3941, 3951), (3951, 3960.5, 3949, 3958)]
    ch = Chart(C, 29, 70, 880, 560, 1200, 3866, 3972, 0.62)
    rid = candles_clip(s, ch)
    t_t, t_br, t_rt = FW("ex", "tested", "ทดสอบ"), FW("ex", "broke", "ทะลุ"), FW("ex", "retest", "retest")
    t_b, t_sl, t_tp, t_ab = FW("ex2", "entry", "จุดเข้า"), FW("ex2", "stop", "stop"), FW("ex2", "target", "เป้า"), FW("ex2", "around", "ประมาณ")
    reveal(rid, ch, [(o + 0.2, 17), (t_br - 0.2, 17), (t_br + 0.6, 19), (t_rt - 1.0, 19), (t_rt + 0.4, 22), (K("ex2") + 0.2, 22), (K("ex2") + 0.8, 23),
                     (t_tp - 0.6, 23), (t_tp + 1.6, 27)], o)
    zr = rbox(s, ch.x(0) - 10, ch.y(3920.6), ch.x(27), ch.y(3916.4), GOLD, 0.2, 0.8, 2); s.fade(zr, o + 0.4, 0.35)
    zt = s.label(ch.x(0) - 10, ch.y(3920.6) - 32, L("RESISTANCE", "RESISTANCE"), 20, GOLD, 0, 800, 0.04, "start"); s.fade(zt, o + 0.5)
    for k, i in enumerate((3, 9, 15)):
        r = ring(s, ch.x(i), ch.y(C[i][1]), 18, WHITE); s.pop(r, t_t + 0.25 * k, 0.3, 0.3)
    rb = ring(s, ch.x(19), ch.y(3939), 20, GOLD); s.pop(rb, t_br + 0.6, 0.35, 0.3)
    rt = ring(s, ch.x(22), ch.y(3917.5), 20, GREEN); s.pop(rt, t_rt + 0.4, 0.35, 0.3)
    fl = s.pill(ch.x(15), ch.y(3888), L("RESISTANCE → SUPPORT", "RESISTANCE → SUPPORT"), GREEN, "#0b0b0b", 20); s.pop(fl, t_rt + 0.5, 0.35, 0.5)
    cue(t_br + 0.4, "whoosh-short_1", -22); cue(t_rt + 0.5, "bell_E5", -22)
    nl = hline(s, ch, 3960, 2, 28, LBLUE, 3); s.fade(nl, t_tp, 0.3)
    nt = s.label(990, ch.y(3960) - 12, L("TARGET: NEXT RESISTANCE", "เป้า: RESISTANCE ถัดไป"), 20, LBLUE, 0, 800, 0.04, "end"); s.fade(nt, t_tp + 0.1)
    tp, slb = pos_box(s, ch.x(23), 990, ch.y(3924), ch.y(3960), ch.y(3912), t_b + 0.2)
    e = s.label(990, ch.y(3924) + 28, L("ENTRY IDEA: THE RETEST", "ไอเดียจุดเข้า: RETEST"), 20, WHITE, 0, 800, 0.04, "end"); s.fade(e, t_b + 0.3)
    sl_ = s.label(990, ch.y(3912) + 26, L("STOP BELOW THE ZONE", "STOP ใต้โซน"), 20, RED, 0, 800, 0.04, "end"); s.fade(sl_, t_sl + 0.1)
    rr = s.pill(ch.x(8), ch.y(3948), "1 : 3", GREEN, "#0b0b0b", 26); s.pop(rr, t_ab, 0.35, 0.5)
    cue(t_b + 0.2, "bell_C5", -22)
    s.label(540, 1260, L("* ILLUSTRATION, NOT A REAL TRADE", "* ภาพตัวอย่าง ไม่ใช่เทรดจริง"), 20, GREY, 1, 600, 0.06)
    captions(s, [(o + 0.1, L("3 TESTS, THEN THE BREAKOUT", "ทดสอบ 3 ครั้ง แล้ว BREAKOUT"), GOLD), (t_rt - 0.2, L("THE RETEST IS THE ENTRY IDEA", "จุด RETEST คือไอเดียจุดเข้า"), GREEN)], c, 1352 + 40)

    # 7  save this
    o, c = K("save") - 0.1, K("quiz") - 0.1
    s = S(o, c)
    tag(s, 4)
    s.label(540, 450, L("SAVE THIS", "เซฟไว้"), 64, WHITE, 1, 800, 0.06)
    s.label(540, 530, "SUPPORT & RESISTANCE  ·  3 RULES" if not TH() else "SUPPORT & RESISTANCE  ·  3 กฎ", 28, GOLD, 1, 700, 0.12)
    rows(s, [("ZONES, NOT LINES", "เป็นโซน ไม่ใช่เส้น", WHITE), ("MORE TOUCHES = WEAKER LEVEL", "ยิ่งแตะบ่อย = ยิ่งอ่อนแอ", WHITE),
             ("A BROKEN LEVEL FLIPS: TRADE THE RETEST", "แนวที่ถูกทะลุจะสลับ: เทรดตอน RETEST", GOLD)], [K("s1"), K("s2"), K("s3")], y0=690, dy=150, size=28)
    sc = s.label(540, 1200, L("SCREENSHOT IT", "แคปเก็บไว้"), 26, GREY, 0, 700, 0.2); s.fade(sc, K("s3") + 1.0, 0.4)

    # 8  think along: fast departure vs slow departure (answer in ep 5: A, the fast one)
    o, c = K("quiz") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s, 4)
    hd = s.label(540, 450, L("THINK ALONG", "คิดตาม"), 64, GOLD, 0, 800, 0.06); s.pop(hd, o + 0.15, 0.4, 0.6)
    t_A, t_B = FWn("q", "zone", "โซน", 1), FWn("q", "zone", "โซน", 2)
    for x0, name, t, fast in ((60, "A", t_A, True), (560, "B", t_B, False)):
        pn = panel(s, x0, 560, 460, 560); s.fade(pn, t - 0.1, 0.3)
        zb = rbox(s, x0 + 20, 1000, x0 + 440, 1060, GOLD, 0.2, 0.8, 2); s.fade(zb, t, 0.3)
        nm = s.label(x0 + 60, 640, L("ZONE ", "โซน ") + name, 30, GOLD, 0, 800, 0.06, "start"); s.fade(nm, t)
        k = 0
        for cx in (x0 + 70, x0 + 115, x0 + 160):                      # the base inside the zone
            yo, yc = (1044, 1016) if k % 2 else (1016, 1044)
            bc = big_candle(s, cx, 30, 1006, yo, yc, 1054, 0, UP if k % 2 else DOWN, False); s.fade(bc, t + 0.1 + 0.12 * k, 0.2); k += 1
        if fast:
            moves = [(225, 1030, 900), (290, 900, 790), (355, 790, 690)]
            for j, (dx, yo, yc) in enumerate(moves):
                bc = big_candle(s, x0 + dx, 52, yc - 8, yo, yc, yo + 6, 0, UP, False); s.fade(bc, t + 0.6 + 0.25 * j, 0.25)
        else:
            y = 1026
            for j in range(6):
                dx = 215 + 38 * j; yo = y; yc = y - 30 if j % 2 == 0 else y - 6; yc2 = yc if j % 2 == 0 else y + 10
                up = j % 3 != 2
                yo_, yc_ = (y, y - 34) if up else (y - 20, y - 4)
                bc = big_candle(s, x0 + dx, 26, min(yo_, yc_) - 12, yo_, yc_, max(yo_, yc_) + 12, 0, UP if up else DOWN, False); s.fade(bc, t + 0.6 + 0.18 * j, 0.2)
                y = yc_ if up else yc_
        cue(t, "whoosh-short_1", -24)
    q = s.label(540, 1180, "?", 70, GOLD, 0, 800, 0); s.pop(q, K("ask") + 0.1, 0.4, 0.5)
    for txt, x, dt in (("A", 330, 0.3), ("B", 750, 0.7)):
        p = s.pill(x, 1240, L("ZONE ", "โซน ") + txt, "#1b1e23", WHITE, 36, 0, False); s.pop(p, K("ask") + dt, 0.35, 0.5); cue(K("ask") + dt, "bell_C5", -24)
    o_ = s.label(540, 1252, L("OR", "หรือ"), 30, GREY, 0, 800, 0.1); s.fade(o_, K("ask") + 0.5)
    cm = s.label(540, 1330, L("COMMENT YOUR ANSWER  ·  ANSWER IN EP 5", "ตอบในคอมเมนต์  ·  เฉลยตอนหน้า"), 26, GOLD, 0, 800, 0.08); s.fade(cm, K("ans") + 0.1, 0.4)
    cue(K("ans") + 0.1, "swell_1", -24)
    outro(K("order") - 0.05)


# ======================================================================================================== 5  supply & demand
def dep_panels(s, t_A, t_B):
    """ep 4's quiz: zone A left with three big candles, zone B slowly with small ones; returns the panel x's"""
    for x0, name, t, fast in ((60, "A", t_A, True), (560, "B", t_B, False)):
        pn = panel(s, x0, 560, 460, 560); s.fade(pn, t - 0.1, 0.3)
        zb = rbox(s, x0 + 20, 1000, x0 + 440, 1060, GOLD, 0.2, 0.8, 2); s.fade(zb, t, 0.3)
        nm = s.label(x0 + 60, 640, L("ZONE ", "โซน ") + name, 30, GOLD, 0, 800, 0.06, "start"); s.fade(nm, t)
        for k, cx in enumerate((x0 + 70, x0 + 115, x0 + 160)):
            yo, yc = (1044, 1016) if k % 2 else (1016, 1044)
            bc = big_candle(s, cx, 30, 1006, yo, yc, 1054, 0, UP if k % 2 else DOWN, False); s.fade(bc, t + 0.1 + 0.12 * k, 0.2)
        if fast:
            for j, (dx, yo, yc) in enumerate([(225, 1030, 900), (290, 900, 790), (355, 790, 690)]):
                bc = big_candle(s, x0 + dx, 52, yc - 8, yo, yc, yo + 6, 0, UP, False); s.fade(bc, t + 0.6 + 0.25 * j, 0.25)
        else:
            y = 1026
            for j in range(6):
                up = j % 3 != 2
                yo_, yc_ = (y, y - 34) if up else (y - 20, y - 4)
                bc = big_candle(s, x0 + 215 + 38 * j, 26, min(yo_, yc_) - 12, yo_, yc_, max(yo_, yc_) + 12, 0, UP if up else DOWN, False)
                s.fade(bc, t + 0.6 + 0.18 * j, 0.2); y = yc_


def zone_of(C, idx, demand=True):
    """a zone around base candles idx: from the bodies to the furthest wick"""
    if demand:
        return max(max(C[i][0], C[i][3]) for i in idx), min(C[i][2] for i in idx)
    return min(min(C[i][0], C[i][3]) for i in idx), max(C[i][1] for i in idx)


def zone_hl(C, idx):
    """the base's full range: its high and its low"""
    return max(C[i][1] for i in idx), min(C[i][2] for i in idx)


def small_row(s, x0, y, n, t, dx=34):
    """a row of tiny candles (small traders); returns nothing"""
    for j in range(n):
        up = j % 2 == 0
        yo, yc = (y + 10, y - 10) if up else (y - 8, y + 8)
        bc = big_candle(s, x0 + dx * j, 18, y - 22, yo, yc, y + 22, 0, UP if up else DOWN, False); s.fade(bc, t + 0.06 * j, 0.2)


def ep5():
    # 1  the answer to ep 4's quiz: zone A, the fast one
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    tag(s, 5)
    s.label(540, 450, L("LAST EPISODE'S QUESTION", "คำถามตอนที่แล้ว"), 44, WHITE, 1, 800, 0.04)
    t_A, t_B = FWn("hook", "zone", "โซน", 1), FWn("hook", "zone", "โซน", 2)
    dep_panels(s, t_A, t_B)
    t_an = K("answer")
    pA = s.pill(290, 1240, L("ZONE A", "โซน A"), GREEN, "#0b0b0b", 38); s.pop(pA, t_an + 0.4, 0.4, 0.5)
    ck = check(s, 430, 1240, 22, GREEN, 7); s.draw(ck, t_an + 0.7, 0.3)
    hA = rbox(s, 60, 560, 520, 1120, GREEN, 0.0, 0.9, 4); s.fade(hA, t_an + 0.4, 0.3)
    t_f, t_sl = FW("answer", "fast", "เร็ว"), FW("answer", "slow", "ช้า")
    f1 = s.label(290, 1180, L("ORDERS LEFT UNFILLED", "ออเดอร์ยังค้างอยู่"), 24, GREEN, 0, 800, 0.06); s.fade(f1, t_f + 0.3)
    f2 = s.label(790, 1180, L("FILLED ON THE WAY OUT", "ถูกเติมไประหว่างทาง"), 24, GREY, 0, 800, 0.06); s.fade(f2, t_sl + 0.3)
    captions(s, [(0.1, L("WHICH ZONE IS STRONGER?", "โซนไหนแข็งแรงกว่า?"), WHITE), (t_an - 0.1, L("ANSWER: ZONE A", "คำตอบ: โซน A"), GREEN),
                 (t_f - 0.1, L("FAST MOVE = BIG ORDERS LEFT", "วิ่งออกเร็ว = ออเดอร์ใหญ่ค้างอยู่"), GOLD)], c, 1352 + 40)

    # 2  big players can't hide: they buy = big candles up = demand; they sell = supply; small candles = small traders
    o, c = K("what") - 0.1, K("draw") - 0.1
    s = S(o, c)
    tag(s, 5)
    hd = s.label(540, 450, "SUPPLY & DEMAND", 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = path_candles([(0, 64), (4, 52.4)], seed=95, noise=0.5, wick=0.9)
    C += [(52.4, 53.6, 51.2, 52.0), (52.0, 53.4, 51.6, 53.0),
          (53.0, 58.6, 52.8, 58.3), (58.3, 64.2, 58.0, 63.9), (63.9, 69.6, 63.5, 69.2),
          (69.2, 70.6, 68.6, 69.8), (69.8, 70.8, 69.0, 69.3),
          (69.3, 69.6, 63.8, 64.1), (64.1, 64.4, 58.6, 58.9), (58.9, 59.2, 53.8, 54.2),
          (54.2, 55.6, 53.6, 55.0), (55.0, 56.4, 54.6, 55.8)]
    ch = Chart(C, 18, 70, 960, 600, 1100, 46, 76, 0.62)
    rid = candles_clip(s, ch)
    t_b, t_dm, t_se, t_sp = FW("what2", "buy", "ซื้อ"), FW("what2", "demand", "demand"), FWn("what2", "sell", "ขาย", 1), FW("what2", "supply", "supply")
    reveal(rid, ch, [(o + 0.1, 4), (t_b - 0.3, 6), (t_b + 1.0, 9), (t_se - 0.3, 11), (t_se + 1.0, 14), (K("small") - 0.3, 16)], o)
    dh, dl = zone_hl(C, (5, 6))
    zd = rbox(s, ch.x(5) - 14, ch.y(dh), ch.x(17), ch.y(dl), GREEN, 0.22, 0.85, 2); s.fade(zd, t_dm, 0.4)
    ld = s.label(ch.x(17), ch.y(dl) + 32, L("DEMAND  ·  BIG PLAYERS BOUGHT", "DEMAND  ·  รายใหญ่ซื้อ"), 22, GREEN, 0, 800, 0.06, "end"); s.fade(ld, t_dm + 0.1)
    sh, sl = zone_hl(C, (10, 11))
    zs = rbox(s, ch.x(10) - 14, ch.y(sh), ch.x(17), ch.y(sl), RED, 0.22, 0.85, 2); s.fade(zs, t_sp, 0.4)
    ls_ = s.label(ch.x(17), ch.y(sh) - 14, L("SUPPLY  ·  BIG PLAYERS SOLD", "SUPPLY  ·  รายใหญ่ขาย"), 22, RED, 0, 800, 0.06, "end"); s.fade(ls_, t_sp + 0.1)
    t_sm = K("small")
    small_row(s, 380, 1220, 6, t_sm)
    xm = xmark(s, 465, 1220, 40, RED, 7); s.draw(xm, t_sm + 0.5, 0.3)
    st = s.label(540, 1300, L("SMALL CANDLES = SMALL TRADERS", "แท่งเล็กๆ = รายย่อย"), 24, GREY, 0, 800, 0.06); s.fade(st, t_sm + 0.6)
    captions(s, [(o + 0.1, L("BIG PLAYERS CAN'T HIDE THEIR ORDERS", "รายใหญ่ซ่อนออเดอร์ไม่ได้"), WHITE),
                 (t_b - 0.1, L("THEY BUY: BIG CANDLES UP = DEMAND", "เขาซื้อ: แท่งใหญ่พุ่งขึ้น = DEMAND"), GREEN),
                 (t_se - 0.1, L("THEY SELL: PRICE DROPS = SUPPLY", "เขาขาย: ราคาร่วงแรง = SUPPLY"), RED),
                 (t_sm - 0.1, L("SMALL CANDLES ARE NOT DEMAND", "แท่งเล็กๆ ไม่ใช่ DEMAND"), GOLD)], c, 1352 + 60)

    # 3  how to find a zone: 3+ big candles in a row, then the base where it started; box it high to low, extend right
    o, c = K("draw") - 0.1, K("valid") - 0.1
    s = S(o, c)
    tag(s, 5)
    hd = s.label(540, 450, L("HOW TO FIND A ZONE", "วิธีหาโซน"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = path_candles([(0, 70), (5, 56)], seed=97, noise=0.6, wick=1.0)
    C += [(56, 57.4, 54.6, 55.4), (55.4, 57.0, 54.8, 56.6),
          (56.6, 62.0, 56.4, 61.6), (61.6, 67.2, 61.2, 66.8), (66.8, 72.4, 66.4, 72.0),
          (72.0, 73.4, 70.6, 71.2), (71.2, 72.6, 70.4, 72.2)]
    ch = Chart(C, 15, 90, 960, 600, 1180, 48, 78, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 12)], o)
    t_3 = FW("draw2", "three", "สาม")
    br = rbox(s, ch.x(8) - 30, ch.y(73.4), ch.x(10) + 30, ch.y(55.6), GOLD, 0.0, 0.9, 3, 0, "10 8"); s.fade(br, t_3 - 0.2, 0.3)
    for k, i in enumerate((8, 9, 10)):
        n = s.label(ch.x(i), ch.y(C[i][1]) - 22, str(k + 1), 30, GOLD, 0, 800, 0); s.pop(n, t_3 + 0.25 * k, 0.3, 0.4)
    p1 = s.pill(540, 1250, L("3+ BIG CANDLES IN A ROW", "แท่งใหญ่ 3 แท่งขึ้นไป ติดกัน"), GOLD, "#0b0b0b", 26); s.pop(p1, t_3 + 0.8, 0.35, 0.5)
    t_st, t_bs = FW("draw3", "started", "เริ่มต้น"), FW("draw3", "base", "base")
    t_bx, t_ex = FW("draw3", "box", "ตีกรอบ"), FW("draw3", "extend", "ลากยาว")
    out(br, K("draw3"), 0.25); out(p1, K("draw3"), 0.25)
    rg = ring(s, ch.x(6.5), ch.y(56), 46, WHITE); s.pop(rg, t_st, 0.35, 0.3); out(rg, t_bs + 0.3, 0.25)
    p2 = s.pill(ch.x(6.5), ch.y(54.6) + 60, L("THE BASE", "BASE"), WHITE, "#0b0b0b", 22); s.pop(p2, t_bs, 0.35, 0.5)
    bh, bl = zone_hl(C, (6, 7))
    l1 = hline(s, ch, bh, 5.4, 9, WHITE, 3); s.fade(l1, t_bx, 0.3)
    a1 = s.label(ch.x(9) + 12, ch.y(bh) + 7, "HIGH", 18, WHITE, 0, 800, 0.06, "start"); s.fade(a1, t_bx + 0.1)
    l2 = hline(s, ch, bl, 5.4, 9, WHITE, 3); s.fade(l2, t_bx + 0.4, 0.3)
    a2 = s.label(ch.x(9) + 12, ch.y(bl) + 7, "LOW", 18, WHITE, 0, 800, 0.06, "start"); s.fade(a2, t_bx + 0.5)
    zz = rbox(s, ch.x(6) - 26, ch.y(bh), ch.x(14), ch.y(bl), GREEN, 0.25, 0.85, 2)
    tl(f'tl.fromTo("#{zz}", {{opacity: 0, attr: {{width: 60}}}}, {{opacity: 1, attr: {{width: {ch.x(14) - ch.x(6) + 26:.1f}}}, duration: 0.9, ease: "power2.out", immediateRender: false}}, {t_ex:.3f});')
    zl = s.pill(540, 1250, L("DEMAND ZONE", "DEMAND ZONE"), GREEN, "#0b0b0b", 28); s.pop(zl, t_ex + 0.6, 0.35, 0.5)
    captions(s, [(o + 0.1, L("HOW TO FIND A ZONE", "วิธีหาโซน"), WHITE), (t_3 - 0.1, L("FIRST: 3+ BIG CANDLES", "อย่างแรก: แท่งใหญ่ 3 แท่งขึ้นไป"), GOLD),
                 (K("draw3") - 0.1, L("THEN: THE BASE WHERE IT STARTED", "แล้ว: BASE จุดที่เริ่มวิ่ง"), WHITE),
                 (t_bx - 0.1, L("BOX IT HIGH TO LOW, EXTEND RIGHT", "ตีกรอบ HIGH ถึง LOW ลากไปทางขวา"), GREEN)], c, 1352 + 100)

    # 4  is it valid? breaks structure, short base, fresh
    o, c = K("valid") - 0.1, K("slow") - 0.1
    s = S(o, c)
    tag(s, 5)
    hd = s.label(540, 450, L("IS IT VALID?", "โซนนี้ใช้ได้ไหม?"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = path_candles([(0, 58), (3, 68), (6, 54)], seed=99, noise=0.5, wick=0.9)
    C += [(54, 55.6, 52.6, 53.4), (53.4, 55.2, 53, 54.8), (54.8, 62.4, 54.4, 62), (62, 69.4, 61.6, 69), (69, 75.6, 68.6, 75),
          (75, 75.6, 71, 71.6), (71.6, 72, 64, 64.6), (64.6, 65, 57, 57.6), (57.6, 61.4, 54.8, 60.8)]
    ch = Chart(C, 17, 120, 960, 560, 900, 48, 80, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 11), (K("v3") - 0.1, 11), (K("v3") + 1.4, 15)], o)
    zh, zl_ = zone_hl(C, (7, 8))
    zz = rbox(s, ch.x(7) - 22, ch.y(zh), ch.x(16), ch.y(zl_), GREEN, 0.22, 0.85, 2); s.fade(zz, o + 0.5, 0.35)
    bl = hline(s, ch, C[3][1], 3, 11.5, GOLD, 3); s.fade(bl, K("v1"), 0.3)
    bt = s.label(ch.x(3), ch.y(C[3][1]) - 14, "BOS", 22, GOLD, 0, 800, 0.08, "start"); s.fade(bt, K("v1") + 0.1)
    rb = rbox(s, ch.x(7) - 22, ch.y(zh) - 8, ch.x(8) + 22, ch.y(zl_) + 8, WHITE, 0.0, 0.9, 3, 0, "8 6"); s.fade(rb, K("v2"), 0.3); out(rb, K("v3") - 0.1, 0.25)
    rf = ring(s, ch.x(15), ch.y(C[15][2]), 18, GREEN); s.pop(rf, K("v3") + 1.4, 0.35, 0.3)
    fl = s.label(ch.x(15), ch.y(zl_) + 40, L("1ST RETURN", "กลับมาครั้งแรก"), 18, GREEN, 0, 800, 0.06); s.fade(fl, K("v3") + 1.5)
    rows(s, [("BREAKS STRUCTURE", "ทะลุโครงสร้าง", WHITE), ("SHORT BASE: 1-3 CANDLES", "BASE สั้น 1-3 แท่ง", WHITE),
             ("FRESH: THE 1ST RETURN IS BEST", "โซนใหม่: กลับมาครั้งแรกดีที่สุด", GOLD)], [K("v1"), K("v2"), K("v3")], y0=1010, dy=120, size=26)
    captions(s, [(o + 0.1, L("CHECK THREE THINGS", "เช็คสามอย่าง"), WHITE)], c, 1352 + 100)

    # 5  how price comes back: slow and calm beats a sharp crash
    o, c = K("slow") - 0.1, K("conf") - 0.1
    s = S(o, c)
    tag(s, 5)
    hd = s.label(540, 450, L("HOW PRICE COMES BACK", "ราคากลับมายังไง"), 48, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    t_l, t_r = FW("slow2", "slow", "ค่อยๆ"), FW("slow2", "sharp", "ดิ่ง")
    for x0, good, t in ((60, True, t_l), (560, False, t_r)):
        pn = panel(s, x0, 560, 460, 600); s.fade(pn, t - 0.2, 0.3)
        zb = rbox(s, x0 + 20, 1010, x0 + 440, 1070, GREEN, 0.22, 0.85, 2); s.fade(zb, t - 0.1, 0.3)
        nm = s.label(x0 + 230, 620, L("SLOW RETURN", "ค่อยๆ กลับมา") if good else L("SHARP CRASH", "ดิ่งลงมาแรง"), 28, GREEN if good else RED, 0, 800, 0.06); s.fade(nm, t - 0.1)
        if good:
            pts = [(x0 + 40, 680), (x0 + 80, 720), (x0 + 110, 705), (x0 + 150, 770), (x0 + 180, 755), (x0 + 220, 830), (x0 + 250, 815),
                   (x0 + 290, 890), (x0 + 320, 875), (x0 + 360, 960), (x0 + 385, 1012), (x0 + 405, 960), (x0 + 430, 880)]
            mk = check(s, x0 + 230, 1120, 26, GREEN, 8)
        else:
            pts = [(x0 + 40, 680), (x0 + 90, 700), (x0 + 130, 690), (x0 + 175, 1015), (x0 + 205, 1100), (x0 + 240, 1060), (x0 + 280, 1130)]
            mk = xmark(s, x0 + 360, 1120, 22, RED, 8)
        zig(s, pts, t, 1.2)
        s.draw(mk, t + 1.2, 0.3)
    bp = s.pill(540, 1250, L("SLOW, CALM RETURN = BETTER", "ค่อยๆ กลับมา = ดีกว่า"), GREEN, "#0b0b0b", 28); s.pop(bp, t_r + 1.6, 0.35, 0.5)
    captions(s, [(o + 0.1, L("ONE MORE SECRET", "อีกหนึ่งเคล็ดลับ"), GOLD), (K("slow2") - 0.1, L("SLOW BEATS SHARP", "ค่อยๆ ดีกว่าดิ่งแรง"), WHITE)], c, 1352 + 60)

    # 6  at the zone: don't enter on the first touch; wait for rejection wicks, then an engulfing candle
    o, c = K("conf") - 0.1, K("fake") - 0.1
    s = S(o, c)
    tag(s, 5)
    hd = s.label(540, 450, L("WAIT FOR CONFIRMATION", "รอการยืนยัน"), 48, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = path_candles([(0, 72), (7, 58.4)], seed=109, noise=0.5, wick=0.9)
    C += [(58.4, 58.8, 55.6, 56.4), (56.4, 57.2, 53.4, 56.6), (56.6, 57.4, 53.8, 56.2),
          (56.0, 61.8, 55.8, 61.4), (61.4, 64.2, 61.0, 63.8), (63.8, 66.8, 63.4, 66.4)]
    ch = Chart(C, 15, 90, 960, 600, 1160, 48, 76, 0.62)
    rid = candles_clip(s, ch)
    t_t = FW("conf", "touch", "แตะ")
    t_w, t_e = FW("conf2", "wicks", "ไส้"), FW("conf2", "engulfing", "engulfing")
    reveal(rid, ch, [(o + 0.1, 6), (t_t - 0.5, 6), (t_t, 8), (t_w - 0.3, 8), (t_w + 0.8, 10), (t_e - 0.2, 10), (t_e + 0.3, 11), (t_e + 1.4, 13)], o)
    zz = rbox(s, ch.x(0) - 12, ch.y(56.2), ch.x(14), ch.y(53.0), GREEN, 0.22, 0.85, 2); s.fade(zz, o + 0.3, 0.35)
    zt = s.label(ch.x(0) - 12, ch.y(53.0) + 30, "DEMAND ZONE", 20, GREEN, 0, 800, 0.06, "start"); s.fade(zt, o + 0.4)
    dr = s.pill(540, 540, L("DON'T ENTER ON THE FIRST TOUCH", "อย่าเข้าตั้งแต่แตะครั้งแรก"), "#2a0e12", RED, 26, 0, False); s.pop(dr, t_t + 0.1, 0.35, 0.5)
    r0 = ring(s, ch.x(8), ch.y(55.6), 18, RED); s.pop(r0, t_t + 0.1, 0.3, 0.3)
    for k, i in enumerate((9, 10)):
        r = ring(s, ch.x(i), ch.y(C[i][2]), 18, WHITE); s.pop(r, t_w + 0.4 + 0.3 * k, 0.3, 0.3)
    p1 = s.pill(ch.x(9.5), ch.y(53.0) + 90, L("1  REJECTION WICKS", "1  ไส้ปฏิเสธโซน"), WHITE, "#0b0b0b", 22); s.pop(p1, t_w + 0.5, 0.35, 0.5)
    re_ = ring(s, ch.x(11), ch.y(58.6), 30, GOLD); s.pop(re_, t_e + 0.3, 0.35, 0.3)
    p2 = s.pill(ch.x(11), ch.y(64) - 60, L("2  ENGULFING = CONFIRMATION", "2  ENGULFING = ยืนยัน"), GOLD, "#0b0b0b", 22); s.pop(p2, t_e + 0.4, 0.35, 0.5)
    captions(s, [(o + 0.1, L("PRICE REACHES THE ZONE", "ราคาถึงโซน"), WHITE), (K("conf2") - 0.1, L("WICKS, THEN AN ENGULFING CANDLE", "ไส้ปฏิเสธ แล้วแท่ง ENGULFING"), GOLD)], c, 1352 + 60)

    # 7  a poke below the zone that snaps back = often a fake-out
    o, c = K("fake") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s, 5)
    hd = s.label(540, 450, "FAKE-OUT", 56, WHITE, 0, 800, 0.06); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = path_candles([(0, 70), (6, 58.2)], seed=111, noise=0.5, wick=0.9)
    C += [(58.2, 58.6, 55.8, 56.4), (56.4, 57.0, 50.8, 55.8), (55.8, 60.4, 55.4, 60.0), (60.0, 64.4, 59.6, 64.0), (64.0, 67.2, 63.6, 66.8)]
    ch = Chart(C, 13, 90, 960, 600, 1160, 46, 74, 0.62)
    rid = candles_clip(s, ch)
    t_p, t_s, t_f = FW("fake", "pokes", "ทะลุ"), FW("fake", "snaps", "เด้ง"), FW("fake", "fake", "fake")
    t_s = max(t_s, t_p + 1.3)
    reveal(rid, ch, [(o + 0.1, 6), (t_p - 0.3, 7), (t_p + 0.4, 8), (t_s + 0.1, 8), (t_s + 1.1, 11)], o)
    zz = rbox(s, ch.x(0) - 12, ch.y(56.2), ch.x(12), ch.y(53.0), GREEN, 0.22, 0.85, 2); s.fade(zz, o + 0.3, 0.35)
    zt = s.label(ch.x(12), ch.y(56.2) - 12, "DEMAND ZONE", 20, GREEN, 0, 800, 0.06, "end"); s.fade(zt, o + 0.4)
    rp = ring(s, ch.x(8), ch.y(50.8), 20, RED); s.pop(rp, t_p + 0.4, 0.3, 0.3)
    pl = s.label(ch.x(8), ch.y(50.8) + 46, L("POKES BELOW", "ทะลุใต้โซนนิดเดียว"), 20, RED, 0, 800, 0.06); s.fade(pl, t_p + 0.5)
    sb = s.label(ch.x(9) + 30, ch.y(60) + 6, L("SNAPS BACK", "เด้งกลับ"), 20, GREEN, 0, 800, 0.06, "start"); s.fade(sb, t_s + 0.6)
    fp = s.pill(540, 1250, L("FAKE-OUT, NOT A BREAKDOWN", "FAKE-OUT ไม่ใช่หลุดโซน"), GOLD, "#0b0b0b", 28); s.pop(fp, t_f + 0.1, 0.35, 0.5)
    captions(s, [(o + 0.1, L("A POKE BELOW THE ZONE", "ทะลุใต้โซนนิดเดียว"), WHITE), (t_f - 0.1, L("OFTEN A FAKE-OUT", "ส่วนใหญ่คือ FAKE-OUT"), GOLD)], c, 1352 + 60)

    # 8  gold example: 3 big candles break the last high; base = demand; slow return, wicks, engulfing = confirmation
    o, c = K("ex") - 0.1, K("save") - 0.1
    s = S(o, c)
    tag(s, 5)
    hp = s.pill(540, 450, L("GOLD  ·  EDUCATIONAL EXAMPLE", "ทองคำ  ·  ตัวอย่างเพื่อการศึกษา"), WHITE, "#0b0b0b", 26); s.pop(hp, o + 0.2, 0.4, 0.5)
    C = path_candles([(0, 3914), (1, 3922), (4, 3898), (6, 3904), (9, 3886)], seed=105, noise=1.2, wick=1.8)
    C += [(3886, 3888.5, 3881, 3883), (3883, 3887.8, 3882, 3886.5),
          (3886.5, 3896, 3886, 3895.4), (3895.4, 3905.5, 3895, 3905), (3905, 3912, 3904.5, 3911),
          (3911, 3912, 3906, 3907), (3907, 3908, 3901, 3902), (3902, 3903, 3896, 3897), (3897, 3898, 3891, 3892), (3892, 3893, 3888.4, 3889.6),
          (3889.6, 3891, 3882.6, 3889.0), (3889.0, 3890.4, 3883.4, 3888.4), (3888.2, 3897, 3888, 3896.4),
          (3896.4, 3906, 3896, 3905.4), (3905.4, 3914, 3905, 3913.4), (3913.4, 3919, 3912.6, 3917.8)]
    n = len(C)
    ch = Chart(C, n + 2, 70, 900, 560, 1200, 3870, 3930, 0.62)
    rid = candles_clip(s, ch)
    t_3, t_br, t_dz = FW("ex", "three", "สาม"), FW("ex", "broke", "ทะลุ"), FW("ex", "demand", "demand")
    t_w, t_e, t_c = FW("ex2", "wicks", "ไส้"), FW("ex2", "engulfing", "engulfing"), FW("ex2", "confirmation", "ยืนยัน")
    t_sl, t_tp = FW("ex2", "stop", "stop"), FW("ex2", "target", "เป้า")
    reveal(rid, ch, [(o + 0.1, 9), (t_3 - 0.4, 11), (t_3 + 0.8, 14), (K("ex2") - 0.1, 14), (K("ex2") + 1.4, 19), (t_w - 0.2, 19), (t_w + 0.6, 21),
                     (t_e - 0.2, 21), (t_e + 0.3, 22), (t_tp - 0.2, 22), (t_tp + 1.2, 25)], o)
    sz = rbox(s, ch.x(0) - 14, ch.y(3923), ch.x(n + 1), ch.y(3914), RED, 0.18, 0.8, 2); s.fade(sz, o + 0.4, 0.35)
    szt = s.label(ch.x(0) - 14, ch.y(3923) - 14, L("SUPPLY ZONE", "SUPPLY ZONE"), 20, RED, 0, 800, 0.06, "start"); s.fade(szt, o + 0.5)
    lh = hline(s, ch, C[6][1], 6, 15, GOLD, 3); s.fade(lh, t_3, 0.3)
    lht = s.label(ch.x(6), ch.y(C[6][1]) - 12, L("LAST HIGH", "HIGH ล่าสุด"), 18, GOLD, 0, 800, 0.06, "start"); s.fade(lht, t_3 + 0.1)
    for k, i in enumerate((12, 13, 14)):
        nn = s.label(ch.x(i) + 22, ch.y(C[i][3]) + 6, str(k + 1), 22, GOLD, 0, 800, 0, "start"); s.fade(nn, t_3 + 0.3 * k)
    rbk = ring(s, ch.x(14), ch.y(C[14][1]), 18, GOLD); s.pop(rbk, t_br + 0.3, 0.35, 0.3)
    zh, zl_ = zone_hl(C, (10, 11))
    dz = rbox(s, ch.x(10) - 14, ch.y(zh), ch.x(n + 1), ch.y(zl_), GREEN, 0.25, 0.85, 2); s.fade(dz, t_dz, 0.4)
    dzt = s.label(ch.x(10) - 14, ch.y(zl_) + 30, L("DEMAND ZONE", "DEMAND ZONE"), 20, GREEN, 0, 800, 0.06, "start"); s.fade(dzt, t_dz + 0.1)
    for k, i in enumerate((20, 21)):
        r = ring(s, ch.x(i), ch.y(C[i][2]), 16, WHITE); s.pop(r, t_w + 0.3 + 0.3 * k, 0.3, 0.3)
    re_ = ring(s, ch.x(22), ch.y(3892), 24, GOLD); s.pop(re_, t_e + 0.3, 0.35, 0.3)
    eg = s.pill(ch.x(13), ch.y(3881) + 60, L("ENGULFING = CONFIRMATION", "ENGULFING = ยืนยัน"), GOLD, "#0b0b0b", 20); s.pop(eg, t_e + 0.4, 0.35, 0.5)
    tp, slb = pos_box(s, ch.x(23) - 10, 990, ch.y(3896.4), ch.y(3914), ch.y(3879), t_c + 0.2)
    e = s.label(990, ch.y(3896.4) - 12, L("ENTRY IDEA: AFTER CONFIRMATION", "ไอเดียจุดเข้า: หลังการยืนยัน"), 17, WHITE, 0, 800, 0.04, "end"); s.fade(e, t_c + 0.3)
    sl_ = s.label(990, ch.y(3879) + 26, L("STOP BELOW THE ZONE", "STOP ใต้โซน"), 18, RED, 0, 800, 0.04, "end"); s.fade(sl_, t_sl + 0.1)
    nt = s.label(990, ch.y(3914) + 26, L("TARGET: NEXT SUPPLY ZONE", "เป้า: SUPPLY ZONE ถัดไป"), 18, LBLUE, 0, 800, 0.04, "end"); s.fade(nt, t_tp + 0.1)
    s.label(540, 1262, L("* ILLUSTRATION, NOT A REAL TRADE", "* ภาพตัวอย่าง ไม่ใช่เทรดจริง"), 20, GREY, 1, 600, 0.06)
    captions(s, [(o + 0.1, L("3 BIG CANDLES BREAK THE LAST HIGH", "แท่งใหญ่ 3 แท่ง ทะลุ HIGH ล่าสุด"), GOLD), (t_dz - 0.2, L("THE BASE = DEMAND ZONE", "BASE = DEMAND ZONE"), GREEN),
                 (K("ex2") - 0.1, L("SLOW RETURN, WICKS, ENGULFING", "ค่อยๆ กลับมา ไส้ปฏิเสธ ENGULFING"), WHITE),
                 (t_sl - 0.2, L("STOP BELOW, TARGET THE NEXT SUPPLY", "STOP ใต้โซน เป้า SUPPLY ถัดไป"), GREEN)], c, 1352 + 40)

    # 9  save this
    o, c = K("save") - 0.1, K("quiz") - 0.1
    s = S(o, c)
    tag(s, 5)
    s.label(540, 450, L("SAVE THIS", "เซฟไว้"), 64, WHITE, 1, 800, 0.06)
    s.label(540, 530, "SUPPLY & DEMAND  ·  3 RULES" if not TH() else "SUPPLY & DEMAND  ·  3 กฎ", 28, GOLD, 1, 700, 0.12)
    rows(s, [("3 BIG CANDLES OUT = A REAL ZONE", "แท่งใหญ่ 3 แท่งวิ่งออก = โซนจริง", WHITE), ("CHECK: BOS · SHORT BASE · FRESH", "เช็ค: BOS · BASE สั้น · โซนใหม่", WHITE),
             ("AT THE ZONE: WAIT FOR CONFIRMATION", "ที่โซน: รอการยืนยันก่อน", GOLD)], [K("s1"), K("s2"), K("s3")], y0=690, dy=150, size=28)
    sc = s.label(540, 1200, L("SCREENSHOT IT", "แคปเก็บไว้"), 26, GREY, 0, 700, 0.2); s.fade(sc, K("s3") + 1.0, 0.4)

    # 10  think along: which candle is the order block, the first or the last down candle? (answer in ep 6)
    o, c = K("quiz") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s, 5)
    hd = s.label(540, 450, L("THINK ALONG", "คิดตาม"), 64, GOLD, 0, 800, 0.06); s.pop(hd, o + 0.15, 0.4, 0.6)
    C = path_candles([(0, 68), (4, 56)], seed=107, noise=0.5, wick=0.9)
    C += [(56, 57.6, 54.6, 57.0), (57.0, 58, 55.6, 56.2), (56.2, 56.8, 54.2, 54.8), (54.8, 62.6, 54.4, 62.2), (62.2, 69, 61.8, 68.6), (68.6, 74.6, 68.2, 74.2)]
    ch = Chart(C, 12, 140, 940, 580, 1080, 48, 78, 0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 4), (K("q") + 0.2, 4), (K("q") + 1.2, 7), (K("q") + 1.8, 10)], o)
    zh, zl_ = zone_hl(C, (5, 6, 7))
    zz = rbox(s, ch.x(5) - 22, ch.y(zh), ch.x(11), ch.y(zl_), GREEN, 0.18, 0.8, 2); s.fade(zz, K("q") + 1.4, 0.35)
    for k, i in enumerate((5, 6, 7)):
        nn = s.label(ch.x(i), ch.y(zl_) + 46, str(k + 1), 30, GOLD, 0, 800, 0); s.fade(nn, K("q") + 0.4 + 0.3 * k)
    t_fi, t_la = FW("ask", "first", "แท่งแรก"), FW("ask", "last", "สุดท้าย")
    r1 = ring(s, ch.x(5), ch.y((C[5][0] + C[5][3]) / 2), 30, WHITE); s.pop(r1, t_fi, 0.3, 0.3)
    r3 = ring(s, ch.x(7), ch.y((C[7][0] + C[7][3]) / 2), 30, WHITE); s.pop(r3, t_la, 0.3, 0.3)
    p1 = s.pill(300, 1200, L("1  FIRST CANDLE", "1  แท่งแรก"), "#1b1e23", WHITE, 30, 0, False); s.pop(p1, t_fi, 0.35, 0.5)
    p3 = s.pill(780, 1200, L("3  LAST DOWN CANDLE", "3  แท่งลงแท่งสุดท้าย"), "#1b1e23", WHITE, 30, 0, False); s.pop(p3, t_la, 0.35, 0.5)
    q = s.label(540, 1210, "?", 60, GOLD, 0, 800, 0); s.pop(q, t_la + 0.4, 0.4, 0.5)
    cm = s.label(540, 1300, L("COMMENT YOUR ANSWER  ·  ANSWER IN EP 6", "ตอบในคอมเมนต์  ·  เฉลยตอนหน้า"), 26, GOLD, 0, 800, 0.08); s.fade(cm, K("ans") + 0.1, 0.4)
    captions(s, [(K("q") - 0.1, L("A 3-CANDLE BASE, THE LAST ONE DOWN", "BASE 3 แท่ง แท่งสุดท้ายเป็นแท่งลง"), WHITE),
                 (K("ask") - 0.1, L("WHICH ONE IS THE ORDER BLOCK?", "แท่งไหนคือ ORDER BLOCK?"), GOLD),
                 (FW("ans", "next", "ตอนหน้า") - 0.1, L("NEXT EPISODE: ORDER BLOCKS", "ตอนหน้า: ORDER BLOCK"), GOLD)], c, 1352 + 100)
    outro(K("order") - 0.05)


# ======================================================================================================== 6  order blocks
def ob_box(s, ch, i, x1, col=GOLD, hi=None, lo=None, fop=0.28):
    """an order block: candle i from its high to its low, extended right to x1 (a candle index)"""
    h, l = (hi if hi is not None else ch.C[i][1]), (lo if lo is not None else ch.C[i][2])
    return rbox(s, ch.x(i) - 18, ch.y(h), ch.x(x1), ch.y(l), col, fop, 0.95, 3)


def ep6():
    # 1  the answer to ep 5's quiz: the last down candle of the base
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    tag(s, 6)
    s.label(540, 450, L("LAST EPISODE'S QUESTION", "คำถามตอนที่แล้ว"), 44, WHITE, 1, 800, 0.04)
    C = path_candles([(0, 68), (4, 56)], seed=107, noise=0.5, wick=0.9)
    C += [(56, 57.6, 54.6, 57.0), (57.0, 58, 55.6, 56.2), (56.2, 56.8, 54.2, 54.8), (54.8, 62.6, 54.4, 62.2), (62.2, 69, 61.8, 68.6), (68.6, 74.6, 68.2, 74.2)]
    ch = Chart(C, 12, 140, 940, 580, 1080, 48, 78, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 10)], o)
    zh, zl_ = zone_hl(C, (5, 6, 7))
    zz = rbox(s, ch.x(5) - 22, ch.y(zh), ch.x(11), ch.y(zl_), GREEN, 0.16, 0.8, 2); s.fade(zz, o + 0.4, 0.35)
    t_3 = FW("hook", "three", "สาม")
    for k, i in enumerate((5, 6, 7)):
        nn = s.label(ch.x(i), ch.y(zl_) + 46, str(k + 1), 30, GOLD, 0, 800, 0); s.fade(nn, t_3 + 0.3 * k)
    t_an = K("answer")
    ob = ob_box(s, ch, 7, 11); s.fade(ob, t_an + 0.5, 0.35)
    r3 = ring(s, ch.x(7), ch.y((C[7][0] + C[7][3]) / 2), 30, GREEN); s.pop(r3, t_an + 0.3, 0.35, 0.3)
    pA = s.pill(540, 1200, L("3  THE LAST DOWN CANDLE", "3  แท่งลงแท่งสุดท้าย"), GREEN, "#0b0b0b", 34); s.pop(pA, t_an + 0.4, 0.4, 0.5)
    ck = check(s, 900, 1200, 22, GREEN, 7); s.draw(ck, t_an + 0.7, 0.3)
    t_f = FW("answer", "final", "ก่อนราคา")
    captions(s, [(0.1, L("WHICH ONE IS THE ORDER BLOCK?", "แท่งไหนคือ ORDER BLOCK?"), WHITE), (t_an - 0.1, L("ANSWER: THE LAST DOWN CANDLE", "คำตอบ: แท่งลงแท่งสุดท้าย"), GREEN),
                 (t_f - 0.1, L("THE FINAL CANDLE BEFORE THE MOVE", "แท่งสุดท้ายก่อนวิ่งขึ้นแรง"), GOLD)], c, 1352 + 40)

    # 2a  zone = the area, order block = the exact spot
    o, c = K("what") - 0.1, K("why") - 0.1
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("ZONE vs ORDER BLOCK", "ZONE vs ORDER BLOCK"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = [(70, 70.6, 66.4, 66.8), (66.8, 67.4, 63.0, 63.6), (63.6, 64.2, 60.2, 60.8), (60.8, 61.4, 57.4, 58.0),
         (58.0, 60.2, 57.6, 59.6), (59.6, 60.6, 57.8, 58.4), (58.4, 59.4, 57.2, 59.0), (59.0, 59.2, 55.8, 56.4),
         (56.4, 61.6, 56.2, 61.2), (61.2, 66.4, 60.8, 66.0), (66.0, 71.2, 65.6, 70.8), (70.8, 71.6, 69.4, 70.2)]
    ch = Chart(C, 14, 100, 960, 600, 1140, 52, 74, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 11)], o)
    t_dz, t_ob = FW("what2", "demand", "demand"), FW("what2", "candle", "แท่งเดียว")
    zh, zl_ = zone_hl(C, (4, 5, 6, 7))
    zz = rbox(s, ch.x(4) - 22, ch.y(zh), ch.x(13), ch.y(zl_), GREEN, 0.18, 0.85, 2); s.fade(zz, t_dz, 0.4)
    zt = s.label(ch.x(13), ch.y(zh) - 14, L("DEMAND ZONE = THE AREA", "DEMAND ZONE = พื้นที่"), 22, GREEN, 0, 800, 0.06, "end"); s.fade(zt, t_dz + 0.1)
    ob = ob_box(s, ch, 7, 13); s.fade(ob, t_ob, 0.4)
    ot = s.label(ch.x(13), ch.y(C[7][2]) + 34, L("ORDER BLOCK = THE EXACT SPOT", "ORDER BLOCK = จุดที่แม่นกว่า"), 22, GOLD, 0, 800, 0.06, "end"); s.fade(ot, t_ob + 0.2)
    captions(s, [(o + 0.1, L("WHAT'S THE DIFFERENCE?", "ต่างกันยังไง?"), WHITE), (t_dz - 0.1, L("THE ZONE: THE WHOLE BASE", "ZONE: BASE ทั้งหมด"), GREEN),
                 (t_ob - 0.1, L("THE ORDER BLOCK: ONE CANDLE", "ORDER BLOCK: แท่งเดียว"), GOLD)], c, 1352 + 60)

    # 2b  same target, smaller stop
    o, c = K("why") - 0.1, K("draw") - 0.1
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("SAME TARGET, SMALLER STOP", "เป้าเท่าเดิม STOP แคบลง"), 46, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.15, 0.4, 0.6)
    t_sm = FW("why", "smaller", "แคบ")
    for x0, top, name, col, t, big in ((60, 870, "ZONE", GREEN, o + 0.2, True), (560, 980, "ORDER BLOCK", GOLD, t_sm - 0.2, False)):
        pn = panel(s, x0, 560, 460, 640); s.fade(pn, t, 0.3)
        nm = s.label(x0 + 230, 620, L("ENTRY AT THE " + name, "เข้าที่ " + name), 24, col, 0, 800, 0.06); s.fade(nm, t)
        tg = s.raw(f'<line id="@ID@" x1="{x0 + 30}" y1="700" x2="{x0 + 430}" y2="700" stroke="{LBLUE}" stroke-width="3" stroke-dasharray="12 8" style="opacity:0"/>', "lv"); s.fade(tg, t + 0.1)
        tt = s.label(x0 + 430, 688, L("TARGET", "เป้า"), 18, LBLUE, 0, 800, 0.06, "end"); s.fade(tt, t + 0.1)
        bx = rbox(s, x0 + 40, top, x0 + 180, 1060, col, 0.3, 0.9, 2); s.fade(bx, t + 0.2, 0.3)
        tp, sl = pos_box(s, x0 + 220, x0 + 420, top, 700, 1090, t + 0.5)
        st = s.label(x0 + 320, 1140, L("BIG STOP", "STOP กว้าง") if big else L("SMALL STOP", "STOP แคบ"), 26, RED if big else GREEN, 0, 800, 0.06); s.fade(st, t + 0.7)
    pr = s.pill(540, 1260, L("SMALLER STOP = BETTER RISK TO REWARD", "STOP แคบ = RISK REWARD ดีขึ้น"), GOLD, "#0b0b0b", 26); s.pop(pr, FW("why", "reward", "reward") - 0.1, 0.35, 0.5)
    captions(s, [(o + 0.1, L("SAME TARGET...", "เป้าเท่าเดิม..."), WHITE), (t_sm - 0.1, L("...MUCH SMALLER STOP", "...แต่ STOP แคบลงมาก"), GOLD)], c, 1352 + 60)

    # 3  how to mark: strong move first, then the last opposite candle; box high to low with the sweeping wick
    o, c = K("draw") - 0.1, K("valid") - 0.1
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("HOW TO MARK ONE", "วิธีตี ORDER BLOCK"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = [(72, 72.6, 69.8, 70.4), (70.4, 71, 67.6, 68.2), (68.2, 69.4, 67.4, 68.8), (68.8, 69.2, 65.6, 66.0), (66.0, 66.4, 62.8, 63.4),
         (63.4, 64.0, 61.4, 62.0), (62.0, 63.8, 61.8, 63.4), (63.4, 64.2, 62.6, 63.8), (63.8, 64.2, 60.6, 62.4),
         (62.4, 67.8, 62.2, 67.4), (67.4, 72.6, 67.0, 72.2), (72.2, 77.0, 71.8, 76.6), (76.6, 77.6, 75.4, 76.0), (76.0, 77.2, 75.2, 76.8)]
    ch = Chart(C, 15, 90, 960, 600, 1160, 56, 80, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 13)], o)
    t_mv = FW("draw", "strong", "วิ่งแรง")
    br = rbox(s, ch.x(9) - 30, ch.y(77.6), ch.x(11) + 30, ch.y(61.6), GOLD, 0.0, 0.9, 3, 0, "10 8"); s.fade(br, t_mv - 0.1, 0.3)
    p1 = s.pill(ch.x(10), ch.y(77.6) - 40, L("1  THE STRONG MOVE", "1  การวิ่งแรง"), GOLD, "#0b0b0b", 22); s.pop(p1, t_mv, 0.35, 0.5)
    t_la, t_se = FW("draw2", "last", "สวนสี"), FW("draw2", "sell", "ขาย")
    out(br, t_la - 0.1, 0.25)
    r8 = ring(s, ch.x(8), ch.y((C[8][0] + C[8][3]) / 2), 30, WHITE); s.pop(r8, t_la, 0.35, 0.3)
    p2 = s.pill(ch.x(8) - 60, ch.y(60.6) + 70, L("2  LAST OPPOSITE CANDLE", "2  แท่งสวนสีแท่งสุดท้าย"), WHITE, "#0b0b0b", 22); s.pop(p2, t_la + 0.1, 0.35, 0.5)
    b1 = s.label(540, 1250, L("BUY: THE LAST DOWN CANDLE", "ฝั่งซื้อ: แท่งลงแท่งสุดท้าย"), 24, GREEN, 0, 800, 0.06); s.fade(b1, t_se - 0.8)
    b2 = s.label(540, 1294, L("SELL: THE LAST UP CANDLE", "ฝั่งขาย: แท่งขึ้นแท่งสุดท้าย"), 24, RED, 0, 800, 0.06); s.fade(b2, t_se)
    t_bx, t_wk = FW("draw3", "box", "ตีกรอบ"), FW("draw3", "wick", "ไส้")
    out(r8, t_bx - 0.1, 0.25); out(p2, t_bx - 0.1, 0.25)
    l1 = hline(s, ch, C[8][1], 7.5, 13.6, WHITE, 3); s.fade(l1, t_bx, 0.3)
    a1 = s.label(ch.x(13.6) + 10, ch.y(C[8][1]) + 7, "HIGH", 18, WHITE, 0, 800, 0.06, "start"); s.fade(a1, t_bx + 0.1)
    l2 = hline(s, ch, C[8][2], 7.5, 13.6, WHITE, 3); s.fade(l2, t_bx + 0.4, 0.3)
    a2 = s.label(ch.x(13.6) + 10, ch.y(C[8][2]) + 7, "LOW", 18, WHITE, 0, 800, 0.06, "start"); s.fade(a2, t_bx + 0.5)
    ob = ob_box(s, ch, 8, 14)
    tl(f'tl.fromTo("#{ob}", {{opacity: 0, attr: {{width: 40}}}}, {{opacity: 1, attr: {{width: {ch.x(14) - ch.x(8) + 18:.1f}}}, duration: 0.9, ease: "power2.out", immediateRender: false}}, {t_bx + 0.9:.3f});')
    pl = hline(s, ch, C[5][2], 4.6, 9, GREY, 3, "6 6"); s.fade(pl, t_wk - 0.4, 0.3)
    pt = s.label(ch.x(4.6), ch.y(C[5][2]) + 30, L("OLD LOW", "LOW เดิม"), 18, GREY, 0, 800, 0.06, "start"); s.fade(pt, t_wk - 0.3)
    rw = ring(s, ch.x(8), ch.y(C[8][2]) + 4, 18, GOLD); s.pop(rw, t_wk, 0.35, 0.3)
    wp = s.pill(ch.x(8), ch.y(C[8][2]) + 120, L("WICK SWEPT A LOW: INCLUDE IT", "ไส้กวาด LOW: รวมไส้ด้วย"), GOLD, "#0b0b0b", 20); s.pop(wp, t_wk + 0.2, 0.35, 0.5)
    out(b1, t_wk - 0.1, 0.25); out(b2, t_wk - 0.1, 0.25)
    captions(s, [(o + 0.1, L("FIRST: FIND THE STRONG MOVE", "อย่างแรก: หาการวิ่งแรง"), GOLD), (K("draw2") - 0.1, L("THEN: THE LAST OPPOSITE CANDLE", "แล้ว: แท่งสวนสีแท่งสุดท้าย"), WHITE),
                 (t_bx - 0.1, L("BOX IT HIGH TO LOW", "ตีกรอบ HIGH ถึง LOW"), GOLD)], c, 1352 + 100)

    # 4  three checks: gap, BOS with a body close, untouched
    o, c = K("valid") - 0.1, K("best") - 0.1
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("IS IT REAL?", "ของจริงไหม?"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = [(66, 67, 64.4, 64.8), (64.8, 65.4, 62.6, 63.2), (63.2, 66.8, 63.0, 66.4), (66.4, 69.6, 66.0, 69.2), (69.2, 69.4, 66.4, 66.8),
         (66.8, 67.2, 63.6, 64.0), (64.0, 64.6, 61.6, 62.2), (62.2, 63.4, 61.8, 63.0), (63.0, 63.4, 60.8, 61.4),
         (61.4, 66.8, 61.2, 66.4), (66.4, 72.0, 66.0, 71.6), (71.6, 75.4, 71.0, 75.0), (75.0, 75.6, 72.6, 73.0),
         (73.0, 73.4, 69.0, 69.4), (69.4, 69.8, 65.2, 65.6), (65.6, 66.0, 62.8, 63.2), (63.2, 67.8, 62.9, 67.4)]
    ch = Chart(C, 19, 120, 960, 560, 900, 58, 78, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 11), (K("v3") - 0.1, 11), (K("v3") + 1.4, 16)], o)
    ob = ob_box(s, ch, 8, 18); s.fade(ob, o + 0.5, 0.35)
    gp_ = rbox(s, ch.x(9) + 14, ch.y(71.0), ch.x(11) - 14, ch.y(66.8), GOLD, 0.0, 0.9, 3, 0, "8 6"); s.fade(gp_, K("v1"), 0.3)
    gt = s.label(ch.x(9) - 6, ch.y(69), "GAP", 20, GOLD, 0, 800, 0.08, "end"); s.fade(gt, K("v1") + 0.1)
    out(gp_, K("v2") - 0.1, 0.25); out(gt, K("v2") - 0.1, 0.25)
    bl = hline(s, ch, C[3][1], 3, 11.5, GOLD, 3); s.fade(bl, K("v2"), 0.3)
    bt = s.label(ch.x(3), ch.y(C[3][1]) - 14, L("BOS · BODY CLOSE", "BOS · ปิดแท่ง"), 20, GOLD, 0, 800, 0.08, "start"); s.fade(bt, K("v2") + 0.1)
    rc = ring(s, ch.x(10), ch.y(C[10][3]), 18, GOLD); s.pop(rc, K("v2") + 0.4, 0.3, 0.3)
    out(bl, K("v3") - 0.1, 0.25); out(bt, K("v3") - 0.1, 0.25); out(rc, K("v3") - 0.1, 0.25)
    rf = ring(s, ch.x(15), ch.y(C[15][2]), 18, WHITE); s.pop(rf, K("v3") + 1.4, 0.35, 0.3)
    fl = s.label(ch.x(15), ch.y(C[8][2]) + 36, L("1ST TOUCH", "แตะครั้งแรก"), 18, WHITE, 0, 800, 0.06); s.fade(fl, K("v3") + 1.5)
    t_u = FW("v3", "used", "ใช้ไปแล้ว")
    tl(f'tl.to("#{ob}", {{attr: {{"fill-opacity": 0.08, "stroke-opacity": 0.3}}, duration: 0.4}}, {t_u:.3f});')
    ux = s.label(ch.x(17.5), ch.y(C[8][1]) - 14, L("USED UP", "ใช้ไปแล้ว"), 20, GREY, 0, 800, 0.08, "end"); s.fade(ux, t_u + 0.1)
    rows(s, [("LEAVES A GAP (IMBALANCE)", "ทิ้ง GAP (IMBALANCE)", WHITE), ("BREAKS STRUCTURE: BODY CLOSE", "ทะลุโครงสร้าง: ปิดแท่ง", WHITE),
             ("UNTOUCHED: IT WORKS ONCE", "ยังไม่ถูกแตะ: ใช้ได้ครั้งเดียว", GOLD)], [K("v1"), K("v2"), K("v3")], y0=1010, dy=120, size=26)
    captions(s, [(o + 0.1, L("THREE CHECKS", "เช็คสามข้อ"), WHITE), (FW("v2", "no", "ไม่ทะลุ") - 0.1, L("NO BREAK, NO ORDER BLOCK", "ไม่ทะลุ = ไม่ใช่ ORDER BLOCK"), RED)], c, 1352 + 100)

    # 5  the best ones: swept liquidity, with the trend, fresh
    o, c = K("best") - 0.1, K("trap") - 0.1
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("THE BEST ONES", "ตัวที่ดีที่สุด"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = [(52, 55, 51.6, 54.6), (54.6, 58.2, 54.2, 57.8), (57.8, 58.4, 55.2, 55.6), (55.6, 56.0, 53.8, 54.4), (54.4, 58.6, 54.0, 58.2),
         (58.2, 62.4, 57.8, 62.0), (62.0, 62.6, 59.4, 59.8), (59.8, 60.4, 58.0, 58.6), (58.6, 60.2, 58.2, 59.8), (59.8, 60.0, 57.2, 58.4),
         (58.4, 63.4, 58.2, 63.0), (63.0, 67.6, 62.6, 67.2), (67.2, 70.4, 66.8, 70.0)]
    ch = Chart(C, 15, 100, 960, 560, 900, 49, 72, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 12)], o)
    ob = ob_box(s, ch, 9, 14); s.fade(ob, o + 0.5, 0.35)
    t1, t2, t3 = K("b1"), K("b2"), K("b3")
    ll = hline(s, ch, C[7][2], 6.6, 10, GREY, 3, "6 6"); s.fade(ll, t1, 0.3)
    rw = ring(s, ch.x(9), ch.y(C[9][2]) + 4, 16, GOLD); s.pop(rw, t1 + 0.3, 0.35, 0.3)
    lt = s.label(ch.x(9) + 30, ch.y(C[9][2]) + 30, L("SWEPT LIQUIDITY", "กวาด LIQUIDITY"), 18, GOLD, 0, 800, 0.06, "start"); s.fade(lt, t1 + 0.4)
    for k, i in enumerate((0, 3, 7)):
        r = ring(s, ch.x(i), ch.y(C[i][2]) + 4, 14, GREEN); s.pop(r, t2 + 0.2 + 0.25 * k, 0.3, 0.3)
    hl_ = s.label(ch.x(0) - 10, ch.y(C[0][2]) + 40, L("HIGHER LOWS = UPTREND", "LOW ยกตัว = ขาขึ้น"), 18, GREEN, 0, 800, 0.06, "start"); s.fade(hl_, t2 + 0.6)
    fp = s.pill(ch.x(12), ch.y(C[9][1]) - 40, L("FRESH", "ตัวใหม่"), WHITE, "#0b0b0b", 22); s.pop(fp, t3 + 0.2, 0.35, 0.5)
    rows(s, [("SWEPT LIQUIDITY FIRST", "กวาด LIQUIDITY ก่อนวิ่ง", WHITE), ("WITH THE TREND", "ไปทางเดียวกับเทรนด์", WHITE),
             ("FRESH, NOT DAYS OLD", "ตัวใหม่ ไม่ใช่ของเก่า", GOLD)], [t1, t2, t3], y0=1010, dy=120, size=26)
    captions(s, [(o + 0.1, L("WANT THE BEST ONES?", "อยากได้ตัวที่ดีที่สุด?"), GOLD)], c, 1352 + 100)

    # 6  the trap: equal lows (or another gap) under the block; price runs through it first to grab them
    o, c = K("trap") - 0.1, K("entry") - 0.1
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("THE TRAP", "กับดัก"), 56, RED, 0, 800, 0.06); s.pop(hd, o + 0.2, 0.4, 0.6)
    C = [(62, 62.4, 58.6, 59.0), (59.0, 59.4, 55.0, 55.6), (55.6, 58.4, 55.2, 58.0), (58.0, 58.6, 55.0, 55.8), (55.8, 59.2, 55.6, 58.8),
         (58.8, 59.6, 58.2, 59.4), (59.4, 59.8, 57.6, 58.2), (58.2, 63.4, 58.0, 63.0), (63.0, 67.8, 62.6, 67.4), (67.4, 68.0, 64.6, 65.0),
         (65.0, 65.4, 61.4, 61.8), (61.8, 62.2, 58.2, 58.6), (58.6, 59.0, 54.4, 55.2), (55.2, 60.6, 55.0, 60.2), (60.2, 65.0, 59.8, 64.6)]
    ch = Chart(C, 17, 90, 960, 600, 1160, 51, 70, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    t_eq, t_rn = FW("trap2", "equal", "เท่ากัน"), FW("trap2", "runs", "ทะลุ")
    reveal(rid, ch, [(o + 0.1, 8), (t_rn - 0.2, 8), (t_rn + 1.0, 12), (t_rn + 2.0, 12), (t_rn + 2.8, 14)], o)
    ob = ob_box(s, ch, 6, 16); s.fade(ob, o + 0.5, 0.35)
    obt = s.label(ch.x(16), ch.y(C[6][1]) - 12, "ORDER BLOCK", 20, GOLD, 0, 800, 0.06, "end"); s.fade(obt, o + 0.6)
    eq = hline(s, ch, 55.0, 0.6, 16, WHITE, 3, "8 6"); s.fade(eq, t_eq, 0.3)
    for k, i in enumerate((1, 3)):
        r = ring(s, ch.x(i), ch.y(55.0) + 4, 16, WHITE); s.pop(r, t_eq + 0.2 + 0.25 * k, 0.3, 0.3)
    et = s.label(ch.x(16), ch.y(55.0) + 32, L("EQUAL LOWS = LIQUIDITY", "LOW เท่ากัน = LIQUIDITY"), 20, WHITE, 0, 800, 0.06, "end"); s.fade(et, t_eq + 0.3)
    xb = xmark(s, ch.x(11) + 50, ch.y(58.6), 22, RED, 7); s.draw(xb, t_rn + 0.7, 0.3)
    rs = ring(s, ch.x(12), ch.y(C[12][2]) + 4, 18, RED); s.pop(rs, t_rn + 1.0, 0.35, 0.3)
    sp = s.pill(540, 1250, L("PRICE GRABS THE LIQUIDITY FIRST", "ราคาลงไปกวาด LIQUIDITY ก่อน"), "#2a0e12", RED, 26, 0, False); s.pop(sp, t_rn + 1.2, 0.35, 0.5)
    captions(s, [(o + 0.1, L("WATCH OUT FOR ONE TRAP", "ระวังกับดักหนึ่งอย่าง"), RED), (t_eq - 0.1, L("EQUAL LOWS OR A GAP BELOW", "LOW เท่ากัน หรือ GAP อยู่ข้างล่าง"), WHITE),
                 (t_rn - 0.1, L("PRICE RUNS THROUGH THE BLOCK FIRST", "ราคาทะลุ BLOCK ลงไปก่อน"), GOLD)], c, 1352 + 60)

    # 7  two entries: limit at the edge, or tap + lower-timeframe CHoCH
    o, c = K("entry") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("TWO WAYS TO ENTER", "เข้าได้สองแบบ"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    t1, t2 = K("e1"), K("e2")
    for x0, t, name in ((60, t1, L("1  LIMIT ORDER", "1  LIMIT ORDER")), (560, t2, L("2  LOWER TIMEFRAME", "2  TIMEFRAME เล็ก"))):
        pn = panel(s, x0, 560, 460, 600); s.fade(pn, t - 0.2, 0.3)
        nm = s.label(x0 + 230, 620, name, 26, GOLD, 0, 800, 0.06); s.fade(nm, t - 0.1)
        bx = rbox(s, x0 + 20, 930, x0 + 440, 1010, GOLD, 0.28, 0.95, 2); s.fade(bx, t - 0.1, 0.3)
    x0 = 60
    en = s.raw(f'<line id="@ID@" x1="{x0 + 20}" y1="930" x2="{x0 + 440}" y2="930" stroke="{WHITE}" stroke-width="4" style="opacity:0"/>', "lv"); s.fade(en, t1 + 0.4)
    et = s.label(x0 + 30, 918, L("LIMIT AT THE EDGE", "LIMIT ที่ขอบ"), 18, WHITE, 0, 800, 0.06, "start"); s.fade(et, t1 + 0.5)
    sl = s.raw(f'<line id="@ID@" x1="{x0 + 20}" y1="1050" x2="{x0 + 440}" y2="1050" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8" style="opacity:0"/>', "lv"); s.fade(sl, t1 + 0.8)
    st = s.label(x0 + 30, 1084, L("STOP BELOW", "STOP ใต้ BLOCK"), 18, RED, 0, 800, 0.06, "start"); s.fade(st, t1 + 0.9)
    zig(s, [(x0 + 40, 680), (x0 + 110, 760), (x0 + 150, 730), (x0 + 250, 930), (x0 + 300, 840), (x0 + 340, 870), (x0 + 430, 690)], t1 + 1.1, 1.4)
    x0 = 560
    pts = [(x0 + 40, 660), (x0 + 100, 800), (x0 + 140, 760), (x0 + 190, 900), (x0 + 220, 870), (x0 + 250, 945), (x0 + 300, 840), (x0 + 330, 880), (x0 + 430, 690)]
    t_ch = FW("e2", "change", "change")
    zig(s, pts[:6], t2 + 0.3, 1.2)
    lt_ = s.label(x0 + 430, 1084, L("ZOOM IN", "ซูมเข้า"), 18, GREY, 0, 800, 0.06, "end"); s.fade(lt_, t2 + 1.0)
    chl = s.raw(f'<line id="@ID@" x1="{x0 + 220}" y1="870" x2="{x0 + 330}" y2="870" stroke="{GOLD}" stroke-width="3" stroke-dasharray="8 6" style="opacity:0"/>', "lv"); s.fade(chl, t_ch - 0.3)
    zig(s, pts[5:], t_ch - 0.1, 1.0)
    cht = s.pill(x0 + 300, 800, "CHoCH", GOLD, "#0b0b0b", 22); s.pop(cht, t_ch + 0.4, 0.35, 0.5)
    captions(s, [(t1 - 0.1, L("LIMIT AT THE EDGE, STOP BELOW", "LIMIT ที่ขอบ STOP ใต้ BLOCK"), WHITE),
                 (t2 - 0.1, L("OR: TAP, THEN A LOWER-TIMEFRAME CHoCH", "หรือ: แตะ แล้วรอ CHoCH ใน TF เล็ก"), GOLD)], c, 1352 + 60)

    # 8  gold example: sweep, 3 big candles break structure with a gap, OB = last down candle; 1st return taps it, up
    o, c = K("ex") - 0.1, K("save") - 0.1
    s = S(o, c)
    tag(s, 6)
    hp = s.pill(540, 450, L("GOLD  ·  EDUCATIONAL EXAMPLE", "ทองคำ  ·  ตัวอย่างเพื่อการศึกษา"), WHITE, "#0b0b0b", 26); s.pop(hp, o + 0.2, 0.4, 0.5)
    C = [(3926, 3937, 3925, 3935), (3935, 3936, 3924, 3925), (3925, 3926, 3914, 3915), (3915, 3921, 3914, 3920), (3920, 3921.5, 3910, 3911),
         (3911, 3914, 3906, 3908), (3908, 3913, 3907.5, 3912), (3912, 3912.8, 3904.2, 3909),
         (3909, 3917, 3908.6, 3916.5), (3916.5, 3925, 3916, 3924.4), (3924.4, 3931, 3923.8, 3930.4),
         (3930.4, 3931.2, 3926, 3926.6), (3926.6, 3927, 3920, 3920.8), (3920.8, 3921.4, 3915, 3915.6), (3915.6, 3916.2, 3912.0, 3913.4),
         (3913.4, 3920.6, 3913.0, 3920.0), (3920.0, 3927.4, 3919.6, 3926.8), (3926.8, 3934, 3926.2, 3933.4), (3933.4, 3938.2, 3932.8, 3937.4)]
    ch = Chart(C, 21, 70, 900, 560, 1200, 3898, 3942, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    t_sw, t_3, t_gp, t_ob = FW("ex", "swept", "กวาด"), FW("ex", "three", "สาม"), FW("ex", "gap", "gap"), FW("ex", "order", "order")
    t_tp_, t_tu = FW("ex2", "tapped", "แตะ"), FW("ex2", "turned", "กลับตัว")
    t_sl, t_tg = FW("ex2", "stop", "stop"), FW("ex2", "target", "เป้า")
    reveal(rid, ch, [(o + 0.1, 6), (t_sw - 0.2, 6), (t_sw + 0.3, 7), (t_3 - 0.3, 7), (t_3 + 0.9, 10), (K("ex2") - 0.1, 10), (t_tp_ + 0.2, 14),
                     (t_tu - 0.1, 14), (t_tu + 0.6, 16), (t_tg + 0.2, 16), (t_tg + 1.4, 18)], o)
    ll = hline(s, ch, 3906, 4.6, 9, WHITE, 3, "6 6"); s.fade(ll, o + 0.6, 0.3)
    llt = s.label(ch.x(4.6), ch.y(3906) + 28, L("LAST LOW", "LOW ล่าสุด"), 18, WHITE, 0, 800, 0.06, "start"); s.fade(llt, o + 0.7)
    rw = ring(s, ch.x(7), ch.y(3904.2) + 4, 16, GOLD); s.pop(rw, t_sw + 0.4, 0.35, 0.3)
    out(ll, t_ob - 0.1, 0.25); out(llt, t_ob - 0.1, 0.25); out(rw, t_ob - 0.1, 0.25)
    bl = hline(s, ch, 3921.5, 4, 11, GOLD, 3); s.fade(bl, t_3 + 0.6, 0.3)
    bt = s.label(ch.x(4), ch.y(3921.5) - 12, "BOS", 18, GOLD, 0, 800, 0.06, "start"); s.fade(bt, t_3 + 0.7)
    for k, i in enumerate((8, 9, 10)):
        nn = s.label(ch.x(i) + 20, ch.y(C[i][3]) + 6, str(k + 1), 22, GOLD, 0, 800, 0, "start"); s.fade(nn, t_3 + 0.3 * k)
    gp_ = rbox(s, ch.x(9) - 12, ch.y(3923.8), ch.x(9) + 12, ch.y(3917), GOLD, 0.0, 0.9, 3, 0, "6 5"); s.fade(gp_, t_gp, 0.3)
    gt = s.label(ch.x(9) - 22, ch.y(3920.4) + 7, "GAP", 18, GOLD, 0, 800, 0.06, "end"); s.fade(gt, t_gp + 0.1)
    ob = ob_box(s, ch, 7, 20); s.fade(ob, t_ob, 0.4)
    obt = s.label(ch.x(20), ch.y(3904.2) + 30, "ORDER BLOCK", 20, GOLD, 0, 800, 0.06, "end"); s.fade(obt, t_ob + 0.1)
    rt = ring(s, ch.x(14), ch.y(3912.0) + 4, 16, WHITE); s.pop(rt, t_tp_ + 0.3, 0.35, 0.3)
    tf = s.label(ch.x(14), ch.y(3904.2) + 64, L("1ST RETURN", "กลับมาครั้งแรก"), 18, WHITE, 0, 800, 0.06); s.fade(tf, t_tp_ + 0.4)
    nh = hline(s, ch, 3937, 0, 20, LBLUE, 3); s.fade(nh, t_tg - 0.2, 0.3)
    tp, slb = pos_box(s, ch.x(15) - 10, 890, ch.y(3912.8), ch.y(3937), ch.y(3902.6), t_sl - 0.2)
    e = s.label(890, ch.y(3912.8) - 12, L("ENTRY IDEA: AT THE BLOCK", "ไอเดียจุดเข้า: ที่ BLOCK"), 17, WHITE, 0, 800, 0.04, "end"); s.fade(e, t_sl - 0.1)
    sl_ = s.label(890, ch.y(3902.6) + 26, L("STOP BELOW THE WICK", "STOP ใต้ไส้"), 18, RED, 0, 800, 0.04, "end"); s.fade(sl_, t_sl + 0.1)
    nt = s.label(890, ch.y(3937) - 12, L("TARGET: NEXT HIGH", "เป้า: HIGH ถัดไป"), 18, LBLUE, 0, 800, 0.04, "end"); s.fade(nt, t_tg + 0.1)
    s.label(540, 1262, L("* ILLUSTRATION, NOT A REAL TRADE", "* ภาพตัวอย่าง ไม่ใช่เทรดจริง"), 20, GREY, 1, 600, 0.06)
    captions(s, [(o + 0.1, L("PRICE SWEPT THE LAST LOW", "ราคากวาด LOW ล่าสุด"), WHITE), (t_3 - 0.1, L("3 BIG CANDLES, BOS AND A GAP", "แท่งใหญ่ 3 แท่ง BOS และ GAP"), GOLD),
                 (t_ob - 0.1, L("LAST DOWN CANDLE = ORDER BLOCK", "แท่งลงแท่งสุดท้าย = ORDER BLOCK"), GOLD),
                 (K("ex2") - 0.1, L("1ST RETURN: TAP AND TURN UP", "กลับมาครั้งแรก: แตะแล้วกลับตัวขึ้น"), WHITE),
                 (t_sl - 0.2, L("STOP BELOW THE WICK, TARGET THE NEXT HIGH", "STOP ใต้ไส้ เป้า HIGH ถัดไป"), GREEN)], c, 1352 + 40)

    # 9  save this
    o, c = K("save") - 0.1, K("quiz") - 0.1
    s = S(o, c)
    tag(s, 6)
    s.label(540, 450, L("SAVE THIS", "เซฟไว้"), 64, WHITE, 1, 800, 0.06)
    s.label(540, 530, "ORDER BLOCKS  ·  3 RULES" if not TH() else "ORDER BLOCK  ·  3 กฎ", 28, GOLD, 1, 700, 0.12)
    rows(s, [("LAST OPPOSITE CANDLE BEFORE THE MOVE", "แท่งสวนสีสุดท้าย ก่อนวิ่งแรง", WHITE), ("NEEDS: GAP · BOS · NO TOUCH YET", "ต้องมี: GAP · BOS · ยังไม่ถูกแตะ", WHITE),
             ("ZONE = AREA  ·  BLOCK = ENTRY", "ZONE = พื้นที่  ·  BLOCK = จุดเข้า", GOLD)], [K("s1"), K("s2"), K("s3")], y0=690, dy=150, size=26)
    sc = s.label(540, 1200, L("SCREENSHOT IT", "แคปเก็บไว้"), 26, GREY, 0, 700, 0.2); s.fade(sc, K("s3") + 1.0, 0.4)

    # 10  think along: a block broken with a strong close, price comes back up to it: still support, or flipped? (ep 7)
    o, c = K("quiz") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s, 6)
    hd = s.label(540, 450, L("THINK ALONG", "คิดตาม"), 64, GOLD, 0, 800, 0.06); s.pop(hd, o + 0.15, 0.4, 0.6)
    C = [(58, 60.4, 57.6, 60.0), (60.0, 63.4, 59.6, 63.0), (63.0, 63.6, 61.0, 61.4), (61.4, 66.6, 61.2, 66.2), (66.2, 70.4, 65.8, 70.0),
         (70.0, 70.4, 67.0, 67.4), (67.4, 67.8, 63.8, 64.2), (64.2, 64.6, 61.4, 61.8), (61.8, 62.0, 55.4, 55.8),
         (55.8, 57.2, 55.0, 56.8), (56.8, 59.8, 56.4, 59.4), (59.4, 61.4, 59.0, 61.0)]
    ch = Chart(C, 13, 140, 940, 580, 1080, 50, 74, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    t_cl, t_bk = FW("q", "close", "ปิดแท่ง"), FW("q", "back", "เด้งกลับ")
    reveal(rid, ch, [(o + 0.1, 4), (K("q") + 0.2, 4), (t_cl + 0.3, 8), (t_bk - 0.2, 8), (t_bk + 1.0, 11)], o)
    ob = ob_box(s, ch, 2, 12); s.fade(ob, o + 0.5, 0.35)
    obt = s.label(ch.x(12), ch.y(C[2][1]) - 12, "ORDER BLOCK", 20, GOLD, 0, 800, 0.06, "end"); s.fade(obt, o + 0.6)
    rc = ring(s, ch.x(8), ch.y(C[8][3]), 22, RED); s.pop(rc, t_cl + 0.4, 0.35, 0.3)
    ct = s.label(ch.x(8) - 30, ch.y(C[8][3]) + 50, L("STRONG CLOSE BELOW", "ปิดแท่งแรงใต้ BLOCK"), 18, RED, 0, 800, 0.06, "end"); s.fade(ct, t_cl + 0.5)
    rq = ring(s, ch.x(11), ch.y(C[11][1]), 22, WHITE); s.pop(rq, t_bk + 1.0, 0.35, 0.3)
    t_su, t_fl = FW("ask", "support", "แนวรับ"), FW("ask", "flipped", "สลับ")
    p1 = s.pill(300, 1200, L("STILL SUPPORT", "ยังเป็นแนวรับ"), "#1b1e23", WHITE, 30, 0, False); s.pop(p1, t_su, 0.35, 0.5)
    p3 = s.pill(780, 1200, L("FLIPPED", "สลับบทบาท"), "#1b1e23", WHITE, 30, 0, False); s.pop(p3, t_fl, 0.35, 0.5)
    q = s.label(540, 1212, "?", 60, GOLD, 0, 800, 0); s.pop(q, t_fl + 0.4, 0.4, 0.5)
    cm = s.label(540, 1300, L("COMMENT YOUR ANSWER  ·  ANSWER IN EP 7", "ตอบในคอมเมนต์  ·  เฉลยตอนหน้า"), 26, GOLD, 0, 800, 0.08); s.fade(cm, K("ans") + 0.1, 0.4)
    captions(s, [(K("q") - 0.1, L("BROKEN WITH A STRONG CLOSE...", "ทะลุลงด้วยการปิดแท่งแรงๆ..."), WHITE),
                 (t_bk - 0.1, L("...THEN PRICE COMES BACK UP", "...แล้วราคาเด้งกลับขึ้นมา"), WHITE),
                 (K("ask") - 0.1, L("STILL SUPPORT, OR FLIPPED?", "ยังเป็นแนวรับ หรือสลับบทบาท?"), GOLD),
                 (FW("ans", "next", "ตอนหน้า") - 0.1, L("NEXT EPISODE: BREAKER BLOCKS", "ตอนหน้า: BREAKER BLOCK"), GOLD)], c, 1352 + 100)
    outro(K("order") - 0.05)
