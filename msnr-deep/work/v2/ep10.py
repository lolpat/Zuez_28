"""EP10 v2: Storyline and timeframes (three questions, roadblocks, the higher timeframe wins, two timeframe stacks)."""
from eng import *

LINE = [58, 64, 70, 66, 60, 64, 57, 52, 50, 55, 58, 59]       # D1/W1 closes: A 70 (i2), A 64 (i5), V 50 (i8)
NOISE = [(52, 55, 50, 54), (54, 56, 52, 53), (53, 57, 52.5, 56), (56, 57, 53, 54), (54, 58, 53, 57.5), (57.5, 58, 51, 52),
         (52, 54, 49, 50), (50, 51, 45, 46)]
UPC = mk([46, 50, 48, 54, 52, 58, 56, 62], start=44, w=1.2)


def qpill(s, text, t, prev=None):
    if prev: out(prev, t - 0.1)
    p = s.pill(540, 1215, text, GOLD, "#111", 26); s.pop(p, t, 0.35, 0.6)
    return p


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, "STORYLINE", 88, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("THE BIGGER PICTURE", "ภาพใหญ่ของราคา"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    a = P(s, 170, 910, 640, 880, 8, 42, 60, o, "15m  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    a.cs(NOISE[:5], o + 0.1, 0.12)
    a.line(53, 0, 7.3, GOLD, o + 0.4, L("PERFECT LEVEL?", "ระดับสวย?"), w=4, size=18)
    a.cs(NOISE[5:], T("hook", 1.6), 0.25, 5); a.xm(7, 50, T("hook", 2.5), 18)
    b = P(s, 170, 910, 960, 1180, 12, 44, 76, T("h2"), "D1")
    b.closeline([72, 70, 71, 66, 67, 62, 63, 58, 59, 54, 52, 48], T("h2", 0.1), RED, 1.0, 0, 4)
    b.arr(1, 72, 10.5, 48, T("h2", 0.9), RED, 6, 20)
    b.chip(8, 70, L("PUSHING DOWN", "กดลง"), T("h2", 1.2), RED, "#fff", 18)
    pulse_(b.frame, T("h3", 0.4))


def chart(p, t, d=1.0):
    p.closeline(LINE, t, GOLD, d)
    p.txt(2, 70, "A", t + 0.6, GREY, 18, dy=-14); p.txt(5, 64, "A", t + 0.6, GREY, 18, dy=-14)


def define(o, c):
    s = section(o, c, "1 · THREE QUESTIONS", "1 · ถามสามข้อ")
    p = P(s, 170, 910, 620, 1150, 12, 44, 76, o, L("D1 / W1 · LINE CHART", "D1 / W1 · กราฟเส้น"))
    chart(p, T("def", 0.2))
    q = qpill(s, L("1 · WHERE DID PRICE LAST REACT?", "1 · ตอบสนองล่าสุดที่ไหน?"), T("d2"))
    p.ring(8, 50, T("d2", 0.4), 22); p.txt(8, 50, "V", T("d2", 0.6), GOLD, 22, dy=44)
    q = qpill(s, L("2 · CONFIRMED BY A BODY CLOSE?", "2 · BODY ปิดยืนยันไหม?"), T("d3"), q)
    p.cs([(50, 56, 49.5, 55)], T("d3", 0.3), 0, 9); p.ok(10.2, 50, T("d3", 0.9), 16)
    q = qpill(s, L("3 · WHERE IS PRICE GOING NEXT?", "3 · ราคาจะไปไหนต่อ?"), T("d4"), q)
    tg = p.line(64, 5, 11.8, LBLUE, T("d4", 0.4), L("NEXT FRESH A = TARGET", "A เฟรชถัดไป = เป้า"), w=4, dash="10 6", size=18)
    p.arr(11, 59.5, 11, 63.3, T("d4", 0.8), LBLUE, 5, 16)
    pulse_(tg[0], T("d4", 1.6))


def valid(o, c):
    s = section(o, c, "2 · ROADBLOCKS", "2 · สิ่งกีดขวาง")
    p = P(s, 170, 910, 620, 1150, 12, 44, 76, o, "D1")
    chart(p, o + 0.2, 0.6)
    p.line(64, 5, 11.8, LBLUE, o + 0.6, L("TARGET", "เป้า"), w=3, dash="10 6", size=18)
    rb = p.line(61.5, 8.5, 11.8, RED, T("v2", 0.2), L("ROADBLOCK · 4H", "สิ่งกีดขวาง · 4H"), w=4, above=False, size=18)
    p.chip(6.5, 47, L("OPPOSITE LEVEL · ONE TF LOWER", "ระดับฝั่งตรงข้าม · TF เล็กลง 1 ขั้น"), T("v2", 0.6), RED, "#fff", 16)
    p.poly([(11, 59), (11.4, 61.2), (11.8, 58.5)], T("v3", 0.2), WHITE, 0.8, 4)
    p.xm(11.4, 66.5, T("v3", 0.9), 16); pulse_(rb[0], T("v3", 1.0))


def fresh(o, c):
    s = section(o, c, "3 · THE HIGHER TIMEFRAME WINS", "3 · ไทม์เฟรมใหญ่ชนะเสมอ")
    p = P(s, 170, 910, 640, 1150, 10, 44, 72, o)
    p.cs(UPC + [(62, 63, 58, 59)], T("fresh", 0.1), 0.08)
    for k, (lv, w, lab_, t) in enumerate(((64.6, 9, "W1", T("fresh", 0.6)), (62.6, 5, "D1", T("f2", 0.1)), (60.6, 3, "4H", T("f2", 0.5)))):
        p.line(lv, 0, 9.8, GOLD, t, lab_, w=w, side="left", size=18 - k * 2)
    p.chip(4.5, 47, L("THICKER = MORE WEIGHT", "เส้นหนา = น้ำหนักมาก"), T("f2", 0.9), GOLD, "#111", 18)
    p.chip(8.6, 68, L("STACKED = CONFLUENCE", "ซ้อนกัน = คอนฟลูเอนซ์"), T("f2", 1.5), GOLD, "#111", 18)


def use(o, c):
    s = section(o, c, "4 · TOP-DOWN EXAMPLE · NOT A SIGNAL", "4 · ไล่จากบนลงล่าง · ไม่ใช่สัญญาณ")
    w = P(s, 160, 510, 610, 860, 12, 44, 76, T("u1"), "W1 · " + L("STORYLINE", "สตอรี่ไลน์"))
    w.closeline(LINE, T("u1", 0.1), GOLD, 0.8, 0, 4); w.ring(8, 50, T("u1", 0.9), 14)
    w.cs([(50, 56, 49.5, 55)], T("u1", 1.2), 0, 9, glow=False)
    w.line(64, 5, 11.8, LBLUE, T("u2"), L("TARGET", "เป้า"), w=3, dash="8 6", size=16)
    d = P(s, 570, 920, 610, 860, 8, 44, 70, T("u3"), "D1 · " + L("MAP", "แผนที่"))
    d.cs(mk([50, 54, 52, 57, 55, 59], start=48, w=1), T("u3", 0.1), 0.06, glow=False)
    d.line(64, 0, 7.8, LBLUE, T("u3", 0.3), None, w=2, dash="8 6")
    d.line(61.5, 3, 7.3, RED, T("u3", 0.5), L("ROADBLOCK", "สิ่งกีดขวาง"), w=3, above=False, size=15)
    h4 = P(s, 160, 510, 950, 1200, 8, 44, 70, T("u4"), "4H · " + L("LEVELS", "ระดับ"))
    h4.cs(mk([52, 56, 60, 57, 59, 56, 54.5], start=50, w=1), T("u4", 0.1), 0.06, glow=False)
    h4.line(56, 1.5, 7.3, GOLD, T("u4", 0.5), L("FRESH LEVEL", "ระดับเฟรช"), w=3, above=False, size=15)
    h4.ring(6, 53.5, T("u4", 1.0), 12)
    h1 = P(s, 570, 920, 950, 1200, 6, 50, 64, T("u5"), "1H · " + L("CONFIRMATION", "ยืนยัน"))
    h1.cs([(60, 61, 57, 57.5), (57.5, 58, 55, 55.5), (55.5, 56, 53, 54), (54, 54.5, 52, 53.2)], T("u5", 0.1), 0.08, glow=False)
    h1.cs([(53, 59.5, 52.6, 59)], T("u5", 0.8), 0, 4)
    h1.chip(2.5, 62.5, L("BULLISH ENGULFING", "แท่งกลืนกินขาขึ้น"), T("u5", 1.1), GOLD, "#111", 14)


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=8, pmin=40, pmax=74)
    t = T("m1")
    n1 = wr_step(s, a, b, t, ("1 · STARTING ON THE 15m CHART", "1 · เริ่มจากกราฟ 15 นาที"))
    w = a.cs(NOISE, t + 0.1, 0.05) + [a.chip(3.5, 70, L("15m FIRST", "เริ่มที่ 15m"), t + 0.5, RED, "#fff", 16), a.xm(6, 64, t + 1.2, 16)]
    r = [b.chip(3.5, 70 - k * 9, lab_, t + 0.4 + k * 0.3, GOLD if k == 0 else WHITE, "#111", 16)
         for k, lab_ in enumerate(("1 · W1 / D1", "2 · 4H", "3 · 1H", "4 · 15m"))] + [b.ok(6.5, 45, t + 1.6, 16)]
    t = T("m2")
    for i in w + r: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, ("2 · TRADING AGAINST THE HIGHER TIMEFRAME", "2 · เทรดสวนไทม์เฟรมใหญ่"), n1)
    w, r = [], []
    for p, good, acc in ((a, False, w), (b, True, r)):
        acc += p.cs(UPC[:6], t + 0.1, 0.05, glow=False)
        acc += list(p.arr(0.3, 46, 4, 66, t + 0.5, UP, 5, 14)) + [p.chip(1.6, 70, L("D1 UP", "D1 ขาขึ้น"), t + 0.6, UP, "#fff", 15)]
        acc += [p.chip(5.5, 70 if not good else 48, L("SELL", "ขาย") if not good else L("BUY", "ซื้อ"), t + 1.0, RED if not good else GOLD,
                       "#fff" if not good else "#111", 16)]
        acc += [(p.ok if good else p.xm)(6.8, 60, t + 1.4, 16)]
    t = T("m3")
    for i in w + r: out(i, t - 0.1)
    wr_step(s, a, b, t, ("3 · IGNORING A ROADBLOCK", "3 · มองข้ามสิ่งกีดขวาง"), n2)
    for p, good in ((a, False), (b, True)):
        p.cs(UPC[:5], t + 0.1, 0.05, glow=False)
        p.line(70, 0, 7.8, LBLUE, t + 0.3, L("TARGET", "เป้า"), w=2, dash="6 6", size=14)
        rb = p.line(60.5, 2, 7.8, RED, t + 0.5 if good else t + 1.1, L("ROADBLOCK", "สิ่งกีดขวาง"), w=3, above=False, size=14)
        if not good:
            p.poly([(4.5, 56), (5.6, 60.3), (6.8, 53)], t + 0.7, WHITE, 0.8, 3); p.xm(6.8, 66, t + 1.4, 16)
        else:
            p.chip(5.5, 50, L("MARKED · PLANNED", "มาร์กแล้ว · วางแผนแล้ว"), t + 0.9, GOLD, "#111", 14); p.ok(6.8, 66, t + 1.4, 16)


def disagree(o, c):
    s = section(o, c, "6 · TIMEFRAME STACKS DIFFER", "6 · การเรียงไทม์เฟรมต่างกัน")
    A_ = [("MONTHLY", "รายเดือน"), ("WEEKLY · STORYLINE", "รายสัปดาห์ · สตอรี่ไลน์"), ("DAILY · MAP", "รายวัน · แผนที่"),
          ("4H · LEVELS", "4H · ระดับ"), ("1H · CONFIRMATION", "1H · ยืนยัน"), ("15m / 5m", "15m / 5m")]
    B_ = [("D1 · DIRECTION", "D1 · ทิศทาง"), ("H4 · LEVELS", "H4 · ระดับ"), ("M30 · ENTRY", "M30 · จุดเข้า")]
    ha = s.label(310, 600, L("STACK 1", "แบบที่ 1"), 26, GREY, 0, 800, 0.1); s.fade(ha, T("s1"))
    hb = s.label(770, 600, L("STACK 2", "แบบที่ 2"), 26, GREY, 0, 800, 0.1); s.fade(hb, T("s2"))
    for k, lab_ in enumerate(A_):
        p = s.pill(310, 665 + k * 86, L(*lab_), WHITE if k else GREY, "#111", 22, 0, False); s.pop(p, T("s1", 0.3 + k * 0.6), 0.3, 0.5)
    for k, lab_ in enumerate(B_):
        p = s.pill(770, 665 + k * 172, L(*lab_), GOLD, "#111", 24, 0, False); s.pop(p, T("s2", 0.3 + k * 0.6), 0.3, 0.5)
    pick(s, T("pick"), T("p2"), ("PICK ONE STACK · KEEP IT", "เลือกชุดเดียว · ใช้ตลอด"), 1215)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t):
        p.closeline([60, 64, 57, 52, 50, 55, 58], t + 0.2, GOLD, 0.6, 0, 3)
        for k, (i, v) in enumerate(((4, 50), (5, 55), (6, 58))): p.chip(i, v + 5, str(k + 1), t + 0.6 + k * 0.2, GOLD, "#111", 14)

    def t2(p, t):
        p.closeline([50, 55, 58, 59], t + 0.2, GOLD, 0.5, 0, 3); p.line(61.5, 1.5, 3.8, RED, t + 0.6, None, w=4); p.line(66, 1.5, 3.8, LBLUE, t + 0.8, None, w=2, dash="5 5")

    def t3(p, t):
        p.arr(0, 48, 2, 70, t + 0.3, GOLD, 7, 22); p.chip(1, 76, "HTF", t + 0.6, GOLD, "#111", 18)
    tiles(s, [("r1", [], 44, 76, t1, ("ASK THE", "ถาม"), ("THREE QUESTIONS", "สามข้อ"), 7),
              ("r2", [], 44, 76, t2, ("MARK THE", "มาร์ก"), ("ROADBLOCKS", "สิ่งกีดขวาง"), 4),
              ("r3", [], 44, 80, t3, ("HIGHER TF", "TF ใหญ่"), ("LEADS", "นำ"), 3)])
    next_up(s, T("next"))


def build():
    k = lambda m: K(m) - 0.1
    hook(0, k("def"))
    define(k("def"), k("valid"))
    valid(k("valid"), k("fresh"))
    fresh(k("fresh"), k("use"))
    use(k("use"), k("m1"))
    mistakes(k("m1"), k("disagree"))
    disagree(k("disagree"), k("recap"))
    recap(k("recap"), k("order"))
    outro(k("order"))
