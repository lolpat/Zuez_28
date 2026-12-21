# OTM short: "Critics" (English)

## The story

A trader says he's learning to trade properly (rules, journal, small risk) and his friends laugh. If he makes it,
their excuse dies: some people want you to fail because it justifies the risk they didn't take. Most new traders wait
for everyone's approval. The average keeps you average; extraordinary results take things ordinary people call extra.
Listen to people who've done it, not people who've only doubted it. Where most go wrong: one big oversized trade to
prove them wrong. Challenge: don't argue, don't announce, keep the journal for a year. Close: their opinion won't
matter in ten years, so it probably doesn't matter now.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-critics-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpXSSnL/ (shared by the trader with no note). Techniques (a lone figure among a judging crowd, speech bubbles, an "extra" checklist, a fading-crowd timeline) were
learned from a motivational clip the trader shared; no words, footage or likeness of the speaker were used, and the
script, drawings and voice are our own.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/critics.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with Higgsfield `elevenlabs_music_v2_5` (force_instrumental); 87 s, `assets/music/critics_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-critics-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/critics_bed.mp3 assets/audio/mix_critics.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

He started trading properly and his friends laughed. Why do some people want you to fail? 👇

#forex #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

Don't argue. Don't announce. Keep the journal for a year. Their opinion won't matter in ten years. Save this. 📌

#forex #forextrading #tradingpsychology #tradingmindset #OrderTheMarket
