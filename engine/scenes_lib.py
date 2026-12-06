"""Reusable scene pieces for Bolto episodes. Coordinates are logical (1080x1920)."""
import math, random
from PIL import Image
import px
from px import C, S, INK, SKY, back, ease, lerp, stars, sun, cloud, ground
import sprite as SP

_spc = {}
def bolto(c, cx, feet, scale=1, flip=False, **kw):
    """Paste Bolto with his feet at (cx, feet). scale=1 -> 192x276 px on screen, 2 -> double.
    kw: mouth="smile"|"grin"|"o", blink=bool, wink=bool, look=-1|0|1. flip=True faces left."""
    key = (scale, flip, tuple(sorted(kw.items())))
    if key not in _spc:
        im = SP.render(SP.frame(**kw), scale)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        _spc[key] = im
    im = _spc[key]
    c.im.paste(im, (round(cx * S - im.width / 2), round(feet * S - im.height)), im)

def title(c, t, txt, y=250, col=(255, 214, 64), fg=INK):
    """Pop-in title pill near the top. Keep txt <= 16 chars, UPPERCASE. Pass t relative to when it should appear."""
    p = back(t / 0.35)
    if p <= 0: return
    wdt = 50 * len(txt) + 110
    c.rect(540 - wdt / 2 * p, y - 70, 540 + wdt / 2 * p, y + 70, fill=col, w=8, r=30)
    if p > 0.6: c.text(txt, 540, y, 70, fill=fg, sw=0)

def sky(t, sunx=860, suny=1200, clouds=True, kind="sunset", **kw):
    """Sky for the scene. kind="sunset" (default): Maghrib sky with twinkling stars, low sun and pink clouds.
    Other kinds (day, noon, golden, dawn, night, dusk_city, storm, overcast, space, underwater): see engine/skies.py."""
    if kind != "sunset":
        import skies
        return skies.make(px, t, kind, sunx=kw.get("sx"), suny=kw.get("sy"), clouds=clouds, **{k: v for k, v in kw.items() if k not in ("sx", "sy")})
    c = C(SKY); stars(c, t); sun(c, sunx, suny)
    if clouds: cloud(c, 120, 560 + 6 * math.sin(t), 0.9); cloud(c, 760, 720, 0.7)
    return c

def big_x(c, t, x=280, y=460, size=160):
    p = back(t / 0.3)
    if p <= 0: return
    h = size / 2
    c.line([(x - h, y - h), (x - h + size * p, y - h + size * p)], fill=(230, 60, 60), w=30)
    c.line([(x + h, y - h), (x + h - size * p, y - h + size * p)], fill=(230, 60, 60), w=30)

def check(c, t, x=200, y=420):
    p = back(t / 0.3)
    if p <= 0: return
    c.line([(x, y), (x + 60 * p, y + 60 * p), (x + 180 * p, y + 60 * p - 140 * p)], fill=(70, 200, 90), w=34)

def particles(c, t, start, x0, y0, n=90, col=(150, 150, 230), ol=(60, 60, 140), vx=(320, 720), vy=(-420, -80), ground_y=1250, seed=1):
    """Spray/explosion of blobs with gravity, starting at time `start` from around (x0, y0)."""
    rnd = random.Random(seed)
    for i in range(n):
        st = start + rnd.uniform(0, 2.0); a = t - st
        if a < 0 or a > 1.4: continue
        x = x0 + rnd.uniform(*vx) * a; y = y0 + rnd.uniform(-60, 60) + rnd.uniform(*vy) * a + 700 * a * a
        if y > ground_y: continue
        rr = rnd.uniform(9, 20); c.ell(x, y, rr, rr, fill=col, ol=ol, w=3)

def outro(t, dur, cap_line):
    """Standard ending: BOLTO logo, big Bolto bouncing + wink, FOLLOW FOR MORE pill."""
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=(255, 255, 255), sw=14)
    bolto(c, 540, 1130 + (-6 if int(t * 4) % 2 else 0), 2, mouth="grin", wink=0.8 < t < 1.8)
    if t > 1.0:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    px.caption(c, cap_line, dur, t, y=1520); return c.out()
