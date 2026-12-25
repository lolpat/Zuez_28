# Grid style ("1% a day" look): sample

The owner sent a TikTok screenshot (account "วันละ 1%") and said "เริ่มทำคลิปแบบนี้ได้เลย" ("start making clips like this").
This folder holds our own take on that genre, with no copying of their scenes or scripts.

## Look
- 16:9 (1920x1080), black background, monochrome grey isometric tiles.
- Simple people figures and one big number counting at the top.
- One person is lit in OTM gold at the turn of the story.
- One short caption line at the bottom.
- Slow camera push-in. Nothing fast.

## Idea
Statistics or probability made visual. A crowd of 100 shrinks as people stop, and the number falls.
When a number isn't from a real, citable study, label it "(ตัวเลขตัวอย่าง)" / "(illustrative numbers)".

## Files
- `sample-scene.html`: canvas scene; `?lang=th|en`; `render(t)` draws second t.
- `render.js`: Playwright frames, then ffmpeg mp4 (11 s, 30 fps).
- `otm-grid-sample-th.mp4`, `otm-grid-sample-en.mp4`: silent samples.

## Background music: `otm-bed-slow-dark.mp3` (original, made in code)
- About 49 s at 59 bpm in A minor (Am, F, C, Em), deep sub bass, slow pad filter sweeps, soft half-time kick and snare, long reverb.
- Written as our own track in the mood the owner asked for (like reference #3, "Particles (slowed)"). Nothing from that recording is used.
- Mastered to about -20 LUFS on its own. Under a voice it sits about 12 dB below the speech (voice -16 LUFS, music about -28), with ducking while someone talks.
- Loop it or trim it to the clip length, fading in over 1 s and out over 1.5 s.
- `otm-grid-sample-*-music.mp4`: the silent samples with this track added (no voice yet).
