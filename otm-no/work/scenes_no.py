"""OTM 'Told no' (landscape 16:9, pure black-and-white: glowing white line icons on black over a faint dot grid).
Our own script and drawings, no logos (names as plain text only). Facts: Dyson 5,127 prototypes (Dyson);
Harry Potter turned down by several publishers before Bloomsbury; Netflix offered to Blockbuster for $50M in 2000
(Randolph/Hastings, Newsweek fact-check); SpaceX Falcon 1 failed 3 times, reached orbit on flight 4 (Sept 2008)."""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-streak/work")
from scenes_streakw import *       # S, tl, cue, K, L, g, dot, tok, out, person, count_up, set_text, W_, DIM, FAINT, subs_w, outro_w
from geng import set_text

def xmark(x, y, r, w=4, col=W_):
    d = r * 0.42
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/>'
            f'<path d="M {x-d:.1f} {y-d:.1f} L {x+d:.1f} {y+d:.1f} M {x+d:.1f} {y-d:.1f} L {x-d:.1f} {y+d:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')

def env(x, y, w=110, h=74, col=W_):
    return (f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="8" fill="#000" stroke="{col}" stroke-width="4"/>'
            f'<path d="M {x-w/2+6} {y-h/2+8} L {x} {y+6} L {x+w/2-6} {y-h/2+8}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>')

def name(s, x, y, text, t, size=64):
    i = s.label(x, y, text, size, GOLD, 0, 800, 0.14); s.pop(i, t, 0.45, 0.6); cue(t, "swell_1", -24); return i


def photo(s, f, t_in, t_dim, t_out, hi=0.95, lo=0.24):
    """generated illustration (no faces, logos or text): full frame, bright first, then dimmed behind the drawings"""
    i = s.uid("ph")   # put it at the bottom of the scene, under the drawings and subtitles
    s.items.insert(0, f'<image id="{i}" href="assets/img/{f}.jpg" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice" style="opacity:0"/>')
    tl(f'tl.fromTo("#{i}", {{opacity: 0}}, {{opacity: {hi}, duration: 0.45, immediateRender: false}}, {t_in:.3f});')
    tl(f'tl.fromTo("#{i}", {{scale: 1.0}}, {{scale: 1.07, transformOrigin: "50% 50%", duration: {max(0.5, t_out - t_in):.3f}, ease: "none", immediateRender: false}}, {t_in:.3f});')
    tl(f'tl.to("#{i}", {{opacity: {lo}, duration: 0.6}}, {t_dim:.3f});')
    tl(f'tl.to("#{i}", {{opacity: 0, duration: 0.4}}, {t_out - 0.35:.3f});')
    return i


def hook(o, c):
    s = S(o, c, first=True); subs_w(s, o, c)
    cols, rows, sp = 26, 9, 46; x0 = 960 - sp * (cols - 1) / 2; y0 = 300
    grid = g(s, "".join(f'<circle cx="{x0+sp*(k%cols):.0f}" cy="{y0+sp*(k//cols)}" r="13" fill="none" stroke="{FAINT}" stroke-width="3"/>' for k in range(cols*rows)), "gd")
    s.fade(grid, o + 0.05, 0.5)
    tR = K("reveal"); span = tR - o - 1.2; n = cols * rows - 1
    xs_ = []
    for k in range(n):
        x, y = x0 + sp * (k % cols), y0 + sp * (k // cols)
        i = g(s, xmark(round(x), y, 13, 3, DIM), "x"); xs_.append(i)
        tl(f'tl.fromTo("#{i}", {{opacity: 0}}, {{opacity: 1, duration: 0.08, immediateRender: false}}, {o + 0.8 + span * k / n:.3f});')
    for q in range(6): cue(o + 0.8 + span * q / 6, "tick-crisp_1" if q % 2 else "tick-crisp_2", -32)
    ct = s.label(960, 200, "0", 120, W_, 0, 800, 0); s.fade(ct, o + 0.6, 0.3)
    steps = 70
    for j in range(steps + 1):
        set_text(ct, f"{round(5126 * (j / steps) ** 1.6):,}", o + 0.8 + span * j / steps)
    lb = s.label(960, 760, L("PROTOTYPES THAT DIDN'T WORK", "ต้นแบบที่ไม่สำเร็จ"), 34, DIM, 0, 800, 0.16); s.fade(lb, o + 1.2, 0.4)
    # reveal: the last one works
    k = n; x, y = x0 + sp * (k % cols), y0 + sp * (k // cols)
    win = g(s, f'<circle cx="{x:.0f}" cy="{y}" r="15" fill="{GOLD}"/>', "w"); s.pop(win, tR + 0.3, 0.4, 0.2); cue(tR + 0.3, "pop_1", -22)
    set_text(ct, "5,127", tR + 0.3)
    for i in [grid, lb, win, ct] + xs_: out(i, tR + 1.3)
    photo(s, "workshop", tR + 1.3, tR + 2.6, c)
    s2 = S(tR + 1.3, c)
    cyc = ""
    for r in range(6):
        w_ = 150 - r * 20; yy = 470 + r * 46
        cyc += f'<ellipse cx="960" cy="{yy}" rx="{w_}" ry="16" fill="none" stroke="{W_}" stroke-width="4"/>'
    cyc += f'<path d="M 810 470 L 860 740 M 1110 470 L 1060 740" stroke="{W_}" stroke-width="4"/>'
    cy_ = g(s2, cyc, "cy"); s2.fade(cy_, tR + 2.7, 0.6, y=30)
    c5 = s2.label(960, 330, L("5,127 PROTOTYPES", "ต้นแบบ 5,127 ชิ้น"), 44, GOLD, 0, 800, 0.1); s2.fade(c5, tR + 2.7, 0.4)
    nm = name(s2, 960, 860, L("DYSON · BAGLESS VACUUM", "DYSON · เครื่องดูดฝุ่นไร้ถุง"), tR + 3.0, 46)


def book(o, c):
    s = S(o, c); photo(s, "manuscript", o, K("pub") - 0.2, c); subs_w(s, o, c); cue(o, "whoosh-short_1", -26)
    tP = K("pub"); tH = K("hp")
    s2 = S(tP - 0.1, c)
    n = 10
    for j in range(n):
        x = 330 + j * 140; t = tP + (tH - tP - 0.4) * j / n
        e = g(s2, env(x, 460) + xmark(x + 40, 420, 22, 4), "e"); s2.pop(e, t, 0.3, 0.4)
        nl = s2.label(x, 560, "NO" if not TH() else "ไม่", 30, DIM, 0, 800, 0.1); s2.fade(nl, t + 0.1, 0.2)
        if j % 2 == 0: cue(t, "tick-crisp_3", -30)
    name(s2, 960, 760, "HARRY POTTER", tH + 0.2, 72)


def netflix(o, c):
    s = S(o, c); tN = K("nf"); photo(s, "office", o, tN + 1.4, c); subs_w(s, o, c); cue(o, "whoosh-short_2", -26)
    disc = g(s, f'<circle cx="640" cy="440" r="120" fill="none" stroke="{W_}" stroke-width="5"/><circle cx="640" cy="440" r="22" fill="none" stroke="{W_}" stroke-width="5"/>'
                f'<path d="M 560 380 A 100 100 0 0 1 640 340" fill="none" stroke="{DIM}" stroke-width="4" stroke-linecap="round"/>', "dc")
    s.fade(disc, tN + 1.5, 0.5, y=20)
    ev = g(s, env(820, 540, 150, 100), "ev"); s.fade(ev, tN + 1.8, 0.4, y=20)
    yr = s.label(640, 260, "2000", 44, DIM, 0, 800, 0.2); s.fade(yr, tN + 1.6, 0.4)
    ar = s.path("M 980 450 L 1160 450 M 1130 420 L 1160 450 L 1130 480", W_, 6, drawn=True, style="opacity:0"); s.fade(ar, tN + 2.4, 0.2); s.draw(ar, tN + 2.4, 0.4)
    tag = g(s, f'<path d="M 1220 380 L 1560 380 L 1620 450 L 1560 520 L 1220 520 Z" fill="none" stroke="{W_}" stroke-width="5"/><circle cx="1580" cy="450" r="9" fill="{W_}"/>', "tg")
    s.fade(tag, tN + 2.8, 0.4)
    pr = s.label(1390, 470, "$50M", 64, GOLD, 0, 800, 0.02); s.pop(pr, K("pass") - 1.5, 0.4, 0.5); cue(K("pass") - 1.5, "pop_2", -24)
    bl = s.label(1410, 330, "BLOCKBUSTER", 34, DIM, 0, 800, 0.2); s.fade(bl, tN + 3.0, 0.4)
    tP = K("pass")
    stp = g(s, f'<g transform="rotate(-10 1410 450)"><rect x="1250" y="400" width="320" height="100" rx="10" fill="#000" stroke="{W_}" stroke-width="6"/></g>', "sp")
    s.pop(stp, tP, 0.3, 1.6)
    sl = s.label(1410, 472, L("PASS", "ไม่เอา"), 60, W_, 0, 800, 0.2); s.pop(sl, tP, 0.3, 1.6); cue(tP, "land_1", -22)
    name(s, 960, 760, "NETFLIX", K("nflx") + 0.2, 72)


def rocket_svg(x, y, col=W_):
    return (f'<path d="M {x} {y-90} Q {x+26} {y-60} {x+22} {y} L {x-22} {y} Q {x-26} {y-60} {x} {y-90} Z" fill="#000" stroke="{col}" stroke-width="4"/>'
            f'<path d="M {x-22} {y-20} L {x-40} {y+6} L {x-22} {y} M {x+22} {y-20} L {x+40} {y+6} L {x+22} {y}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="{x}" cy="{y-52}" r="8" fill="none" stroke="{col}" stroke-width="3"/>')


def rockets(o, c):
    s = S(o, c); photo(s, "rocket", o, o + 1.3, c); subs_w(s, o, c); cue(o, "whoosh-short_1", -26)
    gr = s.path("M 260 800 L 1660 800", DIM, 3, style="opacity:0"); s.fade(gr, o + 0.1, 0.4)
    orb = g(s, f'<ellipse cx="960" cy="250" rx="760" ry="90" fill="none" stroke="{FAINT}" stroke-width="3" stroke-dasharray="10 12"/>', "ob"); s.fade(orb, o + 0.2, 0.5)
    ol = s.label(1700, 200, L("ORBIT", "วงโคจร"), 28, DIM, 0, 800, 0.2, "end"); s.fade(ol, o + 0.4, 0.4)
    xs = [480, 800, 1120, 1440]; keys = ["rk", "rk2", "rk3", "rk4"]
    for j, (x, kk) in enumerate(zip(xs, keys)):
        t = K(kk) + (1.5 if j == 0 else 0)
        r = g(s, rocket_svg(x, 790), "rk"); s.fade(r, o + 1.3 + 0.12 * j, 0.4)
        nl = s.label(x, 850, f"#{j+1}", 30, DIM, 0, 800, 0.1); s.fade(nl, o + 1.4 + 0.12 * j, 0.4)
        if j < 3:
            tl(f'tl.to("#{r}", {{y: -150, rotation: {(-25, 30, -40)[j]}, transformOrigin: "50% 50%", duration: 0.7, ease: "power2.in"}}, {t + 0.1:.3f});')
            tl(f'tl.to("#{r}", {{opacity: 0.25, duration: 0.3}}, {t + 0.8:.3f});')
            xm = g(s, xmark(x, 600, 34, 5), "xm"); s.pop(xm, t + 0.8, 0.3, 0.4); cue(t + 0.8, "tick-crisp_1", -26)
        else:
            tr = s.path(f"M {x} 790 L {x} 330", W_, 4, drawn=True, style="opacity:0;stroke-dasharray:6 10"); s.fade(tr, t + 0.2, 0.2)
            tl(f'tl.to("#{r}", {{y: -480, duration: 1.4, ease: "power2.inOut"}}, {t + 0.2:.3f});')
            ok = g(s, f'<circle cx="{x}" cy="250" r="40" fill="none" stroke="{W_}" stroke-width="5"/><path d="M {x-18} 252 L {x-4} 266 L {x+20} 238" fill="none" stroke="{W_}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>', "ok")
            s.pop(ok, t + 1.6, 0.4, 0.4); cue(t + 1.5, "swell_2", -22)
    nm = s.label(260, 140, "SPACEX", 40, W_, 0, 800, 0.3, "start"); s.fade(nm, o + 0.5, 0.4)


def question(o, c):
    s = S(o, c); subs_w(s, o, c); cue(o, "whoosh-short_2", -26)
    no = s.label(960, 560, L("“NO”", "“ไม่”"), 260, W_, 0, 800, 0.02); s.pop(no, o + 0.2, 0.5, 0.6)
    tA = K("ans")
    tl(f'tl.to("#{no}", {{scale: 0.45, y: -260, transformOrigin: "50% 50%", duration: 0.6, ease: "power2.inOut"}}, {tA:.3f});')
    p = person(s, 720, 720, 3.2, W_, tA + 0.4)
    l1 = s.label(720, 790, L("ONE PERSON", "คนคนหนึ่ง"), 34, DIM, 0, 800, 0.14); s.fade(l1, tA + 0.5, 0.4)
    cal = g(s, f'<rect x="1110" y="520" width="200" height="190" rx="16" fill="none" stroke="{W_}" stroke-width="5"/><path d="M 1110 570 H 1310 M 1160 500 V 540 M 1260 500 V 540" stroke="{W_}" stroke-width="5" stroke-linecap="round"/>', "cl")
    s.fade(cal, tA + 1.0, 0.4, y=20)
    d1 = s.label(1210, 670, "1", 80, W_, 0, 800, 0); s.fade(d1, tA + 1.1, 0.4)
    l2 = s.label(1210, 790, L("ONE DAY", "วันหนึ่ง"), 34, DIM, 0, 800, 0.14); s.fade(l2, tA + 1.1, 0.4)
    cue(tA + 0.4, "pop_1", -26)


def wrong(o, c):
    s = S(o, c); photo(s, "door", o, K("count") - 0.1, K("cta")); subs_w(s, o, c); cue(o, "whoosh-short_1", -26)
    hd = s.label(960, 200, L("WHERE MOST PEOPLE GO WRONG", "จุดที่คนส่วนใหญ่พลาด"), 46, W_, 0, 800, 0.08); s.fade(hd, o + 0.1, 0.4)
    tC = K("count"); tQ = K("quit")
    xs = [300 + 140 * j for j in range(9)]; xe = []
    for j, x in enumerate(xs):
        e = g(s, xmark(x, 480, 40, 5), "x"); s.pop(e, tC + 0.12 * j, 0.3, 0.4); xe.append(e)
    cue(tC, "tick-crisp_2", -28)
    ys = g(s, f'<circle cx="1560" cy="480" r="52" fill="none" stroke="{W_}" stroke-width="5" stroke-dasharray="10 8"/>', "ys"); s.fade(ys, tC + 1.2, 0.4)
    yl = s.label(1560, 494, L("YES", "ใช่"), 34, GOLD, 0, 800, 0.1); s.fade(yl, tC + 1.2, 0.4)
    mk = s.path(f"M {xs[-1]} 560 L {xs[-1]} 640", W_, 4, style="opacity:0"); s.fade(mk, tQ + 0.2, 0.3)
    ql = s.label(xs[-1], 690, L("QUIT HERE", "ยอมแพ้ตรงนี้"), 34, W_, 0, 800, 0.12); s.pop(ql, tQ + 0.2, 0.4, 0.5); cue(tQ + 0.2, "land_1", -22)
    tl(f'tl.to("#{ys}", {{opacity: 0.25, duration: 0.6}}, {tQ + 1.0:.3f});')
    tl(f'tl.to("#{yl}", {{opacity: 0.25, duration: 0.6}}, {tQ + 1.0:.3f});')
    tC2 = K("cta")
    s2 = S(tC2 - 0.1, c)
    for i in [hd, ys, yl, mk, ql] + xe: out(i, tC2 - 0.1)
    # three steps: keep / fix / ask again
    bulb = (f'<circle cx="480" cy="460" r="70" fill="none" stroke="{W_}" stroke-width="5"/><path d="M 455 535 L 455 575 L 505 575 L 505 535 M 460 595 L 500 595" fill="none" stroke="{W_}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M 460 470 L 480 440 L 500 470" fill="none" stroke="{W_}" stroke-width="4"/>')
    wr = (f'<path d="M 900 540 L 1010 430" stroke="{W_}" stroke-width="14" stroke-linecap="round"/><circle cx="1030" cy="410" r="40" fill="none" stroke="{W_}" stroke-width="5"/>'
          f'<path d="M 1030 370 L 1030 410 L 1070 410" fill="none" stroke="#000" stroke-width="16"/>')
    lp = (f'<path d="M 1440 410 A 70 70 0 1 1 1380 470" fill="none" stroke="{W_}" stroke-width="5" stroke-linecap="round"/><path d="M 1420 380 L 1442 410 L 1410 428" fill="none" stroke="{W_}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    for svg_, x, kk, lab in ((bulb, 480, "cta", L("KEEP THE IDEA", "เก็บไอเดีย")), (wr, 960, "fix", L("FIX WHAT FAILED", "แก้สิ่งที่พลาด")), (lp, 1440, "again", L("ASK AGAIN", "ลองอีกครั้ง"))):
        t = K(kk)
        ic = g(s2, svg_, "ic"); s2.pop(ic, t + 0.05, 0.4, 0.5)
        lb = s2.label(x, 700, lab, 36, W_, 0, 800, 0.1); s2.fade(lb, t + 0.2, 0.4)
        cue(t + 0.05, "click_1", -24)


def build():
    k = lambda m: K(m) - 0.1
    hook(0, k("book"))
    book(k("book"), k("nf"))
    netflix(k("nf"), k("rk"))
    rockets(k("rk"), k("q"))
    question(k("q"), k("wrong"))
    wrong(k("wrong"), k("order"))
    outro_w(k("order"))
