"""Echo Forest mini-bosses as cut-out parts (art faces RIGHT). Each part: PNG + pivot in pivots.json."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import cairo, math, json
from PIL import Image
from art import hexc, INK, GOLD, GOLD_D, poly, fill_ink, vgrad

OUT = HERE + "/godot/art/"
S = 2
piv = json.load(open(OUT + "pivots.json"))
G = 270

TEAL = hexc('#2f7f7a'); TEAL_D = hexc('#1b4a4a'); TEAL_L = hexc('#5cc0b0')
MOSS = hexc('#4f8a3c'); MOSS_D = hexc('#2c5a2a'); MOSS_L = hexc('#8cc45a')
BARK = hexc('#5a3b2a'); BARK_D = hexc('#3a2418'); BARK_L = hexc('#8a603e')
COPPER = hexc('#d0703a'); COPPER_D = hexc('#8f4320'); COPPER_L = hexc('#f4a466')
CREAM = hexc('#f6e3c4')
CYAN = hexc('#8fe8ff'); AMBER = hexc('#ffc24a')
STONE = hexc('#7a7a5c'); STONE_D = hexc('#4f4f3a')


def rgrad(x, y, r, col):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col[:3], 0.75); g.add_color_stop_rgba(1, *col[:3], 0)
    return g


def glow(c, x, y, r, col):
    c.set_source(rgrad(x, y, r, col)); c.arc(x, y, r, 0, 6.3); c.fill()


def rim(c, pts, col, w=2.0):
    c.set_source_rgba(*col); c.set_line_width(w)
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.stroke()


def export(name, fn, pivot, W=340, H=320):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * S, H * S)
    c = cairo.Context(surf); c.scale(S, S); c.translate(20, 20)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    fn(c)
    im = Image.frombuffer("RGBA", (W * S, H * S), bytes(surf.get_data()), "raw", "BGRa", 0, 1).copy()
    bb = im.getchannel("A").getbbox()
    bb = (max(0, bb[0] - 4), max(0, bb[1] - 4), min(W * S, bb[2] + 4), min(H * S, bb[3] + 4))
    im = im.crop(bb)
    im.save(OUT + name + ".png")
    white = Image.new("RGBA", im.size, (255, 255, 255, 255)); white.putalpha(im.getchannel("A"))
    white.save(OUT + name + "_flash.png")
    p = [(pivot[0] + 20) - bb[0] / S, (pivot[1] + 20) - bb[1] / S]
    piv[name] = p; piv[name + "_flash"] = p


# =============== OWL (centre 150,140) ===============
cx, cy = 150, 140


def owl_farwing(c):
    pts = [(cx - 4, cy - 24), (cx - 30, cy - 70), (cx - 70, cy - 98), (cx - 110, cy - 96), (cx - 96, cy - 80), (cx - 112, cy - 72), (cx - 92, cy - 60), (cx - 100, cy - 48), (cx - 60, cy - 36), (cx - 30, cy - 14)]
    poly(c, pts); fill_ink(c, TEAL_D, lw=2.4, grad=vgrad(cy - 98, cy - 14, [(0, hexc('#2f7a72')), (1, hexc('#163c3c'))]))
    c.set_source_rgba(*COPPER_D); c.set_line_width(1.8)
    for k in range(3):
        x0 = cx - 40 - k * 20
        c.move_to(x0, cy - 70 + k * 6); c.curve_to(x0 - 6, cy - 56, x0 - 8, cy - 46, x0 - 12, cy - 38); c.stroke()


def owl_tail(c):
    poly(c, [(cx - 40, cy + 12), (cx - 86, cy + 26), (cx - 98, cy + 42), (cx - 78, cy + 38), (cx - 86, cy + 52), (cx - 60, cy + 40), (cx - 34, cy + 30)])
    fill_ink(c, TEAL_D, lw=2.2, grad=vgrad(cy + 12, cy + 52, [(0, TEAL), (1, TEAL_D)]))
    c.set_source_rgba(*COPPER); c.set_line_width(1.6)
    c.move_to(cx - 50, cy + 22); c.line_to(cx - 86, cy + 40); c.stroke()


def owl_body(c):
    poly(c, [(cx + 26, cy - 30), (cx + 34, cy - 4), (cx + 22, cy + 28), (cx - 6, cy + 40), (cx - 40, cy + 30), (cx - 50, cy + 8), (cx - 30, cy - 18), (cx, cy - 32)])
    fill_ink(c, TEAL, lw=2.6, grad=vgrad(cy - 32, cy + 40, [(0, hexc('#46a397')), (1, TEAL_D)]))
    for row in range(4):
        for k in range(2):
            x = cx + 14 + k * 8 - row * 3; y = cy - 6 + row * 10
            c.arc(x, y, 5.5, 0, math.pi); c.set_source_rgba(*hexc('#e8c27a')); c.fill_preserve()
            c.set_source_rgba(*INK); c.set_line_width(1.1); c.stroke()
    # brass rivets
    for (x, y) in ((cx - 30, cy + 10), (cx - 18, cy + 24), (cx - 34, cy - 4)):
        c.arc(x, y, 2.2, 0, 6.3); c.set_source_rgba(*GOLD); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(3.2)
    for k in (-1, 0, 1):
        c.move_to(cx + 8, cy + 34); c.curve_to(cx + 18, cy + 44, cx + 26 + k * 4, cy + 50, cx + 34 + k * 5, cy + 50 + k * 3); c.stroke()
    c.set_source_rgba(*GOLD); c.set_line_width(4)
    c.move_to(cx + 4, cy + 30); c.line_to(cx + 12, cy + 38); c.stroke()


def owl_head(c):
    poly(c, [(cx + 4, cy - 32), (cx + 6, cy - 56), (cx + 26, cy - 66), (cx + 46, cy - 58), (cx + 52, cy - 40), (cx + 44, cy - 24), (cx + 24, cy - 20)])
    fill_ink(c, TEAL, lw=2.6, grad=vgrad(cy - 66, cy - 20, [(0, hexc('#55b3a6')), (1, TEAL)]))
    rim(c, [(cx + 10, cy - 56), (cx + 26, cy - 63), (cx + 44, cy - 56)], TEAL_L, 2.0)
    poly(c, [(cx + 10, cy - 56), (cx + 4, cy - 84), (cx + 24, cy - 62)], smooth=False); fill_ink(c, TEAL_D, lw=2.2)
    c.arc(cx + 34, cy - 42, 15, 0, 6.3); c.set_source_rgba(*hexc('#7cc8bb')); c.fill()
    ex, ey = cx + 36, cy - 43
    glow(c, ex, ey, 22, AMBER)
    for k in range(8):
        c.save(); c.translate(ex, ey); c.rotate(k / 8 * math.tau); c.rectangle(-2, -12, 4, 4); c.restore()
    c.set_source_rgba(*GOLD); c.fill()
    c.arc(ex, ey, 9.5, 0, 6.3); fill_ink(c, GOLD, lw=1.8)
    c.arc(ex, ey, 5.6, 0, 6.3); c.set_source_rgba(*AMBER); c.fill()
    c.arc(ex + 1.5, ey, 2.6, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    c.arc(ex - 1.5, ey - 2, 1.2, 0, 6.3); c.set_source_rgba(1, 1, 1, 1); c.fill()
    poly(c, [(cx + 48, cy - 38), (cx + 60, cy - 34), (cx + 56, cy - 24), (cx + 48, cy - 30)]); fill_ink(c, GOLD, lw=1.6)


def owl_wing(c):
    pts = [(cx + 8, cy - 18), (cx - 20, cy - 34), (cx - 64, cy - 30), (cx - 104, cy - 10), (cx - 120, cy + 6), (cx - 96, cy + 4), (cx - 104, cy + 18), (cx - 78, cy + 12), (cx - 80, cy + 26), (cx - 50, cy + 16), (cx - 14, cy + 10)]
    poly(c, pts); fill_ink(c, TEAL, lw=2.6, grad=vgrad(cy - 34, cy + 26, [(0, hexc('#4aa79a')), (1, TEAL_D)]))
    rim(c, [(cx - 10, cy - 30), (cx - 60, cy - 27), (cx - 100, cy - 8)], TEAL_L, 2.0)
    c.set_source_rgba(*COPPER); c.set_line_width(2.2)
    for k in range(4):
        x0 = cx - 18 - k * 22
        c.move_to(x0, cy - 26 + k * 2); c.curve_to(x0 - 8, cy - 12, x0 - 12, cy, x0 - 18, cy + 10 - k); c.stroke()


export("p_owl_farwing", owl_farwing, (cx - 4, cy - 24))
export("p_owl_tail", owl_tail, (cx - 38, cy + 20))
export("p_owl_body", owl_body, (cx, cy))
export("p_owl_head", owl_head, (cx + 16, cy - 28))
export("p_owl_wing", owl_wing, (cx + 4, cy - 16))

# =============== FOX (feet on G, centre x 150) ===============
fx = 150


def fox_tail(c):
    poly(c, [(fx - 40, G - 42), (fx - 84, G - 50), (fx - 118, G - 78), (fx - 126, G - 112), (fx - 104, G - 96), (fx - 92, G - 72), (fx - 60, G - 58)])
    fill_ink(c, hexc('#3f6a2a'), lw=2.6, grad=vgrad(G - 112, G - 42, [(0, hexc('#6a9a3a')), (1, hexc('#2f5222'))]))
    for (x, y, a) in ((fx - 70, G - 56, -2.0), (fx - 94, G - 68, -2.3), (fx - 112, G - 92, -2.7), (fx - 120, G - 108, -3.0), (fx - 84, G - 52, 1.2), (fx - 104, G - 80, 1.0)):
        c.save(); c.translate(x, y); c.rotate(a)
        poly(c, [(-3, 0), (3, 0), (0, -11)], smooth=False); fill_ink(c, hexc('#d8e08a'), lw=1.3); c.restore()


def fox_leg(col):
    def fn(c):
        poly(c, [(-6, 0), (6, 0), (5, 30), (-5, 30)], smooth=False); fill_ink(c, col, lw=2.2)
        c.set_source_rgba(*INK); c.arc(1, 30, 6.5, math.pi, 0); c.fill()
    return fn


def fox_body(c):
    poly(c, [(fx - 48, G - 36), (fx - 44, G - 60), (fx - 10, G - 70), (fx + 40, G - 70), (fx + 66, G - 60), (fx + 68, G - 36), (fx + 40, G - 26), (fx - 20, G - 24)])
    fill_ink(c, COPPER, lw=2.6, grad=vgrad(G - 70, G - 24, [(0, hexc('#ee9a5a')), (1, COPPER_D)]))
    rim(c, [(fx - 40, G - 62), (fx - 8, G - 69), (fx + 40, G - 69)], COPPER_L, 2.2)
    c.set_source_rgba(*CREAM); poly(c, [(fx + 30, G - 36), (fx + 62, G - 42), (fx + 58, G - 28), (fx + 36, G - 26)]); c.fill()
    c.set_source_rgba(*GOLD_D); c.set_line_width(2)
    for x in (fx - 18, fx + 4, fx + 26):
        c.move_to(x, G - 66); c.curve_to(x - 3, G - 50, x - 3, G - 40, x - 2, G - 28); c.stroke()
        c.arc(x - 1, G - 60, 1.8, 0, 6.3); c.set_source_rgba(*GOLD); c.fill(); c.set_source_rgba(*GOLD_D)


def fox_head(c):
    poly(c, [(fx + 56, G - 58), (fx + 66, G - 86), (fx + 72, G - 110), (fx + 86, G - 90), (fx + 100, G - 88), (fx + 106, G - 108), (fx + 112, G - 84), (fx + 140, G - 66), (fx + 112, G - 52), (fx + 80, G - 46)])
    fill_ink(c, COPPER, lw=2.6, grad=vgrad(G - 110, G - 46, [(0, hexc('#f2a060')), (1, COPPER_D)]))
    poly(c, [(fx + 98, G - 66), (fx + 140, G - 66), (fx + 112, G - 52)]); c.set_source_rgba(*CREAM); c.fill()
    c.arc(fx + 140, G - 66, 3.5, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    glow(c, fx + 100, G - 76, 14, hexc('#ff5a4a'))
    poly(c, [(fx + 92, G - 76), (fx + 106, G - 81), (fx + 104, G - 72)], smooth=False); c.set_source_rgba(*hexc('#ff6a4a')); c.fill()
    for x0 in (fx + 72, fx + 100):
        poly(c, [(x0 - 3, G - 92), (x0 + 2, G - 106), (x0 + 6, G - 90)], smooth=False); c.set_source_rgba(*hexc('#5a2a1a')); c.fill()
    # teeth line
    c.set_source_rgba(*INK); c.set_line_width(1.5); c.move_to(fx + 112, G - 58); c.line_to(fx + 132, G - 62); c.stroke()


export("p_fox_tail", fox_tail, (fx - 44, G - 48))
export("p_fox_legf", fox_leg(COPPER_D), (0, 0))
export("p_fox_legn", fox_leg(COPPER), (0, 0))
export("p_fox_body", fox_body, (fx, G - 46))
export("p_fox_head", fox_head, (fx + 64, G - 58))

# =============== TORTOISE ===============
tx = 150


def tor_leg(c):
    poly(c, [(-13, 0), (13, 0), (15, 40), (-15, 40)], smooth=False)
    fill_ink(c, STONE, lw=2.4, grad=vgrad(0, 40, [(0, STONE), (1, STONE_D)]))
    c.set_source_rgba(*INK)
    for k in (-8, 0, 8):
        c.arc(k, 38, 3, math.pi, 0); c.fill()


def tor_head(c):
    poly(c, [(tx + 92, 200), (tx + 128, 196), (tx + 142, 212), (tx + 130, 228), (tx + 96, 226)])
    fill_ink(c, STONE, lw=2.4, grad=vgrad(196, 228, [(0, hexc('#a7a37a')), (1, STONE_D)]))
    glow(c, tx + 126, 208, 14, AMBER)
    c.arc(tx + 126, 208, 3.6, 0, 6.3); c.set_source_rgba(*AMBER); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(1.8); c.move_to(tx + 130, 220); c.line_to(tx + 141, 216); c.stroke()
    c.set_source_rgba(*STONE_D); c.set_line_width(1.6)
    for x in (tx + 102, tx + 110):
        c.move_to(x, 202); c.line_to(x - 2, 224); c.stroke()


def tor_shell(c):
    poly(c, [(tx - 112, 226), (tx - 96, 160), (tx - 50, 122), (tx + 10, 112), (tx + 66, 128), (tx + 104, 170), (tx + 112, 226)])
    fill_ink(c, hexc('#6b5a3a'), lw=2.8, grad=vgrad(112, 226, [(0, hexc('#8a7448')), (1, hexc('#4a3c26'))]))
    c.set_source_rgba(*GOLD_D); c.set_line_width(2.4)
    for x0, x1 in ((-70, -40), (-20, 20), (40, 72)):
        c.move_to(tx + x0, 220); c.curve_to(tx + x0 + 6, 180, tx + x1 - 6, 160, tx + x1, 140); c.stroke()
    for (x, y) in ((tx - 80, 200), (tx - 30, 196), (tx + 22, 196), (tx + 70, 200)):
        c.arc(x, y, 3, 0, 6.3); c.set_source_rgba(*GOLD); c.fill()
    c.set_source_rgba(*GOLD); c.set_line_width(4); c.move_to(tx - 110, 222); c.line_to(tx + 110, 222); c.stroke()
    poly(c, [(tx - 98, 166), (tx - 56, 126), (tx + 8, 114), (tx + 66, 130), (tx + 98, 166), (tx + 60, 156), (tx + 20, 164), (tx - 20, 154), (tx - 60, 166)])
    fill_ink(c, MOSS, lw=2.2, grad=vgrad(114, 166, [(0, MOSS_L), (1, MOSS)]))
    c.set_source_rgba(*INK); c.set_line_width(11); c.move_to(tx - 10, 122); c.line_to(tx - 14, 72); c.stroke_preserve()
    c.set_source_rgba(*BARK); c.set_line_width(7); c.stroke()
    for (x, y, r) in ((tx - 14, 66, 22), (tx - 30, 78, 15), (tx + 4, 78, 16)):
        c.arc(x, y, r, 0, 6.3); fill_ink(c, MOSS, lw=2.2, grad=vgrad(y - r, y + r, [(0, MOSS_L), (1, MOSS_D)]))
    for x in (tx - 70, tx + 50, tx + 72):
        c.set_source_rgba(*MOSS_L); c.set_line_width(2.4)
        for k in (-1, 0, 1):
            c.move_to(x, 150); c.curve_to(x + k * 6, 138, x + k * 12, 132, x + k * 16, 128); c.stroke()


export("p_tor_leg", tor_leg, (0, 0))
export("p_tor_head", tor_head, (tx + 96, 212))
export("p_tor_shell", tor_shell, (tx, 226))

# =============== PIPER ===============
px = 150


def piper_body(c):
    for k in range(-4, 5):
        x = px + k * 5; top = 104 + abs(k) * 3
        c.move_to(x, G); c.curve_to(x + k * 1.5, 200, x - k, 150, x + k * 1.2, top)
        c.set_line_width(9); c.set_source_rgba(*INK); c.stroke_preserve()
        c.set_line_width(6); c.set_source_rgba(*(MOSS_L if k % 2 else MOSS)); c.stroke()
    poly(c, [(px - 30, 118), (px, 106), (px + 30, 118), (px + 38, 168), (px + 26, 196), (px + 14, 184), (px, 204), (px - 14, 186), (px - 28, 198), (px - 40, 168)])
    fill_ink(c, MOSS_D, lw=2.4, grad=vgrad(104, 212, [(0, MOSS), (1, MOSS_D)]))
    c.set_source_rgba(*MOSS_L); c.set_line_width(1.6)
    for k in (-16, 0, 16):
        c.move_to(px + k, 118); c.curve_to(px + k + 3, 140, px + k - 3, 165, px + k, 186); c.stroke()


def piper_head(c):
    poly(c, [(px - 22, 66), (px, 58), (px + 22, 66), (px + 24, 92), (px, 108), (px - 24, 92)])
    fill_ink(c, BARK_L, lw=2.4, grad=vgrad(58, 108, [(0, hexc('#a77a52')), (1, BARK)]))
    c.set_source_rgba(*BARK_D); c.set_line_width(1.4)
    c.move_to(px - 14, 70); c.curve_to(px - 8, 66, px + 8, 66, px + 14, 70); c.stroke()
    for sgn in (-1, 1):
        glow(c, px + sgn * 9, 82, 12, CYAN)
        c.arc(px + sgn * 9, 82, 4.5, 0, 6.3); c.set_source_rgba(*INK); c.fill()
        c.arc(px + sgn * 9, 82, 2, 0, 6.3); c.set_source_rgba(*CYAN); c.fill()
    c.save(); c.translate(px + 6, 100); c.rotate(-0.55)
    c.rectangle(0, -4, 78, 8); fill_ink(c, GOLD, lw=2)
    for k in range(4):
        c.arc(18 + k * 14, 0, 2, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    c.move_to(78, -4); c.line_to(92, -10); c.line_to(92, 10); c.line_to(78, 4); c.close_path(); fill_ink(c, GOLD, lw=2)
    c.restore()


export("p_piper_body", piper_body, (px, G))
export("p_piper_head", piper_head, (px, 106))

# =============== STUMP ===============
sx = 150


def stump_trunk(c):
    poly(c, [(sx - 60, G), (sx - 56, 170), (sx - 48, 112), (sx - 30, 100), (sx - 10, 108), (sx + 6, 96), (sx + 28, 104), (sx + 46, 100), (sx + 56, 140), (sx + 62, G)])
    fill_ink(c, BARK, lw=2.8, grad=vgrad(96, G, [(0, BARK_L), (1, BARK_D)]))
    c.set_source_rgba(*BARK_D); c.set_line_width(2)
    for x in (-40, -14, 14, 40):
        c.move_to(sx + x, 120); c.curve_to(sx + x - 3, 170, sx + x + 3, 210, sx + x, G - 4); c.stroke()
    poly(c, [(sx - 30, 160), (sx, 140), (sx + 30, 158), (sx + 34, 200), (sx, 222), (sx - 32, 202)])
    fill_ink(c, hexc('#120d10'), lw=2.4)
    for (x, y, r) in ((sx - 12, 168, 6), (sx + 12, 172, 5), (sx, 190, 7), (sx - 18, 198, 4), (sx + 18, 200, 4), (sx + 2, 160, 3.5)):
        glow(c, x, y, r * 2.6, AMBER)
        c.arc(x, y, r, 0, 6.3); c.set_source_rgba(*AMBER); c.fill()
        c.arc(x, y, r * 0.4, 0, 6.3); c.set_source_rgba(*INK); c.fill()
    poly(c, [(sx - 50, 108), (sx - 30, 98), (sx - 8, 106), (sx + 8, 94), (sx + 30, 102), (sx + 48, 100), (sx + 40, 114), (sx - 44, 118)])
    fill_ink(c, MOSS, lw=2, grad=vgrad(94, 118, [(0, MOSS_L), (1, MOSS)]))


def stump_root(c):
    c.set_line_width(13); c.set_source_rgba(*INK)
    c.move_to(0, 0); c.curve_to(-6, -40, -30, -60, -40, -90); c.stroke_preserve()
    c.set_line_width(9); c.set_source_rgba(*BARK_L); c.stroke()


export("p_stump_trunk", stump_trunk, (sx, G))
export("p_stump_root", stump_root, (0, 0))

json.dump(piv, open(OUT + "pivots.json", "w"), indent=1)
print("parts ok")
