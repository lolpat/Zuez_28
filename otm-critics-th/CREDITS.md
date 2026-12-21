# OTM short: "Critics" (Thai)

Thai version of `otm-critics`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGpXSSnL/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/critics.py`).
- **Music:** the same original track as the English version (`../otm-critics/assets/music/critics_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-critics/assets/music/critics_bed.mp3 assets/audio/mix_criticsth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

เขาเริ่มเทรดแบบจริงจัง แล้วเพื่อนหัวเราะใส่ ทำไมบางคนถึงอยากให้คุณล้ม? 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

ไม่ต้องเถียง ไม่ต้องประกาศ จดบันทึกเทรดไปหนึ่งปี อีกสิบปีความเห็นของพวกเขาจะไม่มีความหมาย เซฟไว้ดูนะ 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
