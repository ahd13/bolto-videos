"""Smooth cut-out art for Morrin (bone rig sample). Parts drawn with cairo at 2x."""
import cairo, json, math, os, random

OUT = os.path.join(os.path.dirname(__file__), "godot", "art")
os.makedirs(OUT, exist_ok=True)
S = 2  # supersample; Godot draws parts at scale 0.5
INK = (0.07, 0.07, 0.11)
pivots = {}
try:
    pivots.update(json.load(open(os.path.join(OUT, 'pivots.json'))))
except Exception:
    pass


def hexc(h, a=1.0):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def part(name, w, h, px, py, fn):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * S), int(h * S))
    c = cairo.Context(surf)
    c.scale(S, S)
    c.translate(px, py)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    fn(c)
    surf.write_to_png(os.path.join(OUT, name + ".png"))
    pivots[name] = [px, py]


def poly(c, pts, smooth=True):
    """closed smooth path through points (Catmull-Rom -> bezier)."""
    n = len(pts)
    c.move_to(*pts[0])
    if not smooth:
        for p in pts[1:]:
            c.line_to(*p)
        c.close_path()
        return
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        c.curve_to(*c1, *c2, *p2)
    c.close_path()


def fill_ink(c, col, lw=2.2, grad=None):
    if grad is not None:
        c.set_source(grad)
    else:
        c.set_source_rgba(*col)
    c.fill_preserve()
    c.set_source_rgba(*INK)
    c.set_line_width(lw)
    c.stroke()


def vgrad(y0, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for t, col in stops:
        g.add_color_stop_rgba(t, *col)
    return g


NAVY = hexc('#1c2338'); NAVY_L = hexc('#2e3a5c'); NAVY_D = hexc('#121729')
RIM = hexc('#ff9a62', 0.55)
HAIR = hexc('#f1f3f9'); HAIR_S = hexc('#b9c0d6')
SKIN = hexc('#f2c9a6'); SKIN_S = hexc('#d89b7a')
BAND = hexc('#ece1c6'); CLOCK = hexc('#6a4526')
GOLD = hexc('#f0bd4f'); GOLD_D = hexc('#a8701c')
PANTS = hexc('#2c2839'); PANTS_F = hexc('#1c1a27')
BOOT = hexc('#4a3226'); BOOT_F = hexc('#2f211b'); BOOT_L = hexc('#6e4b36')
STEEL = hexc('#dfe7f3'); STEEL_D = hexc('#8a9bb8')


# ---------------- head (pivot = neck) ----------------
HS = 1.32
def head(c):
    c.scale(HS, HS)
    # back hair: swept-back spikes
    poly(c, [(6, -41), (-6, -43), (-16, -39), (-21, -31), (-20, -22), (-14, -15), (-6, -11),
             (-3, -14), (2, -28), (11, -33)])
    fill_ink(c, HAIR, grad=vgrad(-44, -8, [(0, HAIR), (1, HAIR_S)]))
    # face (young: round cheek, small chin)
    poly(c, [(-1, -31), (9, -33), (15, -29), (17, -23), (18.5, -18.5), (17, -16.5), (16.5, -12),
             (12, -7), (6, -5.5), (0, -7), (-3, -14)])
    fill_ink(c, SKIN)
    c.set_source_rgba(*SKIN_S[:3], 0.45)
    poly(c, [(-2, -14), (3, -9), (8, -7), (3, -6.5), (-1, -9)]); c.fill()
    c.set_source_rgba(*hexc('#ff8f8f', 0.35)); c.arc(13, -12.5, 2.6, 0, 6.3); c.fill()
    # ear
    poly(c, [(-3, -21), (1, -21.5), (2, -16), (-1.5, -13), (-4, -16)])
    fill_ink(c, SKIN, lw=1.6)
    # hair top, combed back + a loose strand
    poly(c, [(15, -31), (12, -38), (3, -43), (-8, -42), (-17, -37), (-20, -31), (-9, -34), (2, -34), (9, -30)])
    fill_ink(c, HAIR, grad=vgrad(-44, -30, [(0, hexc('#ffffff')), (1, hexc('#dfe4f2'))]))
    c.set_source_rgba(*HAIR_S); c.set_line_width(1.0)
    for k in range(3):
        c.move_to(11 - k * 2.5, -36 + k * 0.6)
        c.curve_to(4 - k * 3, -41 + k * 1.3, -6 - k * 2, -39 + k * 1.4, -14 - k, -33 + k * 1.2); c.stroke()
    # bandage strap
    c.set_source_rgba(*BAND)
    poly(c, [(-20, -27.5), (0, -26), (12, -24.5), (12, -20.5), (0, -21.5), (-19, -23)], smooth=False)
    c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(1.3); c.stroke()
    # clock pad on the near eye
    cx, cy, r = 7, -21.5, 5.2
    c.arc(cx, cy, r, 0, 6.3); fill_ink(c, BAND, lw=1.6)
    c.set_source_rgba(*CLOCK); c.set_line_width(0.7)
    c.arc(cx, cy, r - 1.5, 0, 6.3); c.stroke()
    for k in range(12):
        if k % 3: continue
        a = k / 12 * 2 * math.pi
        c.move_to(cx + math.sin(a) * (r - 2.6), cy - math.cos(a) * (r - 2.6))
        c.line_to(cx + math.sin(a) * (r - 1.5), cy - math.cos(a) * (r - 1.5)); c.stroke()
    c.set_line_width(0.9)
    for frac, ln in ((47 / 60, 3.0), ((6 + 47 / 60) / 12, 2.0)):
        a = frac * 2 * math.pi
        c.move_to(cx, cy); c.line_to(cx + math.sin(a) * ln, cy - math.cos(a) * ln); c.stroke()
    # far eye: big, glowing blue
    poly(c, [(13.2, -23.2), (16.3, -24.6), (18.2, -22.4), (16.3, -19.6), (13.6, -20.4)])
    c.set_source(vgrad(-25, -19, [(0, hexc('#3fb6ff')), (1, hexc('#b8f2ff'))])); c.fill_preserve()
    c.set_source_rgba(*INK); c.set_line_width(1.1); c.stroke()
    c.set_source_rgba(1, 1, 1, 1); c.arc(16.4, -23, 0.9, 0, 6.3); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(1.6)
    c.move_to(12.8, -24); c.curve_to(14.5, -25.6, 16.5, -25.8, 18.6, -24.6); c.stroke()
    # brow
    c.set_source_rgba(*hexc('#c9cfe0')); c.set_line_width(1.4)
    c.move_to(13, -27.6); c.line_to(18, -27); c.stroke()
    # nose + mouth
    c.set_source_rgba(*SKIN_S); c.set_line_width(1.0)
    c.move_to(18.4, -18.6); c.line_to(17.2, -17.2); c.stroke()
    c.set_source_rgba(*hexc('#8a4c3c')); c.set_line_width(0.9)
    c.move_to(13.5, -12.2); c.line_to(15.6, -12.4); c.stroke()


part("head", 66, 66, 33, 62, head)


# ponytail pieces (pivot at top, hang down = +y)
def pony1(c):
    poly(c, [(-4, 0), (4, 0), (6.5, 10), (5.5, 22), (0, 26), (-5.5, 22), (-6.5, 10)])
    fill_ink(c, HAIR, grad=vgrad(0, 22, [(0, HAIR), (1, HAIR_S)]))
    # gold tie
    c.rectangle(-5, 1, 10, 5)
    fill_ink(c, GOLD, lw=1.4)
    c.set_source_rgba(*GOLD_D); c.rectangle(-5, 4.2, 10, 1.4); c.fill()


def pony2(c):
    poly(c, [(-5, 0), (5, 0), (5.5, 10), (3.5, 20), (0, 30), (-3, 20), (-5, 10)])
    fill_ink(c, HAIR, grad=vgrad(0, 24, [(0, hexc('#e6e9f2')), (1, HAIR_S)]))
    c.set_source_rgba(*HAIR_S); c.set_line_width(0.9)
    c.move_to(0, 3); c.curve_to(1, 10, 0.5, 15, 0, 20); c.stroke()


part("pony1", 18, 30, 9, 2, pony1)
part("pony2", 16, 34, 8, 2, pony2)


# ---------------- torso cloak (pivot = neck) ----------------
def torso(c):
    pts = [(-11, -2), (-17, 6), (-20, 16), (-21, 36), (-21, 58), (19, 58), (19, 36), (18, 16), (15, 6), (10, -2)]
    poly(c, pts)
    c.set_source(vgrad(-2, 58, [(0, NAVY_L), (0.35, NAVY), (1, NAVY)])); c.fill()
    # outline everything except the bottom edge, so the waist has no seam
    c.set_source_rgba(*INK); c.set_line_width(2.2)
    poly(c, pts); c.new_path()
    c.move_to(-21, 58); c.line_to(-21, 36); c.curve_to(-21, 25, -20.5, 20, -20, 16); c.curve_to(-19, 10, -18, 8, -17, 6)
    c.curve_to(-15, 3, -13, 0, -11, -2); c.line_to(10, -2); c.curve_to(12, 0, 14, 3, 15, 6); c.curve_to(17, 10, 17.6, 13, 18, 16)
    c.curve_to(18.6, 25, 19, 30, 19, 36); c.line_to(19, 58); c.stroke()
    # rim light front edge (dusk)
    c.set_source_rgba(*RIM); c.set_line_width(2.0)
    c.move_to(15, 7); c.curve_to(18, 16, 18.5, 34, 18, 52); c.stroke()
    # folds
    c.set_source_rgba(*NAVY_L[:3], 0.8); c.set_line_width(1.3)
    for x0, x1 in ((-8, -11), (7, 9)):
        c.move_to(x0, 14); c.curve_to(x0 - 1, 28, x1, 40, x1, 53); c.stroke()


part("torso", 46, 66, 23, 4, torso)


def collar(c):
    poly(c, [(-11, 5), (-12, -7), (-6, -9), (2, -6), (9, -7), (12, -3), (11, 5)])
    fill_ink(c, NAVY, grad=vgrad(-10, 6, [(0, NAVY_L), (1, NAVY)]))
    c.set_source_rgba(*hexc('#3c2443'))
    poly(c, [(-6, -7), (2, -4.5), (8, -5.5), (5, -2), (-3, -3)]); c.fill()
    c.set_source_rgba(*RIM); c.set_line_width(1.5)
    c.move_to(10, -6); c.line_to(11.5, 2); c.stroke()
    c.arc(8, 2.5, 2.3, 0, 6.3); fill_ink(c, GOLD, lw=1.1)


part("collar", 34, 22, 16, 14, collar)


def skirt(c):  # pivot = hip, cloak below the waist to the knees
    poly(c, [(-21, -8), (19, -8), (20.5, 10), (25, 26), (22, 31), (12, 29), (2, 32), (-9, 29), (-20, 32), (-25, 27), (-22, 10)])
    c.set_source(vgrad(-6, 32, [(0, NAVY), (0.5, NAVY), (1, hexc('#161c2e'))])); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(2.2)
    pts = [(19, -6), (20.5, 10), (25, 26), (22, 31), (12, 29), (2, 32), (-9, 29), (-20, 32), (-25, 27), (-22, 10), (-21, -6)]
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()
    c.set_source_rgba(*NAVY_L[:3], 0.8); c.set_line_width(1.3)
    for x in (-10, 6):
        c.move_to(x, 0); c.curve_to(x + 1, 12, x - 1, 20, x + 1, 29); c.stroke()
    c.set_source_rgba(*RIM); c.set_line_width(2.0)
    c.move_to(19, -4); c.curve_to(21, 10, 23, 20, 24, 27); c.stroke()


part("skirt", 56, 44, 28, 8, skirt)


def cape(c):  # back drape, pivot at upper back, hangs down
    poly(c, [(-5, 0), (7, 0), (10, 28), (11, 52), (6, 62), (-2, 64), (-8, 60), (-9, 36), (-8, 14)])
    fill_ink(c, NAVY, grad=vgrad(0, 75, [(0, NAVY), (1, NAVY_D)]))
    c.set_source_rgba(*NAVY_L[:3], 0.7); c.set_line_width(1.2)
    c.move_to(0, 6); c.curve_to(2, 30, -2, 50, 0, 68); c.stroke()


part("cape", 28, 82, 13, 3, cape)


def capsule(col, length, w0, w1, shade):
    def fn(c):
        poly(c, [(-w0 / 2, 0), (0, -w0 / 2), (w0 / 2, 0), (w1 / 2, length), (0, length + w1 / 2), (-w1 / 2, length)])
        fill_ink(c, col, lw=2.0, grad=cairo_lin(-w0 / 2, w0 / 2, col, shade))
    return fn


def cairo_lin(x0, x1, a, b):
    g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgba(0, *b); g.add_color_stop_rgba(0.6, *a); g.add_color_stop_rgba(1, *a)
    return g


for tag, pc, bc in (("n", PANTS, BOOT), ("f", PANTS_F, BOOT_F)):
    part("thigh_" + tag, 20, 50, 10, 8, capsule(pc, 34, 13, 11, PANTS_F if tag == 'n' else hexc('#141320')))
    part("shin_" + tag, 18, 44, 9, 7, capsule(pc, 30, 11, 9, PANTS_F if tag == 'n' else hexc('#141320')))

    def boot(c, bc=bc, tag=tag):
        poly(c, [(-6, -7), (6, -7), (7, 0), (13, 2), (17, 5), (17, 9), (-7, 9), (-8, 2)])
        fill_ink(c, bc, lw=2.0)
        c.set_source_rgba(*(BOOT_L if tag == 'n' else BOOT)); c.set_line_width(1.4)
        c.move_to(-5, -5); c.line_to(5, -5); c.stroke()
        c.set_source_rgba(*INK); c.rectangle(-7.5, 7, 25, 2.5); c.fill()
        if tag == 'n':
            c.set_source_rgba(*GOLD); c.rectangle(0, -2, 4, 3); c.fill()
    part("boot_" + tag, 34, 22, 12, 10, boot)


# arm (attack) pivot shoulder, points down
def upper(c):
    poly(c, [(-7, 0), (0, -7), (7, 0), (6, 20), (0, 25), (-6, 20)])
    fill_ink(c, NAVY, grad=cairo_lin(-7, 7, NAVY_L, NAVY_D))


def fore(c):
    poly(c, [(-5, 0), (0, -5), (5, 0), (4, 13), (-4, 13)])
    fill_ink(c, NAVY, grad=cairo_lin(-5, 5, NAVY_L, NAVY_D))
    # glove
    poly(c, [(-5.5, 12), (5.5, 12), (6.5, 19), (3, 23), (-3, 23), (-6.5, 19)])
    fill_ink(c, hexc('#3b2a24'), lw=1.8)
    c.set_source_rgba(*GOLD); c.rectangle(-5, 12, 10, 2.2); c.fill()


part("upper", 20, 36, 10, 8, upper)
part("fore", 18, 30, 9, 6, fore)


def blade(c):  # clock-hand sword, pivot = grip, points down (+y)
    # counterweight ring (like a clock hand tail)
    c.arc(0, -9, 4.2, 0, 6.3); fill_ink(c, GOLD, lw=1.6)
    c.set_source_rgba(0, 0, 0, 0); c.set_operator(cairo.OPERATOR_CLEAR)
    c.arc(0, -9, 1.8, 0, 6.3); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    c.set_source_rgba(*INK); c.set_line_width(1.0); c.arc(0, -9, 1.8, 0, 6.3); c.stroke()
    # grip
    c.rectangle(-1.6, -6, 3.2, 8); fill_ink(c, hexc('#3b2a24'), lw=1.2)
    # guard
    poly(c, [(-7, 3), (0, 1.5), (7, 3), (0, 5.5)]); fill_ink(c, GOLD, lw=1.5)
    # blade body -> spade tip
    pts = [(-2.2, 5), (2.2, 5), (2.8, 40), (6.5, 52), (2.5, 58), (0, 68), (-2.5, 58), (-6.5, 52), (-2.8, 40)]
    poly(c, pts, smooth=False)
    g = cairo.LinearGradient(-6, 0, 6, 0)
    g.add_color_stop_rgba(0, *STEEL_D); g.add_color_stop_rgba(0.45, *STEEL); g.add_color_stop_rgba(1, *hexc('#b3c2db'))
    fill_ink(c, STEEL, lw=1.6, grad=g)
    # spade hole (clock hand look)
    c.set_source_rgba(*INK)
    poly(c, [(0, 47), (2.6, 52), (0, 56), (-2.6, 52)], smooth=False); c.fill()
    c.set_source_rgba(*GOLD); c.set_line_width(1.0)
    c.move_to(0, 8); c.line_to(0, 38); c.stroke()


part("blade", 20, 84, 10, 14, blade)


def watch(c):  # pocket watch on a chain, pivot at belt
    c.set_source_rgba(*GOLD); c.set_line_width(1.3)
    for k in range(5):
        c.arc(0, 1.5 + k * 2.2, 1.0, 0, 6.3); c.stroke()
    c.arc(0, 16, 5.6, 0, 6.3); fill_ink(c, GOLD, lw=1.6)
    c.arc(0, 16, 3.8, 0, 6.3); c.set_source_rgba(*hexc('#fff6e0')); c.fill()
    c.set_source_rgba(*CLOCK); c.set_line_width(0.8)
    c.move_to(0, 16); c.line_to(-2.6, 15); c.stroke()
    c.move_to(0, 16); c.line_to(-0.8, 18.3); c.stroke()
    c.rectangle(-1.2, 9, 2.4, 1.8); c.set_source_rgba(*GOLD); c.fill()


part("watch", 16, 26, 8, 2, watch)


# ---------------- enemy: brass beetle (pivot = feet centre) ----------------
def beetle(c, flash=False):
    shell = hexc('#2f8f83'); shell_d = hexc('#1d5c57')
    if flash:
        shell = shell_d = (1, 1, 1, 1)
    # legs
    c.set_source_rgba(*INK); c.set_line_width(3)
    for x in (-24, -8, 10):
        c.move_to(x, -12); c.line_to(x - 6, -3); c.line_to(x - 4, 0); c.stroke()
    # body
    poly(c, [(-34, -14), (-28, -34), (-8, -46), (14, -44), (30, -30), (34, -16), (0, -10)])
    fill_ink(c, shell, lw=2.4, grad=None if flash else vgrad(-46, -10, [(0, hexc('#53c2ad')), (0.5, shell), (1, shell_d)]))
    if not flash:
        c.set_source_rgba(*GOLD); c.set_line_width(2.4)
        c.move_to(-32, -15); c.curve_to(-10, -11, 15, -11, 33, -17); c.stroke()
        # gear on back
        cx, cy = -2, -32
        for k in range(8):
            a = k / 8 * 2 * math.pi
            c.rectangle(0, 0, 0, 0)
            c.save(); c.translate(cx, cy); c.rotate(a); c.rectangle(-1.8, -9.5, 3.6, 3.5); c.restore()
        c.set_source_rgba(*GOLD); c.fill()
        c.arc(cx, cy, 7, 0, 6.3); fill_ink(c, GOLD, lw=1.4)
        c.arc(cx, cy, 2.5, 0, 6.3); c.set_source_rgba(*GOLD_D); c.fill()
        # shine
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(2.5)
        c.move_to(-22, -30); c.curve_to(-16, -38, -8, -41, 2, -42); c.stroke()
    # head
    poly(c, [(30, -30), (42, -28), (46, -18), (40, -10), (32, -14)])
    fill_ink(c, (1, 1, 1, 1) if flash else hexc('#3a3046'), lw=2.2)
    if not flash:
        c.set_source_rgba(*hexc('#ff5a4a')); c.arc(40, -21, 2.8, 0, 6.3); c.fill()
        c.set_source_rgba(1, 0.9, 0.8, 1); c.arc(40.6, -21.6, 1, 0, 6.3); c.fill()
        c.set_source_rgba(*INK); c.set_line_width(2)
        c.move_to(43, -27); c.curve_to(48, -34, 52, -34, 54, -30); c.stroke()


part("beetle", 96, 56, 46, 52, beetle)
part("beetle_flash", 96, 56, 46, 52, lambda c: beetle(c, True))


def gear_piece(c):
    for k in range(6):
        a = k / 6 * 2 * math.pi
        c.save(); c.rotate(a); c.rectangle(-1.5, -6.5, 3, 3); c.restore()
    c.set_source_rgba(*GOLD); c.fill()
    c.arc(0, 0, 4.5, 0, 6.3); fill_ink(c, GOLD, lw=1.2)
    c.arc(0, 0, 1.5, 0, 6.3); c.set_source_rgba(*GOLD_D); c.fill()


part("gear", 18, 18, 9, 9, gear_piece)


def glow(c):
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 16)
    g.add_color_stop_rgba(0, 0.6, 0.92, 1, 0.9); g.add_color_stop_rgba(1, 0.3, 0.7, 1, 0)
    c.set_source(g); c.arc(0, 0, 16, 0, 6.3); c.fill()


part("glow", 32, 32, 16, 16, glow)

# ---------------- backgrounds (1x) ----------------
random.seed(7)


def bg_sky():
    W, H = 1280, 720
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source(vgrad(0, 600, [(0, hexc('#241a4a')), (0.45, hexc('#7a3b78')), (0.75, hexc('#e3626a')), (1, hexc('#ffb45a'))]))
    c.paint()
    # stuck sun
    g = cairo.RadialGradient(820, 470, 10, 820, 470, 260)
    g.add_color_stop_rgba(0, 1, 0.86, 0.55, 0.9); g.add_color_stop_rgba(1, 1, 0.6, 0.4, 0)
    c.set_source(g); c.paint()
    c.set_source_rgba(*hexc('#fff0c4')); c.arc(820, 470, 58, 0, 6.3); c.fill()
    # clouds
    for (x, y, w) in ((180, 150, 260), (560, 90, 200), (1010, 180, 300), (380, 280, 220), (1150, 60, 160)):
        c.set_source_rgba(*hexc('#ff9d8a', 0.55))
        for k in range(6):
            c.arc(x + k * w / 6, y + math.sin(k * 1.7) * 6, w / 7 + (k % 3) * 4, 0, 6.3); c.fill()
        c.set_source_rgba(*hexc('#ffd3a0', 0.6))
        c.rectangle(x - w / 12, y + 8, w, 3); c.fill()
    s.write_to_png(os.path.join(OUT, "sky.png"))


def bg_far():
    W, H = 2600, 720
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    x = 0
    while x < W:
        w = random.randint(70, 150); h = random.randint(180, 300)
        top = 560 - h
        c.set_source_rgba(*hexc('#6b3f74'))
        c.rectangle(x, top, w, 720 - top); c.fill()
        c.move_to(x - 6, top); c.line_to(x + w / 2, top - random.randint(30, 60)); c.line_to(x + w + 6, top); c.close_path(); c.fill()
        for wy in range(top + 25, 540, 38):
            for wx in range(x + 12, x + w - 16, 26):
                if random.random() < 0.45:
                    c.set_source_rgba(*hexc('#ffc77a', 0.8)); c.rectangle(wx, wy, 8, 12); c.fill()
        x += w
    # clock tower
    c.set_source_rgba(*hexc('#5c3466'))
    c.rectangle(1500, 120, 90, 500); c.fill()
    c.move_to(1490, 120); c.line_to(1545, 40); c.line_to(1600, 120); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('#ffe2a8')); c.arc(1545, 180, 28, 0, 6.3); c.fill()
    c.set_source_rgba(*hexc('#5c3466')); c.set_line_width(4)
    for frac, ln in ((47 / 60, 22), ((6 + 47 / 60) / 12, 15)):
        a = frac * 2 * math.pi
        c.move_to(1545, 180); c.line_to(1545 + math.sin(a) * ln, 180 - math.cos(a) * ln); c.stroke()
    s.write_to_png(os.path.join(OUT, "far.png"))


FACADES = ['#d9573f', '#2f9a8c', '#e8a93a', '#8c4a9e', '#c8455f', '#3e7fc1', '#e07b39', '#5aa35a']


def house(c, x, w, h, col):
    top = 600 - h
    base = hexc(col)
    c.set_source(vgrad(top, 600, [(0, tuple(min(1, v * 1.08) for v in base[:3]) + (1,)), (1, tuple(v * 0.62 for v in base[:3]) + (1,))]))
    c.rectangle(x, top, w, h); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(2.5); c.rectangle(x, top, w, h); c.stroke()
    # roof
    rt = random.choice(['gable', 'flat', 'mansard'])
    roofc = hexc(random.choice(['#4a2f45', '#3a3a5a', '#5a2e2e']))
    if rt == 'gable':
        poly(c, [(x - 10, top), (x + w / 2, top - w * 0.42), (x + w + 10, top)], smooth=False)
    elif rt == 'mansard':
        poly(c, [(x - 8, top), (x + 18, top - 55), (x + w - 18, top - 55), (x + w + 8, top)], smooth=False)
    else:
        c.rectangle(x - 8, top - 16, w + 16, 16)
    fill_ink(c, roofc, lw=2.5)
    # chimney
    if random.random() < 0.7:
        cx = x + random.randint(20, max(21, w - 40))
        c.rectangle(cx, top - 70, 22, 60); fill_ink(c, hexc('#7a4a3a'), lw=2.2)
    # cornice
    c.rectangle(x, top, w, 9); fill_ink(c, hexc('#f4e3c0'), lw=1.6)
    # windows
    cols = max(1, (w - 30) // 60)
    gap = (w - cols * 34) / (cols + 1)
    floors = max(1, (h - 210) // 95)
    for f in range(floors):
        wy = top + 40 + f * 95
        for k in range(cols):
            wx = x + gap + k * (34 + gap)
            lit = random.random() < 0.6
            c.rectangle(wx - 4, wy - 4, 42, 58); c.set_source_rgba(*hexc('#f4e3c0')); c.fill()
            c.rectangle(wx, wy, 34, 50)
            fill_ink(c, hexc('#ffd27a') if lit else hexc('#2a2540'), lw=2,
                     grad=vgrad(wy, wy + 50, [(0, hexc('#fff0b0')), (1, hexc('#ffb04a'))]) if lit else None)
            c.set_source_rgba(*INK); c.set_line_width(1.5)
            c.move_to(wx + 17, wy); c.line_to(wx + 17, wy + 50); c.move_to(wx, wy + 22); c.line_to(wx + 34, wy + 22); c.stroke()
            # shutters
            sc = hexc(random.choice(['#2e5a4a', '#5a2e3e', '#2e3e6a']))
            for sx in (wx - 16, wx + 36):
                c.rectangle(sx, wy, 14, 50); fill_ink(c, sc, lw=1.5)
            # flower box
            if random.random() < 0.5:
                c.rectangle(wx - 3, wy + 50, 40, 8); fill_ink(c, hexc('#6a4030'), lw=1.4)
                for fx in range(int(wx), int(wx + 34), 6):
                    c.set_source_rgba(*hexc(random.choice(['#ff6a8a', '#ffd34a', '#ff8a3a', '#e8f0ff'])))
                    c.arc(fx + 2, wy + 48, 3, 0, 6.3); c.fill()
    # door (taller than Morrin = 150)
    dw = 64; dx = x + random.randint(16, max(17, int(w - dw - 16)))
    c.move_to(dx, 600); c.line_to(dx, 600 - 160); c.arc(dx + dw / 2, 600 - 160, dw / 2, math.pi, 2 * math.pi); c.line_to(dx + dw, 600); c.close_path()
    fill_ink(c, hexc(random.choice(['#5a2f24', '#2d3f5c', '#3e2a4a'])), lw=2.5)
    c.set_source_rgba(*GOLD); c.arc(dx + dw - 12, 600 - 80, 3, 0, 6.3); c.fill()
    c.set_source_rgba(*hexc('#ffd27a', 0.9)); c.arc(dx + dw / 2, 600 - 165, 18, math.pi, 2 * math.pi); c.fill()
    # sign
    if random.random() < 0.4:
        sx = x + w - 30
        c.set_source_rgba(*INK); c.set_line_width(2); c.move_to(sx, 600 - 230); c.line_to(sx + 40, 600 - 230); c.stroke()
        c.rectangle(sx + 8, 600 - 228, 40, 30); fill_ink(c, hexc('#e8c27a'), lw=2)
        c.arc(sx + 28, 600 - 213, 8, 0, 6.3); c.set_source_rgba(*hexc('#a8701c')); c.fill()


def bg_street():
    W, H = 4200, 720
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    x = -20; i = 0
    while x < W:
        w = random.randint(190, 300); h = random.randint(330, 470)
        house(c, x, w, h, FACADES[i % len(FACADES)])
        x += w; i += 1
    # pavement + cobbles
    c.set_source(vgrad(600, 720, [(0, hexc('#8a5f6a')), (1, hexc('#3e2a3a'))]))
    c.rectangle(0, 600, W, 120); c.fill()
    c.set_source_rgba(*INK); c.rectangle(0, 598, W, 5); c.fill()
    c.set_source_rgba(*hexc('#c48a7a')); c.rectangle(0, 603, W, 4); c.fill()
    for row in range(7):
        y = 614 + row * 16
        off = (row % 2) * 14
        for xx in range(-30 + off, W, 28):
            c.set_source_rgba(*hexc('#a3707a', 0.55 - row * 0.05))
            poly(c, [(xx, y), (xx + 12, y - 5), (xx + 24, y), (xx + 12, y + 6)])
            c.fill()
    # lamp posts
    for lx in range(260, W, 640):
        c.set_source_rgba(*INK); c.rectangle(lx - 4, 360, 8, 240); c.fill()
        c.rectangle(lx - 14, 588, 28, 12); c.fill()
        g = cairo.RadialGradient(lx, 350, 4, lx, 350, 120)
        g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.75); g.add_color_stop_rgba(1, 1, 0.6, 0.3, 0)
        c.set_source(g); c.arc(lx, 350, 120, 0, 6.3); c.fill()
        poly(c, [(lx - 14, 330), (lx + 14, 330), (lx + 10, 365), (lx - 10, 365)], smooth=False)
        fill_ink(c, hexc('#ffe7a0'), lw=2.5)
        poly(c, [(lx - 18, 330), (lx, 312), (lx + 18, 330)], smooth=False); fill_ink(c, INK, lw=2)
    s.write_to_png(os.path.join(OUT, "street.png"))


bg_sky(); bg_far(); bg_street()
json.dump(pivots, open(os.path.join(OUT, "pivots.json"), "w"), indent=1)
print("ok", list(pivots))


# ---------- proposal parts ----------
def torso_short(c):  # coat to the hip, belt, pivot = neck
    poly(c, [(-11, -2), (-17, 6), (-19, 16), (-19, 36), (-20, 50), (-22, 58), (21, 58), (18, 50), (17, 36), (17, 16), (14, 6), (10, -2)])
    fill_ink(c, NAVY, grad=vgrad(-2, 58, [(0, NAVY_L), (0.4, NAVY), (1, NAVY_D)]))
    c.set_source_rgba(*RIM); c.set_line_width(2.0)
    c.move_to(14, 7); c.curve_to(17, 16, 17.5, 34, 18, 49); c.stroke()
    # front opening line + buttons
    c.set_source_rgba(*NAVY_L); c.set_line_width(1.3)
    c.move_to(9, 4); c.curve_to(11, 20, 12, 36, 12, 56); c.stroke()
    for y in (14, 24, 34):
        c.set_source_rgba(*GOLD); c.arc(9.5, y, 1.5, 0, 6.3); c.fill()
    # belt
    c.rectangle(-19.5, 43, 37.5, 5); fill_ink(c, hexc('#4a3226'), lw=1.4)
    c.rectangle(4, 42.2, 6, 6.6); fill_ink(c, GOLD, lw=1.2)


part("torso_short", 50, 68, 25, 4, torso_short)


def longcape(c):  # Sung-style drape from the shoulders, pivot at upper back, hangs down
    poly(c, [(-6, 0), (8, 0), (11, 24), (13, 52), (16, 78), (10, 90), (3, 84), (-3, 94), (-10, 86), (-14, 92), (-17, 80), (-13, 50), (-10, 22)])
    fill_ink(c, NAVY, grad=vgrad(0, 94, [(0, NAVY), (1, NAVY_D)]))
    c.set_source_rgba(*hexc('#3c2443')); c.set_line_width(3)
    c.move_to(12.5, 30); c.curve_to(14, 55, 15.5, 70, 15, 78); c.stroke()
    c.set_source_rgba(*NAVY_L[:3], 0.75); c.set_line_width(1.3)
    for x in (-4, 4):
        c.move_to(x, 6); c.curve_to(x + 1, 40, x - 2, 60, x, 84); c.stroke()


part("longcape", 40, 104, 20, 4, longcape)
json.dump(pivots, open(os.path.join(OUT, "pivots.json"), "w"), indent=1)


def head34(c):
    c.scale(HS, HS)
    # back hair: swept-back spikes
    poly(c, [(6, -41), (-6, -43), (-16, -39), (-21, -31), (-20, -22), (-14, -15), (-6, -11),
             (-3, -14), (2, -28), (11, -33)])
    fill_ink(c, HAIR, grad=vgrad(-44, -8, [(0, HAIR), (1, HAIR_S)]))
    # face (young: round cheek, small chin)
    poly(c, [(-5, -31), (7, -34), (15, -30), (17.5, -23), (18.5, -18.5), (17, -16.5), (16.5, -12),
             (12, -6.5), (5, -4.5), (-3, -6.5), (-7, -14)])
    fill_ink(c, SKIN)
    c.set_source_rgba(*SKIN_S[:3], 0.45)
    poly(c, [(-2, -14), (3, -9), (8, -7), (3, -6.5), (-1, -9)]); c.fill()
    c.set_source_rgba(*hexc('#ff8f8f', 0.35)); c.arc(12.5, -13, 2.4, 0, 6.3); c.fill(); c.arc(-1, -13, 2.4, 0, 6.3); c.fill()
    # ear
    poly(c, [(-8, -21), (-4, -21.5), (-3, -16), (-6.5, -13), (-9, -16)])
    fill_ink(c, SKIN, lw=1.6)
    # hair top, combed back + a loose strand
    poly(c, [(15, -31), (12, -38), (3, -43), (-8, -42), (-17, -37), (-20, -31), (-9, -34), (2, -34), (9, -30)])
    fill_ink(c, HAIR, grad=vgrad(-44, -30, [(0, hexc('#ffffff')), (1, hexc('#dfe4f2'))]))
    c.set_source_rgba(*HAIR_S); c.set_line_width(1.0)
    for k in range(3):
        c.move_to(11 - k * 2.5, -36 + k * 0.6)
        c.curve_to(4 - k * 3, -41 + k * 1.3, -6 - k * 2, -39 + k * 1.4, -14 - k, -33 + k * 1.2); c.stroke()
    # bandage strap
    c.set_source_rgba(*BAND)
    poly(c, [(-20, -27.5), (-2, -26), (9, -24.5), (9, -20.5), (-2, -21.5), (-19, -23)], smooth=False)
    c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(1.3); c.stroke()
    # clock pad on the near eye
    cx, cy, r = 4.5, -21.5, 5.4
    c.arc(cx, cy, r, 0, 6.3); fill_ink(c, BAND, lw=1.6)
    c.set_source_rgba(*CLOCK); c.set_line_width(0.7)
    c.arc(cx, cy, r - 1.5, 0, 6.3); c.stroke()
    for k in range(12):
        if k % 3: continue
        a = k / 12 * 2 * math.pi
        c.move_to(cx + math.sin(a) * (r - 2.6), cy - math.cos(a) * (r - 2.6))
        c.line_to(cx + math.sin(a) * (r - 1.5), cy - math.cos(a) * (r - 1.5)); c.stroke()
    c.set_line_width(0.9)
    for frac, ln in ((47 / 60, 3.0), ((6 + 47 / 60) / 12, 2.0)):
        a = frac * 2 * math.pi
        c.move_to(cx, cy); c.line_to(cx + math.sin(a) * ln, cy - math.cos(a) * ln); c.stroke()
    # far eye: big, glowing blue
    poly(c, [(12.2, -23.4), (15.3, -24.8), (17.4, -22.4), (15.5, -19.4), (12.6, -20.2)])
    c.set_source(vgrad(-25, -19, [(0, hexc('#3fb6ff')), (1, hexc('#b8f2ff'))])); c.fill_preserve()
    c.set_source_rgba(*INK); c.set_line_width(1.1); c.stroke()
    c.set_source_rgba(1, 1, 1, 1); c.arc(15.5, -23, 0.9, 0, 6.3); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(1.6)
    c.move_to(11.8, -24.2); c.curve_to(13.5, -25.8, 15.6, -26, 17.8, -24.6); c.stroke()
    # brow
    c.set_source_rgba(*hexc('#c9cfe0')); c.set_line_width(1.4)
    c.move_to(11.5, -27.8); c.line_to(17, -27.2); c.stroke()
    # nose + mouth
    c.set_source_rgba(*SKIN_S); c.set_line_width(1.0)
    c.move_to(18.4, -18.6); c.line_to(17.2, -17.2); c.stroke()
    c.set_source_rgba(*hexc('#8a4c3c')); c.set_line_width(0.9)
    c.move_to(11.5, -11.8); c.line_to(14.6, -12); c.stroke()


part("head34", 66, 66, 33, 62, head34)


# ---------- 3/4 view (about 75 degrees, turned a little toward the camera) ----------
def torso34(c):
    poly(c, [(-12, -2), (-18, 6), (-21, 16), (-22, 36), (-22, 60), (23, 60), (23, 36), (22, 16), (19, 6), (13, -2)])
    fill_ink(c, NAVY, grad=cairo_lin(-22, 23, NAVY_D, NAVY))
    # front panel catching light
    c.set_source_rgba(*NAVY_L[:3], 0.55)
    poly(c, [(5, 2), (16, 4), (19, 20), (20, 54), (6, 54), (5, 20)]); c.fill()
    # opening line
    c.set_source_rgba(*INK); c.set_line_width(1.6)
    c.move_to(8, 3); c.curve_to(9, 20, 9.5, 36, 9.5, 54); c.stroke()
    c.set_source_rgba(*RIM); c.set_line_width(2.0)
    c.move_to(19, 7); c.curve_to(22, 16, 22.5, 34, 22.5, 52); c.stroke()
    c.set_source_rgba(*NAVY_L[:3], 0.8); c.set_line_width(1.3)
    c.move_to(-10, 14); c.curve_to(-11, 28, -12, 40, -12, 53); c.stroke()


part("torso34", 52, 68, 26, 4, torso34)


def skirt34(c):
    pts = [(-22, -8), (23, -8), (25, 10), (28, 24), (24, 31), (14, 33), (4, 34), (-8, 31), (-20, 32), (-26, 26), (-24, 10)]
    poly(c, pts)
    c.set_source(cairo_lin(-26, 28, NAVY_D, NAVY)); c.fill()
    c.set_source_rgba(*NAVY_L[:3], 0.5)
    poly(c, [(6, -6), (20, -6), (24, 12), (26, 30), (14, 33), (6, 33)]); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(2.2)
    c.move_to(23, -6)
    for p in pts[2:] + [(-22, -6)]:
        c.line_to(*p)
    c.stroke()
    c.set_line_width(1.6); c.move_to(9.5, -6); c.curve_to(10, 8, 10, 20, 9, 33); c.stroke()
    c.set_source_rgba(*RIM); c.set_line_width(2.0)
    c.move_to(23, -4); c.curve_to(25, 10, 27, 20, 27, 26); c.stroke()


part("skirt34", 60, 46, 30, 10, skirt34)


def collar34(c):
    poly(c, [(-12, 5), (-13, -8), (-6, -10), (4, -7), (12, -9), (16, -4), (15, 5)])
    fill_ink(c, NAVY, grad=vgrad(-10, 6, [(0, NAVY_L), (1, NAVY)]))
    c.set_source_rgba(*hexc('#3c2443'))
    poly(c, [(-4, -8), (4, -5), (11, -7), (8, -1), (2, -1)]); c.fill()
    c.arc(7, 3, 2.4, 0, 6.3); fill_ink(c, GOLD, lw=1.1)


part("collar34", 34, 22, 16, 14, collar34)
json.dump(pivots, open(os.path.join(OUT, "pivots.json"), "w"), indent=1)


# ---------- turned further toward the screen (about 45 degrees) ----------
def head45(c):
    c.scale(HS, HS)
    # hair mass
    poly(c, [(8, -42), (-4, -44), (-15, -40), (-21, -32), (-21, -22), (-16, -14), (-9, -10), (14, -12), (19, -26), (16, -37)])
    fill_ink(c, HAIR, grad=vgrad(-44, -8, [(0, HAIR), (1, HAIR_S)]))
    # face, nearly toward us
    poly(c, [(-9, -30), (2, -34), (13, -32), (18.5, -25), (18, -16), (13, -8), (6, -4.5), (-2, -6), (-8, -12), (-10, -21)])
    fill_ink(c, SKIN)
    c.set_source_rgba(*hexc('#ff8f8f', 0.35)); c.arc(13, -12, 2.4, 0, 6.3); c.fill(); c.arc(-4, -12, 2.4, 0, 6.3); c.fill()
    # ear (far back on the left)
    poly(c, [(-13, -21), (-9.5, -21.5), (-9, -16), (-12, -13), (-14, -16)])
    fill_ink(c, SKIN, lw=1.6)
    # fringe combed back
    poly(c, [(17, -30), (12, -38), (2, -43), (-9, -42), (-17, -37), (-20, -30), (-10, -33), (2, -35), (11, -32)])
    fill_ink(c, HAIR, grad=vgrad(-44, -30, [(0, hexc('#ffffff')), (1, hexc('#dfe4f2'))]))
    c.set_source_rgba(*HAIR_S); c.set_line_width(1.0)
    for k in range(3):
        c.move_to(13 - k * 3, -36 + k * 0.6)
        c.curve_to(5 - k * 3, -41 + k * 1.3, -6 - k * 2, -40 + k * 1.4, -15 - k, -34 + k * 1.2); c.stroke()
    # bandage strap across the forehead
    c.set_source_rgba(*BAND)
    poly(c, [(-20, -27.5), (-4, -26), (18.5, -25), (18.5, -21), (-4, -21.5), (-19, -23)], smooth=False)
    c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(1.3); c.stroke()
    # clock pad on the near eye
    cx, cy, r = 0.5, -20.5, 5.6
    c.arc(cx, cy, r, 0, 6.3); fill_ink(c, BAND, lw=1.6)
    c.set_source_rgba(*CLOCK); c.set_line_width(0.7)
    c.arc(cx, cy, r - 1.5, 0, 6.3); c.stroke()
    for k in range(0, 12, 3):
        a = k / 12 * 2 * math.pi
        c.move_to(cx + math.sin(a) * (r - 2.6), cy - math.cos(a) * (r - 2.6))
        c.line_to(cx + math.sin(a) * (r - 1.5), cy - math.cos(a) * (r - 1.5)); c.stroke()
    c.set_line_width(0.9)
    for frac, ln in ((47 / 60, 3.0), ((6 + 47 / 60) / 12, 2.0)):
        a = frac * 2 * math.pi
        c.move_to(cx, cy); c.line_to(cx + math.sin(a) * ln, cy - math.cos(a) * ln); c.stroke()
    # far eye, glowing
    poly(c, [(9, -22.6), (12.5, -24.4), (15.5, -22.6), (13.2, -19.2), (9.6, -19.8)])
    c.set_source(vgrad(-25, -19, [(0, hexc('#3fb6ff')), (1, hexc('#b8f2ff'))])); c.fill_preserve()
    c.set_source_rgba(*INK); c.set_line_width(1.1); c.stroke()
    c.set_source_rgba(1, 1, 1, 1); c.arc(12.8, -22.8, 0.9, 0, 6.3); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(1.6)
    c.move_to(8.6, -23.6); c.curve_to(10.5, -25.4, 13, -25.8, 15.9, -24); c.stroke()
    c.set_source_rgba(*hexc('#c9cfe0')); c.set_line_width(1.4)
    c.move_to(9, -27.6); c.line_to(15, -27); c.stroke()
    # nose + mouth
    c.set_source_rgba(*SKIN_S); c.set_line_width(1.0)
    c.move_to(8.5, -17.5); c.line_to(7.6, -15.2); c.line_to(8.8, -15); c.stroke()
    c.set_source_rgba(*hexc('#8a4c3c')); c.set_line_width(0.9)
    c.move_to(5.5, -10.6); c.line_to(9.5, -10.8); c.stroke()


part("head45", 70, 66, 35, 62, head45)


def torso45(c):
    poly(c, [(-14, -2), (-20, 6), (-23, 16), (-24, 36), (-24, 60), (24, 60), (24, 36), (23, 16), (20, 6), (14, -2)])
    fill_ink(c, NAVY, grad=cairo_lin(-24, 24, NAVY_D, NAVY))
    c.set_source_rgba(*NAVY_L[:3], 0.5)
    poly(c, [(-4, 2), (12, 3), (17, 20), (18, 60), (-4, 60), (-5, 20)]); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(1.6)
    c.move_to(3, 3); c.curve_to(3.5, 20, 4, 36, 4, 60); c.stroke()
    c.set_source_rgba(*RIM); c.set_line_width(2.0)
    c.move_to(20, 7); c.curve_to(23, 16, 23.5, 34, 23.5, 58); c.stroke()


part("torso45", 54, 68, 27, 4, torso45)


def skirt45(c):
    pts = [(-24, -8), (24, -8), (26, 10), (29, 24), (24, 32), (12, 34), (2, 35), (-10, 33), (-22, 32), (-28, 26), (-26, 10)]
    poly(c, pts)
    c.set_source(cairo_lin(-28, 29, NAVY_D, NAVY)); c.fill()
    c.set_source_rgba(*NAVY_L[:3], 0.45)
    poly(c, [(-4, -6), (17, -6), (21, 12), (24, 32), (12, 34), (-4, 34)]); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(2.2)
    c.move_to(24, -6)
    for p in pts[2:] + [(-24, -6)]:
        c.line_to(*p)
    c.stroke()
    c.set_line_width(1.6); c.move_to(4, -6); c.curve_to(4.5, 8, 4.5, 20, 3.5, 35); c.stroke()


part("skirt45", 64, 48, 32, 10, skirt45)


def collar45(c):
    poly(c, [(-14, 5), (-15, -8), (-8, -10), (2, -7), (11, -9), (17, -5), (16, 5)])
    fill_ink(c, NAVY, grad=vgrad(-10, 6, [(0, NAVY_L), (1, NAVY)]))
    c.set_source_rgba(*hexc('#3c2443'))
    poly(c, [(-7, -8), (2, -4.5), (10, -7), (6, -1), (-1, -1)]); c.fill()
    c.arc(3, 3, 2.4, 0, 6.3); fill_ink(c, GOLD, lw=1.1)


part("collar45", 36, 22, 17, 14, collar45)
json.dump(pivots, open(os.path.join(OUT, "pivots.json"), "w"), indent=1)


def umbrella(c):  # closed gentleman's umbrella, pivot = grip, points down (+y)
    # crook handle (behind the grip)
    c.set_line_width(5.5); c.set_source_rgba(*INK)
    c.move_to(0, 2); c.line_to(0, -8); c.arc_negative(-5, -8, 5, 0, math.pi); c.line_to(-10, -5)
    c.stroke_preserve()
    c.set_line_width(3.2); c.set_source_rgba(*hexc('#5a3a28')); c.stroke()
    c.set_source_rgba(*hexc('#8a5c40')); c.set_line_width(1.0)
    c.arc_negative(-5, -8, 5, -0.2, math.pi * 0.8); c.stroke()
    # gold collar
    c.rectangle(-2.6, 1, 5.2, 4); fill_ink(c, GOLD, lw=1.2)
    # folded canopy
    pts = [(-1.6, 5), (1.6, 5), (5.2, 18), (6.4, 34), (5.0, 50), (1.6, 60), (-1.6, 60), (-5.0, 50), (-6.4, 34), (-5.2, 18)]
    poly(c, pts)
    g = cairo.LinearGradient(-6.5, 0, 6.5, 0)
    g.add_color_stop_rgba(0, *hexc('#1a1530')); g.add_color_stop_rgba(0.5, *hexc('#3a2a55')); g.add_color_stop_rgba(1, *hexc('#241c3c'))
    fill_ink(c, NAVY, lw=1.8, grad=g)
    # folds + gold rib tips
    c.set_source_rgba(*hexc('#5a4680')); c.set_line_width(1.0)
    c.move_to(0, 7); c.curve_to(-2.5, 25, -2.5, 45, -0.6, 59); c.stroke()
    c.move_to(1.2, 8); c.curve_to(4, 28, 3.5, 46, 1.2, 58); c.stroke()
    c.set_source_rgba(*GOLD); c.set_line_width(1.6)
    c.move_to(-3.5, 52); c.line_to(-1.5, 57); c.move_to(3.5, 52); c.line_to(1.5, 57); c.stroke()
    # strap with a tiny clock button
    c.rectangle(-6.2, 30, 12.4, 4); fill_ink(c, hexc('#3c2443'), lw=1.2)
    c.arc(0, 32, 2.2, 0, 6.3); fill_ink(c, GOLD, lw=1.0)
    # shaft + ferrule tip
    c.rectangle(-1.1, 60, 2.2, 6); fill_ink(c, hexc('#5a3a28'), lw=1.0)
    poly(c, [(-1.4, 65), (1.4, 65), (0, 71)], smooth=False); fill_ink(c, GOLD, lw=1.0)


part("umbrella", 26, 92, 13, 18, umbrella)
json.dump(pivots, open(os.path.join(OUT, "pivots.json"), "w"), indent=1)
