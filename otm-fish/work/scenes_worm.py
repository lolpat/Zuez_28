"""OTM 'advice from a worm' (no voice). Same engine and later scenes as scenes.py; the opening is the worm's warning
about the lion and the chicken (a saying the owner's reference quoted), told in our own words and drawings."""
from scenes import *          # helpers, voices(), tag, bubble, g, colours

SOIL, SOILE, PINK = "#1c140d", "#5a4330", "#e39a86"


def worm_svg(x, y, k, col=PINK):
    d = f"M {x - 60 * k:.1f} {y:.1f} Q {x - 40 * k:.1f} {y - 22 * k:.1f} {x - 20 * k:.1f} {y:.1f} T {x + 20 * k:.1f} {y:.1f} T {x + 56 * k:.1f} {y - 6 * k:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{16 * k:.1f}" stroke-linecap="round"/>'
            f'<circle cx="{x + 52 * k:.1f}" cy="{y - 10 * k:.1f}" r="{3.2 * k:.1f}" fill="#111"/>')


def lion_svg(x, y, k):
    mane = "".join(f'<circle cx="{x + 44 * k * __import__("math").cos(a / 10 * 6.283):.1f}" cy="{y + 44 * k * __import__("math").sin(a / 10 * 6.283):.1f}" r="{18 * k:.1f}" fill="#b9782f"/>' for a in range(10))
    return (mane + f'<circle cx="{x}" cy="{y}" r="{42 * k:.1f}" fill="#e8b85a"/>'
            f'<circle cx="{x - 14 * k:.1f}" cy="{y - 8 * k:.1f}" r="{4 * k:.1f}" fill="#111"/><circle cx="{x + 14 * k:.1f}" cy="{y - 8 * k:.1f}" r="{4 * k:.1f}" fill="#111"/>'
            f'<path d="M {x - 8 * k:.1f} {y + 10 * k:.1f} L {x + 8 * k:.1f} {y + 10 * k:.1f} L {x:.1f} {y + 18 * k:.1f} Z" fill="#6b3d1a"/>')


def chicken_svg(x, y, k):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{40 * k:.1f}" ry="{32 * k:.1f}" fill="#f1efe9"/>'
            f'<circle cx="{x - 34 * k:.1f}" cy="{y - 30 * k:.1f}" r="{20 * k:.1f}" fill="#f1efe9"/>'
            f'<path d="M {x - 44 * k:.1f} {y - 48 * k:.1f} q {6 * k:.1f} {-14 * k:.1f} {12 * k:.1f} 0 q {6 * k:.1f} {-14 * k:.1f} {12 * k:.1f} 0 Z" fill="#e0454f"/>'
            f'<path d="M {x - 54 * k:.1f} {y - 32 * k:.1f} L {x - 70 * k:.1f} {y - 26 * k:.1f} L {x - 54 * k:.1f} {y - 22 * k:.1f} Z" fill="#f0a640"/>'
            f'<circle cx="{x - 38 * k:.1f}" cy="{y - 34 * k:.1f}" r="{3.5 * k:.1f}" fill="#111"/>'
            f'<path d="M {x + 34 * k:.1f} {y - 14 * k:.1f} l {20 * k:.1f} {-16 * k:.1f} l {-2 * k:.1f} {24 * k:.1f} Z" fill="#e6e2d8"/>'
            f'<path d="M {x - 8 * k:.1f} {y + 30 * k:.1f} v {16 * k:.1f} M {x + 10 * k:.1f} {y + 30 * k:.1f} v {16 * k:.1f}" stroke="#f0a640" stroke-width="{4 * k:.1f}" stroke-linecap="round"/>')


def star_svg(x, y, r, col=GOLD):
    import math
    pts = " ".join(f"{x + (r if k % 2 == 0 else r * 0.45) * math.sin(k * math.pi / 5):.1f},{y - (r if k % 2 == 0 else r * 0.45) * math.cos(k * math.pi / 5):.1f}" for k in range(10))
    return f'<polygon points="{pts}" fill="{col}"/>'


def check_svg(x, y, r=26):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN}"/>'
            f'<path d="M {x - r * 0.45:.1f} {y:.1f} L {x - r * 0.1:.1f} {y + r * 0.35:.1f} L {x + r * 0.5:.1f} {y - r * 0.35:.1f}" fill="none" stroke="#111" stroke-width="{r * 0.22:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def ground(o, c):
    s = S(o, c, first=True)
    tag(s); eng.subs(s, o, c)
    hd = s.label(540, 470, L("WHO ARE YOU LISTENING TO?", "คุณฟังใครอยู่?"), 56, WHITE, 0, 800, 0.03); s.fade(hd, o + 0.1, 0.4)
    gr = g(s, f'<rect x="60" y="900" width="960" height="360" rx="24" fill="{SOIL}"/>'
              f'<path d="M 60 900 L 1020 900" stroke="#3f6b3a" stroke-width="10" stroke-linecap="round"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SOILE}" opacity="0.5"/>' for x, y, r in ((150, 980, 8), (880, 1010, 10), (300, 1180, 7), (760, 1190, 9), (980, 1110, 6))), "gr")
    s.fade(gr, o + 0.05, 0.5)
    w = g(s, worm_svg(540, 1080, 2.2), "wm"); s.fade(w, o + 0.3, 0.5, y=20)
    tl(f'tl.fromTo("#{w}", {{x: 0}}, {{x: 18, duration: 1.4, ease: "sine.inOut", repeat: {int((c - o) / 1.4)}, yoyo: true, immediateRender: false}}, {o + 0.8:.3f});')
    cue(o + 0.2, "swell_1", -26)
    # lion: "perfectly safe"
    tL = K("lion"); out(hd, tL - 0.1)
    li = g(s, lion_svg(260, 780, 1.3), "li"); s.pop(li, tL, 0.45, 0.5)
    b1, t1 = bubble(s, 560, 640, L("LION? TOTALLY SAFE", "สิงโต? ปลอดภัย"), tL + 0.3, (560, 1020))
    ok = g(s, check_svg(260, 885), "ok"); s.pop(ok, tL + 0.7, 0.35, 0.5)
    cue(tL, "whoosh-short_2", -28)
    # chicken: "run!"
    tC = K("chick")
    for i in (b1, t1): out(i, tC - 0.1)
    ch = g(s, chicken_svg(830, 810, 1.6), "ch"); s.pop(ch, tC, 0.45, 0.5)
    b2, t2 = bubble(s, 560, 640, L("CHICKEN? RUN!", "ไก่? วิ่งเลย!"), tC + 0.3, (560, 1020), RED, "#fff", 40)
    tl(f'tl.to("#{w}", {{x: -40, duration: 0.25, ease: "power2.out", repeat: 3, yoyo: true}}, {tC + 0.4:.3f});')
    cue(tC, "whoosh-short_3", -28)
    # says the worm
    tW = K("worm")
    wl = s.label(540, 1180, L("— THE WORM", "— ไส้เดือน"), 34, PINK, 0, 800, 0.1); s.fade(wl, tW + 0.1)
    # true... for a worm
    tt = K("true")
    for i in (b2, t2, wl): out(i, tt - 0.1)
    tr = s.pill(560, 640, L("TRUE · FOR A WORM", "จริง · สำหรับไส้เดือน"), GOLD, "#111", 36); s.pop(tr, tt + 0.1, 0.4, 0.5)
    tw_ = K("world")
    out(tr, tw_ - 0.1)
    for i in (li, ok, ch): tl(f'tl.to("#{i}", {{opacity: 0.25, duration: 0.5}}, {tw_:.3f});')
    ring = s.path("M 540 750 A 330 330 0 1 1 539.9 750", SOILE, 6, drawn=False, style="opacity:0")
    tl(f'tl.set("#{ring}", {{opacity: 1}}, {tw_:.3f});'); s.draw(ring, tw_, 0.9)
    lb = s.label(540, 700, L("ITS WHOLE WORLD", "โลกทั้งใบของมัน"), 36, WHITE, 0, 800, 0.1); s.fade(lb, tw_ + 0.5)
    cue(tw_, "swell_2", -26)


def hole(s, x, y, r, k, t):
    h = g(s, f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SOIL}" stroke="{SOILE}" stroke-width="6"/>' + worm_svg(x, y + r * 0.15, k, "#9a7a70"), "ho")
    s.fade(h, t, 0.6, y=30)
    return h


def behind(o, c):
    s = S(o, c)
    tag(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_1", -26)
    adv = s.pill(540, 560, L("ADVICE", "คำแนะนำ"), WHITE, "#111", 52); s.pop(adv, o + 0.15, 0.4, 0.6)
    tl(f'tl.to("#{adv}", {{y: -150, duration: 0.6, ease: "power2.inOut"}}, {o + 1.1:.3f});')
    hole(s, 540, 860, 210, 1.4, o + 1.3)
    lb = s.label(540, 1130, L("THE LIFE BEHIND IT", "ชีวิตที่อยู่ข้างหลัง"), 36, LBL, 0, 800, 0.1); s.fade(lb, o + 1.7)
    tw_ = K("want")
    q = s.label(880, 880, "?", 220, GOLD, 0, 800, 0); s.pop(q, tw_ + 0.1, 0.5, 0.4)
    cue(tw_, "swell_2", -26)


def climb(o, c):
    s = S(o, c)
    tag(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_2", -26)
    h = hole(s, 250, 1020, 120, 0.8, o + 0.1)
    ty = s.pill(250, 850, L("THANK YOU", "ขอบคุณนะ"), "#2a332e", "#e6e9ee", 30, 0, False); s.pop(ty, o + 0.6, 0.35, 0.6)
    steps = "M 520 1160 " + " ".join(f"H {520 + 70 * (k + 1)} V {1160 - 110 * (k + 1)}" for k in range(5))
    st = s.path(steps, GOLD, 6, drawn=True, style="opacity:0")
    tl(f'tl.set("#{st}", {{opacity: 1}}, {o + 1.0:.3f});'); s.draw(st, o + 1.0, 1.0)
    p = person(s, 870, 610, 2.4, GOLD, o + 1.9)
    star = g(s, star_svg(870, 450, 40), "st"); s.pop(star, o + 2.2, 0.4, 0.4)
    lb = s.label(870, 380, L("THE LIFE YOU WANT", "ชีวิตที่คุณอยากได้"), 32, GOLD, 0, 800, 0.06, "end"); s.fade(lb, o + 2.4)
    tt = K("tip")
    for i in (h, ty, st, p, star, lb): out(i, tt - 0.1)
    tip_card(s, tt)


def tip_card(s, tt):
    cue(tt, "whoosh-short_1", -26)
    tip = s.pill(540, 470, L("TRADE TIP: BUY NOW!", "ทิปเทรด: ซื้อเลย!"), WHITE, "#111", 40); s.pop(tip, tt + 0.1, 0.4, 0.6)
    card = g(s, '<rect x="240" y="580" width="600" height="420" rx="26" fill="#121915" stroke="#44524a" stroke-width="3"/>'
                '<path d="M 280 940 L 820 940" stroke="#34433a" stroke-width="2"/>', "cd")
    s.fade(card, tt + 0.5, 0.4, y=20)
    cl = s.label(540, 640, L("THEIR ACCOUNT", "พอร์ตของเขา"), 32, LBL, 0, 800, 0.1); s.fade(cl, tt + 0.6)
    pts = [(290, 700), (360, 760), (420, 730), (490, 820), (560, 800), (630, 880), (700, 860), (790, 930)]
    ln = s.path("M " + " L ".join(f"{x} {y}" for x, y in pts), RED, 7, drawn=False, style="opacity:0")
    tl(f'tl.set("#{ln}", {{opacity: 1}}, {tt + 0.9:.3f});'); s.draw(ln, tt + 0.9, 1.0)
    ck = s.pill(540, 1070, L("CHECK FIRST", "ดูก่อน"), GOLD, "#111", 36); s.pop(ck, tt + 1.8, 0.4, 0.5)


def choose(o, c):
    s = S(o, c)
    tag(s); eng.subs(s, o, c)
    floor(s, o)
    person(s, 540, 1170, 3.0, GOLD, o + 0.05)
    l = s.path("M 540 1080 C 440 930 260 800 230 640", GREY, 7, style="stroke-dasharray:16 14;opacity:0;"); s.fade(l, o + 0.3, 0.5)
    r = s.path("M 540 1080 C 640 930 820 800 850 640", GOLD, 8, drawn=True, style="opacity:0"); s.fade(r, o + 0.3, 0.5)
    a = g(s, worm_svg(230, 530, 0.9, "#9a7a70"), "wa"); s.fade(a, o + 0.6, 0.4)
    al = s.pill(230, 600, L("THE WORM", "ไส้เดือน"), "#26302b", "#c9ced6", 34, 0, False); s.pop(al, o + 0.6, 0.4, 0.5)
    b = g(s, star_svg(850, 530, 32), "st"); s.fade(b, o + 1.0, 0.4)
    bl = s.pill(850, 600, L("YOUR LIFE", "ชีวิตของคุณ"), GOLD, "#111", 34); s.pop(bl, o + 1.0, 0.4, 0.5)
    cue(o, "whoosh-short_1", -26)


def build():
    k = lambda m: K(m) - 0.1
    ground(0, k("people"))
    voices(k("people"), k("look"))
    behind(k("look"), k("cta"))
    climb(k("cta"), k("choose"))
    choose(k("choose"), k("order"))
    outro(k("order"))
