"""Dark atmospheric arena for the Thorn Fox duel: far layer, floor, foreground silhouettes, vignette."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import cairo, math, random
from art import hexc, vgrad
random.seed(21)
W, H, G = 1280, 720, 600
OUT = HERE + "/godot/art/"


def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    return s, c


def trunk(c, x, w, col, top=-20, bottom=G + 20):
    c.set_source_rgba(*col)
    c.move_to(x - w / 2, bottom)
    c.curve_to(x - w / 2 + random.uniform(-8, 8), (top + bottom) * 0.66, x - w / 2 + random.uniform(-8, 8), (top + bottom) * 0.33, x - w / 2 * 0.8, top)
    c.line_to(x + w / 2 * 0.8, top)
    c.curve_to(x + w / 2 + random.uniform(-8, 8), (top + bottom) * 0.33, x + w / 2 + random.uniform(-8, 8), (top + bottom) * 0.66, x + w / 2, bottom)
    c.close_path(); c.fill()


# ---------- back ----------
s, c = surf()
c.set_source(vgrad(0, H, [(0, hexc('#050d12')), (0.45, hexc('#0d2a2e')), (0.8, hexc('#123a36')), (1, hexc('#071210'))])); c.paint()
for i in range(10):  # pale far trees in fog
    trunk(c, random.uniform(0, W), random.uniform(20, 40), hexc('#1b4a48', 0.55))
for y, a in ((430, 0.18), (520, 0.22), (580, 0.25)):  # fog bands
    g = cairo.LinearGradient(0, y - 40, 0, y + 40)
    g.add_color_stop_rgba(0, 0.55, 0.85, 0.8, 0); g.add_color_stop_rgba(0.5, 0.55, 0.85, 0.8, a); g.add_color_stop_rgba(1, 0.55, 0.85, 0.8, 0)
    c.set_source(g); c.rectangle(0, y - 40, W, 80); c.fill()
for i in range(7):  # mid trees
    trunk(c, random.uniform(-40, W + 40), random.uniform(50, 90), hexc('#0b2224'))
for x in (300, 700, 1040):  # light shafts
    g = cairo.LinearGradient(x, 0, x + 140, G)
    g.add_color_stop_rgba(0, 0.75, 1, 0.92, 0.16); g.add_color_stop_rgba(1, 0.75, 1, 0.92, 0)
    c.set_source(g); c.move_to(x - 40, -10); c.line_to(x + 40, -10); c.line_to(x + 230, G); c.line_to(x + 70, G); c.close_path(); c.fill()
for i in range(70):  # spores
    x, y, r = random.uniform(0, W), random.uniform(40, G - 10), random.uniform(1.2, 3)
    g = cairo.RadialGradient(x, y, 0, x, y, r * 4); g.add_color_stop_rgba(0, 0.8, 1, 0.9, 0.8); g.add_color_stop_rgba(1, 0.8, 1, 0.9, 0)
    c.set_source(g); c.arc(x, y, r * 4, 0, 6.3); c.fill()
# floor
c.set_source(vgrad(G, H, [(0, hexc('#0c1a14')), (1, hexc('#020504'))])); c.rectangle(0, G, W, H - G); c.fill()
c.set_source_rgba(*hexc('#2e6a4a', 0.9)); c.set_line_width(3); c.move_to(0, G + 1); c.line_to(W, G + 1); c.stroke()
for i in range(220):
    x = random.uniform(0, W); h = random.uniform(5, 16)
    c.set_source_rgba(*hexc('#1f4a34')); c.set_line_width(2)
    c.move_to(x, G + 2); c.line_to(x + random.uniform(-4, 4), G - h); c.stroke()
s.write_to_png(OUT + "duel_back.png")

# ---------- foreground silhouettes (drawn over the characters) ----------
s, c = surf()
INKF = (0.01, 0.03, 0.03, 1)
c.set_source_rgba(*INKF)
for side in (0, 1):  # big trunks framing the arena
    x = -30 if side == 0 else W + 30
    trunk(c, x, 150, INKF, -20, H + 20)
for i in range(9):  # hanging vines from the top
    x = random.uniform(40, W - 40); L = random.uniform(40, 150)
    c.set_source_rgba(*INKF); c.set_line_width(random.uniform(3, 6))
    c.move_to(x, -5); c.curve_to(x + 8, L * 0.4, x - 8, L * 0.7, x + 3, L); c.stroke()
    for k in range(3):
        c.arc(x + 2 + random.uniform(-5, 5), L * (k + 1) / 4, random.uniform(4, 8), 0, 6.3); c.fill()
for (x0, x1) in ((0, 260), (W - 280, W)):  # ferns / bushes at the bottom corners
    for i in range(14):
        x = random.uniform(x0, x1); h = random.uniform(40, 120); lean = random.uniform(-40, 40)
        c.set_source_rgba(*INKF); c.set_line_width(random.uniform(4, 8))
        c.move_to(x, H + 10); c.curve_to(x + lean * 0.3, H - h * 0.5, x + lean * 0.8, H - h * 0.8, x + lean, H - h); c.stroke()
        for k in range(5):
            t = (k + 1) / 6
            px, py = x + lean * t, H - h * t
            c.move_to(px, py); c.line_to(px + random.choice((-1, 1)) * 18, py - 10); c.stroke()
c.rectangle(0, H - 40, W, 40); c.fill()  # floor edge in front
s.write_to_png(OUT + "duel_front.png")

# ---------- vignette ----------
s, c = surf()
g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.35, W / 2, H * 0.55, W * 0.72)
g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.78)
c.set_source(g); c.paint()
s.write_to_png(OUT + "duel_vignette.png")
print("bg ok")
