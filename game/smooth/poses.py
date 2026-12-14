"""Run key-pose sheet for approval: 4 hand-set poses of Morrin (cut-out rig, FK)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import json, math
from PIL import Image, ImageDraw, ImageFont

ART = HERE + "/godot/art/"
piv = json.load(open(ART + "pivots.json"))
tex = {k: Image.open(ART + k + ".png").convert("RGBA") for k in piv}
S = 2  # texture scale
L1, L2, ANK = 34.0, 30.0, 9.0


def place(canvas, name, pos, ang, sx=1.0, sy=1.0):
    """pos in world units (canvas px / S), ang radians (clockwise, sprite points down at 0)."""
    im = tex[name]
    px, py = piv[name][0] * S, piv[name][1] * S
    if sx != 1.0 or sy != 1.0:
        im = im.resize((max(1, int(im.width * sx)), max(1, int(im.height * sy))), Image.LANCZOS)
        px, py = px * sx, py * sy
    # put pivot at centre of a big square, then rotate
    R = int(math.hypot(max(px, im.width - px), max(py, im.height - py))) + 2
    sq = Image.new("RGBA", (2 * R, 2 * R))
    sq.alpha_composite(im, (int(R - px), int(R - py)))
    sq = sq.rotate(-math.degrees(ang), resample=Image.BICUBIC)
    canvas.alpha_composite(sq, (int(pos[0] * S - R), int(pos[1] * S - R)))


def ik(hip, ankle):
    d = (ankle[0] - hip[0], ankle[1] - hip[1])
    dist = min(math.hypot(*d), L1 + L2 - 0.05)
    base = math.atan2(d[1], d[0])
    cb = max(-1, min(1, (L1 * L1 + dist * dist - L2 * L2) / (2 * L1 * dist)))
    td = base - math.acos(cb)  # knee forward
    knee = (hip[0] + math.cos(td) * L1, hip[1] + math.sin(td) * L1)
    sd = math.atan2(ankle[1] - knee[1], ankle[0] - knee[0])
    return td - math.pi / 2, knee, sd - math.pi / 2


def rot(v, a):
    return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def draw_pose(H, front, back, lean, cape, pony, skirt=0.0):
    """H hip height. front/back: (x, lift, foot_angle) of the near (front) and far (back) leg ankles."""
    W, Ht = 160, 200
    c = Image.new("RGBA", (W * S, Ht * S), (0, 0, 0, 0))
    gx, gy = 70, 185
    hip = (gx, gy - H)
    neck = add(hip, rot((0, -50), lean))
    # back drape
    place(c, "cape", add(neck, rot((-12, 8), lean)), lean + cape)
    legs = []
    for tag, (x, lift, fa), off in (("f", back, -4), ("n", front, 4)):
        h = (hip[0] + off, hip[1])
        ank = (gx + x, gy - ANK - lift)
        tr, knee, sr = ik(h, ank)
        place(c, "thigh_" + tag, h, tr)
        place(c, "shin_" + tag, knee, sr)
        place(c, "boot_" + tag, ank, fa)
    place(c, "torso", neck, lean)
    place(c, "skirt", hip, lean * 0.2 + skirt, 1.0, 1.22)
    place(c, "watch", add(hip, rot((13, 1), lean)), 0.08)
    headp = add(neck, rot((1, 2), lean))
    p1 = add(headp, rot((-24, -33), lean))
    place(c, "pony1", p1, lean + pony)
    place(c, "pony2", add(p1, rot((0, 23), lean + pony)), lean + pony * 1.3)
    place(c, "head", headp, lean)
    place(c, "collar", neck, lean)
    return c


# hand-set key poses for ONE step (the next step swaps legs)
# front = near leg, back = far leg; (x from hip, lift above ground, foot angle)
POSES = [
    ("1", 69, (13, 0, -0.12), (-15, 3, 0.45), 0.07, 0.26, 0.30, -0.02),   # contact
    ("2", 65.5, (5, 0, 0.0), (-11, 15, 0.75), 0.06, 0.30, 0.36, 0.01),   # down
    ("3", 68, (-3, 0, 0.05), (0, 11, 0.45), 0.06, 0.28, 0.32, 0.03),    # passing
    ("4", 71, (-13, 4, 0.5), (12, 7, -0.15), 0.07, 0.24, 0.28, 0.0),    # up (both feet off)
]

panels = []
for label, H, fr, bk, lean, cape, pony, sk in POSES:
    panels.append((label, draw_pose(H, fr, bk, lean, cape, pony, sk)))

PW, PH = 160 * S, 200 * S
sheet = Image.new("RGBA", (PW * 4 + 60, PH + 70), (44, 36, 64, 255))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
except Exception:
    font = ImageFont.load_default()
for i, (label, p) in enumerate(panels):
    x0 = 20 + i * (PW + 7)
    d.rounded_rectangle((x0, 20, x0 + PW, 20 + PH), 14, fill=(64, 52, 90, 255))
    # ground + hip guide
    gy = 20 + 185 * S
    d.line((x0 + 10, gy, x0 + PW - 10, gy), fill=(20, 18, 30, 255), width=4)
    d.line((x0 + 10, 20 + (185 - 69) * S, x0 + PW - 10, 20 + (185 - 69) * S), fill=(110, 95, 140, 255), width=1)
    sheet.alpha_composite(p, (x0, 20))
    d.ellipse((x0 + 14, 30, x0 + 64, 80), fill=(240, 189, 79, 255))
    d.text((x0 + 39, 55), label, fill=(30, 22, 40, 255), font=font, anchor="mm")
sheet.convert("RGB").save(HERE + "/../concepts/Morrin run key poses.png")

# second sheet: an onion-skin strip so he can see the poses flow left to right
strip = Image.new("RGBA", (PW * 2, PH), (44, 36, 64, 255))
for i, (label, p) in enumerate(panels):
    q = p.copy()
    q.putalpha(q.getchannel("A").point(lambda a: int(a * (0.35 + 0.65 * (i == 3)))))
    strip.alpha_composite(q, (60 + i * 26 * S, 0))
strip.convert("RGB").save("/tmp/onion.png")
print("ok")
