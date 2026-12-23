"""EP3 v2: Gap level (three definitions, each drawn on its own chart)."""
from eng import *

V1 = [(30, 44, 28, 42), (46, 60, 45, 58)]          # same colour, close 1 (42) != open 2 (46): band 42-46
V2 = [(56, 58, 40, 42), (48, 62, 47, 60)]          # opens away from the last close (42): line at 42
V3 = [(30, 44, 28, 42), (42, 58, 41, 56)]          # close 1 = open 2 (42): line at 42


def versions(s, t0, dt=0.4, y0=640, y1=1000, marks=None):
    """the three definitions side by side; marks: times when each version's level is drawn"""
    xs = ((160, 360), (440, 640), (720, 920))
    ps = []
    for k, ((x0, x1), cs) in enumerate(zip(xs, (V1, V2, V3))):
        p = P(s, x0, x1, y0, y1, 2, 20, 70, t0, None, True, GOLD)
        p.cs(cs, t0 + 0.1 + k * 0.1, 0.08, glow=False)
        num = s.label((x0 + x1) / 2, y0 - 44, L(f"VERSION {k + 1}", f"แบบที่ {k + 1}"), 24, GOLD, 0, 800, 0.08); s.fade(num, t0 + 0.2)
        p.ids.append(num); ps.append(p)
    if marks:
        a, b, c = marks
        ps[0].zone(42, 46, 0, 1.8, GOLD, a, 0.35)
        ps[1].line(42, 0, 1.8, LBLUE, b, None, w=5)
        ps[2].line(42, 0, 1.8, WHITE, c, None, w=5)
    return ps


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    s.label(540, 470, "GAP LEVEL", 84, WHITE, 1, 800, 0.04)
    s.label(540, 535, L("3 TEACHERS · 3 DEFINITIONS", "ครู 3 คน · นิยาม 3 แบบ"), 32, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    versions(s, o + 0.05, marks=(T("h2"), T("h2", 0.5), T("h2", 1.0)))
    p = s.pill(540, 1180, L("PICK ONE · KEEP IT", "เลือกแบบเดียว · ใช้ตลอด"), GOLD, "#111", 26); s.pop(p, T("h3", 0.2), 0.4, 0.5)


def define(o, c):
    s = section(o, c, "1 · THREE DEFINITIONS", "1 · นิยาม 3 แบบ")
    # version 1
    t = T("def")
    v = s.pill(540, 540, L("VERSION 1", "แบบที่ 1"), GOLD, "#111", 24); s.pop(v, t, 0.35, 0.6)
    p = P(s, 170, 910, 620, 1160, 6, 20, 76, t)
    p.cs([(26, 34, 24, 32), (32, 48, 31, 46), (52, 66, 51, 64), (64, 70, 59, 61), (61, 63, 55, 57)], t + 0.1, 0.07)
    p.zone(30, 68, 0.6, 2.4, GOLD, t + 0.8, 0.0, "8 6"); p.txt(1.5, 70, L("SAME COLOUR", "สีเดียวกัน"), t + 1.0, GOLD, 24)
    p.line(46, 1, 2.0, WHITE, T("d2"), L("CLOSE 1", "CLOSE 1"), side="left", above=False, size=20)
    p.line(52, 2, 3.0, WHITE, T("d2", 0.6), L("OPEN 2", "OPEN 2"), side="right", size=20)
    p.zone(46, 52, 1, 5.8, GOLD, T("d3"), 0.35)
    p.chip(4.5, 49, L("GAP LEVEL", "แก๊ปเลเวล"), T("d3", 0.4), GOLD, "#111", 22, dy=0)
    p.clear(T("def2", -0.15)); out(v, T("def2", -0.15))
    # version 2
    t = T("def2")
    v = s.pill(540, 540, L("VERSION 2", "แบบที่ 2"), LBLUE, "#111", 24); s.pop(v, t, 0.35, 0.6)
    q = P(s, 170, 910, 620, 1160, 6, 20, 76, t)
    q.cs([(38, 54, 36, 52), (52, 53, 42, 44), (50, 62, 49, 60), (60, 66, 57, 64), (64, 65, 58, 60)], t + 0.1, 0.07)
    q.ring(2, 50, t + 0.9, 18)
    q.arr(1.55, 44.5, 1.55, 49.5, t + 1.0, LBLUE, 4, 14)
    q.txt(0.9, 30, L("OPENS AWAY", "เปิดห่าง"), t + 1.2, LBLUE, 22)
    q.line(44, 1, 5.8, LBLUE, T("e2"), L("LEVEL = LAST CLOSE", "ระดับ = ราคาปิดก่อนหน้า"), w=5, above=False, size=22)
    q.clear(T("def3", -0.15)); out(v, T("def3", -0.15))
    # version 3
    t = T("def3")
    v = s.pill(540, 540, L("VERSION 3", "แบบที่ 3"), WHITE, "#111", 24); s.pop(v, t, 0.35, 0.6)
    r = P(s, 170, 910, 620, 1160, 6, 20, 76, t)
    r.cs([(28, 44, 26, 42), (42, 58, 41, 56), (56, 60, 51, 53)], t + 0.1, 0.08)
    r.ring(1, 42, t + 0.9, 18)
    r.line(42, 0, 5.8, WHITE, t + 1.1, L("CLOSE 1 = OPEN 2", "CLOSE 1 = OPEN 2"), w=5, above=False, size=22)
    r.vline(2.5, T("e3"), GREY, "8 8")
    r.txt(2.5, 76, L("NEW WEEK", "สัปดาห์ใหม่"), T("e3"), GREY, 18, dy=-6)
    r.cs([(60, 70, 59, 68)], T("e3", 0.5), 0, 3)
    r.ring(3, 60, T("e3", 0.9), 18)
    r.chip(4.4, 50, L("SOME: ONLY IF IT OPENS AWAY", "บางคน: นับเฉพาะเมื่อเปิดห่าง"), T("e3", 1.2), WHITE, "#111", 17)


def valid(o, c):
    s = section(o, c, "2 · WHEN IT'S CANCELLED", "2 · ถูกยกเลิกเมื่อไหร่")
    a = P(s, 140, 510, 650, 1100, 5, 20, 66, o)
    a.cs([(30, 40, 28, 38), (44, 56, 43, 54), (54, 55, 46, 48)], o + 0.2, 0.08)
    band = a.zone(38, 44, 0, 4.8, GOLD, o + 0.6, 0.35)
    q = a.chip(3.2, 62, "?", T("valid", 0.3), GOLD, "#111", 22)
    out(q, T("v2", -0.1))
    a.cs([(48, 49, 31, 33)], T("v2", 0.2), 0, 3)
    a.recolor(band, RED, T("v2", 0.8)); a.xm(4, 52, T("v2", 0.9))
    a.chip(2.4, 24, L("BODY CLOSE THROUGH = CANCELLED", "BODY ปิดทะลุ = ยกเลิก"), T("v2", 1.1), RED, "#fff", 15)
    b = P(s, 570, 940, 650, 1100, 5, 20, 66, T("v3"))
    b.cs(V3 + [(56, 60, 52, 54)], T("v3", 0.1), 0.08)
    b.line(42, 0, 4.8, GOLD, T("v3", 0.3), None, w=4)
    b.ring(1, 42, T("v3", 0.8), 18)
    b.chip(2.4, 24, L("OPENS AT LEVEL = STILL FRESH", "เปิดที่ระดับ = ยังเฟรช"), T("v3", 1.1), GOLD, "#111", 15)
    b.ok(4, 62, T("v3", 1.4))


def fresh(o, c):
    s = section(o, c, "3 · FRESH vs UNFRESH", "3 · เฟรช vs อันเฟรช")
    p = P(s, 170, 910, 620, 1160, 10, 20, 80, o)
    cs = [(26, 34, 24, 32), (32, 48, 31, 46), (52, 66, 51, 64), (64, 72, 62, 70), (70, 76, 66, 68), (68, 70, 60, 62), (62, 64, 56, 58)]
    p.cs(cs, T("fresh", 0.1), 0.06)
    band = p.zone(46, 52, 1, 9.8, GOLD, T("fresh", 0.4), 0.35)
    f = p.chip(8.4, 58, "FRESH", T("fresh", 0.8), GOLD, "#111", 22)
    p.cs([(58, 60, 49, 56)], T("f2", 0.1), 0, 7)
    p.ring(7, 49, T("f2", 0.6), 18)
    out(f, T("f2", 0.8)); p.recolor(band, GREY, T("f2", 0.8))
    p.chip(8.4, 58, "UNFRESH", T("f2", 1.0), GREY, "#111", 22)
    cue(T("f2", 0.6), "whoosh-short_2", -24)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    cs = [(40, 43, 38, 42), (42, 46, 41, 45), (45, 50, 44, 49), (52, 61, 51, 60), (60, 66, 59, 65), (65, 70, 64, 69),
          (69, 70, 63, 64), (64, 65, 58, 59), (59, 60, 55, 56), (56, 57, 50.5, 54)]
    example(s, cs, None, 9, 54, 49.6, 69, dict(htf="u1", level="u2", touch="u3", conf="u4", entry=("u4", 1.8), stop="u5", target="u6"),
            sell=False, pmin=34, pmax=74, n=14, band=(49, 52), lvl_i=2, tgt_i=5,
            lab_lvl=("FRESH GAP", "แก๊ปที่ยังเฟรช"), lab_tgt=("NEXT FRESH A", "A เฟรชถัดไป"),
            lab_stop=("STOP · BELOW WICK + SPREAD", "SL · ใต้ไส้ + สเปรด"))


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=650, y1=1110, n=4, pmin=20, pmax=72)
    t = T("m1")
    n1 = wr_step(s, a, b, t, ("1 · MIXING THE VERSIONS", "1 · ใช้หลายแบบปนกัน"))
    pair = [(26, 34, 24, 32), (32, 46, 31, 44), (50, 64, 49, 62), (62, 66, 58, 60)]
    w = a.cs(pair, t + 0.1, 0.05) + [a.zone(44, 50, 1, 3.8, GOLD, t + 0.4, 0.3)] + a.line(44, 1, 3.8, LBLUE, t + 0.6) + a.line(50, 2, 3.8, RED, t + 0.8)
    w.append(a.xm(0.6, 60, t + 1.1))
    r = b.cs(pair, t + 0.1, 0.05) + [b.zone(44, 50, 1, 3.8, GOLD, t + 0.4, 0.3), b.ok(0.6, 60, t + 1.1)]
    t = T("m2")
    for i in w + r: out(i, t - 0.1)
    n2 = wr_step(s, a, b, t, ("2 · DIFFERENT COLOURS", "2 · แท่งคนละสี"), n1)
    w = a.cs([(46, 47, 32, 34), (40, 56, 39, 54), (54, 60, 52, 58)], t + 0.1, 0.05) + [a.zone(34, 40, 0, 2.8, GOLD, t + 0.4, 0.3)]
    w.append(a.chip(1.5, 66, L("BEAR + BULL", "ลง + ขึ้น"), t + 0.6, RED, "#fff", 16)); w.append(a.xm(3.3, 40, t + 1.0))
    r = b.cs([(26, 36, 24, 34), (40, 56, 39, 54), (54, 60, 52, 58)], t + 0.1, 0.05) + [b.zone(34, 40, 0, 2.8, GOLD, t + 0.4, 0.3)]
    r.append(b.chip(1.5, 66, L("BULL + BULL", "ขึ้น + ขึ้น"), t + 0.6, GOLD, "#111", 16)); r.append(b.ok(3.3, 40, t + 1.0))
    t = T("m3")
    for i in w + r: out(i, t - 0.1)
    wr_step(s, a, b, t, ("3 · A GAP ALREADY FILLED", "3 · แก๊ปที่โดนเติมแล้ว"), n2)
    a2 = P(s, 140, 510, 650, 1110, 6, 20, 72); b2 = P(s, 570, 940, 650, 1110, 6, 20, 72)
    base = [(26, 34, 24, 32), (32, 44, 31, 42), (48, 60, 47, 58), (58, 64, 54, 56)]
    a2.cs(base + [(56, 57, 43, 50), (50, 52, 40, 46)], t + 0.1, 0.05)
    zb = a2.zone(42, 48, 1, 5.8, GOLD, t + 0.3, 0.3); a2.recolor(zb, GREY, t + 1.0); a2.ring(4, 43, t + 0.9, 16)
    a2.chip(3.2, 66, L("FILLED · UNFRESH", "โดนเติม · อันเฟรช"), t + 1.1, GREY, "#111", 15); a2.xm(5, 30, t + 1.5)
    b2.cs(base + [(56, 58, 50, 52), (52, 53, 48.5, 51)], t + 0.1, 0.05)
    b2.zone(42, 48, 1, 5.8, GOLD, t + 0.3, 0.3); b2.chip(3.2, 66, L("FIRST RETURN", "กลับมาครั้งแรก"), t + 1.1, GOLD, "#111", 15)
    b2.ok(5, 32, t + 1.5)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE", "6 · แต่ละคนสอนต่างกัน")
    versions(s, T("disagree", 0.1), marks=(T("disagree", 0.6), T("disagree", 0.9), T("disagree", 1.2)), y0=620, y1=960)
    ch = s.pill(540, 1080, L("ALSO OVERLAPS WITH THE OCL (EP 4)", "ทับซ้อนกับ OCL ด้วย (ตอนที่ 4)"), LBLUE, "#111", 22); s.pop(ch, T("s1", 0.2), 0.4, 0.5)
    pick(s, T("pick"), T("p2"), ("PICK ONE DEFINITION · KEEP IT", "เลือกนิยามเดียว · ใช้ตลอด"), 1200)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)

    def t1(p, t): p.zone(42, 46, 0, 1.8, GOLD, t + 0.4, 0.4)

    def t2(p, t):
        z = p.zone(42, 46, 0, 2.8, GOLD, t + 0.4, 0.4); p.ring(2, 44, t + 1.0, 14); p.recolor(z, GREY, t + 1.2)

    def t3(p, t):
        for k, (pp, col) in enumerate(((60, GREY), (44, GOLD), (28, GREY))):
            p.line(pp, -0.3, 0.9, col, t + 0.2 + k * 0.15, None, w=6 if col == GOLD else 3, dash="" if col == GOLD else "6 6")
        p.ok(0.3, 52, t + 0.9, 16)
    tiles(s, [("r1", V1, 20, 70, t1, ("SAME-COLOUR", "แท่งสีเดียวกัน"), ("PAIR", "สองแท่ง")),
              ("r2", V1 + [(58, 60, 43, 50)], 20, 70, t2, ("FRESH UNTIL", "เฟรชจนกว่า"), ("A WICK RETURNS", "ไส้จะกลับมา")),
              ("r3", [], 20, 70, t3, ("ONE", "ใช้นิยาม"), ("DEFINITION", "เดียว"))])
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
