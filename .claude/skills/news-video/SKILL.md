---
name: news-video
description: Make an OTM market-news explainer video (Fed, CPI, NFP, gold, dollar, any market event) in the colourful "paper" style - light crumpled-paper page, navy title bars, white cards with generated pictures, label boxes, bar charts, big word-by-word captions - in English and Thai, with Instagram and TikTok files. Use when the user asks for a news video, an explainer about a market event, or "a video like this" about news with pictures and not black.
---

# OTM news video (paper style)

The reference build is `otm-fed-gold` / `otm-fed-gold-th` ("The Fed & gold"). Every new news video follows the same
pipeline. Read this whole file first.

## Standing rules (from the trader)

- Two languages: English (voice Quentin `Aa6nEBJJMKJwJkCx8VU2`) and Thai (voice Patinya `weRAVUYgqjjfUEEu5BsB`),
  ElevenLabs `eleven_v4`, `generations_count: 1`, flow `r6TgnwWL8aZfUdZ2U4Gm`. Thai visuals keep trading terms in English.
- Gold (XAUUSD) is the angle: always say what the news means for gold.
- Every video ends on the Order the Market outro (emblem, FOLLOW FOR MORE, IG @fxzuez_28 + TikTok @zuez_28, grey
  "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE"). No end card. `paper.outro_navy()` does this.
- Deliver two files per language: `<name>.mp4` (Instagram, full frame) and `<name>-tiktok.mp4` (paper texture full
  bleed, content at 80%: TikTok crops the sides on tall phones). Never pad with a flat colour or black bars.
- Background music: an original instrumental made for each video (see CLAUDE.md), under the voice; soft kit sounds only (whoosh / swell / bell); final mix -16 LUFS.
- Send all finished files in one message, with captions.
- Commit and push the project folders when done (branch rules in the system prompt).

## 1. Understand the request

- If the user sends a reference video, watch it first (local file: ffmpeg frames + faster-whisper; YouTube / TikTok
  links: the `watch` skill; if Gemini says 503 "high demand", rotate WATCH_GEMINI_MODEL through gemini-3.6/3.7/3.8/3.5
  flash; say plainly if a link could not be watched). Copy the look, never the words, pictures or audio.
- Ask with AskUserQuestion only what you cannot decide (topic angle, preview first or not). Default: EN + TH, no preview.

## 2. Check the facts (required)

News changes fast and the model's memory is stale. Before writing, run WebSearch (mode "extended" for current events)
for every number and date you will say: rates, dates and times of releases, who holds which office, latest prints.
Convert release times to Thailand time (ICT, UTC+7; US Eastern is UTC-5 in winter, UTC-4 in summer). Keep the sources
for CREDITS.md and for the reply (markdown links). If sources disagree or are only third-party, say so in the reply and
suggest a check on the official site (federalreserve.gov, bls.gov, ...). Use hedged wording for forecasts ("markets
expect", "often", "usually"). Historical claims: only ones you are sure of.

## 3. Script (about 80-100 s)

Shape that works: hook question (what is happening + "what does it mean for gold?") -> what / who (the current number)
-> why it matters for gold (2-3 numbered ways) -> "not a rule" with one historical example -> the surprise is what
moves price -> decision / release day in Thai time and how to trade it safely (wait, sweep, CHoCH: links to the
Strategies series) -> "3 things to watch" -> outro line.

Write `work/script.txt` in both folders with `[key]` marks at the start of each beat (keys are lowercase letters/digits;
the last three must be `[order] Order the market.` / `[dont] ...` / `[follow] ...`; Thai: `[order] Order the market...
[dont] อย่าให้ตลาดเป็นฝ่ายสั่งคุณ [follow] กดติดตามไว้นะครับ`). Spell numbers the way they should be spoken
("three point seven five", Thai "สามจุดเจ็ดห้า"). Generate the voice from the text with the marks stripped:
`sed -E 's/\[[a-z0-9]+\] ?//g' work/script.txt | tr '\n' ' '`.

## 4. Project + pictures

```bash
bash .claude/skills/news-video/scripts/new_project.sh otm-news-<topic>     # creates otm-news-<topic> and -th
```

Pictures: generate with Higgsfield `generate_image_batch` (model `gpt_image_2_6`, about 0.75 credits each, at most 8
running at once: submit 8, `jobs_wait`, then the rest). Needed: `paper.png` (9:16, "top-down photo texture of light
warm-grey crumpled paper, evenly lit, no objects, no text") and 8-12 square icons ("flat vector sticker illustration of
..., isolated on a plain pure white background, no text, no letters"). Never generate a likeness of a real person:
show an institution's building or an object, and put the person's name in a label box. Download, resize (paper to
1080 wide, icons to 512x512) and save into `assets/pics/` of both folders. The reference set is in
`otm-fed-gold/assets/pics` (fed, gold, dollar, bond, thermo, clock, magnify, lightning, vault, surprise, mic, paper)
and can be reused.

## 5. Scenes

Write `work/scenes.py` with a `build()` (copy `work/example_fedgold.py` and change the scenes). Building blocks in
`work/paper.py`:

| Call | What it draws |
|---|---|
| `chrome(topic_en, topic_th)` | paper page, navy topic tag, @fxzuez_28 pill (call first) |
| `S(o, c)` | a scene from time o to c (`K("key")` = when the voice reaches a mark; `FW("key", "en word", "คำไทย")` = a word after a mark) |
| `title(s, L([(text, colour), ...], [...]))` | navy title bar, keyword in `YEL` |
| `card(s)` | the white card (y 400-1400) |
| `pic(s, name, x, y, w, t, framed=False)` | a picture popping in at t (`framed=True` for photo-like pictures) |
| `tagbox(s, x, y, text, fill, col, size, op, anchor)` | a flat label box (NAVY / RED2 / GRN2) |
| `txt(...)`, `updown(...)`, `arrow2(...)`, `bar(...)` | text, triangle arrows, arrows, growing bars with value tags |
| `row(...)`, `calendar(...)` | numbered picture rows, a calendar tile (in the example) |
| `captions_big()` | word-by-word captions (call after the scenes) |
| `outro_navy()` then `write_paper()` | the outro and the HTML (call last) |

Layout rules: title at y 300, card y 400-1400, captions at y 1560; keep text inside x 90-990; one idea per scene;
every scene gets at least one picture; label boxes short (they do not wrap).

## 6. Voice, timing, render, check

1. Generate both voices (step 3), poll `creative_get_flow_run_status`, `curl` each `content_url` to `work/voice.mp3`.
2. `bash .claude/skills/news-video/scripts/align.sh otm-news-<topic> otm-news-<topic>-th` - check "monotonic True" and
   that the mark times step forward sensibly. Thai alignment can drift: if a gap looks wrong, list
   `silencedetect` pause ends around it and set the word starts in `work/words.json` by hand.
3. `bash .claude/skills/news-video/scripts/render.sh otm-news-<topic> <scratchpad>/out` (and the -th folder). Run the
   two renders in parallel in the background; each takes about 10 minutes.
4. Read the 4x4 sheet, then grab 3-4 full-size frames with ffmpeg at the busiest moments. Fix overlaps, empty cards,
   items that appear after their scene ends, text running off the card. Loudness should be about -16 LUFS and
   dup-ids 0.

## 7. Credits, captions, deliver

- `otm-news-<topic>/CREDITS.md`: what the video is, the style note (inspired by the reference, nothing copied), the
  generated pictures, the facts with their check date and source URLs, voice/mix, rebuild line, captions.
- Captions: two Instagram captions per language (short, the gold angle, "Not financial advice" / "ไม่ใช่คำแนะนำทางการเงิน")
  with the Gold set from HASHTAGS.md (`#forex #xauusd #goldtrading #priceaction #OrderTheMarket`), and one TikTok caption
  per language starting with a plain keyword phrase (`#forex #xauusd #goldtrading #OrderTheMarket`).
- Commit + push both folders; send `<name>-TH-tiktok.mp4`, `<name>-EN-tiktok.mp4`, `<name>-TH.mp4`, `<name>-EN.mp4` and
  CREDITS.md in one SendUserFile call; reply with what is in the video, the fact sources, and the captions.
