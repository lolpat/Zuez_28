# OTM short: "Your feed is your circle" (Thai)

Thai version of `otm-feed`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGp48Yps/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/feed.py`).
- **Music:** the same original track as the English version (`../otm-feed/assets/music/feed_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-feed/assets/music/feed_bed.mp3 assets/audio/mix_feedth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

กราฟเดียวกัน โบรกเดียวกัน คนหนึ่งสม่ำเสมอ อีกคนล้างพอร์ตสองรอบ ต่างกันตรงไหน? 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

ฟีดของคุณคือวงของคุณ เลิกติดตาม 3 บัญชีที่โพสต์แต่ไม้ชนะ ติดตาม 1 บัญชีที่กล้าโพสต์ไม้แพ้ เซฟไว้ดูนะ 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
