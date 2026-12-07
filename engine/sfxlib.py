import json, numpy as np, soundfile as sf
SR = 24000
rng = np.random.default_rng(7)
def env(n, a=0.005, d=None):
    t = np.arange(n) / SR; e = np.minimum(1, t / a)
    return e * np.exp(-t / d) if d else e
def lp(x, k):
    k = max(1, int(k)); return np.convolve(x, np.ones(k) / k, mode="same")
def tone(f0, f1, dur, decay):
    n = int(dur * SR); f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, decay)
def pop(): return tone(500, 1300, 0.09, 0.03) * 0.8
def bubble(): f = rng.uniform(350, 700); return tone(f, f * 2.2, 0.06, 0.02) * 0.5
def splash():
    n = int(0.8 * SR); x = rng.standard_normal(n)
    return (lp(x, 6) * 0.9 + lp(x, 30) * 1.5) * env(n, 0.01, 0.18) * 0.6
def whoosh(dur=0.45):
    n = int(dur * SR); x = rng.standard_normal(n); t = np.linspace(0, 1, n)
    y = np.zeros(n)
    for i, k in enumerate(np.linspace(40, 6, 8)):
        seg = slice(int(i * n / 8), int((i + 1) * n / 8)); y[seg] = lp(x, k)[seg]
    return y * np.sin(np.pi * t) ** 2 * 0.8
def crack():
    n = int(0.35 * SR); y = np.zeros(n)
    for _ in range(7):
        p = rng.integers(0, n - 800); y[p:p + 800] += rng.standard_normal(800) * np.exp(-np.arange(800) / 120)
    return y * 0.7
def gush(dur):
    n = int(dur * SR); x = rng.standard_normal(n)
    y = lp(x, 8) * 0.6 + lp(x, 40) * 1.6
    e = np.minimum(1, np.arange(n) / (0.08 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.4 * SR))
    return y * e * 0.55
def rumble(dur):
    n = int(dur * SR); return lp(rng.standard_normal(n), 120) * 3.0
def ding(f=1320):
    n = int(0.7 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2 * t)) * env(n, 0.002, 0.2) * 0.45
def chime():
    n = int(0.9 * SR); y = np.zeros(n)
    for i, f in enumerate((1568, 2093, 2637)):
        d = ding(f); o = int(i * 0.07 * SR); m = min(n - o, len(d)); y[o:o + m] += d[:m]
    return y * 0.6
def rise(dur):
    return tone(300, 900, dur, 10) * 0.18

def sq(f, dur, vol=0.25, decay=None):
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.sign(np.sin(2 * np.pi * f * t)) * vol
    return y * (env(n, 0.002, decay) if decay else np.minimum(1, (n - np.arange(n)) / (0.01 * SR)))
def seq(notes, step, vol=0.22):
    return np.concatenate([sq(f, step, vol, step * 0.8) for f in notes])
def blip(): return sq(rng.choice([880, 988, 1047]), 0.035, 0.12)
def coin(): return np.concatenate([sq(988, 0.07, 0.2), sq(1319, 0.3, 0.2, 0.12)])
def powerup(): return seq([523, 659, 784, 1047, 1319, 1568], 0.05, 0.18)
def jump(): return tone(300, 900, 0.18, 0.1) * 0.5
def title_jingle(): return seq([659, 784, 988, 1319], 0.08, 0.16)
def cricket():
    n = int(0.25 * SR); t = np.arange(n) / SR
    am = (np.sin(2 * np.pi * 30 * t) > 0.3).astype(float)
    return np.sin(2 * np.pi * 4300 * t) * am * np.sin(np.pi * t / t[-1]) * 0.12
def chirp():
    f0 = rng.uniform(2500, 3500)
    return np.concatenate([tone(f0, f0 * 1.4, 0.07, 0.04), np.zeros(int(0.04 * SR)), tone(f0 * 1.1, f0 * 1.6, 0.08, 0.04)]) * 0.18
def wind(dur):
    n = int(dur * SR); x = lp(rng.standard_normal(n), 60) * 3
    m = 0.6 + 0.4 * np.sin(2 * np.pi * np.arange(n) / SR / 3.1)
    return x * m * 0.25
def lap():
    n = int(0.9 * SR); x = lp(rng.standard_normal(n), 25) * 1.5
    return x * np.sin(np.pi * np.arange(n) / n) ** 2 * 0.25
def thump(): return tone(140, 60, 0.18, 0.06) * 0.9
def squeak(): return tone(900, 1300, 0.12, 0.08) * 0.15
def zip_(dur): 
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * (60 + 40 * t / dur) * t)) * 0.06 * lp(np.abs(rng.standard_normal(n)), 4)
def boom(): return (tone(90, 40, 0.6, 0.25) + lp(rng.standard_normal(int(0.6 * SR)), 50)[: int(0.6 * SR)] * env(int(0.6 * SR), 0.01, 0.2) * 2) * 0.6

def bark():
    n = int(0.16 * SR); t = np.arange(n) / SR
    f = np.linspace(620, 330, n)
    y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + lp(rng.standard_normal(n), 3) * 0.4
    return lp(y, 3) * env(n, 0.004, 0.06) * 0.6
def brakes(dur=1.2):
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * (2400 + 300 * np.sin(t * 9)) * t) * 0.15 + lp(rng.standard_normal(n), 4) * 0.1
    return y * np.minimum(1, t / 0.1) * np.minimum(1, (dur - t) / 0.3)
def train(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    clack = np.zeros(n)
    for k in np.arange(0, dur, 0.28):
        p = int(k * SR); m = min(n - p, int(0.05 * SR)); clack[p:p + m] += tone(220, 120, 0.05, 0.02)[:m]
    return lp(rng.standard_normal(n), 40) * 1.5 + clack * 0.8
def station_chime(): return np.concatenate([ding(988), ding(784)[: int(0.5 * SR)]]) * 0.8
