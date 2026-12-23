# Credits — MSNR DEEP DIVE (12 parts, EN + TH)

A 12-part education series on MSNR levels (Classic A, Classic V, gap level, OCL, RBS, SBR, QM/QML, trendlines,
the 50% wick / CE, storyline and timeframes, fresh vs unfresh, the full routine), vertical 9:16, about 88-100 s each (v2 detailed remake),
in English (`msnr-deep-epN`) and Thai (`msnr-deep-epN-th`). Finished files: `msnr-deep/out/`.
Captions: `msnr-deep/CAPTIONS.md`.

- Research brief: briefs/msnr-deep/RESEARCH.md (branch claude/adoring-clarke-npzs6n). Where teachers disagree,
  the videos say so and show no tested win rate (none was found). Scripts, charts and layout are original;
  no creator's wording, drawings or footage were copied.
- Charts: synthetic example data drawn in code (v2: msnr-deep/work/v2/eng.py + ep01-ep12.py; v1: msnr-deep/work/deep.py). Not real market data, not a forecast,
  not a signal. Stops and targets appear only as labelled examples.
- Voice: ElevenLabs eleven_v4. EN "Quentin - Narrator and Educator"; TH "Patinya – Calm Thai Narrator & Explainer".
  v1: about 14,150 credits for all 24 voices. v2 (new scripts): 14,710 credits for 24 voices.
  Session ids in msnr-deep/tts/sessions.txt.
- Music: NONE (owner's choice for this series). Voice only at -16 LUFS, plus soft sound effects (whoosh / swell,
  no bells or beeps) from the earshot launch kit. No credit line needed in captions.
- Fonts: Montserrat and Kanit (SIL Open Font License, see msnr-deep/fonts/OFL-Montserrat.txt).
- Outro: EN shows Instagram @fxzuez_28 and TikTok @zuez_28; TH shows Instagram @otm_rangsong28 and TikTok
  @mindset_th; both with the grey "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE" line. No end card. Bright title
  cover at frame 0, fading out by 0.45 s.

Rebuild one v2 episode: `bash msnr-deep/work/v2/make.sh <n> en|th` (needs the v2 voice.mp3), then
`bash msnr-deep/work/render.sh <n> en|th`.
