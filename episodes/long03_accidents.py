"""Long video 03: 3 Inventions That Happened by Accident (ACCIDENTAL INVENTIONS story collection, widescreen).
Story 1: Percy Spencer and the microwave oven (Raytheon, 1940s). Story 2: Alexander Fleming and penicillin (London, 1928),
Florey & Chain (Oxford), the Peoria cantaloupe. Story 3: Frank Epperson and the Popsicle (Bay Area, 1905; patent 1924).
Real people appear only as generic pixel characters (no likeness).
Facts checked on: en.wikipedia.org (Percy Spencer), aps.org, history.com (microwave), livescience.com (Fleming, Sept 28 1928),
pbs.org/newshour (penicillin, Albert Alexander, Mary Hunt cantaloupe, Nobel speech warning), scientificdiscoveries.ars.usda.gov
("Moldy Mary"), npr.org (Popsicle: 1905, age 11, Epsicle, 1924 patent, Pop's 'Sicle, two-stick 5 cents, ~2 billion a year).
The candy-bar moment is told as "the story goes" (no primary source confirms it).
"""
import math, random
from pxw import C, W, INK, ground, cloud, sun, stars, ease, back, lerp, clamp, caption, BG6
from scenes_wide import sky, big_text
from rig import bolto_anim, hop
from people import person
from props import door, doorway

WIDE = True
_rect0 = C.rect
def _rect_safe(self, x0, y0, x1, y1, fill=None, ol=INK, w=6, r=0):
    """Guard against tiny rounded rects (PIL refuses a radius bigger than the box)."""
    if x1 < x0: x0, x1 = x1, x0
    if y1 < y0: y0, y1 = y1, y0
    if x1 - x0 < 1 or y1 - y0 < 1: return
    r = max(0, min(r, (x1 - x0) / 2 - 6, (y1 - y0) / 2 - 6))
    _rect0(self, x0, y0, x1, y1, fill=fill, ol=ol, w=w, r=r)
C.rect = _rect_safe
OUT = "bolto_long_03_accidents"
GY = 880
Y, R, G, B, WHITE, DARK = (255, 214, 64), (230, 60, 60), (70, 200, 90), (90, 150, 240), (250, 250, 250), (24, 18, 40)
WOOD, WOODD, METAL, METALD, GREY = (170, 110, 60), (130, 80, 46), (190, 190, 205), (140, 140, 160), (120, 120, 140)
CHOC, CHOCL = (110, 62, 40), (150, 92, 58)
AGAR, MOLD, MOLDL = (236, 214, 150), (90, 150, 110), (150, 200, 150)
SODA, SODAL = (240, 110, 70), (255, 160, 120)
SPENCER = dict(shirt=(245, 245, 240), tie=(70, 90, 160), hair=(70, 60, 55), glasses=True, pants=(70, 70, 80))
FLEMING = dict(shirt=(235, 235, 228), tie=(150, 40, 50), hair=(200, 200, 205), pants=(80, 80, 90))
FRANK = dict(shirt=(90, 140, 220), hair=(140, 90, 50), pants=(110, 80, 60))

def shade(col, k): return tuple(max(0, min(255, int(v * k))) for v in col)
def seq(t, d, poses):
    return poses[min(len(poses) - 1, int(t / max(0.01, d) * len(poses)))]

def pill(c, txt, t, x=960, y=110, col=Y, fg=INK):
    p = back(t / 0.3)
    if p <= 0: return
    w_ = 48 * len(txt) + 80
    c.rect(x - w_ / 2 * p, y - 50, x + w_ / 2 * p, y + 50, fill=col, w=7, r=24)
    if p > 0.7: c.text(txt, x, y, 48, fill=fg, sw=0)
def tag(c, txt, x, y, col=Y, t=1.0):
    p = back(t / 0.25)
    if p > 0.05: c.text(txt, x, y, 48 * min(1, p) if p < 0.6 else 48, fill=col, sw=7)

WIPE = [(x, y, random.Random(x * 31 + y).random()) for x in range(0, 1920, 120) for y in range(0, 1080, 120)]
def wipe_in(c, t, dur=0.45):
    if t >= dur: return
    for x, y, r in WIPE:
        if r > t / dur: c.rect(x, y, x + 120, y + 120, fill=DARK, w=0)

# ---------------- backgrounds ----------------
WIN = {"day": ((150, 200, 245), (255, 255, 255)), "overcast": ((190, 196, 210), (230, 232, 240)), "night": ((22, 28, 74), (60, 64, 110))}
def interior(t, wall=(214, 200, 170), floor=(150, 100, 70), win="day", winx=1000, ww=300):
    c = C(BG6)
    c.rect(-10, -10, 1930, GY, fill=wall, w=0)
    c.rect(-10, GY - 170, 1930, GY, fill=shade(wall, 0.84), w=0); c.line([(-10, GY - 170), (1930, GY - 170)], fill=shade(wall, 0.66), w=8)
    if win:
        skyc, cl = WIN[win]; x0, x1, y0, y1 = winx - ww / 2, winx + ww / 2, 170, 470
        c.rect(x0, y0, x1, y1, fill=skyc, w=0)
        if win == "night":
            c.ell(x1 - 70, y0 + 70, 36, 36, fill=(250, 245, 215), w=0)
            for k in range(6):
                if math.sin(t * 3 + k) > -0.3: c.rect(x0 + 30 + k * 40, y0 + 40 + (k * 53) % 200, x0 + 36 + k * 40, y0 + 46 + (k * 53) % 200, fill=(255, 245, 220), w=0)
        else:
            cx = x0 + 40 + (t * 25) % (ww - 120)
            c.ell(cx, y0 + 90, 50, 26, fill=cl, w=0); c.ell(cx + 40, y0 + 80, 40, 24, fill=cl, w=0)
        c.rect(x0, y0, x1, y1, fill=None, w=10, ol=(240, 236, 228)); c.line([(winx, y0), (winx, y1)], fill=(240, 236, 228), w=10)
        c.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(240, 236, 228), w=10)
        c.rect(x0 - 20, y1, x1 + 20, y1 + 20, fill=(240, 236, 228), w=5)
    c.rect(-10, GY, 1930, 1090, fill=floor, w=6)
    for k in range(9): c.line([(k * 240 + 60, GY + 6), (k * 240 + 60, 1090)], fill=shade(floor, 0.82), w=6)
    return c
def outdoor(t, kind="day", gcol=(110, 160, 90), **kw):
    c = sky(t, kind=kind, **kw); ground(c, GY, col=gcol); return c
def dark(t):
    c = C(BG6); c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t); return c

# ---------------- props ----------------
def bench(c, x0, x1, top, col=WOOD):
    c.rect(x0 + 20, top, x0 + 50, GY, fill=shade(col, 0.8), w=6); c.rect(x1 - 50, top, x1 - 20, GY, fill=shade(col, 0.8), w=6)
    c.rect(x0, top - 30, x1, top + 6, fill=col, w=7)
def magnetron(c, x, base, t, glow=1.0, s=1.0):
    """Radar tube box standing on `base`: metal case, glowing tube, a horn pointing left."""
    c.rect(x - 90 * s, base - 160 * s, x + 90 * s, base, fill=METAL, w=7, r=8)
    c.rect(x - 70 * s, base - 140 * s, x + 10 * s, base - 30 * s, fill=(40, 40, 60), w=5)
    g = 0.5 + 0.5 * math.sin(t * 9)
    col = (int(lerp(150, 255, g * glow)), int(lerp(80, 150, g * glow)), int(lerp(200, 255, g * glow)))
    c.ell(x - 30 * s, base - 85 * s, 26 * s, 36 * s, fill=col, w=5)
    for k in range(3): c.ell(x + 50 * s, base - 120 * s + k * 34 * s, 12 * s, 12 * s, fill=[R, Y, G][k] if int(t * 4 + k) % 2 else GREY, w=4)
    c.poly([(x - 90 * s, base - 110 * s), (x - 160 * s, base - 140 * s), (x - 160 * s, base - 30 * s), (x - 90 * s, base - 60 * s)], fill=METALD, w=6)
def radar_console(c, x, t):
    c.rect(x - 150, GY - 420, x + 150, GY, fill=(120, 130, 120), w=8, r=6)
    c.rect(x - 110, GY - 380, x + 110, GY - 220, fill=(20, 40, 30), w=6, r=10)
    a = t * 3; cx, cy = x, GY - 300
    c.line([(cx, cy), (cx + 70 * math.cos(a), cy + 70 * math.sin(a))], fill=(90, 255, 140), w=6)
    c.ell(cx, cy, 72, 72, fill=None, ol=(60, 160, 90), w=4)
    if math.sin(t * 2) > 0: c.rect(cx + 30, cy - 30, cx + 42, cy - 18, fill=(160, 255, 180), w=0)
    for k in range(4): c.ell(x - 90 + k * 60, GY - 150, 18, 18, fill=[R, Y, G, B][k], w=4)
    c.rect(x - 120, GY - 90, x + 120, GY - 60, fill=(90, 100, 90), w=4)
def dish_rad(c, x, base, t):
    c.rect(x - 14, base - 260, x + 14, base, fill=GREY, w=5); c.rect(x - 70, base - 30, x + 70, base, fill=METALD, w=5)
    a = 0.3 * math.sin(t * 1.5)
    c.ell(x + 40 * a, base - 330, 120 * (0.6 + 0.4 * abs(math.cos(a))), 110, fill=METAL, w=7); c.ell(x + 40 * a, base - 330, 20, 20, fill=GREY, w=4)
def candy(c, x, y, melt=0.0, s=1.0):
    c.rect(x - 60 * s, y - 22 * s, x + 60 * s, y + 22 * s, fill=R, w=6, r=4)
    c.rect(x - 30 * s, y - 22 * s, x + 30 * s, y + 22 * s, fill=WHITE, w=5); c.text("BAR", x, y, 48 * s, fill=R, sw=0) if s >= 1 else None
    if melt > 0:
        for k in range(4):
            hh = 30 * melt * (1 + 0.5 * math.sin(k * 2.1)); xx = x - 45 * s + k * 30 * s
            c.rect(xx - 8, y + 18 * s, xx + 8, y + 18 * s + hh, fill=CHOC, w=4, r=6)
def kettle(c, x, base):
    c.ell(x, base - 70, 90, 70, fill=METAL, w=7); c.rect(x - 90, base - 40, x + 90, base, fill=METAL, w=0)
    c.rect(x - 90, base - 12, x + 90, base, fill=METALD, w=6)
    c.arc(x, base - 140, 60, 50, 180, 360, fill=INK, w=10); c.poly([(x + 80, base - 80), (x + 150, base - 120), (x + 150, base - 100), (x + 86, base - 50)], fill=METAL, w=6)
def egg(c, x, y, s=1.0): c.ell(x, y, 34 * s, 44 * s, fill=(250, 245, 230), w=6)
def petri(c, x, y, r, t, mold=0.0, clear=0.0, germs=True, seed=5, mx=None, my=None):
    c.ell(x, y, r + 14, r + 14, fill=(205, 225, 235), w=7); c.ell(x, y, r, r, fill=AGAR, w=5)
    mx = x - r * 0.25 if mx is None else mx; my = y - r * 0.2 if my is None else my
    if germs:
        rr = random.Random(seed)
        for i in range(int(r / 3)):
            a = rr.uniform(0, 6.283); d_ = r * 0.9 * math.sqrt(rr.random()); gx, gy = x + d_ * math.cos(a), y + d_ * math.sin(a)
            if math.hypot(gx - mx, gy - my) < (r * 0.25 + r * 0.55 * clear) * (1 if clear else 0): continue
            sz = max(6, r / 22) * (1 + 0.15 * math.sin(t * 6 + i))
            c.ell(gx, gy, sz, sz, fill=(225, 190, 70), w=3 if r > 100 else 0)
    if clear > 0: c.ell(mx, my, r * 0.22 + r * 0.52 * clear, r * 0.22 + r * 0.52 * clear, fill=None, ol=(250, 240, 200), w=4)
    if mold > 0:
        m = r * 0.22 * mold
        for k in range(7):
            a = k * 0.9; c.ell(mx + m * 0.6 * math.cos(a), my + m * 0.6 * math.sin(a), m * 0.55, m * 0.5, fill=MOLD, w=4 if r > 100 else 0)
        c.ell(mx, my, m * 0.6, m * 0.55, fill=MOLDL, w=0)
def dish_stack(c, x, base, n, t, sway=0.0):
    for k in range(n):
        off = sway * k * k * math.sin(t * 5)
        c.rect(x - 60 + off, base - 18 * (k + 1), x + 60 + off, base - 18 * k, fill=(205, 225, 235), w=5)
        c.rect(x - 50 + off, base - 18 * (k + 1) + 6, x + 50 + off, base - 18 * k - 4, fill=AGAR, w=0)
def flask(c, x, base, col=MOLDL, level=0.6):
    c.rect(x - 16, base - 160, x + 16, base - 90, fill=(225, 240, 245), w=6)
    c.poly([(x - 16, base - 90), (x + 16, base - 90), (x + 70, base), (x - 70, base)], fill=(225, 240, 245), w=6)
    if level > 0:
        top = base - 85 * level
        hw = 16 + 54 * (top - (base - 90)) / 90
        c.poly([(x - hw, top), (x + hw, top), (x + 64, base - 6), (x - 64, base - 6)], fill=col, ol=None, w=0)
def cage(c, x, base, t, n=3, alive=True):
    c.rect(x - 160, base - 170, x + 160, base, fill=(230, 225, 210), w=6)
    for i in range(n):
        h = abs(math.sin(t * 6 + i * 1.7)) * 40 if alive else 0
        mx = x - 100 + i * 100 + 20 * math.sin(t * 2 + i)
        c.ell(mx, base - 26 - h, 34, 22, fill=(245, 245, 245), w=4); c.ell(mx + 26, base - 40 - h, 10, 10, fill=(255, 190, 200), w=3)
        c.rect(mx + 30, base - 34 - h, mx + 36, base - 28 - h, fill=INK, w=0)
    for k in range(9): c.line([(x - 160 + k * 40, base - 170), (x - 160 + k * 40, base)], fill=GREY, w=4)
    c.rect(x - 170, base - 186, x + 170, base - 166, fill=GREY, w=5)
def melon(c, x, y, s=1.0, moldy=False, t=0):
    c.ell(x, y, 70 * s, 60 * s, fill=(210, 190, 120), w=6)
    for k in range(-2, 3): c.arc(x + k * 22 * s, y, 18 * s, 56 * s, 270, 450, fill=(170, 150, 90), w=4)
    if moldy:
        for k in range(5): c.ell(x - 30 * s + k * 16 * s, y - 30 * s + 8 * math.sin(k + t * 3), 18 * s, 14 * s, fill=(240, 200, 60), w=3)
def tank(c, x, base, t, k=0):
    c.rect(x - 110, base - 380, x + 110, base, fill=METAL, w=8, r=40)
    lv = base - 120 - 60 * (0.5 + 0.5 * math.sin(t * 1.5 + k))
    c.rect(x - 80, lv, x + 80, base - 30, fill=(240, 200, 60), w=0, r=20)
    for b in range(4):
        by = base - 40 - ((t * 120 + b * 70 + k * 30) % (base - 40 - lv))
        c.ell(x - 50 + b * 30, by, 10, 10, fill=(255, 235, 150), w=0)
    c.rect(x - 110, base - 380, x + 110, base, fill=None, w=8, r=40)
    c.rect(x - 20, base - 420, x + 20, base - 380, fill=GREY, w=5)
def medal(c, x, y, r, t):
    c.poly([(x - 50, y - r - 150), (x - 10, y - r - 150), (x + 10, y - r + 10), (x - 30, y - r + 10)], fill=R, w=5)
    c.poly([(x + 50, y - r - 150), (x + 10, y - r - 150), (x - 10, y - r + 10), (x + 30, y - r + 10)], fill=B, w=5)
    c.ell(x, y, r, r, fill=(240, 190, 60), w=8); c.ell(x, y, r * 0.75, r * 0.75, fill=(255, 215, 90), w=0)
    c.text("1945", x, y, 48, fill=(150, 100, 30), sw=0)
    if math.sin(t * 4) > 0.6: c.rect(x + r * 0.4, y - r * 0.6, x + r * 0.4 + 18, y - r * 0.6 + 18, fill=WHITE, w=0)
def germ(c, x, y, s, t, muscle=False, k=0):
    b = 4 * math.sin(t * 6 + k)
    c.ell(x, y + b, 50 * s, 46 * s, fill=(130, 200, 90), w=6)
    for a in range(8):
        ang = a * 0.785 + t; c.line([(x + 50 * s * math.cos(ang), y + b + 46 * s * math.sin(ang)), (x + 66 * s * math.cos(ang), y + b + 62 * s * math.sin(ang))], fill=INK, w=5)
    c.rect(x - 22 * s, y - 14 * s + b, x - 10 * s, y + 2 * s + b, fill=INK, w=0); c.rect(x + 10 * s, y - 14 * s + b, x + 22 * s, y + 2 * s + b, fill=INK, w=0)
    c.line([(x - 30 * s, y - 26 * s + b), (x - 6 * s, y - 18 * s + b)], fill=INK, w=6); c.line([(x + 30 * s, y - 26 * s + b), (x + 6 * s, y - 18 * s + b)], fill=INK, w=6)
    if muscle:
        for sd in (-1, 1):
            c.ell(x + sd * 82 * s, y - 10 * s + b, 22 * s, 18 * s, fill=(130, 200, 90), w=5)
def house(c, x, gy, w_=760, h=420, col=(200, 120, 100)):
    c.rect(x - w_ / 2, gy - h, x + w_ / 2, gy, fill=col, w=7)
    for k in range(int(h / 40)): c.line([(x - w_ / 2 + 6, gy - h + 40 * k + 20), (x + w_ / 2 - 6, gy - h + 40 * k + 20)], fill=shade(col, 0.88), w=4)
    c.poly([(x - w_ / 2 - 50, gy - h), (x, gy - h - 200), (x + w_ / 2 + 50, gy - h)], fill=(110, 70, 80), w=7)
    c.rect(x + 120, gy - h + 70, x + 300, gy - h + 220, fill=(255, 220, 140), w=7); c.line([(x + 210, gy - h + 70), (x + 210, gy - h + 220)], fill=INK, w=6)
def porch(c, x0, x1, gy, top=GY - 60):
    c.rect(x0, top, x1, gy, fill=WOODD, w=6); c.rect(x0 - 10, top - 14, x1 + 10, top + 8, fill=WOOD, w=6)
    for k in range(int((x1 - x0) / 100) + 1): c.rect(x0 + k * 100, top - 200, x0 + k * 100 + 14, top - 14, fill=(240, 236, 228), w=4)
    c.rect(x0 - 10, top - 214, x1 + 10, top - 192, fill=(240, 236, 228), w=5)
def cup(c, x, base, t, level=0.8, frozen=0.0, stick=True, stir=0.0):
    if stick:
        a = 0.25 * math.sin(t * 10) * stir
        c.line([(x + 20 * math.sin(a), base - 40), (x + 60 * math.sin(a) + 16, base - 170)], fill=(220, 180, 120), w=12)
    c.poly([(x - 50, base - 120), (x + 50, base - 120), (x + 40, base), (x - 40, base)], fill=(230, 240, 250), w=6)
    if level > 0:
        top = base - 110 * level
        col = (lerp(SODA[0], 200, frozen), lerp(SODA[1], 150, frozen), lerp(SODA[2], 170, frozen))
        col = tuple(int(v) for v in col)
        c.poly([(x - 45, top), (x + 45, top), (x + 38, base - 6), (x - 38, base - 6)], fill=col, ol=None, w=0)
    if frozen > 0:
        for k in range(int(8 * frozen)):
            fx = x - 46 + (k * 37) % 92; fy = base - 20 - (k * 53) % 100
            c.rect(fx - 6, fy - 6, fx + 6, fy + 6, fill=(240, 250, 255), w=0)
def popsicle(c, x, y, s=1.0, col=SODA, sticks=1, bite=False):
    if sticks == 2:
        for sx in (-22, 22): c.rect(x + sx * s - 9 * s, y + 100 * s, x + sx * s + 9 * s, y + 190 * s, fill=(220, 180, 120), w=5)
        c.rect(x - 70 * s, y - 120 * s, x + 70 * s, y + 110 * s, fill=col, w=7, r=40 * s)
    else:
        c.rect(x - 10 * s, y + 90 * s, x + 10 * s, y + 190 * s, fill=(220, 180, 120), w=5)
        c.rect(x - 50 * s, y - 120 * s, x + 50 * s, y + 110 * s, fill=col, w=7, r=40 * s)
    c.rect(x - 30 * s, y - 90 * s, x - 16 * s, y + 40 * s, fill=SODAL if col == SODA else shade(col, 1.25), w=0, r=6)
    if bite: c.ell(x + 46 * s, y - 100 * s, 30 * s, 30 * s, fill=DARK, w=0)
def thermo(c, x, top, temp):
    c.rect(x - 30, top, x + 30, top + 360, fill=WHITE, w=6, r=30); c.ell(x, top + 390, 50, 50, fill=R, w=6)
    lv = top + 340 - 300 * clamp(temp)
    c.rect(x - 14, lv, x + 14, top + 360, fill=R, w=0)
    for k in range(6): c.line([(x + 30, top + 40 + k * 55), (x + 50, top + 40 + k * 55)], fill=INK, w=5)
def paper(c, x, y, w_=360, h=440, lines=6, title=None):
    c.rect(x - w_ / 2, y - h / 2, x + w_ / 2, y + h / 2, fill=(250, 248, 235), w=7)
    if title: c.text(title, x, y - h / 2 + 50, 48, fill=INK, sw=0)
    for k in range(lines): c.line([(x - w_ / 2 + 40, y - h / 2 + 110 + k * 45), (x + w_ / 2 - 40 - (k % 3) * 40, y - h / 2 + 110 + k * 45)], fill=GREY, w=6)
def calendar(c, x, y, txt, t):
    c.rect(x - 220, y - 110, x + 220, y + 110, fill=WHITE, w=7, r=10); c.rect(x - 220, y - 110, x + 220, y - 50, fill=R, w=7, r=10)
    for k in (-130, 130): c.rect(x + k - 10, y - 130, x + k + 10, y - 90, fill=GREY, w=4)
    c.text(txt, x, y + 30, 48, fill=INK, sw=0)
def coin_fall(c, x, t, t0, floor=GY, spin=True):
    u = t - t0
    if u < 0: return
    y = min(floor - 60, -80 + 2400 * u * u)
    if y >= floor - 60:
        b = u - math.sqrt((floor + 20) / 2400)
        y = floor - 60 - max(0, 120 * math.sin(min(math.pi, b * 8)) * math.exp(-b * 2))
    wv = 60 * abs(math.cos(t * 8)) if spin and y < floor - 61 else 60
    c.ell(x, y, max(10, wv), 60, fill=(250, 200, 60), w=7)
    if wv > 40: c.text("$", x, y, 48, fill=(170, 120, 30), sw=0)

def splat_particles(c, t, t0, x0, y0, n=24, col=(255, 220, 80), seed=3, floor=GY):
    u = t - t0
    if u < 0: return
    rr = random.Random(seed)
    for i in range(n):
        vx = rr.uniform(-700, 700); vy = rr.uniform(-900, -200)
        x = x0 + vx * u; y = min(floor - 8, y0 + vy * u + 1600 * u * u)
        s = rr.uniform(8, 18); c.rect(x - s, y - s, x + s, y + s, fill=col if i % 3 else WHITE, w=0)

# ---------------- title cards / wrappers ----------------
def story_card(n, title, sub, icon):
    def f(t, d):
        c = dark(t * 2)
        for i in range(12):
            x = (i * 173 + t * 400) % 2100 - 100; c.rect(x, GY + 20, x + 60, GY + 30, fill=(70, 60, 110), w=0)
        big_text(c, f"STORY {n}", 960, 200, 144, t - 0.2)
        big_text(c, title, 960, 380, 96, t - 0.5, col=WHITE)
        if t > 0.8: c.text(sub, 960, 500, 48, fill=(200, 190, 240), sw=6)
        icon(c, t)
        bolto_anim(c, 700, GY, t, arms=seq(t, d, ["wave", "talk", "point"]), talk=True, mouth="grin", look=1)
        wipe_in(c, t)
        c.shake(t, 0.75, dur=0.25, amp=14)
        caption(c, CAPS[f._i], d, t); return c.out()
    return f
def ic_candy(c, t):
    y = GY - 160 - 20 * abs(math.sin(t * 3)); candy(c, 1250, y, melt=clamp((t - 1.5) / 2))
def ic_dish(c, t): petri(c, 1250, GY - 170, 130, t, mold=clamp(t / 2), clear=clamp((t - 1) / 2))
def ic_pop(c, t): popsicle(c, 1350, GY - 230 - 16 * math.sin(t * 3), 0.9)

def wrap(draw, bg):
    def f(t, d):
        c = bg(t); draw(c, t, d); caption(c, CAPS[f._i], d, t); return c.out()
    return f
LAB = lambda t: interior(t, wall=(214, 200, 170), win="day", winx=1000)
LONDON = lambda t: interior(t, wall=(170, 196, 170), floor=(130, 96, 80), win="overcast", winx=1000)
OXFORD = lambda t: interior(t, wall=(200, 186, 210), floor=(130, 96, 80), win="day", winx=760)
WARD = lambda t: interior(t, wall=(70, 80, 120), floor=(60, 60, 90), win="night", winx=1450, ww=240)

# ---------------- STORY 1: THE MELTED SNACK ----------------
def s1_meet(c, t, d):
    radar_console(c, 380, t)
    stop = d * 0.3; x = lerp(-150, 760, clamp(t / stop))
    person(c, x, GY, t, walk=(x + 150) / 90 if t < stop else None, arms="down" if t < stop else seq(t - stop, d - stop, ["wave", "talk", "point"]), talk=t > stop, flip=False, **SPENCER)
    pill(c, "PERCY SPENCER", t - 0.4)
    books = [("RADIO", B), ("MATH", G), ("PHYSICS", R)]
    for i, (lab, col) in enumerate(books):
        tt = t - d * 0.45 - i * 0.6
        if tt > 0:
            p = back(tt / 0.3); yb = 470 - i * 70
            c.rect(560 - 180 * p, yb - 30, 560 + 180 * p, yb + 30, fill=col, w=6, r=4)
            if p > 0.8: c.text(lab, 560, yb, 48, fill=WHITE, sw=6)
    if t > d * 0.8: tag(c, "RADAR EXPERT", 1230, 620, col=Y, t=t - d * 0.8)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "shrug", "point_l"]), talk=True, look=-1)
def s1_tubes(c, t, d):
    # conveyor belt full of magnetrons
    c.rect(-10, GY - 160, 1300, GY - 120, fill=(60, 60, 70), w=6)
    for k in range(14): c.ell((k * 100 - t * 160) % 1400 - 50, GY - 140, 16, 16, fill=GREY, w=4)
    for k in range(5): c.rect(80 + k * 230, GY - 120, 100 + k * 230, GY, fill=GREY, w=5)
    speed = 160 + 500 * ease(t / d)
    for k in range(7):
        x = (k * 200 + t * speed) % 1400 - 100
        magnetron(c, x, GY - 160, t + k, s=0.45)
    k = ease(clamp((t - d * 0.25) / (d * 0.5))); n = int(lerp(100, 2600, k))
    c.rect(330, 160, 1470, 330, fill=DARK, w=7, r=20); c.text(f"{n:,} / DAY", 900, 250, 96, fill=G if n == 2600 else WHITE, sw=0)
    person(c, 1450, GY, t, arms=seq(t, d, ["talk", "point", "pump"]), talk=True, flip=True, **SPENCER)
    bolto_anim(c, 1730, GY, t, arms="pump" if n == 2600 else "talk", talk=True, mouth="grin", look=-1)
    c.shake(t, d * 0.75, dur=0.3, amp=14)
    if n == 2600: big_text(c, "MACHINE!", 900, 450, 96, t - d * 0.75)
def s1_melt(c, t, d):
    radar_console(c, 330, t); dish_rad(c, 640, GY, t)
    hit = d * 0.42
    person(c, 960, GY, t, arms="down" if t < hit else ("cover" if t < hit + 1.5 else "shrug"), talk=t > hit + 1.5, mouth="o" if t > hit else "line", **SPENCER)
    # pocket with candy bar
    m = clamp((t - hit + 0.6) / 1.2)
    c.rect(978, GY - 150, 1028, GY - 110, fill=(225, 225, 220), w=4)
    candy(c, 1003, GY - 154, melt=0, s=0.35)
    if m > 0:
        for k in range(3):
            hh = 80 * m * (1 + 0.4 * math.sin(k * 2)); xx = 986 + k * 16
            c.rect(xx - 6, GY - 112, xx + 6, GY - 112 + hh, fill=CHOC, w=3, r=4)
    for k in range(5):  # wavy radiation lines from the dish
        ph = (t * 1.2 + k / 5) % 1; xx = lerp(720, 940, ph)
        c.arc(xx, GY - 330 + 180 * ph, 30, 50, 300, 420, fill=(255, 140, 200), w=6)
    z = 1 + 0.6 * ease((t - hit) / 0.4) if hit < t < hit + 2.6 else 1.0
    if z > 1: c.camera(z, 1000, GY - 160)
    if t > hit + 0.4: big_text(c, "MELTED?!", 1000, 380, 96, t - hit - 0.4, col=CHOCL)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "cover", "talk", "point_l"]), talk=True, mouth="o" if t > hit else "smile", look=-1)
def s1_popcorn(c, t, d):
    bench(c, 360, 1300, GY - 150)
    magnetron(c, 1150, GY - 180, t, glow=1.0)
    c.rect(700, GY - 310, 860, GY - 180, fill=(250, 245, 230), w=6); c.rect(700, GY - 310, 860, GY - 270, fill=R, w=0); c.rect(700, GY - 310, 860, GY - 180, fill=None, w=6)
    p0 = d * 0.3
    if t > p0:
        rr = random.Random(9)
        for i in range(40):
            st = p0 + rr.uniform(0, d * 0.5); u = t - st
            if u < 0: continue
            vx = rr.uniform(-500, 500); vy = rr.uniform(-1100, -500)
            x = 780 + vx * u; y = GY - 310 + vy * u + 1700 * u * u
            floor = GY - 180 if 360 < x < 1300 and y < GY - 170 else GY
            y = min(y, floor - 14)
            c.ell(x, y, 18, 15, fill=(255, 250, 225), w=4); c.ell(x - 6, y - 4, 7, 6, fill=(255, 225, 120), w=0)
        tag(c, "POP!", 640 + 40 * math.sin(t * 7), 260, col=Y, t=t - p0)
        if t > p0 + 1: tag(c, "POP POP POP!", 1050, 200, col=WHITE, t=t - p0 - 1)
    person(c, 1450, GY, t, arms="talk" if t < p0 else "up", talk=True, mouth="o" if t > p0 else "line", flip=True, **SPENCER)
    c.shake(t, p0, dur=0.3, amp=12)
    if t > d * 0.8: pill(c, "1st MICROWAVE POPCORN", t - d * 0.8, y=110)
    bolto_anim(c, 1730, GY, t, arms="talk" if t < p0 else seq(t - p0, d - p0, ["flail", "pump"]), talk=True, mouth="grin", look=-1)
def s1_egg(c, t, d):
    bench(c, 300, 1100, GY - 150)
    kettle(c, 560, GY - 180); magnetron(c, 900, GY - 180, t)
    boom = d * 0.5
    lean = clamp((t - d * 0.2) / (d * 0.25))
    cx = lerp(1350, 760, ease(lean))
    walking = d * 0.2 < t < d * 0.45
    person(c, cx, GY, t, shirt=(170, 200, 150), hair=(120, 80, 50), walk=(1350 - cx) / 90 if walking else None, flip=True,
           arms="flail" if t > boom else "down", mouth="o" if t > boom else "line")
    if t < boom: egg(c, 560, GY - 270 + (6 * math.sin(t * 40) if t > boom - 0.6 else 0), 0.8)
    else:
        splat_particles(c, t, boom, 560, GY - 270, n=30)
        for sx, sy in ((-14, -230), (14, -250), (0, -210)): c.ell(cx + sx, GY + sy, 16, 12, fill=(255, 220, 80), w=0)
        big_text(c, "SPLAT!", 560, 300, 144, t - boom, col=Y)
    if t > boom - 0.6 and t < boom: tag(c, "...", 560, 470, col=WHITE)
    z = 1.4 if boom < t < boom + 1.6 else 1.0
    c.shake(t, boom, dur=0.4, amp=24, zoom=z, fx=660, fy=GY - 300)
    bolto_anim(c, 1680, GY, t, arms="talk" if t < boom else seq(t - boom, d - boom, ["cover", "point_l", "hips"]), talk=True, mouth="o" if boom < t < boom + 2 else "smile", look=-1)
def s1_why(c, t, d):
    # pizza slice with wiggling water drops inside
    hot = clamp(t / (d * 0.8))
    c.poly([(380, 300), (1100, 300), (740, 820)], fill=(250, 210, 110), w=8); c.rect(370, 270, 1110, 330, fill=(200, 140, 70), w=8, r=20)
    for i in range(9):
        rr = random.Random(i); bx, by = rr.uniform(540, 940), rr.uniform(360, 560)
        if by > 300 + (abs(bx - 740) / 360) * 520 * -1 + 520 and False: continue
        j = 6 + 22 * hot; ox = j * math.sin(t * 30 + i * 2)
        c.ell(bx + ox, by + j * 0.3 * math.cos(t * 27 + i), 24, 24, fill=(110, 170, 240), w=5)
        c.ell(bx + ox - 22, by - 16, 10, 10, fill=WHITE, w=3); c.ell(bx + ox + 22, by - 16, 10, 10, fill=WHITE, w=3)
    for k in range(4):
        if hot > 0.4:
            y0 = 240 - ((t * 120 + k * 40) % 120)
            c.line([(560 + k * 110, y0), (580 + k * 110, y0 - 40), (560 + k * 110, y0 - 80)], fill=(255, 150, 120), w=8)
    pill(c, "WATER WIGGLES = HEAT", t - d * 0.3, y=100)
    bolto_anim(c, 1500, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug"]), talk=True, mouth="grin" if hot > 0.8 else "smile", look=-1)
    if t > d * 0.75: tag(c, "NO FIRE!", 1500, 380, col=R, t=t - d * 0.75)
def s1_radarange(c, t, d):
    land = 0.6
    y = min(GY, -700 + 3800 * t * t) if t < land else GY
    x0, x1 = 520, 860; top = y - 560
    c.rect(x0, top, x1, y, fill=(210, 205, 190), w=8, r=10)
    c.rect(x0 + 40, top + 60, x1 - 40, top + 260, fill=(60, 60, 70), w=6)
    c.rect(x0 + 60, top + 80, x1 - 60, top + 240, fill=(255, 190, 90) if int(t * 3) % 2 else (230, 150, 70), w=0)
    for k in range(3): c.ell(x0 + 90 + k * 80, top + 330, 20, 20, fill=[R, Y, G][k], w=4)
    for k in range(4): c.line([(x0 + 50, top + 400 + k * 30), (x1 - 50, top + 400 + k * 30)], fill=GREY, w=5)
    c.text("RADARANGE", (x0 + x1) / 2, top + 30, 48, fill=INK, sw=0) if False else None
    c.shake(t, land, dur=0.35, amp=26)
    if t > land:
        # height ruler
        c.line([(x0 - 60, GY), (x0 - 60, GY - 560)], fill=Y, w=8); c.line([(x0 - 80, GY - 560), (x0 - 40, GY - 560)], fill=Y, w=8)
        tag(c, "6 FT", x0 - 170, GY - 300, col=Y, t=t - land)
    for i, (lab, col) in enumerate([("750 LB", WHITE), ("$5,000", G)]):
        if t > d * (0.45 + i * 0.15): tag(c, lab, 1480, 560 + i * 110, col=col, t=t - d * (0.45 + i * 0.15))
    pill(c, "1947: THE FIRST ONE", t - 0.9, y=100)
    jt = d * 0.75
    dy, sq, st = hop(t, jt, air=0.55, h=200)
    bolto_anim(c, 1060, GY - dy, t, squash=sq, arms="up" if st == "air" else ("talk" if t < land + 0.8 else ("cover" if t < jt else "point_l")), jump=1.0 if st == "air" else 0,
               talk=True, mouth="o" if land < t < land + 1.5 else "grin", look=-1)
    c.shake(t, jt + 0.14 + 0.55, dur=0.2, amp=10)
def s1_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 130, 96, t - 0.1)
    if t > d * 0.15: tag(c, "HIS BONUS:", 960, 280, col=WHITE, t=t - d * 0.15)
    for k in range(2): coin_fall(c, 860 + k * 200, t, d * 0.35 + k * 0.4)
    if t > d * 0.45: big_text(c, "$2", 960, 470, 144, t - d * 0.45, col=G)
    person(c, 400, GY, t, arms="shrug" if t > d * 0.45 else "talk", talk=True, **SPENCER)
    for k in range(2): c.shake(t, d * 0.35 + k * 0.4 + 0.6, dur=0.15, amp=8)
    bolto_anim(c, 1550, GY, t, arms=seq(t, d, ["talk", "cover", "shrug"]), talk=True, mouth="o" if d * 0.4 < t < d * 0.7 else "grin", look=-1)

# ---------------- STORY 2: THE MOLDY DISH ----------------
def s2_meet(c, t, d):
    bench(c, 120, 1250, GY - 150)
    for i, x in enumerate((220, 380, 540, 1000, 1150)): dish_stack(c, x, GY - 180, 6 + (i * 3) % 5, t + i, sway=0.25)
    c.rect(640, GY - 360, 680, GY - 180, fill=GREY, w=5); c.rect(600, GY - 200, 720, GY - 180, fill=GREY, w=5); c.ell(660, GY - 380, 40, 30, fill=INK, w=4)  # microscope
    stop = d * 0.25; x = lerp(1500, 820, clamp(t / stop))
    person(c, x, GY, t, walk=(1500 - x) / 90 if t < stop else None, flip=True, arms="down" if t < stop else seq(t - stop, d - stop, ["talk", "point", "shrug"]), talk=t > stop, **FLEMING)
    pill(c, "ALEXANDER FLEMING", t - 0.4)
    if t > d * 0.35: tag(c, "GERMS!", 380, 330, col=G, t=t - d * 0.35)
    if t > d * 0.7: big_text(c, "MESSY LAB", 960, 250, 96, t - d * 0.7, col=Y)
    bolto_anim(c, 1700, GY, t, arms=seq(t, d, ["talk", "point_l", "hips"]), talk=True, look=-1)
def s2_vacation(c, t, d):
    bench(c, 120, 900, GY - 150)
    for i, x in enumerate((220, 380, 540, 720)): dish_stack(c, x, GY - 180, 7 + i % 3, t + i, sway=0.2)
    doorway(c, 1250, GY, w=200, h=420)
    op = clamp((t - d * 0.3) / 0.6) - clamp((t - d * 0.62) / 0.5)
    leave = clamp((t - d * 0.25) / (d * 0.35)); x = lerp(860, 1300, ease(leave))
    gone = t > d * 0.6
    if not gone:
        person(c, x, GY, t, walk=(x - 860) / 90 if 0 < leave < 1 else None, arms="wave" if leave == 0 else "down", talk=leave == 0, mouth="smile", **FLEMING)
        c.rect(x + 50, GY - 110, x + 140, GY - 30, fill=(150, 90, 50), w=6, r=8); c.rect(x + 80, GY - 126, x + 110, GY - 110, fill=None, w=5)
    door(c, 1250, GY, w=200, h=420, open_=op, hinge="right")
    calendar(c, 520, 250, "AUG 1928", t)
    if t > d * 0.6: tag(c, "NO CLEANUP.", 520, 460, col=R, t=t - d * 0.6)
    bolto_anim(c, 1700, GY, t, arms=seq(t, d, ["talk", "wave", "hips", "pump"]), talk=True, mouth="grin", look=-1)
def s2_mold(c, t, d):
    reveal = d * 0.45
    m = clamp(t / (d * 0.35)); cl = clamp((t - reveal) / 1.2)
    petri(c, 760, 520, 300, t, mold=m, clear=cl, seed=8)
    if t > reveal + 1.2: tag(c, "FORCE FIELD?!", 760, 120, col=Y, t=t - reveal - 1.2)
    if t < reveal: tag(c, "GROSS.", 1250, 250, col=MOLDL, t=t - d * 0.25)
    z = 1.35 if reveal < t < reveal + 2.2 else 1.0
    c.shake(t, reveal, dur=0.3, amp=10, zoom=z, fx=700, fy=480)
    person(c, 1300, GY, t, arms="talk" if t < reveal else "cover", mouth="o" if t > reveal else "line", talk=t < reveal, flip=True, **FLEMING)
    bolto_anim(c, 1680, GY, t, arms=seq(t, d, ["talk", "point_l", "cover", "talk"]), talk=True, mouth="o" if t > reveal else "smile", look=-1)
def s2_juice(c, t, d):
    bench(c, 140, 1150, GY - 150)
    flask(c, 340, GY - 180, level=0.7 - 0.3 * clamp((t - 1) / 2))
    pour = 1.0 < t < 3.0
    person(c, 500, GY, t, arms="point" if pour else seq(t, d, ["talk", "talk", "shrug"]), talk=True, **FLEMING)
    if pour:
        for k in range(6): c.rect(640 - 6, GY - 360 + ((t * 300 + k * 40) % 160), 640 + 6, GY - 340 + ((t * 300 + k * 40) % 160), fill=MOLDL, w=0)
    petri(c, 760, GY - 270, 70, t, mold=0, clear=clamp((t - 1.5) / 1.5), mx=760, my=GY - 270, seed=2)
    if t > d * 0.35: pill(c, "PENICILLIN", t - d * 0.35, y=110)
    years = d * 0.6
    if t > years:
        yr = 1929 + int(clamp((t - years) / (d * 0.3)) * 9.99)
        calendar(c, 1300, 300, str(yr), t)
        cw = clamp((t - years) / (d * 0.3))
        for k in range(int(cw * 5)): c.line([(140 + k * 40, GY - 180), (240 + k * 30, GY - 290 - k * 10)], fill=(230, 230, 240), w=4)
        tag(c, "...NOBODY CARES", 1300, 480, col=WHITE, t=t - years)
    bolto_anim(c, 1680, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug"]), talk=True, mouth="smile", look=-1)
def s2_oxford(c, t, d):
    bench(c, 380, 1300, GY - 150)
    cage(c, 840, GY - 180, t, alive=True)
    flask(c, 1150, GY - 180, col=(240, 200, 60), level=0.5)
    person(c, 200, GY, t, shirt=(240, 240, 240), hair=(120, 90, 60), tie=(40, 60, 120), arms=seq(t, d, ["talk", "point", "talk"]), talk=(t % 3) < 1.5)
    person(c, 1450, GY, t, shirt=(240, 240, 240), hair=(40, 34, 30), glasses=True, flip=True, arms=seq(t, d, ["shrug", "talk", "pump"]), talk=(t % 3) >= 1.5)
    pill(c, "OXFORD, 1939", t - 0.3)
    if t > d * 0.6: big_text(c, "THEY LIVE!", 840, 230, 96, t - d * 0.6, col=G)
    if t > d * 0.35: tag(c, "MICE FIRST", 840, 350, col=WHITE, t=t - d * 0.35)
    bolto_anim(c, 1720, GY, t, arms="pump" if t > d * 0.6 else "talk", talk=True, mouth="grin", look=-1)
def s2_patient(c, t, d):
    # hospital bed (legs on the floor), patient lying under a blanket
    c.rect(300, GY - 260, 330, GY, fill=GREY, w=5); c.rect(930, GY - 200, 960, GY, fill=GREY, w=5)
    c.rect(290, GY - 380, 340, GY - 200, fill=GREY, w=6)
    c.rect(300, GY - 240, 960, GY - 200, fill=WHITE, w=6)
    c.ell(400, GY - 270, 46, 40, fill=(238, 188, 148), w=5); c.rect(360, GY - 312, 440, GY - 284, fill=(90, 70, 60), w=4, r=8)
    c.rect(450, GY - 300, 950, GY - 236, fill=(150, 180, 220), w=6, r=10)
    c.rect(420, GY - 290, 432, GY - 262, fill=(240, 120, 120), w=0)
    # drip bottle draining
    lvl = 1 - clamp((t - d * 0.3) / (d * 0.45))
    c.rect(1080, GY - 640, 1100, GY, fill=GREY, w=4)
    c.rect(1020, GY - 640, 1160, GY - 460, fill=(230, 240, 250), w=6, r=10)
    if lvl > 0: c.rect(1026, GY - 466 - 168 * lvl, 1154, GY - 466, fill=(240, 200, 60), w=0)
    c.line([(1090, GY - 460), (1000, GY - 380), (900, GY - 300)], fill=GREY, w=4)
    person(c, 1270, GY, t, shirt=(245, 245, 245), hair=(60, 50, 40), flip=True, arms=seq(t, d, ["talk", "point", "down"]), talk=t < d * 0.5)
    # heartbeat monitor
    c.rect(560, 230, 960, 420, fill=(20, 30, 30), w=6, r=10)
    pts = []
    for k in range(40):
        xx = 580 + k * 9; ph = (k / 12 + t * 1.5) % 1
        yy = 330 - (60 if 0.4 < ph < 0.5 else (-30 if 0.5 < ph < 0.6 else 0)) * (0.5 if t > d * 0.75 else 1)
        pts.append((xx, yy))
    c.line(pts, fill=(100, 255, 140), w=5)
    if lvl > 0.6: tag(c, "BETTER!", 760, 160, col=G, t=t - d * 0.2)
    if lvl <= 0: tag(c, "IT RUNS OUT", 760, 160, col=R, t=t - d * 0.75)
    pill(c, "1941" if False else "ALBERT ALEXANDER", t - 0.3, y=530 - 420, col=WHITE) if t < d * 0.2 else None
    bolto_anim(c, 1700, GY, t, arms=seq(t, d, ["talk", "point_l", "down"]), talk=True, mouth="smile" if t < d * 0.6 else "o", look=-1)
def s2_melon(c, t, d):
    # market stall
    c.rect(180, GY - 220, 760, GY, fill=WOOD, w=7)
    for k in range(4): c.rect(150 + k * 160, GY - 520, 310 + k * 160, GY - 440, fill=[R, WHITE][k % 2], w=5)
    c.rect(190, GY - 440, 210, GY - 220, fill=WOODD, w=4); c.rect(730, GY - 440, 750, GY - 220, fill=WOODD, w=4)
    pick = d * 0.35
    for k in range(5):
        if k == 2 and t > pick: continue
        melon(c, 260 + k * 110, GY - 250, 0.7, moldy=(k == 2), t=t)
    stop = d * 0.3; x = lerp(1200, 600, clamp(t / stop))
    if t > stop + 0.5: x = lerp(600, 1050, clamp((t - stop - 0.5) / (d * 0.2)))
    walking = t < stop or (stop + 0.5 < t < stop + 0.5 + d * 0.2)
    flip = t < stop
    person(c, x, GY, t, shirt=(240, 150, 170), hair=(110, 70, 40), style="long", walk=abs(x - 1200) / 90 if walking else None, flip=flip,
           arms="up" if t > pick and not walking else "down", talk=False, mouth="smile")
    if t > pick: melon(c, x, GY - 330 if not walking else GY - 150, 0.6, moldy=True, t=t)
    pill(c, "PEORIA, USA", t - 0.3)
    if t > pick + 0.4: tag(c, "GOLDEN MOLD!", 470, 260, col=Y, t=t - pick - 0.4)
    fac = d * 0.7
    if t > fac:
        for k in range(3): tank(c, 1150 + k * 0, GY, t, k) if k == 0 else None
        big_text(c, "WAY MORE!", 1200, 220, 96, t - fac, col=G)
    c.shake(t, fac, dur=0.3, amp=14)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "pump"]), talk=True, mouth="grin", look=-1)
def s2_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 130, 96, t - 0.1)
    if t < d * 0.5:
        if t > d * 0.1: medal(c, 600, 480, 140, t)
        for i in range(3):
            if t > d * 0.15 + i * 0.4: person(c, 960 + i * 190, GY, t, shirt=[(235, 235, 228), (240, 240, 240), (240, 240, 240)][i], hair=[(200, 200, 205), (120, 90, 60), (40, 34, 30)][i], arms="wave", s=0.85)
    else:
        u = t - d * 0.5
        for i in range(3): germ(c, 420 + i * 300, 560 - 30 * abs(math.sin(t * 4 + i)), 1.0, t, muscle=u > 1.2, k=i)
        tag(c, "GERMS LEARN.", 720, 300, col=R, t=u - 0.3)
    bolto_anim(c, 1700, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug", "talk"]), talk=True, mouth="o" if d * 0.5 < t < d * 0.7 else "smile", look=-1)
    c.shake(t, d * 0.5 + 1.2, dur=0.2, amp=10)

# ---------------- STORY 3: THE FROZEN SODA ----------------
def s3_meet(c, t, d):
    house(c, 760, GY); porch(c, 300, 1220, GY)
    c.rect(560, GY - 190, 860, GY - 160, fill=WOOD, w=6); c.rect(580, GY - 160, 600, GY - 60, fill=WOODD, w=4); c.rect(820, GY - 160, 840, GY - 60, fill=WOODD, w=4)
    stir = 1 if t > d * 0.45 else 0
    cup(c, 760, GY - 190, t, level=0.3 + 0.5 * clamp((t - d * 0.3) / 1), stir=stir)
    if d * 0.25 < t < d * 0.45:
        for k in range(5): c.rect(756, GY - 330 + ((t * 300 + k * 30) % 120), 764, GY - 322 + ((t * 300 + k * 30) % 120), fill=SODAL, w=0)
    person(c, 980, GY - 60, t, arms="point" if stir else "talk", talk=True, mouth="smile", flip=True, s=0.7, **FRANK)
    pill(c, "FRANK, AGE 11", t - 0.4)
    if t > d * 0.6: tag(c, "1905", 960, 230, col=WHITE, t=t - d * 0.6)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "point_l", "talk"]), talk=True, look=-1)
def s3_forget(c, t, d):
    house(c, 760, GY); porch(c, 300, 1220, GY)
    doorway(c, 560, GY - 60, w=150, h=300)
    top = GY - 60 - 214
    cup(c, 900, top, t, level=0.8)
    leave = clamp((t - d * 0.25) / (d * 0.3)); x = lerp(980, 560, ease(leave))
    op = clamp((t - d * 0.4) / 0.4) - clamp((t - d * 0.62) / 0.4)
    if t < d * 0.58:
        person(c, x, GY - 60, t, walk=(980 - x) / 70 if 0 < leave < 1 else None, flip=leave > 0, arms="down", talk=False, s=0.7, **FRANK)
    door(c, 560, GY - 60, w=150, h=300, open_=op, hinge="left", col=(120, 80, 120))
    if t > d * 0.65: big_text(c, "FORGOTTEN.", 960, 200, 96, t - d * 0.65, col=WHITE)
    if t > d * 0.65:
        c.arrow(1060, 380, 940, top - 190, Y, 14)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "shrug", "hips"]), talk=True, mouth="grin", look=-1)
def s3_freeze(c, t, d):
    porch(c, 200, 1300, GY)
    top = GY - 60 - 214
    fz = clamp((t - d * 0.3) / (d * 0.6))
    cup(c, 760, top, t, level=0.8, frozen=fz)
    c.rect(1142, 600, 1158, GY - 60, fill=WOODD, w=4); thermo(c, 1150, 160, 0.8 - 0.75 * clamp(t / (d * 0.7)))
    for k in range(int(fz * 10)):
        rr = random.Random(k); fx = 760 + rr.uniform(-160, 160); fy = top - rr.uniform(20, 220)
        c.line([(fx - 14, fy), (fx + 14, fy)], fill=(220, 240, 255), w=5); c.line([(fx, fy - 14), (fx, fy + 14)], fill=(220, 240, 255), w=5)
    if t > d * 0.4: tag(c, "BRRR...", 760, 200, col=(180, 220, 255), t=t - d * 0.4)
    shiver = 6 * math.sin(t * 50) if t > d * 0.35 else 0
    bolto_anim(c, 1620 + shiver, GY, t, arms="cover" if t > d * 0.35 else "talk", talk=True, mouth="o" if t > d * 0.35 else "smile", look=-1)
def s3_morning(c, t, d):
    porch(c, 200, 1300, GY)
    top = GY - 60 - 214
    out = d * 0.5
    stop = d * 0.25; x = lerp(300, 620, clamp(t / stop))
    person(c, x, GY - 60, t, walk=(x - 300) / 70 if t < stop else None, arms="down" if t < stop else ("up" if t > out else "point"), talk=False, mouth="o" if t > out else "smile", s=0.7, **FRANK)
    if t < out:
        cup(c, 760, top, t, level=0.8, frozen=1.0, stick=True)
    else:
        cup(c, 900, top, t, level=0, stick=False)
        u = t - out; py = lerp(top - 60, 474, ease(u / 0.5))
        popsicle(c, 670, py, 0.8, bite=u > 2.0)
        if u < 0.6:
            for k in range(8):
                a = k * 0.785; r_ = 60 + u * 400; c.rect(670 + r_ * math.cos(a) - 8, py + r_ * math.sin(a) - 8, 670 + r_ * math.cos(a) + 8, py + r_ * math.sin(a) + 8, fill=WHITE, w=0)
        big_text(c, "WHOA!", 1080, 260, 144, u - 0.3, col=Y)
    z = 1.3 if out < t < out + 2 else 1.0
    c.shake(t, out, dur=0.35, amp=18, zoom=z, fx=700, fy=500)
    jt = out + 2.1
    dy, sq, st = hop(t, jt, air=0.5, h=220)
    bolto_anim(c, 1620, GY - dy, t, squash=sq, arms="up" if st == "air" else ("talk" if t < jt else "pump"), jump=1.0 if st == "air" else 0, talk=True, mouth="grin", look=-1)
def s3_epsicle(c, t, d):
    house(c, 600, GY, w_=600, col=(120, 160, 200))
    pop_t = d * 0.4
    person(c, 760, GY, t, arms="up", talk=True, s=0.7, **FRANK)
    popsicle(c, 810, GY - 270, 0.4)
    for i, (x, sh) in enumerate([(1000, (240, 200, 80)), (1160, (200, 100, 150))]):
        hy = 40 * abs(math.sin(t * 6 + i)) if t > pop_t else 0
        person(c, x, GY - hy, t, shirt=sh, hair=[(40, 30, 30), (180, 120, 60)][i], s=0.66, flip=True, arms="up" if t > pop_t else "down", jump=1.0 if hy > 5 else 0, mouth="o" if t > pop_t else "smile")
    if t > pop_t:
        p = back((t - pop_t) / 0.35)
        c.rect(960 - 400 * p, 140, 960 + 400 * p, 290, fill=WHITE, w=8, r=24)
        if p > 0.8: c.text("EPSICLE", 960, 215, 96, fill=SODA, sw=0)
    if t > d * 0.7: tag(c, "...HE'S 11.", 960, 380, col=WHITE, t=t - d * 0.7)
    c.shake(t, pop_t, dur=0.25, amp=10)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug"]), talk=True, mouth="grin", look=-1)
def s3_years(c, t, d):
    k = clamp((t - 0.6) / (d * 0.5))
    yr = 1905 + int(k * 19)
    calendar(c, 560, 300, str(yr), t)
    s = lerp(0.7, 1.0, k)
    person(c, 560, GY, t, arms="talk" if k < 1 else "pump", talk=k >= 1, s=s, shirt=FRANK["shirt"], hair=FRANK["hair"], pants=FRANK["pants"], tie=(150, 60, 50) if k > 0.6 else None)
    stamp = d * 0.72
    if t > d * 0.6:
        paper(c, 1050, 560, title="PATENT")
        if t > stamp:
            p = clamp((t - stamp) / 0.15); c.rect(950, 600 - 40, 1150, 600 + 40, fill=None, ol=R, w=10) if p >= 1 else None
            if p >= 1: c.text("1924", 1050, 600, 48, fill=R, sw=0)
    c.shake(t, stamp + 0.15, dur=0.25, amp=16)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "shrug", "point_l"]), talk=True, mouth="smile", look=-1)
def s3_name(c, t, d):
    house(c, 520, GY, w_=640, col=(230, 200, 120))
    person(c, 520, GY, t, arms="hips", talk=False, mouth="smile", shirt=FRANK["shirt"], hair=FRANK["hair"], pants=FRANK["pants"], tie=(150, 60, 50))
    for i, x in enumerate((760, 900)):
        person(c, x, GY, t, shirt=[(250, 160, 60), (120, 200, 140)][i], hair=(140, 90, 50), s=0.6, flip=True, arms="point" if i == 0 else "up", talk=True)
    a = clamp((t - d * 0.25) / (d * 0.25)); b = clamp((t - d * 0.55) / 0.5)
    if a > 0:
        c.rect(560, 150, 1540, 330, fill=WHITE, w=8, r=30); c.poly([(780, 330), (820, 330), (780, 400)], fill=WHITE, w=8)
        c.rect(750, 320, 860, 336, fill=WHITE, w=0)
        txt = "POP'S 'SICLE!" if b < 1 else "POPSICLE!"
        c.text(txt, 1050, 240, 48 if b < 1 else 96, fill=SODA if b >= 1 else INK, sw=0)
    if t > d * 0.8:
        for k in range(10):
            rr = random.Random(k); x = rr.uniform(1100, 1500); y = lerp(-60, GY - 40, clamp((t - d * 0.8 - k * 0.1) / 0.6))
            popsicle(c, x, min(y, GY - 80), 0.3, col=[SODA, (120, 180, 240), (160, 220, 120)][k % 3])
    c.shake(t, d * 0.55 + 0.5, dur=0.3, amp=14, zoom=1.25 if d * 0.55 + 0.5 < t < d * 0.55 + 2 else 1.0, fx=1050, fy=300)
    bolto_anim(c, 1700, GY, t, arms=seq(t, d, ["talk", "point_l", "pump"]), talk=True, mouth="grin", look=-1)
def s3_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 130, 96, t - 0.1)
    sp = clamp((t - d * 0.3) / 0.5)
    if t < d * 0.5:
        if sp <= 0: popsicle(c, 700, 480, 1.0, sticks=2)
        else:
            for sd in (-1, 1):
                x = 700 + sd * 120 * sp
                c.rect(x - 9, 580, x + 9, 670, fill=(220, 180, 120), w=5); c.rect(x - 60, 360, x + 60, 590, fill=SODA, w=7, r=30)
        if t > d * 0.2: tag(c, "5 CENTS", 700, 790 - 520, col=G, t=t - d * 0.2)
        for i, x in enumerate((420, 980)):
            person(c, x, GY, t, shirt=[(250, 160, 60), (120, 200, 140)][i], hair=(140, 90, 50), s=0.6, flip=i == 1, arms="up" if sp >= 1 else "down", mouth="smile")
    else:
        u = t - d * 0.5; k = ease(clamp(u / (d * 0.3))); n = int(2_000_000_000 * k)
        for i in range(int(k * 18)):
            popsicle(c, 220 + (i % 9) * 110, GY - 140 - (i // 9) * 170, 0.38, col=[SODA, (120, 180, 240), (160, 220, 120)][i % 3])
        c.rect(90, 260, 1410, 420, fill=DARK, w=7, r=20); c.text(f"{n:,}", 750, 340, 96, fill=Y if k >= 1 else WHITE, sw=0)
        tag(c, "PER YEAR", 750, 470, col=WHITE, t=u - 0.5)
        c.shake(t, d * 0.5 + d * 0.3, dur=0.25, amp=12)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "point_l", "cover", "pump"]), talk=True, mouth="o" if d * 0.6 < t < d * 0.85 else "grin", look=-1)

# ---------------- intro / outro ----------------
def intro(t, d):
    c = C(BG6); stars(c, t); sun(c, 960, 1000, 260)
    big_text(c, "3 INVENTIONS", 960, 90, 96, t, col=WHITE)
    big_text(c, "MADE BY", 960, 200, 96, t - 0.3, col=WHITE)
    big_text(c, "ACCIDENT", 960, 330, 144, t - 0.6)
    if t > 1.5: candy(c, 380, 560 + 12 * math.sin(t * 3), melt=clamp((t - 2) / 2))
    if t > 2.2: petri(c, 380, 820, 80, t, mold=clamp((t - 2.2) / 1.5), clear=clamp((t - 3) / 1.5))
    if t > 2.9: popsicle(c, 1540, 620 + 12 * math.sin(t * 3 + 1), 0.8)
    for k, tt in enumerate((1.5, 2.2, 2.9)): c.shake(t, tt, dur=0.15, amp=8)
    bolto_anim(c, 960, 1030, t, scale=2, arms=seq(t, d, ["wave", "talk", "point", "talk", "pump"]), talk=True, mouth="grin", wink=4.0 < t < 4.6)
    caption(c, CAPS[0], d, t, y=470) if False else caption(c, CAPS[0], d, t)
    return c.out()
def outro(t, d):
    c = dark(t)
    big_text(c, "WHICH WAS BEST?", 960, 130, 96, t, col=WHITE)
    for i, s_ in enumerate(["1 MELTED SNACK", "2 MOLDY DISH", "3 FROZEN SODA"]):
        tt = t - 0.6 - i * 0.5
        if tt > 0:
            p = back(tt / 0.3); yy = 280 + i * 130
            c.rect(1440 - 380 * p, yy - 50, 1440 + 380 * p, yy + 50, fill=[R, G, Y][i], w=7, r=20)
            if p > 0.8: c.text(s_, 1440, yy, 48, fill=INK if i == 2 else WHITE, sw=0)
    bolto_anim(c, 560, 940, t, scale=2, arms=seq(t, d, ["point", "talk", "shrug", "wave"]), talk=True, mouth="grin", wink=3.0 < t < 3.6)
    if t > 3:
        pp = 1 + 0.05 * math.sin(t * 7); c.rect(1440 - 300 * pp, 760 - 60 * pp, 1440 + 300 * pp, 760 + 60 * pp, fill=R, w=8, r=60); c.text("SUBSCRIBE", 1440, 762, 48, sw=0)
    caption(c, CAPS[-1], d, t); return c.out()

# ---------------- script ----------------
INTRO_V = "Some of the biggest inventions in history happened by total accident. A melted snack, a moldy dish, and a drink somebody forgot outside. Three true stories, three happy accidents, and a wait-what fact at the end of each one. I'm Bolto, and today, being messy finally pays off. Let's go."
DAY = lambda kind: (lambda t: outdoor(t, kind))
STORIES = [
 (story_card(1, "THE MELTED SNACK", "USA, 1940s", ic_candy), "Story one. The melted snack. If you've ever reheated pizza at two in the morning, you owe this guy a big thank you. Or if you ever made popcorn at a sleepover. Or exploded an egg. We'll get there.", [
  (s1_meet, LAB, "Meet Percy Spencer. As a kid, he left school to work in a mill, and he never even finished grammar school. But he taught himself radio, math, and physics, and became one of the top radar experts in America, at a company called Raytheon. No diploma? No problem."),
  (s1_tubes, LAB, "During World War Two, his team built magnetrons, the glowing tubes that power radar. Percy figured out a faster way to make them, and the factory went from one hundred tubes a day to two thousand six hundred a day. The guy was a machine."),
  (s1_melt, LAB, "Then one day, the story goes, Percy is standing next to a running radar set, and he notices something weird. The candy bar in his pocket has melted. Into goo. Pocket full of chocolate soup. Most people would just be annoyed. Percy got curious."),
  (s1_popcorn, LAB, "So he does what any genius would do. He grabs some popcorn kernels and holds them near the tube. Pop. Pop pop pop. Popcorn flies all over the lab. That's right. The very first microwave popcorn was made by accident, by a radar expert, at work."),
  (s1_egg, LAB, "Next test: an egg. They put it in a kettle and aim the tube at it. A coworker leans in for a closer look... and the egg explodes, right in his face. Bolto's advice: never stare at a microwave egg. Ever. His coworker did not find this funny. Everyone else did."),
  (s1_why, lambda t: outdoor(t, "sunset", gcol=(176, 118, 86)), "Here's the trick. Microwaves make the tiny bits of water inside food wiggle super fast, back and forth, and all that wiggling turns into heat. Basically, your food gets so jiggly it cooks itself. No fire needed."),
  (s1_radarange, LAB, "Raytheon filed a patent in nineteen forty-five, and in nineteen forty-seven, they sold the first microwave oven. It was about six feet tall, weighed around seven hundred fifty pounds, and cost about five thousand dollars. That's not a kitchen gadget. That's a fridge-sized monster."),
  (s1_wait, dark, "Wait, what? For inventing the microwave oven, how much extra money did Percy get from his company? Two dollars. Two! That's the small bonus Raytheon gave every inventor for a patent. He changed kitchens all over the world, and got two dollars. Bolto has found more than that in his couch."),
 ]),
 (story_card(2, "THE MOLDY DISH", "LONDON, 1928", ic_dish), "Story two. The moldy dish. London, nineteen twenty-eight. And this one goes out to everyone whose room is a total mess. Finally, a hero. Maybe your mom was wrong about your room. Kind of.", [
  (s2_meet, LONDON, "Meet Alexander Fleming, a scientist at Saint Mary's Hospital in London. He studied germs, the nasty bacteria that cause infections. And he was known for one more thing. His lab was a mess. Little glass dishes full of germs, stacked everywhere. Seriously. A mess."),
  (s2_vacation, LONDON, "In the summer of nineteen twenty-eight, he goes on vacation, and leaves stacks of germ dishes sitting on his bench. Did he clean up first? Of course not. Bolto approves. Bolto has never cleaned up first either."),
  (s2_mold, LONDON, "He comes back in September and starts sorting the dishes. And one of them is ruined. A fuzzy blob of mold has grown in it. Gross. But wait. All around that mold, the germs are... gone. Dead. It's like the mold has a force field. Anyone else would throw that dish away. Fleming got curious."),
  (s2_juice, LONDON, "Fleming grows more of that mold and tests the juice it makes. It kills lots of the germs that make people sick. He calls it penicillin. And then... almost nobody cares. For about ten years, his amazing mold juice just sits there. Poor mold juice."),
  (s2_oxford, OXFORD, "Then, around nineteen thirty-nine, a team at Oxford, led by Howard Florey and Ernst Chain, picks it up again. They figure out how to pull the medicine out of the mold, and they test it. On mice first. The mice live. Okay, now people are interested. Bolto would like to thank every mouse in this story."),
  (s2_patient, WARD, "One of the first patients is a police officer, Albert Alexander. He scratched his face in his rose garden, and the infection was killing him. They give him penicillin, and he starts getting better! But they don't have enough of it. It runs out, and sadly, he doesn't make it."),
  (s2_melon, DAY("day"), "So they need way more mold. In Peoria, in the United States, scientists test molds from everywhere. And one big winner? A moldy cantaloupe from a local market, with a golden mold that makes way more penicillin. Soon, factories are making it in huge amounts, just in time to save soldiers in the war."),
  (s2_wait, dark, "Wait, what? In nineteen forty-five, Fleming, Florey, and Chain shared the Nobel Prize. And in his speech, Fleming warned that if people misuse penicillin, germs could learn to beat it. He was right. So, a messy desk and a vacation ended up changing medicine forever."),
 ]),
 (story_card(3, "THE FROZEN SODA", "CALIFORNIA, 1905", ic_pop), "Story three. The frozen soda. California, nineteen oh five. And the inventor of this one is eleven years old. Yes. Eleven. No lab, no factory, no science degree. Just a cup, a stick, and one very cold night.", [
  (s3_meet, DAY("golden"), "Meet Frank Epperson, eleven years old, living in the San Francisco Bay Area. Frank loves making his own soda. You mix a sweet soda powder with water, stir it with a wooden stick, and drink it. Easy. Frank is basically a tiny soda chef."),
  (s3_forget, DAY("dusk_city"), "One evening, Frank makes a cup of soda, with the stirring stick still in it, and leaves it outside on the porch. Then he forgets about it. Completely. Like Bolto with his homework. Classic. The cup just sits there, all alone, in the dark."),
  (s3_freeze, DAY("night"), "And that night, it gets really cold. Freezing cold. The soda in the cup starts to freeze... slowly... all around the stick. Nobody is watching. Nobody knows history is happening on this porch. Bolto would like a blanket. And a hot chocolate. Right now."),
  (s3_morning, DAY("dawn"), "The next morning, Frank finds his cup. The soda is frozen solid, with the stick standing right in the middle. He pulls on the stick, and out slides a frozen soda... on a stick. He licks it. And it's amazing. Cold, sweet, and it comes with its own handle."),
  (s3_epsicle, DAY("day"), "Frank shows it off to his friends. He calls it the Epsicle, mixing the word icicle with his own name, Epperson. Not the best name. But hey, he's eleven. His friends love it anyway. Everybody wants one."),
  (s3_years, lambda t: interior(t, wall=(220, 210, 190), win="day", winx=1500, ww=240), "Then... nothing happens. For years. Frank grows up. And in nineteen twenty-four, now a grown man, he finally files a patent for his frozen treat on a stick. Imagine having the best snack idea ever, and then just... waiting almost twenty years."),
  (s3_name, DAY("day"), "And his own kids give it a better name. They keep calling it Pop's sicle. Pop, like their dad. Pop's sicle... popsicle! Not long after, a broke Frank sells the rights to a company, and the popsicle goes everywhere. Way better than Epsicle."),
  (s3_wait, dark, "Wait, what? During the Great Depression, they made a popsicle with two sticks, so you could split it with a friend, for five cents. Today, around two billion Popsicles are sold every year. All because one kid forgot his drink outside."),
 ]),
]
OUTRO_V = "So, which accident was the best? The melted snack, the moldy dish, or the frozen soda? Comment one, two, or three. Be honest. I'll read them all. And if you know another invention made by mistake, drop it below, and Bolto might tell it next. Subscribe for more true stories that sound fake."

VOICE, SCENES = [INTRO_V], [intro]
STORY_START = []
for card, card_v, beats in STORIES:
    STORY_START.append(len(SCENES)); SCENES.append(card); VOICE.append(card_v)
    for draw, bg, v in beats: SCENES.append(wrap(draw, bg)); VOICE.append(v)
VOICE.append(OUTRO_V); SCENES.append(outro)

NUMS = {"Three true": "3 true", "three happy": "3 happy", "Story one": "Story 1", "Story two": "Story 2", "Story three": "Story 3",
        "two in the morning": "2 a.m.", "World War Two": "World War 2", "one hundred tubes": "100 tubes", "two thousand six hundred": "2,600",
        "nineteen forty-five": "1945", "nineteen forty-seven": "1947", "six feet": "6 feet", "seven hundred fifty pounds": "750 pounds",
        "five thousand dollars": "5,000 dollars", "Two dollars. Two!": "$2. TWO!", "got two dollars": "got $2", "nineteen twenty-eight": "1928",
        "about ten years": "about 10 years", "nineteen thirty-nine": "1939", "nineteen oh five": "1905", "eleven years old": "11 years old",
        "Eleven.": "11.", "he's eleven": "he's 11", "nineteen twenty-four": "1924", "two sticks": "2 sticks", "five cents": "5 cents",
        "two billion": "2 billion", "almost twenty years": "almost 20 years", "Comment one, two, or three": "Comment 1, 2, or 3"}
CAPS = []
for v in VOICE:
    for a, b in NUMS.items(): v = v.replace(a, b)
    CAPS.append(v)
CAP = CAPS
for idx, fn in enumerate(SCENES): fn._i = idx
KEY = {"accident.", "melted", "moldy", "forgot", "wait-what", "messy", "radar", "magnetrons,", "2,600", "machine.", "candy", "melted.", "curious.",
       "popcorn", "microwave", "egg.", "explodes,", "wiggle", "jiggly", "heat.", "1947,", "6", "750", "5,000", "$2.", "two!", "$2.", "couch.",
       "mess.", "germs,", "vacation,", "mold", "gone.", "dead.", "penicillin.", "nobody", "10", "oxford,", "mice", "live.", "penicillin,",
       "cantaloupe", "golden", "nobel", "beat", "forever.", "11", "11.", "stick,", "porch.", "forgets", "freezing", "frozen", "amazing.", "epsicle,",
       "1924,", "patent", "popsicle!", "2", "5", "billion", "best?", "1,", "3?", "subscribe", "wait,", "what?"}
STILLS = None

def sfx(put, S, durs, L):
    def s(k, j): return S[STORY_START[k] + j]
    def d(k, j): return durs[STORY_START[k] + j]
    for k in range(3):
        put(L.title_jingle(), s(k, 0) + 0.25, 1.0); put(L.coin(), s(k, 0) + 0.75, 0.6); put(L.thump(), s(k, 0) + 0.75, 0.6); put(L.chime(), s(k, 8) + 0.1, 0.6)
    # ---- story 1
    for j in range(int(d(0, 1) * 0.3 / 0.45)): put(L.thump() * 0.4, s(0, 1) + j * 0.45, 0.5)   # footsteps
    for i in range(3): put(L.pop(), s(0, 1) + d(0, 1) * 0.45 + i * 0.6, 0.7)
    put(L.ding(), s(0, 1) + d(0, 1) * 0.8, 0.5)
    for j in range(int(d(0, 2) / 0.4)): put(L.blip() * 0.6, s(0, 2) + j * 0.4, 0.4)
    put(L.rise(d(0, 2) * 0.5), s(0, 2) + d(0, 2) * 0.25, 0.5); put(L.powerup(), s(0, 2) + d(0, 2) * 0.75, 0.9); put(L.thump(), s(0, 2) + d(0, 2) * 0.75, 0.8)
    for j in range(int(d(0, 3) / 0.9)): put(L.squeak() * 0.5, s(0, 3) + j * 0.9, 0.3)
    m = s(0, 3) + d(0, 3) * 0.42; put(L.zip_(1.0), m - 0.6, 0.6); put(L.gush(1.0), m, 0.25); put(L.boom() * 0.4, m, 0.6); put(L.seq([523, 392, 262], 0.12, 0.2), m + 0.3, 0.7)
    p0 = s(0, 4) + d(0, 4) * 0.3; put(L.zip_(1.0), s(0, 4) + 0.4, 0.4)
    rr = random.Random(9)
    for i in range(40): put(L.pop(), p0 + rr.uniform(0, d(0, 4) * 0.5), 0.6)
    put(L.coin(), s(0, 4) + d(0, 4) * 0.8, 0.6)
    for j in range(3): put(L.thump() * 0.4, s(0, 5) + d(0, 5) * 0.2 + j * 0.45, 0.5)
    b = s(0, 5) + d(0, 5) * 0.5; put(L.squeak(), b - 0.5, 0.6); put(L.boom(), b, 1.0); put(L.splash(), b + 0.02, 1.0); put(L.crack(), b, 0.6)
    for j in range(int(d(0, 6) / 0.5)): put(L.bubble(), s(0, 6) + j * 0.5, 0.6)
    put(L.rise(2), s(0, 6) + d(0, 6) * 0.4, 0.6); put(L.ding(), s(0, 6) + d(0, 6) * 0.75, 0.6)
    put(L.whoosh(0.5), s(0, 7) + 0.1, 0.8); put(L.boom(), s(0, 7) + 0.6, 1.0); put(L.thump(), s(0, 7) + 0.6, 1.0)
    for i in range(2): put(L.pop(), s(0, 7) + d(0, 7) * (0.45 + i * 0.15), 0.7)
    put(L.jump(), s(0, 7) + d(0, 7) * 0.75, 0.7); put(L.thump(), s(0, 7) + d(0, 7) * 0.75 + 0.7, 0.8)
    for i in range(2): put(L.coin(), s(0, 8) + d(0, 8) * 0.35 + i * 0.4 + 0.6, 0.8)
    put(L.seq([392, 330, 262], 0.15, 0.2), s(0, 8) + d(0, 8) * 0.5, 0.8)
    # ---- story 2
    for j in range(int(d(1, 1) * 0.25 / 0.45)): put(L.thump() * 0.4, s(1, 1) + j * 0.45, 0.5)
    for j in range(int(d(1, 1) / 0.7)): put(L.squeak() * 0.4, s(1, 1) + j * 0.7 + 0.2, 0.3)
    put(L.pop(), s(1, 1) + d(1, 1) * 0.35, 0.6); put(L.ding(), s(1, 1) + d(1, 1) * 0.7, 0.6)
    put(L.squeak(), s(1, 2) + d(1, 2) * 0.3, 0.6)
    for j in range(int(d(1, 2) * 0.3 / 0.45)): put(L.thump() * 0.4, s(1, 2) + d(1, 2) * 0.25 + j * 0.45, 0.5)
    put(L.thump(), s(1, 2) + d(1, 2) * 0.62 + 0.4, 0.8); put(L.coin(), s(1, 2) + 0.1, 0.4)
    for j in range(6): put(L.bubble(), s(1, 3) + j * d(1, 3) * 0.06, 0.6)
    r2 = s(1, 3) + d(1, 3) * 0.45; put(L.rise(1.2), r2, 0.7); put(L.chime(), r2 + 1.0, 0.7); put(L.pop(), s(1, 3) + d(1, 3) * 0.25, 0.6)
    put(L.gush(2.0), s(1, 4) + 1.0, 0.25)
    for j in range(5): put(L.pop(), s(1, 4) + 1.6 + j * 0.3, 0.5)
    put(L.coin(), s(1, 4) + d(1, 4) * 0.35, 0.6)
    for j in range(10): put(L.blip(), s(1, 4) + d(1, 4) * 0.6 + j * d(1, 4) * 0.03, 0.5)
    put(L.wind(d(1, 4) * 0.35), s(1, 4) + d(1, 4) * 0.62, 0.8)
    for j in range(int(d(1, 5) / 0.5)): put(L.squeak() * 0.6, s(1, 5) + j * 0.5 + 0.1, 0.4)
    put(L.powerup(), s(1, 5) + d(1, 5) * 0.6, 0.8)
    for j in range(int(d(1, 6) / 0.8)): put(L.ding(1760) * 0.3, s(1, 6) + j * 0.8, 0.4)
    put(L.seq([523, 440, 349, 262], 0.18, 0.18), s(1, 6) + d(1, 6) * 0.78, 0.7)
    for j in range(int(d(1, 7) * 0.3 / 0.45)): put(L.thump() * 0.4, s(1, 7) + j * 0.45, 0.5)
    for j in range(int(d(1, 7) * 0.2 / 0.45)): put(L.thump() * 0.4, s(1, 7) + d(1, 7) * 0.3 + 0.5 + j * 0.45, 0.5)
    put(L.coin(), s(1, 7) + d(1, 7) * 0.35, 0.7); put(L.boom() * 0.6, s(1, 7) + d(1, 7) * 0.7, 0.7)
    for j in range(int(d(1, 7) * 0.3 / 0.5)): put(L.bubble(), s(1, 7) + d(1, 7) * 0.7 + j * 0.5, 0.6)
    put(L.chime(), s(1, 8) + d(1, 8) * 0.1, 0.8); put(L.coin(), s(1, 8) + d(1, 8) * 0.15, 0.6)
    for i in range(3): put(L.pop(), s(1, 8) + d(1, 8) * 0.15 + i * 0.4, 0.6)
    put(L.seq([262, 330, 392, 330], 0.12, 0.2), s(1, 8) + d(1, 8) * 0.5, 0.7); put(L.thump(), s(1, 8) + d(1, 8) * 0.5 + 1.2, 0.8)
    # ---- story 3
    for j in range(int(d(2, 1) / 1.3)): put(L.chirp(), s(2, 1) + j * 1.3 + 0.4, 0.5)
    put(L.gush(1.5), s(2, 1) + d(2, 1) * 0.28, 0.25)
    for j in range(int(d(2, 1) * 0.5 / 0.3)): put(L.ding(2400) * 0.12, s(2, 1) + d(2, 1) * 0.45 + j * 0.3, 0.5)
    for j in range(int(d(2, 2) * 0.3 / 0.5)): put(L.thump() * 0.35, s(2, 2) + d(2, 2) * 0.25 + j * 0.5, 0.5)
    put(L.squeak(), s(2, 2) + d(2, 2) * 0.42, 0.7); put(L.thump(), s(2, 2) + d(2, 2) * 0.62 + 0.3, 0.8); put(L.seq([330, 294, 262], 0.2, 0.18), s(2, 2) + d(2, 2) * 0.65, 0.6)
    put(L.wind(d(2, 3)), s(2, 3), 1.6)
    for j in range(8): put(L.crack() * 0.25, s(2, 3) + d(2, 3) * 0.3 + j * d(2, 3) * 0.07, 0.5)
    put(L.zip_(d(2, 3) * 0.5), s(2, 3) + d(2, 3) * 0.35, 0.3)
    for j in range(int(d(2, 4) / 1.2)): put(L.chirp(), s(2, 4) + j * 1.2, 0.5)
    for j in range(int(d(2, 4) * 0.25 / 0.4)): put(L.thump() * 0.35, s(2, 4) + j * 0.4, 0.5)
    o3 = s(2, 4) + d(2, 4) * 0.5; put(L.squeak(), o3 - 0.3, 0.7); put(L.pop(), o3, 1.0); put(L.chime(), o3 + 0.1, 0.8); put(L.jump(), o3 + 2.1, 0.7); put(L.thump(), o3 + 2.8, 0.7)
    put(L.powerup(), s(2, 4) + d(2, 4) * 0.8, 0.6)
    e3 = s(2, 5) + d(2, 5) * 0.4; put(L.powerup(), e3, 0.8)
    for j in range(6): put(L.jump() * 0.5, e3 + 0.2 + j * 0.5, 0.5)
    put(L.seq([392, 330], 0.2, 0.18), s(2, 5) + d(2, 5) * 0.7, 0.5)
    for j in range(int(d(2, 6) * 0.5 / 0.35)): put(L.blip(), s(2, 6) + 0.6 + j * 0.35, 0.5)
    put(L.boom() * 0.5, s(2, 6) + d(2, 6) * 0.72 + 0.15, 0.8); put(L.thump(), s(2, 6) + d(2, 6) * 0.72 + 0.15, 1.0)
    put(L.pop(), s(2, 7) + d(2, 7) * 0.25, 0.6); put(L.powerup(), s(2, 7) + d(2, 7) * 0.55 + 0.5, 0.9); put(L.chime(), s(2, 7) + d(2, 7) * 0.56 + 0.5, 0.7)
    for j in range(10): put(L.thump() * 0.4, s(2, 7) + d(2, 7) * 0.8 + j * 0.1 + 0.5, 0.5)
    put(L.crack() * 0.5, s(2, 8) + d(2, 8) * 0.3, 0.6); put(L.coin(), s(2, 8) + d(2, 8) * 0.2, 0.7)
    for j in range(18): put(L.pop(), s(2, 8) + d(2, 8) * 0.5 + j * d(2, 8) * 0.3 / 18, 0.4)
    put(L.powerup(), s(2, 8) + d(2, 8) * 0.8, 0.8)
    # ---- intro
    for tt in (1.5, 2.2, 2.9): put(L.pop(), tt, 0.8); put(L.thump(), tt, 0.5)
    for i in range(3): put(L.pop(), S[-2] + 0.6 + i * 0.5, 0.8)
