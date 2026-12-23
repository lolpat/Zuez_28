"""MSNR DEEP DIVE v2 (the detailed remake): scripts with a [mark] before every sentence, and the on-screen captions per
mark. Every mark drives one chart action in the episode's scene file (ep01.py ...). Facts: briefs/msnr-deep/RESEARCH.md.
Scripts are original wording. Stops and targets are examples only; no win rates (none tested exists)."""

OUT_EN = "[order] Order the market. [dont] Don't let the market order you. [follow] Follow for the next part."
OUT_EN_LAST = "[order] Order the market. [dont] Don't let the market order you. [follow] Follow for more."
OUT_TH = "[order] Order the market. [dont] อย่าให้ตลาดเป็นฝ่ายสั่งคุณ [follow] กดติดตามไว้นะครับ"

EP = {}

EP[1] = dict(
    title="CLASSIC A", cover=("CLASSIC A", "WHERE TO DRAW IT", "CLASSIC A", "ลากตรงไหน?"),
    en="""
[hook] Two traders mark the same Classic A. [h2] One uses the wick. [h3] One uses the close. [h4] Only one is right.
[def] A Classic A is a peak on the close line. [d2] On candles: a bullish candle, then a bearish one. [d3] The level is the bullish candle's close. [d4] Not the wick. [d5] Not a zone. One exact price.
[valid] It counts when price moves clearly in, and clearly out. [v2] A flat, choppy top doesn't count. [v3] A wick above it is only a touch. [v4] A body close above breaks it, and it becomes an RBS.
[fresh] A new level is fresh. [f2] The first wick that tags it makes it unfresh.
[use] Now a full example. Not a signal. [u1] The higher timeframe points down. [u2] Price rallies back into a fresh A. [u3] On a lower timeframe, a bearish engulfing candle confirms. [u4] Entry at the next open. [u5] The stop goes beyond the wick tip, plus the spread. [u6] The target is the next fresh V. [u7] At least one to two.
[m1] Mistake one: the line at the wick. [m2] Mistake two: a zone instead of one price. [m3] Mistake three: selling the touch with no confirmation.
[disagree] Teachers disagree on the stop. [s1] One uses the wick tip plus spread. [s2] Another uses the lower timeframe high plus a buffer, and skips any target under one and a half times the stop. [pick] No source shows a tested win rate. [p2] Pick one rule.
[recap] Save this. [r1] The bullish candle's close. [r2] Fresh until a wick tags it. [r3] A body close above makes it an RBS. [next] Next: the Classic V.
""" + OUT_EN,
    th="""
[hook] เทรดเดอร์สองคน ลากคลาสสิก เอ ตัวเดียวกัน [h2] คนหนึ่งลากที่ไส้เทียน [h3] อีกคนลากที่ราคาปิด [h4] ถูกแค่คนเดียว
[def] คลาสสิก เอ คือยอดบนกราฟเส้นราคาปิด [d2] บนแท่งเทียน คือแท่งขาขึ้น ตามด้วยแท่งขาลง [d3] ระดับคือราคาปิดของแท่งขาขึ้น [d4] ไม่ใช่ไส้เทียน [d5] ไม่ใช่โซน เป็นราคาเดียว
[valid] นับได้ เมื่อราคาเข้าชัด และออกชัด [v2] ยอดแบนที่แกว่งไปมา ไม่นับ [v3] ไส้เทียนที่ทะลุขึ้นไป เป็นแค่การแตะ [v4] ถ้าเนื้อเทียนปิดเหนือระดับ คือเบรก และกลายเป็น อาร์ บี เอส
[fresh] ระดับที่เพิ่งเกิด ยังเฟรช [f2] ไส้เทียนแรกที่มาแตะ จะทำให้มันอันเฟรช
[use] ตัวอย่างเต็ม ไม่ใช่สัญญาณเทรด [u1] ไทม์เฟรมใหญ่ชี้ลง [u2] ราคาเด้งกลับขึ้นมาที่คลาสสิก เอ ที่ยังเฟรช [u3] ในไทม์เฟรมเล็ก แท่งกลืนกินขาลงยืนยัน [u4] เข้าที่ราคาเปิดแท่งถัดไป [u5] จุดตัดขาดทุน อยู่เลยปลายไส้ บวกสเปรด [u6] เป้าหมายคือระดับวีที่เฟรชถัดไป [u7] อย่างน้อยหนึ่งต่อสอง
[m1] ข้อผิดพลาดแรก ลากเส้นที่ไส้เทียน [m2] ข้อสอง ลากเป็นโซน แทนที่จะเป็นราคาเดียว [m3] ข้อสาม ขายตอนแตะ โดยไม่รอสัญญาณยืนยัน
[disagree] เรื่องจุดตัดขาดทุน แต่ละคนสอนต่างกัน [s1] แบบแรก ใช้ปลายไส้บวกสเปรด [s2] อีกแบบ ใช้จุดสูงสุดในไทม์เฟรมเล็กบวกกันชน และข้ามเทรดที่เป้าไม่ถึงหนึ่งจุดห้าเท่า [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ผ่านการทดสอบ [p2] เลือกกฎเดียว
[recap] เซฟไว้เลย [r1] ราคาปิดของแท่งขาขึ้น [r2] เฟรชจนกว่าไส้เทียนจะแตะ [r3] เนื้อเทียนปิดเหนือระดับ คือ อาร์ บี เอส [next] ตอนต่อไป คลาสสิก วี
""" + OUT_TH,
    caps=dict(
        hook=("SAME LEVEL, TWO LINES", "ระดับเดียว สองเส้น"),
        h2=("TRADER 1: THE WICK", "คนที่ 1: ไส้เทียน"),
        h3=("TRADER 2: THE CLOSE", "คนที่ 2: ราคาปิด"),
        **{"def": ("A PEAK ON THE CLOSE LINE", "ยอดบนกราฟเส้นราคาปิด")},
        d2=("BULLISH, THEN BEARISH", "แท่งขาขึ้น → แท่งขาลง"),
        d3=("LEVEL = THE BULLISH CLOSE", "ระดับ = CLOSE แท่งขาขึ้น"),
        d4=("NOT THE WICK", "ไม่ใช่ไส้เทียน"),
        d5=("NOT A ZONE · ONE PRICE", "ไม่ใช่โซน · ราคาเดียว"),
        valid=("CLEAR IN, CLEAR OUT", "เข้าชัด ออกชัด"),
        v2=("FLAT, CHOPPY TOP = NO", "ยอดแบน แกว่ง = ไม่นับ"),
        v3=("WICK ABOVE = ONLY A TOUCH", "ไส้ทะลุ = แค่แตะ"),
        v4=("BODY CLOSE ABOVE = RBS", "BODY ปิดเหนือ = RBS"),
        fresh=("NEW LEVEL = FRESH", "ระดับใหม่ = FRESH"),
        f2=("FIRST WICK TAG = UNFRESH", "ไส้แรกที่แตะ = UNFRESH"),
        use=("FULL EXAMPLE · NOT A SIGNAL", "ตัวอย่างเต็ม · ไม่ใช่สัญญาณ"),
        u1=("HIGHER TIMEFRAME POINTS DOWN", "TF ใหญ่ชี้ลง"),
        u2=("PRICE RETURNS TO A FRESH A", "ราคากลับมาที่ A ที่ยังเฟรช"),
        u3=("LOWER TF: BEARISH ENGULFING", "TF เล็ก: แท่งกลืนกินขาลง"),
        u4=("ENTRY AT THE NEXT OPEN", "เข้าที่ราคาเปิดแท่งถัดไป"),
        u5=("STOP: WICK TIP + SPREAD", "SL: ปลายไส้ + สเปรด"),
        u6=("TARGET: THE NEXT FRESH V", "เป้า: V ที่เฟรชถัดไป"),
        m1=("MISTAKE 1: THE WICK LINE", "พลาดข้อ 1: เส้นที่ไส้"),
        m2=("MISTAKE 2: A ZONE", "พลาดข้อ 2: ลากเป็นโซน"),
        m3=("MISTAKE 3: NO CONFIRMATION", "พลาดข้อ 3: ไม่รอยืนยัน"),
        disagree=("TEACHERS DISAGREE: THE STOP", "สอนต่างกัน: จุด SL"),
        s1=("RULE A: WICK TIP + SPREAD", "กฎ A: ปลายไส้ + สเปรด"),
        s2=("RULE B: LOWER-TF HIGH + BUFFER", "กฎ B: จุดสูงสุด TF เล็ก + กันชน"),
        pick=("NO TESTED WIN RATE · PICK ONE", "ไม่มีวินเรทที่ทดสอบ · เลือกหนึ่ง"),
    ),
    nxt=("CLASSIC V", "CLASSIC V"),
)
