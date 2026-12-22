"""Original dark cinematic drone bed made for OTM (style study of short money/mindset explainers: a low sustained
bass drone, a dark minor pad, faint airy noise on top, no beat, no melody, slow build to the middle).
Everything is synthesised here: sine partials with no attack, filtered noise for air. Nothing sampled.
Usage: python3 work/drone.py <seconds> <out.wav> <preset>"""
import sys, numpy as np, soundfile as sf, subprocess, tempfile
dur, out, PRE = float(sys.argv[1]), sys.argv[2], sys.argv[3]
SR = 48000; n = int(dur * SR); t = np.arange(n) / SR
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
# preset: bass pedal (MIDI), chord list (MIDI, low-mid register), chord seconds, crossfade, seed
PRESETS = {
    "solve": (38, [[50, 57, 62, 65, 69], [46, 53, 58, 62, 65], [43, 55, 58, 62, 67], [45, 52, 57, 60, 64]], 12.0, 6.0, 7),  # D pedal: Dm9, Bb, Gm/D, Am
}
BASS, CH, SEG, XF, SEED = PRESETS[PRE]
rng = np.random.default_rng(SEED)
def tone(f, tt, parts=((1, 1.0), (2, 0.18)), dets=(-4.0, 0.0, 4.0), side=0):
    v = np.zeros_like(tt)
    for h, a in parts:
        for d in dets:
            v += a * np.sin(2 * np.pi * f * h * 2 ** ((d + side) / 1200) * tt + rng.uniform(0, 2 * np.pi))
    return v / len(dets)
L = np.zeros(n); R = np.zeros(n)
k = 0; start = -XF
while start < dur:
    ch = CH[k % len(CH)]
    a, b = max(0, start), min(dur, start + SEG + XF); i0, i1 = int(a * SR), int(b * SR); tt = t[i0:i1] - start
    env = np.ones_like(tt); up = tt < XF; env[up] = 0.5 - 0.5 * np.cos(np.pi * tt[up] / XF)
    dn = tt > SEG; env[dn] = 0.5 + 0.5 * np.cos(np.pi * (tt[dn] - SEG) / XF)
    for m in ch:
        g = 0.8 if m < 55 else 1.3                               # lift the upper chord tones
        L[i0:i1] += tone(hz(m), tt, parts=((1, 1.0), (2, 0.25), (3, 0.08)), side=-1) * env / len(ch) * g
        R[i0:i1] += tone(hz(m), tt, parts=((1, 1.0), (2, 0.25), (3, 0.08)), side=1) * env / len(ch) * g
    k += 1; start += SEG
# bass pedal: one long note, slow 8 s breathing, no attack
bp = tone(hz(BASS), t, parts=((1, 1.0), (2, 0.25)), dets=(-2.0, 2.0)) * (0.8 + 0.2 * np.sin(2 * np.pi * t / 8.0))
L += 0.3 * bp; R += 0.3 * bp
# air: noise band-limited 3-7 kHz in the frequency domain, very low, slowly moving
def air():
    z = rng.standard_normal(n); Z = np.fft.rfft(z); f = np.fft.rfftfreq(n, 1 / SR)
    Z *= np.exp(-0.5 * ((f - 4800) / 1300) ** 2); return np.fft.irfft(Z, n)
al, ar = air(), air(); a_env = 0.5 + 0.5 * np.sin(2 * np.pi * t / 14.0)
al *= 0.3 / (np.abs(al).max() + 1e-9) * a_env; ar *= 0.3 / (np.abs(ar).max() + 1e-9) * a_env
# shape: starts at 60 %, builds to full by the middle, holds, fades out
shape = np.interp(t, [0, dur * 0.45, dur * 0.85, dur], [0.6, 1.0, 1.0, 0.85])
fade = np.minimum(1, np.minimum(t / 2.5, (dur - t) / 4.0))
x = np.stack([(L * shape + al) * fade, (R * shape + ar) * fade], 1); x /= np.abs(x).max() + 1e-9; x *= 0.5
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/raw.wav", x, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/raw.wav", "-af",
                    "aecho=0.8:0.55:110|230:0.22|0.15,highpass=f=45,loudnorm=I=-20:TP=-3:LRA=7", "-ar", "48000", out], check=True)
print("wrote", out)
