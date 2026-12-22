"""OTM money-and-mindset explainer, topic 2: "Money pays for problems solved" (EN otm-solve, landscape 16:9 pilot).
You can work sixty hours a week and not get paid more. Two neighbours fix bikes: one works long evenings and charges by
the hour; the other notices every bike on the street gets the same flat tyre and offers a ten-minute fix. He works fewer
hours and earns more, because more people have his problem. Nobody pays for your tiredness; they pay for what changes
for them (time saved, a worry gone, something that finally works). Find a problem people already have, solve it a
little better, for a few more people. Where most go wrong: asking "how can I work harder?" instead of "whose problem
can I solve?". Close: effort is what it costs you; the problem you solve is what they pay for. Original script and
drawings; example numbers are illustrative."""
from land import *


def bike(s, x, y, t, r=24):
    """a small bike in gold line (two wheels + frame); returns the back-wheel id"""
    w1 = circ(s, x - 40, y, r, t, d=0.8)
    w2 = circ(s, x + 40, y, r, t + 0.1, d=0.8)
    fr = line(s, f"M {x - 40} {y} L {x - 8} {y - 34} L {x + 26} {y - 34} L {x + 40} {y} M {x - 8} {y - 34} L {x} {y} L {x - 40} {y} "
                 f"M {x + 26} {y - 34} L {x + 20} {y - 48}", 3); s.draw(fr, t + 0.2, 0.9)
    return w1


def clock_icon(s, x, y, r, t, h=10, m=0):
    circ(s, x, y, r, t)
    a1, a2 = math.radians(h * 30 - 90), math.radians(m * 6 - 90)
    hd = line(s, f"M {x} {y} L {x + r * 0.5 * math.cos(a1):.1f} {y + r * 0.5 * math.sin(a1):.1f} M {x} {y} "
                 f"L {x + r * 0.75 * math.cos(a2):.1f} {y + r * 0.75 * math.sin(a2):.1f}", 3); s.draw(hd, t + 0.6, 0.6)


def build():
    subtitles("close")

    # 1  hook: sixty hours a week, and the pay doesn't move
    o, c = 0, K("story") - 0.1
    s = S(o, c)
    header(s, 0.5, "WHAT MONEY PAYS FOR", "เงินจ่ายให้กับอะไร")
    floor(s, 0.4)
    beam(s, CX - 300, 0.5)
    person(s, CX - 300, 0.8)
    box(s, CX + 220, 470, 380, 200, 0.9)
    count(s, CX + 220, 490, 0, 60, 1.2, 2.2, size=96)
    hl = lab(s, CX + 220, 540, "HOURS / WEEK", "ชั่วโมง / สัปดาห์", 28); s.fade(hl, 1.5)
    pd = lab(s, CX + 220, 820, "PAY: NO CHANGE", "รายได้: เท่าเดิม", 30, WARN); s.fade(pd, FW("hook", "paid", "เงิน", off=2.6))

    # 2  two neighbours fix bikes: hourly vs. the ten-minute fix for the same flat tyre
    o, c = K("story") - 0.1, K("reveal") - 0.1
    s = S(o, c)
    header(s, o + 0.3, "TWO NEIGHBOURS · SAME SKILL", "เพื่อนบ้านสองคน · ฝีมือเท่ากัน")
    floor(s, o + 0.2)
    xl, xr = 520, 1270
    beam(s, xl, o + 0.4); a = person(s, xl, o + 0.6)
    t1 = FW("story", "hour", "รายชั่วโมง")
    clock_icon(s, xl, 420, 62, FW("story", "evenings", "ดึก") - 0.3, 9, 30)
    ch1 = chip(s, xl, 540, "$ PER HOUR", "คิดเงินรายชั่วโมง", t1 - 0.2)
    l1 = lab(s, xl, 820, "LONG EVENINGS", "ทำงานถึงดึก", 28); s.fade(l1, FW("story", "evenings", "ดึก") - 0.1)
    tb = FW("story", "notices", "สังเกต")
    beam(s, xr, tb - 0.4); b = person(s, xr, tb - 0.2)
    tbk = FW("story", "every", "ทั้งซอย")
    for k, bx in enumerate((xr - 200, xr, xr + 200)):
        w = bike(s, bx, 440, tbk + 0.25 * k)
    tf = FW("story", "flat", "ยางแบน")
    fl = lab(s, xr, 520, "SAME FLAT TYRE × 3", "ยางแบนแบบเดียวกัน × 3", 28, WARN); s.fade(fl, tf - 0.1)
    tt = FW("story", "ten", "สิบนาที")
    sd = solid(s, xr, 600, "10-MINUTE FIX", "ซ่อม 10 นาทีจบ", tt - 0.1)
    l2 = lab(s, xr, 820, "ONE FIX, MANY BIKES", "วิธีเดียว ใช้ได้หลายคัน", 28); s.fade(l2, tt + 0.6)

    # 3  fewer hours, more earned: more people have his problem
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    header(s, o + 0.3, "AFTER A MONTH (ILLUSTRATIVE)", "ผ่านไปหนึ่งเดือน (ตัวเลขสมมติ)")
    floor(s, o + 0.2)
    th_ = FW("reveal", "fewer", "น้อยกว่า")
    te = FW("reveal", "earns", "ได้เงิน")
    for gx, hrs, ern, lt, ltt, tg in ((560, 300, 110, "HOURLY", "รายชั่วโมง", o + 0.5), (1240, 130, 300, "THE FIX", "ซ่อมจบใน 10 นาที", th_ - 0.3)):
        for k, (hh, nm, nmt, col, op) in enumerate(((hrs, "HOURS", "ชั่วโมง", G3, 0.35), (ern, "EARNED", "รายได้", G1, 0.85))):
            bx = gx - 75 + 150 * k
            r = s.add(f'<rect id="@ID@" x="{bx - 50}" y="{FLOOR - hh}" width="100" height="{hh}" rx="8" fill="{col}" fill-opacity="{op}" '
                      f'stroke="{G2}" stroke-width="2" style="opacity:0;transform-origin:{bx}px {FLOOR}px"/>', "bar")
            t0 = tg + (0 if k == 0 else (te - th_ if gx > 900 else 0.4))
            tl(f'tl.fromTo("#{r}", {{opacity: 0, scaleY: 0}}, {{opacity: 1, scaleY: 1, duration: 0.9, ease: "power3.out", immediateRender: false}}, {t0:.3f});')
            nl = lab(s, bx, 805, nm, nmt, 26, G2 if k == 0 else G1); s.fade(nl, t0)
        gl = lab(s, gx, 870, lt, ltt, 30, CREAM); s.fade(gl, tg)
    tp = FW("reveal", "people", "มีคนเจอ")
    for k in range(6):
        person(s, 1500 + 34 * (k % 3), tp + 0.1 * k, 0.42, FLOOR - (0 if k < 3 else 70), 0.8)
    pp = lab(s, 1534, 560, "MORE PEOPLE", "คนที่มีปัญหานี้", 28, G1); s.fade(pp, tp + 0.4)

    # 4  money isn't a reward for effort: people pay for what changes for them
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    q = num(s, CX, 250, L("“MONEY = A REWARD FOR EFFORT”", "“เงิน = รางวัลของความเหนื่อย”"), 56); s.fade(q, o + 0.4)
    strike(s, CX, 232, 980, FW("proof", "nobody", "ไม่มีใคร") + 0.2)
    tr = FW("proof", "tiredness", "ความเหนื่อยของคุณ")
    nt = lab(s, CX, 340, "YOUR TIREDNESS: $0", "ความเหนื่อยของคุณ: 0 บาท", 30, WARN); s.fade(nt, tr)
    items = [("TIME SAVED", "ประหยัดเวลา", "time", "ประหยัดเวลา"), ("A WORRY GONE", "หายกังวล", "worry", "หายกังวล"), ("IT FINALLY WORKS", "ใช้งานได้จริง", "finally", "ใช้งานได้จริง")]
    for k, (en, th, key, tkey) in enumerate(items):
        x = 460 + 440 * k; t = FW("proof", key, tkey) - 0.3
        box(s, x, 560, 400, 250, t)
        if k == 0:
            clock_icon(s, x, 520, 54, t + 0.2, 2, 0)
        elif k == 1:
            cl = line(s, f"M {x - 60} 550 a 30 30 0 0 1 20 -52 a 40 40 0 0 1 76 6 a 26 26 0 0 1 4 46 Z", 3); s.draw(cl, t + 0.2, 0.9)
            cross(s, x + 50, 470, t + 0.9, 18)
        else:
            check(s, x, 520, t + 0.3, 38)
        lb = lab(s, x, 650, en, th, 28, G1); s.fade(lb, t + 0.4)
    pdl = solid(s, CX, 790, "THIS IS WHAT GETS PAID", "สิ่งนี้แหละที่ได้เงิน", FW("proof", "works", "สักที") + 0.4)

    # 5  how do you get paid more? a problem people have -> solve it a little better -> for more people
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    header(s, o + 0.2, "HOW DO YOU GET PAID MORE?", "ทำยังไงให้ได้เงินมากขึ้น?", col=G1)
    tpb = FW("answer", "problem", "หาปัญหา")
    circ(s, 400, 470, 160, tpb - 0.3)
    p1 = lab(s, 400, 462, "A PROBLEM", "ปัญหา", 30, G1); s.fade(p1, tpb)
    p1b = lab(s, 400, 506, "PEOPLE HAVE", "ที่คนมีอยู่แล้ว", 28); s.fade(p1b, tpb + 0.2)
    tsv = FW("answer", "better", "ดีขึ้น")
    arrow(s, 575, 470, 690, 470, tsv - 0.9)
    box(s, 900, 470, 400, 200, tsv - 0.6)
    p2 = lab(s, 900, 455, "SOLVE IT", "แก้มัน", 30, G1); s.fade(p2, tsv - 0.3)
    p2b = lab(s, 900, 502, "A LITTLE BETTER", "ให้ดีขึ้นอีกนิด", 28); s.fade(p2b, tsv)
    tmo = FW("answer", "more", "มากขึ้นอีกหน่อย")
    arrow(s, 1110, 470, 1250, 470, tmo - 0.6)
    for k in range(9):
        person(s, 1330 + 60 * (k % 3), tmo - 0.2 + 0.12 * k, 0.5, 430 + 80 * (k // 3) + 40)
    cn = count(s, 1390, 720, 1, 9, tmo + 0.2, 1.4, size=64)
    p3 = lab(s, 1390, 770, "PEOPLE HELPED", "คนที่คุณช่วยได้", 28); s.fade(p3, tmo + 0.2)
    floor(s, o + 0.2, 300, 1600, 820)

    # 6  where most go wrong: "how can I work harder?" vs "whose problem can I solve?"
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    header(s, o + 0.2, "WHERE MOST PEOPLE GO WRONG", "จุดที่คนส่วนใหญ่พลาด", col=WARN)
    tq = FW("wrong", "harder", "หนักขึ้น") - 0.5
    q1 = num(s, CX, 390, L("“HOW CAN I WORK HARDER?”", "“จะทำงานให้หนักขึ้นยังไง?”"), 60, fill=GREY); s.fade(q1, tq)
    ti = FW("wrong", "instead", "แทนที่")
    strike(s, CX, 370, 900, ti)
    box(s, CX, 590, 1080, 170, ti + 0.3, 22)
    q2 = num(s, CX, 612, L("“WHOSE PROBLEM CAN I SOLVE?”", "“ปัญหาของใครที่ฉันแก้ได้?”"), 64); s.fade(q2, FW("wrong", "whose", "ปัญหาของใคร") - 0.1)
    check(s, CX + 600, 590, FW("wrong", "solve", "ฉันแก้ได้") + 0.3, 30)

    # 7  this week: write three things people complain to you about; comment the one you could fix
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    chip(s, CX, 150, "THIS WEEK", "สัปดาห์นี้", o + 0.2, 30, G1)
    box(s, CX, 470, 700, 380, o + 0.4, 18)
    nh = lab(s, CX, 340, "PEOPLE COMPLAIN TO ME ABOUT…", "คนรอบตัวชอบบ่นเรื่อง…", 28, G1); s.fade(nh, o + 0.8)
    t3 = FW("challenge", "three", "สามเรื่อง")
    for k in range(3):
        y = 420 + 80 * k
        nn = lab(s, CX - 280, y + 10, f"{k + 1}.", f"{k + 1}.", 32, CREAM); s.fade(nn, t3 + 0.25 * k)
        ul = line(s, f"M {CX - 240} {y + 14} L {CX + 260} {y + 14}", 2, DIM, False); s.draw(ul, t3 + 0.25 * k, 0.6)
    tfx = FW("comment", "fix", "แก้ได้")
    check(s, CX + 220, 494, tfx - 0.4, 22)
    bubble(s, CX, 760, "WHICH ONE COULD YOU FIX?", "ข้อไหนที่คุณแก้ได้?", K("comment") - 0.1)

    # 8  effort is what it costs you; the problem you solve is what they pay for
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o + 0.2)
    beam(s, CX, o + 0.3); person(s, CX, o + 0.4)
    box(s, 470, 470, 520, 220, o + 0.4)
    e1 = num(s, 470, 470, L("EFFORT", "ความพยายาม"), 60); s.fade(e1, o + 0.6)
    e2 = lab(s, 470, 530, "= WHAT IT COSTS YOU", "= ต้นทุนของคุณ", 28); s.fade(e2, o + 0.9)
    tc = K("choice")
    box(s, 1310, 470, 580, 220, tc - 0.1)
    p1 = num(s, 1310, 470, L("PROBLEM SOLVED", "ปัญหาที่แก้ได้"), 52); s.fade(p1, tc + 0.1)
    p2 = lab(s, 1310, 530, "= WHAT THEY PAY FOR", "= สิ่งที่เขาจ่ายเงินให้", 28, G1); s.fade(p2, FW("choice", "pay", "จ่ายเงิน") - 0.2)
    dim(e1, tc + 1.2, 0.35); dim(e2, tc + 1.2, 0.35)

    outro()
