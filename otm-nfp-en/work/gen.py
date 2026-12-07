"""OTM "US November jobs: -6,000" (English news reel, Instagram Reels only, black theme). English narration (Higgsfield
text2speech_v2, ElevenLabs engine, preset voice "John", sped up 1.1x). Photos from Wikimedia Commons (see CREDITS.md);
the rest is drawn. Helpers live in otmlib.py."""
from otmlib import *
import otmlib as L

L.init(__file__)


def person(x, y, col, s=1.0):
    return (f'<circle cx="{x}" cy="{y - 18 * s}" r="{15 * s}" fill="{col}"/>'
            f'<path d="M {x - 26 * s} {y + 32 * s} Q {x - 26 * s} {y + 4 * s} {x} {y + 4 * s} Q {x + 26 * s} {y + 4 * s} {x + 26 * s} {y + 32 * s} Z" fill="{col}"/>')


def tile(s, x, y, w, sym, name, up, col, t, k=1, h=200):
    tb = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(x, y, w, h, 20)}" fill="#10151c" stroke="{col}" stroke-width="3"/>'
               f'<circle cx="{x + w / 2 - 40}" cy="{y + 80}" r="44" fill="none" stroke="{col}" stroke-width="4"/>'
               f'<text x="{x + w / 2 - 40}" y="{y + 96}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{42 if len(sym) == 1 else 34}" fill="{col}">{sym}</text>'
               f'{arrow(x + w / 2 + 50, y + 80, up, GREEN if up else RED, 1.1)}'
               f'<text x="{x + w / 2}" y="{y + 172}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="34" fill="{WHITE}">{name}</text></g>', "tb")
    s.pop(tb, t, 0.4, 0.6); cue(t, "pop_" + str(k), -18)
    return tb


# 1  headline: -6,000
c = K(3, -0.1)
s = S(0, c, first=True)
s.photo("assets/photos/hiring.jpg", PX, 290, PW, 620, "Photo: DiscoA340 · CC0", 0, c, tag="BREAKING", focus="50% 50%")
t = s.tx(540, 1030, "US jobs, November", 62, WHITE); s.fade(t, K(1), 0.35, y=12)
n = s.num(540, 1200, "−6,000", 140, RED); s.pop(n, K(2), 0.5, 0.6); cue(K(2), "land_1", -14)
u = s.tx(540, 1290, "jobs (negative)", 46, LBL); s.fade(u, K(2, 0.3), 0.3)

# 2  expected vs actual; gold / dollar / yields move together
o, c = c, K(9, -0.1)
s = S(o, c)
h = s.tx(540, 400, "Expected vs actual", 54, WHITE); s.fade(h, K(3), 0.3, y=10)
Z = 830
s.raw(f'<line x1="140" y1="{Z}" x2="940" y2="{Z}" stroke="#ffffff50" stroke-width="3"/>')
s.num(130, Z + 10, "0", 28, GREY, 1, "end")
eb = s.raw(f'<rect id="@ID@" x="250" y="{Z - 300}" width="220" height="300" rx="12" fill="{GREEN}" style="opacity:0"/>', "eb")
tl(f'tl.fromTo("#{eb}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 100%"}}, {{opacity: 0.9, scaleY: 1, duration: 0.6, ease: "power2.out", immediateRender: false}}, {K(3, 0.4):.3f});')
et = s.tx(360, Z - 320, "+80K+", 42, GREEN); s.fade(et, K(3, 0.8), 0.3)
el = s.tx(360, Z + 60, "Expected", 38, LBL); s.fade(el, K(3, 0.4), 0.3)
ab = s.raw(f'<rect id="@ID@" x="610" y="{Z}" width="220" height="22" rx="6" fill="{RED}" style="opacity:0"/>', "ab")
tl(f'tl.fromTo("#{ab}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 0%"}}, {{opacity: 1, scaleY: 1, duration: 0.4, ease: "power2.out", immediateRender: false}}, {K(3, 1.4):.3f});')
at = s.num(720, Z + 90, "−6,000", 44, RED); s.fade(at, K(3, 1.5), 0.3); cue(K(3, 1.5), "tock_1", -16)
al = s.tx(720, Z + 140, "Actual", 38, LBL); s.fade(al, K(3, 1.5), 0.3)
nt = s.tx(540, 1080, "One night, all three moved", 50, WHITE); s.fade(nt, K(4), 0.3, y=10)
tile(s, 100, 1140, 280, "Au", "Gold", True, GOLD, K(5), 1)
tile(s, 400, 1140, 280, "$", "Dollar", False, GOLD, K(6), 2)
tile(s, 700, 1140, 280, "%", "Yields", False, GOLD, K(7), 3)

# 3  what NFP is; when it comes out
o, c = c, K(14, -0.1)
s = S(o, c)
s.photo("assets/photos/dol.jpg", PX, 290, PW, 560, "Photo: US Department of Labor · CC BY 2.0", o, c, focus="50% 50%")
e = s.label(540, 945, "NONFARM PAYROLLS", 46, GOLD, 0, 800, 0.12, "middle"); s.fade(e, K(10), 0.35, y=10); cue(K(10), "click_1", -20)
th = s.tx(540, 1015, "Jobs outside farming", 50, WHITE); s.fade(th, K(11), 0.3)
cd1 = s.box(110, 1080, 420, 250, GOLD, "#14110a"); s.pop(cd1, K(12), 0.4, 0.8); cue(K(12), "pop_1", -20)
cal = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="270" y="1110" width="100" height="90" rx="12" fill="none" stroke="{GOLD}" stroke-width="5"/>'
            f'<rect x="270" y="1110" width="100" height="26" rx="8" fill="{GOLD}"/><text x="320" y="1188" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="{GOLD}">1</text></g>', "ca")
s.fade(cal, K(12, 0.1), 0.3)
c1t = s.tx(320, 1280, "First Friday", 40, WHITE); s.fade(c1t, K(12, 0.2), 0.3)
cd2 = s.box(550, 1080, 420, 250, BLUE, "#0b1220"); s.pop(cd2, K(13), 0.4, 0.8); cue(K(13), "pop_2", -20)
ck = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="760" cy="1155" r="46" fill="none" stroke="{BLUE}" stroke-width="5"/>'
           f'<path d="M 760 1155 V 1125 M 760 1155 L 740 1175" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/></g>', "ck")
s.fade(ck, K(13, 0.1), 0.3)
c2t = s.num(760, 1265, "8:30 AM", 50, BLUE); s.fade(c2t, K(13, 0.2), 0.3)
c2u = s.tx(760, 1310, "Eastern time", 30, LBL); s.fade(c2u, K(13, 0.3), 0.3)

# 4  covers ~80% of workers
o, c = c, K(19, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Covers about", 56, WHITE); s.fade(h, K(14), 0.35, y=10)
pc = s.num(540, 570, "~80%", 120, GOLD); s.pop(pc, K(14, 1.2), 0.45, 0.6); cue(K(14, 1.2), "bell_E5", -20)
for j in range(10):
    x = 135 + j * 90
    col = GOLD if j < 8 else "#3a3f47"
    pp = s.raw(f'<g id="@ID@" style="opacity:0">{person(x, 700, col, 1.3)}</g>', "pp")
    s.fade(pp, K(14, 0.4 + j * 0.07), 0.2)
pl = s.tx(540, 820, "of US workers", 40, LBL); s.fade(pl, K(14, 1.5), 0.3)
cats = [("Offices", 15), ("Factories", 16), ("Shops", 17), ("Hospitals", 18)]
icons = [
    lambda x, y: f'<rect x="{x - 34}" y="{y - 50}" width="68" height="90" rx="6" fill="none" stroke="{GOLD}" stroke-width="5"/>' + "".join(
        f'<rect x="{x - 22 + (q % 2) * 26}" y="{y - 38 + (q // 2) * 24}" width="18" height="14" fill="{GOLD}"/>' for q in range(6)),
    lambda x, y: f'<path d="M {x - 50} {y + 40} V {y - 10} L {x - 20} {y + 10} V {y - 10} L {x + 10} {y + 10} V {y - 50} H {x + 40} V {y + 40} Z" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>',
    lambda x, y: f'<path d="M {x - 50} {y - 20} L {x - 40} {y - 50} H {x + 40} L {x + 50} {y - 20} Z" fill="{GOLD}"/><rect x="{x - 42}" y="{y - 20}" width="84" height="60" fill="none" stroke="{GOLD}" stroke-width="5"/><rect x="{x - 12}" y="{y + 5}" width="24" height="35" fill="{GOLD}"/>',
    lambda x, y: f'<rect x="{x - 45}" y="{y - 45}" width="90" height="90" rx="14" fill="none" stroke="{GOLD}" stroke-width="5"/><path d="M {x} {y - 25} V {y + 25} M {x - 25} {y} H {x + 25}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>',
]
for j, ((nm, k), ic) in enumerate(zip(cats, icons)):
    x = 105 + (j % 2) * 445; y = 900 + (j // 2) * 250
    b = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(x, y, 425, 220, 20)}" fill="#10151c" stroke="#ffffff25" stroke-width="2"/>'
              f'{ic(x + 110, y + 110)}<text x="{x + 300}" y="{y + 124}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="40" fill="{WHITE}">{nm}</text></g>', "ct")
    s.pop(b, K(k), 0.35, 0.7); cue(K(k), "pop_" + str(j + 1), -20)

# 5  jobs -> pay -> spending -> engine
o, c = c, K(24, -0.1)
s = S(o, c)
h = s.tx(540, 400, "Why it matters", 62, WHITE); s.fade(h, K(19), 0.35, y=10)
steps = [("People have jobs", K(20)), ("They earn paychecks", K(20, 0.9)), ("They spend", K(21, 0.9)), ("The economy's main engine", K(23))]
for j, (txt, t0) in enumerate(steps):
    y = 470 + j * 250
    last = j == 3
    b = s.box(140, y, 800, 170, GOLD if last else "#ffffff50", "#14110a" if last else "#10151c", glow=last)
    s.pop(b, t0, 0.35, 0.85); cue(t0, "bell_G5" if last else "tick-crisp_" + str(j + 1), -20)
    tt = s.tx(540, y + 105, txt, 54 if not last else 50, GOLD if last else WHITE); s.fade(tt, t0 + 0.05, 0.3)
    if j:
        a = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(540, y - 40, False, GOLD, 0.9)}</g>', "ar"); s.fade(a, t0 - 0.1, 0.2)

# 6  the Fed's two jobs
o, c = c, K(28, -0.1)
s = S(o, c)
s.photo("assets/photos/eccles.jpg", PX, 290, PW, 520, "Photo: Federal Reserve · public domain", o, c, focus="50% 40%")
h = s.tx(540, 900, "The Fed's 2 jobs", 62, WHITE); s.fade(h, K(24), 0.35, y=10)
s.bullet(110, 950, 860, 120, GREEN, "1", "Keep people employed", K(25), 46)
s.bullet(110, 1090, 860, 120, RED, "2", "Keep prices in check", K(26), 44, "pop_3")
r = s.pill(540, 1250, 720, "A key input for rates", GOLD, 42); s.pop(r, K(27), 0.4, 0.6); cue(K(27), "bell_E5", -20)

# 7  how to read #1: surprise vs expectation
o, c = c, K(33, -0.1)
s = S(o, c)
h = s.tx(540, 400, "How to read it: #1", 58, GOLD); s.fade(h, K(28), 0.35, y=10)
d = s.tx(540, 490, "Don't just read the number", 54, WHITE); s.fade(d, K(29), 0.3)
B = 1150
s.raw(f'<line x1="160" y1="{B}" x2="920" y2="{B}" stroke="#ffffff40" stroke-width="3"/>')
eb = s.raw(f'<rect id="@ID@" x="230" y="{B - 420}" width="230" height="420" rx="12" fill="#3a3f47" style="opacity:0"/>', "eb")
tl(f'tl.fromTo("#{eb}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 100%"}}, {{opacity: 1, scaleY: 1, duration: 0.5, ease: "power2.out", immediateRender: false}}, {K(30):.3f});')
ebl = s.tx(345, B + 55, "Expected", 38, LBL); s.fade(ebl, K(30), 0.3)
ab = s.raw(f'<rect id="@ID@" x="620" y="{B - 160}" width="230" height="160" rx="12" fill="{RED}" style="opacity:0"/>', "ab")
tl(f'tl.fromTo("#{ab}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 100%"}}, {{opacity: 1, scaleY: 1, duration: 0.5, ease: "power2.out", immediateRender: false}}, {K(30, 0.8):.3f});')
abl = s.tx(735, B + 55, "Actual", 38, LBL); s.fade(abl, K(30, 0.8), 0.3)
gl = s.raw(f'<line id="@ID@" x1="230" y1="{B - 420}" x2="900" y2="{B - 420}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8" style="opacity:0"/>', "gl"); s.fade(gl, K(31), 0.3)
br = s.path(f"M 880 {B - 410} Q 920 {B - 410} 920 {B - 370} V {B - 210} Q 920 {B - 170} 880 {B - 170}", GOLD, 6); s.draw(br, K(31), 0.4)
sp = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(600, B - 330, 270, 70, 14)}" fill="{GOLD}"/>'
           f'<text x="735" y="{B - 282}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="40" fill="#111">Surprise</text></g>', "sp")
s.pop(sp, K(31, 0.2), 0.35, 0.6); cue(K(31, 0.2), "bell_C5", -20)
jm = s.tx(540, B + 180, "This gap moves prices", 52, GOLD); s.fade(jm, K(32), 0.3, y=10)
zz = s.path(f"M 200 {B + 300} L 400 {B + 290} L 450 {B + 230} L 500 {B + 330} L 560 {B + 250} L 880 {B + 260}", GOLD, 6); s.draw(zz, K(32, 0.3), 0.6)
cue(K(32, 0.3), "whoosh-short_1", -22)

# 8  how to read #2: three more numbers
o, c = c, K(38, -0.1)
s = S(o, c)
h = s.tx(540, 400, "How to read it: #2", 58, GOLD); s.fade(h, K(33), 0.35, y=10)
d = s.tx(540, 490, "Check 3 more numbers", 50, WHITE); s.fade(d, K(34), 0.3)
s.bullet(110, 570, 860, 150, BLUE, "1", "Last month's revision", K(35), 44, "pop_1")
s.bullet(110, 750, 860, 150, BLUE, "2", "Unemployment", K(36), 48, "pop_2")
s.bullet(110, 930, 860, 150, BLUE, "3", "Wages", K(37), 48, "pop_3")

# 9  weaker than expected -> yields down, dollar down, gold up
o, c = c, K(43, -0.1)
s = S(o, c)
h = s.tx(540, 420, "If jobs miss", 60, RED); s.fade(h, K(38), 0.35, y=10)
a = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(540, 520, False, GOLD, 1.0)}</g>', "ar"); s.fade(a, K(39), 0.2)
f = s.box(140, 580, 800, 150, GOLD, "#14110a"); s.pop(f, K(39), 0.35, 0.85); cue(K(39), "click_1", -20)
ft = s.tx(540, 650, "The market often thinks", 36, LBL); s.fade(ft, K(39, 0.05), 0.3)
ft2 = s.tx(540, 705, "the Fed can ease up", 48, GOLD); s.fade(ft2, K(39, 0.4), 0.3)
tile(s, 100, 820, 280, "%", "Yields", False, GOLD, K(40), 1, 220)
tile(s, 400, 820, 280, "$", "Dollar", False, GOLD, K(41), 2, 220)
tile(s, 700, 820, 280, "Au", "Gold", True, GOLD, K(42), 3, 220)

# 10  this time
o, c = c, K(48, -0.1)
s = S(o, c)
s.photo("assets/photos/goldbars.jpg", PX, 290, PW, 420, "Photo: Stevebidmead · CC0", o, c, focus="50% 60%")
h = s.tx(540, 800, "That's what happened", 58, WHITE); s.fade(h, K(43), 0.35, y=10)
rows = [("10-year yield", "Fell", False, 44), ("Dollar", "Weaker", False, 45), ("Gold", "~+2.5%", True, 46), ("Unemployment", "4.0%", None, 47)]
for j, (nm, v, up, k) in enumerate(rows):
    y = 850 + j * 140
    col = GREY if up is None else (GREEN if up else RED)
    cd = s.card(110, y, 860, 120, col); s.pop(cd, K(k), 0.35, 0.85, "0% 50%"); cue(K(k), "tick-crisp_" + str(j % 3 + 1), -20)
    t1 = s.tx(160, y + 76, nm, 44, WHITE, anchor="start"); s.fade(t1, K(k, 0.05), 0.3)
    if up is not None:
        ar = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(620, y + 60, up, col, 0.9)}</g>', "ar"); s.fade(ar, K(k, 0.1), 0.3)
    t2 = s.tx(920, y + 78, v, 48, col if up is not None else LBL, anchor="end"); s.fade(t2, K(k, 0.15), 0.3)

# 11  too weak flips the story
o, c = c, K(52, -0.1)
s = S(o, c)
h = s.tx(540, 420, "But if it's too weak...", 62, WHITE); s.fade(h, K(48), 0.35, y=10)
fl = s.tx(540, 510, "The story flips", 50, GOLD); s.fade(fl, K(49), 0.3); cue(K(49), "whoosh-short_2", -20)
g = s.box(110, 580, 860, 220, GREEN, "#0d1612"); s.pop(g, K(50), 0.4, 0.85)
gt1 = s.tx(540, 670, "Cheer: maybe no hike", 46, GREEN); s.fade(gt1, K(50, 0.05), 0.3)
gt2 = s.tx(540, 750, "(the cheering stops)", 36, LBL); s.fade(gt2, K(50, 0.8), 0.3)
xs = s.path("M 150 690 H 930", RED, 7); s.draw(xs, K(50, 1.0), 0.35); cue(K(50, 1.0), "tock_1", -18)
tl(f'tl.to("#{g}, #{gt1}, #{gt2}", {{opacity: 0.4, duration: 0.3}}, {K(51):.3f});')
r = s.box(110, 860, 860, 300, RED, "#160d10", glow=True); s.pop(r, K(51), 0.45, 0.8); cue(K(51), "land_1", -16)
rt1 = s.tx(540, 980, "Fear instead:", 46, LBL); s.fade(rt1, K(51, 0.1), 0.3)
rt2 = s.tx(540, 1080, "Recession", 76, RED); s.fade(rt2, K(51, 0.3), 0.3)

# 12  "just right" number
o, c = c, K(55, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Markets like \"just right\"", 56, WHITE); s.fade(h, K(52), 0.35, y=10)
GX, GY, GR = 540, 960, 340
segs = [(180, 240, BLUE, "Too cold"), (240, 300, GREEN, "Just right"), (300, 360, RED, "Too hot")]
import math
for j, (a0, a1, col, nm) in enumerate(segs):
    p0 = (GX + GR * math.cos(math.radians(a0)), GY + GR * math.sin(math.radians(a0)))
    p1 = (GX + GR * math.cos(math.radians(a1)), GY + GR * math.sin(math.radians(a1)))
    arc = s.path(f"M {p0[0]:.0f} {p0[1]:.0f} A {GR} {GR} 0 0 1 {p1[0]:.0f} {p1[1]:.0f}", col, 46, style="stroke-linecap:butt")
    s.draw(arc, K(52, 0.3 + j * 0.25), 0.4)
    lx, ly = [(GX - GR, GY + 80), (GX, GY - GR - 60), (GX + GR, GY + 80)][j]  # under the arc ends / above the top
    lt = s.tx(lx, ly, nm, 38, col); s.fade(lt, K(52, 0.5 + j * 0.25), 0.3)
nd = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M {GX - 12} {GY} L {GX} {GY - GR + 60} L {GX + 12} {GY} Z" fill="{WHITE}"/><circle cx="{GX}" cy="{GY}" r="22" fill="{WHITE}"/></g>', "nd")
s.fade(nd, K(52, 1.0), 0.2)
tl(f'tl.fromTo("#{nd}", {{rotation: -80, svgOrigin: "{GX} {GY}"}}, {{rotation: 0, duration: 1.0, ease: "elastic.out(1, 0.5)", immediateRender: false}}, {K(52, 1.0):.3f});')
cue(K(52, 1.0), "bell_E5", -20)
k1 = s.tx(540, 1150, "The economy keeps going", 48, GREEN); s.fade(k1, K(53), 0.3, y=10)
k2 = s.tx(540, 1225, "Not so hot the Fed brakes", 48, WHITE); s.fade(k2, K(54), 0.3, y=10)

# 13  problem: inflation above 2%, hike expected
o, c = c, K(58, -0.1)
s = S(o, c)
h = s.tx(540, 420, "The problem...", 62, WHITE); s.fade(h, K(55), 0.35, y=10)
B = 1000
tg = 760
s.raw(f'<line x1="160" y1="{B}" x2="920" y2="{B}" stroke="#ffffff40" stroke-width="3"/>')
ib = s.raw(f'<rect id="@ID@" x="330" y="{B - 400}" width="240" height="400" rx="12" fill="{RED}" style="opacity:0"/>', "ib")
tl(f'tl.fromTo("#{ib}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 100%"}}, {{opacity: 1, scaleY: 1, duration: 0.6, ease: "power2.out", immediateRender: false}}, {K(56):.3f});')
ibl = s.tx(450, B + 55, "Inflation", 42, LBL); s.fade(ibl, K(56), 0.3)
tln = s.raw(f'<g id="@ID@" style="opacity:0"><line x1="200" y1="{tg}" x2="900" y2="{tg}" stroke="{GREEN}" stroke-width="4" stroke-dasharray="14 10"/>'
            f'<text x="890" y="{tg - 18}" text-anchor="end" font-family="Montserrat" font-weight="700" font-size="38" fill="{GREEN}">2% target</text></g>', "tg")
s.fade(tln, K(56, 0.5), 0.3); cue(K(56, 0.5), "tick-crisp_1", -20)
ov = s.tx(600, 640, "Still above target", 40, RED, anchor="start"); s.fade(ov, K(56, 0.9), 0.3)
bx = s.box(110, 1120, 860, 180, GOLD, "#14110a", glow=True); s.pop(bx, K(57), 0.4, 0.85); cue(K(57), "land-light_1", -16)
bt = s.tx(540, 1190, "The market still expects", 40, LBL); s.fade(bt, K(57, 0.05), 0.3)
bt2 = s.tx(540, 1260, "a Fed hike this time", 52, GOLD); s.fade(bt2, K(57, 0.5), 0.3)

# 14  the pair the market hates most
o, c = c, K(61, -0.1)
s = S(o, c)
l1 = s.box(90, 420, 430, 360, BLUE, "#0b1220"); s.pop(l1, K(58), 0.4, 0.8); cue(K(58), "pop_1", -18)
l1a = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(305, 560, False, RED, 2.0)}</g>', "l1"); s.fade(l1a, K(58, 0.1), 0.3)
l1t = s.tx(305, 720, "Jobs slowing", 44, WHITE); s.fade(l1t, K(58, 0.1), 0.3)
pl = s.num(540, 630, "+", 80, WHITE); s.fade(pl, K(59), 0.2)
r1 = s.box(560, 420, 430, 360, RED, "#160d10"); s.pop(r1, K(59), 0.4, 0.8); cue(K(59), "pop_2", -18)
r1a = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(775, 570, True, RED, 2.0)}</g>', "r1"); s.fade(r1a, K(59, 0.1), 0.3)
r1t = s.tx(775, 720, "Rates rising", 44, WHITE); s.fade(r1t, K(59, 0.1), 0.3)
eq = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(540, 870, False, GOLD, 1.0)}</g>', "eq"); s.fade(eq, K(60), 0.2)
w = s.box(110, 940, 860, 220, RED, "#160d10", glow=True); s.pop(w, K(60, 0.1), 0.45, 0.8); cue(K(60, 0.1), "land_1", -14)
wt = s.tx(540, 1030, "The pair markets", 46, LBL); s.fade(wt, K(60, 0.2), 0.3)
wt2 = s.tx(540, 1115, "hate most", 66, RED); s.fade(wt2, K(60, 0.5), 0.3)

# 15  watch the Fed decision
o, c = c, K(65, -0.1)
s = S(o, c)
s.photo("assets/photos/eccles.jpg", PX, 290, PW, 520, "Photo: Federal Reserve · public domain", o, c, focus="40% 50%")
h = s.tx(540, 900, "Watch: Fed rate decision", 56, WHITE); s.fade(h, K(61), 0.35, y=10); cue(K(61), "click-confirm_1", -18)
d = s.pill(540, 950, 640, "Wed, Dec 9 · 2 PM ET", GOLD, 44); s.pop(d, K(62), 0.4, 0.6); cue(K(62), "bell_G5", -20)
d2 = s.tx(540, 1100, "This Wednesday", 36, LBL); s.fade(d2, K(63), 0.3)
q = s.box(110, 1150, 860, 170, BLUE, "#0b1220"); s.pop(q, K(64), 0.4, 0.85); cue(K(64), "pop_3", -20)
qt = s.tx(540, 1255, "Any word on weaker jobs?", 48, WHITE); s.fade(qt, K(64, 0.05), 0.3)

k_ord = outro(65, 68, 69)
write("otm-nfp-en", "mix_nfp_en", "Macro news · US jobs (NFP)", "Released Dec 4, 2026", k_ord)
