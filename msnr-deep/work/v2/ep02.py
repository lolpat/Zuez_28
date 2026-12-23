"""EP2 v2: Classic V. Hook / definition / validity / fresh / example / recap are EP1 mirrored (eng.FLIP);
the mistakes and the teachers-disagree scenes are their own (drawn the right way up)."""
from eng import *
import eng, ep01

ep01.TM.update(title="CLASSIC V", peak=("DIP", "จุดต่ำ"), c1=("BEARISH", "ขาลง", WHITE, "#111"), c2=("BULLISH", "ขาขึ้น", UP, "#fff"),
               lvl=("V-LEVEL = THE CLOSE", "V = ราคาปิด"), lvs=("V-LEVEL", "ระดับ V"),
               brk=("BODY CLOSE BELOW → SBR", "BODY ปิดใต้ → SBR"), d1=("UP", "ขาขึ้น", UP), fa=("FRESH V", "V ที่ยังเฟรช"),
               fv=("FRESH A", "A ที่ยังเฟรช"), eng=("BULLISH ENGULFING", "แท่งกลืนกินขาขึ้น"), tgt=("TARGET: NEXT FRESH A", "เป้า: A เฟรชถัดไป"),
               rc=[(("BEARISH", "CLOSE"), ("ราคาปิด", "แท่งขาลง")), (("FRESH UNTIL", "A WICK TAGS"), ("เฟรชจนกว่า", "ไส้จะแตะ")),
                   (("BODY BELOW", "= SBR"), ("BODY ปิดใต้", "= SBR"))])


def mistakes(o, c):
    s = section(o, c, "5 · COMMON MISTAKES", "5 · ข้อผิดพลาดที่พบบ่อย")
    a, b = wrong_right(s, o, y0=640, y1=1110, n=6, pmin=8, pmax=70)
    base = mk([60, 48, 36, 26, 40, 52], start=66, lo={3: 16})
    ca = a.cs(base, o + 0.2, 0.05); cb = b.cs(base, o + 0.2, 0.05)
    t = T("m1")
    n1 = s.label(540, 1210, L("1 · THE LINE AT THE LOWEST WICK", "1 · ลากเส้นที่ไส้ล่างสุด"), 30, WHITE, 0, 800, 0.06); s.fade(n1, t)
    w1 = a.line(16, 3, 5.8, RED, t + 0.2, L("WICK", "ไส้"), dash="10 6", above=False) + [a.xm(1, 16, t + 0.6)]
    r1 = b.line(26, 3, 5.8, GOLD, t + 0.4, L("CLOSE", "ราคาปิด"), w=5, above=False) + [b.ok(1, 26, t + 0.8)]
    t = T("m2"); out(n1, t - 0.1)
    for i in w1 + r1 + ca + cb: out(i, t - 0.1)
    n2 = s.label(540, 1210, L("2 · BUYING A V THAT WAS TAGGED", "2 · ซื้อ V ที่โดนแตะแล้ว"), 30, WHITE, 0, 800, 0.06); s.fade(n2, t)
    a2 = P(s, 140, 510, 640, 1110, 8, 8, 70); b2 = P(s, 570, 940, 640, 1110, 8, 8, 70)
    tagged = mk([50, 38, 26, 40, 52, 40, 46, 36], start=56, lo={5: 26, 7: 25})
    clean = mk([50, 38, 26, 40, 52, 58, 50, 40], start=56)
    a2.cs(tagged, t + 0.1, 0.04); a2.line(26, 2, 7.8, GREY, t + 0.2, None, dash="8 6")
    a2.ring(5, 26, t + 0.7, 18); a2.chip(5, 12, L("ALREADY TAGGED", "โดนแตะแล้ว"), t + 0.9, GREY, "#111", 15)
    a2.xm(7, 56, t + 1.4, 18)
    b2.cs(clean, t + 0.1, 0.04); b2.line(26, 2, 7.8, GOLD, t + 0.2, None)
    b2.chip(4.6, 14, L("FIRST TOUCH", "แตะครั้งแรก"), t + 0.9, GOLD, "#111", 15)
    b2.ok(7, 56, t + 1.6, 18)
    t = T("m3"); out(n2, t - 0.1)
    for i in a2.ids + b2.ids: out(i, t - 0.1)
    n3 = s.label(540, 1210, L("3 · BUYING AGAINST THE STORYLINE", "3 · ซื้อสวนสตอรี่ไลน์"), 30, WHITE, 0, 800, 0.06); s.fade(n3, t)
    a3 = P(s, 140, 510, 640, 1110, 8, 8, 70); b3 = P(s, 570, 940, 640, 1110, 8, 8, 70)
    a3.arr(0.2, 66, 7.4, 44, t + 0.2, RED, 6, 22); a3.chip(5.5, 62, L("HTF DOWN", "TF ใหญ่ลง"), t + 0.4, RED, "#fff", 16)
    b3.arr(0.2, 44, 7.4, 66, t + 0.2, UP, 6, 22); b3.chip(2.2, 62, L("HTF UP", "TF ใหญ่ขึ้น"), t + 0.4, UP, "#fff", 16)
    cs3 = mk([40, 32, 24, 30, 22, 16, 20, 14], start=44)
    a3.cs(cs3, t + 0.6, 0.04, glow=False); a3.line(24, 2, 7.8, GREY, t + 0.7, None, dash="8 6")
    a3.chip(2.6, 12, "BUY?", t + 1.0, RED, "#fff", 16); a3.xm(6.8, 34, t + 1.5, 18)
    b3.cs(mk([40, 32, 24, 34, 40, 30, 26, 32], start=44), t + 0.6, 0.04, glow=False); b3.line(24, 2, 7.8, GOLD, t + 0.7, None)
    b3.ok(6.8, 44, t + 1.6, 18)


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE: UNFRESH", "6 · สอนต่างกัน: ระดับอันเฟรช")
    cs = mk([52, 40, 28, 42, 54, 44, 30, 40, 36], start=58, lo={6: 26.5})
    a = P(s, 140, 510, 650, 1100, 9, 14, 66, T("s1"), None, True, GOLD)
    b = P(s, 570, 940, 650, 1100, 9, 14, 66, T("s2"), None, True, WHITE)
    la = s.pill(325, 590, L("RULE A", "กฎ A"), GOLD, "#111", 24, 0, False); s.pop(la, T("s1", 0.1), 0.35, 0.6)
    lb = s.pill(755, 590, L("RULE B", "กฎ B"), WHITE, "#111", 24, 0, False); s.pop(lb, T("s2", 0.1), 0.35, 0.6)
    for p, t in ((a, T("s1")), (b, T("s2"))):
        p.cs(cs, t + 0.2, 0.04, glow=False)
        p.line(28, 2, 8.8, GREY, t + 0.3, "UNFRESH", dash="8 6", above=False, size=16)
        p.ring(6, 26.5, t + 0.8, 16)
    a.chip(4.5, 58, L("NO NEW TRADE", "ไม่เปิดเทรดใหม่"), T("s1", 1.2), RED, "#fff", 18); a.xm(4.5, 46, T("s1", 1.6), 20)
    b.chip(4.5, 58, L("WEAKER, NOT DEAD", "อ่อนลง แต่ยังไม่ตาย"), T("s2", 1.2), WHITE, "#111", 18)
    note(s, L("NO SOURCE SHOWS A TESTED WIN RATE", "ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว"), T("pick"), 1470, GREY, 24)
    p = s.pill(540, 1220, L("PICK ONE RULE · KEEP IT", "เลือกกฎเดียว · ใช้ให้สม่ำเสมอ"), GOLD, "#111", 28); s.pop(p, T("p2"), 0.4, 0.5)
    cue(T("p2"), "swell_1", -24)


def build():
    k = lambda m: K(m) - 0.1
    eng.FLIP = True
    ep01.hook(0, k("def")); ep01.define(k("def"), k("valid")); ep01.valid(k("valid"), k("fresh"))
    ep01.fresh(k("fresh"), k("use")); ep01.use(k("use"), k("m1"))
    eng.FLIP = False
    mistakes(k("m1"), k("disagree")); disagree(k("disagree"), k("recap"))
    eng.FLIP = True
    ep01.recap(k("recap"), k("order"))
    eng.FLIP = False
    outro(k("order"))
