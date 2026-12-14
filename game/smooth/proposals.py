"""Look proposals: current vs coat-to-hip vs coat-to-mid-thigh, standing + running."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import json, math, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, HERE)
import poses as P  # reuses place/ik/rot/add + textures

ART = P.ART
P.piv.update(json.load(open(ART + "pivots.json")))
for k in P.piv:
    if k not in P.tex:
        P.tex[k] = Image.open(ART + k + ".png").convert("RGBA")
S = P.S


def darker(name, f=0.62):
    im = P.tex[name]
    r, g, b, a = im.split()
    r, g, b = (ch.point(lambda v: int(v * f)) for ch in (r, g, b))
    P.tex[name + "_far"] = Image.merge("RGBA", (r, g, b, a))
    P.piv[name + "_far"] = P.piv[name]


darker("upper"); darker("fore")


def arm(c, sh, up, el, far=False):
    sfx = "_far" if far else ""
    P.place(c, "upper" + sfx, sh, up)
    elbow = P.add(sh, P.rot((0, 21), up))
    P.place(c, "fore" + sfx, elbow, up + el)


def figure(style, running):
    W, Ht = 190, 210
    c = Image.new("RGBA", (W * S, Ht * S))
    gx, gy = 95, 195
    if style == "current":
        H, lean = (70, 0.065) if running else (67, 0.0)
        front, back = ((12, 7, -0.15), (-13, 4, 0.5)) if running else ((7, 0, 0), (-6, 0, 0))
    else:
        H, lean = (66, 0.0) if running else (67, 0.0)
        front, back = ((21, 0, -0.18), (-20, 14, 0.75)) if running else ((7, 0, 0), (-6, 0, 0))
    hip = (gx, gy - H)
    neck = P.add(hip, P.rot((0, -50), lean))
    sh_n = P.add(neck, P.rot((3, 11), lean))
    sh_f = P.add(neck, P.rot((-3, 10), lean))
    if style == "current":
        P.place(c, "cape", P.add(neck, P.rot((-12, 8), lean)), lean + (0.32 if running else 0.08))
    else:
        P.place(c, "longcape", P.add(neck, P.rot((-10, 4), lean)), lean + (0.62 if running else 0.12))
        if running:
            arm(c, sh_f, -0.55, -1.35, far=True)   # far arm forward, bent
        else:
            arm(c, sh_f, 0.05, -0.1, far=True)
    for tag, (x, lift, fa), off in (("f", back, -4), ("n", front, 4)):
        h = (hip[0] + off, hip[1])
        ank = (gx + x, gy - P.ANK - lift)
        tr, knee, sr = P.ik(h, ank)
        P.place(c, "thigh_" + tag, h, tr)
        P.place(c, "shin_" + tag, knee, sr)
        P.place(c, "boot_" + tag, ank, fa)
    if style == "current":
        P.place(c, "torso", neck, lean)
        P.place(c, "skirt", hip, lean * 0.2, 1.0, 1.22)
        P.place(c, "watch", P.add(hip, P.rot((13, 1), lean)), 0.1)
    elif style == "hip":
        P.place(c, "torso_short", neck, lean)
        P.place(c, "watch", P.add(neck, P.rot((14, 47), lean)), 0.25 if running else 0.05)
    else:  # mid thigh
        P.place(c, "torso", neck, lean)
        P.place(c, "skirt", hip, -0.05 if running else 0.0, 1.0, 0.62)
        P.place(c, "watch", P.add(hip, P.rot((13, 1), lean)), 0.25 if running else 0.05)
    headp = P.add(neck, P.rot((1, 2), lean))
    p1 = P.add(headp, P.rot((-24, -33), lean))
    pony = 0.45 if running else 0.15
    P.place(c, "pony1", p1, lean + pony)
    P.place(c, "pony2", P.add(p1, P.rot((0, 23), lean + pony)), lean + pony * 1.3)
    P.place(c, "head", headp, lean)
    P.place(c, "collar", neck, lean)
    if style != "current":
        if running:
            arm(c, sh_n, 0.75, -0.9)   # near arm swung back, bent
        else:
            arm(c, sh_n, -0.05, -0.1)
    return c


cols = [("1", "current"), ("2", "hip"), ("3", "mid")]
PW, PH = 190 * S, 210 * S
sheet = Image.new("RGBA", (PW * 3 + 80, PH * 2 + 60), (44, 36, 64, 255))
d = ImageDraw.Draw(sheet)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
for ci, (label, style) in enumerate(cols):
    x0 = 20 + ci * (PW + 20)
    for ri, running in enumerate((False, True)):
        y0 = 20 + ri * (PH + 20)
        d.rounded_rectangle((x0, y0, x0 + PW, y0 + PH), 14, fill=(64, 52, 90, 255) if ci else (52, 44, 70, 255))
        gy = y0 + 195 * S
        d.line((x0 + 10, gy, x0 + PW - 10, gy), fill=(20, 18, 30, 255), width=4)
        sheet.alpha_composite(figure(style, running), (x0, y0))
    d.ellipse((x0 + 14, 30, x0 + 64, 80), fill=(240, 189, 79, 255))
    d.text((x0 + 39, 55), label, fill=(30, 22, 40, 255), font=font, anchor="mm")
sheet.convert("RGB").save(HERE + "/../concepts/Morrin look proposals.png")
print("ok")
