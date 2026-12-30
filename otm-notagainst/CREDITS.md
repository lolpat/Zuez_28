# OTM · The market isn't against you (EN `otm-notagainst/`, TH `otm-notagainst-th/`)

- Story: you think the market is against you; it doesn't know you exist; every candle is thousands of people deciding
  and your stop is one tiny order among millions; it feels personal because your size is too big; most traders fight
  the chart instead of fixing their size; cut your risk in half and watch how calm you get. Closing choice: fight the
  market, or trade your plan.
- Our own script and line drawings (code-made SVG). Technique only from a reference clip the owner sent (a talking-head
  motivational short): one huge word at a time across the frame, in step with the voice. No wording, person, footage or
  scene copied; no real person in the clip.
- Voice: ElevenLabs eleven_v4, EN "Quentin - Narrator and Educator" (254 credits), TH "Patinya – Calm Thai Narrator &
  Explainer" (232 credits); word timings by `msnr-deep/work/align.py`. Realistic AI voice: an "AI VOICE" / "เสียง AI"
  tag sits top right for the whole clip. A voice-free version (`build_na.py <lang> novoice`: same word timing, music only,
  no tag) has nothing AI-made in it.
- Music: the owner's own "music2" (vyzee, slowed; from a TikTok video; the owner takes responsibility for its rights),
  4 dB under the voice with light ducking, soft kit SFX, final -16 LUFS (`work/mix_na.sh`). That mp3 and every mix with it stay out of git.
- Post cover: news-style layout on the black dark-gold page (`otm-no/work/cover_news.py`); its three pictures are
  frames of this video (`assets/img/n1-3.jpg`).
- Build: `python3 otm-notagainst/work/build_na.py en|th [novoice]`, then
  `bash otm-notagainst/work/mix_na.sh otm-notagainst[-th] mix_na[_th] [novoice]`, then render.
