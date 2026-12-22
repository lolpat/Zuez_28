"""Original slowed + reverb dark-phonk style bed made for OTM (genre study only; no sample, song or melody from anyone).
Everything is synthesised here with numpy:
  - 808: sine with a short pitch drop and a long decay, soft-clipped,
  - kick (short sine thump), clap (filtered noise burst), soft hi-hats (high-passed noise ticks),
  - cowbell: two detuned square-ish partials (ratio 1.48) with a fast decay, playing our own 2-bar motif,
  - a dark minor pad underneath,
then a "slowed + reverb" wash (low-pass + long multi-tap echo).
Usage: python3 work/phonk.py <seconds> <out.wav> [bpm]"""
import sys, numpy as np, soundfile as sf, subprocess, tempfile
dur, out = float(sys.argv[1]), sys.argv[2]
BPM = float(sys.argv[3]) if len(sys.argv) > 3 else 72.0
SR = 48000; n = int(dur * SR); t = np.arange(n) / SR
rng = np.random.default_rng(23)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
beat = 60.0 / BPM; bar = 4 * beat
L = np.zeros(n); R = np.zeros(n)

def place(sig, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= n: return
    s = sig[: n - i] * gain
    L[i:i + len(s)] += s * (1 - max(0, pan)); R[i:i + len(s)] += s * (1 + min(0, pan))

def e808(m, length):
    tt = np.arange(int(length * SR)) / SR
    f = hz(m) * (1 + 1.0 * np.exp(-tt / 0.03))                 # quick pitch drop
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.exp(-tt / (length * 0.45)) * np.minimum(1, tt / 0.004)
    return np.tanh(4.0 * np.sin(ph) * env) * 0.75

def kick():
    tt = np.arange(int(0.25 * SR)) / SR
    f = 50 * (1 + 2.5 * np.exp(-tt / 0.02))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.07)

def noise_burst(length, lo, hi, decay):
    k = int(length * SR); z = rng.standard_normal(k); Z = np.fft.rfft(z); f = np.fft.rfftfreq(k, 1 / SR)
    Z[(f < lo) | (f > hi)] = 0; z = np.fft.irfft(Z, k); z /= np.abs(z).max() + 1e-9
    tt = np.arange(k) / SR
    return z * np.exp(-tt / decay) * np.minimum(1, tt / 0.002)

def clap():
    c = np.zeros(int(0.35 * SR))
    for d in (0.0, 0.012, 0.024):                               # three quick hits = clap
        b = noise_burst(0.3, 900, 4500, 0.05); i = int(d * SR); c[i:i + len(b)] += b[: len(c) - i] * 0.6
    return c

def hat(): return noise_burst(0.06, 7000, 14000, 0.012)

def cowbell(m, length=0.5):
    tt = np.arange(int(length * SR)) / SR; f = hz(m)
    sq = lambda fr: np.tanh(3 * np.sin(2 * np.pi * fr * tt))   # soft square
    v = sq(f) + 0.7 * sq(f * 1.48)
    return v * np.exp(-tt / 0.16) * np.minimum(1, tt / 0.003) * 0.5

# key: E minor. Bars cycle Em - C - Am - B(m) via the 808 roots
ROOTS = [28, 24, 33, 35]                                       # E1, C1, A1, B1
CHORDS = [[52, 55, 59, 64], [48, 52, 55, 60], [45, 52, 57, 60], [47, 54, 59, 62]]
# our own cowbell motif (2 bars, 16 eighth-note slots; None = rest), E minor pentatonic, low register (E4-B4)
MOTIF = [64, None, 67, 64, None, 71, 69, None, 67, None, 64, 62, None, 64, None, None,
         64, None, 67, 69, None, 71, None, 74, 71, None, 69, 67, None, 64, None, None]

nbars = int(dur / bar) + 1
groove_from, groove_to = 2, int((dur - 6) / bar)               # 2 bars intro (pad + bell), groove, then pad outro
for b in range(nbars):
    t0 = b * bar
    if t0 >= dur: break
    root = ROOTS[b % 4]; ch = CHORDS[b % 4]
    # pad (always), soft and dark
    k = int(min(bar + 1.0, dur - t0) * SR); tt = np.arange(k) / SR
    env = np.minimum(1, tt / 0.8) * np.minimum(1, np.maximum(0, (bar + 1.0 - tt)) / 1.0)
    pad = sum(np.sin(2 * np.pi * hz(m) * tt + rng.uniform(0, 6.28)) + 0.2 * np.sin(4 * np.pi * hz(m) * tt) for m in ch) / len(ch)
    place(pad * env * 0.22, t0)
    # cowbell motif
    for s in range(8):
        m = MOTIF[(b % 2) * 16 + 2 * s] if (b % 2) * 16 + 2 * s < 32 else None
        if m is not None and b < groove_to + 1:
            place(cowbell(m), t0 + s * beat / 2, 0.55, pan=0.25 if s % 2 else -0.25)
        m2 = MOTIF[(b % 2) * 16 + 2 * s + 1]
        if m2 is not None and b < groove_to + 1:
            place(cowbell(m2), t0 + s * beat / 2 + beat / 4, 0.45)
    if groove_from <= b < groove_to:
        place(e808(root, beat * 2.6), t0, 0.85)                  # 808 on 1 and on the "and" of 3
        place(e808(root if b % 2 == 0 else root + 3, beat * 1.4), t0 + 2.5 * beat, 0.7)
        place(kick(), t0, 0.6); place(kick(), t0 + 2.5 * beat, 0.45)
        place(clap(), t0 + 1 * beat, 0.32); place(clap(), t0 + 3 * beat, 0.32)
        for h in range(8):                                     # soft eighth-note hats, a triplet roll at the bar end
            place(hat(), t0 + h * beat / 2, 0.10 if h % 2 else 0.14, pan=0.3)
        if b % 4 == 3:
            for r in range(3): place(hat(), t0 + 3.5 * beat + r * beat / 6, 0.09, pan=0.3)

fade = np.minimum(1, np.minimum(t / 2.0, (dur - t) / 4.0))
x = np.stack([L * fade, R * fade], 1); x /= np.abs(x).max() + 1e-9; x *= 0.5
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/raw.wav", x, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/raw.wav", "-af",
                    "lowpass=f=5500,aecho=0.8:0.6:140|290|430:0.35|0.25|0.15,highpass=f=28,"
                    "loudnorm=I=-18:TP=-2:LRA=9", "-ar", "48000", out], check=True)
print("wrote", out, f"{BPM:.0f} BPM")
