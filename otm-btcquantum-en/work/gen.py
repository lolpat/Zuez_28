"""OTM "Bitcoin falls on quantum/AI key fear" (English news reel, Instagram Reels only, black theme). English narration
(Higgsfield text2speech_v2, ElevenLabs engine, preset voice "John", sped up 1.1x). Photos from Wikimedia Commons (see
CREDITS.md); the rest is drawn. Helpers live in otmlib.py."""
from otmlib import *
import otmlib as L

L.init(__file__)
TOTAL = L.TOTAL

def lock(x, y, s, col, open_=False):
    """Padlock centred at x,y (body 120x100 * s)."""
    sh = (f"M {x - 34 * s} {y - 20 * s} V {y - 62 * s} A {34 * s} {34 * s} 0 0 1 {x + 34 * s} {y - 62 * s} V {y - 40 * s}" if open_ else
          f"M {x - 34 * s} {y - 20 * s} V {y - 62 * s} A {34 * s} {34 * s} 0 0 1 {x + 34 * s} {y - 62 * s} V {y - 20 * s}")
    return (f'<path d="{sh}" fill="none" stroke="{col}" stroke-width="{12 * s}" stroke-linecap="round"/>'
            f'<path d="{rrect(x - 60 * s, y - 24 * s, 120 * s, 100 * s, 16 * s)}" fill="{col}"/>'
            f'<circle cx="{x}" cy="{y + 18 * s}" r="{11 * s}" fill="#000"/><rect x="{x - 4 * s}" y="{y + 20 * s}" width="{8 * s}" height="{26 * s}" fill="#000"/>')

def key(x, y, s, col):
    """Key, bow centred at x,y, pointing right."""
    return (f'<circle cx="{x}" cy="{y}" r="{38 * s}" fill="none" stroke="{col}" stroke-width="{12 * s}"/>'
            f'<path d="M {x + 38 * s} {y} H {x + 170 * s} M {x + 140 * s} {y} V {y + 34 * s} M {x + 112 * s} {y} V {y + 26 * s}" fill="none" stroke="{col}" stroke-width="{12 * s}" stroke-linecap="round"/>')

def coin(x, y, r, col=GOLD, sym="₿"):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#1a1508" stroke="{col}" stroke-width="{max(3, r // 10)}"/>'
            f'<text x="{x}" y="{y + r * 0.36:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{r * 1.05:.0f}" fill="{col}">{sym}</text>')

# 1  "บิตคอยน์ร่วงจากเกือบหกหมื่นดอลลาร์ เหลือราวสี่หมื่นสี่พัน ในไม่กี่วัน"
c = K(3, -0.1)
s = S(0, c, first=True)
s.photo("assets/photos/btccoin.jpg", PX, 290, PW, 640, "Photo: Shixart1985 · CC BY 2.0", 0, c, tag="BREAKING", focus="50% 45%")
t = s.tx(540, 1070, "Bitcoin plunges", 76, WHITE); s.fade(t, 0.1, 0.4, y=12)
a = s.num(330, 1215, "$59K", 84, LBL); s.fade(a, K(0, 1.0), 0.3)
st = s.path("M 220 1185 H 440", RED, 7); s.draw(st, K(1, -0.2), 0.3)
ar = s.raw(f'<g id="@ID@" style="opacity:0">{arrow(540, 1190, False, RED, 1.2)}</g>', "ar"); s.pop(ar, K(1, -0.1), 0.3, 0.4)
b = s.num(760, 1215, "$44K", 92, RED); s.pop(b, K(1), 0.45, 0.6); cue(K(1), "land_1", -14)
p = s.pill(540, 1290, 380, "in just days", GOLD, 40); s.pop(p, K(2), 0.4, 0.6); cue(K(2), "bell_E5", -20)

# 2  "ทั้งที่ยังไม่มีใครถูกแฮ็กเลย มันร่วงเพราะกลัวว่าจะมีคนแฮ็กได้"
o, c = c, K(5, -0.1)
s = S(o, c)
lk = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 24px rgba(61,220,151,0.5))">{lock(540, 640, 2.2, GREEN)}</g>', "lk")
s.pop(lk, K(3), 0.5, 0.6); cue(K(3), "click-confirm_1", -18)
t1 = s.tx(540, 960, "Nobody was hacked", 64, GREEN); s.fade(t1, K(3, 0.15), 0.35, y=10)
bx = s.box(110, 1050, 860, 260, RED, "#160d10", glow=True); s.pop(bx, K(4), 0.4, 0.85); cue(K(4), "land-light_1", -16)
t2 = s.tx(540, 1150, "It fell on \"fear\"", 64, RED); s.fade(t2, K(4, 0.1), 0.3)
t3 = s.tx(540, 1240, "that someone could", 54, WHITE); s.fade(t3, K(4, 0.6), 0.3)

# 3  "ความปลอดภัยของบิตคอยน์อยู่ที่กุญแจลับ ใครถือกุญแจ คนนั้นโอนเหรียญได้"
o, c = c, K(8, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Bitcoin's security", 56, LBL); s.fade(h, K(5), 0.35, y=10)
ky = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 20px rgba(232,194,106,0.55))">{key(330, 640, 1.8, GOLD)}</g>', "ky")
s.pop(ky, K(5, 0.6), 0.5, 0.5, "30% 50%"); cue(K(5, 0.6), "bell_G5", -20)
kt = s.tx(540, 850, "Private key", 84, GOLD); s.fade(kt, K(5, 0.9), 0.35)
ke = s.label(540, 910, "KEEP IT SECRET", 30, GREY, 0, 800, 0.24, "middle"); s.fade(ke, K(5, 1.1), 0.3)
r1 = s.box(110, 1000, 380, 300, GOLD, "#14110a"); s.pop(r1, K(6), 0.4, 0.8); cue(K(6), "pop_1", -20)
r1i = s.raw(f'<g id="@ID@" style="opacity:0">{key(215, 1120, 0.8, GOLD)}</g>', "ri"); s.fade(r1i, K(6, 0.1), 0.3)
r1t = s.tx(300, 1250, "Hold the key", 42, WHITE); s.fade(r1t, K(6, 0.1), 0.3)
ra = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 515 1150 H 585 M 560 1125 L 590 1150 L 560 1175" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>', "ra")
s.fade(ra, K(7), 0.25)
r2 = s.box(610, 1000, 360, 300, GREEN, "#0d1612"); s.pop(r2, K(7, 0.1), 0.4, 0.8); cue(K(7, 0.1), "pop_2", -20)
r2i = s.raw(f'<g id="@ID@" style="opacity:0">{coin(790, 1110, 58, GREEN)}</g>', "rc"); s.pop(r2i, K(7, 0.25), 0.4, 0.5)
r2t = s.tx(790, 1250, "Move the coins", 42, GREEN); s.fade(r2t, K(7, 0.3), 0.3)

# 4  one-way key; colour mixing
o, c = c, K(12, -0.1)
s = S(o, c)
b1 = s.box(80, 330, 380, 130, GOLD, "#14110a"); b1t = s.tx(270, 412, "Private key", 46, GOLD)
b2 = s.box(620, 330, 380, 130, BLUE, "#0b1220"); b2t = s.tx(810, 412, "Public key", 42, BLUE)
for i in (b1, b1t): s.fade(i, K(8), 0.3)
fw = s.path("M 475 395 H 600", GREEN, 8); s.draw(fw, K(8, 0.8), 0.4); cue(K(8, 0.8), "whoosh-short_1", -22)
fwa = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 580 375 L 605 395 L 580 415" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>', "fa"); s.fade(fwa, K(8, 1.1), 0.2)
for i in (b2, b2t): s.fade(i, K(8, 1.1), 0.3)
ow = s.pill(540, 500, 300, "One way only", GREEN, 36, "#0d1612"); s.pop(ow, K(8, 1.6), 0.35, 0.6); cue(K(8, 1.6), "tick-crisp_1", -22)
# colour mixing
cb = s.raw(f'<circle id="@ID@" cx="200" cy="820" r="105" fill="#2f6bff" style="opacity:0"/>', "cb"); s.pop(cb, K(9, 0.2), 0.4, 0.5)
pl = s.num(335, 845, "+", 80, WHITE); s.fade(pl, K(9, 0.5), 0.2)
cy = s.raw(f'<circle id="@ID@" cx="470" cy="820" r="105" fill="#ffd23a" style="opacity:0"/>', "cy"); s.pop(cy, K(9, 0.8), 0.4, 0.5); cue(K(9, 0.8), "pop_3", -20)
eq = s.num(640, 845, "=", 80, WHITE); s.fade(eq, K(10), 0.2)
cg = s.raw(f'<circle id="@ID@" cx="850" cy="820" r="125" fill="#2fbf5a" style="opacity:0;filter:drop-shadow(0 0 24px rgba(47,191,90,0.6))"/>', "cg"); s.pop(cg, K(10, 0.1), 0.45, 0.4); cue(K(10, 0.1), "bell_C5", -20)
ez = s.tx(850, 1010, "Easy to mix", 44, GREEN); s.fade(ez, K(10, 0.3), 0.3)
bk = s.path("M 820 1110 Q 540 1260 230 1110", RED, 7, style="stroke-dasharray:1 1.2;stroke-dashoffset:1.1")
s.draw(bk, K(11), 0.6); cue(K(11), "whoosh-short_2", -22)
xx = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 14px rgba(255,77,94,0.8))"><circle cx="530" cy="1185" r="50" fill="#160d10" stroke="{RED}" stroke-width="6"/>'
           f'<path d="M 508 1163 L 552 1207 M 552 1163 L 508 1207" stroke="{RED}" stroke-width="9" stroke-linecap="round"/></g>', "xx")
s.pop(xx, K(11, 0.5), 0.35, 0.4); cue(K(11, 0.5), "tock_1", -16)
hd = s.tx(540, 1340, "Hard to undo", 64, RED); s.fade(hd, K(11, 0.6), 0.3, y=10)

# 5  quantum fear; ~6.9 million BTC with exposed public keys
o, c = c, K(16, -0.1)
s = S(o, c)
s.photo("assets/photos/quantum.jpg", PX, 290, PW, 560, "Photo: IBM Quantum System One · OJB Quantum · CC BY 4.0", o, c, focus="50% 40%")
q1 = s.tx(540, 935, "Old fear: quantum computers", 50, WHITE); s.fade(q1, K(12, 0.1), 0.35, y=10)
q2 = s.tx(540, 1010, "could run a public key backwards", 40, LBL); s.fade(q2, K(13), 0.3)
cbx = s.box(110, 1060, 860, 300, GOLD, "#14110a", glow=True); s.pop(cbx, K(14), 0.4, 0.85); cue(K(14), "land-light_1", -16)
cc = s.raw(f'<g id="@ID@" style="opacity:0">{coin(230, 1175, 70)}</g>', "cn"); s.pop(cc, K(14, 0.1), 0.4, 0.5)
n1 = s.tx(600, 1205, "~6.9M BTC", 76, GOLD); s.fade(n1, K(14, 0.2), 0.35)
n2 = s.tx(560, 1300, "public keys already exposed", 40, WHITE); s.fade(n2, K(15), 0.3)

# 6  "แต่คนส่วนใหญ่คิดว่า เครื่องแบบนั้นยังอีกหลายปี"
o, c = c, K(18, -0.1)
s = S(o, c)
h = s.tx(540, 560, "But most people thought...", 60, WHITE); s.fade(h, K(16), 0.35, y=10)
ln = s.path("M 150 900 H 930", "#ffffff60", 5); s.draw(ln, K(16, 0.4), 1.0)
d0 = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="150" cy="900" r="18" fill="{GOLD}"/></g>', "d0"); s.pop(d0, K(16, 0.4), 0.3, 0.3)
d0t = s.tx(150, 980, "Today", 40, GOLD); s.fade(d0t, K(16, 0.5), 0.3)
for j in range(1, 6):
    tk = s.raw(f'<line id="@ID@" x1="{150 + j * 130}" y1="884" x2="{150 + j * 130}" y2="916" stroke="#ffffff50" stroke-width="4" style="opacity:0"/>', "tk")
    s.fade(tk, K(16, 0.5 + j * 0.15), 0.2)
d1 = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 16px rgba(90,169,255,0.7))"><circle cx="930" cy="900" r="22" fill="{BLUE}"/></g>', "d1"); s.pop(d1, K(17), 0.35, 0.3); cue(K(17), "bell_G4", -20)
d1t = s.tx(930, 820, "Quantum machine", 38, BLUE, anchor="end"); s.fade(d1t, K(17, 0.1), 0.3)
d1u = s.tx(930, 1000, "Still years away", 54, WHITE, anchor="end"); s.fade(d1u, K(17, 0.3), 0.3, y=10)

# 7  NSA warning, 2 Dec
o, c = c, K(21, -0.1)
s = S(o, c)
s.photo("assets/photos/nsa.jpg", PX, 290, PW, 600, "Photo: NSA headquarters · National Security Agency · public domain", o, c, tag="BREAKING", focus="50% 50%")
dp = s.pill(540, 950, 280, "Dec 2", GOLD, 44); s.pop(dp, K(18), 0.4, 0.6); cue(K(18), "click_1", -20)
n = s.tx(540, 1130, "NSA issues a warning", 70, WHITE); s.fade(n, K(19), 0.35, y=10); cue(K(19), "land_1", -16)
cd = s.card(110, 1190, 860, 170, RED, glow=True); s.pop(cd, K(20), 0.35, 0.85, "0% 50%")
c1 = s.tx(150, 1260, "Critical systems: move faster to", 40, LBL, anchor="start"); s.fade(c1, K(20, 0.05), 0.3)
c2 = s.tx(150, 1325, "new, quantum-safe encryption", 44, WHITE, anchor="start"); s.fade(c2, K(20, 0.5), 0.3)

# 8  "ตลาดเลยเริ่มกลัวว่า เอไออาจหาทางลัด โดยไม่ต้องรอควอนตัม"
o, c = c, K(24, -0.1)
s = S(o, c)
h = s.tx(540, 420, "So the market feared...", 60, WHITE); s.fade(h, K(21), 0.35, y=10)
st = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="160" cy="820" r="20" fill="{GOLD}"/></g>', "st"); s.pop(st, K(21, 0.3), 0.3, 0.3)
stt = s.tx(160, 900, "Today", 38, GOLD); s.fade(stt, K(21, 0.3), 0.3)
en = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 16px rgba(255,77,94,0.6))">{lock(920, 830, 0.8, RED, True)}</g>', "en"); s.pop(en, K(21, 0.5), 0.35, 0.4)
ent = s.tx(920, 930, "Key cracked", 38, RED); s.fade(ent, K(21, 0.5), 0.3)
lg = s.path("M 160 820 C 160 1360, 920 1360, 920 930", "#ffffff55", 6,
            style="stroke-dasharray:1 1.2;stroke-dashoffset:1.1")
s.draw(lg, K(21, 0.6), 1.2)
lgt = s.tx(540, 1330, "Quantum · years away", 40, GREY); s.fade(lgt, K(21, 1.2), 0.3)
sh = s.path("M 180 790 Q 540 560 900 780", RED, 9, style="filter:drop-shadow(0 0 12px rgba(255,77,94,0.9))")
s.draw(sh, K(22), 0.5, "power2.out"); cue(K(22), "whoosh-short_3", -18)
sht = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(370, 560, 340, 70, 35)}" fill="{RED}"/>'
            f'<text x="540" y="609" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="40" fill="#fff">AI shortcut?</text></g>', "sh")
s.pop(sht, K(22, 0.4), 0.35, 0.6); cue(K(22, 0.4), "pop_4", -18)
nw = s.tx(540, 1050, "No quantum needed?", 56, WHITE); s.fade(nw, K(23), 0.3, y=10)

# 9  "ราคาร่วงหนัก คนขายขาดทุนรวมกันหลายพันล้านดอลลาร์ ทำสถิติสูงสุด"
o, c = c, K(27, -0.1)
s = S(o, c)
h = s.tx(540, 420, "The price fell hard", 72, RED); s.fade(h, K(24), 0.35, y=10); cue(K(24), "land_1", -16)
lb = s.tx(540, 560, "Realized losses (sold at a loss)", 44, LBL); s.fade(lb, K(25), 0.3)
base = 1200
hs = [90, 130, 110, 170, 150, 230, 210, 320, 520]
for j, hh in enumerate(hs):
    last = j == len(hs) - 1
    col = RED if last else "#5a2a30"
    br = s.raw(f'<rect id="@ID@" x="{150 + j * 88}" y="{base - hh}" width="64" height="{hh}" rx="8" fill="{col}" style="opacity:0{";filter:drop-shadow(0 0 18px rgba(255,77,94,0.8))" if last else ""}"/>', "br")
    tl(f'tl.fromTo("#{br}", {{opacity: 0, scaleY: 0, transformOrigin: "50% 100%"}}, {{opacity: 1, scaleY: 1, duration: 0.35, ease: "power2.out", immediateRender: false}}, {K(25, 0.2 + j * 0.12):.3f});')
cue(K(25, 0.2), "swell_1", -24)
s.raw(f'<line x1="120" y1="{base}" x2="960" y2="{base}" stroke="#ffffff40" stroke-width="3"/>')
amt = s.tx(540, 1300, "Billions of dollars", 58, WHITE); s.fade(amt, K(25, 1.0), 0.35)
rc = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(690, 600, 280, 66, 14)}" fill="{RED}"/>'
           f'<text x="830" y="646" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="38" fill="#fff">Record</text></g>', "rc")
s.pop(rc, K(26), 0.4, 0.5, "50% 100%"); cue(K(26), "tock_1", -16)
nt = s.tx(540, 1380, "Illustrative · not actual daily data", 26, GREY, 1, 600)

# 10  "เหรียญยุคแรกที่นิ่งมาเกือบสิบเจ็ดปีก็ขยับ ทั้งที่ยังไม่มีหลักฐานว่าใครแกะกุญแจได้"
o, c = c, K(29, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Early-era coins", 64, GOLD); s.fade(h, K(27), 0.35, y=10)
cn = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 20px rgba(232,194,106,0.5))">{coin(540, 640, 120)}</g>', "cn")
s.pop(cn, K(27, 0.2), 0.45, 0.5)
yr = s.tx(540, 860, "Dormant for ~17 years", 50, LBL); s.fade(yr, K(27, 0.6), 0.3)
tl(f'tl.to("#{cn}", {{x: 14, duration: 0.06, yoyo: true, repeat: 9, ease: "none"}}, {K(27, 1.9):.3f});')
mv = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(720, 520, 200, 72, 14)}" fill="{RED}"/>'
           f'<text x="820" y="570" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="42" fill="#fff">Moved!</text></g>', "mv")
s.pop(mv, K(27, 2.0), 0.35, 0.5); cue(K(27, 2.0), "pop_1", -16)
qb = s.box(110, 980, 860, 230, GREY, "#14171c"); s.pop(qb, K(28), 0.4, 0.85); cue(K(28), "click_1", -20)
qm = s.num(210, 1135, "?", 110, GREY); s.fade(qm, K(28, 0.1), 0.3)
q1 = s.tx(300, 1075, "But there's no evidence", 46, WHITE, anchor="start"); s.fade(q1, K(28, 0.1), 0.3)
q2 = s.tx(300, 1150, "that any key was cracked", 46, WHITE, anchor="start"); s.fade(q2, K(28, 0.6), 0.3)

# 11  "บิตคอยน์หลุดห้าหมื่นดอลลาร์ ต่ำสุดในรอบกว่าสองปี"
o, c = c, K(31, -0.1)
s = S(o, c)
CY0, CY1, PHI, PLO = 520, 1180, 60000, 44000
def py(p): return CY0 + (PHI - p) / (PHI - PLO) * (CY1 - CY0)
s.raw(f'<path d="{rrect(80, 460, 920, 800, 20)}" fill="#0c1016" stroke="#ffffff1a" stroke-width="2"/>')
s.label(110, 508, "BTC/USD", 26, LBL, 1, 800, 0.1, "start")
for pp in (55000, 45000):
    s.raw(f'<line x1="110" y1="{py(pp):.0f}" x2="860" y2="{py(pp):.0f}" stroke="#ffffff10" stroke-width="2"/>')
    s.num(970, py(pp) + 9, f"{pp // 1000}K", 24, GREY, 1, "end")
s.raw(f'<line x1="110" y1="{py(50000):.0f}" x2="860" y2="{py(50000):.0f}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="12 8"/>')
s.num(970, py(50000) + 10, "50K", 28, GOLD, 1, "end")
prices = [58800, 58100, 58600, 57200, 56300, 56900, 55100, 54200, 54800, 53100, 52400, 52900, 51200, 50600, 51000, 49400, 48600, 49200, 47800, 47100]
ts, te = K(29, -0.3), K(30, 1.0)
prev = 59200
for j, pr in enumerate(prices):
    x = 130 + j * 36
    hi, lo = max(prev, pr) + rnd.uniform(150, 450), min(prev, pr) - rnd.uniform(150, 450)
    col = GREEN if pr > prev else RED
    top, bot = py(max(prev, pr)), py(min(prev, pr))
    cdl = s.raw(f'<g id="@ID@" style="opacity:0"><line x1="{x + 11}" y1="{py(hi):.0f}" x2="{x + 11}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="3"/>'
                f'<rect x="{x}" y="{top:.0f}" width="22" height="{max(4, bot - top):.0f}" rx="3" fill="{col}"/></g>', "cd")
    tt = ts + (te - ts) * j / (len(prices) - 1)
    s.fade(cdl, tt, 0.15)
    if prev >= 50000 > pr:
        bk = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(x - 90, py(50000) - 92, 230, 54, 12)}" fill="{RED}"/>'
                   f'<text x="{x + 25}" y="{py(50000) - 55:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="32" fill="#fff">Below 50K</text></g>', "bk")
        s.pop(bk, tt + 0.1, 0.35, 0.6); cue(tt + 0.1, "tock_1", -16)
    prev = pr
s.tx(540, 1235, "Illustrative · not an actual price chart", 26, GREY, 1, 600)
lw = s.pill(540, 1310, 560, "Lowest in 2+ years", RED, 46, "#160d10"); s.pop(lw, K(30), 0.4, 0.6); cue(K(30), "bell_C5", -20)

# 12  rumour: "OpenAI proved classical = quantum"; no proof; below 42K
o, c = c, K(37, -0.1)
s = S(o, c)
h = s.tx(540, 420, "Then came a rumor...", 60, WHITE); s.fade(h, K(31), 0.35, y=10)
bub = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(100, 480, 880, 300, 30)}" fill="#151a22" stroke="#ffffff40" stroke-width="3"/>'
            f'<path d="M 200 778 L 170 840 L 260 778 Z" fill="#151a22" stroke="#ffffff40" stroke-width="3"/><rect x="190" y="770" width="80" height="12" fill="#151a22"/></g>', "bu")
s.pop(bub, K(31, 0.4), 0.4, 0.7, "20% 100%"); cue(K(31, 0.4), "pop_2", -18)
r1 = s.tx(540, 590, "\"OpenAI has proved", 50, WHITE); s.fade(r1, K(32), 0.3)
r2 = s.tx(540, 670, "ordinary computers", 46, LBL); s.fade(r2, K(33), 0.3)
r3 = s.tx(540, 740, "can match quantum\"", 46, LBL); s.fade(r3, K(33, 0.5), 0.3)
stp = s.raw(f'<g id="@ID@" style="opacity:0"><g transform="rotate(-6 720 880)"><path d="{rrect(520, 830, 400, 96, 14)}" fill="#000" stroke="{RED}" stroke-width="7"/>'
            f'<text x="720" y="896" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="50" fill="{RED}">NO PROOF</text></g></g>', "sp")
s.pop(stp, K(34), 0.35, 1.6); cue(K(34), "land_1", -14)
pr = s.tx(540, 1060, "But the price kept falling", 56, WHITE); s.fade(pr, K(35), 0.3, y=10)
ar = s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 12px rgba(255,77,94,0.8))">{arrow(280, 1190, False, RED, 1.5)}</g>', "ar")
s.pop(ar, K(36), 0.35, 0.4)
p42 = s.num(600, 1220, "< $42,000", 96, RED); s.pop(p42, K(36), 0.45, 0.6, "30% 50%"); cue(K(36), "land-light_1", -16)

# 13  OpenAI denial
o, c = c, K(39, -0.1)
s = S(o, c)
h = s.tx(540, 460, "OpenAI denied it fast", 54, WHITE); s.fade(h, K(37), 0.35, y=10); cue(K(37), "click-confirm_1", -18)
qb = s.box(100, 560, 880, 420, GREEN, "#0d1612", glow=True); s.pop(qb, K(37, 0.8), 0.4, 0.85)
qq = s.label(170, 690, "“", 150, GREEN, 0, 800, 0, "start"); s.fade(qq, K(37, 0.9), 0.3)
e1 = s.label(540, 730, "We do not have", 58, WHITE, 0, 800, 0, "middle"); s.fade(e1, K(38), 0.3)
e2 = s.label(540, 810, "such a result.", 58, WHITE, 0, 800, 0, "middle"); s.fade(e2, K(38, 0.2), 0.3)
th = s.tx(540, 910, "— people at OpenAI", 44, GREEN); s.fade(th, K(38, 0.5), 0.3)

# 14  "ข่าวลือ ทำให้ราคาร่วงเร็วกว่าคำเตือนจริงเสียอีก"
o, c = c, K(41, -0.1)
s = S(o, c)
h = s.tx(540, 440, "The rumor", 84, RED); s.pop(h, K(39), 0.4, 0.6); cue(K(39), "land_1", -16)
s.raw(f'<line x1="140" y1="600" x2="140" y2="1250" stroke="#ffffff30" stroke-width="3"/><line x1="140" y1="1250" x2="960" y2="1250" stroke="#ffffff30" stroke-width="3"/>')
wl = s.path("M 160 620 C 400 650, 700 740, 940 820", "#c9ced6", 7); s.draw(wl, K(40), 1.0)
wlt = s.tx(940, 880, "Real warning", 40, LBL, anchor="end"); s.fade(wlt, K(40, 0.6), 0.3)
rl = s.path("M 160 620 C 260 700, 340 1050, 520 1200", RED, 9, style="filter:drop-shadow(0 0 12px rgba(255,77,94,0.9))")
s.draw(rl, K(40, 0.5), 0.6, "power2.in"); cue(K(40, 0.5), "whoosh-short_1", -18)
rlt = s.tx(560, 1190, "Rumor: faster drop", 44, RED, anchor="start"); s.fade(rlt, K(40, 1.0), 0.3)

# 15  feed full of bad news; pressure to sell at peak fear
o, c = c, K(44, -0.1)
s = S(o, c)
h = s.tx(540, 420, "In times like this...", 56, LBL); s.fade(h, K(41), 0.3, y=10)
s.raw(f'<path d="{rrect(270, 470, 540, 760, 50)}" fill="#0c1016" stroke="#ffffff50" stroke-width="5"/>'
      f'<rect x="480" y="490" width="120" height="14" rx="7" fill="#ffffff30"/>')
heads = ["BTC crashing!", "Quantum is here?", "Record losses", "Sell now?!", "Support broken!"]
for j, hl in enumerate(heads):
    y = 540 + j * 132
    hc = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(300, y, 480, 108, 16)}" fill="#1c0f12" stroke="{RED}" stroke-width="2"/>'
               f'<rect x="324" y="{y + 26}" width="56" height="56" rx="10" fill="#3a1218"/>'
               f'<text x="400" y="{y + 68}" font-family="Montserrat" font-weight="700" font-size="36" fill="#fff">{hl}</text></g>', "hc")
    s.fade(hc, K(42, j * 0.22), 0.25, y=-30); cue(K(42, j * 0.22), "tick_" + str(j % 3 + 1), -24)
fm = s.tx(540, 1320, "Pressure → sell at peak fear", 48, RED); s.fade(fm, K(43), 0.35, y=10)
s.raw(f'<path d="{rrect(190, 1370, 700, 34, 17)}" fill="#1a1f27"/>')
fb = s.raw(f'<rect id="@ID@" x="190" y="1370" width="700" height="34" rx="17" fill="{RED}"/>', "fb")
tl(f'tl.fromTo("#{fb}", {{scaleX: 0.05, transformOrigin: "0% 50%"}}, {{scaleX: 1, duration: 1.6, ease: "power2.in", immediateRender: true}}, {K(43, 0.3):.3f});')
cue(K(43, 0.3), "swell_1", -22)

# 16  two questions before you sell
o, c = c, K(52, -0.1)
s = S(o, c)
sb = s.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(340, 340, 400, 110, 55)}" fill="#3a1218" stroke="{RED}" stroke-width="4"/>'
           f'<text x="540" y="413" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="50" letter-spacing="0.1em" fill="{RED}">SELL</text></g>', "sb")
s.pop(sb, K(44), 0.4, 0.6); cue(K(44), "click_1", -18)
hh = s.raw(f'<g id="@ID@" style="opacity:0">'
           f'<circle cx="740" cy="345" r="30" fill="{GOLD}"/><text x="740" y="360" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="44" fill="#111">!</text></g>', "hh")
s.pop(hh, K(44, 0.4), 0.35, 0.4)
h = s.tx(540, 560, "Ask 2 questions", 64, WHITE); s.fade(h, K(45), 0.35, y=10)
c1 = s.box(90, 640, 900, 300, GOLD, "#14110a"); s.pop(c1, K(46, 0.1), 0.4, 0.85); cue(K(46, 0.1), "bell_E5", -20)
n1 = s.num(180, 820, "1", 120, GOLD); s.fade(n1, K(46, 0.15), 0.3)
a1 = s.tx(280, 760, "Is the drop real", 48, WHITE, anchor="start"); s.fade(a1, K(47), 0.3)
a2 = s.tx(280, 850, "or just a story?", 48, GOLD, anchor="start"); s.fade(a2, K(48), 0.3)
c2 = s.box(90, 980, 900, 300, GOLD, "#14110a"); s.pop(c2, K(49, 0.5), 0.4, 0.85); cue(K(49, 0.5), "bell_G5", -20)
n2 = s.num(180, 1160, "2", 120, GOLD); s.fade(n2, K(49, 0.55), 0.3)
b1 = s.tx(280, 1100, "Is your day-one reason", 48, WHITE, anchor="start"); s.fade(b1, K(50), 0.3)
b2 = s.tx(280, 1190, "still the same?", 48, GOLD, anchor="start"); s.fade(b2, K(51), 0.3)

k_ord = outro(52, 55, 56)
write("otm-btcquantum-en", "mix_btcquantum_en", "Crypto news · Bitcoin", "Early Dec 2026", k_ord)
