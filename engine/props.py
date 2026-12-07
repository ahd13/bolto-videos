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

# ---------------- dog ----------------
DOG_CREAM = (242, 222, 184); DOG_TAN = (214, 172, 120); DOG_WHITE = (255, 248, 236)
BRONZE = (150, 112, 70); BRONZE_D = (112, 82, 52); BRONZE_L = (188, 146, 96)

def dog(c, x, floor, t=0.0, s=1.0, pose="stand", walk=None, wag=True, flip=False, look_up=0, tongue=False,
        col=DOG_CREAM, shade=DOG_TAN, belly=DOG_WHITE, eyes=True, droopy_ear=False, grey=0.0, inner=(240, 160, 160)):
    """Side-view pixel dog (Akita-like: pointy ears, curled tail) with its paws exactly on `floor`, facing right
    (flip=True faces left). pose: "stand" | "sit" | "jump" (front paws up). walk = distance/stride phase (legs move).
    wag: tail wags. look_up: 0..1 raises the head. Statue: col=BRONZE, shade=BRONZE_D, belly=BRONZE_L, inner=BRONZE_D, wag=False."""
    d = -1 if flip else 1; k = s
    def R(x0, y0, x1, y1, fill, w=5, r=0):
        a, b = x + d * x0 * k, x + d * x1 * k
        c.rect(min(a, b), floor - y1 * k, max(a, b), floor - y0 * k, fill=fill, w=w, r=r * k)
    def E(cx, cy, rx, ry, fill, w=5): c.ell(x + d * cx * k, floor - cy * k, rx * k, ry * k, fill=fill, w=w)
    def T(pts, fill, w=5): c.poly([(x + d * px_ * k, floor - py * k) for px_, py in pts], fill=fill, w=w)
    bob = 0
    if walk is not None:
        ph = math.sin((walk % 1.0) * 2 * math.pi); bob = 4 if abs(ph) > 0.5 else 0
    wg = math.sin(t * 16) if wag else 0.0
    def tail(bx, by):           # curled tail over the back
        a = wg * 0.35
        cx, cy = bx - 6 + 10 * a, by + 26
        E(cx, cy, 26, 22, shade, w=5); E(cx + 2, cy + 2, 12, 10, col, w=0)
    def head(hx, hy):           # hx, hy = back-bottom corner of the head
        lu = look_up * 18
        R(hx, hy + lu, hx + 62, hy + 52 + lu, col, r=12)                    # skull
        R(hx + 52, hy + 6 + lu, hx + 92, hy + 30 + lu, belly, r=8)          # snout
        R(hx + 84, hy + 22 + lu, hx + 96, hy + 34 + lu, (40, 32, 34), w=0)  # nose
        T([(hx + 8, hy + 46 + lu), (hx + 22, hy + 78 + lu), (hx + 34, hy + 46 + lu)], col)          # back ear
        if droopy_ear: T([(hx + 34, hy + 46 + lu), (hx + 60, hy + 54 + lu), (hx + 48, hy + 40 + lu)], shade)
        else: T([(hx + 32, hy + 46 + lu), (hx + 46, hy + 80 + lu), (hx + 58, hy + 46 + lu)], col)
        T([(hx + 14, hy + 50 + lu), (hx + 22, hy + 68 + lu), (hx + 29, hy + 50 + lu)], inner, w=0)
        if eyes:
            blink = (t % 3.1) < 0.12
            if blink: R(hx + 40, hy + 34 + lu, hx + 50, hy + 37 + lu, (30, 30, 36), w=0)
            else: R(hx + 41, hy + 31 + lu, hx + 49, hy + 41 + lu, (30, 30, 36), w=0)
        if grey > 0: R(hx + 52, hy + 4 + lu, hx + 70, hy + 14 + lu, (200, 200, 205), w=0)
        if tongue: R(hx + 66, hy - 6 + lu, hx + 78, hy + 8 + lu, (235, 100, 120), w=4, r=4)
    if pose == "sit":
        E(-10, 46, 42, 46, col)                                             # haunch
        tail(-34, 56)
        R(-20, 0, 18, 14, belly, w=4, r=5)                                  # hind paw
        R(4, 20, 58, 140, col, r=16)                                        # chest
        R(30, 30, 56, 120, belly, w=0, r=10)
        for lx in (16, 38): R(lx, 0, lx + 16, 70, col, r=4)                 # front legs
        for lx in (12, 34): R(lx, 0, lx + 24, 12, belly, r=4)               # paws
        head(18, 128)
        return
    by = 60 + bob
    lift = [0, 0, 0, 0]
    if walk is not None:
        ph = math.sin((walk % 1.0) * 2 * math.pi)
        lift = [max(0, ph) * 18, max(0, -ph) * 18, max(0, -ph) * 18, max(0, ph) * 18]
    if pose == "jump":
        lift = [22, 22, 22, 22]
    for i, lx in enumerate((-58, -36, 36, 56)):                             # legs: back pair, front pair
        R(lx, lift[i], lx + 16, by + 10, col if i % 2 else shade, r=4)
        R(lx - 2, lift[i], lx + 20, lift[i] + 10, belly, w=4)
    R(-66, by, 74, by + 56, col, r=20)                                      # body
    R(-40, by, 60, by + 16, belly, w=0, r=8)                                # belly
    tail(-52, by + 30)
    head(52, by + 36)

# ---------------- gaming ----------------
PAD = (60, 62, 78); PAD_D = (40, 42, 54)
PAD_BTN = ((90, 200, 110), (230, 70, 70), (80, 150, 240), (255, 200, 60))

def gamepad(c, x, y, s=1.0, ang=0.0, lit=None, col=PAD):
    """Generic game controller (no brand) centred on (x, y), 180*s wide. ang = rotation in degrees (for a spinning
    throw); lit = index 0..3 of a face button to flash (or a set of indices)."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    def R(px_, py): return (x + (px_ * ca - py * sa) * s, y + (px_ * sa + py * ca) * s)
    for gx in (-58, 58):                                   # grips
        gx_, gy_ = R(gx, 22); c.ell(gx_, gy_, 34 * s, 34 * s, fill=col, w=6)
    c.poly([R(-78, -34), R(78, -34), R(78, 22), R(-78, 22)], fill=col, w=6)
    for gx in (-58, 58):                                   # hide the seam between grip and body
        gx_, gy_ = R(gx, 22); c.ell(gx_, gy_, 28 * s, 28 * s, fill=col, w=0)
    c.poly([R(-74, -30), R(74, -30), R(74, 18), R(-74, 18)], fill=col, w=0)
    dx, dy = R(-48, -6)                                    # d-pad
    c.poly([R(-56, -10), R(-40, -10), R(-40, -2), R(-56, -2)], fill=PAD_D, w=0)
    c.poly([R(-52, -14), R(-44, -14), R(-44, 2), R(-52, 2)], fill=PAD_D, w=0)
    lit = {lit} if isinstance(lit, int) else (lit or set())
    for i, (bx, by) in enumerate(((48, 4), (62, -10), (34, -10), (48, -24))):
        q = R(bx, by); col_b = PAD_BTN[i]
        if i in lit: col_b = (255, 255, 255)
        c.ell(q[0], q[1], 8 * s, 8 * s, fill=col_b, w=3)
    for sx in (-20, 20):                                   # two thumbsticks
        q = R(sx, 8); c.ell(q[0], q[1], 11 * s, 11 * s, fill=PAD_D, w=3)

def tv(c, x, floor, w=360, h=250, stand=150, cab=(120, 78, 48)):
    """Flat TV on a low cabinet, centred on x, cabinet standing on `floor`. Returns the screen box (x0, y0, x1, y1)
    so the scene can draw what's on it."""
    c.rect(x - w / 2 - 20, floor - stand, x + w / 2 + 20, floor, fill=cab, w=6)
    c.line([(x, floor - stand + 12), (x, floor - 12)], fill=_shade(cab, 0.7), w=6)
    for kx in (x - 30, x + 30): c.rect(kx - 6, floor - stand / 2 - 6, kx + 6, floor - stand / 2 + 6, fill=YEL, w=3)
    c.rect(x - 40, floor - stand - 24, x + 40, floor - stand, fill=(40, 40, 52), w=5)
    y1 = floor - stand - 24; y0 = y1 - h
    c.rect(x - w / 2, y0, x + w / 2, y1, fill=(34, 34, 46), w=7, r=6)
    sx0, sy0, sx1, sy1 = x - w / 2 + 16, y0 + 16, x + w / 2 - 16, y1 - 16
    c.rect(sx0, sy0, sx1, sy1, fill=(20, 24, 50), w=0)
    return sx0, sy0, sx1, sy1

# ---------------- kitchen ----------------
ONION = (214, 150, 80); ONION_D = (170, 108, 56); ONION_L = (240, 190, 120); ONION_IN = (248, 240, 214)

def onion(c, x, base, s=1.0, face=None, t=0.0, half=False, ang=0.0):
    """Brown (yellow) onion sitting on `base` (its bottom touches the line), 120*s wide. half=True draws a halved onion
    showing its white rings. face: None | "angry" | "happy" | "cry" (cartoon face on the skin side). ang tilts it a bit
    (degrees, small values only; the bulb stays an upright ellipse)."""
    k = s; rx, ry = 60 * k, 54 * k; cy = base - ry
    if half:
        c.ell(x, cy, rx, ry, fill=ONION, w=6)
        for i, f in enumerate((0.84, 0.64, 0.44, 0.24)):
            c.ell(x, cy + 4 * k, rx * f, ry * f, fill=ONION_IN if i % 2 == 0 else (236, 224, 190), w=4)
        c.rect(x - rx - 2, base - 6 * k, x + rx + 2, base, fill=ONION_D, w=0)
        return
    sway = math.sin(math.radians(ang)) * 30 * k
    c.poly([(x - 10 * k + sway * 0.5, cy - ry + 10 * k), (x + 10 * k + sway * 0.5, cy - ry + 10 * k), (x + 6 * k + sway, cy - ry - 34 * k), (x - 6 * k + sway, cy - ry - 34 * k)], fill=ONION_D, w=5)
    c.ell(x, cy, rx, ry, fill=ONION, w=6)
    c.arc(x, cy, rx * 0.55, ry * 0.95, 250, 290, fill=ONION_D, w=5)
    c.arc(x, cy, rx * 0.55, ry * 0.95, 70, 110, fill=ONION_D, w=5)
    c.ell(x - 26 * k, cy - 22 * k, 10 * k, 14 * k, fill=ONION_L, w=0)
    for dx in (-8, 0, 8): c.line([(x + dx * k, base - 2), (x + dx * 1.6 * k, base + 6 * k)], fill=(230, 220, 190), w=4)
    if face:
        ey = cy - 6 * k
        for sx in (-18, 18):
            c.rect(x + (sx - 6) * k, ey - 8 * k, x + (sx + 6) * k, ey + 8 * k, fill=INK, w=0)
        if face == "angry":
            c.line([(x - 30 * k, ey - 24 * k), (x - 8 * k, ey - 14 * k)], fill=INK, w=7 * k)
            c.line([(x + 30 * k, ey - 24 * k), (x + 8 * k, ey - 14 * k)], fill=INK, w=7 * k)
            c.rect(x - 14 * k, ey + 22 * k, x + 14 * k, ey + 28 * k, fill=INK, w=0)
        elif face == "cry":
            c.arc(x, ey + 34 * k, 12 * k, 8 * k, 200, 340, fill=INK, w=5)
            for sx in (-18, 18):
                c.ell(x + sx * k, ey + 18 * k + (t * 80) % (24 * k), 5 * k, 7 * k, fill=(120, 200, 255), w=3)
        else:
            c.arc(x, ey + 16 * k, 14 * k, 9 * k, 20, 160, fill=INK, w=5)

def knife(c, x, y, s=1.0, down=True):
    """Kitchen knife held at the handle centre (x, y); the blade points down (down=True) or to the right."""
    k = s
    if down:
        c.rect(x - 9 * k, y - 34 * k, x + 9 * k, y + 8 * k, fill=(120, 78, 48), w=5, r=4)
        c.poly([(x - 12 * k, y + 8 * k), (x + 12 * k, y + 8 * k), (x + 12 * k, y + 70 * k), (x - 12 * k, y + 50 * k)], fill=(214, 222, 232), w=5)
    else:
        c.rect(x - 34 * k, y - 9 * k, x + 8 * k, y + 9 * k, fill=(120, 78, 48), w=5, r=4)
        c.poly([(x + 8 * k, y - 12 * k), (x + 90 * k, y - 4 * k), (x + 70 * k, y + 12 * k), (x + 8 * k, y + 12 * k)], fill=(214, 222, 232), w=5)
