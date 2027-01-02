"""Sound bed for the risk-per-trade reel, synthesized in code (no samples, no credits, no licence).

    python3 social/ads/src/risk_sfx.py   -> social/ads/audio/risk-sfx.wav

A low drone under the whole reel, a soft swell on each line, a thud per loss,
a rising tone on the drawdown reveal and a gold shimmer on the end card.
Times match window.__events in risk.html.
"""
import wave
import numpy as np

SR, DUR = 48000, 23.5
rng = np.random.default_rng(28)
t_all = np.arange(int(SR * DUR)) / SR
out = np.zeros((len(t_all), 2))


def add(sig, t, gain=1.0, pan=0.0):
    if sig.ndim == 1:
        sig = np.stack([sig * np.sqrt((1 - pan) / 2), sig * np.sqrt((1 + pan) / 2)], 1)
    i = int(t * SR); n = min(len(sig), len(out) - i)
    out[i:i + n] += sig[:n] * gain


def env(n, a, d):
    e = np.ones(n); ka, kd = int(a * SR), int(d * SR)
    e[:ka] = np.linspace(0, 1, ka); e[-kd:] *= np.exp(-np.linspace(0, 6, kd)); return e


def tone(f, dur, a=.01, d=None):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR) * env(n, a, d or dur * .9)


# drone: two detuned low sines with slow breathing, fades in and out
drone = (np.sin(2 * np.pi * 55 * t_all) + .6 * np.sin(2 * np.pi * 82.6 * t_all) + .3 * np.sin(2 * np.pi * 110.4 * t_all))
drone *= (.6 + .4 * np.sin(2 * np.pi * .12 * t_all)) * np.clip(t_all / 1.5, 0, 1) * np.clip((DUR - t_all) / 1.5, 0, 1)
out += np.stack([drone, np.roll(drone, 240)], 1) * .05

# soft swell on each text line
def swell(dur=.45):
    n = int(dur * SR); x = rng.standard_normal(n)
    x = np.convolve(x, np.ones(40) / 40, "same") * np.sin(np.linspace(0, np.pi, n)) ** 2
    return x
for i, tt in enumerate([.15, .7, 1.35, 3.2, 3.75, 4.35, 14.2, 14.9, 17.2, 17.9, 18.7]):
    add(swell(), tt - .12, .35, pan=(-.3, .3)[i % 2])

# thud per loss: pitch-dropping sine + click
for k in range(5):
    tt = 6.3 + k * 1.05
    f = np.linspace(140, 45, int(.35 * SR))
    add(tone(f, .35, .002, .33), tt, .55)
    add(rng.standard_normal(int(.012 * SR)) * np.linspace(1, 0, int(.012 * SR)), tt, .12)

# drawdown reveal: rising tone
add(tone(np.linspace(220, 440, int(.5 * SR)), .5, .05, .4), 11.8, .18)

# end shimmer: stacked high partials with decay
for j, f in enumerate([1318.5, 1760, 2093, 2637]):
    add(tone(f, 1.6, .005, 1.55), 20.8 + j * .06, .05, pan=(-.4, .4)[j % 2])
add(tone(np.linspace(90, 40, int(.6 * SR)), .6, .003, .55), 20.8, .4)

out /= max(1e-9, np.abs(out).max()) / .8
with wave.open("social/ads/audio/risk-sfx.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("wrote social/ads/audio/risk-sfx.wav")
