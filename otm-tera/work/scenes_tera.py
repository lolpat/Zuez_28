"""OTM news: Terafab (Musk's planned chip megafab), our own script and drawings. Portrait, MSNR v2 engine,
helpers from otm-fish/work/scenes.py. No real faces, no logos (company names as plain text only)."""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-fish/work")
from scenes_worm import *        # S, tl, cue, K, L, colours, out, outro, person, floor, eng, g, bubble, star_svg, check_svg

BLUE = "#5aa9e6"


def tag_n(s):
    return s.label(540, 322, L("OTM  ·  NEWS", "OTM  ·  ข่าว"), 26, GOLD, 1, 700, 0.2)


def chip_svg(x, y, r, col=GOLD):
    pins = "".join(f'<path d="M {x + d} {y - r - 18} v 18 M {x + d} {y + r} v 18 M {x - r - 18} {y + d} h 18 M {x + r} {y + d} h 18" '
                   f'stroke="{col}" stroke-width="6" stroke-linecap="round"/>' for d in (-r * 0.6, -r * 0.2, r * 0.2, r * 0.6))
    return (pins + f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" rx="{r * 0.18:.0f}" fill="#16140e" stroke="{col}" stroke-width="7"/>'
            f'<rect x="{x - r * 0.45:.0f}" y="{y - r * 0.45:.0f}" width="{r * 0.9:.0f}" height="{r * 0.9:.0f}" rx="6" fill="{col}" opacity="0.85"/>')


def fab_svg(x, y, w, h, col="#2b3440", lit=GOLD):
    win = "".join(f'<rect x="{x - w / 2 + 20 + k * (w - 40) / 6:.0f}" y="{y - h * 0.45:.0f}" width="{(w - 40) / 6 - 12:.0f}" height="{h * 0.22:.0f}" rx="4" fill="{lit}" opacity="0.7"/>' for k in range(6))
    return (f'<path d="M {x - w / 2} {y} V {y - h * 0.7} L {x - w / 4} {y - h} V {y - h * 0.7} L {x} {y - h} V {y - h * 0.7} L {x + w / 4} {y - h} V {y - h * 0.7} L {x + w / 2} {y - h * 0.85} V {y} Z" fill="{col}"/>' + win)


def sat_svg(x, y, k=1.0):
    return (f'<rect x="{x - 10 * k:.0f}" y="{y - 10 * k:.0f}" width="{20 * k:.0f}" height="{20 * k:.0f}" fill="#d9dde3"/>'
            f'<rect x="{x - 46 * k:.0f}" y="{y - 7 * k:.0f}" width="{30 * k:.0f}" height="{14 * k:.0f}" fill="{BLUE}"/>'
            f'<rect x="{x + 16 * k:.0f}" y="{y - 7 * k:.0f}" width="{30 * k:.0f}" height="{14 * k:.0f}" fill="{BLUE}"/>')


def world(o, c):
    s = S(o, c, first=True)
    tag_n(s); eng.subs(s, o, c)
    cue(o + 0.2, "swell_1", -26)
    # the whole world's fabs pour chips into one funnel... not enough
    globe = g(s, '<circle cx="540" cy="700" r="200" fill="#0f1c24" stroke="#2f5266" stroke-width="5"/>'
                 '<path d="M 350 640 Q 540 600 730 640 M 340 740 Q 540 780 740 740 M 540 500 Q 440 700 540 900 M 540 500 Q 640 700 540 900" stroke="#2f5266" stroke-width="3" fill="none"/>', "gl")
    s.fade(globe, o + 0.05, 0.5)
    fabs = []
    for k, (x, y) in enumerate(((330, 560), (750, 560), (300, 800), (780, 800), (540, 470))):
        f = g(s, fab_svg(x, y, 120, 80), "fb"); s.pop(f, o + 0.3 + 0.12 * k, 0.35, 0.5); fabs.append(f)
    big = g(s, chip_svg(540, 1050, 70), "cb"); s.pop(big, o + 1.2, 0.45, 0.4)
    ne = s.pill(540, 1190, L("STILL NOT ENOUGH", "ยังไม่พอ"), RED, "#fff", 40); s.pop(ne, o + 1.8, 0.4, 0.5)
    cue(o + 1.8, "whoosh-short_2", -28)
    tR = K("reveal")
    for i in fabs + [globe, big, ne]: out(i, tR - 0.1)
    fab = g(s, fab_svg(540, 1020, 620, 300), "fa"); s.fade(fab, tR, 0.5, y=30)
    ti = s.label(540, 560, "TERAFAB", 120, GOLD, 0, 800, 0.06); s.pop(ti, tR + 0.1, 0.5, 0.5)
    cue(tR, "swell_2", -24)
    tW = K("who")
    who = s.label(540, 650, "TESLA  ·  SPACEX  ·  xAI", 40, WHITE, 0, 800, 0.1); s.fade(who, tW + 0.2, 0.4)
    mo = s.pill(540, 1110, L("ANNOUNCED MARCH 2026", "ประกาศ มี.ค. 2026"), "#26302b", "#e6e9ee", 34, 0, False); s.pop(mo, tW + 0.9, 0.4, 0.6)


def goal(o, c):
    s = S(o, c)
    tag_n(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_1", -26)
    tw = s.label(540, 740, "1 TW", 220, WHITE, 0, 800, 0.0); s.pop(tw, o + 0.2, 0.5, 0.5)
    lb = s.label(540, 830, L("OF COMPUTE · EVERY YEAR", "พลังประมวลผล · ทุกปี"), 42, GOLD, 0, 800, 0.1); s.fade(lb, o + 0.6, 0.4)
    tY = K("why")
    out(tw, tY - 0.1); out(lb, tY - 0.1)
    q = s.label(540, 540, L("WHY BUILD HIS OWN?", "ทำไมต้องสร้างเอง?"), 56, WHITE, 0, 800, 0.03); s.fade(q, tY, 0.4)
    tT = K("tsmc")
    for k, (x, name) in enumerate(((300, "TSMC"), (780, "SAMSUNG"))):
        f = g(s, fab_svg(x, 920, 300, 200, "#26303a", "#8a96a3"), "fb"); s.fade(f, tT + 0.1 * k, 0.4, y=20)
        n = s.label(x, 980, name, 38, LBL, 0, 800, 0.1); s.fade(n, tT + 0.2 + 0.1 * k, 0.4)
        bar = g(s, f'<rect x="{x - 130}" y="1030" width="260" height="22" rx="11" fill="#1d242b"/>'
                   f'<rect id="@ID@b" x="{x - 130}" y="1030" width="40" height="22" rx="11" fill="{RED}"/>', "br")
        s.fade(bar, tT + 0.4, 0.3)
    slow = s.pill(540, 1150, L("CAN'T KEEP UP", "ผลิตไม่ทัน"), RED, "#fff", 40); s.pop(slow, tT + 1.2, 0.4, 0.5)
    cue(tT + 1.2, "whoosh-short_3", -28)


def two(o, c):
    s = S(o, c)
    tag_n(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_2", -26)
    ch = g(s, chip_svg(540, 560, 80), "ch"); s.pop(ch, o + 0.1, 0.45, 0.4)
    hd = s.label(540, 730, L("TWO KINDS OF CHIPS", "ชิปสองแบบ"), 48, WHITE, 0, 800, 0.05); s.fade(hd, o + 0.3, 0.4)
    tC = K("car")
    a = s.path("M 500 760 C 420 820 300 840 280 900", GREY, 6, drawn=True, style="opacity:0"); s.fade(a, tC - 0.05, 0.3); s.draw(a, tC, 0.5)
    car = g(s, '<rect x="170" y="980" width="220" height="70" rx="24" fill="#3a4654"/><path d="M 210 980 L 240 930 H 330 L 360 980 Z" fill="#4b5968"/>'
               '<circle cx="220" cy="1055" r="22" fill="#111" stroke="#8a96a3" stroke-width="5"/><circle cx="340" cy="1055" r="22" fill="#111" stroke="#8a96a3" stroke-width="5"/>', "cr")
    s.pop(car, tC + 0.3, 0.4, 0.5)
    rb = person(s, 330, 1150, 1.4, LBL, tC + 0.5)
    l1 = s.label(280, 1230, L("CARS + ROBOTS", "รถ + หุ่นยนต์"), 34, LBL, 0, 800, 0.08); s.fade(l1, tC + 0.6, 0.4)
    tS = K("space")
    b = s.path("M 580 760 C 660 820 780 840 800 900", GOLD, 6, drawn=True, style="opacity:0"); s.fade(b, tS - 0.05, 0.3); s.draw(b, tS, 0.5)
    sh = g(s, f'<path d="M 800 930 L 900 965 V 1050 Q 900 1130 800 1170 Q 700 1130 700 1050 V 965 Z" fill="#1a2430" stroke="{GOLD}" stroke-width="6"/>' + sat_svg(800, 1050, 1.3), "sh")
    s.pop(sh, tS + 0.3, 0.45, 0.5)
    l2 = s.label(800, 1230, L("SPACE-TOUGH", "ทนอวกาศ"), 34, GOLD, 0, 800, 0.08); s.fade(l2, tS + 0.6, 0.4)
    cue(tS + 0.3, "whoosh-short_1", -28)


def orbit(o, c):
    s = S(o, c)
    tag_n(s); eng.subs(s, o, c)
    cue(o, "swell_2", -26)
    tw = s.pill(540, 470, L("THE TWIST", "จุดพลิก"), GOLD, "#111", 44); s.pop(tw, o + 0.1, 0.4, 0.5)
    earth = g(s, '<path d="M 90 1250 Q 120 1010 540 980 Q 960 1010 990 1250 Z" fill="#0f2a3a"/>'
                 '<path d="M 90 1250 Q 120 1010 540 980 Q 960 1010 990 1250" fill="none" stroke="#3f7890" stroke-width="6"/>', "ea")
    s.fade(earth, o + 0.2, 0.6, y=40)
    orb = s.path("M 40 1040 Q 540 760 1040 1040", BLUE, 4, style="stroke-dasharray:14 12;opacity:0;"); s.fade(orb, o + 0.5, 0.5)
    sats = []
    for k, (x, y) in enumerate(((180, 968), (400, 878), (680, 878), (900, 968))):
        st = g(s, sat_svg(x, y), "sa"); s.pop(st, o + 0.8 + 0.15 * k, 0.35, 0.5); sats.append(st)
        tl(f'tl.fromTo("#{st}", {{y: 0}}, {{y: -10, duration: 1.2, ease: "sine.inOut", repeat: {int((c - o) / 1.2)}, yoyo: true, immediateRender: false}}, {o + 1.4:.3f});')
    tP = K("pct")
    out(tw, tP - 0.1)
    n = s.label(540, 650, "≈80%", 170, WHITE, 0, 800, 0.0); s.pop(n, tP + 0.1, 0.5, 0.5)
    lb = s.label(540, 730, L("OF THE COMPUTE → ORBIT", "ของพลังประมวลผล → วงโคจร"), 40, BLUE, 0, 800, 0.08); s.fade(lb, tP + 0.5, 0.4)
    ai = s.pill(540, 1120, L("AI ON SATELLITES", "AI บนดาวเทียม"), "#1a2430", "#e6e9ee", 36, 0, False); s.pop(ai, tP + 1.4, 0.4, 0.6)
    cue(tP + 0.1, "whoosh-short_2", -28)


def cost(o, c):
    s = S(o, c)
    tag_n(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_1", -26)
    hd = s.label(540, 470, L("THE PRICE", "ราคา"), 60, WHITE, 0, 800, 0.05); s.fade(hd, o + 0.1, 0.4)
    base = s.path("M 160 1200 L 920 1200", "#3a434c", 4, style="opacity:0"); s.fade(base, o + 0.2, 0.3)
    t2 = K("p20")
    b1 = g(s, f'<rect x="250" y="1080" width="180" height="120" rx="10" fill="{GOLD}"/>', "b1")
    s.fade(b1, t2, 0.5, y=40)
    v1 = s.label(340, 1050, "$20-25B", 46, GOLD, 0, 800, 0.02); s.fade(v1, t2 + 0.3, 0.4)
    l1 = s.label(340, 1250, L("AT LAUNCH", "ตอนประกาศ"), 30, LBL, 0, 800, 0.1); s.fade(l1, t2 + 0.3, 0.4)
    t9 = K("p119")
    b2 = g(s, f'<rect x="650" y="630" width="180" height="570" rx="10" fill="{RED}"/>', "b2")
    s.fade(b2, t9, 0.6, y=120)
    v2 = s.label(740, 600, "$119B", 56, RED, 0, 800, 0.02); s.pop(v2, t9 + 0.4, 0.4, 0.5)
    l2 = s.label(740, 1250, L("MAY FILING: UP TO", "เอกสาร พ.ค.: สูงสุด"), 30, LBL, 0, 800, 0.08); s.fade(l2, t9 + 0.4, 0.4)
    cue(t9, "swell_1", -24)


def doubt(o, c):
    s = S(o, c)
    tag_n(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_3", -26)
    sat = g(s, sat_svg(540, 520, 2.6), "sa"); s.fade(sat, o + 0.1, 0.5)
    st = g(s, f'<g transform="rotate(-12 540 720)"><rect x="250" y="660" width="580" height="120" rx="14" fill="none" stroke="{RED}" stroke-width="10"/>'
              f'<text x="540" y="745" text-anchor="middle" font-family="{"Kanit" if TH() else "Montserrat"}" font-weight="800" font-size="{64 if TH() else 70}" fill="{RED}" letter-spacing="0.08em">{L("UNPROVEN", "ยังไม่พิสูจน์")}</text></g>', "stp")
    s.pop(st, o + 0.6, 0.35, 1.6); cue(o + 0.6, "land_1", -22)
    tE = K("early")
    lb = s.label(540, 1000, L("PROGRESS", "ความคืบหน้า"), 34, LBL, 0, 800, 0.12); s.fade(lb, tE, 0.4)
    pb = g(s, f'<rect x="190" y="1040" width="700" height="34" rx="17" fill="#1d242b"/><rect x="190" y="1040" width="60" height="34" rx="17" fill="{GOLD}"/>', "pb")
    s.fade(pb, tE + 0.1, 0.4)
    ea = s.pill(540, 1160, L("VERY EARLY STAGES", "ช่วงเริ่มต้นมาก"), "#26302b", "#e6e9ee", 38, 0, False); s.pop(ea, tE + 0.6, 0.4, 0.6)


def lesson(o, c):
    s = S(o, c)
    tag_n(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_1", -26)
    hd = s.label(540, 470, L("WHERE TRADERS GO WRONG", "จุดที่เทรดเดอร์พลาด"), 52, WHITE, 0, 800, 0.03); s.fade(hd, o + 0.1, 0.4)
    tH = K("head")
    np = g(s, '<rect x="200" y="560" width="680" height="380" rx="16" fill="#e9e4d8"/>'
              '<rect x="240" y="740" width="600" height="14" rx="7" fill="#b9b3a6"/><rect x="240" y="780" width="520" height="14" rx="7" fill="#b9b3a6"/>'
              '<rect x="240" y="820" width="560" height="14" rx="7" fill="#b9b3a6"/><rect x="240" y="860" width="420" height="14" rx="7" fill="#b9b3a6"/>', "np")
    s.fade(np, tH, 0.4, y=30)
    hl = s.label(540, 680, L("MEGA CHIP PLAN!", "แผนชิปยักษ์!"), 64, "#111", 0, 800, 0.02); s.fade(hl, tH + 0.1, 0.4)
    buy = s.pill(540, 1040, L("BUY! BUY! BUY!", "ซื้อ! ซื้อ! ซื้อ!"), GREEN, "#111", 42); s.pop(buy, tH + 0.6, 0.35, 0.5)
    cue(tH + 0.6, "pop_2", -24)
    tP = K("plan")
    for i in (np, hl, buy): out(i, tP - 0.1)
    p1 = s.label(250, 820, L("PLAN", "แผน"), 80, LBL, 0, 800, 0.04); s.fade(p1, tP, 0.4)
    ne = s.label(460, 820, "≠", 110, RED, 0, 800, 0); s.pop(ne, tP + 0.3, 0.4, 0.5)
    p2 = s.label(750, 820, L("PRODUCT", "สินค้า"), 76, GOLD, 0, 800, 0.04); s.fade(p2, tP + 0.5, 0.4)
    tC = K("cta")
    for i in (hd, p1, ne, p2): out(i, tC - 0.1)
    sd = s.pill(300, 700, L("SAID", "สิ่งที่พูด"), "#26302b", "#9aa3ad", 48, 0, False); s.pop(sd, tC, 0.4, 0.6)
    bt = s.pill(780, 700, L("BUILT", "สร้างเสร็จจริง"), GOLD, "#111", 48); s.pop(bt, tC + 0.6, 0.4, 0.6)
    fa = g(s, fab_svg(780, 1080, 300, 220), "fa"); s.fade(fa, tC + 0.8, 0.4, y=20)
    ok = g(s, check_svg(900, 870, 34), "ok"); s.pop(ok, tC + 1.1, 0.35, 0.5)
    x = g(s, '<path d="M 240 900 L 360 1020 M 360 900 L 240 1020" stroke="#4a525b" stroke-width="18" stroke-linecap="round"/>', "x"); s.fade(x, tC + 0.4, 0.4)
    cue(tC + 1.1, "click-confirm_1", -22)


def build():
    k = lambda m: K(m) - 0.1
    world(0, k("goal"))
    goal(k("goal"), k("two"))
    two(k("two"), k("orbit"))
    orbit(k("orbit"), k("cost"))
    cost(k("cost"), k("doubt"))
    doubt(k("doubt"), k("wrong"))
    lesson(k("wrong"), k("order"))
    outro(k("order"))
