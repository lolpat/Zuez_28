# OTM short: "You become what you repeat" (Thai)

## The story

Two people start the same year: one gets 1% better a day, the other 1% worse; after a year about 37x vs almost nothing (1.01^365 ≈ 37.8, 0.99^365 ≈ 0.03, shown as an illustration). 1% is too small to notice in a day. What 1% looks like: ten minutes of reading, a glass of water, bed fifteen minutes earlier. Where most go wrong: quitting because day ten looks like day one. Original script and drawings.

A general-mindset clip (December 2026 batch of 14 topics in English and Thai): no trading knowledge needed. Built with
`STORYTELLING-FORMAT.md`: third-person story hook opened by a blunt "you" line, reveal, proof, the viewer's question,
where most people go wrong, a challenge CTA inside the story, a closing choice, then the Order the Market outro (no end
card). Pair: `otm-repeat`. One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## References

Themes for this batch came from studying short-form self-improvement creators the trader shared earlier. Only
techniques were learned (a blunt opening line, a small story, a closing choice); script, drawings and voice are our
own, no wording was copied, and no real person is shown or named. No profit claims or trade signals; numbers on screen
are labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/repeat.py`, shared helpers in `work/mind.py` and `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `repeat`; Higgsfield hit its daily generation limit after 5 of this batch's 14 tracks), sustained chords with slow crossfades; 62 s, `assets/music/repeat_bed.mp3`, shared by the English and Thai versions.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Delivery: `reels-th/otm-repeat-th.mp4` (TikTok @mindset_th, Instagram @otm_rangsong28)

- **Cover:** frame 0 is a cover card (gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title "คุณจะกลายเป็น / สิ่งที่ทำซ้ำ" and a MINDSET • TH tag) that fades out at 0.45 s (`work/cover2.py`).
- **Outro:** "อย่าให้ตลาดเป็นฝ่ายสั่งคุณ", IG @otm_rangsong28 and TikTok @mindset_th (Thai channel only).
- **Captions:** `reels-th/CAPTIONS.md` (one TikTok and one Instagram caption).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-repeat/assets/music/repeat_bed.mp3 assets/audio/mix_repeatth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```
