# OTM short: "Go quiet" (Thai)

Thai version of `otm-goquiet`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGpXu27V/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/goquiet.py`).
- **Music:** the same original track as the English version (`../otm-goquiet/assets/music/goquiet_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-goquiet/assets/music/goquiet_bed.mp3 assets/audio/mix_goquietth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

เขาออกจากกลุ่มเทรด 20 กลุ่ม เพื่อนคิดว่าเลิกเทรด แต่เขาเทรดดีขึ้น คุณอยู่กี่กลุ่ม? 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

ปิดเสียงกลุ่มเทรดทุกกลุ่ม 5 วัน เทรดเฉพาะสิ่งที่เห็นเอง ความเงียบไม่ใช่ความเหงา เซฟไว้ดูนะ 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
