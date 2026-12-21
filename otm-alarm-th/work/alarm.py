"""OTM general-mindset short "Nerves aren't a warning" (EN otm-alarm / TH otm-alarm-th).
A woman stands outside a room before her first talk: heart racing, cold hands, everything says leave. She walks in
anyway; ten seconds later the alarm goes quiet. Nerves aren't proof you're not ready; they're a smoke alarm over burnt
toast: loud, but no fire. Feel it, name it ("just the alarm"), move for ten seconds. Where most go wrong: waiting for
the alarm to stop first; it stops because you start. Original script and drawings; not medical advice."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  she stands outside the room before her first talk: heart racing, cold hands, leave
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "THAT NERVOUS FEELING ISN'T A WARNING", "ความประหม่า ไม่ใช่สัญญาณอันตราย")
    floor(s, K("story"))
    dr = door(s, 720, 1150, 200, 360); s.fade(dr, K("story"))
    dl = txt(s, 720, 760, "FIRST TALK", "พูดบนเวทีครั้งแรก", 22, LBL); s.fade(dl, K("story") + 0.2)
    f = fig(s, 380, 0.8); s.fade(f, K("story") + 0.2)
    th_ = FWs("story", "Heart", "ใจเต้น")
    hr = heart(s, 380, 820, 34); s.pop(hr, th_ - 0.1, 0.3, 0.4); beat(hr, th_ + 0.2, 6)
    tc = FWs("story", "Cold", "มือเย็น")
    ch = note_chip(s, 220, 980, 200, "COLD HANDS", "มือเย็น", WHITE, 20); s.pop(ch, tc - 0.1, 0.3, 0.5)
    tlv = FWs("story", "leave", "หนี")
    lv = bubble(s, 380, 680, 200, "LEAVE!", "หนี!", RED, WHITE, 28, 1); s.pop(lv, tlv - 0.2, 0.3, 0.5)

    # 2  she walks in anyway; ten seconds later the alarm goes quiet
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    floor(s, o)
    dr = door(s, 720, 1150, 200, 360, GOLDC); s.fade(dr, o + 0.05, 0.2)
    f = fig(s, 380, 0.8); s.fade(f, o + 0.05, 0.2)
    tw = FWs("reveal", "walks", "เดินเข้า")
    tl(f'tl.to("#{f}", {{x: 340, duration: 1.0, ease: "power2.inOut"}}, {tw:.3f});')
    t10 = FWs("reveal", "Ten", "สิบวินาที")
    cd = counter_at(s, 540, 640, [(t10 - 0.6 + 0.12 * k, str(10 - k)) for k in range(11)], 110, GOLDC); s.fade(cd, t10 - 0.6)
    tq = FWs("reveal", "quiet", "เงียบ")
    qt = fpill(s, 540, 760, "ALARM: QUIET", "สัญญาณเตือน: เงียบ", GOLDC, "#1a1208", 30); s.pop(qt, tq - 0.2, 0.4, 0.6)
    recolor(f, tq, GOLDC)

    # 3  nerves = "not ready"? a smoke alarm over burnt toast: loud, but no fire
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“NERVES = I'M NOT READY”", "“ประหม่า = ยังไม่พร้อม”", 34, LBL); s.fade(hd, o + 0.15)
    ts = FWs("proof", "smoke", "ควัน")
    al = alarm_icon(s, 540, 700, 70); s.pop(al, ts - 0.2, 0.4, 0.5)
    waves(s, 540, 700, ts + 0.1, 3, RED, 80, 24, 3)
    tt = FWs("proof", "toast", "ขนมปัง")
    tst = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="470" y="900" width="140" height="120" rx="30" fill="#5a3a1a" stroke="{WHITE}" stroke-width="3"/>'
                f'<path d="M 510 880 q 10 -20 0 -40 M 550 880 q 10 -20 0 -40 M 590 880 q 10 -20 0 -40" stroke="{GREY}" stroke-width="4" fill="none"/></g>', "ts")
    s.fade(tst, tt - 0.2)
    tl_ = FWs("proof", "Loud", "ดังมาก")
    lf = fpill(s, 540, 1100, "LOUD, BUT NO FIRE", "ดังมาก แต่ไม่มีไฟ", GOLDC, "#1a1208", 32); s.pop(lf, tl_ - 0.1, 0.4, 0.6)

    # 4  what do you do when it goes off? feel it, name it, move for ten seconds
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "WHEN IT GOES OFF?", "พอมันดังต้องทำยังไง?")
    steps = [("1 · FEEL IT", "1 · รับรู้มัน", "Feel", "รับรู้"), ("2 · NAME IT: “JUST THE ALARM”", "2 · เรียกชื่อ: “แค่สัญญาณเตือน”", "Name", "เรียกชื่อ"),
             ("3 · MOVE FOR 10 SECONDS", "3 · ขยับ 10 วินาที", "move", "ขยับ")]
    for k, (en, th, we, wt) in enumerate(steps):
        p = fpill(s, 540, 680 + 120 * k, en, th, GOLDC if k == 2 else WHITE, "#1a1208" if k == 2 else "#111", 32); s.pop(p, FWs("answer", we, wt) - 0.2, 0.4, 0.6)

    # 5  where most go wrong: waiting for the alarm to stop first; it stops because you start
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    w1 = ftxt(s, 540, 680, "QUIET → THEN START", "เงียบก่อน → ค่อยเริ่ม", 38, WHITE); s.fade(w1, o + 0.6)
    tst = FWs("wrong", "stops", "เงียบเพราะ")
    strike(s, 540, 667, 560, tst - 0.4)
    w2 = fpill(s, 540, 860, "START → THEN QUIET", "เริ่ม → แล้วมันเงียบเอง", GOLDC, "#1a1208", 40); s.pop(w2, tst, 0.4, 0.6)
    mark_ok(s, 540, 980, tst + 0.4, 26)

    # 6  next time count to ten and take the first step; comment what you'll do nervous
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "NEXT TIME", "ครั้งหน้า", "WHAT WILL YOU DO NERVOUS?", "คุณจะทำอะไร?")
    tc = FWs("challenge", "count", "นับ")
    cd = counter_at(s, 540, 820, [(tc + 0.15 * k, str(k + 1)) for k in range(10)], 120, GOLDC); s.fade(cd, tc)
    st = fpill(s, 540, 940, "FIRST STEP", "ก้าวแรก", WHITE, "#111", 30); s.pop(st, FWs("challenge", "step", "ก้าวแรก") - 0.2, 0.4, 0.6)

    # 7  nerves don't mean stop; feel it, and move anyway
    close_scene(K("close") - 0.1, K("order") - 0.05, "NERVES DON'T MEAN STOP.", "ความประหม่าไม่ได้แปลว่าให้หยุด", "FEEL IT, AND MOVE ANYWAY.", "รู้สึกได้ แล้วขยับต่อไป")

    outro(K("order") - 0.05)
