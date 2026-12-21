# OTM short: "Nerves aren't a warning" (Thai)

## The story

A woman stands outside a room before her first talk: heart racing, cold hands, everything says leave. She walks in anyway; ten seconds later the alarm goes quiet. Nerves aren't proof you're not ready; they're a smoke alarm over burnt toast: loud, but no fire. Feel it, name it ("just the alarm"), move for ten seconds. Where most go wrong: waiting for the alarm to stop first; it stops because you start. Original script and drawings; not medical advice.

A general-mindset clip (December 2026 batch of 14 topics in English and Thai): no trading knowledge needed. Built with
`STORYTELLING-FORMAT.md`: third-person story hook opened by a blunt "you" line, reveal, proof, the viewer's question,
where most people go wrong, a challenge CTA inside the story, a closing choice, then the Order the Market outro (no end
card). Pair: `otm-alarm`. One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## References

Themes for this batch came from studying short-form self-improvement creators the trader shared earlier. Only
techniques were learned (a blunt opening line, a small story, a closing choice); script, drawings and voice are our
own, no wording was copied, and no real person is shown or named. No profit claims or trade signals; numbers on screen
are labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/alarm.py`, shared helpers in `work/mind.py` and `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `alarm`; Higgsfield hit its daily generation limit after 5 of this batch's 14 tracks), sustained chords with slow crossfades; 62 s, `assets/music/alarm_bed.mp3`, shared by the English and Thai versions.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Delivery: `reels-th/otm-alarm-th.mp4` (TikTok @mindset_th, Instagram @otm_rangsong28)

- **Cover:** frame 0 is a cover card (gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title "ความประหม่า / ไม่ใช่สัญญาณอันตราย" and a MINDSET • TH tag) that fades out at 0.45 s (`work/cover2.py`).
- **Outro:** "อย่าให้ตลาดเป็นฝ่ายสั่งคุณ", IG @otm_rangsong28 and TikTok @mindset_th (Thai channel only).
- **Captions:** `reels-th/CAPTIONS.md` (one TikTok and one Instagram caption).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-alarm/assets/music/alarm_bed.mp3 assets/audio/mix_alarmth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```
