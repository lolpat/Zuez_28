# OTM short: "Stop racing the dogs" (English)

A calm storybook parable: a cheetah that will not race greyhounds, an eagle that out-climbs a crow, a young man who
stops arguing with people who mock him, and the trading lesson (let your results speak). Ends on the Order the
Market outro. Pair: `otm-cheetah-th` (Thai). One file works for both TikTok and Instagram: paintings run full-bleed,
captions and the outro sit inside TikTok's safe zone (`OTM_TIKTOK=1`).

## What it learned from the reference

A Thai life-lesson TikTok the trader shared (a hand-drawn cheetah / eagle / person parable). Techniques only:
painted storybook frames with slow motion, a calm narrated voice, and the structure animal -> animal -> person ->
lesson. No words, pictures or audio were copied: the script is our own, the characters are our own designs, and we
added the trading line. No on-screen text in the reference; ours adds phrase captions.

## Assets

- Pictures: 10 painted keyframes made with Higgsfield (gpt_image_2_6), one character kept consistent with a
  reference image. No real people, no logos.
- Motion: each keyframe animated into a 6 s clip with Higgsfield (grok_video_v15_lite). Sources in `work/src/`
  (shared by both languages); `work/clips.py` re-times each one to its voice beat into `assets/clips/` (not in git).
- Voice: ElevenLabs, voice Quentin, model eleven_v4. Voice only, no music, -16 LUFS.
- Sound effects: OTM kit (soft outro sounds only).

## Build

```
OTM_TIKTOK=1 python3 work/gen.py && python3 work/clips.py && bash work/mix.sh && python3 work/mix_sfx.py
npx --yes hyperframes@0.8.214 render -o out.mp4 --quiet
```

## Captions

**TikTok**

A cheetah doesn't race dogs. 🐆 Know your speed, let your results speak.

#philosophy #tradingmindset #tradingpsychology #OrderTheMarket

**Instagram**

A cheetah has nothing to prove to a dog. Stop explaining yourself, and let your results speak. Save this for the
days the comments get loud. 📌

#quotes #philosophy #tradingmindset #tradingpsychology #OrderTheMarket
