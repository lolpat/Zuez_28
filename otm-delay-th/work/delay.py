"""OTM general-mindset short "Want it now, or want it most?" (EN otm-delay / TH otm-delay-th).
Two friends get their first paycheck: one buys a new phone, the other saves a little every month. Five years later one
has an old phone, the other has choices. Discipline isn't "no forever"; it's "not yet" to the small thing so you can say
yes to the big one. Write down what you want most and look at it before you buy. Where most go wrong: trading what they
want most for what they want now. Challenge: wait 24 hours. Original script and drawings; no financial advice."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  first paycheck: one buys a new phone, the other saves a little every month
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "WANT IT NOW, OR WANT IT MOST?", "อยากได้ตอนนี้ หรืออยากได้ที่สุด?")
    floor(s, K("story"))
    a, b = two_figs(s, K("story"))
    tp = FWs("story", "paycheck", "เงินเดือน")
    pc = fpill(s, 540, 640, "FIRST PAYCHECK", "เงินเดือนแรก", WHITE, "#111", 30); s.pop(pc, tp - 0.2, 0.4, 0.6)
    tph = FWs("story", "phone", "มือถือ")
    ph = phone(s, 330, 820, 110, 190, GOLDC); s.pop(ph, tph - 0.1, 0.35, 0.5)
    pl = txt(s, 330, 950, "NEW PHONE", "มือถือใหม่", 24, LBL); s.fade(pl, tph)
    ts = FWs("story", "saves", "เก็บ")
    jr = jar(s, 750, 820, 110, 160); s.fade(jr, ts - 0.1)
    for k in range(4):
        jf = jar_fill(s, 750, 820, 110, 160, 0.2 * (k + 1)); s.fade(jf, ts + 0.3 + 0.5 * k, 0.3)
    jl = txt(s, 750, 950, "A LITTLE / MONTH", "นิดหน่อยทุกเดือน", 24, LBL); s.fade(jl, ts + 0.2)

    # 2  five years later: one has an old phone, the other has choices
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    t5 = FWs("reveal", "five", "ห้าปี")
    yr = big(s, 540, 640, L("5 YEARS LATER", "ห้าปีต่อมา"), 64, WHITE); s.pop(yr, t5 - 0.1, 0.4, 0.6)
    floor(s, t5)
    a = fig(s, 330, 0.8, GREY); s.fade(a, t5 + 0.2)
    b = fig(s, 750, 0.8, GOLDC); s.fade(b, t5 + 0.2)
    to = FWs("reveal", "old", "มือถือเก่า")
    op = phone(s, 330, 800, 100, 170, GREY); s.fade(op, to - 0.2)
    crk = s.path("M 310 760 L 340 800 L 320 830 L 350 860", GREY, 3); s.draw(crk, to, 0.4)
    tc = FWs("reveal", "choices", "ทางเลือก")
    for k, (en, th) in enumerate([("STUDY", "เรียนต่อ"), ("MOVE", "ย้ายงาน"), ("REST", "พักได้")]):
        n = note_chip(s, 750, 740 + 70 * k, 200, en, th, GOLDC, 24); s.pop(n, tc + 0.15 * k, 0.3, 0.5)
    ch = txt(s, 750, 1210, "CHOICES", "ทางเลือก", 28, GOLDC); s.fade(ch, tc)

    # 3  discipline isn't "no forever"; it's "not yet" to the small thing, yes to the big one
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    no = fpill(s, 540, 620, "DISCIPLINE = “NO, FOREVER”", "วินัย = “ไม่เอา ตลอดไป”", WHITE, "#111", 32); s.pop(no, o + 0.3, 0.4, 0.6)
    strike(s, 540, 620, 620, K("proof") + 0.2)
    ny = FWs("proof", "yet", "ยังก่อน")
    p1 = fpill(s, 540, 780, "SMALL THING: “NOT YET”", "เรื่องเล็ก: “ยังก่อน”", GREY, "#111", 32); s.pop(p1, ny - 0.2, 0.4, 0.6)
    tbg = FWs("proof", "big", "เรื่องใหญ่")
    p2 = fpill(s, 540, 900, "BIG THING: “YES”", "เรื่องใหญ่: “ได้”", GOLDC, "#1a1208", 36); s.pop(p2, tbg - 0.2, 0.4, 0.6)

    # 4  how do you wait? write down what you want most; look at it before you buy
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "HOW DO YOU WAIT?", "จะรอยังไง?")
    tw_ = FWs("answer", "write", "เขียน")
    cd = card(s, 540, 780, 560, 260, GOLDC); s.fade(cd, tw_ - 0.1)
    h = txt(s, 540, 710, "WHAT I WANT MOST:", "สิ่งที่อยากได้ที่สุด:", 28, GOLDC); s.fade(h, tw_)
    ln = s.path("M 340 800 L 740 800", "rgba(255,255,255,0.6)", 3); s.draw(ln, tw_ + 0.3, 0.6)
    ln2 = s.path("M 340 860 L 640 860", "rgba(255,255,255,0.6)", 3); s.draw(ln2, tw_ + 0.6, 0.5)
    tl_ = FWs("answer", "look", "ดู")
    lk = fpill(s, 540, 1000, "LOOK BEFORE YOU BUY", "ดูก่อนจะซื้อ", WHITE, "#111", 30); s.pop(lk, tl_ - 0.2, 0.4, 0.6)

    # 5  where most go wrong: trade what they want most for what they want now
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    jr = jar(s, 330, 820, 140, 200); s.fade(jr, o + 0.3)
    jl = txt(s, 330, 960, "WANT MOST", "อยากได้ที่สุด", 26, GOLDC); s.fade(jl, o + 0.3)
    jf = jar_fill(s, 330, 820, 140, 200, 0.8); s.fade(jf, o + 0.3)
    tn = FWs("wrong", "now", "ตอนนี้")
    tl(f'tl.to("#{jf}", {{scaleY: 0.15, transformOrigin: "50% 100%", duration: 2.2, ease: "power1.inOut"}}, {tn - 1.2:.3f});')
    for k in range(4):
        cc = chip(s, 640 + 90 * k, 760 + (k % 2) * 80, 70, "", WHITE, 0.2, "", 20); s.pop(cc, tn - 1.0 + 0.4 * k, 0.3, 0.4)
    nl = txt(s, 770, 960, "WANT NOW", "อยากได้ตอนนี้", 26, WHITE); s.fade(nl, tn - 1.0)
    ar = arrow(s, 430, 800, 590, 800, RED, 5, 18); show_arrow(s, ar, tn - 0.9, 0.4)

    # 6  next time, wait 24 hours; comment what you're saving for
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "NEXT TIME", "ครั้งหน้า", "SAVING FOR WHAT?", "เก็บเพื่ออะไร?")
    t24 = FWs("challenge", "twenty", "ยี่สิบสี่")
    ck = clock(s, 540, 800, 150, 0, 0); s.fade(ck, o + 0.3)
    hh = big(s, 540, 1020, L("24H", "24 ชม."), 80, GOLDC); s.pop(hh, t24 - 0.1, 0.4, 0.5)

    # 7  what you want now is loud; what you want most is worth the wait
    close_scene(K("close") - 0.1, K("order") - 0.05, "WHAT YOU WANT NOW IS LOUD.", "สิ่งที่อยากได้ตอนนี้เสียงดัง",
                "WHAT YOU WANT MOST IS WORTH THE WAIT.", "สิ่งที่อยากได้ที่สุด คุ้มค่าที่จะรอ")

    outro(K("order") - 0.05)
