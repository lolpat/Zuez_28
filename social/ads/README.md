# OTM website promo video

Vertical promo ads (1080×1920, 30 fps, H.264) built from the real demo-site screenshots. The brief is in `BRIEF.md`.

## Files
- `shots/`: full-page demo screenshots (input).
- `src/crop.py`: crops the cards each beat uses into `src/crops/`.
- `src/promo.html`: the stage. `setup(lang, cut)` builds the scenes, and `render(t)` draws the frame at time `t`. Everything is driven by `t`, so frames are deterministic.
- `src/render.js`: serves the repo locally, renders every frame with Playwright, and pipes the frames into ffmpeg.
- `src/voiceover.py`: plays the voiceover take as one continuous read (every pause over 0.25 s is closed up), times the picture to it (`--timeline` writes `TL25` in promo.html), mixes in the sound effects and muxes.
- `src/sfx.py`: synthesizes the sound effects in code (low hit + shimmer on the logo, tick as each card lands, click on the cursor tap, shimmer on the end card). No samples and no credits. The whoosh on scene changes was removed at the owner's request.
- `audio/vo-{th,en}-raw.mp3`: ElevenLabs takes in the OTM house voices (eleven_v4; TH "Patinya", voice_id `weRAVUYgqjjfUEEu5BsB`; EN "Quentin", voice_id `Aa6nEBJJMKJwJkCx8VU2`; current take 180 + 195 credits, a longer script after the owner found the first one too fast). Use these two voices for every OTM ad. Earlier takes are in git history.
- `out/otm-promo-29s-th.mp4`, `out/otm-promo-27s-en.mp4`: the long cut, silent, for adding music in the app.
- `out/otm-promo-29s-th-vo.mp4`, `out/otm-promo-27s-en-vo.mp4`: the same with voiceover and sound effects.

## Rebuild
From the repo root:

```bash
python3 social/ads/src/crop.py              # only if shots/ changed
python3 social/ads/src/voiceover.py th --timeline   # time the long cut to the voice (edits promo.html)
node social/ads/src/render.js th 25         # long cut; or: en 25, th 15, en 15
node social/ads/src/render.js th 25 --stills 3,8   # PNG stills to social/ads/review/
python3 social/ads/src/sfx.py th            # sound effects on the picture's beats
python3 social/ads/src/voiceover.py th      # voice + sfx -> out/otm-promo-29s-th-vo.mp4
```

A long cut takes about 15 minutes to render in the cloud container (software rendering).

## Timelines
- **Long cut** (follows the voice; was 25 s before the pauses were closed up, so the length is now voice + a 1 s end card): TH 29 s, EN 27 s. Scene times per language are in `TL25` in promo.html; voiceover.py `--timeline` recomputes them.
- **15 s:** hook 0–1.7 · hook 2 1.7–3.4 · logo 3.4–5 · journal 5–8.6 · leaderboard 8.6–12.2 · CTA 12.2–15.

There is no music, so the owner adds it in the app. The voice mix follows the house chain: de-esser, gentle compressor, -16 LUFS, limiter, with the sound effects mixed under the voice. Nothing is posted from here.

## News-director review (applied)
- Signal rooms: the crop shows the room table with this month's figure only (a red month included). No total pips and no up/down month strip.
- End card: the URL types in. Then the channel handles for that language (TH @otm_rangsong28 · @mindset_th, EN @fxzuez_28 · @zuez_28) and a grey risk line ("Trading involves risk · Not financial advice" / "การเทรดมีความเสี่ยง · ไม่ใช่คำแนะนำการลงทุน"). It holds 1 s after the last word.
- A "DEMO ACCOUNT" / "บัญชีเดโม" chip sits on every card with $ figures or win rates. The tagline is gone from the logo.
- Hook: the journal calendar shows faintly behind the question from frame 0. The logo beat is 1.3 s.
- Cards are 820 px wide and centred at x 490, so key UI stays inside x 80–900, clear of the IG/TikTok side buttons. The trade note and MT5 cards push in on their highlighted element.
- When posting: IG @fxzuez_28 goes as a Trial Reel, and the AI-voice label is on for every channel.
