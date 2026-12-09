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

Voice: ElevenLabs eleven_v4 (Quentin EN, Patinya TH). Voice only, no music and no sound effects (TikTok-safe), one static
gain to -16 LUFS. Scenes: work/ep7.py (engine: work/otm.py, work/strat.py).

Rebuild (in each folder): python3 work/gen.py && bash work/mix.sh && python3 work/mix_sfx.py, then
npx hyperframes@0.8.214 render

Captions: see STRATEGIES-SERIES.md, "Ep 7: Breaker Blocks".
