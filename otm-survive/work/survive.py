"""OTM short "Learn to survive before you learn to win" (EN otm-survive / TH otm-survive-th).
Two traders with the same strategy, entries and losing streak: one quits, one keeps going; the difference is the size.
Illustrative maths: ten losses in a row at 10 % risk turn $1,000 into $349 (needs +187 % to get back); at 1 % risk,
$904 (needs about +11 %). Why people learn entries first, where most traders go wrong (sizing up after a loss), a
challenge CTA, and a mirrored closing line. Techniques (a contrarian "learn X before Y" claim, illustrative maths with
counters, "imagine two people" side by side, a closing line that mirrors itself, thin line icons on a dark grid) were
learned from a motion-graphics explainer the trader shared; script, drawings and voice are our own."""
import math
from otm import *
from pause_caps import capline

TOP_Y = 470                    # title band (about 16 % on screen)
GOLDC = "#f2c75c"
LINE = "rgba(255,255,255,0.85)"


def FW(key, en, th, n=0):
    sub = L(en, th); i0 = G["marks"][key]
    for i in range(i0, len(G["words"])):
        if sub.lower() in G["words"][i]["text"].lower():
            if n == 0:
                return W(i)
            n -= 1
    raise KeyError((key, sub))


def txt(s, x, y, en, th, size=28, col=WHITE, weight=800, anchor="middle", sp=0.06):
    return s.label(x, y, L(en, th), size, col, 0, weight, sp, anchor)


def card(s, x, y, w, h, col=LINE, dash="", fill="rgba(255,255,255,0.035)"):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return s.raw(f'<rect id="@ID@" x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="22" fill="{fill}" stroke="{col}" '
                 f'stroke-width="2.5" {d} style="opacity:0;filter:drop-shadow(0 0 10px rgba(255,255,255,0.18))"/>', "cd")


def person(s, x, y, col=WHITE):
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 8px rgba(255,255,255,0.35))"><circle cx="{x}" cy="{y - 34}" r="28" fill="none" stroke="{col}" stroke-width="4"/>'
                 f'<path d="M {x - 58} {y + 62} Q {x - 56} {y + 6} {x} {y + 6} Q {x + 56} {y + 6} {x + 58} {y + 62}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/></g>', "pe")


def counter(s, x, y, vals, t0, dt, size=60, col=WHITE, anchor="middle", fmt=lambda v: f"${v:,}"):
    i = s.label(x, y, fmt(vals[0]), size, col, 0, 800, 0.02, anchor)
    for k, v in enumerate(vals[1:]):
        tl(f'tl.set("#{i}", {{textContent: "{fmt(v)}"}}, {t0 + dt * (k + 1):.3f});')
    return i


def bar(s, x, base, w, h, col):
    return s.raw(f'<rect id="@ID@" x="{x - w / 2:.0f}" y="{base - h:.1f}" width="{w}" height="{h:.1f}" rx="8" fill="{col}" fill-opacity="0.22" stroke="{col}" '
                 f'stroke-width="3" style="opacity:0;filter:drop-shadow(0 0 12px {col}55)"/>', "bar")


def set_bar(i, base, h, t):
    tl(f'tl.set("#{i}", {{attr: {{y: {base - h:.1f}, height: {h:.1f}}}}}, {t:.3f});')


def grid():
    VIDS.append('<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.035) 1px,transparent 1px),'
                'linear-gradient(90deg,rgba(255,255,255,0.035) 1px,transparent 1px);background-size:60px 60px;background-position:30px 30px"></div>')


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  two traders: same strategy, same entries, same streak; one quits, one keeps going. What was different?
    o, c = 0, K("size") - 0.1
    s = S(o, c)
    st = s.pill(540, TOP_Y, L("SAME TRADES. DIFFERENT ENDING.", "เทรดเหมือนกัน แต่จบต่างกัน"), "rgba(12,14,18,0.85)", WHITE, 30, 0, False); s.pop(st, 0.1, 0.4, 0.7)
    for k, x in enumerate((300, 780)):
        cd = card(s, x, 780, 230, 250); s.fade(cd, 0.15 + 0.15 * k, 0.4)
        pp = person(s, x, 780); s.fade(pp, 0.25 + 0.15 * k, 0.4)
    rows_ = (("SAME STRATEGY", "ระบบเดียวกัน", "strategy", "ระบบ"), ("SAME ENTRIES", "ENTRY เดียวกัน", "entries", "entry"),
             ("SAME LOSING STREAK", "แพ้ติดกันเหมือนกัน", "streak", "แพ้ติดกัน"))
    for k, (en, th, wen, wth) in enumerate(rows_):
        y = 990 + 64 * k; t = FW("hook", wen, wth) - 0.1
        ck = check(s, 330, y - 9, 13, GOLDC, 5); s.draw(ck, t, 0.3)
        tx = txt(s, 365, y, en, th, 28, WHITE, 800, "start"); s.fade(tx, t, 0.3)
    tq = K("quits")
    q1 = s.pill(300, 620, L("QUIT", "เลิกเทรด"), "#2a0e12", RED, 26, 0, False); s.pop(q1, tq + 0.1, 0.35, 0.6)
    x1 = xmark(s, 300, 780, 70, RED, 6); s.draw(x1, tq + 0.15, 0.35)
    q2 = s.pill(780, 620, L("STILL TRADING", "ยังไปต่อได้"), GREEN, "#06140d", 26, 0, False); s.pop(q2, FW("quits", "keeps", "ไปต่อ") - 0.1, 0.35, 0.6)
    qm = s.label(540, 815, "?", 130, GOLDC, 0, 800, 0); s.pop(qm, K("what") + 0.05, 0.45, 0.3)

    # 2  not the entry: the size
    o, c = K("size") - 0.1, K("belief") - 0.1
    s = S(o, c)
    cx, cy = 540, 640
    ch_ = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 8px rgba(255,255,255,0.35))"><circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{WHITE}" stroke-width="4"/>'
                f'<path d="M {cx} {cy - 78} V {cy - 26} M {cx} {cy + 26} V {cy + 78} M {cx - 78} {cy} H {cx - 26} M {cx + 26} {cy} H {cx + 78}" stroke="{WHITE}" stroke-width="4" stroke-linecap="round"/></g>', "ch")
    s.pop(ch_, o + 0.2, 0.4, 0.6)
    el = txt(s, 540, 760, "THE ENTRY", "จุด ENTRY", 30, LBL); s.fade(el, o + 0.3)
    xx = xmark(s, 540, 640, 60, RED, 7); s.draw(xx, FW("size", "entry", "entry") + 0.1, 0.3)
    ts = FW("size", "size", "ขนาดไม้")
    big = s.raw(f'<rect id="@ID@" x="190" y="890" width="250" height="250" rx="14" fill="{RED}" fill-opacity="0.15" stroke="{RED}" stroke-width="3" style="opacity:0"/>', "bx")
    sml = s.raw(f'<rect id="@ID@" x="745" y="1080" width="60" height="60" rx="8" fill="{GOLDC}" fill-opacity="0.25" stroke="{GOLDC}" stroke-width="3" style="opacity:0"/>', "bx")
    s.pop(big, ts, 0.45, 0.3, "50% 100%"); s.pop(sml, ts + 0.15, 0.45, 0.3, "50% 100%")
    b1 = s.label(315, 1030, "10%", 64, RED, 0, 800, 0.02); s.fade(b1, ts + 0.2)
    b2 = s.label(775, 1050, "1%", 40, GOLDC, 0, 800, 0.02); s.fade(b2, ts + 0.3)
    sz = s.pill(540, TOP_Y, L("THE SIZE", "ขนาดไม้"), GOLDC, "#1a1208", 34); s.pop(sz, ts, 0.4, 0.6)

    # 3  most traders study entries while risk is a guess; an entry only multiplies what's left
    o, c = K("belief") - 0.1, K("streak") - 0.1
    s = S(o, c)
    c1 = card(s, 300, 760, 260, 300, GOLDC); s.fade(c1, o + 0.3, 0.4)
    cs_ = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px rgba(242,199,92,0.5))">'
                f'<path d="M 250 700 V 800 M 300 680 V 780 M 350 720 V 820" stroke="{GOLDC}" stroke-width="3"/>'
                f'<rect x="238" y="720" width="24" height="56" fill="{GOLDC}"/><rect x="288" y="700" width="24" height="60" fill="none" stroke="{GOLDC}" stroke-width="3"/>'
                f'<rect x="338" y="736" width="24" height="64" fill="{GOLDC}"/></g>', "ic")
    s.fade(cs_, o + 0.4, 0.4)
    l1 = txt(s, 300, 870, "ENTRIES", "ENTRY", 32, GOLDC); s.fade(l1, o + 0.4)
    l1b = txt(s, 300, 950, "STUDIED FOR YEARS", "ศึกษาเป็นปี", 22, LBL, 700); s.fade(l1b, FW("belief", "study", "ศึกษา") - 0.1)
    tr = FW("belief", "risk", "ความเสี่ยง")
    c2 = card(s, 780, 760, 260, 300, GREY, "10 10"); s.fade(c2, tr - 0.2, 0.4)
    qq = s.label(780, 790, "?", 120, GREY, 0, 800, 0); s.pop(qq, tr, 0.4, 0.5)
    l2 = txt(s, 780, 870, "RISK", "ความเสี่ยง", 32, LBL); s.fade(l2, tr)
    l2b = txt(s, 780, 950, "STILL A GUESS", "ยังเป็นแค่การเดา", 22, GREY, 700); s.fade(l2b, FW("belief", "guess", "เดา") - 0.2)
    to = K("only")
    fam = "Kanit" if TH() else "Montserrat"
    fx = s.raw(f'<text id="@ID@" x="540" y="1130" text-anchor="middle" font-family="{fam}" font-weight="800" font-size="34" letter-spacing="0.04em" style="opacity:0">'
               f'<tspan fill="{WHITE}">{L("RESULT", "ผลลัพธ์")} = </tspan><tspan fill="{GOLDC}">{L("EDGE", "ENTRY")}</tspan><tspan fill="{WHITE}"> × </tspan>'
               f'<tspan fill="{GREEN}">{L("WHAT’S LEFT", "เงินที่เหลือ")}</tspan></text>', "fx")
    s.pop(fx, to + 0.2, 0.45, 0.7)
    ul = s.path("M 640 1150 L 905 1150", GREEN, 4); s.draw(ul, FW("only", "still", "เหลือ") - 0.1, 0.4)

    # 4  ten losses in a row: 10 % risk -> $349 (+187 % to get back); 1 % risk -> $904 (about +11 %)
    o, c = K("streak") - 0.1, K("why") - 0.1
    s = S(o, c)
    hd = s.pill(540, TOP_Y, L("10 LOSSES IN A ROW", "แพ้ติดกัน 10 ไม้"), "#2a0e12", RED, 30, 0, False); s.pop(hd, o + 0.2, 0.4, 0.6)
    sq = []
    t_l = FW("streak", "losses", "แพ้ติดกัน")
    for k in range(10):
        x = 197 + 70 * k
        q = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x}" y="535" width="56" height="56" rx="8" fill="{RED}" fill-opacity="0.12" stroke="{RED}" stroke-width="2.5"/>'
                  f'<text x="{x + 28}" y="573" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" fill="{RED}">L</text></g>', "sq")
        s.pop(q, t_l + 0.12 * k, 0.25, 0.5); sq.append(q)
    gd = txt(s, 540, 650, "IT HAPPENS TO GOOD STRATEGIES TOO", "ระบบดี ๆ ก็เจอได้", 24, LBL, 700); s.fade(gd, FW("streak", "happens", "ระบบดี") - 0.1)
    out(gd, K("ten") - 0.2, 0.25)
    base, H0 = 1180, 360
    cols = ((300, 0.10, "ten", ("thousand", "หนึ่งพัน"), "back", ("RISK 10%", "เสี่ยง 10%"), RED, ("NEED +187%", "ต้องได้ +187%")),
            (780, 0.01, "one", ("same", "เท่าเดิม"), "eleven", ("RISK 1%", "เสี่ยง 1%"), GOLDC, ("NEED ≈ +11%", "ต้องได้แค่ ≈ +11%")))
    for x, r, mk, (wen, wth), mk2, (hen, hth), col, (nen, nth) in cols:
        t0 = K(mk)
        h = s.pill(x, 720, L(hen, hth), "rgba(12,14,18,0.85)", col, 28, 0, False); s.pop(h, t0 + 0.05, 0.35, 0.6)
        vals = [round(1000 * (1 - r) ** k) for k in range(11)]
        ts_ = FW(mk, wen, wth)
        dt = L(0.16, 0.24)                     # counter step: lands on the spoken number
        cn = counter(s, x, 820, vals, ts_, dt, 58, WHITE); s.fade(cn, t0 + 0.2, 0.3)
        b = bar(s, x, base, 150, H0, col); s.fade(b, t0 + 0.2, 0.3)
        for k in range(1, 11):
            set_bar(b, base, H0 * vals[k] / 1000, ts_ + dt * k)
            tl(f'tl.fromTo("#{sq[k - 1]}", {{scale: 1}}, {{scale: 1.25, transformOrigin: "50% 50%", duration: 0.12, yoyo: true, repeat: 1, immediateRender: false}}, {ts_ + dt * k - 0.06:.3f});')
        nd = s.pill(x, 1250, L(nen, nth), RED if col == RED else GREEN, WHITE if col == RED else "#06140d", 26); s.pop(nd, K(mk2) + 0.3, 0.4, 0.6)
    il = txt(s, 540, 1318, "ILLUSTRATIVE MATH · $1,000 ACCOUNT", "ตัวอย่างการคำนวณ · พอร์ต $1,000", 18, GREY, 700, "middle", 0.1); s.fade(il, K("ten") + 0.5)

    # 5  why entries first? they feel right; risk makes you plan for being wrong
    o, c = K("why") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 540, "WHY ENTRIES FIRST?", "ทำไมเรียน ENTRY ก่อน?", 44, WHITE); s.pop(hd, o + 0.2, 0.4, 0.6)
    tR, tW = FW("right", "right", "ถูก"), FW("right", "wrong", "ผิด")
    tE = K("why") + 0.7
    c1 = card(s, 300, 810, 260, 300, GOLDC); s.fade(c1, tE, 0.4)
    ok = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 12px rgba(242,199,92,0.6))"><circle cx="300" cy="770" r="56" fill="none" stroke="{GOLDC}" stroke-width="4"/>'
               f'<path d="M 272 772 L 293 793 L 330 750" fill="none" stroke="{GOLDC}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>', "ok")
    s.pop(ok, tE + 0.1, 0.4, 0.5)
    a1 = txt(s, 300, 880, "ENTRIES", "ENTRY", 30, GOLDC); s.fade(a1, tE + 0.1)
    a2 = txt(s, 300, 925, "FEEL RIGHT", "รู้สึกว่าถูก", 24, WHITE, 700); s.fade(a2, tR)
    tK = FW("right", "risk", "ความเสี่ยง") - 0.2
    c2 = card(s, 780, 810, 260, 300); s.fade(c2, tK, 0.4)
    sh = s.raw(f'<path id="@ID@" d="M 780 712 L 832 732 V 772 Q 832 815 780 836 Q 728 815 728 772 V 732 Z" fill="none" stroke="{WHITE}" stroke-width="4" '
               f'stroke-linejoin="round" style="opacity:0;filter:drop-shadow(0 0 8px rgba(255,255,255,0.4))"/>', "sh")
    s.pop(sh, tK + 0.1, 0.4, 0.5)
    b1 = txt(s, 780, 880, "RISK", "ความเสี่ยง", 30, WHITE); s.fade(b1, tK + 0.1)
    b2 = txt(s, 780, 925, "PLAN FOR WRONG", "วางแผนเผื่อผิด", 24, LBL, 700); s.fade(b2, tW)
    tp = FW("right", "picks", "เลือก")
    mp = s.pill(300, 1050, L("MOST PICK THIS", "คนส่วนใหญ่เลือกอันนี้"), GOLDC, "#1a1208", 24); s.pop(mp, tp - 0.1, 0.4, 0.6)
    tl(f'tl.to("#{c2}", {{opacity: 0.35, duration: 0.4}}, {tp:.3f});')

    # 6  where most traders go wrong: sizing up after each loss -> blown; the fix: same small risk every trade
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 520, "WHERE MOST TRADERS GO WRONG", "จุดที่เทรดเดอร์ส่วนใหญ่พลาด", 38, RED); s.pop(hd, o + 0.2, 0.4, 0.6)
    t1 = FW("wrong", "loss", "แพ้แล้ว") - 0.1
    t2 = FW("wrong", "back", "เอาคืน") + 0.3
    risks = (1, 2, 4, 8, 16)
    base = 1100
    bars_ = []
    for k, r in enumerate(risks):
        x = 220 + 160 * k
        h_ = 26 * r ** 0.98 + 10
        b = bar(s, x, base, 92, min(h_, 430), RED); tt = t1 + (t2 - t1) * k / 4
        tl(f'tl.fromTo("#{b}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 100%"}}, {{opacity: 1, scaleY: 1, duration: 0.3, ease: "power2.out", immediateRender: false}}, {tt:.3f});')
        lb = s.label(x, base + 46, f"{r}%", 28, RED, 0, 800, 0.02); s.fade(lb, tt)
        bars_ += [b, lb]
    up = s.pill(540, 610, L("SIZE UP TO WIN IT BACK", "เพิ่ม LOT เพื่อเอาคืน"), "#2a0e12", RED, 26, 0, False); s.pop(up, FW("wrong", "size", "เพิ่ม") - 0.1, 0.35, 0.6)
    tb = FW("fix", "blown", "พอร์ตแตก")
    bl = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="330" y="760" width="420" height="120" rx="16" fill="rgba(40,6,10,0.9)" stroke="{RED}" stroke-width="5" transform="rotate(-6 540 820)"/>'
               f'<text x="540" y="845" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="64" letter-spacing="0.12em" fill="{RED}" transform="rotate(-6 540 820)">BLOWN</text></g>', "bl")
    s.pop(bl, tb - 0.1, 0.35, 1.6)
    tsm = FW("fix", "same", "เล็ก")
    for i in bars_ + [bl, up]:
        out(i, tsm - 0.35, 0.3)
    for k in range(5):
        x = 220 + 160 * k
        b = bar(s, x, base, 92, 44, GOLDC)
        tl(f'tl.fromTo("#{b}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 100%"}}, {{opacity: 1, scaleY: 1, duration: 0.3, ease: "power2.out", immediateRender: false}}, {tsm + 0.1 * k:.3f});')
        lb = s.label(x, base + 46, "1%", 28, GOLDC, 0, 800, 0.02); s.fade(lb, tsm + 0.1 * k)
    fp = s.pill(540, 900, L("SAME SMALL RISK, EVERY TRADE", "ความเสี่ยงเล็ก ๆ เท่าเดิม ทุกไม้"), GOLDC, "#1a1208", 30); s.pop(fp, tsm + 0.3, 0.4, 0.6)

    # 7  challenge: write your risk in dollars; would it hurt? too big; comment what you risk
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hd = s.pill(540, TOP_Y, L("BEFORE YOUR NEXT TRADE", "ก่อนเทรดไม้ถัดไป"), GOLDC, "#1a1208", 30); s.pop(hd, o + 0.2, 0.4, 0.6)
    cd = card(s, 540, 800, 640, 360); s.fade(cd, o + 0.3, 0.4)
    r1 = txt(s, 270, 720, "MY RISK:", "ความเสี่ยง:", 40, WHITE, 800, "start"); s.fade(r1, FW("challenge", "dollars", "ตัวเงิน") - 0.4)
    ln = s.path("M 520 735 L 800 735", GOLDC, 4); s.draw(ln, FW("challenge", "dollars", "ตัวเงิน") - 0.2, 0.5)
    dl = s.label(540, 722, "$", 46, GOLDC, 0, 800, 0.02, "start"); s.fade(dl, FW("challenge", "dollars", "ตัวเงิน"))
    th_ = FW("challenge", "hurt", "เจ็บ")
    r2 = txt(s, 270, 850, "WOULD IT HURT?", "เจ็บไหม?", 36, LBL, 800, "start"); s.fade(r2, th_ - 0.4)
    tb_ = s.pill(540, 930, L("→ TOO BIG", "→ ใหญ่เกินไป"), RED, WHITE, 28); s.pop(tb_, FW("challenge", "big", "ใหญ่เกิน") - 0.1, 0.35, 0.6)
    tc = K("comment")
    bub = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 300 1060 h 480 a 26 26 0 0 1 26 26 v 70 a 26 26 0 0 1 -26 26 h -330 l -40 34 v -34 h -110 '
                f'a 26 26 0 0 1 -26 -26 v -70 a 26 26 0 0 1 26 -26 z" fill="{WHITE}"/></g>', "bb")
    s.pop(bub, tc, 0.45, 0.5)
    bt = txt(s, 540, 1134, "I RISK ___% PER TRADE", "ฉันเสี่ยงไม้ละ ___%", 30, "#111", 800); s.fade(bt, tc + 0.2)

    # 8  entries make money grow; risk keeps it alive; nothing grows once it's gone
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    ax = s.path("M 170 1150 L 910 1150", "rgba(255,255,255,0.35)", 2); s.draw(ax, o + 0.1, 0.5)
    pts = [(170 + 740 * u, 1140 - 560 * (math.exp(3.2 * u) - 1) / (math.exp(3.2) - 1)) for u in [k / 40 for k in range(41)]]
    cv = s.path("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts), GOLDC, 6, style="filter:drop-shadow(0 0 12px rgba(242,199,92,0.7))")
    s.draw(cv, FW("close", "grow", "โต") - 0.5, 1.4, "power1.in")
    spk = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="910" cy="580" r="12" fill="{GOLDC}"/>'
                + "".join(f'<path d="M {910 + 22 * math.cos(a):.1f} {580 + 22 * math.sin(a):.1f} L {910 + 40 * math.cos(a):.1f} {580 + 40 * math.sin(a):.1f}" stroke="{GOLDC}" stroke-width="3" stroke-linecap="round"/>'
                          for a in [k * math.pi / 4 for k in range(8)]) + "</g>", "spk")
    s.pop(spk, FW("close", "grow", "โต") + 0.9, 0.4, 0.3)
    g1 = txt(s, 200, 620, "ENTRIES → GROWTH", "ENTRY → เงินโต", 30, GOLDC, 800, "start"); s.fade(g1, FW("close", "grow", "โต") - 0.2)
    ta = FW("close", "alive", "ยังอยู่")
    fl = s.raw(f'<rect id="@ID@" x="170" y="1146" width="740" height="10" rx="5" fill="{GREEN}" style="opacity:0;filter:drop-shadow(0 0 14px rgba(61,220,151,0.8))"/>', "fl")
    s.fade(fl, ta - 0.3, 0.4)
    g2 = txt(s, 200, 680, "RISK → SURVIVAL", "ความเสี่ยง → เงินยังอยู่", 30, GREEN, 800, "start"); s.fade(g2, ta - 0.3)
    tg = K("gone")
    z = txt(s, 540, 1230, "NOTHING GROWS FROM $0", "ไม่มีอะไรโตจาก $0", 30, LBL, 800); s.fade(z, FW("gone", "grows", "โต") - 0.2)

    outro(K("order") - 0.05)
