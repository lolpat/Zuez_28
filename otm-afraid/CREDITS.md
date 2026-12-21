# OTM short: "Afraid to win" (English)

## The story

A trader in profit, on plan, closes halfway to the target: he wasn't scared of losing, he was scared of winning (what
if it's luck, what if it comes back, what if I'm greedy). So he moves the target closer, takes half then a quarter,
skips the next setup, and it feels like being careful. Result: losses run to the full stop, wins get cut in half, the
maths breaks. Where most go wrong: calling it discipline; discipline is following the plan both ways. Challenge: set
the target before you enter and let price decide. Close: a profit doesn't make you greedy; your plan finally gets
paid.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-afraid-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpXVS96/ (shared by the trader with no note). Techniques (the hidden fear under a wish, "it doesn't feel like fear, it feels like X", thought bubbles around one
figure) were learned from a money-psychology explainer the trader shared; script, drawings and voice are our own, and
no real person is shown or named. R numbers are illustrative.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/afraid.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `afraid`; Higgsfield had hit its daily generation limit), sustained chords with slow crossfades; 81 s, `assets/music/afraid_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-afraid-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/afraid_bed.mp3 assets/audio/mix_afraid.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

In profit, on plan, and he closed halfway. He wasn't scared of losing. 👇

#forex #forextrading #riskmanagement #OrderTheMarket

**Instagram**

Cutting winners isn't discipline. Set your target before you enter and let price decide, not your nerves. Save this. 📌

#forex #forextrader #riskmanagement #tradingpsychology #OrderTheMarket
