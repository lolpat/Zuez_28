# OTM short: "Here, not here" (English)

Trade placement in five quick do / don't beats on one gold chart (illustrative, not real data): stop loss below the
zone (not at the wick), entry on the retest (not chasing the breakout), take profit before resistance (not past it),
eyes on the higher timeframe (not the 1-minute), and no trades on high-impact news. Pair: `otm-herenot-th` (Thai).
One file for TikTok and Instagram (`OTM_TIKTOK=1`, everything inside TikTok's safe zone). About 20 s.

## What it learned from the reference

An Instagram growth-coach reel the trader shared ("Your eyes look here, not here…", 17 s). Format only, our own topic
and words: the "X goes here, not here" rhythm with no intro, a green box on the right spot and a red one on the wrong
spot, the title at the top, karaoke captions mid-screen (current word in yellow, the rest white with a dark outline),
nothing at the screen edges, and a follow call to end. Its layout rules are saved in `REELS-LAYOUT.md`.

## Assets

- Voice: ElevenLabs, voice Quentin, model eleven_v4. Voice only, no music, -16 LUFS.
- Chart, boxes and captions drawn in code (`work/herenot.py`). No pictures, no real logos.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh && python3 work/mix_sfx.py
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

Stop loss, entry, take profit: here, not here. ✅❌ Which one were you doing?

#forextrading #xauusd #riskmanagement #OrderTheMarket

**Instagram**

Where your orders go decides the trade before price moves. Here, not here. ✅❌ Save this for your next setup. 📌

#forex #forextrading #riskmanagement #priceaction #OrderTheMarket
