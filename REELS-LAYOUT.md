# Reels / TikTok screen layout (learned December 2026)

Learned from an Instagram growth-coach reel the trader shared (17 s, "here, not here"). The reel shows a green box on
the right spot and a red box on the wrong one for each rule. Positions below were measured on its frames
(1080 x 1920; % of width / height, then pixels).

## The rules

| # | Rule | Right spot (green) | Wrong spot (red) |
|---|---|---|---|
| 1 | **Eyes look at the camera lens**, not at yourself on the screen | lens, top 0-10 % | your own face on the screen |
| 2 | **Titles go at the top** | y 8-21 % (154-403 px), x 14-85 % (151-918 px) | the middle, y 50-64 % (that is where subtitles go) |
| 3 | **Your eyes (the subject) sit on the upper-third line** | y 28-33 % (538-634 px) | lower, y 40-45 % |
| 4 | **Subtitles go mid-screen**, just under the subject | y 53-62 % (1018-1190 px) | the top, y 7-20 % (that is where titles go) |
| 5 | **Ideas come from your head**, not from AI | your own thinking | AI-made ideas |
| 6 | **Nothing goes at the edges** (the apps' buttons and text cover them) | inside the safe box below | the outer bands |
| 7 | **End with one clear call to action** | "follow" + profile | (none) |

**Safe box (rule 6).** The reel's red frame was: left 12 %, right 10 %, top 8 %, bottom 19 %.
That leaves x 130-975 px and y 157-1557 px for anything that matters. The bottom band is the widest because the caption,
username and music line sit there.

**Screen bands.** Put together, the screen reads top to bottom as:
- 0-8 %: app bar, keep empty
- 8-21 %: title
- 21-50 %: subject, with its key point on the 28-33 % line
- 53-62 %: subtitles
- 62-81 %: secondary content
- 81-100 %: app overlay, keep empty

## How the reel itself is made (format notes)

- **Length:** 17 s, no intro. The first word is the first rule.
- **Rhythm:** each rule takes about 2.5 s and uses the same sentence shape ("X goes here, not here"). Repetition is the
  hook.
- **Captions:** 2-4 words at a time, bold white with a dark outline, and the word being spoken turns yellow (karaoke).
  The captions stay in the subtitle band.
- **Overlays:** translucent green and red boxes or lines, flashed onto the exact spot for about 1 s each. Small labels
  ("^ Camera ^", "^ Self ^") point at what the box means.
- **Audio:** one talking head with no cuts, voice up front, music low, about -14 LUFS.
- **Ending:** the call to action, then a screenshot of the profile with the Follow button.

## Audit: how current OTM layouts compare (December 2026)

| Layout | Rule | Status |
|---|---|---|
| Black style, `OTM_TIKTOK=1` (otm.py) | 2, 4, 6 | OK. Everything is scaled into the safe box. Captions land around 55-60 %. |
| Paper style, `PAPER_TIKTOK=1` (paper.py) | 2, 4, 6 | OK. The 80 % scale puts the topic tag at about 16 % and captions at about 75 %. |
| Black style, Instagram file (no TikTok flag) | 6 | **Outside.** The corner emblem (y 1560, 81 %), the outro handles (81-82 %) and the disclaimer (86 %) sit in the bottom app band. Captions at 70 % are inside the box but lower than the 53-62 % band. |
| Paper style, Instagram file | 4, 6 | **Outside.** Captions at y 1560 (81 %) sit in the bottom app band. The topic tag (about 8 %) and the handle pill (right edge 94 %) touch the top and right bands. |

Using the TikTok-flag render for both platforms (as done for otm-cheetah) avoids all four problems without code changes.

## Checklist for every new video

1. Title or topic tag in the 8-21 % band; nothing above 8 %.
2. The main visual's key point near the upper-third line (28-33 %).
3. Captions in the 53-62 % band (up to about 70 % if a chart needs the space), never below 81 %.
4. Nothing that matters outside x 130-975 px, y 157-1557 px. Check a frame with the safe box drawn on it.
5. Hook in the first second, no intro; one call to action at the end (the OTM outro).
