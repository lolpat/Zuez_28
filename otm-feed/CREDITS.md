# OTM short: "Your feed is your circle" (English)

## The story

Two traders start in the same week; a year later one is consistent and the other has blown two accounts. Same charts,
same broker. The difference: who they followed. Your feed is your circle, and your circle sets your ceiling. Follow
+100%-a-week screenshots and risking everything feels normal; follow traders who show losses, a journal and 1% risk
and patience feels normal. Normal comes from the people closest to you, and online that's who you scroll past every
day. Wrong: following the loudest results instead of the best process. Challenge: unfollow three wins-only accounts,
follow one that posts losses. Close: they shape who you think you're allowed to become.

Built with `STORYTELLING-FORMAT.md`: third-person mystery hook, reveal, proof, the viewer's question, where most
traders go wrong, a challenge CTA inside the story, then the Order the Market outro (no end card). Pair:
`otm-feed-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## What it learned from the reference

Reference: https://vt.tiktok.com/ZSGp48Yps/ (shared by the trader with no note). Techniques (two people side by side whose surroundings decide the outcome, a circle of figures closing in, a ceiling
over the figure) were learned from a "your circle" short the trader shared; script, drawings and voice are our own,
and no real person is shown or named.

The look stays OTM (black, gold, drawn in code). No real people, results or profit claims; any numbers on screen are
labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/feed.py`, shared helpers in `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `feed`; Higgsfield had hit its daily generation limit), sustained chords with slow crossfades; 84 s, `assets/music/feed_bed.mp3`, shared
  with the Thai version.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Instagram Trial Reel version (`reels-en/otm-feed-en.mp4`)

- **Cover:** frame 0 is a cover card (black with a gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title, and a gold-outlined MINDSET • EN tag) that fades out at 0.45 s (`work/cover_en.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md`.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/feed_bed.mp3 assets/audio/mix_feed.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

Same charts. Same broker. One is consistent, one blew two accounts. What was different? 👇

#forex #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

Your feed is your circle. Unfollow 3 accounts that only post wins. Follow 1 that posts losses too. Save this. 📌

#forex #forextrading #tradingpsychology #tradingmindset #OrderTheMarket
