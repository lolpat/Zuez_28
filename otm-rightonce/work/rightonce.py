"""OTM short "Right once" (EN otm-rightonce / TH otm-rightonce-th).
A trader is wrong on 6 of 10 trades and still ends the month up: every loss was small and capped by a stop, every win
three times bigger. Most believe each loss moves them further from success and quit after a streak. Nothing keeps
score: 6 x -1R = -6R, 4 x +3R = +12R, net +6R (illustrative). What breaks an account is losing big once, or stopping
before the edge shows. Where most go wrong: after a streak they quit or double size. Challenge: check risk and reward
before the next trade; if the reward isn't bigger, skip it. Close: the market asks what you lost when wrong and made
when right.
Techniques (a tally of attempts, small capped losses vs one big win, a simple on-screen sum, "the only question that
counts" close) were learned from a motivation explainer the trader shared; script, drawings and voice are our own, and
no real person is shown or named. All numbers are illustrative R multiples, not results."""
from motlib import *


def tchip(s, x, y, win):
    col = GOLDC if win else RED
    return chip(s, x, y, 64, "W" if win else "L", col, 0.18, "", 26)


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")
    SEQ = [0, 1, 0, 0, 1, 0, 1, 0, 0, 1]      # 6 losses, 4 wins

    # 1  wrong on six of ten, still up for the month
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hd = txt(s, 540, TOP_Y + 12, "10 TRADES THIS MONTH", "10 ไม้ในเดือนนี้", 32, LBL); s.fade(hd, 0.1)
    t6 = FWs("hook", "six", "หกไม้")
    for k, w in enumerate(SEQ):
        x = 300 + 120 * (k % 5); y = 620 + 110 * (k // 5)
        ch_ = tchip(s, x, y, w); s.pop(ch_, 0.3 + 0.12 * k, 0.3, 0.5)
    wr = txt(s, 540, 870, "WRONG: 6 / 10", "ผิด: 6 / 10", 34, RED); s.fade(wr, t6)
    tu = FWs("hook", "up", "กำไร")
    up = s.pill(540, 960, L("MONTH: UP", "สิ้นเดือน: บวก"), GOLDC, "#1a1208", 34); s.pop(up, tu - 0.1, 0.45, 0.6)
    q = s.pill(540, 1080, "?", WHITE, "#111", 40); s.pop(q, K("what") + 0.1, 0.4, 0.5)

    # 2  every loss small and capped; every win three times bigger
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    base = 1000
    bl = s.path(f"M 260 {base} H 820", "rgba(255,255,255,0.5)", 3); s.draw(bl, o + 0.2, 0.4)
    tc = FWs("reveal", "capped", "คุมไว้")
    lb = bar(s, 380, base, 120, 110, RED); grow(lb, tc - 0.6, 0.5)
    cap = s.path(f"M 300 {base - 110} H 460", RED, 4, style="stroke-dasharray:10 8"); s.draw(cap, tc, 0.3)
    cpt = txt(s, 380, base - 130, "STOP: -1R", "STOP: -1R", 26, RED); s.fade(cpt, tc + 0.1)
    tb = FWs("reveal", "bigger", "สามเท่า")
    wb = bar(s, 700, base, 120, 330, GOLDC); grow(wb, tb - 0.4, 0.8)
    wbt = txt(s, 700, base - 350, "WIN: +3R", "ชนะ: +3R", 26, GOLDC); s.fade(wbt, tb + 0.2)
    ll = txt(s, 380, base + 45, "LOSS", "แพ้", 24, LBL, 700); s.fade(ll, tc - 0.5)
    wl = txt(s, 700, base + 45, "WIN", "ชนะ", 24, LBL, 700); s.fade(wl, tb - 0.3)
    tbr = FWs("reveal", "broke", "พัง")
    nb = txt(s, 540, 1110, "BEING WRONG OFTEN NEVER BROKE HIM", "การผิดบ่อย ไม่เคยทำให้เขาพัง", 28, WHITE); s.fade(nb, tbr - 0.5)

    # 3  most believe every loss moves them further away; after 3-4 in a row they feel used up and quit
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.1, 0.3)
    gl = star(s, 900, 620, 28); s.pop(gl, o + 0.3, 0.4, 0.3)
    glt = txt(s, 900, 690, "SUCCESS", "ความสำเร็จ", 22, GOLDC, 700); s.fade(glt, o + 0.3)
    tfu = FWs("belief", "further", "ห่างจาก")
    for k in range(4):
        tl(f'tl.to("#{gl}", {{x: {40 * (k + 1)}, scale: {1 - 0.15 * (k + 1):.2f}, transformOrigin: "50% 50%", duration: 0.4}}, {tfu + 0.5 * k:.3f});')
        lc = tchip(s, 260 + 90 * k, 640, 0); s.pop(lc, tfu + 0.5 * k, 0.3, 0.5)
    tus = FWs("belief", "used", "หมดแรง")
    tl(f'tl.to("#{f}", {{opacity: 0.35, y: 20, duration: 0.6}}, {tus:.3f});')
    ut = txt(s, 540, 760, "“USED UP”", "“หมดแรง”", 30, LBL); s.fade(ut, tus)
    tq = FWs("belief", "quit", "แล้วเลิก")
    qt = s.pill(540, 860, L("QUIT", "เลิก"), RED, WHITE, 34); s.pop(qt, tq - 0.1, 0.4, 0.6)

    # 4  nothing keeps score: 6 x -1R = -6R, 4 x +3R = +12R -> +6R
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    ns = txt(s, 540, 560, "NOTHING IS KEEPING SCORE", "ไม่มีใครนับคะแนนอยู่", 32, LBL); s.fade(ns, o + 0.2)
    il = txt(s, 540, 600, "ILLUSTRATIVE", "ตัวอย่างประกอบ", 18, GREY, 700); s.fade(il, o + 0.3)
    t6 = FWs("proof", "six", "แพ้หกไม้")
    r1 = txt(s, 540, 720, "6 × −1R = −6R", "แพ้ 6 × −1R = −6R", 50, RED); s.fade(r1, t6 - 0.1)
    t4 = FWs("proof", "four", "ชนะสี่ไม้")
    r2 = txt(s, 540, 810, "4 × +3R = +12R", "ชนะ 4 × +3R = +12R", 50, GOLDC); s.fade(r2, t4 - 0.1)
    ln = s.path("M 300 850 H 780", WHITE, 3); s.draw(ln, t4 + 1.2, 0.4)
    tst = FWs("proof", "still", "ยังบวกหก")
    tot = big(s, 540, 950, "+6R", 110, GOLDC); s.pop(tot, tst, 0.5, 0.5)
    wm = txt(s, 540, 1020, "WRONG MOST OF THE TIME", "ผิดเกือบทุกครั้ง", 26, LBL); s.fade(wm, tst + 0.2)

    # 5  what breaks an account? not losing often — losing big once, or stopping before the edge shows
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    hq = txt(s, 540, TOP_Y + 12, "WHAT BREAKS AN ACCOUNT?", "อะไรที่ทำให้พอร์ตพัง?", 36, WHITE); s.fade(hq, o + 0.2)
    items = [("LOSING OFTEN", "แพ้บ่อย", "often", "แพ้บ่อย", False), ("LOSING BIG, ONCE", "แพ้หนักครั้งเดียว", "big", "แพ้หนัก", True),
             ("STOPPING TOO EARLY", "เลิกก่อน EDGE แสดงผล", "stopping", "การเลิก", True)]
    for k, (en, th, we, wt, yes) in enumerate(items):
        t = FWs("question", we, wt); y = 640 + 140 * k
        cd = card(s, 540, y, 640, 100, RED if yes else "rgba(255,255,255,0.3)", "" if yes else "8 6", "rgba(255,77,94,0.08)" if yes else "rgba(255,255,255,0.02)", 18)
        s.fade(cd, t - 0.15)
        lt = txt(s, 560, y + 11, en, th, 32, WHITE if yes else GREY); s.fade(lt, t - 0.1)
        mk = (check(s, 280, y, 18, RED, 6) if yes else xmark(s, 280, y, 16, GREY, 5)); s.draw(mk, t + 0.2, 0.3)

    # 6  where most go wrong: after a streak they quit, or double the size to win it back — both end the game
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    for k in range(4):
        lc = tchip(s, 360 + 120 * k, 600, 0); s.pop(lc, o + 0.4 + 0.12 * k, 0.3, 0.5)
    tqt = FWs("wrong", "quit", "เลิกไปเลย")
    a1 = arrow(s, 470, 660, 330, 780, LBL, 4, 16); show_arrow(s, a1, tqt - 0.2, 0.3)
    p1 = s.pill(300, 820, L("QUIT", "เลิก"), "#2a2d33", WHITE, 30, glow=False); s.pop(p1, tqt, 0.35, 0.6)
    tdb = FWs("wrong", "double", "สองเท่า")
    a2 = arrow(s, 610, 660, 750, 780, LBL, 4, 16); show_arrow(s, a2, tdb - 0.2, 0.3)
    p2 = s.pill(780, 820, L("DOUBLE SIZE", "เพิ่มไม้ 2 เท่า"), "#2a2d33", WHITE, 30, glow=False); s.pop(p2, tdb, 0.35, 0.6)
    tbo = FWs("wrong", "both", "ทั้งสองทาง")
    a3 = arrow(s, 300, 860, 480, 960, RED, 4, 16); show_arrow(s, a3, tbo - 0.1, 0.3)
    a4 = arrow(s, 780, 860, 600, 960, RED, 4, 16); show_arrow(s, a4, tbo - 0.1, 0.3)
    go = s.pill(540, 1010, L("GAME OVER", "จบเกม"), RED, WHITE, 36); s.pop(go, tbo + 0.2, 0.45, 0.6)

    # 7  challenge: check risk and reward; if the reward isn't bigger, skip it. Comment your usual risk to reward.
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "BEFORE YOUR NEXT TRADE", "ก่อนเทรดไม้ถัดไป")
    trk = FWs("challenge", "risk", "ความเสี่ยง")
    c1 = card(s, 340, 680, 300, 200, RED); s.fade(c1, trk - 0.2)
    l1 = txt(s, 340, 640, "RISK", "ความเสี่ยง", 28, RED); s.fade(l1, trk - 0.1)
    v1 = s.label(340, 725, "1R", 64, WHITE, 0, 800, 0.02); s.fade(v1, trk)
    trw = FWs("challenge", "reward", "ผลตอบแทน")
    c2 = card(s, 740, 680, 300, 200, GOLDC); s.fade(c2, trw - 0.2)
    l2 = txt(s, 740, 640, "REWARD", "ผลตอบแทน", 28, GOLDC); s.fade(l2, trw - 0.1)
    v2 = counter_at(s, 740, 725, [(0, "?"), (trw + 0.6, "0.5R"), (trw + 2.0, "2R+")], 64, WHITE); s.fade(v2, trw)
    tsk = FWs("challenge", "skip", "ข้ามไปเลย")
    sk = s.pill(540, 860, L("REWARD NOT BIGGER? SKIP IT.", "ผลตอบแทนไม่มากกว่า? ข้ามไปเลย"), RED, WHITE, 28); s.pop(sk, tsk - 0.3, 0.4, 0.6)
    comment(s, K("comment"), "YOUR USUAL RISK : REWARD?", "RISK : REWARD ที่คุณใช้?", 1100)

    # 8  the market never asks how often you were wrong; it asks what you lost when wrong and made when right
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    nq = txt(s, 540, 560, "THE MARKET NEVER ASKS", "ตลาดไม่เคยถามว่า", 32, LBL); s.fade(nq, o + 0.2)
    hw = txt(s, 540, 620, "“HOW OFTEN WERE YOU WRONG?”", "“คุณผิดบ่อยแค่ไหน?”", 34, GREY); s.fade(hw, o + 0.6)
    st = s.path("M 250 610 H 830", RED, 5); s.draw(st, K("once") - 0.4, 0.4)
    to_ = K("once")
    ak = txt(s, 540, 720, "IT ASKS", "มันถามว่า", 32, WHITE); s.fade(ak, to_ + 0.1)
    base = 1060
    lb = bar(s, 380, base, 130, 100, RED); grow(lb, to_ + 0.6, 0.5)
    lbt = txt(s, 380, base + 45, "WHEN WRONG", "ตอนผิด", 24, RED); s.fade(lbt, to_ + 0.6)
    lbv = txt(s, 380, base - 120, "−1R", "−1R", 34, RED); s.fade(lbv, to_ + 0.9)
    trg = FWs("once", "right", "ตอนถูก")
    wb = bar(s, 700, base, 130, 280, GOLDC); grow(wb, trg - 0.3, 0.7)
    wbt = txt(s, 700, base + 45, "WHEN RIGHT", "ตอนถูก", 24, GOLDC); s.fade(wbt, trg - 0.3)
    wbv = txt(s, 700, base - 300, "+3R", "+3R", 34, GOLDC); s.fade(wbv, trg + 0.3)

    outro(K("order") - 0.05)
