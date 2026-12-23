"""EP1 v2: Classic A. Every mark has a chart action."""
from eng import *
import eng

# words that change when this file is reused mirrored (ep02: Classic V)
TM = dict(title="CLASSIC A", peak=("PEAK", "ยอด"), c1=("BULLISH", "ขาขึ้น", UP, "#fff"), c2=("BEARISH", "ขาลง", WHITE, "#111"),
          lvl=("A-LEVEL = THE CLOSE", "A = ราคาปิด"), lvs=("A-LEVEL", "ระดับ A"),
          brk=("BODY CLOSE ABOVE → RBS", "BODY ปิดเหนือ → RBS"), d1=("DOWN", "ขาลง", RED), fa=("FRESH A", "A ที่ยังเฟรช"),
          fv=("FRESH V", "V ที่ยังเฟรช"), eng=("BEARISH ENGULFING", "แท่งกลืนกินขาลง"), tgt=("TARGET: NEXT FRESH V", "เป้า: V เฟรชถัดไป"),
          rc=[(("BULLISH", "CLOSE"), ("ราคาปิด", "แท่งขาขึ้น")), (("FRESH UNTIL", "A WICK TAGS"), ("เฟรชจนกว่า", "ไส้จะแตะ")),
              (("BODY ABOVE", "= RBS"), ("BODY ปิดเหนือ", "= RBS"))])


def hook(o, c):
    s = S(o, c, first=True)
    tag(s)
    t1 = s.label(540, 470, TM["title"], 84, WHITE, 1, 800, 0.04)
    t2 = s.label(540, 535, L("WICK OR CLOSE?", "ไส้เทียน หรือ ราคาปิด?"), 34, GOLD, 1, 800, 0.1)
    subs(s, o, c)
    p = P(s, 170, 910, 640, 1180, 9, 30, 88, o, "XAUUSD 4H  ·  " + L("EXAMPLE", "ตัวอย่าง"))
    p.cs(mk([40, 46, 52, 60, 70, 56, 48, 44, 40], hi={4: 80, 5: 74}), o + 0.1, 0.06)
    p.line(80, 4, 8.7, RED, T("h2"), L("TRADER 1 · WICK", "คนที่ 1 · ไส้เทียน"), dash="12 8")
    p.line(70, 4, 8.7, GOLD, T("h3"), L("TRADER 2 · CLOSE", "คนที่ 2 · ราคาปิด"), above=False)
    p.xm(2.6, 80, T("h4", 0.1)); p.ok(2.6, 70, T("h4", 0.5))
    cue(T("h4", 0.1), "whoosh-short_2", -24)


def define(o, c):
    s = section(o, c, "1 · DEFINITION", "1 · นิยาม")
    p = P(s, 170, 910, 560, 1180, 9, 30, 88, o, "XAUUSD 4H")
    cl = [40, 46, 52, 60, 70, 56, 48, 44, 40]
    line = p.closeline(cl, T("def", 0.1), GOLD, 1.3)
    p.ring(4, 70, T("def", 1.3)); p.txt(4, 70, L(*TM["peak"]), T("def", 1.4), GOLD, 26, dy=-40)
    cs = p.cs(mk(cl, hi={4: 80, 5: 74}), T("d2"), 0.06)
    p.dim([line], T("d2", 0.2), 0.2)
    p.chip(4, 35, L(*TM["c1"][:2]), T("d2", 0.7), *TM["c1"][2:], 20, dx=-52)
    p.chip(5, 35, L(*TM["c2"][:2]), T("d2", 1.2), *TM["c2"][2:], 20, dx=52)
    lv = p.line(70, 4, 8.8, GOLD, T("d3"), L(*TM["lvl"]), w=5)
    pulse_(lv[0], T("d3", 0.8))
    wk = p.line(80, 4, 8.8, RED, T("d4"), L("WICK", "ไส้เทียน"), dash="12 8")
    x1 = p.xm(2.6, 80, T("d4", 0.5))
    p.clear(T("d5", -0.1), ids=wk + [x1])
    z = p.zone(70, 80, 4, 8.8, RED, T("d5", 0.1)); x2 = p.xm(2.6, 75, T("d5", 0.5))
    p.clear(T("d5", 1.6), ids=[z, x2])
    p.chip(6.6, 70, L("ONE PRICE", "ราคาเดียว"), T("d5", 1.8), GOLD, "#111", 22, dy=44)
    pulse_(lv[0], T("d5", 1.9))


def valid(o, c):
    s = section(o, c, "2 · WHEN IT COUNTS", "2 · นับเมื่อไหร่")
    a = P(s, 140, 510, 640, 1100, 7, 20, 88, o, L("CLEAR TURN", "จุดกลับตัวชัด"))
    a.cs(mk([30, 42, 56, 72, 54, 38, 28], hi={3: 78}), T("valid", 0.1), 0.06)
    a.line(72, 3, 6.6, GOLD, T("valid", 0.6), w=4)
    a.arr(0.6, 34, 2.7, 70, T("valid", 0.9), GOLD); a.arr(4.3, 70, 6.2, 34, T("valid", 1.4), GOLD)
    a.ok(5.5, 82, T("valid", 1.9))
    b = P(s, 570, 940, 640, 1100, 7, 20, 88, T("v2"), L("FLAT · CHOPPY", "ยอดแบน แกว่ง"))
    b.cs(mk([52, 58, 54, 59, 55, 58, 53], w=2.5), T("v2", 0.1), 0.06)
    b.line(59, 0, 6.6, GREY, T("v2", 0.6), dash="8 8")
    b.xm(3, 80, T("v2", 0.9), 30)
    a.clear(T("v3", -0.2)); b.clear(T("v3", -0.2))
    p = P(s, 170, 910, 620, 1150, 10, 30, 90, T("v3", 0.1), "XAUUSD 4H")
    cs = mk([40, 50, 62, 70, 58, 50, 46, 64, 80], hi={3: 73, 7: 76})
    p.cs(cs[:7], T("v3", 0.1), 0.05)
    lv = p.line(70, 3, 9.8, GOLD, T("v3", 0.3), L(*TM["lvs"]), w=5)
    p.cs([cs[7]], T("v3", 0.9), 0, 7)
    p.ring(7, 76, T("v3", 1.3)); tt = p.txt(5.2, 84, L("WICK = ONLY A TOUCH", "ไส้ = แค่แตะ"), T("v3", 1.4), GOLD, 24)
    out(tt, T("v4", 0.9))
    p.cs([cs[8]], T("v4", 0.2), 0, 8)
    p.arr(9.2, 66, 9.2, 79, T("v4", 0.7), UP)
    p.recolor(lv[0], UP, T("v4", 0.9)); out(lv[1], T("v4", 0.9))
    p.chip(5.2, 84, L(*TM["brk"]), T("v4", 1.2), UP, "#fff", 20)
    cue(T("v4", 0.2), "whoosh-short_1", -24)


def fresh(o, c):
    s = section(o, c, "3 · FRESH vs UNFRESH", "3 · เฟรช vs อันเฟรช")
    p = P(s, 170, 910, 600, 1160, 11, 30, 82, o, "XAUUSD 4H")
    cs = mk([42, 52, 62, 70, 58, 48, 40, 38, 44, 54, 50], hi={3: 73, 10: 70})
    p.cs(cs[:9], T("fresh", 0.1), 0.06)
    lv = p.line(70, 3, 10.8, GOLD, T("fresh", 0.5), w=5)
    f = p.chip(9.6, 70, "FRESH", T("fresh", 0.9), GOLD, "#111", 22, dy=-36)
    p.txt(6.5, 77, L("NO WICK HAS REACHED IT", "ยังไม่มีไส้ไหนแตะ"), T("fresh", 1.4), LBL, 22, maxw=300)
    p.cs(cs[9:], T("f2", 0.1), 0.5, 9)
    p.ring(10, 70, T("f2", 0.9))
    out(f, T("f2", 1.1)); p.recolor(lv[0], GREY, T("f2", 1.1))
    p.chip(9.6, 70, "UNFRESH", T("f2", 1.3), GREY, "#111", 22, dy=-36)
    cue(T("f2", 0.9), "whoosh-short_2", -24)


def use(o, c):
    s = section(o, c, "4 · FULL EXAMPLE · NOT A SIGNAL", "4 · ตัวอย่างเต็ม · ไม่ใช่สัญญาณ")
    # top row: D1 storyline (left), 1H confirmation (right)
    d = P(s, 160, 480, 560, 700, 8, 45, 86, T("u1"), L("D1 · STORYLINE", "D1 · สตอรี่ไลน์"))
    d.cs(mk([80, 74, 76, 66, 68, 58, 60, 50], start=82, w=1.5), T("u1", 0.1), 0.05, glow=False)
    d.arr(0.3, 84, 7.3, 54, T("u1", 0.7), TM["d1"][2], 5, 18)
    d.chip(5.5, 80, L(*TM["d1"][:2]), T("u1", 1.0), TM["d1"][2], "#fff", 18)
    m = P(s, 170, 910, 800, 1180, 16, 34, 78, T("use"), "XAUUSD 4H  ·  " + L("EXAMPLE ONLY", "ตัวอย่างเท่านั้น"))
    cs = mk([48, 56, 64, 72, 62, 54, 46, 40, 44, 52, 60, 66, 70], hi={3: 74, 12: 73})
    m.cs(cs[:12], T("use", 0.2), 0.05)
    la = m.line(72, 3, 15.8, GOLD, T("u2"), L(*TM["fa"]), w=4)
    lvv = m.line(40, 7, 15.8, LBLUE, T("u2", 0.4), L(*TM["fv"]), w=4, above=False)
    m.cs([cs[12]], T("u2", 1.0), 0, 12)
    m.ring(12, 73, T("u2", 1.5), 20)
    h = P(s, 590, 910, 560, 700, 6, 55, 75, T("u3"), L("1H · CONFIRMATION", "1H · สัญญาณยืนยัน"))
    lt = [(62, 65, 61, 64), (64, 68, 63, 67), (67, 71, 66, 70), (70, 73.5, 69, 71), (71, 72, 63, 63.5)]
    h.cs(lt[:4], T("u3", 0.1), 0.08, glow=False)
    h.cs([lt[4]], T("u3", 0.8), 0, 4)
    h.zone(62.5, 73, 3, 4.5, GOLD, T("u3", 1.1), 0.12)
    h.chip(1.6, 57.5, L(*TM["eng"]), T("u3", 1.3), GOLD, "#111", 16)
    con = s.raw(f'<line id="@ID@" x1="{m.x(12):.0f}" y1="{m.y(73) - 26:.0f}" x2="{h.x(3.5):.0f}" y2="{h.y1 + 28:.0f}" stroke="{GOLD}" '
                f'stroke-width="2" stroke-dasharray="6 6" style="opacity:0"/>', "cn"); s.fade(con, T("u3", 0.4), 0.3, 0.7)
    out(la[1], T("u4", -0.1))
    m.line(70, 12.4, 15.8, WHITE, T("u4"), L("ENTRY · NEXT OPEN", "เข้า · ราคาเปิดถัดไป"), above=False, size=20)
    m.line(74.6, 12.4, 15.8, RED, T("u5"), L("STOP · WICK TIP + SPREAD", "SL · ปลายไส้ + สเปรด"), size=20)
    m.zone(70, 74.6, 12.4, 15.8, RED, T("u5", 0.5), 0.22)
    m.zone(40, 70, 12.4, 15.8, UP, T("u6", 0.2), 0.12)
    m.chip(13.2, 46, L(*TM["tgt"]), T("u6", 0.6), LBLUE, "#111", 18)
    pulse_(lvv[0], T("u6", 0.4))
    note(s, L("RISK : REWARD  ≥  1 : 2", "ความเสี่ยง : ผลตอบแทน  ≥  1 : 2"), T("u7"), 1470, GOLD, 34)


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=640, y1=1110, n=6, pmin=30, pmax=92)
    base = mk([40, 52, 64, 74, 60, 48], hi={3: 84})
    ca = a.cs(base, o + 0.2, 0.05); cb = b.cs(base, o + 0.2, 0.05)
    t = T("m1")
    n1 = s.label(540, 1210, L("1 · THE LINE AT THE WICK", "1 · ลากเส้นที่ไส้เทียน"), 30, WHITE, 0, 800, 0.06); s.fade(n1, t)
    w1 = a.line(84, 3, 5.8, RED, t + 0.2, L("WICK", "ไส้"), dash="10 6") + [a.xm(1, 84, t + 0.6)]
    r1 = b.line(74, 3, 5.8, GOLD, t + 0.4, L("CLOSE", "ราคาปิด"), w=5) + [b.ok(1, 74, t + 0.8)]
    t = T("m2"); out(n1, t - 0.1)
    for i in w1 + r1: out(i, t - 0.1)
    n2 = s.label(540, 1210, L("2 · A ZONE, NOT ONE PRICE", "2 · ลากเป็นโซน ไม่ใช่ราคาเดียว"), 30, WHITE, 0, 800, 0.06); s.fade(n2, t)
    w2 = [a.zone(66, 84, 3, 5.8, RED, t + 0.2, 0.25), a.xm(1, 80, t + 0.6)]
    r2 = b.line(74, 3, 5.8, GOLD, t + 0.4, L("ONE PRICE", "ราคาเดียว"), w=5) + [b.ok(1, 74, t + 0.8)]
    t = T("m3"); out(n2, t - 0.1)
    for i in w2 + r2 + ca + cb: out(i, t - 0.1)
    n3 = s.label(540, 1210, L("3 · SELLING THE TOUCH", "3 · ขายตอนแตะ"), 30, WHITE, 0, 800, 0.06); s.fade(n3, t)
    a2 = P(s, 140, 510, 640, 1110, 8, 30, 92); b2 = P(s, 570, 940, 640, 1110, 8, 30, 92)
    seq = mk([40, 52, 64, 72, 60, 54, 60, 70], hi={3: 75, 7: 74})
    a2.cs(seq + [(70, 88, 69, 86)], t + 0.1, 0.04); a2.line(72, 3, 7.8, GOLD, t + 0.2)
    b2.cs(seq + [(70, 71, 55, 56)], t + 0.1, 0.04); b2.line(72, 3, 7.8, GOLD, t + 0.2)
    a2.chip(5.2, 82, L("SELL ON TOUCH", "ขายตอนแตะ"), t + 0.6, RED, "#fff", 16)
    a2.xm(8, 92, t + 1.4, 18)
    b2.chip(4.8, 84, L("WAIT: ENGULFING", "รอแท่งกลืนกิน"), t + 0.9, GOLD, "#111", 16)
    b2.ok(8, 80, t + 1.6, 18)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE: THE STOP", "6 · สอนต่างกัน: จุด SL")
    rows = [(54, 58, 53, 57), (57, 63, 56, 62), (62, 68, 61, 67), (67, 77, 66, 70), (70, 71, 63, 64)]
    a = P(s, 140, 510, 650, 1100, 6, 48, 86, T("s1"), None, True, GOLD)
    b = P(s, 570, 940, 650, 1100, 6, 48, 86, T("s2"), None, True, WHITE)
    la = s.pill(325, 590, L("RULE A", "กฎ A"), GOLD, "#111", 24, 0, False); s.pop(la, T("s1", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("RULE B", "กฎ B"), WHITE, "#111", 24, 0, False); s.pop(lb, T("s2", 0.1), 0.35, 0.6)
    a.cs(rows, T("s1", 0.2), 0.05); a.line(75, 3, 5.8, GOLD, T("s1", 0.3), w=3)
    a.line(64, 4, 5.8, WHITE, T("s1", 0.5), L("ENTRY", "เข้า"), above=False, size=18)
    a.line(78.2, 3, 5.8, RED, T("s1", 0.9), L("WICK TIP + SPREAD", "ปลายไส้ + สเปรด"), size=17)
    b.cs(rows, T("s2", 0.2), 0.05); b.line(75, 3, 5.8, GOLD, T("s2", 0.3), w=3)
    b.line(64, 4, 5.8, WHITE, T("s2", 0.5), L("ENTRY", "เข้า"), above=False, size=18)
    b.line(80.5, 2.6, 5.8, RED, T("s2", 0.9), L("LOWER-TF HIGH + BUFFER", "จุดสูง TF เล็ก + กันชน"), size=17)
    # the 1.5x filter: two bars
    t = T("s2", 2.2)
    r = rbox(s, 600, 1160, 690, 1186, RED, 0.8, 1, 0); s.fade(r, t)
    g = rbox(s, 600, 1200, 735, 1226, UP, 0.8, 1, 0); s.fade(g, t + 0.4)
    l1 = s.label(705, 1181, L("STOP", "SL"), 20, WHITE, 0, 800, 0.06, "start"); s.fade(l1, t)
    l2 = s.label(750, 1221, L("TARGET ≥ 1.5×", "เป้า ≥ 1.5 เท่า"), 20, WHITE, 0, 800, 0.06, "start"); s.fade(l2, t + 0.4)
    note(s, L("NO SOURCE SHOWS A TESTED WIN RATE", "ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว"), T("pick"), 1470, GREY, 24)
    p = s.pill(540, 1255, L("PICK ONE RULE · KEEP IT", "เลือกกฎเดียว · ใช้ให้สม่ำเสมอ"), GOLD, "#111", 28); s.pop(p, T("p2"), 0.4, 0.5)
    cue(T("p2"), "swell_1", -24)


def recap(o, c):
    s = section(o, c, "SAVE THIS", "เซฟไว้เลย", GOLD)
    xs = [(160, 360), (440, 640), (720, 920)]
    labs = TM["rc"]
    keys = ["r1", "r2", "r3"]
    tiles = [[(50, 74, 48, 70), (70, 73, 52, 55)],
             [(50, 72, 48, 70), (70, 71, 55, 57), (57, 58, 45, 47), (47, 60, 46, 58), (58, 70, 56, 60)],
             [(50, 72, 48, 70), (70, 71, 58, 60), (60, 84, 59, 82)]]
    for k, ((x0, x1), lab_, cs, key) in enumerate(zip(xs, labs, tiles, keys)):
        t = T(key)
        p = P(s, x0, x1, 620, 980, len(cs), 40, 88, t, None, True, GOLD)
        p.cs(cs, t + 0.1, 0.08, glow=False)
        lv = p.line(70, 0, len(cs) - 0.4, GOLD, t + 0.3, w=4)
        if k == 1:
            p.ring(4, 70, t + 1.0, 16); p.recolor(lv[0], GREY, t + 1.2)
        if k == 2:
            p.recolor(lv[0], UP, t + 0.9)
        top, bot = L(lab_[0][0], lab_[1][0]), L(lab_[0][1], lab_[1][1])
        a1 = s.label((x0 + x1) / 2, 1050, top, fit(top, 26, 240), WHITE, 0, 800, 0.04); s.fade(a1, t + 0.2)
        a2 = s.label((x0 + x1) / 2, 1086, bot, fit(bot, 26, 240), GOLD, 0, 800, 0.04); s.fade(a2, t + 0.3)
        num = s.label((x0 + x1) / 2, 590, str(k + 1), 30, GOLD, 0, 800); s.fade(num, t)
    tn = T("next")
    a = s.label(540, 1180, L(f"NEXT  ·  {EP['n'] + 1}/{TOT}", f"ตอนต่อไป  ·  {EP['n'] + 1}/{TOT}"), 26, GREY, 0, 700, 0.2); s.fade(a, tn)
    b = s.label(540, 1250, L(*EP["nxt"]), 56, GOLD, 0, 800, 0.04); s.pop(b, tn + 0.2, 0.4, 0.6)
    cue(tn, "whoosh-long_1", -24)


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
