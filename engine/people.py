"""Animated generic people (no likeness) for story scenes. Logical coords, same pose language as rig.py.

    from people import person
    person(c, x, feet, t, shirt=(240,240,235), arms="talk", walk=dist/90, talk=True, s=1.0, flip=False)

arms: "down", "wave", "up", "point", "shrug", "hips", "pump", "cover", "flail", "talk" or ((upper, bend), (upper, bend)).
walk: cycle phase (distance / stride) or None. talk: True = mouth flaps while t runs, "vo" = follows narration audio,
False = closed. mouth: "line" | "smile" | "o" | "yawn" (eyes shut, big open mouth). Extras: glasses, tie, bandage, hair colour/style ("short", "long", "bald", "cap"), skin, pants.
"""
import math
import px
from px import INK
from rig import _arm_angles

SKIN = (238, 188, 148)

def _seg(c, a, b, col, w):
    c.line([a, b], fill=INK, w=w + 10); c.line([a, b], fill=col, w=w)

def person(c, x, feet, t, shirt=(240, 240, 235), pants=(60, 66, 90), hair=(40, 32, 30), skin=SKIN, s=1.0,
           arms="down", walk=None, talk=False, glasses=False, tie=None, bandage=False, style="short", flip=False,
           shoes=(30, 30, 40), mouth="line", jump=0.0):
    d = -1 if flip else 1
    bob = 0.0; liftL = liftR = 0.0
    if walk is not None:
        sn = math.sin((walk % 1.0) * 2 * math.pi)
        liftL = max(0, sn) * 22; liftR = max(0, -sn) * 22
        bob = -6 if abs(sn) > 0.5 else 0
        if arms == "down": arms = ((8 + 25 * max(0, -sn), 12), (8 + 25 * max(0, sn), 12))
    elif jump: liftL = liftR = 22 * jump
    else: bob = -6 if (t % 1.8) < 0.9 else 0
    k = s
    hip = feet - 95 * k + bob
    # legs (front view: lifted leg gets shorter, shoe rises)
    for lx, lift in ((-16, liftL), (16, liftR)):
        fy = feet - lift * k
        c.rect(x + (lx - 13) * k, hip, x + (lx + 13) * k, fy - 10 * k, fill=pants, w=5)
        c.rect(x + (lx - 17 if lx < 0 else lx - 13) * k, fy - 16 * k, x + (lx + 13 if lx < 0 else lx + 17) * k, fy, fill=shoes, w=4)
    top = feet - 205 * k + bob
    # arms behind? draw torso first, arms over it
    c.rect(x - 40 * k, top, x + 40 * k, hip + 12 * k, fill=shirt, w=5, r=10 * k)
    if tie: c.rect(x - 6 * k, top + 5 * k, x + 6 * k, top + 55 * k, fill=tie, w=0)
    al, ar = _arm_angles(arms, t)
    if flip: al, ar = ar, al
    for side, (a1, b) in ((-1, al), (1, ar)):
        sh = (x + side * 40 * k, top + 14 * k)
        a2 = a1 + b
        e = (sh[0] + side * math.sin(math.radians(a1)) * 48 * k, sh[1] + math.cos(math.radians(a1)) * 48 * k)
        h = (e[0] + side * math.sin(math.radians(a2)) * 44 * k, e[1] + math.cos(math.radians(a2)) * 44 * k)
        c.line([sh, e, h], fill=INK, w=30 * k); c.line([sh, e, h], fill=shirt, w=20 * k)
        if bandage and side == -1: c.line([e, h], fill=(255, 255, 255), w=20 * k)
        c.ell(h[0], h[1], 13 * k, 13 * k, fill=skin, w=4)
    # head
    hy = top - 40 * k + (bob * 0.5)
    c.ell(x, hy, 38 * k, 42 * k, fill=skin, w=5)
    blink = (t % 3.3) < 0.12 or mouth == "yawn"
    ex = 4 * d * k
    for sx in (-12, 12):
        if blink: c.rect(x + ex + (sx - 5) * k, hy - 4 * k, x + ex + (sx + 5) * k, hy, fill=INK, w=0)
        else: c.rect(x + ex + (sx - 4) * k, hy - 8 * k, x + ex + (sx + 4) * k, hy + 6 * k, fill=INK, w=0)
    if glasses: c.rect(x + ex - 26 * k, hy - 13 * k, x + ex + 26 * k, hy + 11 * k, fill=None, ol=INK, w=4)
    lvl = px.vo_level(t) if talk == "vo" else ((0.5 + 0.5 * math.sin(t * 22)) if talk else 0)
    my = hy + 24 * k
    if mouth == "yawn":                  # big yawn: eyes squeezed shut (above), tall open mouth with a tongue
        c.ell(x + ex, my - 4 * k, 14 * k, 18 * k, fill=(120, 36, 50), w=4)
        c.ell(x + ex, my + 7 * k, 8 * k, 5 * k, fill=(230, 110, 120), w=0)
    elif mouth == "o" or lvl > 0.6: c.ell(x + ex, my, 9 * k, 9 * k, fill=(120, 36, 50), w=4)
    elif lvl > 0.2: c.rect(x + ex - 9 * k, my - 4 * k, x + ex + 9 * k, my + 5 * k, fill=(120, 36, 50), w=3)
    elif mouth == "smile": c.arc(x + ex, my - 8 * k, 12 * k, 8 * k, 20, 160, fill=INK, w=5)
    else: c.rect(x + ex - 10 * k, my - 2 * k, x + ex + 10 * k, my + 2 * k, fill=INK, w=0)
    if style == "bald": c.arc(x, hy - 10 * k, 40 * k, 34 * k, 200, 340, fill=hair, w=10 * k)
    elif style == "cap":
        c.rect(x - 40 * k, hy - 48 * k, x + 40 * k, hy - 22 * k, fill=hair, w=5, r=14 * k)
        c.rect(x + (0 if d > 0 else -64) * k, hy - 30 * k, x + (64 if d > 0 else 0) * k, hy - 20 * k, fill=hair, w=4)
    else:
        c.rect(x - 40 * k, hy - 48 * k, x + 40 * k, hy - 14 * k, fill=hair, w=5, r=14 * k)
        if style == "long":
            c.rect(x - 46 * k, hy - 30 * k, x - 32 * k, hy + 40 * k, fill=hair, w=4)
            c.rect(x + 32 * k, hy - 30 * k, x + 46 * k, hy + 40 * k, fill=hair, w=4)
    if bandage: c.rect(x - 41 * k, hy - 24 * k, x + 41 * k, hy - 12 * k, fill=(255, 255, 255), w=4)
