"""OTM general-mindset short "Chapter one vs chapter twenty" (EN otm-compare / TH otm-compare-th).
She scrolls past a friend's new car, new job and trip abroad, and feels behind. She didn't see six years of night
shifts: the feed shows highlights. People compare their messy middle with everyone's best ten seconds. Compare with one
person: you, a year ago. Where most go wrong: copying chapter twenty and skipping the chapters that built it.
Challenge: three things you can do now that you couldn't a year ago. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  your chapter one vs someone's chapter twenty; she scrolls: new car, new job, trip; feels behind
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "CHAPTER 1 vs CHAPTER 20", "บทที่ 1 vs บทที่ 20")
    b1 = book(s, 330, 640, 180); s.fade(b1, 0.3)
    b2 = book(s, 750, 640, 180, GOLDC); s.fade(b2, 0.5)
    l1 = txt(s, 330, 740, "YOU: CH. 1", "คุณ: บทที่ 1", 26, WHITE); s.fade(l1, 0.4)
    l2 = txt(s, 750, 740, "THEM: CH. 20", "เขา: บทที่ 20", 26, GOLDC); s.fade(l2, 0.6)
    ts = K("story")
    for i in (b1, b2, l1, l2):
        out(i, ts - 0.1, 0.25)
    ph = phone(s, 540, 860, 300, 440); s.fade(ph, ts, 0.3)
    for k, (en, th, we, wt) in enumerate([("NEW CAR", "รถใหม่", "car", "รถใหม่"), ("NEW JOB", "งานใหม่", "job", "งานใหม่"),
                                          ("TRIP ABROAD", "เที่ยวต่างประเทศ", "trip", "ต่างประเทศ")]):
        n = note_chip(s, 540, 740 + 90 * k, 260, en, th, GOLDC, 24); s.pop(n, FWs("story", we, wt) - 0.1, 0.3, 0.5)
    f = fig(s, 860, 0.6, WHITE, 1150); tb = FWs("story", "behind", "ช้า")
    s.fade(f, ts + 0.3); dim(f, tb, 0.3)
    bh = txt(s, 860, 1200, "“I'M BEHIND”", "“เราช้ากว่า”", 24, GREY); s.fade(bh, tb)

    # 2  what she didn't see: six years of night shifts; the feed only shows highlights
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "WHAT SHE DIDN'T SEE", "สิ่งที่เธอไม่เห็น", 34, LBL); s.fade(hd, o + 0.15)
    t6 = FWs("reveal", "six", "หกปี")
    for k in range(6):
        x = 215 + 130 * k
        cd = card(s, x, 760, 110, 150, LINE); s.fade(cd, t6 - 0.2 + 0.12 * k, 0.25)
        m = s.raw(f'<path id="@ID@" d="M {x + 8} 722 A 24 24 0 1 1 {x - 18} 752 A 18 18 0 1 0 {x + 8} 722 Z" fill="{LBL}" style="opacity:0"/>', "mn")
        s.fade(m, t6 + 0.12 * k, 0.25)
        y = txt(s, x, 815, f"Y{k + 1}", f"ปี {k + 1}", 22, GREY); s.fade(y, t6 + 0.12 * k)
    ns = txt(s, 540, 900, "6 YEARS OF NIGHT SHIFTS", "หกปีของงานกะดึก", 30, WHITE); s.fade(ns, t6 + 0.8)
    th_ = FWs("reveal", "highlights", "ไฮไลต์")
    hp = fpill(s, 540, 1020, "THE FEED = HIGHLIGHTS ONLY", "ฟีด = โชว์แค่ไฮไลต์", GOLDC, "#1a1208", 30); s.pop(hp, th_ - 0.2, 0.4, 0.6)

    # 3  most believe they're behind; their messy middle vs everyone else's best ten seconds
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“I'M BEHIND”", "“เราตามหลัง”", 36, LBL); s.fade(hd, o + 0.15)
    tm = FWs("proof", "messy", "ยุ่งเหยิง")
    import random
    rnd = random.Random(4)
    pts = [(150 + 9 * i, 760 + rnd.uniform(-70, 70)) for i in range(42)]
    mz = poly(s, pts, WHITE, 3); s.draw(mz, tm - 0.2, 1.2, "none")
    a = txt(s, 340, 900, "YOUR MESSY MIDDLE", "ช่วงยุ่งเหยิงของคุณ", 24, WHITE); s.fade(a, tm)
    tt = FWs("proof", "ten", "สิบวินาที")
    gd = s.path("M 680 760 L 900 760", GOLDC, 10, style="filter:drop-shadow(0 0 10px rgba(242,199,92,0.8))"); s.draw(gd, tt - 0.1, 0.4)
    b = txt(s, 790, 900, "THEIR BEST 10 SECONDS", "10 วินาทีที่ดีที่สุดของเขา", 24, GOLDC); s.fade(b, tt)
    vs = txt(s, 600, 775, "VS", "VS", 30, LBL); s.fade(vs, tt - 0.3)

    # 4  who should you compare yourself with? one person: you, a year ago
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "WHO SHOULD YOU COMPARE WITH?", "ควรเทียบกับใคร?")
    floor(s, K("answer"))
    ty = FWs("answer", "year", "ปีที่แล้ว")
    a = fig(s, 340, 0.75, GREY); s.fade(a, ty - 0.4)
    b = fig(s, 740, 0.85, GOLDC); s.fade(b, ty - 0.1)
    la = txt(s, 340, 1210, "YOU, A YEAR AGO", "คุณเมื่อปีที่แล้ว", 24, LBL); s.fade(la, ty - 0.3)
    lb = txt(s, 740, 1210, "YOU, NOW", "คุณตอนนี้", 24, GOLDC); s.fade(lb, ty)
    ar = arrow(s, 440, 1040, 640, 1040, GOLDC, 5, 18); show_arrow(s, ar, ty + 0.3, 0.4)
    one = fpill(s, 540, 660, "ONE PERSON", "คนเดียว", WHITE, "#111", 32); s.pop(one, FWs("answer", "one", "คนเดียว") - 0.1, 0.4, 0.6)

    # 5  where most go wrong: copying chapter twenty and skipping the chapters that built it
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    tc = FWs("wrong", "copy", "ลอก")
    for k in range(10):
        n = 1 if k == 0 else (20 if k == 9 else 2 * k + 1)
        x = 150 + 87 * k
        ch = chip(s, x, 760, 70, str(n), GOLDC if k == 9 else WHITE, 0.12, "", 24); s.fade(ch, o + 0.3 + 0.05 * k, 0.2)
    jp = s.path("M 150 715 Q 540 520 933 715", GOLDC, 5); s.draw(jp, tc + 0.2, 0.6)
    tk = FWs("wrong", "skip", "ข้าม")
    for k in range(1, 9):
        mark_x(s, 150 + 87 * k, 760, tk + 0.06 * k, 18)
    sk = txt(s, 540, 880, "THE CHAPTERS THAT BUILT IT: SKIPPED", "บทที่สร้างมันขึ้นมา: ถูกข้าม", 28, RED); s.fade(sk, tk + 0.4)

    # 6  tonight write three things you can do now that you couldn't a year ago; comment one
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "TONIGHT", "คืนนี้", "COMMENT ONE", "คอมเมนต์มาสักข้อ")
    cd = card(s, 540, 800, 640, 360, LINE); s.fade(cd, o + 0.3)
    hd = txt(s, 540, 680, "NOW I CAN... (A YEAR AGO I COULDN'T)", "ตอนนี้ทำได้แล้ว (ปีที่แล้วยังไม่ได้)", 22, GOLDC); s.fade(hd, o + 0.4)
    tt = FWs("challenge", "three", "สามอย่าง")
    for k in range(3):
        y = 760 + 80 * k
        ln = s.path(f"M 330 {y} L 790 {y}", "rgba(255,255,255,0.4)", 3); s.draw(ln, tt + 0.15 * k, 0.3)
        nb = txt(s, 300, y - 6, f"{k + 1}.", f"{k + 1}.", 28, WHITE); s.fade(nb, tt + 0.15 * k)
        mark_ok(s, 820, y - 16, tt + 0.6 + 0.2 * k, 16)

    # 7  their chapter twenty isn't your scoreboard; your chapter one is where it starts
    close_scene(K("close") - 0.1, K("order") - 0.05, "THEIR CHAPTER 20 ISN'T YOUR SCOREBOARD.", "บทที่ 20 ของเขา ไม่ใช่กระดานคะแนนของคุณ",
                "YOUR CHAPTER 1 IS WHERE IT STARTS.", "บทที่ 1 ของคุณ คือจุดเริ่มต้น")

    outro(K("order") - 0.05)
