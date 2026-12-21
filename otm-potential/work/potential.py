"""OTM general-mindset short "Test the dream" (EN otm-potential / TH otm-potential-th).
A man has talked about the business he'll start and the book he'll write for eight years. He isn't lazy; he's
protecting a dream: if he never tests it, it can never fail. Dreaming feels like progress, but an untested dream stays
the same size. Test it small: one customer, one page, one week of training. Where most go wrong: waiting for the perfect
plan, so the dream never meets real life. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  he talks about the business and the book; eight years
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "THE PERSON YOU COULD BECOME", "ตัวเองในแบบที่อาจจะเป็น")
    floor(s, K("story"))
    f = fig(s, 540, 0.8); s.fade(f, K("story"))
    tb = FWs("story", "business", "ธุรกิจ")
    t1 = thought(s, 330, 740, 280, 120, "MY BUSINESS", "ธุรกิจของฉัน", WHITE, 24); tpop(s, t1, tb - 0.1)
    tk = FWs("story", "book", "หนังสือ")
    t2 = thought(s, 750, 740, 280, 120, "MY BOOK", "หนังสือของฉัน", WHITE, 24); tpop(s, t2, tk - 0.1)
    t8 = FWs("story", "eight", "แปดปี")
    yc = counter_at(s, 540, 640, [(t8 - 0.6 + 0.08 * k, L(f"YEAR {k + 1}", f"ปีที่ {k + 1}")) for k in range(8)], 40, GOLDC); s.fade(yc, t8 - 0.6)

    # 2  not lazy; protecting a dream; never tested -> can never fail
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    tl_ = FWs("reveal", "lazy", "ขี้เกียจ")
    lz = fpill(s, 540, 620, "LAZY?", "ขี้เกียจ?", WHITE, "#111", 32); s.pop(lz, tl_ - 0.2, 0.4, 0.6)
    mark_x(s, 680, 620, tl_ + 0.3, 20)
    tp = FWs("reveal", "protecting", "ปกป้อง")
    dm = thought(s, 540, 840, 300, 140, "THE DREAM", "ความฝัน", GOLDC, 30); tpop(s, dm, tp - 0.1)
    sh = s.raw(f'<circle id="@ID@" cx="540" cy="840" r="210" fill="rgba(242,199,92,0.06)" stroke="{GOLDC}" stroke-width="5" style="opacity:0;filter:drop-shadow(0 0 14px {GOLDC})"/>', "sh")
    s.pop(sh, tp + 0.2, 0.5, 0.8)
    tf = FWs("reveal", "fail", "ล้มเหลว")
    nf = fpill(s, 540, 1110, "NEVER TESTED = NEVER FAILS", "ไม่เคยลอง = ไม่มีวันล้มเหลว", GOLDC, "#1a1208", 28); s.pop(nf, tf - 0.4, 0.4, 0.6)

    # 3  dreaming feels like progress; an untested dream stays the same size
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“DREAMING ABOUT IT = PROGRESS”", "“ฝันถึงมัน = ก้าวหน้า”", 32, LBL); s.fade(hd, o + 0.15)
    ts = FWs("proof", "size", "ขนาด")
    for k, x in enumerate((240, 540, 840)):
        d = thought(s, x, 820, 220, 110, L(f"YEAR {1 + 3 * k}", f"ปีที่ {1 + 3 * k}"), L(f"YEAR {1 + 3 * k}", f"ปีที่ {1 + 3 * k}"), WHITE, 24)
        tpop(s, d, K("proof") + 0.4 * k)
    sz = fpill(s, 540, 1020, "SAME SIZE", "ขนาดเท่าเดิม", WHITE, "#111", 34); s.pop(sz, ts - 0.3, 0.4, 0.6)

    # 4  how to test without risking everything? small: one customer, one page, one week
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "TEST IT WITHOUT RISKING EVERYTHING?", "ทดสอบโดยไม่เสี่ยงทั้งหมด?")
    sm = big(s, 540, 680, L("SMALL", "เล็ก ๆ"), 80, GOLDC); s.pop(sm, K("answer") - 0.1, 0.4, 0.5)
    for k, (en, th, we, wt) in enumerate([("1 CUSTOMER", "ลูกค้า 1 คน", "customer", "ลูกค้า"), ("1 PAGE", "1 หน้า", "page", "หนึ่งหน้า"),
                                          ("1 WEEK OF TRAINING", "ซ้อม 1 สัปดาห์", "week", "สัปดาห์")]):
        p = fpill(s, 540, 800 + 90 * k, en, th, WHITE, "#111", 32); s.pop(p, FWs("answer", we, wt) - 0.2, 0.35, 0.6)

    # 5  where most go wrong: waiting for the perfect plan; the dream never meets real life
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    tp = FWs("wrong", "perfect", "สมบูรณ์แบบ")
    pl = card(s, 330, 820, 260, 300, LINE); s.fade(pl, tp - 0.2)
    pt = txt(s, 330, 700, "PERFECT PLAN", "แผนที่สมบูรณ์แบบ", 22, WHITE); s.fade(pt, tp - 0.1)
    for k in range(6):
        ln = s.path(f"M 240 {740 + 30 * k} L 420 {740 + 30 * k}", "rgba(255,255,255,0.5)", 3); s.draw(ln, tp + 0.1 * k, 0.2)
    tr = FWs("wrong", "real", "ชีวิตจริง")
    rl = card(s, 750, 820, 260, 300, GOLDC); s.fade(rl, tr - 0.4)
    rt = txt(s, 750, 830, "REAL LIFE", "ชีวิตจริง", 28, GOLDC); s.fade(rt, tr - 0.3)
    gap = s.path("M 480 820 L 600 820", RED, 5, style="stroke-dasharray:10 10"); s.draw(gap, tr, 0.5)
    mark_x(s, 540, 820, tr + 0.4, 20)

    # 6  this week, run one small test; comment what you'll test
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "THIS WEEK", "สัปดาห์นี้", "WHAT WILL YOU TEST?", "จะทดสอบอะไร?")
    tt = FWs("challenge", "test", "ทดสอบ")
    tb = fpill(s, 540, 760, "1 SMALL TEST", "1 การทดสอบเล็ก ๆ", GOLDC, "#1a1208", 36); s.pop(tb, tt - 0.2, 0.4, 0.6)
    mark_ok(s, 540, 900, tt + 0.6, 30)

    # 7  potential is a promise; test it, or it stays a promise forever
    close_scene(K("close") - 0.1, K("order") - 0.05, "POTENTIAL IS A PROMISE.", "ศักยภาพคือคำสัญญา", "TEST IT, OR IT STAYS A PROMISE.", "ทดสอบมัน หรือปล่อยให้เป็นแค่คำสัญญา")

    outro(K("order") - 0.05)
