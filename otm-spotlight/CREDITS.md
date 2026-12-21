# OTM short: "The market isn't watching you" (English)

## The story

Stopped out by two pips, then price runs to the target: "the market came for my stop". It didn't; the market doesn't
know he exists (the spotlight effect). Your order is one drop in an ocean; most stops sit just past the obvious high
or low, so price went where the crowd's stops were. You're the main character on your own chart. Where most go wrong:
taking it personally and revenge trading. Challenge: was my stop where everyone else's was? Place it where your idea
is wrong. Close: the market isn't watching you; stop taking it personally and trade clearly.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-spotlight-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGpCm1wS/ (shared by the trader with no note). Techniques (a lone figure under a spotlight, a crowd that seems to watch, a one-in-a-crowd highlight, a tiny marker
lost in a big grid) were learned from a psychology explainer the trader shared; script, drawings and voice are our
own, and no real person is shown or named.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/spotlight.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with Higgsfield `elevenlabs_music_v2_5` (force_instrumental); 96 s, `assets/music/spotlight_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-spotlight-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/spotlight_bed.mp3 assets/audio/mix_spotlight.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

Stopped out by 2 pips, then price ran to the target. Was the market really hunting YOUR stop? 👇

#forex #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

The market isn't watching you. Your stop was just where everyone's stop was. Next trade, place it where your idea is wrong. Save this. 📌

#forex #forextrading #tradingpsychology #tradingmindset #OrderTheMarket
