# OTM short: "Need leaks" (Thai)

Thai version of `otm-pause` (see its CREDITS.md for the story, what it learned from the reference, and the assets).
Voice: ElevenLabs, voice Patinya, model eleven_v4, -16 LUFS. Trading terms stay in English on screen (STOP LOSS, LOT,
ENTRY, CHECKLIST, SETUP). Same five painted stills (`../otm-pause/work/img`) and the same original pad music
(`../otm-pause/assets/music/pause_bed.mp3`, made for OTM, no credit line needed), mixed 26 dB under the voice; final mix
-16 LUFS. One file for TikTok and Instagram (`OTM_TIKTOK=1`).

The Thai alignment put the marks around "trade" / "need" in the wrong place (whisper merged the words across
22-32 s). Those tokens in `work/words.json` were set by hand from the pauses in the take (silencedetect).

## Build

```
python3 work/stills.py
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav ../otm-pause/assets/music/pause_bed.mp3 assets/audio/mix_pauseth.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

จิตวิทยาการเทรด: ยิ่งอยากได้ออเดอร์ ยิ่งเสียออเดอร์ 🫁 setup ถัดไป หายใจสองครั้งก่อนคลิก แล้วมาเล่าในคอมเมนต์ว่าอะไรเปลี่ยนไป

#สอนเทรดforex #tradingpsychology #tradingmindset #OrderTheMarket

**Instagram**

ลูกค้ารู้สึกได้ เวลาเซลส์อยากขายเกินไป พอร์ตก็รู้สึกได้ เวลาเราอยากเทรดเกินไป ช้าลง หายใจสองครั้ง แล้วโอเคกับการไม่มีเทรด
เซฟไว้ดูก่อนเทรดครั้งถัดไป 📌

#เทรดforex #สอนเทรด #tradingpsychology #tradingmindset #OrderTheMarket
