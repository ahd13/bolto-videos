"""Echo Forest mini-bosses redrawn in the smooth cut-out style, Morrin for scale."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import cairo, math, json, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, HERE)
import art as A  # palette + helpers (re-running art.py is harmless)
from art import poly, fill_ink, vgrad, hexc, INK, GOLD, GOLD_D
import poses as P

P.piv.update(json.load(open(P.ART + "pivots.json")))
for k in P.piv:
    if k not in P.tex:
        P.tex[k] = Image.open(P.ART + k + ".png").convert("RGBA")

S = 2
PW, PH = 440, 340      # panel in world units
GROUND = 270


def rgrad(cx, cy, r, stops):
    g = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
    for t, col in stops:
        g.add_color_stop_rgba(t, *col)
    return g


def glow(c, x, y, r, col):
    c.set_source(rgrad(x, y, r, [(0, col[:3] + (0.75,)), (1, col[:3] + (0.0,))]))
    c.arc(x, y, r, 0, 6.3); c.fill()


MOSS = hexc('#4f8a3c'); MOSS_D = hexc('#2c5a2a'); MOSS_L = hexc('#8cc45a')
TEAL = hexc('#2f7f7a'); TEAL_D = hexc('#1b4a4a')
BARK = hexc('#5a3b2a'); BARK_D = hexc('#3a2418'); BARK_L = hexc('#7d5638')
COPPER = hexc('#d0703a'); COPPER_D = hexc('#8f4320')
CYAN = hexc('#8fe8ff'); AMBER = hexc('#ffc24a')


# ---------------- 1. Hush Owl (flyer) ----------------
def owl(c):
    # side view, flying toward Morrin (drawn facing right, then mirrored to face left)
    c.save(); c.translate(300, 0); c.scale(-1, 1)
    cx, cy = 150, 140
    # far wing, raised behind
    poly(c, [(cx - 4, cy - 24), (cx - 30, cy - 70), (cx - 70, cy - 98), (cx - 110, cy - 96), (cx - 96, cy - 80), (cx - 112, cy - 72), (cx - 92, cy - 60), (cx - 100, cy - 48), (cx - 60, cy - 36), (cx - 30, cy - 14)])
    fill_ink(c, TEAL_D, lw=2.4, grad=vgrad(cy - 98, cy - 14, [(0, hexc('#2f7a72')), (1, hexc('#163c3c'))]))
    # tail
    poly(c, [(cx - 44, cy + 14), (cx - 86, cy + 26), (cx - 96, cy + 40), (cx - 78, cy + 38), (cx - 84, cy + 50), (cx - 60, cy + 38), (cx - 36, cy + 30)])
    fill_ink(c, TEAL_D, lw=2.2)
    # body
    poly(c, [(cx + 26, cy - 30), (cx + 34, cy - 4), (cx + 22, cy + 28), (cx - 6, cy + 40), (cx - 40, cy + 30), (cx - 50, cy + 8), (cx - 30, cy - 18), (cx, cy - 32)])
    fill_ink(c, TEAL, lw=2.6, grad=vgrad(cy - 32, cy + 40, [(0, hexc('#46a397')), (1, TEAL_D)]))
    # chest feathers (side)
    for row in range(3):
        for k in range(2):
            x = cx + 14 + k * 8 - row * 3; y = cy - 2 + row * 10
            c.arc(x, y, 5.5, 0, math.pi); c.set_source_rgba(*hexc('#e8c27a')); c.fill_preserve()
            c.set_source_rgba(*INK); c.set_line_width(1.1); c.stroke()
    # talons reaching forward
    c.set_source_rgba(*INK); c.set_line_width(3.2)
    for k in (-1, 0, 1):
        c.move_to(cx + 8, cy + 34); c.curve_to(cx + 20, cy + 46, cx + 30 + k * 4, cy + 50, cx + 38 + k * 5, cy + 48 + k * 3); c.stroke()
    # head
    poly(c, [(cx + 4, cy - 32), (cx + 6, cy - 56), (cx + 26, cy - 66), (cx + 46, cy - 58), (cx + 52, cy - 40), (cx + 44, cy - 24), (cx + 24, cy - 20)])
    fill_ink(c, TEAL, lw=2.6, grad=vgrad(cy - 66, cy - 20, [(0, hexc('#55b3a6')), (1, TEAL)]))
    poly(c, [(cx + 10, cy - 56), (cx + 4, cy - 84), (cx + 24, cy - 62)], smooth=False); fill_ink(c, TEAL_D, lw=2.2)
    # facial disc + gear eye
    c.arc(cx + 34, cy - 42, 15, 0, 6.3); c.set_source_rgba(*hexc('#7cc8bb')); c.fill()
    ex, ey = cx + 36, cy - 43
    glow(c, ex, ey, 22, AMBER)
    for k in range(8):
        c.save(); c.translate(ex, ey); c.rotate(k / 8 * math.tau); c.rectangle(-2, -12, 4, 4); c.restore()
    c.set_source_rgba(*GOLD); c.fill()
    c.arc(ex, ey, 9.5, 0, 6.3); fill_ink(c, GOLD, lw=1.8)
    c.arc(ex, ey, 5.6, 0, 6.3); c.set_source_rgba(*AMBER); c.fill()
    c.arc(ex + 1.5, ey, 2.6, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    # hooked beak
    poly(c, [(cx + 48, cy - 38), (cx + 60, cy - 34), (cx + 56, cy - 24), (cx + 48, cy - 30)]); fill_ink(c, GOLD, lw=1.6)
    # near wing, swept back
    pts = [(cx + 8, cy - 18), (cx - 20, cy - 34), (cx - 64, cy - 30), (cx - 104, cy - 10), (cx - 120, cy + 6), (cx - 96, cy + 4), (cx - 104, cy + 18), (cx - 78, cy + 12), (cx - 80, cy + 26), (cx - 50, cy + 16), (cx - 14, cy + 10)]
    poly(c, pts)
    fill_ink(c, TEAL, lw=2.6, grad=vgrad(cy - 34, cy + 26, [(0, hexc('#4aa79a')), (1, TEAL_D)]))
    c.set_source_rgba(*COPPER); c.set_line_width(2.2)
    for k in range(4):
        x0 = cx - 18 - k * 22
        c.move_to(x0, cy - 26 + k * 2); c.curve_to(x0 - 8, cy - 12, x0 - 12, cy, x0 - 18, cy + 10 - k); c.stroke()
    c.restore()


# ---------------- 2. Reed Piper (ranged) ----------------
def piper(c):
    cx = 150
    # reeds bundle body
    for k in range(-4, 5):
        x = cx + k * 5
        top = 70 + abs(k) * 6
        c.move_to(x, GROUND); c.curve_to(x + k * 1.5, 200, x - k, 140, x + k * 2.2, top)
        c.set_line_width(9); c.set_source_rgba(*INK); c.stroke_preserve()
        c.set_line_width(6); c.set_source_rgba(*(MOSS_L if k % 2 else MOSS)); c.stroke()
    # leaf cloak
    poly(c, [(cx - 30, 118), (cx, 106), (cx + 30, 118), (cx + 38, 168), (cx + 26, 196), (cx + 14, 184), (cx, 204), (cx - 14, 186), (cx - 28, 198), (cx - 40, 168)])
    fill_ink(c, MOSS_D, lw=2.4, grad=vgrad(104, 212, [(0, MOSS), (1, MOSS_D)]))
    c.set_source_rgba(*MOSS_L); c.set_line_width(1.6)
    for k in (-16, 0, 16):
        c.move_to(cx + k, 118); c.curve_to(cx + k + 3, 140, cx + k - 3, 165, cx + k, 186); c.stroke()
    # wooden mask face
    poly(c, [(cx - 22, 66), (cx, 58), (cx + 22, 66), (cx + 24, 92), (cx, 108), (cx - 24, 92)])
    fill_ink(c, BARK_L, lw=2.4, grad=vgrad(58, 108, [(0, hexc('#a77a52')), (1, BARK)]))
    for sgn in (-1, 1):
        glow(c, cx + sgn * 9, 82, 12, CYAN)
        c.arc(cx + sgn * 9, 82, 4.5, 0, 6.3); c.set_source_rgba(*INK); c.fill()
        c.arc(cx + sgn * 9, 82, 2, 0, 6.3); c.set_source_rgba(*CYAN); c.fill()
    # brass pipe held to the mask
    c.save(); c.translate(cx + 6, 100); c.rotate(-0.55)
    c.rectangle(0, -4, 78, 8); fill_ink(c, GOLD, lw=2)
    for k in range(4):
        c.arc(18 + k * 14, 0, 2, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    c.move_to(78, -4); c.line_to(92, -10); c.line_to(92, 10); c.line_to(78, 4); c.close_path(); fill_ink(c, GOLD, lw=2)
    c.restore()
    # floating notes (waves)
    for k, (x, y) in enumerate([(232, 30), (256, 58), (222, 74)]):
        glow(c, x, y, 16, CYAN)
        c.arc(x, y + 6, 5, 0, 6.3); c.set_source_rgba(*hexc('#e8fbff')); c.fill_preserve()
        c.set_source_rgba(*INK); c.set_line_width(1.5); c.stroke()
        c.move_to(x + 5, y + 6); c.line_to(x + 5, y - 10); c.line_to(x + 11, y - 6); c.stroke()


# ---------------- 3. Mossback (tank) ----------------
def tortoise(c):
    cx = 150
    # legs
    for x in (cx - 70, cx - 30, cx + 30, cx + 62):
        poly(c, [(x - 13, 232), (x + 13, 232), (x + 15, GROUND), (x - 15, GROUND)], smooth=False)
        fill_ink(c, hexc('#6a6a50'), lw=2.4)
        c.set_source_rgba(*INK)
        for k in (-8, 0, 8):
            c.arc(x + k, GROUND - 2, 3, math.pi, 0); c.fill()
    # head (brass, small, forward)
    poly(c, [(cx + 92, 200), (cx + 128, 196), (cx + 142, 212), (cx + 130, 228), (cx + 96, 226)])
    fill_ink(c, hexc('#8a8a66'), lw=2.4, grad=vgrad(196, 228, [(0, hexc('#a7a37a')), (1, hexc('#5f5f46'))]))
    glow(c, cx + 126, 208, 14, AMBER)
    c.arc(cx + 126, 208, 3.6, 0, 6.3); c.set_source_rgba(*AMBER); c.fill()
    # shell
    poly(c, [(cx - 112, 226), (cx - 96, 160), (cx - 50, 122), (cx + 10, 112), (cx + 66, 128), (cx + 104, 170), (cx + 112, 226)])
    fill_ink(c, hexc('#6b5a3a'), lw=2.8, grad=vgrad(112, 226, [(0, hexc('#8a7448')), (1, hexc('#4a3c26'))]))
    # brass plates
    c.set_source_rgba(*GOLD_D); c.set_line_width(2.4)
    for x0, x1 in ((-70, -40), (-20, 20), (40, 72)):
        c.move_to(cx + x0, 220); c.curve_to(cx + x0 + 6, 180, cx + x1 - 6, 160, cx + x1, 140); c.stroke()
    c.set_source_rgba(*GOLD); c.set_line_width(4)
    c.move_to(cx - 110, 222); c.line_to(cx + 110, 222); c.stroke()
    # moss blanket + ferns + small tree
    poly(c, [(cx - 98, 166), (cx - 56, 126), (cx + 8, 114), (cx + 66, 130), (cx + 98, 166), (cx + 60, 156), (cx + 20, 164), (cx - 20, 154), (cx - 60, 166)])
    fill_ink(c, MOSS, lw=2.2, grad=vgrad(114, 166, [(0, MOSS_L), (1, MOSS)]))
    c.set_source_rgba(*INK); c.set_line_width(11)
    c.move_to(cx - 10, 122); c.line_to(cx - 14, 72); c.stroke_preserve()
    c.set_source_rgba(*BARK); c.set_line_width(7); c.stroke()
    for (x, y, r) in ((cx - 14, 66, 22), (cx - 30, 78, 15), (cx + 4, 78, 16)):
        c.arc(x, y, r, 0, 6.3); fill_ink(c, MOSS, lw=2.2, grad=vgrad(y - r, y + r, [(0, MOSS_L), (1, MOSS_D)]))
    for x in (cx - 70, cx + 50, cx + 72):
        c.set_source_rgba(*MOSS_L); c.set_line_width(2.4)
        for k in (-1, 0, 1):
            c.move_to(x, 150); c.curve_to(x + k * 6, 138, x + k * 12, 132, x + k * 16, 128); c.stroke()


# ---------------- 4. Thorn Fox (melee) ----------------
def fox(c):
    cx = 150
    G = GROUND
    # bushy tail with thorns
    poly(c, [(cx - 44, G - 42), (cx - 84, G - 50), (cx - 118, G - 78), (cx - 126, G - 112), (cx - 104, G - 96), (cx - 92, G - 72), (cx - 60, G - 58)])
    fill_ink(c, hexc('#3f6a2a'), lw=2.6, grad=vgrad(G - 112, G - 42, [(0, hexc('#6a9a3a')), (1, hexc('#2f5222'))]))
    for (x, y, a) in ((cx - 70, G - 56, -2.0), (cx - 94, G - 68, -2.3), (cx - 112, G - 92, -2.7), (cx - 120, G - 108, -3.0), (cx - 84, G - 52, 1.2), (cx - 104, G - 80, 1.0)):
        c.save(); c.translate(x, y); c.rotate(a)
        poly(c, [(-3, 0), (3, 0), (0, -11)], smooth=False); fill_ink(c, hexc('#d8e08a'), lw=1.3); c.restore()
    # far legs
    for x in (cx - 26, cx + 42):
        poly(c, [(x - 5, G - 30), (x + 5, G - 30), (x + 6, G), (x - 6, G)], smooth=False); fill_ink(c, COPPER_D, lw=2.2)
    # body, low and long
    poly(c, [(cx - 48, G - 36), (cx - 44, G - 60), (cx - 10, G - 70), (cx + 40, G - 70), (cx + 66, G - 60), (cx + 68, G - 36), (cx + 40, G - 26), (cx - 20, G - 24)])
    fill_ink(c, COPPER, lw=2.6, grad=vgrad(G - 70, G - 24, [(0, hexc('#ee9a5a')), (1, COPPER_D)]))
    c.set_source_rgba(*hexc('#f6e3c4'))
    poly(c, [(cx + 30, G - 36), (cx + 62, G - 42), (cx + 58, G - 28), (cx + 36, G - 26)]); c.fill()
    c.set_source_rgba(*GOLD_D); c.set_line_width(2)
    for x in (cx - 18, cx + 4, cx + 26):
        c.move_to(x, G - 66); c.curve_to(x - 3, G - 50, x - 3, G - 40, x - 2, G - 28); c.stroke()
    # near legs (crouched, ready to pounce)
    for x, k in ((cx - 14, -6), (cx + 54, 4)):
        poly(c, [(x - 6, G - 32), (x + 6, G - 32), (x + 7 + k, G), (x - 7 + k, G)], smooth=False); fill_ink(c, COPPER, lw=2.2)
        c.set_source_rgba(*INK); c.arc(x + k, G - 2, 6, math.pi, 0); c.fill()
    # head, big, low and forward
    poly(c, [(cx + 56, G - 58), (cx + 66, G - 86), (cx + 72, G - 110), (cx + 86, G - 90), (cx + 100, G - 88), (cx + 106, G - 108), (cx + 112, G - 84), (cx + 140, G - 66), (cx + 112, G - 52), (cx + 80, G - 46)])
    fill_ink(c, COPPER, lw=2.6, grad=vgrad(G - 110, G - 46, [(0, hexc('#f2a060')), (1, COPPER_D)]))
    poly(c, [(cx + 98, G - 66), (cx + 140, G - 66), (cx + 112, G - 52)]); c.set_source_rgba(*hexc('#f6e3c4')); c.fill()
    c.arc(cx + 140, G - 66, 3.5, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    glow(c, cx + 100, G - 76, 14, hexc('#ff5a4a'))
    poly(c, [(cx + 92, G - 76), (cx + 106, G - 81), (cx + 104, G - 72)], smooth=False); c.set_source_rgba(*hexc('#ff6a4a')); c.fill()
    for x0 in (cx + 72, cx + 100):
        poly(c, [(x0 - 3, G - 92), (x0 + 2, G - 106), (x0 + 6, G - 90)], smooth=False); c.set_source_rgba(*hexc('#5a2a1a')); c.fill()


# ---------------- 5. Root Lurker (ambusher) ----------------
def stump(c):
    cx = 150
    # roots bursting from the ground
    for k, (x0, x1, h) in enumerate([(-90, -120, 80), (-60, -70, 120), (60, 80, 110), (90, 128, 70), (-20, -30, 60), (30, 40, 70)]):
        c.set_line_width(13 - k); c.set_source_rgba(*INK)
        c.move_to(cx + x0, GROUND); c.curve_to(cx + x0, GROUND - h * 0.6, cx + x1, GROUND - h * 0.7, cx + x1, GROUND - h); c.stroke_preserve()
        c.set_line_width(9 - k); c.set_source_rgba(*BARK_L); c.stroke()
    # dirt burst
    c.set_source_rgba(*hexc('#4a3426'))
    for k in range(9):
        c.arc(cx - 80 + k * 20, GROUND - 4 - (k % 3) * 4, 9, 0, 6.3); c.fill()
    # hollow stump body
    poly(c, [(cx - 60, GROUND), (cx - 56, 170), (cx - 48, 112), (cx - 30, 100), (cx - 10, 108), (cx + 6, 96), (cx + 28, 104), (cx + 46, 100), (cx + 56, 140), (cx + 62, GROUND)])
    fill_ink(c, BARK, lw=2.8, grad=vgrad(96, GROUND, [(0, BARK_L), (1, BARK_D)]))
    c.set_source_rgba(*BARK_D); c.set_line_width(2)
    for x in (-40, -14, 14, 40):
        c.move_to(cx + x, 120); c.curve_to(cx + x - 3, 170, cx + x + 3, 210, cx + x, GROUND - 4); c.stroke()
    # hollow with many eyes
    poly(c, [(cx - 30, 160), (cx, 140), (cx + 30, 158), (cx + 34, 200), (cx, 222), (cx - 32, 202)])
    fill_ink(c, hexc('#120d10'), lw=2.4)
    for (x, y, r) in ((cx - 12, 168, 6), (cx + 12, 172, 5), (cx, 190, 7), (cx - 18, 198, 4), (cx + 18, 200, 4), (cx + 2, 160, 3.5)):
        glow(c, x, y, r * 2.6, AMBER)
        c.arc(x, y, r, 0, 6.3); c.set_source_rgba(*AMBER); c.fill()
        c.arc(x, y, r * 0.4, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    # echo rings (you hear it first)
    c.set_source_rgba(*CYAN[:3], 0.5); c.set_line_width(2.5)
    for r in (100, 120):
        c.arc(cx, GROUND, r, math.pi * 1.1, math.pi * 1.35); c.stroke()
        c.arc(cx, GROUND, r, math.pi * 1.65, math.pi * 1.9); c.stroke()
    # moss cap
    poly(c, [(cx - 50, 108), (cx - 30, 98), (cx - 8, 106), (cx + 8, 94), (cx + 30, 102), (cx + 48, 100), (cx + 40, 114), (cx - 44, 118)])
    fill_ink(c, MOSS, lw=2, grad=vgrad(94, 118, [(0, MOSS_L), (1, MOSS)]))


def panel(fn, label, morrin_x, flip=False):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW * S, PH * S)
    c = cairo.Context(surf)
    c.scale(S, S)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.translate(0, 50)
    c.set_source(vgrad(-50, PH, [(0, hexc('#1e3a3a')), (0.7, hexc('#2c5446')), (1, hexc('#3a5a3a'))])); c.paint()
    for x, h in ((90, 240), (380, 260), (300, 190)):
        c.set_source_rgba(*hexc('#183030', 0.8)); c.rectangle(x, GROUND - h, 16, h); c.fill()
    c.set_source_rgba(*hexc('#24331f')); c.rectangle(0, GROUND, PW, PH); c.fill()
    c.set_source_rgba(*INK); c.rectangle(0, GROUND - 1, PW, 3); c.fill()
    c.save(); sc = 0.85; c.translate(70 - 150 * sc + 150, GROUND * (1 - sc)); c.scale(sc, sc); fn(c); c.restore()
    im = Image.frombuffer("RGBA", (PW * S, PH * S), bytes(surf.get_data()), "raw", "BGRA", 0, 1).copy()
    return im


def morrin_small():
    """Morrin standing (45-degree parts) at the same world scale as the panels."""
    c = Image.new("RGBA", (120 * S, 200 * S))
    gx, gy = 60, 190
    hip = (gx, gy - 67); neck = P.add(hip, (0, -50))
    P.place(c, "cape", P.add(neck, (-12, 8)), 0.06)
    for tag, x, off, dy in (("f", -6, -7, -5), ("n", 8, 9, 0)):
        h = (hip[0] + off, hip[1] + dy)
        ank = (gx + x + off * 0.3, gy - P.ANK + dy)
        tr, knee, sr = P.ik(h, ank)
        P.place(c, "thigh_" + tag, h, tr); P.place(c, "shin_" + tag, knee, sr); P.place(c, "boot_" + tag, ank, 0, 0.85, 1)
    P.place(c, "torso45", neck, 0); P.place(c, "skirt45", hip, 0, 1.0, 1.22)
    P.place(c, "watch", P.add(hip, (20, 1)), 0.05)
    hp = P.add(neck, (1, 2)); p1 = P.add(hp, (-27, -33))
    P.place(c, "pony1", p1, 0.15); P.place(c, "pony2", P.add(p1, P.rot((0, 23), 0.15)), 0.2)
    P.place(c, "head45", hp, 0); P.place(c, "collar45", neck, 0)
    return c


ms = morrin_small()
specs = [(owl, "1"), (piper, "2"), (tortoise, "3"), (fox, "4"), (stump, "5")]
sheet = Image.new("RGBA", (PW * S * 3 + 80, PH * S * 2 + 60), (44, 36, 64, 255))
d = ImageDraw.Draw(sheet)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
for i, (fn, lab) in enumerate(specs):
    im = panel(fn, lab, 0)
    x0 = 20 + (i % 3) * (PW * S + 20); y0 = 20 + (i // 3) * (PH * S + 20)
    sheet.alpha_composite(im, (x0, y0))
    # Morrin for scale, small, bottom-left corner of each panel
    sheet.alpha_composite(ms, (x0 - 10, y0 + (GROUND + 50 - 190) * S + 2))
    d.ellipse((x0 + PW * S - 70, y0 + 14, x0 + PW * S - 20, y0 + 64), fill=(240, 189, 79, 255))
    d.text((x0 + PW * S - 45, y0 + 39), lab, fill=(30, 22, 40, 255), font=font, anchor="mm")
# last slot: Morrin alone with the umbrella note
x0 = 20 + 2 * (PW * S + 20); y0 = 20 + PH * S + 20
d.rounded_rectangle((x0, y0, x0 + PW * S, y0 + PH * S), 16, fill=(56, 46, 80, 255))
big = ms.resize((int(ms.width * 1.55), int(ms.height * 1.55)), Image.LANCZOS)
sheet.alpha_composite(big, (x0 + (PW * S - big.width) // 2, y0 + 10))
sheet.convert("RGB").save(HERE + "/../concepts/Echo Forest mini-bosses smooth.png")
print("ok")
