# OTM short: "Right once" (English)

## The story

A trader is wrong on 6 of 10 trades and still ends the month up: every loss was small and capped by a stop, every win
three times bigger. Most believe each loss moves them further from success and quit after a streak. Nothing keeps
score: 6 x -1R = -6R, 4 x +3R = +12R, net +6R (illustrative). What breaks an account is losing big once, or stopping
before the edge shows. Where most go wrong: after a streak they quit or double size. Challenge: check risk and reward
before the next trade; if the reward isn't bigger, skip it. Close: the market asks what you lost when wrong and made
when right.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-rightonce-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpXYWng/ (shared by the trader with no note). Techniques (a tally of attempts, small capped losses vs one big win, a simple on-screen sum, "the only question that
counts" close) were learned from a motivation explainer the trader shared; script, drawings and voice are our own, and
no real person is shown or named. All numbers are illustrative R multiples, not results.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/rightonce.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `rightonce`; Higgsfield had hit its daily generation limit), sustained chords with slow crossfades; 87 s, `assets/music/rightonce_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-rightonce-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/rightonce_bed.mp3 assets/audio/mix_rightonce.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

Wrong on 6 of 10 trades and still up for the month. How? 👇

#forex #forextrading #riskmanagement #OrderTheMarket

**Instagram**

Losing often doesn't break an account. Losing big once does. Before your next trade: is the reward bigger than the risk? Save this. 📌

#forex #forextrader #riskmanagement #tradingpsychology #OrderTheMarket
