# OTM short: "Two brothers, one sentence" (English)

## The story

Two brothers grow up in the same small house with the same empty fridge. Years later both say the same sentence: "With a start like mine, what did you expect?" One means it as a reason, the other as fuel. The past decides where you start, not which way you walk. Change the question from "why me?" to "what now?". Where most go wrong: keeping the hard start as an excuse, because an excuse asks nothing of you. Original script and drawings.

A general-mindset clip (December 2026 batch of 14 topics in English and Thai): no trading knowledge needed. Built with
`STORYTELLING-FORMAT.md`: third-person story hook opened by a blunt "you" line, reveal, proof, the viewer's question,
where most people go wrong, a challenge CTA inside the story, a closing choice, then the Order the Market outro (no end
card). Pair: `otm-brothers-th`. One file for TikTok and Instagram (`OTM_TIKTOK=1`). Layout follows `REELS-LAYOUT.md`.

## References

Themes for this batch came from studying short-form self-improvement creators the trader shared earlier. Only
techniques were learned (a blunt opening line, a small story, a closing choice); script, drawings and voice are our
own, no wording was copied, and no real person is shown or named. No profit claims or trade signals; numbers on screen
are labelled illustrative.

## Assets

- **Pictures:** all drawn in code (`work/brothers.py`, shared helpers in `work/mind.py` and `work/motlib.py`). No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft instrumental made for OTM with the local pad synth `work/pad.py` (preset `brothers`; Higgsfield hit its daily generation limit after 5 of this batch's 14 tracks), sustained chords with slow crossfades; 62 s, `assets/music/brothers_bed.mp3`, shared by the English and Thai versions.
  - Sustained pads only: no melody, piano, bells, plucks, drums, beat or heavy bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - Made for OTM, so no credit line is needed in the captions.

## Delivery: `reels-en/otm-brothers-en.mp4` (Instagram @fxzuez_28)

- **Cover:** frame 0 is a cover card (gold glow, small OTM emblem, a key scene from this video in
  `assets/cover_art.png`, the title "TWO BROTHERS / ONE SENTENCE" and a MINDSET • EN tag) that fades out at 0.45 s (`work/cover2.py`).
- **Outro:** "Don't let the market give the orders." and the Instagram handle @fxzuez_28 only.
- **Captions:** `reels-en/CAPTIONS.md` (two Instagram captions).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/brothers_bed.mp3 assets/audio/mix_brothers.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```
