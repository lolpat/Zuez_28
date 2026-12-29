# OTM website promo video

Vertical promo ads (1080×1920, 30 fps, H.264, no audio) built from the real demo-site screenshots. The brief is in `BRIEF.md`.

## Files
- `shots/`: full-page demo screenshots (input).
- `src/crop.py`: crops the cards each beat uses into `src/crops/`.
- `src/promo.html`: the stage. `setup(lang, cut)` builds the scenes, and `render(t)` draws the frame at time `t`. Everything is driven by `t`, so frames are deterministic.
- `src/render.js`: serves the repo locally, renders every frame with Playwright, and pipes the frames into ffmpeg.
- `out/otm-promo-{25s,15s}-{th,en}.mp4`: the finished cuts.

## Rebuild
From the repo root:

```bash
python3 social/ads/src/crop.py              # only if shots/ changed
node social/ads/src/render.js th 25         # or: en 25, th 15, en 15
node social/ads/src/render.js th 25 --stills 3,8,24.9   # PNG stills to social/ads/review/
```

A 25-second cut takes about 15–20 minutes to render in the cloud container (software rendering).

## Timelines
- **25 s:** hook 0–2 · hook 2 2–4 · logo 4–6 · journal calendar 6–10 · trade note + tap 10–14 · signal rooms pan 14–17 · leaderboard 17–21 · MT5 auto-sync 21–23 · CTA 23–25.
- **15 s:** hook 0–1.7 · hook 2 1.7–3.4 · logo 3.4–5 · journal 5–8.6 · leaderboard 8.6–12.2 · CTA 12.2–15.

There is no music, so the owner adds it in the app. Nothing is posted from here.
