"""OTM news: "Bitcoin's quantum scare". An original script and scenes in the dark glowing timeline look the trader
shared (adi.mkv reel): Bitcoin slides toward $50k; Nov 30 Anthropic publishes a theoretical quantum attack on the math
behind the new post-quantum standards (no real-world impact today, in its own words); Dec 2 the NSA tells national
security systems to move to post-quantum cryptography now; eight big tech companies back it; traders sell, about
10-15% in roughly two days. Why Bitcoin cares: private key -> public key with elliptic-curve math (easy one way,
practically impossible to reverse); a large enough quantum computer could, in theory, run it backwards; that machine
does not exist yet, nothing was cracked, the race is to upgrade. Lesson: headlines move price faster than facts.
No logos, seals, real people or real posts. Candles: up #2962ff, down white, connected."""
import math
from otm import *
from mind import kw, lbl, pill, phrase_captions

CY = "#4fd1ff"                     # timeline glow
PUR = "#b07cff"                    # quantum


def strike(s, x, y, en, th, size, t):
    w = tw(L(en, th), round(size * 1.1) if TH() else size, 0 if TH() else 0.12) / 2 + 14
    p = s.path(f"M {x - w:.0f} {y} L {x + w:.0f} {y}", RED, 6); s.draw(p, t, 0.3)
    return p


def node(x, y, r=13, col=CY):
    return (f'<circle cx="{x}" cy="{y}" r="{r + 14}" fill="{col}" fill-opacity="0.18"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" style="filter:drop-shadow(0 0 12px {col})"/>')


def keycard(s, y, title_en, title_th, sub_en, sub_th, body, col=CY, op=0):
    """a private/public key card across the page; returns (group id, body text id, frame id)"""
    fam = "Kanit" if TH() else "Montserrat"
    fr = s.uid("kf"); bd = s.uid("kb")
    g = s.raw(f'<g id="@ID@" style="opacity:{op}"><rect id="{fr}" x="160" y="{y}" width="760" height="100" rx="16" fill="#111a2c" stroke="{col}" stroke-width="3" '
              f'style="filter:drop-shadow(0 0 14px {col}66)"/>'
              f'<text x="190" y="{y + 32}" font-family="Montserrat" font-weight="800" font-size="20" letter-spacing="3" fill="{col}">{title_en if True else title_th}</text>'
              f'<text x="890" y="{y + 32}" text-anchor="end" font-family="{fam}" font-weight="600" font-size="20" fill="#7d838c">{L(sub_en, sub_th)}</text>'
              f'<text id="{bd}" x="190" y="{y + 78}" font-family="Montserrat" font-weight="700" font-size="28" letter-spacing="2" fill="#ffffff">{body}</text></g>', "kc")
    return g, bd, fr


def coin(s, x, y, r=46, op=0):
    return s.raw(f'<g id="@ID@" style="opacity:{op};filter:drop-shadow(0 0 16px {GOLD})"><circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}"/>'
                 f'<circle cx="{x}" cy="{y}" r="{r - 8}" fill="none" stroke="#0b0b0b" stroke-opacity="0.35" stroke-width="3"/>'
                 f'<text x="{x}" y="{y + 9}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" fill="#0b0b0b">BTC</text></g>', "cn")


def chip(s, x, y, w=150, col=PUR, op=0, dash=False):
    pins = "".join(f'<line x1="{x - w / 2 + 22 + k * (w - 44) / 4:.0f}" y1="{y - w / 2 - 18}" x2="{x - w / 2 + 22 + k * (w - 44) / 4:.0f}" y2="{y - w / 2}" stroke="{col}" stroke-width="5"/>'
                   f'<line x1="{x - w / 2 + 22 + k * (w - 44) / 4:.0f}" y1="{y + w / 2}" x2="{x - w / 2 + 22 + k * (w - 44) / 4:.0f}" y2="{y + w / 2 + 18}" stroke="{col}" stroke-width="5"/>'
                   f'<line x1="{x - w / 2 - 18}" y1="{y - w / 2 + 22 + k * (w - 44) / 4:.0f}" x2="{x - w / 2}" y2="{y - w / 2 + 22 + k * (w - 44) / 4:.0f}" stroke="{col}" stroke-width="5"/>'
                   f'<line x1="{x + w / 2}" y1="{y - w / 2 + 22 + k * (w - 44) / 4:.0f}" x2="{x + w / 2 + 18}" y2="{y - w / 2 + 22 + k * (w - 44) / 4:.0f}" stroke="{col}" stroke-width="5"/>'
                   for k in range(5))
    d = 'stroke-dasharray="12 10"' if dash else ""
    glow = "" if dash else f"filter:drop-shadow(0 0 20px {col})"
    return s.raw(f'<g id="@ID@" style="opacity:{op};{glow}">{pins}<rect x="{x - w / 2}" y="{y - w / 2}" width="{w}" height="{w}" rx="18" fill="#170f26" stroke="{col}" stroke-width="5" {d}/>'
                 f'<text x="{x}" y="{y + 14}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="{col}">Q</text></g>', "ch")


def lock(s, x, y, col, open_=False, op=0):
    sh = f"M {x - 34} {y - 10} L {x - 34} {y - 44} A 34 34 0 0 1 {x + 34} {y - 44} L {x + 34} {y - (30 if open_ else 10)}"
    if open_: sh = f"M {x - 34} {y - 10} L {x - 34} {y - 44} A 34 34 0 0 1 {x + 34} {y - 44} L {x + 34} {y - 54}"
    return s.raw(f'<g id="@ID@" style="opacity:{op};filter:drop-shadow(0 0 16px {col})"><path d="{sh}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
                 f'<rect x="{x - 56}" y="{y - 12}" width="112" height="90" rx="16" fill="{col}"/>'
                 f'<circle cx="{x}" cy="{y + 26}" r="10" fill="#0b0b0b"/><rect x="{x - 4}" y="{y + 30}" width="8" height="22" fill="#0b0b0b"/></g>', "lk")


def scenes():
    # 1  Bitcoin slides toward $50k ... the trigger wasn't the Fed, it was math
    o, c = 0, K("nov") - 0.1
    s = S(o, c, first=True)
    s.spot(540, 0.35, "79,209,255", 40, 300, 1240)
    cs = path_candles([(0, 80), (6, 72), (9, 76), (17, 54), (20, 59), (29, 30)], seed=5, noise=1.4, wick=1.4)
    ch = Chart(cs, x0=90, x1=990, top=600, bot=1200, pmin=20, pmax=90, bwf=0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(0.15, -1), (K("h2") - 0.3, len(cs) - 1)], 0)
    cg = S.scenes[-1].items[-1].split('"')[1]
    bt = s.label(150, 520, "BTC", 30, LBL, 1, 800, 0.2, "start")
    pr = s.pill(810, 512, L("≈ $50,000", "≈ $50,000"), RED, "#fff", 30); s.pop(pr, K("h2") - 0.4, 0.35, 0.5)
    cue(0.15, "whoosh-long_1", -26)
    th2 = K("h2") + 0.2
    out(cg, th2, 0.4, 0.18); out(pr, th2, 0.4, 0.25); out(bt, th2, 0.4, 0.25)
    fd = s.pill(540, 760, "FED", "#1b1e23", WHITE, 44); s.pop(fd, kw("h2", 4, 1) - 0.1, 0.35, 0.5)
    xf = xmark(s, 540, 760, 60, RED, 8); s.draw(xf, kw("h2", 5, 1) + 0.25, 0.3)
    mt = s.label(540, 960, "y² = x³ + 7", 84, GOLD, 0, 700, 0.02); s.pop(mt, kw("h2", 7, 2), 0.45, 0.5)
    tl(f'tl.set("#{mt}", {{filter: "drop-shadow(0 0 18px rgba(232,194,106,0.7))"}}, {o:.3f});')
    ml = lbl(s, 540, 1050, "IT WAS MATH", "แต่เป็นคณิตศาสตร์", 32, WHITE, 0, 800, 0.2); s.fade(ml, kw("h2", 8, 2) + 0.1, 0.35)
    cue(kw("h2", 7, 2), "swell_1", -22)

    # 2  the timeline: Nov 30 research -> Dec 2 NSA advisory -> joint statement
    o, c = K("nov") - 0.1, K("sell") - 0.1
    s = S(o, c)
    ty = 1190
    xa, xb, xc = 540, 1340, 2140
    fam = "Kanit" if TH() else "Montserrat"
    def T_(x, y, txt, size, col, w=800, sp=0.1, anchor="middle"):
        th = TH() and any(0x0E00 <= ord(ch_) <= 0x0E7F for ch_ in txt)
        return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{"Kanit" if th else "Montserrat"}" font-weight="{700 if th else w}" '
                f'font-size="{round(size * 1.08) if th else size}" letter-spacing="{0 if th else sp}em" fill="{col}">{txt}</text>')
    gid = s.uid("tg")
    # card A: the research
    cardA = s.uid("ca"); calm = s.uid("cm")
    A = (f'<g id="{cardA}" style="opacity:0"><line x1="{xa}" y1="{ty}" x2="{xa}" y2="920" stroke="{CY}" stroke-width="3" stroke-opacity="0.7"/>'
         f'<rect x="{xa - 360}" y="520" width="720" height="400" rx="22" fill="#0e1524" stroke="{CY}" stroke-width="2.5" style="filter:drop-shadow(0 0 18px {CY}55)"/>'
         + T_(xa, 572, L("NOV 30 · RESEARCH", "30 พ.ย. · งานวิจัย"), 22, "#7d838c", 800, 0.2)
         + T_(xa, 636, "Anthropic", 36, WHITE, 800, 0.02)
         + T_(xa, 722, L("THEORETICAL", "การโจมตีด้วยควอนตัม"), 44, GOLD, 800, 0.06)
         + T_(xa, 776, L("QUANTUM ATTACK", "ในทางทฤษฎี"), 44, GOLD, 800, 0.06)
         + T_(xa, 840, L("on the math behind the new", "ต่อคณิตศาสตร์เบื้องหลัง"), 26, LBL, 600, 0.02)
         + T_(xa, 876, L("post-quantum standards", "มาตรฐาน post-quantum ใหม่"), 26, LBL, 600, 0.02) + '</g>')
    cw = tw(L("NO REAL-WORLD IMPACT TODAY", "ยังไม่กระทบระบบจริงในวันนี้"), round(28 * 1.1) if TH() else 28, 0 if TH() else 0.06) + 90
    C_ = (f'<g id="{calm}" style="opacity:0"><rect x="{xa - cw / 2:.0f}" y="980" width="{cw:.0f}" height="62" rx="31" fill="{GREEN}" style="filter:drop-shadow(0 0 14px {GREEN})"/>'
          f'<path d="M {xa - cw / 2 + 26:.0f} 1011 l 10 10 l 18 -20" fill="none" stroke="#0b0b0b" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
          + T_(xa + 18, 1021, L("NO REAL-WORLD IMPACT TODAY", "ยังไม่กระทบระบบจริงในวันนี้"), 28, "#0b0b0b", 800, 0.06) + '</g>')
    # card B: the advisory (a plain document, no seal)
    cardB = s.uid("cb"); stamp = s.uid("st")
    B = (f'<g id="{cardB}" style="opacity:0"><line x1="{xb}" y1="{ty}" x2="{xb}" y2="940" stroke="{CY}" stroke-width="3" stroke-opacity="0.7"/>'
         f'<rect x="{xb - 300}" y="500" width="600" height="440" rx="14" fill="#f2f4f8" style="filter:drop-shadow(0 0 24px rgba(255,255,255,0.35))"/>'
         + T_(xb, 552, "NSA  ·  ADVISORY", 24, "#5b6270", 800, 0.2)
         + f'<line x1="{xb - 250}" y1="576" x2="{xb + 250}" y2="576" stroke="#c9ced6" stroke-width="2"/>'
         + T_(xb, 640, L("MOVE TO", "ย้ายไปใช้"), 40, "#0f1a33", 800, 0.04)
         + T_(xb, 692, "POST-QUANTUM", 40, "#1c4fd8", 800, 0.04)
         + T_(xb, 744, L("CRYPTOGRAPHY", "การเข้ารหัส"), 40, "#0f1a33", 800, 0.04)
         + T_(xb, 800, L("national security systems", "ระบบความมั่นคงของชาติ"), 24, "#5b6270", 600, 0.02)
         + f'<g id="{stamp}" style="opacity:0"><rect x="{xb + 60}" y="836" width="200" height="64" rx="8" fill="none" stroke="{RED}" stroke-width="5" transform="rotate(-8 {xb + 160} 868)"/>'
         + f'<text x="{xb + 160}" y="882" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" letter-spacing="3" fill="{RED}" transform="rotate(-8 {xb + 160} 868)">{L("NOW", "ทันที")}</text></g></g>')
    # card C: eight companies, one statement
    fanG = s.uid("fn"); jst = s.uid("js")
    fan = ""
    for k in range(8):
        a = math.radians(160 - k * 140 / 7)
        x, y = xc + 300 * math.cos(a), ty - 300 * math.sin(a)
        fan += f'<line x1="{xc}" y1="{ty}" x2="{x:.0f}" y2="{y:.0f}" stroke="{CY}" stroke-width="2" stroke-opacity="0.55"/>' + node(round(x), round(y), 15, WHITE)
    Cc = (f'<g id="{fanG}" style="opacity:0">{fan}</g>'
          f'<g id="{jst}" style="opacity:0"><rect x="{xc - 270}" y="610" width="540" height="190" rx="20" fill="#0e1524" stroke="{CY}" stroke-width="2.5"/>'
          + T_(xc, 676, L("8 TECH COMPANIES", "บริษัทเทค 8 แห่ง"), 30, GOLD, 800, 0.12)
          + T_(xc, 740, L("JOINT STATEMENT", "แถลงการณ์ร่วม"), 40, WHITE, 800, 0.06)
          + T_(xc, 780, L("backing the warning", "สนับสนุนคำเตือน"), 22, "#7d838c", 600, 0.04) + '</g>')
    line = (f'<line x1="-400" y1="{ty}" x2="2900" y2="{ty}" stroke="{CY}" stroke-width="3" style="filter:drop-shadow(0 0 8px {CY})"/>'
            + node(xa, ty) + node(xb, ty) + node(xc, ty)
            + T_(xa, ty + 62, L("NOV 30", "30 พ.ย."), 24, LBL, 800, 0.16)
            + T_(xb, ty + 62, L("DEC 2", "2 ธ.ค."), 24, LBL, 800, 0.16)
            + T_(xc, ty + 62, L("DEC 2 · LATER", "2 ธ.ค. · ต่อมา"), 24, LBL, 800, 0.16))
    s.items.append(f'<g id="{gid}">{line}{A}{C_}{B}{Cc}</g>')
    s.fade(cardA, K("nov") + 0.15, 0.45, y=30); cue(K("nov") + 0.15, "whoosh-short_1", -26)
    s.pop(calm, kw("calm", 4, 1), 0.4, 0.5); cue(kw("calm", 4, 1), "bell_C5", -22)
    tm1, tm2 = K("dec") - 0.25, K("eight") - 0.15
    tl(f'tl.to("#{gid}", {{x: -800, duration: 1.0, ease: "power2.inOut"}}, {tm1:.3f});')
    cue(tm1, "whoosh-long_1", -26)
    s.fade(cardB, kw("dec", 2, 1), 0.45, y=30)
    s.pop(stamp, kw("dec", 12, 5) - 0.1, 0.3, 1.6)
    cue(kw("dec", 12, 5) - 0.1, "swell_1", -22)
    tl(f'tl.to("#{gid}", {{x: -1600, duration: 1.0, ease: "power2.inOut"}}, {tm2:.3f});')
    cue(tm2, "whoosh-long_1", -26)
    s.fade(fanG, kw("eight", 1, 1), 0.5)
    s.fade(jst, kw("eight", 9, 2), 0.4, y=20)

    # 3  traders read "quantum" and "urgent" -> sell; Bitcoin -10..15% in about two days
    o, c = K("sell") - 0.1, K("why") - 0.1
    s = S(o, c)
    q1 = s.pill(330, 560, L("QUANTUM", "ควอนตัม"), "#1b1e23", PUR, 36); s.pop(q1, kw("sell", 2, 1), 0.35, 0.5)
    q2 = s.pill(750, 560, L("URGENT", "ด่วน"), "#1b1e23", RED, 36); s.pop(q2, kw("sell", 4, 3), 0.35, 0.5)
    sl = s.pill(540, 760, L("SELL", "ขาย"), RED, "#fff", 64); s.pop(sl, kw("sell", 7, 4) - 0.05, 0.35, 0.4)
    cue(kw("sell", 7, 4) - 0.05, "whoosh-short_2", -24)
    td = K("drop") - 0.1
    for i in (q1, q2, sl): out(i, td, 0.3)
    cs = path_candles([(0, 86), (4, 81), (6, 84), (14, 52), (16, 58), (24, 24), (26, 30), (29, 20)], seed=9, noise=1.5, wick=1.6)
    ch = Chart(cs, x0=90, x1=990, top=660, bot=1250, pmin=12, pmax=92, bwf=0.62)
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(td + 0.1, -1), (kw("drop", 10, 2) + 0.4, len(cs) - 1)], o)
    cue(td + 0.1, "whoosh-long_1", -24)
    pc = s.label(540, 560, "−10% TO −15%", 64, RED, 0, 800, 0.02); s.pop(pc, kw("drop", 3, 1), 0.4, 0.5)
    tl(f'tl.set("#{pc}", {{filter: "drop-shadow(0 0 16px rgba(255,77,94,0.6))"}}, {o:.3f});')
    dy_ = lbl(s, 540, 620, "IN ABOUT 2 DAYS", "ภายในประมาณ 2 วัน", 26, GREY, 0, 800, 0.2); s.fade(dy_, kw("drop", 8, 2), 0.35)

    # 4  why Bitcoin cares: private key -> public key, easy one way, practically impossible to reverse
    o, c = K("why") - 0.1, K("q") - 0.1
    s = S(o, c)
    hd = lbl(s, 540, 480, "WHY BITCOIN CARES", "ทำไม Bitcoin ต้องสนใจ", 32, WHITE, 0, 800, 0.16); s.fade(hd, K("why") + 0.1, 0.35)
    pk, _, _ = keycard(s, 540, "PRIVATE KEY", "", "secret", "ความลับ", "•••••••••••••••••••••••")
    s.fade(pk, kw("key", 4, 1), 0.35, y=16); cue(kw("key", 4, 1), "whoosh-short_1", -28)
    cv = s.path("M 640 680 C 470 735 360 800 360 860 C 360 920 470 985 640 1040", CY, 6, style=f"filter:drop-shadow(0 0 12px {CY})")
    s.draw(cv, kw("key", 14, 8) - 0.2, 0.8)
    eq = s.label(760, 872, "y² = x³ + 7", 40, GOLD, 0, 700, 0.02); s.fade(eq, kw("key", 14, 8) + 0.3, 0.35)
    for k, (x, y) in enumerate([(640, 680), (395, 790), (395, 930), (640, 1040)]):
        d = s.raw(f'<circle id="@ID@" cx="{x}" cy="{y}" r="11" fill="{WHITE}" style="opacity:0;filter:drop-shadow(0 0 10px #fff)"/>', "pt")
        s.pop(d, kw("key", 14, 8) + 0.1 + 0.25 * k, 0.25, 0.3)
    ub, _, _ = keycard(s, 1080, "PUBLIC KEY", "", "anyone can see it", "ใครก็เห็นได้", "02eb4151ae89905a94fa96e8df4c7bd61…")
    s.fade(ub, kw("key", 8, 4), 0.35, y=16)
    te, th_ = K("easy"), K("hard")
    ae = arrow(s, 970, 600, 970, 1120, GREEN, 7, 26); show_arrow(s, ae, te + 0.05, 0.5)
    el = lbl(s, 540, 1215, "EASY ONE WAY", "ไปข้างหน้า ง่าย", 28, GREEN, 0, 800, 0.1); s.fade(el, te + 0.1, 0.3)
    cue(te + 0.05, "bell_G4", -24)
    ar = arrow(s, 1035, 1120, 1035, 600, RED, 7, 26); show_arrow(s, ar, th_ + 0.05, 0.5)
    xr = xmark(s, 1035, 860, 26, RED, 7); s.draw(xr, th_ + 0.6, 0.25)
    rl = lbl(s, 540, 1265, "REVERSE: NEARLY IMPOSSIBLE", "ย้อนกลับ แทบเป็นไปไม่ได้", 28, RED, 0, 800, 0.1); s.fade(rl, kw("hard", 1, 0) + 0.05, 0.3)

    # 5  a large enough quantum computer could, in theory, run it backwards -> private key -> coins move
    o, c = K("q") - 0.1, K("today") - 0.1
    s = S(o, c)
    s.spot(540, 0.35, "176,124,255", 40, 260, 1240)
    cp = chip(s, 540, 590, 150); s.pop(cp, kw("q", 3, 0) + 0.05, 0.45, 0.5); cue(kw("q", 3, 0) + 0.05, "swell_1", -24)
    ql = lbl(s, 540, 730, "LARGE QUANTUM COMPUTER", "คอมพิวเตอร์ควอนตัมที่ใหญ่พอ", 28, PUR, 0, 800, 0.12); s.fade(ql, kw("q", 4, 0) + 0.2, 0.35)
    it = lbl(s, 540, 770, "(IN THEORY)", "(ในทางทฤษฎี)", 22, GREY, 0, 800, 0.2); s.fade(it, kw("q", 6, 1), 0.35)
    pk, pb, pf = keycard(s, 820, "PRIVATE KEY", "", "secret", "ความลับ", "•••••••••••••••••••••••", op=1)
    ub, _, _ = keycard(s, 1110, "PUBLIC KEY", "", "anyone can see it", "ใครก็เห็นได้", "02eb4151ae89905a94fa96e8df4c7bd61…", op=1)
    ab = arrow(s, 540, 1100, 540, 935, RED, 7, 24); show_arrow(s, ab, kw("q", 8, 2), 0.5)
    cue(kw("q", 8, 2), "whoosh-short_2", -26)
    ts = kw("steal", 2, 1)
    tl(f'tl.to("#{pb}", {{opacity: 0, duration: 0.15}}, {ts:.3f});')
    hx = s.raw(f'<text id="@ID@" x="190" y="898" font-family="Montserrat" font-weight="700" font-size="28" letter-spacing="2" fill="{RED}" style="opacity:0">d1798f84bc218121b24c01beb806773f…</text>', "hx")
    s.fade(hx, ts + 0.1, 0.25)
    tl(f'tl.to("#{pf}", {{attr: {{stroke: "{RED}"}}, duration: 0.25}}, {ts:.3f});')
    cr = s.pill(800, 812, L("CRACKED", "ถูกเจาะ"), RED, "#fff", 22); s.pop(cr, ts + 0.2, 0.3, 0.5)
    cue(ts + 0.1, "swell_1", -22)
    cn = coin(s, 540, 1300, 42); s.pop(cn, kw("steal", 4, 3), 0.3, 0.5)
    tl(f'tl.to("#{cn}", {{x: 620, duration: 0.9, ease: "power2.in"}}, {kw("steal", 5, 4) + 0.1:.3f});')
    cue(kw("steal", 5, 4) + 0.1, "whoosh-short_1", -26)

    # 6  that machine doesn't exist yet; nothing was cracked; the race to upgrade
    o, c = K("today") - 0.1, K("lesson") - 0.1
    s = S(o, c)
    cp = chip(s, 540, 580, 140, GREY, 0, dash=True); s.fade(cp, K("today") + 0.05, 0.4)
    ny = s.pill(540, 715, L("DOESN'T EXIST YET", "ยังไม่มีในวันนี้"), "#1b1e23", WHITE, 30); s.pop(ny, kw("today", 4, 1), 0.35, 0.5)
    lk = lock(s, 540, 860, GREEN); s.pop(lk, kw("today", 6, 2), 0.4, 0.5); cue(kw("today", 6, 2), "bell_C5", -22)
    nc = lbl(s, 540, 1000, "NOTHING WAS CRACKED", "ยังไม่มีอะไรถูกเจาะ", 30, GREEN, 0, 800, 0.12); s.fade(nc, kw("today", 7, 2) + 0.1, 0.35)
    tf = kw("fix", 5, 0) + (0.8 if TH() else 0)
    rc = lbl(s, 540, 1110, "THE RACE TO UPGRADE", "การแข่งกันอัปเกรด", 30, GOLD, 0, 800, 0.14); s.fade(rc, tf - 0.1, 0.35)
    bo = s.raw('<rect id="@ID@" x="190" y="1145" width="700" height="34" rx="17" fill="#151a21" stroke="#3a3f47" stroke-width="2" style="opacity:0"/>', "bo")
    s.fade(bo, tf - 0.1, 0.3)
    bf = s.raw(f'<rect id="@ID@" x="194" y="1149" width="0" height="26" rx="13" fill="{GOLD}" style="filter:drop-shadow(0 0 10px {GOLD})"/>', "bf")
    tl(f'tl.fromTo("#{bf}", {{attr: {{width: 0}}}}, {{attr: {{width: 470}}, duration: {max(1.2, c - tf - 0.6):.3f}, ease: "power1.inOut", immediateRender: false}}, {tf + 0.2:.3f});')
    l1 = s.label(190, 1225, L("TODAY'S CRYPTO", "การเข้ารหัสวันนี้"), 20, GREY, 0, 800, 0.14, "start"); s.fade(l1, tf + 0.1, 0.3)
    l2 = s.label(890, 1225, L("QUANTUM-SAFE", "QUANTUM-SAFE"), 20, GOLD, 0, 800, 0.14, "end"); s.fade(l2, kw("fix", 7, 0) + (1.2 if TH() else 0), 0.3)
    cue(tf + 0.2, "whoosh-long_1", -28)

    # 7  the lesson: headlines move price faster than facts; don't trade the panic, trade your plan
    o, c = K("lesson") - 0.1, K("order") - 0.05
    s = S(o, c)
    hl = lbl(s, 540, 490, "THE LESSON FOR TRADERS", "บทเรียนสำหรับเทรดเดอร์", 30, GOLD, 0, 800, 0.16); s.fade(hl, K("lesson") + 0.1, 0.35)
    t2 = K("lesson2") + 0.05
    h1 = s.label(150, 590, L("HEADLINES", "ข่าวพาดหัว"), 26, RED, 0, 800, 0.16, "start"); s.fade(h1, t2, 0.3)
    a1 = arrow(s, 150, 630, 940, 630, RED, 8, 28); show_arrow(s, a1, t2 + 0.15, 0.6)
    f1 = s.label(150, 730, L("FACTS", "ข้อเท็จจริง"), 26, WHITE, 0, 800, 0.16, "start"); s.fade(f1, kw("lesson2", 5, 1) - 0.2, 0.3)
    a2 = arrow(s, 150, 770, 500, 770, WHITE, 8, 28); show_arrow(s, a2, kw("lesson2", 5, 1), 1.6)
    cue(t2 + 0.15, "whoosh-short_1", -26)
    tp = kw("plan", 3, 0) + (0.9 if TH() else 0)
    dp = lbl(s, 540, 930, "TRADE THE PANIC", "เทรดตามความตื่นตระหนก", 40, GREY, 0, 800, 0.1); s.fade(dp, K("plan") + 0.05, 0.3)
    strike(s, 540, 916, "TRADE THE PANIC", "เทรดตามความตื่นตระหนก", 40, tp)
    yp = pill(s, 540, 1080, "TRADE YOUR PLAN", "เทรดตามแผนของคุณ", GOLD, "#0b0b0b", 40); s.pop(yp, kw("plan", 4, 1), 0.4, 0.5)
    ck = check(s, 540, 1205, 30, GOLD, 8); s.draw(ck, kw("plan", 4, 1) + 0.35, 0.3)
    cue(kw("plan", 4, 1), "bell_A4", -20)


def build():
    for w in G["words"]:                                   # no quote marks in the captions
        w["text"] = w["text"].replace('"', "").replace("“", "").replace("”", "")
    scenes(); phrase_captions()
    outro(K("order") - 0.05)
    write()
