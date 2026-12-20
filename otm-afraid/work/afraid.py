"""OTM short "Afraid to win" (EN otm-afraid / TH otm-afraid-th).
A trader in profit, on plan, closes halfway to the target: he wasn't scared of losing, he was scared of winning (what
if it's luck, what if it comes back, what if I'm greedy). So he moves the target closer, takes half then a quarter,
skips the next setup, and it feels like being careful. Result: losses run to the full stop, wins get cut in half, the
maths breaks. Where most go wrong: calling it discipline; discipline is following the plan both ways. Challenge: set the
target before you enter and let price decide. Close: a profit doesn't make you greedy; your plan finally gets paid.
Techniques (the hidden fear under a wish, "it doesn't feel like fear, it feels like X", thought bubbles around one
figure) were learned from a money-psychology explainer the trader shared; script, drawings and voice are our own, and
no real person is shown or named. R numbers are illustrative."""
from motlib import *


def chart_base(s, t, tp_y=520, en_y=820, sl_y=900):
    cd = card(s, 540, 700, 700, 460); s.fade(cd, t, 0.4)
    tp = s.path(f"M 220 {tp_y} H 860", GOLDC, 3, style="stroke-dasharray:12 10"); s.fade(tp, t + 0.1)
    tpt = s.label(870, tp_y + 8, "TP", 24, GOLDC, 0, 800, 0.02, "start"); s.fade(tpt, t + 0.1)
    en = s.path(f"M 220 {en_y} H 860", "rgba(255,255,255,0.4)", 2); s.fade(en, t + 0.1)
    sl = s.path(f"M 220 {sl_y} H 860", RED, 3, style="stroke-dasharray:12 10"); s.fade(sl, t + 0.1)
    slt = s.label(870, sl_y + 8, "SL", 24, RED, 0, 800, 0.02, "start"); s.fade(slt, t + 0.1)
    return tp, tpt


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  in profit on plan; halfway to the target he closes. Nothing went wrong — why did he run?
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    chart_base(s, 0.1)
    th_ = FWs("hook", "halfway", "ครึ่งทาง")
    p1 = poly(s, [(240, 820), (300, 800), (350, 810), (410, 760), (460, 770), (520, 700), (560, 680)], GOLDC, 4); s.draw(p1, 0.4, max(0.8, th_ - 0.5), "none")
    tc = FWs("hook", "closes", "ปิดไม้ทิ้ง")
    cl = s.pill(560, 630, L("CLOSED", "ปิดไม้"), "#2a2d33", WHITE, 24, glow=False); s.pop(cl, tc - 0.1, 0.35, 0.6)
    gh = poly(s, [(560, 680), (620, 650), (670, 665), (730, 590), (790, 560), (840, 520)], "rgba(255,255,255,0.35)", 3); s.draw(gh, tc + 0.6, 1.0)
    nw = txt(s, 540, 990, "NOTHING WENT WRONG", "ไม่มีอะไรผิดพลาด", 28, LBL); s.fade(nw, K("what") - 0.1)
    q = s.pill(540, 1045, L("SO WHY DID HE RUN?", "แล้วเขาหนีทำไม?"), GOLDC, "#1a1208", 28); s.pop(q, K("what") + 0.6, 0.4, 0.5)

    # 2  not scared of losing — scared of winning
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    tl_ = FWs("reveal", "losing", "กลัวแพ้")
    a = txt(s, 540, 640, "SCARED OF LOSING", "กลัวแพ้", 50, GREY); s.fade(a, tl_ - 0.3)
    st = s.path("M 280 625 H 800", RED, 6); s.draw(st, tl_ + 0.3, 0.3)
    tw = FWs("reveal", "winning", "กลัวชนะ")
    b = big(s, 540, 790, L("SCARED OF WINNING", "กลัวชนะ"), 76, GOLDC); s.pop(b, tw - 0.05, 0.45, 0.6)
    floor(s, o)
    f = fig(s, 540, 0.7); s.fade(f, o + 0.2, 0.3)
    tl(f'tl.to("#{f}", {{x: -6, duration: 0.07, yoyo: true, repeat: 9}}, {tw + 0.4:.3f});')

    # 3  he wants big wins — but underneath: what if it's luck, it all comes back, I'm greedy?
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.1, 0.3)
    wb = s.pill(540, 560, L("“I WANT BIG WINS”", "“อยากได้กำไรก้อนใหญ่”"), GOLDC, "#1a1208", 30); s.pop(wb, o + 0.3, 0.4, 0.6)
    for k, (en, th, we, wt, x, y) in enumerate([("WHAT IF IT'S LUCK?", "ถ้าแค่ฟลุคล่ะ?", "luck", "ฟลุค", 330, 700),
                                                ("WHAT IF IT ALL COMES BACK?", "ถ้ากำไรหายหมดล่ะ?", "back", "กำไรหายหมด", 740, 790),
                                                ("WHAT IF I'M GREEDY?", "ถ้าฉันโลภเกินไปล่ะ?", "greedy", "โลภ", 360, 880)]):
        t = FWs("belief", we, wt)
        b = bubble(s, x, y, 420, en, th, "#2a2d33", WHITE, 24, 1 if x < 540 else -1); s.pop(b, t - 0.3, 0.35, 0.5)

    # 4  target moves closer; half the profit, then a quarter; skips the next setup; it feels like being careful
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    tp, tpt = chart_base(s, o + 0.1)
    tcl = FWs("proof", "closer", "ใกล้ขึ้น")
    for i_ in (tp, tpt):
        tl(f'tl.to("#{i_}", {{y: 160, duration: 0.8, ease: "power2.inOut"}}, {tcl - 0.3:.3f});')
    ar = arrow(s, 900, 540, 900, 680, GOLDC, 3, 14); show_arrow(s, ar, tcl - 0.3, 0.6)
    pl = txt(s, 540, 1000, "PROFIT TAKEN", "กำไรที่เก็บได้", 24, LBL, 700); s.fade(pl, FWs("proof", "half", "ครึ่งหนึ่ง") - 0.5)
    fr = s.raw('<rect id="@ID@" x="300" y="1020" width="480" height="34" rx="12" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="3" style="opacity:0"/>', "fr")
    s.fade(fr, FWs("proof", "half", "ครึ่งหนึ่ง") - 0.5)
    fl = s.raw(f'<rect id="@ID@" x="306" y="1026" width="468" height="22" rx="8" fill="{GOLDC}" style="opacity:0"/>', "fl")
    s.fade(fl, FWs("proof", "half", "ครึ่งหนึ่ง") - 0.5)
    for w, lab in (("half", "50%"), ("quarter", "25%")):
        t = FWs("proof", w, "ครึ่งหนึ่ง" if w == "half" else "หนึ่งในสี่")
        tl(f'tl.to("#{fl}", {{scaleX: {0.5 if w == "half" else 0.25}, transformOrigin: "0% 50%", duration: 0.5}}, {t:.3f});')
    tsk = FWs("proof", "skips", "ข้าม")
    sk = s.pill(540, 1100, L("SKIPS THE NEXT SETUP", "ข้าม SETUP ถัดไป"), "#2a2d33", WHITE, 26, glow=False); s.pop(sk, tsk - 0.1, 0.35, 0.6)
    tca = FWs("proof", "careful", "รอบคอบ")
    fe = s.pill(540, 1185, L("FEELS LIKE: BEING CAREFUL", "รู้สึกเหมือน: ความรอบคอบ"), WHITE, "#111", 26); s.pop(fe, tca - 0.2, 0.4, 0.6)

    # 5  losses run to the full stop, wins cut in half: the maths breaks even with a good strategy
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    base = 820
    bl = s.path(f"M 200 {base} H 880", "rgba(255,255,255,0.5)", 3); s.draw(bl, o + 0.2, 0.4)
    il = txt(s, 540, 1050, "ILLUSTRATIVE", "ตัวอย่างประกอบ", 18, GREY, 700); s.fade(il, o + 0.2)
    tls = FWs("question", "losses", "ไม้ที่แพ้")
    for k in range(3):
        x = 260 + 90 * k
        r = s.raw(f'<rect id="@ID@" x="{x - 30}" y="{base}" width="60" height="100" rx="6" fill="{RED}" fill-opacity="0.85" style="opacity:0"/>', "lb")
        tl(f'tl.fromTo("#{r}", {{opacity: 1, scaleY: 0, transformOrigin: "50% 0%"}}, {{scaleY: 1, duration: 0.5}}, {tls + 0.15 * k:.3f});')
    lt = txt(s, 350, base + 150, "FULL STOP: −1R", "ชน STOP เต็ม: −1R", 24, RED); s.fade(lt, tls + 0.4)
    twn = FWs("question", "wins", "ไม้ที่ชนะ")
    for k in range(3):
        x = 640 + 90 * k
        gh = s.raw(f'<rect id="@ID@" x="{x - 30}" y="{base - 240}" width="60" height="240" rx="6" fill="none" stroke="{GOLDC}" stroke-width="2.5" stroke-dasharray="8 6" style="opacity:0"/>', "gw")
        s.fade(gh, twn - 0.3 + 0.1 * k)
        wb = bar(s, x, base, 60, 120, GOLDC); grow(wb, twn + 0.2 + 0.15 * k, 0.5)
    wt = txt(s, 730, base - 270, "PLAN +2R → TAKEN +1R", "แผน +2R → ได้แค่ +1R", 24, GOLDC); s.fade(wt, twn + 0.4)
    tbr = FWs("question", "breaks", "ตัวเลขพัง")
    mb = s.pill(540, 1060, L("THE MATHS BREAKS", "ตัวเลขพัง"), RED, WHITE, 32); s.pop(mb, tbr - 0.1, 0.4, 0.6)

    # 6  where most go wrong: they call cutting winners discipline; discipline is following the plan both ways
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    td = FWs("wrong", "discipline", "วินัย")
    a = txt(s, 540, 620, "CUTTING WINNERS = “DISCIPLINE”", "ตัดกำไรเร็ว = “วินัย”", 36, GREY); s.fade(a, td - 0.6)
    xm = s.path("M 240 605 H 840", RED, 5); s.draw(xm, td + 0.3, 0.3)
    td2 = FWs("wrong", "discipline", "วินัย", n=1)
    d = big(s, 540, 740, L("DISCIPLINE = THE PLAN", "วินัย = ทำตามแผน"), 54, GOLDC); s.pop(d, td2, 0.45, 0.6)
    tb = FWs("wrong", "both", "ทั้งสองทาง")
    for k, (en, th, col) in enumerate([("STOP: FOLLOW IT", "STOP: ทำตาม", RED), ("TARGET: FOLLOW IT", "เป้า: ทำตาม", GOLDC)]):
        x = 330 + 420 * k
        cd = card(s, x, 880, 360, 110, col); s.fade(cd, tb - 0.1 + 0.2 * k)
        lt = txt(s, x + 20, 891, en, th, 26, WHITE); s.fade(lt, tb + 0.2 * k)
        ck = check(s, x - 140, 880, 14, col, 5); s.draw(ck, tb + 0.2 + 0.2 * k, 0.25)

    # 7  challenge: set the target before you enter; let price decide, not your nerves. Comment "let it run".
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "YOUR NEXT TRADE", "ไม้ถัดไป")
    tt = FWs("challenge", "target", "ตั้งเป้า")
    cd = card(s, 540, 720, 620, 300); s.fade(cd, o + 0.3)
    tp = s.path("M 280 620 H 800", GOLDC, 3, style="stroke-dasharray:12 10"); s.draw(tp, tt, 0.5)
    tpl = txt(s, 290, 605, "TP: SET BEFORE ENTRY", "TP: ตั้งก่อนเข้า", 22, GOLDC, 700, "start"); s.fade(tpl, tt + 0.2)
    lk = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="745" y="585" width="40" height="32" rx="6" fill="{GOLDC}"/><path d="M 753 585 V 573 a 12 12 0 0 1 24 0 V 585" '
               f'fill="none" stroke="{GOLDC}" stroke-width="4"/></g>', "lk")
    s.pop(lk, tt + 0.5, 0.35, 0.5)
    tpr = FWs("challenge", "price", "ราคาตัดสิน")
    pp = poly(s, [(300, 820), (380, 790), (430, 805), (500, 740), (560, 760), (640, 690), (700, 700), (780, 620)], WHITE, 4); s.draw(pp, tpr - 0.2, 1.4)
    l1 = txt(s, 540, 930, "LET PRICE DECIDE", "ให้ราคาตัดสิน", 30, GOLDC); s.fade(l1, tpr)
    tn = FWs("challenge", "nerves", "ความกลัวของคุณ")
    l2 = txt(s, 540, 975, "NOT YOUR NERVES", "ไม่ใช่ความกลัวของคุณ", 26, GREY); s.fade(l2, tn - 0.1)
    comment(s, K("comment"), "“LET IT RUN”", "“ปล่อยให้วิ่ง”", 1100)

    # 8  a profit doesn't make you greedy — it just means your plan finally gets paid
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    g = txt(s, 540, 560, "A PROFIT DOESN'T MAKE YOU GREEDY", "กำไรไม่ได้ทำให้คุณโลภ", 34, WHITE); s.fade(g, o + 0.2)
    tp = s.path("M 260 660 H 820", GOLDC, 3, style="stroke-dasharray:12 10"); s.fade(tp, o + 0.3)
    fl = s.raw(f'<path id="@ID@" d="M 800 660 V 600 L 846 614 L 800 628" fill="{GOLDC}" stroke="{GOLDC}" stroke-width="3" style="opacity:0"/>', "fg")
    s.fade(fl, o + 0.3)
    tpa = FWs("pay", "paid", "ค่าตอบแทน")
    pp = poly(s, [(260, 900), (330, 870), (380, 885), (450, 820), (520, 835), (600, 760), (680, 770), (760, 690), (800, 660)], GOLDC, 5,
              "filter:drop-shadow(0 0 8px rgba(242,199,92,0.7))")
    s.draw(pp, K("pay") - 0.2, max(0.8, tpa - K("pay")))
    tl(f'tl.to("#{fl}", {{scale: 1.4, transformOrigin: "0% 100%", duration: 0.3, yoyo: true, repeat: 1}}, {tpa + 0.1:.3f});')
    pd = s.pill(540, 1000, L("YOUR PLAN GETS PAID", "แผนของคุณได้รับค่าตอบแทน"), GOLDC, "#1a1208", 32); s.pop(pd, tpa, 0.45, 0.6)
    floor(s, o)
    f = fig(s, 540, 0.6, GOLDC); s.fade(f, o + 0.3, 0.3)

    outro(K("order") - 0.05)
