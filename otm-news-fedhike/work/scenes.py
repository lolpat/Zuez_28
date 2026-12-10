"""OTM news "Asked to cut, the Fed hiked: what it means for gold" (EN Quentin / TH Patinya) in the paper style.
Facts (checked 10 Dec 2026): FOMC hiked 25 bp to 4.00-4.25% on Wed 9 Dec (02:00 Thu 10 Dec Thailand), vote 12-0, the
second hike of 2026 (CNBC); days before, a White House aide emailed Fed governors asking for lower rates (CNBC, Fortune,
NBC); median dot for end-2027 4.6% (from 4.1% in Sept), ~2 more hikes priced for 2027; latest CPI ~3.7% YoY vs 2% target;
Nov payrolls -6K, unemployment 4.0%; spot gold up before the decision, then -0.8% to ~$3,726 (Reuters via press);
dollar firmer; Nov CPI Thu 10 Dec 8:30 am ET = 20:30 Thailand, consensus ~3.7% YoY; next FOMC Jan 26-27 2027 (decision
02:00 Thu Jan 28 Thailand). Teaching device (doctor / fever / medicine, patient check-up, step chart, calendar tiles)
learned from a Thai news clip the trader shared; script, pictures and voice are our own. Education only."""
from otm import *
from paper import *
from story import FW

GOLDC = "#c9a227"
SOFT = "#f3f1ea"


def react(s, y, text, col, up, t):
    """'<condition>'  ->  GOLD up / down"""
    a = tagbox(s, 90, y, text, col, "#fff", 32, 0, "start"); s.fade(a, t, 0.3, y=8)
    arrow2(s, 640, y, 720, y, NAVY, t + 0.25, 6)
    g = tagbox(s, 800, y, L("GOLD", "ทอง"), GOLDC, "#fff", 32); s.pop(g, t + 0.45, 0.3, 0.5)
    u = updown(s, 905, y, up, GRN2 if up else RED2, 26); s.pop(u, t + 0.6, 0.3, 0.5)
    cue(t + 0.45, "bell_E5" if up else "bell_G4", -24)


def mark(s, x, y, good, t):
    """a round tick / cross badge"""
    col = GRN2 if good else RED2
    d = f"M {x - 13} {y} L {x - 3} {y + 11} L {x + 15} {y - 11}" if good else f"M {x - 11} {y - 11} L {x + 11} {y + 11} M {x + 11} {y - 11} L {x - 11} {y + 11}"
    g = s.add(f'<g id="@ID@" style="opacity:0"><circle cx="{x}" cy="{y}" r="26" fill="{col}"/>'
              f'<path d="{d}" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>', "mk")
    s.pop(g, t, 0.3, 0.5)


def check_row(s, y, label, val, good, t):
    """a check-up row: label on the left, value on the right, tick or cross"""
    col = GRN2 if good else RED2
    r = s.add(f'<rect id="@ID@" x="120" y="{y - 50}" width="840" height="100" rx="10" fill="{SOFT}" stroke="{col}" stroke-width="4" style="opacity:0"/>', "rw")
    s.fade(r, t, 0.3, y=10)
    a = txt(s, 160, y + 12, label, 34, INK, "start", 0, 800); s.fade(a, t + 0.1, 0.3)
    b = txt(s, 840, y + 14, val, 40, col, "end", 0, 800); s.pop(b, t + 0.3, 0.35, 0.5)
    mark(s, 905, y, good, t + 0.45)
    cue(t + 0.3, "bell_C5" if good else "bell_G4", -24)


def cal(s, x, y, mon, day, sub, t, col=RED2):
    """a calendar tile: coloured month strip, big day number, a label under it"""
    f, w = fam(mon)
    g = s.add(f'<g id="@ID@" style="opacity:0"><rect x="{x - 120}" y="{y - 120}" width="240" height="240" rx="18" fill="#fff" stroke="#d7d3c8" stroke-width="3" '
              f'style="filter:drop-shadow(0 6px 8px rgba(0,0,0,0.15))"/><path d="M {x - 120} {y - 60} L {x - 120} {y - 102} Q {x - 120} {y - 120} {x - 102} {y - 120} '
              f'L {x + 102} {y - 120} Q {x + 120} {y - 120} {x + 120} {y - 102} L {x + 120} {y - 60} Z" fill="{col}"/>'
              f'<text x="{x}" y="{y - 77}" text-anchor="middle" font-family="{f}" font-weight="{w}" font-size="34" fill="#fff">{mon}</text>'
              f'<text x="{x}" y="{y + 72}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="120" fill="{INK}">{day}</text></g>', "cl")
    s.pop(g, t, 0.4, 0.6)
    lb = tagbox(s, x, y + 170, sub, NAVY, "#fff", 28); s.fade(lb, t + 0.25, 0.3, y=8)
    cue(t, "bell_C5", -24)


def build():
    chrome("GOLD NEWS · DEC 10", "ข่าวทอง · 10 ธ.ค.")

    # 1  hook: asked to cut, the Fed hiked
    o, c = 0, K("what") - 0.1
    s = S(o, c, first=True)
    title(s, L([("ASKED TO CUT. ", "#fff"), ("FED HIKED.", YEL)], [("ขอให้ลด ", "#fff"), ("เฟดกลับขึ้น", YEL)]))
    card(s)
    pic(s, "email", 290, 700, 300, 0.2)
    a = tagbox(s, 290, 900, L("WHITE HOUSE: CUT", "ทำเนียบขาว: ลด"), GRN2, "#fff", 30); s.fade(a, 0.5, 0.3)
    vs = txt(s, 540, 720, "VS", 60, NAVY, op=0); s.pop(vs, K("q") - 0.3, 0.3, 0.5)
    pic(s, "fed", 790, 700, 280, K("q"), framed=True)
    b = tagbox(s, 790, 900, L("FED: HIKE", "เฟด: ขึ้น"), RED2, "#fff", 30); s.fade(b, K("q") + 0.2, 0.3)
    pic(s, "gold", 470, 1180, 260, FW("q", "gold", "ทอง"))
    qm = txt(s, 690, 1230, "?", 170, NAVY, op=0); s.pop(qm, FW("q", "gold", "ทอง") + 0.2, 0.4, 0.4)
    cue(0.2, "whoosh-short_1", -22); cue(K("q"), "bell_G4", -22)

    # 2  the hike: 3.75-4.00 -> 4.00-4.25
    o, c = K("what") - 0.1, K("vote") - 0.1
    s = S(o, c)
    title(s, L([("FED HIKES ", "#fff"), ("+0.25%", YEL)], [("เฟดขึ้นดอกเบี้ย ", "#fff"), ("+0.25%", YEL)]))
    card(s)
    pic(s, "fed", 540, 600, 260, o + 0.2, framed=True)
    w = tagbox(s, 540, 800, L("WEDNESDAY DEC 9 (TH: DEC 10, 02:00)", "วันพุธ 9 ธ.ค. (ไทย 10 ธ.ค. 02:00)"), NAVY, "#fff", 28); s.fade(w, o + 0.4, 0.3)
    tq = FW("what", "quarter", "ศูนย์จุด")
    bar(s, 330, 1300, 220, 180, "#9aa3b8", o + 0.6, L("BEFORE", "ก่อน"), val="3.75–4.00%")
    bar(s, 750, 1300, 300, 180, RED2, FW("what", "four", "สี่ถึง"), L("NOW", "ตอนนี้"), val="4.00–4.25%")
    arrow2(s, 450, 1150, 630, 1090, NAVY, tq, 6)
    pl = tagbox(s, 540, 1000, "+0.25%", RED2, "#fff", 32); s.pop(pl, tq + 0.2, 0.35, 0.5)
    cue(tq + 0.2, "bell_A4", -20)

    # 3  12-0, second hike this year
    o, c = K("vote") - 0.1, K("press") - 0.1
    s = S(o, c)
    title(s, L([("THE VOTE: ", "#fff"), ("12 : 0", YEL)], [("ผลโหวต: ", "#fff"), ("12 : 0", YEL)]))
    card(s)
    pic(s, "vote", 260, 640, 300, o + 0.2)
    sc = txt(s, 720, 690, "12 : 0", 150, GRN2, op=0); s.pop(sc, FW("vote", "twelve", "สิบสอง"), 0.45, 0.6)
    yl = tagbox(s, 720, 800, L("ALL TWELVE SAID YES", "เห็นด้วยครบ 12 เสียง"), GRN2, "#fff", 28); s.fade(yl, FW("vote", "yes", "ครบ") + 0.2, 0.3)
    for k in range(12):
        mark(s, 180 + (k % 6) * 144, 990 + (k // 6) * 90, True, K("vote") + 0.3 + 0.06 * k)
    sh = tagbox(s, 540, 1270, L("2ND HIKE THIS YEAR", "ขึ้นครั้งที่ 2 ของปีนี้"), RED2, "#fff", 36); s.pop(sh, K("second") + 0.2, 0.35, 0.5)
    cue(K("second") + 0.2, "bell_A4", -22)

    # 4  the email, and an independent Fed
    o, c = K("press") - 0.1, K("doc") - 0.1
    s = S(o, c)
    title(s, L([("THE ", "#fff"), ("EMAIL", YEL)], [("อีเมลจาก", "#fff"), ("ทำเนียบขาว", YEL)]))
    card(s)
    pic(s, "email", 260, 650, 290, o + 0.2)
    e1 = tagbox(s, 690, 560, L("WHITE HOUSE", "ทำเนียบขาว"), NAVY, "#fff", 30); s.fade(e1, FW("press", "white", "ทำเนียบ"), 0.3)
    arrow2(s, 690, 610, 690, 680, NAVY, FW("press", "emailed", "อีเมล"), 6)
    e2 = tagbox(s, 690, 730, L("FED GOVERNORS", "กรรมการเฟด"), NAVY, "#fff", 30); s.fade(e2, FW("press", "emailed", "อีเมล") + 0.3, 0.3)
    e3 = tagbox(s, 690, 830, L("\"LOWER RATES\"", "\"ลดดอกเบี้ย\""), GRN2, "#fff", 30); s.pop(e3, FW("press", "lower", "ลด"), 0.35, 0.5)
    pic(s, "fed", 260, 1150, 240, K("indep"), framed=True)
    i1 = tagbox(s, 690, 1090, L("CHANGED NOTHING", "ไม่ได้ผล"), RED2, "#fff", 34); s.pop(i1, K("indep") + 0.2, 0.35, 0.5)
    i2 = tagbox(s, 690, 1210, L("THE FED DECIDES ON ITS OWN", "เฟดตัดสินใจเองอย่างอิสระ"), NAVY, "#fff", 28); s.fade(i2, FW("indep", "decides", "ตัดสิน"), 0.3, y=8)
    cue(K("indep") + 0.2, "bell_G4", -22)

    # 5  the doctor and the fever
    o, c = K("doc") - 0.1, K("med") - 0.1
    s = S(o, c)
    title(s, L([("THE FED = ", "#fff"), ("A DOCTOR", YEL)], [("เฟด = ", "#fff"), ("หมอ", YEL)]))
    card(s)
    pic(s, "steth", 270, 640, 290, FW("doc", "doctor", "หมอ"))
    d1 = tagbox(s, 270, 830, L("DOCTOR = FED", "หมอ = เฟด"), NAVY, "#fff", 30); s.fade(d1, FW("doc", "doctor", "หมอ") + 0.2, 0.3)
    pic(s, "thermo", 790, 640, 270, K("fever") + 0.1)
    d2 = tagbox(s, 790, 830, L("FEVER = INFLATION", "ไข้ = เงินเฟ้อ"), RED2, "#fff", 30); s.fade(d2, FW("fever", "inflation", "เงินเฟ้อ"), 0.3)
    ti = FW("fever", "three", "สามจุด")
    bar(s, 380, 1300, 300, 190, RED2, ti, L("INFLATION (YoY)", "เงินเฟ้อ (YoY)"), val="~3.7%")
    bar(s, 720, 1300, 162, 190, GRN2, FW("fever", "two", "เป้า"), L("FED TARGET", "เป้าเฟด"), val="2%")
    dbl = tagbox(s, 550, 1000, L("ALMOST 2X", "เกือบ 2 เท่า"), NAVY, "#fff", 28); s.pop(dbl, FW("fever", "double", "สองเท่า"), 0.35, 0.5)
    cue(ti + 0.3, "bell_A4", -22)

    # 6  the medicine: higher rates
    o, c = K("med") - 0.1, K("wait") - 0.1
    s = S(o, c)
    title(s, L([("THE ", "#fff"), ("MEDICINE", YEL)], [("ยาของ", "#fff"), ("หมอ", YEL)]))
    card(s)
    pic(s, "pill", 280, 640, 300, K("med") + 0.1)
    m1 = tagbox(s, 700, 640, L("MEDICINE = HIGHER RATES", "ยา = ขึ้นดอกเบี้ย"), RED2, "#fff", 30); s.pop(m1, FW("med", "rates", "ดอกเบี้ย"), 0.35, 0.5)
    steps = [(L("LOANS COST MORE", "กู้เงินแพงขึ้น"), RED2, FW("loan", "loans", "กู้")),
             (L("PEOPLE SPEND LESS", "คนใช้จ่ายน้อยลง"), NAVY, FW("loan", "spend", "ใช้จ่าย")),
             (L("PRICES COOL DOWN", "ราคาสินค้าเย็นลง"), GRN2, FW("loan", "cool", "เย็น"))]
    for k, (tx_, col, tt) in enumerate(steps):
        y = 930 + 150 * k
        p = tagbox(s, 540, y, tx_, col, "#fff", 36); s.pop(p, tt, 0.35, 0.5)
        if k:
            arrow2(s, 540, y - 105, 540, y - 45, NAVY, tt - 0.25, 6)
        cue(tt, "bell_C5", -26)

    # 7  but wait: the patient check-up
    o, c = K("wait") - 0.1, K("dots") - 0.1
    s = S(o, c)
    title(s, L([("BUT ", "#fff"), ("WAIT...", YEL)], [("แต่", "#fff"), ("เดี๋ยวนะ...", YEL)]))
    card(s)
    pic(s, "jobs", 540, 600, 240, o + 0.2)
    hd = tagbox(s, 540, 780, L("THE PATIENT'S CHECK-UP", "ผลตรวจคนไข้ (เศรษฐกิจ)"), NAVY, "#fff", 28); s.fade(hd, K("jobs"), 0.3)
    check_row(s, 900, L("NOV PAYROLLS", "การจ้างงาน พ.ย."), "−6,000", False, FW("jobs", "six", "หกพัน"))
    check_row(s, 1030, L("UNEMPLOYMENT", "อัตราว่างงาน"), "4.0%", True, FW("unemp", "four", "สี่เปอร์"))
    pic(s, "pill", 210, 1220, 130, K("strong") + 0.2)
    st = tagbox(s, 610, 1220, L("STRONG ENOUGH FOR MORE", "แข็งแรงพอจะกินยาต่อ"), GRN2, "#fff", 32); s.pop(st, FW("strong", "strong", "แข็งแรง"), 0.35, 0.5)
    cue(FW("strong", "strong", "แข็งแรง"), "bell_E5", -22)

    # 8  the forecast: 4.6% by end-2027
    o, c = K("dots") - 0.1, K("gold") - 0.1
    s = S(o, c)
    title(s, L([("THE BIG ", "#fff"), ("SURPRISE", YEL)], [("ที่", "#fff"), ("เซอร์ไพรส์กว่า", YEL)]))
    card(s)
    pic(s, "crystal", 230, 620, 240, o + 0.2)
    fc = tagbox(s, 670, 560, L("FED FORECAST (MEDIAN)", "คาดการณ์เฟด (ค่ากลาง)"), NAVY, "#fff", 28); s.fade(fc, K("dots") + 0.4, 0.3)
    fv = txt(s, 670, 720, "4.6%", 130, RED2, op=0); s.pop(fv, FW("dots2", "four", "สี่จุด"), 0.45, 0.6)
    fe = txt(s, 670, 790, L("BY END OF 2027", "ภายในสิ้นปี 2027"), 30, INK, op=0, weight=800); s.fade(fe, FW("dots2", "end", "สิ้นปี"), 0.3)
    s.path("M 140 1300 L 960 1300", "#c9c4b6", 3)
    t0 = FW("dots2", "four", "สี่จุด")
    pts = [(170, 1200), (380, 1200), (380, 1130), (600, 1130), (600, 1060), (900, 1060)]
    sp_ = s.path("M " + " L ".join(f"{x} {y}" for x, y in pts), RED2, 8); s.draw(sp_, t0 + 0.2, 1.4)
    n0 = tagbox(s, 220, 1250, L("NOW ~4.1%", "ตอนนี้ ~4.1%"), "#9aa3b8", "#fff", 24); s.fade(n0, t0 + 0.2, 0.3)
    n2 = tagbox(s, 850, 1010, "~4.6%", RED2, "#fff", 26); s.fade(n2, t0 + 1.5, 0.3)
    tm = FW("more", "two", "สอง")
    h1 = tagbox(s, 380, 1080, L("HIKE?", "ขึ้น?"), NAVY, "#fff", 24); s.pop(h1, tm - 0.2, 0.3, 0.5)
    h2 = tagbox(s, 600, 1010, L("HIKE?", "ขึ้น?"), NAVY, "#fff", 24); s.pop(h2, tm + 0.1, 0.3, 0.5)
    mo = tagbox(s, 540, 1370, L("≈ 2 MORE HIKES IN 2027", "ปีหน้าอาจขึ้นอีก ~2 ครั้ง"), RED2, "#fff", 30); s.pop(mo, tm + 0.4, 0.35, 0.5)
    cue(t0, "bell_A4", -22); cue(tm + 0.4, "bell_G4", -22)

    # 9  gold: up before, down after; the dollar
    o, c = K("gold") - 0.1, K("cpi") - 0.1
    s = S(o, c)
    title(s, L([("GOLD'S ", YEL), ("REACTION", "#fff")], [("ทอง", YEL), ("ตอบสนองยังไง", "#fff")]))
    card(s)
    fl = s.path("M 600 470 L 600 1000", NAVY, 3); s.fade(fl, K("gold") + 0.1, 0.3)
    ft = tagbox(s, 600, 470, L("FED 02:00 TH", "เฟดประกาศ 02:00"), NAVY, "#fff", 24); s.fade(ft, K("gold") + 0.1, 0.3)
    up = [(130, 900), (200, 860), (260, 880), (330, 800), (400, 820), (470, 730), (540, 750), (600, 650)]
    pu = s.path("M " + " L ".join(f"{x} {y}" for x, y in up), GOLDC, 8); s.draw(pu, K("gold") + 0.3, 1.4)
    b1 = tagbox(s, 330, 640, L("UP BEFORE", "บวกก่อนประกาศ"), GRN2, "#fff", 28); s.fade(b1, FW("gold", "higher", "บวก"), 0.3)
    dn = [(600, 650), (650, 760), (700, 730), (760, 880), (820, 850), (900, 960)]
    pd = s.path("M " + " L ".join(f"{x} {y}" for x, y in dn), RED2, 8); s.draw(pd, K("drop") + 0.2, 1.2)
    pr = tagbox(s, 880, 1030, "~3,730 (−0.8%)", RED2, "#fff", 30, 0, "end"); s.pop(pr, FW("drop", "thousand", "สามพัน"), 0.35, 0.5)
    pic(s, "dollar", 230, 1220, 200, K("usd"))
    u1 = updown(s, 360, 1220, True, GRN2, 30); s.pop(u1, K("usd") + 0.2, 0.3, 0.5)
    u2 = tagbox(s, 420, 1170, L("DOLLAR FIRMER", "ดอลลาร์แข็งขึ้น"), GRN2, "#fff", 30, 0, "start"); s.fade(u2, K("usd") + 0.2, 0.3)
    u3 = tagbox(s, 420, 1270, L("CASH & BONDS PAY MORE", "ถือเงินสด/พันธบัตรคุ้มกว่า"), NAVY, "#fff", 28, 0, "start"); s.fade(u3, FW("usd", "cash", "เงินสด"), 0.3)
    cue(K("drop") + 0.2, "bell_G4", -22)

    # 10  next test: CPI tonight
    o, c = K("cpi") - 0.1, K("next") - 0.1
    s = S(o, c)
    title(s, L([("NEXT TEST: ", YEL), ("CPI TONIGHT", "#fff")], [("ด่านต่อไป: ", YEL), ("CPI คืนนี้", "#fff")]))
    card(s)
    pic(s, "cart", 260, 650, 290, o + 0.2)
    cp = tagbox(s, 700, 540, L("20:30 THAI TIME", "20:30 เวลาไทย"), RED2, "#fff", 32); s.pop(cp, FW("cpi", "eight", "สองทุ่ม"), 0.35, 0.5)
    fl2 = txt(s, 700, 650, L("FORECAST (YoY)", "ตลาดคาด (YoY)"), 30, INK, op=0, weight=800); s.fade(fl2, K("exp") + 0.1, 0.3)
    fv2 = txt(s, 700, 780, "~3.7%", 120, RED2, op=0); s.pop(fv2, FW("exp", "three", "สามจุด"), 0.45, 0.6)
    react(s, 1020, L("HOTTER THAN EXPECTED", "สูงกว่าคาด"), RED2, False, K("hot") + 0.1)
    react(s, 1220, L("COOLER THAN EXPECTED", "ต่ำกว่าคาด"), GRN2, True, K("cool") + 0.1)

    # 11  dates to note
    o, c = K("next") - 0.1, K("plan") - 0.1
    s = S(o, c)
    title(s, L([("DATES TO ", "#fff"), ("NOTE", YEL)], [("วันที่ต้อง", "#fff"), ("จดไว้", YEL)]))
    card(s)
    cal(s, 300, 760, L("DEC", "ธ.ค."), "10", L("CPI · 20:30 TH", "CPI · 20:30"), K("next") - 0.05)
    cal(s, 780, 760, L("JAN", "ม.ค."), "28", L("FED · 02:00 TH", "เฟด · 02:00"), FW("next", "january", "มกรา"), NAVY)
    nt = tagbox(s, 540, 1200, L("NEXT FED MEETING: JAN 26–27 (US)", "ประชุมเฟดครั้งหน้า: 26–27 ม.ค. (เวลาสหรัฐ)"), NAVY, "#fff", 28); s.fade(nt, FW("next", "january", "มกรา") + 0.4, 0.3, y=8)

    # 12  how to handle it
    o, c = K("plan") - 0.1, K("ask") - 0.1
    s = S(o, c)
    title(s, L([("TRADE IT ", "#fff"), ("SAFELY", YEL)], [("เทรดยังไง", "#fff"), ("ให้รอด", YEL)]))
    card(s)
    pic(s, "lightning", 250, 600, 240, K("plan") + 0.1)
    bs = tagbox(s, 680, 600, L("BIG NEWS = BIG SWINGS", "ข่าวใหญ่ = สะบัดแรง"), RED2, "#fff", 30); s.pop(bs, K("plan") + 0.3, 0.35, 0.5)
    l1 = tagbox(s, 310, 860, L("SMALLER LOT", "ลด LOT"), NAVY, "#fff", 34); s.pop(l1, FW("lot", "lot", "lot"), 0.35, 0.5)
    l2 = tagbox(s, 730, 860, L("ALWAYS A STOP LOSS", "STOP LOSS ทุกครั้ง"), RED2, "#fff", 34); s.pop(l2, FW("lot", "stop", "stop"), 0.35, 0.5)
    for k, (en, th, col, w_en, w_th) in enumerate((("WAIT", "รอ", "#9aa3b8", "wait", "รอ"), ("SWEEP", "SWEEP", RED2, "sweep", "sweep"), ("CHoCH", "CHoCH", GRN2, "change", "change"))):
        tt = FW("sweep", w_en, w_th)
        p = tagbox(s, 250 + 290 * k, 1150, L(en, th), col, "#fff", 34); s.pop(p, tt, 0.35, 0.5)
        if k: arrow2(s, 250 + 290 * k - 200, 1150, 250 + 290 * k - 95, 1150, NAVY, tt - 0.1, 6)
    cue(K("plan") + 0.1, "whoosh-short_2", -24); cue(FW("sweep", "change", "change"), "bell_E5", -22)

    # 13  your call
    o, c = K("ask") - 0.1, K("order") - 0.05
    s = S(o, c)
    title(s, L([("YOUR ", "#fff"), ("CALL", YEL)], [("คุณคิด", "#fff"), ("ยังไง?", YEL)]))
    card(s)
    pic(s, "crystal", 540, 680, 360, K("ask") + 0.1)
    pb = tagbox(s, 540, 960, L("ANOTHER HIKE IN JANUARY?", "มกราคมเฟดจะขึ้นอีกไหม?"), NAVY, "#fff", 36); s.pop(pb, K("ask") + 0.4, 0.35, 0.5)
    tc = FW("ask", "tell", "คอมเมนต์")
    pic(s, "chat", 330, 1200, 220, tc)
    cm = tagbox(s, 690, 1200, L("COMMENT BELOW", "คอมเมนต์บอกกัน"), RED2, "#fff", 34); s.pop(cm, tc + 0.2, 0.35, 0.5)
    cue(tc, "bell_C5", -22)

    captions_big()
    outro_navy()
    write_paper()
