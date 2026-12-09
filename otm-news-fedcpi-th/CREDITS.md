# Credits: OTM news "Gold's double test: the Fed, then CPI" (paper style)

Two Instagram Reels / TikToks, one script: otm-news-fedcpi (English, Quentin, about 88 s) and otm-news-fedcpi-th (Thai,
Patinya, about 98 s). The TikTok files use a full-bleed paper page with the content at 80%.

Style: our paper news look (otm-fed-gold). The topic came from a Thai news clip the trader shared (Fed tonight, CPI
tomorrow, gold near 3,800). No words, images or audio from it are used: our own script, voice and pictures. New
pictures (briefcase, chat bubbles, gold bar jumping a hurdle, shopping cart) were generated with Higgsfield
(gpt_image_2_6, original prompts); the rest are reused from otm-fed-gold/assets/pics. No likeness of a real person.

Facts (checked 9 Dec 2026 with web searches; mostly third-party sources, confirm on federalreserve.gov / bls.gov):
- FOMC 8-9 Dec 2026, decision Wed 9 Dec 2:00 pm ET = Thu 10 Dec 02:00 Thailand; press conference (chair Kevin Warsh)
  2:30 pm ET = 02:30 Thailand. Markets price a 25 bp hike from 3.75-4.00% to 4.00-4.25% (CME FedWatch about 95-99%;
  Reuters poll: all 93 economists expect +25 bp).
  kiplinger.com/investing/live/december-fed-meeting-2026-updates-and-commentary,
  wisevoter.com/world/us/2026/12/03/fed-expected-raise-rates-december-fomc
- Inflation: last published yearly CPI 3.7% (September; BLS could not publish October's 12-month change); core CPI
  +0.3% m/m in September and October. cbsnews.com/news/october-cpi-report-elevated-inflation, bls.gov/news.release/cpi.nr0.htm
- November jobs (4 Dec): payrolls -6,000 vs about 80,000 expected; unemployment 4.0% from 4.1%.
  bls.gov/news.release/empsit.nr0.htm, babypips.com/news/headline-us-jobs-report-november-2026-payrolls-fall-6000-fed
- Gold about 3,770-3,785 on 9 Dec, under 3,800 resistance. fxstreet.com/news/gold-price-slips-below-3-800-as-feds-2027-rate-path-looms-202612081812,
  mql5.com/en/quotes/metals/xauusd
- November CPI: Thu 10 Dec 8:30 am ET = 20:30 Thailand; consensus about 3.7% YoY.
  nacionale.com/en/articles/what-time-is-cpi-report-today-december-10-2026-november-inflation, investing.com/economic-calendar/cpi-733

Voice: ElevenLabs eleven_v4 (Quentin EN, Patinya TH). Timing: work/align.py, marks snapped to pauses. Mix: one static
gain to -16 LUFS. No music; soft kit sounds only. Ends on the Order the Market outro (handles + educational-only line).
Scenes: work/scenes.py; style engine: work/paper.py.

Rebuild: bash .claude/skills/news-video/scripts/render.sh otm-news-fedcpi <out dir> (and otm-news-fedcpi-th)

## Instagram captions (EN)

1. Gold faces two tests in two days: the Fed decision, then CPI. Can it break 3,800? What to watch and when 📌
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket
2. The hike is priced in. The tone about 2027 and a hot or cool CPI are what can move gold. Smaller lot, stop loss, or wait for the sweep. Not financial advice.
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket

## Instagram captions (TH)

1. ทองเจอ 2 ด่านใน 2 วัน เฟดตี 2 แล้วต่อด้วย CPI สองทุ่มครึ่ง (10 ธ.ค. เวลาไทย) จะผ่าน 3,800 ได้ไหม? 📌
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket
2. การขึ้นดอกเบี้ยตลาดรู้แล้ว ที่ต้องดูคือน้ำเสียงเรื่องปีหน้า กับ CPI สูงหรือต่ำกว่าคาด ลด lot วาง stop loss หรือรอ sweep ก่อน ไม่ใช่คำแนะนำทางการเงิน
   #forex #xauusd #goldtrading #priceaction #OrderTheMarket

## TikTok captions

EN: Fed and CPI this week: gold's double test 📌 #forex #xauusd #goldtrading #OrderTheMarket
TH: เฟด + CPI ทองเจอ 2 ด่าน 📌 #forex #xauusd #goldtrading #OrderTheMarket
