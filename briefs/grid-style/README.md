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
