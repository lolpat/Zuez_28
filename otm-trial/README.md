# OTM trial reels (IG @fxzuez_28, English)

Owner's plan (2 Jan 2027): post **10 Trial Reels a day** on Instagram @fxzuez_28 to find what works.
- A clip with **1,000+ views and many likes**: study where people stop and where they keep watching (IG Insights
  retention; ask the owner for a screenshot when Buffer lacks it), then make a new clip on the same idea that fixes the
  drop-off.
- A clip that does badly: regenerate it (new hook, new angle) and try again.
- Keep going until a clip passes **2,000 views**. That clip then goes to **TikTok @zuez_28 (EN)** and, as a Thai
  version, to **TikTok @mindset_th** and **Instagram @otm_rangsong28**.

Every clip: landscape 16:9 in the "quiet hour" look (chapter title per beat, line-art prop, word-synced subtitles,
dark-gold OTM style, outro with handles), Quentin voice (ElevenLabs eleven_v4, one take, never retried), no "AI VOICE"
text on screen, Instagram AI label ON (`isAiGenerated: true`), Trial Reel (`trialReelGraduationStrategy: "automatic"`),
owner's music2 4 dB under the voice, -16 LUFS. Captions: one short line + 5 tags (HASHTAGS.md), no sources, no notes.
Cost: about 350-400 ElevenLabs credits per clip (~14 credits per second of voice); 0 Higgsfield.

## Make a clip
1. Write `clips/tNN.txt`:
   ```
   title: LINE ONE | LINE TWO          (news cover title)
   caption: One short line.
   tags: #a #b #c #d #OrderTheMarket
   topic: trading | general
   [hook] CHAPTER | prop[:LABEL] | Spoken sentence.
   ...
   [order] - | - | -                   (the standard outro is added automatically)
   ```
   Props: spot desk phone candles chartup chartdown bars(A/B) pulse fork(A/B) sun crowd clock stairs checklist(A/B/C)
   coins number quote xmark scale(A/B) calendar none. Labels with "/" split into parts.
2. `python3 otm-trial/work/make.py tNN prompt` prints the voice text; generate it once with Quentin and save it as
   `clips/tNN/voice.mp3`.
3. `python3 otm-trial/work/make.py tNN` aligns, builds, mixes, renders twice (frames for the news cover) and writes
   `out-usermusic/tNN.mp4` (git-ignored: it contains the owner's music). About 2 minutes.
4. Upload to Buffer, post to channel 6b29369901be4a856c9c870b as a Trial Reel, log it in `TRACKER.md`.

## Reference notes
- @jessmakesai (TikTok, motivation/psychology explainers, 100k-2.7M views): black stage, glowing figures under
  spotlights, one line-icon prop per beat, top-corner kinetic caption with one keyword bold+underlined, second-person
  hook that names something the viewer feels bad about, then reframes it as a hidden strength, a simple mechanism with a
  metaphor, a one-step tip, identity payoff. Long (1-3 min). We take the reframe structure and keyword captions only;
  scripts stay original and in OTM gold style. First use: t10.
