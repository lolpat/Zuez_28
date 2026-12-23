"""EP12 v2: the full routine (storyline -> fresh level -> confirmation -> entry -> stop -> target), the last episode."""
from eng import *

NAMES = [("CLASSIC A", "CLASSIC A"), ("CLASSIC V", "CLASSIC V"), ("GAP", "GAP"), ("OCL", "OCL"), ("RBS", "RBS"), ("SBR", "SBR"),
         ("QUASIMODO", "ควาซิโมโด"), ("TRENDLINE", "เทรนด์ไลน์"), ("WICK CE", "CE ไส้เทียน"), ("STORYLINE", "สตอรี่ไลน์"),
         ("FRESH / UNFRESH", "เฟรช / อันเฟรช")]
STEPS = [("STORYLINE", "สตอรี่ไลน์"), ("FRESH LEVEL", "ระดับเฟรช"), ("CONFIRMATION", "สัญญาณยืนยัน"), ("ENTRY", "จุดเข้า"),
         ("STOP", "จุดตัดขาดทุน"), ("TARGET", "เป้าหมาย")]
SMARKS = ["def", "d2", "d3", "d4", "d5", "d6"]
CSX = [(50, 53, 49, 52), (52, 57, 51, 56), (56, 64.6, 55, 64), (64, 65, 58, 59), (59, 60, 53, 54), (54, 55, 50, 51), (51, 56, 50.5, 55.5),
       (55.5, 61, 55, 60.5), (60.5, 64.4, 60, 61)]
SIDE = [(55, 57, 53, 56), (56, 57.5, 54, 54.5), (54.5, 56.5, 53.5, 56), (56, 57, 54.2, 55), (55, 56.8, 54, 56.2), (56.2, 57, 54.5, 55),
        (55, 56.5, 53.8, 55.8), (55.8, 57.2, 55, 56.5), (56.5, 57, 54, 54.6), (54.6, 56, 53.6, 55.6)]


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, L("THE FULL ROUTINE", "ขั้นตอนทั้งหมด"), 76, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("ENTRY · STOP · TARGET", "เข้า · SL · เป้า"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    ids = []
    for k, nm in enumerate(NAMES):
        x = (250 + (k % 3) * 290) if k < 9 else (370 + (k - 9) * 340); y = 650 + (k // 3) * 105
        p = s.pill(x, y, f"{k + 1} · {L(*nm)}", WHITE, "#111", 22, 0, False); s.pop(p, o + 0.2 + k * 0.12, 0.3, 0.5); ids.append(p)
    q = s.label(540, 1110, "?", 120, GOLD, 0, 800, 0.04); s.pop(q, T("h2", 0.2), 0.4, 0.6)
    for i in ids: tl(f'tl.to("#{i}", {{opacity: 0.25, duration: 0.4}}, {T("h3"):.3f});')
    out(q, T("h3"))
    r = s.pill(540, 1090, L("1 → 2 → 3 → 4 → 5 → 6", "1 → 2 → 3 → 4 → 5 → 6"), GOLD, "#111", 34); s.pop(r, T("h3", 0.3), 0.4, 0.6)


def define(o, c):
    s = section(o, c, "1 · SIX STEPS IN ORDER", "1 · หกขั้นตามลำดับ")
    for k, (st, mkk) in enumerate(zip(STEPS, SMARKS)):
        p = s.pill(300, 640 + k * 92, f"{k + 1} · {L(*st)}", GOLD if k == 0 else WHITE, "#111", 24, 0, False)
        s.pop(p, T(mkk, 0.05 if k else 0.4), 0.3, 0.5)
    m = P(s, 520, 920, 610, 1150, 10, 46, 68, T("def", 0.4))
    m.arr(0.2, 66, 3.2, 49, T("def", 0.6), RED, 5, 14); m.chip(2.6, 66, L("D1 DOWN", "D1 ขาลง"), T("def", 0.9), RED, "#fff", 14)
    m.cs(CSX[:8], T("d2", 0.1), 0.05, glow=False); m.line(64, 2, 9.8, GOLD, T("d2", 0.5), None, w=3)
    m.cs([CSX[8]], T("d3", 0.1), 0, 8); m.cs([(61, 61.5, 57, 57.5)], T("d3", 0.5), 0, 9, glow=True)
    m.line(57.6, 9.4, 9.8, WHITE, T("d4", 0.1), None, w=3)
    m.line(65.2, 8.4, 9.8, RED, T("d5", 0.1), None, w=3)
    m.line(51, 5, 9.8, LBLUE, T("d6", 0.1), None, w=3, dash="6 5")


def valid(o, c):
    s = section(o, c, "2 · CONFIRMATION OPTIONS", "2 · ทางเลือกของสัญญาณยืนยัน")
    a = P(s, 140, 510, 650, 1110, 7, 52, 68, T("v2"), None, True, GOLD)
    b = P(s, 570, 940, 650, 1110, 8, 52, 68, T("v3"), None, True, WHITE)
    la = s.pill(325, 590, L("4H LIMIT  OR  1H/15m ENGULFING", "ลิมิต 4H หรือ กลืนกิน 1H/15m"), GOLD, "#111", 18, 0, False); s.pop(la, T("v2", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("M30 TURN AFTER H4 REACTION", "M30 กลับตัวหลัง H4 ตอบสนอง"), WHITE, "#111", 18, 0, False); s.pop(lb, T("v3", 0.1), 0.35, 0.6)
    a.cs([(56, 59, 55.5, 58.5), (58.5, 62, 58, 61.5), (61.5, 64, 61, 63.5), (63.5, 65.3, 62.5, 63.2)], T("v2", 0.3), 0.08, glow=False)
    a.line(65, 0, 6.8, GOLD, T("v2", 0.5), L("LIMIT", "ลิมิต"), w=3, size=15)
    a.cs([(63.2, 63.6, 58.5, 59)], T("v2", 1.4), 0, 4); a.zone(58, 65.5, 3, 4.5, GOLD, T("v2", 1.7), 0.12)
    a.line(59, 4.5, 6.8, WHITE, T("v2", 2.2), L("NEXT OPEN", "เปิดแท่งถัดไป"), w=3, above=False, size=15)
    m30 = [(58, 62, 57.5, 61.5), (61.5, 65, 61, 64.5), (64.5, 65.2, 62, 62.5), (62.5, 64, 61.5, 63.5), (63.5, 64, 60, 60.5), (60.5, 61, 57, 57.5)]
    b.chip(1.5, 67, L("H4 REACTED", "H4 ตอบสนองแล้ว"), T("v3", 0.2), GREY, "#111", 15)
    b.cs(m30, T("v3", 0.4), 0.12, glow=False)
    b.line(61.5, 3, 7.8, WHITE, T("v3", 1.2), None, w=2, dash="5 5"); b.ring(4, 60.5, T("v3", 1.5), 12)
    b.chip(5, 55, L("M30 TURNS", "M30 กลับตัว"), T("v3", 1.7), GOLD, "#111", 15)


def rr_bar(p, i0, i1, entry, stop, tgt, t, ok_):
    p.zone(entry, stop, i0, i1, RED, t, 0.35); p.zone(entry, tgt, i0, i1, LBLUE, t + 0.3, 0.3)
    p.line(entry, i0 - 0.3, i1, WHITE, t + 0.1, None, w=3)


def fresh(o, c):
    s = section(o, c, "3 · RISK FILTER", "3 · ตัวกรองความเสี่ยง")
    a = P(s, 140, 510, 650, 1110, 4, 0, 10, T("f2"), None, True, GOLD)
    b = P(s, 570, 940, 650, 1110, 4, 0, 10, T("f2", 2.0), None, True, WHITE)
    la = s.pill(325, 590, L("AT LEAST 1 : 2", "อย่างน้อย 1 : 2"), GOLD, "#111", 22, 0, False); s.pop(la, T("f2", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("SKIP IF TARGET < 1.5 × STOP", "ข้าม ถ้าเป้า < 1.5 × SL"), WHITE, "#111", 20, 0, False); s.pop(lb, T("f2", 2.1), 0.35, 0.6)
    rr_bar(a, 1, 2.6, 3, 1, 7, T("f2", 0.3), True)
    a.txt(0.4, 2, "1", T("f2", 0.6), RED, 30); a.txt(0.4, 5, "2", T("f2", 0.8), LBLUE, 30); a.ok(3.3, 8.6, T("f2", 1.1), 18)
    rr_bar(b, 1, 2.6, 3, 1, 4.2, T("f2", 2.3), False)
    b.txt(0.4, 2, "1", T("f2", 2.5), RED, 30); b.txt(0.4, 3.6, "1.2", T("f2", 2.7), LBLUE, 26)
    b.line(6, 0.6, 3.4, GREY, T("f2", 2.9), "1.5 ×", w=2, dash="5 5", size=16); b.xm(3.3, 8.6, T("f2", 3.2), 18)
    b.chip(1.8, 8.6, L("SKIP", "ข้าม"), T("f2", 3.3), RED, "#fff", 18)


def use(o, c):
    s = section(o, c, "4 · THE ROUTINE ON A CHART · NOT A SIGNAL", "4 · ขั้นตอนบนกราฟ · ไม่ใช่สัญญาณ")
    example(s, CSX, 64, 8, 60.6, 65.2, 51, dict(htf="u1", level="u2", touch="u3", conf=("u3", 0.6), entry="u4", stop="u5", target="u6", rr=("u6", 1.4)),
            sell=True, pmin=46, pmax=68, n=12, lvl_i=2, tgt_i=5, lab_lvl=("FRESH 4H A", "A เฟรช 4H"), lab_tgt=("NEXT FRESH V", "V เฟรชถัดไป"),
            lab_stop=("STOP · WICK TIP + SPREAD", "SL · ปลายไส้ + สเปรด"))


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=11, pmin=46, pmax=68)
    t = T("m1")
    n1 = wr_step(s, a, b, t, ("1 · ENTERING BEFORE CONFIRMATION", "1 · เข้าก่อนมีสัญญาณยืนยัน"))
    w = a.cs(CSX[:8] + [(60.5, 64.4, 60, 64), (64, 67.5, 63.5, 67)], t + 0.1, 0.04, glow=False) + list(a.line(64, 2, 10.8, GOLD, t + 0.3, None, w=3))
    w += [a.chip(7.5, 50, L("SELL AT TOUCH", "ขายตอนแตะ"), t + 0.8, RED, "#fff", 14), a.xm(10, 56, t + 1.3, 16)]
    r = b.cs(CSX + [(61, 61.5, 57, 57.5)], t + 0.1, 0.04, glow=False) + list(b.line(64, 2, 10.8, GOLD, t + 0.3, None, w=3))
    r += [b.chip(7, 50, L("WAIT · ENGULFING", "รอ · กลืนกิน"), t + 0.8, GOLD, "#111", 14), b.ok(10, 56, t + 1.3, 16)]
    t = T("m2")
    for i in w + r: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, ("2 · AN ALREADY UNFRESH LEVEL", "2 · ระดับที่อันเฟรชแล้ว"), n1)
    pre = CSX[:5] + [(54, 64.3, 53, 55)]
    w = a.cs(pre + CSX[6:9], t + 0.1, 0.04, glow=False) + list(a.line(64, 2, 10.8, GREY, t + 0.3, None, w=3))
    w += [a.ring(5, 64.3, t + 0.6, 12), a.chip(6, 50, "UNFRESH", t + 0.8, GREY, "#111", 14), a.xm(10, 56, t + 1.3, 16)]
    r = b.cs(CSX, t + 0.1, 0.04, glow=False) + list(b.line(64, 2, 10.8, GOLD, t + 0.3, None, w=3))
    r += [b.chip(6, 50, "FRESH", t + 0.8, GOLD, "#111", 14), b.ok(10, 56, t + 1.3, 16)]
    t = T("m3")
    for i in w + r: out(i, t - 0.1)
    wr_step(s, a, b, t, ("3 · FAILS THE RISK FILTER", "3 · ไม่ผ่านตัวกรองความเสี่ยง"), n2)
    a3 = P(s, 140, 510, 650, 1110, 4, 0, 10, t, None, False); b3 = P(s, 570, 940, 650, 1110, 4, 0, 10, t, None, False)
    rr_bar(a3, 1, 2.6, 4, 2, 5.2, t + 0.3, False); a3.txt(3.4, 4.6, "1 : 0.6", t + 0.7, RED, 24); a3.xm(1.8, 8.5, t + 1.1, 18)
    rr_bar(b3, 1, 2.6, 4, 2, 9, t + 0.3, True); b3.txt(3.4, 6.5, "1 : 2.5", t + 0.7, LBLUE, 24); b3.ok(1.8, 9.5, t + 1.1, 18)


def disagree(o, c):
    s = section(o, c, "6 · AN EXTRA: THE TIME STOP", "6 · กฎเสริม: หยุดตามเวลา")
    p = P(s, 170, 910, 650, 1100, 12, 50, 62, T("s1"), "M30  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    p.cs(SIDE, T("s1", 0.2), 0.12, glow=False)
    p.line(55.5, 0, 9.8, WHITE, T("s1", 0.3), L("ENTRY", "จุดเข้า"), w=2, size=15)
    p.vline(10.5, T("s1", 1.8), RED, "8 6", 3)
    p.chip(8.6, 60.5, L("200 CANDLES · CLOSE", "200 แท่ง · ปิด"), T("s1", 2.0), RED, "#fff", 16)
    p.arr(0, 52, 10.2, 52, T("s1", 0.6), GREY, 3, 12)
    p.txt(5, 52, L("NOTHING HAPPENS", "ไม่มีอะไรเกิดขึ้น"), T("s1", 1.0), GREY, 16, dy=30)
    p.chip(2.8, 60.5, L("ONE SOURCE ONLY", "มาจากแหล่งเดียว"), T("s2", 0.2), GREY, "#111", 18)
    pick(s, T("pick"), T("p2"), ("WRITE IT DOWN · FOLLOW IT", "เขียนไว้ · ทำตาม"), 1200)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t):
        p.arr(0, 64, 2, 52, t + 0.2, RED, 4, 12); p.line(64, 4, 8.8, GOLD, t + 0.4, None, w=3); p.ring(8, 64.4, t + 0.8, 10)

    def t2(p, t):
        p.line(60.6, 7.5, 8.8, WHITE, t + 0.2, None, w=3); p.line(65.2, 7.5, 8.8, RED, t + 0.4, None, w=3); p.line(51, 5, 8.8, LBLUE, t + 0.6, None, w=3)

    def t3(p, t):
        for k in range(6): p.chip(0, 66 - k * 3.6, str(k + 1), t + 0.2 + k * 0.12, GOLD if k == 0 else WHITE, "#111", 14)
    tiles(s, [("r1", CSX, 46, 68, t1, ("STORYLINE · LEVEL", "สตอรี่ไลน์ · ระดับ"), ("CONFIRMATION", "สัญญาณยืนยัน"), 9),
              ("r2", CSX, 46, 68, t2, ("ENTRY · STOP", "เข้า · SL"), ("TARGET", "เป้าหมาย"), 9),
              ("r3", [], 44, 70, t3, ("SAME ORDER", "ลำดับเดิม"), ("EVERY TIME", "ทุกครั้ง"), 1)])
    next_up(s, T("r3", 1.6))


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
