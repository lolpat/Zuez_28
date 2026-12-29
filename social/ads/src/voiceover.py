"""Cut the ElevenLabs voiceover into lines and place each line on its beat,
then mux it onto the rendered video.

Run from the repo root after render.js:
    python3 social/ads/src/voiceover.py th 25
    -> social/ads/out/otm-promo-25s-th-vo.mp4  (the silent cut stays as is)

Source takes: social/ads/audio/vo-{th,en}-raw.mp3 (one take each, eleven_v4;
TH voice "Pro Chaiz", EN voice "Everett"). Cut points come from the word
timestamps ElevenLabs returned. Times in seconds.
"""
import subprocess
import sys

# (src_start, src_end, place_at, tempo)
SEGMENTS = {
    ("th", 25): [
        (0.00, 1.56, 0.15, 1.0),    # เทรดมาทั้งเดือน...
        (1.58, 3.18, 2.05, 1.0),    # รู้ไหมว่าพลาดตรงไหน?
        (3.41, 4.70, 3.95, 1.0),    # Order The Market.
        (4.75, 7.06, 5.80, 1.0),    # ทุกเทรด อยู่ในปฏิทินเดียว
        (7.06, 9.16, 9.20, 1.0),    # จดไว้ว่าเข้าเพราะอะไร
        (9.16, 11.59, 12.60, 1.0),  # ผลห้องสัญญาณ เปิดให้ดูทุกเดือน
        (11.58, 13.14, 15.60, 1.0), # แข่งกันบน Leaderboard
        (13.14, 15.19, 18.55, 1.0), # ซิงก์จาก MT5 อัตโนมัติ
        (15.19, 19.41, 20.90, 1.06),# orderthemarket.com ใช้ฟรี สำหรับสมาชิก IB ของเรา
    ],
    ("en", 25): [
        (0.00, 1.78, 0.15, 1.0),    # Traded all month...
        (1.78, 3.20, 2.05, 1.0),    # do you know where it went wrong?
        (3.58, 4.62, 3.95, 1.0),    # Order The Market.
        (4.90, 7.40, 5.80, 1.0),    # Every trade, in one calendar.
        (7.40, 9.42, 9.20, 1.0),    # Write down why you entered.
        (9.44, 12.12, 12.60, 1.0),  # Signal rooms, every month shown.
        (12.12, 13.72, 15.60, 1.0), # Climb the leaderboard.
        (13.72, 15.98, 18.55, 1.0), # Auto-sync from MT5.
        (15.98, 20.04, 20.90, 1.0), # orderthemarket.com. Free for traders under our IB.
    ],
}

lang, cut = sys.argv[1], int(sys.argv[2])
segs = SEGMENTS[(lang, cut)]
src = f"social/ads/audio/vo-{lang}-raw.mp3"
video = f"social/ads/out/otm-promo-{cut}s-{lang}.mp4"
track = f"social/ads/audio/vo-{lang}-{cut}s.wav"
out = f"social/ads/out/otm-promo-{cut}s-{lang}-vo.mp4"

parts, labels = [], []
for i, (a, b, at, tempo) in enumerate(segs):
    d = (b - a) / tempo
    f = f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS"
    if tempo != 1.0:
        f += f",atempo={tempo}"
    f += f",afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.06):.3f}:d=0.06,adelay={int(at * 1000)}:all=1[s{i}]"
    parts.append(f)
    labels.append(f"[s{i}]")
    assert at + d <= cut + 0.01, f"segment {i} runs past the end ({at + d:.2f}s)"
graph = ";".join(parts) + ";" + "".join(labels) + \
    f"amix=inputs={len(segs)}:normalize=0,apad,atrim=0:{cut},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[vo]"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-filter_complex", graph, "-map", "[vo]",
                "-ac", "2", "-ar", "48000", track], check=True)
if "--track-only" in sys.argv:
    sys.exit(print("wrote", track))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", track, "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(cut), "-movflags", "+faststart", out], check=True)
print("wrote", out)
