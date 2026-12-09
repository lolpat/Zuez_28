"""OTM STRATEGIES ep 7: Breaker Blocks (EN / TH, same file). The answer to ep 6's quiz (the broken block flipped), what a
breaker is (a failed order block; trapped traders exit at break even), both directions, keep the zone (change its colour),
a bullish breaker step by step (lower high + sell OB, sweep of the low, body close above the block, flip), four checks,
the best ones (after a sweep, with a gap), how to trade it (limit or confirmation, stop, next liquidity, smaller lot when
the stop is wider), four common mistakes, a gold example without trade prices, save-this, the quiz for ep 8 (FVG), outro.
Techniques learned from the trader's references (ideas only, our own words and drawings). Voice only, no sound effects."""
from otm import *
from story import FW, panel, pos_box, rows
from strat import tag, zig, ob_box

EP = 7


def flip_box(s, ch, i, x1, col, t, hi=None, lo=None):
    """a second box over an order block, in its new colour, faded in at t"""
    b = ob_box(s, ch, i, x1, col, hi, lo, 0.3); s.fade(b, t, 0.45)
    return b


# the main bullish-breaker chart (used by several scenes)
CB = [(72, 72.4, 69.6, 70.0), (70.0, 70.4, 66.6, 67.0), (67.0, 67.4, 63.0, 63.4), (63.4, 63.8, 59.6, 60.0), (60.0, 60.6, 57.6, 58.6),
      (58.6, 61.8, 58.2, 61.4), (61.4, 64.4, 61.0, 64.0), (64.0, 66.2, 63.6, 65.8), (65.8, 66.0, 61.6, 62.0), (62.0, 62.4, 58.8, 59.2),
      (59.2, 59.6, 55.6, 56.6), (56.6, 61.0, 56.2, 60.6), (60.6, 67.8, 60.2, 67.4), (67.4, 70.6, 67.0, 70.2), (70.2, 70.8, 68.0, 68.4),
      (68.4, 68.8, 65.6, 66.0), (66.0, 66.8, 64.2, 66.6), (66.6, 70.4, 66.2, 70.0), (70.0, 73.6, 69.6, 73.2)]
OB_I, SW_I, BK_I, RT_I = 7, 10, 12, 16


def bchart(s, top=560, bot=1160, n=20):
    ch = Chart(CB, n, 90, 960, top, bot, 53, 75, 0.62); ch.C = CB
    return ch, candles_clip(s, ch)


def ep7():
    # 1  the answer to ep 6's quiz: the broken block flipped; old support is now resistance
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    tag(s, EP)
    s.label(540, 450, L("LAST EPISODE'S QUESTION", "คำถามตอนที่แล้ว"), 44, WHITE, 1, 800, 0.04)
    C = [(58, 60.4, 57.6, 60.0), (60.0, 63.4, 59.6, 63.0), (63.0, 63.6, 61.0, 61.4), (61.4, 66.6, 61.2, 66.2), (66.2, 70.4, 65.8, 70.0),
         (70.0, 70.4, 67.0, 67.4), (67.4, 67.8, 63.8, 64.2), (64.2, 64.6, 61.4, 61.8), (61.8, 62.0, 55.4, 55.8),
         (55.8, 57.2, 55.0, 56.8), (56.8, 59.8, 56.4, 59.4), (59.4, 62.4, 59.0, 61.2), (61.2, 62.6, 58.0, 58.4), (58.4, 58.8, 54.2, 54.6),
         (54.6, 55.0, 50.8, 51.4)]
    ch = Chart(C, 16, 120, 960, 580, 1080, 49, 73, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    t_an, t_re, t_nm = K("answer"), FW("answer", "resistance", "แนวต้าน"), FW("answer", "breaker", "breaker")
    reveal(rid, ch, [(o + 0.1, 11), (t_an + 0.3, 11), (t_an + 1.6, 14)], o)
    ob = ob_box(s, ch, 2, 15); s.fade(ob, o + 0.5, 0.35)
    obt = s.label(ch.x(15), ch.y(C[2][1]) - 12, "ORDER BLOCK", 20, GOLD, 0, 800, 0.06, "end"); s.fade(obt, o + 0.6)
    rc = ring(s, ch.x(8), ch.y(C[8][3]), 22, RED); s.pop(rc, o + 0.9, 0.35, 0.3)
    out(rc, t_an, 0.25)
    rj = ring(s, ch.x(11), ch.y(C[11][1]), 22, RED); s.pop(rj, t_an + 0.9, 0.35, 0.3)
    xx = xmark(s, 300, 1200, 22, RED, 7); s.draw(xx, t_an + 0.2, 0.3)
    p1 = s.pill(560, 1200, L("NOT SUPPORT ANYMORE", "ไม่ใช่แนวรับแล้ว"), "#2a0e12", RED, 30, 0, False); s.pop(p1, t_an + 0.2, 0.35, 0.5)
    out(obt, t_re - 0.1, 0.25)
    fb = flip_box(s, ch, 2, 15, RED, t_re)
    rt = s.label(ch.x(15), ch.y(C[2][1]) - 12, L("NOW RESISTANCE", "ตอนนี้เป็นแนวต้าน"), 20, RED, 0, 800, 0.06, "end"); s.fade(rt, t_re + 0.1)
    out(xx, t_nm - 0.2, 0.25); out(p1, t_nm - 0.2, 0.25)
    nm = s.pill(540, 1200, "BREAKER BLOCK", GOLD, "#0b0b0b", 40); s.pop(nm, t_nm, 0.4, 0.6)
    captions(s, [(0.1, L("BROKEN WITH A STRONG CLOSE. STILL SUPPORT?", "ทะลุด้วยการปิดแท่งแรงๆ ยังเป็นแนวรับไหม?"), WHITE),
                 (t_an - 0.1, L("ANSWER: NO. IT FLIPPED", "คำตอบ: ไม่ มันสลับบทบาทแล้ว"), RED),
                 (t_re - 0.1, L("OLD SUPPORT = NEW RESISTANCE", "แนวรับเดิม = แนวต้านใหม่"), GOLD)], c, 1352 + 100)

    # 2a  a breaker = an order block that failed; the buyers there are trapped and sell at break even on the return
    o, c = K("what") - 0.1, K("what3") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("WHAT IS A BREAKER?", "BREAKER คืออะไร?"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    df = s.pill(540, 540, L("AN ORDER BLOCK THAT FAILED", "ORDER BLOCK ที่ล้มเหลว"), GOLD, "#0b0b0b", 28); s.pop(df, FW("what", "failed", "ล้มเหลว"), 0.35, 0.5)
    bx = rbox(s, 150, 800, 930, 880, GREEN, 0.25, 0.9, 2); s.fade(bx, o + 0.4, 0.35)
    bt = s.label(920, 786, L("BUY BLOCK", "BLOCK ซื้อ"), 20, GREEN, 0, 800, 0.06, "end"); s.fade(bt, o + 0.5)
    t_tr, t_bk, t_be = FW("what2", "trapped", "ติด"), FW("what2", "back", "กลับขึ้น"), FW("what2", "even", "ทุน")
    zig(s, [(160, 640), (300, 870), (380, 740), (470, 860), (560, 1130)], o + 0.6, 1.4)
    for k, (x, y) in enumerate(((300, 860), (470, 852))):
        r = ring(s, x, y, 18, WHITE); s.pop(r, t_tr - 0.4 + 0.25 * k, 0.3, 0.3)
    tp = s.pill(360, 960, L("BUYERS TRAPPED", "คนซื้อติดอยู่"), "#2a0e12", RED, 24, 0, False); s.pop(tp, t_tr, 0.35, 0.5)
    zig(s, [(560, 1130), (690, 1190), (820, 890), (900, 1120)], t_bk - 0.2, 1.2)
    ex = s.pill(760, 720, L("SELL TO GET OUT AT BREAK EVEN", "ขายทิ้งเพื่อออกที่ทุน"), RED, WHITE, 22); s.pop(ex, t_be - 0.2, 0.35, 0.5)
    ar = s.path("M 820 760 L 820 860", RED, 5); s.draw(ar, t_be, 0.3)
    tl(f'tl.to("#{bx}", {{attr: {{fill: "{RED}", stroke: "{RED}"}}, duration: 0.5}}, {t_be + 0.4:.3f});')
    captions(s, [(o + 0.1, L("AN ORDER BLOCK THAT FAILED", "ORDER BLOCK ที่ล้มเหลว"), GOLD), (t_tr - 0.1, L("THE BUYERS ARE TRAPPED", "คนซื้อติดอยู่ทั้งหมด"), WHITE),
                 (t_bk - 0.1, L("ON THE RETURN, THEY SELL TO GET OUT", "พอราคากลับมา ก็ขายทิ้งเพื่อออก"), RED)], c, 1352 + 100)

    # 2b  both ways: broken buy block -> resistance, broken sell block -> support
    o, c = K("what3") - 0.1, K("keep") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("IT WORKS BOTH WAYS", "ใช้ได้ทั้งสองทาง"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    t1, t2 = FW("what3", "buy", "ซื้อ"), FW("what3", "sell", "ขาย")
    for x0, t, up in ((60, t1, False), (560, t2, True)):
        pn = panel(s, x0, 560, 460, 640); s.fade(pn, t - 0.3, 0.3)
        y0, y1 = (820, 880) if not up else (880, 940)
        col0, col1 = (GREEN, RED) if not up else (RED, GREEN)
        b = rbox(s, x0 + 20, y0, x0 + 440, y1, col0, 0.28, 0.9, 2); s.fade(b, t - 0.1, 0.3)
        nm = s.label(x0 + 230, 620, L("BROKEN BUY BLOCK", "BLOCK ซื้อ โดนทะลุ") if not up else L("BROKEN SELL BLOCK", "BLOCK ขาย โดนทะลุ"), 24, col0, 0, 800, 0.06); s.fade(nm, t)
        if not up:
            pts = [(x0 + 30, 680), (x0 + 110, 860), (x0 + 170, 760), (x0 + 260, 1120), (x0 + 340, 1000), (x0 + 380, 830), (x0 + 440, 1110)]
        else:
            pts = [(x0 + 30, 1140), (x0 + 110, 900), (x0 + 170, 1000), (x0 + 260, 660), (x0 + 340, 780), (x0 + 380, 935), (x0 + 440, 680)]
        zig(s, pts, t + 0.2, 1.6)
        tl(f'tl.to("#{b}", {{attr: {{fill: "{col1}", stroke: "{col1}"}}, duration: 0.4}}, {t + 1.2:.3f});')
        rr = s.label(x0 + 230, 1170, L("NOW RESISTANCE", "กลายเป็นแนวต้าน") if not up else L("NOW SUPPORT", "กลายเป็นแนวรับ"), 26, col1, 0, 800, 0.06); s.fade(rr, t + 1.4)
    captions(s, [(t1 - 0.1, L("BROKEN BUY BLOCK = RESISTANCE", "BLOCK ซื้อโดนทะลุ = แนวต้าน"), RED), (t2 - 0.1, L("BROKEN SELL BLOCK = SUPPORT", "BLOCK ขายโดนทะลุ = แนวรับ"), GREEN)], c, 1352 + 60)

    # 3  don't delete a broken zone: change its colour and keep it
    o, c = K("keep") - 0.1, K("draw") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("DON'T DELETE IT", "อย่าลบทิ้ง"), 56, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    ch, rid = bchart(s, 580, 1100)
    reveal(rid, ch, [(o + 0.1, 14)], o)
    ob = ob_box(s, ch, OB_I, 19, RED); s.fade(ob, o + 0.4, 0.35)
    dl = s.pill(540, 1210, L("DELETE ZONE?", "ลบโซนทิ้ง?"), "#1b1e23", GREY, 28, 0, False); s.pop(dl, o + 0.6, 0.35, 0.5)
    xd = xmark(s, 720, 1210, 20, RED, 7); s.draw(xd, FW("keep", "delete", "ลบ") + 0.2, 0.3)
    t_cc = K("keep2")
    out(dl, t_cc - 0.1, 0.25); out(xd, t_cc - 0.1, 0.25)
    nb = flip_box(s, ch, OB_I, 19, LBLUE, t_cc + 0.2)
    kt = s.label(ch.x(19), ch.y(CB[OB_I][1]) - 12, L("BREAKER · KEEP IT", "BREAKER · เก็บไว้"), 20, LBLUE, 0, 800, 0.06, "end"); s.fade(kt, t_cc + 0.3)
    kp = s.pill(540, 1210, L("CHANGE ITS COLOUR, KEEP IT", "เปลี่ยนสี แล้วเก็บไว้"), LBLUE, "#0b0b0b", 28); s.pop(kp, t_cc + 0.4, 0.35, 0.5)
    ck = check(s, 900, 1210, 20, GREEN, 7); s.draw(ck, t_cc + 0.7, 0.3)
    captions(s, [(o + 0.1, L("DON'T DELETE A BROKEN ZONE", "อย่าลบโซนที่โดนทะลุ"), WHITE), (t_cc - 0.1, L("CHANGE ITS COLOUR AND KEEP IT", "เปลี่ยนสี แล้วเก็บไว้บนกราฟ"), LBLUE)], c, 1352 + 100)

    # 4  a bullish breaker step by step
    o, c = K("draw") - 0.1, K("valid") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("BULLISH BREAKER, STEP BY STEP", "BULLISH BREAKER ทีละขั้น"), 44, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    ch, rid = bchart(s, n=24)
    t1, t2, t3, t4 = K("d1"), K("d2"), K("d3"), K("d4")
    t_ob = FW("d1", "last", "แท่งขาขึ้น")
    reveal(rid, ch, [(o + 0.1, 4), (t1 - 0.1, 4), (t1 + 1.0, 8), (t2 + 0.1, 8), (t2 + 1.2, 11), (t3 + 0.1, 11), (t3 + 0.7, 13),
                     (t4 + 0.6, 13), (t4 + 2.2, 18)], o)
    lh = s.label(ch.x(OB_I), ch.y(CB[OB_I][1]) - 30, "LOWER HIGH", 18, WHITE, 0, 800, 0.06); s.fade(lh, t1 + 0.4)
    r7 = ring(s, ch.x(OB_I), ch.y((CB[OB_I][0] + CB[OB_I][3]) / 2), 26, WHITE); s.pop(r7, t_ob, 0.35, 0.3)
    ob = ob_box(s, ch, OB_I, 23, RED); s.fade(ob, t_ob + 0.4, 0.4)
    obt = s.label(ch.x(23), ch.y(CB[OB_I][1]) - 12, L("SELL ORDER BLOCK", "ORDER BLOCK ฝั่งขาย"), 20, RED, 0, 800, 0.06, "end"); s.fade(obt, t_ob + 0.5)
    out(r7, t2 - 0.1, 0.25); out(lh, t2 - 0.1, 0.25)
    ll = hline(s, ch, CB[4][2], 3.6, 11.5, GREY, 3, "6 6"); s.fade(ll, t2, 0.3)
    llt = s.label(ch.x(3.6), ch.y(CB[4][2]) + 28, "LOW", 18, GREY, 0, 800, 0.06, "start"); s.fade(llt, t2 + 0.1)
    rs = ring(s, ch.x(SW_I), ch.y(CB[SW_I][2]) + 4, 18, GOLD); s.pop(rs, t2 + 1.3, 0.35, 0.3)
    st = s.label(ch.x(SW_I) + 34, ch.y(CB[SW_I][2]) + 30, L("SWEEP · SELL SIDE LIQUIDITY", "SWEEP · SELL SIDE LIQUIDITY"), 18, GOLD, 0, 800, 0.06, "start"); s.fade(st, t2 + 1.4)
    rb = ring(s, ch.x(BK_I), ch.y(CB[BK_I][3]), 20, GOLD); s.pop(rb, t3 + 0.8, 0.35, 0.3)
    bt = s.label(ch.x(BK_I) - 30, ch.y(CB[BK_I][3]) - 26, L("BODY CLOSE ABOVE", "ปิดเนื้อเหนือ BLOCK"), 18, GOLD, 0, 800, 0.06, "end"); s.fade(bt, t3 + 0.9)
    out(obt, t4 - 0.1, 0.25); out(rs, t4 - 0.1, 0.25); out(st, t4 - 0.1, 0.25); out(ll, t4 - 0.1, 0.25); out(llt, t4 - 0.1, 0.25)
    nb = flip_box(s, ch, OB_I, 23, LBLUE, t4)
    nbt = s.label(ch.x(23), ch.y(CB[OB_I][1]) - 12, "BULLISH BREAKER", 20, LBLUE, 0, 800, 0.06, "end"); s.fade(nbt, t4 + 0.1)
    rr = ring(s, ch.x(RT_I), ch.y(CB[RT_I][2]) + 4, 18, LBLUE); s.pop(rr, t4 + 1.6, 0.35, 0.3)
    bb = s.label(ch.x(RT_I) + 30, ch.y(CB[RT_I][2]) + 34, L("BUY ON THE RETURN", "ซื้อตอนย่อกลับมา"), 18, LBLUE, 0, 800, 0.06, "start"); s.fade(bb, t4 + 1.7)
    steps = [(t1, L("1  LOWER HIGH + SELL ORDER BLOCK", "1  LOWER HIGH + ORDER BLOCK ขาย")), (t2, L("2  SWEEP THE LOW", "2  SWEEP LOW ด้านล่าง")),
             (t3, L("3  BODY CLOSE ABOVE THE BLOCK", "3  ปิดเนื้อเหนือ BLOCK")), (t4, L("4  IT FLIPS: BULLISH BREAKER", "4  สลับเป็น BULLISH BREAKER"))]
    captions(s, [(t - 0.1, txt_, GOLD if k == 3 else WHITE) for k, (t, txt_) in enumerate(steps)], c, 1352 + 100)

    # 5  four checks
    o, c = K("valid") - 0.1, K("best") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("4 CHECKS", "เช็ค 4 ข้อ"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    ch, rid = bchart(s, 540, 900)
    reveal(rid, ch, [(o + 0.1, 18)], o)
    ob = ob_box(s, ch, OB_I, 19, LBLUE); s.fade(ob, o + 0.4, 0.35)
    v1, v2, v3, v4 = K("v1"), K("v2"), K("v3"), K("v4")
    r1 = ring(s, ch.x(OB_I), ch.y((CB[OB_I][0] + CB[OB_I][3]) / 2), 20, WHITE); s.pop(r1, v1 + 0.2, 0.3, 0.3); out(r1, v2 - 0.1, 0.2)
    r2 = ring(s, ch.x(BK_I), ch.y(CB[BK_I][3]), 18, GOLD); s.pop(r2, v2 + 0.2, 0.3, 0.3); out(r2, v3 - 0.1, 0.2)
    r3 = ring(s, ch.x(15), ch.y(CB[15][2]), 18, WHITE); s.pop(r3, v3 + 0.2, 0.3, 0.3); out(r3, v4 - 0.1, 0.2)
    r4 = ring(s, ch.x(RT_I), ch.y(CB[RT_I][2]) + 4, 18, GREEN); s.pop(r4, v4 + 0.2, 0.3, 0.3)
    rows(s, [("A REAL ORDER BLOCK FIRST", "มี ORDER BLOCK จริงก่อน", WHITE), ("A BODY CLOSE THROUGH IT, NOT A WICK", "ปิดเนื้อทะลุ ไม่ใช่แค่ไส้", WHITE),
             ("PRICE COMES BACK TO RETEST", "ราคาย่อกลับมา RETEST", WHITE), ("A REACTION: WICK · ENGULFING · CHoCH", "มีปฏิกิริยา: ไส้ · ENGULFING · CHoCH", GOLD)],
         [v1, v2, v3, v4], y0=990, dy=108, size=26)

    # 6  the best breakers: right after a sweep, with a gap
    o, c = K("best") - 0.1, K("entry") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("THE BEST BREAKERS", "BREAKER ที่ดีที่สุด"), 50, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    ch, rid = bchart(s, 540, 960)
    reveal(rid, ch, [(o + 0.1, 13)], o)
    ob = ob_box(s, ch, OB_I, 19, LBLUE); s.fade(ob, o + 0.4, 0.35)
    b1, b2 = K("b1"), K("b2")
    ll = hline(s, ch, CB[4][2], 3.6, 11.5, GREY, 3, "6 6"); s.fade(ll, b1, 0.3)
    rs = ring(s, ch.x(SW_I), ch.y(CB[SW_I][2]) + 4, 18, GOLD); s.pop(rs, b1 + 0.3, 0.35, 0.3)
    sl_ = s.label(ch.x(SW_I) + 30, ch.y(CB[SW_I][2]) + 30, "SWEEP", 18, GOLD, 0, 800, 0.06, "start"); s.fade(sl_, b1 + 0.4)
    gp = rbox(s, ch.x(BK_I) - 14, ch.y(CB[13][2]), ch.x(BK_I) + 14, ch.y(CB[11][1]), GOLD, 0.0, 0.95, 3, 0, "8 6"); s.fade(gp, b2 + 0.3, 0.3)
    gt = s.label(ch.x(BK_I) - 26, ch.y((CB[13][2] + CB[11][1]) / 2) + 7, "GAP", 20, GOLD, 0, 800, 0.08, "end"); s.fade(gt, b2 + 0.4)
    rows(s, [("RIGHT AFTER A LIQUIDITY SWEEP", "เกิดหลัง SWEEP LIQUIDITY", WHITE), ("LEAVES A GAP WHEN IT BREAKS", "ตอนทะลุ ทิ้งช่องว่าง (GAP)", GOLD)],
         [b1, b2], y0=1070, dy=120, size=28)

    # 7  how to trade it: limit or confirmation; stop; next liquidity ~1:3; wider stop = smaller lot
    o, c = K("entry") - 0.1, K("mist") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("HOW TO TRADE IT", "วิธีเทรด"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    ch, rid = bchart(s, 560, 1160, n=24)
    e1, e2, e3, e4 = K("e1"), K("e2"), K("e3"), K("e4")
    reveal(rid, ch, [(o + 0.1, 15), (e3 + 0.4, 15), (e3 + 1.6, 18)], o)
    ob = ob_box(s, ch, OB_I, 23, LBLUE); s.fade(ob, o + 0.4, 0.35)
    ent = (CB[OB_I][1] + CB[OB_I][2]) / 2
    en = hline(s, ch, ent, 14.5, 23.5, WHITE, 4, ""); s.fade(en, e1 + 0.2, 0.3)
    et = s.label(ch.x(23.5), ch.y(ent) - 10, L("LIMIT IN THE ZONE", "LIMIT ในโซน"), 18, WHITE, 0, 800, 0.06, "end"); s.fade(et, e1 + 0.3)
    cf = s.pill(300, 1250, L("OR WAIT FOR CONFIRMATION", "หรือรอสัญญาณยืนยัน"), "#1b1e23", WHITE, 24, 0, False); s.pop(cf, FW("e1", "wait", "รอ"), 0.35, 0.5)
    sl1 = hline(s, ch, CB[OB_I][2] - 0.6, 14.5, 23.5, RED, 3, "10 8"); s.fade(sl1, e2 + 0.1, 0.3)
    s1t = s.label(ch.x(23.5), ch.y(CB[OB_I][2] - 0.6) + 26, L("STOP BEYOND THE BREAKER", "STOP เลย BREAKER"), 18, RED, 0, 800, 0.06, "end"); s.fade(s1t, e2 + 0.2)
    sl2 = hline(s, ch, CB[SW_I][2] - 0.6, 9.5, 23.5, RED, 2, "4 8"); s.fade(sl2, FW("e2", "swept", "sweep"), 0.3)
    s2t = s.label(ch.x(23.5), ch.y(CB[SW_I][2] - 0.6) + 26, L("OR BEYOND THE SWEPT LOW", "หรือเลย LOW ที่โดน SWEEP"), 18, RED, 0, 800, 0.06, "end"); s.fade(s2t, FW("e2", "swept", "sweep") + 0.1)
    tg = hline(s, ch, CB[13][1], 12.5, 23.5, LBLUE, 3, ""); s.fade(tg, e3 + 0.1, 0.3)
    tgt = s.label(ch.x(12.2), ch.y(CB[13][1]) + 6, L("TARGET: OLD HIGH (LIQUIDITY)", "เป้า: HIGH เดิม (LIQUIDITY)"), 18, LBLUE, 0, 800, 0.06, "end"); s.fade(tgt, e3 + 0.2)
    rr = s.pill(820, 1250, "≈ 1 : 3", GOLD, "#0b0b0b", 28); s.pop(rr, FW("e3", "three", "สาม"), 0.35, 0.5)
    out(cf, e4 - 0.1, 0.25); out(rr, e4 - 0.1, 0.25)
    lw = s.pill(540, 1250, L("WIDER STOP = SMALLER LOT", "STOP กว้าง = ลด LOT"), GOLD, "#0b0b0b", 28); s.pop(lw, FW("e4", "lot", "lot") - 0.3, 0.35, 0.5)
    captions(s, [(e1 - 0.1, L("LIMIT IN THE ZONE, OR WAIT TO CONFIRM", "LIMIT ในโซน หรือรอยืนยัน"), WHITE), (e2 - 0.1, L("STOP BEYOND THE BREAKER", "STOP เลย BREAKER ไป"), RED),
                 (e3 - 0.1, L("TARGET THE NEXT LIQUIDITY", "เป้า: LIQUIDITY ถัดไป"), LBLUE), (e4 - 0.1, L("LONGER WAIT = WIDER STOP = SMALLER LOT", "รอนาน = STOP กว้าง = ลด LOT"), GOLD)],
             c, 1352 + 100)

    # 8  four common mistakes
    o, c = K("mist") - 0.1, K("ex") - 0.1
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("4 COMMON MISTAKES", "4 ข้อที่คนพลาดบ่อย"), 50, RED, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    ms = [K("m1"), K("m2"), K("m3"), K("m4")]
    boxes = [(60, 540), (560, 540), (60, 920), (560, 920)]
    names = [L("A WICK IS NOT A BREAK", "ไส้ทะลุ ไม่ใช่การเบรก"), L("SELLING A FLIPPED ZONE", "ขายในโซนที่สลับแล้ว"),
             L("CHASING THE BREAKOUT", "ไล่ซื้อแท่งเบรก"), L("HOLDING AFTER A CLOSE BACK", "ถือต่อทั้งที่ปิดกลับทะลุ")]
    for k, ((x0, y0), t, nm_) in enumerate(zip(boxes, ms, names)):
        pn = panel(s, x0, y0, 460, 340); s.fade(pn, t - 0.15, 0.3)
        nl = s.label(x0 + 230, y0 + 300, nm_, 22, WHITE, 0, 800, 0.04); s.fade(nl, t)
        if k == 0:      # a wick pokes above the box: not a break
            b = rbox(s, x0 + 30, y0 + 120, x0 + 430, y0 + 170, RED, 0.28, 0.9, 2); s.fade(b, t - 0.1, 0.3)
            ck = s.raw(f'<g id="@ID@" style="opacity:0"><line x1="{x0 + 230}" y1="{y0 + 70}" x2="{x0 + 230}" y2="{y0 + 250}" stroke="#fff" stroke-width="4"/>'
                       f'<rect x="{x0 + 214}" y="{y0 + 180}" width="32" height="50" fill="{DOWN}"/></g>', "mk"); s.fade(ck, t + 0.2, 0.3)
            r = ring(s, x0 + 230, y0 + 90, 18, GOLD); s.pop(r, t + 0.5, 0.3, 0.3)
        elif k == 1:    # flipped to support (blue), someone still sells
            b = rbox(s, x0 + 30, y0 + 170, x0 + 430, y0 + 220, LBLUE, 0.28, 0.9, 2); s.fade(b, t - 0.1, 0.3)
            zig(s, [(x0 + 40, y0 + 250), (x0 + 140, y0 + 60), (x0 + 220, y0 + 160), (x0 + 330, y0 + 50)], t + 0.1, 0.9)
            sp = s.pill(x0 + 230, y0 + 120, "SELL", RED, WHITE, 22); s.pop(sp, t + 0.5, 0.3, 0.5)
        elif k == 2:    # buying the top of the breakout candle
            b = rbox(s, x0 + 30, y0 + 190, x0 + 430, y0 + 240, LBLUE, 0.28, 0.9, 2); s.fade(b, t - 0.1, 0.3)
            zig(s, [(x0 + 40, y0 + 250), (x0 + 200, y0 + 60), (x0 + 300, y0 + 200), (x0 + 420, y0 + 120)], t + 0.1, 0.9)
            bp = s.pill(x0 + 200, y0 + 40, "BUY", GREEN, "#0b0b0b", 22); s.pop(bp, t + 0.5, 0.3, 0.5)
        else:           # closes back through the breaker: get out
            b = rbox(s, x0 + 30, y0 + 120, x0 + 430, y0 + 170, LBLUE, 0.28, 0.9, 2); s.fade(b, t - 0.1, 0.3)
            zig(s, [(x0 + 40, y0 + 60), (x0 + 160, y0 + 140), (x0 + 240, y0 + 90), (x0 + 360, y0 + 240)], t + 0.1, 0.9)
            xp = s.pill(x0 + 360, y0 + 70, L("EXIT", "ออก"), GOLD, "#0b0b0b", 22); s.pop(xp, FW("m4", "over", "จบ") - 0.2, 0.3, 0.5)
        xm = xmark(s, x0 + 420, y0 + 40, 16, RED, 6); s.draw(xm, t + 0.7, 0.3)
    captions(s, [(ms[0] - 0.1, L("1  A WICK IS NOT A BREAK", "1  แค่ไส้ทะลุ ไม่นับ"), WHITE), (ms[1] - 0.1, L("2  DON'T SELL A ZONE THAT FLIPPED", "2  อย่าขายในโซนที่สลับแล้ว"), WHITE),
                 (ms[2] - 0.1, L("3  WAIT FOR THE RETEST", "3  รอ RETEST อย่าไล่ราคา"), WHITE),
                 (ms[3] - 0.1, L("4  CLOSED BACK THROUGH? GET OUT", "4  ปิดกลับทะลุ = ออก"), GOLD)], c, 1352 + 100)

    # 9  gold example (no trade prices)
    o, c = K("ex") - 0.1, K("save") - 0.1
    s = S(o, c)
    tag(s, EP)
    hp = s.pill(540, 450, L("GOLD  ·  EDUCATIONAL EXAMPLE", "ทองคำ  ·  ตัวอย่างเพื่อการศึกษา"), WHITE, "#0b0b0b", 26); s.pop(hp, o + 0.2, 0.4, 0.5)
    G_ = [(3950, 3951, 3941, 3942), (3942, 3943, 3932, 3933.5), (3933.5, 3934.6, 3925, 3926), (3926, 3927.2, 3917.6, 3919), (3919, 3920.2, 3914.4, 3917.4),
          (3917.4, 3924.8, 3916.6, 3924), (3924, 3930, 3923.2, 3929.2), (3929.2, 3933.4, 3928.4, 3932.6), (3932.6, 3933, 3924.6, 3925.4),
          (3925.4, 3926, 3918.6, 3919.4), (3919.4, 3920, 3910.6, 3913.2), (3913.2, 3922, 3912.4, 3921.2), (3921.2, 3936.4, 3920.4, 3935.6),
          (3935.6, 3942.4, 3935, 3941.4), (3941.4, 3942.6, 3936.8, 3937.6), (3937.6, 3938.4, 3932.2, 3933), (3933, 3934.4, 3929.6, 3934.2),
          (3934.2, 3941.6, 3933.4, 3940.8), (3940.8, 3948.6, 3940, 3947.8), (3947.8, 3952, 3947, 3951.2)]
    ch = Chart(G_, 25, 70, 960, 560, 1200, 3904, 3956, 0.62); ch.C = G_
    rid = candles_clip(s, ch)
    t_lh, t_sw = FW("ex", "lower", "lower"), FW("ex", "swept", "sweep")
    t_up, t_gp = K("ex2"), FW("ex2", "gap", "ช่องว่าง")
    t_tp, t_wk, t_tu = FW("ex3", "tapped", "แตะ"), FW("ex3", "rejection", "ไส้"), FW("ex3", "turned", "วิ่งขึ้น")
    t_sl, t_tg = FW("ex3", "stop", "stop"), FW("ex3", "target", "เป้า")
    reveal(rid, ch, [(o + 0.1, 6), (t_lh - 0.2, 6), (t_lh + 0.6, 8), (t_sw - 0.3, 8), (t_sw + 0.6, 10), (t_up - 0.1, 10), (t_up + 0.9, 13),
                     (t_tp - 0.4, 13), (t_tp + 0.4, 16), (t_tu - 0.1, 16), (t_tu + 1.0, 19)], o)
    lh = s.label(ch.x(7), ch.y(3933.4) - 28, "LOWER HIGH", 18, WHITE, 0, 800, 0.06); s.fade(lh, t_lh + 0.3)
    ob = ob_box(s, ch, 7, 24, RED); s.fade(ob, t_lh + 0.7, 0.4)
    obt = s.label(ch.x(24), ch.y(3933.4) - 12, L("SELL BLOCK", "BLOCK ขาย"), 20, RED, 0, 800, 0.06, "end"); s.fade(obt, t_lh + 0.8)
    ll = hline(s, ch, 3914.4, 3.6, 11.5, WHITE, 3, "6 6"); s.fade(ll, t_sw - 0.3, 0.3)
    llt = s.label(ch.x(3.6), ch.y(3914.4) + 28, L("LAST LOW", "LOW ล่าสุด"), 18, WHITE, 0, 800, 0.06, "start"); s.fade(llt, t_sw - 0.2)
    rs = ring(s, ch.x(10), ch.y(3910.6) + 4, 16, GOLD); s.pop(rs, t_sw + 0.7, 0.35, 0.3)
    rb = ring(s, ch.x(12), ch.y(3935.6), 18, GOLD); s.pop(rb, t_up + 0.5, 0.35, 0.3)
    gp = rbox(s, ch.x(12) - 12, ch.y(3935), ch.x(12) + 12, ch.y(3922), GOLD, 0.0, 0.9, 3, 0, "6 5"); s.fade(gp, t_gp, 0.3)
    gt = s.label(ch.x(12) - 22, ch.y(3928.5) + 7, "GAP", 18, GOLD, 0, 800, 0.06, "end"); s.fade(gt, t_gp + 0.1)
    out(obt, t_tp - 0.5, 0.25); out(ll, t_tp - 0.5, 0.25); out(llt, t_tp - 0.5, 0.25); out(rs, t_tp - 0.5, 0.25)
    nb = flip_box(s, ch, 7, 24, LBLUE, t_tp - 0.4)
    nbt = s.label(ch.x(24), ch.y(3933.4) - 12, "BREAKER", 20, LBLUE, 0, 800, 0.06, "end"); s.fade(nbt, t_tp - 0.3)
    rw = ring(s, ch.x(16), ch.y(3929.6) + 4, 16, WHITE); s.pop(rw, t_wk, 0.35, 0.3)
    wt = s.label(ch.x(16) - 26, ch.y(3929.6) + 30, L("REJECTION WICK", "ไส้ปฏิเสธ"), 18, WHITE, 0, 800, 0.06, "end"); s.fade(wt, t_wk + 0.1)
    sll = hline(s, ch, 3927.2, 13, 24, RED, 3, "10 8"); s.fade(sll, t_sl - 0.1, 0.3)
    slt = s.label(ch.x(24), ch.y(3927.2) + 28, L("STOP BELOW THE ZONE", "STOP ใต้โซน"), 18, RED, 0, 800, 0.04, "end"); s.fade(slt, t_sl + 0.1)
    th_ = hline(s, ch, 3951, 0, 24, LBLUE, 3); s.fade(th_, t_tg - 0.2, 0.3)
    tht = s.label(ch.x(10), ch.y(3951) + 28, L("TARGET: THE HIGH ABOVE", "เป้า: HIGH ด้านบน"), 18, LBLUE, 0, 800, 0.04); s.fade(tht, t_tg + 0.1)
    s.label(540, 1262, L("* ILLUSTRATION, NOT A REAL TRADE", "* ภาพตัวอย่าง ไม่ใช่เทรดจริง"), 20, GREY, 1, 600, 0.06)
    captions(s, [(o + 0.1, L("LOWER HIGH, THEN A SWEEP OF THE LOW", "LOWER HIGH แล้ว SWEEP LOW"), WHITE),
                 (t_up - 0.1, L("STRONG CLOSE ABOVE THE SELL BLOCK + A GAP", "ปิดแรงเหนือ BLOCK ขาย + GAP"), GOLD),
                 (t_tp - 0.1, L("RETEST: TAP, REJECTION WICK, UP", "RETEST: แตะ ไส้ปฏิเสธ แล้วขึ้น"), LBLUE),
                 (t_sl - 0.2, L("STOP BELOW THE ZONE, TARGET THE HIGH ABOVE", "STOP ใต้โซน เป้า HIGH ด้านบน"), GREEN)], c, 1352 + 40)

    # 10  save this
    o, c = K("save") - 0.1, K("quiz") - 0.1
    s = S(o, c)
    tag(s, EP)
    s.label(540, 450, L("SAVE THIS", "เซฟไว้"), 64, WHITE, 1, 800, 0.06)
    s.label(540, 530, L("BREAKER BLOCKS  ·  3 RULES", "BREAKER BLOCK  ·  3 กฎ"), 28, GOLD, 1, 700, 0.12)
    rows(s, [("AN ORDER BLOCK BROKEN BY A BODY CLOSE", "ORDER BLOCK ที่โดนปิดเนื้อทะลุ", WHITE), ("WAIT FOR THE RETEST + A REACTION", "รอ RETEST + ปฏิกิริยา อย่าไล่", WHITE),
             ("CLOSES BACK THROUGH? GET OUT", "ปิดกลับทะลุ? ออก", GOLD)], [K("s1"), K("s2"), K("s3")], y0=690, dy=150, size=26)
    sc = s.label(540, 1200, L("SCREENSHOT IT", "แคปเก็บไว้"), 26, GREY, 0, 700, 0.2); s.fade(sc, K("s3") + 1.0, 0.4)

    # 11  think along: three candles, the gap between candle 1's high and candle 3's low (answer: FVG, ep 8)
    o, c = K("quiz") - 0.1, K("order") - 0.05
    s = S(o, c)
    tag(s, EP)
    hd = s.label(540, 450, L("THINK ALONG", "คิดตาม"), 64, GOLD, 0, 800, 0.06); s.pop(hd, o + 0.15, 0.4, 0.6)
    C = [(56, 58.4, 55.6, 58.0), (58.0, 61.0, 57.6, 60.6), (60.6, 69.4, 60.2, 69.0), (69.0, 71.6, 65.0, 71.2), (71.2, 72.4, 69.8, 72.0)]
    ch = Chart(C, 6, 200, 880, 580, 1080, 53, 75, 0.62); ch.C = C
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(o + 0.1, 0), (K("q") + 0.1, 0), (K("q") + 1.2, 3), (K("ask") + 0.4, 4)], o)
    t_h, t_l = FW("q", "high", "high"), FW("q", "low", "low")
    for k, i in enumerate((1, 2, 3)):
        nn = s.label(ch.x(i), ch.y(C[i][2]) + 44, str(k + 1), 28, GOLD, 0, 800, 0); s.fade(nn, K("q") + 0.6 + 0.3 * k)
    h1 = hline(s, ch, C[1][1], 0.6, 4.6, WHITE, 3, "8 6"); s.fade(h1, t_h, 0.3)
    h1t = s.label(ch.x(4.6) + 10, ch.y(C[1][1]) + 7, L("1 HIGH", "HIGH แท่ง 1"), 18, WHITE, 0, 800, 0.06, "start"); s.fade(h1t, t_h + 0.1)
    l3 = hline(s, ch, C[3][2], 0.6, 4.6, WHITE, 3, "8 6"); s.fade(l3, t_l, 0.3)
    l3t = s.label(ch.x(4.6) + 10, ch.y(C[3][2]) + 7, L("3 LOW", "LOW แท่ง 3"), 18, WHITE, 0, 800, 0.06, "start"); s.fade(l3t, t_l + 0.1)
    gp = rbox(s, ch.x(1.6), ch.y(C[3][2]), ch.x(3.4), ch.y(C[1][1]), GOLD, 0.25, 0.95, 3, 0, "8 6"); s.fade(gp, K("ask") + 0.1, 0.4)
    q = s.label(ch.x(1.6) - 50, ch.y((C[1][1] + C[3][2]) / 2) + 20, "?", 70, GOLD, 0, 800, 0); s.pop(q, K("ask") + 0.4, 0.4, 0.5)
    cm = s.label(540, 1240, L("COMMENT YOUR ANSWER  ·  ANSWER IN EP 8", "ตอบในคอมเมนต์  ·  เฉลยตอนหน้า"), 26, GOLD, 0, 800, 0.08); s.fade(cm, K("ans") + 0.1, 0.4)
    captions(s, [(K("q") - 0.1, L("THREE CANDLES IN A ROW", "เทียนสามแท่งติดกัน"), WHITE),
                 (t_h - 0.1, L("CANDLE 1'S HIGH, CANDLE 3'S LOW: NO TOUCH", "HIGH แท่ง 1 กับ LOW แท่ง 3 ไม่แตะกัน"), WHITE),
                 (K("ask") - 0.1, L("WHAT IS THIS EMPTY SPACE?", "ช่องว่างนี้เรียกว่าอะไร?"), GOLD),
                 (FW("ans", "next", "ตอนหน้า") - 0.1, L("NEXT EPISODE: FAIR VALUE GAPS", "ตอนหน้า: FAIR VALUE GAP"), GOLD)], c, 1352 + 100)
    outro(K("order") - 0.05)
