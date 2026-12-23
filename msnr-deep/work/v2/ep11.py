"""EP11 v2: Fresh vs unfresh (a wick decides; the refresh view; three views on unfresh levels)."""
from eng import *

UPTO = [(50, 55, 49, 54), (54, 60, 53, 59), (59, 64, 58, 63), (63, 64, 57, 58), (58, 59, 53, 54), (54, 55, 50, 51)]   # A at 63
TOUCH = [(51, 57, 50, 56), (56, 61, 55, 60), (60, 63.2, 59, 59.5)]
MISS = [(51, 57, 50, 56), (56, 61, 55, 60), (60, 62.2, 59, 59.5)]
C = [(62, 65, 61, 64), (64, 67, 63, 66), (66, 68, 64, 67), (67, 70.6, 65, 66), (66, 67, 60, 61), (61, 62, 57.6, 59), (59, 63, 58.5, 62),
     (62, 64, 59, 60), (60, 61, 55, 56), (56, 57, 52, 53), (53, 54, 50, 51.5), (51.5, 56.5, 51, 56)]


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, L("FRESH VS UNFRESH", "เฟรช กับ อันเฟรช"), 70, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("ONE WICK DECIDES", "ไส้เดียวตัดสิน"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    a = P(s, 140, 510, 650, 1150, 9, 46, 70, o, L("TRADER 1", "คนที่ 1"))
    b = P(s, 570, 940, 650, 1150, 9, 46, 70, o, L("TRADER 2", "คนที่ 2"))
    a.cs(UPTO, o + 0.1, 0.08, glow=False); b.cs(UPTO, o + 0.1, 0.08, glow=False)
    a.line(63, 2, 8.8, GOLD, o + 0.6, None, w=4); b.line(63, 2, 8.8, GOLD, o + 0.6, None, w=4)
    a.cs([(51, 57, 50, 56), (56, 62.9, 55, 61.5), (61.5, 62, 55, 56)], T("h2"), 0.2, 6, glow=False); a.ok(7.5, 50, T("h2", 0.9), 18)
    b.cs([(51, 63.3, 50, 56)], T("hook", 1.0), 0, 6, glow=False)
    b.cs([(56, 62, 55, 61), (61, 68, 60.5, 67.5)], T("h2", 0.8), 0.2, 7, glow=False); b.xm(7.5, 50, T("h2", 1.5), 18)
    b.ring(6, 63.3, T("h3", 0.2), 16); b.chip(4.4, 67, L("ONE WICK", "ไส้เดียว"), T("h3", 0.4), RED, "#fff", 18)


def define(o, c):
    s = section(o, c, "1 · THE RULE", "1 · กฎ")
    p = P(s, 170, 910, 620, 1150, 10, 46, 70, o)
    p.cs(UPTO, T("def", 0.1), 0.08)
    lv = p.line(63, 2, 9.8, GOLD, T("def", 0.6), None, w=5)
    f = p.chip(3.6, 68.6, L("FRESH · FROM THE MOMENT IT FORMS", "เฟรช · ตั้งแต่ตอนเกิด"), T("def", 0.9), GOLD, "#111", 18)
    p.cs(TOUCH, T("d2", 0.1), 0.25, 6); p.ring(8, 63.2, T("d2", 0.9), 18)
    p.txt(8, 63.2, L("A WICK REACHES IT", "ไส้มาแตะ"), T("d2", 1.1), WHITE, 18, dy=-34)
    out(f, T("d3", -0.1)); p.recolor(lv[0], GREY, T("d3"))
    p.chip(5, 66.5, "UNFRESH", T("d3", 0.2), GREY, "#111", 22)


def valid(o, c):
    s = section(o, c, "2 · ONLY A TOUCH COUNTS", "2 · นับเฉพาะการแตะ")
    a = P(s, 140, 510, 650, 1110, 9, 46, 70, T("v2"), None, True, GREY)
    b = P(s, 570, 940, 650, 1110, 9, 46, 70, T("v3"), None, True, GOLD)
    la = s.pill(325, 590, L("WICK TAGS IT", "ไส้แตะ"), GREY, "#111", 22, 0, False); s.pop(la, T("v2", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("NEAR MISS", "เฉียด"), GOLD, "#111", 22, 0, False); s.pop(lb, T("v3", 0.1), 0.35, 0.6)
    a.cs(UPTO + TOUCH, T("v2", 0.2), 0.05, glow=False); la_ = a.line(63, 2, 8.8, GOLD, T("v2", 0.3), None, w=4)
    a.ring(8, 63.2, T("v2", 0.9), 14); a.recolor(la_[0], GREY, T("v2", 1.1)); a.chip(4.5, 67, L("USED", "ใช้แล้ว"), T("v2", 1.2), GREY, "#111", 18)
    b.cs(UPTO + MISS, T("v3", 0.2), 0.05, glow=False); b.line(63, 2, 8.8, GOLD, T("v3", 0.3), None, w=4)
    b.arr(8, 62.3, 8, 62.9, T("v3", 0.9), WHITE, 2, 8)
    b.chip(4.5, 67, L("STILL FRESH", "ยังเฟรช"), T("v3", 1.2), GOLD, "#111", 18)


def fresh(o, c):
    s = section(o, c, "3 · ONE TEACHER'S TWIST", "3 · มุมมองของครูบางคน")
    p = P(s, 170, 910, 620, 1150, 12, 46, 72, o)
    p.cs(UPTO + TOUCH, T("fresh", 0.1), 0.05)
    lv = p.line(63, 2, 11.8, GREY, T("fresh", 0.5), "UNFRESH", w=5, side="left", size=18)
    p.cs([(59.5, 66.5, 59, 66)], T("f2", 0.1), 0, 9); p.ring(9, 66, T("f2", 0.6), 16)
    p.txt(9, 66, L("BODY CLOSE THROUGH", "BODY ปิดทะลุ"), T("f2", 0.7), WHITE, 18, dy=-30)
    p.recolor(lv[0], GOLD, T("f2", 1.2))
    p.chip(10.2, 59.5, L("FRESH AGAIN · NEW SIDE", "เฟรชอีกครั้ง · ฝั่งใหม่"), T("f2", 1.4), GOLD, "#111", 16)
    p.chip(6, 49, L("ONE VIEW · OTHERS DON'T MENTION IT", "มุมมองเดียว · คนอื่นไม่ได้พูดถึง"), T("f3", 0.3), GREY, "#111", 18)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    p = P(s, 170, 910, 620, 1150, 15, 46, 77, T("use"), "XAUUSD 4H  ·  " + L("EXAMPLE ONLY", "ตัวอย่างเท่านั้น"))
    p.cs(C[:8], T("use", 0.2), 0.05)
    lines = [p.line(v, 0, 14.8, WHITE, T("u1", 0.1 + k * 0.25), None, w=3) for k, v in enumerate((70, 58, 50))]
    p.ring(3, 70.6, T("u2", 0.1), 14); p.ring(5, 57.6, T("u2", 0.4), 14)
    p.recolor(lines[0][0], GREY, T("u2", 0.8)); p.recolor(lines[1][0], GREY, T("u2", 0.9))
    p.txt(13.5, 70, "UNFRESH", T("u2", 1.0), GREY, 16, dy=-12); p.txt(13.5, 58, "UNFRESH", T("u2", 1.0), GREY, 16, dy=-12)
    p.recolor(lines[2][0], GOLD, T("u3")); pulse_(lines[2][0], T("u3", 0.3))
    p.txt(13.5, 50, "FRESH", T("u3", 0.4), GOLD, 18, dy=-12)
    p.cs(C[8:11], T("u4", 0.1), 0.25, 8); p.ring(10, 50, T("u4", 0.9), 16)
    p.cs(C[11:], T("u4", 1.6), 0, 11)
    p.chip(12.8, 61, L("CONFIRMATION", "สัญญาณยืนยัน"), T("u4", 1.9), GOLD, "#111", 16)
    p.line(49.2, 10.6, 14.8, RED, T("u5"), L("STOP · BEYOND THE WICK", "SL · เลยไส้"), w=3, above=False, size=16)
    p.line(74, 2, 14.8, LBLUE, T("u5", 0.6), L("TARGET · NEXT FRESH LEVEL", "เป้า · ระดับเฟรชถัดไป"), w=3, dash="8 6", size=16)


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=10, pmin=46, pmax=72)
    t = T("m1")
    n1 = wr_step(s, a, b, t, ("1 · TRADING A LEVEL ALREADY TAGGED", "1 · เทรดระดับที่โดนแตะแล้ว"))
    w = a.cs(UPTO + TOUCH + [(59.5, 66.5, 59, 66)], t + 0.1, 0.04, glow=False) + list(a.line(63, 2, 9.8, GREY, t + 0.3, None, w=3))
    w += [a.ring(8, 63.2, t + 0.6, 12), a.chip(4.5, 68.5, L("SELL #2", "ขาย #2"), t + 0.9, RED, "#fff", 15), a.xm(9, 52, t + 1.4, 16)]
    r = b.cs(UPTO + MISS[:2] + [(60, 63.1, 59, 59.5), (59.5, 60, 54, 55)], t + 0.1, 0.04, glow=False) + list(b.line(63, 2, 9.8, GOLD, t + 0.3, None, w=3))
    r += [b.chip(4.5, 68.5, L("FIRST TOUCH", "แตะครั้งแรก"), t + 0.9, GOLD, "#111", 15), b.ok(9, 52, t + 1.4, 16)]
    t = T("m2")
    for i in w + r: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, ("2 · CALLING A NEAR MISS A TOUCH", "2 · นับการเฉียดว่าแตะ"), n1)
    w = a.cs(UPTO + MISS, t + 0.1, 0.04, glow=False) + list(a.line(63, 2, 9.8, GREY, t + 0.3, None, w=3))
    w += [a.chip(5, 68.5, L("\"TOUCHED\"", "\"แตะแล้ว\""), t + 0.8, RED, "#fff", 15), a.xm(9, 52, t + 1.3, 16)]
    r = b.cs(UPTO + MISS, t + 0.1, 0.04, glow=False) + list(b.line(63, 2, 9.8, GOLD, t + 0.3, None, w=3))
    r += [b.zone(62.2, 63, 7.6, 8.6, GOLD, t + 0.7, 0.3), b.chip(5, 68.5, L("GAP = STILL FRESH", "มีช่องว่าง = ยังเฟรช"), t + 0.9, GOLD, "#111", 15),
          b.ok(9, 52, t + 1.3, 16)]
    t = T("m3")
    for i in w + r: out(i, t - 0.1)
    wr_step(s, a, b, t, ("3 · NOT GREYING OUT USED LEVELS", "3 · ไม่ทำสีเทาระดับที่ใช้แล้ว"), n2)
    for p, good in ((a, False), (b, True)):
        p.cs(C[:10], t + 0.1, 0.04, glow=False)
        for k, v in enumerate((70, 58, 50)):
            col = WHITE if not good else (GOLD if v == 50 else GREY)
            p.line(v, 0, 9.8, col, t + 0.4 + k * 0.15, None, w=3)
        (p.ok if good else p.xm)(9, 66, t + 1.2, 16)
    a.chip(5, 48, L("WHICH ONE?", "อันไหน?"), t + 0.9, RED, "#fff", 15)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE: UNFRESH LEVELS", "6 · สอนต่างกัน: ระดับอันเฟรช")
    specs = [("s1", ("NO NEW TRADE", "ไม่เปิดเทรดใหม่"), RED),
             ("s2", ("WEAKER, NOT DEAD", "อ่อนลง ยังไม่ตาย"), GOLD),
             ("s3", ("BREAKOUT POINT", "จุดเบรกเอาท์"), LBLUE)]
    xs = ((160, 360), (440, 640), (720, 920))
    for k, ((x0, x1), (key, lab_, col)) in enumerate(zip(xs, specs)):
        t = T(key)
        p = P(s, x0, x1, 640, 1060, 9, 46, 72, t, None, True, col)
        p.cs(UPTO + TOUCH, t + 0.1, 0.04, glow=False)
        p.line(63, 2, 8.8, GREY, t + 0.3, None, w=3)
        if k == 0:
            p.xm(7.5, 67.5, t + 0.8, 18)
        elif k == 1:
            p.arr(7.6, 62.5, 8.4, 58, t + 0.8, GOLD, 3, 10); p.txt(4.5, 67, L("SMALLER BOUNCE", "เด้งน้อยลง"), t + 1.0, GOLD, 14)
        else:
            p.cs([(59.5, 68, 59, 67.5)], t + 0.7, 0, 9 - 0.4); p.arr(7.5, 64, 8.4, 70.5, t + 1.0, LBLUE, 3, 10)
        lb = s.label((x0 + x1) / 2, 600, L(*lab_), fit(L(*lab_), 22, 230), col, 0, 800, 0.04); s.fade(lb, t + 0.1)
    pick(s, T("pick"), T("p2"), ("CHOOSE ONE VIEW · KEEP IT", "เลือกมุมมองเดียว · ใช้ตลอด"), 1180)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t): p.line(63, 2, 8.8, GOLD, t + 0.3, None, w=4); p.ring(8, 63.2, t + 0.8, 12)

    def t2(p, t):
        for k, v in enumerate((70, 58)): p.line(v, 0, 9.8, GREY, t + 0.3 + k * 0.2, None, w=3)

    def t3(p, t): p.line(50, 0, 9.8, GOLD, t + 0.3, None, w=5); p.ring(10, 50, t + 0.8, 12)
    tiles(s, [("r1", UPTO + TOUCH, 46, 70, t1, ("FRESH UNTIL", "เฟรชจนกว่า"), ("A WICK TOUCHES", "ไส้จะแตะ")),
              ("r2", C[:6], 46, 76, t2, ("GREY OUT", "ทำสีเทา"), ("USED LEVELS", "ระดับที่ใช้แล้ว"), 10),
              ("r3", C[:11], 46, 76, t3, ("TRADE THE", "เทรดระดับ"), ("UNTOUCHED", "ที่ยังไม่โดนแตะ"), 11)])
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
