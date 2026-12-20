"""OTM short "Nobody is coming" (EN otm-nobody / TH otm-nobody-th).
A trader blows his third account and blames the broker, the news and the signal group, never the person who clicked.
Nobody is coming to trade your account. Most traders shop for a better teacher instead of becoming a better student.
You can't control the candle or the news; you control size, stop and what you do after a loss. It's you against you.
Where most go wrong: "I can't" (say "not yet"). Challenge: after the next loss, write what you controlled. Close: keep
going; nobody is coming, and that's good news.
Techniques (a lone glowing figure on a dark stage, blame labels, "you vs you", a can't/can control split, a fight meter
that empties on "I can't") were learned from a motivation explainer the trader shared; script, drawings and voice are
our own, and no real person is shown or named."""
from motlib import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  blows his third account, blames broker / news / signal group. One thing he never blamed.
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    cd = card(s, 540, 620, 460, 170); s.fade(cd, 0.1, 0.4)
    a3 = txt(s, 540, 585, "ACCOUNT #3", "พอร์ตที่ 3", 30, LBL); s.fade(a3, 0.2)
    tb = FWs("hook", "blows", "ล้างพอร์ต")
    bal = counter_at(s, 540, 665, [(0, "$1,000"), (tb + 0.2, "$640"), (tb + 0.45, "$210"), (tb + 0.7, "$0")], 58, WHITE); s.fade(bal, 0.3)
    tl(f'tl.to("#{bal}", {{fill: "{RED}", duration: 0.2}}, {tb + 0.7:.3f});')
    floor(s, 0.2)
    f = fig(s, 540, 0.85); s.fade(f, 0.4, 0.4)
    for k, (x, y, en, th, w_en, w_th) in enumerate([(270, 830, "BROKER", "โบรกเกอร์", "broker", "โบรกเกอร์"),
                                                     (810, 830, "NEWS", "ข่าว", "news", "โทษข่าว"),
                                                     (540, 760, "SIGNAL GROUP", "กลุ่มสัญญาณ", "signal", "กลุ่มสัญญาณ")]):
        t = FWs("hook", w_en, w_th)
        p = s.pill(x, y, L(en, th), "#2a2d33", WHITE, 26, glow=False); s.pop(p, t - 0.1, 0.35, 0.6)
        ar = arrow(s, 540 + (x - 540) * 0.25, 960, x + (540 - x) * 0.1, y + 34, LBL, 3, 14); show_arrow(s, ar, t, 0.3)
    q = s.pill(540, 1230, "?", GOLDC, "#1a1208", 40); s.pop(q, K("what") + 0.2, 0.4, 0.5)

    # 2  the person who clicked every button: him. Nobody is coming: not a guru, a signal group, a lucky month.
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o, 0.3)
    th_ = FWs("reveal", "button", "กดทุกปุ่ม")
    btn = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="470" y="720" width="140" height="70" rx="16" fill="{RED}" fill-opacity="0.2" stroke="{RED}" stroke-width="3"/>'
                f'<text x="540" y="765" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" fill="{RED}">CLICK</text></g>', "bt")
    s.pop(btn, th_ - 0.2, 0.35, 0.6)
    tl(f'tl.to("#{btn}", {{scale: 0.9, transformOrigin: "50% 50%", duration: 0.08, yoyo: true, repeat: 5}}, {th_ + 0.2:.3f});')
    thim = FWs("reveal", "him", "ตัวเขา")
    hm = s.pill(540, 860, L("HIM", "ตัวเขาเอง"), GOLDC, "#1a1208", 34); s.pop(hm, thim - 0.05, 0.4, 0.5)
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.3}}, {thim:.3f});')
    tn = FWs("reveal", "nobody", "ไม่มีใคร")
    out(btn, tn - 0.3); out(hm, tn - 0.3)
    nb = big(s, 540, 640, L("NOBODY IS COMING", "ไม่มีใครมาเทรดแทน"), 70, WHITE); s.pop(nb, tn, 0.45, 0.7)
    for k, (en, th, we, wt) in enumerate([("GURU", "กูรู", "guru", "กูรู"), ("SIGNAL GROUP", "กลุ่มสัญญาณ", "signal", "ไม่ใช่กลุ่มสัญญาณ"),
                                          ("LUCKY MONTH", "เดือนดวงดี", "lucky", "ดวงดี")]):
        t = FWs("reveal", we, wt)
        y = 740 + 70 * k
        p = s.pill(540, y, L(en, th), "#2a2d33", LBL, 26, glow=False); s.pop(p, t - 0.15, 0.3, 0.6)
        xm = s.path(f"M 420 {y} L 660 {y}", RED, 5); s.draw(xm, t + 0.25, 0.25)

    # 3  shopping for a better teacher instead of becoming a better student
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    hd = txt(s, 540, TOP_Y + 12, "THE SEARCH FOR A BETTER TEACHER", "ตามหาครูคนใหม่ไปเรื่อย ๆ", 32, LBL); s.fade(hd, o + 0.2)
    floor(s, o)
    ts = FWs("belief", "shopping", "หาครู")
    for k, x in enumerate((220, 380, 700, 860)):
        g = fig(s, x, 0.6, "#8a9099", glow=False); s.fade(g, ts + 0.2 * k, 0.3)
        lb = txt(s, x, 1190, f"GURU {k + 1}", f"ครู {k + 1}", 22, GREY, 700); s.fade(lb, ts + 0.2 * k)
        qq = s.pill(x, 920, "?", "#2a2d33", WHITE, 22, glow=False); s.pop(qq, ts + 0.2 * k + 0.1, 0.3, 0.6)
    me = fig(s, 540, 0.85); s.fade(me, o + 0.3, 0.3)
    for k, dx in enumerate((-160, 160, -320, 320, 0)):
        move(me, ts + 0.3 + 0.45 * k, dx * 0.35, 0, 0.4)
    tst = FWs("belief", "student", "นักเรียน")
    tl(f'tl.to("#{me}", {{fill: "{GOLDC}", duration: 0.3}}, {tst:.3f});')
    sp = spot_cone(s, 540, 700); s.fade(sp, tst - 0.1, 0.5)
    stp = s.pill(540, 740, L("BETTER STUDENT", "นักเรียนที่ดีขึ้น"), GOLDC, "#1a1208", 30); s.pop(stp, tst, 0.4, 0.6)

    # 4  can't control the candle or the news; you control size, stop and what you do after a loss
    o, c = K("proof") - 0.1, K("you") - 0.1
    s = S(o, c)
    l1 = txt(s, 300, 560, "CAN'T CONTROL", "คุมไม่ได้", 30, GREY); s.fade(l1, o + 0.2)
    l2 = txt(s, 780, 560, "YOU CONTROL", "คุณคุมได้", 30, GOLDC); s.fade(l2, FWs("proof", "three", "สามอย่าง") - 0.2)
    c1 = card(s, 300, 830, 360, 440, "rgba(255,255,255,0.35)", "10 8"); s.fade(c1, o + 0.2)
    c2 = card(s, 780, 830, 360, 440, GOLDC); s.fade(c2, FWs("proof", "three", "สามอย่าง") - 0.2)
    tc = FWs("proof", "candle", "แท่งเทียน")
    cnd = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 300 650 V 820" stroke="{GREY}" stroke-width="3"/><rect x="280" y="690" width="40" height="90" rx="4" '
                f'fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/><text x="300" y="748" text-anchor="middle" font-family="Montserrat" '
                f'font-weight="800" font-size="30" fill="{GREY}">?</text></g>', "cn")
    s.fade(cnd, tc - 0.1)
    tnw = FWs("proof", "news", "คุมข่าว")
    nw = note_chip(s, 300, 920, 220, "NEWS", "ข่าว", GREY); s.fade(nw, tnw - 0.1)
    xs_ = xmark(s, 300, 1000, 22, GREY, 5); s.draw(xs_, tnw + 0.4, 0.3)
    for k, (en, th, we, wt) in enumerate([("SIZE", "ขนาดไม้", "size", "ขนาดไม้"), ("STOP", "STOP", "stop", "stop"),
                                          ("AFTER A LOSS", "หลังแพ้", "after", "หลังแพ้")]):
        t = FWs("proof", we, wt); y = 700 + 110 * k
        p = txt(s, 800, y + 10, en, th, 30, WHITE); s.fade(p, t - 0.1)
        ck = check(s, 650, y, 18, GOLDC, 6); s.draw(ck, t, 0.3)

    # 5  you against you: revenge-trade version vs the version that follows the plan
    o, c = K("you") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    tv = FWs("you", "against", "ตัวคุณเอง", n=1)
    vs = big(s, 540, 640, L("YOU VS YOU", "คุณ VS คุณ"), 86, WHITE); s.pop(vs, tv - 0.1, 0.45, 0.6)
    floor(s, o)
    tr = FWs("you", "revenge", "เอาคืน")
    a = fig(s, 330, 0.85, RED); s.fade(a, tr - 0.3, 0.4)
    ra = s.pill(330, 820, L("REVENGE TRADE", "อยากเอาคืน"), RED, WHITE, 26); s.pop(ra, tr, 0.35, 0.6)
    tp = FWs("you", "plan", "ทำตามแผน")
    b = fig(s, 750, 0.85, GOLDC); s.fade(b, tp - 0.3, 0.4)
    pb = s.pill(750, 820, L("FOLLOWS THE PLAN", "ทำตามแผน"), GOLDC, "#1a1208", 26); s.pop(pb, tp, 0.35, 0.6)
    sp = spot_cone(s, 750, 880); s.fade(sp, tp + 0.3, 0.5)

    # 6  where most go wrong: "I can't" — the fight meter empties; say "not yet"
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.2, 0.3)
    tct = FWs("wrong", "can't", "ทำไม่ได้หรอก")
    bc = bubble(s, 540, 790, 400, "“I CAN'T DO THIS.”", "“ฉันทำไม่ได้หรอก”", WHITE, "#111", 28); s.pop(bc, tct - 0.1, 0.4, 0.5)
    mt = txt(s, 540, 600, "YOUR FIGHT", "แรงสู้ของคุณ", 24, LBL, 700); s.fade(mt, o + 0.3)
    fr = s.raw('<rect id="@ID@" x="320" y="625" width="440" height="34" rx="17" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="3" style="opacity:0"/>', "fr")
    s.fade(fr, o + 0.3)
    fl = s.raw(f'<rect id="@ID@" x="326" y="631" width="428" height="22" rx="11" fill="{GOLDC}" style="opacity:0"/>', "fl")
    s.fade(fl, o + 0.4)
    tlost = FWs("wrong", "lost", "แพ้ไปแล้ว")
    tl(f'tl.to("#{fl}", {{scaleX: 0.02, transformOrigin: "0% 50%", fill: "{RED}", duration: 1.2, ease: "power2.in"}}, {tct + 0.3:.3f});')
    xb = s.path("M 360 790 L 720 790", RED, 6); s.draw(xb, tlost, 0.3)
    tny = K("notyet")
    out(bc, tny); out(xb, tny)
    ny = bubble(s, 540, 790, 300, "“NOT YET.”", "“ยังทำไม่ได้”", GOLDC, "#1a1208", 32); s.pop(ny, tny + 0.05, 0.45, 0.5)
    tl(f'tl.to("#{fl}", {{scaleX: 1, fill: "{GOLDC}", duration: 0.9, ease: "power2.out"}}, {tny + 0.2:.3f});')
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.3}}, {tny + 0.2:.3f});')

    # 7  challenge: after the next loss write one line; comment "not yet"
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "AFTER YOUR NEXT LOSS", "หลังแพ้ไม้ต่อไป")
    cd = card(s, 540, 760, 640, 320); s.fade(cd, o + 0.3, 0.4)
    tw_ = FWs("challenge", "write", "เขียน")
    q1 = txt(s, 540, 700, "WHAT DID I CONTROL?", "ฉันคุมอะไรได้?", 34, WHITE); s.fade(q1, FWs("challenge", "control", "คุมอะไร") - 0.1)
    q2 = txt(s, 540, 790, "WHAT DID I DO WITH IT?", "ฉันทำอะไรกับมัน?", 34, GOLDC); s.fade(q2, FWs("challenge", "with", "ทำอะไรกับมัน") - 0.1)
    for k in range(2):
        ln = s.path(f"M 290 {840 + 40 * k} L {790 - 80 * k} {840 + 40 * k}", "rgba(255,255,255,0.5)", 3); s.draw(ln, tw_ + 0.2 * k, 0.4)
    comment(s, K("comment"), "“NOT YET”", "“ยังไม่จบ”", 1100)

    # 8  you'll be tired, you'll doubt yourself, keep going. Nobody is coming — the power was yours all along.
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o)
    f = fig(s, 300, 0.85); s.fade(f, o + 0.2, 0.3)
    for k, (en, th, we, wt) in enumerate([("TIRED", "เหนื่อย", "tired", "เหนื่อย"), ("DOUBT", "สงสัย", "doubt", "สงสัย")]):
        t = FWs("close", we, wt)
        p = s.pill(300 + 120 * (2 * k - 1), 820, L(en, th), "#2a2d33", LBL, 26, glow=False); s.pop(p, t - 0.1, 0.35, 0.6)
        tl(f'tl.to("#{p}", {{y: 340, opacity: 0, duration: 0.9, ease: "power2.in"}}, {FWs("close", "going", "เดินต่อ") + 0.1 * k:.3f});')
    tg = FWs("close", "going", "เดินต่อ")
    move(f, tg, 282, 0, 1.4, "power1.inOut")   # local units (figure is scaled 0.85)
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.5}}, {tg + 0.6:.3f});')
    sp = spot_cone(s, 540, 660); s.fade(sp, tg + 1.0, 0.6)
    to_ = K("only")
    nb = txt(s, 540, 560, "NOBODY IS COMING.", "ไม่มีใครมาช่วยหรอก", 40, WHITE); s.fade(nb, to_ - 0.05)
    tp = FWs("only", "power", "พลัง")
    pw = txt(s, 540, 615, "THE POWER WAS YOURS ALL ALONG.", "พลังอยู่ในมือคุณมาตลอด", 34, GOLDC); s.fade(pw, tp - 0.1)

    outro(K("order") - 0.05)
