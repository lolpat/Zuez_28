# Credits — OTM GRID · BY THE NUMBERS (pilot, EP1 "97 out of 100"), EN + TH

Statistics made visual: a crowd of figures on isometric tiles, one big counter, one gold figure. Vertical 9:16, about
45 s. Finished files: `otm-grid/out/`. Captions: `otm-grid/CAPTIONS.md`. Topic list: `otm-grid/work/gscripts.py`.

- Statistic: Chague, F., De Losso, R. & Giovannetti, B. (2019), "Day Trading for a Living?" (Brazilian mini-index
  futures, 2013-2015): of the individuals who day traded for more than 300 days, 97% lost money and about 1.1% earned
  more than the minimum wage. The source is shown on screen and goes in every caption.
- Style: genre technique learned from a reference the owner sent (a grid-floor stick-figure stats explainer) and the
  OTM session's grid brief. Script, drawings, layout and audio are original; nothing of the reference was copied.
- Charts/figures: drawn in code (otm-grid/work/g01.py, geng.py on the MSNR v2 engine).
- Voice: ElevenLabs eleven_v4. EN "Quentin - Narrator and Educator" (306 credits); TH "Patinya – Calm Thai Narrator &
  Explainer" (242 credits).
- Music: original instrumental made for OTM with Higgsfield `elevenlabs_music_v2_5` (force_instrumental, 52 s):
  `music/grid_bed_slow.mp3` (slow dark ambient pads, no drums; used in the pilot) and an alternative
  `music/grid_bed_phonk.mp3` (soft dark phonk, for the owner to compare). Both scanned: 0 beep-like notes.
  Mixed 26 dB under the voice with ducking, final -16 LUFS. No credit line needed in captions.
- Fonts: Montserrat and Kanit (SIL Open Font License).
- Outro: EN shows Instagram @fxzuez_28 and TikTok @zuez_28; TH shows Instagram @otm_rangsong28 and TikTok @mindset_th;
  both with the grey "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE" line. No end card. Bright title cover at frame 0.

Rebuild: `bash otm-grid/work/make.sh 1 en|th otm-grid/music/grid_bed_slow.mp3`, then `bash otm-grid/work/render.sh 1 en|th`.

## EP2 "Why 97% of day traders lose" (EN 77.9 s, TH 80.3 s)
- Topic taken from the owner's reference clip (a TikTok on why day traders lose: hidden order flow, HFT, trend vs
  noise, alpha decay). Script, drawings, layout, numbers on screen and audio are our own; nothing was copied.
- Facts: the 97% / ~1% figures from Chague, De Losso & Giovannetti (2019). Trend-vs-noise bars are an illustrative
  example (8% trend and 16% volatility a year; 5 min = 1/98,280 of a 252-day, 6.5-hour year: trend ~0.0004%,
  noise ~0.11%, about 280x), labelled "EXAMPLE" on screen. "0.000004 s" is an illustrative HFT reaction time.
- Voice: ElevenLabs eleven_v4, Quentin (571 credits) / Patinya (460 credits).
- Music: `music/grid2_bed.mp3`, original slow ambient pads made for OTM (Higgsfield elevenlabs_music_v2_5, 82 s,
  force_instrumental), 0 beep-like notes, mixed 26 dB under the voice, final -16 LUFS. No credit line needed.
- SFX: soft whoosh/swell from the kit only.

## Variant: EP2 with the OTM session's bed (`out/otm-grid-ep2-{en,th}-darkbed.mp4`)
- `music/otm-bed-slow-dark.mp3`: original track made in code by the OTM session (branch claude/adoring-clarke-npzs6n,
  commit 22b2d4e), 59 bpm, A minor, slow pads, soft half-time kick/snare, sub bass. Looped with a 4 s crossfade
  (`otm-bed-slow-dark_loop.mp3`, 93.7 s), 0 beep-like notes, mixed 12 dB under the voice (bass cut at 150 Hz by
  add_music.sh), final -16 LUFS. It has soft drums, which CLAUDE.md's music rule does not allow, so it is a variant
  until the owner confirms in this session. The main files keep the soft-pad bed `grid2_bed.mp3`.
- Remixed after the owner said the sound was too quiet ("เสียงเบาไป"): bed now 8 dB under the voice with light
  ducking (`DUCK_RATIO=2 add_music.sh ... 8`; the default ratio 6 pulled the bed down another 6-10 dB under speech).

## Music now (owner's choice, 25 Dec 2026): every GRID clip uses `music/otm-bed-slow-dark.mp3`
- The owner asked for "the mp3 I gave you" (เอาเพลงที่ผมให้ไป mp3): the bed they approved in the OTM session.
  EP1 and EP2 (EN + TH) were remixed with it: loop `otm-bed-slow-dark_loop.mp3`, 8 dB under the voice, light ducking,
  final -16 LUFS. The Higgsfield beds (`grid_bed_slow`, `grid_bed_phonk`, `grid2_bed`) are no longer used in the files.
- Origin: made in code by the OTM session (commit 22b2d4e). Generator: `music/make_bed.py` (from commit 1d253bf),
  pure numpy synthesis (sines, filtered noise, FFT reverb), no samples or recordings. Verified here: re-running it and
  encoding as its header says gives the same audio (correlation 0.99992 with the mp3 in use; only encoder bytes differ).
  No credit line needed in captions.

## Voice-only and owner-music versions (25 Dec 2026)
- `out/otm-grid-ep{1,2}-{en,th}-nomusic.mp4`: voice + soft SFX only (-16 LUFS), so the owner can add a song from the
  TikTok / Instagram in-app music library when posting.
- The owner sent 3 mp3s (audio taken from TikTok videos) and asked to use them. Mixed versions
  `otm-grid-ep{1,2}-{en,th}-music{1,2,3}.mp4` (8 dB under the voice, light ducking, -16 LUFS) are in
  `out-usermusic/`, which is git-ignored: these are third-party recordings with no licence on file, so they are not
  committed and the owner is responsible for the rights; platforms may mute or remove clips that use them.
- Owner chose music1 louder (4 dB under the voice, DUCK_RATIO=1.5): `out-usermusic/otm-grid-ep{1,2}-{en,th}-music1-loud.mp4`.
- 16:9 versions for TikTok's "Full screen" button (owner picked the quick version): the vertical clip, cropped to the
  content (y 20-1480), centred on a blurred, darkened copy of itself, 1920x1080:
  `out-usermusic/landscape/otm-grid-ep{1,2}-{en,th}-16x9.mp4` (git-ignored, they carry the owner's music).
- The owner asked for a 99% copy of the reference video; declined (another creator's script, scenes and drawings).
- Owner asked for a real 16:9 re-layout ("แนวนอนจัดใหม่เต็มจอ"). EP2 wide cut: `otm-grid-ep2w{,-th}/`, built with
  `python3 otm-grid/work/buildw.py 2 en|th` (scenes `g02w.py`, helpers `gwide.py`: 1920x1080 page, wide subtitles,
  wide outro with the same handles and disclaimer). Same voice, marks and facts as the vertical cut. Rendered with the
  owner's music1 (4 dB under, git-ignored): `out-usermusic/landscape/otm-grid-ep2-{en,th}-wide.mp4`.
- EP1 wide cut: `otm-grid-ep1w{,-th}/` (scenes `g01w.py`), `out-usermusic/landscape/otm-grid-ep1-{en,th}-wide.mp4`.
- Posted 25 Dec 2026 on the owner's instruction ("คลิปนี่ลงทันทีเลย"): EP2 wide EN to TikTok @zuez_28 and IG
  @fxzuez_28 (Trial Reel); EP2 wide TH to TikTok @mindset_th and IG @otm_rangsong28. All 4 sent (Buffer), AI label on.
- EP1 wide posted 25 Dec 2026 on the owner's instruction ("โพสต์เลยตอนนี้"): EN to TikTok @zuez_28 and IG @fxzuez_28
  (Trial Reel), AI label on. TH (TikTok @mindset_th, IG @otm_rangsong28) NOT posted yet: the owner stopped it and
  asked to post without the AI label; held because the narration is a realistic AI voice (both platforms ask for the label).
- Voice-free versions (owner wants no AI label): `out-usermusic/landscape/otm-grid-ep{1,2}-{en,th}-wide-novoice.mp4`
  = the same picture (code-made graphics, on-screen text) with music1 only, -16 LUFS. No AI voice, so no AI label needed.
