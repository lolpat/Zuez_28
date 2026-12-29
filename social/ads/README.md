# OTM website promo video

Vertical promo ads (1080×1920, 30 fps, H.264, no audio) built from the real demo-site screenshots. The brief is in `BRIEF.md`.

## Files
- `shots/`: full-page demo screenshots (input).
- `src/crop.py`: crops the cards each beat uses into `src/crops/`.
- `src/promo.html`: the stage. `setup(lang, cut)` builds the scenes, and `render(t)` draws the frame at time `t`. Everything is driven by `t`, so frames are deterministic.
- `src/render.js`: serves the repo locally, renders every frame with Playwright, and pipes the frames into ffmpeg.
- `src/voiceover.py`: cuts the voiceover take into lines and places each one on its beat, then muxes it.
- `audio/vo-{th,en}-raw.mp3`: ElevenLabs takes in the OTM house voices (eleven_v4; TH "Patinya", voice_id `weRAVUYgqjjfUEEu5BsB`; EN "Quentin", voice_id `Aa6nEBJJMKJwJkCx8VU2`; 119 + 129 credits). Use these two voices for every OTM ad. An earlier take in Pro Chaiz / Everett is in git history.
- `out/otm-promo-25s-{th,en}.mp4`: silent cuts, for adding music in the app.
- `out/otm-promo-25s-{th,en}-vo.mp4`: the same cuts with the voiceover.

## Rebuild
From the repo root:

```bash
python3 social/ads/src/crop.py              # only if shots/ changed
node social/ads/src/render.js th 25         # or: en 25, th 15, en 15
node social/ads/src/render.js th 25 --stills 3,8,24.9   # PNG stills to social/ads/review/
python3 social/ads/src/voiceover.py th 25  # adds the voiceover -> out/otm-promo-25s-th-vo.mp4
```

A 25-second cut takes about 15–20 minutes to render in the cloud container (software rendering).

## Timelines
- **25 s** (retimed to the voiceover): hook 0–2 · hook 2 2–3.8 · logo 3.8–5.6 · journal calendar 5.6–9 · trade note + tap 9–12.4 · signal rooms pan 12.4–15.4 · leaderboard 15.4–18.4 · MT5 auto-sync 18.4–20.8 · CTA 20.8–25.
- **15 s:** hook 0–1.7 · hook 2 1.7–3.4 · logo 3.4–5 · journal 5–8.6 · leaderboard 8.6–12.2 · CTA 12.2–15.

There is no music, so the owner adds it in the app. The voice mix follows the house chain: de-esser, gentle compressor, -16 LUFS, limiter. Nothing is posted from here.
