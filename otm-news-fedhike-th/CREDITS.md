# Credits: OTM news "Asked to cut, the Fed hiked: what it means for gold" (paper style)

Two Instagram Reels / TikToks, one script: otm-news-fedhike (English, Quentin, about 112 s) and otm-news-fedhike-th
(Thai, Patinya, about 120 s). The TikTok files use a full-bleed paper page with the content at 80%. Follow-up to
otm-news-fedcpi (the preview of the same meeting).

Style: our paper news look (otm-fed-gold). Teaching devices learned from a Thai news clip the trader shared (the Fed as a
doctor treating an inflation fever, a patient check-up scorecard, a step chart for the rate forecast, calendar tiles for
the dates). No words, images or audio from it are used: our own script, voice and pictures. New pictures (email,
medicine capsule, stethoscope, ballot box, crystal ball) were generated with Higgsfield (gpt_image_2_6, original
prompts); the rest are reused from otm-news-fedcpi/assets/pics. No likeness of a real person, no real logos.

Facts (checked 10 Dec 2026 with web searches; confirm on federalreserve.gov / bls.gov):
- Wed 9 Dec 2026 (02:00 Thu 10 Dec Thailand): FOMC raised the federal funds target range 25 bp to 4.00-4.25%, vote
  12-0, the second hike this year. cnbc.com/2026/12/09/fed-rate-decision-december-2026-live-updates.html,
  advisorperspectives.com/dshort/updates/2026/12/09/feds-interest-rate-decision-december-9-2026,
  fattail.ai/fomc-december-2026-rate-decision
- Days before, a White House aide emailed Fed governors asking for lower rates; chair Warsh said it was not
  consequential. cnbc.com/2026/12/08/trump-natalie-harp-fed-interest-rates.html,
  fortune.com/2026/12/09/kevin-warsh-fed-reserve-chair-rate-hike-trump-email-natalie-harp,
  nbcnews.com/business/economy/federal-reserve-interest-rate-decision-rcna613372
- Projections: median rate 4.6% at end-2027 (4.1% in September); markets price about two more hikes in 2027.
  cnbc.com (live updates above), xtb.com/cy/market-analysis/news-and-research/fed-raises-fears-with-dot-plot-warsh-plays-it-down-fomc-reaction
- Inflation about 3.7% YoY vs the 2% target; November payrolls -6,000, unemployment 4.0% (see otm-news-fedcpi/CREDITS.md).
- Gold rose before the decision, then fell about 0.8% to about $3,726 (Reuters, via rollingout.com/2026/12/09/gold-price-falls-fed-rate-hike-today);
  finscans.com/news/2026/12/09/gold-slips-092-as-fed-signals-50-bps-more-tightening reports -0.92%. Dollar firmer, EURUSD
  -0.5% right after the statement (XTB).
- November CPI: Thu 10 Dec 8:30 am ET = 20:30 Thailand, consensus about 3.7% YoY. nowflation.com/cpi-release-dates,
  gazewire.com/economy/macroeconomics/us-november-cpi-seen-flat-as-core-inflation-holds-above-fed-target
- Next FOMC: 26-27 Jan 2027 (decision 02:00 Thu 28 Jan Thailand). federalreserve.gov/newsevents/pressreleases/monetary20261112a.htm

Voice: ElevenLabs eleven_v4 (Quentin EN, Patinya TH). Timing: work/align.py, marks snapped to pauses. Mix: one static
gain to -16 LUFS. No music; soft kit sounds only. Ends on the Order the Market outro (handles + educational-only line).
Scenes: work/scenes.py; style engine: work/paper.py.

Rebuild: bash .claude/skills/news-video/scripts/render.sh otm-news-fedhike <out dir> (and otm-news-fedhike-th)

## Captions (one TikTok + one Instagram per language)

TikTok EN: Fed rate hike explained: asked to cut, the Fed hiked to 4–4.25% and signalled more for 2027. What it means for gold, and CPI tonight 📌 Not financial advice.
#fomc #xauusd #goldtrading #forex #OrderTheMarket

Instagram EN: The White House asked for a cut. The Fed hiked 12–0 and its forecast points to about two more hikes in 2027. Gold dipped, the dollar firmed, and CPI lands tonight at 20:30 Thai time 📌 Not financial advice.
#forex #xauusd #goldtrading #priceaction #OrderTheMarket

TikTok TH: สรุปเฟดขึ้นดอกเบี้ย: ขอให้ลด แต่เฟดขึ้นเป็น 4–4.25% และส่งสัญญาณขึ้นต่อปีหน้า ทองจะเป็นยังไง คืนนี้ CPI สองทุ่มครึ่ง 📌 ไม่ใช่คำแนะนำทางการเงิน
#เทรดทอง #xauusd #fomc #forex #OrderTheMarket

Instagram TH: ทำเนียบขาวขอให้ลดดอกเบี้ย แต่เฟดโหวต 12–0 ขึ้นดอกเบี้ย และคาดว่าปีหน้าอาจขึ้นอีกราว 2 ครั้ง ทองย่อ ดอลลาร์แข็ง คืนนี้ CPI 20:30 เวลาไทย 📌 ไม่ใช่คำแนะนำทางการเงิน
#เทรดทอง #xauusd #goldtrading #forex #OrderTheMarket
