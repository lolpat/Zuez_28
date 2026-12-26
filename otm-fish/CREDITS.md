# otm-fish credits

- Story, script, drawings and animation: original, made for OTM in code (fish, bird, bowl, figure). Technique only from
  the owner's reference (a one-take talking-head reel; see STORYTELLING-FORMAT.md); none of its words, story or look used.
- No voice: on-screen text at reading pace (`work/fakealign.py` times the script), so no AI voice and no AI label.
- Music: `music/otm-fish-bed.mp3`, original instrumental made for OTM with Higgsfield elevenlabs_music_v2_5 (soft
  pads, 56 s), scan_beeps: 0 beep-like notes. No credit line needed. Final mix (bed + soft kit SFX) -16 LUFS.
- `SCRIPT.md` is the longer version for the owner to film with their own voice.

## otm-worm (owner's request: "use what he says")
- The worm / lion / chicken saying comes from the reference reel (the creator quotes it as a saying). Our version keeps
  the saying and the idea but is told in our own words (not his monologue), with our own drawings (`scenes_worm.py`).
- Music: `music/otm-worm-bed.mp3`, original, Higgsfield elevenlabs_music_v2_5 (soft pads, 62 s), 0 beep-like notes.
- EN 59.2 s, TH 58.7 s, 1080x1920, -16 LUFS. No AI voice.
- Voiced version (owner's choice, 25 Dec 2026): ElevenLabs eleven_v4, EN Quentin (352 credits, 47.4 s), TH Patinya
  (304 credits, 51.7 s); aligned with align.py. Music: the owner's own "music1" mp3 (from a TikTok video; the owner
  takes responsibility for its rights), 4 dB under the voice, DUCK_RATIO=1.5, final -16 LUFS. That mp3 and every mix
  containing it stay out of git (`out-usermusic/`, `otm-worm*/assets/audio/mix_worm*.wav` are ignored).
  EN 49.0 s, TH 53.3 s. AI voice, so the AI label goes on when posting.
- Landscape 16:9 cut (owner's choice, 25 Dec 2026): `work/scenes_wormw.py` + `work/build_wormw.py` re-lay every scene for 1920x1080 (same voice, timing and music1 mix). EN 49.0 s, TH 53.3 s, -16.1 LUFS.
- Posted 25 Dec 2026 (Buffer, shareNow, AI label ON), landscape 16:9 versions: EN to TikTok @zuez_28 (post 6b2eb16c2b0a871074e9f8a3) and IG @fxzuez_28 as Trial Reel (6b2eb1796a8dfd2bf7e05f47); TH to TikTok @mindset_th (6b2eb185b153ef714d44406a) and IG @otm_rangsong28 (6b2eb1923b7750b7eaa6baf6). Captions: TikTok + Instagram 1 from CAPTIONS.md.
- Voice-free landscape cut (25-26 Dec 2026): `build_wormw.py en|th novoice` -> `otm-wormw-nv[-th]/` (reading-pace timing, music1 only, -16.2 LUFS; EN 59.2 s, TH 58.7 s) at `out-usermusic/landscape/otm-worm-{en,th}-wide-novoice.mp4`. No AI voice, so it can be posted with the AI label OFF. Own-voice recording script: `RECORD-WORM.md`.
