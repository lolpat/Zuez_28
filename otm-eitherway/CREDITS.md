# OTM short: "You lose either way" (English)

## The story

1. **Hook:** two traders take the same bad trade. One loses $50, the other loses the whole account. What did the
   second trader refuse to do?
2. **Reveal:** "lose small"; the first one simply took the stop.
3. **Belief:** most traders want a strategy that never loses, so every stop feels like something is broken.
4. **Proof:** the loss isn't a mistake. It's built into every trade, because no setup knows the next candle.
5. **Imagine:** the stop is hit, then price runs to the target. The stop wasn't wrong and the move wasn't wrong. Both
   are true, and no rule gets you both.
6. **The viewer's question:** "why move the stop?" Because they're waiting for a strategy version that never loses
   (v6, v8). That version doesn't exist.
7. **Where most traders go wrong:** they move the stop, then remove it, and wait for price to come back. That's how
   $50 turns into the whole account.
8. **Challenge CTA:** set the stop before you enter and don't touch it; comment whether you've ever moved a stop.
9. **Close:** "The choice was never between losing and not losing. It was always between losing a little on purpose, or
   losing a lot by accident."

Ends on the Order the Market outro. Pair: `otm-eitherway-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`).

## What it learned from the reference

A 73 s motion-graphics explainer (English, "someone gets disappointed either way") shared by the trader. Techniques
only; no words, drawings or audio were copied.
- A universal claim as the hook, then "most people believe…".
- "It's not a sign you did it wrong; it's built into the decision".
- An "imagine…" moment with two honest sides shown on a balance.
- People waiting for a "plan version" that upsets nobody (a version counter).
- A false-choice reframe as the close: the option that hurts nobody dissolves into dust, and the real choice is between
  two costs.
- The look: one glowing figure in a spotlight among grey ones, a dashed floor, small counters, black background.

Combined with `STORYTELLING-FORMAT.md`:
- a third-person mystery hook
- the reveal
- proof
- the viewer's question
- where most traders go wrong
- a challenge CTA

Layout follows `REELS-LAYOUT.md`. The dollar amounts are labelled "ILLUSTRATIVE" on screen; there are no results or
profit claims.

## Assets

- **Pictures:** all drawn in code (`work/eitherway.py`): figures, spotlights, mini charts, the balance, cards and dust.
  No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft pad bed made for OTM (`assets/music/eitherway_bed.mp3`, shared with the Thai version),
  synthesised by `work/pad.py` because Higgsfield music was at its daily limit.
  - Sustained D-minor pad chords (Dm7, Bbmaj7, Gm7, Asus4) only: no melody, piano, bells, drums or bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - No credit line needed.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/eitherway_bed.mp3 assets/audio/mix_eitherway.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

(`python3 work/pad.py 92 bed.wav` rebuilds the music.)

## Captions

**TikTok**

Stop loss psychology: one trader took a -$50 stop. The other moved it and lost the account. Have you ever moved a stop? 👇

#forex #forextrading #riskmanagement #OrderTheMarket

**Instagram**

You lose either way. A little on purpose, or a lot by accident. Set your stop before you enter and don't touch it.
Save this for your next trade. 📌

#forex #forextrader #riskmanagement #tradingpsychology #OrderTheMarket
