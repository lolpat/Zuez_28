# OTM short: "Nobody is coming" (English)

## The story

A trader blows his third account and blames the broker, the news and the signal group, never the person who clicked.
Nobody is coming to trade your account. Most traders shop for a better teacher instead of becoming a better student.
You can't control the candle or the news; you control size, stop and what you do after a loss. It's you against you.
Where most go wrong: "I can't" (say "not yet"). Challenge: after the next loss, write what you controlled. Close: keep
going; nobody is coming, and that's good news.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-nobody-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpC9Bs7/ (shared by the trader with no note). Techniques (a lone glowing figure on a dark stage, blame labels, "you vs you", a can't/can control split, a fight
meter that empties on "I can't") were learned from a motivation explainer the trader shared; script, drawings and
voice are our own, and no real person is shown or named.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/nobody.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with Higgsfield `elevenlabs_music_v2_5` (force_instrumental); 91 s, `assets/music/nobody_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-nobody-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/nobody_bed.mp3 assets/audio/mix_nobody.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

He blamed the broker, the news and the signal group. Nobody is coming to trade your account. What did you control on your last loss? 👇

#forex #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

Nobody is coming to save your account, and that's good news. After your next loss, write down what you controlled. Save this. 📌

#forex #forextrading #tradingpsychology #tradingmindset #OrderTheMarket
