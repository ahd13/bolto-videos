"""Sky moods for different places and times (Ahmed, 2026-12-06: change the sky from place to place).

    c = sky(t, kind="day")            # scenes_lib.sky / scenes_wide.sky take kind=...
kinds: "sunset" (the channel's signature Maghrib sky), "day", "noon" (hot desert), "dawn", "night", "storm",
       "overcast" (grey winter day, add snow=True for snowfall), "space", "golden" (late afternoon), "dusk_city"
       (deep blue evening with an orange band), "underwater".
Extras: snow=True, rain=True (storm rains by default), moon=True/False to force the moon.
Pick the sky that fits the story's place and time; keep "sunset" for the intro/outro and scenes that have no time.
"""
import math, random

P = {
    "day":      dict(stops=[(0, (60, 120, 220)), (0.5, (110, 170, 240)), (1, (190, 225, 255))], sun=("hi", (255, 250, 210)), stars=0, cloud=((255, 255, 255), (225, 235, 250))),
    "noon":     dict(stops=[(0, (70, 140, 230)), (0.55, (170, 205, 240)), (1, (255, 236, 200))], sun=("hi", (255, 245, 170)), stars=0, cloud=((255, 252, 245), (240, 235, 225)), heat=True),
    "golden":   dict(stops=[(0, (90, 130, 210)), (0.45, (190, 170, 190)), (0.8, (255, 200, 130)), (1, (255, 225, 160))], sun=("mid", (255, 225, 140)), stars=0, cloud=((255, 230, 200), (250, 205, 170))),
    "dawn":     dict(stops=[(0, (50, 70, 140)), (0.4, (130, 120, 190)), (0.75, (245, 170, 175)), (1, (255, 215, 180))], sun=("low", (255, 230, 190)), stars=6, cloud=((255, 200, 210), (240, 180, 200))),
    "night":    dict(stops=[(0, (8, 10, 34)), (0.6, (22, 28, 74)), (1, (46, 48, 110))], sun=None, moon=True, stars=60, cloud=((60, 64, 110), (80, 84, 130))),
    "dusk_city":dict(stops=[(0, (16, 22, 66)), (0.55, (44, 56, 130)), (0.85, (180, 100, 120)), (1, (255, 150, 90))], sun=None, moon=True, stars=30, cloud=((90, 80, 140), (120, 100, 160))),
    "storm":    dict(stops=[(0, (40, 44, 58)), (0.6, (78, 84, 100)), (1, (115, 120, 132))], sun=None, stars=0, cloud=((70, 74, 88), (95, 100, 115)), rain=True, lightning=True),
    "overcast": dict(stops=[(0, (140, 150, 172)), (0.6, (190, 196, 210)), (1, (228, 230, 238))], sun=None, stars=0, cloud=((215, 218, 228), (235, 237, 243))),
    "space":    dict(stops=[(0, (4, 4, 14)), (1, (18, 12, 40))], sun=None, stars=120, cloud=None, planet=True),
    "underwater": dict(stops=[(0, (60, 170, 210)), (0.5, (30, 110, 170)), (1, (14, 50, 110))], sun=None, stars=0, cloud=None, rays=True),
}

_bg = {}
def _grad(pxm, kind):
    key = (pxm.W, kind)
    if key not in _bg:
        _bg[key] = pxm.mgrad(P[kind]["stops"], h=pxm.H, bands=12).resize((round(pxm.W * pxm.S), round(pxm.H * pxm.S)))
    return _bg[key]

def _cloud(c, x, y, s, col, hi):
    for dx, dy, r in ((0, 0, 60), (55, -25, 50), (105, 5, 55), (50, 20, 55)):
        c.ell(x + dx * s, y + dy * s, r * s, r * s * 0.85, fill=col, w=0)
    for dx, dy, r in ((10, -8, 45), (60, -30, 36), (100, -2, 40)):
        c.ell(x + dx * s, y + dy * s, r * s, r * s * 0.6, fill=hi, w=0)

def make(pxm, t, kind="day", sunx=None, suny=None, clouds=True, snow=False, rain=None, moon=None):
    W, H = pxm.W, pxm.H; wide = W > H
    p = P[kind]; c = pxm.C(_grad(pxm, kind))
    n = p.get("stars", 0)
    rnd = random.Random(11)
    for i in range(n):
        x = rnd.uniform(10, W - 10); y = rnd.uniform(10, H * (0.9 if kind == "space" else 0.45)); ph = rnd.uniform(0, 6)
        if math.sin(t * 3 + ph) > -0.4: c.rect(x, y, x + 6, y + 6, fill=(255, 245, 225), w=0)
    if p.get("planet"):
        px_, py_ = W * 0.78, H * 0.22
        c.ell(px_, py_, 110, 110, fill=(220, 120, 90), w=6); c.ell(px_ - 30, py_ - 30, 40, 26, fill=(240, 160, 120), w=0)
        c.arc(px_, py_, 190, 40, 160, 380, fill=(240, 220, 180), w=10)
    sp = p.get("sun")
    if sp:
        pos, col = sp
        sx = sunx if sunx is not None else W * 0.78
        sy = suny if suny is not None else {"hi": H * (0.16 if not wide else 0.2), "mid": H * (0.45 if not wide else 0.55), "low": H * (0.62 if not wide else 0.78)}[pos]
        r = 100 if pos == "hi" else 140
        c.ell(sx, sy, r + 40, r + 40, fill=(255, 240, 190) if pos == "hi" else (255, 200, 140), w=0)
        c.ell(sx, sy, r, r, fill=col, w=0); c.ell(sx, sy, r * 0.65, r * 0.65, fill=(255, 255, 235), w=0)
    if moon if moon is not None else p.get("moon"):
        mx, my = (sunx if sunx is not None else W * 0.76), (suny if suny is not None else H * (0.14 if not wide else 0.2))
        c.ell(mx, my, 90, 90, fill=(250, 245, 215), w=0)
        c.ell(mx - 25, my + 20, 16, 14, fill=(225, 220, 190), w=0); c.ell(mx + 20, my - 25, 12, 10, fill=(225, 220, 190), w=0)
    if p.get("rays"):
        for k in range(5):
            x = (k * W / 4 + 40 * math.sin(t + k)) % W
            c.poly([(x, 0), (x + 70, 0), (x + 250, H * 0.7), (x + 150, H * 0.7)], fill=(90, 190, 225), ol=None, w=0)
        for k in range(10):
            bx = (k * 137) % W; by = (H - (t * 120 + k * 211) % H)
            c.ell(bx + 10 * math.sin(t * 3 + k), by, 10, 10, fill=None, ol=(200, 240, 255), w=4)
    cl = p.get("cloud")
    if clouds and cl:
        drift = (t * 12) % 60
        if wide: _cloud(c, 200 + drift, 330, 0.9, *cl); _cloud(c, 1300 + drift * 0.6, 260, 0.7, *cl)
        else: _cloud(c, 120 + drift, 560 + 6 * math.sin(t), 0.9, *cl); _cloud(c, 760 + drift * 0.6, 720, 0.7, *cl)
        if kind == "storm":
            if wide: _cloud(c, 700, 150, 1.5, *cl)
            else: _cloud(c, 300, 380, 1.4, *cl)
    if p.get("heat"):
        for k in range(6):
            y = H * 0.55 + k * 30; off = 20 * math.sin(t * 4 + k)
            c.line([(80 + off, y), (240 + off, y)], fill=(255, 245, 225), w=6)
    if p.get("lightning") and (t % 3.1) < 0.12:
        x0 = W * 0.3
        c.line([(x0, 0), (x0 + 60, H * 0.12), (x0 - 20, H * 0.2), (x0 + 50, H * 0.33)], fill=(255, 255, 210), w=14)
    if rain if rain is not None else p.get("rain"):
        for k in range(40):
            r2 = random.Random(k); x = (r2.uniform(0, W) - t * 300) % W; y = (r2.uniform(0, H) + t * 1500) % H
            c.line([(x, y), (x - 18, y + 54)], fill=(170, 190, 220), w=6)
    if snow:
        for k in range(36):
            r2 = random.Random(k + 100); x = (r2.uniform(0, W) + 30 * math.sin(t * 2 + k)) % W; y = (r2.uniform(0, H) + t * 160) % H
            c.rect(x - 6, y - 6, x + 6, y + 6, fill=(255, 255, 255), w=0)
    return c
