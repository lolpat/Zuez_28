"""OTM short "The market isn't watching you" (EN otm-spotlight / TH otm-spotlight-th).
Stopped out by two pips, then price runs to the target: "the market came for my stop". It didn't; the market doesn't
know he exists (the spotlight effect). Your order is one drop in an ocean; most stops sit just past the obvious high or
low, so price went where the crowd's stops were. You're the main character on your own chart. Where most go wrong:
taking it personally and revenge trading. Challenge: was my stop where everyone else's was? Place it where your idea is
wrong. Close: the market isn't watching you; stop taking it personally and trade clearly.
Techniques (a lone figure under a spotlight, a crowd that seems to watch, a one-in-a-crowd highlight, a tiny marker
lost in a big grid) were learned from a psychology explainer the trader shared; script, drawings and voice are our
own, and no real person is shown or named."""
from motlib import *


def eye(s, x, y, r=12, col=WHITE):
    return s.raw(f'<g id="@ID@" style="opacity:0"><path d="M {x - r * 1.6} {y} Q {x} {y - r * 1.3} {x + r * 1.6} {y} Q {x} {y + r * 1.3} {x - r * 1.6} {y} Z" '
                 f'fill="none" stroke="{col}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="{r * 0.5:.1f}" fill="{col}"/></g>', "ey")


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  stopped out by two pips, then price rips to the target without him. "The market came for my stop."
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    cd = card(s, 540, 650, 700, 400); s.fade(cd, 0.1, 0.4)
    sl = s.path("M 220 760 H 860", RED, 3, style="stroke-dasharray:12 10"); s.fade(sl, 0.3)
    slt = s.label(870, 768, "SL", 24, RED, 0, 800, 0.02, "start"); s.fade(slt, 0.3)
    tp = s.path("M 220 520 H 860", GOLDC, 3, style="stroke-dasharray:12 10"); s.fade(tp, 0.4)
    tpt = s.label(870, 528, "TP", 24, GOLDC, 0, 800, 0.02, "start"); s.fade(tpt, 0.4)
    en = s.path("M 220 680 H 860", "rgba(255,255,255,0.35)", 2); s.fade(en, 0.4)
    ent = s.label(210, 688, "ENTRY", 18, LBL, 0, 700, 0.02, "end"); s.fade(ent, 0.4)
    tst = FWs("hook", "stopped", "เทรดเดอร์คนหนึ่งโดน")
    p1 = poly(s, [(240, 680), (300, 700), (350, 690), (410, 730), (450, 720), (480, 768)], WHITE, 4); s.draw(p1, 0.5, max(0.6, tst - 0.4), "none")
    so = s.pill(480, 830, L("STOPPED OUT", "โดน STOP"), RED, WHITE, 24); s.pop(so, tst + 0.4, 0.35, 0.6)
    trp = FWs("hook", "rips", "พุ่ง")
    p2 = poly(s, [(480, 768), (520, 720), (560, 690), (610, 640), (650, 655), (700, 590), (750, 560), (800, 520)], GOLDC, 4,
              "filter:drop-shadow(0 0 8px rgba(242,199,92,0.7))")
    s.draw(p2, trp - 0.1, 1.2, "power1.in")
    fl = s.raw(f'<path id="@ID@" d="M 800 520 V 460 L 846 474 L 800 488" fill="{GOLDC}" stroke="{GOLDC}" stroke-width="3" style="opacity:0"/>', "fg")
    s.pop(fl, trp + 1.1, 0.3, 0.5)
    floor(s, 0.2)
    f = fig(s, 540, 0.7); s.fade(f, 0.5, 0.4)
    bb = bubble(s, 540, 930, 600, "“THE MARKET CAME FOR MY STOP!”", "“ตลาดตั้งใจมากิน STOP ฉัน!”", RED, WHITE, 26); s.pop(bb, K("what") + 0.2, 0.4, 0.5)

    # 2  it didn't. The market doesn't know he exists: the spotlight effect
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    nd = big(s, 540, 600, L("IT DIDN'T.", "ไม่ใช่เลย"), 90, WHITE); s.pop(nd, o + 0.1, 0.45, 0.6)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.2, 0.3)
    tx = FWs("reveal", "exists", "มีตัวตน")
    ex = txt(s, 540, 690, "THE MARKET DOESN'T KNOW HE EXISTS", "ตลาดไม่รู้ด้วยซ้ำว่าเขามีตัวตน", 30, LBL); s.fade(ex, tx - 0.4)
    tsp = FWs("reveal", "spotlight", "spotlight")
    out(nd, tsp - 0.3); out(ex, tsp - 0.3)
    sp = spot_cone(s, 540, 640, wt=60, wb=260, op=0.6); s.fade(sp, tsp - 0.1, 0.5)
    st = s.pill(540, 560, "SPOTLIGHT EFFECT", GOLDC, "#1a1208", 34); s.pop(st, tsp, 0.45, 0.6)

    # 3  we feel like everyone is watching: our mistakes, our losses — even the market, as if it can see our position
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    floor(s, o)
    sp = spot_cone(s, 540, 640, wt=60, wb=260, op=0.45); s.fade(sp, o, 0.3)
    f = fig(s, 540, 0.85); s.fade(f, o, 0.3)
    xs = (150, 250, 350, 730, 830, 930)
    crowd(s, xs, o + 0.3, 0.6)
    tw_ = FWs("belief", "watching", "จ้องมอง")
    for k, x in enumerate(xs):
        e = eye(s, x, 990, 10, LBL); s.pop(e, tw_ + 0.06 * k, 0.3, 0.5)
    for k, (en, th, we, wt) in enumerate([("MISTAKES", "ความผิดพลาด", "mistakes", "ผิดพลาด"), ("LOSSES", "ขาดทุน", "losses", "ขาดทุน")]):
        t = FWs("belief", we, wt)
        p = s.pill(370 + 340 * k, 600, L(en, th), "#2a2d33", LBL, 26, glow=False); s.pop(p, t - 0.1, 0.35, 0.6)
    tpo = FWs("belief", "position", "ออเดอร์ของเรา")
    pc = note_chip(s, 540, 720, 300, "YOUR POSITION", "ออเดอร์ของคุณ", GOLDC, 24); s.pop(pc, tpo - 0.3, 0.35, 0.6)
    me = eye(s, 540, 660, 16, RED); s.pop(me, tpo, 0.35, 0.5)

    # 4  one drop in an ocean; stops cluster past the obvious low; price went where the crowd's stops were
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    td = FWs("proof", "drop", "หยดน้ำ")
    dots = "".join(f'<circle cx="{250 + 29 * i}" cy="{560 + 29 * j}" r="5" fill="rgba(255,255,255,0.28)"/>' for i in range(21) for j in range(13))
    gd = s.raw(f'<g id="@ID@" style="opacity:0">{dots}</g>', "dt"); s.fade(gd, td - 0.3, 0.5)
    one = s.raw(f'<circle id="@ID@" cx="{250 + 29 * 13}" cy="{560 + 29 * 7}" r="8" fill="{GOLDC}" style="opacity:0;filter:drop-shadow(0 0 8px {GOLDC})"/>', "on")
    s.pop(one, td, 0.4, 0.3)
    yo = txt(s, 250 + 29 * 13, 560 + 29 * 7 - 26, "YOU", "คุณ", 20, GOLDC); s.fade(yo, td + 0.1)
    tsm = FWs("proof", "same", "ที่เดียวกัน")
    for i_ in (gd, one, yo):
        out(i_, tsm - 0.4)
    low = s.path("M 220 900 H 860", "rgba(255,255,255,0.5)", 2, style="stroke-dasharray:10 8"); s.fade(low, tsm - 0.1)
    lw = txt(s, 860, 885, "OBVIOUS LOW", "จุดต่ำที่ใคร ๆ ก็เห็น", 22, LBL, 700, "end"); s.fade(lw, tsm)
    p0 = poly(s, [(240, 700), (320, 820), (380, 900), (440, 800), (520, 760), (600, 840)], WHITE, 4); s.draw(p0, tsm - 0.2, 0.7)
    sxs = [440 + 46 * k for k in range(8)]
    for k, x in enumerate(sxs):
        col = GOLDC if k == 5 else RED
        ch_ = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 20}" y="935" width="40" height="30" rx="6" fill="{col}" fill-opacity="0.2" stroke="{col}" stroke-width="2.5"/>'
                    f'<text x="{x}" y="956" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="14" fill="{col}">SL</text></g>', "sc")
        s.pop(ch_, tsm + 0.3 + 0.07 * k, 0.3, 0.5)
    yl = txt(s, sxs[5], 995, "YOU", "คุณ", 20, GOLDC); s.fade(yl, tsm + 0.8)
    th_ = FWs("proof", "hunt", "ไม่ได้ล่า")
    p3 = poly(s, [(600, 840), (650, 900), (700, 975), (740, 880), (790, 760), (840, 640)], GOLDC, 4); s.draw(p3, th_ + 0.2, 0.9)
    tcw = FWs("proof", "crowd", "ฝูงชนอยู่")
    cw = s.pill(540, 1080, L("THE CROWD'S STOPS", "STOP ของฝูงชน"), RED, WHITE, 26); s.pop(cw, tcw - 0.1, 0.35, 0.6)

    # 5  you're the main character on your chart; every other trader is the main character on theirs
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    floor(s, o)
    tm = FWs("question", "main", "ตัวเอก")
    sp = spot_cone(s, 540, 640, wt=60, wb=240, op=0.55); s.fade(sp, tm - 0.2, 0.4)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.2, 0.3)
    mc = s.pill(540, 580, L("MAIN CHARACTER", "ตัวเอก"), GOLDC, "#1a1208", 32); s.pop(mc, tm, 0.4, 0.6)
    te = FWs("question", "every", "คนอื่นทุกคน")
    for k, x in enumerate((170, 330, 750, 910)):
        c_ = spot_cone(s, x, 860, wt=30, wb=130, op=0.35); s.fade(c_, te + 0.12 * k, 0.4)
        g = fig(s, x, 0.55, LBL, glow=False); s.fade(g, te + 0.12 * k, 0.3)
    ot = txt(s, 540, 1230, "EVERYONE ELSE IS TOO", "คนอื่นก็เป็นตัวเอกเหมือนกัน", 28, LBL); s.fade(ot, te + 0.4)

    # 6  where most go wrong: "the market is against me" -> revenge trade -> the trade that really hurts
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.2, 0.3)
    ta = FWs("wrong", "against", "ศัตรู")
    ag = bubble(s, 540, 870, 520, "“THE MARKET IS AGAINST ME.”", "“ตลาดเป็นศัตรูของฉัน”", WHITE, "#111", 26); s.pop(ag, ta - 0.2, 0.4, 0.5)
    trv = FWs("wrong", "revenge", "เอาคืน")
    tl(f'tl.to("#{f}", {{fill: "{RED}", duration: 0.3}}, {trv:.3f});')
    rv = s.pill(540, 620, L("REVENGE TRADE", "เทรดเอาคืน"), RED, WHITE, 32); s.pop(rv, trv, 0.4, 0.6)
    thu = FWs("wrong", "hurts", "เจ็บจริง")
    ac = counter_at(s, 540, 730, [(0, "$1,000"), (thu - 0.2, "$820"), (thu + 0.1, "$560")], 54, WHITE); s.fade(ac, trv + 0.3)
    tl(f'tl.to("#{ac}", {{fill: "{RED}", duration: 0.2}}, {thu - 0.2:.3f});')
    il = txt(s, 540, 770, "ILLUSTRATIVE", "ตัวอย่างประกอบ", 18, GREY, 700); s.fade(il, trv + 0.3)

    # 7  challenge: was my stop where everyone else's was? Place it where your idea is wrong. Comment "crowd".
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "NEXT TIME YOU'RE STOPPED OUT", "ครั้งหน้าที่โดน STOP")
    q = txt(s, 540, 570, "WAS MY STOP WHERE EVERYONE ELSE'S WAS?", "STOP ของฉัน อยู่ที่เดียวกับคนอื่นไหม?", 28, WHITE); s.fade(q, FWs("challenge", "everyone", "ของคนอื่น") - 0.5)
    lw = s.path("M 240 740 H 840", "rgba(255,255,255,0.5)", 2, style="stroke-dasharray:10 8"); s.fade(lw, o + 0.5)
    lt = txt(s, 840, 725, "OBVIOUS LOW", "จุดต่ำที่ใคร ๆ ก็เห็น", 20, LBL, 700, "end"); s.fade(lt, o + 0.5)
    tob = FWs("challenge", "obvious", "ไม่ใช่ตรงที่")
    twr = FWs("challenge", "wrong", "ไอเดียของคุณผิด")
    a1 = s.path("M 240 775 H 840", RED, 3, style="stroke-dasharray:12 10"); s.fade(a1, o + 0.7)
    a1t = txt(s, 250, 805, "CROWD STOP", "STOP ของฝูงชน", 20, RED, 700, "start"); s.fade(a1t, o + 0.7)
    a2 = s.path("M 240 880 H 840", GOLDC, 3, style="stroke-dasharray:12 10"); s.fade(a2, twr - 0.2)
    a2t = txt(s, 250, 910, "WHERE MY IDEA IS WRONG", "ตรงที่ไอเดียผิดจริง", 20, GOLDC, 700, "start"); s.fade(a2t, twr - 0.2)
    ck = check(s, 800, 905, 16, GOLDC, 5); s.draw(ck, twr + 0.3, 0.3)
    xm = xmark(s, 800, 805, 14, RED, 5); s.draw(xm, tob, 0.3)
    comment(s, K("comment"), "“CROWD”", "“ฝูงชน”", 1100)

    # 8  the market isn't watching you; stop taking it personally and trade clearly
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o)
    sp = spot_cone(s, 540, 640, wt=60, wb=260, op=0.6); s.fade(sp, o, 0.3)
    f = fig(s, 540, 0.85); s.fade(f, o, 0.3)
    ti = txt(s, 540, 560, "THE MARKET ISN'T WATCHING YOU.", "ตลาดไม่ได้จ้องมองคุณอยู่", 36, WHITE); s.fade(ti, o + 0.2)
    tc = FWs("clear", "clearly", "ชัดเจน")
    out(sp, K("clear") + 0.2, 0.8)
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.4}}, {K("clear") + 0.4:.3f});')
    ch = poly(s, [(260, 820), (340, 790), (400, 805), (470, 740), (540, 755), (620, 690), (700, 700), (800, 620)], GOLDC, 4,
              "filter:drop-shadow(0 0 8px rgba(242,199,92,0.6))")
    s.draw(ch, K("clear") + 0.3, 1.2)
    cl = s.pill(540, 900, L("TRADE CLEARLY", "เทรดได้ชัดเจน"), GOLDC, "#1a1208", 32); s.pop(cl, tc, 0.45, 0.6)

    outro(K("order") - 0.05)
