"""EP5 v2: RBS (resistance becomes support). ep06 (SBR) reuses it mirrored (eng.FLIP) with the words in TM."""
from eng import *
import eng

TM = dict(title="RBS", sub=("RESISTANCE → SUPPORT", "แนวต้าน → แนวรับ"), col=UP,
          ceil=("CEILING", "เพดาน"), floor=("FLOOR", "พื้น"), lvl=("A-LEVEL · OLD CEILING", "ระดับ A · เพดานเดิม"),
          brk=("BODY CLOSE ABOVE", "BODY ปิดเหนือ"), wick=("WICK ABOVE = NOT A BREAK", "ไส้ทะลุ = ไม่ใช่เบรก"),
          holds=("A-LEVEL STILL HOLDS", "ระดับ A ยังอยู่"), name=("RBS", "RBS"),
          ex=dict(lvl=("RBS · NEW FLOOR", "RBS · พื้นใหม่"), tgt=("NEXT FRESH A", "A เฟรชถัดไป"),
                  stop=("STOP · BELOW RETEST WICK + SPREAD", "SL · ใต้ไส้รีเทสต์ + สเปรด"), conf=("BULLISH ENGULFING", "แท่งกลืนกินขาขึ้น"),
                  d1=("UP", "ขาขึ้น", UP)),
          m1=("1 · CALLING A WICK A BREAK", "1 · นับไส้เป็นการเบรก"), m2=("2 · BUYING THE 2ND OR 3RD RETEST", "2 · ซื้อรีเทสต์ครั้งที่ 2-3"),
          m3=("3 · BUYING RIGHT UNDER A FRESH A", "3 · ซื้อใต้ A ที่ยังเฟรช"), act=("BUY", "ซื้อ"), opp=("FRESH A", "A เฟรช"),
          rc=[(("AN", "A-LEVEL"), ("ระดับ", "A")), (("BODY CLOSE", "ABOVE IT"), ("BODY", "ปิดเหนือ")), (("WATCH THE", "FIRST RETEST"), ("จับตา", "รีเทสต์แรก"))])

HOOK = [(40, 46, 38, 45), (45, 54, 44, 53), (53, 61, 52, 60), (60, 62, 51, 52), (52, 53, 45, 47), (47, 55, 46, 54), (54, 59, 53, 58),
        (58, 70, 57, 68), (68, 74, 66, 72), (72, 73, 60.5, 63), (63, 70, 62, 69), (69, 78, 68, 77)]


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, TM["title"], 96, WHITE, 1, 800, 0.04)
    s.label(540, 535, L(*TM["sub"]), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    p = P(s, 170, 910, 640, 1180, 12, 32, 84, o, "XAUUSD 4H  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    p.cs(HOOK[:7], o + 0.1, 0.06)
    lv = p.line(60, 2, 11.8, GOLD, o + 0.5, L(*TM["ceil"]), w=5, side="left")
    p.cs(HOOK[7:9], T("hook", 1.4), 0.3, 7)
    p.recolor(lv[0], TM["col"], T("h2")); out(lv[1], T("h2"))
    p.chip(4.5, 60, L(*TM["name"]), T("h2", 0.2), TM["col"], "#fff", 24, dy=-40)
    p.cs(HOOK[9:], T("h3"), 0.25, 9)
    p.ring(9, 60.5, T("h3", 0.4), 18)
    p.txt(9, 60, L(*TM["floor"]), T("h3", 0.6), TM["col"], 24, dy=60)


def define(o, c):
    s = section(o, c, "1 · DEFINITION", "1 · นิยาม")
    p = P(s, 170, 910, 600, 1160, 12, 32, 84, o)
    p.cs(HOOK[:4], T("def", 0.1), 0.08)
    p.ring(2, 60, T("def", 0.6), 18)
    lv = p.line(60, 2, 11.8, GOLD, T("def", 0.8), L(*TM["lvl"]), w=5, side="right")
    p.cs(HOOK[4:8], T("d2", 0.1), 0.15, 4)
    p.ring(7, 68, T("d2", 0.9), 18)
    p.arr(7.7, 58, 7.7, 67, T("d2", 1.0), TM["col"], 5, 16)
    p.chip(5.0, 74, L(*TM["brk"]), T("d2", 1.2), TM["col"], "#fff", 20)
    p.recolor(lv[0], TM["col"], T("d3")); out(lv[1], T("d3"))
    p.cs(HOOK[8:10], T("d3", 0.2), 0.3, 8)
    p.ring(9, 60.5, T("d3", 0.9), 18)
    p.txt(10.2, 60, L(*TM["floor"]), T("d3", 1.0), TM["col"], 26, dy=-16)


def valid(o, c):
    s = section(o, c, "2 · WHAT COUNTS AS A BREAK", "2 · อะไรนับเป็นการเบรก")
    p = P(s, 170, 910, 620, 1160, 11, 32, 84, o)
    base = HOOK[:7]
    p.cs(base, o + 0.15, 0.04)
    lv = p.line(60, 2, 10.8, GOLD, o + 0.4, None, w=5)
    p.chip(5.0, 76, L("ONLY A BODY CLOSE", "นับเฉพาะ BODY ปิด"), T("valid", 0.3), WHITE, "#111", 20)
    p.cs([(58, 66, 56, 57.5)], T("v2", 0.1), 0, 7)
    p.ring(7, 66, T("v2", 0.6), 16)
    p.txt(7, 66, L(*TM["wick"]), T("v2", 0.8), GOLD, 22, dy=-36, maxw=360)
    p.cs([(57.5, 58, 50, 51), (51, 53, 47, 52)], T("v3", 0.1), 0.25, 8)
    p.txt(8.5, 60, L(*TM["holds"]), T("v3", 0.7), GOLD, 22, dy=46); p.ok(10, 60, T("v3", 0.9), 18)
    p.cs([(52, 68, 51, 67)], T("v4", 0.1), 0, 10)
    p.recolor(lv[0], TM["col"], T("v4", 0.6))
    p.chip(8.2, 78, L("THE CLOSE DECIDES", "ราคาปิดเป็นตัวตัดสิน"), T("v4", 0.7), TM["col"], "#fff", 20)


def fresh(o, c):
    s = section(o, c, "3 · FRESH AGAIN", "3 · เฟรชอีกครั้ง")
    p = P(s, 170, 910, 620, 1160, 12, 32, 84, o)
    p.cs(HOOK[:9], T("fresh", 0.1), 0.04)
    lv = p.line(60, 2, 11.8, TM["col"], T("fresh", 0.4), None, w=5)
    f = p.chip(10.4, 60, L("FRESH · NEW SIDE", "เฟรช · ฝั่งใหม่"), T("fresh", 0.8), TM["col"], "#fff", 18, dy=-36)
    p.arr(9.5, 71, 9.5, 63, T("f2", 0.2), GOLD, 5, 16)
    p.chip(6.3, 76, L("FIRST RETEST", "รีเทสต์ครั้งแรก"), T("f2", 0.4), GOLD, "#111", 20)
    p.cs([HOOK[9]], T("f3", 0.1), 0, 9); p.ring(9, 60.5, T("f3", 0.5), 16)
    out(f, T("f3", 0.8)); p.recolor(lv[0], GREY, T("f3", 0.8))
    p.chip(10.4, 60, "UNFRESH", T("f3", 1.0), GREY, "#111", 18, dy=-36)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    cs = [(44, 48, 42, 47), (47, 53, 46, 52), (52, 58, 51, 57), (57, 58.5, 50, 51), (51, 52, 46, 48), (48, 54, 47, 53), (53, 63, 52, 62),
          (62, 68, 61, 67), (67, 72, 66, 71), (71, 72, 64, 65), (65, 66, 60, 61), (61, 62, 56.3, 59)]
    ex = TM["ex"]
    m = example(s, cs, 57, 11, 59, 55.6, 71, dict(htf="u1", level="u2", touch="u3", conf="u4", entry=("u4", 1.8), stop="u5", target="u6"),
                sell=False, pmin=36, pmax=76, n=15, lvl_i=2, tgt_i=8, lab_lvl=ex["lvl"], lab_tgt=ex["tgt"], lab_stop=ex["stop"],
                lab_conf=ex["conf"], d1_lab=ex["d1"])
    m.ring(6, 62, T("u2", 0.6), 16)


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=7, pmin=32, pmax=82)
    t = T("m1")
    n1 = wr_step(s, a, b, t, TM["m1"])
    pre = HOOK[:5]
    w = a.cs(pre + [(47, 66, 46, 57), (57, 58, 46, 48)], t + 0.1, 0.05) + a.line(60, 2, 6.8, GOLD, t + 0.3) + [a.ring(5, 66, t + 0.7, 14), a.xm(6, 74, t + 1.1)]
    r = b.cs(pre + [(47, 66, 46, 64), (64, 70, 62, 68)], t + 0.1, 0.05) + b.line(60, 2, 6.8, TM["col"], t + 0.3) + [b.ok(6, 76, t + 1.1)]
    t = T("m2")
    for i in w + r: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, TM["m2"], n1)
    rt = [(44, 50, 42, 49), (49, 62, 48, 61), (61, 64, 56, 58), (58, 59, 50.5, 55), (55, 62, 54, 60), (60, 61, 50.5, 54), (54, 56, 50.8, 53)]
    w = a.cs(rt, t + 0.1, 0.05) + a.line(50, 0, 6.8, TM["col"], t + 0.3)
    for k, i in enumerate((3, 5, 6)):
        w.append(a.chip(i, 44, str(k + 1), t + 0.6 + k * 0.2, GREY if k else GOLD, "#111", 16))
    w.append(a.chip(5.5, 74, L(*TM["act"]) + " #3", t + 1.3, RED, "#fff", 16)); w.append(a.xm(6, 66, t + 1.6, 16))
    r = b.cs(rt[:4], t + 0.1, 0.05) + b.line(50, 0, 6.8, TM["col"], t + 0.3)
    r.append(b.chip(3, 44, "1", t + 0.6, GOLD, "#111", 16)); r.append(b.chip(4.5, 74, L(*TM["act"]) + " #1", t + 1.3, GOLD, "#111", 16))
    r.append(b.ok(5.5, 64, t + 1.6, 16))
    t = T("m3")
    for i in w + r: out(i, t - 0.1)
    wr_step(s, a, b, t, TM["m3"], n2)
    lowroom = [(44, 50, 42, 49), (49, 58, 48, 57), (57, 59, 51, 52), (52, 53, 50.4, 52.5)]
    a.cs(lowroom, t + 0.1, 0.05); a.line(50, 0, 6.8, TM["col"], t + 0.3); a.line(57, 1, 6.8, RED, t + 0.5, L(*TM["opp"]), size=16)
    a.chip(4.5, 44, L(*TM["act"]), t + 0.8, RED, "#fff", 16); a.xm(5.5, 66, t + 1.3, 16)
    b.cs(lowroom[:1] + [(49, 54, 48, 53), (53, 54, 50.4, 52.5)], t + 0.1, 0.05); b.line(50, 0, 6.8, TM["col"], t + 0.3)
    b.line(76, 1, 6.8, LBLUE, t + 0.5, L(*TM["opp"]), size=16)
    b.chip(4.5, 44, L(*TM["act"]), t + 0.8, GOLD, "#111", 16); b.arr(5, 56, 5, 72, t + 1.0, GOLD, 4, 14); b.ok(6, 66, t + 1.3, 16)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE: THE FLIP", "6 · สอนต่างกัน: การพลิก")
    a = P(s, 140, 510, 650, 1100, 7, 32, 82, T("s1"), None, True, RED)
    b = P(s, 570, 940, 650, 1100, 7, 32, 82, T("s2"), None, True, GOLD)
    la = s.pill(325, 590, L("SETUP GONE", "เซ็ตอัพจบ"), RED, "#fff", 22, 0, False); s.pop(la, T("s1", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("NEW RETEST SETUP", "เซ็ตอัพรีเทสต์ใหม่"), GOLD, "#111", 22, 0, False); s.pop(lb, T("s2", 0.1), 0.35, 0.6)
    cs = HOOK[:3] + [(60, 62, 51, 52), (52, 59, 51, 58), (58, 70, 57, 68)]
    a.cs(cs, T("s1", 0.2), 0.05); a.line(60, 2, 6.8, GOLD, T("s1", 0.3))
    a.ring(5, 68, T("s1", 0.9), 16); a.xm(3.5, 76, T("s1", 1.2), 26)
    b.cs(cs + [(68, 69, 60.5, 64)], T("s2", 0.2), 0.05); b.line(60, 2, 6.8, TM["col"], T("s2", 0.3))
    b.ring(6, 60.5, T("s2", 1.0), 16); b.ok(3.5, 76, T("s2", 1.2), 22)
    pick(s, T("pick"), T("p2"), y=1200)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)
    a_ = HOOK[1:4]

    def t1(p, t): p.line(60, 1, 2.8, GOLD, t + 0.4, None, w=4)

    def t2(p, t):
        lv = p.line(60, 1, 3.8, GOLD, t + 0.3, None, w=4); p.ring(3, 68, t + 0.7, 12); p.recolor(lv[0], TM["col"], t + 0.9)

    def t3(p, t):
        p.line(60, 1, 4.8, TM["col"], t + 0.3, None, w=4); p.ring(4, 60.5, t + 0.8, 12)
    tiles(s, [("r1", a_, 40, 76, t1, *[(x, y) for x, y in zip(TM["rc"][0][0], TM["rc"][0][1])]),
              ("r2", a_ + [(52, 70, 51, 68)], 40, 76, t2, *[(x, y) for x, y in zip(TM["rc"][1][0], TM["rc"][1][1])]),
              ("r3", a_ + [(52, 70, 51, 68), (68, 69, 60.5, 66)], 40, 76, t3, *[(x, y) for x, y in zip(TM["rc"][2][0], TM["rc"][2][1])])])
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
