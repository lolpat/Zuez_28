# OTM short: "Nobody is coming" (Thai)

Thai version of `otm-nobody`. See its CREDITS.md for the story, what it learned from the reference (https://vt.tiktok.com/ZSGpC9Bs7/) and the
assets.

- **Voice:** ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS.
- **On screen:** trading terms stay in English (STOP, SETUP, TP, R, RISK).
- **Scenes:** the same scenes (`work/nobody.py`).
- **Music:** the same original track as the English version (`../otm-nobody/assets/music/nobody_bed.mp3`, made for OTM, no
  credit line needed), 26 dB under the voice; final mix -16 LUFS.
- **Format:** one file for TikTok and Instagram (`OTM_TIKTOK=1`).
- **Outro handles:** IG @otm_rangsong28 and TikTok @mindset_th (the Thai channel), not the English channel's handles.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-nobody/assets/music/nobody_bed.mp3 assets/audio/mix_nobodyth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

เขาโทษโบรก โทษข่าว โทษกลุ่มสัญญาณ ไม่มีใครมาเทรดแทนคุณได้ ไม้แพ้ล่าสุด คุณคุมอะไรได้บ้าง? 👇

#เทรดforex #สอนเทรดforex #จิตวิทยาการเทรด #OrderTheMarket

**Instagram**

ไม่มีใครมาช่วยพอร์ตคุณได้ และนั่นคือข่าวดี หลังไม้แพ้ครั้งหน้า จดไว้ว่าคุณคุมอะไรได้บ้าง เซฟไว้ดูนะ 📌

#เทรดforex #เทรดเดอร์ #จิตวิทยาการเทรด #พัฒนาตัวเอง #OrderTheMarket
