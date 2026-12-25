"""OTM 'advice from a worm', landscape 16:9 (1920x1080) re-layout of scenes_worm.py (same marks, same voice)."""
import os, sys
from scenes_worm import *            # worm/lion/chicken/star/check drawings, g, bubble, colours, eng helpers
sys.path.insert(0, f"{REPO}/otm-grid/work")
from gwide import subs_w, floor_w, outro_w


def tag_w(s):
    i = s.label(90, 70, L("OTM  ·  MINDSET", "OTM  ·  ข้อคิด"), 26, GOLD, 0, 700, 0.2, "start"); s.fade(i, s.o + 0.1, 0.4)


def ground_w(o, c):
    s = S(o, c, first=True)
    tag_w(s); subs_w(s, o, c)
    hd = s.label(960, 200, L("WHO ARE YOU LISTENING TO?", "คุณฟังใครอยู่?"), 66, WHITE, 0, 800, 0.03); s.fade(hd, o + 0.1, 0.4)
    gr = g(s, f'<rect x="120" y="640" width="1680" height="290" rx="26" fill="{SOIL}"/>'
              f'<path d="M 120 640 L 1800 640" stroke="#3f6b3a" stroke-width="12" stroke-linecap="round"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SOILE}" opacity="0.5"/>' for x, y, r in ((260, 720, 9), (1640, 760, 11), (520, 880, 8), (1380, 890, 10), (1740, 850, 7), (760, 700, 6))), "gr")
    s.fade(gr, o + 0.05, 0.5)
    w = g(s, worm_svg(960, 790, 2.6), "wm"); s.fade(w, o + 0.3, 0.5, y=20)
    tl(f'tl.fromTo("#{w}", {{x: 0}}, {{x: 22, duration: 1.4, ease: "sine.inOut", repeat: {int((c - o) / 1.4)}, yoyo: true, immediateRender: false}}, {o + 0.8:.3f});')
    cue(o + 0.2, "swell_1", -26)
    tL = K("lion"); out(hd, tL - 0.1)
    li = g(s, lion_svg(420, 510, 1.6), "li"); s.pop(li, tL, 0.45, 0.5)
    b1, t1 = bubble(s, 960, 330, L("LION? TOTALLY SAFE", "สิงโต? ปลอดภัย"), tL + 0.3, (960, 730), WHITE, "#111", 42)
    ok = g(s, check_svg(570, 560, 30), "ok"); s.pop(ok, tL + 0.7, 0.35, 0.5)
    cue(tL, "whoosh-short_2", -28)
    tC = K("chick")
    for i in (b1, t1): out(i, tC - 0.1)
    ch = g(s, chicken_svg(1520, 545, 2.0), "ch"); s.pop(ch, tC, 0.45, 0.5)
    b2, t2 = bubble(s, 960, 330, L("CHICKEN? RUN!", "ไก่? วิ่งเลย!"), tC + 0.3, (960, 730), RED, "#fff", 50)
    tl(f'tl.to("#{w}", {{x: -50, duration: 0.25, ease: "power2.out", repeat: 3, yoyo: true}}, {tC + 0.4:.3f});')
    cue(tC, "whoosh-short_3", -28)
    tW = K("worm")
    wl = s.label(960, 900, L("— THE WORM", "— ไส้เดือน"), 38, PINK, 0, 800, 0.1); s.fade(wl, tW + 0.1)
    tt = K("true")
    for i in (b2, t2, wl): out(i, tt - 0.1)
    tr = s.pill(960, 330, L("TRUE · FOR A WORM", "จริง · สำหรับไส้เดือน"), GOLD, "#111", 44); s.pop(tr, tt + 0.1, 0.4, 0.5)
    tw_ = K("world")
    out(tr, tw_ - 0.1)
    for i in (li, ok, ch): tl(f'tl.to("#{i}", {{opacity: 0.25, duration: 0.5}}, {tw_:.3f});')
    ring = s.path("M 360 700 A 600 230 0 1 1 1560 700 A 600 230 0 1 1 360 700", SOILE, 7, drawn=False, style="opacity:0")
    tl(f'tl.set("#{ring}", {{opacity: 1}}, {tw_:.3f});'); s.draw(ring, tw_, 0.9)
    lb = s.label(960, 430, L("ITS WHOLE WORLD", "โลกทั้งใบของมัน"), 44, WHITE, 0, 800, 0.1); s.fade(lb, tw_ + 0.5)
    cue(tw_, "swell_2", -26)


def voices_w(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    floor_w(s, o + 0.05)
    person(s, 960, 900, 6.0, GOLD, o + 0.15)
    cue(o, "whoosh-short_1", -26)
    hd = s.label(960, 200, L("PEOPLE DO IT TOO", "คนก็ทำแบบนี้"), 66, WHITE, 0, 800, 0.03); s.fade(hd, o + 0.2, 0.4)
    qs = []
    for key, (x, y), tail, en, th in (("q1", (520, 360), (840, 620), '"DON\'T START THAT BUSINESS"', '"อย่าไปเปิดร้านเลย"'),
                                       ("q2", (1420, 470), (1090, 660), '"TRADING IS JUST GAMBLING"', '"เทรดก็แค่การพนัน"'),
                                       ("q3", (540, 590), (850, 730), '"STAY WHERE IT\'S SAFE"', '"อยู่ตรงที่ปลอดภัยไว้"')):
        t = K(key)
        if key == "q1": out(hd, t - 0.1)
        b, tl_ = bubble(s, x, y, L(en, th), t, tail, "#2a332e", "#e6e9ee", 36)
        qs.append((b, tl_)); cue(t, "whoosh-short_3", -30)
    tf = K("from")
    for b, tl_ in qs:
        tl(f'tl.to("#{b}", {{opacity: 0.3, duration: 0.4}}, {tf:.3f});')
        if tl_: tl(f'tl.to("#{tl_}", {{opacity: 0.3, duration: 0.4}}, {tf:.3f});')
    span = max(1.2, K("look") - tf - 1.0)
    for k, (en, th) in enumerate((("THEIR LIFE", "ชีวิตเขา"), ("THEIR FEARS", "ความกลัวเขา"), ("THEIR RESULTS", "ผลลัพธ์เขา"))):
        chp = s.pill(560 + k * 400, 200, L(en, th), GOLD, "#111", 34); s.pop(chp, tf + 0.2 + span * k / 3, 0.35, 0.6)


def hole_w(s, x, y, r, k, t):
    h = g(s, f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SOIL}" stroke="{SOILE}" stroke-width="7"/>' + worm_svg(x, y + r * 0.15, k, "#9a7a70"), "ho")
    s.fade(h, t, 0.6, y=30)
    return h


def behind_w(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    cue(o, "whoosh-short_1", -26)
    adv = s.pill(960, 330, L("ADVICE", "คำแนะนำ"), WHITE, "#111", 60); s.pop(adv, o + 0.15, 0.4, 0.6)
    tl(f'tl.to("#{adv}", {{y: -150, duration: 0.6, ease: "power2.inOut"}}, {o + 1.1:.3f});')
    hole_w(s, 960, 590, 230, 1.5, o + 1.3)
    lb = s.label(960, 890, L("THE LIFE BEHIND IT", "ชีวิตที่อยู่ข้างหลัง"), 42, LBL, 0, 800, 0.1); s.fade(lb, o + 1.7)
    tw_ = K("want")
    q = s.label(1360, 680, "?", 260, GOLD, 0, 800, 0); s.pop(q, tw_ + 0.1, 0.5, 0.4)
    cue(tw_, "swell_2", -26)


def climb_w(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    cue(o, "whoosh-short_2", -26)
    h = hole_w(s, 420, 690, 150, 1.0, o + 0.1)
    ty = s.pill(420, 480, L("THANK YOU", "ขอบคุณนะ"), "#2a332e", "#e6e9ee", 36, 0, False); s.pop(ty, o + 0.6, 0.35, 0.6)
    steps = "M 820 900 " + " ".join(f"H {820 + 110 * (k + 1)} V {900 - 120 * (k + 1)}" for k in range(5))
    st = s.path(steps, GOLD, 7, drawn=True, style="opacity:0")
    tl(f'tl.set("#{st}", {{opacity: 1}}, {o + 1.0:.3f});'); s.draw(st, o + 1.0, 1.0)
    p = person(s, 1420, 300, 2.8, GOLD, o + 1.9)
    star = g(s, star_svg(1420, 150, 44), "st"); s.pop(star, o + 2.2, 0.4, 0.4)
    lb = s.label(1365, 165, L("THE LIFE YOU WANT", "ชีวิตที่คุณอยากได้"), 38, GOLD, 0, 800, 0.06, "end"); s.fade(lb, o + 2.4)
    tt = K("tip")
    for i in (h, ty, st, p, star, lb): out(i, tt - 0.1)
    cue(tt, "whoosh-short_1", -26)
    tip = s.pill(960, 170, L("TRADE TIP: BUY NOW!", "ทิปเทรด: ซื้อเลย!"), WHITE, "#111", 46); s.pop(tip, tt + 0.1, 0.4, 0.6)
    card = g(s, '<rect x="560" y="260" width="800" height="600" rx="28" fill="#121915" stroke="#44524a" stroke-width="3"/>'
                '<path d="M 610 800 L 1310 800" stroke="#34433a" stroke-width="2"/>', "cd")
    s.fade(card, tt + 0.5, 0.4, y=20)
    cl = s.label(960, 330, L("THEIR ACCOUNT", "พอร์ตของเขา"), 38, LBL, 0, 800, 0.1); s.fade(cl, tt + 0.6)
    pts = [(620, 400), (710, 480), (790, 440), (880, 560), (970, 530), (1060, 650), (1150, 620), (1290, 760)]
    ln = s.path("M " + " L ".join(f"{x} {y}" for x, y in pts), RED, 8, drawn=False, style="opacity:0")
    tl(f'tl.set("#{ln}", {{opacity: 1}}, {tt + 0.9:.3f});'); s.draw(ln, tt + 0.9, 1.0)
    ck = s.pill(1620, 560, L("CHECK FIRST", "ดูก่อน"), GOLD, "#111", 44); s.pop(ck, tt + 1.8, 0.4, 0.5)


def choose_w(o, c):
    s = S(o, c)
    tag_w(s); subs_w(s, o, c)
    floor_w(s, o)
    person(s, 960, 900, 3.6, GOLD, o + 0.05)
    l = s.path("M 960 790 C 820 620 520 480 440 400", GREY, 8, style="stroke-dasharray:16 14;opacity:0;"); s.fade(l, o + 0.3, 0.5)
    r = s.path("M 960 790 C 1100 620 1400 480 1480 400", GOLD, 9, drawn=True, style="opacity:0"); s.fade(r, o + 0.3, 0.5)
    a = g(s, worm_svg(440, 260, 1.1, "#9a7a70"), "wa"); s.fade(a, o + 0.6, 0.4)
    al = s.pill(440, 340, L("THE WORM", "ไส้เดือน"), "#26302b", "#c9ced6", 42, 0, False); s.pop(al, o + 0.6, 0.4, 0.5)
    b = g(s, star_svg(1480, 250, 40), "st"); s.fade(b, o + 1.0, 0.4)
    bl = s.pill(1480, 340, L("YOUR LIFE", "ชีวิตของคุณ"), GOLD, "#111", 42); s.pop(bl, o + 1.0, 0.4, 0.5)
    cue(o, "whoosh-short_1", -26)


def build():
    k = lambda m: K(m) - 0.1
    ground_w(0, k("people"))
    voices_w(k("people"), k("look"))
    behind_w(k("look"), k("cta"))
    climb_w(k("cta"), k("choose"))
    choose_w(k("choose"), k("order"))
    outro_w(k("order"))
