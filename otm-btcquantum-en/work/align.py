"""Align the script's tokens (work/script.txt, one token per line) to work/voice.mp3 with faster-whisper (small.en,
word timestamps) and a character-level difflib match on letters and digits. Writes work/words.json
([{text, start, end}] per token). Token indices match the Thai version's, so the scene layout keys off the same indices."""
import difflib, json, os, re, subprocess, numpy as np
from faster_whisper import WhisperModel
os.chdir(os.path.dirname(os.path.abspath(__file__)))
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice.mp3", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, np.float32)
segs, _ = WhisperModel("small.en", compute_type="int8").transcribe(audio, language="en", word_timestamps=True)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
hc, ht, words = [], [], []
for s in segs:
    for w in s.words:
        words.append(w.word); t = norm(w.word)
        for k, ch in enumerate(t):
            hc.append(ch); ht.append(w.start + (w.end - w.start) * (k + 0.5) / max(1, len(t)))
heard = "".join(hc); print("heard:", "".join(words))
toks = [l.strip() for l in open("script.txt").read().splitlines() if l.strip()]
sc, owner = [], []
for i, t in enumerate(toks):
    for ch in norm(t): sc.append(ch); owner.append(i)
script = "".join(sc)
sm = difflib.SequenceMatcher(None, script, heard, autojunk=False)
tmap = {}
for a, b, n in sm.get_matching_blocks():
    for k in range(n): tmap[a + k] = ht[b + k]
print("matched %.0f%% of script chars" % (100 * len(tmap) / len(script)))
out = []
for i, t in enumerate(toks):
    idx = [k for k, o in enumerate(owner) if o == i and k in tmap]
    out.append(dict(text=t, start=round(tmap[idx[0]], 2) if idx else None, end=round(tmap[idx[-1]], 2) if idx else None))
for i, w in enumerate(out):
    if w["start"] is None:
        p = next((out[j]["end"] for j in range(i - 1, -1, -1) if out[j]["end"] is not None), 0)
        nx = next((out[j]["start"] for j in range(i + 1, len(out)) if out[j]["start"] is not None), p + 0.6)
        w["start"], w["end"] = p, p
        w["gap_next"] = nx
for w in out:  # unmatched tokens (e.g. "Two:" heard as "2") fill the pause before the next token
    if "gap_next" in w:
        nx = w.pop("gap_next")
        if nx - w["start"] > 0.3:
            w["start"], w["end"] = round(w["start"] + 0.05, 2), round(nx - 0.05, 2)
for i in range(len(out) - 1):
    out[i + 1]["start"] = max(out[i + 1]["start"], out[i]["start"])
json.dump(out, open("words.json", "w"), ensure_ascii=False, indent=0)
for i, w in enumerate(out): print(i, w["start"], w["end"], w["text"])
