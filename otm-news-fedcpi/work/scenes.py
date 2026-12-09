"""OTM news "Gold's double test: the Fed, then CPI" (EN Quentin / TH Patinya) in the paper style (work/paper.py).
Facts (checked 9 Dec 2026): FOMC 8-9 Dec, decision 9 Dec 2:00 pm ET (02:00 Thu 10 Dec Thailand), press conference
2:30 pm ET (02:30 TH); markets price a 25 bp hike to 4.00-4.25% (CME FedWatch ~95-99%); last yearly CPI reading 3.7%
(Sep; Oct annual rate not published); Nov payrolls -6K vs ~80K expected, unemployment 4.0% (from 4.1%); gold ~3,770-3,785,
below 3,800; Nov CPI on Thu 10 Dec 8:30 am ET (20:30 TH), consensus ~3.7% YoY. Education only, not financial advice.
Look inspired by a Thai news clip the trader shared; script, pictures and voice are our own."""
from otm import *
from paper import *
from story import FW

GOLDC = "#c9a227"


def row(s, y, picname, num, head, sub, t, col=NAVY):
    pic(s, picname, 200, y, 200, t)
    n = s.add(f'<g id="@ID@" style="opacity:0"><circle cx="330" cy="{y - 52}" r="26" fill="{col}"/>'
              f'<text x="330" y="{y - 42}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="28" fill="#fff">{num}</text></g>', "nm")
    s.pop(n, t + 0.1, 0.3, 0.5)
    h = tagbox(s, 372, y - 52, head, col, "#ffffff", 30, 0, "start"); s.fade(h, t + 0.15, 0.3, y=8)
    if sub:
        b = txt(s, 372, y + 26, sub, 30, INK, "start", 0, 700); s.fade(b, t + 0.35, 0.3)
    cue(t, "bell_C5", -24)


def react(s, y, text, col, up, t):
    """'<condition>'  ->  GOLD up / down"""
    a = tagbox(s, 90, y, text, col, "#fff", 32, 0, "start"); s.fade(a, t, 0.3, y=8)
    arrow2(s, 640, y, 720, y, NAVY, t + 0.25, 6)
    g = tagbox(s, 800, y, L("GOLD", "ทอง"), GOLDC, "#fff", 32); s.pop(g, t + 0.45, 0.3, 0.5)
    u = updown(s, 905, y, up, GRN2 if up else RED2, 26); s.pop(u, t + 0.6, 0.3, 0.5)
    cue(t + 0.45, "bell_E5" if up else "bell_G4", -24)


def build():
    chrome("GOLD NEWS · DEC 9", "ข่าวทอง · 9 ธ.ค.")

    # 1  hook: two tests in two days
    o, c = 0, K("fed") - 0.1
    s = S(o, c, first=True)
    title(s, L([("GOLD'S ", "#fff"), ("DOUBLE TEST", YEL)], [("ทองเจอ ", "#fff"), ("2 ด่าน", YEL)]))
    card(s)
    pic(s, "hurdle", 540, 720, 420, 0.2)
    t1, t2 = FW("hook", "fed", "ด่านแรก"), FW("hook", "cpi", "cpi")
    pic(s, "fed", 290, 1150, 230, t1, framed=True)
    a = tagbox(s, 290, 1330, L("TEST 1: THE FED", "ด่าน 1: เฟด"), NAVY, "#fff", 30); s.fade(a, t1 + 0.2, 0.3)
    pic(s, "cart", 790, 1150, 250, t2)
    b = tagbox(s, 790, 1330, L("TEST 2: CPI", "ด่าน 2: CPI"), RED2, "#fff", 30); s.fade(b, t2 + 0.2, 0.3)
    q = txt(s, 860, 580, "?", 150, NAVY, op=0); s.pop(q, K("q") + 0.1, 0.4, 0.4)
    cue(0.2, "whoosh-short_1", -22); cue(K("q") + 0.1, "bell_G4", -22)

    # 2  test 1: the Fed, a hike priced as almost certain
    o, c = K("fed") - 0.1, K("why") - 0.1
    s = S(o, c)
    title(s, L([("TEST 1: ", YEL), ("THE FED", "#fff")], [("ด่าน 1: ", YEL), ("เฟด", "#fff")]))
    card(s)
    pic(s, "fed", 260, 610, 280, o + 0.2, framed=True)
    m = tagbox(s, 700, 540, L("LAST MEETING OF 2026", "ประชุมนัดสุดท้ายของปี"), NAVY, "#fff", 30); s.fade(m, FW("fed", "last", "ด่านแรก") + 0.5, 0.3)
    ol = txt(s, 700, 640, L("HIKE ODDS", "โอกาสขึ้นดอกเบี้ย"), 30, INK, op=0, weight=800); s.fade(ol, K("odds") + 0.1, 0.3)
    od = txt(s, 700, 760, "~95%+", 110, RED2, op=0); s.pop(od, FW("odds", "almost", "ตลาดคาด") + 0.2, 0.45, 0.6)
    ta = FW("odds", "taking", "ไปอยู่ที่")
    bar(s, 330, 1300, 250, 170, "#9aa3b8", ta - 0.6, L("NOW", "ตอนนี้"), val="3.75–4.00%")
    bar(s, 750, 1300, 330, 170, RED2, ta + 0.2, L("EXPECTED", "ตลาดคาด"), val="4.00–4.25%")
    arrow2(s, 450, 1150, 630, 1100, NAVY, ta + 0.1, 6)
    pl = tagbox(s, 540, 1000, "+0.25%", RED2, "#fff", 30); s.pop(pl, ta + 0.3, 0.35, 0.5)
    cue(FW("odds", "almost", "ตลาดคาด") + 0.2, "bell_A4", -20); cue(ta + 0.2, "bell_C5", -24)

    # 3  why: inflation 3.7% vs the 2% target
    o, c = K("why") - 0.1, K("jobs") - 0.1
    s = S(o, c)
    title(s, L([("WHY ", "#fff"), ("HIKE?", YEL)], [("ทำไมต้อง", "#fff"), ("ขึ้น?", YEL)]))
    card(s)
    pic(s, "thermo", 540, 590, 260, o + 0.2)
    ti = FW("infl", "three", "สามจุด")
    bar(s, 360, 1290, 380, 190, RED2, ti, L("LATEST CPI (YoY)", "CPI ล่าสุด (YoY)"), val="3.7%")
    bar(s, 720, 1290, 205, 190, GRN2, FW("infl", "two", "ยังห่าง"), L("FED TARGET", "เป้าเฟด"), val="2%")
    fa = tagbox(s, 720, 830, L("FAR ABOVE TARGET", "ยังห่างเป้ามาก"), NAVY, "#fff", 30); s.pop(fa, FW("infl", "far", "ยังห่าง") + 0.2, 0.35, 0.5)
    cue(ti + 0.3, "bell_A4", -22)

    # 4  jobs: payrolls -6K vs ~80K expected; unemployment 4.0%
    o, c = K("jobs") - 0.1, K("gold") - 0.1
    s = S(o, c)
    title(s, L([("JOBS: ", "#fff"), ("MIXED", YEL)], [("ตลาดงาน: ", "#fff"), ("สวนทาง", YEL)]))
    card(s)
    pic(s, "jobs", 230, 640, 250, o + 0.2)
    nf = tagbox(s, 680, 520, L("NOV NON-FARM PAYROLLS", "NON-FARM เดือน พ.ย."), NAVY, "#fff", 28); s.fade(nf, FW("jobs", "november", "non-farm"), 0.3)
    bar(s, 560, 940, 250, 160, "#9aa3b8", FW("jobs", "eighty", "แปดหมื่น"), L("EXPECTED", "คาด"), val="~+80K")
    bar(s, 820, 940, 16, 160, RED2, FW("jobs", "fell", "ติดลบ"), L("ACTUAL", "จริง"), val="−6K")
    un = tagbox(s, 540, 1130, L("UNEMPLOYMENT 4.0% (FROM 4.1%)", "อัตราว่างงาน 4.0% (จาก 4.1%)"), GRN2, "#fff", 32); s.pop(un, FW("unemp", "four", "สี่เปอร์") , 0.35, 0.5)
    rm = tagbox(s, 540, 1260, L("FED STILL HAS ROOM TO HIKE", "เฟดยังมีเหตุผลให้ขึ้น"), NAVY, "#fff", 30); s.fade(rm, FW("unemp", "room", "เฟดจึง"), 0.3, y=8)
    cue(FW("jobs", "fell", "ติดลบ"), "bell_G4", -22); cue(FW("unemp", "four", "สี่เปอร์"), "bell_C5", -24)

    # 5  gold now ~3,780, under 3,800
    o, c = K("gold") - 0.1, K("priced") - 0.1
    s = S(o, c)
    title(s, L([("GOLD ", YEL), ("RIGHT NOW", "#fff")], [("ทอง", YEL), ("ตอนนี้", "#fff")]))
    card(s)
    rl = s.path("M 120 770 L 960 770", RED2, 5); s.draw(rl, FW("gold", "stuck", "ยังติด") - 0.2, 0.5)
    rt = tagbox(s, 950, 715, L("RESISTANCE 3,800", "แนวต้าน 3,800"), RED2, "#fff", 28, 0, "end"); s.fade(rt, FW("gold", "stuck", "ยังติด"), 0.3)
    pts = [(140, 1220), (220, 1120), (290, 1170), (380, 1000), (450, 1060), (540, 860), (600, 930), (670, 800), (730, 870), (790, 812)]
    pp = s.path("M " + " L ".join(f"{x} {y}" for x, y in pts), GOLDC, 8); s.draw(pp, K("gold") + 0.1, 1.6)
    pr = tagbox(s, 800, 900, "~3,780", GOLDC, "#fff", 40); s.pop(pr, FW("gold", "seven", "สามพันเจ็ด") + 0.2, 0.35, 0.5)
    pic(s, "gold", 790, 1180, 240, K("gold") + 0.6)
    st = tagbox(s, 330, 1320, L("NOT ABOVE 3,800 YET", "ยังไม่ผ่าน 3,800"), NAVY, "#fff", 30); s.fade(st, FW("gold", "under", "ยังติด") + 0.3, 0.3)
    cue(FW("gold", "stuck", "ยังติด"), "bell_G4", -22)

    # 6  the hike is priced in; the tone about next year matters
    o, c = K("priced") - 0.1, K("cpi") - 0.1
    s = S(o, c)
    title(s, L([("LISTEN FOR ", "#fff"), ("THE TONE", YEL)], [("ฟัง", "#fff"), ("น้ำเสียงเฟด", YEL)]))
    card(s)
    pi_ = tagbox(s, 540, 500, L("THE HIKE = ALREADY PRICED IN", "ขึ้นดอกเบี้ย = ตลาดรู้แล้ว"), NAVY, "#fff", 30); s.pop(pi_, K("priced") + 0.2, 0.35, 0.5)
    pic(s, "mic", 260, 730, 240, K("tone") + 0.1)
    p1 = tagbox(s, 680, 690, L("PRESS CONFERENCE", "งานแถลงข่าว"), NAVY, "#fff", 30); s.fade(p1, K("tone") + 0.3, 0.3)
    p2 = tagbox(s, 680, 780, L("WHAT ABOUT 2027?", "ปีหน้าจะยังไง?"), "#ffffff", NAVY, 30); s.fade(p2, FW("tone", "next", "ปีหน้า"), 0.3)
    react(s, 1020, L("MORE HIKES SIGNALLED", "ส่งสัญญาณขึ้นต่อ"), RED2, False, K("hawk") + 0.1)
    react(s, 1220, L("RATES HIGH ENOUGH", "ดอกเบี้ยสูงพอแล้ว"), GRN2, True, K("dove") + 0.1)

    # 7  test 2: CPI, ~3.7% expected
    o, c = K("cpi") - 0.1, K("times") - 0.1
    s = S(o, c)
    title(s, L([("TEST 2: ", YEL), ("CPI", "#fff")], [("ด่าน 2: ", YEL), ("CPI", "#fff")]))
    card(s)
    pic(s, "cart", 260, 650, 300, o + 0.2)
    cp = tagbox(s, 700, 540, L("NOVEMBER CPI (YoY)", "CPI เดือน พ.ย. (YoY)"), NAVY, "#fff", 30); s.fade(cp, FW("cpi", "november", "เดือน"), 0.3)
    fl = txt(s, 700, 650, L("FORECAST", "ตลาดคาด"), 30, INK, op=0, weight=800); s.fade(fl, K("exp") + 0.1, 0.3)
    fv = txt(s, 700, 780, "~3.7%", 120, RED2, op=0); s.pop(fv, FW("exp", "three", "สามจุด"), 0.45, 0.6)
    react(s, 1020, L("HOTTER THAN EXPECTED", "สูงกว่าคาด"), RED2, False, K("hot") + 0.1)
    react(s, 1220, L("COOLER THAN EXPECTED", "ต่ำกว่าคาด"), GRN2, True, K("cool") + 0.1)

    # 8  the times
    o, c = K("times") - 0.1, K("plan") - 0.1
    s = S(o, c)
    title(s, L([("WHEN ", YEL), ("IT LANDS", "#fff")], [("เวลา", "#fff"), ("ไทย", YEL)]))
    card(s)
    row(s, 580, "fed", "1", L("FED · WED 2:00 PM ET", "เฟดประกาศผล · 02:00"), L("Thailand: Thu Dec 10, 02:00", "พฤหัสที่ 10 ธ.ค."), K("times") + 0.1)
    row(s, 880, "mic", "2", L("PRESS · 2:30 PM ET", "แถลงข่าว · 02:30"), L("Thailand: Thu Dec 10, 02:30", "พฤหัสที่ 10 ธ.ค."), K("press"))
    row(s, 1180, "cart", "3", L("CPI · THU 8:30 AM ET", "CPI · 20:30"), L("Thailand: Thu Dec 10, 20:30", "พฤหัสที่ 10 ธ.ค. (วันเดียวกัน)"), K("cpit"), RED2)

    # 9  how to handle it
    o, c = K("plan") - 0.1, K("ask") - 0.1
    s = S(o, c)
    title(s, L([("TRADE IT ", "#fff"), ("SAFELY", YEL)], [("เทรดยังไง", "#fff"), ("ให้รอด", YEL)]))
    card(s)
    pic(s, "lightning", 250, 600, 240, K("plan") + 0.1)
    bs = tagbox(s, 680, 600, L("BIG SWINGS BOTH DAYS", "ราคาอาจสะบัดแรง"), RED2, "#fff", 30); s.pop(bs, K("plan") + 0.3, 0.35, 0.5)
    l1 = tagbox(s, 310, 860, L("SMALLER LOT", "ลด LOT"), NAVY, "#fff", 34); s.pop(l1, FW("lot", "lot", "lot"), 0.35, 0.5)
    l2 = tagbox(s, 730, 860, L("ALWAYS A STOP LOSS", "STOP LOSS ทุกครั้ง"), RED2, "#fff", 34); s.pop(l2, FW("lot", "stop", "stop"), 0.35, 0.5)
    orr = txt(s, 540, 1035, L("OR", "หรือ"), 40, INK, op=0); s.fade(orr, K("wait"), 0.3)
    for k, (en, th, col, w_en, w_th) in enumerate((("WAIT", "รอข่าว", "#9aa3b8", "news", "รอข่าว"), ("SWEEP", "SWEEP", RED2, "sweep", "sweep"), ("CHoCH", "CHoCH", GRN2, "change", "change"))):
        tt = FW("wait", w_en, w_th)
        p = tagbox(s, 250 + 290 * k, 1200, L(en, th), col, "#fff", 34); s.pop(p, tt, 0.35, 0.5)
        if k: arrow2(s, 250 + 290 * k - 200, 1200, 250 + 290 * k - 95, 1200, NAVY, tt - 0.1, 6)
    cue(K("plan") + 0.1, "whoosh-short_2", -24); cue(FW("wait", "change", "change"), "bell_E5", -22)

    # 10  your call
    o, c = K("ask") - 0.1, K("order") - 0.05
    s = S(o, c)
    title(s, L([("YOUR ", "#fff"), ("CALL", YEL)], [("คุณคิด", "#fff"), ("ยังไง?", YEL)]))
    card(s)
    pic(s, "hurdle", 540, 700, 400, K("ask") + 0.1)
    pb = tagbox(s, 540, 1000, L("PASS BOTH TESTS?", "ผ่านทั้ง 2 ด่านไหม?"), NAVY, "#fff", 36); s.pop(pb, K("ask") + 0.4, 0.35, 0.5)
    tc = FW("ask", "tell", "คอมเมนต์")
    pic(s, "chat", 330, 1220, 220, tc)
    cm = tagbox(s, 690, 1220, L("COMMENT BELOW", "คอมเมนต์บอกกัน"), RED2, "#fff", 34); s.pop(cm, tc + 0.2, 0.35, 0.5)
    cue(tc, "bell_C5", -22)

    captions_big()
    outro_navy()
    write_paper()
