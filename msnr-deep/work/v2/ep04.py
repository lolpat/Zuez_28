"""EP4 v2: OCL (open-close level), two definitions."""
from eng import *

RUN_BEAR = [(40, 48, 38, 46), (46, 56, 45, 54), (54, 62, 52, 60), (60, 61, 50, 51), (51, 52, 42, 43), (43, 44, 34, 35), (35, 36, 28, 30)]
RUN_BULL = [(32, 34, 27, 28), (28, 38, 27, 37), (37, 47, 36, 46), (46, 56, 45, 55), (55, 64, 54, 63), (63, 66, 58, 60)]
PAIR_BEAR = [(40, 52, 39, 50), (50, 58, 49, 56), (56, 57, 47, 48), (48, 49, 38, 40)]     # C = 48 (candle 2) = O (candle 3)
PAIR_BULL = [(60, 61, 48, 50), (50, 51, 42, 44), (44, 53, 43, 52), (52, 62, 51, 60)]      # C = 52 (candle 2) = O (candle 3)


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, "OCL", 96, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("THE OPEN-CLOSE LEVEL", "ระดับโอเพน-โคลส"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    p = P(s, 170, 910, 640, 1180, 9, 22, 68, o, "XAUUSD 4H  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    p.cs(RUN_BEAR, o + 0.1, 0.07)
    p.zone(26, 63, 2.5, 6.5, WHITE, o + 1.0, 0.0, "8 6")
    p.txt(4.5, 66, L("STRONG RUN", "วิ่งแรง"), o + 1.2, LBL, 22)
    lv = p.line(51, 3, 8.7, GOLD, T("h2"), "OCL", w=5)
    p.ring(3, 51, T("h2", 0.4), 20)
    pulse_(lv[0], T("h2", 1.0))


def define(o, c):
    s = section(o, c, "1 · TWO DEFINITIONS", "1 · นิยาม 2 แบบ")
    v = s.pill(540, 540, L("VERSION 1", "แบบที่ 1"), GOLD, "#111", 24); s.pop(v, T("def", 0.3), 0.35, 0.6)
    p = P(s, 170, 910, 620, 1160, 7, 20, 72, T("def", 0.2))
    p.cs(RUN_BULL, T("d2"), 0.12)
    p.zone(30, 67, 0.55, 4.45, WHITE, T("d2", 0.8), 0.0, "8 6"); p.txt(2.5, 70, L("STRONG SAME-COLOUR RUN", "แท่งสีเดียวกัน วิ่งแรง"), T("d2", 1.0), LBL, 22)
    p.ring(1, 37, T("d3", 0.2), 20)
    p.line(37, 1, 6.8, GOLD, T("d3", 0.5), L("OCL = FIRST CLOSE OF THE RUN", "OCL = ราคาปิดแท่งแรก"), w=5, above=False, size=22)
    p.clear(T("def2", -0.15)); out(v, T("def2", -0.15))
    t = T("def2")
    v = s.pill(540, 540, L("VERSION 2", "แบบที่ 2"), LBLUE, "#111", 24); s.pop(v, t, 0.35, 0.6)
    a = P(s, 140, 510, 640, 1110, 4, 30, 64, t)
    a.cs(PAIR_BEAR, t + 0.1, 0.08)
    a.zone(37, 58, 1.55, 3.45, WHITE, t + 0.6, 0.0, "8 6")
    a.ring(2, 48, T("e2"), 16); a.chip(1.2, 48, "C", T("e2", 0.2), GOLD, "#111", 22)
    a.ring(3, 48, T("e3"), 16); a.chip(3.6, 48, "O", T("e3", 0.2), LBLUE, "#111", 22, dy=0)
    a.line(48, 1.6, 3.9, GOLD, T("e3", 0.6), None, w=5)
    a.arr(3.6, 52, 3.6, 60, T("e4"), RED, 5, 16)
    a.chip(2, 62, L("2 BEARISH = RESISTANCE", "ขาลง 2 แท่ง = แนวต้าน"), T("e4", 0.3), RED, "#fff", 15)
    b = P(s, 570, 940, 640, 1110, 4, 36, 70, T("e5"))
    b.cs(PAIR_BULL, T("e5", 0.1), 0.08)
    b.ring(2, 52, T("e5", 0.6), 16); b.ring(3, 52, T("e5", 0.7), 16)
    b.line(52, 1.6, 3.9, GOLD, T("e5", 0.8), None, w=5)
    b.arr(3.6, 48, 3.6, 40, T("e5", 1.0), UP, 5, 16)
    b.chip(2, 38, L("2 BULLISH = SUPPORT", "ขาขึ้น 2 แท่ง = แนวรับ"), T("e5", 1.2), UP, "#fff", 15)


def valid(o, c):
    s = section(o, c, "2 · OCL vs GAP", "2 · OCL ต่างจากแก๊ปยังไง")
    a = P(s, 140, 510, 650, 1100, 3, 20, 70, o, None, True, WHITE)
    b = P(s, 570, 940, 650, 1100, 3, 20, 70, o, None, True, GOLD)
    la = s.pill(325, 590, "GAP", WHITE, "#111", 24, 0, False); s.pop(la, T("valid", 0.2), 0.35, 0.6)
    lb = s.pill(755, 590, "OCL", GOLD, "#111", 24, 0, False); s.pop(lb, T("valid", 0.4), 0.35, 0.6)
    a.cs([(28, 42, 26, 40), (46, 60, 45, 58), (58, 62, 54, 56)], T("v2", 0.1), 0.1)
    a.arr(0.6, 40.5, 0.6, 45.5, T("v2", 0.7), WHITE, 4, 14)
    a.zone(40, 46, 0, 2.8, WHITE, T("v2", 0.9), 0.3)
    a.chip(1.5, 66, L("PRICE JUMPS", "ราคากระโดด"), T("v2", 1.1), WHITE, "#111", 17)
    b.cs([(28, 42, 26, 40), (40, 56, 39, 54), (54, 58, 50, 52)], T("v3", 0.1), 0.1)
    b.ring(0, 40, T("v3", 0.6), 14); b.ring(1, 40, T("v3", 0.7), 14)
    b.line(40, 0, 2.8, GOLD, T("v3", 0.9), None, w=5)
    b.chip(1.5, 66, L("THE CLOSE-OPEN LINE", "เส้นปิด-เปิด"), T("v3", 1.1), GOLD, "#111", 17)


def fresh(o, c):
    s = section(o, c, "3 · FRESH · BROKEN", "3 · เฟรช · เบรก")
    p = P(s, 170, 910, 620, 1160, 11, 20, 74, o)
    cs = [(40, 52, 39, 50), (50, 58, 49, 56), (56, 57, 47, 48), (48, 49, 38, 40), (40, 41, 32, 34), (34, 40, 33, 39), (39, 44, 38, 43)]
    p.cs(cs, T("fresh", 0.1), 0.06)
    lv = p.line(48, 2, 10.8, GOLD, T("fresh", 0.4), None, w=5)
    f = p.chip(9.4, 48, "FRESH", T("fresh", 0.7), GOLD, "#111", 22, dy=-36)
    p.cs([(43, 49, 42, 45)], T("fresh", 1.6), 0, 7); p.ring(7, 49, T("fresh", 2.0), 16)
    out(f, T("fresh", 2.2)); p.recolor(lv[0], GREY, T("fresh", 2.2))
    p.chip(9.4, 48, "UNFRESH", T("fresh", 2.4), GREY, "#111", 22, dy=-36)
    p.cs([(45, 47, 44, 46), (46, 58, 45, 56)], T("f2", 0.1), 0.4, 8)
    p.arr(9.6, 50, 9.6, 60, T("f2", 0.8), UP, 5, 16)
    p.chip(6.5, 66, L("BODY CLOSE THROUGH = BROKEN", "BODY ปิดทะลุ = เบรก"), T("f2", 1.0), RED, "#fff", 18)
    cue(T("f2", 0.5), "whoosh-short_2", -24)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    cs = [(50, 55, 49, 54), (54, 62, 53, 61), (61, 70, 60, 69), (69, 70, 63, 64), (64, 65, 57, 58), (58, 59, 50, 51), (51, 52, 44, 45),
          (45, 46, 40, 41), (41, 48, 40.5, 47), (47, 53, 46, 52), (52, 58, 51, 57), (57, 65.5, 56, 62)]
    example(s, cs, 64, 11, 62, 66.3, 41, dict(htf="u1", level="u2", touch="u3", conf="u4", entry=("u4", 1.8), stop="u5", target="u6"),
            sell=True, pmin=34, pmax=74, n=15, lvl_i=3, tgt_i=7, lab_lvl=("FRESH OCL", "OCL ที่ยังเฟรช"),
            lab_tgt=("NEXT FRESH V", "V เฟรชถัดไป"), lab_stop=("STOP · ABOVE WICK + SPREAD", "SL · เหนือไส้ + สเปรด"))


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=6, pmin=20, pmax=72)
    t = T("m1")
    n1 = wr_step(s, a, b, t, ("1 · A WEAK, MIXED RUN", "1 · วิ่งอ่อน สีปนกัน"))
    w = a.cs([(30, 36, 28, 35), (35, 37, 31, 33), (33, 40, 32, 39), (39, 40, 35, 36), (36, 43, 35, 42), (42, 44, 38, 40)], t + 0.1, 0.05)
    w += a.line(35, 0, 5.8, RED, t + 0.5, None, dash="8 6") + [a.xm(2.5, 58, t + 0.9)]
    r = b.cs(RUN_BULL, t + 0.1, 0.05) + b.line(37, 1, 5.8, GOLD, t + 0.5, None, w=5) + [b.ok(2.5, 64, t + 0.9)]
    t = T("m2")
    for i in w: out(i, t - 0.1)
    for i in r[6:]: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, ("2 · THE OPEN OF THE FIRST CANDLE", "2 · ใช้ราคาเปิดแท่งแรก"), n1)
    w = a.cs(RUN_BULL, t + 0.1, 0.05) + a.line(28, 1, 5.8, RED, t + 0.4, "OPEN", dash="8 6", above=False, size=18) + [a.xm(4, 30, t + 0.8)]
    r = b.line(37, 1, 5.8, GOLD, t + 0.4, "CLOSE", w=5, above=False, size=18) + [b.ok(4, 30, t + 0.8)]
    t = T("m3")
    for i in w + r + list(b.cids.values()): out(i, t - 0.1)
    n3 = wr_step(s, a, b, t, ("3 · BUYING AT A BEARISH OCL", "3 · ซื้อที่ OCL ขาลง"), n2)
    a2 = P(s, 140, 510, 650, 1110, 6, 26, 66); b2 = P(s, 570, 940, 650, 1110, 6, 26, 66)
    a2.cs(PAIR_BEAR + [(40, 47.5, 39, 44), (44, 45, 33, 35)], t + 0.1, 0.05)
    a2.line(48, 2, 5.8, GOLD, t + 0.3, None, w=4)
    a2.chip(4.2, 56, "BUY?", t + 0.6, RED, "#fff", 16); a2.xm(5, 30, t + 1.2, 18)
    b2.cs(PAIR_BULL + [(60, 61, 52.5, 56), (56, 64, 55, 63)], t + 0.1, 0.05)
    b2.line(52, 2, 5.8, GOLD, t + 0.3, None, w=4)
    b2.chip(4.2, 44, L("BULLISH OCL → BUY", "OCL ขาขึ้น → ซื้อ"), t + 0.6, GOLD, "#111", 15); b2.ok(5, 68, t + 1.2, 18)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE", "6 · แต่ละคนสอนต่างกัน")
    a = P(s, 140, 510, 650, 1100, 6, 20, 72, T("s1"), None, True, GOLD)
    b = P(s, 570, 940, 650, 1100, 4, 30, 64, T("s2"), None, True, WHITE)
    la = s.pill(325, 590, L("FIRST CLOSE OF THE RUN", "ปิดแท่งแรกของช่วงวิ่ง"), GOLD, "#111", 20, 0, False); s.pop(la, T("s1", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("CLOSE-OPEN PAIR", "คู่ ปิด-เปิด"), WHITE, "#111", 20, 0, False); s.pop(lb, T("s2", 0.1), 0.35, 0.6)
    a.cs(RUN_BULL, T("s1", 0.2), 0.05); a.ring(1, 37, T("s1", 0.7), 14); a.line(37, 1, 5.8, GOLD, T("s1", 0.8), None, w=5)
    b.cs(PAIR_BEAR, T("s2", 0.2), 0.05); b.ring(2, 48, T("s2", 0.7), 14); b.ring(3, 48, T("s2", 0.8), 14)
    b.line(48, 1.6, 3.9, WHITE, T("s2", 0.9), None, w=5)
    pick(s, T("pick"), T("p2"), ("PICK ONE · KEEP IT", "เลือกแบบเดียว · ใช้ตลอด"), 1200)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t):
        p.zone(30, 67, 0.55, 4.45, WHITE, t + 0.5, 0.0, "6 5"); p.line(37, 1, 5.6, GOLD, t + 0.7, None, w=4)

    def t2(p, t):
        p.ring(2, 48, t + 0.5, 12); p.ring(3, 48, t + 0.6, 12); p.line(48, 1.6, 3.8, GOLD, t + 0.8, None, w=4)

    def t3(p, t):
        p.line(48, 0.6, 1.9, RED, t + 0.5, None, w=4); p.line(52, 2.0, 3.6, UP, t + 0.7, None, w=4)
    pair3 = [(56, 57, 47, 48), (48, 49, 38, 40), (44, 53, 43, 52), (52, 62, 51, 60)]
    tiles(s, [("r1", RUN_BULL, 20, 72, t1, ("STRONG", "วิ่งแรง"), ("SAME-COLOUR RUN", "สีเดียวกัน")),
              ("r2", PAIR_BEAR, 30, 64, t2, ("CLOSE", "จากราคาปิด"), ("TO OPEN", "ถึงราคาเปิด")),
              ("r3", pair3, 30, 66, t3, ("BEAR PAIR RESISTS", "คู่ขาลง = ต้าน"), ("BULL PAIR SUPPORTS", "คู่ขาขึ้น = รับ"))])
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
