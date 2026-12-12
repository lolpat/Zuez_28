"""OTM short "Here, not here" (EN otm-herenot / TH otm-herenot-th): trade placement in five quick do / don't beats.
Format learned from an Instagram growth-coach reel the trader shared (ideas only, our own topic, words and drawings):
a 20-second "X goes here, not here" rhythm, a green box flashed on the right spot and a red box on the wrong one, a title
at the top, karaoke captions mid-screen (current word in yellow), nothing at the screen edges, and a follow call to end.
One chart (gold, illustrative): stop loss, entry, take profit, timeframe, high-impact news. The green boxes stay so the
full plan builds up; each red box clears at the next beat."""
from otm import *

YEL = "#ffd43b"
GRN = "#22c55e"
RD = "#ef4444"

# chart: rally to R1, pullback, second test, higher low, breakout through R1, retest of R1 (idx 17); slots 18-23 = future
PIV = [(0, 51.2), (4, 62.0), (7, 55.5), (10, 61.6), (12, 57.5), (14, 68.6), (17, 62.4)]
R1_LO, R1_HI, R2 = 61.0, 62.6, 76.0
N = 26


def TWD(key, word):
    """time of the first token at/after mark `key` that contains `word`"""
    ws, i = G["words"], G["marks"][key]
    for j in range(i, min(i + 8, len(ws))):
        if word in ws[j]["text"].lower():
            return W(j)
    return K(key)


def band(s, ch, p, i0, i1, col, h=16, op=0):
    """a thick translucent level band (like a highlighter stroke)"""
    y = ch.y(p)
    return s.raw(f'<rect id="@ID@" x="{ch.x(i0):.1f}" y="{y - h / 2:.1f}" width="{ch.x(i1) - ch.x(i0):.1f}" height="{h}" rx="4" '
                 f'fill="{col}" fill-opacity="0.75" style="opacity:{op};filter:drop-shadow(0 0 12px {col})"/>', "bd")


def zone(s, x0, y0, x1, y1, col, op=0):
    return s.raw(f'<rect id="@ID@" x="{min(x0, x1):.1f}" y="{min(y0, y1):.1f}" width="{abs(x1 - x0):.1f}" height="{abs(y1 - y0):.1f}" rx="10" '
                 f'fill="{col}" fill-opacity="0.42" stroke="{col}" stroke-width="4" style="opacity:{op};filter:drop-shadow(0 0 14px {col})"/>', "zn")


def tag(s, x, y, text, col, good, anchor="end"):
    """a label chip with a check (good) or a cross, e.g. [SL ✓ BELOW THE ZONE]"""
    thai = TH() and any(0x0E00 <= ord(c) <= 0x0E7F for c in text)
    fam, fs, sp = ("Kanit", 24, 0) if thai else ("Montserrat", 21, 0.03)
    w = tw(text, fs, sp) + 70; h = 46
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    ic = (f'<path d="M {x0 + 16} {y} L {x0 + 24} {y + 8} L {x0 + 38} {y - 8}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
          if good else
          f'<path d="M {x0 + 18} {y - 8} L {x0 + 34} {y + 8} M {x0 + 34} {y - 8} L {x0 + 18} {y + 8}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
    return s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x0:.0f}" y="{y - h / 2:.0f}" width="{w:.0f}" height="{h}" rx="10" fill="{col}"/>{ic}'
                 f'<text x="{x0 + 52:.0f}" y="{y + fs * 0.36:.0f}" font-family="{fam}" font-weight="800" font-size="{fs}" letter-spacing="{sp}em" fill="#fff">{text}</text></g>', "tg")


def karaoke(s, end):
    """phrase captions, one phrase per beat half; the word being spoken turns yellow (the reference's caption style)"""
    ws, mk = G["words"], G["marks"]
    stops = sorted(v for k, v in mk.items()) + [len(ws)]
    for a, b in zip(stops, stops[1:]):
        if a >= mk["order"]:
            break
        toks = [(j, ws[j]["text"]) for j in range(a, b) if ws[j]["text"].strip()]
        if not toks:
            continue
        t0, t1 = W(toks[0][0]), (W(b) if b < len(ws) and b <= mk["order"] else end)
        thai = TH() and any(0x0E00 <= ord(c) <= 0x0E7F for _, t in toks for c in t)
        fam, fs, sp = ("Kanit", 68, 0) if thai else ("Montserrat", 62, 0.01)
        spans, ids = [], []
        for j, t in toks:
            sid = s.uid("w"); ids.append((j, sid))
            txt = t if thai else t.upper()
            spans.append(f'<tspan id="{sid}" fill="#ffffff">{txt}</tspan>')
        i = s.add(f'<text id="@ID@" x="540" y="1410" text-anchor="middle" font-family="{fam}" font-weight="800" font-size="{fs}" letter-spacing="{sp}em" '
                  f'stroke="#000" stroke-width="12" stroke-linejoin="round" paint-order="stroke" style="opacity:0;filter:drop-shadow(0 6px 12px rgba(0,0,0,0.6))">'
                  + " ".join(spans) + "</text>", "kc")
        s.pop(i, t0 - 0.04, 0.22, 0.8)
        tl(f'tl.to("#{i}", {{opacity: 0, duration: 0.1}}, {t1 - 0.1:.3f});')
        for k, (j, sid) in enumerate(ids):
            tl(f'tl.set("#{sid}", {{attr: {{fill: "{YEL}"}}}}, {W(j) - 0.03:.3f});')
            if k + 1 < len(ids):
                tl(f'tl.set("#{sid}", {{attr: {{fill: "#ffffff"}}}}, {W(ids[k + 1][0]) - 0.03:.3f});')


def build():
    o, c = 0, K("order") - 0.05
    s = S(o, c, first=True)

    # title at the top (the reference's rule: titles go up here, not mid-screen)
    ttl = L('<tspan fill="#22c55e">HERE</tspan><tspan fill="#ffffff"> vs </tspan><tspan fill="#ef4444">NOT HERE</tspan>',
            '<tspan fill="#22c55e">ตรงนี้</tspan><tspan fill="#ffffff"> vs </tspan><tspan fill="#ef4444">ไม่ใช่ตรงนี้</tspan>')
    fam = "Kanit" if TH() else "Montserrat"
    s.add(f'<text id="@ID@" x="540" y="372" text-anchor="middle" font-family="{fam}" font-weight="800" font-size="{60 if TH() else 56}" '
          f'letter-spacing="{0 if TH() else 0.03}em">{ttl}</text>', "tt")
    s.label(540, 428, L("XAUUSD · TRADE PLACEMENT", "XAUUSD · วางออเดอร์ให้ถูกที่"), 24, GOLD, 1, 700, 0.16)

    # timeframe chips (used by the "eyes" beat)
    tfs = ["1M", "5M", "15M", "1H", "4H", "D"]
    tx = {}
    for k, tf in enumerate(tfs):
        x = 255 + k * 114; tx[tf] = x
        s.raw(f'<g id="@ID@"><rect x="{x - 46}" y="476" width="92" height="46" rx="10" fill="#15181d" stroke="#2a2f37" stroke-width="2"/>'
              f'<text x="{x}" y="508" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="22" fill="#9aa1ab">{tf}</text></g>', "tf")

    C = path_candles(PIV, seed=11, noise=0.9, wick=0.8)
    ch = Chart(C, N, 90, 990, 600, 1240, 50, 81, 0.62)
    # resistance levels: R1 (broken, now support zone) and R2 (next resistance)
    s.raw(f'<rect id="@ID@" x="{ch.x(0):.1f}" y="{ch.y(R1_HI):.1f}" width="{ch.x(N - 1) - ch.x(0):.1f}" height="{ch.y(R1_LO) - ch.y(R1_HI):.1f}" '
          f'fill="#7d9bff" fill-opacity="0.10"/>', "r1")
    hl2 = hline(s, ch, R2, 0, N - 1, "#9aa1ab", 3, "14 10", 1)
    s.label(ch.x(0), ch.y(R2) - 14, L("RESISTANCE", "แนวต้าน"), 20, "#9aa1ab", 1, 800, 0.08, "start")
    rid = candles_clip(s, ch)
    reveal(rid, ch, [(0.0, 9), (K("stop") + 0.9, 17)], 0)
    xr = ch.x(N - 1) + 4                                    # right end of the level bands / chips

    def beat(key, key2, word, next_key, good, bad):
        """good / bad: (make(s) -> [ids]) ; green shown on 'here', red on 'not here'; red clears at next_key"""
        t_good = TWD(key, word) - 0.05
        t_bad = K(key2) - 0.05
        gs = good()
        for i in gs:
            s.pop(i, t_good, 0.3, 0.6, "100% 50%")
        GOOD_TAGS.append(gs[-1])
        bads = bad()
        for i in bads:
            s.pop(i, t_bad, 0.3, 0.6, "100% 50%")
        for i in bads:
            out(i, K(next_key) - 0.15, 0.2)

    GOOD_TAGS = []
    here = L("here", "ตรงนี้")
    lo17 = C[17][2]

    # 1  stop loss: below the zone with a buffer, not right at the retest wick
    beat("stop", "stop2", here, "entry",
         lambda: [band(s, ch, 59.6, 15, N - 1, GRN), tag(s, xr, ch.y(59.6) + 40, L("SL · BELOW ZONE", "SL · ใต้โซน"), GRN, True)],
         lambda: [band(s, ch, lo17 - 0.15, 15, N - 1, RD, 12), tag(s, xr, ch.y(lo17) - 40, L("SL · AT THE WICK", "SL · ชิดไส้เทียน"), RD, False)])

    # 2  entry: on the retest of the broken level, not chasing the breakout candle
    beat("entry", "entry2", here, "tp",
         lambda: [zone(s, ch.x(15) - 18, ch.y(R1_HI + 0.4), ch.x(17) + 18, ch.y(R1_LO), GRN),
                  tag(s, xr, ch.y((R1_LO + R1_HI) / 2) - 4, L("ENTRY · RETEST", "ENTRY · รอรีเทสต์"), GRN, True)],
         lambda: [zone(s, ch.x(14) - 22, ch.y(C[14][1] + 0.8), ch.x(14) + 22, ch.y(C[14][1] - 2.2), RD),
                  tag(s, ch.x(14) - 30, ch.y(C[14][1]) - 50, L("CHASING", "ไล่ราคา"), RD, False, "end")])

    # 3  take profit: just before the next resistance, not past it
    beat("tp", "tp2", here, "eyes",
         lambda: [band(s, ch, 74.8, 15, N - 1, GRN), tag(s, xr, ch.y(74.8) + 40, L("TP · BEFORE RESISTANCE", "TP · ก่อนแนวต้าน"), GRN, True)],
         lambda: [band(s, ch, 79.2, 15, N - 1, RD, 12), tag(s, xr, ch.y(79.2) - 40, L("TP · PAST IT", "TP · เลยแนวต้าน"), RD, False)])

    # 4  eyes: on the higher timeframe, not the 1-minute chart
    beat("eyes", "eyes2", here, "news",
         lambda: [zone(s, tx["4H"] - 56, 466, tx["4H"] + 56, 532, GRN), tag(s, tx["4H"], 572, L("TREND", "เทรนด์"), GRN, True, "middle")],
         lambda: [zone(s, tx["1M"] - 56, 466, tx["1M"] + 56, 532, RD), tag(s, tx["1M"], 572, L("NOISE", "สัญญาณหลอก"), RD, False, "middle")])

    # 5  nothing goes here: a high-impact news spike, the whole chart framed in red
    tn = TWD("news", L("here", "ตรงนี้")) - 0.25
    for i in GOOD_TAGS[:3]:                                 # clear the chart's chips so the spike reads (bands stay)
        out(i, tn - 0.45, 0.2)
    sx = ch.x(22)
    spike = big_candle(s, sx, ch.bw, ch.y(78.0), ch.y(63.0), ch.y(66.5), ch.y(54.0), 0, "#ffffff", True)
    s.pop(spike, tn - 0.25, 0.25, 0.3, "50% 50%")
    news = s.pill(ch.x(7), ch.y(71.5), L("HIGH-IMPACT NEWS", "ข่าวแรง"), RD, "#fff", 22, 0, False)
    s.pop(news, tn - 0.1, 0.3, 0.6)
    fr = s.raw(f'<rect id="@ID@" x="60" y="455" width="960" height="810" rx="18" fill="{RD}" fill-opacity="0.10" stroke="{RD}" stroke-width="22" '
               f'style="opacity:0;filter:drop-shadow(0 0 22px {RD})"/>', "fr")
    s.fade(fr, tn, 0.25)
    nt = s.pill(540, 1300, L("NO TRADES", "ห้ามเข้าเทรด"), RD, "#fff", 30, 0, False)
    s.pop(nt, tn + 0.15, 0.3, 0.6)

    karaoke(s, c)
    outro(K("order") - 0.05)
