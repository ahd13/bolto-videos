"""Long video 02: 3 People Who Survived the Impossible (TRUE SURVIVAL story collection, widescreen).
Story 1: Juliane Koepcke, LANSA 508, Peru 1971. Story 2: Joe Simpson & Simon Yates, Siula Grande 1985.
Story 3: the 33 miners, San Jose mine, Chile 2010. Real people appear only as generic pixel characters.
Facts checked on: en.wikipedia.org (Juliane Koepcke; Touching the Void (book); Joe Simpson; Simon Yates),
howstuffworks.com, irishtimes.com, history.com, nbcnews.com, npr.org.
"""
import math, random
from pxw import C, W, INK, ground, cloud, water_block, sun, stars, ease, back, lerp, clamp, caption, BG6
from scenes_wide import bolto, sky, big_text

WIDE = True
OUT = "bolto_long_02_survived"
GY = 880
Y, R, G, B, WHITE, DARK = (255, 214, 64), (230, 60, 60), (70, 200, 90), (90, 150, 240), (250, 250, 250), (24, 18, 40)
WOOD, METAL, GREY = (170, 110, 60), (190, 190, 205), (120, 120, 140)
LEAF, LEAF2, LEAF3, TRUNK = (46, 120, 70), (30, 88, 62), (90, 165, 80), (96, 64, 48)
SNOW, ICE, ICED = (236, 240, 252), (170, 205, 240), (110, 150, 205)
EARTH, EARTH2, EARTH3 = (122, 78, 58), (98, 60, 48), (150, 100, 70)
SKIN = (232, 182, 140)
JOE, SIMON, RICH = (220, 70, 60), (70, 120, 220), (80, 170, 90)

# ---------------- helpers ----------------
def rp(cx, cy, pts, a):
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]

def person(c, x, feet, shirt, hair=(60, 40, 30), pants=(50, 55, 80), s=1.0, long=False, helmet=None, arms=0, hat=None, glasses=False):
    """Generic pixel person (no likeness). arms: 0 down, 1 both up, 2 one waving."""
    c.rect(x - 28 * s, feet - 95 * s, x - 4 * s, feet, fill=pants, w=5)
    c.rect(x + 4 * s, feet - 95 * s, x + 28 * s, feet, fill=pants, w=5)
    if arms == 1:
        c.rect(x - 58 * s, feet - 300 * s, x - 38 * s, feet - 180 * s, fill=shirt, w=5)
        c.rect(x + 38 * s, feet - 300 * s, x + 58 * s, feet - 180 * s, fill=shirt, w=5)
    else:
        c.rect(x - 58 * s, feet - 195 * s, x - 38 * s, feet - 105 * s, fill=shirt, w=5)
        if arms == 2: c.rect(x + 38 * s, feet - 300 * s, x + 58 * s, feet - 180 * s, fill=shirt, w=5)
        else: c.rect(x + 38 * s, feet - 195 * s, x + 58 * s, feet - 105 * s, fill=shirt, w=5)
    if long: c.rect(x - 44 * s, feet - 285 * s, x + 44 * s, feet - 180 * s, fill=hair, w=5, r=12 * s)
    c.rect(x - 40 * s, feet - 205 * s, x + 40 * s, feet - 90 * s, fill=shirt, w=5, r=10 * s)
    c.ell(x, feet - 245 * s, 38 * s, 42 * s, fill=SKIN, w=5)
    c.rect(x - 16 * s, feet - 252 * s, x - 8 * s, feet - 238 * s, fill=INK, w=0); c.rect(x + 8 * s, feet - 252 * s, x + 16 * s, feet - 238 * s, fill=INK, w=0)
    if glasses: c.rect(x - 26 * s, feet - 258 * s, x + 26 * s, feet - 234 * s, fill=None, ol=INK, w=4)
    if helmet: c.ell(x, feet - 272 * s, 44 * s, 30 * s, fill=helmet, w=5); c.rect(x - 52 * s, feet - 268 * s, x + 52 * s, feet - 258 * s, fill=helmet, w=4)
    elif hat: c.rect(x - 60 * s, feet - 278 * s, x + 60 * s, feet - 266 * s, fill=hat, w=4); c.rect(x - 34 * s, feet - 312 * s, x + 34 * s, feet - 270 * s, fill=hat, w=4)
    else: c.rect(x - 40 * s, feet - 292 * s, x + 40 * s, feet - 258 * s, fill=hair, w=5, r=14 * s)
    if helmet == Y: c.rect(x - 8 * s, feet - 292 * s, x + 8 * s, feet - 278 * s, fill=WHITE, w=3)

def lying(c, x, y, shirt, hair=(60, 40, 30), pants=(50, 55, 80), s=1.0, helmet=None, hurt=False):
    """Person lying on their front, head on the right (crawling pose)."""
    c.rect(x - 130 * s, y - 34 * s, x - 30 * s, y - 6 * s, fill=pants, w=5)
    c.rect(x - 40 * s, y - 50 * s, x + 70 * s, y - 4 * s, fill=shirt, w=5, r=10 * s)
    c.ell(x + 105 * s, y - 36 * s, 36 * s, 32 * s, fill=SKIN, w=5)
    if helmet: c.ell(x + 110 * s, y - 56 * s, 38 * s, 22 * s, fill=helmet, w=5)
    else: c.rect(x + 80 * s, y - 70 * s, x + 140 * s, y - 46 * s, fill=hair, w=4, r=8 * s)
    c.rect(x + 50 * s, y - 14 * s, x + 110 * s, y, fill=shirt, w=4)
    if hurt: c.rect(x - 130 * s, y - 34 * s, x - 90 * s, y - 6 * s, fill=R, w=5)

def pill(c, txt, t, x=960, y=150, col=Y, fg=INK):
    p = back(t / 0.3)
    if p <= 0: return
    w_ = 48 * len(txt) + 80
    c.rect(x - w_ / 2 * p, y - 50, x + w_ / 2 * p, y + 50, fill=col, w=7, r=24)
    if p > 0.7: c.text(txt, x, y, 48, fill=fg, sw=0)
def tag(c, txt, x, y, col=Y, anchor="mm"): c.text(txt, x, y, 48, fill=col, sw=7, anchor=anchor)

WIPE = [(x, y, random.Random(x * 31 + y).random()) for x in range(0, 1920, 120) for y in range(0, 1080, 120)]
def wipe_in(c, t, dur=0.45):
    if t >= dur: return
    for x, y, r in WIPE:
        if r > t / dur: c.rect(x, y, x + 120, y + 120, fill=DARK, w=0)

def flash(c, t, at, dur=0.12):
    if at <= t < at + dur: c.rect(-10, -10, 1930, 1090, fill=(255, 255, 240), w=0)
def snowfall(c, t, n=40, col=WHITE, speed=1.0):
    for i in range(n):
        rr = random.Random(i * 7)
        x = (rr.uniform(0, 1920) + t * 260 * speed) % 1960 - 20; y = (rr.uniform(0, 1080) + t * 180 * speed * rr.uniform(0.7, 1.3)) % 1080
        c.rect(x, y, x + 12, y + 12, fill=col, w=0)

# jungle pieces
def bush(c, x, y, r, col=LEAF): c.ell(x, y, r, r * 0.8, fill=col, w=6); c.ell(x - r * 0.3, y - r * 0.3, r * 0.35, r * 0.25, fill=LEAF3, w=0)
def canopy(c, y, t=0, n=12):
    for i in range(n):
        x = i * 1920 / (n - 1); r = 120 + 40 * math.sin(i * 1.7)
        c.ell(x, y + 30 * math.sin(i * 2.3), r, r * 0.75, fill=[LEAF, LEAF2, LEAF3][i % 3], w=6)
    if y + 40 < 1090: c.rect(-10, y + 40, 1930, 1090, fill=LEAF2, w=0)
def jungle(c, t, gy=GY):
    for i, x in enumerate((150, 520, 1050, 1450, 1820)):
        c.rect(x - 34, 120, x + 34, gy, fill=TRUNK, w=6)
        c.line([(x, 500 + i * 30), (x + 80, 420 + i * 30)], fill=TRUNK, w=16)
    for i in range(9):
        x = i * 240; bush(c, x, 170 + 40 * math.sin(i * 1.3), 170, [LEAF, LEAF2, LEAF3][i % 3])
    for i in range(4):
        x = 200 + i * 480; c.line([(x, 150), (x + 20 * math.sin(t + i), 420 + 40 * i % 120)], fill=LEAF3, w=8)
    ground(c, gy, col=(84, 70, 52))
    for i in range(7): bush(c, i * 300 + 60, gy + 10, 70, [LEAF2, LEAF][i % 2])

def plane(c, x, y, s=1.0):
    c.rect(x - 230 * s, y - 40 * s, x + 230 * s, y + 40 * s, fill=WHITE, w=6, r=36 * s)
    c.poly([(x - 60 * s, y + 10 * s), (x + 60 * s, y + 10 * s), (x - 20 * s, y + 110 * s), (x - 100 * s, y + 110 * s)], fill=METAL, w=6)
    c.poly([(x - 230 * s, y - 30 * s), (x - 270 * s, y - 120 * s), (x - 190 * s, y - 120 * s), (x - 150 * s, y - 30 * s)], fill=R, w=6)
    for i in range(5): c.rect(x - 110 * s + i * 50 * s, y - 20 * s, x - 80 * s + i * 50 * s, y, fill=(150, 200, 240), w=3)
    c.ell(x + 200 * s, y - 10 * s, 22 * s, 16 * s, fill=(150, 200, 240), w=4)
def storm_cloud(c, x, y, s=1.0, col=(70, 66, 90)):
    for dx, dy, r in ((0, 0, 120), (110, -50, 110), (220, 0, 120), (110, 40, 120), (-100, 30, 90), (330, 40, 90)):
        c.ell(x + dx * s, y + dy * s, r * s, r * s * 0.8, fill=col, w=6)
def bolt(c, x, y, s=1.0):
    pts = [(0, 0), (60, 0), (20, 120), (80, 120), (-20, 320), (10, 170), (-50, 170)]
    c.poly([(x + px_ * s, y + py * s) for px_, py in pts], fill=Y, w=6)

def bench(c, cx, cy, a, girl=True):
    def P(pts): return rp(cx, cy, pts, a)
    c.poly(P([(-150, 0), (150, 0), (150, 30), (-150, 30)]), fill=(70, 90, 160), w=6)
    c.poly(P([(-150, -140), (-120, -140), (-120, 0), (-150, 0)]), fill=(70, 90, 160), w=6)
    c.poly(P([(-150, 30), (-130, 30), (-130, 80), (-150, 80)]), fill=GREY, w=5); c.poly(P([(130, 30), (150, 30), (150, 80), (130, 80)]), fill=GREY, w=5)
    if girl:
        c.poly(P([(-118, -110), (-60, -110), (-60, 0), (-118, 0)]), fill=(240, 220, 120), w=5)
        c.poly(P([(-60, -30), (40, -30), (40, 0), (-60, 0)]), fill=(70, 70, 100), w=5)
        c.poly(P([(40, -30), (60, -30), (60, 60), (40, 60)]), fill=SKIN, w=5)
        hx, hy = P([(-88, -150)])[0]; c.ell(hx, hy, 34, 36, fill=SKIN, w=5)
        c.poly(P([(-124, -190), (-60, -190), (-60, -160), (-124, -100)]), fill=(150, 100, 50), w=5)
        c.poly(P([(-130, -40), (40, -40)]) + P([(40, -34), (-130, -34)]), fill=R, ol=R, w=6)

def hut(c, x, gy):
    for dx in (-160, 160): c.rect(x + dx - 12, gy - 220, x + dx + 12, gy, fill=TRUNK, w=5)
    c.poly([(x - 240, gy - 200), (x, gy - 340), (x + 240, gy - 200)], fill=(190, 160, 80), w=7)
    for i in range(6): c.line([(x - 200 + i * 80, gy - 210), (x - 170 + i * 70, gy - 260)], fill=(150, 120, 60), w=5)
def gas_can(c, x, y):
    c.rect(x - 40, y - 100, x + 40, y, fill=R, w=6, r=6); c.line([(x + 30, y - 100), (x + 60, y - 140)], fill=GREY, w=10)
    c.rect(x - 24, y - 120, x + 8, y - 100, fill=INK, w=0)
def canoe(c, x, y, n=2):
    for i in range(n): person(c, x - 60 + i * 120, y - 20, [(240, 240, 240), (200, 160, 90), (120, 160, 210)][i % 3], hat=(200, 170, 100), s=0.7, arms=2 if i == 0 else 0)
    c.poly([(x - 240, y - 40), (x + 240, y - 40), (x + 180, y + 20), (x - 180, y + 20)], fill=WOOD, w=6)
def bat(c, x, y, t, s=1.0):
    f = 30 * math.sin(t * 14) * s
    c.poly([(x, y), (x - 70 * s, y - 20 * s - f), (x - 40 * s, y + 6 * s), (x, y + 20 * s), (x + 40 * s, y + 6 * s), (x + 70 * s, y - 20 * s - f)], fill=(40, 30, 50), w=4)
    c.ell(x, y + 6 * s, 16 * s, 18 * s, fill=(50, 40, 60), w=4)

# mountain pieces
def peak(c, x, top, w_, base=GY + 40, col=(140, 130, 160), snowline=0.45):
    c.poly([(x - w_, base), (x, top), (x + w_, base)], fill=col, w=7)
    h = base - top; sy = top + h * snowline; k = snowline
    c.poly([(x - w_ * k, sy), (x, top), (x + w_ * k, sy), (x + w_ * k * 0.5, sy - 30), (x, sy + 20), (x - w_ * k * 0.5, sy - 30)], fill=SNOW, w=6)
def tent(c, x, gy, col=Y):
    c.poly([(x - 140, gy), (x, gy - 170), (x + 140, gy)], fill=col, w=7); c.poly([(x - 30, gy), (x, gy - 90), (x + 30, gy)], fill=INK, w=0)

# mine pieces
def strata(c, y0=260):
    c.rect(-10, y0, 1930, 1090, fill=EARTH, w=6)
    for i in range(6):
        yy = y0 + 90 + i * 130
        c.poly([(-10, yy)] + [(x, yy + 18 * math.sin(x / 210 + i)) for x in range(0, 1940, 120)] + [(1930, yy + 30), (-10, yy + 30)], fill=EARTH2 if i % 2 else EARTH3, ol=None, w=0)
    for i in range(14):
        rr = random.Random(i); c.ell(rr.uniform(0, 1920), rr.uniform(y0 + 40, 1060), rr.uniform(12, 30), rr.uniform(10, 20), fill=(90, 80, 80), w=4)
def desert_top(c, t, y0=260):
    c.poly([(-10, y0), (300, y0 - 80), (700, y0 - 120), (1100, y0 - 60), (1500, y0 - 100), (1930, y0 - 20), (1930, y0 + 10), (-10, y0 + 10)], fill=(200, 140, 90), w=6)
def miner_tiny(c, x, feet, s=0.32, arms=0): person(c, x, feet, (230, 120, 40), helmet=Y, s=s, arms=arms, pants=(60, 70, 110))
def room(c, x0, y0, x1, y1, n=33, t=0, cheer=False):
    c.rect(x0, y0, x1, y1, fill=(60, 44, 40), w=7, r=10)
    c.rect(x0 + 20, y0 + 16, x0 + 60, y0 + 40, fill=(255, 230, 140), w=0)
    cols = 11; sp = (x1 - x0 - 40) / cols
    for i in range(n):
        r_, k = divmod(i, cols)
        hop = -10 * abs(math.sin(t * 8 + i)) if cheer else 0
        miner_tiny(c, x0 + 20 + sp * (k + 0.5), y1 - 10 - r_ * 0 + hop - (r_ % 3) * 0, s=0.22 if n > 12 else 0.32, arms=1 if cheer else 0) if r_ == 0 else None
    # rows 2 and 3 drawn slightly smaller behind
    for i in range(cols, n):
        r_, k = divmod(i, cols)
        hop = -10 * abs(math.sin(t * 8 + i)) if cheer else 0
        miner_tiny(c, x0 + 20 + sp * (k + 0.5) + (12 if r_ == 2 else -12), y1 - 10 - r_ * 46 + hop, s=0.2, arms=1 if cheer else 0)
def rig(c, x, gy):
    c.poly([(x - 60, gy), (x - 12, gy - 220), (x + 12, gy - 220), (x + 60, gy)], fill=None, ol=(70, 70, 90), w=8)
    for k in range(4): c.line([(x - 50 + k * 10, gy - k * 55), (x + 50 - k * 10, gy - k * 55 - 55)], fill=(70, 70, 90), w=5)
    c.rect(x - 90, gy - 40, x - 40, gy, fill=Y, w=5)
def capsule(c, x, y, col=WHITE):
    c.rect(x - 34, y - 200, x + 34, y + 200, fill=col, w=7, r=30); c.rect(x - 34, y - 60, x + 34, y + 60, fill=R, w=5)
    c.rect(x - 18, y - 160, x + 18, y - 90, fill=(150, 200, 240), w=4)

# ---------------- title cards / wrappers ----------------
def story_card(n, title, sub, icon):
    def f(t, d):
        c = C(BG6); c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t * 2)
        for i in range(12):
            x = (i * 173 + t * 400) % 2100 - 100; c.rect(x, 900, x + 60, 910, fill=(70, 60, 110), w=0)
        big_text(c, f"STORY {n}", 960, 220, 144, t - 0.2)
        big_text(c, title, 960, 400, 96, t - 0.5, col=WHITE)
        if t > 0.8: c.text(sub, 960, 520, 48, fill=(200, 190, 240), sw=6)
        icon(c, t); bolto(c, 760, 900, 1, mouth="grin" if t < 1.6 else "o", look=1)
        wipe_in(c, t)
        caption(c, CAPS[f._i], d, t); return c.out()
    return f
def beat(draw, bg="sky", sunx=1600):
    def f(t, d):
        if bg == "sky": c = sky(t, sunx=sunx)
        elif bg == "plain": c = sky(t, sunx=sunx, clouds=False)
        else: c = C(BG6); c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t)
        draw(c, t, d); caption(c, CAPS[f._i], d, t); return c.out()
    return f

def ic_plane(c, t): plane(c, 1260, 760 + 10 * math.sin(t * 3), 0.7)
def ic_mtn(c, t): peak(c, 1260, 620, 260, base=900); person(c, 1200, 820, JOE, s=0.35, helmet=Y)
def ic_mine(c, t):
    c.rect(1100, 640, 1420, 900, fill=EARTH, w=6); c.ell(1260, 900, 110, 150, fill=(40, 30, 30), w=6)
    c.rect(1080, 880, 1440, 900, fill=EARTH2, w=0); miner_tiny(c, 1260, 890, s=0.5)

# ---------------- STORY 1: THE FALL ----------------
def s1_flight(c, t, d):
    canopy(c, 780, t)
    x = lerp(150, 1250, clamp(t / d)); plane(c, x, 360 + 8 * math.sin(t * 2), 0.8)
    pill(c, "DEC 24, 1971: PERU", t - 0.3)
    if t > d * 0.3: tag(c, "AMAZON RAINFOREST", 960, 700, col=WHITE)
    bolto(c, 1700, 860, 1, mouth="smile", look=-1)
def s1_storm(c, t, d):
    hit = d * 0.42
    storm_cloud(c, 900, 260, 1.4); storm_cloud(c, 150, 180, 1.0); storm_cloud(c, 1500, 160, 1.1)
    canopy(c, 820, t)
    if t < hit:
        plane(c, lerp(200, 820, t / hit), 430, 0.8)
    else:
        a = t - hit
        c.poly(rp(820 - 100 - 260 * a, 430 + 200 * a * a, [(-110, -32), (90, -32), (70, 0), (90, 32), (-110, 32)], -0.3 * a), fill=WHITE, w=6)
        c.poly(rp(820 + 140 + 200 * a, 430 + 260 * a * a, [(-70, -32), (110, -32), (110, 32), (-90, 32), (-70, 0)], 0.4 * a), fill=WHITE, w=6)
        bench(c, 820 + 40 * a, 470 + 150 * a * a, a * 2.5)
    if hit - 0.3 < t < hit + 0.5: bolt(c, 760, 80, 1.1)
    flash(c, t, hit); flash(c, t, hit + 0.2, 0.08)
    if t > hit + 0.3: big_text(c, "KRAKOOM!", 1350, 430, 96, t - hit - 0.3, col=Y)
    bolto(c, 1720, 860, 1, mouth="o" if t > hit else "smile", look=-1)
def s1_fall(c, t, d):
    k = clamp(t / (d * 0.72)); alt = int(3000 * (1 - k))
    for i in range(6):
        y = (i * 230 - t * 520) % 1400 - 200; cloud(c, (i * 397) % 1700, y, 0.9)
    for i in range(10):
        y = (i * 120 - t * 1400) % 1100; c.line([(300 + i * 140, y), (300 + i * 140, y + 70)], fill=WHITE, w=6)
    land = clamp((k - 0.7) / 0.3)
    by = 460 + 260 * land
    bench(c, 960, by, t * 2.6 * (1 - land) + (t * 2.6 if land < 1 else 0) * 0)
    if land > 0: canopy(c, lerp(1250, 800, land), t)
    c.rect(60, 120, 520, 250, fill=DARK, w=6, r=16); c.text(f"{alt} m", 290, 190, 96, fill=Y if alt > 0 else G, sw=0)
    if k >= 1: big_text(c, "WHOOSH... CRUNCH", 960, 360, 96, t - d * 0.72, col=WHITE)
def s1_wake(c, t, d):
    jungle(c, t)
    bench(c, 560, GY - 20, 2.9, girl=False)
    sway = 10 * math.sin(t * 2)
    person(c, 820 + sway, GY, (240, 220, 120), hair=(150, 100, 50), long=True, s=1.0)
    c.rect(1060, 160, 1860, 700, fill=DARK, w=7, r=20); c.text("STATUS", 1460, 220, 48, fill=Y, sw=0)
    items = ["COLLARBONE", "ARM: DEEP CUT", "ONE EYE SHUT", "GLASSES", "1 SANDAL"]
    for i, it in enumerate(items):
        if t > 0.6 + i * d * 0.12:
            y = 300 + i * 85; c.text(it, 1100, y, 48, fill=WHITE, sw=0, anchor="lm"); c.text("X", 1800, y, 48, fill=R, sw=0)
    if t > d * 0.75: big_text(c, "WORST DAY", 820, 420, 96, t - d * 0.75, col=R)
def s1_rule(c, t, d):
    c.rect(150, 160, 1770, 900, fill=(225, 200, 150), w=8, r=20)
    for i in range(10): bush(c, 230 + (i * 173) % 1500, 260 + (i * 97) % 560, 50, LEAF3)
    p = clamp(t / (d * 0.8))
    path = [(300, 260), (520, 360), (700, 330), (900, 470), (1150, 520), (1400, 640), (1650, 700)]
    widths = [8, 8, 16, 16, 30, 30]
    segs = len(path) - 1; done = p * segs
    for i in range(segs):
        if done <= i: break
        f = min(1, done - i); a, b = path[i], path[i + 1]
        c.line([a, (lerp(a[0], b[0], f), lerp(a[1], b[1], f))], fill=B, w=widths[i] + 6)
    if done > 1: tag(c, "CREEK", 430, 230, col=WHITE)
    if done > 3: tag(c, "STREAM", 860, 400, col=WHITE)
    if done > 5: tag(c, "RIVER", 1300, 480, col=WHITE)
    if done >= segs:
        c.rect(1600, 560, 1700, 640, fill=(230, 230, 230), w=6); c.poly([(1590, 560), (1650, 510), (1710, 560)], fill=R, w=6)
        tag(c, "PEOPLE!", 1650, 800, col=R)
    pill(c, "THE RULE: FOLLOW MOVING WATER", t - 0.2, y=100)
    bolto(c, 150, 1000, 1, mouth="grin", look=1)
def s1_wade(c, t, d):
    jungle(c, t, gy=720)
    x = lerp(250, 1250, clamp(t / d)); bob = 6 * math.sin(t * 6)
    person(c, x, 860 + bob, (240, 220, 120), hair=(150, 100, 50), long=True)
    water_block(c, -10, 740, 1930, 1090, t)
    for i in range(3):
        sx = 700 + i * 380; away = clamp((x - sx + 250) / 200)
        rx = sx + 260 * away; c.poly([(rx - 60, 860), (rx, 830), (rx + 60, 860), (rx, 890)], fill=(60, 60, 110), w=4); c.line([(rx + 60, 860), (rx + 140, 850)], fill=(60, 60, 110), w=5)
    day = 1 + int(clamp(t / d) * 7.99)
    pill(c, f"DAY {day}", 0.5, x=200, y=100, col=WHITE)
    c.rect(1580, 60, 1880, 220, fill=(240, 120, 200), w=6, r=20); c.text("CANDY", 1730, 140, 48, fill=WHITE, sw=6)
    if t > d * 0.5: tag(c, "SHUFFLE = NO STINGRAYS", 960, 260, col=Y)
def s1_hut(c, t, d):
    jungle(c, t, gy=760)
    water_block(c, -10, 800, 1930, 1090, t)
    hut(c, 520, 770); gas_can(c, 830, 770)
    pour = d * 0.3 < t < d * 0.55
    person(c, 700, 770, (240, 220, 120), hair=(150, 100, 50), long=True, arms=2 if pour else 0)
    if pour:
        for k in range(5): c.rect(760 - k * 4, 560 + ((t * 300 + k * 30) % 120), 772 - k * 4, 580 + ((t * 300 + k * 30) % 120), fill=(250, 200, 120), w=0)
    pill(c, "DAY 9" if t < d * 0.6 else "DAY 10", 0.5, x=200, y=100, col=WHITE)
    if t > d * 0.6:
        a = clamp((t - d * 0.6) / (d * 0.25)); canoe(c, lerp(2200, 1350, a), 860, 3)
        if a >= 1: big_text(c, "RESCUED!", 1350, 330, 96, t - d * 0.85, col=G)
def s1_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 140, 96, t - 0.1)
    if t > d * 0.12:
        c.rect(200, 250, 860, 520, fill=DARK, w=7, r=20); c.text("ON BOARD: 92", 530, 320, 48, fill=WHITE, sw=0)
        c.text("SURVIVED: 1", 530, 430, 48, fill=Y, sw=0)
    if t > d * 0.4:
        c.rect(1100, 560, 1600, GY, fill=(200, 170, 120), w=7); c.poly([(1060, 560), (1350, 400), (1640, 560)], fill=(120, 150, 80), w=7)
        c.rect(1300, 740, 1400, GY, fill=TRUNK, w=6); c.rect(950, 300, 1750, 380, fill=WHITE, w=6, r=10); c.text("RESEARCH STATION", 1350, 340, 48, fill=INK, sw=0)
        person(c, 960, GY, (90, 150, 110), hair=(150, 100, 50), long=True, glasses=True)
        for i in range(5): bat(c, 900 + 200 * math.sin(t * 1.5 + i * 1.3) + i * 120, 220 + 60 * math.sin(t * 2 + i), t + i, 0.9)
    bolto(c, 300, GY, 1, mouth="o" if t < d * 0.4 else "smile", look=1)

# ---------------- STORY 2: THE ROPE ----------------
def climb_path(u):
    pts = [(700, 860), (820, 700), (760, 560), (880, 420), (930, 290), (960, 230)]
    u = clamp(u) * (len(pts) - 1); i = min(int(u), len(pts) - 2); f = u - i
    return lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)
def s2_summit(c, t, d):
    peak(c, 400, 500, 500, col=(120, 110, 150)); peak(c, 1560, 460, 520, col=(120, 110, 150))
    peak(c, 960, 220, 620, col=(150, 136, 170), snowline=0.6)
    k = clamp(t / (d * 0.75))
    x1, y1 = climb_path(k); x2, y2 = climb_path(max(0, k - 0.08))
    c.line([(x1, y1 - 30), (x2, y2 - 30)], fill=Y, w=4)
    person(c, x2, y2, SIMON, s=0.32, helmet=WHITE); person(c, x1, y1, JOE, s=0.32, helmet=Y, arms=1 if k >= 1 else 0)
    tag(c, "SIULA GRANDE: 6,344 m", 960, 110, col=WHITE)
    pill(c, "WEST FACE: NEVER CLIMBED", t - 0.5, y=200 if False else 980 - 80 - 700 + 0)
    if k >= 1: big_text(c, "TOP!", 1200, 330, 96, t - d * 0.75, col=G)
    bolto(c, 1720, 900, 1, mouth="grin" if k >= 1 else "smile", look=-1)
def s2_break(c, t, d):
    c.rect(-10, 760, 1930, 1090, fill=SNOW, w=6)
    c.poly([(200, 420), (900, 420), (900, 760), (200, 760)], fill=ICE, w=8)
    for i in range(5): c.line([(260 + i * 130, 440), (240 + i * 130, 740)], fill=ICED, w=6)
    fall = d * 0.25
    if t < fall: person(c, lerp(500, 880, t / fall), 420, JOE, helmet=Y, s=0.8)
    else:
        a = clamp((t - fall) / 0.55)
        if a < 1: person(c, 880 + 120 * a, lerp(420, 760, a * a), JOE, helmet=Y, s=0.8)
        else:
            lying(c, 1100, 790, JOE, helmet=Y, hurt=True, s=0.9)
            if int(t * 6) % 2: c.text("!", 980, 650, 96, fill=R, sw=8)
            big_text(c, "CRACK!", 1150, 330, 144, t - fall - 0.55, col=R)
        if t > d * 0.55: tag(c, "RIGHT LEG: BROKEN", 1150, 500, col=WHITE)
    bolto(c, 1720, 860, 1, mouth="o" if t > fall else "smile", look=-1)
SLOPE = [(-10, 300), (1500, 900), (-10, 900)]
def slope_pt(u): return lerp(420, 1400, u), lerp(380, 780, u)
def s2_lower(c, t, d):
    c.poly([(-10, 300), (1930, 1000), (1930, 1090), (-10, 1090)], fill=SNOW, w=8)
    c.ell(330, 360, 110, 40, fill=(200, 210, 230), w=6)
    person(c, 330, 380, SIMON, helmet=WHITE, s=0.6)
    stage = t / (d / 6); u = (int(stage) + ease(stage % 1)) / 6
    jx, jy = slope_pt(u * 0.9)
    c.line([(360, 300), (jx - 60, jy - 20)], fill=Y, w=6)
    lying(c, jx, jy + 20, JOE, helmet=Y, s=0.6, hurt=True)
    snowfall(c, t, 50)
    pill(c, "2 ROPES = 1 ROPE (91 m)", t - 0.3, y=130)
    bolto(c, 1720, 960, 1, mouth="grin", look=-1)
def s2_edge(c, t, d):
    c.poly([(-10, 260), (1150, 600), (1150, 1090), (-10, 1090)], fill=SNOW, w=8)
    c.rect(1150, 600, 1170, 1090, fill=ICED, w=0)
    slide = clamp((t - d * 0.3) / (d * 0.7)) * 120
    sx, sy = 420 + slide, 380 + slide * 0.3
    person(c, sx, sy, SIMON, helmet=WHITE, s=0.6)
    for k in range(6):
        if t > d * 0.3: c.rect(sx - 60 + k * 25, sy + ((t * 200 + k * 50) % 300), sx - 45 + k * 25, sy + 15 + ((t * 200 + k * 50) % 300), fill=WHITE, w=3)
    sw = 40 * math.sin(t * 1.6); jx, jy = 1260 + sw, 840
    c.line([(sx + 30, sy - 80), (1150, 600), (jx, jy - 230)], fill=Y, w=6)
    person(c, jx, jy, JOE, helmet=Y, s=0.8)
    snowfall(c, t, 60, speed=1.4)
    if t > d * 0.5: tag(c, "STUCK IN THE AIR", 1500, 400, col=WHITE)
    if t > d * 0.7: tag(c, "SLIPPING...", 420, 140, col=R)
def s2_cut(c, t, d):
    cut = d * 0.5
    if t < cut:
        c.line([(-10, 560), (1930, 560)], fill=Y, w=36)
    else:
        a = t - cut
        c.line([(-10, 560), (930, 560 + 40 * a)], fill=Y, w=36); c.line([(990, 560 + 300 * a * a), (1930, 560 + 400 * a * a)], fill=Y, w=36)
    kx = lerp(1500, 960, ease(t / cut)) if t < cut else 960
    ky = 440 + (100 * ease((t - cut + 0.3) / 0.3) if t > cut - 0.3 else 0)
    c.poly([(kx - 20, ky - 20), (kx + 240, ky - 20), (kx + 240, ky + 30), (kx - 20, ky + 30)], fill=(90, 50, 40), w=6)
    c.poly([(kx - 20, ky - 10), (kx - 260, ky), (kx - 20, ky + 26)], fill=METAL, w=6)
    if t > cut: big_text(c, "SNIP.", 960, 300, 144, t - cut, col=WHITE)
    if t > d * 0.8: tag(c, "NO IDEA HOW FAR", 960, 820, col=R)
    bolto(c, 1720, 1000, 1, mouth="o", look=-1)
def s2_crevasse(c, t, d):
    c.rect(-10, -10, 1930, 1090, fill=(20, 30, 60), w=0)
    c.poly([(-10, -10), (760, -10), (720, 300), (790, 620), (700, 1090), (-10, 1090)], fill=ICE, w=8)
    c.poly([(1930, -10), (1160, -10), (1200, 260), (1130, 600), (1240, 860), (1930, 860), (1930, -10)], fill=ICE, w=8)
    c.rect(780, 600, 960, 630, fill=SNOW, w=6)
    land = d * 0.2; down = d * 0.5
    if t < land: jy = lerp(-60, 600, (t / land) ** 2); person(c, 880, jy, JOE, helmet=Y, s=0.55)
    elif t < down: person(c, 880, 600, JOE, helmet=Y, s=0.55)
    else:
        a = clamp((t - down) / (d * 0.2)); b = clamp((t - down - d * 0.2) / (d * 0.3))
        jy = lerp(600, 980, a); jx = lerp(880, 1500, b); jy = lerp(jy, 860, b)
        c.line([(880, 600), (880, jy - 140)], fill=Y, w=4) if b == 0 else None
        if b > 0:
            c.poly([(1240, 860), (1930, 520), (1930, 860)], fill=(255, 230, 160), ol=None, w=0)
        person(c, jx, jy, JOE, helmet=Y, s=0.55)
    if land <= t: tag(c, "60+ m DOWN", 960, 120, col=WHITE)
    if t > down + d * 0.2: big_text(c, "SUNLIGHT!", 1500, 380, 96, t - down - d * 0.2, col=Y)
    elif t > down - 1: tag(c, "GO DEEPER?!", 960, 220, col=R)
def s2_crawl(c, t, d):
    c.rect(-10, 760, 1930, 1090, fill=(200, 205, 225), w=6)
    for i in range(9): c.ell((i * 241) % 1900, 820 + (i * 53) % 150, 60, 30, fill=(130, 120, 130), w=5)
    tent(c, 1700, 790, Y)
    person(c, 1820, 790, SIMON, s=0.55, helmet=None); person(c, 1580, 790, RICH, s=0.55)
    k = clamp(t / (d * 0.85)); hop = 10 * abs(math.sin(t * 5))
    lying(c, lerp(150, 1360, k), 800 - hop, JOE, helmet=Y, s=0.7, hurt=True)
    pill(c, f"DAY {1 + int(k * 2.99)}", 0.5, x=200, y=100, col=WHITE)
    c.text(f"{k * 8:.1f} / 8 km", 1560, 100, 48, fill=Y, sw=7)
    if t > d * 0.2: tag(c, "NO FOOD.", 960, 260, col=WHITE)
    if t > d * 0.35: tag(c, "ALMOST NO WATER.", 960, 340, col=WHITE)
    if k >= 1: big_text(c, "JUST IN TIME", 960, 500, 96, t - d * 0.85, col=G)
def s2_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 140, 96, t - 0.1)
    if t > d * 0.15:
        c.rect(150, 260, 800, 380, fill=DARK, w=7, r=20); c.text("6 OPERATIONS", 475, 320, 48, fill=WHITE, sw=0)
    if t > d * 0.25:
        c.rect(400, 420, 640, GY, fill=(140, 130, 160), w=7)
        for i in range(6): c.ell(430 + (i % 2) * 160, 470 + i * 70, 16, 12, fill=Y, w=4)
        y = lerp(GY, 560, clamp((t - d * 0.25) / (d * 0.25)))
        person(c, 680, y, JOE, helmet=Y, s=0.5, arms=1); tag(c, "2 YEARS LATER", 520, 980 - 600 + 0, col=G) if False else tag(c, "2 YEARS LATER", 1080, 460, col=G)
    if t > d * 0.55:
        person(c, 1240, GY, JOE, s=0.8, arms=2); person(c, 1420, GY, SIMON, s=0.8, arms=2)
        tag(c, "\"I'D DO THE SAME\"", 1330, 600, col=Y)
    bolto(c, 1760, GY, 1, mouth="o" if t < d * 0.5 else "grin", look=-1)

# ---------------- STORY 3: THE 33 ----------------
def underground(t, y0=260, sunx=1600):
    c = sky(t, sunx=sunx, suny=300, clouds=False); desert_top(c, t, y0); strata(c, y0); return c
def s3_collapse(c0, t, d):
    c = c0
    hit = d * 0.45; shake = 12 * math.sin(t * 60) if hit < t < hit + 0.8 else 0
    for x, y in [(300, 360), (1500, 450), (600, 560), (1400, 680), (500, 800)]: pass
    path = [(300, 300), (1500, 420), (500, 540), (1400, 660), (600, 780), (1100, 860)]
    c.line([(p[0] + shake, p[1]) for p in path], fill=(50, 36, 34), w=44)
    for i in range(5): miner_tiny(c, 820 + i * 60 + shake, 860 + 10, s=0.3)
    by = lerp(200, 640, clamp((t - hit + 0.4) / 0.4)) if t > hit - 0.4 else 200
    if t > hit - 0.4: c.poly([(1120 + shake, by - 120), (1300 + shake, by - 100), (1320 + shake, by + 40), (1100 + shake, by + 30)], fill=(90, 86, 96), w=7)
    pill(c, "AUG 5, 2010: CHILE", t - 0.3, y=80, col=Y)
    if t > hit: big_text(c, "RUMBLE!", 960, 470 if False else 160, 96, t - hit, col=R) if False else tag(c, "RUMBLE!!", 960, 200, col=R)
    if t > hit + 1: tag(c, "WAY OUT: BLOCKED", 1450, 960, col=WHITE) if False else None
def s3_refuge(c, t, d):
    room(c, 760, 680, 1320, 880, t=t)
    k = clamp(t / (d * 0.5)); depth = int(600 * k)
    c.line([(400, 270), (400, lerp(270, 860, k))], fill=Y, w=10)
    if k > 0: c.arrow(400, lerp(270, 860, k) - 40, 400, lerp(270, 860, k) + 10, Y, 14)
    tag(c, f"{depth}+ m", 560, 560, col=Y)
    if t > d * 0.55:
        for j in range(2):
            y1 = 860 - j * 295; y0 = y1 - 295
            c.poly([(150, y1), (230, y0), (270, y0), (350, y1)], fill=None, ol=METAL, w=6); c.line([(175, y1 - 40), (325, y1 - 40)], fill=METAL, w=5)
        tag(c, "~2 TOWERS", 250, 950 - 640, col=WHITE) if False else None
    if t > d * 0.7:
        c.rect(1400, 560, 1800, 700, fill=DARK, w=6, r=16); c.text("FOOD: 2 DAYS", 1600, 630, 48, fill=R, sw=0)
def s3_ration(c, t, d):
    c.rect(-10, -10, 1930, 1090, fill=(60, 44, 40), w=0)
    c.rect(100, 700, 1820, 760, fill=WOOD, w=7)
    big_text(c, "EVERY 2 DAYS", 960, 130, 96, t - 0.2)
    items = [("2 SPOONS TUNA", 380), ("1 SIP MILK", 760), ("1 BITE CRACKER", 1140), ("1 PIECE PEACH", 1520)]
    for i, (lab, x) in enumerate(items):
        if t < 0.6 + i * d * 0.13: continue
        if i == 0:
            c.rect(x - 70, 620, x + 70, 700, fill=METAL, w=6, r=6); c.rect(x - 70, 640, x + 70, 670, fill=B, w=0)
            for k in range(2): c.ell(x - 40 + k * 80, 580, 40, 16, fill=GREY, w=5); c.ell(x - 40 + k * 80, 576, 22, 8, fill=(230, 170, 150), w=0)
        elif i == 1: c.rect(x - 40, 590, x + 40, 700, fill=WHITE, w=6); c.rect(x - 40, 680, x + 40, 700, fill=(250, 250, 230), w=0)
        elif i == 2: c.rect(x - 50, 650, x + 50, 700, fill=(230, 190, 110), w=6); [c.rect(x - 30 + k * 26, 668, x - 24 + k * 26, 674, fill=WOOD, w=0) for k in range(3)]
        else: c.ell(x, 680, 40, 20, fill=(255, 170, 80), w=6)
        c.text(lab, x, 520 - (i % 2) * 120, 48, fill=WHITE, sw=7)
    if t > d * 0.75: tag(c, "THAT'S DINNER.", 960, 860, col=Y)
    bolto(c, 1780, 1000, 1, mouth="o", look=-1) if False else None
def s3_drills(c, t, d):
    room(c, 820, 700, 1100, 860, n=11, t=t)
    for i, (x, endx) in enumerate([(500, 650), (1450, 1260), (950, 930)]):
        rig(c, x, 260)
        k = clamp((t - i * d * 0.2) / (d * 0.35))
        ex = lerp(x, endx, k); ey = lerp(260, 860 if i < 2 else 660, k)
        if i == 2: ey = lerp(260, 640, k)
        c.line([(x, 260), (ex, ey)], fill=GREY, w=10)
        if i < 2 and k >= 1: c.text("MISS", ex, ey + 50 if False else ey - 60, 48, fill=R, sw=7)
    day = 1 + int(clamp(t / d) * 15.99)
    pill(c, f"DAY {day}", 0.5, x=1760, y=80, col=WHITE)
    tag(c, "ALIVE?", 960, 560, col=Y) if t > d * 0.6 else None
def s3_note(c, t, d):
    c.rect(-10, -10, 1930, 1090, fill=(60, 44, 40), w=0)
    c.rect(-10, -10, 1930, 300, fill=EARTH2, w=6)
    br = d * 0.2
    dy = lerp(-200, 520, clamp(t / br))
    up = clamp((t - d * 0.55) / (d * 0.15))
    dy -= 800 * up
    if dy > 0: c.rect(930, -10, 990, dy, fill=GREY, w=6)
    c.poly([(930, dy), (990, dy), (960, dy + 60)], fill=METAL, w=6)
    if t > br and t < d * 0.55: c.rect(890, dy - 160, 1030, dy - 60, fill=WHITE, w=5)
    for i, x in enumerate((560, 720, 1200, 1360)):
        cheer = t > br
        person(c, x, GY, (230, 120, 40), helmet=Y, s=0.7, arms=1 if cheer and int(t * 4 + i) % 2 else 0)
    if t > br: tag(c, "BANG! BANG!", 960, 780, col=Y) if t < d * 0.45 else None
    if t > d * 0.7:
        c.rect(360, 160, 1560, 560, fill=(250, 248, 235), w=8, r=10)
        c.text("ESTAMOS BIEN EN", 960, 260, 48, fill=R, sw=0); c.text("EL REFUGIO", 960, 340, 48, fill=R, sw=0); c.text("LOS 33", 960, 440, 96, fill=R, sw=0)
        for i in range(24):
            rr = random.Random(i); x = rr.uniform(0, 1920); y = (rr.uniform(0, 600) + t * 300) % 1080
            c.rect(x, y, x + 18, y + 18, fill=[Y, R, B, G][i % 4], w=0)
def s3_tubes(c, t, d):
    room(c, 760, 700, 1320, 880, t=t)
    c.rect(900, 260, 930, 700, fill=(40, 30, 30), w=4)
    for k in range(3):
        p = ((t / 2.2) + k / 3) % 1; y = lerp(240, 680, p)
        c.rect(898, y - 60, 932, y, fill=[Y, B, WHITE][k], w=4, r=10)
    for i, (lab, x) in enumerate([("FOOD", 380), ("WATER", 380), ("LETTERS", 380)]):
        if t > 0.5 + i * 1.2: tag(c, lab, x, 400 + i * 90, col=[Y, B, WHITE][i])
    k = clamp(t / d); c.rect(1150, 260, 1230, lerp(270, 640, k), fill=(30, 22, 22), w=5)
    rig(c, 1190, 260)
    tag(c, "BIG HOLE: WEEKS...", 1460, 440, col=WHITE)
def s3_phoenix(c, t, d):
    c.rect(930, 260, 1050, 900, fill=(30, 22, 22), w=6)
    cy = 520 - 200 * math.sin(t * 1.3)
    capsule(c, 990, cy)
    n = min(33, 1 + int(clamp(t / (d * 0.9)) * 32.99))
    c.rect(1300, 480, 1820, 640, fill=DARK, w=7, r=20); c.text(f"OUT: {n}/33", 1560, 560, 48, fill=G if n == 33 else WHITE, sw=0)
    for i in range(min(n, 10)): person(c, 1150 + i * 70, 260, (230, 120, 40), helmet=Y, s=0.35, arms=1 if int(t * 4 + i) % 2 else 0)
    for i in range(6): person(c, 150 + i * 110, 260, [(120, 160, 210), (210, 120, 160), (230, 230, 230)][i % 3], s=0.4, arms=2 if int(t * 3 + i) % 2 else 0)
    pill(c, "OCT 12-13, 2010", t - 0.3, x=960, y=70)
    c.text("PHOENIX", 910, cy, 48, fill=WHITE, sw=7, anchor="rm")
    if n == 33: big_text(c, "ALL 33!", 1560, 760, 96, t - d * 0.9, col=G)
def s3_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 140, 96, t - 0.1)
    if t > d * 0.12:
        c.rect(160, 260, 760, 640, fill=WHITE, w=8, r=12); c.rect(160, 260, 760, 360, fill=R, w=8, r=12)
        c.text("DAYS", 460, 310, 48, fill=WHITE, sw=0); c.text("69", 460, 510, 144, fill=INK, sw=0)
    if t > d * 0.4:
        c.rect(960, 300, 1800, 560, fill=DARK, w=7, r=20)
        c.text("17 DAYS ON", 1380, 370, 48, fill=WHITE, sw=0); c.text("2 DAYS OF FOOD", 1380, 450, 48, fill=Y, sw=0)
    if t > d * 0.75:
        c.rect(1240, 640, 1360, 860, fill=Y, w=6, r=16); c.text("0", 1300, 750, 48, fill=R, sw=0)
        bolto(c, 1500, GY, 1, mouth="o", look=-1)
    else: bolto(c, 1500, GY, 1, mouth="smile", look=-1)

# ---------------- intro / outro ----------------
def intro(t, d):
    c = C(BG6); stars(c, t); sun(c, 960, 1000, 260)
    big_text(c, "3 PEOPLE WHO", 960, 80, 96, t, col=WHITE)
    big_text(c, "SHOULD NOT HAVE", 960, 190, 96, t - 0.3, col=WHITE)
    big_text(c, "SURVIVED", 960, 310, 144, t - 0.6)
    bolto(c, 960, 990 + (-6 if int(t * 4) % 2 else 0), 2, mouth="grin", wink=2.2 < t < 3.0)
    if t > 1.5: plane(c, 350, 600, 0.6)
    if t > 2.2: peak(c, 1500, 520, 220, base=760); person(c, 1460, 700, JOE, s=0.3, helmet=Y)
    if t > 2.9: miner_tiny(c, 380, 900, s=0.7); miner_tiny(c, 1560, 900, s=0.7)
    caption(c, CAPS[0], d, t); return c.out()
def outro(t, d):
    c = C(BG6); c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t)
    big_text(c, "WHICH WAS CRAZIEST?", 960, 140, 96, t, col=WHITE)
    for i, s_ in enumerate(["1 THE FALL", "2 THE ROPE", "3 THE 33"]):
        if t > 0.6 + i * 0.5: c.rect(1080, 280 + i * 130, 1800, 380 + i * 130, fill=[B, R, Y][i], w=7, r=20); c.text(s_, 1440, 330 + i * 130, 48, fill=INK if i == 2 else WHITE, sw=0)
    bolto(c, 560, 940, 2, mouth="grin", wink=3.0 < t < 3.8)
    if t > 3:
        pp = 1 + 0.05 * math.sin(t * 7); c.rect(1440 - 300 * pp, 760 - 60 * pp, 1440 + 300 * pp, 760 + 60 * pp, fill=R, w=8, r=60); c.text("SUBSCRIBE", 1440, 762, 48, sw=0)
    caption(c, CAPS[-1], d, t); return c.out()

# ---------------- script ----------------
INTRO_V = "Three true stories. Three times people should not have survived. A plane, a mountain, and a hole in the ground. Every story has a twist, and a wait-what fact at the end. I'm Bolto, and none of this is made up. Seriously. Let's go."
STORIES = [
 (story_card(1, "THE FALL", "PERU, 1971", ic_plane), "Story one. The girl who fell from the sky. Peru, nineteen seventy-one. If you're scared of flying, maybe hold my hand for this one.", [
  (s1_flight, "sky", "Christmas Eve, nineteen seventy-one, Peru. Seventeen-year-old Juliane Koepcke and her mom get on a flight from Lima to the city of Pucallpa. They're heading home to the middle of the Amazon rainforest, where her parents run a jungle research station. Short flight. Easy. What could go wrong?"),
  (s1_storm, "plain", "Everything. Partway there, the plane flies straight into a monster thunderstorm. Lightning hits it. And the plane breaks apart in midair. Juliane is still buckled into her row of seats. Except now, that row of seats is not inside a plane anymore."),
  (s1_fall, "plain", "She falls about three thousand meters. That's ten thousand feet. Spinning, strapped to a bench, toward a sea of trees. Bolto would like to point out that this is where most stories end. Not this one. Experts think the thick jungle trees helped cushion her fall."),
  (s1_wake, "plain", "She wakes up under the seats, alone on the jungle floor. Broken collarbone, a deep cut on her arm, one eye swollen shut. Her glasses are gone. One sandal is gone. She's very nearsighted, in the middle of the Amazon, with one shoe. Bad day? Yeah... no. Worst day."),
  (s1_rule, "dark", "But Juliane grew up in this jungle, and her parents taught her one rule. If you're lost, find moving water and follow it. Creeks lead to streams, streams lead to rivers, and rivers lead to people. So she finds a tiny creek, grabs a little bag of candy, and starts walking."),
  (s1_wade, "plain", "Day after day, she wades downstream. She shuffles her feet in the water, so the stingrays on the riverbed get out of her way. That little bag of candy is all the food she has, plus river water. Bolto complains when he skips one snack. Bolto is rethinking his whole life."),
  (s1_hut, "plain", "On day nine, she finds an empty shelter by the river, with a can of gasoline. Her arm wound is full of maggots. So she does what she once saw her dad do for a family pet: she pours gasoline on it. The next morning, forest workers walk in, and soon she's flown to a hospital."),
  (s1_wait, "dark", "Wait, what? Of ninety-two people on that plane, Juliane was the only survivor. Her mom didn't make it. But Juliane went back. She became a biologist, studied bats, and later took over the same jungle research station she was flying home to. The jungle almost took her, so she spent her life protecting it."),
 ]),
 (story_card(2, "THE ROPE", "PERU, 1985", ic_mtn), "Story two. The cut rope. Peru again, nineteen eighty-five, about six kilometers up in the sky. Grab a jacket. It's cold up there.", [
  (s2_summit, "plain", "Nineteen eighty-five, back in Peru, but way up in the Andes mountains. Two young British climbers, Joe Simpson and Simon Yates, try the west face of a mountain called Siula Grande, six thousand three hundred forty-four meters high. Nobody has ever climbed that face. And they do it. They reach the top!"),
  (s2_break, "plain", "Then comes the part everyone forgets: getting down. On the way down, Joe falls off an ice cliff and lands badly. His right leg breaks, and the bone gets crushed up into his knee. High on a mountain, with a broken leg, far from any help. That's usually game over."),
  (s2_lower, "plain", "But Simon has a crazy plan. He ties two ropes together into one long rope, ninety-one meters, sits in a seat dug into the snow, and lowers Joe down the mountain. Bit by bit. In a storm. In the freezing cold. Over and over. And somehow, it's actually working."),
  (s2_edge, "dark", "Until it isn't. In the dark and the storm, Simon can't see a thing, and he lowers Joe right over the edge of a cliff. Now Joe is hanging in the air with a broken leg, and he can't climb back up. And up top, Simon's snow seat is crumbling. He's slowly being dragged toward the edge too."),
  (s2_cut, "dark", "Simon has two choices. Hold on, and they probably both fall. Or let go. He pulls out his pocket knife... and cuts the rope. He has no idea how far Joe will fall. Bolto has never made a choice harder than pizza or burger. Bolto respects Simon very much right now."),
  (s2_crevasse, "dark", "Joe falls more than sixty meters, straight into a deep crack in the glacier, and lands on a tiny ice ledge. Alive. Climbing up is impossible. So Joe does the craziest thing in this whole video. He lowers himself deeper, into the dark. And down there, he finds a snow slope leading back up to sunlight."),
  (s2_crawl, "plain", "Now the real challenge. Three days, no food, almost no water, crawling and hopping eight kilometers across the glacier and the rocks, on one good leg. Simon thinks Joe is dead. Joe drags himself into base camp just a few hours before Simon and their friend Richard were going to pack up and leave."),
  (s2_wait, "dark", "Wait, what? Doctors said Joe would never climb again. He needed six operations on his leg, and two years later, he was climbing mountains again. And Simon, the guy who cut the rope? Joe has always defended him, and said he would have done the exact same thing. Joe even wrote a whole book about it, called Touching the Void."),
 ]),
 (story_card(3, "THE 33", "CHILE, 2010", ic_mine), "Story three. The thirty-three. Chile, twenty ten. And this time, the danger isn't up in the sky. It's way, way down, under your feet.", [
  (s3_collapse, "under", "August fifth, twenty ten. The San José mine, in the Atacama desert in Chile. Thirty-three miners are working deep inside a mountain, in tunnels that spiral down for kilometers. Then the mountain makes a terrible noise, and a giant block of rock collapses, sealing the way out."),
  (s3_refuge, "under", "The men get to a small emergency shelter, more than six hundred meters underground. Six hundred meters! You could stack almost two Eiffel Towers in that gap. They have some water, and an emergency food supply that's supposed to last about two days. For thirty-three people."),
  (s3_ration, "none", "So the men make a plan, and stick to it. Every other day, each man gets two spoonfuls of tuna, a sip of milk, a bite of cracker, and a tiny piece of peach. That's it. That's dinner. Bolto eats more than that just while deciding what to eat."),
  (s3_drills, "under", "Up on the surface, nobody knows if anyone is still alive. Rescuers drill narrow holes, hundreds of meters deep, trying to hit the shelter. Day after day, the drills miss. And down below, thirty-three men wait in the dark, hoping one of those drills gets lucky."),
  (s3_note, "none", "Day seventeen. A drill breaks through, right into their tunnel. The miners go wild. They bang on the drill, and tie a note to it. When it's pulled up, the note says: we are fine in the shelter, the thirty-three. The whole country goes crazy with joy."),
  (s3_tubes, "under", "That tiny hole becomes their lifeline. Rescuers send down food, water, medicine, and letters from their families, packed into long skinny tubes. Meanwhile, a much bigger rescue hole is being drilled. It takes weeks. Bolto would like to remind you these guys are still underground. For weeks."),
  (s3_phoenix, "under", "October twelfth. A narrow rescue capsule called the Phoenix, about four meters tall, goes down the hole and pulls the miners up, one at a time. Florencio Ávalos comes up first. The shift boss, Luis Urzúa, comes up last. All thirty-three, rescued in about twenty-two and a half hours."),
  (s3_wait, "dark", "Wait, what? They spent sixty-nine days underground. And those first seventeen days, before anyone found them? They survived on food meant for about two days, and they still had some left when the drill broke through. Bolto cannot make a bag of chips last seventeen minutes."),
 ]),
]
OUTRO_V = "So, which one was the craziest? The fall, the rope, or the thirty-three? Tell me in the comments. And if you know a crazy true story, drop it below, and Bolto might tell it next. Subscribe for more true stories that sound fake."

def bg_wrap(draw, kind):
    if kind == "under":
        def f(t, d):
            c = underground(t); draw(c, t, d); caption(c, CAPS[f._i], d, t); return c.out()
        return f
    if kind == "none":
        def f(t, d):
            c = C(BG6); draw(c, t, d); caption(c, CAPS[f._i], d, t); return c.out()
        return f
    return beat(draw, kind)

VOICE, SCENES = [INTRO_V], [intro]
STORY_START = []
for card, card_v, beats in STORIES:
    STORY_START.append(len(SCENES)); SCENES.append(card); VOICE.append(card_v)
    for draw, kind, v in beats: SCENES.append(bg_wrap(draw, kind)); VOICE.append(v)
VOICE.append(OUTRO_V); SCENES.append(outro)

NUMS = {"nineteen seventy-one": "1971", "Seventeen-year-old": "17-year-old", "three thousand meters": "3,000 meters", "ten thousand feet": "10,000 feet",
        "ninety-two": "92", "Nineteen eighty-five": "1985", "six thousand three hundred forty-four": "6,344", "ninety-one meters": "91 meters",
        "sixty meters": "60 meters", "Three days": "3 days", "eight kilometers": "8 kilometers", "six operations": "6 operations", "two years": "2 years",
        "August fifth, twenty ten": "August 5, 2010", "Thirty-three": "33", "thirty-three": "33", "six hundred meters": "600 meters", "Six hundred meters": "600 meters",
        "two Eiffel": "2 Eiffel", "two days": "2 days", "two spoonfuls": "2 spoonfuls", "Day seventeen": "Day 17", "October twelfth": "October 12",
        "four meters": "4 meters", "twenty-two and a half hours": "22.5 hours", "sixty-nine days": "69 days", "seventeen days": "17 days",
        "seventeen minutes": "17 minutes", "Three true": "3 true", "Three times": "3 times", "Story one": "Story 1", "Story two": "Story 2", "Story three": "Story 3",
        "day nine": "day 9", "nineteen eighty-five": "1985", "six kilometers": "6 kilometers", "Chile, twenty ten": "Chile, 2010"}
CAPS = []
for v in VOICE:
    for a, b in NUMS.items(): v = v.replace(a, b)
    CAPS.append(v)
CAP = CAPS
for idx, fn in enumerate(SCENES): fn._i = idx
KEY = {"lightning", "3,000", "meters.", "alone", "moving", "water", "rivers", "people.", "candy,", "stingrays", "gasoline", "only", "survivor.", "bats,",
       "6,344", "top!", "leg", "rope,", "cliff.", "cuts", "rope.", "deeper,", "sunlight.", "3", "8", "6", "2", "never",
       "33", "600", "tuna,", "milk,", "cracker,", "peach.", "17.", "note", "phoenix,", "69", "17", "survived", "fall,", "comments,", "subscribe", "wait,", "what?"}
STILLS = None

def sfx(put, S, durs, L):
    def s(k, j): return S[STORY_START[k] + j]
    def d(k, j): return durs[STORY_START[k] + j]
    for k in range(3):
        put(L.title_jingle(), s(k, 0) + 0.25, 1.0); put(L.coin(), s(k, 0) + 0.75, 0.6); put(L.chime(), s(k, 8) + 0.1, 0.6)
    # story 1
    put(L.wind(d(0, 1)), s(0, 1), 0.6)
    for j in range(int(d(0, 1) / 1.5)): put(L.chirp(), s(0, 1) + j * 1.5 + 0.3, 0.6)
    hit = s(0, 2) + d(0, 2) * 0.42
    put(L.rumble(2.0), s(0, 2) + 0.2, 0.6); put(L.boom(), hit, 1.0); put(L.crack(), hit + 0.05, 1.0); put(L.whoosh(1.2), hit + 0.2, 0.8); put(L.rumble(3.0), hit, 0.7)
    put(L.wind(d(0, 3)), s(0, 3), 1.2)
    for j in range(int(d(0, 3) / 0.9)): put(L.whoosh(0.8), s(0, 3) + j * 0.9, 0.4)
    land = s(0, 3) + d(0, 3) * 0.72; put(L.crack(), land, 1.0); put(L.thump(), land + 0.1, 1.0); put(L.crack(), land + 0.25, 0.7)
    for j in range(5): put(L.thump() * 0.4, s(0, 4) + 0.6 + j * d(0, 4) * 0.12, 0.6)
    for j in range(int(d(0, 4) / 1.3)): put(L.chirp(), s(0, 4) + j * 1.3 + 0.5, 0.5)
    put(L.rise(2), s(0, 5) + 0.3, 0.6); put(L.coin(), s(0, 5) + d(0, 5) * 0.8, 0.6); put(L.gush(d(0, 5) * 0.6), s(0, 5) + 0.5, 0.15)
    for j in range(int(d(0, 6) / 1.0)): put(L.lap(), s(0, 6) + j * 1.0, 0.8); put(L.splash() * 0.3, s(0, 6) + j * 1.0 + 0.4, 0.4)
    for j in range(int(d(0, 7) / 1.1)): put(L.lap(), s(0, 7) + j * 1.1, 0.6)
    put(L.gush(d(0, 7) * 0.25), s(0, 7) + d(0, 7) * 0.3, 0.3); put(L.powerup(), s(0, 7) + d(0, 7) * 0.85, 0.7)
    for j in range(6): put(L.squeak(), s(0, 8) + d(0, 8) * 0.4 + j * 0.5, 0.7)
    # story 2
    put(L.wind(d(1, 1)), s(1, 1), 0.9)
    for j in range(8): put(L.crack() * 0.3, s(1, 1) + 0.3 + j * d(1, 1) * 0.09, 0.4)
    put(L.powerup(), s(1, 1) + d(1, 1) * 0.75, 0.8)
    f2 = s(1, 2) + d(1, 2) * 0.25; put(L.whoosh(0.5), f2, 0.8); put(L.thump(), f2 + 0.55, 1.0); put(L.crack(), f2 + 0.56, 1.0)
    put(L.wind(d(1, 3)), s(1, 3), 1.3)
    for j in range(6): put(L.zip_(0.5), s(1, 3) + (j + 0.5) * d(1, 3) / 6, 0.6)
    put(L.wind(d(1, 4)), s(1, 4), 1.6)
    for j in range(int(d(1, 4) * 0.7 / 0.6)): put(L.crack() * 0.3, s(1, 4) + d(1, 4) * 0.3 + j * 0.6, 0.5)
    put(L.wind(d(1, 5)), s(1, 5), 0.8); put(L.squeak(), s(1, 5) + d(1, 5) * 0.45, 0.8); put(L.crack(), s(1, 5) + d(1, 5) * 0.5, 1.0); put(L.whoosh(1.0), s(1, 5) + d(1, 5) * 0.5 + 0.1, 0.8)
    put(L.whoosh(1.0), s(1, 6) + 0.1, 0.9); put(L.thump(), s(1, 6) + d(1, 6) * 0.2, 1.0); put(L.zip_(1.2), s(1, 6) + d(1, 6) * 0.5, 0.7); put(L.chime(), s(1, 6) + d(1, 6) * 0.7, 0.7)
    for j in range(int(d(1, 7) * 0.85 / 0.63)): put(L.thump() * 0.35, s(1, 7) + j * 0.63, 0.6)
    put(L.wind(d(1, 7)), s(1, 7), 0.6); put(L.powerup(), s(1, 7) + d(1, 7) * 0.85, 0.7)
    put(L.rise(1.5), s(1, 8) + d(1, 8) * 0.25, 0.7); put(L.coin(), s(1, 8) + d(1, 8) * 0.55, 0.6)
    # story 3
    hit3 = s(2, 1) + d(2, 1) * 0.45; put(L.rumble(2.5), hit3 - 0.5, 1.2); put(L.boom(), hit3, 1.0); put(L.crack(), hit3 + 0.1, 0.8)
    for j in range(8): put(L.crack() * 0.3, hit3 + 0.3 + j * 0.2, 0.5)
    put(L.zip_(d(2, 2) * 0.5), s(2, 2) + 0.1, 0.4)
    for j in range(4): put(L.coin() * 0.6, s(2, 3) + 0.6 + j * d(2, 3) * 0.13, 0.5); put(L.pop(), s(2, 3) + 0.62 + j * d(2, 3) * 0.13, 0.6)
    for k in range(3): put(L.rumble(d(2, 4) * 0.35), s(2, 4) + k * d(2, 4) * 0.2, 0.4)
    for j in range(2): put(L.thump(), s(2, 4) + d(2, 4) * 0.55 + j * 0.3, 0.6)
    br = s(2, 5) + d(2, 5) * 0.2; put(L.rumble(1.2), s(2, 5), 0.6); put(L.crack(), br, 1.0)
    for j in range(6): put(L.thump(), br + 0.6 + j * 0.35, 0.8)
    put(L.powerup(), s(2, 5) + d(2, 5) * 0.7, 0.8); put(L.chime(), s(2, 5) + d(2, 5) * 0.72, 0.8)
    for j in range(int(d(2, 6) / 0.73)): put(L.zip_(0.5), s(2, 6) + j * 0.73, 0.4)
    put(L.rumble(d(2, 6)), s(2, 6), 0.3)
    for j in range(33): put(L.coin() * 0.5, s(2, 7) + 0.1 + j * d(2, 7) * 0.9 / 33, 0.4)
    put(L.powerup(), s(2, 7) + d(2, 7) * 0.9, 0.9)
    put(L.ding(), s(2, 8) + d(2, 8) * 0.12, 0.6); put(L.ding(1760), s(2, 8) + d(2, 8) * 0.4, 0.6); put(L.seq([392, 330, 262], 0.15, 0.2), s(2, 8) + d(2, 8) * 0.75, 0.8)
    # intro / outro
    put(L.whoosh(0.6), 1.5, 0.6); put(L.jump(), 2.2, 0.6); put(L.thump(), 2.9, 0.6)
    for i in range(3): put(L.pop(), S[-2] + 0.6 + i * 0.5, 0.8)
