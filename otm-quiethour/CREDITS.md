# OTM · The quiet hour (EN `otm-quiethour/`, TH `otm-quiethour-th/`)

- Story: someone people call lucky spends one quiet hour a night at her desk; day 1 and day 30 show nothing, day 90
  one small win; it costs Friday nights out and being "the fun one"; fun now is a flat line, building starts slow and
  then climbs; most people quit in the flat part. CTA: pick one hour tonight, guard it for 30 days. Closing choice.
- Our own script and line drawings (code-made SVG). Techniques only from a reference clip the owner sent (a chapter
  title over every beat, a line-art figure, two colours with fixed meaning, small counters, a two-line chart; see
  `references/helloworld-price-of-success.md`). No wording, scene or drawing copied; no money claims; the chart is
  labelled as an illustration.
- Voice-free: text timed at reading pace (`work/fakealign.py`), no AI voice and no AI images, so no AI label needed.
- Music: the owner's own "music2" (vyzee, slowed; from a TikTok video; the owner takes responsibility for its rights),
  with soft kit SFX, final about -15.7 LUFS (`work/mix_quiet.sh`). That mp3 and every mix with it stay out of git.
- Post cover: news-style layout on the black dark-gold page (`otm-no/work/cover_news.py`); its three pictures are
  frames of this video (`assets/img/q1-3.jpg`).
- Build: `python3 otm-quiethour/work/build_quiet.py en|th`, then `bash otm-quiethour/work/mix_quiet.sh otm-quiethour[-th] mix_quiet[_th]`, then render.
