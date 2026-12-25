"""OTM GRID 1: 97 out of 100 (day traders who traded 300+ days; Chague, De Losso & Giovannetti, 2019).
A crowd of 100 figures on isometric tiles, a big counter, 97 turn red, one turns gold; then the question, the mistake
(never counting), the twenty-trade log and the choice: hope or numbers."""
import random
from geng import *

R = random.Random(11)
N_ROW = 10
CX, Y0, DX, DY = 540, 690, 44, 25          # isometric layout: x = CX + (c - r) * DX, y = Y0 + (c + r) * DY


def crowd(s, t):
    """100 figures, back to front; returns {(r, c): id}"""
    ids = {}
    tiles = ""
    for r in range(N_ROW):
        for c in range(N_ROW):
            x, y = CX + (c - r) * DX, Y0 + (c + r) * DY
            tiles += f'<path d="M {x} {y - DY} L {x + DX} {y} L {x} {y + DY} L {x - DX} {y} Z" fill="#111418" stroke="#2c323a" stroke-width="1.5"/>'
    tg = s.raw(f'<g id="@ID@" style="opacity:0">{tiles}</g>', "tl"); s.fade(tg, t, 0.6)
    order = sorted(((r, c) for r in range(N_ROW) for c in range(N_ROW)), key=lambda rc: rc[0] + rc[1])
    for k, (r, c) in enumerate(order):
        x, y = CX + (c - r) * DX, Y0 + (c + r) * DY + 6
        ids[(r, c)] = person(s, x, y, 1.3, FIG, t + 0.3 + k * 0.012)
    return ids


def hook(o, c):
    s = S(o, c, first=True)
    series(s)
    ids = crowd(s, o + 0.05)
    num, lab = counter(s, "100", L("PEOPLE · DAY TRADING 300+ DAYS", "คน · เดย์เทรด 300 วันขึ้นไป"), o + 0.2)
    eng.subs(s, o, c)
    # h2: how many can live off it?
    set_text(num, "?", T("h2", 0.3)); set_text(lab, L("HOW MANY LIVE OFF IT?", "กี่คนเลี้ยงชีพได้?"), T("h2", 0.3))
    pulse(num, T("h2", 0.4), 2, 0.4, 0.3)
    # study: the source
    ch = s.pill(540, 1215, L("BRAZIL · FUTURES · 2013-2015", "บราซิล · ฟิวเจอร์ส · 2013-2015"), WHITE, "#111", 22, 0, False)
    s.pop(ch, T("study", 0.2), 0.35, 0.6)
    src = s.label(540, 1268, "CHAGUE, DE LOSSO & GIOVANNETTI (2019)", 18, GREY, 0, 700, 0.1); s.fade(src, T("study", 0.5))
    # lost: 97 turn red, the counter counts up
    keep = [(9, 0), (4, 6), (7, 8)]                       # the three who did not lose; (4, 6) will turn gold
    reds = [rc for rc in ids if rc not in keep]
    R.shuffle(reds)
    t0 = T("lost", -0.1); span = max(1.2, T("wage", -0.4) - t0 - 0.6)
    for k, rc in enumerate(reds):
        tl(f'tl.to("#{ids[rc]}", {{attr: {{fill: "{RED}"}}, duration: 0.2}}, {t0 + span * k / len(reds):.3f});')
    count_up(num, 0, 97, t0, span, "%")
    set_text(lab, L("LOST MONEY", "ขาดทุน"), t0)
    cue(t0, "swell_1", -24)
    # wage: everyone dims, one figure turns gold
    tw_ = T("wage")
    for rc, i in ids.items():
        if rc != (4, 6): tl(f'tl.to("#{i}", {{opacity: 0.28, duration: 0.5}}, {tw_:.3f});')
    g = ids[(4, 6)]
    tl(f'tl.to("#{g}", {{attr: {{fill: "{GOLD}"}}, duration: 0.3}}, {tw_ + 0.1:.3f});')
    x, y = CX + (6 - 4) * DX, Y0 + (6 + 4) * DY
    beam = s.spot(x, 0, "232,194,106", 22, 80, y + 10); s.fade(beam, tw_ + 0.2, 0.5)
    tl(f'tl.to("#{g}", {{scale: 2.4, transformOrigin: "50% 100%", duration: 0.5, ease: "back.out(1.6)"}}, {tw_ + 0.2:.3f});')
    set_text(num, "1", tw_ + 0.1)
    set_text(lab, L("EARNED MORE THAN MINIMUM WAGE", "ได้มากกว่าค่าแรงขั้นต่ำ"), tw_ + 0.1)
    cue(tw_, "whoosh-short_1", -26)


def question(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    floor(s, o)
    p = person(s, 540, 1110, 3.2, FIG, o + 0.1)
    q = s.label(540, 820, "?", 220, GOLD, 0, 800, 0); s.pop(q, o + 0.3, 0.5, 0.4)
    num, lab = counter(s, L("HOPELESS?", "ไม่มีทางรอด?"), "", o + 0.15, size=96)
    # q2: don't decide by feel
    f = s.pill(540, 1215, L("DECIDE BY FEEL", "ตัดสินด้วยความรู้สึก"), GREY, "#111", 28, 0, False); s.pop(f, T("q2", 0.1), 0.35, 0.6)
    x = s.raw(f'<g id="@ID@" style="opacity:0">{xm_svg(540, 1215, 150, 26)}</g>', "x"); s.pop(x, T("q2", 0.6), 0.3, 0.5)


def wrong(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    hd = s.pill(540, 470, L("WHERE MOST PEOPLE GO WRONG", "คนส่วนใหญ่พลาดตรงนี้"), RED, "#fff", 28); s.pop(hd, o + 0.1, 0.4, 0.5)
    floor(s, o)
    # w2: months go by, nothing counted
    months = ("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split() if not TH() else
              "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.".split())
    t2 = T("w2"); t3 = T("w3")
    walker = person(s, 200, 1130, 3.0, FIG, t2)
    tl(f'tl.fromTo("#{walker}", {{x: 0}}, {{x: 620, duration: {max(1.0, t3 - t2 - 0.2):.3f}, ease: "none", immediateRender: false}}, {t2 + 0.2:.3f});')
    mids = []
    for k, m in enumerate(months):
        x = 175 + (k % 6) * 146; yy = 600 + (k // 6) * 100
        i = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 60}" y="{yy}" width="120" height="80" rx="12" fill="#15191e" stroke="#3a4048" stroke-width="2.5"/>'
                  f'<text x="{x}" y="{yy + 52}" text-anchor="middle" font-family="{FONT()}" font-weight="800" font-size="{30 if TH() else 30}" fill="#c9ced6">{m}</text></g>', "mo")
        s.fade(i, t2 + 0.15 + (t3 - t2 - 0.4) * k / 12, 0.2); mids.append(i)
    cnt = s.label(540, 880, L("TRADES COUNTED: 0", "เทรดที่จดไว้: 0"), 40, RED, 0, 800, 0.08); s.fade(cnt, t2 + 0.6)
    for i in mids + [cnt]: out(i, t3 - 0.15)
    out(walker, t3 - 0.15)
    # w3: the three numbers nobody counts
    for k, (en, th) in enumerate((("WIN RATE", "วินเรท"), ("AVG LOSS", "ขาดทุนเฉลี่ย"), ("COSTS", "ค่าใช้จ่าย"))):
        x = 250 + k * 290
        card = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 125}" y="640" width="250" height="300" rx="22" fill="#14181d" stroke="#4a515b" stroke-width="2.5"/>'
                     f'<text x="{x}" y="820" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="130" fill="{GOLD}">?</text>'
                     f'<text x="{x}" y="900" text-anchor="middle" font-family="{FONT()}" font-weight="800" font-size="{28 if TH() else 26}" fill="#fff">{L(en, th)}</text></g>', "cd")
        s.pop(card, t3 + 0.05 + k * 0.45 * max(0.6, min(1.0, (c - t3) / 3)), 0.4, 0.6)


def cta(o, c):
    s = S(o, c)
    series(s)
    eng.subs(s, o, c)
    t2 = T("c2")
    # the log: twenty trades written down
    pad = s.raw('<g id="@ID@" style="opacity:0"><rect x="250" y="520" width="580" height="660" rx="24" fill="#f3efe4"/>'
                '<rect x="250" y="520" width="580" height="74" rx="24" fill="#e8c26a"/><rect x="250" y="560" width="580" height="34" fill="#e8c26a"/></g>', "pd")
    s.fade(pad, o + 0.1, 0.4, y=20)
    ttl = s.label(540, 570, L("MY LAST 20 TRADES", "20 เทรดล่าสุดของฉัน"), 30, "#111", 0, 800, 0.06); s.fade(ttl, o + 0.3)
    span = max(1.5, t2 - o - 1.0)
    pnl = [1, -1, -1, 1, -1, 1, 1, -1, -1, -1, 1, -1, 1, 1, -1, -1, 1, -1, 1, -1]
    rows = []
    for k, v in enumerate(pnl):
        col_, row_ = k // 10, k % 10
        x, y = 290 + col_ * 280, 632 + row_ * 52
        mark = "+" if v > 0 else "−"
        colr = "#1f9d6a" if v > 0 else "#d8364a"
        i = s.raw(f'<g id="@ID@" style="opacity:0"><text x="{x}" y="{y + 10}" font-family="Montserrat" font-weight="700" font-size="22" fill="#555">#{k + 1:02d}</text>'
                  f'<line x1="{x + 62}" y1="{y + 14}" x2="{x + 200}" y2="{y + 14}" stroke="#bdb6a6" stroke-width="2"/>'
                  f'<text x="{x + 228}" y="{y + 12}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="{colr}">{mark}</text></g>', "rw")
        s.fade(i, o + 0.6 + span * k / 20, 0.15); rows.append(i)
    for i in rows + [pad, ttl]: out(i, t2 - 0.1)
    # c2: the choice
    floor(s, t2)
    fig = person(s, 540, 1130, 2.4, GOLD, t2 + 0.05)
    l = s.path("M 540 1060 C 470 960 330 900 250 760", GREY, 6, style="stroke-dasharray:14 12;opacity:0;"); s.fade(l, t2 + 0.3, 0.5)
    r = s.path("M 540 1060 C 610 960 750 900 830 760", GOLD, 7, drawn=True, style="opacity:0"); s.fade(r, t2 + 0.3, 0.5)
    a = s.pill(250, 700, L("HOPE", "ความหวัง"), "#2a2f36", "#c9ced6", 34, 0, False); s.pop(a, t2 + 0.6, 0.4, 0.5)
    b = s.pill(830, 700, L("NUMBERS", "ตัวเลข"), GOLD, "#111", 34); s.pop(b, t2 + 1.2, 0.4, 0.5)
    cue(t2, "whoosh-short_1", -26)


def build():
    k = lambda m: K(m) - 0.1
    hook(0, k("q"))
    question(k("q"), k("wrong"))
    wrong(k("wrong"), k("cta"))
    cta(k("cta"), k("order"))
    outro(k("order"))
