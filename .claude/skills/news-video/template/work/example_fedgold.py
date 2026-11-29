"""OTM explainer "The Fed & gold" (EN Quentin / TH Patinya) in the paper style (work/paper.py).
Facts (checked 29 Nov 2026): Fed funds target 3.75-4.00% since the 16 Sep 2026 hike (+0.25%, the first since 2023), chair
Kevin Warsh, next FOMC 8-9 Dec 2026 with the decision on 9 Dec, 2:00 pm ET = 02:00 on 10 Dec in Thailand; markets price
another hike. History: in 2022 the Fed went from 0-0.25% to 4.25-4.50% and gold ended the year roughly flat while central
banks bought a record amount of gold (World Gold Council). Education only, not financial advice."""
from otm import *
from paper import *
from story import FW


def row(s, y, picname, num, head, sub, t, col=NAVY):
    pic(s, picname, 200, y, 210, t)
    n = s.add(f'<g id="@ID@" style="opacity:0"><circle cx="330" cy="{y - 52}" r="26" fill="{col}"/>'
              f'<text x="330" y="{y - 42}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="28" fill="#fff">{num}</text></g>', "nm")
    s.pop(n, t + 0.1, 0.3, 0.5)
    h = tagbox(s, 372, y - 52, head, col, "#ffffff", 30, 0, "start"); s.fade(h, t + 0.15, 0.3, y=8)
    if sub:
        b = txt(s, 372, y + 26, sub, 27, INK, "start", 0, 700); s.fade(b, t + 0.35, 0.3)
    cue(t, "bell_C5", -24)


def calendar(s, x, y, top, num, t, w=220):
    g = s.add(f'<g id="@ID@" style="opacity:0"><rect x="{x - w / 2}" y="{y - w / 2}" width="{w}" height="{w}" rx="14" fill="#fff" stroke="#d7d3c8" stroke-width="3" '
              f'style="filter:drop-shadow(0 4px 8px rgba(0,0,0,0.15))"/><rect x="{x - w / 2}" y="{y - w / 2}" width="{w}" height="{w * 0.3}" rx="14" fill="{RED2}"/>'
              f'<rect x="{x - w / 2}" y="{y - w / 2 + w * 0.2}" width="{w}" height="{w * 0.1}" fill="{RED2}"/>'
              f'<text x="{x}" y="{y - w / 2 + w * 0.22}" text-anchor="middle" font-family="{fam(top)[0]}" font-weight="800" font-size="{w * 0.15:.0f}" fill="#fff">{top}</text>'
              f'<text x="{x}" y="{y + w * 0.36}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{w * 0.48:.0f}" fill="{INK}">{num}</text></g>', "cl")
    s.pop(g, t, 0.4, 0.6)
    return g


def build():
    chrome("GOLD 101", "ความรู้ทองคำ")

    # 1  hook: the Fed meets on 9 Dec; what does it mean for gold?
    o, c = 0, K("who") - 0.1
    s = S(o, c, first=True)
    title(s, L([("THE FED ", "#fff"), ("& GOLD", YEL)], [("เฟด ", "#fff"), ("กับทองคำ", YEL)]))
    card(s)
    pic(s, "fed", 290, 690, 330, 0.3, framed=True)
    pic(s, "gold", 790, 700, 330, 0.6)
    q = txt(s, 540, 740, "?", 120, NAVY, op=0); s.pop(q, K("q") + 0.1, 0.4, 0.4)
    calendar(s, 290, 1170, L("DEC", "ธ.ค."), "9", FW("hook", "ninth", "เก้า"))
    tg = tagbox(s, 750, 1130, L("FOMC MEETING", "ประชุมเฟด"), NAVY, "#fff", 30); s.fade(tg, FW("hook", "ninth", "เก้า") + 0.2, 0.3)
    hk = tagbox(s, 750, 1220, L("MARKETS EXPECT A HIKE", "ตลาดคาดขึ้นดอกเบี้ย"), RED2, "#fff", 30); s.pop(hk, FW("hook", "hike", "ขึ้นดอกเบี้ย"), 0.35, 0.5)
    ua = updown(s, 750, 1300, True, RED2, 26); s.pop(ua, FW("hook", "hike", "ขึ้นดอกเบี้ย") + 0.2, 0.3, 0.4)
    cue(0.3, "whoosh-short_1", -22); cue(K("q") + 0.1, "bell_G4", -22)

    # 2  who: the Fed, the rate now, why
    o, c = K("who") - 0.1, K("three") - 0.1
    s = S(o, c)
    title(s, L([("WHO IS ", "#fff"), ("THE FED", YEL)], [("เฟด", YEL), ("คือใคร", "#fff")]))
    card(s)
    pic(s, "fed", 270, 620, 300, o + 0.2, framed=True)
    a = tagbox(s, 750, 560, L("US CENTRAL BANK", "ธนาคารกลางสหรัฐฯ"), NAVY, "#fff", 30); s.fade(a, o + 0.4, 0.3)
    b = tagbox(s, 750, 650, L("CHAIR: KEVIN WARSH", "ประธาน: KEVIN WARSH"), "#ffffff", NAVY, 28); s.fade(b, FW("who", "warsh", "วอร์ช"), 0.3)
    rt = txt(s, 540, 960, "3.75–4.00%", 120, NAVY, op=0); s.pop(rt, FW("rate", "three", "สามจุด"), 0.45, 0.6)
    rl = txt(s, 540, 840, L("FED FUNDS RATE NOW", "ดอกเบี้ยนโยบายตอนนี้"), 30, INK, op=0, weight=800); s.fade(rl, K("rate") + 0.2, 0.3)
    hk = tagbox(s, 330, 1050, L("SEP 2026: +0.25%", "ก.ย. 2026: +0.25%"), RED2, "#fff", 28); s.pop(hk, FW("rate", "september", "กันยายน"), 0.35, 0.5)
    fh = tagbox(s, 740, 1050, L("FIRST HIKE SINCE 2023", "ขึ้นครั้งแรกตั้งแต่ 2023"), NAVY, "#fff", 28); s.pop(fh, FW("rate", "first", "ครั้งแรก"), 0.35, 0.5)
    pic(s, "thermo", 250, 1270, 220, K("why") + 0.1)
    w1 = tagbox(s, 650, 1230, L("INFLATION STILL TOO HIGH", "เงินเฟ้อยังสูงเกินไป"), RED2, "#fff", 30); s.fade(w1, K("why") + 0.3, 0.3)
    w2 = tagbox(s, 650, 1315, L("FED TARGET: 2%", "เป้าหมายเฟด: 2%"), GRN2, "#fff", 28); s.fade(w2, K("why") + 0.6, 0.3)
    cue(FW("rate", "three", "สามจุด"), "bell_A4", -20); cue(K("why") + 0.1, "bell_C5", -24)

    # 3  three ways rates move gold
    o, c = K("three") - 0.1, K("but") - 0.1
    s = S(o, c)
    title(s, L([("RATES MOVE GOLD ", "#fff"), ("3 WAYS", YEL)], [("ดอกเบี้ยกระทบทอง ", "#fff"), ("3 ทาง", YEL)]))
    card(s)
    row(s, 580, "bond", "1", L("GOLD PAYS NO INTEREST", "ทองไม่มีดอกเบี้ย"), L("Bonds pay more = holding gold costs more", "พันธบัตรให้มากขึ้น = ถือทองมีต้นทุน"), K("one"))
    row(s, 880, "dollar", "2", L("STRONGER US DOLLAR", "ดอลลาร์แข็งค่า"), L("Gold is priced in dollars", "ทองคำซื้อขายเป็นดอลลาร์"), K("two"))
    row(s, 1180, "magnify", "3", "REAL YIELD", L("10-year yield minus inflation", "บอนด์ 10 ปี ลบเงินเฟ้อ"), K("real"), RED2)
    ry = txt(s, 372, 1262, L("UP", "ขึ้น"), 30, BLU2, "start", 0); s.fade(ry, FW("real", "rises", "ขึ้น"), 0.3)
    u1 = updown(s, 372 + (70 if not TH() else 80), 1252, True, BLU2, 18); s.fade(u1, FW("real", "rises", "ขึ้น"), 0.3)
    gd = txt(s, 372 + (130 if not TH() else 140), 1262, L("= GOLD OFTEN", "= ทองมัก"), 30, INK, "start", 0); s.fade(gd, FW("real", "falls", "ลง"), 0.3)
    d1 = updown(s, 372 + (390 if not TH() else 330), 1250, False, "#c9a227", 18); s.fade(d1, FW("real", "falls", "ลง") + 0.1, 0.3)

    # 4  not a rule: 2022
    o, c = K("but") - 0.1, K("priced") - 0.1
    s = S(o, c)
    title(s, L([("NOT ", "#fff"), ("A RULE", YEL)], [("ไม่ใช่", "#fff"), ("กฎตายตัว", YEL)]))
    card(s)
    yr = txt(s, 540, 520, L("2022", "ปี 2022"), 64, NAVY, op=0); s.pop(yr, K("y22") + 0.1, 0.4, 0.6)
    t22 = FW("y22", "hiked", "ขึ้นดอกเบี้ย")
    l1 = tagbox(s, 300, 590, L("FED RATE", "ดอกเบี้ยเฟด"), NAVY, "#fff", 26); s.fade(l1, t22, 0.3)
    bar(s, 220, 980, 18, 110, "#9aa3b8", t22 + 0.2, L("JAN", "ม.ค."), val="0–0.25%")
    bar(s, 380, 980, 300, 110, RED2, t22 + 0.6, L("DEC", "ธ.ค."), val="4.25–4.50%")
    l2 = tagbox(s, 770, 590, L("GOLD", "ทองคำ"), "#c9a227", "#fff", 26); s.fade(l2, FW("y22", "gold", "ทอง"), 0.3)
    pic(s, "gold", 770, 820, 200, FW("y22", "gold", "ทอง"))
    fl = tagbox(s, 770, 960, L("YEAR: ABOUT FLAT", "ทั้งปี: แทบไม่เปลี่ยน"), GRN2, "#fff", 28); s.pop(fl, FW("y22", "flat", "ไม่เปลี่ยน"), 0.35, 0.5)
    pic(s, "vault", 270, 1230, 240, K("cb") + 0.1)
    c1 = tagbox(s, 690, 1190, L("CENTRAL BANKS", "ธนาคารกลางทั่วโลก"), NAVY, "#fff", 30); s.fade(c1, K("cb") + 0.3, 0.3)
    c2 = tagbox(s, 690, 1275, L("RECORD GOLD BUYING", "ซื้อทองมากเป็นประวัติการณ์"), GRN2, "#fff", 28); s.fade(c2, K("cb") + 0.6, 0.3)
    cue(t22 + 0.6, "bell_E5", -22); cue(K("cb") + 0.3, "bell_A4", -22)

    # 5  the surprise moves gold
    o, c = K("priced") - 0.1, K("day") - 0.1
    s = S(o, c)
    title(s, L([("THE ", "#fff"), ("SURPRISE", YEL), (" MOVES GOLD", "#fff")], [("ทองวิ่งเพราะ", "#fff"), ("เซอร์ไพรส์", YEL)]))
    card(s)
    ex = tagbox(s, 540, 520, L("EXPECTED = ALREADY IN THE PRICE", "สิ่งที่คาดไว้ = อยู่ในราคาแล้ว"), NAVY, "#fff", 30); s.pop(ex, K("priced") + 0.2, 0.35, 0.5)
    pic(s, "surprise", 540, 790, 320, K("surprise") + 0.1)
    for k, (en, th, col, w_en, w_th) in enumerate(((("BIGGER HIKE", "ขึ้นมากกว่าคาด", RED2, "bigger", "มากกว่า")), (("NO HIKE", "ไม่ขึ้น", GRN2, "no", "ไม่ขึ้น")),
                                                    (("NEW TONE", "น้ำเสียงใหม่", NAVY, "tone", "น้ำเสียง")))):
        tt = FW("surprise", w_en, w_th)
        p = tagbox(s, 220 + 320 * k, 1050, L(en, th), col, "#fff", 30); s.pop(p, tt, 0.35, 0.5); cue(tt, "bell_C5", -24)
    pic(s, "mic", 400, 1260, 200, FW("surprise", "press", "แถลง"))
    pc = tagbox(s, 680, 1260, L("PRESS CONFERENCE", "งานแถลงข่าว"), NAVY, "#fff", 28); s.fade(pc, FW("surprise", "press", "แถลง") + 0.2, 0.3)

    # 6  decision day: 02:00 Thai time; whips; wait for sweep + CHoCH
    o, c = K("day") - 0.1, K("watch") - 0.1
    s = S(o, c)
    title(s, L([("DECISION ", "#fff"), ("DAY", YEL)], [("วัน", "#fff"), ("ประกาศผล", YEL)]))
    card(s)
    calendar(s, 280, 640, L("DEC", "ธ.ค."), "10", K("time") + 0.1)
    pic(s, "clock", 720, 620, 240, K("time") + 0.3)
    tm = tagbox(s, 720, 790, L("02:00 THAILAND TIME", "ตี 2 เวลาไทย"), RED2, "#fff", 30); s.pop(tm, FW("time", "two", "ตีสอง") + 0.1, 0.35, 0.5)
    pic(s, "lightning", 250, 1000, 220, K("vol") + 0.1)
    v1 = tagbox(s, 660, 960, L("SPREADS WIDEN", "SPREAD กว้าง"), NAVY, "#fff", 30); s.fade(v1, K("vol") + 0.3, 0.3)
    v2 = tagbox(s, 660, 1045, L("PRICE WHIPS BOTH WAYS", "ราคาสะบัดทั้งสองทาง"), RED2, "#fff", 28); s.fade(v2, FW("vol", "whips", "สะบัด"), 0.3)
    dn = tagbox(s, 540, 1170, L("DON'T TRADE THE FIRST MINUTES", "อย่าเทรดนาทีแรกๆ"), RED2, "#fff", 30); s.pop(dn, K("plan") + 0.1, 0.35, 0.5)
    for k, (en, th, col, w_en, w_th) in enumerate((("WAIT", "รอ", "#9aa3b8", "wait", "รอ"), ("SWEEP", "SWEEP", RED2, "sweep", "sweep"), ("CHoCH", "CHoCH", GRN2, "change", "change"))):
        tt = FW("plan", w_en, w_th)
        p = tagbox(s, 250 + 290 * k, 1290, L(en, th), col, "#fff", 34); s.pop(p, tt, 0.35, 0.5)
        if k: arrow2(s, 250 + 290 * k - 200, 1290, 250 + 290 * k - 95, 1290, NAVY, tt - 0.1, 6)
    cue(K("time") + 0.1, "bell_G4", -22); cue(K("vol") + 0.1, "whoosh-short_2", -24); cue(FW("plan", "change", "change"), "bell_E5", -22)

    # 7  three things to watch
    o, c = K("watch") - 0.1, K("order") - 0.05
    s = S(o, c)
    title(s, L([("3 THINGS ", YEL), ("TO WATCH", "#fff")], [("3 อย่าง", YEL), ("ที่ต้องดู", "#fff")]))
    card(s)
    row(s, 580, "magnify", "1", L("FEDWATCH ODDS", "โอกาสใน FEDWATCH"), L("What the market expects", "ตลาดคาดอะไรไว้"), K("w1"))
    row(s, 880, "thermo", "2", L("MONTHLY INFLATION (CPI)", "เงินเฟ้อรายเดือน (CPI)"), L("Hot inflation = more hikes", "เงินเฟ้อร้อน = ขึ้นดอกเบี้ยอีก"), K("w2"), RED2)
    row(s, 1180, "bond", "3", L("10-YEAR YIELD", "บอนด์ 10 ปี"), L("Rising yield = pressure on gold", "yield ขึ้น = กดดันทอง"), K("w3"))

    captions_big()
    outro_navy()
    write_paper()
