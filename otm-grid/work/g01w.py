"""OTM GRID 1, landscape 16:9 (1920x1080): 97 out of 100. Same voice, marks and facts as g01.py."""
import random
from gwide import *

R = random.Random(11)
N_ROW = 10
CX, Y0, DX, DY = 560, 250, 50, 28


def crowd(s, t):
    ids, tiles = {}, ""
    for r in range(N_ROW):
        for c in range(N_ROW):
            x, y = CX + (c - r) * DX, Y0 + (c + r) * DY
            tiles += f'<path d="M {x} {y - DY} L {x + DX} {y} L {x} {y + DY} L {x - DX} {y} Z" fill="#101613" stroke="#26332c" stroke-width="1.5"/>'
    tg = s.raw(f'<g id="@ID@" style="opacity:0">{tiles}</g>', "tl"); s.fade(tg, t, 0.6)
    order = sorted(((r, c) for r in range(N_ROW) for c in range(N_ROW)), key=lambda rc: rc[0] + rc[1])
    for k, (r, c) in enumerate(order):
        x, y = CX + (c - r) * DX, Y0 + (c + r) * DY + 6
        ids[(r, c)] = person(s, x, y, 1.5, FIG, t + 0.3 + k * 0.012)
    return ids


def hook(o, c):
    s = S(o, c, first=True)
    series_w(s); subs_w(s, o, c)
    ids = crowd(s, o + 0.05)
    num, lab = counter_w(s, "100", L("PEOPLE · DAY TRADING 300+ DAYS", "คน · เดย์เทรด 300 วันขึ้นไป"), o + 0.2)
    set_text(num, "?", T("h2", 0.3)); set_text(lab, L("HOW MANY LIVE OFF IT?", "กี่คนเลี้ยงชีพได้?"), T("h2", 0.3))
    pulse(num, T("h2", 0.4), 2, 0.4, 0.3)
    ch = s.pill(1450, 640, L("BRAZIL · FUTURES · 2013-2015", "บราซิล · ฟิวเจอร์ส · 2013-2015"), WHITE, "#111", 26, 0, False)
    s.pop(ch, T("study", 0.2), 0.35, 0.6)
    src = s.label(1450, 700, "CHAGUE, DE LOSSO & GIOVANNETTI (2019)", 22, GREY, 0, 700, 0.1); s.fade(src, T("study", 0.5))
    keep = [(9, 0), (4, 6), (7, 8)]
    reds = [rc for rc in ids if rc not in keep]; R.shuffle(reds)
    t0 = T("lost", -0.1); span = max(1.2, T("wage", -0.4) - t0 - 0.6)
    for k, rc in enumerate(reds):
        tl(f'tl.to("#{ids[rc]}", {{attr: {{fill: "{RED}"}}, duration: 0.2}}, {t0 + span * k / len(reds):.3f});')
    count_up(num, 0, 97, t0, span, "%"); set_text(lab, L("LOST MONEY", "ขาดทุน"), t0)
    cue(t0, "swell_1", -24)
    tw_ = T("wage")
    for rc, i in ids.items():
        if rc != (4, 6): tl(f'tl.to("#{i}", {{opacity: 0.28, duration: 0.5}}, {tw_:.3f});')
    g = ids[(4, 6)]
    tl(f'tl.to("#{g}", {{attr: {{fill: "{GOLD}"}}, duration: 0.3}}, {tw_ + 0.1:.3f});')
    x, y = CX + 2 * DX, Y0 + 10 * DY
    beam = s.spot(x, 0, "232,194,106", 24, 90, y + 10); s.fade(beam, tw_ + 0.2, 0.5)
    tl(f'tl.to("#{g}", {{scale: 2.4, transformOrigin: "50% 100%", duration: 0.5, ease: "back.out(1.6)"}}, {tw_ + 0.2:.3f});')
    set_text(num, "1", tw_ + 0.1); set_text(lab, L("EARNED MORE THAN MINIMUM WAGE", "ได้มากกว่าค่าแรงขั้นต่ำ"), tw_ + 0.1)
    cue(tw_, "whoosh-short_1", -26)


def question(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    floor_w(s, o)
    person(s, 960, 880, 4.2, FIG, o + 0.1)
    q = s.label(960, 560, "?", 260, GOLD, 0, 800, 0); s.pop(q, o + 0.3, 0.5, 0.4)
    h = s.label(960, 210, L("HOPELESS?", "ไม่มีทางรอด?"), 110, WHITE, 0, 800, 0.02); s.fade(h, o + 0.15, 0.4)
    f = s.pill(1480, 620, L("DECIDE BY FEEL", "ตัดสินด้วยความรู้สึก"), GREY, "#111", 36, 0, False); s.pop(f, T("q2", 0.1), 0.35, 0.6)
    x = s.raw(f'<g id="@ID@" style="opacity:0">{xm_svg(1480, 620, 200, 30)}</g>', "x"); s.pop(x, T("q2", 0.6), 0.3, 0.5)


def wrong(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    hd = s.pill(960, 110, L("WHERE MOST PEOPLE GO WRONG", "คนส่วนใหญ่พลาดตรงนี้"), RED, "#fff", 34); s.pop(hd, o + 0.1, 0.4, 0.5)
    floor_w(s, o)
    months = ("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split() if not TH() else
              "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.".split())
    t2 = T("w2"); t3 = T("w3")
    walker = person(s, 260, 880, 3.6, FIG, t2)
    tl(f'tl.fromTo("#{walker}", {{x: 0}}, {{x: 1400, duration: {max(1.0, t3 - t2 - 0.2):.3f}, ease: "none", immediateRender: false}}, {t2 + 0.2:.3f});')
    mids = []
    for k, m in enumerate(months):
        x = 290 + k * 122; yy = 240
        i = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 54}" y="{yy}" width="108" height="84" rx="12" fill="#121915" stroke="#34433a" stroke-width="2.5"/>'
                  f'<text x="{x}" y="{yy + 54}" text-anchor="middle" font-family="{FONT()}" font-weight="800" font-size="30" fill="#c9ced6">{m}</text></g>', "mo")
        s.fade(i, t2 + 0.15 + (t3 - t2 - 0.4) * k / 12, 0.2); mids.append(i)
    cnt = s.label(960, 470, L("TRADES COUNTED: 0", "เทรดที่จดไว้: 0"), 56, RED, 0, 800, 0.08); s.fade(cnt, t2 + 0.6)
    for i in mids + [cnt, walker]: out(i, t3 - 0.15)
    for k, (en, th) in enumerate((("WIN RATE", "วินเรท"), ("AVG LOSS", "ขาดทุนเฉลี่ย"), ("COSTS", "ค่าใช้จ่าย"))):
        x = 560 + k * 400
        card = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - 160}" y="220" width="320" height="420" rx="26" fill="#121915" stroke="#44524a" stroke-width="3"/>'
                     f'<text x="{x}" y="480" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="190" fill="{GOLD}">?</text>'
                     f'<text x="{x}" y="590" text-anchor="middle" font-family="{FONT()}" font-weight="800" font-size="36" fill="#fff">{L(en, th)}</text></g>', "cd")
        s.pop(card, t3 + 0.05 + k * 0.45 * max(0.6, min(1.0, (c - t3) / 3)), 0.4, 0.6)


def cta(o, c):
    s = S(o, c)
    series_w(s); subs_w(s, o, c)
    t2 = T("c2")
    pad = s.raw('<g id="@ID@" style="opacity:0"><rect x="460" y="130" width="1000" height="740" rx="28" fill="#f3efe4"/>'
                '<rect x="460" y="130" width="1000" height="86" rx="28" fill="#e8c26a"/><rect x="460" y="180" width="1000" height="36" fill="#e8c26a"/></g>', "pd")
    s.fade(pad, o + 0.1, 0.4, y=20)
    ttl = s.label(960, 188, L("MY LAST 20 TRADES", "20 เทรดล่าสุดของฉัน"), 38, "#111", 0, 800, 0.06); s.fade(ttl, o + 0.3)
    span = max(1.5, t2 - o - 1.0)
    pnl = [1, -1, -1, 1, -1, 1, 1, -1, -1, -1, 1, -1, 1, 1, -1, -1, 1, -1, 1, -1]
    rows = []
    for k, v in enumerate(pnl):
        col_, row_ = k // 10, k % 10
        x, y = 520 + col_ * 480, 262 + row_ * 60
        mark = "+" if v > 0 else "−"; colr = "#1f9d6a" if v > 0 else "#d8364a"
        i = s.raw(f'<g id="@ID@" style="opacity:0"><text x="{x}" y="{y + 12}" font-family="Montserrat" font-weight="700" font-size="28" fill="#555">#{k + 1:02d}</text>'
                  f'<line x1="{x + 80}" y1="{y + 16}" x2="{x + 340}" y2="{y + 16}" stroke="#bdb6a6" stroke-width="2"/>'
                  f'<text x="{x + 380}" y="{y + 16}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="38" fill="{colr}">{mark}</text></g>', "rw")
        s.fade(i, o + 0.6 + span * k / 20, 0.15); rows.append(i)
    for i in rows + [pad, ttl]: out(i, t2 - 0.1)
    floor_w(s, t2)
    person(s, 960, 880, 3.0, GOLD, t2 + 0.05)
    l = s.path("M 960 790 C 860 640 640 520 480 400", GREY, 7, style="stroke-dasharray:16 14;opacity:0;"); s.fade(l, t2 + 0.3, 0.5)
    r = s.path("M 960 790 C 1060 640 1280 520 1440 400", GOLD, 8, drawn=True, style="opacity:0"); s.fade(r, t2 + 0.3, 0.5)
    a = s.pill(480, 340, L("HOPE", "ความหวัง"), "#26302b", "#c9ced6", 44, 0, False); s.pop(a, t2 + 0.6, 0.4, 0.5)
    b = s.pill(1440, 340, L("NUMBERS", "ตัวเลข"), GOLD, "#111", 44); s.pop(b, t2 + 1.2, 0.4, 0.5)
    cue(t2, "whoosh-short_1", -26)


def build():
    k = lambda m: K(m) - 0.1
    hook(0, k("q"))
    question(k("q"), k("wrong"))
    wrong(k("wrong"), k("cta"))
    cta(k("cta"), k("order"))
    outro_w(k("order"))
