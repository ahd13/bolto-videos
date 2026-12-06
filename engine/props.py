"""Clean, reusable props (Ahmed, 2026-12-06: "some drawings look broken, like the door"). Logical coords (1080x1920).

Rules these props follow (and hand-drawn props should follow too):
- Everything that stands sits ON its floor line: no corner pokes below the floor, no skewed "falling" quads.
- Open doors are drawn as a narrower upright rectangle (foreshortened) plus a thin edge strip, never a twisted polygon.
- Outlines are INK, panels are a darker shade of the fill, a 1-tone highlight on the lit side.

    from props import door, doorway
    doorway(c, x, floor, w=170, h=400)                          # frame + dark opening
    door(c, x, floor, w=170, h=400, open_=0.0..1.0, hinge="left", col=(176,112,70))
"""
import math
from px import INK

YEL = (255, 214, 64)

def _shade(col, k):
    return tuple(max(0, min(255, int(v * k))) for v in col)

def doorway(c, x, floor, w=170, h=400, trim=(240, 236, 228), dark=(40, 34, 44), inside=True):
    """Door frame centred on x, standing on `floor`. inside=True paints the opening dark (another room)."""
    x0, x1, y0 = x - w / 2, x + w / 2, floor - h
    if inside: c.rect(x0, y0, x1, floor, fill=dark, w=0)
    c.rect(x0 - 18, y0 - 18, x0, floor, fill=trim, w=5)
    c.rect(x1, y0 - 18, x1 + 18, floor, fill=trim, w=5)
    c.rect(x0 - 26, y0 - 30, x1 + 26, y0, fill=trim, w=5)

def door(c, x, floor, w=170, h=400, open_=0.0, hinge="left", col=(176, 112, 70), knob=YEL, face=None, t=0.0):
    """Door leaf for an opening centred on x, bottom exactly on `floor`.
    open_: 0 closed .. 1 wide open (swung toward the viewer). hinge: "left" | "right".
    face: None or "angry" | "happy" (cartoon eyes on a closed door)."""
    a = max(0.0, min(1.0, open_)) * math.radians(80)
    vis = max(14.0, w * math.cos(a))             # foreshortened width
    edge = 16 * math.sin(a)                      # door thickness seen as a strip
    x0 = x - w / 2; x1 = x + w / 2
    if hinge == "left": lx0, lx1 = x0, x0 + vis
    else: lx0, lx1 = x1 - vis, x1
    y0 = floor - h
    dark = _shade(col, 0.78)
    c.rect(lx0, y0, lx1, floor, fill=col, w=6)
    if edge > 2:                                  # thickness strip on the free edge
        ex = lx1 if hinge == "left" else lx0 - edge
        c.rect(ex, y0, ex + edge, floor, fill=dark, w=5)
    # two recessed panels, scaled with the visible width
    pw = (lx1 - lx0) * 0.62; cx = (lx0 + lx1) / 2
    if pw > 18:
        c.rect(cx - pw / 2, y0 + h * 0.08, cx + pw / 2, y0 + h * 0.42, fill=dark, w=0)
        c.rect(cx - pw / 2, y0 + h * 0.52, cx + pw / 2, floor - h * 0.08, fill=dark, w=0)
    # knob on the free side
    kx = (lx1 - max(14, (lx1 - lx0) * 0.14)) if hinge == "left" else (lx0 + max(14, (lx1 - lx0) * 0.14))
    c.ell(kx, y0 + h * 0.52, 9, 10, fill=knob, w=4)
    if face and open_ < 0.05:
        ey = y0 + h * 0.25; look = 6 * math.sin(t * 2)
        for sx in (-0.2, 0.2):
            ex_ = x + sx * w
            c.rect(ex_ - 13 + look, ey - 13, ex_ + 13 + look, ey + 16, fill=(255, 255, 255), w=4)
            c.rect(ex_ - 4 + look, ey - 2, ex_ + 7 + look, ey + 11, fill=INK, w=0)
        if face == "angry":
            c.line([(x - 0.33 * w, ey - 34), (x - 0.08 * w, ey - 22)], fill=INK, w=9)
            c.line([(x + 0.33 * w, ey - 34), (x + 0.08 * w, ey - 22)], fill=INK, w=9)
            c.line([(x - 0.15 * w, ey + 52), (x + 0.15 * w, ey + 48)], fill=INK, w=7)
        else:
            c.arc(x, ey + 40, 0.15 * w, 12, 20, 160, fill=INK, w=6)
