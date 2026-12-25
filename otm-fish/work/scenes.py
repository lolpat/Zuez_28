"""OTM 'advice from a fish' (no voice: on-screen text + soft bed). Portrait 1080x1920 design space, MSNR v2 engine."""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-grid/work")
from geng import *          # S, tl, cue, K, L, TH, colours, out, pulse, outro, person, floor, eng

WATER, WAVE, SKY = "#0b1a22", "#3f7890", "#9fb4c4"


def fish_svg(x, y, k, col, eye="#0b0b0b"):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{46 * k:.1f}" ry="{24 * k:.1f}" fill="{col}"/>'
            f'<path d="M {x + 40 * k:.1f} {y:.1f} L {x + 74 * k:.1f} {y - 22 * k:.1f} L {x + 74 * k:.1f} {y + 22 * k:.1f} Z" fill="{col}"/>'
            f'<path d="M {x - 6 * k:.1f} {y - 22 * k:.1f} Q {x + 8 * k:.1f} {y - 40 * k:.1f} {x + 22 * k:.1f} {y - 20 * k:.1f} Z" fill="{col}"/>'
            f'<circle cx="{x - 26 * k:.1f}" cy="{y - 6 * k:.1f}" r="{5 * k:.1f}" fill="{eye}"/>')


def bird_svg(x, y, k, col):
    return (f'<path d="M {x - 50 * k:.1f} {y:.1f} Q {x - 25 * k:.1f} {y - 34 * k:.1f} {x:.1f} {y:.1f} Q {x + 25 * k:.1f} {y - 34 * k:.1f} {x + 50 * k:.1f} {y:.1f}" '
            f'fill="none" stroke="{col}" stroke-width="{7 * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def g(s, inner, p="g"):
    return s.raw(f'<g id="@ID@" style="opacity:0">{inner}</g>', p)


def bubble(s, x, y, text, t, tail=None, fill=WHITE, tcol="#111", size=34):
    """a speech pill; tail = (tx, ty) point it talks from"""
    tl_ = ""
    if tail:
        tx, ty = tail
        tl_ = g(s, f'<path d="M {x - 22} {y + 20} L {tx} {ty} L {x + 22} {y + 20} Z" fill="{fill}"/>', "bt")
        s.fade(tl_, t, 0.3)
    p = s.pill(x, y, text, fill, tcol, size, 0, False); s.pop(p, t, 0.35, 0.6)
    return p, tl_


def tag(s):
    return s.label(540, 322, L("OTM  ·  MINDSET", "OTM  ·  ข้อคิด"), 26, GOLD, 1, 700, 0.2)


def sea(o, c):
    s = S(o, c, first=True)
    tag(s); eng.subs(s, o, c)
    hd = s.label(540, 470, L("WHO ARE YOU LISTENING TO?", "คุณฟังใครอยู่?"), 56, WHITE, 0, 800, 0.03); s.fade(hd, o + 0.1, 0.4)
    wave = " ".join(f"{'M' if i == 0 else 'L'} {x} {900 + (14 if i % 2 else -14)}" for i, x in enumerate(range(60, 1041, 60)))
    w = g(s, f'<rect x="60" y="900" width="960" height="360" rx="24" fill="{WATER}"/>'
             f'<path d="{wave}" fill="none" stroke="{WAVE}" stroke-width="5" stroke-linejoin="round"/>', "w")
    s.fade(w, o + 0.05, 0.5)
    f = g(s, fish_svg(540, 1080, 2.3, GOLD), "f")
    s.fade(f, o + 0.3, 0.5, y=20)
    tl(f'tl.fromTo("#{f}", {{y: 0}}, {{y: -16, duration: 1.2, ease: "sine.inOut", repeat: {int((c - o) / 1.2)}, yoyo: true, immediateRender: false}}, {o + 0.8:.3f});')
    for k, (bx, by) in enumerate(((430, 1010), (460, 1060), (410, 1110))):
        b = s.raw(f'<circle id="@ID@" cx="{bx}" cy="{by}" r="{7 + k * 2}" fill="none" stroke="{WAVE}" stroke-width="3" style="opacity:0"/>', "bb")
        tl(f'tl.fromTo("#{b}", {{opacity: 0.9, y: 0}}, {{opacity: 0, y: -150, duration: 2.2, ease: "none", repeat: {int((c - o) / 2.6)}, repeatDelay: 0.4, immediateRender: false}}, {o + 0.6 + k * 0.7:.3f});')
    cue(o + 0.2, "swell_1", -26)
    # fish: "never leave the water"
    tf = K("fish"); out(hd, tf - 0.1)
    b1 = s.pill(540, 700, L("NEVER LEAVE THE WATER", "อย่าออกจากน้ำ"), WHITE, "#111", 34, 0, False); s.pop(b1, tf, 0.35, 0.6)
    b2, t1 = bubble(s, 540, 780, L("UP THERE YOU CAN'T BREATHE", "ข้างบนหายใจไม่ได้"), tf + 0.6, (500, 1020), WHITE, "#111", 28)
    # bird arrives
    tb = K("bird")
    bd = g(s, bird_svg(800, 560, 1.8, SKY), "bd")
    tl(f'tl.fromTo("#{bd}", {{opacity: 0, x: 320, y: -40}}, {{opacity: 1, x: 0, y: 0, duration: 0.9, ease: "power2.out", immediateRender: false}}, {tb:.3f});')
    tl(f'tl.to("#{bd}", {{y: -14, duration: 0.6, ease: "sine.inOut", repeat: 7, yoyo: true}}, {tb + 0.9:.3f});')
    cue(tb, "whoosh-short_2", -26)
    # true... for a fish
    tt = K("true")
    for i in (b1, t1, b2): out(i, tt - 0.1)
    tr = s.pill(540, 760, L("TRUE · FOR A FISH", "จริง · สำหรับปลา"), GOLD, "#111", 36); s.pop(tr, tt + 0.1, 0.4, 0.5)
    # it only knows one world: the sea becomes a bowl
    tw_ = K("world")
    out(tr, tw_ - 0.1)
    ring = s.path("M 540 650 A 330 330 0 1 1 539.9 650", WAVE, 6, drawn=False, style="opacity:0")
    tl(f'tl.set("#{ring}", {{opacity: 1}}, {tw_:.3f});'); s.draw(ring, tw_, 0.9)
    wl = s.label(540, 600, L("ITS WHOLE WORLD", "โลกทั้งใบของมัน"), 36, WHITE, 0, 800, 0.1); s.fade(wl, tw_ + 0.5)
    tl(f'tl.to("#{bd}", {{x: 420, y: -260, opacity: 0, duration: 1.2, ease: "power2.in"}}, {tw_ + 0.4:.3f});')
    cue(tw_, "swell_2", -26)


def voices(o, c):
    s = S(o, c)
    tag(s); eng.subs(s, o, c)
    floor(s, o + 0.05)
    p = person(s, 540, 1170, 5.0, GOLD, o + 0.15)
    cue(o, "whoosh-short_1", -26)
    hd = s.label(540, 460, L("PEOPLE DO IT TOO", "คนก็ทำแบบนี้"), 56, WHITE, 0, 800, 0.03); s.fade(hd, o + 0.2, 0.4)
    qs = []
    for key, (x, y), tx, en, th in (("q1", (330, 600), 470, '"DON\'T START THAT BUSINESS"', '"อย่าไปเปิดร้านเลย"'),
                                     ("q2", (750, 720), 590, '"TRADING IS JUST GAMBLING"', '"เทรดก็แค่การพนัน"'),
                                     ("q3", (330, 840), 480, '"STAY WHERE IT\'S SAFE"', '"อยู่ตรงที่ปลอดภัยไว้"')):
        t = K(key)
        if key == "q1": out(hd, t - 0.1)
        b, tail = bubble(s, x, y, L(en, th), t, (tx, y + 70), "#2a332e", "#e6e9ee", 30)
        qs.append((b, tail)); cue(t, "whoosh-short_3", -30)
    tf = K("from")
    for b, tail in qs:
        tl(f'tl.to("#{b}", {{opacity: 0.3, duration: 0.4}}, {tf:.3f});')
        if tail: tl(f'tl.to("#{tail}", {{opacity: 0.3, duration: 0.4}}, {tf:.3f});')
    labs = (("THEIR LIFE", "ชีวิตเขา"), ("THEIR FEARS", "ความกลัวเขา"), ("THEIR RESULTS", "ผลลัพธ์เขา"))
    span = max(1.2, K("look") - tf - 1.0)
    for k, (en, th) in enumerate(labs):
        ch = s.pill(220 + k * 320, 450, L(en, th), GOLD, "#111", 28); s.pop(ch, tf + 0.2 + span * k / 3, 0.35, 0.6)


def behind(o, c):
    s = S(o, c)
    tag(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_1", -26)
    adv = s.pill(540, 560, L("ADVICE", "คำแนะนำ"), WHITE, "#111", 52); s.pop(adv, o + 0.15, 0.4, 0.6)
    tl(f'tl.to("#{adv}", {{y: -150, duration: 0.6, ease: "power2.inOut"}}, {o + 1.1:.3f});')
    bowl = g(s, f'<circle cx="540" cy="860" r="210" fill="{WATER}" stroke="{WAVE}" stroke-width="6"/>'
                f'<path d="M 350 790 Q 445 770 540 790 T 730 790" fill="none" stroke="{WAVE}" stroke-width="4"/>'
                + fish_svg(530, 900, 1.2, FIG), "bw")
    s.fade(bowl, o + 1.3, 0.6, y=30)
    lb = s.label(540, 1130, L("THE LIFE BEHIND IT", "ชีวิตที่อยู่ข้างหลัง"), 36, LBL, 0, 800, 0.1); s.fade(lb, o + 1.7)
    tw_ = K("want")
    q = s.label(880, 880, "?", 220, GOLD, 0, 800, 0); s.pop(q, tw_ + 0.1, 0.5, 0.4)
    cue(tw_, "swell_2", -26)


def fly(o, c):
    s = S(o, c)
    tag(s); eng.subs(s, o, c)
    cue(o, "whoosh-short_2", -26)
    bowl = g(s, f'<circle cx="250" cy="1020" r="120" fill="{WATER}" stroke="{WAVE}" stroke-width="5"/>' + fish_svg(245, 1040, 0.8, FIG), "bw")
    s.fade(bowl, o + 0.1, 0.4)
    ty = s.pill(250, 850, L("THANK YOU", "ขอบคุณนะ"), "#2a332e", "#e6e9ee", 30, 0, False); s.pop(ty, o + 0.6, 0.35, 0.6)
    path = s.path("M 640 1160 C 700 980 820 820 860 520", GOLD, 6, drawn=True, style="opacity:0;stroke-dasharray:14 12")
    tl(f'tl.set("#{path}", {{opacity: 1}}, {o + 1.1:.3f});'); s.draw(path, o + 1.1, 1.2)
    bd = g(s, bird_svg(860, 520, 2.2, GOLD), "bd")
    tl(f'tl.fromTo("#{bd}", {{opacity: 0, x: -220, y: 640, scale: 0.6}}, {{opacity: 1, x: 0, y: 0, scale: 1, duration: 1.3, ease: "power2.out", immediateRender: false, transformOrigin: "50% 50%"}}, {o + 1.1:.3f});')
    tl(f'tl.to("#{bd}", {{y: -16, duration: 0.6, ease: "sine.inOut", repeat: 5, yoyo: true}}, {o + 2.4:.3f});')
    lb = s.label(860, 430, L("LEARN FROM THE ONE WHO FLIES", "เรียนจากคนที่บินได้"), 30, GOLD, 0, 800, 0.06, "end")
    s.fade(lb, o + 1.9)
    # tip: look at their account first
    tt = K("tip")
    for i in (bowl, ty, path, bd, lb): out(i, tt - 0.1)
    cue(tt, "whoosh-short_1", -26)
    tip = s.pill(540, 470, L("TRADE TIP: BUY NOW!", "ทิปเทรด: ซื้อเลย!"), WHITE, "#111", 40); s.pop(tip, tt + 0.1, 0.4, 0.6)
    card = g(s, '<rect x="240" y="580" width="600" height="420" rx="26" fill="#121915" stroke="#44524a" stroke-width="3"/>'
                '<path d="M 280 940 L 820 940" stroke="#34433a" stroke-width="2"/>', "cd")
    s.fade(card, tt + 0.5, 0.4, y=20)
    cl = s.label(540, 640, L("THEIR ACCOUNT", "พอร์ตของเขา"), 32, LBL, 0, 800, 0.1); s.fade(cl, tt + 0.6)
    pts = [(290, 700), (360, 760), (420, 730), (490, 820), (560, 800), (630, 880), (700, 860), (790, 930)]
    d = "M " + " L ".join(f"{x} {y}" for x, y in pts)
    ln = s.path(d, RED, 7, drawn=False, style="opacity:0")
    tl(f'tl.set("#{ln}", {{opacity: 1}}, {tt + 0.9:.3f});'); s.draw(ln, tt + 0.9, 1.0)
    ck = s.pill(540, 1070, L("CHECK FIRST", "ดูก่อน"), GOLD, "#111", 36); s.pop(ck, tt + 1.8, 0.4, 0.5)


def choose(o, c):
    s = S(o, c)
    tag(s); eng.subs(s, o, c)
    floor(s, o)
    person(s, 540, 1170, 3.0, GOLD, o + 0.05)
    l = s.path("M 540 1080 C 440 930 260 800 230 640", GREY, 7, style="stroke-dasharray:16 14;opacity:0;"); s.fade(l, o + 0.3, 0.5)
    r = s.path("M 540 1080 C 640 930 820 800 850 640", GOLD, 8, drawn=True, style="opacity:0"); s.fade(r, o + 0.3, 0.5)
    a = g(s, fish_svg(230, 520, 1.1, FIG), "fa"); s.fade(a, o + 0.6, 0.4)
    al = s.pill(230, 600, L("THE FISH", "ปลา"), "#26302b", "#c9ced6", 36, 0, False); s.pop(al, o + 0.6, 0.4, 0.5)
    b = g(s, bird_svg(850, 520, 1.5, GOLD), "bb"); s.fade(b, o + 1.0, 0.4)
    bl = s.pill(850, 600, L("THE BIRD", "นก"), GOLD, "#111", 36); s.pop(bl, o + 1.0, 0.4, 0.5)
    cue(o, "whoosh-short_1", -26)


def build():
    k = lambda m: K(m) - 0.1
    sea(0, k("people"))
    voices(k("people"), k("look"))
    behind(k("look"), k("cta"))
    fly(k("cta"), k("choose"))
    choose(k("choose"), k("order"))
    outro(k("order"))
