# OTM short: "Not normal" (English)

## The story

A trader goes a week without a trade and his friends think something's wrong with him. Nothing is: he's not normal,
and in trading normal loses. Most believe good traders trade a lot. Normal: trade every day, risk 10%, forget losses;
him: wait for the setup, risk 1%, write every loss down. Exceptional means being the exception. Where most go wrong:
feeling abnormal and going back to normal (more trades, bigger size, crowd results). Challenge: skip every trade that
isn't your setup. Close: if your trading looks normal, expect normal results.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-notnormal-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpX6Wfw/ (shared by the trader with no note). Techniques (one figure stepping out of a line of identical figures, a normal-vs-him comparison) were learned from a
motivational clip the trader shared; no words, footage or likeness of the speaker were used, and the script, drawings
and voice are our own.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/notnormal.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with Higgsfield `elevenlabs_music_v2_5` (force_instrumental); 77 s, `assets/music/notnormal_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-notnormal-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/notnormal_bed.mp3 assets/audio/mix_notnormal.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

A week without a trade and his friends think something's wrong with him. In trading, normal loses. 👇

#forex #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

Normal: trade every day, risk 10%. Him: wait for the setup, risk 1%. If your trading looks normal, expect normal results. 📌

#forex #forextrading #tradingpsychology #tradingmindset #OrderTheMarket
