# storyboard.json reference

All paths are relative to the storyboard file (absolute and `~` paths also work).

```json
{
  "title": "สภากรุงเทพฯ อนุมัติเลนจักรยาน",
  "slug": "bkk-bike-lanes",
  "format": "vertical",
  "language": "th",
  "date": "29 พ.ย. 2569",
  "font": "Noto Sans Thai",
  "fonts_dir": "fonts",
  "brand": { "name": "ZUEZ NEWS", "color": "#E11D48" },
  "music": { "path": "assets/bed.mp3", "volume": 0.10 },
  "voiceover": null,
  "scenes": [
    {
      "kind": "headline",
      "kicker": "ข่าวด่วน",
      "headline": "อนุมัติเลนจักรยาน 40 กม.",
      "narration": "สภาเมืองลงมติ เจ็ดต่อสอง เมื่อวันอังคาร ...",
      "audio": "assets/vo_01.mp3",
      "visual": null
    },
    {
      "kind": "body",
      "lower_third": "เริ่มก่อสร้างมีนาคม",
      "narration": "การก่อสร้างจะเริ่มในเดือนมีนาคม ...",
      "audio": "assets/vo_02.mp3",
      "visual": { "path": "assets/img_02.png", "ai_generated": true }
    }
  ],
  "description": "Short post caption for the platform.",
  "hashtags": ["#ข่าว", "#กรุงเทพ"],
  "sources": ["https://..."]
}
```

## Top level

| Key | Required | Notes |
|---|---|---|
| `title` | yes | Used for the file slug and description. |
| `slug` | no | Output file name; default derived from ASCII of `title` (falls back to `news-video` for all-Thai titles, so set it). |
| `style` | no | `photo` (default) or `explainer`. See SKILL.md › Styles. |
| `format` | no | `vertical` 1080×1920 (default), `landscape` 1920×1080, `square` 1080×1080. |
| `language` | no | `th` switches the default font, the AI label text, caption line length and "Sources" heading. |
| `date` | no | Shown top-right for the whole video. Use the event/report date. |
| `font` | no | Font family for all text. Default `Kanit` (bundled) for Thai and for `explainer`, else `DejaVu Sans`. Check with `render.py --check`. |
| `fonts_dir` | no | Folder of `.ttf/.otf` files passed to libass. Default: the skill's bundled `fonts/`. |
| `tag` | no | `explainer`: small navy label top-left for the whole video, e.g. `ข่าวหุ้น`. |
| `theme` | no | `explainer` colours: `primary` (headline bar/chips, `#1E3A5F`), `highlight` (starred headline words, `#FBBF24`), `caption_highlight` (current caption word, `#38BDF8`). |
| `paper` | no | `explainer` background image (default: bundled `assets/paper.jpg`, regenerate with `tools/make_paper.py`). |
| `brand` | no | `name` → top-left bug; `color` → accent for bug, kicker, lower-thirds and the fallback card glow. |
| `music` | no | Background bed, looped, ducked under the voice (sidechain), faded out at the end. `volume` 0.05–0.15. Use only licensed/royalty-free music. |
| `voiceover` | no | One audio file for the whole video instead of per-scene `audio`. Scene durations are split by narration length. Don't combine with per-scene `audio`. |
| `description`, `hashtags`, `sources` | no | Written to `<slug>.description.txt`. Always fill `sources`. |

## Scene

| Key | Notes |
|---|---|
| `kind` | `headline` / `outro`: big centred headline. `body` (default): headline (if any) sits at the top. |
| `kicker` | Small accent label above a headline/outro headline, e.g. `BREAKING`, `UPDATE`, `ข่าวด่วน`. Only use "breaking" for genuinely breaking news. |
| `headline` | On-screen headline. Keep short; it auto-wraps to two lines. In `explainer`, wrap words in `*stars*` to highlight them. |
| `lower_third` | Accent banner that slides in (2–4 words). |
| `narration` | Spoken text; also the source of captions. |
| `captions` | Optional list of caption strings to show instead of auto-chunked narration (use when you want exact line breaks). |
| `audio` | Voiceover file for this scene. Duration = audio + 0.35 s. |
| `words` | Word timings JSON (`{"words":[{"text","start","end"}]}` or a bare list). Default: `<audio stem>.words.json` next to the audio, if present. Syncs captions to speech. |
| `chips` | `explainer`: list of rows. A row is a chip or a list of chips side-by-side. A chip is a string or `{"text", "tone", "size", "at"}`. `tone`: navy, blue, green, red, amber, gray, white, text, muted. `size`: sm, md (default), lg, xl. `at`: seconds into the scene to pop in (default: spread across the narration). `*stars*` in text highlight in red. |
| `source` | `explainer`: footer "ที่มา / Source: …" for this scene. |
| `duration` | Seconds; overrides audio/estimate. |
| `visual.path` | Image (`jpg/png/webp`) or video (`mp4/mov/webm/mkv`). Omit for the branded gradient card. |
| `visual.type` | `image` / `video`; inferred from extension. |
| `visual.credit` | Bottom-right credit text. |
| `visual.ai_generated` | `true` appends the AI-illustration label. Required for any generated image. |

## Timing rules

- With audio: scene = audio length + 0.35 s; captions are spread over the spoken part in proportion to their length.
- Without audio: estimated from text (≈ 2.6 English words/s, ≈ 11 Thai characters/s), minimum 2 s.
- Captions break at sentence punctuation, then spaces; max ≈ 28 chars/line chunk vertical (34 for Thai), 42/50 landscape. Thai phrases longer than that stay whole, so keep Thai phrases short and space-separated.
