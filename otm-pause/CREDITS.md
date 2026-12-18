# OTM short: "Need leaks" (English)

Two salespeople pitch the same buyer, with the same product, the same price and almost the same words. One gets the
deal; the other hears "let me think about it", because the buyer could feel he needed the sale. Traders do the same with
a chart (early entries, moved stops, doubled size). The fix the best closers use: slow down, pause and breathe, be
ready to walk away. Then a before-you-click checklist, "where most traders go wrong" (they polish the entry and ignore
the behaviour), energy of the people you follow, and a challenge CTA (two breaths before the next click, tell me in the
comments). Ends on the Order the Market outro. Pair: `otm-pause-th` (Thai). One file for TikTok and Instagram
(`OTM_TIKTOK=1`).

## What it learned from the reference

A 59-minute Thai TikTok interview on talking to premium clients, shared by the trader. Lessons are saved in
`PREMIUM-DELIVERY.md`. Techniques only: how you say it matters more than the words, the deliberate pause, "need leaks",
energy and the people around you, and a calm, unhurried delivery. No words, pictures, audio, names or result claims
were copied. Story structure from `STORYTELLING-FORMAT.md` (mystery hook, reveal, the viewer's question, where most
traders go wrong, CTA built into the story). Layout from `REELS-LAYOUT.md`: sticker in the title band, captions at about
58 %, chips at about 68 %, all inside the safe box.

## Assets

- **Pictures:** 5 painted stills made with Higgsfield (gpt_image_2_6), our own characters, no real people or logos
  (`work/img/k*.png`). Scenes 4, 5 and 8 used scene 1 or 6 as a character reference.
  - k1: the meeting
  - k4: the doubtful buyer
  - k5: the pushy seller
  - k6: the tense trader
  - k8: the trader with his head in his hands

  Higgsfield hit its daily limit before the other planned stills, so the 13 shots are crops of these 5 with slow
  camera moves (GSAP), plus drawn overlays (chips, a breathing ring, the checklist, the entry vs behaviour bars).
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft pad bed made for OTM (`assets/music/pause_bed.mp3`, shared with the Thai version). It is
  synthesised locally by `work/pad.py` because Higgsfield music was also at its daily limit.
  - Sustained D-major pad chords only: no melody, piano, bells, drums or bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - No credit line needed.

## Build

```
python3 work/stills.py
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/pause_bed.mp3 assets/audio/mix_pause.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

(`python3 work/pad.py 92 assets/music/pause_bed.mp3` rebuilds the music.)

## Captions

**TikTok**

Trading psychology: why needing a trade loses it. 🫁 Pause for two breaths before your next click, then tell me what
changed.

#tradingpsychology #tradingmindset #forextrading #OrderTheMarket

**Instagram**

The buyer could feel he needed the sale. Your account feels it when you need a trade. Slow down, breathe twice, and be
fine with no trade. Save this for your next setup. 📌

#forex #forextrading #tradingpsychology #tradingmindset #OrderTheMarket
