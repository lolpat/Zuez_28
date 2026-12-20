"""OTM short "Not normal" (EN otm-notnormal / TH otm-notnormal-th).
A trader goes a week without a trade and his friends think something's wrong with him. Nothing is: he's not normal,
and in trading normal loses. Most believe good traders trade a lot. Normal: trade every day, risk 10%, forget losses;
him: wait for the setup, risk 1%, write every loss down. Exceptional means being the exception. Where most go wrong:
feeling abnormal and going back to normal (more trades, bigger size, crowd results). Challenge: skip every trade that
isn't your setup. Close: if your trading looks normal, expect normal results.
Techniques (one figure stepping out of a line of identical figures, a normal-vs-him comparison) were learned from a
motivational clip the trader shared; no words, footage or likeness of the speaker were used, and the script, drawings
and voice are our own."""
from motlib import *

LINE_X = (160, 260, 360, 460, 620, 720, 820, 920)


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  a whole week without a single trade; his friends think something's wrong
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    tw = FWs("hook", "week", "ทั้งสัปดาห์")
    days = (("MON", "จ."), ("TUE", "อ."), ("WED", "พ."), ("THU", "พฤ."), ("FRI", "ศ."))
    for k, (en, th) in enumerate(days):
        x = 300 + 120 * k
        bx = card(s, x, 600, 100, 110, "rgba(255,255,255,0.5)", "", "rgba(255,255,255,0.03)", 14); s.fade(bx, 0.2 + 0.08 * k)
        dl = txt(s, x, 580, en, th, 22, LBL, 700); s.fade(dl, 0.2 + 0.08 * k)
        z = s.label(x, 630, "0", 30, GREY, 0, 800, 0.02); s.fade(z, tw + 0.15 * k)
    tt = txt(s, 540, 710, "TRADES THIS WEEK: 0", "เทรดสัปดาห์นี้: 0", 28, WHITE); s.fade(tt, tw + 0.9)
    floor(s, 0.2)
    f = fig(s, 540, 0.85); s.fade(f, 0.3, 0.4)
    crowd(s, (200, 320, 760, 880), 0.6, 0.6)
    twr = FWs("hook", "wrong", "เป็นอะไรแน่")
    for k, x in enumerate((200, 320, 760, 880)):
        b = bubble(s, x, 890 - 30 * (k % 2), 90, "?!", "?!", WHITE, "#111", 26, 1 if x < 540 else -1); s.pop(b, twr - 0.2 + 0.1 * k, 0.3, 0.5)
    q = s.pill(540, 820, L("IS THERE?", "จริงไหม?"), GOLDC, "#1a1208", 32); s.pop(q, K("what") + 0.1, 0.4, 0.5)

    # 2  no. He's just not normal. In trading, normal loses.
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    floor(s, o)
    crowd(s, LINE_X, o, 0.6, dt=0.02)
    f = fig(s, 540, 0.85, GOLDC); s.fade(f, o, 0.3)
    tn = FWs("reveal", "normal", "ไม่ปกติ")
    move(f, tn - 0.2, 0, -70, 0.5, "back.out(1.6)")
    sp = spot_cone(s, 540, 700, wt=50, wb=200, op=0.5); s.fade(sp, tn - 0.1, 0.4)
    nn = big(s, 540, 610, L("NOT NORMAL.", "ไม่ปกติ"), 84, GOLDC); s.pop(nn, tn, 0.45, 0.6)
    tl_ = FWs("reveal", "loses", "คนที่แพ้")
    nl = txt(s, 540, 690, "IN TRADING, NORMAL LOSES", "ในการเทรด คนปกติคือคนที่แพ้", 32, RED); s.fade(nl, tl_ - 0.3)

    # 3  most believe a good trader trades a lot: more setups, more screens, more action
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    q = txt(s, 540, 580, "“A GOOD TRADER TRADES A LOT”", "“เทรดเดอร์เก่ง ต้องเทรดเยอะ”", 34, LBL); s.fade(q, o + 0.3)
    for k, (en, th, we, wt, x, y, r) in enumerate([("MORE SETUPS", "SETUP เยอะ", "setups", "setup", 330, 700, -6),
                                                   ("MORE SCREENS", "จอเยอะ", "screens", "จอเยอะ", 740, 760, 5),
                                                   ("MORE ACTION", "เข้าออกเยอะ", "action", "เข้าออกเยอะ", 480, 860, -3)]):
        t = FWs("belief", we, wt)
        p = s.pill(x, y, L(en, th), "#2a2d33", WHITE, 30, glow=False); s.pop(p, t - 0.1, 0.35, 0.5)
        tl(f'tl.to("#{p}", {{rotation: {r}, transformOrigin: "50% 50%", duration: 0.12, yoyo: true, repeat: 7}}, {t + 0.3:.3f});')
    for k in range(3):
        sc = card(s, 300 + 240 * k, 1040, 200, 130, "rgba(255,255,255,0.4)", "", "rgba(255,255,255,0.03)", 10); s.fade(sc, FWs("belief", "screens", "จอเยอะ") + 0.1 * k)
        zz = poly(s, [(220 + 240 * k + 20 * i, 1040 + (30 if i % 2 else -30)) for i in range(9)], RED if k == 1 else LBL, 3); s.draw(zz, FWs("belief", "screens", "จอเยอะ") + 0.2 + 0.1 * k, 0.4)

    # 4  normal vs him: every day vs waits for setup; risk 10% vs 1%; forgets losses vs writes every one down
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    h1 = txt(s, 310, 560, "NORMAL", "คนปกติ", 30, GREY); s.fade(h1, o + 0.2)
    h2 = txt(s, 770, 560, "HIM", "เขา", 30, GOLDC); s.fade(h2, o + 0.2)
    dv = s.path("M 540 530 V 1000", "rgba(255,255,255,0.3)", 2); s.draw(dv, o + 0.2, 0.5)
    rows = [("TRADES EVERY DAY", "เทรดทุกวัน", "every", "ทุกวัน", "WAITS FOR HIS SETUP", "รอ SETUP ของเขา", "waits", "เขารอ"),
            ("RISKS 10%", "เสี่ยง 10%", "ten", "สิบเปอร์เซ็นต์", "RISKS 1%", "เสี่ยง 1%", "one", "เขาเสี่ยงหนึ่ง"),
            ("FORGETS LOSSES", "ลืมไม้ที่แพ้", "forget", "ลืม", "WRITES EVERY ONE DOWN", "จดไว้ทุกไม้", "writes", "จดไว้")]
    for k, (a_en, a_th, a_w, a_wt, b_en, b_th, b_w, b_wt) in enumerate(rows):
        y = 660 + 130 * k
        ta = FWs("proof", a_w, a_wt); tb = FWs("proof", b_w, b_wt)
        a = card(s, 310, y, 400, 96, "rgba(255,255,255,0.3)", "8 6", "rgba(255,255,255,0.02)", 16); s.fade(a, ta - 0.15)
        at = txt(s, 310, y + 10, a_en, a_th, 26, GREY); s.fade(at, ta - 0.1)
        b = card(s, 770, y, 400, 96, GOLDC, "", "rgba(242,199,92,0.08)", 16); s.fade(b, tb - 0.15)
        bt = txt(s, 770, y + 10, b_en, b_th, 26, WHITE); s.fade(bt, tb - 0.1)

    # 5  exceptional means you're the exception — so most traders will find you strange
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    floor(s, o)
    crowd(s, LINE_X, o, 0.6, dt=0.02)
    tex = FWs("question", "exception", "ข้อยกเว้น")
    f = fig(s, 540, 0.85, GOLDC); s.fade(f, o, 0.3)
    move(f, tex - 0.3, 0, -70, 0.5, "back.out(1.6)")
    br = s.path("M 470 880 L 470 860 L 610 860 L 610 880", GOLDC, 3); s.draw(br, tex, 0.4)
    ex = s.pill(540, 800, L("THE EXCEPTION", "ข้อยกเว้น"), GOLDC, "#1a1208", 32); s.pop(ex, tex + 0.1, 0.4, 0.6)
    tst = FWs("question", "strange", "แปลก", n=1)
    for k, x in enumerate(LINE_X):
        qq = s.label(x, 955, "?", 34, LBL, 0, 800, 0.02); s.pop(qq, tst - 0.2 + 0.05 * k, 0.3, 0.4)
    st = txt(s, 540, 600, "MOST TRADERS WILL FIND YOU STRANGE", "คนส่วนใหญ่จะมองว่าคุณแปลก", 30, LBL); s.fade(st, tst)

    # 6  where most go wrong: they feel abnormal, go back to normal: more trades, bigger size, the crowd's results
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    floor(s, o)
    crowd(s, LINE_X, o + 0.2, 0.6, dt=0.02)
    f = fig(s, 540, 0.85, GOLDC); s.fade(f, o + 0.2, 0.3)
    move(f, o + 0.2, 0, -70, 0.01)
    tbk = FWs("wrong", "abnormal", "ไม่ปกติ")
    move(f, tbk + 0.4, 0, 0, 0.6)
    tl(f'tl.to("#{f}", {{fill: "#8a9099", duration: 0.6}}, {tbk + 0.6:.3f});')
    for k, (en, th, we, wt) in enumerate([("MORE TRADES", "เทรดถี่ขึ้น", "trades", "เทรดถี่ขึ้น"), ("BIGGER SIZE", "ไม้ใหญ่ขึ้น", "bigger", "ไม้ใหญ่ขึ้น")]):
        t = FWs("wrong", we, wt)
        p = s.pill(380 + 320 * k, 640, L(en, th), "#2a2d33", WHITE, 28, glow=False); s.pop(p, t - 0.1, 0.35, 0.6)
    tr = FWs("wrong", "results", "ผลลัพธ์แบบฝูง")
    cr = s.pill(540, 760, L("CROWD RESULTS", "ผลลัพธ์แบบฝูง"), RED, WHITE, 30); s.pop(cr, tr - 0.2, 0.4, 0.6)

    # 7  challenge: this week skip every trade that isn't your setup. Comment your "not normal" habit.
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "THIS WEEK", "สัปดาห์นี้")
    tsk = FWs("challenge", "skip", "ข้ามทุกไม้")
    for k in range(5):
        x = 260 + 140 * k; mine = (k == 3)
        cd = card(s, x, 720, 110, 170, GOLDC if mine else "rgba(255,255,255,0.4)", "", "rgba(255,255,255,0.03)", 14); s.fade(cd, o + 0.3 + 0.08 * k)
        pts = [(x - 40 + 16 * i, 760 - (i * 14 if mine else (25 if i % 2 else -10))) for i in range(6)]
        pl = poly(s, pts, GOLDC if mine else LBL, 3); s.draw(pl, o + 0.4 + 0.08 * k, 0.4)
        if mine:
            ck = check(s, x, 850, 18, GOLDC, 6); s.draw(ck, tsk + 0.9, 0.3)
        else:
            xm = xmark(s, x, 850, 16, RED, 5); s.draw(xm, tsk + 0.15 * (k if k < 3 else k - 1), 0.25)
    lg = txt(s, 540, 930, "ONLY YOUR SETUP", "เฉพาะ SETUP ของคุณ", 28, GOLDC); s.fade(lg, tsk + 1.0)
    comment(s, K("comment"), "YOUR “NOT NORMAL” HABIT?", "นิสัยที่ทำให้คุณไม่ปกติ?", 1100)

    # 8  if your trading looks normal, expect normal results
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o)
    ids = crowd(s, LINE_X, o, 0.6, dt=0.02)
    f = fig(s, 540, 0.85, GOLDC); s.fade(f, o, 0.3)
    l1 = txt(s, 540, 580, "NORMAL TRADING", "เทรดแบบปกติ", 40, LBL); s.fade(l1, o + 0.2)
    tr = K("results")
    l2 = big(s, 540, 670, L("= NORMAL RESULTS", "= ผลลัพธ์แบบปกติ"), 56, WHITE); s.pop(l2, tr + 0.1, 0.45, 0.6)
    for k, i_ in enumerate(ids):
        dim(i_, tr + 0.8 + 0.05 * k, 0.15)
    move(f, tr + 0.8, 0, -70, 0.5, "back.out(1.6)")
    sp = spot_cone(s, 540, 760, wt=50, wb=200, op=0.55); s.fade(sp, tr + 0.9, 0.5)

    outro(K("order") - 0.05)
