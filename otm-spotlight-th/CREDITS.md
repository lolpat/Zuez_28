# OTM short: "The market isn't watching you" (Thai)

Thai version of `otm-spotlight`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGpCm1wS/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/spotlight.py`).
- **Music:** the same original track as the English version (`../otm-spotlight/assets/music/spotlight_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-spotlight/assets/music/spotlight_bed.mp3 assets/audio/mix_spotlightth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

โดน stop ไป 2 pips แล้วราคาวิ่งไปถึงเป้า ตลาดล่า stop ของคุณจริงเหรอ? 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

ตลาดไม่ได้จ้องคุณอยู่ stop ของคุณแค่อยู่ที่เดียวกับของทุกคน ไม้หน้า วาง stop ตรงที่ไอเดียของคุณผิด เซฟไว้ดูนะ 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
