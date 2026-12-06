"""Helpers for widescreen (1920x1080) Bolto long videos. Logical coords 1920x1080, ground usually at y=880."""
import math
from PIL import Image
import pxw as px
from pxw import C, S, INK, SKY, back, ease, lerp, stars, sun, cloud, ground
import sprite as SP

_spc = {}
def bolto(c, cx, feet, scale=1, flip=False, rot=0, **kw):
    key = (scale, flip, rot, tuple(sorted(kw.items())))
    if key not in _spc:
        im = SP.render(SP.frame(**kw), scale)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if rot: im = im.rotate(rot, expand=True, resample=Image.NEAREST)
        _spc[key] = im
    im = _spc[key]
    c.im.paste(im, (round(cx * S - im.width / 2), round(feet * S - im.height)), im)

def sky(t, sunx=1600, suny=860, clouds=True, kind="sunset", **kw):
    """kind="sunset" (default) or any sky in engine/skies.py (day, night, storm, space, ...)."""
    if kind != "sunset":
        import skies
        return skies.make(px, t, kind, sunx=kw.get("sx"), suny=kw.get("sy"), clouds=clouds, **{k: v for k, v in kw.items() if k not in ("sx", "sy")})
    c = C(SKY); stars(c, t); sun(c, sunx, suny)
    if clouds: cloud(c, 200, 330 + 6 * math.sin(t), 0.9); cloud(c, 1300, 260, 0.7)
    return c

def title_bar(c, n, name, t):
    """Top banner like 'Every X Explained' videos: white bar, number + name in pixel font."""
    p = ease(t / 0.3)
    c.rect(-10, -10 - 140 * (1 - p), 1930, 130 - 140 * (1 - p), fill=(250, 250, 250), w=8)
    if p > 0.9:
        txt = f"#{n} {name}" if n else name
        c.text(txt, 960, 62, 56, fill=INK, sw=0)

def big_text(c, s, x, y, sz, t, col=(255, 214, 64)):
    p = back(t / 0.3)
    if p > 0.05: c.text(s, x, y, sz * p, fill=col, sw=max(4, sz // 9))
