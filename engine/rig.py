"""Animated Bolto: the approved sprite's head and torso, with procedural arms and legs so he can move.

    from rig import bolto_anim
    bolto_anim(c, cx, feet, t, arms="wave", walk=dist/70, talk=True, mouth="smile", look=1, scale=1)

- arms: preset name ("down", "wave", "up", "point", "point_l", "shrug", "hips", "pump", "swing", "flail", "cover")
        or a tuple ((upper, bend), (upper, bend)) in degrees for (left, right) arms; upper is measured from hanging
        straight down, positive = outward/up; bend is the elbow, positive = forearm keeps rotating up.
- walk: walk-cycle phase in cycles (use distance travelled / stride so feet don't slide); None = standing.
- talk: True -> mouth follows the narration audio of the current scene (px.vo_level); float 0..1 -> fixed opening.
- idle breathing and automatic blinking are always on (pass blink=True/False to force).
- run: True -> bigger steps, bouncier body, pumping arms (use with walk). sit: True -> sitting pose; the seat top
        must be at feet - rig.SEAT * scale (feet stay on the floor in front of the chair).
- jump: 0..1 tucks the legs; squash: (sx, sy) squash and stretch around the feet (e.g. (1.15, 0.85) on landing).
Design is unchanged (black hoodie with yellow bolt, brown hair, black glasses, white sneakers).
"""
import math
from PIL import Image, ImageDraw
import px
import sprite as SP

K = SP.PAL["K"]; B = SP.PAL["B"]; Bb = SP.PAL["b"]; SKN = SP.PAL["S"]; P_ = SP.PAL["P"]; Pp = SP.PAL["p"]
G = SP.PAL["G"]; Gg = SP.PAL["g"]
OX, OY, IW, IH = 10, 12, 52, 60          # sprite rows/cols are offset by (OX, OY) inside a 52x60 image
SH_L, SH_R = (5.5, 23.5), (25.5, 23.5)   # shoulder joints (sprite px)
UP_LEN, FORE_LEN = 4.6, 4.2
SIT_DROP = 5                             # sitting lowers the body 5 sprite px
SEAT = SIT_DROP * 6                      # logical px: put the chair seat top at feet - SEAT * scale

PRESETS = {
    "down":  ((8, 0), (8, 0)),
    "up":    ((160, 0), (160, 0)),
    "point": ((8, 0), (88, 4)),        # right arm straight out to the side
    "point_l": ((88, 4), (8, 0)),
    "shrug": ((55, 75), (55, 75)),
    "hips":  ((50, -120), (50, -120)),
    "pump":  ((8, 0), (120, 70)),
    "cover": ((25, 135), (25, 135)),   # hands up in front of the face-ish (shock)
}

def _arm_angles(arms, t):
    if isinstance(arms, tuple): return arms
    if arms == "wave":
        return ((8, 0), (140, 20 + 30 * math.sin(t * 14)))
    if arms == "flail":
        return ((130 + 30 * math.sin(t * 17), 30 * math.sin(t * 23)), (130 + 30 * math.sin(t * 19 + 2), 30 * math.sin(t * 21 + 1)))
    if arms == "talk":  # small natural gestures while explaining
        a = 18 + 14 * (0.5 + 0.5 * math.sin(t * 3.1)); b = 40 + 30 * (0.5 + 0.5 * math.sin(t * 2.3 + 1))
        return ((10 + 4 * math.sin(t * 2), 0), (a, b))
    return PRESETS.get(arms, PRESETS["down"])

def _body_rows(look, blink, wink, mouth):
    rows = SP.frame(blink=blink, wink=wink, mouth=mouth if mouth in ("smile", "grin", "o") else "smile", look=look)
    if mouth == "talk":  # small open mouth
        rows[17][13:19] = list("SKKKKS"); rows[18][13:19] = list("SKMMKS"); rows[19][14:18] = list("SSSS")
    for y in range(21, 33):
        for x in range(0, 32):
            if x < 6 or x > 25: rows[y][x] = "."
        if y >= 22: rows[y][6] = "K"; rows[y][25] = "K"
    for y in range(36, 46): rows[y] = ["."] * 32
    return rows

_cache = {}
def _body_img(look, blink, wink, mouth):
    key = (look, blink, wink, mouth)
    if key not in _cache: _cache[key] = SP.render(_body_rows(look, blink, wink, mouth), 1)
    return _cache[key]

def _limb(d, pts, w, fill):
    q = [(x + OX, y + OY) for x, y in pts]
    d.line(q, fill=K, width=w + 2)
    for x, y in (q[0], q[-1]): d.ellipse([x - (w + 2) / 2, y - (w + 2) / 2, x + (w + 2) / 2, y + (w + 2) / 2], fill=K)
    d.line(q, fill=fill, width=w)
    for x, y in q[1:-1]: d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=fill)

def _arm(d, sh, side, ang):
    a1, b = ang; a2 = a1 + b
    def v(a, L): return (side * math.sin(math.radians(a)) * L, math.cos(math.radians(a)) * L)
    e = (sh[0] + v(a1, UP_LEN)[0], sh[1] + v(a1, UP_LEN)[1])
    h = (e[0] + v(a2, FORE_LEN)[0], e[1] + v(a2, FORE_LEN)[1])
    _limb(d, [sh, e, h], 4, B)
    x, y = h[0] + OX, h[1] + OY
    d.rectangle([round(x) - 2, round(y) - 1, round(x) + 1, round(y) + 2], fill=K)
    d.rectangle([round(x) - 1, round(y), round(x), round(y) + 1], fill=SKN)

def _leg(d, x0, lift, out, side, hip=36):
    """Front-view leg: pants from the hip down, sneaker at the bottom; lift raises the foot (knee comes up)."""
    foot = 45 - lift
    x1 = x0 + out * side
    top = [(x0, hip), (x0 + 7, hip), (x1 + 7, foot - 3), (x1, foot - 3)]
    d.polygon([(x + OX, y + OY) for x, y in top], fill=P_, outline=K)
    d.line([(x1 + OX + (6 if side < 0 else 1), foot - 4 + OY), (x0 + OX + (6 if side < 0 else 1), hip + 1 + OY)], fill=Pp)
    sx0 = x1 - (2 if side < 0 else 0); sx1 = x1 + 8 + (0 if side < 0 else 2)
    d.rectangle([sx0 + OX, foot - 3 + OY, sx1 + OX, foot + OY], fill=K)
    d.rectangle([sx0 + 1 + OX, foot - 2 + OY, sx1 - 1 + OX, foot - 2 + OY], fill=G)
    d.rectangle([sx0 + 1 + OX, foot - 1 + OY, sx1 - 1 + OX, foot - 1 + OY], fill=Gg)

def frame_img(t, arms="down", walk=None, talk=False, mouth="smile", look=0, blink=None, wink=False, jump=0.0, run=False, sit=False):
    """Returns (RGBA image in sprite pixels, body bob in sprite px)."""
    if blink is None: blink = (t % 3.7) < 0.12
    lvl = px.vo_level(t) if talk is True else (float(talk) if talk else 0.0)
    m = mouth
    if lvl > 0.55: m = "o"
    elif lvl > 0.18: m = "talk"
    im = Image.new("RGBA", (IW, IH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bob = 0; liftL = liftR = 0; outL = outR = 0
    if walk is not None:
        ph = walk % 1.0
        s = math.sin(ph * 2 * math.pi)
        lift = 4 if run else 3
        liftL = round(max(0, s) * lift); liftR = round(max(0, -s) * lift)
        bob = (-2 if run else -1) if abs(s) > 0.5 else 0
        if arms == "down":
            if run: arms = ((25 + 45 * max(0, -s), 80), (25 + 45 * max(0, s), 80))
            else: arms = ((10 + 22 * max(0, -s), 10), (10 + 22 * max(0, s), 10))
    elif jump:
        liftL = liftR = round(3 * jump); outL = outR = 1
    else:
        bob = -1 if (t % 1.6) < 0.8 else 0     # breathing
    hip = 36
    if sit: hip = 36 + SIT_DROP; bob = SIT_DROP + (0 if (t % 1.6) < 0.8 else -1); liftL = liftR = 0
    if not sit: hip = 36 + bob          # legs always start right under the hoodie (no gap when the body bobs)
    _leg(d, 7, liftL, outL, -1, hip); _leg(d, 17, liftR, outR, 1, hip)
    body = _body_img(look, bool(blink), wink, m)
    im.alpha_composite(body.crop((0, 0, 32, 36)), (OX, OY + bob))
    al, ar = _arm_angles(arms, t)
    d2 = ImageDraw.Draw(im)
    _arm(d2, (SH_L[0], SH_L[1] + bob), -1, al); _arm(d2, (SH_R[0], SH_R[1] + bob), 1, ar)
    return im

def bolto_anim(c, cx, feet, t, scale=1, flip=False, squash=None, **kw):
    """Paste animated Bolto with his feet at (cx, feet) in logical coords. Same size as scenes_lib.bolto at scale 1."""
    im = frame_img(t, **kw)
    if scale != 1: im = im.resize((IW * scale, IH * scale), Image.NEAREST)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    fx, fy = (OX + 16) * scale, (OY + 46) * scale    # feet anchor inside the image
    if squash:
        sx, sy = squash
        nw, nh = max(1, round(im.width * sx)), max(1, round(im.height * sy))
        im = im.resize((nw, nh), Image.NEAREST); fx *= sx; fy *= sy
    c.im.paste(im, (round(cx * px.S - fx), round(feet * px.S - fy)), im)

def hop(t, t0, air=0.55, h=300):
    """Jump timing with anticipation and squash/stretch. Returns (dy, squash, state):
    dy = how far above the ground the feet are (logical px, subtract from feet), squash for bolto_anim,
    state in "before", "crouch", "air", "land", "after". Pass jump=1.0 to bolto_anim while state == "air"."""
    u = t - t0
    if u < 0: return 0, None, "before"
    if u < 0.14: return 0, (1.12, 0.86), "crouch"
    if u < 0.14 + air:
        a = (u - 0.14) / air
        return h * 4 * a * (1 - a), ((0.9, 1.1) if a < 0.5 else None), "air"
    if u < 0.30 + air: return 0, (1.2, 0.8), "land"
    return 0, None, "after"
