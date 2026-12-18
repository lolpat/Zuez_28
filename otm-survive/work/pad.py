"""Original soft pad bed for otm-survive / otm-survive-th, synthesised here (Higgsfield music was at its daily limit).
Sustained chords only: each note is two soft partials (fundamental + octave), slightly detuned, (no attack transient), chords crossfade over
4 s, a slow breathing swell, low-passed, gentle echo for space. No melody, no percussion, no bass, no high notes.
Usage: python3 work/pad.py <seconds> <out.wav>"""
import sys, numpy as np, soundfile as sf, subprocess, os, tempfile
dur, out = float(sys.argv[1]), sys.argv[2]
SR = 48000
n = int(dur * SR); t = np.arange(n) / SR
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
# A minor colour, low-mid register (MIDI 52-69 => 165-440 Hz): Am7, Fmaj7, Cadd9, G
CH = [[57, 60, 64, 67], [53, 57, 60, 64, 67], [55, 60, 64, 67, 62], [55, 59, 62, 67]]
SEG, XF = 10.0, 4.5
rng = np.random.default_rng(71)
L = np.zeros(n); R = np.zeros(n)
k = 0; start = -XF
while start < dur:
    ch = CH[k % len(CH)]
    a, b = max(0, start), min(dur, start + SEG + XF)
    i0, i1 = int(a * SR), int(b * SR)
    tt = t[i0:i1] - start
    env = np.ones_like(tt)
    up = tt < XF; env[up] = 0.5 - 0.5 * np.cos(np.pi * tt[up] / XF)
    dn = tt > SEG; env[dn] = 0.5 + 0.5 * np.cos(np.pi * (tt[dn] - SEG) / XF)
    for m in ch:
        f = hz(m)
        for side, buf in ((-1, L), (1, R)):
            v = np.zeros_like(tt)
            for h, amp in ((1, 1.0), (2, 0.22)):
                for det in (-5.0, 0.0, 5.0):            # cents
                    ph = rng.uniform(0, 2 * np.pi)
                    v += amp * np.sin(2 * np.pi * (f * h * 2 ** ((det + side * 1.0) / 1200)) * tt + ph)
            buf[i0:i1] += v * env / len(ch)
    k += 1; start += SEG
sw = 0.88 + 0.12 * np.sin(2 * np.pi * 0.05 * t - np.pi / 2)        # slow breathing swell
fade = np.minimum(1, np.minimum(t / 3.0, (dur - t) / 4.0))
x = np.stack([L * sw * fade, R * sw * fade], 1)
x /= np.abs(x).max() + 1e-9; x *= 0.5
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/raw.wav", x, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/raw.wav", "-af",
                    "lowpass=f=700,lowpass=f=700,lowpass=f=900,aecho=0.8:0.6:90|170:0.25|0.18,highpass=f=120,loudnorm=I=-20:TP=-3:LRA=7",
                    "-ar", "48000", out], check=True)
print("wrote", out)
