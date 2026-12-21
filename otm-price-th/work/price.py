"""OTM general-mindset short "You pay either way" (EN otm-price / TH otm-price-th).
Two neighbours, same job and age: one spends evenings learning and training, the other scrolls. Ten years later one has
a different life, the other the same year ten times. Discipline costs boring days; no discipline costs identical years.
One bill is small and comes now, the other huge and comes later. Pay the small one daily: one hour, one no, one early
night. Where most go wrong: thinking skipping today is free. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  two neighbours, same job, same age: one learns and trains, the other scrolls
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "YOU PAY EITHER WAY", "ยังไงก็ต้องจ่าย")
    h1 = house(s, 330, 900, 300, 260); s.fade(h1, K("story"))
    h2 = house(s, 750, 900, 300, 260); s.fade(h2, K("story") + 0.15)
    ts = FWs("story", "same", "เดียวกัน")
    sm = fpill(s, 540, 650, "SAME JOB · SAME AGE", "งานเดียวกัน · อายุเท่ากัน", WHITE, "#111", 28); s.pop(sm, ts - 0.1, 0.4, 0.6)
    a = fig(s, 330, 0.5, WHITE, 1010, False); s.fade(a, K("story") + 0.3)
    b = fig(s, 750, 0.5, WHITE, 1010, False); s.fade(b, K("story") + 0.4)
    tl_ = FWs("story", "learning", "เรียนรู้")
    l1 = note_chip(s, 330, 1110, 260, "LEARN + TRAIN", "เรียน + ออกกำลัง", GOLDC, 22); s.pop(l1, tl_ - 0.1, 0.3, 0.5)
    recolor(a, tl_, GOLDC)
    tsc = FWs("story", "scrolls", "ไถ")
    l2 = note_chip(s, 750, 1110, 200, "SCROLL", "ไถมือถือ", GREY, 22); s.pop(l2, tsc - 0.2, 0.3, 0.5)
    dim(b, tsc, 0.4)

    # 2  ten years later: a different life vs the same year ten times
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    t10 = FWs("reveal", "Ten", "สิบปี")
    y10 = big(s, 540, 620, L("10 YEARS LATER", "สิบปีต่อมา"), 60, WHITE); s.pop(y10, t10 - 0.1, 0.4, 0.6)
    td = FWs("reveal", "different", "ต่างไป")
    st = poly(s, [(160, 1050), (220, 1000), (280, 1010), (340, 930), (400, 900), (460, 820), (500, 760)], GOLDC, 6); s.draw(st, td - 0.3, 0.8, "none")
    l1 = txt(s, 330, 1110, "A DIFFERENT LIFE", "ชีวิตที่ต่างไป", 26, GOLDC); s.fade(l1, td)
    tsm = FWs("reveal", "year", "ปีเดิม")
    for k in range(10):
        r = s.raw(f'<rect id="@ID@" x="{600 + 36 * (k % 5)}" y="{760 + 120 * (k // 5)}" width="28" height="90" rx="5" fill="{GREY}" fill-opacity="0.6" style="opacity:0"/>', "yr")
        s.fade(r, tsm + 0.08 * k, 0.2)
    l2 = txt(s, 760, 1110, "SAME YEAR ×10", "ปีเดิม ×10", 26, GREY); s.fade(l2, tsm + 0.5)

    # 3  discipline seems expensive; it costs boring days, no discipline costs identical years; small bill now vs huge bill later
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“DISCIPLINE IS EXPENSIVE”", "“วินัยมันแพง”", 34, LBL); s.fade(hd, o + 0.15)
    tb = FWs("proof", "boring", "น่าเบื่อ")
    b1 = card(s, 330, 780, 260, 200, GOLDC); s.pop(b1, tb - 0.2, 0.4, 0.6)
    b1a = txt(s, 330, 740, "DISCIPLINE", "มีวินัย", 26, GOLDC); s.fade(b1a, tb - 0.1)
    b1b = ftxt(s, 330, 800, "BORING DAYS", "วันที่น่าเบื่อ", 26, WHITE, maxw=230); s.fade(b1b, tb)
    ti = FWs("proof", "identical", "เหมือนเดิม")
    b2 = card(s, 750, 780, 260, 200, RED); s.pop(b2, ti - 0.2, 0.4, 0.6)
    b2a = txt(s, 750, 740, "NO DISCIPLINE", "ไม่มีวินัย", 26, RED); s.fade(b2a, ti - 0.1)
    b2b = ftxt(s, 750, 800, "IDENTICAL YEARS", "ปีที่เหมือนเดิม", 26, WHITE, maxw=230); s.fade(b2b, ti)
    tsml = FWs("proof", "small", "เล็ก")
    s1 = note_chip(s, 330, 960, 240, "SMALL · NOW", "เล็ก · ตอนนี้", GOLDC, 24); s.pop(s1, tsml - 0.1, 0.3, 0.5)
    thg = FWs("proof", "huge", "ใหญ่")
    s2 = note_chip(s, 750, 960, 240, "HUGE · LATER", "ใหญ่ · ทีหลัง", RED, 24); s.pop(s2, thg - 0.1, 0.3, 0.5)

    # 4  which price? the small one daily: one hour, one no, one early night
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "WHICH PRICE DO YOU PICK?", "จะเลือกจ่ายราคาไหน?")
    p = fpill(s, 540, 640, "THE SMALL ONE, DAILY", "บิลเล็ก ทุกวัน", GOLDC, "#1a1208", 32); s.pop(p, K("answer") - 0.1, 0.4, 0.6)
    for k, (en, th, we, wt) in enumerate([("1 HOUR", "1 ชั่วโมง", "hour", "ชั่วโมง"), ("1 “NO”", "1 คำปฏิเสธ", "no,", "ปฏิเสธ"), ("1 EARLY NIGHT", "1 คืนที่นอนเร็ว", "night", "นอนเร็ว")]):
        x = 220 + 320 * k; t = FWs("answer", we, wt)
        cd = card(s, x, 860, 260, 180, LINE); s.pop(cd, t - 0.2, 0.35, 0.6)
        l = ftxt(s, x, 870, en, th, 28, WHITE, maxw=230); s.fade(l, t - 0.1)

    # 5  where most go wrong: skipping today is free; it goes on the bill
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    tf = FWs("wrong", "free", "ฟรี")
    fr = fpill(s, 540, 680, "SKIP TODAY = FREE", "ข้ามวันนี้ = ฟรี", WHITE, "#111", 36); s.pop(fr, tf - 0.3, 0.4, 0.6)
    strike(s, 540, 680, 520, tf + 0.6)
    tb = FWs("wrong", "bill", "บิล")
    bl = card(s, 540, 900, 420, 220, RED); s.pop(bl, tb - 0.3, 0.4, 0.6)
    bh = txt(s, 540, 840, "THE BILL", "บิล", 28, RED); s.fade(bh, tb - 0.2)
    bc = counter_at(s, 540, 930, [(tb - 0.1, "+1 DAY"), (tb + 0.4, "+2 DAYS"), (tb + 0.8, "+3 DAYS")] if not TH() else [(tb - 0.1, "+1 วัน"), (tb + 0.4, "+2 วัน"), (tb + 0.8, "+3 วัน")], 40, WHITE)
    s.fade(bc, tb - 0.1)

    # 6  tonight pay one small price you've avoided; comment what you paid
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "TONIGHT", "คืนนี้", "WHAT DID YOU PAY?", "คุณจ่ายอะไรไป?")
    tp = FWs("challenge", "price", "ราคา")
    cd = card(s, 540, 800, 420, 200, GOLDC); s.pop(cd, tp - 0.3, 0.4, 0.6)
    t1 = txt(s, 540, 780, "1 SMALL PRICE", "1 ราคาเล็ก ๆ", 32, GOLDC); s.fade(t1, tp - 0.2)
    pd = fpill(s, 540, 850, "PAID", "จ่ายแล้ว", GOLDC, "#1a1208", 26); s.pop(pd, tp + 1.0, 0.4, 0.6)

    # 7  you pay either way; pick which price
    close_scene(K("close") - 0.1, K("order") - 0.05, "YOU PAY EITHER WAY.", "ยังไงก็ต้องจ่าย", "PICK WHICH PRICE.", "เลือกเอาว่าจะจ่ายราคาไหน")

    outro(K("order") - 0.05)
