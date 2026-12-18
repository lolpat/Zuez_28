# OTM short: "You lose either way" (Thai)

Thai version of `otm-eitherway`. See its CREDITS.md for the story, what it learned from the reference, and the assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SL, ENTRY, SETUP).
- **Scenes:** the same scenes (`work/eitherway.py`).
- **Music:** the same original pad (`../otm-eitherway/assets/music/eitherway_bed.mp3`, made for OTM, no credit line
  needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-eitherway/assets/music/eitherway_bed.mp3 assets/audio/mix_eitherwayth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

จิตวิทยาการตั้ง stop loss: คนแรกโดน stop เสีย $50 อีกคนเลื่อน stop จนเสียทั้งพอร์ต คุณเคยเลื่อน stop ไหม? 👇

#สอนเทรดforex #riskmanagement #forextrading #OrderTheMarket

**Instagram**

แพ้ทั้งสองทาง เลือกเองว่าแบบไหน แพ้นิดเดียวแบบตั้งใจ หรือแพ้หนักแบบไม่ได้ตั้งใจ ตั้ง stop ก่อนเข้า แล้วอย่าไปแตะมัน
เซฟไว้ดูก่อนเทรดไม้ถัดไป 📌

#เทรดforex #สอนเทรด #riskmanagement #forextrading #OrderTheMarket
