# Credits · OTM News: Terafab, landscape 16:9 (made 26 Dec 2026)

Landscape (1920x1080) re-layout of the vertical Terafab clip (`otm-tera`, `otm-tera-th` on branch
`claude/laughing-thompson-5dng1i`). Same script, voice, timing and facts; each scene now has a real photo on the left,
the animated drawing on the right and subtitles along the bottom. TikTok shows "Full screen" for 16:9 videos.

- Script, drawings, animation: original OTM work (see the vertical clip's CREDITS.md).
- Voice: ElevenLabs eleven_v4, EN "Quentin", TH "Patinya" (AI voice: turn the AI-generated label ON when posting).
- Music: the owner's own "music1" mp3 (the owner takes responsibility for its rights), 4 dB under the voice,
  DUCK_RATIO=1.5, final -16 LUFS. The final mix (`assets/audio/mix_tera*.wav` without `_voice`) and the MP4s are
  git-ignored because they contain it.
- Photos (in `assets/photos`, credited in the frame):
  - wafer.jpg: "Wafer 2 Zoll bis 8 Zoll 2.jpg", Saperaud (de.wikipedia), CC BY-SA 3.0, Wikimedia Commons.
    https://commons.wikimedia.org/wiki/File:Wafer_2_Zoll_bis_8_Zoll_2.jpg
  - racks.jpg: NASA Ames supercomputer, NASA ID ARC-2008-ACD08-0272-004, public domain. https://images.nasa.gov/details/ARC-2008-ACD08-0272-004
  - solar.jpg: space station solar arrays, NASA ID iss073e0041283, public domain. https://images.nasa.gov/details/iss073e0041283
  - cubesats.jpg: CubeSats released into orbit, NASA ID iss072e352045, public domain. https://images.nasa.gov/details/iss072e352045
  - sunrise.jpg: orbital sunrise, NASA ID iss071e439624, public domain. https://images.nasa.gov/details/iss071e439624
  - dollar.jpg: "US one dollar bill, reverse, series 2009.jpg", US government work, public domain, Wikimedia Commons.
  No real people and no company logos are shown (company names appear as plain text only).
- Build: `work/src/scenes_teraw.py` + `work/src/build_teraw.py`. They run from a checkout of
  `claude/laughing-thompson-5dng1i` (copy them into `otm-tera/work/`, then `python3 otm-tera/work/build_teraw.py en|th <photo dir>`),
  because they reuse that branch's engine (msnr-deep, otm-fish, otm-grid helpers).
- Cover (first 0.45 s, used as the thumbnail): photo cubesats.jpg (NASA, public domain) behind the title.
- Posted 26 Dec 2026 via Buffer as Instagram Reels with the AI label on: EN to @fxzuez_28, TH to @otm_rangsong28
  (caption "Instagram 1" from CAPTIONS.md).
