"""Export the Echo Forest mini-bosses as game sprites (facing left, toward Morrin) + flash versions."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import cairo, json, math
from PIL import Image
import echo_smooth as E
from art import hexc, INK, GOLD, poly, fill_ink

OUT = HERE + "/godot/art/"
S = 2
piv = json.load(open(OUT + "pivots.json"))


def export(name, fn, mirror, pivot, box=(0, 0, 300, 300)):
    w, h = box[2] - box[0], box[3] - box[1]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * S, h * S)
    c = cairo.Context(surf); c.scale(S, S); c.translate(-box[0], -box[1])
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mirror:
        c.translate(300, 0); c.scale(-1, 1)
    fn(c)
    im = Image.frombuffer("RGBA", (w * S, h * S), bytes(surf.get_data()), "raw", "BGRa", 0, 1).copy()
    # un-premultiply
    px = im.load()
    im.save(OUT + name + ".png")
    a = im.getchannel("A")
    white = Image.new("RGBA", im.size, (255, 255, 255, 255)); white.putalpha(a)
    white.save(OUT + name + "_flash.png")
    px_, py_ = pivot
    piv[name] = [px_ - box[0], py_ - box[1]]
    piv[name + "_flash"] = piv[name]


def no_glow_owl(c):
    E.owl(c)


export("b_owl", E.owl, False, (150, 140), (20, 20, 290, 210))
export("b_piper", E.piper, True, (150, 270), (40, 10, 300, 280))
export("b_tortoise", E.tortoise, True, (150, 270), (0, 40, 300, 280))
export("b_fox", E.fox, True, (150, 270), (0, 140, 300, 280))
export("b_stump", E.stump, False, (150, 270), (20, 80, 280, 280))


def note(c):
    E.glow(c, 0, 0, 18, E.CYAN)
    c.arc(0, 5, 6, 0, 6.3); c.set_source_rgba(*hexc('#e8fbff')); c.fill_preserve()
    c.set_source_rgba(*INK); c.set_line_width(1.6); c.stroke()
    c.move_to(6, 5); c.line_to(6, -12); c.line_to(13, -7); c.stroke()


def spike(c):  # a root bursting up, pivot at ground
    poly(c, [(-9, 0), (-6, -40), (-2, -70), (2, -86), (5, -60), (9, -30), (11, 0)])
    fill_ink(c, E.BARK_L, lw=2.4, grad=E.vgrad(-86, 0, [(0, hexc('#9a7050')), (1, E.BARK_D)]))
    c.set_source_rgba(*E.BARK_D); c.set_line_width(1.5)
    c.move_to(0, -10); c.curve_to(-2, -30, 3, -50, 1, -72); c.stroke()


for name, fn, box, pv in (("b_note", note, (-20, -20, 20, 20), (0, 0)), ("b_spike", spike, (-14, -92, 14, 4), (0, 0))):
    w, h = box[2] - box[0], box[3] - box[1]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * S, h * S)
    c = cairo.Context(surf); c.scale(S, S); c.translate(-box[0], -box[1])
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    fn(c)
    Image.frombuffer("RGBA", (w * S, h * S), bytes(surf.get_data()), "raw", "BGRa", 0, 1).copy().save(OUT + name + ".png")
    piv[name] = [pv[0] - box[0], pv[1] - box[1]]

json.dump(piv, open(OUT + "pivots.json", "w"), indent=1)
print("ok")
