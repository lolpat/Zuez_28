# OTM short: "Plant the tree" (English)

## The story

Two people save the same $200 a month; one starts at 20, one waits until 40. Same habit, about five times the result.
The difference is the start date: time is the real edge. You don't need money or connections, you need time and a
little obsession. Illustrative maths: $200/month at 8% to age 65 is about $1M from 20 and about $190K from 40. In
trading: fail early, fail cheap. Wrong: trying to skip the time; fast guaranteed returns are a reason to run.
Challenge: pay yourself first and learn on small size. Close: the best time to plant a tree was twenty years ago; the
second best is now.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-tree-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpXwBVQ/ (shared by the trader with no note). Techniques (two savers on one timeline, a curve that pulls away, the tree-and-shade close) were learned from a
"millionaire at 20" short the trader shared. That clip names real people; we use none of them. Script, drawings and
voice are our own, and the numbers are labelled illustrative (no promise of returns).

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/tree.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `tree`; Higgsfield had hit its daily generation limit), sustained chords with slow crossfades; 95 s, `assets/music/tree_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-tree-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/tree_bed.mp3 assets/audio/mix_tree.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

Same $200 a month. One starts at 20, one at 40. Why does one end with 5× more? (illustrative maths) 👇

#investing #financialliteracy #tradingmindset #OrderTheMarket

**Instagram**

Time is the real edge. Pay yourself first and learn on small size. Best time to plant the tree: 20 years ago. Second best: now. 📌

#investing #financialliteracy #financialeducation #tradingmindset #OrderTheMarket
