# OTM short: "Learn to survive before you learn to win" (English)

Two traders: same strategy, same entries, same losing streak. One quits, the other keeps going. The difference is not
the entry but the size. Most traders study entries while their risk is still a guess, yet an entry only multiplies
what the account still has.

The maths, shown with counters and shrinking bars (illustrative, $1,000 account, ten losses in a row):
- 10 % risk: $349 left, +187 % needed to get back.
- 1 % risk: $904 left, about +11 % needed.

The rest of the story:
- Why people learn entries first: entries feel right, while risk makes you plan for being wrong.
- Where most traders go wrong: they size up after a loss (1-2-4-8-16 %) until the account is BLOWN. The fix: the
  same small risk on every trade.
- Challenge CTA: write your risk in dollars; if it would hurt, it's too big; comment what you risk per trade.
- Closing line: "Entries make money grow. Risk keeps it alive. And nothing grows once it's gone."

Ends on the Order the Market outro. Pair: `otm-survive-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`).

## What it learned from the reference

A 68 s motion-graphics explainer (English, "learn to sell before you learn to invest") shared by the trader.
Techniques only; no words, drawings or audio were copied.
- A contrarian "learn X before Y" thesis.
- "Most people believe…", then why the belief is wrong.
- Simple illustrative maths with counting numbers ("10 % of almost nothing is almost nothing").
- Why people pick the comfortable skill ("the skill that cannot reject them").
- An "imagine two people" side-by-side comparison with bars.
- A closing line that mirrors itself ("…makes money grow / …makes money exist / nothing grows before it exists").
- The look: thin glowing white line icons, one idea per beat, number tags, on a black background with a faint grid,
  calm narration, no face.

Combined with `STORYTELLING-FORMAT.md`:
- a third-person mystery hook
- the reveal ("not the entry, the size")
- the viewer's question ("why entries first?")
- where most traders go wrong
- a challenge CTA

Layout follows `REELS-LAYOUT.md`: title band sticker, captions at about 58 %, everything inside the safe box. The
maths is labelled "ILLUSTRATIVE MATH" on screen; there are no results or profit claims.

## Assets

- **Pictures:** all drawn in code (`work/survive.py`): line icons, counters, bars, the growth curve. The faint grid is
  CSS. No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft pad bed made for OTM (`assets/music/survive_bed.mp3`, shared with the Thai version),
  synthesised by `work/pad.py` because Higgsfield music was at its daily limit.
  - Sustained A-minor / F / C / G pad chords only: no melody, piano, bells, drums or bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - No credit line needed.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/survive_bed.mp3 assets/audio/mix_survive.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

(`python3 work/pad.py 96 assets/music/survive_bed.mp3` rebuilds the music.)

## Captions

**TikTok**

Risk management: why the size matters more than the entry. 10 losses in a row at 10% risk = $349 left. At 1% = $904.
What do you risk per trade? 👇

#riskmanagement #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

Entries make money grow. Risk keeps it alive. Ten losses at 10% risk leave $349 of $1,000; at 1% they leave $904
(illustrative maths). Save this before your next trade. 📌

#forex #forextrader #riskmanagement #daytrading #OrderTheMarket
