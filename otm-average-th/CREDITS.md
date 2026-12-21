# OTM short: "Average effort, average results" (Thai)

## The story

A woman applies for the job she really wants: rejected nine times; the tenth says yes; only the number changed. Most quit at attempt two and decide they're not good at it; the first try is practice, the second feedback, by the tenth you're a different person. Count attempts, not results. Where most go wrong: average effort, average result, called proof. Close: just don't quit at two. Original script and drawings.

A general-mindset clip (December 2026 batch of 14 topics in English and Thai): no trading knowledge needed. Built with
`STORYTELLING-FORMAT.md`: third-person story hook opened by a blunt "you" line, reveal, proof, the viewer's question,
where most people go wrong, a challenge CTA inside the story, a closing choice, then the Order the Market outro (no end
card). Pair: `otm-average`. One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## References

Themes for this batch came from studying short-form self-improvement creators the trader shared earlier. Only
techniques were learned (a blunt opening line, a small story, a closing choice); script, drawings and voice are our
own, no wording was copied, and no real person is shown or named. No profit claims or trade signals; numbers on screen
are labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/average.py`, shared helpers in `work/mind.py` and `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with Higgsfield `elevenlabs_music_v2_5` (force_instrumental, 62 s = video length + 2 s), smooth sustained pads only; `assets/music/average_bed.mp3`, shared by the English and Thai versions.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Delivery: `reels-th/otm-average-th.mp4` (TikTok @mindset_th, Instagram @otm_rangsong28)

- **Cover:** frame 0 is a cover card (gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title "พยายามธรรมดา / ได้ผลธรรมดา" and a MINDSET • TH tag) that fades out at 0.45 s (`work/cover2.py`).
- **Outro:** "อย่าให้ตลาดเป็นฝ่ายสั่งคุณ", IG @otm_rangsong28 and TikTok @mindset_th (Thai channel only).
- **Captions:** `reels-th/CAPTIONS.md` (one TikTok and one Instagram caption).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-average/assets/music/average_bed.mp3 assets/audio/mix_averageth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```
