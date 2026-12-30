"""Voiceover for the long promo cut: one continuous read with the pauses closed up,
plus the synthesized sound effects, muxed onto the rendered video.

Run from the repo root:
    python3 social/ads/src/voiceover.py th --timeline   # 1. time the picture to the voice (edits promo.html)
    node social/ads/src/render.js th 25                  # 2. render the picture
    python3 social/ads/src/sfx.py th                     # 3. sound effects on the picture's beats
    python3 social/ads/src/voiceover.py th               # 4. mix voice + sfx and mux -> out/otm-promo-<N>s-th-vo.mp4

Source takes: social/ads/audio/vo-{th,en}-raw.mp3 (one take each, eleven_v4;
TH voice "Patinya", EN voice "Quentin": the OTM house voices).
Every silence in the take longer than GAP is shortened to GAP, so the read runs without breaks.
"""
import json
import re
import subprocess
import sys

START = 0.30      # voice begins here (s)
GAP = 0.25        # longest pause kept between words (s): a breath, never a stop
END_CARD = 1.0    # end card holds this long after the last word (s)
LEAD = 0.30       # a scene starts this long before its line
LOGO_BEAT = 1.3   # the logo holds this long, then the journal comes in under the rest of its line
SFX_GAIN = 0.55
NEWS_MIN = 5.5    # the News Direction page scrolls through here, between the signal-room and leaderboard lines
# where each scene's line starts in the raw take (ElevenLabs word timestamps / sentence gaps)
LINES = {
    "th": [("hook2", 1.41), ("logo", 3.46), ("journal", 5.85), ("popup", 10.87), ("rooms", 14.65),
           ("podium", 17.27), ("mt5", 19.95), ("cta", 23.58)],
    "en": [("hook2", 1.76), ("logo", 3.52), ("journal", 5.60), ("popup", 10.16), ("rooms", 13.52),
           ("podium", 16.48), ("mt5", 18.72), ("cta", 22.16)],
}

lang = sys.argv[1]
src = f"social/ads/audio/vo-{lang}-raw.mp3"
news_src = f"social/ads/audio/vo-{lang}-news-raw.mp3"   # its own take: "News Direction ... four of four"
HTML = "social/ads/src/promo.html"


def keep_intervals(src=src):
    """Parts of the take to keep: speech, with each silence trimmed down to GAP."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=n=-45dB:d=0.18", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).groups()
    total = int(h) * 3600 + int(m) * 60 + float(s)
    sil = list(zip(map(float, re.findall(r"silence_start: ([\d.]+)", log)),
                   map(float, re.findall(r"silence_end: ([\d.]+)", log))))
    keep, pos = [], 0.0
    for a, b in sil:
        if a <= 0.05:                      # leading silence: drop it
            pos = b - 0.02
            continue
        keep.append((pos, a + GAP / 2))
        pos = b - GAP / 2
    keep.append((pos, total))
    return keep


def tmap(t, keep):
    """Raw-take time -> time in the tightened read."""
    out = 0.0
    for a, b in keep:
        if t <= a:
            return out
        if t <= b:
            return out + t - a
        out += b - a
    return out


keep = keep_intervals()
pod = dict(LINES[lang])["podium"]
cut_at = next(i for i, (a, b) in enumerate(keep) if b > pod)   # the news pause goes in before this piece of the take
keep_raw_start = keep[cut_at][0]
voice_len = sum(b - a for a, b in keep)
nkeep = keep_intervals(news_src)
news_len = sum(b - a for a, b in nkeep)
NEWS = round(max(NEWS_MIN, news_len + 2 * GAP + 0.3), 2)   # a breath before the line, a little air after it
dur = round(START + voice_len + NEWS + END_CARD)


def vt(t):
    """Raw-take time -> time in the finished track (the news pause included)."""
    return START + tmap(t, keep) + (NEWS if t >= keep_raw_start else 0)

if "--timeline" in sys.argv:
    pts = [("hook1", 0.0)] + [(n, round(max(0.0, vt(w) - LEAD), 2)) for n, w in LINES[lang]]
    pi = [n for n, _ in pts].index("podium")
    pts.insert(pi, ("news", round(START + tmap(keep_raw_start, keep) - .1, 2)))
    li = [n for n, _ in pts].index("logo")
    pts[li + 1] = (pts[li + 1][0], min(pts[li + 1][1], round(pts[li][1] + LOGO_BEAT, 2)))
    tl = [[n, a, pts[i + 1][1] if i + 1 < len(pts) else dur] for i, (n, a) in enumerate(pts)]
    html = open(HTML, encoding="utf-8").read()
    allt = json.loads(re.search(r"const TL25 = (\{.*?\});", html).group(1))
    allt[lang] = tl
    html = re.sub(r"const TL25 = \{.*?\};", "const TL25 = " + json.dumps(allt, separators=(",", ":")) + ";", html)
    open(HTML, "w", encoding="utf-8").write(html)
    sys.exit(print(f"{lang}: voice {voice_len:.2f}s + news {NEWS}s, video {dur}s\n", tl))

sfx = f"social/ads/audio/sfx-{lang}-{dur}s.wav"
video = f"social/ads/out/otm-promo-{dur}s-{lang}.mp4"
track = f"social/ads/audio/vo-{lang}-{dur}s.wav"
out = f"social/ads/out/otm-promo-{dur}s-{lang}-vo.mp4"

parts = [f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,"
         f"afade=t=out:st={b - a - 0.008:.3f}:d=0.008,aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=mono[k{i}]"
         for i, (a, b) in enumerate(keep)]
fmt = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=mono"
parts += [f"[2:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={b - a - 0.008:.3f}:d=0.008,{fmt}[n{i}]"
          for i, (a, b) in enumerate(nkeep)]
parts.append(f"aevalsrc=0:d={GAP}:s=44100,{fmt}[pre]")
parts.append(f"aevalsrc=0:d={NEWS - GAP - news_len:.3f}:s=44100,{fmt}[post]")
order = [f"[k{i}]" for i in range(len(keep))]
order[cut_at:cut_at] = ["[pre]"] + [f"[n{i}]" for i in range(len(nkeep))] + ["[post]"]
graph = ";".join(parts) + ";" + "".join(order) + \
    f"concat=n={len(order)}:v=0:a=1,adelay={int(START * 1000)}:all=1," \
    "deesser=i=0.4,acompressor=threshold=0.125:ratio=2.5:attack=10:release=150:makeup=1.5," \
    "aresample=48000,aformat=channel_layouts=stereo[v];" \
    f"[1:a]volume={SFX_GAIN},aformat=channel_layouts=stereo[fx];" \
    f"[v][fx]amix=inputs=2:normalize=0:duration=longest,apad,atrim=0:{dur}," \
    "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.84:level=false," \
    f"afade=t=out:st={dur - 0.6}:d=0.6[mix]"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", sfx, "-i", news_src, "-filter_complex", graph,
                "-map", "[mix]", "-ac", "2", "-ar", "48000", track], check=True)
if "--track-only" in sys.argv:
    sys.exit(print("wrote", track))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", track, "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(dur), "-movflags", "+faststart", out], check=True)
print("wrote", out)
