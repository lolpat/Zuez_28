# Notes for Claude

- Every topic is made in BOTH languages and posted to 4 channels, each clip only in its own language:
  EN version -> Instagram @fxzuez_28 (Trial Reel, see below) and TikTok @zuez_28;
  TH version -> TikTok @mindset_th and Instagram @otm_rangsong28.
  An EN clip never goes to a TH channel and a TH clip never goes to an EN channel. One vertical file works for both
  Reels and TikTok; give two captions per language.
- Posting to Instagram @fxzuez_28 (Buffer channel fxzuez_28): always post as a Trial Reel (Buffer `metadata.instagram.trialReelGraduationStrategy: "automatic"`, so Instagram shares it with followers if it does well). No collaborators on those posts (Trial Reels do not allow them). Other channels post normally.
- Social captions: keep them short (one or two short lines plus hashtags, owner 30 Dec 2026: no explaining where facts or
  numbers come from, no notes about how the clip was made), give two different Instagram captions, and pick hashtags with `HASHTAGS.md`
  (at most 5, always #OrderTheMarket). No "Source:" / "ที่มา:" lines in captions (owner's choice, 26 Dec 2026): fact
  sources go in the topic's CREDITS.md only. Licence credits that a CC BY / CC BY-SA music or picture needs stay.
- When a video uses CC BY music, put the credit line in every caption.
- No end card (the logo / disclaimer / credit / handles-footer page): videos end on the outro scene and fade out.
- In the outro scene (emblem + "ORDER THE MARKET" + "FOLLOW FOR MORE"), show the social handles under the follow
  button: Instagram @fxzuez_28 and TikTok @zuez_28, with small icons, and a small grey
  "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE" line under them.
- Thai videos go only to the Thai channel (TikTok MINDSET • TH @mindset_th, Instagram @otm_rangsong28): their outro shows
  IG @otm_rangsong28 and TikTok @mindset_th instead (see `otm-tree-th/work/otm.py` for the spacing). Finished Thai
  Reels and their captions go in `reels-th/` (posted through Buffer from another session). Every new video starts with
  a bright title cover at frame 0 that fades out at 0.45 s (`otm-tree-th/work/cover.py`), so the auto-picked cover is never dark.
- Look: keep the usual OTM style (black background, gold accents, gold emblem, green glow) for every video (post covers use
  the news-style layout with framed pictures on the black dark-gold page, `otm-no/work/cover_news.py`, owner's choice
  26 Dec 2026). Do not switch to
  a new look (e.g. pure black-and-white) just because a reference clip uses one; a reference gives ideas, not a new style,
  unless the owner clearly asks for that style (26 Dec 2026: owner said "do it the way we always do").
- Screen layout: follow `REELS-LAYOUT.md` (title band, subtitle band, safe box) for every video.
- When the user sends a link and says "learn this", study it and save the lessons; don't make a video unless asked.
- Background music, owner's rule 2 Jan 2027 ("Stop use your own music, use my music I send in"): use the owner's own
  tracks from `owner-music/` (see `MUSIC.md`; newest: music2 "VYZEE (slowed)"), 4 dB under the voice
  (`DUCK_RATIO=1.5 add_music.sh ... 4`), final -16 LUFS; keep those tracks and every mix/video containing them out of git.
  Do not make or use our own beds unless the owner asks again. The older rule below is kept for reference only.
- (Old rule, replaced 2 Jan 2027) Background music: every new video gets its own original instrumental track, so nothing has to be bought on TikTok.
  Make it with Higgsfield `elevenlabs_music_v2_5` (force_instrumental, duration = video length + 2 s; about 9 credits a
  minute). Keep it SOFT: smooth sustained pads only, no melody, no piano, bells or plucks (their high notes sound like
  "pips"), no drums, no beat, no heavy bass (a lo-fi beat with bass was too big). Before mixing, run
  `.claude/skills/news-video/scripts/scan_beeps.py <track>`; it must report 0 beep-like notes. Mix with `.claude/skills/news-video/scripts/add_music.sh` (26 dB under the voice, bass cut,
  dips further while the voice speaks), final mix -16 LUFS, and also send the music alone as a separate file.
  Note in CREDITS.md that the track was made for OTM (no credit line needed in the captions).
  Exception: the MSNR DEEP DIVE series (December 2026) has NO music bed, EN or TH (owner's choice): voice only at
  -16 LUFS, soft SFX allowed (no beeps).
  Exception: the GRID "BY THE NUMBERS" series (`otm-grid/`) always uses the owner's chosen bed
  `otm-grid/music/otm-bed-slow-dark.mp3` (original, made in code by the OTM session; slow, dark, soft half-time drums
  allowed here), looped as `otm-bed-slow-dark_loop.mp3`, 8 dB under the voice with light ducking
  (`DUCK_RATIO=2 add_music.sh ... 8`; `otm-grid/work/make.sh` does this by default), final -16 LUFS.
  Update (25 Dec 2026, owner's choice): GRID clips are now made LANDSCAPE 16:9 (1920x1080, a real re-layout so TikTok
  shows "Full screen"): build the vertical episode first (voice, align, words), then `otm-grid/work/buildw.py <n> en|th`
  with a `g<nn>w.py` scene file (helpers in `gwide.py`). Music for GRID is the owner's own track "music1" (an mp3 they
  supplied, taken from a TikTok video; the owner takes responsibility for its rights), 4 dB under the voice
  (`DUCK_RATIO=1.5 add_music.sh ... 4`), final -16 LUFS. Keep that mp3 and every mix that contains it out of git
  (`otm-grid/out-usermusic/` and the wide dirs' mix wavs are git-ignored).
- Script structure: write every new video with `STORYTELLING-FORMAT.md` (third-person mystery hook, reveal, proof,
  the viewer's question, "where most traders go wrong", a CTA built into the story, then the outro).
- Topic mix: make each batch about half general mindset (discipline, habits, comparison, nerves, money as a tool) and
  half trading mindset. General clips must make sense to someone who has never traded (a one-line trading tie-in is
  optional), open with a blunt "you" line in the first 2 s, run 34-60 s, end on a clear choice, and use the mindset /
  self-improvement hashtag sets in `HASHTAGS.md`.
- Analytics (owner's request, 26 Dec 2026): before planning any new clip or batch, refresh the numbers with
  `analytics/README.md` (Buffer metrics -> `analytics/extract.py` -> `analytics/analyze.py`), read `analytics/REPORT.md`
  and `analytics/LESSONS.md`, update the lessons if something changed, and use them for the hook, length, topic,
  posting time and how many posts per day. Tell the owner in one or two lines what you applied.
