"""OTM general-mindset short "The two-minute start" (EN otm-twominute / TH otm-twominute-th).
A man who wanted to read more read nothing for a year; then one rule: read one page. Most nights one page became twenty:
the first step was too small to say no to. Big starts feel heavy and move to tomorrow; tiny starts feel easy and keep
going. Two minutes: shoes on, one page, one push-up. Where most go wrong: judging day one by how much they did.
Close: you need a start you can't refuse. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  you keep saying tomorrow. A man wanted to read more; for a year, nothing; then one rule: one page
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "“I'LL START TOMORROW”", "“เดี๋ยวพรุ่งนี้ค่อยเริ่ม”")
    floor(s, K("story"))
    f = fig(s, 400, 0.85); s.fade(f, K("story"), 0.3)
    bk = book(s, 700, 930, 170); s.fade(bk, FWs("story", "read", "อ่าน") - 0.2)
    cnt = counter_at(s, 700, 1060, [(0, L("PAGES THIS YEAR: 0", "อ่านปีนี้: 0 หน้า"))], 26, GREY)
    s.fade(cnt, FWs("story", "nothing", "ไม่ได้อ่าน") - 0.3)
    tr = FWs("story", "rule", "กฎ")
    p = fpill(s, 540, 640, "RULE: READ ONE PAGE", "กฎ: อ่านแค่ 1 หน้า", GOLDC, "#1a1208", 34); s.pop(p, tr - 0.1, 0.45, 0.6)

    # 2  most nights one page became twenty; the first step was too small to say no to
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    tp = FWs("reveal", "twenty", "ยี่สิบ")
    c1 = counter_at(s, 540, 640, [(0, L("1 PAGE", "1 หน้า")), (tp, L("20 PAGES", "20 หน้า"))], 64, GOLDC); s.fade(c1, o + 0.15)
    for k in range(10):
        b = s.raw(f'<rect id="@ID@" x="380" y="{1100 - 30 * k}" width="320" height="22" rx="5" fill="{GOLDC if k == 0 else WHITE}" fill-opacity="{0.9 if k == 0 else 0.55}" style="opacity:0"/>', "pg")
        s.fade(b, (o + 0.4) if k == 0 else (tp - 0.8 + 0.08 * k), 0.2, y=-12)
    sm = fpill(s, 540, 760, "TOO SMALL TO SAY NO TO", "เล็กจนปฏิเสธไม่ลง", WHITE, "#111", 30); s.pop(sm, FWs("reveal", "small", "เล็ก") - 0.1, 0.4, 0.6)

    # 3  big starts feel heavy -> tomorrow; tiny starts feel easy -> keep going
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "MOST PEOPLE PLAN A BIG START", "คนส่วนใหญ่วางแผนเริ่มแบบใหญ่", 32, LBL); s.fade(hd, o + 0.15)
    th_ = FWs("proof", "heavy", "หนัก")
    big_ = s.raw(f'<rect id="@ID@" x="170" y="640" width="300" height="300" rx="20" fill="rgba(255,255,255,0.08)" stroke="{WHITE}" stroke-width="4" style="opacity:0"/>', "bx")
    s.fade(big_, o + 0.4)
    l1 = txt(s, 320, 800, "BIG START", "เริ่มใหญ่", 32, WHITE); s.fade(l1, o + 0.5)
    tl(f'tl.to("#{big_}", {{y: 40, duration: 0.6, ease: "power2.in"}}, {th_:.3f});')
    tm = FWs("proof", "tomorrow", "พรุ่งนี้")
    n1 = note_chip(s, 320, 1060, 260, "→ TOMORROW", "→ พรุ่งนี้", RED, 26); s.fade(n1, tm - 0.2)
    te = FWs("proof", "easy", "ง่าย")
    sm_ = s.raw(f'<rect id="@ID@" x="710" y="840" width="100" height="100" rx="14" fill="{GOLDC}" fill-opacity="0.85" style="opacity:0;filter:drop-shadow(0 0 10px {GOLDC})"/>', "bx")
    s.pop(sm_, te - 0.2, 0.35, 0.4)
    l2 = txt(s, 760, 800, "TINY START", "เริ่มเล็ก", 32, GOLDC); s.fade(l2, te - 0.1)
    tk = FWs("proof", "going", "ทำต่อ")
    n2 = note_chip(s, 760, 1060, 260, "→ KEEP GOING", "→ ทำต่อ", GOLDC, 26); s.fade(n2, tk - 0.3)

    # 4  how small is small enough? two minutes: shoes on, one page, one push-up
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "HOW SMALL IS SMALL ENOUGH?", "เล็กแค่ไหนถึงพอ?")
    t2 = FWs("answer", "two", "สองนาที")
    tm_ = big(s, 540, 720, "2:00", 150, GOLDC); s.pop(tm_, t2 - 0.1, 0.45, 0.5)
    for k, (en, th, we, wt) in enumerate([("SHOES ON", "ใส่รองเท้า", "shoes", "รองเท้า"), ("1 PAGE", "อ่าน 1 หน้า", "page", "หนึ่งหน้า"),
                                          ("1 PUSH-UP", "วิดพื้น 1 ครั้ง", "push", "วิดพื้น")]):
        p = fpill(s, 540, 880 + 82 * k, en, th, WHITE, "#111", 30); s.pop(p, FWs("answer", we, wt) - 0.1, 0.35, 0.6)

    # 5  where most go wrong: judging day one by how much; day one is just showing up
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    tj = FWs("wrong", "judge", "ตัดสิน")
    r1 = ftxt(s, 540, 680, "DAY 1 SCORE = HOW MUCH", "วันแรกวัดจากปริมาณ", 38, WHITE); s.fade(r1, tj - 0.1)
    strike(s, 540, 667, 660, tj + 1.0)
    ts = FWs("wrong", "showing", "แค่ต้องเริ่ม")
    r2 = fpill(s, 540, 860, "DAY 1 = SHOW UP", "วันแรก = แค่เริ่ม", GOLDC, "#1a1208", 40); s.pop(r2, ts - 0.2, 0.45, 0.6)
    mark_ok(s, 540, 980, ts + 0.4, 26)

    # 6  pick your two-minute start and do it tonight; comment it
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "TONIGHT", "คืนนี้", "YOUR 2-MINUTE START?", "การเริ่ม 2 นาทีของคุณ?")
    tm2 = big(s, 540, 760, "2:00", 130, GOLDC); s.pop(tm2, FWs("challenge", "two", "สองนาที") - 0.1, 0.4, 0.5)
    t0 = FWs("challenge", "tonight", "คืนนี้")
    cd = counter_at(s, 540, 900, [(t0 + 0.3 * k, f"1:{59 - k:02d}") for k in range(8)], 30, WHITE); s.fade(cd, t0)

    # 7  you don't need a big start; you need one you can't refuse
    close_scene(K("close") - 0.1, K("order") - 0.05, "YOU DON'T NEED A BIG START.", "ไม่ต้องเริ่มแบบใหญ่", "ONE YOU CAN'T REFUSE.", "แค่เริ่มแบบที่ปฏิเสธไม่ได้")

    outro(K("order") - 0.05)
