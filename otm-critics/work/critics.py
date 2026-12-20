"""OTM short "Critics" (EN otm-critics / TH otm-critics-th).
A trader says he's learning to trade properly (rules, journal, small risk) and his friends laugh. If he makes it, their
excuse dies: some people want you to fail because it justifies the risk they didn't take. Most new traders wait for
everyone's approval. The average keeps you average; extraordinary results take things ordinary people call extra.
Listen to people who've done it, not people who've only doubted it. Where most go wrong: one big oversized trade to
prove them wrong. Challenge: don't argue, don't announce, keep the journal for a year. Close: their opinion won't matter
in ten years, so it probably doesn't matter now.
Techniques (a lone figure among a judging crowd, speech bubbles, an "extra" checklist, a fading-crowd timeline) were
learned from a motivational clip the trader shared; no words, footage or likeness of the speaker were used, and the
script, drawings and voice are our own."""
from motlib import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")
    CX = (170, 300, 780, 910)

    # 1  learning properly: rules, journal, small risk. They laugh. Why do they want him to quit?
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    floor(s, 0.2)
    f = fig(s, 540, 0.85); s.fade(f, 0.2, 0.4)
    for k, (en, th, we, wt) in enumerate([("RULES", "มีกฎ", "rules", "มีกฎ"), ("JOURNAL", "มีบันทึก", "journal", "มีบันทึก"),
                                          ("SMALL RISK", "เสี่ยงน้อย", "small", "เสี่ยงน้อย")]):
        t = FWs("hook", we, wt)
        p = s.pill(540, 620 + 70 * k, L(en, th), GOLDC, "#1a1208", 28); s.pop(p, t - 0.1, 0.35, 0.6)
    crowd(s, CX, 0.6, 0.62)
    tla = FWs("hook", "laugh", "หัวเราะ")
    for k, x in enumerate(CX):
        b = bubble(s, x, 900 - 30 * (k % 2), 130, "HA HA", "ฮ่า ๆ", WHITE, "#111", 22, 1 if x < 540 else -1); s.pop(b, tla + 0.1 * k, 0.3, 0.5)
    q = s.pill(540, 1230, "?", GOLDC, "#1a1208", 40); s.pop(q, K("what") + 0.2, 0.4, 0.5)

    # 2  if he makes it, their excuse dies: some people want you to fail because it justifies the risk they didn't take
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85, GOLDC); s.fade(f, o, 0.3)
    crowd(s, CX, o, 0.62)
    te = FWs("reveal", "excuse", "ข้ออ้าง")
    cards = []
    for k, x in enumerate(CX):
        nc = note_chip(s, x, 930, 150, "EXCUSE", "ข้ออ้าง", LBL, 20); s.pop(nc, te - 0.3 + 0.08 * k, 0.3, 0.6); cards.append(nc)
        xm = s.path(f"M {x - 70} 930 L {x + 70} 930", RED, 5); s.draw(xm, te + 0.4 + 0.08 * k, 0.25)
        out(nc, te + 1.1, 0.4, 0.3)
    tf = FWs("reveal", "fail", "ล้ม")
    ff = big(s, 540, 620, L("THEY WANT YOU TO FAIL", "บางคนอยากเห็นคุณล้ม"), 56, RED); s.pop(ff, tf - 0.2, 0.4, 0.6)
    tr = FWs("reveal", "risk", "ไม่กล้าเลือก")
    rk = txt(s, 540, 700, "IT JUSTIFIES THE RISK THEY DIDN'T TAKE", "มันช่วยแก้ตัวให้ความเสี่ยงที่เขาไม่กล้าเลือก", 28, LBL); s.fade(rk, tr - 0.4)

    # 3  most new traders wait for everyone's approval before taking it seriously
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.1, 0.3)
    ta = FWs("belief", "approval", "เห็นด้วย")
    ap = txt(s, 540, 600, "WAITING FOR EVERYONE'S APPROVAL", "รอให้ทุกคนเห็นด้วยก่อน", 32, LBL); s.fade(ap, ta - 0.3)
    for k in range(5):
        x = 380 + 80 * k
        bx = s.raw(f'<rect id="@ID@" x="{x - 26}" y="680" width="52" height="52" rx="10" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6" style="opacity:0"/>', "bx")
        s.fade(bx, ta + 0.08 * k)
    hg = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 515 780 H 565 M 515 860 H 565 M 520 780 Q 540 820 520 860 M 560 780 Q 540 820 560 860" '
               f'fill="none" stroke="{LBL}" stroke-width="3"/></g>', "hg")
    s.fade(hg, FWs("belief", "seriously", "จริงจัง") - 0.2)
    tl(f'tl.to("#{hg}", {{rotation: 180, transformOrigin: "50% 50%", duration: 0.8, repeat: 2, repeatDelay: 0.4}}, {FWs("belief", "seriously", "จริงจัง"):.3f});')

    # 4  the average keeps you average; extraordinary takes "extra": charts before sunrise, journal every night, no to the easy trade
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    floor(s, o)
    tav = FWs("proof", "average", "คนทั่วไป")
    xs = (160, 260, 360, 460, 620, 720, 820, 920)
    crowd(s, xs, tav - 0.3, 0.55, dt=0.03)
    f = fig(s, 540, 0.85, GOLDC); s.fade(f, tav - 0.3, 0.3)
    av = txt(s, 540, 860, "AVERAGE KEEPS YOU AVERAGE", "คนทั่วไปดึงให้คุณเป็นคนทั่วไป", 28, LBL); s.fade(av, tav)
    tx = FWs("proof", "extra", "เกินไป")
    move(f, tx, 0, -60, 0.6, "back.out(1.6)")
    ex = s.pill(540, 560, L("“EXTRA”", "“เกินไป”"), GOLDC, "#1a1208", 32); s.pop(ex, tx, 0.4, 0.6)
    for k, (en, th, we, wt) in enumerate([("CHARTS BEFORE SUNRISE", "ดูกราฟก่อนฟ้าสาง", "sunrise", "ฟ้าสาง"),
                                          ("A JOURNAL EVERY NIGHT", "จดบันทึกทุกคืน", "night", "ทุกคืน"),
                                          ("NO TO THE EASY TRADE", "ปฏิเสธไม้ที่ง่ายเกินไป", "easy", "ง่ายเกินไป")]):
        t = FWs("proof", we, wt); y = 640 + 60 * k
        l_ = txt(s, 560, y + 10, en, th, 28, WHITE, 800, "middle"); s.fade(l_, t - 0.2)
        ck = check(s, 300, y, 14, GOLDC, 5); s.draw(ck, t, 0.25)
    out(av, FWs("proof", "sunrise", "ฟ้าสาง") - 0.3)

    # 5  listen to people who've done it; ignore people who've only doubted it
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    floor(s, o)
    td = FWs("question", "done", "ทำได้จริง")
    a = fig(s, 330, 0.8, GOLDC); s.fade(a, td - 0.3, 0.3)
    sp = spot_cone(s, 330, 760, wt=40, wb=200, op=0.45); s.fade(sp, td - 0.3, 0.4)
    la = s.pill(330, 640, L("LISTEN", "ฟัง"), GOLDC, "#1a1208", 32); s.pop(la, td - 0.2, 0.4, 0.6)
    lb_ = txt(s, 330, 720, "DONE IT", "ทำได้จริง", 26, GOLDC); s.fade(lb_, td)
    tdb = FWs("question", "doubted", "สงสัย")
    b = fig(s, 750, 0.8, GREY, glow=False); s.fade(b, tdb - 0.3, 0.3)
    ig = s.pill(750, 640, L("IGNORE", "ไม่ต้องฟัง"), "#2a2d33", LBL, 32, glow=False); s.pop(ig, tdb - 0.2, 0.4, 0.6)
    lc = txt(s, 750, 720, "ONLY DOUBTED IT", "เอาแต่สงสัย", 26, GREY); s.fade(lc, tdb)

    # 6  where most go wrong: one big oversized, rushed trade to prove them wrong — which proves them right
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    floor(s, o)
    f = fig(s, 540, 0.8); s.fade(f, o + 0.2, 0.3)
    crowd(s, CX, o + 0.3, 0.6)
    tb = FWs("wrong", "big", "ไม้ใหญ่ไม้เดียว")
    sz = txt(s, 540, 600, "POSITION SIZE", "ขนาดไม้", 24, LBL, 700); s.fade(sz, tb - 0.2)
    fr = s.raw('<rect id="@ID@" x="300" y="625" width="480" height="40" rx="12" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="3" style="opacity:0"/>', "fr")
    s.fade(fr, tb - 0.2)
    norm = s.raw('<path id="@ID@" d="M 348 618 V 672" stroke="rgba(255,255,255,0.6)" stroke-width="3" stroke-dasharray="5 5" style="opacity:0"/>', "nm")
    s.fade(norm, tb - 0.2)
    nl = txt(s, 348, 700, "NORMAL", "ปกติ", 18, LBL, 700); s.fade(nl, tb - 0.2)
    fl = s.raw(f'<rect id="@ID@" x="306" y="631" width="468" height="28" rx="8" fill="{RED}" style="opacity:0"/>', "fl")
    tl(f'tl.fromTo("#{fl}", {{opacity: 1, scaleX: 0.05, transformOrigin: "0% 50%"}}, {{scaleX: 1, duration: 0.9, ease: "power2.in"}}, {tb:.3f});')
    to_ = FWs("wrong", "oversized", "ใหญ่เกิน")
    ov = s.pill(540, 780, L("OVERSIZED · RUSHED", "ใหญ่เกิน · รีบเกิน"), RED, WHITE, 28); s.pop(ov, to_ - 0.1, 0.4, 0.6)
    trt = FWs("wrong", "right", "เป็นจริง")
    for k, x in enumerate(CX):
        b = bubble(s, x, 900 - 30 * (k % 2), 190, "TOLD YOU SO", "บอกแล้ว", RED, WHITE, 20, 1 if x < 540 else -1); s.pop(b, trt - 0.2 + 0.08 * k, 0.3, 0.5)

    # 7  challenge: don't argue, don't announce; keep the journal and let a year of results talk. Comment "quiet".
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "BUILD IN SILENCE", "สร้างตัวอย่างเงียบ ๆ")
    for k, (en, th, we, wt) in enumerate([("DON'T ARGUE", "ไม่ต้องเถียง", "argue", "เถียง"), ("DON'T ANNOUNCE", "ไม่ต้องประกาศ", "announce", "ประกาศ")]):
        t = FWs("challenge", we, wt)
        x = 330 + 420 * k
        p = txt(s, x, 580, en, th, 28, LBL); s.fade(p, t - 0.1)
        xm = xmark(s, x, 630, 14, RED, 5); s.draw(xm, t + 0.15, 0.25)
    tj = FWs("challenge", "journal", "จดบันทึก")
    cd = card(s, 540, 830, 560, 280); s.fade(cd, tj - 0.3)
    jl = txt(s, 540, 730, "12 MONTHS OF JOURNAL", "บันทึก 12 เดือน", 26, WHITE); s.fade(jl, tj - 0.2)
    ty = FWs("challenge", "year", "หนึ่งปี")
    for k in range(12):
        x = 330 + 84 * (k % 6); y = 800 + 90 * (k // 6)
        bx = s.raw(f'<rect id="@ID@" x="{x - 28}" y="{y - 28}" width="56" height="56" rx="10" fill="none" stroke="rgba(255,255,255,0.4)" stroke-width="2.5" style="opacity:0"/>', "bx")
        s.fade(bx, tj + 0.03 * k)
        ck = check(s, x, y, 12, GOLDC, 4); s.draw(ck, ty - 0.2 + 0.12 * k, 0.2)
    comment(s, K("comment"), "“QUIET”", "“เงียบ”", 1100)

    # 8  their opinion won't matter in ten years — so it probably doesn't matter now
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85, GOLDC); s.fade(f, o, 0.3)
    ids = crowd(s, CX, o, 0.6)
    tt = FWs("close", "ten", "สิบปี")
    ln = s.path("M 220 620 H 860", "rgba(255,255,255,0.5)", 3); s.draw(ln, o + 0.2, 0.5)
    y0 = txt(s, 220, 600, "TODAY", "วันนี้", 20, LBL, 700); s.fade(y0, o + 0.3)
    y1 = txt(s, 860, 600, "10 YEARS", "10 ปี", 20, GOLDC, 700); s.fade(y1, tt - 0.2)
    dot = s.raw(f'<circle id="@ID@" cx="220" cy="620" r="10" fill="{GOLDC}" style="opacity:0"/>', "dd"); s.fade(dot, o + 0.3)
    move(dot, tt, 640, 0, 1.4, "power1.inOut")
    for k, i_ in enumerate(ids):
        dim(i_, tt + 0.3 + 0.2 * k, 0.08, 0.6)
    wm = txt(s, 540, 700, "THEIR OPINION WON'T MATTER", "ความเห็นของพวกเขาจะไม่มีความหมาย", 30, LBL); s.fade(wm, tt + 0.4)
    nw = big(s, 540, 790, L("SO IT DOESN'T MATTER NOW.", "ตอนนี้ก็เหมือนกัน"), 46, GOLDC); s.pop(nw, K("now") + 0.1, 0.45, 0.7)

    outro(K("order") - 0.05)
