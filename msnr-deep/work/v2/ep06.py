"""EP6 v2: SBR (support becomes resistance): EP5 mirrored (eng.FLIP), with its own teachers-disagree scene."""
from eng import *
import eng, ep05

ep05.TM.update(title="SBR", sub=("SUPPORT → RESISTANCE", "แนวรับ → แนวต้าน"), col=RED,
               ceil=("FLOOR", "พื้น"), floor=("CEILING", "เพดาน"), lvl=("V-LEVEL · OLD FLOOR", "ระดับ V · พื้นเดิม"),
               brk=("BODY CLOSE BELOW", "BODY ปิดใต้"), wick=("WICK BELOW = NOT A BREAK", "ไส้ทะลุลง = ไม่ใช่เบรก"),
               holds=("V-LEVEL STILL HOLDS", "ระดับ V ยังอยู่"), name=("SBR", "SBR"),
               ex=dict(lvl=("SBR · NEW CEILING", "SBR · เพดานใหม่"), tgt=("NEXT FRESH V", "V เฟรชถัดไป"),
                       stop=("STOP · ABOVE RETEST WICK + SPREAD", "SL · เหนือไส้รีเทสต์ + สเปรด"), conf=("BEARISH ENGULFING", "แท่งกลืนกินขาลง"),
                       d1=("DOWN", "ขาลง", RED)),
               m1=("1 · SHORTING A WICK BELOW", "1 · ชอร์ตตามไส้ที่ทิ่มลง"), m2=("2 · SELLING A USED RETEST", "2 · ขายรีเทสต์ที่ใช้ไปแล้ว"),
               m3=("3 · SELLING RIGHT ABOVE A FRESH V", "3 · ขายเหนือ V ที่ยังเฟรช"), act=("SELL", "ขาย"), opp=("FRESH V", "V เฟรช"),
               rc=[(("A", "V-LEVEL"), ("ระดับ", "V")), (("BODY CLOSE", "BELOW IT"), ("BODY", "ปิดใต้")),
                   (("FIRST RETEST", "FROM BELOW"), ("รีเทสต์แรก", "จากด้านล่าง"))])


def disagree(o, c):
    s = section(o, c, "6 · TEACHERS DISAGREE: THE BREAK", "6 · สอนต่างกัน: การเบรก")
    base = [(60, 62, 52, 54), (54, 55, 44, 46), (46, 54, 45, 53), (53, 55, 48, 50)]       # V at 46
    specs = [("s1", L("1 BODY CLOSE", "ปิด 1 แท่ง"), [(50, 51, 40, 42)]),
             ("s2", L("2 CLOSES", "ปิด 2 แท่ง"), [(50, 51, 43, 44), (44, 45, 40, 41)]),
             ("s3", L("SET DISTANCE", "ปิดห่างตามระยะ"), [(50, 51, 35, 36)])]
    xs = ((160, 360), (440, 640), (720, 920))
    for k, ((x0, x1), (key, lab_, brk)) in enumerate(zip(xs, specs)):
        t = T(key)
        p = P(s, x0, x1, 640, 1040, 6, 30, 66, t, None, True, GOLD)
        p.cs(base + brk, t + 0.1, 0.06, glow=False)
        p.line(46, 1, 5.8, RED, t + 0.3, None, w=4)
        if k == 2:
            p.line(40, 1, 5.8, GREY, t + 0.6, None, w=2, dash="6 6"); p.arr(5.3, 45.5, 5.3, 40.5, t + 0.8, GOLD, 3, 10)
        for j in range(len(brk)):
            p.ring(4 + j, brk[j][3], t + 0.7 + j * 0.2, 11)
        lb = s.label((x0 + x1) / 2, 600, lab_, fit(lab_, 24, 230), GOLD, 0, 800, 0.04); s.fade(lb, t + 0.1)
    pick(s, T("pick"), T("p2"), ("PICK ONE RULE · EVERY TIME", "เลือกกฎเดียว · ใช้ทุกครั้ง"), 1180)


def build():
    k = lambda m: K(m) - 0.1
    eng.FLIP = True
    ep05.hook(0, k("def")); ep05.define(k("def"), k("valid")); ep05.valid(k("valid"), k("fresh"))
    ep05.fresh(k("fresh"), k("use")); ep05.use(k("use"), k("m1")); ep05.mistakes(k("m1"), k("disagree"))
    eng.FLIP = False
    disagree(k("disagree"), k("recap"))
    eng.FLIP = True
    ep05.recap(k("recap"), k("order"))
    eng.FLIP = False
    outro(k("order"))
