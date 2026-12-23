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

EP[2] = dict(
    title="CLASSIC V", cover=("CLASSIC V", "WICK OR CLOSE?", "CLASSIC V", "ไส้ หรือ ราคาปิด?"),
    en="""
[hook] Price dips into a Classic V and bounces. [h2] One trader bought the lowest wick. [h3] Another bought the close. [h4] Only the close is the V.
[def] A Classic V is a dip on the close line. [d2] On candles: a bearish candle, then a bullish one. [d3] The level is the bearish candle's close. [d4] Not the low of the wick. [d5] Not a zone. One exact price.
[valid] It counts when price drops in clearly and lifts away clearly. [v2] A flat, sideways bottom doesn't count. [v3] A wick below it is only a touch. [v4] A body close below breaks it, and it becomes an SBR.
[fresh] A new V is fresh. [f2] The first wick that reaches it makes it unfresh.
[use] A full example. Not a signal. [u1] The higher timeframe points up. [u2] Price drops back into a fresh V. [u3] On a lower timeframe, a bullish engulfing candle confirms. [u4] Entry at the next open. [u5] The stop goes below the wick tip, plus the spread. [u6] The target is the next fresh A. [u7] At least one to two.
[m1] Mistake one: the line at the lowest wick. [m2] Mistake two: buying a V that was already tagged. [m3] Mistake three: buying while the storyline points down.
[disagree] Teachers disagree on unfresh levels. [s1] Some say: no new trade. [s2] Others say: weaker, but not dead. [pick] No source shows a tested win rate. [p2] Pick one rule.
[recap] Save this. [r1] The bearish candle's close. [r2] Fresh until a wick tags it. [r3] A body close below makes it an SBR. [next] Next: the gap level.
""" + OUT_EN,
    th="""
[hook] ราคาลงมาที่คลาสสิก วี แล้วเด้งขึ้น [h2] คนหนึ่งซื้อที่ไส้ล่างสุด [h3] อีกคนซื้อที่ราคาปิด [h4] วีที่ถูก คือราคาปิด
[def] คลาสสิก วี คือจุดต่ำบนกราฟเส้นราคาปิด [d2] บนแท่งเทียน คือแท่งขาลง ตามด้วยแท่งขาขึ้น [d3] ระดับคือราคาปิดของแท่งขาลง [d4] ไม่ใช่ปลายไส้ล่าง [d5] ไม่ใช่โซน เป็นราคาเดียว
[valid] นับได้ เมื่อราคาลงมาชัด และเด้งออกชัด [v2] ฐานที่แบนและไซด์เวย์ ไม่นับ [v3] ไส้ที่ทะลุลงไป เป็นแค่การแตะ [v4] ถ้าเนื้อเทียนปิดใต้ระดับ คือเบรก และกลายเป็น เอส บี อาร์
[fresh] วีที่เพิ่งเกิด ยังเฟรช [f2] ไส้แรกที่ลงมาแตะ ทำให้มันอันเฟรช
[use] ตัวอย่างเต็ม ไม่ใช่สัญญาณเทรด [u1] ไทม์เฟรมใหญ่ชี้ขึ้น [u2] ราคาย่อลงมาที่วีที่ยังเฟรช [u3] ในไทม์เฟรมเล็ก แท่งกลืนกินขาขึ้นยืนยัน [u4] เข้าที่ราคาเปิดแท่งถัดไป [u5] จุดตัดขาดทุน อยู่ใต้ปลายไส้ บวกสเปรด [u6] เป้าหมายคือระดับเอที่เฟรชถัดไป [u7] อย่างน้อยหนึ่งต่อสอง
[m1] ข้อผิดพลาดแรก ลากเส้นที่ไส้ล่างสุด [m2] ข้อสอง ซื้อวีที่โดนแตะไปแล้ว [m3] ข้อสาม ซื้อทั้งที่สตอรี่ไลน์ชี้ลง
[disagree] เรื่องระดับอันเฟรช แต่ละคนสอนต่างกัน [s1] บางคนบอกว่า ไม่เปิดเทรดใหม่ [s2] บางคนบอกว่า อ่อนลง แต่ยังไม่ตาย [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ผ่านการทดสอบ [p2] เลือกกฎเดียว
[recap] เซฟไว้เลย [r1] ราคาปิดของแท่งขาลง [r2] เฟรชจนกว่าไส้เทียนจะแตะ [r3] เนื้อเทียนปิดใต้ระดับ คือ เอส บี อาร์ [next] ตอนต่อไป แก๊ปเลเวล
""" + OUT_TH,
    nxt=("GAP LEVEL", "แก๊ปเลเวล"),
)

EP[3] = dict(
    title="GAP LEVEL", cover=("GAP LEVEL", "3 DEFINITIONS", "แก๊ปเลเวล", "นิยาม 3 แบบ"),
    en="""
[hook] Three teachers, three different gap levels. [h2] Same chart, three lines. [h3] Here they are.
[def] Version one: two candles of the same colour in a row. [d2] The first close and the second open don't match. [d3] The space between them is the level.
[def2] Version two: any candle that opens away from the last close. [e2] That last close becomes the level.
[def3] Version three: two same-colour candles where the first close equals the second open. [e3] Some count it only when the second opens away, like the weekly open.
[valid] So when is it cancelled? [v2] In one indicator, a body close back through the band cancels it. [v3] The second candle opening at the level does not make it unfresh.
[fresh] Fresh until a wick returns to it. [f2] Then it's unfresh.
[use] An example. Not a signal. [u1] The storyline points up. [u2] Two bullish candles leave a gap. [u3] Price drops back into it. [u4] A bullish engulfing confirms. [u5] The stop goes below the wick, plus the spread. [u6] The target is the next fresh A.
[m1] Mistake one: mixing the versions on one chart. [m2] Mistake two: using two candles of different colours. [m3] Mistake three: trading a gap that was already filled.
[disagree] Teachers disagree on which version is the real one. [s1] It also overlaps with the OCL. [pick] No version has a tested win rate. [p2] Pick one definition and keep it.
[recap] Save this. [r1] A same-colour pair. [r2] Fresh until a wick returns. [r3] One definition only. [next] Next: the OCL.
""" + OUT_EN,
    th="""
[hook] ครูสามคน แก๊ปเลเวลสามแบบ [h2] กราฟเดียวกัน แต่ลากคนละเส้น [h3] มาดูทีละแบบ แล้วเลือกเอง
[def] แบบที่หนึ่ง แท่งสีเดียวกันสองแท่งติดกัน [d2] ราคาปิดแท่งแรก กับราคาเปิดแท่งที่สอง ไม่ตรงกัน [d3] ช่องว่างตรงนั้น คือระดับ
[def2] แบบที่สอง แท่งไหนก็ได้ ที่เปิดห่างจากราคาปิดก่อนหน้า [e2] ราคาปิดก่อนหน้านั้น คือระดับ
[def3] แบบที่สาม แท่งสีเดียวกันสองแท่ง ที่ราคาปิดแท่งแรก เท่ากับราคาเปิดแท่งที่สอง [e3] บางคนนับเฉพาะตอนแท่งที่สองเปิดห่าง เช่น ตอนเปิดสัปดาห์ใหม่
[valid] แล้วมันถูกยกเลิกเมื่อไหร่ [v2] ในอินดิเคเตอร์ตัวหนึ่ง เนื้อเทียนปิดทะลุกลับผ่านแถบ คือยกเลิก [v3] แท่งที่สองเปิดที่ระดับ ไม่นับว่าอันเฟรช
[fresh] มันยังเฟรช จนกว่าไส้เทียนจะกลับมาแตะ [f2] หลังจากนั้น คืออันเฟรช
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] สตอรี่ไลน์ชี้ขึ้น [u2] แท่งขาขึ้นสองแท่ง ทิ้งแก๊ปไว้ [u3] ราคาย่อกลับมาที่แก๊ป [u4] แท่งกลืนกินขาขึ้นยืนยัน [u5] จุดตัดขาดทุนอยู่ใต้ไส้ บวกสเปรด [u6] เป้าหมายคือระดับเอที่เฟรชถัดไป
[m1] ข้อผิดพลาดแรก ใช้ทั้งสามแบบปนกันบนกราฟเดียว [m2] ข้อสอง ใช้แท่งที่สีต่างกัน [m3] ข้อสาม เทรดแก๊ปที่โดนเติมไปแล้ว
[disagree] แต่ละคนสอนต่างกัน ว่าแบบไหนคือของจริง [s1] และยังทับซ้อนกับ โอ ซี แอล [pick] ไม่มีแบบไหนมีวินเรทที่ทดสอบแล้ว [p2] เลือกนิยามเดียว แล้วใช้ตลอด
[recap] เซฟไว้เลย [r1] แท่งสีเดียวกันสองแท่ง [r2] เฟรชจนกว่าไส้จะกลับมา [r3] ใช้นิยามเดียว [next] ตอนต่อไป โอ ซี แอล
""" + OUT_TH,
    nxt=("OCL", "OCL"),
)

EP[4] = dict(
    title="OCL", cover=("OCL", "OPEN-CLOSE LEVEL", "OCL", "ระดับโอเพน-โคลส"),
    en="""
[hook] Strong runs leave a footprint most traders never mark. [h2] It's called the OCL: the open-close level.
[def] Teachers define it two ways. [d2] Version one: in a strong run of same-colour candles, [d3] the level is the close of the first candle of the run.
[def2] Version two: a same-colour pair. [e2] The first candle's close is the C. [e3] The second candle's open is the O. [e4] Two bearish candles make resistance. [e5] Two bullish candles make support.
[valid] So how is it different from a gap? [v2] A gap needs price to jump between the two candles. [v3] The OCL doesn't. It is the close-open line itself.
[fresh] Like every level, it's fresh until a wick tags it. [f2] A body close through it breaks it.
[use] An example. Not a signal. [u1] The storyline points down. [u2] Two bearish candles leave an OCL. [u3] Price rallies back into it. [u4] A bearish engulfing confirms. [u5] The stop goes above the wick, plus the spread. [u6] The target is the next fresh V.
[m1] Mistake one: using a weak run of mixed colours. [m2] Mistake two: using the open of the first candle. [m3] Mistake three: buying at a bearish OCL.
[disagree] Teachers disagree on which version to use. [s1] The first candle's close. [s2] Or the close-open pair. [pick] No source shows a tested win rate. [p2] Pick one and keep it.
[recap] Save this. [r1] A strong same-colour run. [r2] Close to open. [r3] A bearish pair resists, a bullish pair supports. [next] Next: the RBS.
""" + OUT_EN,
    th="""
[hook] การวิ่งแรงๆ ทิ้งร่องรอยไว้ ที่คนส่วนใหญ่ไม่เคยลาก [h2] มันชื่อว่า โอ ซี แอล ระดับโอเพน โคลส
[def] มีสอนสองแบบ [d2] แบบแรก ในช่วงที่แท่งสีเดียวกันวิ่งแรงต่อเนื่อง [d3] ระดับคือราคาปิดของแท่งแรกในช่วงนั้น
[def2] แบบที่สอง แท่งสีเดียวกันสองแท่ง [e2] ราคาปิดแท่งแรก คือ ซี [e3] ราคาเปิดแท่งที่สอง คือ โอ [e4] แท่งขาลงสองแท่ง เป็นแนวต้าน [e5] แท่งขาขึ้นสองแท่ง เป็นแนวรับ
[valid] แล้วต่างจากแก๊ปยังไง [v2] แก๊ปต้องมีราคากระโดด ระหว่างสองแท่ง [v3] โอ ซี แอล ไม่ต้อง มันคือเส้นจากราคาปิดถึงราคาเปิดเลย
[fresh] เหมือนทุกระดับ เฟรชจนกว่าไส้เทียนจะแตะ [f2] ถ้าเนื้อเทียนปิดทะลุ คือเบรก
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] สตอรี่ไลน์ชี้ลง [u2] แท่งขาลงสองแท่ง ทิ้ง โอ ซี แอล ไว้ [u3] ราคาเด้งกลับขึ้นมา [u4] แท่งกลืนกินขาลงยืนยัน [u5] จุดตัดขาดทุนอยู่เหนือไส้ บวกสเปรด [u6] เป้าหมายคือระดับวีที่เฟรชถัดไป
[m1] ข้อผิดพลาดแรก ใช้ช่วงที่วิ่งอ่อน และสีปนกัน [m2] ข้อสอง ใช้ราคาเปิดของแท่งแรก [m3] ข้อสาม ซื้อที่ โอ ซี แอล ขาลง
[disagree] แต่ละคนสอนต่างกัน ว่าใช้แบบไหน [s1] ราคาปิดแท่งแรก [s2] หรือคู่ปิดกับเปิด [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] เลือกแบบเดียว แล้วใช้ตลอด
[recap] เซฟไว้เลย [r1] ช่วงวิ่งแรง สีเดียวกัน [r2] จากราคาปิด ถึงราคาเปิด [r3] คู่ขาลงเป็นแนวต้าน คู่ขาขึ้นเป็นแนวรับ [next] ตอนต่อไป อาร์ บี เอส
""" + OUT_TH,
    nxt=("RBS", "RBS"),
)

EP[5] = dict(
    title="RBS", cover=("RBS", "RESISTANCE → SUPPORT", "RBS", "แนวต้าน → แนวรับ"),
    en="""
[hook] The ceiling price couldn't break for days just became the floor. [h2] That flip has a name: RBS. [h3] Resistance becomes support.
[def] Start with an A-level, the old ceiling. [d2] A candle body closes above it. [d3] Now the old ceiling is a floor.
[valid] Only a body close counts. [v2] A wick above it is not a break. [v3] After a wick, the A-level still holds. [v4] The close decides.
[fresh] After the flip, it counts as fresh again on its new side. [f2] So the first retest is the one traders watch. [f3] Once a wick tags it, it's unfresh.
[use] An example. Not a signal. [u1] The storyline points up. [u2] A body closes above the A-level. [u3] Price drops back to the new floor. [u4] A bullish engulfing confirms. [u5] The stop goes below the retest wick, plus the spread. [u6] The target is the next fresh A above.
[m1] Mistake one: calling a wick a break. [m2] Mistake two: buying the second or third retest. [m3] Mistake three: buying right under a fresh A.
[disagree] Teachers disagree on the flip. [s1] One routine says: once price closes through your level, that setup is gone. [s2] Others treat the flipped level as a new retest setup. [pick] No source shows a tested win rate. [p2] Pick one rule.
[recap] Save this. [r1] An A-level. [r2] A body close above it. [r3] Watch the first retest. [next] Next: the SBR.
""" + OUT_EN,
    th="""
[hook] แนวต้านที่ราคาทะลุไม่ได้มาหลายวัน เพิ่งกลายเป็นพื้น [h2] การพลิกนี้มีชื่อ อาร์ บี เอส [h3] แนวต้านกลายเป็นแนวรับ
[def] เริ่มจากระดับเอ เพดานเดิม [d2] เนื้อเทียนปิดเหนือมัน [d3] ตอนนี้เพดานเดิม กลายเป็นพื้น
[valid] นับเฉพาะเนื้อเทียนที่ปิด [v2] ไส้ที่ทะลุขึ้นไป ไม่ใช่การเบรก [v3] หลังไส้แตะ ระดับเอยังอยู่ [v4] ราคาปิดเป็นตัวตัดสิน
[fresh] หลังพลิก มันนับว่าเฟรชอีกครั้งในฝั่งใหม่ [f2] การรีเทสต์ครั้งแรก จึงเป็นจุดที่เทรดเดอร์จับตา [f3] พอไส้เทียนแตะ ก็อันเฟรช
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] สตอรี่ไลน์ชี้ขึ้น [u2] เนื้อเทียนปิดเหนือระดับเอ [u3] ราคาย่อกลับมาที่พื้นใหม่ [u4] แท่งกลืนกินขาขึ้นยืนยัน [u5] จุดตัดขาดทุนอยู่ใต้ไส้ของการรีเทสต์ บวกสเปรด [u6] เป้าหมายคือระดับเอที่เฟรชถัดไปด้านบน
[m1] ข้อผิดพลาดแรก นับไส้เทียนเป็นการเบรก [m2] ข้อสอง ซื้อการรีเทสต์ครั้งที่สองหรือสาม [m3] ข้อสาม ซื้อใต้ระดับเอที่ยังเฟรช
[disagree] เรื่องการพลิก แต่ละคนสอนต่างกัน [s1] บางระบบบอกว่า ถ้าราคาปิดทะลุระดับที่เราเทรด เซ็ตอัพนั้นจบแล้ว [s2] บางคนมองว่าระดับที่พลิก คือเซ็ตอัพรีเทสต์ใหม่ [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] เลือกกฎเดียว
[recap] เซฟไว้เลย [r1] ระดับเอ [r2] เนื้อเทียนปิดเหนือ [r3] จับตาการรีเทสต์ครั้งแรก [next] ตอนต่อไป เอส บี อาร์
""" + OUT_TH,
    nxt=("SBR", "SBR"),
)

EP[6] = dict(
    title="SBR", cover=("SBR", "SUPPORT → RESISTANCE", "SBR", "แนวรับ → แนวต้าน"),
    en="""
[hook] The floor that held price for days just became the ceiling. [h2] That flip is the SBR. [h3] Support becomes resistance.
[def] Start with a V-level, the old floor. [d2] A candle body closes below it. [d3] Now the old floor is a ceiling.
[valid] Only a body close counts. [v2] A wick below it is not a break. [v3] After a wick, the V-level still holds. [v4] The close decides.
[fresh] After the flip, it is fresh again on its new side. [f2] The first retest from below is the one that matters. [f3] Once a wick tags it, it's unfresh.
[use] An example. Not a signal. [u1] The storyline points down. [u2] A body closes below the V-level. [u3] Price rallies back to the new ceiling. [u4] A bearish engulfing confirms. [u5] The stop goes above the retest wick, plus the spread. [u6] The target is the next fresh V below.
[m1] Mistake one: shorting a wick that only poked below. [m2] Mistake two: selling a retest that was already used. [m3] Mistake three: selling right above a fresh V.
[disagree] Teachers disagree on how strong the break must be. [s1] One body close. [s2] Two closes. [s3] Or a close a set distance below. [pick] No source shows a tested win rate. [p2] Pick one rule and apply it every time.
[recap] Save this. [r1] A V-level. [r2] A body close below it. [r3] Watch the first retest from below. [next] Next: the Quasimodo.
""" + OUT_EN,
    th="""
[hook] พื้นที่รับราคาไว้หลายวัน เพิ่งกลายเป็นเพดาน [h2] การพลิกนี้คือ เอส บี อาร์ [h3] แนวรับกลายเป็นแนวต้าน
[def] เริ่มจากระดับวี พื้นเดิม [d2] เนื้อเทียนปิดใต้มัน [d3] ตอนนี้พื้นเดิม กลายเป็นเพดาน
[valid] นับเฉพาะเนื้อเทียนที่ปิด [v2] ไส้ที่ทะลุลงไป ไม่ใช่การเบรก [v3] หลังไส้แตะ ระดับวียังอยู่ [v4] ราคาปิดเป็นตัวตัดสิน
[fresh] หลังพลิก มันเฟรชอีกครั้งในฝั่งใหม่ [f2] การรีเทสต์ครั้งแรกจากด้านล่าง คือจุดสำคัญ [f3] พอไส้เทียนแตะ ก็อันเฟรช
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] สตอรี่ไลน์ชี้ลง [u2] เนื้อเทียนปิดใต้ระดับวี [u3] ราคาเด้งกลับขึ้นมาที่เพดานใหม่ [u4] แท่งกลืนกินขาลงยืนยัน [u5] จุดตัดขาดทุนอยู่เหนือไส้ของการรีเทสต์ บวกสเปรด [u6] เป้าหมายคือระดับวีที่เฟรชถัดไปด้านล่าง
[m1] ข้อผิดพลาดแรก ชอร์ตตามไส้ที่แค่ทิ่มลงไป [m2] ข้อสอง ขายการรีเทสต์ที่ถูกใช้ไปแล้ว [m3] ข้อสาม ขายเหนือระดับวีที่ยังเฟรช
[disagree] การเบรกต้องแรงแค่ไหน แต่ละคนสอนต่างกัน [s1] ปิดหนึ่งแท่ง [s2] ปิดสองแท่ง [s3] หรือปิดห่างจากระดับตามระยะที่กำหนด [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] เลือกกฎเดียว แล้วใช้ทุกครั้ง
[recap] เซฟไว้เลย [r1] ระดับวี [r2] เนื้อเทียนปิดใต้ [r3] จับตาการรีเทสต์ครั้งแรกจากด้านล่าง [next] ตอนต่อไป ควาซิโมโด
""" + OUT_TH,
    nxt=("QUASIMODO", "ควาซิโมโด"),
)

EP[7] = dict(
    title="QUASIMODO", cover=("QUASIMODO", "THE FAILED FLIP", "ควาซิโมโด", "การพลิกที่ล้มเหลว"),
    en="""
[hook] A level breaks, and everyone flips bias. [h2] Then price snaps back, and the break was a trap. [h3] That failed flip is the Quasimodo.
[def] Here is the MSNR buy QM, step by step. [d2] One: a V-level forms. [d3] Two: a body closes below it. It looks like an SBR. [d4] Three: a body closes back above the A-level in between. [d5] Now the original V price is the buy QM level. [d6] You wait for price to return to it.
[valid] The classic pattern looks different. [v2] Higher highs and higher lows, [v3] then a lower low. [v4] The right shoulder level becomes the QML.
[fresh] The QM is watched on its first return. [f2] Once a wick tags it, it's unfresh.
[use] An example. Not a signal. [u1] The V breaks, then the A breaks back up. [u2] Price returns to the QM level. [u3] A bullish engulfing confirms. [u4] The stop goes below the head, the lowest point. [u5] The target is the next fresh A.
[m1] Mistake one: calling it a head and shoulders. [m2] In a Quasimodo, the low breaks before the right shoulder. In head and shoulders, the right shoulder comes first, then the neckline breaks. [m3] Mistake two: buying before the A-level breaks.
[disagree] Teachers disagree on the stop. [s1] Some put it beyond the head. [s2] Others just beyond the right shoulder, a tighter stop. [pick] No source shows a tested win rate. [p2] Pick one and keep it.
[recap] Save this. [r1] A V-level breaks. [r2] The A-level breaks back. [r3] Wait for the return to the V. [next] Next: the trendline.
""" + OUT_EN,
    th="""
[hook] ระดับเบรก แล้วทุกคนเปลี่ยนมุมมอง [h2] แต่ราคากลับตัวทันที การเบรกนั้นคือกับดัก [h3] การพลิกที่ล้มเหลวนี้ คือ ควาซิโมโด
[def] นี่คือ บาย คิวเอ็ม แบบ เอ็มเอสเอ็นอาร์ ทีละขั้น [d2] หนึ่ง เกิดระดับวี [d3] สอง เนื้อเทียนปิดใต้มัน ดูเหมือน เอส บี อาร์ [d4] สาม เนื้อเทียนปิดกลับเหนือระดับเอที่อยู่ตรงกลาง [d5] ตอนนี้ราคาวีเดิม คือระดับ บาย คิวเอ็ม [d6] แล้วรอให้ราคากลับมาที่มัน
[valid] แบบกราฟแพทเทิร์นคลาสสิก ลากต่างกัน [v2] ไฮเออร์ไฮ และไฮเออร์โลว์ [v3] แล้วตามด้วยโลว์เออร์โลว์ [v4] ระดับไหล่ขวา คือ คิวเอ็มแอล
[fresh] เหมือนทุกระดับ คนจะจับตาคิวเอ็มตอนราคากลับมาครั้งแรก [f2] พอไส้เทียนแตะ ก็อันเฟรช
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] วีโดนเบรก แล้วเอโดนเบรกกลับขึ้นไป [u2] ราคากลับมาที่ระดับคิวเอ็ม [u3] แท่งกลืนกินขาขึ้นยืนยัน [u4] จุดตัดขาดทุนอยู่ใต้หัว ซึ่งเป็นจุดต่ำสุด [u5] เป้าหมายคือระดับเอที่เฟรชถัดไป
[m1] ข้อผิดพลาดแรก เรียกมันว่าหัวและไหล่ [m2] ในควาซิโมโด โลว์โดนเบรกก่อนไหล่ขวา ส่วนหัวและไหล่ ไหล่ขวามาก่อน แล้วค่อยเบรกเน็คไลน์ [m3] ข้อสอง ซื้อก่อนระดับเอจะโดนเบรก
[disagree] เรื่องจุดตัดขาดทุน แต่ละคนสอนต่างกัน [s1] บางคนวางเลยหัว [s2] บางคนวางแค่เลยไหล่ขวา ซึ่งแคบกว่า [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] เลือกแบบเดียว แล้วใช้ตลอด
[recap] เซฟไว้เลย [r1] ระดับวีโดนเบรก [r2] ระดับเอโดนเบรกกลับ [r3] รอราคากลับมาที่วี [next] ตอนต่อไป เทรนด์ไลน์
""" + OUT_TH,
    nxt=("TRENDLINE", "เทรนด์ไลน์"),
)

EP[8] = dict(
    title="TRENDLINE", cover=("TRENDLINE", "A HELPER, NOT A LEVEL", "เทรนด์ไลน์", "ตัวช่วย ไม่ใช่ระดับหลัก"),
    en="""
[hook] Price bounced off the same diagonal line three times. [h2] On the fourth touch, it broke straight through. [h3] A trendline can help, but in MSNR it is only a helper.
[def] A trendline is not a core MSNR level. [d2] It joins swing lows in an uptrend, or swing highs in a downtrend. [d3] Two touches draw it. A third touch tests it. [d4] Here it is confluence: a second reason at a level you already have.
[valid] Our own rules, not from the sources. [v2] The third touch is the one to watch. [v3] A body close through the line means it is broken.
[fresh] The best spot is where the line meets a fresh level. [f2] Two reasons at one price.
[use] An example. Not a signal. [u1] The storyline points up. [u2] An uptrend line meets a fresh RBS level at one price. [u3] Price taps it. [u4] A bullish engulfing confirms. [u5] The stop goes below the wick, plus the spread. [u6] The target is the next fresh A.
[m1] Mistake one: trading the line alone, with no level. [m2] Mistake two: redrawing it until it fits. [m3] Mistake three: trusting the fifth touch like the third.
[disagree] Teachers disagree here. [s1] Some MSNR teachers skip them: levels only. [s2] Others add them as a confluence filter. [pick] No source shows a tested win rate. [p2] If you use one, keep the rules fixed.
[recap] Save this. [r1] Two touches draw it. [r2] The third touch tests it. [r3] Use it only at a fresh level. [next] Next: the CE of a wick.
""" + OUT_EN,
    th="""
[hook] ราคาเด้งจากเส้นทแยงเส้นเดิมสามครั้ง [h2] พอแตะครั้งที่สี่ ราคาทะลุผ่านไปเลย [h3] เทรนด์ไลน์ช่วยได้ แต่ใน เอ็มเอสเอ็นอาร์ เป็นแค่ตัวช่วย
[def] เทรนด์ไลน์ไม่ใช่ระดับหลักของ เอ็มเอสเอ็นอาร์ [d2] มันลากเชื่อมสวิงโลว์ในขาขึ้น หรือสวิงไฮในขาลง [d3] สองจุดแตะใช้ลากเส้น จุดแตะที่สามคือการทดสอบ [d4] ตรงนี้ใช้เป็นคอนฟลูเอนซ์ เหตุผลที่สอง ที่ระดับที่มีอยู่แล้ว
[valid] นี่คือกฎที่เราใช้เอง ไม่ใช่จากแหล่งข้อมูล [v2] จุดแตะที่สามคือจุดที่ต้องจับตา [v3] ถ้าเนื้อเทียนปิดทะลุเส้น ถือว่าเส้นเบรกแล้ว
[fresh] จุดที่ดีที่สุด คือจุดที่เส้นมาเจอกับระดับที่ยังเฟรช [f2] สองเหตุผล ที่ราคาเดียว
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] สตอรี่ไลน์ชี้ขึ้น [u2] เส้นเทรนด์ขาขึ้น เจอระดับ อาร์ บี เอส ที่ยังเฟรช ที่ราคาเดียว [u3] ราคาลงมาแตะ [u4] แท่งกลืนกินขาขึ้นยืนยัน [u5] จุดตัดขาดทุนอยู่ใต้ไส้ บวกสเปรด [u6] เป้าหมายคือระดับเอที่เฟรชถัดไป
[m1] ข้อผิดพลาดแรก เทรดเส้นอย่างเดียว ไม่มีระดับ [m2] ข้อสอง ลากเส้นใหม่จนกว่าจะพอดี [m3] ข้อสาม เชื่อจุดแตะที่ห้า เหมือนจุดแตะที่สาม
[disagree] เรื่องนี้แต่ละคนสอนต่างกัน [s1] ครูบางคนไม่ใช้เลย ใช้แต่ระดับ [s2] บางคนใช้เป็นตัวกรองคอนฟลูเอนซ์ [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] ถ้าใช้ ให้ใช้กฎเดิมทุกครั้ง
[recap] เซฟไว้เลย [r1] สองจุดแตะใช้ลากเส้น [r2] จุดแตะที่สามคือการทดสอบ [r3] ใช้เฉพาะตรงที่เจอระดับเฟรช [next] ตอนต่อไป ซีอีของไส้เทียน
""" + OUT_TH,
    nxt=("WICK CE · 50%", "ซีอีไส้เทียน · 50%"),
)

EP[9] = dict(
    title="WICK CE", cover=("WICK CE · 50%", "THE MIDDLE OF THE WICK", "ซีอีไส้เทียน · 50%", "จุดกลางของไส้"),
    en="""
[hook] Price turned in the middle of an old wick, not at its tip. [h2] Traders waiting at the tip missed it. [h3] That middle is the CE: fifty percent of the wick.
[def] CE is an ICT idea, borrowed, not core MSNR. [d2] Upper wick: from the body top to the high. [d3] Lower wick: from the low to the body bottom. [d4] Halfway is the CE.
[valid] Not every wick counts. [v2] One tool only marks wicks at least half the candle's range. [v3] A tiny wick has no useful middle.
[fresh] Traders often use a higher timeframe wick CE as a reaction point. [f2] Price comes back into the wick and reacts near the middle.
[use] An example. Not a signal. [u1] The storyline points down. [u2] A daily candle left a long upper wick. [u3] Price rallies back into that wick. [u4] It stalls at the CE. A bearish engulfing forms. [u5] The stop goes above the wick high, plus spread. [u6] The target is the next fresh V.
[m1] Mistake one: measuring the whole candle, not the wick. [m2] Mistake two: marking the CE of every small wick. [m3] Mistake three: a small lower timeframe wick against the higher timeframe story.
[disagree] Sources use CE differently. [s1] In ICT it mostly means the midpoint of a fair value gap. [s2] Wick CE uses the same fifty percent on a long wick. [pick] No source shows a tested win rate. [p2] It is borrowed. Treat it that way.
[recap] Save this. [r1] Measure only the wick. [r2] Halfway is the CE. [r3] Use long, higher timeframe wicks. [next] Next: the storyline.
""" + OUT_EN,
    th="""
[hook] ราคากลับตัวตรงกลางไส้เทียนเก่า ไม่ใช่ที่ปลายไส้ [h2] ใครรอที่ปลายไส้ ก็พลาดไป [h3] จุดกลางนั้นคือ ซีอี ห้าสิบเปอร์เซ็นต์ของไส้
[def] ซีอี เป็นแนวคิดจาก ไอซีที ที่ยืมมาใช้ ไม่ใช่แกนของ เอ็มเอสเอ็นอาร์ [d2] ไส้บน วัดจากขอบบนเนื้อเทียน ถึงจุดสูงสุด [d3] ไส้ล่าง วัดจากจุดต่ำสุด ถึงขอบล่างเนื้อเทียน [d4] ครึ่งทางคือ ซีอี
[valid] ไม่ใช่ทุกไส้ที่นับ [v2] มีเครื่องมือหนึ่ง นับเฉพาะไส้ที่ยาวอย่างน้อยครึ่งแท่ง [v3] ไส้สั้นๆ ไม่มีจุดกลางที่มีประโยชน์
[fresh] เทรดเดอร์มักใช้ ซีอี ของไส้ไทม์เฟรมใหญ่ เป็นจุดตอบสนอง [f2] ราคากลับเข้ามาในไส้ แล้วตอบสนองใกล้จุดกลาง
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] สตอรี่ไลน์ชี้ลง [u2] แท่งรายวันทิ้งไส้บนยาวไว้ [u3] ราคาเด้งกลับเข้าไปในไส้นั้น [u4] ราคาหยุดที่ ซีอี แล้วเกิดแท่งกลืนกินขาลง [u5] จุดตัดขาดทุนอยู่เหนือปลายไส้ บวกสเปรด [u6] เป้าหมายคือระดับวีที่เฟรชถัดไป
[m1] ข้อผิดพลาดแรก วัดทั้งแท่ง แทนที่จะวัดแค่ไส้ [m2] ข้อสอง มาร์ก ซีอี ทุกไส้เล็กๆ [m3] ข้อสาม เชื่อไส้เล็กในไทม์เฟรมเล็ก สวนไทม์เฟรมใหญ่
[disagree] แต่ละแหล่งใช้ ซีอี ต่างกัน [s1] ใน ไอซีที ส่วนใหญ่หมายถึงจุดกลางของ แฟร์แวลูแก็ป [s2] ซีอีไส้เทียน ใช้ห้าสิบเปอร์เซ็นต์เดียวกันกับไส้ยาว [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] มันเป็นเครื่องมือที่ยืมมา
[recap] เซฟไว้เลย [r1] วัดแค่ไส้ [r2] ครึ่งทางคือ ซีอี [r3] ใช้ไส้ยาวในไทม์เฟรมใหญ่ [next] ตอนต่อไป สตอรี่ไลน์
""" + OUT_TH,
    nxt=("STORYLINE", "สตอรี่ไลน์"),
)

EP[10] = dict(
    title="STORYLINE", cover=("STORYLINE", "THE BIGGER PICTURE", "สตอรี่ไลน์", "ภาพใหญ่ของราคา"),
    en="""
[hook] A perfect fifteen minute level failed in seconds. [h2] The daily chart pushed the other way. [h3] That bigger picture is the storyline.
[def] On a daily or weekly line chart, ask three questions. [d2] One: where did price last react? [d3] Two: did a body close confirm it? [d4] Three: where is price heading? The next fresh level is the target.
[valid] Then mark the roadblocks. [v2] Opposite levels one timeframe lower, between price and the target. [v3] A roadblock can stop the move early.
[fresh] The higher timeframe always wins. [f2] Its lines weigh more. Levels stacked across timeframes add confluence.
[use] An example. Not a signal. [u1] Weekly: price reacted from a fresh V, with a body close. [u2] The next fresh A is the target. [u3] Daily: one fresh roadblock is in the way. [u4] Four hour: find a fresh level in that direction. [u5] One hour: wait for confirmation.
[m1] Mistake one: starting on the fifteen minute chart. [m2] Mistake two: trading against the higher timeframe. [m3] Mistake three: ignoring a roadblock.
[disagree] Timeframe stacks differ. [s1] One: monthly, weekly storyline, daily map, four hour levels, one hour confirmation, fifteen or five minutes. [s2] Another: daily direction, four hour levels, thirty minute entry. [pick] No source shows a tested win rate. [p2] Pick one stack. Keep it.
[recap] Save this. [r1] Ask the three questions. [r2] Mark the roadblocks. [r3] Let the higher timeframe lead. [next] Next: fresh versus unfresh.
""" + OUT_EN,
    th="""
[hook] ระดับสวยๆ บนกราฟสิบห้านาที พังในไม่กี่วินาที [h2] เพราะกราฟรายวันดันไปอีกทาง [h3] ภาพใหญ่นั้น คือสตอรี่ไลน์
[def] เปิดกราฟเส้นรายวันหรือรายสัปดาห์ แล้วถามสามข้อ [d2] หนึ่ง ราคาตอบสนองล่าสุดที่ไหน [d3] สอง มีเนื้อเทียนปิดยืนยันไหม [d4] สาม ราคาจะไปไหนต่อ ระดับเฟรชถัดไปคือเป้า
[valid] จากนั้นหาสิ่งกีดขวาง [v2] คือระดับฝั่งตรงข้ามบนไทม์เฟรมเล็กลงหนึ่งขั้น ระหว่างราคากับเป้า [v3] มันอาจหยุดราคาก่อนถึงเป้า
[fresh] ไทม์เฟรมใหญ่ชนะเสมอ [f2] เส้นของมันมีน้ำหนักกว่า ระดับที่ซ้อนกันหลายไทม์เฟรม คือคอนฟลูเอนซ์
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] รายสัปดาห์ ราคาตอบสนองจากวีที่เฟรช และปิดยืนยัน [u2] เอที่เฟรชถัดไปคือเป้าหมาย [u3] รายวัน มีสิ่งกีดขวางที่เฟรชอยู่หนึ่งจุด [u4] สี่ชั่วโมง หาระดับเฟรชในทิศนั้น [u5] หนึ่งชั่วโมง รอสัญญาณยืนยัน
[m1] ข้อผิดพลาดแรก เริ่มจากกราฟสิบห้านาที [m2] ข้อสอง เทรดสวนไทม์เฟรมใหญ่ [m3] ข้อสาม มองข้ามสิ่งกีดขวาง
[disagree] แต่ละคนเรียงไทม์เฟรมต่างกัน [s1] แบบแรก รายเดือน รายสัปดาห์คือสตอรี่ไลน์ รายวันคือแผนที่ สี่ชั่วโมงหาระดับ หนึ่งชั่วโมงยืนยัน แล้วสิบห้าหรือห้านาที [s2] อีกแบบ รายวันดูทิศทาง สี่ชั่วโมงหาระดับ สามสิบนาทีหาจุดเข้า [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] เลือกชุดเดียว แล้วใช้ตลอด
[recap] เซฟไว้เลย [r1] ถามสามข้อ [r2] มาร์กสิ่งกีดขวาง [r3] ให้ไทม์เฟรมใหญ่นำ [next] ตอนต่อไป เฟรชกับอันเฟรช
""" + OUT_TH,
    nxt=("FRESH VS UNFRESH", "เฟรช กับ อันเฟรช"),
)

EP[11] = dict(
    title="FRESH VS UNFRESH", cover=("FRESH VS UNFRESH", "ONE WICK DECIDES", "เฟรช กับ อันเฟรช", "ไส้เดียวตัดสิน"),
    en="""
[hook] Two traders used the same level. [h2] One got a clean reaction. The other got run over. [h3] The difference was one wick.
[def] A level is fresh from the moment it forms. [d2] It stays fresh until a wick reaches it. [d3] After that, it is unfresh.
[valid] Only a touch counts. [v2] A wick that tags the price uses it up. [v3] Price that comes close but never touches leaves it fresh.
[fresh] One teacher adds a twist. [f2] A body close through an unfresh level makes it fresh again, on its new side. [f3] Others don't mention this, so treat it as one view.
[use] An example. Not a signal. [u1] Mark every level on the four hour chart. [u2] Price has wicked into two of them. Grey them out. [u3] One level is still untouched. That is the fresh one. [u4] Wait for price to reach it, then wait for confirmation. [u5] Stop beyond the wick, target the next fresh level.
[m1] Mistake one: trading a level price already tagged. [m2] Mistake two: calling a near miss a touch. [m3] Mistake three: forgetting to grey out used levels.
[disagree] Teachers disagree about unfresh levels. [s1] One says: no new trade there. [s2] Another says: weaker, not dead. [s3] A third sees a likely breakout point, not a place to fade. [pick] No source shows a tested win rate. [p2] Choose one view and keep it.
[recap] Save this. [r1] Fresh until a wick touches it. [r2] Grey out used levels. [r3] Trade the untouched ones. [next] Next: the full routine.
""" + OUT_EN,
    th="""
[hook] เทรดเดอร์สองคน ใช้ระดับเดียวกัน [h2] คนหนึ่งได้การตอบสนองสวยๆ อีกคนโดนราคาวิ่งทับ [h3] ความต่างคือไส้เทียนแค่เส้นเดียว
[def] ระดับจะเฟรชตั้งแต่ตอนที่มันเกิด [d2] และยังเฟรช จนกว่าไส้เทียนจะมาแตะ [d3] หลังจากนั้น มันอันเฟรช
[valid] นับเฉพาะการแตะ [v2] ไส้ที่แตะราคานั้น ใช้มันไปแล้ว [v3] ราคาที่มาใกล้ แต่ไม่แตะ ยังเฟรชอยู่
[fresh] ครูบางคนเพิ่มอีกข้อ [f2] ถ้าเนื้อเทียนปิดทะลุระดับที่อันเฟรช มันจะเฟรชอีกครั้งในฝั่งใหม่ [f3] คนอื่นไม่ได้พูดถึง ให้มองเป็นแค่มุมมองหนึ่ง
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] มาร์กทุกระดับบนกราฟสี่ชั่วโมง [u2] ไส้เทียนแตะไปแล้วสองระดับ ทำเป็นสีเทา [u3] เหลือระดับเดียวที่ยังไม่โดนแตะ นั่นคือระดับเฟรช [u4] รอราคามาถึง แล้วรอสัญญาณยืนยัน [u5] ตัดขาดทุนเลยไส้ เป้าหมายคือระดับเฟรชถัดไป
[m1] ข้อผิดพลาดแรก เทรดระดับที่ราคาแตะไปแล้ว [m2] ข้อสอง นับการเฉียดว่าเป็นการแตะ [m3] ข้อสาม ลืมทำสีเทาระดับที่ใช้แล้ว
[disagree] เรื่องระดับอันเฟรช แต่ละคนสอนต่างกัน [s1] คนแรกบอก ไม่เปิดเทรดใหม่ตรงนั้น [s2] อีกคนบอก อ่อนลง แต่ยังไม่ตาย [s3] คนที่สามมองว่า น่าจะเป็นจุดเบรกเอาท์ มากกว่าจุดเทรดสวน [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] เลือกมุมมองเดียว แล้วใช้ตลอด
[recap] เซฟไว้เลย [r1] เฟรชจนกว่าไส้จะแตะ [r2] ทำสีเทาระดับที่ใช้แล้ว [r3] เทรดระดับที่ยังไม่โดนแตะ [next] ตอนต่อไป ขั้นตอนทั้งหมด
""" + OUT_TH,
    nxt=("THE FULL ROUTINE", "ขั้นตอนทั้งหมด"),
)

EP[12] = dict(
    title="THE ROUTINE", cover=("THE FULL ROUTINE", "ENTRY · STOP · TARGET", "ขั้นตอนทั้งหมด", "เข้า · SL · เป้า"),
    en="""
[hook] Eleven parts, one question left. [h2] In what order do you use it all? [h3] Here is the full routine.
[def] Step one: storyline. [d2] Step two: a fresh level in its direction. [d3] Step three: confirmation. [d4] Step four: entry. [d5] Step five: stop. [d6] Step six: target.
[valid] Confirmation has options. [v2] One routine: a limit order at the fresh four hour level, or a one hour or fifteen minute engulfing, entering at the next open. [v3] Another: the thirty minute chart turns after a four hour reaction.
[fresh] Then a risk filter. [f2] One routine wants at least one to two. Another skips it if the target is under one and a half times the stop.
[use] An example. Not a signal. [u1] The daily storyline points down. [u2] A fresh four hour A sits above price. [u3] Price taps it. A one hour bearish engulfing forms. [u4] Entry at the next open. [u5] Stop above the wick tip, plus spread. [u6] Target the next fresh V, over twice the risk.
[m1] Mistake one: entering before confirmation. [m2] Mistake two: an already unfresh level. [m3] Mistake three: a trade that fails the risk filter.
[disagree] Some routines add extras. [s1] One source closes the trade if nothing happens within two hundred candles on the thirty minute chart. [s2] That time stop is from one source only. [pick] No source shows a tested win rate. [p2] Write your routine down. Follow it.
[recap] Save this. [r1] Storyline, level, confirmation. [r2] Entry, stop, target. [r3] Same order, every time.
""" + OUT_EN_LAST,
    th="""
[hook] สิบเอ็ดตอนผ่านไป เหลือคำถามเดียว [h2] ใช้ทั้งหมดนี้ตามลำดับไหน [h3] นี่คือขั้นตอนทั้งหมด
[def] ขั้นหนึ่ง สตอรี่ไลน์ [d2] ขั้นสอง ระดับเฟรชในทิศของมัน [d3] ขั้นสาม สัญญาณยืนยัน [d4] ขั้นสี่ จุดเข้า [d5] ขั้นห้า จุดตัดขาดทุน [d6] ขั้นหก เป้าหมาย
[valid] สัญญาณยืนยันมีหลายแบบ [v2] แบบแรก ลิมิตออเดอร์ที่ระดับเฟรชสี่ชั่วโมง หรือแท่งกลืนกินบนหนึ่งชั่วโมงหรือสิบห้านาที เข้าที่ราคาเปิดแท่งถัดไป [v3] อีกแบบ รอสามสิบนาทีกลับตัว หลังสี่ชั่วโมงตอบสนอง
[fresh] จากนั้นกรองความเสี่ยง [f2] แบบหนึ่งต้องอย่างน้อยหนึ่งต่อสอง อีกแบบข้าม ถ้าเป้าน้อยกว่าหนึ่งจุดห้าเท่าของระยะตัดขาดทุน
[use] ตัวอย่าง ไม่ใช่สัญญาณเทรด [u1] สตอรี่ไลน์รายวันชี้ลง [u2] มีระดับเอเฟรชบนสี่ชั่วโมง เหนือราคา [u3] ราคาขึ้นมาแตะ เกิดแท่งกลืนกินขาลงบนหนึ่งชั่วโมง [u4] เข้าที่ราคาเปิดแท่งถัดไป [u5] ตัดขาดทุนเหนือปลายไส้ บวกสเปรด [u6] เป้าคือวีเฟรชถัดไป มากกว่าสองเท่าของความเสี่ยง
[m1] ข้อผิดพลาดแรก เข้าก่อนมีสัญญาณยืนยัน [m2] ข้อสอง เลือกระดับที่อันเฟรชแล้ว [m3] ข้อสาม เทรดที่ไม่ผ่านตัวกรองความเสี่ยง
[disagree] บางระบบมีกฎเสริม [s1] แหล่งหนึ่ง ปิดเทรดถ้าไม่มีอะไรเกิด ภายในสองร้อยแท่งสามสิบนาที [s2] กฎนี้มาจากแหล่งเดียวเท่านั้น [pick] ไม่มีแหล่งไหนแสดงวินเรทที่ทดสอบแล้ว [p2] เขียนขั้นตอนของคุณไว้ แล้วทำตาม
[recap] เซฟไว้เลย [r1] สตอรี่ไลน์ ระดับ สัญญาณยืนยัน [r2] จุดเข้า จุดตัดขาดทุน เป้าหมาย [r3] ลำดับเดิม ทุกครั้ง
""" + OUT_TH,
    nxt=None,
)
