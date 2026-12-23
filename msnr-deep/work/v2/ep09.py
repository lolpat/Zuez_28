"""EP9 v2: Wick CE (50% of a long wick). Borrowed from ICT, said so on screen."""
from eng import *

# a long upper wick at i3 (body top 61, high 76, CE 68.5); price comes back and turns near the CE
HK = [(48, 53, 47, 52), (52, 57, 51, 56), (56, 61, 55, 60), (60, 76, 59, 61), (61, 62, 54, 55), (55, 56, 49, 50), (50, 55, 49, 54),
      (54, 60, 53, 59), (59, 65, 58, 64), (64, 68.8, 63, 66), (66, 67, 59, 60), (60, 61, 53, 54)]
A = (52, 76, 42, 44)          # bearish, upper wick 52 -> 76, CE 64
B = (48, 58, 32, 56)          # bullish, lower wick 32 -> 48, CE 40
FVG = [(40, 46, 39, 45), (45, 62, 44, 61), (61, 66, 52, 64)]
CS = [(70, 71, 62, 63), (63, 64, 55, 56), (56, 57, 48, 49), (49, 52, 46, 51), (51, 56, 50, 55), (55, 59, 54, 58), (58, 62, 57, 61.5),
      (61.5, 64, 61, 63.5), (63.5, 65.3, 62.5, 63)]


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, "WICK CE", 92, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("THE 50% OF THE WICK", "ห้าสิบเปอร์เซ็นต์ของไส้"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    p = P(s, 170, 910, 640, 1180, 12, 44, 80, o, "XAUUSD 4H  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    p.cs(HK[:9], o + 0.1, 0.1)
    p.zone(61, 76, 3, 11.8, GREY, o + 1.0, 0.1)
    tip = p.line(76, 3, 11.8, GREY, T("h2"), L("WAITING AT THE TIP", "รอที่ปลายไส้"), w=2, dash="8 6", above=True, size=18)
    p.cs(HK[9:], T("hook", 1.6), 0.3, 9)
    p.ring(9, 68.8, T("hook", 2.2), 18)
    p.xm(10.5, 74, T("h2", 0.9), 18)
    ce = p.line(68.5, 3, 11.8, GOLD, T("h3"), "CE · 50%", w=4, dash="10 6", above=True, size=22)
    pulse_(ce[0], T("h3", 0.6))


def define(o, c):
    s = section(o, c, "1 · HOW TO MEASURE IT", "1 · วิธีวัด")
    p = P(s, 200, 880, 600, 1170, 6, 28, 80, o)
    p.chip(2.5, 79, L("ICT IDEA · BORROWED · NOT CORE MSNR", "แนวคิด ICT · ยืมมา · ไม่ใช่แกน MSNR"), T("def", 0.3), GREY, "#111", 18)
    p.cs([A], T("d2", 0.0), 0, 1)
    p.arr(1.6, 52, 1.6, 75.5, T("d2", 0.6), LBLUE, 4, 14)
    p.txt(0.6, 52, L("BODY TOP", "ขอบบนเนื้อ"), T("d2", 0.8), LBLUE, 18, anchor="end", dy=8, maxw=150)
    p.txt(0.6, 76, "HIGH", T("d2", 1.0), LBLUE, 18, anchor="end", dy=8, maxw=150)
    p.cs([B], T("d3", 0.0), 0, 4)
    p.arr(4.6, 32.5, 4.6, 48, T("d3", 0.6), LBLUE, 4, 14)
    p.txt(3.6, 32, "LOW", T("d3", 0.8), LBLUE, 18, anchor="end", dy=8, maxw=150)
    p.txt(3.6, 48, L("BODY BOTTOM", "ขอบล่างเนื้อ"), T("d3", 1.0), LBLUE, 18, anchor="end", dy=8, maxw=150)
    a = p.line(64, 0.3, 1.9, GOLD, T("d4"), None, w=4, dash="10 6")
    b = p.line(40, 3.3, 4.9, GOLD, T("d4", 0.3), None, w=4, dash="10 6")
    p.chip(1.1, 64, "CE 50%", T("d4", 0.5), GOLD, "#111", 20, dy=-30)
    p.chip(4.1, 40, "CE 50%", T("d4", 0.7), GOLD, "#111", 20, dy=30)
    pulse_(a[0], T("d4", 0.9)); pulse_(b[0], T("d4", 1.0))


def valid(o, c):
    s = section(o, c, "2 · WHICH WICKS COUNT", "2 · ไส้แบบไหนที่นับ")
    p = P(s, 200, 880, 620, 1160, 5, 38, 76, o)
    C_ = (50, 70, 43, 44); D_ = (60, 63, 50, 52)
    p.cs([C_], T("valid", 0.2), 0, 1); p.cs([D_], T("valid", 0.5), 0, 3)
    p.chip(1, 74, L("WICK ≥ 50% OF RANGE", "ไส้ ≥ 50% ของแท่ง"), T("v2", 0.5), GOLD, "#111", 18)
    p.line(60, 0.4, 1.6, GOLD, T("v2", 0.9), None, w=3, dash="8 6"); p.ok(1, 40, T("v2", 1.2), 18)
    p.chip(3, 67, L("TOO SMALL", "สั้นเกินไป"), T("v3", 0.4), RED, "#fff", 18); p.xm(3, 46, T("v3", 0.8), 18)
    p.txt(2, 38, L("ONE TOOL'S FILTER", "ตัวกรองของเครื่องมือหนึ่ง"), T("v2", 1.4), GREY, 18, dy=30)


def fresh(o, c):
    s = section(o, c, "3 · A HIGHER-TIMEFRAME REACTION POINT", "3 · จุดตอบสนองบนไทม์เฟรมใหญ่")
    p = P(s, 170, 910, 640, 1160, 12, 44, 80, o, L("D1", "D1"))
    p.cs(HK[:4], T("fresh", 0.1), 0.08)
    p.ring(3, 76, T("fresh", 0.6), 16)
    p.zone(61, 76, 3, 11.8, GREY, T("fresh", 0.8), 0.1)
    p.line(68.5, 3, 11.8, GOLD, T("fresh", 1.1), "CE", w=4, dash="10 6", above=True, size=20)
    p.cs(HK[4:9], T("f2", 0.0), 0.15, 4)
    p.cs(HK[9:], T("f2", 0.9), 0.2, 9)
    p.ring(9, 68.8, T("f2", 1.3), 18)
    p.chip(9.6, 74, L("REACTS NEAR THE MIDDLE", "ตอบสนองใกล้จุดกลาง"), T("f2", 1.5), GOLD, "#111", 18)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    m = example(s, CS, 65, 8, 63, 70.8, 49, dict(htf="u1", level="u2", touch="u3", conf="u4", entry=("u4", 1.8), stop="u5", target="u6"),
                sell=True, pmin=44, pmax=76, n=12, lvl_i=0, tgt_i=2, lab_lvl=("D1 WICK CE · 50%", "CE ไส้ D1 · 50%"),
                lab_tgt=("NEXT FRESH V", "V เฟรชถัดไป"), lab_stop=("STOP · ABOVE WICK HIGH + SPREAD", "SL · เหนือปลายไส้ + สเปรด"))
    m.zone(60, 70, 0, 11.8, GREY, T("u2", 0.3), 0.1)
    m.txt(1.6, 70, L("D1 UPPER WICK", "ไส้บน D1"), T("u2", 0.5), GREY, 16, dy=-12)


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=3, pmin=36, pmax=80)
    t = T("m1")
    n1 = wr_step(s, a, b, t, ("1 · MEASURING THE WHOLE CANDLE", "1 · วัดทั้งแท่ง"))
    w = a.cs([A], t + 0.1, 0, 1) + list(a.arr(1.6, 42.5, 1.6, 75.5, t + 0.5, RED, 4, 12)) + list(a.line(59, 0.3, 2.7, RED, t + 0.8, None, w=3, dash="8 6"))
    w += [a.chip(1, 59, "50%?", t + 1.0, RED, "#fff", 15, dy=-26), a.xm(2.2, 46, t + 1.3, 16)]
    r = b.cs([A], t + 0.1, 0, 1) + list(b.arr(1.6, 52.5, 1.6, 75.5, t + 0.5, LBLUE, 4, 12)) + list(b.line(64, 0.3, 2.7, GOLD, t + 0.8, None, w=3, dash="8 6"))
    r += [b.chip(1, 64, "CE", t + 1.0, GOLD, "#111", 15, dy=-26), b.ok(2.2, 46, t + 1.3, 16)]
    t = T("m2")
    for i in w + r: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, ("2 · A CE ON EVERY SMALL WICK", "2 · มาร์ก CE ทุกไส้เล็ก"), n1)
    small = [(48, 52.5, 47, 50), (50, 55, 49, 52), (52, 56.5, 51, 54), (54, 70, 53, 55), (55, 58, 52, 53), (53, 57, 50, 51)]
    a2 = P(s, 140, 510, 650, 1110, 6, 40, 74, t, None, False); b2 = P(s, 570, 940, 650, 1110, 6, 40, 74, t, None, False)
    a2.cs(small, t + 0.1, 0.05, glow=False); b2.cs(small, t + 0.1, 0.05, glow=False)
    for i, (o_, h, l, c_) in enumerate(small):
        top = max(o_, c_)
        if h - top > 0.5: a2.line((top + h) / 2, i - 0.45, i + 0.45, RED, t + 0.6 + i * 0.12, None, w=3, dash="5 4")
    a2.xm(3, 44, t + 1.5, 16)
    b2.line(62.5, 2.6, 5.8, GOLD, t + 0.8, "CE", w=3, dash="8 6", above=True, size=16); b2.ok(3, 44, t + 1.3, 16)
    t = T("m3")
    out(n2, t - 0.1)
    for i in a2.ids + b2.ids: out(i, t - 0.1)
    wr_step(s, a, b, t, ("3 · A SMALL LTF WICK AGAINST THE HTF STORY", "3 · ไส้เล็ก TF เล็ก สวน TF ใหญ่"))
    a3 = P(s, 140, 510, 650, 1110, 6, 40, 74, t, "15m", False); b3 = P(s, 570, 940, 650, 1110, 6, 40, 74, t, "D1", False)
    a3.cs(small[:3] + [(54, 58, 53, 55.5)], t + 0.1, 0.05, glow=False); a3.line(56.8, 2.6, 5.8, GREY, t + 0.5, "CE", w=2, dash="4 4", size=14)
    a3.chip(4.5, 48, L("SELL?", "ขาย?"), t + 0.8, RED, "#fff", 15)
    a3.arr(0.2, 60, 2.2, 71, t + 1.0, UP, 4, 12); a3.chip(1.2, 72, L("D1 UP", "D1 ขาขึ้น"), t + 1.1, UP, "#fff", 14); a3.xm(4.5, 64, t + 1.5, 16)
    b3.cs(small[:4], t + 0.1, 0.05, glow=False); b3.line(62.5, 2.6, 5.8, GOLD, t + 0.5, "CE", w=3, dash="8 6", above=True, size=16)
    b3.chip(4.3, 48, L("HTF WICK", "ไส้ TF ใหญ่"), t + 0.8, GOLD, "#111", 15); b3.ok(4.5, 66, t + 1.4, 16)


def disagree(o, c):
    s = section(o, c, "6 · SOURCES USE CE DIFFERENTLY", "6 · แต่ละแหล่งใช้ CE ต่างกัน")
    a = P(s, 140, 510, 650, 1100, 4, 36, 70, T("s1"), None, True, WHITE)
    b = P(s, 570, 940, 650, 1100, 3, 36, 80, T("s2"), None, True, GOLD)
    la = s.pill(325, 590, L("ICT · FVG MIDPOINT", "ICT · จุดกลาง FVG"), WHITE, "#111", 20, 0, False); s.pop(la, T("s1", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("WICK CE", "CE ไส้เทียน"), GOLD, "#111", 20, 0, False); s.pop(lb, T("s2", 0.1), 0.35, 0.6)
    a.cs(FVG, T("s1", 0.2), 0.1, 0.5, glow=False)
    a.zone(46, 52, 0.5, 3.4, LBLUE, T("s1", 0.8), 0.2)
    a.line(49, 0.3, 3.6, GOLD, T("s1", 1.1), "CE", w=3, dash="8 6", size=16)
    a.txt(2.0, 52, L("GAP", "ช่องว่าง"), T("s1", 0.9), LBLUE, 16, dy=-14)
    b.cs([A], T("s2", 0.2), 0, 1); b.line(64, 0.3, 2.7, GOLD, T("s2", 0.6), "CE", w=3, dash="8 6", above=True, size=16)
    pick(s, T("pick"), T("p2"), ("BORROWED · TREAT IT THAT WAY", "เครื่องมือที่ยืมมา"), 1200)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t): p.arr(0.3, 52.5, 0.3, 75.5, t + 0.4, LBLUE, 4, 12)

    def t2(p, t): p.line(64, -0.4, 0.4, GOLD, t + 0.4, None, w=4, dash="8 6")

    def t3(p, t): p.line(64, -0.4, 0.4, GOLD, t + 0.4, None, w=4, dash="8 6"); p.chip(0, 80, "D1", t + 0.7, GOLD, "#111", 16)
    tiles(s, [("r1", [A], 38, 84, t1, ("MEASURE", "วัด"), ("ONLY THE WICK", "แค่ไส้")),
              ("r2", [A], 38, 84, t2, ("HALFWAY", "ครึ่งทาง"), ("IS THE CE", "คือ CE")),
              ("r3", [A], 38, 84, t3, ("LONG WICKS", "ไส้ยาว"), ("HIGHER TF", "TF ใหญ่"))])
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
