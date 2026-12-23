"""EP7 v2: Quasimodo (MSNR buy QM step by step, the classic pattern, QM vs head and shoulders)."""
from eng import *

QM = [(64, 66, 57, 58), (58, 59, 49, 50), (50, 58, 49, 57), (57, 65, 56, 64), (64, 65, 57, 58), (58, 59, 51, 52), (52, 53, 46.5, 47),
      (47, 50, 46, 49), (49, 57, 48, 56), (56, 66, 55, 65), (65, 71, 64, 70), (70, 71, 62, 63), (63, 64, 57, 58), (58, 59, 49.4, 53)]
QM_PATH = [(0, 40), (2, 60), (3, 50), (5, 70), (7, 42), (9, 60), (10, 54)]                 # classic (sell) QM, QML at 60
HS_PATH = [(0, 40), (2, 60), (3, 48), (5, 70), (6, 48), (8, 60), (9, 47), (10, 40)]          # head and shoulders, neckline 48


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, "QUASIMODO", 80, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("THE FAILED FLIP", "การพลิกที่ล้มเหลว"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    p = P(s, 170, 910, 640, 1180, 14, 40, 76, o, "XAUUSD 4H  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    p.cs(QM[:6], o + 0.1, 0.05)
    lv = p.line(50, 1, 13.8, GOLD, o + 0.5, None, w=4)
    p.cs(QM[6:8], T("hook", 0.8), 0.3, 6)
    p.chip(7, 42.5, L("BREAK! SELL?", "เบรก! ขาย?"), T("hook", 1.5), RED, "#fff", 18)
    p.cs(QM[8:11], T("h2"), 0.25, 8)
    p.chip(10, 74, L("TRAP", "กับดัก"), T("h2", 1.0), GOLD, "#111", 22)
    p.cs(QM[11:], T("h3"), 0.25, 11); p.ring(13, 49.4, T("h3", 0.8), 18)
    pulse_(lv[0], T("h3", 1.0))


def define(o, c):
    s = section(o, c, "1 · THE MSNR BUY QM", "1 · บาย QM แบบ MSNR")
    p = P(s, 170, 910, 600, 1160, 14, 40, 76, o)
    p.cs(QM[:3], T("d2", 0.1), 0.12); p.ring(1, 50, T("d2", 0.6), 16)
    lv = p.line(50, 1, 13.8, GOLD, T("d2", 0.7), "V", w=4, above=False, side="right")
    c1 = p.chip(1.4, 73, L("1 · V-LEVEL", "1 · ระดับ V"), T("d2", 0.3), GOLD, "#111", 15)
    p.cs(QM[3:7], T("d3", 0.1), 0.12, 3); p.ring(6, 47, T("d3", 0.8), 16)
    p.recolor(lv[0], RED, T("d3", 0.9))
    c2 = p.chip(6.4, 73, L("2 · LOOKS LIKE SBR", "2 · ดูเหมือน SBR"), T("d3", 0.5), RED, "#fff", 15)
    la = p.line(64, 3, 13.8, WHITE, T("d4"), "A", w=3, dash="8 6", above=True)
    p.cs(QM[7:10], T("d4", 0.3), 0.15, 7); p.ring(9, 65, T("d4", 1.0), 16)
    c3 = p.chip(11.5, 73, L("3 · BODY ABOVE A", "3 · BODY ปิดเหนือ A"), T("d4", 0.8), UP, "#fff", 15)
    p.recolor(lv[0], GOLD, T("d5")); out(lv[1], T("d5"))
    p.chip(4.2, 50, L("BUY QM LEVEL", "ระดับ BUY QM"), T("d5", 0.3), GOLD, "#111", 22, dy=40)
    pulse_(lv[0], T("d5", 0.5))
    p.cs(QM[10:13], T("d6", 0.1), 0.2, 10)
    p.arr(12.6, 60, 12.6, 51.5, T("d6", 0.8), GOLD, 5, 16)


def valid(o, c):
    s = section(o, c, "2 · THE CLASSIC PATTERN", "2 · แพทเทิร์นคลาสสิก")
    p = P(s, 170, 910, 620, 1150, 11, 34, 76, o)
    p.poly(QM_PATH[:3], T("valid", 0.2), WHITE, 0.8)
    p.poly(QM_PATH[2:4], T("v2", 0.0), WHITE, 0.6)
    p.txt(2, 60, "H", T("valid", 0.8), LBL, 22, dy=-16); p.txt(5, 70, "HH", T("v2", 0.5), GOLD, 24, dy=-16)
    p.txt(3, 50, "HL", T("v2", 0.7), GOLD, 24, dy=34)
    hl_ = p.line(50, 3, 8.5, GREY, T("v2", 0.9), None, w=2, dash="6 6")
    p.poly(QM_PATH[3:5], T("v3", 0.0), WHITE, 0.6)
    p.txt(7, 42, "LL", T("v3", 0.6), RED, 26, dy=34); p.ring(6.2, 50, T("v3", 0.6), 14)
    q = p.line(60, 2, 10.8, GOLD, T("v4"), "QML", w=5)
    p.poly(QM_PATH[4:], T("v4", 0.5), WHITE, 0.8)
    p.ring(9, 60, T("v4", 1.2), 18); p.txt(7.4, 60, L("RIGHT SHOULDER", "ไหล่ขวา"), T("v4", 1.3), GOLD, 20, dy=-36)


def fresh(o, c):
    s = section(o, c, "3 · THE FIRST RETURN", "3 · กลับมาครั้งแรก")
    p = P(s, 170, 910, 620, 1160, 14, 40, 76, o)
    p.cs(QM[:13], T("fresh", 0.1), 0.04)
    lv = p.line(50, 1, 13.8, GOLD, T("fresh", 0.4), None, w=5)
    f = p.chip(11.8, 50, "FRESH", T("fresh", 0.7), GOLD, "#111", 22, dy=-36)
    p.arr(13, 60, 13, 52, T("fresh", 1.0), GOLD, 5, 16)
    p.cs([QM[13]], T("f2", 0.1), 0, 13); p.ring(13, 49.4, T("f2", 0.5), 16)
    out(f, T("f2", 0.8)); p.recolor(lv[0], GREY, T("f2", 0.8))
    p.chip(11.8, 50, "UNFRESH", T("f2", 1.0), GREY, "#111", 22, dy=-36)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    m = example(s, QM, 50, 13, 53, 45.3, 70, dict(level="u1", touch="u2", conf="u3", entry=("u3", 1.8), stop="u4", target="u5"),
                sell=False, pmin=40, pmax=76, n=17, lvl_i=1, tgt_i=10, lab_lvl=("BUY QM LEVEL", "ระดับ BUY QM"),
                lab_tgt=("NEXT FRESH A", "A เฟรชถัดไป"), lab_stop=("STOP · BELOW THE HEAD", "SL · ใต้หัว"))
    m.line(64, 3, 9.6, WHITE, T("u1", 0.4), "A", w=2, dash="6 6")
    m.ring(6, 47, T("u1", 0.8), 14); m.ring(9, 65, T("u1", 1.1), 14)
    m.txt(7, 46, L("HEAD", "หัว"), T("u4", 0.2), RED, 20, dy=34)


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    t = T("m1")
    n1 = s.label(540, 1210, L("1 · CALLING IT A HEAD AND SHOULDERS", "1 · เรียกว่าหัวและไหล่"), 30, WHITE, 0, 800, 0.06); s.fade(n1, t)
    a = P(s, 140, 510, 650, 1110, 11, 34, 76, t, None, True, WHITE)
    b = P(s, 570, 940, 650, 1110, 11, 34, 76, t, None, True, GOLD)
    la = s.pill(325, 590, L("HEAD & SHOULDERS", "หัวและไหล่"), WHITE, "#111", 20, 0, False); s.pop(la, t + 0.1, 0.35, 0.6)
    lb = s.pill(755, 590, "QUASIMODO", GOLD, "#111", 20, 0, False); s.pop(lb, t + 0.2, 0.35, 0.6)
    a.poly(HS_PATH, t + 0.3, WHITE, 1.4, 4); b.poly(QM_PATH, t + 0.3, GOLD, 1.4, 4)
    a.line(48, 3, 9.6, GREY, t + 1.5, None, w=2, dash="6 6"); b.line(60, 2, 10.6, GOLD, t + 1.5, None, w=2, dash="6 6")
    tm = T("m2")
    b.ring(6.3, 50, tm + 0.3, 14); b.chip(5.6, 38, L("1 · LOW BREAKS", "1 · โลว์เบรก"), tm + 0.4, RED, "#fff", 14)
    b.ring(9, 60, tm + 1.6, 14); b.chip(8.2, 72, L("2 · RIGHT SHOULDER", "2 · ไหล่ขวา"), tm + 1.7, GOLD, "#111", 14)
    a.ring(8, 60, tm + 3.2, 14); a.chip(7.5, 72, L("1 · RIGHT SHOULDER", "1 · ไหล่ขวา"), tm + 3.3, WHITE, "#111", 14)
    a.ring(8.95, 48, tm + 4.6, 14); a.chip(7.6, 38, L("2 · NECKLINE BREAKS", "2 · เบรกเน็คไลน์"), tm + 4.7, RED, "#fff", 14)
    t = T("m3"); out(n1, t - 0.1)
    for i in a.ids + b.ids + [la, lb]: out(i, t - 0.1)
    a2, b2 = wrong_right(s, t, y0=650, y1=1110, n=12, pmin=40, pmax=76)
    wr_step(s, a2, b2, t, ("2 · BUYING BEFORE THE A BREAKS", "2 · ซื้อก่อน A โดนเบรก"))
    a2.cs(QM[:8] + [(49, 55, 48, 53), (53, 54, 44, 45), (45, 46, 41, 42)], t + 0.2, 0.04, glow=False)
    a2.line(64, 3, 11.6, WHITE, t + 0.4, "A", w=2, dash="6 6"); a2.line(50, 1, 11.6, GREY, t + 0.4)
    a2.chip(8, 60, L("BUY?", "ซื้อ?"), t + 1.0, RED, "#fff", 15); a2.xm(10.5, 56, t + 1.6, 16)
    b2.cs(QM[:13], t + 0.2, 0.04, glow=False)
    b2.line(64, 3, 11.6, WHITE, t + 0.4, "A", w=2, dash="6 6"); b2.line(50, 1, 11.6, GOLD, t + 0.4)
    b2.ring(9, 65, t + 1.0, 12); b2.chip(9.5, 74, L("A BROKEN FIRST", "A โดนเบรกก่อน"), t + 1.1, GOLD, "#111", 14)
    b2.ok(11.5, 44, t + 1.6, 16)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE: THE STOP", "6 · สอนต่างกัน: จุด SL")
    a = P(s, 140, 510, 650, 1100, 10, 42, 74, T("s1"), None, True, GOLD)
    b = P(s, 570, 940, 650, 1100, 10, 42, 74, T("s2"), None, True, WHITE)
    la = s.pill(325, 590, L("BEYOND THE HEAD", "เลยหัว"), GOLD, "#111", 20, 0, False); s.pop(la, T("s1", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("BEYOND RIGHT SHOULDER", "เลยไหล่ขวา"), WHITE, "#111", 20, 0, False); s.pop(lb, T("s2", 0.1), 0.35, 0.6)
    for p, t, sl, lab_, wide in ((a, T("s1"), 45.3, L("WIDER", "กว้างกว่า"), True), (b, T("s2"), 48.8, L("TIGHTER", "แคบกว่า"), False)):
        p.cs(QM[5:], t + 0.2, 0.05, glow=False)
        p.line(50, 0, 9.8, GOLD, t + 0.3, None, w=3)
        p.line(53, 8, 9.8, WHITE, t + 0.6, None, w=3)
        p.ring(2 if wide else 8, 46 if wide else 49.4, t + 0.8, 14)
        p.line(sl, 1 if wide else 7.6, 9.8, RED, t + 0.9, None, w=4)
        p.zone(sl, 53, 8, 9.8, RED, t + 1.1, 0.3)
        p.txt(5, sl, lab_, t + 1.2, RED, 20, dy=32)
    pick(s, T("pick"), T("p2"), ("PICK ONE · KEEP IT", "เลือกแบบเดียว · ใช้ตลอด"), 1200)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t):
        lv = p.line(50, 1, 6.8, GOLD, t + 0.3, None, w=4); p.ring(6, 47, t + 0.8, 12); p.recolor(lv[0], RED, t + 1.0)

    def t2(p, t):
        p.line(50, 1, 9.8, GREY, t + 0.2, None, w=2, dash="5 5"); p.line(64, 3, 9.8, WHITE, t + 0.3, None, w=3); p.ring(9, 65, t + 0.8, 12)

    def t3(p, t):
        p.line(50, 1, 13.8, GOLD, t + 0.3, None, w=4); p.ring(13, 49.4, t + 0.9, 12)
    tiles(s, [("r1", QM[:7], 40, 76, t1, ("V-LEVEL", "ระดับ V"), ("BREAKS", "โดนเบรก")),
              ("r2", QM[:10], 40, 76, t2, ("A-LEVEL", "ระดับ A"), ("BREAKS BACK", "โดนเบรกกลับ")),
              ("r3", QM, 40, 76, t3, ("WAIT FOR", "รอราคา"), ("THE RETURN", "กลับมาที่ V"))])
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
