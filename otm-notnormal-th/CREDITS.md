# OTM short: "Not normal" (Thai)

Thai version of `otm-notnormal`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGpX6Wfw/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/notnormal.py`).
- **Music:** the same original track as the English version (`../otm-notnormal/assets/music/notnormal_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-notnormal/assets/music/notnormal_bed.mp3 assets/audio/mix_notnormalth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

ทั้งสัปดาห์ไม่เทรดสักไม้ เพื่อนคิดว่าเขาผิดปกติ ในการเทรด คนปกติคือคนที่แพ้ 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

คนปกติ เทรดทุกวัน เสี่ยง 10% เขา รอ setup เสี่ยง 1% ถ้าการเทรดของคุณดูปกติ ก็เตรียมรับผลแบบปกติ 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
