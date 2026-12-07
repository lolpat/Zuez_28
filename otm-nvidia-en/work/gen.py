"""OTM "Nvidia falls twice in one day" (English news reel, Instagram Reels only, black theme). English narration (Higgsfield
text2speech_v2, ElevenLabs engine, preset voice "John", sped up 1.1x). Photos from Wikimedia Commons (see CREDITS.md);
the rest is drawn. Helpers live in otmlib.py."""
from otmlib import *
import otmlib as L

L.init(__file__)
CR = dict(nvhq="Photo: Nvidia HQ · Coolcaesar · CC BY-SA 3.0", gpu="Photo: Nvidia GPU chip · Hyins · public domain",
          huang="Photo: Jensen Huang · Anders Eidesvik · CC BY 4.0", nasdaq="Photo: Nasdaq MarketSite · ajay_suresh · CC BY 2.0")


def doc(x, y, s, col, title):
    return (f'<path d="M {x} {y} H {x + 150 * s} L {x + 200 * s} {y + 50 * s} V {y + 250 * s} H {x} Z" fill="#10151c" stroke="{col}" stroke-width="{5 * s}" stroke-linejoin="round"/>'
            f'<path d="M {x + 150 * s} {y} V {y + 50 * s} H {x + 200 * s}" fill="none" stroke="{col}" stroke-width="{5 * s}" stroke-linejoin="round"/>'
            f'<text x="{x + 100 * s}" y="{y + 110 * s}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{34 * s}" fill="{col}">{title}</text>'
            + "".join(f'<rect x="{x + 30 * s}" y="{y + (140 + q * 28) * s}" width="{(140 - q * 20) * s}" height="{10 * s}" rx="{5 * s}" fill="#ffffff40"/>' for q in range(3)))


def hbar(s, y, name, pct, maxp, col, t, val, x0=380, w=520):
    nm = s.tx(x0 - 20, y + 44, name, 38, WHITE, anchor="end"); s.fade(nm, t, 0.3)
    bw = w * pct / maxp
    b = s.raw(f'<rect id="@ID@" x="{x0}" y="{y}" width="{bw:.0f}" height="60" rx="10" fill="{col}" style="opacity:0"/>', "hb")
    tl(f'tl.fromTo("#{b}", {{opacity: 0, scaleX: 0, transformOrigin: "0% 50%"}}, {{opacity: 1, scaleX: 1, duration: 0.5, ease: "power2.out", immediateRender: false}}, {t:.3f});')
    v = s.tx(x0 + bw + 16, y + 44, val, 36, col, anchor="start"); s.fade(v, t + 0.4, 0.3)


# 1  "หุ้นเอ็นวิเดียร่วงสองรอบในวันเดียว"
c = K(2, -0.1)
s = S(0, c, first=True)
s.photo("assets/photos/nvhq.jpg", PX, 290, PW, 640, CR["nvhq"], 0, c, tag="BREAKING", focus="50% 50%")
t = s.tx(540, 1060, "Nvidia stock falls", 80, WHITE); s.fade(t, K(1), 0.35, y=12)
n = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(230, 1130, 620, 130, 65)}" fill="#160d10" stroke="{RED}" stroke-width="4"/>'
          f'<text x="540" y="1218" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="64" fill="{RED}">2x in one day</text></g>', "n")
s.pop(n, K(1, 1.0), 0.45, 0.6); cue(K(1, 1.0), "land_1", -14)

# 2  round 1 with the sector, round 2 alone
o, c = c, K(7, -0.1)
s = S(o, c)
r1 = s.box(90, 380, 900, 360, GREY, "#10151c"); s.pop(r1, K(2), 0.4, 0.85); cue(K(2), "pop_1", -18)
r1t = s.tx(140, 460, "Drop 1: with all chip stocks", 44, WHITE, anchor="start"); s.fade(r1t, K(2, 0.05), 0.3)
for j, (nm, hh) in enumerate((("NVDA", 150), ("AMD", 130), ("AVGO", 140), ("Others", 115))):
    x = 170 + j * 200
    b = s.raw(f'<rect id="@ID@" x="{x}" y="520" width="120" height="{hh}" rx="10" fill="{RED if j == 0 else "#7a2a33"}" style="opacity:0"/>', "b")
    tl(f'tl.fromTo("#{b}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 0%"}}, {{opacity: 1, scaleY: 1, duration: 0.4, ease: "power2.out", immediateRender: false}}, {K(2, 0.4 + j * 0.1):.3f});')
    l = s.tx(x + 60, 720, nm, 30, LBL); s.fade(l, K(2, 0.4 + j * 0.1), 0.3)
r2 = s.box(90, 780, 900, 360, RED, "#160d10", glow=True); s.pop(r2, K(3), 0.4, 0.85); cue(K(3), "pop_2", -18)
r2t = s.tx(140, 860, "Drop 2: after the close", 44, WHITE, anchor="start"); s.fade(r2t, K(3, 0.05), 0.3)
b2 = s.raw(f'<rect id="@ID@" x="170" y="920" width="120" height="180" rx="10" fill="{RED}" style="opacity:0"/>', "b2")
tl(f'tl.fromTo("#{b2}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 0%"}}, {{opacity: 1, scaleY: 1, duration: 0.4, ease: "power2.out", immediateRender: false}}, {K(5):.3f});')
for j in range(3):
    gb = s.raw(f'<rect x="{370 + j * 200}" y="920" width="120" height="8" rx="4" fill="#ffffff30"/>')
b2l = s.tx(560, 1010, "Fell alone", 52, RED, anchor="start"); s.fade(b2l, K(5), 0.3); cue(K(5), "tock_1", -16)
why = s.tx(540, 1240, "Due to Nvidia's own filing", 50, GOLD); s.fade(why, K(6), 0.35, y=10); cue(K(6), "bell_E5", -20)

# 3  morning: chip stocks sold after a report on OpenAI sales
o, c = c, K(11, -0.1)
s = S(o, c)
s.photo("assets/photos/gpu.jpg", PX, 290, PW, 440, CR["gpu"], o, c, focus="50% 50%")
h = s.tx(540, 820, "That morning: chips dumped", 50, WHITE); s.fade(h, K(7), 0.35, y=10)
ix = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(230, 860, 620, 110, 20)}" fill="#160d10" stroke="{RED}" stroke-width="3"/>'
           f'<text x="270" y="932" font-family="Montserrat" font-weight="700" font-size="38" fill="{LBL}">Chip index SOX</text>'
           f'<text x="810" y="934" text-anchor="end" font-family="Montserrat" font-weight="800" font-size="50" fill="{RED}">−6.4%</text></g>', "ix")
s.pop(ix, K(8), 0.4, 0.7); cue(K(8), "land-light_1", -16)
rp = s.card(110, 1010, 860, 320, GOLD); s.pop(rp, K(9), 0.35, 0.85, "0% 50%"); cue(K(9), "click_1", -20)
rpt = s.tx(160, 1080, "Report: OpenAI's sales", 42, WHITE, anchor="start"); s.fade(rpt, K(9, 0.05), 0.3)
s.raw(f'<path d="{rrect(160, 1140, 760, 50, 25)}" fill="#1a1f27"/>')
tg = s.raw(f'<g id="@ID@" style="opacity:0"><line x1="840" y1="1125" x2="840" y2="1205" stroke="{GOLD}" stroke-width="5"/>'
           f'<text x="840" y="1250" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="32" fill="{GOLD}">Target</text></g>', "tg")
s.fade(tg, K(9, 0.4), 0.3)
fb = s.raw(f'<rect id="@ID@" x="160" y="1140" width="600" height="50" rx="25" fill="{RED}"/>', "fb")
tl(f'tl.fromTo("#{fb}", {{scaleX: 0.02, transformOrigin: "0% 50%"}}, {{scaleX: 1, duration: 1.0, ease: "power2.out", immediateRender: true}}, {K(9, 0.6):.3f});')
nt = s.tx(540, 1300, "Falling short of target", 46, RED); s.fade(nt, K(10), 0.3); cue(K(10), "tock_1", -16)

# 4  big AI customer slows -> chip sellers hit
o, c = c, K(13, -0.1)
s = S(o, c)
a = s.box(140, 480, 800, 260, BLUE, "#0b1220"); s.pop(a, K(11), 0.4, 0.85); cue(K(11), "pop_1", -18)
at = s.tx(540, 590, "Big AI customer", 54, WHITE); s.fade(at, K(11, 0.05), 0.3)
at2 = s.tx(540, 680, "slows buying", 48, BLUE); s.fade(at2, K(11, 1.0), 0.3)
ar = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(540, 830, False, GOLD, 1.4)}</g>', "ar"); s.fade(ar, K(12, -0.2), 0.25)
b = s.box(140, 920, 800, 260, RED, "#160d10", glow=True); s.pop(b, K(12), 0.4, 0.85); cue(K(12), "land_1", -16)
bt = s.tx(540, 1030, "Chip sellers", 54, WHITE); s.fade(bt, K(12, 0.05), 0.3)
bt2 = s.tx(540, 1120, "get hit too", 54, RED); s.fade(bt2, K(12, 0.5), 0.3)

# 5  at the close: Nvidia -7.8%, similar to peers
o, c = c, K(18, -0.1)
s = S(o, c)
h = s.tx(540, 420, "At the close", 60, WHITE); s.fade(h, K(13), 0.35, y=10)
hbar(s, 520, "NVDA", 7.8, 9, RED, K(14), "−7.8%")
cue(K(14), "pop_2", -18)
hbar(s, 620, "AMD · AVGO", 7.5, 9, "#a33a46", K(15), "~−7 to −8%")
hbar(s, 720, "Chip index", 6.4, 9, "#a33a46", K(15, 0.4), "−6.4%")
q = s.box(110, 880, 860, 300, GREY, "#14171c"); s.pop(q, K(16), 0.4, 0.85); cue(K(16), "click_1", -20)
qm = s.num(200, 1080, "?", 130, GREY); s.fade(qm, K(16, 0.1), 0.3)
q1 = s.tx(300, 990, "Just the close?", 46, WHITE, anchor="start"); s.fade(q1, K(16, 0.1), 0.3)
q2 = s.tx(300, 1065, "You can't tell which part", 42, LBL, anchor="start"); s.fade(q2, K(17), 0.3)
q3 = s.tx(300, 1130, "was Nvidia's own problem", 42, GOLD, anchor="start"); s.fade(q3, K(17, 1.0), 0.3)

# 6  after the close: filing to delay the quarterly report
o, c = c, K(21, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Then, after the close...", 58, WHITE); s.fade(h, K(18), 0.35, y=10)
d = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 20px rgba(232,194,106,0.35))">{doc(440, 480, 1.0, GOLD, "10-Q")}</g>', "dc")
s.pop(d, K(19), 0.45, 0.6); cue(K(19), "pop_3", -18)
stp = s.raw(f'<g id="@ID@" style="opacity:0"><g transform="rotate(-10 560 690)"><path d="{rrect(360, 645, 400, 90, 14)}" fill="#000000aa" stroke="{RED}" stroke-width="7"/>'
            f'<text x="560" y="707" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="48" fill="{RED}">DELAYED</text></g></g>', "sp")
s.pop(stp, K(19, 0.9), 0.35, 1.6); cue(K(19, 0.9), "land_1", -14)
t1 = s.tx(540, 860, "Asked to delay its 10-Q", 54, WHITE); s.fade(t1, K(19, 0.4), 0.3, y=10)
cd = s.card(110, 920, 860, 150, BLUE); s.pop(cd, K(20), 0.35, 0.85, "0% 50%")
c1 = s.tx(160, 1012, "A filing due every quarter", 40, LBL, anchor="start"); s.fade(c1, K(20, 0.05), 0.3)

# 7  +5 days to 9 Dec; after-hours drop, >11% in total
o, c = c, K(25, -0.1)
s = S(o, c)
p = s.pill(540, 380, 560, "+5 more days", GOLD, 46); s.pop(p, K(21), 0.4, 0.6); cue(K(21), "click_1", -20)
cl = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="430" y="500" width="220" height="200" rx="20" fill="#10151c" stroke="{GOLD}" stroke-width="5"/>'
           f'<rect x="430" y="500" width="220" height="56" rx="16" fill="{GOLD}"/><text x="540" y="540" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="32" fill="#111">DEC</text>'
           f'<text x="540" y="665" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="100" fill="{GOLD}">9</text></g>', "cl")
s.pop(cl, K(22), 0.45, 0.6); cue(K(22), "bell_E5", -20)
CY0, CY1, PHI, PLO = 820, 1260, 152, 130
def py(v): return CY0 + (PHI - v) / (PHI - PLO) * (CY1 - CY0)
s.raw(f'<path d="{rrect(80, 780, 920, 520, 20)}" fill="#0c1016" stroke="#ffffff1a" stroke-width="2"/>')
s.label(110, 830, "NVDA · Dec 4", 26, LBL, 1, 800, 0.05, "start", "Kanit")
s.raw(f'<line x1="610" y1="800" x2="610" y2="1280" stroke="#ffffff30" stroke-width="2" stroke-dasharray="6 8"/>')
s.tx(620, 870, "After hours", 26, GREY, 1, 600, "start")
p1 = s.path(f"M 120 {py(150.6):.0f} L 200 {py(147.5):.0f} L 270 {py(148.4):.0f} L 340 {py(144.0):.0f} L 410 {py(142.2):.0f} L 480 {py(140.3):.0f} L 540 {py(141.0):.0f} L 610 {py(138.81):.0f}", "#ff8a95", 6)
s.draw(p1, K(23, -0.6), 0.8)
v1 = s.num(590, py(138.81) + 60, "$138.81 (−7.8%)", 28, "#ff8a95", anchor="end"); s.fade(v1, K(23, 0.1), 0.3)
p2 = s.path(f"M 610 {py(138.81):.0f} L 680 {py(136.2):.0f} L 740 {py(136.9):.0f} L 820 {py(134.1):.0f} L 900 {py(133.63):.0f}", RED, 8,
            style="filter:drop-shadow(0 0 10px rgba(255,77,94,0.8))")
s.draw(p2, K(23), 0.8); cue(K(23), "whoosh-short_1", -20)
v2 = s.num(960, py(133.63) + 50, "$133.63", 30, RED, anchor="end"); s.fade(v2, K(23, 0.7), 0.3)
tot = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(250, 1330, 580, 100, 50)}" fill="{RED}"/>'
            f'<text x="540" y="1398" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="52" fill="#fff">Over −11% total</text></g>', "to")
s.pop(tot, K(24), 0.45, 0.6); cue(K(24), "land_1", -14)

# 8  reason 1: independent investigation since 8 Nov (CEO / MegaSpeed)
o, c = c, K(30, -0.1)
s = S(o, c)
s.photo("assets/photos/huang.jpg", PX, 290, PW, 460, CR["huang"], o, c, focus="50% 35%")
h = s.pill(540, 790, 400, "Reason 1", GOLD, 44); s.pop(h, K(25), 0.4, 0.6); cue(K(25), "bell_G5", -20)
i1 = s.tx(540, 950, "Independent board probe", 50, WHITE); s.fade(i1, K(26), 0.3)
i2 = s.tx(540, 1010, "since Nov 8", 40, LBL); s.fade(i2, K(26, 1.2), 0.3)
cd = s.card(110, 1060, 860, 260, RED); s.pop(cd, K(27), 0.35, 0.85, "0% 50%"); cue(K(27), "pop_1", -20)
a1 = s.tx(160, 1130, "CEO Jensen Huang's relationship", 38, WHITE, anchor="start"); s.fade(a1, K(27, 0.05), 0.3)
a2 = s.tx(160, 1190, "with an ex-MegaSpeed executive", 38, LBL, anchor="start"); s.fade(a2, K(28), 0.3)
a3 = s.tx(160, 1265, "suspected chip route to China", 40, RED, anchor="start"); s.fade(a3, K(29), 0.3); cue(K(29), "tock_1", -18)
nb = s.tx(540, 1365, "Investigation ongoing · no conclusions", 28, GREY); s.fade(nb, K(29, 0.5), 0.3)

# 9  rest of the scope
o, c = c, K(33, -0.1)
s = S(o, c)
h = s.tx(540, 420, "What the probe covers", 56, WHITE); s.fade(h, K(30, -0.2), 0.3, y=10)
s.bullet(110, 500, 860, 140, GREY, "•", "CEO and ex-MegaSpeed exec", K(30, -0.1), 40, None)
s.bullet(110, 670, 860, 140, RED, "•", "Relationships with employees", K(30), 44, "pop_2")
s.bullet(110, 840, 860, 140, RED, "•", "A former head of sales", K(31), 44, "pop_3")
s.bullet(110, 1010, 860, 140, RED, "•", "Chip export-rule breaches?", K(32), 44, "pop_4")

# 10  reason 2: material weakness, but numbers stand
o, c = c, K(39, -0.1)
s = S(o, c)
h = s.pill(540, 380, 400, "Reason 2", GOLD, 44); s.pop(h, K(33), 0.4, 0.6); cue(K(33), "bell_G5", -20)
t = s.tx(540, 560, "Nvidia admitted...", 52, WHITE); s.fade(t, K(34), 0.3, y=10)
r = s.box(110, 610, 860, 280, RED, "#160d10", glow=True); s.pop(r, K(35), 0.4, 0.85); cue(K(35), "land_1", -16)
rt = s.tx(540, 710, "Internal controls have", 50, WHITE); s.fade(rt, K(35, 0.05), 0.3)
rt2 = s.tx(540, 800, "serious weaknesses", 62, RED); s.fade(rt2, K(35, 0.8), 0.3)
rt3 = s.label(540, 860, "MATERIAL WEAKNESS", 26, "#ff8a95", 0, 800, 0.2, "middle"); s.fade(rt3, K(35, 1.0), 0.3)
g = s.box(110, 950, 860, 280, GREEN, "#0d1612"); s.pop(g, K(36), 0.4, 0.85); cue(K(36), "click-confirm_1", -18)
gk = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="210" cy="1090" r="52" fill="none" stroke="{GREEN}" stroke-width="6"/>'
           f'<path d="M 185 1090 L 205 1112 L 240 1070" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>', "gk")
s.fade(gk, K(36, 0.1), 0.3)
gt = s.tx(300, 1060, "But it says the published", 42, WHITE, anchor="start"); s.fade(gt, K(37), 0.3)
gt2 = s.tx(300, 1135, "numbers are still correct", 46, GREEN, anchor="start"); s.fade(gt2, K(38), 0.3)

# 11  what shareholders should worry about
o, c = c, K(47, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Risks for shareholders?", 56, WHITE); s.fade(h, K(39), 0.35, y=10)
s.bullet(110, 500, 860, 170, GOLD, "1", "Trust in the numbers", K(40, 0.3), 46, "bell_E5")
c2 = s.bullet(110, 700, 860, 200, GOLD, "2", "If export rules were broken", K(42, 0.6), 46, "bell_G5")
f2 = s.tx(220, 870, "→ possible fines", 40, RED, anchor="start"); s.fade(f2, K(44), 0.3)
s.bullet(110, 930, 860, 170, GOLD, "3", "It may not stop at the CEO", K(45, 0.6), 42, "bell_C5")

# 12  Nasdaq notice if still late
o, c = c, K(49, -0.1)
s = S(o, c)
s.photo("assets/photos/nasdaq.jpg", PX, 290, PW, 600, CR["nasdaq"], o, c, focus="50% 40%")
h = s.tx(540, 990, "If it's late again...", 54, WHITE); s.fade(h, K(47), 0.35, y=10)
ev = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(150, 1060, 780, 230, 22)}" fill="#160d10" stroke="{RED}" stroke-width="4"/>'
           f'<rect x="200" y="1110" width="170" height="120" rx="12" fill="none" stroke="{RED}" stroke-width="6"/>'
           f'<path d="M 200 1115 L 285 1180 L 370 1115" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>'
           f'<text x="410" y="1160" font-family="Montserrat" font-weight="700" font-size="44" fill="{WHITE}">Nasdaq sends a</text>'
           f'<text x="410" y="1230" font-family="Montserrat" font-weight="700" font-size="50" fill="{RED}">warning letter</text></g>', "ev")
s.pop(ev, K(48), 0.45, 0.7); cue(K(48), "land-light_1", -16)

# 13  Super Micro 2024 precedent
o, c = c, K(54, -0.1)
s = S(o, c)
h = s.tx(540, 410, "Lesson: Super Micro, 2024", 52, GOLD); s.fade(h, K(49), 0.35, y=10)
B = 600
for j, (lab, pct, k, k2) in enumerate((("Late filing", 25, 50, 51), ("Auditor quits", 33, 52, 53))):
    y = 480 + j * 420
    cd = s.box(110, y, 860, 380, RED, "#160d10", glow=j == 1); s.pop(cd, K(k), 0.4, 0.85); cue(K(k), "pop_" + str(j + 1), -18)
    lt = s.tx(160, y + 80, lab, 50, WHITE, anchor="start"); s.fade(lt, K(k, 0.05), 0.3)
    bw = 700 * pct / 35
    bb = s.raw(f'<rect id="@ID@" x="160" y="{y + 130}" width="{bw:.0f}" height="90" rx="14" fill="{RED}"/>', "bb")
    tl(f'tl.fromTo("#{bb}", {{scaleX: 0.02, transformOrigin: "0% 50%"}}, {{scaleX: 1, duration: 0.8, ease: "power2.in", immediateRender: true}}, {K(k2):.3f});')
    v = s.tx(180 + bw, y + 300, f"−{pct}%" + ("+" if j == 0 else ""), 72, RED, anchor="end"); s.pop(v, K(k2, 0.6), 0.4, 0.6, "100% 50%"); cue(K(k2, 0.6), "land_1", -14)
    sub = s.tx(160, y + 345, "intraday" if j == 0 else "in one day", 36, LBL, anchor="start"); s.fade(sub, K(k2, 0.6), 0.3)

# 14  what to watch: not headlines, but auditor + filing
o, c = c, K(57, -0.1)
s = S(o, c)
h = s.tx(540, 420, "What to watch", 60, WHITE); s.fade(h, K(54), 0.35, y=10)
hd = s.box(190, 480, 700, 130, GREY, "#14171c"); s.pop(hd, K(54, 0.6), 0.35, 0.85)
hdt = s.tx(540, 565, "Headlines", 52, LBL); s.fade(hdt, K(54, 0.65), 0.3)
xs = s.path("M 220 545 H 860", RED, 8); s.draw(xs, K(54, 1.4), 0.35); cue(K(54, 1.4), "tock_1", -18)
for j, (txt, k) in enumerate((("Does the auditor stay?", 55), ("Is the filing on time?", 56))):
    y = 700 + j * 220
    b = s.box(110, y, 860, 180, GOLD, "#14110a"); s.pop(b, K(k), 0.4, 0.85); cue(K(k), "bell_E5" if j == 0 else "bell_G5", -20)
    cb = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="160" y="{y + 55}" width="70" height="70" rx="14" fill="none" stroke="{GOLD}" stroke-width="6"/></g>', "cb")
    s.fade(cb, K(k, 0.05), 0.3)
    t = s.tx(270, y + 108, txt, 50, WHITE, anchor="start"); s.fade(t, K(k, 0.1), 0.3)

# 15  now: PwC still the auditor; watch 9 Dec
o, c = c, K(60, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Right now", 60, WHITE); s.fade(h, K(57), 0.35, y=10)
g = s.box(110, 490, 860, 260, GREEN, "#0d1612"); s.pop(g, K(58), 0.4, 0.85); cue(K(58), "click-confirm_1", -18)
gk = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="220" cy="620" r="56" fill="none" stroke="{GREEN}" stroke-width="6"/>'
           f'<path d="M 192 620 L 214 644 L 252 598" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>', "gk")
s.fade(gk, K(58, 0.1), 0.3)
gt = s.label(320, 600, "PwC", 60, GREEN, 0, 800, 0.02, "start"); s.fade(gt, K(58, 0.1), 0.3)
gt2 = s.tx(320, 680, "is still Nvidia's auditor", 40, WHITE, anchor="start"); s.fade(gt2, K(58, 0.5), 0.3)
cl = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="430" y="820" width="220" height="200" rx="20" fill="#10151c" stroke="{GOLD}" stroke-width="5"/>'
           f'<rect x="430" y="820" width="220" height="56" rx="16" fill="{GOLD}"/><text x="540" y="860" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="32" fill="#111">DEC</text>'
           f'<text x="540" y="985" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="100" fill="{GOLD}">9</text></g>', "cl")
s.pop(cl, K(59), 0.45, 0.6); cue(K(59), "bell_C5", -20)
q = s.tx(540, 1110, "Filed on time?", 64, GOLD); s.fade(q, K(59, 0.8), 0.3, y=10)

k_ord = outro(60, 63, 64)
write("otm-nvidia-en", "mix_nvidia_en", "Stock news · Nvidia (NVDA)", "Dec 4, 2026 (US time)", k_ord)
