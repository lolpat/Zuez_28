"""OTM short "Five moves ahead" (EN otm-fivemoves / TH otm-fivemoves-th).
A perfect setup: one trader clicks buy in two seconds, another sits still for two minutes. He's playing chess: most
traders think one move (buy), he has already thought five. Most believe the trade is the entry, plan move one and let
the market play the other four. The five moves (entry; exit and cost if wrong; target and stop management if right;
news or a stall; surviving five losses), where most go wrong (improvising mid-trade), a write-it-down challenge, and a
closing line: the trader who knows move five is never surprised by move two.
Techniques (a "you think 1 move, they think N" contrast, big outlined numbers, a numbered 1-5 tracker that fills as
each move lands, one icon per move, a chessboard pawn walking to a star) were learned from a Thai business explainer
the trader shared; script, drawings and voice are our own, and no real person is shown or named."""
import math
from otm import *
from pause_caps import capline

TOP_Y = 470
GOLDC = "#f2c75c"
LINE = "rgba(255,255,255,0.85)"
FY = 1150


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


def big(s, x, y, text, size, col=GOLDC):
    """chunky outlined number / title (the reference's big yellow numerals)"""
    fam = "Kanit" if TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text) else "Montserrat"
    return s.raw(f'<text id="@ID@" x="{x}" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="800" font-size="{size}" fill="{col}" '
                 f'stroke="#140f04" stroke-width="{size * 0.07:.1f}" paint-order="stroke" style="opacity:0;filter:drop-shadow(0 0 14px {col}66)">{text}</text>', "bg")


def card(s, x, y, w, h, col=LINE, dash="", fill="rgba(255,255,255,0.035)", rx=22):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return s.raw(f'<rect id="@ID@" x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" '
                 f'stroke-width="2.5" {d} style="opacity:0;filter:drop-shadow(0 0 10px rgba(255,255,255,0.18))"/>', "cd")


def fig(s, x, sc=0.9, col=WHITE, gy=FY, glow=True):
    g = f"filter:drop-shadow(0 0 16px {col}88);" if glow else ""
    return s.raw(f'<g transform="translate({x},{gy}) scale({sc})"><g id="@ID@" style="opacity:0;{g}">'
                 f'<circle cx="0" cy="-158" r="31" fill="{col}"/><path d="M -48 0 L -48 -66 Q -48 -116 0 -116 Q 48 -116 48 -66 L 48 0 Z" fill="{col}"/></g></g>', "f")


def floor(s, t):
    f = s.raw(f'<path id="@ID@" d="M 120 {FY} L 960 {FY}" stroke="rgba(255,255,255,0.25)" stroke-width="2" stroke-dasharray="10 10" style="opacity:0"/>', "fl")
    s.fade(f, t, 0.4)


def counter_at(s, x, y, steps, size=56, col=WHITE, anchor="middle"):
    i = s.label(x, y, steps[0][1], size, col, 0, 800, 0.02, anchor)
    for t, v in steps[1:]:
        tl(f'tl.set("#{i}", {{textContent: "{v}"}}, {t:.3f});')
    return i


def grid():
    VIDS.append('<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.03) 1px,transparent 1px),'
                'linear-gradient(90deg,rgba(255,255,255,0.03) 1px,transparent 1px);background-size:60px 60px;background-position:30px 30px"></div>')


def board(s, cx, cy, size):
    c = size / 8; x0, y0 = cx - size / 2, cy - size / 2
    sq = "".join(f'<rect x="{x0 + c * i:.1f}" y="{y0 + c * j:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{GOLDC if (i + j) % 2 else "#14161b"}" '
                 f'fill-opacity="{0.28 if (i + j) % 2 else 0.9}"/>' for i in range(8) for j in range(8))
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 18px rgba(242,199,92,0.25))">{sq}'
                 f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" fill="none" stroke="{GOLDC}" stroke-width="4"/></g>', "bd")


def pawn(s, x, y, h=44, col=WHITE):
    k = h / 44
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {col}aa)"><circle cx="{x}" cy="{y - 26 * k:.1f}" r="{9 * k:.1f}" fill="{col}"/>'
                 f'<path d="M {x - 8 * k:.1f} {y - 17 * k:.1f} L {x + 8 * k:.1f} {y - 17 * k:.1f} L {x + 12 * k:.1f} {y + 8 * k:.1f} L {x - 12 * k:.1f} {y + 8 * k:.1f} Z" fill="{col}"/>'
                 f'<rect x="{x - 17 * k:.1f}" y="{y + 8 * k:.1f}" width="{34 * k:.1f}" height="{9 * k:.1f}" rx="{3 * k:.1f}" fill="{col}"/></g>', "pw")


def star(s, x, y, r=26, col=GOLDC):
    pts = " ".join(f"{x + (r if k % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + k * math.pi / 5):.1f},"
                   f"{y + (r if k % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + k * math.pi / 5):.1f}" for k in range(10))
    return s.raw(f'<polygon id="@ID@" points="{pts}" fill="{col}" style="opacity:0;filter:drop-shadow(0 0 12px {col})"/>', "st")


def chip(s, x, y, w, label, col, fill_op=0.15, dash="", size=30):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - w / 2:.0f}" y="{y - w / 2:.0f}" width="{w}" height="{w}" rx="14" fill="{col}" fill-opacity="{fill_op}" '
                 f'stroke="{col}" stroke-width="3" {d}/><text x="{x}" y="{y + size * 0.36:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="800" '
                 f'font-size="{size}" fill="{col}">{label}</text></g>', "ch")


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  a perfect setup: one clicks buy in 2 s, the other sits still for 2 minutes. What is he waiting for?
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    cd = card(s, 540, 640, 620, 260, LINE, "", "rgba(255,255,255,0.03)", 20); s.fade(cd, 0.1, 0.4)
    cs = [(300, 700, 740, 680, 760), (360, 690, 720, 660, 735), (420, 710, 690, 650, 730), (480, 690, 650, 630, 700),
          (540, 650, 668, 620, 690), (600, 668, 610, 590, 680), (660, 615, 585, 560, 630)]
    for k, (x, a, b, hi, lo) in enumerate(cs):
        up = b < a; col = UP if up else DOWN
        cn = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M {x} {hi} V {lo}" stroke="{col}" stroke-width="3"/>'
                   f'<rect x="{x - 15}" y="{min(a, b)}" width="30" height="{max(6, abs(a - b))}" fill="{col}"/></g>', "cn")
        s.fade(cn, 0.15 + 0.07 * k, 0.25)
    rg = s.raw(f'<rect id="@ID@" x="560" y="540" width="140" height="170" rx="14" fill="none" stroke="{GOLDC}" stroke-width="4" style="opacity:0;filter:drop-shadow(0 0 10px {GOLDC})"/>', "rg")
    s.pop(rg, 0.7, 0.4, 0.6)
    sl = s.pill(630, 528, "SETUP", GOLDC, "#1a1208", 20); s.pop(sl, 0.8, 0.35, 0.6)
    floor(s, 0.3)
    f1 = fig(s, 300, 0.8); s.fade(f1, 0.5, 0.4)
    f2 = fig(s, 780, 0.8); s.fade(f2, 0.6, 0.4)
    tc = FW("hook", "clicks", "กด")
    by = s.pill(300, 880, "BUY", GREEN, "#06140d", 30); s.pop(by, tc, 0.3, 0.5)
    t1 = counter_at(s, 300, 965, [(0, "0:00"), (tc + 0.4, "0:01"), (tc + 0.8, "0:02")], 40, LBL); s.fade(t1, tc)
    ts = FW("hook", "still", "นิ่ง")
    tm = FW("hook", "minutes", "มือไม่แตะ") + 0.4      # TH: "นาที" also sits inside "วินาที", and "2 minutes" shares its token with "still"
    t2 = counter_at(s, 780, 965, [(0, "0:00")] + [(ts + (tm - ts) * k / 8, f"{(k * 15) // 60}:{(k * 15) % 60:02d}") for k in range(1, 9)], 40, GOLDC)
    s.fade(t2, ts - 0.1)
    dots = s.label(780, 880, "· · ·", 40, LBL, 0, 800, 0); s.fade(dots, ts + 0.3)
    tl(f'tl.to("#{dots}", {{opacity: 0.3, duration: 0.5, yoyo: true, repeat: 5, ease: "sine.inOut"}}, {ts + 0.7:.3f});')
    qm = s.label(780, 815, "?", 110, GOLDC, 0, 800, 0); s.pop(qm, K("what") + 0.05, 0.45, 0.3)
    out(dots, K("what"), 0.2)

    # 2  he's playing chess: most think 1 move, he has thought 5
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    bd = board(s, 540, 700, 360); s.fade(bd, FW("reveal", "chess", "หมากรุก") - 0.3, 0.5)
    pw = pawn(s, 562, 855, 40, WHITE); s.pop(pw, FW("reveal", "chess", "หมากรุก"), 0.4, 0.4, "50% 100%")
    hd = txt(s, 540, 470, "HE'S PLAYING CHESS", "เขากำลังเล่นหมากรุก", 40, WHITE); s.pop(hd, FW("reveal", "chess", "หมากรุก") - 0.1, 0.4, 0.7)
    t1 = FW("reveal", "one", "ตาเดียว")
    n1 = big(s, 300, 1080, "1", 150, GREY); s.pop(n1, t1, 0.4, 0.4)
    l1 = txt(s, 300, 1140, "MOVE · MOST TRADERS", "ตา · คนส่วนใหญ่", 22, GREY, 700); s.fade(l1, t1 + 0.1)
    t5 = FW("reveal", "five", "ห้าตา")
    n5 = big(s, 780, 1080, "5", 150, GOLDC); s.pop(n5, t5, 0.45, 0.3)
    l5 = txt(s, 780, 1140, "MOVES · HIM", "ตา · เขา", 22, GOLDC, 700); s.fade(l5, t5 + 0.1)
    for k in range(5):
        tl(f'tl.to("#{pw}", {{y: {-45 * (k + 1)}, duration: 0.18, ease: "power2.out"}}, {t5 + 0.15 + 0.2 * k:.3f});')
    sr = star(s, 562, 607, 20); s.pop(sr, t5 + 1.1, 0.4, 0.3)

    # 3  most believe the trade is the entry: they plan move 1 and let the market play the other 4
    o, c = K("belief") - 0.1, K("five") - 0.1
    s = S(o, c)
    hd = s.label(540, 560, L("TRADE ≠ ENTRY", "เทรด ≠ แค่จุด ENTRY"), 52, WHITE, 0, 800, 0.04); s.pop(hd, o + 0.2, 0.4, 0.6)
    tp = FW("belief", "one", "ตาแรก")
    c1 = chip(s, 220, 780, 120, "1", GOLDC, 0.25, "", 54); s.pop(c1, tp - 0.1, 0.4, 0.4)
    y1 = txt(s, 220, 880, "YOU", "คุณ", 26, GOLDC); s.fade(y1, tp)
    tmk = FW("belief", "market", "ตลาด")
    for k in range(4):
        cc = chip(s, 380 + 160 * k, 780, 120, str(k + 2), RED, 0.12, "10 8", 54); s.pop(cc, tmk + 0.12 * k, 0.35, 0.5)
    mk = txt(s, 620, 880, "THE MARKET", "ตลาด", 26, RED); s.fade(mk, tmk + 0.2)
    br = s.path("M 310 905 L 310 915 L 930 915 L 930 905", RED, 3); s.draw(br, tmk + 0.3, 0.4)
    sm = txt(s, 540, 1030, "YOU PLAY 1. THE MARKET PLAYS 4.", "คุณเดิน 1 ตา ตลาดเดินอีก 4", 32, LBL); s.fade(sm, tmk + 0.6)

    # 4  the five moves, with a 1-5 tracker that fills as each move lands
    o, c = K("five") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    hp = s.pill(540, TOP_Y, L("5 MOVES BEFORE YOU CLICK", "5 ตา ก่อนกดเข้า"), GOLDC, "#1a1208", 30); s.pop(hp, o + 0.2, 0.4, 0.6)
    trk = []
    for k in range(5):
        x = 380 + 80 * k
        e = chip(s, x, 1200, 60, str(k + 1), GREY, 0.0, "", 26); s.fade(e, o + 0.3 + 0.08 * k)
        f_ = chip(s, x, 1200, 60, str(k + 1), GOLDC, 0.35, "", 26)
        trk.append(f_)
    b5 = big(s, 540, 860, "5", 260, GOLDC); s.pop(b5, o + 0.3, 0.5, 0.6); out(b5, K("m1") - 0.35, 0.25)
    b5l = txt(s, 540, 950, "MOVES AHEAD", "ตาล่วงหน้า", 40, LBL); s.fade(b5l, o + 0.7); out(b5l, K("m1") - 0.35, 0.25)
    qs = (("WHERE EXACTLY", "DO I GET IN?", "เข้าตรงไหน", "แน่ ๆ?"),
          ("WRONG? WHERE DO I GET OUT?", "WHAT DOES IT COST?", "ถ้าผิด ออกตรงไหน?", "เสียเท่าไหร่?"),
          ("RIGHT? WHERE'S THE TARGET?", "WHEN DOES THE STOP MOVE?", "ถ้าถูก ปิดกำไรตรงไหน?", "เลื่อน STOP เมื่อไหร่?"),
          ("NEWS? PRICE STALLS?", "WHAT DO I DO?", "ข่าวออก? ราคาไม่ไปไหน?", "จะทำยังไง?"),
          ("5 LOSSES IN A ROW?", "STILL IN THE GAME?", "แพ้ 5 ไม้ติด?", "ยังอยู่ในเกมไหม?"))
    keys = ("m1", "m2", "m3", "m4", "m5", "wrong")
    for k in range(5):
        t0, t1_ = K(keys[k]), K(keys[k + 1]) - 0.25
        items = []
        mv = big(s, 540, 640, L(f"MOVE {k + 1}", f"ตาที่ {k + 1}"), 84, GOLDC); s.pop(mv, t0 - 0.05, 0.4, 0.6); items.append(mv)
        en1, en2, th1, th2 = qs[k]
        q1 = txt(s, 540, 730, en1, th1, 34, WHITE); s.fade(q1, t0 + 0.4); items.append(q1)
        q2 = txt(s, 540, 780, en2, th2, 34, LBL); s.fade(q2, t0 + 0.9); items.append(q2)
        ic = []
        if k == 0:      # crosshair on a level
            ic.append(s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {GOLDC})"><path d="M 300 960 H 780" stroke="{LINE}" stroke-width="3" stroke-dasharray="12 10"/>'
                            f'<circle cx="540" cy="960" r="48" fill="none" stroke="{GOLDC}" stroke-width="5"/>'
                            f'<path d="M 540 892 V 930 M 540 990 V 1028 M 472 960 H 510 M 570 960 H 608" stroke="{GOLDC}" stroke-width="5" stroke-linecap="round"/></g>', "ic"))
        elif k == 1:    # exit door + stop line
            ic.append(s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {RED})"><path d="M 290 1010 H 790" stroke="{RED}" stroke-width="3" stroke-dasharray="14 10"/>'
                            f'<rect x="490" y="870" width="90" height="130" rx="6" fill="none" stroke="{RED}" stroke-width="5"/>'
                            f'<path d="M 560 935 H 640 M 618 913 L 642 935 L 618 957" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
                            f'<text x="310" y="1000" font-family="Montserrat" font-weight="800" font-size="24" fill="{RED}">SL</text></g>', "ic"))
        elif k == 2:    # target flag + stop stepping up
            ic.append(s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {GOLDC})"><path d="M 300 880 H 780" stroke="{GOLDC}" stroke-width="3" stroke-dasharray="14 10"/>'
                            f'<path d="M 700 880 V 800 M 700 800 L 760 816 L 700 832 Z" fill="{GOLDC}" stroke="{GOLDC}" stroke-width="4"/>'
                            f'<path d="M 300 1040 H 520" stroke="{RED}" stroke-width="3" stroke-dasharray="12 10"/>'
                            f'<path d="M 410 1030 V 960 M 390 980 L 410 958 L 430 980" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
                            f'<text x="300" y="1080" font-family="Montserrat" font-weight="800" font-size="22" fill="{RED}">SL ↑</text></g>', "ic"))
        elif k == 3:    # news bolt + pause
            ic.append(s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 12px {GOLDC})">'
                            f'<path d="M 450 870 L 400 960 L 440 960 L 415 1040 L 490 935 L 450 935 L 480 870 Z" fill="{GOLDC}"/>'
                            f'<rect x="600" y="895" width="22" height="110" rx="6" fill="{WHITE}"/><rect x="645" y="895" width="22" height="110" rx="6" fill="{WHITE}"/></g>', "ic"))
        else:           # five losses, still standing
            ic.append(s.raw(f'<g id="@ID@" style="opacity:0">' + "".join(
                f'<rect x="{300 + 64 * j}" y="900" width="50" height="50" rx="8" fill="{RED}" fill-opacity="0.15" stroke="{RED}" stroke-width="2.5"/>'
                f'<text x="{325 + 64 * j}" y="934" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="22" fill="{RED}">L</text>' for j in range(5)) + "</g>", "ic"))
            fg = fig(s, 720, 0.55, GOLDC, 1010); ic.append(fg)
        for i in ic:
            s.fade(i, t0 + 0.6, 0.4)
        items += ic
        s.pop(trk[k], t0 - 0.05, 0.35, 0.5)
        if k < 4:
            for i in items:
                out(i, t1_, 0.25)

    # 5  where most traders go wrong: plan move 1, improvise the rest with the heart racing
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    hd = txt(s, 540, 520, "WHERE MOST TRADERS GO WRONG", "จุดที่เทรดเดอร์ส่วนใหญ่พลาด", 38, RED); s.pop(hd, o + 0.2, 0.4, 0.6)
    tp = FW("wrong", "one", "ตาแรก")
    c1 = chip(s, 220, 700, 110, "1", GOLDC, 0.25, "", 48); s.pop(c1, tp - 0.1, 0.35, 0.5)
    pl = txt(s, 220, 795, "PLANNED", "วางแผน", 22, GOLDC, 700); s.fade(pl, tp)
    tr_ = FW("wrong", "rest", "ที่เหลือ")
    for k in range(4):
        cc = chip(s, 380 + 160 * k, 700, 110, "?", RED, 0.1, "10 8", 48); s.pop(cc, tr_ + 0.1 * k, 0.35, 0.5)
    im = txt(s, 620, 795, "MADE UP MID-TRADE", "คิดเอากลางเทรด", 22, RED, 700); s.fade(im, tr_ + 0.3)
    th = FW("wrong", "heart", "ใจเต้น")
    ecg = s.path("M 160 940 H 330 L 360 880 L 395 1010 L 425 900 L 450 940 H 560 L 590 870 L 625 1020 L 655 905 L 680 940 H 920", RED, 5,
                 style="filter:drop-shadow(0 0 10px rgba(255,77,94,0.7))")
    s.draw(ecg, th - 0.3, 0.9, "none")
    tl(f'tl.to("#{ecg}", {{opacity: 0.4, duration: 0.25, yoyo: true, repeat: 5}}, {th + 0.7:.3f});')
    tpl = K("playing")
    mp = s.pill(540, 1100, L("THE MARKET PLAYS FOR YOU", "ตลาดเดินแทนคุณ"), RED, WHITE, 30); s.pop(mp, tpl + 0.1, 0.4, 0.6)

    # 6  challenge: write all five down; can't answer one, don't click; comment the move you skip
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = S(o, c)
    hd = s.pill(540, TOP_Y, L("BEFORE YOUR NEXT TRADE", "ก่อนเทรดไม้ถัดไป"), GOLDC, "#1a1208", 30); s.pop(hd, o + 0.2, 0.4, 0.6)
    cd = card(s, 540, 760, 560, 380); s.fade(cd, o + 0.3, 0.4)
    tw_ = FW("challenge", "write", "เขียน")
    for k in range(5):
        y = 620 + 68 * k
        nb = s.label(330, y + 12, str(k + 1), 34, GOLDC, 0, 800, 0.02); s.fade(nb, o + 0.4 + 0.08 * k)
        ln = s.path(f"M 370 {y + 18} L {720 - 30 * (k % 2)} {y + 18}", "rgba(255,255,255,0.5)", 3); s.draw(ln, o + 0.5 + 0.08 * k, 0.3)
        wr = s.path(f"M 380 {y + 6} q 20 -18 40 0 t 40 0 t 40 0 t 40 0 t 40 0 t 40 0", WHITE, 3.5); s.draw(wr, tw_ + 0.25 * k, 0.4, "none")
    tk = FW("challenge", "click", "อย่าเพิ่งกด")
    dc = s.pill(540, 1000, L("CAN'T ANSWER ONE? DON'T CLICK.", "ตอบไม่ได้ข้อเดียว อย่าเพิ่งกด"), RED, WHITE, 28); s.pop(dc, tk - 0.3, 0.4, 0.6)
    tc = K("comment")
    bub = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 250 1060 h 580 a 26 26 0 0 1 26 26 v 70 a 26 26 0 0 1 -26 26 h -400 l -40 34 v -34 h -140 '
                f'a 26 26 0 0 1 -26 -26 v -70 a 26 26 0 0 1 26 -26 z" fill="{WHITE}"/></g>', "bb")
    s.pop(bub, tc, 0.45, 0.5)
    bt = txt(s, 540, 1134, "WHICH MOVE DO YOU SKIP?", "คุณข้ามตาไหนบ่อยสุด?", 32, "#111", 800); s.fade(bt, tc + 0.2)

    # 7  beginner: what can I win? pro: what happens next? whoever knows move five isn't surprised by move two
    o, c = K("close") - 0.1, K("order") - 0.05
    s = S(o, c)
    bg_ = txt(s, 540, 520, "BEGINNER: “WHAT CAN I WIN?”", "มือใหม่: “จะได้เท่าไหร่?”", 32, GREY); s.fade(bg_, o + 0.2)
    tpro = FW("close", "pro", "มืออาชีพ")
    pr = txt(s, 540, 575, "PRO: “WHAT HAPPENS NEXT?”", "มืออาชีพ: “แล้วต่อไปล่ะ?”", 32, GOLDC); s.fade(pr, tpro - 0.1)
    bd = board(s, 540, 870, 400); s.fade(bd, o + 0.3, 0.5)
    pw = pawn(s, 565, 1045, 42, WHITE); s.pop(pw, o + 0.5, 0.4, 0.4, "50% 100%")
    sr = star(s, 565, 795, 22); s.pop(sr, tpro + 0.3, 0.4, 0.3)
    tsu = K("surprised")
    for k in range(5):
        tl(f'tl.to("#{pw}", {{y: {-50 * (k + 1)}, duration: 0.25, ease: "power2.out"}}, {tsu + 0.35 * k:.3f});')
        mk = s.label(610, 1052 - 50 * (k + 1), str(k + 1), 18, GOLDC, 0, 800, 0, "start"); s.fade(mk, tsu + 0.35 * k + 0.1, 0.2)
    tl(f'tl.to("#{sr}", {{scale: 1.5, transformOrigin: "50% 50%", duration: 0.3, yoyo: true, repeat: 1}}, {tsu + 1.75:.3f});')

    outro(K("order") - 0.05)
