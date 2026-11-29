#!/bin/bash
# usage: align.sh <project dir>...   (needs work/script.txt with [key] marks and work/voice.mp3)
# Aligns with faster-whisper (work/align.py), falls back to the pause-based aligner if marks come out broken, then
# snaps every mark to the nearest real pause (within 0.4 s). Prints the mark times and the shortest gaps to check.
for d in "$@"; do
  L=en; case $d in *-th) L=th;; esac
  (cd "$d" && python3 work/align.py $L > work/align.log 2>&1)
  (cd "$d" && python3 - <<'PY'
import json, re, subprocess, os, shutil
w = json.load(open('work/words.json')); m = json.load(open('work/marks.json'))
ts = [w[i]['start'] for i in m.values()]
if not (ts == sorted(ts) and min(b - a for a, b in zip(ts, ts[1:])) > 0.25):
    shutil.copy('work/words.json', 'work/words.whisper.json')
    subprocess.run(['python3', 'work/snapalign.py', '.'], capture_output=True)
    w = json.load(open('work/words.json')); m = json.load(open('work/marks.json')); print('  (fell back to snapalign)')
o = subprocess.run(['ffmpeg', '-nostats', '-i', 'work/voice.mp3', '-af', 'silencedetect=n=-40dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
ends = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', o)]
first = min(m, key=lambda k: m[k])
for k, i in m.items():
    t = w[i]['start']; c = [e for e in ends if t - 0.4 <= e <= t + 0.4]
    if c and k != first: w[i]['start'] = round(min(c, key=lambda e: abs(e - t)), 2)
json.dump(w, open('work/words.json', 'w'))
ts = [w[i]['start'] for i in m.values()]
print(os.path.basename(os.getcwd()), 'matched', open('work/align.log').read().split('matched')[-1][:5].strip(), 'monotonic', ts == sorted(ts))
print('  ' + ' '.join('%s=%.1f' % (k, w[i]['start']) for k, i in m.items()))
PY
  ); rm -f "$d/work/align.log"
done
