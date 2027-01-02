# Owner's music list

Tracks the owner supplied for their clips. The audio files are NOT in git (the owner's choice; `owner-music/` is
git-ignored, and so is every mix that contains them). The owner takes responsibility for the rights. These tracks come
from TikTok, so a platform may mute or remove a clip that uses them. Another session that needs a track asks the
owner (or this session) for the file.

| Name | File (git-ignored) | Length | Loudness (as supplied) | Used in |
|---|---|---|---|---|
| music1 | `owner-music/music1.mp3` | 2:13 | | GRID EP1/EP2 landscape, worm (voiced + landscape), Terafab |
| music2: "VYZEE (slowed)" (artists sweetiele, mikeeysmind; added 26 Dec 2026) | `owner-music/music2-vyzee-slowed.mp3` | 1:00 | -21.9 LUFS, peak -9.7 dBTP | The losing streak (landscape) |

How to mix (same as GRID): `DUCK_RATIO=1.5 .claude/skills/news-video/scripts/add_music.sh <voice wav> <track> <out wav> 4`
(4 dB under the voice, final -16 LUFS). A clip longer than the track loops it (`ffmpeg -stream_loop -1`).
music2 is 60 s, so clips over 1 minute loop it. scan_beeps.py finds 1 beep-like note in it (18.6 s, 1078 Hz); that
check is meant for our own generated beds and is listed only for information.
- music2 also used in `otm-quiethour` / `otm-quiethour-th` (The quiet hour, voice-free, 29 Dec 2026).
- music2 also used in `otm-notagainst` / `otm-notagainst-th` (The market is not against you, 30 Dec 2026).
- music2 also used in `otm-revenge` v2 (The trade after the loss, landscape Trial Reel, 2 Jan 2027). Owner 2 Jan 2027: use the owner's tracks, not our own beds, from now on.
