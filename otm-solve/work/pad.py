"""Original soft pad bed made for OTM, synthesised here (Higgsfield music was at its daily limit). One preset per video.
Sustained chords only: each note is two soft partials (fundamental + octave), slightly detuned, (no attack transient), chords crossfade over
4 s, a slow breathing swell, low-passed, gentle echo for space. No melody, no percussion, no bass, no high notes.
Usage: python3 work/pad.py <seconds> <out.wav> <preset>"""
import sys, numpy as np, soundfile as sf, subprocess, os, tempfile
dur, out, PRE = float(sys.argv[1]), sys.argv[2], sys.argv[3]
SR = 48000
n = int(dur * SR); t = np.arange(n) / SR
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
# low-mid register only (MIDI 53-69 => 175-440 Hz); each preset = its own chords, pacing and seed
PRESETS = {
    "rightonce": ([[57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 67], [57, 60, 64, 69]], 10.0, 4.5, 31),   # Am7, Fmaj7, G, Am
    "afraid":    ([[56, 60, 63, 67], [53, 56, 60, 63], [55, 58, 62, 65], [56, 60, 63, 68]], 12.0, 5.0, 37),   # Fm9 colour, Db, Eb, Ab
    "noise":     ([[55, 59, 62, 66], [55, 60, 64, 67], [57, 60, 64, 67], [55, 59, 62, 64]], 13.0, 6.0, 41),   # Gmaj7, C/G, Am7, G6 (calm)
    "feed":      ([[54, 57, 61, 64], [57, 61, 64, 66], [59, 62, 66, 69], [56, 59, 62, 66]], 11.0, 5.0, 43),   # F#m7, A6, Bm, G#m7b5
    "tree":      ([[53, 57, 60, 64], [55, 58, 62, 65], [57, 60, 64, 67], [55, 60, 62, 67]], 12.0, 5.5, 47),   # Fmaj7, Gm7, Am7, Csus
    "twominute": ([[55, 59, 62, 66], [57, 60, 64, 67], [53, 57, 60, 64], [55, 60, 62, 67]], 11.0, 5.0, 53),   # Gmaj7, Am7, Fmaj7, Csus/G
    "uncomfortable": ([[57, 62, 64, 69], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]], 12.0, 5.5, 59),  # Asus4 -> Am, F, G (tension resolves)
    "repeat":    ([[53, 57, 60, 64], [55, 59, 62, 67], [57, 60, 64, 67], [60, 64, 67, 69]], 12.0, 5.5, 61),   # Fmaj7, G, Am7, C6 (brightening)
    "delay":     ([[54, 57, 61, 64], [52, 56, 59, 64], [57, 61, 64, 66], [59, 62, 66, 69]], 13.0, 6.0, 67),   # F#m7, E, A6, Bm
    "comeback":  ([[57, 60, 64, 67], [55, 58, 62, 65], [53, 57, 60, 64], [55, 59, 62, 67]], 12.0, 5.5, 71),   # Am7, Gm7, Fmaj7, G
    "potential": ([[60, 64, 67, 69], [57, 62, 64, 67], [53, 57, 60, 65], [55, 60, 62, 67]], 13.0, 6.0, 73),   # C6, A7sus, F, Csus/G (floating)
    "brothers":  ([[57, 60, 64, 67], [53, 57, 60, 64], [60, 64, 67, 69], [55, 59, 62, 67]], 12.0, 5.5, 79),   # Am7, Fmaj7, C6, G (melancholy to hope)
    "alarm":     ([[56, 59, 62, 66], [57, 60, 64, 67], [53, 57, 60, 64], [55, 60, 62, 67]], 11.0, 5.0, 83),   # G#m7b5 (uneasy) -> Am7, Fmaj7, Csus
    "vehicle":   ([[55, 59, 62, 66], [55, 60, 64, 67], [57, 60, 64, 67], [53, 57, 60, 64]], 14.0, 6.0, 89),   # Gmaj7, C/G, Am7, Fmaj7 (open road)
    "solve":     ([[52, 55, 59, 62], [53, 57, 60, 64], [55, 59, 62, 67], [52, 57, 60, 64]], 13.0, 6.0, 97),   # Em7, Fmaj7, G, Am/E (calm, open)
}
CH, SEG, XF, SEED = PRESETS[PRE]
rng = np.random.default_rng(SEED)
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
