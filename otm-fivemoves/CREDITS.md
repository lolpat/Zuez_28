# OTM short: "Five moves ahead" (English)

## The story

1. **Hook:** a perfect setup appears. One trader clicks buy in two seconds. Another sits still for two full minutes.
   What is he waiting for?
2. **Reveal:** nothing. He's playing chess. Most traders think one move ahead (buy); he has already thought five.
3. **Belief:** most traders think the trade is the entry, so they plan move one and let the market play the other four.
4. **Proof, the five moves:** (1) where exactly do I get in? (2) if I'm wrong, where do I get out and what does it
   cost? (3) if I'm right, where do I take profit and when do I move my stop? (4) if news hits or price stalls, what do
   I do? (5) if I lose the next five trades, am I still in the game?
5. **Where most traders go wrong:** they plan move one and make up the rest mid-trade, heart racing. That's when the
   market starts playing for them.
6. **Challenge CTA:** write all five moves down before the next trade; if you can't answer one, don't click. Comment
   which move you always skip.
7. **Close:** "A beginner asks: what can I win? A pro asks: what happens next? The trader who already knows move five
   is never surprised by move two."

Ends on the Order the Market outro. Pair: `otm-fivemoves-th` (Thai). One file for TikTok and Instagram (`OTM_TIKTOK=1`).

## What it learned from the reference

A 73 s Thai business short ("you think 1 move, they think 12") shared by the trader. Techniques only; no words,
drawings, audio or the real person it talks about were used.
- A "you think 1 move, they think N" contrast as the reveal.
- Scaling the big number down to something doable ("not 12, try 5").
- One move per beat, each with its own icon, and a numbered 1-5 tracker that fills as each move lands.
- Big chunky outlined numbers.
- A chessboard with a pawn walking towards a star as the closing image.
- A closing line about seeing the game first.

The look stays OTM (black, gold, drawn in code), not the reference's white crumpled paper.

Combined with `STORYTELLING-FORMAT.md`:
- a third-person mystery hook
- the reveal
- proof
- the viewer's question
- where most traders go wrong
- a challenge CTA

Layout follows `REELS-LAYOUT.md`. No real people, results or profit claims.

## Assets

- **Pictures:** all drawn in code (`work/fivemoves.py`): chart card, figures, timers, chessboard, pawn, star, chips and
  move icons. No generated images.
- **Voice:** ElevenLabs, voice Quentin, model eleven_v4, -16 LUFS.
- **Music:** an original soft pad track made for OTM with Higgsfield `elevenlabs_music_v2_5` (force_instrumental,
  92 s, `assets/music/fivemoves_bed.mp3`, shared with the Thai version).
  - Sustained pads only: no melody, piano, bells, drums or bass.
  - scan_beeps: 0 beep-like notes.
  - Mixed with `add_music.sh` 26 dB under the voice; final mix -16 LUFS.
  - No credit line needed.

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && bash work/mix.sh
bash ../.claude/skills/news-video/scripts/add_music.sh work/base.wav assets/music/fivemoves_bed.mp3 assets/audio/mix_fivemoves.wav 26
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

One trader clicks in 2 seconds. The other thinks 5 moves ahead first. Which move do you always skip? 👇

#forex #forextrading #tradingpsychology #OrderTheMarket

**Instagram**

A beginner asks "what can I win?" A pro asks "what happens next?" Write all 5 moves down before your next trade.
Save this for later. 📌

#forex #forextrader #tradingpsychology #riskmanagement #OrderTheMarket
