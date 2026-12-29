"""Sound effects for the long promo cut, synthesized in code (no samples, no credits).

    python3 social/ads/src/sfx.py <th|en>   -> social/ads/audio/sfx-<lang>-<N>s.wav

Event times come from the TL25 line in promo.html, so the effects follow the picture:
  - a soft whoosh into every scene change
  - a low hit and a gold shimmer when the logo lands
  - a click on the cursor tap in the trade-note scene
  - a tick as each card arrives, and a shimmer on the end card
"""
import json, re, sys, wave
import numpy as np

SR = 48000
lang = sys.argv[1]
html = open("social/ads/src/promo.html", encoding="utf-8").read()
TL = json.loads(re.search(r"const TL25 = (\{.*?\});", html).group(1))[lang]
DUR = TL[-1][2]                                             # the long cut ends with the end card
rng = np.random.default_rng(28)
out = np.zeros((int(SR * DUR), 2))


def add(sig, t, gain=1.0, pan=0.0):
    """Mix a mono or stereo signal in at time t (s); pan -1..1 for mono."""
    if sig.ndim == 1:
        sig = np.stack([sig * np.sqrt((1 - pan) / 2), sig * np.sqrt((1 + pan) / 2)], 1)
    i = int(t * SR)
    if i < 0:
        sig, i = sig[-i:], 0
    n = min(len(sig), len(out) - i)
    out[i:i + n] += sig[:n] * gain


def lowpass(x, fc):
    """One-pole lowpass with a per-sample cutoff (Hz)."""
    a = np.exp(-2 * np.pi * np.broadcast_to(fc, x.shape) / SR)
    y, prev = np.empty_like(x), 0.0
    for k in range(len(x)):
        prev = (1 - a[k]) * x[k] + a[k] * prev
        y[k] = prev
    return y


def whoosh(d=0.7):
    n = int(d * SR); u = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    fc = 300 + 5200 * np.sin(np.pi * u) ** 2               # filter opens then closes
    band = lowpass(noise, fc) - lowpass(noise, fc * 0.25)   # crude band-pass
    env = np.sin(np.pi * u ** 0.8) ** 2
    sig = band * env
    pan = np.linspace(-0.6, 0.6, n)                         # moves left to right
    st = np.stack([sig * np.sqrt((1 - pan) / 2), sig * np.sqrt((1 + pan) / 2)], 1)
    return st / np.abs(st).max()


def hit(d=1.1):
    n = int(d * SR); t = np.arange(n) / SR
    f = 46 + 50 * np.exp(-t * 14)                           # pitch drops
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.5)
    click = lowpass(rng.standard_normal(n), 2500) * np.exp(-t * 60) * 0.5
    sig = body + click
    return sig / np.abs(sig).max()


def shimmer(d=1.8, base=1046.5):
    n = int(d * SR); t = np.arange(n) / SR
    sig = np.zeros(n)
    for k, ratio in enumerate([1, 1.25, 1.5, 2, 2.5, 3]):   # bright major chord
        start = 0.035 * k                                    # little arpeggio
        e = np.clip((t - start) / 0.02, 0, 1) * np.exp(-np.clip(t - start, 0, None) * 2.6)
        sig += np.sin(2 * np.pi * base * ratio * t + rng.uniform(0, 6.28)) * e / (1 + 0.35 * k)
    sig *= 1 + 0.15 * np.sin(2 * np.pi * 7 * t)              # light sparkle
    return sig / np.abs(sig).max()


def click(d=0.09):
    n = int(d * SR); t = np.arange(n) / SR
    sig = np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 70) + rng.standard_normal(n) * np.exp(-t * 400) * 0.4
    return sig / np.abs(sig).max()


def tick(d=0.12):
    n = int(d * SR); t = np.arange(n) / SR
    sig = np.sin(2 * np.pi * 880 * t) * np.exp(-t * 45) + np.sin(2 * np.pi * 1320 * t) * np.exp(-t * 60) * 0.5
    return sig / np.abs(sig).max()


W = whoosh()
for name, a, b in TL[1:]:
    add(W, a - 0.42, 0.22)                                  # whoosh peaks on the cut
    if name == "logo":
        add(hit(), a + 0.25, 0.5)
        add(shimmer(), a + 0.3, 0.13, 0.25)
    elif name == "cta":
        add(shimmer(2.2, 1318.5), a + 0.35, 0.13, -0.2)
    else:
        add(tick(), a + 0.45, 0.10, 0.15)
    if name == "popup":                                     # mirrors the tap time in promo.html
        tap = a + min(2.05, b - a - 0.95)
        add(click(), tap, 0.22, 0.25)

out *= 10 ** (-3 / 20) / max(1e-9, np.abs(out).max()) if np.abs(out).max() > 0.7 else 1
path = f"social/ads/audio/sfx-{lang}-{round(DUR)}s.wav"
with wave.open(path, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("wrote", path, "events:", [(n, a) for n, a, _ in TL])
