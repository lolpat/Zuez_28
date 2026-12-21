# OTM short: "Go quiet" (English)

## The story

A trader deletes every trading group from his phone (20 chats, 3 signal channels); his friends think he quit. He went
quiet, and his trading got better. Most believe more information means better trades, so the phone pings all day.
Every ping stays in your head; a day of interruptions leaves no stretch long enough to read one chart. In real quiet,
thoughts finish: one chart, one plan, attention from twenty people into one decision. Where most go wrong: trading
because a group is trading. Challenge: mute every group for five days. Close: quiet isn't lonely; it's the first time
you hear your own analysis.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-goquiet-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpXu27V/ (shared by the trader with no note). Techniques (a phone flooded with notifications, a noisy line that goes flat, attention arcs collapsing into one focus,
"the disappearance was never loneliness") were learned from a focus explainer the trader shared; script, drawings and
voice are our own, and no real person is shown or named.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/goquiet.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `noise`; Higgsfield had hit its daily generation limit), sustained chords with slow crossfades; 80 s, `assets/music/goquiet_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-goquiet-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/goquiet_bed.mp3 assets/audio/mix_goquiet.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

He left 20 trading chats and his friends thought he quit. His trading got better. How many are you in? 👇

#forex #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

Mute every trading group for 5 days. Trade only what you saw yourself. Quiet isn't lonely. Save this. 📌

#forex #forextrading #tradingpsychology #tradingmindset #OrderTheMarket
