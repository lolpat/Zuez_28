#!/usr/bin/env python3
"""Render a short news video from a storyboard JSON with ffmpeg.

Standard library only. Requires ffmpeg + ffprobe built with libass.

    python3 render.py storyboard.json --out-dir out/
    python3 render.py --check [--font "Noto Sans Thai"]
    python3 render.py --example > storyboard.json

Outputs (in --out-dir): <slug>.mp4, <slug>.srt, <slug>.jpg (thumbnail),
<slug>.description.txt (caption + sources) and render.json (timings).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

FORMATS = {
    "vertical": (1080, 1920),
    "landscape": (1920, 1080),
    "square": (1080, 1080),
}
FPS = 30
SCENE_PAD = 0.35          # silence after each narrated scene, seconds
MIN_SCENE = 2.0
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}

EXAMPLE = {
    "title": "City council approves new bike lanes",
    "format": "vertical",
    "language": "en",
    "date": "2026-11-29",
    "brand": {"name": "ZUEZ NEWS", "color": "#E11D48"},
    "font": "DejaVu Sans",
    "music": {"path": None, "volume": 0.10},
    "scenes": [
        {
            "kind": "headline",
            "kicker": "CITY HALL",
            "headline": "BIKE LANES APPROVED",
            "narration": "The city council voted seven to two on Tuesday to build forty kilometres of protected bike lanes.",
            "audio": None,
            "visual": None,
        },
        {
            "kind": "body",
            "lower_third": "What changes",
            "narration": "Construction starts in March, beginning with the downtown corridor, according to the council's published plan.",
            "visual": {"path": None, "ai_generated": True},
        },
        {
            "kind": "outro",
            "headline": "Follow for updates",
            "narration": "We'll keep following this story.",
        },
    ],
    "sources": ["https://example.org/council-minutes"],
}


# --------------------------------------------------------------------------- utils

def die(msg: str, code: int = 1) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def run(cmd: list[str], quiet: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-15:])
        die(f"command failed ({cmd[0]}):\n{tail}")
    return proc


def probe_duration(path: Path) -> float:
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", str(path)]).stdout.strip()
    try:
        return float(out)
    except ValueError:
        die(f"could not read duration of {path}")
    return 0.0


def has_audio_stream(path: Path) -> bool:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a",
                          "-show_entries", "stream=index", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    return bool(out)


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text[:60] or "news-video"


def hex_to_ass(color: str, alpha: int = 0) -> str:
    """#RRGGBB -> &HAABBGGRR"""
    c = color.lstrip("#")
    if len(c) != 6:
        c = "E11D48"
    r, g, b = c[0:2], c[2:4], c[4:6]
    return f"&H{alpha:02X}{b}{g}{r}".upper()


def ass_time(t: float) -> str:
    t = max(0.0, t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t - h * 3600 - m * 60
    return f"{h}:{m:02d}:{s:05.2f}"


def srt_time(t: float) -> str:
    ms = int(round(max(0.0, t) * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def ass_escape(text: str) -> str:
    return (text.replace("\\", "\\\\").replace("{", "(").replace("}", ")")
            .replace("\n", "\\N"))


def is_spaceless_script(text: str) -> bool:
    """Thai, Lao, Khmer, Burmese, CJK: scripts that do not separate words with spaces."""
    for ch in text:
        cp = ord(ch)
        if (0x0E00 <= cp <= 0x0EFF or 0x1000 <= cp <= 0x109F or 0x1780 <= cp <= 0x17FF
                or 0x3040 <= cp <= 0x30FF or 0x4E00 <= cp <= 0x9FFF or 0xAC00 <= cp <= 0xD7AF):
            return True
    return False


def visible_len(text: str) -> int:
    # Thai combining marks (above/below vowels, tone marks) take no width.
    return sum(1 for ch in text if unicodedata.category(ch) not in ("Mn", "Me"))


def estimate_seconds(text: str) -> float:
    if not text.strip():
        return MIN_SCENE
    if is_spaceless_script(text):
        return max(MIN_SCENE, visible_len(text) / 11.0)   # ~11 Thai chars/s newsreader pace
    return max(MIN_SCENE, len(text.split()) / 2.6)        # ~155 wpm


def chunk_caption(text: str, max_len: int) -> list[str]:
    """Split narration into on-screen caption chunks.

    Breaks at sentence punctuation first, then at spaces. Thai puts spaces
    between phrases (not words), so breaking at spaces is safe; a phrase that
    is still too long is kept whole rather than cut mid-word.
    """
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    sentences = re.split(r"(?<=[.!?。！？])\s+", text)
    chunks: list[str] = []
    for sent in sentences:
        words = sent.split(" ")
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip()
            if cur and visible_len(cand) > max_len:
                chunks.append(cur)
                cur = w
            else:
                cur = cand
        if cur:
            chunks.append(cur)
    return chunks


def wrap_two_lines(text: str, max_len: int) -> str:
    """Balance a caption chunk over at most two lines (break only at spaces)."""
    if visible_len(text) <= max_len // 2 + 4 or " " not in text:
        return text
    words = text.split(" ")
    best, best_diff = text, 10 ** 9
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        diff = abs(visible_len(a) - visible_len(b))
        if diff < best_diff:
            best, best_diff = f"{a}\n{b}", diff
    return best


# --------------------------------------------------------------------------- checks

def font_available(family: str) -> bool:
    if not shutil.which("fc-list"):
        return True  # cannot verify; let libass fall back
    out = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout
    fams = {f.strip().lower() for line in out.splitlines() for f in line.split(",")}
    return family.lower() in fams


def thai_fonts() -> list[str]:
    if not shutil.which("fc-list"):
        return []
    out = subprocess.run(["fc-list", ":lang=th", "family"], capture_output=True, text=True).stdout
    return sorted({line.split(",")[0].strip() for line in out.splitlines() if line.strip()})


def check(font: str | None, fonts_dir: str | None) -> dict:
    report: dict = {"ffmpeg": bool(shutil.which("ffmpeg")), "ffprobe": bool(shutil.which("ffprobe"))}
    if report["ffmpeg"]:
        filters = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
        report["libass"] = bool(re.search(r"\sass\s", filters))
        report["zoompan"] = "zoompan" in filters
    report["thai_fonts"] = thai_fonts()
    if font:
        report["font"] = font
        report["font_found"] = font_available(font) or bool(fonts_dir)
    report["can_render"] = bool(report.get("ffmpeg") and report.get("ffprobe") and report.get("libass"))
    hints = []
    if not report["can_render"]:
        hints.append("Install ffmpeg with libass (apt install ffmpeg / brew install ffmpeg).")
    if not report["thai_fonts"]:
        hints.append("No Thai-capable font found. For Thai: apt install fonts-thai-tlwg (or Noto Sans Thai), "
                     "or pass fonts_dir pointing at a folder with NotoSansThai-*.ttf.")
    if font and not report.get("font_found"):
        hints.append(f"Font '{font}' not installed; libass will substitute a fallback.")
    report["hints"] = hints
    return report


# --------------------------------------------------------------------------- render

def resolve(base: Path, p: str | None) -> Path | None:
    if not p:
        return None
    path = Path(os.path.expanduser(p))
    if not path.is_absolute():
        path = (base / path).resolve()
    if not path.exists():
        die(f"file not found: {path}")
    return path


def plan_scenes(sb: dict, base: Path) -> list[dict]:
    scenes = sb.get("scenes") or []
    if not scenes:
        die("storyboard has no scenes")
    shared_vo = resolve(base, sb.get("voiceover"))
    plans = []
    for i, sc in enumerate(scenes):
        narration = (sc.get("narration") or "").strip()
        audio = resolve(base, sc.get("audio"))
        visual = sc.get("visual") or {}
        vpath = resolve(base, visual.get("path"))
        if audio and shared_vo:
            die("use either per-scene 'audio' or top-level 'voiceover', not both")
        explicit = bool(sc.get("duration"))
        if explicit:
            dur = float(sc["duration"])
        elif audio:
            dur = probe_duration(audio) + SCENE_PAD
        else:
            dur = estimate_seconds(narration) + SCENE_PAD
        plans.append({
            "index": i, "kind": sc.get("kind", "body"), "narration": narration,
            "captions": sc.get("captions"), "headline": sc.get("headline"), "kicker": sc.get("kicker"),
            "lower_third": sc.get("lower_third"), "audio": audio, "duration": max(MIN_SCENE, dur),
            "visual": vpath, "visual_kind": (visual.get("type") or
                                             ("video" if vpath and vpath.suffix.lower() in VIDEO_EXT else
                                              "image" if vpath else None)),
            "credit": visual.get("credit"), "ai_generated": bool(visual.get("ai_generated")),
            "explicit": explicit,
        })
    if shared_vo:
        # One voiceover for the whole video: split its length across scenes by narration size.
        total = probe_duration(shared_vo)
        flexible = [p for p in plans if not p["explicit"]]
        remaining = max(0.0, total - sum(p["duration"] for p in plans if p["explicit"]))
        wsum = sum(max(1, visible_len(p["narration"])) for p in flexible) or 1
        for p in flexible:
            p["duration"] = max(MIN_SCENE, remaining * max(1, visible_len(p["narration"])) / wsum)
        plans[-1]["duration"] += SCENE_PAD
    t = 0.0
    for p in plans:
        p["start"] = t
        t += p["duration"]
        p["end"] = t
    return plans


def make_card(w: int, h: int, color: str, out: Path) -> Path:
    """Branded fallback background: dark gradient with a soft accent glow (one still frame)."""
    c = color.lstrip("#") if len(color.lstrip("#")) == 6 else "E11D48"
    glow = "exp(-((X-W*0.8)^2+(Y-H*0.15)^2)/(W*W*0.18))"
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    vf = (f"geq=r='12+({r}-12)*0.35*{glow}':g='14+({g}-14)*0.35*{glow}':b='22+({b}-22)*0.35*{glow}'")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=black:s={w}x{h}",
         "-vf", vf, "-frames:v", "1", str(out)])
    return out


def render_background(p: dict, w: int, h: int, color: str, out: Path) -> None:
    d = p["duration"]
    frames = int(math.ceil(d * FPS))
    cover = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
    if p["visual_kind"] == "image":
        # Ken Burns: slow push-in (alternating direction per scene) on a 2x upscale for smooth motion.
        zin = p["index"] % 2 == 0
        z = "min(1+0.0009*on,1.12)" if zin else "max(1.12-0.0009*on,1.0)"
        vf = (f"scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={FPS},"
              f"format=yuv420p")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS),
               "-i", str(p["visual"]), "-vf", vf, "-frames:v", str(frames)]
    elif p["visual_kind"] == "video":
        vf = f"{cover},fps={FPS},format=yuv420p"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", str(p["visual"]),
               "-an", "-vf", vf, "-frames:v", str(frames)]
    else:
        die(f"scene {p['index']}: unknown visual type {p['visual_kind']!r}")
    cmd += ["-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", str(out)]
    run(cmd)


def build_audio(plans: list[dict], sb: dict, base: Path, work: Path) -> Path:
    total = plans[-1]["end"]
    out = work / "audio.m4a"
    shared_vo = resolve(base, sb.get("voiceover"))
    inputs: list[str] = []
    filters: list[str] = []
    labels: list[str] = []
    if shared_vo:
        inputs += ["-i", str(shared_vo)]
        filters.append(f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{total:.3f}[vo]")
        labels.append("[vo]")
        n = 1
    else:
        n = 0
        for p in plans:
            if p["audio"]:
                inputs += ["-i", str(p["audio"])]
                src = f"[{n}:a]"
                n += 1
            else:
                inputs += ["-f", "lavfi", "-t", f"{p['duration']:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
                src = f"[{n}:a]"
                n += 1
            lab = f"[s{p['index']}]"
            filters.append(f"{src}aresample=48000,aformat=channel_layouts=stereo,apad,"
                           f"atrim=0:{p['duration']:.3f},asetpts=PTS-STARTPTS{lab}")
            labels.append(lab)
        filters.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1[vo]")
    music = sb.get("music") or {}
    mpath = resolve(base, music.get("path"))
    if mpath:
        vol = float(music.get("volume", 0.10))
        inputs += ["-stream_loop", "-1", "-i", str(mpath)]
        filters.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},"
                       f"atrim=0:{total:.3f},afade=t=out:st={max(0, total-1.5):.3f}:d=1.5[bg]")
        # Duck the bed under the voice.
        filters.append("[vo]asplit=2[vo1][vo2]")
        filters.append("[bg][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck]")
        filters.append("[vo2][duck]amix=inputs=2:duration=first:normalize=0[mix]")
        last = "[mix]"
    else:
        last = "[vo]"
    filters.append(f"{last}loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[aout]", "-t", f"{total:.3f}", "-c:a", "aac", "-b:a", "192k", str(out)])
    return out


def caption_events(plans: list[dict], max_len: int) -> list[tuple[float, float, str]]:
    events = []
    for p in plans:
        chunks = p["captions"] or chunk_caption(p["narration"], max_len)
        if not chunks:
            continue
        speak = max(0.8, p["duration"] - (0 if p["explicit"] else SCENE_PAD))
        weights = [max(1, visible_len(c)) for c in chunks]
        wsum = sum(weights)
        t = p["start"]
        for c, wgt in zip(chunks, weights):
            d = speak * wgt / wsum
            events.append((t, t + d, wrap_two_lines(c, max_len)))
            t += d
    return events


def build_ass(plans, sb, w, h, events, out: Path) -> None:
    font = sb.get("font") or ("Noto Sans Thai" if sb.get("language") == "th" else "DejaVu Sans")
    brand = sb.get("brand") or {}
    accent = hex_to_ass(brand.get("color", "#E11D48"))
    white, black = "&H00FFFFFF", "&H00000000"
    shade = "&H60000000"
    s = h / 1920 if w < h else h / 1080           # scale factor relative to reference sizes
    vertical = w < h
    cap_size = int((64 if vertical else 54) * s)
    head_size = int((96 if vertical else 84) * s)
    lt_size = int((50 if vertical else 44) * s)
    small = int((30 if vertical else 28) * s)
    margin = int(70 * s)
    cap_margin_v = int((420 if vertical else 90) * s)

    styles = [
        # name, size, primary, outline col, back col, bold, border style, outline, shadow, align, mL, mR, mV
        ("Caption", cap_size, white, black, shade, 1, 1, max(2, int(5 * s)), 0, 2, margin, margin, cap_margin_v),
        ("Headline", head_size, white, black, shade, 1, 1, max(2, int(4 * s)), int(2 * s), 5, margin, margin, 0),
        ("Kicker", lt_size, white, accent, accent, 1, 3, int(14 * s), 0, 5, margin, margin, 0),
        ("LowerThird", lt_size, white, accent, accent, 1, 3, int(16 * s), 0, 7, margin, margin, 0),
        ("Bug", small, white, accent, accent, 1, 3, int(10 * s), 0, 7, margin, margin, int(80 * s)),
        ("Small", small, "&H30FFFFFF", black, shade, 0, 1, max(1, int(2 * s)), 0, 3, margin, margin, int(60 * s)),
    ]
    lines = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {w}", f"PlayResY: {h}",
             "WrapStyle: 2", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
             "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
             "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
             "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding"]
    for name, size, pc, oc, bc, bold, bs, ol, sh, al, ml, mr, mv in styles:
        lines.append(f"Style: {name},{font},{size},{pc},{pc},{oc},{bc},{-1 if bold else 0},0,0,0,100,100,0,0,"
                     f"{bs},{ol},{sh},{al},{ml},{mr},{mv},1")
    lines += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    total = plans[-1]["end"]

    def ev(layer, start, end, style, text, tags=""):
        lines.append(f"Dialogue: {layer},{ass_time(start)},{ass_time(end)},{style},,0,0,0,,{tags}{text}")

    # Persistent brand bug (top-left) + date (top-right).
    if brand.get("name"):
        ev(5, 0, total, "Bug", ass_escape(brand["name"]))
    if sb.get("date"):
        ev(5, 0, total, "Small", ass_escape(sb["date"]), f"{{\\an9\\pos({w - margin},{int(86 * s)})}}")

    for p in plans:
        st, en = p["start"], p["end"]
        fade = "{\\fad(180,120)}"
        if p["kind"] in ("headline", "outro") and p["headline"]:
            y = int(h * (0.40 if vertical else 0.42))
            if p["kicker"]:
                ev(4, st, en, "Kicker", ass_escape(" " + p["kicker"] + " "),
                   f"{fade}{{\\pos({w//2},{y - int(head_size * 1.4)})}}")
            ev(4, st, en, "Headline", ass_escape(wrap_two_lines(p["headline"], 18 if vertical else 30)),
               f"{fade}{{\\pos({w//2},{y})}}")
        elif p["headline"]:
            ev(4, st, en, "Headline", ass_escape(p["headline"]),
               f"{fade}{{\\an8\\pos({w//2},{int(h * 0.12)})}}")
        if p["lower_third"]:
            y = int(h * (0.62 if vertical else 0.70))
            ev(4, st, en, "LowerThird", ass_escape(" " + p["lower_third"] + " "),
               f"{{\\move({-w//3},{y},{margin},{y},0,260)\\fad(0,120)}}")
        credit = p["credit"]
        if p["ai_generated"]:
            credit = (credit + " · " if credit else "") + ("ภาพประกอบสร้างด้วย AI" if sb.get("language") == "th"
                                                          else "AI-generated illustration")
        if credit:
            ev(4, st, en, "Small", ass_escape(credit))

    for st, en, text in events:
        ev(6, st, en, "Caption", ass_escape(text), "{\\fad(60,60)}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_srt(events, out: Path) -> None:
    body = []
    for i, (st, en, text) in enumerate(events, 1):
        body.append(f"{i}\n{srt_time(st)} --> {srt_time(en)}\n{text}\n")
    out.write_text("\n".join(body), encoding="utf-8")


def ff_path(p: Path) -> str:
    """Escape a path for use inside an ffmpeg filter argument."""
    return str(p).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")


def render(sb_path: Path, out_dir: Path, keep_work: bool) -> dict:
    sb = json.loads(sb_path.read_text(encoding="utf-8"))
    base = sb_path.parent.resolve()
    fmt = sb.get("format", "vertical")
    if fmt not in FORMATS:
        die(f"format must be one of {sorted(FORMATS)}")
    w, h = FORMATS[fmt]
    rep = check(sb.get("font"), sb.get("fonts_dir"))
    if not rep["can_render"]:
        die("; ".join(rep["hints"]))
    if sb.get("language") == "th" and not rep["thai_fonts"] and not sb.get("fonts_dir"):
        print("warning: no Thai font installed; Thai text may render as boxes. " + rep["hints"][-1],
              file=sys.stderr)
    out_dir.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="newsvideo-", dir=out_dir))
    color = (sb.get("brand") or {}).get("color", "#E11D48")

    plans = plan_scenes(sb, base)
    card = None
    for p in plans:
        if not p["visual"]:
            card = card or make_card(w, h, color, work / "card.png")
            p["visual"], p["visual_kind"] = card, "image"
    segs = []
    for p in plans:
        seg = work / f"bg_{p['index']:02d}.mp4"
        render_background(p, w, h, color, seg)
        segs.append(seg)
    concat_list = work / "concat.txt"
    concat_list.write_text("".join(f"file '{s.name}'\n" for s in segs), encoding="utf-8")
    bg = work / "background.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat_list),
         "-c", "copy", str(bg)])

    audio = build_audio(plans, sb, base, work)
    max_len = 28 if fmt == "vertical" else 42
    if sb.get("language") == "th":
        max_len = 34 if fmt == "vertical" else 50
    events = caption_events(plans, max_len)
    ass = work / "overlay.ass"
    build_ass(plans, sb, w, h, events, ass)

    slug = sb.get("slug") or slugify(sb.get("title", "news-video"))
    mp4 = out_dir / f"{slug}.mp4"
    vf = f"subtitles=filename='{ff_path(ass)}'"
    if sb.get("fonts_dir"):
        vf += f":fontsdir='{ff_path(resolve(base, sb['fonts_dir']))}'"
    total = plans[-1]["end"]
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(bg), "-i", str(audio), "-vf", vf,
         "-map", "0:v", "-map", "1:a", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium",
         "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "copy",
         "-movflags", "+faststart", str(mp4)])

    srt = out_dir / f"{slug}.srt"
    write_srt(events, srt)
    thumb = out_dir / f"{slug}.jpg"
    tt = min(plans[0]["end"] - 0.2, 1.2)
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0, tt):.2f}", "-i", str(mp4),
         "-frames:v", "1", "-q:v", "2", str(thumb)])
    desc = out_dir / f"{slug}.description.txt"
    src_lines = "\n".join(f"- {s}" for s in sb.get("sources") or [])
    desc.write_text(
        f"{sb.get('title', '')}\n\n{sb.get('description', '')}\n\n"
        f"{'แหล่งที่มา' if sb.get('language') == 'th' else 'Sources'}:\n{src_lines}\n"
        + (f"\n{' '.join(sb['hashtags'])}\n" if sb.get("hashtags") else ""),
        encoding="utf-8")

    result = {
        "video": str(mp4), "captions_srt": str(srt), "thumbnail": str(thumb), "description": str(desc),
        "format": fmt, "resolution": f"{w}x{h}", "duration": round(total, 2),
        "has_audio": has_audio_stream(mp4),
        "scenes": [{"index": p["index"], "kind": p["kind"], "start": round(p["start"], 2),
                    "end": round(p["end"], 2), "visual": p["visual_kind"] or "card",
                    "audio": bool(p["audio"])} for p in plans],
        "work_dir": str(work) if keep_work else None,
    }
    (out_dir / "render.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    if not keep_work:
        shutil.rmtree(work, ignore_errors=True)
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("storyboard", nargs="?", type=Path)
    ap.add_argument("--out-dir", type=Path, default=Path("news-video-out"))
    ap.add_argument("--keep-work", action="store_true", help="keep intermediate segments and overlay.ass")
    ap.add_argument("--check", action="store_true", help="report ffmpeg/libass/font readiness as JSON")
    ap.add_argument("--font", help="font family to verify with --check")
    ap.add_argument("--example", action="store_true", help="print an example storyboard")
    a = ap.parse_args()
    if a.example:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
        return
    if a.check:
        print(json.dumps(check(a.font, None), ensure_ascii=False, indent=2))
        return
    if not a.storyboard:
        ap.error("storyboard path required (or --check / --example)")
    print(json.dumps(render(a.storyboard, a.out_dir, a.keep_work), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
