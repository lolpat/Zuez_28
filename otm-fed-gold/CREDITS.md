# Credits: OTM "The Fed & gold" (paper style)

Two Instagram Reels / TikToks, one script: otm-fed-gold (English, Quentin, about 91 s) and otm-fed-gold-th (Thai,
Patinya, about 99 s). TikTok files are the same video scaled to 80% on the paper colour.

Style: inspired by the look of a Thai finance explainer the trader shared (light crumpled-paper background, navy title
bars, white cards with pictures, coloured label boxes, bar charts, big word-by-word captions). No images, words or audio
from it are used. The paper texture and the 11 icon pictures (Fed building, gold bars, dollar, bond, thermometer, clock,
magnifier, lightning, vault, surprise box, press microphone) were generated for this video with Higgsfield
(gpt_image_2_6, original prompts) and live in assets/pics. No photo of a real person is used.

Facts (checked 29 Nov 2026 with a web search; third-party sources, confirm on federalreserve.gov before posting):
- Fed funds target range 3.75-4.00% since the 16 Sep 2026 decision (+0.25%, the first hike since 2023), chair Kevin Warsh.
- Next FOMC 8-9 Dec 2026; decision 9 Dec 2:00 pm ET = 02:00 on 10 Dec in Thailand; markets price another hike.
- 2022: the Fed went from 0-0.25% to 4.25-4.50% while gold ended the year roughly flat; central banks bought a record
  amount of gold that year (World Gold Council).
Sources: federalreserve.gov (29 Jul 2026 statement), cnn.com (16 Sep 2026), cbsnews.com, abcnews.com, facet.com,
admiralmarkets.com, fedratecalc.com.

Voice: ElevenLabs eleven_v4 (Quentin EN, Patinya TH). Timing: work/align.py, marks snapped to pauses. Mix: de-esser,
compressor, one static gain to -16 LUFS, limiter. No music. Soft kit sounds only. Ends on the Order the Market outro
(handles + educational-only line). Scenes: work/fedgold.py; style engine: work/paper.py.

Rebuild (in each folder): python3 work/gen.py && bash work/mix.sh && python3 work/mix_sfx.py, then
npx hyperframes@0.8.214 render

## Instagram captions (EN)

1. The Fed decides on Dec 9 (02:00 Dec 10, Thai time) and markets expect another hike. What does that mean for gold? 3 ways rates move XAUUSD 📌
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket
2. Higher rates usually weigh on gold, but it's not a rule: in 2022 the Fed hiked to 4.5% and gold ended the year flat. The surprise is what moves price. Not financial advice.
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket

## Instagram captions (TH)

1. เฟดประกาศผล 9 ธ.ค. (ตี 2 วันที่ 10 ธ.ค. เวลาไทย) ตลาดคาดขึ้นดอกเบี้ยอีก ทองคำจะเป็นยังไง? ดอกเบี้ยกระทบทอง 3 ทาง 📌
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket
2. ดอกเบี้ยขึ้นมักกดดันทอง แต่ไม่ใช่กฎตายตัว ปี 2022 เฟดขึ้นถึง 4.5% แต่ทองจบปีแทบไม่เปลี่ยน สิ่งที่ทำให้ราคาวิ่งคือเซอร์ไพรส์ ไม่ใช่คำแนะนำทางการเงิน
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket

## TikTok captions

EN: Fed rate hike and gold: what Dec 9 means for XAUUSD 📌 #forex #xauusd #goldtrading #OrderTheMarket
TH: เฟดขึ้นดอกเบี้ย ทองคำจะเป็นยังไง ก่อนประชุม 9 ธ.ค. 📌 #forex #xauusd #goldtrading #OrderTheMarket
