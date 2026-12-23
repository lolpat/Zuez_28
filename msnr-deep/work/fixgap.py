"""Repairs stretches where whisper dropped speech during align.py: one token gets a very long span and the tokens
after it are squashed together. Those tokens are re-timed from the voice's own pauses (ffmpeg silencedetect):
the speech in the window is cut into the same number of pieces, by each token's share of the characters,
snapping each boundary to the nearest pause. Usage: python3 fixgap.py <episode dir> [min_gap_seconds]"""
import json, os, re, subprocess, sys

D = os.path.abspath(sys.argv[1])
SPAN = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 and sys.argv[2] == "span" else None
MIN = float(sys.argv[2]) if len(sys.argv) > 2 and not SPAN else 3.5
wp = f"{D}/work/words.json"; W = json.load(open(wp)); voice = f"{D}/work/voice.mp3"


def silences(a, b):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", voice, "-af",
                          "silencedetect=noise=-35dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = [float(x) + a for x in re.findall(r"silence_start: ([\d.]+)", out)]
    e = [float(x) + a for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return [((s[i] + e[i]) / 2, e[i] - s[i]) for i in range(min(len(s), len(e)))]   # (centre, length)


_model = None
DIG = {"0": "ศูนย์", "1": "หนึ่ง", "2": "สอง", "3": "สาม", "4": "สี่", "5": "ห้า", "6": "หก", "7": "เจ็ด", "8": "แปด", "9": "เก้า"}
norm = lambda t: [DIG.get(ch, ch) for ch in re.sub(r"[^\w]", "", t.lower())]


def heard(a, b, pauses):
    """Transcribe each pause-to-pause piece of [a, b] separately (whisper drops long stretches but hears short
    pieces) and return the heard characters, each with a time spread over its piece."""
    global _model
    import numpy as np
    from faster_whisper import WhisperModel
    _model = _model or WhisperModel("small", device="cpu", compute_type="int8")
    pts = [a] + [p[0] for p in pauses] + [b]; chars, times = [], []
    for x, y in zip(pts, pts[1:]):
        if y - x < 0.25: continue
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{x:.3f}", "-to", f"{y:.3f}", "-i", voice, "-f", "f32le",
                              "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        pad = np.zeros(8000, np.float32)
        segs, _ = _model.transcribe(np.concatenate([pad, np.frombuffer(raw, np.float32), pad]), language=LANG,
                                    beam_size=5, condition_on_previous_text=False)
        c = [ch for sg in segs for ch in "".join(norm(sg.text))]
        for q, ch in enumerate(c):
            chars.append(ch); times.append(x + (y - x) * q / max(1, len(c)))
    return chars, times


LANG = "th" if D.rstrip("/").endswith("-th") else "en"
fixed = 0
i = 0
while i < len(W) - 1:
    if SPAN:                                       # forced: re-time tokens SPAN[0]..SPAN[1] (fixgap.py dir span i k)
        if i: break
        i, k = SPAN; i += 1
    elif W[i + 1]["start"] - W[i]["start"] <= MIN:
        i += 1; continue
    # stuck token i. The squashed run after it: token i+1, then every token that is very short or starts
    # within 0.25 s of the one before. Squashed tokens just before i are pulled in the same way.
    if not SPAN:
      sq = lambda t, prev: (t["end"] - t["start"] < 0.35) or (t["start"] - prev["start"] < 0.25)
      k = i + 1
      while k + 1 < len(W) and sq(W[k + 1], W[k]):
          k += 1
      while i > 0 and W[i]["start"] - W[i - 1]["start"] < 0.25 and len(W[i - 1]["text"]) > 3:
          i -= 1
    if i > 0: i -= 1                               # start one token earlier: its timing may be off too
    a, b = W[i]["start"], (W[k + 1]["start"] - 0.05 if SPAN and k + 1 < len(W) else max(W[k]["end"], W[k]["start"] + 0.6))
    toks = W[i:k + 1]
    n = len(toks)
    chars = [max(1, len(re.sub(r"\s", "", t["text"]))) for t in toks]
    pauses = [p for p in silences(a, b) if a + 0.2 < p[0] < b - 0.2]
    # choose which pauses are boundaries (dynamic programming): each group of tokens between two chosen points
    # should last about (its characters x the average rate); skipping a pause costs a little, more for long ones.
    # Tokens that share one stretch between pauses are split by character share.
    P = [a] + [p[0] for p in pauses] + [b]; L = [0] + [p[1] for p in pauses] + [0]
    rate = (b - a) / sum(chars); INF = 1e18; m = len(P)
    dp = [[INF] * m for _ in range(n + 1)]; bk = [[None] * m for _ in range(n + 1)]; dp[0][0] = 0
    for j in range(1, n + 1):
        for q in range(1, m):
            for j0 in range(j):
                cs = sum(chars[j0:j]); exp = rate * cs
                for p0 in range(q):
                    if dp[j0][p0] >= INF: continue
                    c = dp[j0][p0] + (P[q] - P[p0] - exp) ** 2 + 2.0 * sum(L[p0 + 1:q]) + 0.3 * (j - j0 - 1)
                    if c < dp[j][q]: dp[j][q] = c; bk[j][q] = (j0, p0)
    bounds = [None] * (n + 1); j, q = n, m - 1; bounds[n] = b
    while j > 0:
        j0, p0 = bk[j][q]
        cs = sum(chars[j0:j]); acc = 0
        for x in range(j0, j):                     # split a shared stretch by character share
            bounds[x] = P[p0] + (P[q] - P[p0]) * acc / cs; acc += chars[x]
        j, q = j0, p0
    # better: what whisper hears in each short piece, matched to the script's characters
    import difflib
    hc, ht = heard(a, b, [p for p in silences(a, b) if a + 0.2 < p[0] < b - 0.2])
    sc, si = [], []
    for j, t in enumerate(toks):
        for ch in "".join(norm(t["text"])): sc.append(ch); si.append(j)
    sm = difflib.SequenceMatcher(None, sc, hc, autojunk=False)
    first = {}
    for blk in sm.get_matching_blocks():
        for o in range(blk.size):
            first.setdefault(si[blk.a + o], ht[blk.b + o])
    ratio = sum(bk_.size for bk_ in sm.get_matching_blocks()) / max(1, len(sc))
    if ratio > 0.5 and 0 in first or ratio > 0.5:
        known = sorted(first.items())
        for j in range(1, n):                      # tokens with no match: between their neighbours, by characters
            if j not in first:
                lo = max((x for x in known if x[0] < j), default=(0, a)); hi = min((x for x in known if x[0] > j), default=(n, b))
                first[j] = lo[1] + (hi[1] - lo[1]) * sum(chars[lo[0]:j]) / max(1, sum(chars[lo[0]:hi[0]]))
        first[0] = a if 0 not in first else first[0]
        nb = [first[j] for j in range(n)] + [b]
        for j in range(1, n + 1): nb[j] = max(nb[j], nb[j - 1] + 0.15)
        bounds = nb; how = f"heard {ratio:.0%}"
    else:
        how = "pause fit"
    for j, t in enumerate(toks):
        t["start"] = round(bounds[j] + (0.05 if j else 0), 3); t["end"] = round(bounds[j + 1] - 0.05, 3)
    print(f"[{how}] re-timed tokens {i}-{k} over {a:.1f}-{b:.1f} s with {len(pauses)} pauses:",
          " | ".join(f"{t['start']:.1f} {t['text']}" for t in toks))
    fixed += 1
    i = k + 1

json.dump(W, open(wp, "w"), ensure_ascii=False)
print("fixed", fixed, "stretch(es)")
