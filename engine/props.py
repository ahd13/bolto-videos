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

# ---------------- sea ----------------
ICE = (236, 246, 255); ICE_D = (170, 206, 236); ICE_L = (255, 255, 255)

def iceberg(c, x, water, s=1.0, face=None, t=0.0):
    """Stepped pixel iceberg standing on the `water` line (its bottom tier sits on it), about 340*s wide, 300*s tall.
    face: None | "angry" | "smug" (cartoon eyes and mouth on the big tier)."""
    k = s
    tiers = [(-170, 170, 0, 70), (-130, 120, 70, 150), (-90, 70, 150, 230), (-40, 30, 230, 300)]
    for x0, x1, y0, y1 in tiers:
        c.rect(x + x0 * k, water - y1 * k, x + x1 * k, water - y0 * k + (6 if y0 == 0 else 0), fill=ICE, w=6)
    for x0, x1, y0, y1 in tiers:                       # shade on the right side, highlight on the left
        c.rect(x + (x1 - 40) * k, water - y1 * k + 4 * k, x + (x1 - 5) * k, water - (y0 + 3) * k, fill=ICE_D, w=0)
        c.rect(x + (x0 + 7) * k, water - (y1 - 7) * k, x + (x0 + 24) * k, water - (y1 - 22) * k, fill=ICE_L, w=0)
    if face:
        ey = water - 110 * k
        for sx in (-50, 10):
            c.rect(x + (sx - 10) * k, ey - 12 * k, x + (sx + 10) * k, ey + 12 * k, fill=INK, w=0)
        if face == "angry":
            c.line([(x - 76 * k, ey - 34 * k), (x - 36 * k, ey - 20 * k)], fill=INK, w=7 * k)
            c.line([(x + 36 * k, ey - 34 * k), (x - 4 * k, ey - 20 * k)], fill=INK, w=7 * k)
            c.rect(x - 44 * k, ey + 34 * k, x + 4 * k, ey + 42 * k, fill=INK, w=0)
        else:
            c.arc(x - 20 * k, ey + 26 * k, 26 * k, 12 * k, 20, 160, fill=INK, w=6)

BOAT = (244, 242, 236); BOAT_D = (200, 196, 188); GUN = (150, 100, 62)

def lifeboat(c, x, top, s=1.0, part="both", num=None):
    """Side-view wooden lifeboat; `top` is the gunwale (rim) line, 400*s long. Draw part="back" first, then whoever
    sits inside (their feet about top + 60*s, hidden), then part="front" (the hull, which hides their legs)."""
    k = s; hw = 200 * k
    if part in ("back", "both"):
        c.rect(x - hw + 30 * k, top - 12 * k, x + hw - 30 * k, top, fill=GUN, w=5)       # far rim
    if part in ("front", "both"):
        c.poly([(x - hw - 14 * k, top - 14 * k), (x + hw + 14 * k, top - 14 * k), (x + hw - 50 * k, top + 96 * k), (x - hw + 50 * k, top + 96 * k)],
               fill=BOAT, w=6)
        c.rect(x - hw - 14 * k, top - 14 * k, x + hw + 14 * k, top + 4 * k, fill=GUN, w=5)    # near rim
        for yy in (34, 62):
            c.line([(x - hw + 10 * k + yy * 0.4 * k, top + yy * k), (x + hw - 10 * k - yy * 0.4 * k, top + yy * k)], fill=BOAT_D, w=4)
        if num: c.text(str(num), x + hw - 60 * k, top + 34 * k, 30 * k, fill=INK, sw=0)

def liner(c, x, water, s=1.0, funnels=4, funnel_col=(226, 160, 70), lights=True):
    """Side-view ocean liner floating with its waterline on `water`, bow to the right, about 980*s long.
    The red bottom goes 30*s under the waterline: draw the sea after it."""
    k = s; L = 460 * k
    c.poly([(x - L, water - 100 * k), (x + L + 40 * k, water - 112 * k), (x + L - 10 * k, water + 30 * k), (x - L + 30 * k, water + 30 * k)],
           fill=(26, 26, 32), w=6)
    c.rect(x - L + 30 * k, water - 4 * k, x + L - 10 * k, water + 30 * k, fill=(170, 50, 46), w=4)
    c.rect(x - L + 80 * k, water - 150 * k, x + L - 120 * k, water - 100 * k, fill=(240, 238, 230), w=5)
    c.rect(x - L + 170 * k, water - 186 * k, x + L - 230 * k, water - 150 * k, fill=(240, 238, 230), w=5)
    if lights:
        for i in range(int(2 * L / (40 * k)) - 1):
            px_ = x - L + 30 * k + i * 40 * k
            if px_ < x + L - 30 * k: c.rect(px_, water - 66 * k, px_ + 12 * k, water - 54 * k, fill=(255, 220, 120), w=0)
        for i in range(int((2 * L - 200 * k) / (50 * k))):
            px_ = x - L + 100 * k + i * 50 * k
            if px_ < x + L - 140 * k: c.rect(px_, water - 132 * k, px_ + 20 * k, water - 118 * k, fill=(255, 220, 120), w=0)
    xs = [x] if funnels == 1 else [x - L + 220 * k + i * (2 * L - 480 * k) / (funnels - 1) for i in range(funnels)]
    for fx in xs:
        c.rect(fx - 24 * k, water - 330 * k, fx + 24 * k, water - 186 * k, fill=funnel_col, w=5)
        c.rect(fx - 24 * k, water - 330 * k, fx + 24 * k, water - 300 * k, fill=(26, 26, 32), w=5)
    for mx in (x - L + 60 * k, x + L - 70 * k):
        c.line([(mx, water - 112 * k), (mx, water - 400 * k)], fill=(60, 50, 44), w=5)
    c.line([(x - L + 60 * k, water - 400 * k), (x + L - 70 * k, water - 400 * k)], fill=(60, 50, 44), w=2)

# ---------------- storage tank (riveted steel, e.g. the 1919 Boston molasses tank) ----------------
STEEL = (150, 152, 162)

def tank(c, x, floor, w=440, h=620, col=STEEL, paint=0.0, paint_col=(116, 70, 42), face=None, t=0.0, cracks=0.0,
         rivets=True):
    """Upright cylindrical tank centred on x, standing on `floor` (concrete footing included).
    paint 0..1: how far up it has been painted paint_col. face: None | "smug" | "angry" | "scared".
    cracks 0..1: zigzag cracks growing from the bottom seam."""
    h = max(h, 120)
    x0, x1, y0 = x - w / 2, x + w / 2, floor - h
    c.rect(x0 - 20, floor - 24, x1 + 20, floor, fill=(176, 170, 160), w=5)           # footing
    body_bot = floor - 24
    c.rect(x0, y0, x1, body_bot, fill=col, w=6)
    if paint > 0:
        c.rect(x0, body_bot - (body_bot - y0) * min(1, paint), x1, body_bot, fill=paint_col, w=6)
    hi = _shade(col, 1.12) ; lo = _shade(col, 0.8)
    c.rect(x0 + w * 0.12, y0 + 10, x0 + w * 0.2, body_bot - 6, fill=hi, w=0)            # lit stripe
    c.rect(x1 - w * 0.16, y0 + 6, x1 - 6, body_bot - 6, fill=lo, w=0)                   # shadow side
    if paint > 0:
        pt = body_bot - (body_bot - y0) * min(1, paint)
        if pt + 4 < body_bot - 8: c.rect(x0 + w * 0.12, pt + 4, x0 + w * 0.2, body_bot - 6, fill=_shade(paint_col, 1.15), w=0)
        if pt + 4 < body_bot - 8: c.rect(x1 - w * 0.16, pt + 4, x1 - 6, body_bot - 6, fill=_shade(paint_col, 0.8), w=0)
    rows = 6
    for r in range(1, rows):
        yy = y0 + (body_bot - y0) * r / rows
        c.line([(x0, yy), (x1, yy)], fill=INK, w=5)
        if rivets:
            for k in range(int(w / 40)):
                c.rect(x0 + 18 + k * 40, yy - 12, x0 + 24 + k * 40, yy - 6, fill=INK, w=0)
    # roof: low cone + vent
    c.poly([(x0 - 10, y0 + 4), (x - 30, y0 - 70), (x + 30, y0 - 70), (x1 + 10, y0 + 4)], fill=_shade(col, 0.9), w=6)
    c.rect(x - 24, y0 - 96, x + 24, y0 - 68, fill=_shade(col, 0.75), w=5)
    if cracks > 0:
        for sx, seed in ((-0.25, 1), (0.1, 2), (0.3, 3)):
            pts = []; yy = body_bot; xx = x + sx * w; L = (body_bot - y0) * 0.75 * min(1, cracks)
            n = 7
            for i in range(n + 1):
                pts.append((xx + (14 if (i + seed) % 2 else -14), body_bot - L * i / n))
            c.line(pts, fill=INK, w=7)
    if face:
        ey = y0 + h * 0.3; look = 8 * math.sin(t * 2)
        for sx in (-0.18, 0.18):
            ex_ = x + sx * w
            r_ = 30 if face == "scared" else 24
            c.rect(ex_ - r_ + look, ey - r_, ex_ + r_ + look, ey + r_, fill=(255, 255, 255), w=5)
            c.rect(ex_ - 8 + look, ey - 6, ex_ + 10 + look, ey + 14, fill=INK, w=0)
        if face == "angry" or face == "smug":
            tilt = 1 if face == "angry" else -0.4
            c.line([(x - 0.3 * w, ey - 44 - 10 * tilt), (x - 0.07 * w, ey - 34 + 10 * tilt)], fill=INK, w=10)
            c.line([(x + 0.3 * w, ey - 44 - 10 * tilt), (x + 0.07 * w, ey - 34 + 10 * tilt)], fill=INK, w=10)
        if face == "smug": c.arc(x + 20, ey + 70, 50, 18, 20, 160, fill=INK, w=8)
        elif face == "angry": c.rect(x - 50, ey + 64, x + 50, ey + 74, fill=INK, w=0)
        else: c.ell(x, ey + 76, 22, 26, fill=(90, 30, 40), w=6)

# ---------------- elevated railway (1900s steel trestle + streetcar-style train) ----------------
GIRDER = (70, 84, 96)

def el_track(c, y, floor, x0=-20, x1=1100, step=300, off=60):
    """Steel elevated track: deck girder at y (top), posts down to the floor every `step` px."""
    for k in range(int((x1 - x0) / step) + 1):
        px_ = x0 + off + k * step
        c.rect(px_ - 16, y + 40, px_ + 16, floor, fill=GIRDER, w=5)
        c.rect(px_ - 30, floor - 14, px_ + 30, floor, fill=_shade(GIRDER, 0.8), w=4)
    c.rect(x0, y, x1, y + 44, fill=GIRDER, w=6)
    for k in range(int((x1 - x0) / 60)):
        c.line([(x0 + 20 + k * 60, y + 6), (x0 + 50 + k * 60, y + 38)], fill=_shade(GIRDER, 0.7), w=5)
    c.rect(x0, y - 8, x1, y, fill=(60, 60, 64), w=0)

def el_train(c, x, bottom, s=1.0, col=(76, 140, 90), flip=False):
    """One elevated-railway car, wheels resting on `bottom` (the rail top), centred on x."""
    w, h = 380 * s, 150 * s
    x0, x1 = x - w / 2, x + w / 2; y0 = bottom - 22 * s - h
    for wx in (x0 + 60 * s, x1 - 60 * s):
        c.ell(wx, bottom - 12 * s, 16 * s, 12 * s, fill=(40, 40, 46), w=4)
    c.rect(x0, y0, x1, bottom - 22 * s, fill=col, w=6, r=8)
    c.rect(x0 - 8 * s, y0 - 18 * s, x1 + 8 * s, y0 + 6, fill=_shade(col, 0.7), w=6, r=8)        # roof
    for k in range(5):
        wx = x0 + 30 * s + k * 66 * s
        c.rect(wx, y0 + 26 * s, wx + 44 * s, y0 + 76 * s, fill=(250, 226, 150), w=4)
    c.rect(x0 + 6, y0 + 100 * s, x1 - 6, y0 + 110 * s, fill=YEL, w=0)

# ---------------- idea light bulb ----------------
def lightbulb(c, x, y, s=1.0, lit=True, t=0.0):
    """Cartoon idea bulb centred on the glass at (x, y): round glass, grey screw base below, rays when lit."""
    k = s
    if lit:
        for a in range(8):
            ang = a * math.pi / 4 + 0.15 * math.sin(t * 6)
            r0, r1 = 70 * k, (96 + 8 * math.sin(t * 10 + a)) * k
            c.line([(x + r0 * math.cos(ang), y + r0 * math.sin(ang)), (x + r1 * math.cos(ang), y + r1 * math.sin(ang))], fill=YEL, w=9 * k)
    glass = (255, 236, 120) if lit else (210, 214, 222)
    c.ell(x, y, 52 * k, 52 * k, fill=glass, w=6)
    c.rect(x - 22 * k, y + 40 * k, x + 22 * k, y + 56 * k, fill=glass, w=0)
    c.rect(x - 24 * k, y + 52 * k, x + 24 * k, y + 84 * k, fill=(150, 154, 166), w=5)
    c.line([(x - 24 * k, y + 66 * k), (x + 24 * k, y + 66 * k)], fill=INK, w=4)
    c.rect(x - 12 * k, y + 84 * k, x + 12 * k, y + 94 * k, fill=INK, w=0)
    c.rect(x - 26 * k, y - 30 * k, x - 14 * k, y - 10 * k, fill=(255, 255, 255), w=0)        # shine
    if lit: c.line([(x - 14 * k, y + 18 * k), (x, y), (x + 14 * k, y + 18 * k)], fill=(240, 150, 40), w=5)

# ---------------- staircase ----------------
def staircase(c, x0, floor, n=7, step_w=70, step_h=60, landing=170, col=(150, 96, 62), rail=True):
    """Straight staircase rising to the right from x0 on `floor`: n steps then a landing. Solid underneath (no gaps).
    Use stair_y(x, ...) with the same arguments to put feet on the steps."""
    top = floor - n * step_h
    dark = _shade(col, 0.75); light = _shade(col, 1.2)
    c.rect(x0 + n * step_w, top, x0 + n * step_w + landing, floor, fill=dark, w=6)              # landing block
    c.rect(x0 + n * step_w, top, x0 + n * step_w + landing, top + 16, fill=light, w=5)
    for k in range(n):
        sx = x0 + k * step_w; sy = floor - (k + 1) * step_h
        c.rect(sx, sy, sx + step_w, floor, fill=dark, w=6)
        c.rect(sx, sy, sx + step_w, sy + 16, fill=light, w=5)                                     # tread
    if rail:
        for k in range(0, n, 2):                                                                  # balusters
            bx = x0 + k * step_w + step_w / 2; by = floor - (k + 1) * step_h
            c.rect(bx - 6, by - 130, bx + 6, by, fill=(232, 210, 160), w=4)
        c.line([(x0 + step_w / 2, floor - step_h - 130), (x0 + n * step_w, top - 130)], fill=(120, 74, 46), w=16)

def stair_y(x, x0, floor, n=7, step_w=70, step_h=60):
    """Height of the walking surface at x for staircase(x0, floor, n, step_w, step_h)."""
    if x < x0: return floor
    k = int((x - x0) // step_w)
    return floor - min(k + 1, n) * step_h

# ---------------- space: rocket, Earth from orbit ----------------
def rocket(c, x, base, s=1.0, col=(236, 236, 240), stripe=(230, 60, 60), flame=0.0, t=0.0, window=True, open_top=False):
    """Upright cartoon rocket standing on its fins at (x, base). flame 0..1 draws an exhaust flame below base.
    open_top=True leaves the nose off (a tube someone can climb into); draw the rider before calling it."""
    k = s
    if flame > 0:
        fl = (120 + 30 * math.sin(t * 40)) * flame * k
        c.poly([(x - 40 * k, base - 4 * k), (x + 40 * k, base - 4 * k), (x, base + fl)], fill=(255, 150, 50), w=5)
        c.poly([(x - 20 * k, base - 4 * k), (x + 20 * k, base - 4 * k), (x, base + fl * 0.6)], fill=(255, 236, 120), w=0)
    top = base - 330 * k
    for d in (-1, 1):                                                           # fins rest on the base line
        c.poly([(x + d * 70 * k, base - 130 * k), (x + d * 120 * k, base - 20 * k), (x + d * 120 * k, base),
                (x + d * 70 * k, base)], fill=stripe, w=5)
    c.rect(x - 22 * k, base - 20 * k, x + 22 * k, base, fill=(120, 124, 136), w=5)          # nozzle
    c.rect(x - 70 * k, top, x + 70 * k, base - 16 * k, fill=col, w=6, r=8 * k)              # body
    c.rect(x + 34 * k, top + 10 * k, x + 54 * k, base - 30 * k, fill=_shade(col, 0.85), w=0)  # shaded side
    c.rect(x - 70 * k, base - 110 * k, x + 70 * k, base - 80 * k, fill=stripe, w=5)
    if not open_top:
        c.poly([(x - 70 * k, top + 4 * k), (x, top - 120 * k), (x + 70 * k, top + 4 * k)], fill=stripe, w=6)
    if window:
        c.ell(x, top + 90 * k, 34 * k, 34 * k, fill=(120, 190, 240), w=6)
        c.rect(x - 16 * k, top + 72 * k, x - 6 * k, top + 84 * k, fill=(255, 255, 255), w=0)

def earth(c, cx, cy, r, t=0.0, night=0.0, lights=0.0):
    """Big Earth disc (draw it partly off-screen for an 'orbit' horizon). night 0..1 darkens it, lights 0..1 pops
    city-light dots in. Land blobs stay inside the disc."""
    c.ell(cx, cy, r + 40, r + 40, fill=(120, 190, 255) if night < 0.5 else (40, 60, 120), w=0)  # atmosphere glow
    sea = tuple(int(a * (1 - night) + b * night) for a, b in zip((50, 110, 210), (14, 20, 50)))
    land = tuple(int(a * (1 - night) + b * night) for a, b in zip((90, 170, 80), (24, 34, 36)))
    sand = tuple(int(a * (1 - night) + b * night) for a, b in zip((210, 180, 110), (40, 38, 34)))
    c.ell(cx, cy, r, r, fill=sea, w=8)
    import random as _r
    rnd = _r.Random(5)
    for i in range(14):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05) + t * 0.02
        d = rnd.uniform(0.35, 0.82) * r
        bx, by = cx + d * math.cos(a), cy + d * math.sin(a)
        rr = rnd.uniform(0.06, 0.13) * r
        rr = min(rr, (r - d) * 0.8)
        if rr > 8: c.ell(bx, by, rr * 1.4, rr, fill=sand if i % 4 == 0 else land, w=0)
    if lights > 0:
        rnd = _r.Random(9)
        for i in range(60):
            a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05); d = rnd.uniform(0.3, 0.95) * r
            if rnd.random() > lights: continue
            bx, by = cx + d * math.cos(a), cy + d * math.sin(a)
            tw = 0.7 + 0.3 * math.sin(t * 5 + i)
            c.rect(bx - 6, by - 6, bx + 6, by + 6, fill=(255, int(214 * tw), int(100 * tw)), w=0)
    if night < 0.5:
        for i in range(5):                                                       # drifting clouds
            a = -math.pi * (0.15 + 0.17 * i) + t * 0.03
            d = (0.55 + 0.08 * (i % 3)) * r
            c.ell(cx + d * math.cos(a), cy + d * math.sin(a), 0.1 * r, 0.03 * r, fill=(250, 250, 255), w=0)

# ---------------- emu (ep19) ----------------
EMU = (96, 76, 60); EMU_D = (70, 54, 44); EMU_L = (140, 112, 86)
EMU_NECK = (104, 118, 144); EMU_HEAD = (84, 94, 114); EMU_LEG = (128, 118, 110); EMU_BEAK = (66, 58, 52)

def emu(c, x, floor, t=0.0, s=1.0, walk=None, run=False, flip=False, peck=0.0, flap=0.0, mood="normal", jump=0.0):
    """Side-view pixel emu (~320*s tall), toes exactly on `floor`, facing right (flip=True faces left).
    walk = distance/stride phase (legs step, body bobs); run=True -> long strides and the neck stretches forward.
    peck 0..1 lowers the head to the ground; flap 0..1 flaps the tiny wing; mood "normal" | "angry" | "smug" | "shock".
    jump 0..1 tucks the legs (pass a raised floor for a hop). Returns the head centre (x, y)."""
    d = -1 if flip else 1; k = s
    X = lambda a: x + d * a * k
    Y = lambda b: floor - b * k
    bob = 0.0; feet = [(-14, 0.0), (14, 0.0)]
    if walk is not None:
        stride, lift = (64, 46) if run else (34, 26)
        feet = []
        for i in range(2):
            ph = (walk % 1.0) * 2 * math.pi + i * math.pi
            feet.append((stride * math.sin(ph), max(0.0, math.cos(ph)) * lift))
        bob = (10 if run else 5) * abs(math.sin((walk % 1.0) * 2 * math.pi))
    if jump: feet = [(-30, 40 * jump), (-4, 46 * jump)]
    hip = (0, 150 + bob)
    for i, (fx, fl) in enumerate(feet):                                   # far leg first (darker)
        col = EMU_LEG if i == 1 else (104, 96, 90)
        knee = ((hip[0] + fx) / 2 - 22, (hip[1] + fl) / 2 + 6)
        pts = [(X(hip[0]), Y(hip[1])), (X(knee[0]), Y(knee[1])), (X(fx), Y(fl + 4))]
        c.line(pts, fill=INK, w=24 * k); c.line(pts, fill=col, w=13 * k)
        for ang in (-18, 0, 18):                                          # three toes
            a = math.radians(ang)
            tip = (fx + 30 * math.cos(a), fl + 2 + 30 * math.sin(a) * 0.5 if ang > 0 else fl + 2)
            c.line([(X(fx), Y(fl + 2)), (X(tip[0]), Y(max(fl, tip[1])))], fill=INK, w=12 * k)
            c.line([(X(fx), Y(fl + 2)), (X(tip[0]), Y(max(fl, tip[1])))], fill=col, w=5 * k)
    by = 196 + bob
    c.poly([(X(-78), Y(by + 10)), (X(-126), Y(by - 40)), (X(-70), Y(by - 34))], fill=EMU_D, w=5)    # droopy tail
    c.ell(X(-4), Y(by), 92 * k, 60 * k, fill=EMU, w=6)
    for j in range(9):                                                    # shaggy fringe under the body
        fx0 = -78 + j * 18
        c.poly([(X(fx0), Y(by - 40 + abs(j - 4) * 3)), (X(fx0 + 9), Y(by - 66 + abs(j - 4) * 4)),
                (X(fx0 + 18), Y(by - 40 + abs(j - 4) * 3))], fill=EMU_D if j % 2 else EMU, w=0)
    for j in range(5):                                                    # feather strokes
        fx0 = -60 + j * 26; fy0 = by + 18 - (j % 2) * 18
        c.line([(X(fx0), Y(fy0)), (X(fx0 + 16), Y(fy0 - 10))], fill=EMU_L, w=5 * k)
    wy = by + 6 + 30 * flap * abs(math.sin(t * 30))                       # stubby wing
    c.poly([(X(-10), Y(by + 4)), (X(34), Y(wy + 14)), (X(36), Y(wy - 6))], fill=EMU_D, w=5)
    # neck + head
    if run: hx, hy = 112, 262 + bob
    else: hx, hy = 72, 318 + bob + 4 * math.sin(t * 2.2)
    if peck: hx, hy = hx + (126 - hx) * peck, hy + (40 - hy) * peck
    base = (50, by + 26)
    mid = ((base[0] + hx) / 2 + (10 if not run else -6), (base[1] + hy) / 2)
    pts = [(X(base[0]), Y(base[1])), (X(mid[0]), Y(mid[1])), (X(hx), Y(hy))]
    c.line(pts, fill=INK, w=36 * k); c.line(pts, fill=EMU_NECK, w=24 * k)
    c.ell(X(46), Y(by + 22), 30 * k, 32 * k, fill=EMU, w=0)                # feathery collar
    c.ell(X(hx), Y(hy), 26 * k, 21 * k, fill=EMU_HEAD, w=5)
    c.rect(min(X(hx - 18), X(hx + 8)), Y(hy + 26), max(X(hx - 18), X(hx + 8)), Y(hy + 14), fill=EMU_D, w=0)   # tuft
    c.poly([(X(hx + 18), Y(hy + 4)), (X(hx + 54), Y(hy - 4)), (X(hx + 18), Y(hy - 10))], fill=EMU_BEAK, w=4)
    ex, ey = X(hx + 6), Y(hy + 3)
    blink = (t % 2.7) < 0.1 and mood != "shock"
    if blink: c.rect(ex - 9 * k, ey - 2 * k, ex + 9 * k, ey + 2 * k, fill=INK, w=0)
    else:
        r = 12 if mood == "shock" else 9
        c.ell(ex, ey, r * k, r * k, fill=(255, 255, 255), w=4)
        c.rect(ex + d * 2 * k - 3 * k, ey - 4 * k, ex + d * 2 * k + 4 * k, ey + 4 * k, fill=INK, w=0)
        if mood == "angry": c.line([(ex - d * 12 * k, ey - 16 * k), (ex + d * 12 * k, ey - 6 * k)], fill=INK, w=6 * k)
        if mood == "smug": c.rect(ex - 11 * k, ey - 12 * k, ex + 11 * k, ey - 1 * k, fill=EMU_HEAD, w=0)
    return X(hx), Y(hy)

# ---------------- 1930s flatbed truck (ep19) ----------------
def old_truck(c, x, floor, s=1.0, flip=False, col=(116, 128, 84), t=0.0, spin=0.0):
    """1930s flatbed truck (~540*s long) facing right, wheels on `floor`; x = middle of the truck.
    spin = wheel rotation (distance / 50). Returns the flatbed deck top y (stand people there)."""
    d = -1 if flip else 1; k = s
    def R(x0, y0, x1, y1, fill, w=6, r=0):
        a, b = x + d * x0 * k, x + d * x1 * k
        c.rect(min(a, b), floor - y1 * k, max(a, b), floor - y0 * k, fill=fill, w=w, r=r * k)
    dk = _shade(col, 0.75); lt = _shade(col, 1.2)
    R(-270, 64, 250, 84, (60, 56, 52))                                    # chassis
    R(-270, 84, 40, 120, (150, 110, 70))                                  # wooden flatbed deck
    for j in range(6): R(-262 + j * 50, 86, -256 + j * 50, 118, (120, 86, 54), w=0)
    for px0 in (-270, -170, -70, 20): R(px0, 120, px0 + 14, 178, (150, 110, 70), w=5)   # rail posts
    R(-270, 160, 34, 174, (150, 110, 70), w=5)                            # top rail
    R(40, 84, 160, 272, col, r=14)                                        # cab
    R(64, 186, 140, 250, (190, 220, 240), w=5, r=6)                       # window
    R(150, 84, 286, 186, col, r=10)                                       # hood
    for j in range(3): R(176 + j * 30, 120, 186 + j * 30, 170, dk, w=0)   # hood vents
    R(280, 90, 300, 190, (200, 200, 205), w=5, r=4)                       # grille
    c.ell(x + d * 280 * k, floor - 206 * k, 18 * k, 18 * k, fill=(255, 236, 160), w=5)      # headlight
    for wx in (-160, 200):                                                # fenders + wheels
        c.ell(x + d * wx * k, floor - 66 * k, 70 * k, 46 * k, fill=dk, w=6)
        R(wx - 74, 40, wx + 74, 66, dk, w=0)
        cx, cy, r = x + d * wx * k, floor - 46 * k, 46 * k
        c.ell(cx, cy, r, r, fill=(40, 40, 46), w=6)
        c.ell(cx, cy, 24 * k, 24 * k, fill=(170, 170, 176), w=4)
        for j in range(4):
            a = spin * 2 * math.pi + j * math.pi / 2
            c.line([(cx, cy), (cx + 22 * k * math.cos(a), cy + 22 * k * math.sin(a))], fill=INK, w=5)
    R(40, 266, 160, 272, lt, w=0)
    return floor - 120 * k

# ---------------- gym ----------------
IRON = (70, 72, 86); IRON_L = (120, 124, 140); CHROME = (200, 204, 214)

def dumbbell(c, x, y, s=1.0, col=IRON, lift=0.0):
    """Dumbbell seen from the front, axis horizontal, centred on (x, y) (= where the hand grips), 130*s wide.
    col = plate colour (a tiny pink one reads as "baby weight")."""
    k = s
    c.rect(x - 46 * k, y - 6 * k, x + 46 * k, y + 6 * k, fill=CHROME, w=4)
    for sx in (-1, 1):
        c.rect(x + sx * 40 * k - 10 * k, y - 26 * k, x + sx * 40 * k + 10 * k, y + 26 * k, fill=col, w=5, r=4 * k)
        c.rect(x + sx * 56 * k - 8 * k, y - 20 * k, x + sx * 56 * k + 8 * k, y + 20 * k, fill=_shade(col, 0.8), w=5, r=4 * k)

def barbell(c, x, y, s=1.0, plates=3, col=(60, 60, 70)):
    """Barbell bar centred on (x, y) with `plates` big plates on each side (360*s wide bar)."""
    k = s
    c.rect(x - 180 * k, y - 6 * k, x + 180 * k, y + 6 * k, fill=CHROME, w=4)
    for sx in (-1, 1):
        for j in range(plates):
            px_ = x + sx * (128 + j * 18) * k
            h = (62 - j * 4) * k
            c.rect(px_ - 9 * k, y - h, px_ + 9 * k, y + h, fill=col if j % 2 == 0 else _shade(col, 1.4), w=5, r=4 * k)

def treadmill(c, x, floor, t=0.0, speed=0.0, w=380, col=(60, 62, 74), screen=None, dust=0.0):
    """Treadmill, console on the right, deck standing on `floor`. speed = belt speed (px/s) for the moving stripes.
    Returns the belt top y (put the runner's feet there). dust 0..1 draws cobwebs (nobody uses it)."""
    x0, x1 = x - w / 2, x + w / 2
    top = floor - 54
    c.rect(x1 - 40, floor - 340, x1 - 20, top, fill=IRON_L, w=5)                 # upright post
    c.rect(x1 - 110, floor - 380, x1 + 10, floor - 330, fill=col, w=6, r=8)        # console
    c.rect(x1 - 98, floor - 370, x1 - 2, floor - 342, fill=(40, 200, 120) if speed > 0 else (24, 40, 36), w=3)
    if screen: c.text(screen, x1 - 50, floor - 356, 18, fill=(10, 40, 20), sw=0)
    c.rect(x1 - 130, floor - 300, x1 - 40, floor - 286, fill=IRON_L, w=4)         # handle bar
    c.rect(x0, top, x1, floor - 16, fill=col, w=6, r=8)                            # deck
    c.rect(x0 + 16, top - 8, x1 - 16, top + 6, fill=(36, 36, 44), w=4)            # belt
    off = (t * speed) % 60
    for j in range(int(w / 60) + 1):
        bx = x1 - 20 - j * 60 - off
        if x0 + 20 < bx < x1 - 20: c.rect(bx - 3, top - 6, bx + 3, top + 4, fill=(80, 80, 92), w=0)
    for fx in (x0 + 24, x1 - 24): c.rect(fx - 14, floor - 16, fx + 14, floor, fill=INK, w=0)
    if dust > 0:
        r = 70 * dust; cx, cy = x1 - 30, floor - 330
        for a in range(0, 100, 25):
            aa = math.radians(90 + a)
            c.line([(cx, cy), (cx + r * math.cos(aa), cy + r * math.sin(aa) * 0.9)], fill=(230, 230, 236), w=3)
        for rr in (0.4, 0.75, 1.0):
            pts = [(cx + r * rr * math.cos(math.radians(90 + a)), cy + r * rr * math.sin(math.radians(90 + a)) * 0.9) for a in range(0, 76, 25)]
            c.line(pts, fill=(230, 230, 236), w=3)
    return top - 8

def weight_machine(c, x, floor, seat_top, col=(200, 60, 60), stack_up=0.0):
    """Weight machine: a padded bench (pad top exactly at `seat_top`) in front of a frame with a weight stack.
    stack_up lifts the top plates (px) when someone actually uses it."""
    c.rect(x - 30, floor - 520, x - 10, floor, fill=IRON_L, w=5)                  # frame behind
    c.rect(x + 150, floor - 520, x + 170, floor, fill=IRON_L, w=5)
    c.rect(x - 40, floor - 540, x + 180, floor - 515, fill=IRON_L, w=5)
    for j in range(8):                                                              # weight stack
        y = floor - 60 - j * 34 - (stack_up if j > 4 else 0)
        c.rect(x + 20, y - 28, x + 140, y, fill=(60, 60, 70) if j % 2 else (80, 80, 92), w=4)
    c.line([(x + 80, floor - 540), (x + 80, floor - 60 - 7 * 34 - 28 - stack_up)], fill=INK, w=5)
    if floor - seat_top > 60:                                                       # tall seat: pad on a post
        c.rect(x - 110, floor - 18, x + 110, floor, fill=IRON, w=5, r=4)
        c.rect(x - 20, seat_top + 30, x + 20, floor - 14, fill=IRON_L, w=5)
        c.rect(x - 140, seat_top, x + 140, seat_top + 34, fill=col, w=6, r=10)
    else:                                                                           # low seat: padded box on the floor
        c.rect(x - 140, floor - 14, x + 140, floor, fill=IRON, w=5, r=4)
        c.rect(x - 130, seat_top, x + 130, floor - 10, fill=col, w=6, r=8)

def phone(c, x, y, s=1.0, t=0.0, glow=True):
    """Smartphone held upright, centred on (x, y), with a scrolling feed."""
    k = s
    c.rect(x - 22 * k, y - 38 * k, x + 22 * k, y + 38 * k, fill=(30, 30, 40), w=4, r=6 * k)
    c.rect(x - 16 * k, y - 30 * k, x + 16 * k, y + 30 * k, fill=(120, 190, 255) if glow else (40, 50, 70), w=0)
    if glow:
        off = (t * 60) % 20
        for j in range(4):
            yy = y - 30 * k + (j * 20 - off + 6) * k
            if y - 28 * k < yy < y + 24 * k: c.rect(x - 12 * k, yy, x + 12 * k, yy + 6 * k, fill=(255, 255, 255), w=0)

# ---------------- farm chicken (long04) ----------------
HEN = (248, 246, 238); HEN_D = (196, 194, 190); HEN_LACE = (120, 120, 130); COMB = (226, 52, 52); BEAK = (250, 176, 50); HEN_LEG = (244, 196, 60)

def chicken(c, x, floor, t=0.0, s=1.0, walk=None, flip=False, peck=0.0, flap=0.0, headless=False, mood="normal", jump=0.0):
    """Side-view pixel rooster (~230*s tall with head), toes exactly on `floor`, facing right (flip=True faces left).
    walk = distance/stride phase; peck 0..1 dips the head (or the neck stub) forward; flap 0..1 flaps the wing.
    headless=True draws a short neck stub capped with a neat white bandage (cartoon, no gore).
    mood "normal" | "shock" | "angry". jump 0..1 tucks the legs. Returns the top of the head/neck (x, y)."""
    d = -1 if flip else 1; k = s
    X = lambda a: x + d * a * k
    Y = lambda b: floor - b * k
    bob = 0.0; feet = [(-12, 0.0), (12, 0.0)]
    if walk is not None:
        feet = []
        for i in range(2):
            ph = (walk % 1.0) * 2 * math.pi + i * math.pi
            feet.append((22 * math.sin(ph), max(0.0, math.cos(ph)) * 18))
        bob = 4 * abs(math.sin((walk % 1.0) * 2 * math.pi))
    if jump: feet = [(-16, 26 * jump), (4, 30 * jump)]
    hip = (0, 62 + bob)
    for i, (fx, fl) in enumerate(feet):
        col = HEN_LEG if i else _shade(HEN_LEG, 0.8)
        pts = [(X(hip[0]), Y(hip[1])), (X(fx - 6), Y((hip[1] + fl) / 2)), (X(fx), Y(fl + 2))]
        c.line(pts, fill=INK, w=16 * k); c.line(pts, fill=col, w=8 * k)
        for ang in (-20, 20):
            tx = fx + 22 * (1 if ang > 0 else -0.6)
            c.line([(X(fx), Y(fl + 2)), (X(tx), Y(fl + 2))], fill=INK, w=10 * k)
            c.line([(X(fx), Y(fl + 2)), (X(tx), Y(fl + 2))], fill=col, w=4 * k)
    by = 104 + bob
    for j in range(4):                                                    # tail fan (dark, glossy)
        a = math.radians(100 + j * 22 + 4 * math.sin(t * 3 + j))
        tx, ty = -46 + 70 * math.cos(a), by + 20 + 70 * math.sin(a)
        c.ell(X((tx - 46) / 2 - 6), Y((ty + by + 20) / 2 - 4), 11 * k, 26 * k, fill=(40, 44, 60) if j % 2 else (70, 80, 104), w=5)
    c.ell(X(-4), Y(by), 58 * k, 46 * k, fill=HEN, w=6)
    for j in range(5):                                                    # laced feather marks
        lx = -36 + (j % 3) * 22; ly = by - 18 - (j // 3) * 16
        c.arc(X(lx), Y(ly), 9 * k, 6 * k, 20, 160, fill=HEN_LACE, w=4)
    wy = 26 * flap * abs(math.sin(t * 28))
    c.ell(X(-8), Y(by + 6 + wy * 0.6), 30 * k, (18 + wy * 0.3) * k, fill=(236, 232, 220), w=5)
    c.arc(X(-8), Y(by + 4 + wy * 0.6), 18 * k, 8 * k, 20, 160, fill=HEN_LACE, w=4)
    # neck
    nx, ny = 38, by + 24
    if headless:
        tx, ty = 46 + 26 * peck, by + 60 - 22 * peck
        pts = [(X(nx), Y(ny)), (X(tx), Y(ty))]
        c.line(pts, fill=INK, w=40 * k); c.line(pts, fill=HEN, w=28 * k)
        c.ell(X(tx), Y(ty), 16 * k, 10 * k, fill=(255, 255, 255), w=5)
        c.rect(min(X(tx - 14), X(tx + 14)), Y(ty + 2), max(X(tx - 14), X(tx + 14)), Y(ty - 12), fill=(255, 255, 255), w=4)
        c.line([(X(tx - 10), Y(ty - 5)), (X(tx + 10), Y(ty - 5))], fill=(230, 120, 120), w=3 * k)
        return X(tx), Y(ty + 10)
    hx, hy = 50 + 40 * peck, by + 70 - 70 * peck + 2 * math.sin(t * 2.4)
    pts = [(X(nx), Y(ny)), (X(hx - 4), Y(hy - 10))]
    c.line(pts, fill=INK, w=36 * k); c.line(pts, fill=HEN, w=24 * k)
    for j in range(3): c.rect(min(X(hx - 18 + j * 12), X(hx - 8 + j * 12)), Y(hy + 34 - abs(j - 1) * 6), max(X(hx - 18 + j * 12), X(hx - 8 + j * 12)), Y(hy + 12), fill=COMB, w=4)
    c.ell(X(hx), Y(hy), 22 * k, 20 * k, fill=HEN, w=5)
    c.poly([(X(hx + 18), Y(hy + 6)), (X(hx + 42), Y(hy - 2)), (X(hx + 18), Y(hy - 8))], fill=BEAK, w=4)
    c.ell(X(hx + 12), Y(hy - 20), 7 * k, 10 * k, fill=COMB, w=3)          # wattle
    ex, ey = X(hx + 6), Y(hy + 4)
    if (t % 2.9) < 0.1 and mood != "shock": c.rect(ex - 6 * k, ey - 2 * k, ex + 6 * k, ey + 2 * k, fill=INK, w=0)
    else:
        r = 9 if mood == "shock" else 6
        c.ell(ex, ey, r * k, r * k, fill=(255, 255, 255), w=3)
        c.rect(ex + d * 1 * k - 2 * k, ey - 3 * k, ex + d * 1 * k + 3 * k, ey + 3 * k, fill=INK, w=0)
        if mood == "angry": c.line([(ex - d * 10 * k, ey - 12 * k), (ex + d * 8 * k, ey - 6 * k)], fill=INK, w=5 * k)
    return X(hx), Y(hy + 34)

# ---------------- chacma baboon (long04) ----------------
BAB = (128, 116, 96); BAB_D = (96, 86, 70); BAB_L = (170, 156, 130); BAB_SKIN = (70, 62, 66)

def baboon(c, x, floor, t=0.0, s=1.0, walk=None, flip=False, arms="down", mouth="closed", cap=None, look=0):
    """Upright chacma baboon seen 3/4 from the side (~260*s tall), feet on `floor`, facing right (flip faces left).
    arms: "down" | "up" | "reach" (both forward, e.g. pushing a trolley or a lever) | "pull" (reach with a tug
    animation) | "wave" | "salute". mouth "closed" | "grin" | "o". cap = colour of a little railway cap or None."""
    d = -1 if flip else 1; k = s
    X = lambda a: x + d * a * k
    Y = lambda b: floor - b * k
    bob = 0.0; lift = [0.0, 0.0]; sw = [0.0, 0.0]
    if walk is not None:
        ph = (walk % 1.0) * 2 * math.pi
        lift = [max(0, math.sin(ph)) * 16, max(0, -math.sin(ph)) * 16]; sw = [10 * math.cos(ph), -10 * math.cos(ph)]
        bob = 4 * abs(math.sin(ph))
    else: bob = 3 * math.sin(t * 2.2)
    # tail: arcs up from the back and hangs
    tb = [(X(-34), Y(100 + bob)), (X(-70), Y(150 + bob)), (X(-104), Y(150 + bob)), (X(-124), Y(96 + bob + 6 * math.sin(t * 3))), (X(-130), Y(50 + bob))]
    c.line(tb, fill=INK, w=20 * k); c.line(tb, fill=BAB_D, w=10 * k)
    # legs (short, bent)
    for i, lx in enumerate((-18, 20)):
        col = BAB_D if i == 0 else BAB
        fx = lx + sw[i]; fl = lift[i]
        pts = [(X(lx), Y(96 + bob)), (X(lx + 16 + sw[i] * 0.5), Y(52 + fl)), (X(fx), Y(10 + fl))]
        c.line(pts, fill=INK, w=34 * k); c.line(pts, fill=col, w=22 * k)
        c.rect(min(X(fx - 10), X(fx + 30)), Y(14 + fl), max(X(fx - 10), X(fx + 30)), Y(fl), fill=BAB_SKIN, w=4, r=4)
    # body
    c.ell(X(4), Y(140 + bob), 42 * k, 60 * k, fill=BAB, w=6)
    c.ell(X(14), Y(128 + bob), 20 * k, 36 * k, fill=BAB_L, w=0)
    # arms
    sh = (16, 178 + bob)
    if arms == "up": hands = [(30, 290), (60, 286)]
    elif arms in ("reach", "pull"):
        tug = 16 * math.sin(t * 6) if arms == "pull" else 0
        hands = [(96 - tug, 150), (104 - tug, 164)]
    elif arms == "wave": hands = [(20, 90), (70 + 14 * math.sin(t * 12), 270)]
    elif arms == "salute": hands = [(20, 90), (54, 238)]
    else: hands = [(4 + sw[1], 84), (30 + sw[0], 84)]
    for i, (hx_, hy_) in enumerate(hands):
        col = BAB_D if i == 0 else BAB
        el = ((sh[0] + hx_) / 2 + (8 if arms in ("up", "wave", "salute") else 4), (sh[1] + hy_ + bob) / 2 - (0 if arms in ("up",) else 6))
        pts = [(X(sh[0]), Y(sh[1])), (X(el[0]), Y(el[1])), (X(hx_), Y(hy_ + bob * 0.5))]
        c.line(pts, fill=INK, w=28 * k); c.line(pts, fill=col, w=17 * k)
        c.ell(X(hx_), Y(hy_ + bob * 0.5), 11 * k, 11 * k, fill=BAB_SKIN, w=4)
    # head with long muzzle
    hx, hy = 34, 238 + bob
    c.ell(X(hx - 4), Y(hy + 4), 36 * k, 34 * k, fill=BAB, w=6)
    c.ell(X(hx - 24), Y(hy - 2), 14 * k, 22 * k, fill=BAB_L, w=0)                 # cheek fur
    mz = [(X(hx + 6), Y(hy + 18)), (X(hx + 84), Y(hy + 2)), (X(hx + 86), Y(hy - 18)), (X(hx + 4), Y(hy - 24))]
    c.poly(mz, fill=BAB_SKIN, w=5)
    c.rect(min(X(hx + 76), X(hx + 84)), Y(hy), max(X(hx + 76), X(hx + 84)), Y(hy - 8), fill=INK, w=0)   # nostril
    ex, ey = X(hx + 8 + look * 2), Y(hy + 20)
    c.rect(min(X(hx - 6), X(hx + 26)), Y(hy + 34), max(X(hx - 6), X(hx + 26)), Y(hy + 26), fill=BAB_D, w=0)  # brow
    if (t % 3.1) < 0.12: c.rect(ex - 7 * k, ey - 2 * k, ex + 7 * k, ey + 2 * k, fill=INK, w=0)
    else:
        c.ell(ex, ey, 8 * k, 7 * k, fill=(250, 230, 160), w=3); c.rect(ex + d * 2 * k - 2 * k, ey - 3 * k, ex + d * 2 * k + 3 * k, ey + 3 * k, fill=INK, w=0)
    if mouth == "grin": c.line([(X(hx + 20), Y(hy - 20)), (X(hx + 64), Y(hy - 22))], fill=(250, 250, 240), w=6 * k)
    elif mouth == "o": c.ell(X(hx + 46), Y(hy - 22), 9 * k, 8 * k, fill=(120, 36, 50), w=4)
    c.ell(X(hx - 34), Y(hy + 22), 10 * k, 12 * k, fill=BAB_SKIN, w=4)              # ear
    if cap:
        c.rect(min(X(hx - 44), X(hx + 30)), Y(hy + 62), max(X(hx - 44), X(hx + 30)), Y(hy + 34), fill=cap, w=5, r=6)
        c.rect(min(X(hx + 20), X(hx + 56)), Y(hy + 40), max(X(hx + 20), X(hx + 56)), Y(hy + 32), fill=_shade(cap, 0.7), w=4)
    return X(hx), Y(hy + 40)

# ---------------- steam train (long04) ----------------
def steam_loco(c, x, rail, s=1.0, flip=False, col=(46, 50, 62), trim=(200, 60, 50), t=0.0, spin=0.0, smoke=True):
    """1880s steam locomotive side view (~560*s long), wheels on `rail`, facing right (flip faces left); x = middle.
    spin = wheel rotation (distance / 60). Returns the chimney top (x, y) for steam puffs."""
    d = -1 if flip else 1; k = s
    def R(x0, y0, x1, y1, fill, w=6, r=0):
        a, b = x + d * x0 * k, x + d * x1 * k
        c.rect(min(a, b), rail - y1 * k, max(a, b), rail - y0 * k, fill=fill, w=w, r=r * k)
    R(-280, 50, 270, 80, (40, 40, 46))                                      # frame
    R(-130, 80, 240, 220, col, r=40)                                        # boiler
    for bx in (-60, 40, 140): R(bx, 80, bx + 12, 220, _shade(col, 1.4), w=0)
    R(200, 220, 240, 330, col, w=6); R(186, 330, 254, 350, trim, w=5)       # chimney
    R(40, 220, 100, 262, (200, 170, 70), w=5, r=14)                         # dome
    R(-280, 80, -130, 300, trim, w=6)                                       # cab
    R(-250, 190, -160, 270, (250, 220, 140), w=5)                           # cab window
    R(-300, 296, -110, 316, (40, 40, 46), w=5)                              # cab roof
    c.poly([(x + d * 270 * k, rail - 20 * k), (x + d * 330 * k, rail - 20 * k), (x + d * 270 * k, rail - 80 * k)], fill=(150, 150, 160), w=5)  # cow-catcher
    c.ell(x + d * 250 * k, rail - 250 * k, 18 * k, 18 * k, fill=(255, 236, 160), w=5)      # lamp
    for wx, r in ((-200, 50), (-60, 62), (90, 62), (210, 40)):
        cx, cy, rr = x + d * wx * k, rail - r * k, r * k
        c.ell(cx, cy, rr, rr, fill=trim, w=6); c.ell(cx, cy, rr * 0.3, rr * 0.3, fill=(60, 60, 66), w=4)
        for j in range(6):
            a = spin * 2 * math.pi + j * math.pi / 3
            c.line([(cx, cy), (cx + rr * 0.85 * math.cos(a), cy + rr * 0.85 * math.sin(a))], fill=INK, w=4)
    a = spin * 2 * math.pi                                                  # coupling rod
    p1 = (x + d * (-60 * k) + 30 * k * math.cos(a), rail - 62 * k + 30 * k * math.sin(a))
    p2 = (x + d * (90 * k) + 30 * k * math.cos(a), rail - 62 * k + 30 * k * math.sin(a))
    c.line([p1, p2], fill=(200, 200, 210), w=10 * k)
    top = (x + d * 220 * k, rail - 350 * k)
    if smoke:
        for j in range(5):
            u = (t * 0.9 + j / 5) % 1
            c.ell(top[0] - d * 120 * u * k, top[1] - 200 * u * k, (20 + 50 * u) * k, (16 + 40 * u) * k, fill=(236, 236, 240) if j % 2 else (210, 210, 220), w=4)
    return top

def rail_track(c, rail, x0=-20, x1=1940):
    """Rails + wooden sleepers; wheels sit on `rail`."""
    for xx in range(int(x0), int(x1), 70): c.rect(xx, rail + 4, xx + 44, rail + 26, fill=(110, 76, 50), w=4)
    c.rect(x0, rail - 2, x1, rail + 10, fill=(170, 170, 180), w=4)

# ---------------- village: hut, junk windmill, bicycle, fan, radio, bookshelf ----------------
MUD = (196, 120, 76); THATCH = (214, 176, 96)

def hut(c, x, floor, w=360, h=230, lit=0.0, col=MUD, door=True):
    """Mud-brick house with a thatched roof, centred on x, standing on `floor`. lit 0..1 makes the window glow.
    Returns the window centre (x, y)."""
    x0, x1, y0 = x - w / 2, x + w / 2, floor - h
    c.rect(x0, y0, x1, floor, fill=col, w=6)
    for j in range(1, int(h / 34)):                                       # brick courses
        y = y0 + j * 34
        c.line([(x0 + 6, y), (x1 - 6, y)], fill=_shade(col, 0.8), w=4)
        for k in range(int(w / 60)):
            bx = x0 + 30 + k * 60 + (30 if j % 2 else 0)
            if bx < x1 - 20: c.line([(bx, y - 30), (bx, y)], fill=_shade(col, 0.8), w=4)
    c.poly([(x0 - 50, y0 + 10), (x, y0 - h * 0.62), (x1 + 50, y0 + 10)], fill=THATCH, w=6)    # thatch roof
    for j in range(7):
        a = (j + 1) / 8
        c.line([(x, y0 - h * 0.62 + 20), (x0 - 50 + (w + 100) * a, y0 + 4)], fill=_shade(THATCH, 0.78), w=4)
    if door:
        c.rect(x - w * 0.36, floor - 150, x - w * 0.36 + 80, floor, fill=(64, 42, 34), w=5)
    wx, wy = x + w * 0.2, y0 + h * 0.42
    glow = tuple(int(a + (b - a) * lit) for a, b in zip((52, 40, 46), (255, 222, 110)))
    if lit > 0.3:
        c.ell(wx, wy, 90 * lit, 80 * lit, fill=(255, 236, 160), ol=None, w=0)
    c.rect(wx - 44, wy - 40, wx + 44, wy + 40, fill=glow, w=5)
    c.line([(wx, wy - 40), (wx, wy + 40)], fill=INK, w=4)
    return wx, wy

POLE = (150, 104, 62); BLADE = (120, 170, 210)

def junk_windmill(c, x, floor, h=700, t=0.0, spin=0.0, built=1.0, rotor=True, s=1.0):
    """The junk windmill: two blue-gum poles with rungs (a ladder), a platform, a bicycle-wheel hub with four
    flattened-pipe blades and a tail vane. Feet exactly on `floor`. spin = rotor angle in turns.
    built 0..1 grows the tower from the ground. Returns (hub_x, hub_y, rung_gap, pole_xs)."""
    k = s
    top = floor - h * built
    lx, rx = x - 60 * k, x + 60 * k
    for px_ in (lx, rx):                                                   # upright poles (plain rectangles)
        c.rect(px_ - 14 * k, top, px_ + 14 * k, floor, fill=POLE, w=5)
        c.rect(px_ - 14 * k, top, px_ - 6 * k, floor, fill=_shade(POLE, 1.15), w=0)
    gap = 70 * k
    n = int((floor - top) / gap)
    for j in range(1, n + 1):                                             # rungs = ladder
        y = floor - j * gap
        if y > top + 10: c.rect(lx + 14 * k, y - 6 * k, rx - 14 * k, y + 6 * k, fill=_shade(POLE, 0.85), w=4)
    if built < 0.999 or not rotor:
        return x, top, gap, (lx, rx)
    c.rect(lx - 40 * k, top - 14 * k, rx + 40 * k, top + 10 * k, fill=_shade(POLE, 0.9), w=5)    # platform
    hx, hy = x, top - 70 * k
    c.rect(x - 10 * k, hy, x + 10 * k, top - 14 * k, fill=(110, 110, 116), w=4)                     # shaft post
    c.rect(x + 20 * k, hy - 14 * k, x + 150 * k, hy + 6 * k, fill=(150, 150, 156), w=4)             # tail boom
    c.rect(x + 120 * k, hy - 70 * k, x + 170 * k, hy + 40 * k, fill=(200, 80, 60), w=5)             # tail vane
    for j in range(4):                                                     # blades
        a = spin * 2 * math.pi + j * math.pi / 2
        p0 = (hx + 30 * k * math.cos(a), hy + 30 * k * math.sin(a))
        p1 = (hx + 190 * k * math.cos(a), hy + 190 * k * math.sin(a))
        c.line([p0, p1], fill=INK, w=40 * k); c.line([p0, p1], fill=BLADE, w=28 * k)
    c.ell(hx, hy, 40 * k, 40 * k, fill=(60, 60, 66), w=5)                  # bicycle-wheel hub
    c.ell(hx, hy, 14 * k, 14 * k, fill=(190, 190, 196), w=4)
    return hx, hy, gap, (lx, rx)

def bicycle(c, x, floor, s=1.0, wheels=2, spin=0.0, col=(200, 60, 60)):
    """Side-view bicycle, wheels resting on `floor`. wheels=1 -> the broken one (rear wheel only)."""
    k = s; r = 70 * k
    rw, fw = x - 110 * k, x + 110 * k
    for j, wx in enumerate((rw, fw)):
        if j == 1 and wheels < 2:
            continue
        c.ell(wx, floor - r, r, r, fill=None, ol=INK, w=10 * k)
        for i in range(4):
            a = spin * 2 * math.pi + i * math.pi / 4
            c.line([(wx - r * 0.9 * math.cos(a), floor - r - r * 0.9 * math.sin(a)),
                    (wx + r * 0.9 * math.cos(a), floor - r + r * 0.9 * math.sin(a))], fill=(150, 150, 156), w=3)
        c.ell(wx, floor - r, 8 * k, 8 * k, fill=INK, w=0)
    hub = (x - 20 * k, floor - r)
    seat = (x - 40 * k, floor - r - 90 * k); head = (x + 70 * k, floor - r - 100 * k)
    frame = [((rw, floor - r), hub), (hub, seat), ((rw, floor - r), seat), (seat, head), (hub, head), (head, (fw, floor - r))]
    for a, b in frame:
        c.line([a, b], fill=INK, w=16 * k); c.line([a, b], fill=col, w=8 * k)
    c.rect(seat[0] - 30 * k, seat[1] - 12 * k, seat[0] + 26 * k, seat[1] + 2 * k, fill=(50, 50, 56), w=4)
    c.rect(head[0] - 6 * k, head[1] - 30 * k, head[0] + 6 * k, head[1], fill=(150, 150, 156), w=3)
    c.rect(head[0] - 30 * k, head[1] - 36 * k, head[0] + 20 * k, head[1] - 26 * k, fill=(60, 60, 66), w=3)
    c.ell(hub[0], hub[1], 16 * k, 16 * k, fill=(150, 150, 156), w=4)

def fan(c, x, y, s=1.0, ang=0.0, col=(120, 130, 120)):
    """Old tractor cooling fan seen from the front, centred at (x, y); ang in turns."""
    k = s
    c.ell(x, y, 80 * k, 80 * k, fill=(70, 72, 70), w=6)
    for j in range(4):
        a = ang * 2 * math.pi + j * math.pi / 2
        c.ell(x + 46 * k * math.cos(a), y + 46 * k * math.sin(a), 30 * k, 30 * k, fill=col, w=4)
    c.ell(x, y, 18 * k, 18 * k, fill=(170, 100, 60), w=4)

def radio(c, x, floor, s=1.0, col=(150, 80, 56)):
    """Small boxy radio standing on `floor` with a speaker grille, a dial and an antenna."""
    k = s
    c.line([(x + 50 * k, floor - 110 * k), (x + 90 * k, floor - 200 * k)], fill=(180, 180, 186), w=6)
    c.rect(x - 90 * k, floor - 110 * k, x + 90 * k, floor, fill=col, w=5, r=12 * k)
    c.ell(x - 36 * k, floor - 55 * k, 34 * k, 34 * k, fill=(60, 50, 50), w=4)
    for j in range(3): c.rect(x - 58 * k, floor - 75 * k + j * 16 * k, x - 14 * k, floor - 69 * k + j * 16 * k, fill=(110, 90, 80), w=0)
    c.rect(x + 20 * k, floor - 80 * k, x + 70 * k, floor - 54 * k, fill=(250, 226, 150), w=4)
    c.ell(x + 46 * k, floor - 28 * k, 12 * k, 12 * k, fill=(220, 220, 224), w=3)

def bookshelf(c, x, floor, w=380, h=460, col=(140, 92, 56)):
    """Wooden bookshelf on `floor` with three shelves of coloured book spines."""
    x0, x1, y0 = x - w / 2, x + w / 2, floor - h
    c.rect(x0, y0, x1, floor, fill=_shade(col, 0.7), w=6)
    cols = [(200, 70, 60), (70, 130, 200), (230, 190, 70), (80, 170, 100), (170, 90, 170), (230, 140, 60)]
    sh = (h - 30) / 3
    for r in range(3):
        sy = y0 + 15 + (r + 1) * sh
        bx = x0 + 18; j = r * 2
        while bx < x1 - 40:
            bw = 26 + (j * 7) % 18; bh = sh - 22 - (j * 11) % 30
            c.rect(bx, sy - bh, bx + bw, sy - 4, fill=cols[j % len(cols)], w=4)
            bx += bw + 4; j += 1
        c.rect(x0, sy - 4, x1, sy + 10, fill=col, w=5)
    c.rect(x0, y0, x1, y0 + 18, fill=col, w=5)

def laptop(c, x, top, s=1.0, col=(70, 74, 90), screen=(30, 40, 60), lid=1.0):
    """Generic laptop (no logo) standing on a table whose top is `top`, centred on x, about 300*s wide.
    lid 0..1 = how open. Returns the screen box (x0, y0, x1, y1) to draw on (None when closed)."""
    k = s
    c.rect(x - 160 * k, top - 22 * k, x + 160 * k, top, fill=_shade(col, 1.15), w=5, r=6)        # base
    c.rect(x - 50 * k, top - 14 * k, x + 50 * k, top - 8 * k, fill=_shade(col, 0.7), w=0)
    if lid < 0.1: return None
    h = 210 * k * lid
    c.rect(x - 140 * k, top - 22 * k - h, x + 140 * k, top - 22 * k, fill=col, w=6, r=8)          # lid
    box = (x - 124 * k, top - 22 * k - h + 16 * k, x + 124 * k, top - 36 * k)
    c.rect(*box, fill=screen, w=3)
    return box

def backpack(c, x, floor, s=1.0, col=(210, 70, 60), open_=0.0):
    """Upright backpack standing on `floor`, centred on x, about 220*s wide and 260*s tall. open_ 0..1 flips the top
    flap back so things can drop in (the opening is at y = floor - 250*s)."""
    k = s; y0 = floor - 250 * k
    c.rect(x - 110 * k, y0, x + 110 * k, floor, fill=col, w=6, r=int(30 * k))
    c.rect(x - 80 * k, floor - 120 * k, x + 80 * k, floor - 20 * k, fill=_shade(col, 0.82), w=5, r=int(16 * k))  # pocket
    c.rect(x - 30 * k, floor - 112 * k, x + 30 * k, floor - 96 * k, fill=(60, 60, 70), w=0)                       # zip
    c.rect(x - 30 * k, y0 - 40 * k, x + 30 * k, y0 + 6 * k, fill=None, ol=INK, w=int(10 * k))                    # handle
    if open_ > 0.05:
        c.rect(x - 96 * k, y0 + 6 * k, x + 96 * k, y0 + 40 * k, fill=(40, 30, 34), w=4)                          # opening
        lift = 80 * k * open_
        c.rect(x - 110 * k, y0 - lift - 40 * k, x + 110 * k, y0 - lift, fill=_shade(col, 1.1), w=5, r=int(14 * k))  # flap up
    else:
        c.rect(x - 110 * k, y0, x + 110 * k, y0 + 90 * k, fill=_shade(col, 1.1), w=5, r=int(26 * k))            # flap
        c.rect(x - 14 * k, y0 + 70 * k, x + 14 * k, y0 + 98 * k, fill=YEL, w=3)

def ant(c, x, y, s=1.0, t=0.0, flip=False, walk=None, col=(60, 40, 36), bite=0.0, stalk=0.0, legs_out=0.0):
    """Side-view pixel ant (~240*s long) centred on its thorax at (x, y), facing right (flip faces left); feet at
    y + 50*s. walk = cycle phase for leg motion. bite 0..1 opens/closes the jaws. stalk 0..1 grows a fungus stalk out of
    the back of the head (zombie-ant fungus). legs_out 0..1 stiffens the legs outward (death grip)."""
    d = -1 if flip else 1; k = s
    hx = x + d * 78 * k; ax = x - d * 92 * k
    # legs (3 pairs, from the thorax)
    for i, lx in enumerate((-22, 0, 22)):
        ph = (walk or 0) * 2 * math.pi + i * 2.1
        sw = 16 * math.sin(ph) if walk is not None else 0
        for side in (0, 1):
            off = sw * (1 if side == 0 else -1)
            kx = x + d * (lx + (lx * 0.6)) * k + off * k
            spread = 1 + 0.6 * legs_out
            c.line([(x + d * lx * k, y + 4 * k), (kx + d * (lx * 0.4) * spread * k, y - 18 * k),
                    (x + d * (lx * 1.9 * spread) * k + off * k, y + 50 * k)], fill=INK if side else _shade(col, 0.8), w=int(7 * k) + 1)
    c.ell(ax, y - 6 * k, 58 * k, 42 * k, fill=col, w=5)                      # abdomen
    c.ell(ax - d * 14 * k, y - 20 * k, 16 * k, 10 * k, fill=_shade(col, 1.6), w=0)
    c.ell(x, y - 4 * k, 34 * k, 22 * k, fill=col, w=5)                       # thorax
    c.ell(hx, y - 14 * k, 32 * k, 28 * k, fill=col, w=5)                     # head
    c.rect(hx + d * 6 * k - 6 * k, y - 26 * k, hx + d * 6 * k + 6 * k, y - 14 * k, fill=(250, 250, 250), w=0)  # eye
    c.rect(hx + d * 8 * k - 3 * k, y - 22 * k, hx + d * 8 * k + 3 * k, y - 16 * k, fill=INK, w=0)
    gap = 14 * k * (0.5 + 0.5 * math.sin(bite * math.pi * 2)) if bite else 10 * k
    jx = hx + d * 30 * k
    c.line([(jx, y - 6 * k), (jx + d * 22 * k, y - 6 * k - gap / 2)], fill=INK, w=int(8 * k) + 1)       # jaws
    c.line([(jx, y - 2 * k), (jx + d * 22 * k, y - 2 * k + gap / 2)], fill=INK, w=int(8 * k) + 1)
    for sgn in (1, -1):                                                     # antennae
        c.line([(hx + d * 8 * k, y - 38 * k), (hx + d * (30 + 6 * sgn) * k, y - 78 * k), (hx + d * (56 + 6 * sgn) * k, y - 70 * k)],
               fill=INK, w=int(6 * k) + 1)
    if stalk > 0.02:
        top = y - 40 * k - 200 * k * stalk
        c.line([(hx - d * 10 * k, y - 36 * k), (hx - d * 24 * k, (y - 36 * k + top) / 2), (hx - d * 16 * k, top)],
               fill=(220, 190, 120), w=int(14 * k) + 1)
        if stalk > 0.6:
            q = (stalk - 0.6) / 0.4
            c.ell(hx - d * 16 * k, top, 22 * k * q + 2, 30 * k * q + 2, fill=(240, 150, 60), w=4)

# ---------------- black hole (ep25) ----------------
def black_hole(c, x, y, r, t=0.0, spin=1.0, glow=True, face=None, core=(0, 0, 0)):
    """Cartoon black hole centred on (x, y): black disc of radius r, a glowing orange ring hugging it, and a flat
    swirling disk of hot gas (about 4.4*r wide) seen slightly from above. Draw what falls IN FRONT of it afterwards.
    spin scales the swirl speed. core = colour of the hole (a dark purple lets Bolto's black hoodie read on it). face="grin"/"o" adds two hungry eyes and a mouth (for comedy beats)."""
    R, Ri = 2.2 * r, 1.25 * r                         # disk outer / inner radius
    tilt = 0.28
    if glow:
        c.ell(x, y, R + 60, R * tilt + 90 + r * 0.6, fill=(60, 24, 70), w=0)
        c.ell(x, y, r * 1.5, r * 1.5, fill=(90, 34, 80), w=0)
    def ring(a0, a1, rout, rin, col):
        n = 24
        outer = [(x + rout * math.cos(a0 + (a1 - a0) * i / n), y + rout * tilt * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
        inner = [(x + rin * math.cos(a1 - (a1 - a0) * i / n), y + rin * tilt * math.sin(a1 - (a1 - a0) * i / n)) for i in range(n + 1)]
        c.poly(outer + inner, fill=col, w=0)
    # back half of the disk (behind the hole)
    ring(math.pi, 2 * math.pi, R, Ri, (230, 110, 50)); ring(math.pi, 2 * math.pi, (R + Ri) / 2, Ri, (255, 190, 90))
    # light bent over the top: a bright ring hugging the hole
    c.ell(x, y, r + 16, r + 16, fill=(255, 170, 70), w=0)
    c.ell(x, y, r + 7, r + 7, fill=(255, 236, 170), w=0)
    c.ell(x, y, r, r, fill=core, w=0)
    # front half of the disk
    ring(0, math.pi, R, Ri, (230, 110, 50)); ring(0, math.pi, (R + Ri) / 2, Ri, (255, 190, 90))
    c.arc(x, y, R, R * tilt, 0, 180, fill=INK, w=6); c.arc(x, y, R, R * tilt, 180, 360, fill=INK, w=6)
    # swirling hot blobs riding the disk
    for k in range(10):
        a = t * 1.6 * spin + k * 2 * math.pi / 10
        rr = Ri + (R - Ri) * (0.25 + 0.5 * ((k * 37) % 10) / 10)
        bx, by = x + rr * math.cos(a), y + rr * tilt * math.sin(a)
        if math.sin(a) < 0 and abs(bx - x) < r * 0.95 and by > y - r: continue      # hidden behind the hole
        sz = 10 if math.sin(a) > 0 else 7
        c.rect(bx - sz, by - sz * 0.6, bx + sz, by + sz * 0.6, fill=(255, 245, 200), w=0)
    if face:
        blink = (t % 2.7) < 0.12
        for sx in (-1, 1):
            ex = x + sx * r * 0.38; ey = y - r * 0.38
            if blink: c.line([(ex - r * 0.14, ey), (ex + r * 0.14, ey)], fill=(255, 236, 170), w=6)
            else:
                c.rect(ex - r * 0.14, ey - r * 0.12, ex + r * 0.14, ey + r * 0.12, fill=(255, 236, 170), w=0)
                c.rect(ex - r * 0.04 + sx * r * 0.04, ey - r * 0.06, ex + r * 0.06 + sx * r * 0.04, ey + r * 0.06, fill=(0, 0, 0), w=0)
        if face == "grin": c.arc(x, y - r * 0.02, r * 0.42, r * 0.28, 15, 165, fill=(255, 236, 170), w=8)
        else: c.ell(x, y + r * 0.02, r * 0.14, r * 0.12, fill=None, ol=(255, 236, 170), w=6)

# ---------------- 1904 race ----------------
CAR04 = (176, 40, 44); BRASS = (226, 180, 70)

def old_car(c, x, floor, s=1.0, flip=False, col=CAR04, t=0.0, spin=0.0, smoke=0.0):
    """1900s open 'horseless carriage' (~460*s long) facing right, big spoked wheels on `floor`; x = middle.
    spin = wheel turns (distance / 260). smoke 0..1 puffs grey smoke from the bonnet (breakdown).
    Returns (seat_top_y, driver_x, passenger_x) so people can sit in it."""
    d = -1 if flip else 1; k = s
    def R(x0, y0, x1, y1, fill, w=6, r=0):
        a, b = x + d * x0 * k, x + d * x1 * k
        c.rect(min(a, b), floor - y1 * k, max(a, b), floor - y0 * k, fill=fill, w=w, r=r * k)
    dk = _shade(col, 0.72)
    R(-230, 70, 220, 92, (50, 46, 44))                                    # chassis rail
    R(-220, 92, 40, 170, col, r=10)                                       # body tub
    R(-220, 92, 40, 108, dk, w=0)
    R(-200, 170, -40, 186, (90, 60, 40), w=5)                             # seat cushion
    R(-214, 170, -186, 270, (90, 60, 40), w=5, r=8)                       # seat back
    R(40, 92, 200, 150, col, r=12)                                        # bonnet
    for j in range(3): R(80 + j * 36, 106, 90 + j * 36, 138, dk, w=0)
    R(196, 96, 214, 160, BRASS, w=5, r=4)                                 # brass radiator
    c.ell(x + d * 214 * k, floor - 176 * k, 16 * k, 16 * k, fill=(255, 236, 160), w=5)    # brass lamp
    c.line([(x + d * 10 * k, floor - 170 * k), (x + d * 60 * k, floor - 250 * k)], fill=INK, w=8 * k)   # steering column
    c.line([(x + d * 34 * k, floor - 256 * k), (x + d * 86 * k, floor - 244 * k)], fill=INK, w=10 * k)  # wheel
    for wx in (-150, 150):
        cx, cy, r = x + d * wx * k, floor - 64 * k, 64 * k
        c.ell(cx, cy, r, r, fill=(40, 40, 46), w=6)
        c.ell(cx, cy, r - 12 * k, r - 12 * k, fill=(214, 186, 130), w=4)
        for j in range(6):
            a = spin * 2 * math.pi + j * math.pi / 3
            c.line([(cx, cy), (cx + (r - 14 * k) * math.cos(a), cy + (r - 14 * k) * math.sin(a))], fill=(120, 80, 50), w=5)
        c.ell(cx, cy, 10 * k, 10 * k, fill=BRASS, w=4)
    if smoke > 0:
        for j in range(4):
            u = (t * 1.2 + j / 4) % 1
            r = (20 + 40 * u) * k * smoke
            c.ell(x + d * (120 + 30 * math.sin(j * 2)) * k, floor - (170 + 220 * u) * k, r, r, fill=(150, 150, 156), w=4)
    return floor - 186 * k, x - d * 150 * k, x - d * 80 * k

def apple_tree(c, x, floor, s=1.0, t=0.0, apples=6, sway=True):
    """Orchard apple tree on `floor` (straight trunk, round crown, red apples). Returns the crown centre (x, y)."""
    k = s
    c.rect(x - 26 * k, floor - 260 * k, x + 26 * k, floor, fill=(130, 86, 54), w=6)
    c.rect(x - 26 * k, floor - 260 * k, x - 14 * k, floor, fill=(156, 108, 70), w=0)
    sw = 4 * math.sin(t * 1.8) if sway else 0
    cy = floor - 380 * k
    for dx, dy, r in ((-90, 20, 110), (90, 20, 110), (0, -60, 130), (0, 40, 120)):
        c.ell(x + dx * k + sw, cy + dy * k, r * k, r * k * 0.86, fill=(70, 150, 70), w=6)
    for dx, dy, r in ((-50, -40, 60), (50, -80, 50)):
        c.ell(x + dx * k + sw, cy + dy * k, r * k, r * k * 0.7, fill=(100, 180, 90), w=0)
    for j in range(apples):
        a = j * 2.4
        ax, ay = x + math.cos(a) * 120 * k + sw, cy + math.sin(a) * 70 * k + 20 * k
        c.ell(ax, ay, 18 * k, 18 * k, fill=(220, 50, 50), w=4)
    return x, cy

def apple(c, x, y, s=1.0, rotten=0.0):
    """One apple centred on (x, y); rotten 0..1 turns it brown with spots."""
    col = tuple(int(a + (b - a) * rotten) for a, b in zip((220, 50, 50), (130, 100, 50)))
    c.ell(x, y, 22 * s, 20 * s, fill=col, w=4)
    c.rect(x - 2 * s, y - 32 * s, x + 3 * s, y - 18 * s, fill=(90, 60, 40), w=0)
    c.ell(x + 10 * s, y - 26 * s, 9 * s, 5 * s, fill=(90, 170, 70), w=3)
    if rotten > 0.5:
        for dx, dy in ((-8, 4), (8, -4), (2, 10)): c.ell(x + dx * s, y + dy * s, 4 * s, 4 * s, fill=(70, 50, 30), w=0)

def well(c, x, floor, s=1.0, bucket=0.0):
    """Stone well on `floor`: round stone wall, two posts, a little roof and a bucket on a rope (bucket 0..1 = up)."""
    k = s
    c.rect(x - 130 * k, floor - 140 * k, x + 130 * k, floor, fill=(160, 160, 166), w=6)
    for j in range(3):
        y = floor - 140 * k + (j + 1) * 35 * k
        c.line([(x - 124 * k, y), (x + 124 * k, y)], fill=(120, 120, 126), w=4)
        for i in range(4):
            bx = x - 100 * k + i * 66 * k + (33 * k if j % 2 else 0)
            if bx < x + 120 * k: c.line([(bx, y - 35 * k), (bx, y)], fill=(120, 120, 126), w=4)
    c.rect(x - 140 * k, floor - 160 * k, x + 140 * k, floor - 140 * k, fill=(190, 190, 196), w=5)
    for px_ in (x - 110 * k, x + 110 * k): c.rect(px_ - 12 * k, floor - 380 * k, px_ + 12 * k, floor - 160 * k, fill=(130, 86, 54), w=5)
    c.poly([(x - 170 * k, floor - 370 * k), (x, floor - 470 * k), (x + 170 * k, floor - 370 * k)], fill=(170, 70, 60), w=6)
    c.rect(x - 110 * k, floor - 330 * k, x + 110 * k, floor - 318 * k, fill=(110, 76, 50), w=4)
    by = floor - 180 * k - 110 * k * bucket
    c.line([(x, floor - 318 * k), (x, by - 30 * k)], fill=(200, 180, 140), w=4)
    c.rect(x - 30 * k, by - 30 * k, x + 30 * k, by + 20 * k, fill=(140, 96, 60), w=5)
