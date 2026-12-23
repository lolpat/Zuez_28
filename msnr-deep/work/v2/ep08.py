"""EP8 v2: Trendline as a confluence helper (our own working rules, clearly labelled as such)."""
from eng import *

# uptrend, line = 40 + 2*i, wick touches at 1, 5, 9, break at 12
TL = [(43, 46, 41, 45), (45, 48, 42, 47.5), (47.5, 52, 47, 51), (51, 55, 50, 54), (54, 55, 51, 52), (52, 56, 50, 55.5), (55.5, 60, 55, 59),
      (59, 63, 58, 62), (62, 63, 59, 60), (60, 64, 58, 63.5), (63.5, 67, 63, 66), (66, 67, 63, 64), (64, 65, 59, 60), (60, 61, 55, 56)]
LN = lambda i: 40 + 2 * i
# small panels, line = 40 + 3*i, touches at 1, 4, 6
SM = [(42, 46, 41, 45), (45, 48, 43, 47.5), (47.5, 54, 47, 53), (53, 54, 52.2, 52.6), (52.6, 57, 52, 56.5), (56.5, 60, 56, 59), (59, 60, 58, 58.6)]
SL = lambda i: 40 + 3 * i
# example: line = 44 + 4/3*i, RBS level 56 (old A at i3, body close above at i6), touch at i9 where both meet
UC = [(46, 49, 45, 48), (48, 49.5, 45.4, 49), (49, 53, 48, 52), (52, 57, 51, 56), (56, 57, 52, 53), (53, 55, 50.8, 54.5), (54.5, 61, 54, 60),
      (60, 63, 59, 62), (62, 62.5, 57.5, 58), (58, 58.5, 56, 57)]


def tline(p, f, i0, i1, t, col=WHITE, d=0.8, w=4, dash=""):
    return p.poly([(i0, f(i0)), (i1, f(i1))], t, col, d, w, dash)


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, "TRENDLINE", 84, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("A HELPER, NOT A LEVEL", "ตัวช่วย ไม่ใช่ระดับหลัก"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    p = P(s, 170, 910, 640, 1180, 14, 34, 72, o, "XAUUSD 4H  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    p.cs(TL[:12], o + 0.1, 0.12)
    tline(p, LN, 0, 13.6, o + 0.5, WHITE, 1.2)
    for k, i in enumerate((1, 5, 9)):
        p.ring(i, TL[i][2], o + 0.4 + 0.45 * k + 0.6, 14); p.chip(i, TL[i][2] - 4, str(k + 1), o + 0.5 + 0.45 * k + 0.6, GOLD, "#111", 18)
    p.cs(TL[12:13], T("h2"), 0, 12); p.ring(12, 60, T("h2", 0.5), 18)
    p.chip(11.2, 54, L("4 · BREAK", "4 · เบรก"), T("h2", 0.7), RED, "#fff", 20)
    p.cs(TL[13:], T("h2", 1.0), 0, 13)
    p.chip(4.5, 68, L("ONLY A HELPER", "แค่ตัวช่วย"), T("h3", 0.6), GOLD, "#111", 22)


def define(o, c):
    s = section(o, c, "1 · WHAT IT IS", "1 · คืออะไร")
    p = P(s, 170, 910, 600, 1160, 14, 34, 72, o)
    nc = p.chip(4.5, 69, L("NOT A CORE MSNR LEVEL", "ไม่ใช่ระดับหลัก MSNR"), T("def", 0.3), GREY, "#111", 20); out(nc, T("d3", -0.1))
    p.cs(TL[:10], T("d2", 0.1), 0.1)
    for i in (1, 5, 9): p.ring(i, TL[i][2], T("d2", 0.6 + i * 0.08), 14)
    p.txt(3, 41, L("SWING LOWS IN AN UPTREND", "สวิงโลว์ในขาขึ้น"), T("d2", 1.2), LBLUE, 20, dy=30)
    tline(p, LN, 0.5, 5.5, T("d3"), WHITE, 0.6)
    c2 = p.chip(3, 58, L("2 TOUCHES DRAW IT", "แตะ 2 จุด = ลากเส้น"), T("d3", 0.4), WHITE, "#111", 18); out(c2, T("d4", -0.1))
    tline(p, LN, 5.5, 13.6, T("d3", 1.1), WHITE, 0.6, 4, "10 8")
    p.chip(9, 52, L("3RD TOUCH TESTS IT", "แตะครั้งที่ 3 = ทดสอบ"), T("d3", 1.4), GOLD, "#111", 18)
    lv = p.line(58, 2, 13.8, GOLD, T("d4"), L("FRESH LEVEL", "ระดับเฟรช"), w=4, above=True, size=18)
    p.ring(9, 58, T("d4", 0.5), 24)
    p.chip(9, 68, L("LEVEL + LINE = CONFLUENCE", "ระดับ + เส้น = คอนฟลูเอนซ์"), T("d4", 0.8), GOLD, "#111", 18)


def valid(o, c):
    s = section(o, c, "2 · OUR WORKING RULES", "2 · กฎที่เราใช้เอง")
    p = P(s, 170, 910, 640, 1160, 14, 34, 72, o)
    p.chip(6.5, 70, L("OUR RULES · NOT FROM THE SOURCES", "กฎของเรา · ไม่ใช่จากแหล่งข้อมูล"), T("valid", 0.2), GREY, "#111", 18)
    p.cs(TL[:9], T("valid", 0.3), 0.05)
    tline(p, LN, 0, 13.6, T("valid", 0.6), WHITE, 0.8)
    for k, i in enumerate((1, 5)): p.chip(i, TL[i][2] - 4, str(k + 1), T("valid", 1.0 + k * 0.2), GREY, "#111", 16)
    p.cs(TL[9:10], T("v2", 0.1), 0, 9); p.ring(9, 58, T("v2", 0.4), 18)
    w3 = p.chip(9, 54, L("3 · WATCH THIS ONE", "3 · จุดที่ต้องจับตา"), T("v2", 0.6), GOLD, "#111", 18); out(w3, T("v3", -0.1))
    p.cs(TL[10:13], T("v3", 0.1), 0.2, 10)
    p.ring(12, 60, T("v3", 0.8), 18)
    p.chip(9.6, 52, L("BODY CLOSE THROUGH = BROKEN", "BODY ปิดทะลุ = เบรก"), T("v3", 1.0), RED, "#fff", 18)


def fresh(o, c):
    s = section(o, c, "3 · THE BEST SPOT", "3 · จุดที่ดีที่สุด")
    p = P(s, 170, 910, 640, 1160, 10, 40, 72, o)
    p.cs(UC[:9], T("fresh", 0.1), 0.05)
    p.line(56, 3, 9.8, GOLD, T("fresh", 0.5), L("FRESH LEVEL", "ระดับเฟรช"), w=4, above=False, size=18)
    tline(p, lambda i: 44 + 4 / 3 * i, 0, 9.8, T("fresh", 0.8), WHITE, 0.8)
    p.arr(9, 66, 9, 58, T("fresh", 1.4), GOLD, 5, 16)
    p.ring(9, 56, T("f2"), 30)
    p.chip(6.5, 68, L("2 REASONS · 1 PRICE", "2 เหตุผล · 1 ราคา"), T("f2", 0.3), GOLD, "#111", 22)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    m = example(s, UC, 56, 9, 58.6, 55.2, 68, dict(htf="u1", level="u2", touch="u3", conf="u4", entry=("u4", 1.8), stop="u5", target="u6"),
                sell=False, pmin=40, pmax=72, n=13, lvl_i=3, tgt_i=1, lab_lvl=("RBS · FRESH", "RBS · เฟรช"),
                lab_tgt=("NEXT FRESH A", "A เฟรชถัดไป"), lab_stop=("STOP · BELOW WICK + SPREAD", "SL · ใต้ไส้ + สเปรด"))
    tline(m, lambda i: 44 + 4 / 3 * i, 0, 9.6, T("u2", 0.5), WHITE, 0.8, 3)
    m.txt(3.3, 48.5, L("TRENDLINE", "เทรนด์ไลน์"), T("u2", 1.0), WHITE, 16, dy=30)
    m.chip(6.5, 65.5, L("CONFLUENCE", "คอนฟลูเอนซ์"), T("u3", 0.8), GOLD, "#111", 14)


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=8, pmin=36, pmax=68)
    t = T("m1")
    n1 = wr_step(s, a, b, t, ("1 · TRADING THE LINE ALONE", "1 · เทรดเส้นอย่างเดียว"))
    w = a.cs(SM + [(58.6, 59, 53, 54)], t + 0.1, 0.05) + [tline(a, SL, 0, 7.6, t + 0.3, WHITE, 0.6, 3)]
    w += [a.chip(4, 64, L("NO LEVEL", "ไม่มีระดับ"), t + 0.8, RED, "#fff", 15), a.xm(7, 50, t + 1.4, 16)]
    r = b.cs(SM + [(58.6, 63, 58.2, 62)], t + 0.1, 0.05) + [tline(b, SL, 0, 7.6, t + 0.3, WHITE, 0.6, 3)]
    r += list(b.line(58, 2, 7.8, GOLD, t + 0.6, None, w=3)) + [b.ring(6, 58, t + 1.0, 14), b.ok(7, 52, t + 1.4, 16)]
    t = T("m2")
    for i in w + r: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, ("2 · REDRAWING IT UNTIL IT FITS", "2 · ลากใหม่จนกว่าจะพอดี"), n1)
    w = a.cs(SM, t + 0.1, 0.04) + [tline(a, f, 0, 7.6, t + 0.4 + k * 0.4, GREY, 0.4, 2, "6 6")
                                  for k, f in enumerate((lambda i: 37 + 3.5 * i, lambda i: 41 + 2.4 * i, lambda i: 44 + 2 * i))]
    w += [a.chip(3.5, 64, L("REDRAWN ×3", "ลากใหม่ ×3"), t + 1.6, RED, "#fff", 15), a.xm(6, 46, t + 1.9, 16)]
    r = b.cs(SM, t + 0.1, 0.04) + [tline(b, SL, 0, 7.6, t + 0.4, WHITE, 0.6, 3)]
    r += [b.chip(3.5, 64, L("ONE LINE · FIXED", "เส้นเดียว · ไม่ขยับ"), t + 1.0, GOLD, "#111", 15), b.ok(6, 46, t + 1.4, 16)]
    t = T("m3")
    for i in w + r: out(i, t - 0.1)
    wr_step(s, a, b, t, ("3 · TRUSTING THE 5TH TOUCH LIKE THE 3RD", "3 · เชื่อจุดแตะที่ 5 เหมือนที่ 3"), n2)
    for p, good in ((a, False), (b, True)):
        p.cs(SM, t + 0.1, 0.04); tline(p, SL, 0, 7.6, t + 0.3, WHITE, 0.6, 3)
        for k, i in enumerate((0.3, 1.8, 3.3, 4.8, 6.3) if not good else (1, 4, 6)):
            hot = (k == 4) if not good else (k == 2)
            p.chip(i, SL(i) - 4, str(k + 1), t + 0.6 + k * 0.15, (RED if not good else GOLD) if hot else GREY, "#fff" if hot and not good else "#111", 14)
        (p.ok if good else p.xm)(6.5, 66, t + 1.6, 16)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE", "6 · สอนต่างกัน")
    a = P(s, 140, 510, 650, 1100, 8, 36, 68, T("s1"), None, True, WHITE)
    b = P(s, 570, 940, 650, 1100, 8, 36, 68, T("s2"), None, True, GOLD)
    la = s.pill(325, 590, L("LEVELS ONLY", "ใช้แต่ระดับ"), WHITE, "#111", 22, 0, False); s.pop(la, T("s1", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("LINE AS A FILTER", "ใช้เส้นเป็นตัวกรอง"), GOLD, "#111", 22, 0, False); s.pop(lb, T("s2", 0.1), 0.35, 0.6)
    a.cs(SM, T("s1", 0.2), 0.05, glow=False); a.line(58, 2, 7.8, GOLD, T("s1", 0.5), None, w=4); a.ring(6, 58, T("s1", 1.0), 14)
    b.cs(SM, T("s2", 0.2), 0.05, glow=False); b.line(58, 2, 7.8, GOLD, T("s2", 0.5), None, w=4)
    tline(b, SL, 0, 7.6, T("s2", 0.8), WHITE, 0.6, 3); b.ring(6, 58, T("s2", 1.2), 14)
    pick(s, T("pick"), T("p2"), ("KEEP THE RULES FIXED", "ใช้กฎเดิมทุกครั้ง"), 1200)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t):
        tline(p, SL, 0, 4.6, t + 0.3, WHITE, 0.5, 3); p.ring(1, 43, t + 0.7, 10); p.ring(4, 52, t + 0.9, 10)

    def t2(p, t):
        tline(p, SL, 0, 6.6, t + 0.3, WHITE, 0.5, 3); p.ring(6, 58, t + 0.8, 12)

    def t3(p, t):
        tline(p, SL, 0, 6.6, t + 0.3, WHITE, 0.5, 3); p.line(58, 2, 6.8, GOLD, t + 0.5, None, w=3); p.ring(6, 58, t + 0.9, 14)
    tiles(s, [("r1", SM[:5], 36, 64, t1, ("TWO TOUCHES", "แตะ 2 จุด"), ("DRAW IT", "ลากเส้น")),
              ("r2", SM, 36, 64, t2, ("THIRD TOUCH", "แตะครั้งที่ 3"), ("TESTS IT", "คือการทดสอบ")),
              ("r3", SM, 36, 64, t3, ("ONLY AT A", "ใช้เฉพาะที่"), ("FRESH LEVEL", "ระดับเฟรช"))])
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
