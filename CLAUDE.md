# Notes for Claude

- OTM videos are for Instagram only: deliver just the Reels version (no TikTok version) and only Instagram captions.
- Social captions: keep them short, give two different Instagram captions, and pick hashtags with `HASHTAGS.md`
  (at most 5, always #OrderTheMarket).
- When a video uses CC BY music, put the credit line in every caption.
- No end card (the logo / disclaimer / credit / handles-footer page): videos end on the outro scene and fade out.
- In the outro scene (emblem + "ORDER THE MARKET" + "FOLLOW FOR MORE"), show the social handles under the follow
  button: Instagram @fxzuez_28 and TikTok @zuez_28, with small icons, and a small grey
  "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE" line under them.
- Screen layout: follow `REELS-LAYOUT.md` (title band, subtitle band, safe box) for every video.
- When the user sends a link and says "learn this", study it and save the lessons; don't make a video unless asked.
- Background music: every new video gets its own original instrumental track, so nothing has to be bought on TikTok.
  Make it with Higgsfield `elevenlabs_music_v2_5` (force_instrumental, duration = video length + 2 s; about 9 credits a
  minute). Keep it SOFT: quiet ambient pads and sparse piano, no drums, no beat, no heavy bass (the user found a lo-fi
  beat with bass too big). Mix with `.claude/skills/news-video/scripts/add_music.sh` (26 dB under the voice, bass cut,
  dips further while the voice speaks), final mix -16 LUFS, and also send the music alone as a separate file.
  Note in CREDITS.md that the track was made for OTM (no credit line needed in the captions).
