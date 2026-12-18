# OTM short: "Learn to survive before you learn to win" (Thai)

Thai version of `otm-survive` (see its CREDITS.md for the story, what it learned from the reference, and the assets).
Voice: ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS. Trading terms stay in English on screen (ENTRY, SETUP, LOT).
Same scenes (`work/survive.py`; the Thai counters step a little slower to land on the spoken numbers) and the same
original pad music (`../otm-survive/assets/music/survive_bed.mp3`, made for OTM, no credit line needed), 26 dB under the
voice; final mix -16 LUFS. One file for TikTok and Instagram (`OTM_TIKTOK=1`).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-survive/assets/music/survive_bed.mp3 assets/audio/mix_surviveth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

บริหารความเสี่ยง: ขนาดไม้สำคัญกว่าจุด entry แพ้ติดกัน 10 ไม้ เสี่ยงไม้ละ 10% เหลือ $349 เสี่ยง 1% เหลือ $904 คุณเสี่ยงไม้ละกี่ %? 👇

#สอนเทรดforex #riskmanagement #forextrading #OrderTheMarket

**Instagram**

Entry ทำให้เงินโต ความเสี่ยงทำให้เงินยังอยู่ แพ้ติดกัน 10 ไม้ เสี่ยง 10% จาก $1,000 เหลือ $349 เสี่ยง 1% เหลือ $904 (ตัวอย่างการคำนวณ)
เซฟไว้ดูก่อนเทรดไม้ถัดไป 📌

#เทรดforex #สอนเทรด #riskmanagement #forextrading #OrderTheMarket
