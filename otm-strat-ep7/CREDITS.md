# Credits: OTM STRATEGIES ep 7, Breaker Blocks (EN + TH)

otm-strat-ep7 (English, Quentin, about 2:54) and otm-strat-ep7-th (Thai, Patinya, about 2:53). The -tiktok files are the
same video scaled to 80% on black (1080x1920).

Content: the answer to ep 6's quiz (the broken block flipped: old support is now resistance), what a breaker is (an order
block that failed; trapped traders exit at break even), both directions, keep a broken zone (change its colour), a bullish
breaker step by step (lower high + sell order block, sweep of the low, body close above the block, flip), 4 checks, the
best ones (right after a sweep, with a gap), how to trade it (limit or confirmation, stop beyond the breaker or the swept
low, next liquidity about 1:3, a wider stop means a smaller lot), 4 common mistakes, a gold example without trade prices,
save-this, the quiz for ep 8 (fair value gap) and the Order the Market outro.

References the trader shared (techniques only; no words, images, drawings or audio reused): a 5-slide breaker block
carousel and four Thai TikTok lessons. Two YouTube links could not be watched (YouTube blocked the download and Gemini was
overloaded on every model). All charts are synthetic drawings in our own style (candles up #2962ff, down white); the gold
example is an illustration, not a real trade.

TikTok-native version (December 2026): rendered with OTM_TIKTOK=1 (content at 90% inside TikTok safe zone, full-bleed background).

Voice: ElevenLabs eleven_v4 (Quentin EN, Patinya TH), one static gain to -16 LUFS, no sound effects.

Background music (December 2026 version): an original instrumental made for OTM for this episode (Higgsfield, ElevenLabs
Music v2.5, 176 s, smooth ambient pads only: no melody, piano, bells, drums or beat; third try: a lo-fi beat was too
big and a pad + piano track had high notes that sounded like pips), file otm-strat-ep7/assets/music/ep7_bed.mp3, shared
by EN and TH. scan_beeps.py: 0 beep-like notes. Mixed 26 dB under the voice, bass cut below 150 Hz, ducked further while the voice speaks, final mix -16 LUFS
(.claude/skills/news-video/scripts/add_music.sh). No credit line needed in the captions. Scenes: work/ep7.py (engine: work/otm.py, work/strat.py).

Rebuild (in each folder): OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh && python3 work/mix_sfx.py, then
bash ../.claude/skills/news-video/scripts/add_music.sh assets/audio/MIX.wav ../otm-strat-ep7/assets/music/ep7_bed.mp3 assets/audio/MIX.wav
(MIX = mix_st7 / mix_st7th; run it right after mix_sfx.py, which rewrites the voice-only mix), then
npx hyperframes@0.8.214 render

Captions: see STRATEGIES-SERIES.md, "Ep 7: Breaker Blocks".
