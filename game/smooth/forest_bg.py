import os
HERE = os.path.dirname(os.path.abspath(__file__))
import cairo, math, random
from art import hexc, vgrad, poly, INK
random.seed(4)
W, H, G = 1280, 720, 600
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.set_source(vgrad(0, H, [(0, hexc('#10262a')), (0.55, hexc('#1d4440')), (0.85, hexc('#2b5a48')), (1, hexc('#1a2a1e'))])); c.paint()
# light shafts
for x in (220, 610, 980):
    g = cairo.LinearGradient(x, 0, x + 160, G)
    g.add_color_stop_rgba(0, 0.7, 1, 0.9, 0.10); g.add_color_stop_rgba(1, 0.7, 1, 0.9, 0)
    c.set_source(g); c.move_to(x - 30, 0); c.line_to(x + 50, 0); c.line_to(x + 200, G); c.line_to(x + 60, G); c.close_path(); c.fill()
# tree layers
for layer, (col, wmin, wmax, n) in enumerate(((hexc('#1a3a38'), 30, 60, 9), (hexc('#13302c'), 50, 90, 6))):
    for i in range(n):
        x = random.uniform(-40, W + 40); w = random.uniform(wmin, wmax)
        c.set_source_rgba(*col)
        c.move_to(x - w / 2, G); c.curve_to(x - w / 2 + 6, G * 0.6, x - w / 2 - 4, G * 0.3, x - w / 2, -10)
        c.line_to(x + w / 2, -10); c.curve_to(x + w / 2 + 4, G * 0.3, x + w / 2 - 6, G * 0.6, x + w / 2, G); c.close_path(); c.fill()
        if layer == 1:
            c.set_source_rgba(*hexc('#2a5a4a', 0.6)); c.set_line_width(3)
            c.move_to(x - w / 4, 40); c.curve_to(x - w / 4 + 4, 200, x - w / 4 - 3, 400, x - w / 4, G - 10); c.stroke()
# hanging vines
for i in range(14):
    x = random.uniform(0, W); L = random.uniform(60, 220)
    c.set_source_rgba(*hexc('#3e7a4a', 0.8)); c.set_line_width(3)
    c.move_to(x, 0); c.curve_to(x + 10, L * 0.4, x - 10, L * 0.7, x + 4, L); c.stroke()
    for k in range(4):
        y = L * (k + 1) / 5
        c.arc(x + 3, y, 5, 0, 6.3); c.set_source_rgba(*hexc('#5aa05a', 0.85)); c.fill()
# motes
for i in range(40):
    x, y = random.uniform(0, W), random.uniform(60, G - 20); r = random.uniform(1.5, 3.5)
    g = cairo.RadialGradient(x, y, 0, x, y, r * 4); g.add_color_stop_rgba(0, 0.75, 1, 0.85, 0.7); g.add_color_stop_rgba(1, 0.75, 1, 0.85, 0)
    c.set_source(g); c.arc(x, y, r * 4, 0, 6.3); c.fill()
# ground
c.set_source(vgrad(G, H, [(0, hexc('#2e4a2a')), (1, hexc('#141f14'))])); c.rectangle(0, G, W, H - G); c.fill()
c.set_source_rgba(*INK); c.rectangle(0, G - 2, W, 4); c.fill()
c.set_source_rgba(*hexc('#5a9a4a')); c.rectangle(0, G + 2, W, 4); c.fill()
for i in range(160):
    x = random.uniform(0, W); h = random.uniform(6, 18)
    c.set_source_rgba(*hexc('#4f8a3c', 0.9)); c.set_line_width(2)
    c.move_to(x, G); c.line_to(x + random.uniform(-4, 4), G - h); c.stroke()
for i in range(30):
    x, y = random.uniform(0, W), random.uniform(G + 20, H - 10)
    c.set_source_rgba(*hexc('#3a2a1e', 0.7)); c.arc(x, y, random.uniform(4, 10), 0, 6.3); c.fill()
s.write_to_png(HERE + "/godot/art/forest_bg.png")
print("ok")
