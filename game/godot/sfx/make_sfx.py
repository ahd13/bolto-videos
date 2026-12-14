"""Procedural sound effects for Morrin (no music in this game, effects only). Run: python3 make_sfx.py"""
import numpy as np, wave, os
SR = 44100
OUT = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)


def env(n, a, d, curve=3.0):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / max(a, 1e-4))
    return e * np.exp(-curve * np.maximum(0, t - a) / max(d, 1e-4))


def noise(n):
    return rng.uniform(-1, 1, n)


def lowpass(x, k):
    y = np.zeros_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += k * (v - acc); y[i] = acc
    return y


def save(name, x, gain=0.8):
    x = x / (np.max(np.abs(x)) + 1e-9) * gain
    with wave.open(os.path.join(OUT, name + ".wav"), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def sweep(n, f0, f1):
    f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


n = int(0.16 * SR)                                  # blade whoosh: filtered noise sweeping up
w = noise(n) * env(n, 0.03, 0.10)
save("swing", lowpass(w, 0.25) - lowpass(w, 0.05), 0.5)
n = int(0.20 * SR)                                  # heavy whoosh: lower and longer
w = noise(n) * env(n, 0.05, 0.14)
save("swing_heavy", lowpass(w, 0.15) - lowpass(w, 0.03), 0.6)
n = int(0.22 * SR)                                  # hit: low thump + crunchy click
thump = sweep(n, 160, 50) * env(n, 0.002, 0.08, 4)
crunch = lowpass(noise(n), 0.5) * env(n, 0.001, 0.03, 6)
save("hit", thump * 0.9 + crunch * 0.6, 0.9)
n = int(0.32 * SR)                                  # heavy hit: deeper, longer ring
thump = sweep(n, 120, 35) * env(n, 0.002, 0.14, 3)
ring = np.sin(2 * np.pi * 820 * np.arange(n) / SR) * env(n, 0.001, 0.12, 5) * 0.25
save("hit_heavy", thump + lowpass(noise(n), 0.4) * env(n, 0.001, 0.05, 6) * 0.6 + ring, 0.95)
n = int(0.35 * SR)                                  # shield block: metal clink
t = np.arange(n) / SR
clink = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((1900, 1), (2650, .6), (3900, .35))) * env(n, 0.001, 0.12, 4)
save("block", clink + noise(n) * env(n, 0.001, 0.01, 8) * 0.4, 0.6)
n = int(0.18 * SR)                                  # dash: airy swish
save("dash", (lowpass(noise(n), 0.35) - lowpass(noise(n), 0.08)) * env(n, 0.01, 0.12), 0.45)
n = int(0.5 * SR)                                   # clock moment: tick... tock with a bell tail
t = np.arange(n) / SR
tick = (np.sin(2 * np.pi * 3200 * t) * env(n, 0.0005, 0.01, 8))
tock = np.zeros(n); k = int(0.18 * SR)
tock[k:] = np.sin(2 * np.pi * 2400 * t[:n - k]) * env(n - k, 0.0005, 0.01, 8)
bell = np.sin(2 * np.pi * 660 * t) * env(n, 0.01, 0.4, 2) * 0.35
save("clock", tick + tock + bell, 0.7)
n = int(0.12 * SR)                                  # light mote gained: soft glassy blip
save("mote", np.sin(2 * np.pi * np.linspace(1300, 1900, n).cumsum() / SR) * env(n, 0.003, 0.06, 5), 0.35)
n = int(0.7 * SR)                                   # heal: rising shimmer chord
t = np.arange(n) / SR
heal = sum(np.sin(2 * np.pi * f * t * (1 + 0.15 * t)) for f in (523, 659, 784)) * env(n, 0.08, 0.5, 2)
save("heal", heal, 0.5)
n = int(0.4 * SR)                                   # fire: whoomp
save("fire", lowpass(noise(n), 0.12) * env(n, 0.02, 0.25, 3) + sweep(n, 220, 90) * env(n, 0.01, 0.2, 4) * 0.5, 0.7)
n = int(0.45 * SR)                                  # hurt: dull hit + short descending tone
save("hurt", sweep(n, 300, 120) * env(n, 0.002, 0.2, 4) * 0.6 + lowpass(noise(n), 0.3) * env(n, 0.001, 0.05, 6), 0.8)
n = int(0.12 * SR)                                  # jump / land: soft cloth thud
save("jump", lowpass(noise(n), 0.2) * env(n, 0.005, 0.06, 5), 0.3)
n = int(0.5 * SR)                                   # enemy breaks apart: gears scatter
t = np.arange(n) / SR
bits = np.zeros(n)
for k in range(9):
    s = int(rng.uniform(0, 0.3) * SR); f = rng.uniform(1500, 3500)
    m = min(n - s, int(0.05 * SR))
    bits[s:s + m] += np.sin(2 * np.pi * f * t[:m]) * env(m, 0.0005, 0.02, 6) * rng.uniform(.3, .8)
save("break", bits + lowpass(noise(n), 0.3) * env(n, 0.001, 0.08, 5) * 0.5, 0.7)
print("ok")
