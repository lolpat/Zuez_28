# OTM short: "Afraid to win" (Thai)

Thai version of `otm-afraid`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGpXVS96/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/afraid.py`).
- **Music:** the same original track as the English version (`../otm-afraid/assets/music/afraid_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-afraid/assets/music/afraid_bed.mp3 assets/audio/mix_afraidth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

กำไรอยู่ ตามแผนทุกอย่าง แต่เขาปิดครึ่งทาง เขาไม่ได้กลัวแพ้ 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

ตัดกำไรเร็วไม่ใช่วินัย ตั้ง TP ก่อนเข้า แล้วให้ราคาตัดสิน ไม่ใช่ความกลัว เซฟไว้ดูนะ 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
