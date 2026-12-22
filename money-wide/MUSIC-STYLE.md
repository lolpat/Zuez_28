# Music style study: @cryothum money/mindset clips (December 2026)

Studied 4 reference clips (TikTok @cryothum 7701014051350007072, 7705465519209549089, 7706581270003797281,
7715133985935936807) to learn the **style** of their music bed only. Their audio was measured, never reused, sampled
or copied; our tracks are synthesised from scratch (`otm-solve/work/drone.py`).

## What their beds are (measured in the gaps between words, faster-whisper word times + FFT)

| | clip 1 | clip 2 | clip 3 | clip 4 |
|---|---|---|---|---|
| Bed vs voice (RMS, word gaps) | 4.9 dB under | 5.0 | 4.1 | 4.0 |
| Energy 20-120 Hz | 41 % | 62 % | 52 % | 73 % |
| Energy 120-300 / 300-1000 Hz | 31 / 19 % | 16 / 15 % | 16 / 17 % | 10 / 12 % |
| Energy 3-8 kHz ("air") | 5 % | 2 % | 11 % | 3 % |
| Spectral centroid | 636 Hz | 506 Hz | 1002 Hz | 360 Hz |
| Beat (low-band pulse, 0.3+ = clear) | 0.21 @ 96 BPM | 0.21 @ 86 | 0.24 @ 86 | 0.15 @ 99 |
| Sharp attacks per second | 2.4 | 1.1 | 2.8 | 2.0 |
| Level over the clip | flat | flat, small dips | rises mid (-21 -> -17 dB) | builds mid (-23 -> -14 dB) |

**In words:** a dark, low, cinematic ambient drone. Most of the energy is a sustained bass / sub note around 80-100 Hz,
with a dark minor pad above it and a little airy top. There is no real beat (only a faint slow pulse), no melody and very
few sharp notes. It sits LOUD, only about 4-5 dB under the voice, and stays flat or builds gently to the middle.

## How it compares with our rules

- Our pads (`pad.py`) are 26 dB under the voice, high-passed at 150 Hz, with almost no bass. Theirs are much louder and bass-heavy.
- CLAUDE.md says "no heavy bass" (a lo-fi beat with bass was "too big" before). The @cryothum style needs the low drone,
  so following it means relaxing that rule for this batch. That is the owner's call.

## Can we make it for free?

Yes. `otm-solve/work/drone.py` synthesises the style locally (no Higgsfield credits):
- D bass pedal (73 Hz) with slow breathing,
- dark minor chords (Dm9, Bb, Gm/D, Am) that change every 12 s with 6 s crossfades,
- band-limited noise at 3-7 kHz for air,
- builds from 60 % to full by the middle.

Measured: 60 % energy below 120 Hz, 25 % at 120-300 Hz, 13 % at 300-1000 Hz, 2 % air, 0.1 attacks per second.
scan_beeps finds 0 beep-like notes. Mix with `otm-solve/work/add_music_lowcut.sh`, the normal mixer with a 50 Hz
high-pass instead of 150 Hz.

## A/B on topic 2 (`money-wide/music-ab/`)

| Version | Music | Bed under the voice (mixer setting) | Bed in the word gaps |
|---|---|---|---|
| A (posted) | soft pad | 26 dB | 19.5 dB |
| B | new drone | 14 dB | 17.0 dB |
| C | new drone | 8 dB | 14.3 dB, closest to @cryothum |

The voice ducking keeps all three under the @cryothum level (about 4-5 dB in the gaps).
