# OTM short: "Five moves ahead" (Thai)

Thai version of `otm-fivemoves`. See its CREDITS.md for the story, what it learned from the reference, and the assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (SETUP, BUY, STOP, ENTRY). "Move" is ตา, as in chess.
- **Scenes:** the same scenes (`work/fivemoves.py`).
- **Music:** the same original Higgsfield pad (`../otm-fivemoves/assets/music/fivemoves_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-fivemoves/assets/music/fivemoves_bed.mp3 assets/audio/mix_fivemovesth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

คนหนึ่งกดเข้าใน 2 วินาที อีกคนคิดล่วงหน้า 5 ตาก่อน คุณข้ามตาไหนบ่อยสุด? 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

มือใหม่ถามว่า จะได้เท่าไหร่ มืออาชีพถามว่า แล้วต่อไปล่ะ เขียน 5 ตาให้ครบก่อนเทรดไม้ต่อไป ถ้าตอบข้อไหนไม่ได้ อย่าเพิ่งกด
เซฟไว้ดูก่อนเข้าเทรด 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
