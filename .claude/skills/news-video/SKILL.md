---
name: news-video
description: Turn a news story (article URL, pasted text, a topic, or a video via /watch) into a short, sourced news video — vertical (TikTok/Reels/Shorts), landscape or square. Researches and verifies facts, writes a script with attribution, generates voiceover (ElevenLabs) and illustrative visuals (Higgsfield or user media), then renders an MP4 with headline cards, lower-thirds, burned-in captions, brand bug, music ducking and loudness normalisation using ffmpeg. Thai and English supported. Use when asked to make a news clip, news short, news recap video, or "ทำคลิปข่าว".
allowed-tools: Bash, Read, Write, Edit, AskUserQuestion, WebSearch, WebFetch
metadata:
  version: "0.1.0"
---

# /news-video

Build a short news video in five steps: **brief → facts → script → assets → render**. The bundled `scripts/render.py` (Python stdlib + ffmpeg with libass) does all compositing from one `storyboard.json`. Everything else is editorial work you do with your tools.

`SKILL_DIR` is the directory containing this file. Do the work in a run folder the user can open, e.g. `news-videos/<slug>/` in the working directory, with `assets/` inside it. Paths in the storyboard are relative to the storyboard file.

## 0. Preflight (once per session)

```bash
python3 "$SKILL_DIR/scripts/render.py" --check --font "Noto Sans Thai"
```

- `can_render: false` → ffmpeg/ffprobe/libass missing; install ffmpeg (`apt install ffmpeg`, `brew install ffmpeg`). Don't use sudo without asking.
- Thai videos need a font listed in `thai_fonts`. Prefer `Noto Sans Thai` or `Sarabun`/`Kanit`; `Loma` (fonts-thai-tlwg) is an acceptable fallback. Use the family name as `font`, or put `.ttf` files in a folder and set `fonts_dir`.

## 1. Brief

Get from the request, or ask in **one** AskUserQuestion only for what's missing and matters:

| Field | Default |
|---|---|
| Story source | required: URL, pasted text, topic, or a video (use the `watch` skill to get its transcript/frames) |
| Language | language of the request (Thai if the user writes Thai) |
| Format | `vertical` 1080×1920 |
| Length | 30–60 s (≈ 75–150 English words, ≈ 350–650 Thai characters of narration) |
| Brand | name + hex colour if the user has one; otherwise no brand bug |
| Voice | pick from `creative_list_voices` filtered by language — a clear, neutral news voice |

## 2. Facts (do not skip)

1. Read the primary source. For a topic, search for it and read 2+ independent, reputable reports. Prefer the original (court filing, official statement, study) over aggregators.
2. Write `facts.md` in the run folder: each claim you'll use, with its source URL, and the date of the event. Note anything that is disputed or still unconfirmed.
3. Rules:
   - Every number, name, quote and date in the script must appear in `facts.md`. Never invent quotes; paraphrase with attribution ("according to police…") unless you have the exact words from the source.
   - Unconfirmed claims are labelled as such ("reports say", "ยังไม่ได้รับการยืนยัน"). Developing stories get "as of <date/time>".
   - Neutral wording: no editorialising adjectives, no speculation about motives or guilt. Allegations stay allegations.
   - If sources conflict or the story can't be verified, tell the user before producing anything.

## 3. Script → storyboard

Structure for a 30–60 s short (5–8 scenes, 4–9 s each):

1. **Hook / headline** (`kind: headline`) — the single most important fact, in ≤ 2 s of reading. Headline text ≤ 6 words (≤ 25 Thai characters).
2. **Body** scenes (`kind: body`) — who/what/when/where, then why it matters, then what happens next. One idea per scene, one `lower_third` (2–4 words) per scene.
3. **Outro** (`kind: outro`) — what to watch for next, or "follow for updates". No calls-to-action that misstate facts.

Write narration for the ear: short sentences, numbers as they're spoken ("seven to two"), names with titles on first mention. For Thai, put a space between phrases (Thai doesn't space words) — captions break only at spaces, so phrases of ≤ 30 characters give clean caption lines.

Create `storyboard.json` (full schema: `references/storyboard.md`; starter: `python3 "$SKILL_DIR/scripts/render.py" --example`). Show the user the script (headline + narration per scene) and the facts list, and get a go-ahead **before** spending credits on voice or images.

## 4. Assets

### Voiceover (ElevenLabs connector)

One take per scene, so captions and cuts line up with speech:

1. `creative_list_voices` with `languages: ["th"]` or `["en"]` and `use_cases: ["informative_educational"]`; pick one, tell the user which.
2. `creative_create_flow` once, then `creative_generate_speech` per scene with that `flow_id`, `generations_count: 1`, the scene's narration as `prompt`, and `model_id: eleven_v4` (or `eleven_multilingual_v2` for Thai if v4 output sounds off). Price the batch first with `estimate_only: true` when there are many scenes.
3. Poll `creative_get_flow_run_status` (respect `poll_after_seconds`) until done; download each audio URL to `assets/vo_01.mp3`, … with `curl -L -o`. Never call generate again to "retry" — that charges again.
4. Set each scene's `audio` path. Scene length = audio length + 0.35 s automatically.

Alternatives: the user's own recording (one file → top-level `voiceover`, scenes split by narration length, less precise), or no audio (captions only; durations estimated from text).

Never clone or imitate a real person's voice (anchor, politician, source) for narration.

### Visuals

In order of preference:

1. **User-supplied** photos/clips, or media they have rights to. Put the credit in `visual.credit` ("Photo: Reuters").
2. **Public-domain / openly licensed** material (government releases, Wikimedia Commons with licence noted in `credit`).
3. **AI illustrations** (Higgsfield `generate_image`, aspect `9:16` for vertical / `16:9` landscape) for *conceptual* shots only — a city street with bike lanes, a generic courtroom, a chart-like abstract. Set `visual.ai_generated: true`; the renderer labels them "AI-generated illustration" / "ภาพประกอบสร้างด้วย AI".
   - Never generate realistic images of identifiable real people, real disasters, crimes, protests, or the specific event as if it were footage. No fake logos of real outlets.
   - Prompt for no text in the image (captions are added by the renderer).
4. **No visual** → the renderer makes a branded gradient card. Fine for headline and outro scenes.

Don't scrape and reuse news photos from articles unless the user confirms they have rights.

Short video clips (`.mp4/.mov/.webm`) loop to fill the scene and are muted; stills get a slow Ken Burns push.

## 5. Render

```bash
python3 "$SKILL_DIR/scripts/render.py" news-videos/<slug>/storyboard.json --out-dir news-videos/<slug>/out
```

Outputs: `<slug>.mp4` (H.264/AAC, 30 fps, −14 LUFS, faststart), `<slug>.srt` (for platform captions), `<slug>.jpg` thumbnail, `<slug>.description.txt` (title, description, sources, hashtags), `render.json` (scene timings). Use `--keep-work` to keep `overlay.ass` and intermediate segments for debugging.

### QA before handing over

Extract a frame from the middle of each scene (`ffmpeg -ss <t> -i out.mp4 -frames:v 1 f.png`, times from `render.json`) and look at them:

- Text legible, nothing clipped, Thai vowels/tone marks render (no boxes) — if boxes appear, fix `font`/`fonts_dir`.
- Captions match narration; headline and lower-thirds don't collide with the subject of the image.
- AI-label present on every AI visual; credits present on sourced media.
- Duration within the brief.

Then send the user the MP4 (and thumbnail), the description text, and the facts list with sources. Mention anything unverified. Don't post to any platform unless the user asks.

## Revisions

Edit `storyboard.json` and re-render; it takes seconds. Regenerate voice only for scenes whose narration changed.
