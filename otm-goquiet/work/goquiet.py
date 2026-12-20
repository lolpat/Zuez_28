"""OTM short "Quiet" (EN otm-goquiet / TH otm-goquiet-th).
A trader deletes every trading group from his phone (20 chats, 3 signal channels); his friends think he quit. He went
quiet, and his trading got better. Most believe more information means better trades, so the phone pings all day. Every
ping stays in your head; a day of interruptions leaves no stretch long enough to read one chart. In real quiet, thoughts
finish: one chart, one plan, attention from twenty people into one decision. Where most go wrong: trading because a
group is trading. Challenge: mute every group for five days. Close: quiet isn't lonely; it's the first time you hear
your own analysis.
Techniques (a phone flooded with notifications, a noisy line that goes flat, attention arcs collapsing into one focus,
"the disappearance was never loneliness") were learned from a focus explainer the trader shared; script, drawings and
voice are our own, and no real person is shown or named."""
import math
from motlib import *

NOTES = [("SIGNAL: BUY NOW", "สัญญาณ: BUY เลย"), ("CHAT (24)", "แชต (24)"), ("SCREENSHOT +300%", "รูปพอร์ต +300%"), ("ALERT", "แจ้งเตือน"),
         ("CALL", "สายเข้า"), ("VIP GROUP", "กลุ่ม VIP"), ("SELL!!", "SELL!!"), ("CHAT (51)", "แชต (51)")]


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  deletes every group: 20 chats, 3 signal channels, gone. Friends think he quit.
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    ph = phone(s, 540, 760, 300, 520); s.fade(ph, 0.1, 0.4)
    rows = []
    for k in range(6):
        y = 570 + 62 * k
        r = note_chip(s, 540, y, 240, *NOTES[k], LBL, 18); s.fade(r, 0.3 + 0.08 * k); rows.append(r)
    t20 = FWs("hook", "twenty", "ยี่สิบแชต")
    cnt = counter_at(s, 540, 1075, [(0, "20 CHATS · 3 CHANNELS" if not TH() else "20 แชต · 3 ช่องสัญญาณ")], 24, WHITE); s.fade(cnt, t20 - 0.2)
    tg = FWs("hook", "gone", "หายหมด")
    for k, r in enumerate(rows):
        tl(f'tl.to("#{r}", {{x: 400, opacity: 0, duration: 0.35, ease: "power2.in"}}, {tg - 0.6 + 0.08 * k:.3f});')
    tl(f'tl.to("#{cnt}", {{textContent: "{L("0 CHATS", "0 แชต")}", duration: 0.01}}, {tg + 0.1:.3f});')
    tq = FWs("what", "quit", "เลิกเทรด")
    crowd(s, (170, 290, 790, 910), K("what") - 0.2, 0.6)
    for k, x in enumerate((170, 290, 790, 910)):
        b = bubble(s, x, 900 - 30 * (k % 2), 150, "QUIT?", "เลิกแล้ว?", WHITE, "#111", 22, 1 if x < 540 else -1); s.pop(b, tq - 0.2 + 0.08 * k, 0.3, 0.5)

    # 2  he didn't quit; he went quiet, and his trading got better
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o + 0.1, 0.3)
    tq = FWs("reveal", "quiet", "เงียบ")
    sp = spot_cone(s, 540, 720, wt=50, wb=220, op=0.5); s.fade(sp, tq - 0.1, 0.5)
    qt = big(s, 540, 620, L("HE WENT QUIET.", "เขาแค่เงียบ"), 76, WHITE); s.pop(qt, tq - 0.05, 0.45, 0.6)
    tb = FWs("reveal", "better", "ดีขึ้น")
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.4}}, {tb:.3f});')
    bt = txt(s, 540, 700, "AND HIS TRADING GOT BETTER", "และการเทรดของเขาดีขึ้น", 30, GOLDC); s.fade(bt, tb - 0.1)

    # 3  more information = better trades? the phone pings all day: calls, alerts, someone else's screenshot
    o, c = K("belief") - 0.1, K("proof") - 0.1
    s = S(o, c)
    mi = txt(s, 540, 560, "“MORE INFO = BETTER TRADES”", "“ข้อมูลยิ่งเยอะ ยิ่งเทรดดี”", 32, LBL); s.fade(mi, o + 0.2)
    ph = phone(s, 540, 860, 240, 420); s.fade(ph, o + 0.3)
    tp = FWs("belief", "pings", "เด้ง")
    import random
    rnd = random.Random(5)
    for k in range(10):
        en, th = NOTES[k % len(NOTES)]
        x = 540 + rnd.choice((-1, 1)) * rnd.randint(170, 330); y = 640 + rnd.randint(0, 460)
        n = note_chip(s, x, y, 230, en, th, RED if k % 3 == 0 else WHITE, 18, "rgba(20,22,27,0.92)")
        s.pop(n, tp + 0.22 * k, 0.25, 0.5)
    for k, (en, th, we, wt) in enumerate([("CALLS", "คอล", "calls", "คอล"), ("ALERTS", "แจ้งเตือน", "alerts", "แจ้งเตือน"),
                                          ("SOMEONE ELSE'S SCREENSHOT", "รูปพอร์ตของคนอื่น", "screenshot", "รูปพอร์ต")]):
        t = FWs("belief", we, wt)
        p = s.pill(540, 640 + 0 * k, L(en, th), RED if k == 2 else "#2a2d33", WHITE, 28, glow=False); s.pop(p, t - 0.1, 0.3, 0.6)
        out(p, t + 0.55, 0.2)

    # 4  every ping stays in your head; no stretch long enough to read one chart
    o, c = K("proof") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 560, "YOUR ATTENTION TODAY", "สมาธิของคุณวันนี้", 28, LBL); s.fade(hd, o + 0.2)
    pts = []
    rnd = random.Random(9)
    for i in range(60):
        x = 200 + i * 11.5
        y = 760 + (rnd.uniform(-90, 90) if i % 4 else rnd.uniform(-20, 20))
        pts.append((x, y))
    nz = poly(s, pts, RED, 3); s.draw(nz, o + 0.3, 1.6, "none")
    ts_ = FWs("proof", "stays", "ค้างอยู่")
    st = txt(s, 540, 920, "EVERY PING STAYS IN YOUR HEAD", "ทุกแจ้งเตือนค้างอยู่ในหัว", 28, WHITE); s.fade(st, ts_ - 0.2)
    tch = FWs("proof", "chart", "อ่านกราฟ")
    cd = card(s, 540, 1060, 340, 120, "rgba(255,255,255,0.3)", "8 6"); s.fade(cd, tch - 0.4)
    ct = txt(s, 540, 1070, "1 CHART: UNREAD", "1 กราฟ: ยังไม่ได้อ่าน", 26, GREY); s.fade(ct, tch - 0.3)

    # 5  in real quiet thoughts finish: one chart, one plan; attention from twenty people into one decision
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 560, "IN REAL QUIET", "ในความเงียบจริง ๆ", 30, GOLDC); s.fade(hd, o + 0.2)
    fl = s.path("M 200 680 C 300 690, 380 670, 460 680 S 620 676, 880 680", GOLDC, 4, style="filter:drop-shadow(0 0 8px rgba(242,199,92,0.6))")
    s.draw(fl, o + 0.3, 1.2)
    for k, (en, th, we, wt) in enumerate([("ONE CHART", "กราฟเดียว", "chart", "กราฟเดียว"), ("ONE PLAN", "แผนเดียว", "plan", "แผนเดียว")]):
        t = FWs("question", we, wt)
        p = s.pill(380 + 320 * k, 770, L(en, th), GOLDC, "#1a1208", 28); s.pop(p, t - 0.1, 0.35, 0.6)
    tt = FWs("question", "twenty", "ยี่สิบคน")
    floor(s, o)
    f = fig(s, 540, 0.8, GOLDC); s.fade(f, tt - 0.4, 0.3)
    for k in range(20):
        ang = math.pi * (0.08 + 0.84 * k / 19)
        x, y = 540 - 330 * math.cos(ang), 1110 - 230 * math.sin(ang)
        d = s.raw(f'<circle id="@ID@" cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{LBL}" style="opacity:0"/>', "ad")
        s.fade(d, tt - 0.3 + 0.03 * k, 0.2)
        tl(f'tl.to("#{d}", {{x: {540 - x:.0f}, y: {975 - y:.0f}, fill: "{GOLDC}", duration: 0.9, ease: "power2.in"}}, {tt + 0.6 + 0.02 * k:.3f});')
    od = s.pill(540, 900, L("ONE DECISION", "การตัดสินใจเดียว"), WHITE, "#111", 28); s.pop(od, FWs("question", "decision", "ตัดสินใจเดียว") - 0.1, 0.4, 0.6)

    # 6  where most go wrong: taking a trade because a group is — somebody else's idea, their own money
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.2)
    tg = FWs("wrong", "group", "กลุ่มเข้า")
    gp = note_chip(s, 540, 620, 360, "GROUP: “BUY NOW!”", "กลุ่ม: “BUY เลย!”", RED, 26); s.pop(gp, tg - 0.2, 0.35, 0.6)
    ar = arrow(s, 540, 660, 540, 760, LBL, 4, 16); show_arrow(s, ar, tg + 0.3, 0.3)
    by = s.pill(540, 800, "BUY", RED, WHITE, 30); s.pop(by, tg + 0.6, 0.35, 0.6)
    ti = FWs("wrong", "idea", "ไอเดียของคนอื่น")
    l1 = txt(s, 330, 920, "THEIR IDEA", "ไอเดียของคนอื่น", 28, LBL); s.fade(l1, ti - 0.1)
    tm = FWs("wrong", "money", "เงินของตัวเอง")
    l2 = txt(s, 750, 920, "YOUR MONEY", "เงินของคุณ", 28, RED); s.fade(l2, tm - 0.2)
    eq = s.label(540, 925, "+", 40, WHITE, 0, 800); s.fade(eq, tm - 0.2)

    # 7  challenge: mute every group for five days; trade only what you saw yourself. Comment how many chats.
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hdr(s, o + 0.2, "THIS WEEK", "สัปดาห์นี้")
    tmu = FWs("challenge", "mute", "ปิดเสียง")
    ph = phone(s, 540, 760, 260, 400); s.fade(ph, o + 0.3)
    bell = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 510 770 Q 510 700 540 695 Q 570 700 570 770 L 580 785 H 500 Z" fill="none" stroke="{WHITE}" stroke-width="4"/>'
                 f'<circle cx="540" cy="795" r="7" fill="{WHITE}"/></g>', "bl")
    s.fade(bell, o + 0.4)
    sl = s.path("M 490 690 L 590 810", RED, 6); s.draw(sl, tmu, 0.3)
    td = FWs("challenge", "five", "ห้าวัน")
    for k in range(5):
        x = 360 + 90 * k
        dch = chip(s, x, 1000, 60, str(k + 1), GOLDC, 0.15, "", 24); s.pop(dch, td + 0.12 * k, 0.3, 0.5)
    dl = txt(s, 540, 1070, "5 DAYS MUTED", "ปิดเสียง 5 วัน", 24, GOLDC, 700); s.fade(dl, td + 0.6)
    comment(s, K("comment"), "HOW MANY TRADING CHATS?", "อยู่ในกลุ่มเทรดกี่กลุ่ม?", 1180)

    # 8  quiet isn't lonely; it's the first time you hear your own analysis instead of everyone else's
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o, 0.3)
    q1 = txt(s, 540, 560, "QUIET ISN'T LONELY", "ความเงียบไม่ใช่ความเหงา", 38, WHITE); s.fade(q1, o + 0.2)
    th_ = FWs("hear", "hear", "ได้ยิน")
    sp = spot_cone(s, 540, 720, wt=50, wb=220, op=0.55); s.fade(sp, th_ - 0.2, 0.5)
    tl(f'tl.to("#{f}", {{fill: "{GOLDC}", duration: 0.4}}, {th_:.3f});')
    for k in range(3):
        r = s.raw(f'<circle id="@ID@" cx="540" cy="880" r="40" fill="none" stroke="{GOLDC}" stroke-width="3" style="opacity:0"/>', "rw")
        tl(f'tl.fromTo("#{r}", {{opacity: 0.8, scale: 0.6, transformOrigin: "50% 50%"}}, {{opacity: 0, scale: 3, duration: 1.6, ease: "power1.out"}}, {th_ + 0.5 * k:.3f});')
    oa = s.pill(540, 660, L("YOUR OWN ANALYSIS", "การวิเคราะห์ของคุณเอง"), GOLDC, "#1a1208", 30); s.pop(oa, FWs("hear", "analysis", "วิเคราะห์") - 0.1, 0.45, 0.6)

    outro(K("order") - 0.05)
