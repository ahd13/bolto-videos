import os
HERE = os.path.dirname(os.path.abspath(__file__))
import json, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, HERE)
import poses as P
P.piv.update(json.load(open(P.ART + "pivots.json")))
for k in P.piv:
    if k not in P.tex:
        P.tex[k] = Image.open(P.ART + k + ".png").convert("RGBA")
S = P.S


def fig(view, walking, deg=75):
    c = Image.new("RGBA", (190 * S, 210 * S))
    gx, gy = 95, 195
    H = 68
    hip = (gx, gy - H)
    neck = P.add(hip, (0, -50))
    three = view == "34"
    t45 = deg == 45
    hn, hf = ((9, -7) if t45 else (7, -5)) if three else (4, -4)
    fdy = (-5 if t45 else -3) if three else 0  # far foot sits a bit higher (further away)
    if walking:
        near, far = (22, 0, -0.2), (-18, 4, 0.55)
    else:
        near, far = (8, 0, 0), (-5, 0, 0)
    P.place(c, "cape", P.add(neck, (-12, 8)), 0.08)
    for tag, (x, lift, fa), off, dy in (("f", far, hf, fdy), ("n", near, hn, 0)):
        h = (hip[0] + off, hip[1] + (dy if three else 0))
        ank = (gx + x + off * 0.3, gy - P.ANK - lift + dy)
        tr, knee, sr = P.ik(h, ank)
        P.place(c, "thigh_" + tag, h, tr)
        P.place(c, "shin_" + tag, knee, sr)
        P.place(c, "boot_" + tag, ank, fa, 0.85 if three else 1.0, 1.0)
    P.place(c, ("torso45" if t45 else "torso34") if three else "torso", neck, 0)
    P.place(c, ("skirt45" if t45 else "skirt34") if three else "skirt", hip, 0, 1.0, 1.22)
    P.place(c, "watch", P.add(hip, ((20 if t45 else 17) if three else 13, 1)), 0.05)
    hp = P.add(neck, (1, 2))
    p1 = P.add(hp, (-27, -33) if t45 else (-24, -33))
    P.place(c, "pony1", p1, 0.15)
    P.place(c, "pony2", P.add(p1, P.rot((0, 23), 0.15)), 0.2)
    P.place(c, ("head45" if t45 else "head34") if three else "head", hp, 0)
    P.place(c, ("collar45" if t45 else "collar34") if three else "collar", neck, 0)
    return c


PW, PH = 190 * S, 210 * S
sheet = Image.new("RGBA", (PW * 3 + 80, PH * 2 + 60), (44, 36, 64, 255))
d = ImageDraw.Draw(sheet)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
for ci, (view, deg, lab) in enumerate((("side", 90, "90°"), ("34", 75, "75°"), ("34", 45, "45°"))):
    for ri, w in enumerate((False, True)):
        x0, y0 = 20 + ci * (PW + 20), 20 + ri * (PH + 20)
        d.rounded_rectangle((x0, y0, x0 + PW, y0 + PH), 14, fill=(64, 52, 90, 255))
        d.line((x0 + 10, y0 + 195 * S, x0 + PW - 10, y0 + 195 * S), fill=(20, 18, 30, 255), width=4)
        sheet.alpha_composite(fig(view, w, deg), (x0, y0))
    d.text((x0 + 30, 40), lab, fill=(240, 189, 79, 255), font=font)
sheet.convert("RGB").save(HERE + "/../concepts/Morrin turn angles.png")
