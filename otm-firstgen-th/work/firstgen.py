"""OTM general-mindset short "No head start? Go first." (EN otm-firstgen / TH otm-firstgen-th).
Nobody in her family went to university: no savings, no connections, no one to ask. She became the first, not by being
extraordinary but by being extraordinarily consistent. Breaking a family cycle usually isn't talent, luck or money;
it's showing up when nobody checks. Start with one habit your family never had: reading, saving, planning. Where most
go wrong: waiting to become extraordinary. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  nobody in her family went to university: no savings, no connections, no one to ask
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "NO HEAD START", "ไม่มีต้นทุน")
    floor(s, K("story"))
    xs = (200, 370, 540, 710, 880)
    fs = []
    for k, x in enumerate(xs):
        f = fig(s, x, 0.6, GREY if k != 2 else WHITE, 1150, k == 2); s.fade(f, K("story") + 0.08 * k); fs.append(f)
    for k, (en, th, we, wt) in enumerate([("NO SAVINGS", "ไม่มีเงินเก็บ", "savings", "เงินเก็บ"), ("NO CONNECTIONS", "ไม่มีเส้นสาย", "connections", "เส้นสาย"),
                                          ("NO ONE TO ASK", "ไม่มีใครให้ถาม", "ask", "ให้ถาม")]):
        n = note_chip(s, 540, 650 + 75 * k, 340, en, th, GREY, 24); s.pop(n, FWs("story", we, wt) - 0.1, 0.3, 0.5)

    # 2  she became the first; not extraordinary, extraordinarily consistent
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    floor(s, o)
    for k, x in enumerate(xs):
        if k != 2:
            f = fig(s, x, 0.6, GREY, 1150, False); s.fade(f, o + 0.05, 0.2)
    me = fig(s, 540, 0.75, WHITE); s.fade(me, o + 0.05, 0.2)
    tf = FWs("reveal", "first", "คนแรก")
    recolor(me, tf - 0.2, GOLDC)
    sp = spot_cone(s, 540, 720); s.fade(sp, tf - 0.2, 0.5)
    fp = fpill(s, 540, 650, "THE FIRST", "คนแรก", GOLDC, "#1a1208", 36); s.pop(fp, tf - 0.1, 0.4, 0.6)
    te = FWs("reveal", "extraordinary", "เก่งเหนือคน")
    l1 = txt(s, 540, 540, "EXTRAORDINARY? NO.", "เก่งเหนือคน? ไม่ใช่", 26, GREY); s.fade(l1, te - 0.2)
    tc = FWs("reveal", "consistent", "สม่ำเสมอ")
    l2 = fpill(s, 540, 1250, "EXTRAORDINARILY CONSISTENT", "สม่ำเสมอเหนือคน", WHITE, "#111", 30); s.pop(l2, tc - 0.3, 0.4, 0.6)

    # 3  most think it takes talent, luck or money; usually smaller: showing up when nobody checks
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "BREAKING A FAMILY CYCLE TAKES...", "ตัดวงจรครอบครัว ต้องใช้...", 30, LBL); s.fade(hd, o + 0.15)
    for k, (en, th, we, wt) in enumerate([("TALENT", "พรสวรรค์", "talent", "พรสวรรค์"), ("LUCK", "โชค", "luck", "โชค"), ("MONEY", "เงิน", "money", "เงิน")]):
        t = FWs("belief", we, wt)
        p = fpill(s, 540, 620 + 80 * k, en, th, WHITE, "#111", 30); s.pop(p, t - 0.1, 0.3, 0.6)
        strike(s, 540, 620 + 80 * k, 260, K("proof") + 0.2 * k)
    ts = FWs("proof", "showing", "ทำต่อ")
    a = fpill(s, 540, 950, "SHOW UP WHEN NOBODY CHECKS", "ทำต่อตอนที่ไม่มีใครดู", GOLDC, "#1a1208", 28); s.pop(a, ts - 0.2, 0.4, 0.6)
    tv = FWs("proof", "saving", "เก็บเงิน")
    b = fpill(s, 540, 1040, "SAVE WHEN NOBODY ELSE DOES", "เก็บเงินตอนที่ไม่มีใครเก็บ", GOLDC, "#1a1208", 28); s.pop(b, tv - 0.2, 0.4, 0.6)

    # 4  where do you start with nothing? one habit your family never had: reading, saving, planning
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "WHERE DO YOU START, WITH NOTHING?", "เริ่มยังไง ในเมื่อไม่มีอะไร?")
    th_ = FWs("answer", "habit", "นิสัย")
    h = fpill(s, 540, 640, "1 HABIT YOUR FAMILY NEVER HAD", "1 นิสัยที่บ้านไม่เคยมี", WHITE, "#111", 28); s.pop(h, th_ - 0.2, 0.4, 0.6)
    bk = book(s, 230, 860, 130); s.fade(bk, FWs("answer", "Reading", "อ่าน") - 0.1)
    l1 = txt(s, 230, 960, "READ", "อ่าน", 26, GOLDC); s.fade(l1, FWs("answer", "Reading", "อ่าน"))
    jr = jar(s, 540, 850, 100, 140); s.fade(jr, FWs("answer", "Saving", "เก็บ") - 0.1)
    jf = jar_fill(s, 540, 850, 100, 140, 0.5); s.fade(jf, FWs("answer", "Saving", "เก็บ"))
    l2 = txt(s, 540, 960, "SAVE", "เก็บ", 26, GOLDC); s.fade(l2, FWs("answer", "Saving", "เก็บ"))
    tpl = FWs("answer", "Planning", "วางแผน")
    pc = card(s, 850, 850, 120, 150, LINE); s.fade(pc, tpl - 0.1)
    for k in range(3):
        ln = s.path(f"M 815 {815 + 30 * k} L 885 {815 + 30 * k}", WHITE, 3); s.draw(ln, tpl + 0.1 * k, 0.2)
    l3 = txt(s, 850, 960, "PLAN", "วางแผน", 26, GOLDC); s.fade(l3, tpl)
    ed = fpill(s, 540, 1060, "EVERY DAY", "ทุกวัน", GOLDC, "#1a1208", 30); s.pop(ed, FWs("answer", "day", "ทุกวัน") - 0.2, 0.4, 0.6)

    # 5  where most go wrong: waiting to become extraordinary; consistent beats extraordinary
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    ax = s.path("M 160 1060 L 920 1060", "rgba(255,255,255,0.4)", 3); s.draw(ax, o + 0.2, 0.4)
    sk = poly(s, [(160, 1060), (380, 1060), (420, 680), (460, 1060), (920, 1060)], RED, 4); s.draw(sk, o + 0.5, 1.0, "none")
    l1 = txt(s, 420, 650, "WAITING FOR A BIG MOMENT", "รอวันที่เก่งเหนือคน", 22, RED); s.fade(l1, o + 1.2)
    tcb = FWs("wrong", "beats", "ชนะ")
    pts = [(160, 1060)]
    for k in range(12):
        x0 = 160 + 63 * k; y0 = 1060 - 30 * k
        pts += [(x0 + 63, y0), (x0 + 63, y0 - 30)]
    stp = poly(s, pts, GOLDC, 6, f"filter:drop-shadow(0 0 10px {GOLDC})"); s.draw(stp, tcb - 1.2, 1.6, "none")
    l2 = fpill(s, 700, 1150, "CONSISTENT BEATS EXTRAORDINARY", "สม่ำเสมอชนะเก่ง", GOLDC, "#1a1208", 26); s.pop(l2, tcb, 0.4, 0.6)

    # 6  write one habit you'll be the first in your family to keep; comment it
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "WRITE IT DOWN", "เขียนไว้", "YOUR HABIT?", "นิสัยของคุณ?")
    cd = card(s, 540, 820, 600, 220, GOLDC); s.fade(cd, o + 0.3)
    h = txt(s, 540, 780, "THE FIRST IN MY FAMILY TO...", "คนแรกในบ้านที่...", 26, GOLDC); s.fade(h, o + 0.4)
    ln = s.path("M 320 860 L 760 860", "rgba(255,255,255,0.6)", 3); s.draw(ln, o + 0.8, 0.6)

    # 7  someone has to go first; why not you?
    close_scene(K("close") - 0.1, K("order") - 0.05, "SOMEONE HAS TO GO FIRST.", "ต้องมีใครสักคนเป็นคนแรก", "WHY NOT YOU?", "ทำไมไม่ใช่คุณ?")

    outro(K("order") - 0.05)
