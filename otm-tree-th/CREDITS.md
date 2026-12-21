# OTM short: "Plant the tree" (Thai)

Thai version of `otm-tree`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGpXwBVQ/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/tree.py`).
- **Music:** the same original track as the English version (`../otm-tree/assets/music/tree_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-tree/assets/music/tree_bed.mp3 assets/audio/mix_treeth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

เก็บเดือนละ $200 เท่ากัน คนหนึ่งเริ่มอายุ 20 อีกคนเริ่ม 40 ทำไมได้ต่างกัน 5 เท่า? (ตัวเลขตัวอย่าง) 👇

#ข้อคิด #พัฒนาตัวเอง #การเงิน #OrderTheMarket

**Instagram**

เวลาคือ edge ที่แท้จริง จ่ายให้ตัวเองก่อน ฝึกด้วยไม้เล็ก ๆ เวลาที่ดีที่สุดคือ 20 ปีก่อน รองลงมาคือตอนนี้ 📌

#ข้อคิด #พัฒนาตัวเอง #การเงิน #แรงบันดาลใจ #OrderTheMarket
