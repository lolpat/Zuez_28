"""usage: python3 scan_beeps.py <audio or video file>...
Lists short, single-tone notes that jump out (the "pip" / beep sound the user heard from piano or bell notes in a
background track). Run it on every music track before mixing: a background bed should report 0 events. (Speech also
triggers it, so don't run it on a voice mix.)"""
import subprocess, sys
import numpy as np

SR, N, H = 48000, 2048, 480
f = np.fft.rfftfreq(N, 1 / SR)
band = (f > 900) & (f < 9000)

for path in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    fr = (len(x) - N) // H
    w = np.hanning(N)
    X = np.empty((fr, band.sum()), dtype=np.float32)
    for k in range(0, fr, 2000):                      # in blocks, to keep memory small
        idx = np.arange(N)[None, :] + H * np.arange(k, min(fr, k + 2000))[:, None]
        X[k:k + idx.shape[0]] = np.abs(np.fft.rfft(x[idx] * w, axis=1))[:, band]
    e = 20 * np.log10(X.sum(1) + 1e-9)
    ton = X.max(1) / (X.mean(1) + 1e-12)              # how much one frequency stands out (a beep is one tone)
    jump = e - np.concatenate([np.full(10, e[0]), e[:-10]])
    cand = np.where((ton > 25) & (jump > 12) & (e > np.percentile(e, 60)))[0]
    ev, last = [], -99
    for i in cand:
        if i - last > 20:
            ev.append(i)
        last = i
    print(f"{path}: {len(ev)} beep-like notes")
    for i in ev[:20]:
        print(f"  {i * H / SR:7.2f} s  {f[band][X[i].argmax()]:5.0f} Hz")
