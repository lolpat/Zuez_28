"""OTM short "Your feed is your circle" (EN otm-feed / TH otm-feed-th).
Two traders start in the same week; a year later one is consistent and the other has blown two accounts. Same charts,
same broker. The difference: who they followed. Your feed is your circle, and your circle sets your ceiling. Follow
+100%-a-week screenshots and risking everything feels normal; follow traders who show losses, a journal and 1% risk and
patience feels normal. Normal comes from the people closest to you, and online that's who you scroll past every day.
Wrong: following the loudest results instead of the best process. Challenge: unfollow three wins-only accounts, follow one
that posts losses. Close: they shape who you think you're allowed to become.
Techniques (two people side by side whose surroundings decide the outcome, a circle of figures closing in, a ceiling
over the figure) were learned from a "your circle" short the trader shared; script, drawings and voice are our own, and
no real person is shown or named."""
import math
from motlib import *


def ceiling(s, y, col=GOLDC, w=300, x=540):
    return s.raw(f'<g id="@ID@" style="opacity:0"><path d="M {x - w / 2} {y} H {x + w / 2}" stroke="{col}" stroke-width="6" stroke-linecap="round" '
                 f'style="filter:drop-shadow(0 0 10px {col})"/></g>', "ce")


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  two traders start the same week; a year later one is consistent, the other blew two accounts
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    floor(s, 0.1)
    wk = s.pill(540, 560, L("WEEK 1", "สัปดาห์ที่ 1"), "#2a2d33", WHITE, 28, glow=False); s.pop(wk, 0.2, 0.35, 0.6)
    fa = fig(s, 330, 0.8); s.fade(fa, 0.3, 0.3)
    fb = fig(s, 750, 0.8); s.fade(fb, 0.4, 0.3)
    ty = FWs("hook", "year", "หนึ่งปี")
    tl(f'tl.to("#{wk}", {{opacity: 0, duration: 0.2}}, {ty - 0.2:.3f});')
    yr = s.pill(540, 560, L("1 YEAR LATER", "1 ปีต่อมา"), GOLDC, "#1a1208", 28); s.pop(yr, ty - 0.05, 0.35, 0.6)
    tc = FWs("hook", "consistent", "สม่ำเสมอ")
    up = poly(s, [(200, 820), (260, 800), (320, 790), (380, 760), (440, 745)], GOLDC, 5); s.draw(up, tc - 0.3, 0.6)
    tl(f'tl.to("#{fa}", {{fill: "{GOLDC}", duration: 0.4}}, {tc:.3f});')
    cl = txt(s, 330, 880, "CONSISTENT", "สม่ำเสมอ", 26, GOLDC); s.fade(cl, tc)
    tb = FWs("hook", "blown", "ล้างพอร์ต")
    dn = poly(s, [(640, 740), (690, 760), (720, 720), (760, 820), (800, 800), (850, 860)], RED, 5); s.draw(dn, tb - 0.3, 0.6)
    tl(f'tl.to("#{fb}", {{fill: "{RED}", duration: 0.4}}, {tb:.3f});')
    bl = txt(s, 750, 880, "BLOWN ×2", "ล้างพอร์ต ×2", 26, RED); s.fade(bl, tb)
    tw_ = K("what", 0.1)
    for k, (en, th) in enumerate([("SAME CHARTS", "กราฟเดียวกัน"), ("SAME BROKER", "โบรกเดียวกัน")]):
        p = note_chip(s, 330 + 420 * k, 660, 300, en, th, LBL, 22); s.fade(p, tw_ + 0.5 * k)
    tq = FWs("what", "different", "ต่างกัน")
    q = s.pill(540, 1220, L("SO WHAT WAS DIFFERENT?", "แล้วอะไรที่ต่างกัน?"), WHITE, "#111", 30); s.pop(q, tq - 0.3, 0.4, 0.6)

    # 2  who they followed. your feed is your circle; your circle sets your ceiling
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    ht = big(s, 540, 600, L("WHO THEY FOLLOWED", "คนที่พวกเขาติดตาม"), 64, WHITE); s.pop(ht, o + 0.1, 0.45, 0.6)
    tf = FWs("reveal", "feed", "ฟีด")
    eq = s.pill(540, 700, L("YOUR FEED = YOUR CIRCLE", "ฟีดของคุณ = วงของคุณ"), GOLDC, "#1a1208", 30); s.pop(eq, tf - 0.1, 0.4, 0.6)
    floor(s, o)
    f = fig(s, 540, 0.8, GOLDC); s.fade(f, tf, 0.3)
    xs = [540 + 300 * math.cos(math.pi * (0.1 + 0.8 * k / 5)) for k in range(6)]
    crowd(s, xs, tf + 0.3, 0.55)
    tce = FWs("reveal", "ceiling", "เพดาน")
    ce = ceiling(s, 880, RED, 520); s.fade(ce, tce - 0.2, 0.4)
    cl = txt(s, 540, 850, "YOUR CEILING", "เพดานของคุณ", 26, RED); s.fade(cl, tce - 0.1)

    # 3  most traders underestimate how much their feed shapes what they think is normal
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    ph = phone(s, 540, 800, 300, 500); s.fade(ph, o + 0.1)
    for k in range(5):
        r = s.raw(f'<rect id="@ID@" x="420" y="{600 + 80 * k}" width="240" height="60" rx="12" fill="rgba(255,255,255,0.10)" style="opacity:0"/>', "fr")
        s.fade(r, o + 0.3 + 0.1 * k)
        tl(f'tl.to("#{r}", {{y: -80, duration: 2.2, ease: "none", repeat: 1}}, {o + 0.9:.3f});')
    tn = FWs("belief", "normal", "ปกติ")
    nm = s.pill(540, 1120, L("= WHAT FEELS NORMAL", "= สิ่งที่รู้สึกว่าปกติ"), WHITE, "#111", 30); s.pop(nm, tn - 0.2, 0.4, 0.6)

    # 4  proof: feed A (+100% a week) -> all-in feels normal; feed B (losses, journal, 1% risk) -> patience feels normal
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    ta = FWs("proof", "screenshots", "รูปกำไร")
    pa = phone(s, 300, 780, 300, 440, RED); s.fade(pa, o + 0.1)
    for k in range(3):
        n = note_chip(s, 300, 640 + 90 * k, 250, "+100% IN A WEEK", "+100% ในสัปดาห์เดียว", RED, 20); s.pop(n, ta + 0.15 * k, 0.3, 0.5)
    tr = FWs("proof", "everything", "หมดหน้าตัก")
    ra = s.pill(300, 1070, L("ALL-IN FEELS NORMAL", "ทุ่มหมดตัก = ปกติ"), RED, WHITE, 24); s.pop(ra, tr - 0.1, 0.4, 0.6)
    tb = FWs("proof", "losses", "ไม้แพ้")
    pb = phone(s, 780, 780, 300, 440, GOLDC); s.fade(pb, tb - 0.4)
    for k, (en, th, we, wt) in enumerate([("LOSS: −1R", "ไม้แพ้: −1R", "losses", "ไม้แพ้"), ("JOURNAL", "บันทึกเทรด", "journal", "บันทึก"),
                                          ("RISK 1%", "เสี่ยง 1%", "percent", "หนึ่งเปอร์เซ็นต์")]):
        t = FWs("proof", we, wt)
        n = note_chip(s, 780, 640 + 90 * k, 250, en, th, GOLDC, 22); s.pop(n, t - 0.1, 0.3, 0.5)
    tp = FWs("proof", "patience", "ความอดทน")
    rb = s.pill(780, 1070, L("PATIENCE FEELS NORMAL", "ความอดทน = ปกติ"), GOLDC, "#1a1208", 24); s.pop(rb, tp - 0.1, 0.4, 0.6)

    # 5  normal comes from the people closest to you; online, the closest are the ones you scroll past every day
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 560, "YOUR NORMAL COMES FROM", "ความปกติของคุณมาจาก", 28, LBL); s.fade(hd, o + 0.2)
    tcl = FWs("question", "closest", "ใกล้ที่สุด")
    r1 = s.raw(f'<circle id="@ID@" cx="540" cy="860" r="150" fill="none" stroke="{GOLDC}" stroke-width="3" stroke-dasharray="10 8" style="opacity:0"/>', "r1")
    s.fade(r1, tcl - 0.2)
    me = s.raw(f'<circle id="@ID@" cx="540" cy="860" r="26" fill="{GOLDC}" style="opacity:0;filter:drop-shadow(0 0 10px {GOLDC})"/>', "me")
    s.pop(me, o + 0.3, 0.35, 0.5)
    for k in range(6):
        a = 2 * math.pi * k / 6
        d = s.raw(f'<circle id="@ID@" cx="{540 + 150 * math.cos(a):.0f}" cy="{860 + 150 * math.sin(a):.0f}" r="16" fill="{WHITE}" style="opacity:0"/>', "d")
        s.pop(d, tcl + 0.06 * k, 0.3, 0.5)
    lb = txt(s, 540, 640, "THE PEOPLE CLOSEST TO YOU", "คนที่อยู่ใกล้ที่สุด", 30, GOLDC); s.fade(lb, tcl)
    ton = FWs("question", "online", "ออนไลน์")
    tl(f'tl.to("#{lb}", {{opacity: 0, duration: 0.2}}, {ton - 0.2:.3f});')
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.5
        ch = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{540 + 150 * math.cos(a) - 26:.0f}" y="{860 + 150 * math.sin(a) - 40:.0f}" width="52" height="80" rx="10" '
                   f'fill="rgba(20,22,27,0.95)" stroke="{WHITE}" stroke-width="3"/></g>', "pp")
        s.pop(ch, ton + 0.08 * k, 0.3, 0.5)
    tsc = FWs("question", "scroll", "เลื่อนผ่าน")
    sl = s.pill(540, 1100, L("WHO YOU SCROLL PAST EVERY DAY", "คนที่คุณเลื่อนผ่านทุกวัน"), WHITE, "#111", 28); s.pop(sl, tsc - 0.2, 0.4, 0.6)

    # 6  wrong: they follow the loudest results, not the best process
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    tl_ = FWs("wrong", "loudest", "ดังที่สุด")
    la = card(s, 300, 820, 380, 380, RED); s.fade(la, tl_ - 0.3)
    lt = big(s, 300, 820, "+500%!!", 70, RED); s.pop(lt, tl_ - 0.1, 0.45, 0.6)
    tl(f'tl.to("#{lt}", {{scale: 1.08, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 5}}, {tl_ + 0.4:.3f});')
    ll = txt(s, 300, 1050, "LOUDEST RESULTS", "ผลงานดังที่สุด", 24, RED); s.fade(ll, tl_)
    tpr = FWs("wrong", "process", "วิธีการ")
    pc = card(s, 780, 820, 380, 380, GOLDC); s.fade(pc, tpr - 0.4)
    for k, (en, th) in enumerate([("PLAN", "แผน"), ("STOP", "STOP"), ("JOURNAL", "บันทึก")]):
        n = note_chip(s, 780, 730 + 90 * k, 240, en, th, GOLDC, 22); s.fade(n, tpr - 0.3 + 0.1 * k)
    pl = txt(s, 780, 1050, "BEST PROCESS", "วิธีการดีที่สุด", 24, GOLDC); s.fade(pl, tpr)
    xm = xmark(s, 300, 600, 26); s.draw(xm, tpr + 0.4, 0.3)
    ck = check(s, 780, 600, 26); s.draw(ck, tpr + 0.5, 0.3)

    # 7  challenge: unfollow three wins-only accounts, follow one that posts losses too; comment one habit
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "TODAY", "วันนี้")
    tu = FWs("challenge", "unfollow", "เลิกติดตาม")
    for k in range(3):
        y = 640 + 95 * k
        a = note_chip(s, 430, y, 380, "WINS ONLY", "โพสต์แต่ไม้ชนะ", LBL, 22); s.fade(a, o + 0.3 + 0.1 * k)
        b = s.pill(760, y, L("UNFOLLOW", "เลิกติดตาม"), "#2a2d33", WHITE, 22, glow=False); s.pop(b, tu + 0.25 * k, 0.3, 0.5)
        dim(a, tu + 0.25 * k + 0.3, 0.25)
    tfo = FWs("challenge", "follow", "ติดตามสัก", n=0 if TH() else 1)
    a = note_chip(s, 430, 930, 380, "POSTS LOSSES TOO", "กล้าโพสต์ไม้แพ้", GOLDC, 22); s.pop(a, tfo - 0.1, 0.35, 0.5)
    b = s.pill(760, 930, L("FOLLOW", "ติดตาม"), GOLDC, "#1a1208", 22); s.pop(b, tfo + 0.3, 0.35, 0.6)
    comment(s, K("comment"), "ONE HABIT FROM YOUR FEED?", "นิสัยไหนได้มาจากฟีด?", 1100)

    # 8  they shape who you think you're allowed to become (the ceiling lifts)
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o, 0.3)
    crowd(s, (230, 340, 740, 850), o + 0.1, 0.6)
    td = txt(s, 540, 560, "WHO YOU ARE TODAY", "ตัวคุณวันนี้", 34, LBL); s.fade(td, o + 0.2)
    ce = ceiling(s, 880, RED, 420); s.fade(ce, o + 0.4, 0.4)
    tbe = FWs("become", "become", "เป็นได้")
    tl(f'tl.to("#{td}", {{opacity: 0, duration: 0.2}}, {K("become") - 0.2:.3f});')
    bc = txt(s, 540, 560, "WHO YOU THINK YOU CAN BECOME", "คุณคิดว่าตัวเองจะเป็นได้แค่ไหน", 34, GOLDC); s.fade(bc, K("become"))
    tl(f'tl.to("#{ce}", {{y: -200, duration: 1.2, ease: "power2.inOut"}}, {tbe:.3f});')
    tl(f'tl.to("#{ce} path", {{stroke: "{GOLDC}", duration: 0.6}}, {tbe:.3f});')
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.4}}, {tbe + 0.3:.3f});')

    outro(K("order") - 0.05)
