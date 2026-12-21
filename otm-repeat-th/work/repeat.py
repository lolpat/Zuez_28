"""OTM general-mindset short "You become what you repeat" (EN otm-repeat / TH otm-repeat-th).
Two people start the same year: one gets 1% better a day, the other 1% worse; after a year about 37x vs almost
nothing (1.01^365 ≈ 37.8, 0.99^365 ≈ 0.03, shown as an illustration). 1% is too small to notice in a day. What 1% looks
like: ten minutes of reading, a glass of water, bed fifteen minutes earlier. Where most go wrong: quitting because day
ten looks like day one. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  two people start the same year: +1% a day vs -1% a day
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "YOU BECOME WHAT YOU REPEAT", "คุณคือสิ่งที่คุณทำซ้ำ")
    floor(s, K("story"))
    a, b = two_figs(s, K("story"))
    tb = FWs("story", "better", "ดีขึ้น")
    pa = fpill(s, 330, 720, "+1% A DAY", "+1% ต่อวัน", GOLDC, "#1a1208", 30); s.pop(pa, tb - 0.2, 0.4, 0.6)
    recolor(a, tb, GOLDC)
    tw_ = FWs("story", "worse", "แย่ลง")
    pb = fpill(s, 750, 720, "−1% A DAY", "−1% ต่อวัน", RED, WHITE, 30); s.pop(pb, tw_ - 0.2, 0.4, 0.6)
    dim(b, tw_ + 0.2, 0.35)

    # 2  after a year: ~37x better vs almost nothing left (illustration)
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "AFTER 365 DAYS", "ผ่านไป 365 วัน", 34, LBL); s.fade(hd, o + 0.15)
    ax = s.path("M 160 1080 L 920 1080 M 160 1080 L 160 600", "rgba(255,255,255,0.4)", 3); s.draw(ax, o + 0.2, 0.4)
    up = [(160 + 760 * i / 40, 900 - 300 * (1.01 ** (365 * i / 40) - 1) / 36.8) for i in range(41)]
    dn = [(160 + 760 * i / 40, 900 + 170 * (1 - 0.99 ** (365 * i / 40))) for i in range(41)]
    pu = poly(s, up, GOLDC, 6, f"filter:drop-shadow(0 0 10px {GOLDC})"); s.draw(pu, o + 0.4, 2.2, "none")
    pd = poly(s, dn, RED, 5); s.draw(pd, o + 0.4, 2.2, "none")
    t37 = FWs("reveal", "thirty", "สามสิบเจ็ด")
    l1 = big(s, 800, 680, "~37×", 70, GOLDC); s.pop(l1, t37 - 0.1, 0.4, 0.5)
    tn = FWs("reveal", "nothing", "ไม่เหลือ")
    l2 = big(s, 800, 1040, "~0.03×", 52, RED); s.pop(l2, tn - 0.2, 0.4, 0.5)
    il = txt(s, 540, 1140, "ILLUSTRATION: 1.01^365 vs 0.99^365", "ภาพประกอบ: 1.01^365 vs 0.99^365", 20, GREY); s.fade(il, t37)

    # 3  most chase the big change; 1% is too small to notice in a day
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "MOST CHASE THE BIG CHANGE", "คนส่วนใหญ่ไล่ตามการเปลี่ยนครั้งใหญ่", 32, LBL); s.fade(hd, o + 0.15)
    tp = K("proof")
    d1 = fig(s, 360, 0.8, WHITE, 1050); s.fade(d1, tp)
    d2 = fig(s, 720, 0.808, WHITE, 1050); s.fade(d2, tp + 0.3)
    l1 = txt(s, 360, 1110, "TODAY", "วันนี้", 26, LBL); s.fade(l1, tp)
    l2 = txt(s, 720, 1110, "TOMORROW (+1%)", "พรุ่งนี้ (+1%)", 26, LBL); s.fade(l2, tp + 0.3)
    tn = FWs("proof", "notice", "เห็น")
    q = fpill(s, 540, 650, "SPOT THE DIFFERENCE? YOU CAN'T.", "เห็นความต่างไหม? ไม่เห็นหรอก", WHITE, "#111", 30); s.pop(q, tn - 0.3, 0.4, 0.6)

    # 4  what does 1% look like? 10 min reading, one more glass of water, bed 15 min earlier
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "WHAT DOES 1% LOOK LIKE?", "1% หน้าตาเป็นยังไง?")
    items = [("10 MIN READING", "อ่าน 10 นาที", "reading", "อ่านหนังสือ"), ("+1 GLASS OF WATER", "น้ำเพิ่ม 1 แก้ว", "water", "ดื่มน้ำ"),
             ("BED 15 MIN EARLIER", "นอนเร็วขึ้น 15 นาที", "earlier", "นอนเร็ว")]
    for k, (en, th, we, wt) in enumerate(items):
        t = FWs("answer", we, wt)
        p = fpill(s, 540, 680 + 130 * k, en, th, WHITE if k != 1 else GOLDC, "#111" if k != 1 else "#1a1208", 34); s.pop(p, t - 0.3, 0.4, 0.6)

    # 5  where most go wrong: quit because day 10 looks like day 1; flat, then it isn't
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    ax = s.path("M 160 1080 L 920 1080 M 160 1080 L 160 620", "rgba(255,255,255,0.4)", 3); s.draw(ax, o + 0.2, 0.4)
    cv = [(160 + 760 * i / 40, 1060 - 420 * (math.exp(4.2 * i / 40) - 1) / (math.exp(4.2) - 1)) for i in range(41)]
    pc = poly(s, cv, GOLDC, 6); s.draw(pc, o + 0.5, 2.6, "none")
    tq = FWs("wrong", "quit", "เลิก")
    qx = 160 + 760 * 0.2
    qy = 1060 - 420 * (math.exp(4.2 * 0.2) - 1) / (math.exp(4.2) - 1)
    mark_x(s, qx, qy - 40, tq + 0.2, 22)
    ql = txt(s, qx + 10, qy - 90, "DAY 10: “NOTHING'S HAPPENING”", "วันที่ 10: “ไม่เห็นอะไรเปลี่ยน”", 22, RED, anchor="start"); s.fade(ql, tq + 0.3)
    fl = txt(s, 820, 700, "THEN IT ISN'T", "แล้วมันก็ไม่แบน", 26, GOLDC); s.fade(fl, c - 1.5)

    # 6  pick one small habit, repeat for 30 days; comment your 1%
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "30 DAYS", "30 วัน", "YOUR 1%?", "1% ของคุณคืออะไร?")
    cells = grid_cells(s, 540, 820, 10, 3, 52, 10)
    show_cells(s, cells, o + 0.3)
    fill_cells(s, cells, FWs("challenge", "thirty", "สามสิบ") - 0.3, 0.04, GOLDC, 52)

    # 7  you become what you repeat; so choose what you repeat
    close_scene(K("close") - 0.1, K("order") - 0.05, "YOU BECOME WHAT YOU REPEAT.", "คุณจะกลายเป็นสิ่งที่คุณทำซ้ำ", "SO CHOOSE WHAT YOU REPEAT.", "งั้นเลือกให้ดีว่าจะทำอะไรซ้ำ")

    outro(K("order") - 0.05)
