"""Long video 01: Bolto Tries to Break the Laws of Physics (widescreen game format).
10 levels. Each level: LEVEL card -> the plan -> the fail (lose a life) -> why it happened -> where you see it in real life.
"""
import math, random
from pxw import C, W, S, INK, SKY, WATERBG, ground, cloud, water_block, sun, stars, ease, back, lerp, clamp, caption, BG6
from scenes_wide import bolto, sky, big_text

WIDE = True
OUT = "bolto_long_01_break_physics"
GY = 880
Y, R, G, B, WHITE, DARK = (255, 214, 64), (230, 60, 60), (70, 200, 90), (90, 150, 240), (250, 250, 250), (24, 18, 40)
WOOD, METAL, METALD, WATERC = (170, 110, 60), (190, 190, 205), (120, 120, 140), (85, 85, 160)

# ---------------- HUD + transitions ----------------
def heart(c, x, y, s=1.0, col=R):
    pts = [(0, -6), (6, -12), (12, -12), (16, -6), (16, 0), (0, 16), (-16, 0), (-16, -6), (-12, -12), (-6, -12)]
    c.poly([(x + px_ * 2.2 * s, y + py * 2.2 * s) for px_, py in pts], fill=col, w=5)
def hud(c, t, lives, level, lose_at=None):
    shown = lives
    if lose_at is not None and t >= lose_at: shown = lives - 1
    blink = lose_at is not None and lose_at <= t < lose_at + 1.0 and int(t * 8) % 2
    heart(c, 70, 70, 1.0, col=(120, 40, 50) if blink else R)
    c.text(f"x{shown}", 170, 72, 48, fill=WHITE, sw=7, anchor="lm")
    if level: c.text(f"LEVEL {level}/10", 1880, 72, 40, fill=Y, sw=6, anchor="rm")
    if lose_at is not None and lose_at <= t < lose_at + 1.2:
        p = (t - lose_at) / 1.2; c.text("-1", 230, 140 - 60 * p, 48, fill=R, sw=7, anchor="lm")
def label(c, txt, t, y=200, col=Y, fg=INK):
    p = back(t / 0.3)
    if p <= 0: return
    w_ = 46 * len(txt) + 90
    c.rect(960 - w_ / 2 * p, y - 55, 960 + w_ / 2 * p, y + 55, fill=col, w=7, r=26)
    if p > 0.7: c.text(txt, 960, y, 48, fill=fg, sw=0)
WIPE = [(x, y, random.Random(x * 31 + y).random()) for x in range(0, 1920, 120) for y in range(0, 1080, 120)]
def wipe_in(c, t, dur=0.45):
    if t >= dur: return
    for x, y, r in WIPE:
        if r > t / dur: c.rect(x, y, x + 120, y + 120, fill=DARK, w=0)

def level_card(n, title, lives):
    def f(t, d):
        c = C(BG6); stars(c, t * 2)
        c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t * 2)
        for i in range(12):
            x = (i * 173 + t * 400) % 2100 - 100; c.rect(x, 860, x + 60, 870, fill=(70, 60, 110), w=0)
        big_text(c, f"LEVEL {n}", 960, 300, 140, t - 0.2)
        big_text(c, title, 960, 470, 80, t - 0.5, col=WHITE)
        bolto(c, 880, 860, 1, mouth="grin" if n < 10 else "o")
        heart(c, 1040, 760, 1.2); c.text(f"x{lives}", 1110, 762, 56, fill=WHITE, sw=7, anchor="lm")
        wipe_in(c, t)
        caption(c, CAPS[f.__idx], d, t); return c.out()
    return f

# ---------------- reusable bits ----------------
def box(c, x, y, w, h, col=WOOD, lab=None, sz=40):
    c.rect(x, y, x + w, y + h, fill=col, w=6, r=4)
    c.line([(x + 8, y + h * 0.5), (x + w - 8, y + h * 0.5)], fill=tuple(max(0, v - 40) for v in col), w=4)
    if lab: c.text(lab, x + w / 2, y + h / 2, sz, sw=5)
def ball(c, x, y, r, col): c.ell(x, y, r, r, fill=col, w=6); c.ell(x - r * 0.35, y - r * 0.35, r * 0.25, r * 0.25, fill=(255, 255, 255), w=0)
def arrow(c, x0, y0, x1, y1, col=Y, w=14): c.arrow(x0, y0, x1, y1, col, w)
def car(c, x, y, col=R, s=1.0, flip=False):
    k = -1 if flip else 1
    c.rect(x - 170 * s, y - 110 * s, x + 170 * s, y - 30 * s, fill=col, w=6, r=16)
    c.rect(x - 90 * s * k if not flip else x - 60 * s, y - 165 * s, x + 60 * s if not flip else x + 90 * s, y - 105 * s, fill=(200, 230, 255), w=6, r=10)
    c.ell(x - 110 * s, y - 28 * s, 30 * s, 30 * s, fill=INK, w=0); c.ell(x + 110 * s, y - 28 * s, 30 * s, 30 * s, fill=INK, w=0)
def truck(c, x, y, col=B):
    c.rect(x - 300, y - 260, x + 120, y - 40, fill=col, w=7, r=8); c.rect(x + 120, y - 180, x + 280, y - 40, fill=(220, 220, 230), w=7, r=10)
    c.rect(x + 170, y - 160, x + 260, y - 100, fill=(200, 230, 255), w=5)
    for wx in (-220, -60, 200): c.ell(x + wx, y - 30, 40, 40, fill=INK, w=0)
def ex_one(lab, draw, j, n, lives, level):
    def f(t, d):
        c = sky(t); ground(c, GY); draw(c, t, d)
        label(c, f"IN REAL LIFE {j}/{n}: {lab}", t, y=200)
        hud(c, t, lives, level); caption(c, CAPS[f.__idx], d, t); return c.out()
    return f
def scene(draw, lives, level, lose_at=None, bg="sky"):
    def f(t, d):
        if bg == "sky": c = sky(t); ground(c, GY)
        else: c = C(BG6); stars(c, t)
        la = None if lose_at is None else lose_at * d
        draw(c, t, d)
        hud(c, t, lives, level, la); caption(c, CAPS[f.__idx], d, t); return c.out()
    return f

# ---------------- level 1: inertia ----------------
def l1_plan(c, t, d):
    x = lerp(300, 900, clamp(t / d))
    c.rect(x - 100, GY - 40, x + 100, GY - 24, fill=R, w=5, r=6); c.ell(x - 70, GY - 14, 14, 14, fill=INK, w=0); c.ell(x + 70, GY - 14, 14, 14, fill=INK, w=0)
    bolto(c, x, GY - 40, 1, mouth="grin"); label(c, "PLAN: STOP INSTANTLY", t - 0.5)
    for k in range(4): c.line([(x - 160 - k * 50, GY - 200 + k * 40), (x - 260 - k * 50, GY - 200 + k * 40)], fill=WHITE, w=6)
def l1_fail(c, t, d):
    rx = 900; hit = 1.0
    c.poly([(rx - 30, GY), (rx, GY - 50), (rx + 40, GY - 40), (rx + 60, GY)], fill=(130, 120, 120), w=6)
    if t < hit:
        x = lerp(300, rx - 60, t / hit)
        c.rect(x - 100, GY - 40, x + 100, GY - 24, fill=R, w=5, r=6); bolto(c, x, GY - 40, 1, mouth="grin")
    else:
        c.rect(rx - 160, GY - 40, rx + 40, GY - 24, fill=R, w=5, r=6)
        a = t - hit; fx = rx - 60 + 600 * min(a, 1.2); fy = GY - 40 - 300 * a + 250 * a * a
        if a > 1.2: fx, fy = rx + 660, GY
        bolto(c, fx, min(GY, fy), 1, mouth="o", rot=-min(90, a * 110) if a < 1.2 else -90)
        if a > 1.2: big_text(c, "OUCH!", rx + 660, GY - 300, 64, a - 1.2, col=R)
def l1_why(c, t, d):
    x = 200 + (t * 260) % 1600; ball(c, x, GY - 60, 60, B); c.text("KEEPS MOVING", 960, 330, 44, fill=B, sw=6)
    box(c, 1500, GY - 160, 160, 160, lab="STAYS", sz=32)
    label(c, "INERTIA", t - 0.3)
    bolto(c, 300, GY, 1, mouth="smile", look=1)
def ex_bus(c, t, d):
    brake = t > d * 0.35; lean = ease((t - d * 0.35) / 0.4) * 20 if brake else 0
    c.rect(400, 420, 1500, 820, fill=Y, w=8, r=30); [c.rect(460 + i * 230, 480, 640 + i * 230, 620, fill=(200, 230, 255), w=6) for i in range(4)]
    bolto(c, 900 + lean * 4, 800, 1, mouth="o" if brake else "smile", rot=-lean)
    c.ell(620, 830, 50, 50, fill=INK, w=0); c.ell(1280, 830, 50, 50, fill=INK, w=0)
    if brake: c.text("BRAKES!", 960, 330, 56, fill=R, sw=7)
def ex_belt(c, t, d):
    c.rect(600, 400, 1320, 860, fill=(80, 80, 100), w=8, r=40); bolto(c, 960, 860, 1, mouth="grin")
    p = ease(t / 1.0); c.line([(860, 560), (lerp(860, 1060, p), lerp(560, 760, p))], fill=(40, 40, 50), w=26)
    if p >= 1: c.text("CLICK", 1200, 520, 48, fill=G, sw=6)
def ex_cloth(c, t, d):
    c.rect(500, 640, 1420, 680, fill=WOOD, w=6); c.rect(560, 680, 600, GY, fill=WOOD, w=5); c.rect(1320, 680, 1360, GY, fill=WOOD, w=5)
    pull = ease((t - 1.0) / 0.3) * 1400
    c.rect(480 + pull, 620, 1440 + pull, 640, fill=R, w=5)
    for px_ in (700, 960, 1220): c.ell(px_, 610, 70, 16, fill=WHITE, w=6); c.rect(px_ - 25, 560, px_ + 25, 600, fill=(200, 230, 255), w=5)
    bolto(c, 300, GY, 1, mouth="grin" if t > 1.5 else "o")

# ---------------- level 2: F = ma ----------------
def l2_plan(c, t, d):
    box(c, 600, GY - 90, 90, 90); box(c, 1050, GY - 400, 400, 400, lab="HUGE", sz=56)
    bolto(c, 400, GY, 1, mouth="grin"); label(c, "PLAN: SAME PUSH, SAME SPEED", t - 0.4)
def l2_fail(c, t, d):
    a = clamp((t - 0.5) / 1.0); x = 600 + 1200 * a * a; box(c, x, GY - 90, 90, 90)
    if a > 0.2 and a < 1: c.text("ZOOM!", x + 45, GY - 170, 44, fill=Y, sw=6)
    push = clamp((t - 2.0) / 1.0)
    box(c, 1050, GY - 400, 400, 400, lab="HUGE", sz=56)
    if t < 2.0: bolto(c, 500, GY, 1, mouth="grin")
    else:
        bolto(c, lerp(500, 940, push), GY, 1, mouth="o", rot=-80 * clamp((t - 3.2) / 0.3), blink=t > 3.2)
        if t > 3.4: big_text(c, "...", 1250, GY - 480, 80, t - 3.4, col=WHITE)
def l2_why(c, t, d):
    big_text(c, "F = m x a", 960, 340, 120, t - 0.2, col=WHITE)
    s = 1 + clamp((t - 2) / 2)
    box(c, 900 - 60 * s, GY - 120 * s, 120 * s, 120 * s, lab="2x" if s > 1.9 else "1x", sz=40)
    arrow(c, 600, GY - 60, 600 + 120 * s, GY - 60, Y, 12 + 8 * s)
    c.text("DOUBLE MASS = DOUBLE PUSH", 960, 520, 40, fill=Y, sw=6)
def ex_trucks(c, t, d):
    truck(c, 500 + 250 * ease(t / d), GY - 120); car(c, 300 + 1300 * ease(t / d), GY + 60, R, 0.6)
    c.text("SAME ENGINE PUSH", 1400, 330, 40, fill=Y, sw=6)
def ex_balls(c, t, d):
    k = clamp((t - 0.6) / 1.6)
    ball(c, 600 + 1100 * k, GY - 60 - 250 * math.sin(math.pi * k), 50, WHITE); c.text("SOCCER", 600, GY - 160, 32, sw=4) if k == 0 else None
    ball(c, 600 + 160 * k, GY - 360 + 0, 70, (60, 60, 80)) if False else ball(c, 400 + 140 * k, GY - 70, 70, (60, 60, 80))
    bolto(c, 260, GY, 1, mouth="grin" if k < 0.5 else "o")
def ex_cart(c, t, d):
    full = clamp(t / (d * 0.6))
    cx = 900 + 60 * math.sin(t * 2) * (1 - full)
    c.rect(cx, GY - 260, cx + 420, GY - 80, fill=None, ol=METAL, w=10); c.ell(cx + 60, GY - 40, 30, 30, fill=INK, w=0); c.ell(cx + 360, GY - 40, 30, 30, fill=INK, w=0)
    for i in range(int(8 * full)): box(c, cx + 20 + (i % 4) * 95, GY - 160 - (i // 4) * 90, 90, 80, col=[R, G, B, Y][i % 4])
    bolto(c, cx - 120, GY, 1, mouth="o" if full > 0.7 else "grin", rot=-10 * full)

# ---------------- level 3: action / reaction ----------------
def l3_plan(c, t, d):
    c.rect(1500, 160, 1580, GY, fill=(150, 130, 140), w=6)
    bolto(c, 1400, GY - 20, 1, mouth="grin"); [c.ell(1400 + dx, GY - 10, 12, 12, fill=R, w=4) for dx in (-40, 40)]
    label(c, "PLAN: PUSH THE WALL AWAY", t - 0.4)
def l3_fail(c, t, d):
    c.rect(1500, 160, 1580, GY, fill=(150, 130, 140), w=6)
    a = clamp((t - 0.8) / 1.4); x = 1400 - 1250 * (1 - (1 - a) ** 2)
    bolto(c, x, GY - 20, 1, mouth="grin" if a == 0 else "o", rot=0 if a < 1 else 70)
    [c.ell(x + dx, GY - 10, 12, 12, fill=R, w=4) for dx in (-40, 40)]
    if 0.6 < t < 1.6: arrow(c, 1460, 500, 1300, 500, R, 18); arrow(c, 1320, 600, 1480, 600, Y, 18)
    if a >= 1: big_text(c, "CRASH!", 300, 420, 64, t - 2.2, col=R)
def l3_why(c, t, d):
    bolto(c, 760, GY, 1, mouth="smile"); c.rect(1100, 300, 1180, GY, fill=(150, 130, 140), w=6)
    arrow(c, 860, 520, 1080, 520, Y, 20); c.text("BOLTO PUSHES", 960, 440, 32, fill=Y, sw=5)
    if t > 1.5: arrow(c, 1080, 640, 860, 640, R, 20); c.text("WALL PUSHES BACK", 960, 720, 32, fill=R, sw=5)
    label(c, "EVERY PUSH = A PUSH BACK", t - 0.2)
def ex_rocket(c, t, d):
    a = clamp(t / d); y = GY - 40 - 600 * a * a
    c.poly([(960, y - 260), (1020, y - 160), (1020, y), (900, y), (900, y - 160)], fill=WHITE, w=6); c.ell(960, y - 150, 24, 24, fill=B, w=5)
    for k_ in range(24):
        k = (t * 3 + k_ / 24) % 1; c.ell(960 + (k_ % 7 - 3) * 10 * (1 + k), y + 20 + k * 260, 24 * (1 - k) + 4, 24 * (1 - k) + 4, fill=(255, int(lerp(220, 90, k)), 40), w=0)
    arrow(c, 1170, y - 60, 1170, y - 260, Y, 18); arrow(c, 750, y + 40, 750, y + 240, R, 18)
def ex_swim(c, t, d):
    water_block(c, -10, 420, 1930, GY + 200, t); c.rect(1700, 380, 1800, GY + 200, fill=(150, 130, 140), w=6)
    a = clamp((t - 0.8) / 1.5); x = 1600 - 1000 * (1 - (1 - a) ** 2)
    bolto(c, x, 760, 1, mouth="grin", rot=90)
def ex_balloon(c, t, d):
    a = t * 2.2; x = 960 + 600 * math.sin(a * 0.9); y = 520 + 200 * math.sin(a * 1.7)
    r = max(40, 110 - 18 * t)
    c.ell(x, y, r, r * 1.2, fill=R, w=6)
    for k in range(5): c.ell(x - math.cos(a * 0.9) * (r + 30 + k * 30), y - math.cos(a * 1.7) * k * 10, 10, 10, fill=WHITE, w=0)
    bolto(c, 300, GY, 1, mouth="o", look=1)

# ---------------- level 4: gravity ----------------
def l4_plan(c, t, d):
    bolto(c, 960, GY - 10 * abs(math.sin(t * 5)), 1, mouth="grin"); label(c, "PLAN: JUMP INTO SPACE", t - 0.3)
    c.ell(1600, 260, 70, 70, fill=(220, 220, 225), w=6); arrow(c, 1100, 700, 1500, 330, WHITE, 10)
def l4_fail(c, t, d):
    a = t - 0.6; h = max(0, 1600 * a - 980 * a * a) if a > 0 else 0
    bolto(c, 960, GY - h, 1, mouth="grin" if a < 0.8 else "o")
    if a > 1.63:
        c.ell(960, GY + 6, 160, 26, fill=(120, 80, 60), w=5); big_text(c, "BONK!", 960, 360, 80, a - 1.63, col=R)
def l4_why(c, t, d):
    c.ell(960, 1500, 900, 700, fill=B, w=8); c.ell(700, 950, 160, 60, fill=G, w=0); c.ell(1300, 900, 120, 50, fill=G, w=0)
    for k in range(5):
        y = 300 + ((t * 160 + k * 90) % 450); c.text("v", 600 + k * 180, y, 48, fill=Y, sw=6)
    label(c, "EARTH PULLS EVERYTHING DOWN", t - 0.2)
    c.text("~10 m/s FASTER EVERY SECOND", 960, 330, 36, fill=WHITE, sw=5)
def ex_moon(c, t, d):
    c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t)
    c.ell(960, 560, 150, 150, fill=B, w=8); ang = t * 1.2; mx, my = 960 + 560 * math.cos(ang), 560 + 280 * math.sin(ang)
    c.ell(960, 560, 560, 280, fill=None, ol=WHITE, w=3); c.ell(mx, my, 55, 55, fill=(220, 220, 225), w=6)
    arrow(c, mx, my, lerp(mx, 960, 0.3), lerp(my, 560, 0.3), Y, 12)
def ex_phone(c, t, d):
    a = clamp((t - 0.6) / 0.6); y = lerp(420, GY - 60, a * a)
    bolto(c, 760, GY, 1, mouth="o" if a > 0 else "smile", look=1)
    c.rect(900, y - 60, 960, y + 60, fill=INK, w=5, r=8); c.rect(906, y - 52, 954, y + 44, fill=(120, 180, 255), w=0)
    if a >= 1: c.line([(905, y - 40), (930, y), (915, y + 30)], fill=WHITE, w=4); big_text(c, "CRACK", 1200, 500, 56, t - 1.3, col=R)
def ex_tides(c, t, d):
    c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t)
    bul = 60 + 30 * math.sin(t * 1.5)
    c.ell(760, 560, 260 + bul, 220, fill=WATERC, w=6); c.ell(760, 560, 210, 210, fill=G, w=6)
    c.ell(1500, 560, 70, 70, fill=(220, 220, 225), w=6); arrow(c, 1080, 560, 1400, 560, Y, 12)
    c.text("HIGH TIDE", 760, 300, 40, fill=Y, sw=6)

# ---------------- level 5: energy ----------------
TRACK = [(x, int(560 + (y - 300) * 0.55)) for x, y in [(100, 420), (300, 440), (480, 640), (640, 820), (820, 840), (1000, 700), (1160, 420), (1320, 300), (1500, 380), (1700, 600), (1850, 620)]]
def tpt(u, tr=TRACK):
    u = clamp(u) * (len(tr) - 1); i = min(int(u), len(tr) - 2); f = u - i
    return lerp(tr[i][0], tr[i + 1][0], f), lerp(tr[i][1], tr[i + 1][1], f)
def coaster(c, u, mouth="grin"):
    for x, y in TRACK: c.line([(x, y), (x, GY)], fill=(90, 70, 70), w=6)
    c.line(TRACK, fill=R, w=14)
    x, y = tpt(u); c.rect(x - 50, y - 70, x + 50, y - 10, fill=Y, w=6, r=8); bolto(c, x, y - 40, 1, mouth=mouth)
def l5_plan(c, t, d):
    coaster(c, 0.02); label(c, "PLAN: 2ND HILL TALLER THAN 1ST", t - 0.3)
    c.text("1ST", 200, 520, 40, sw=5); c.text("2ND", 1320, 470, 40, fill=Y, sw=5)
def l5_fail(c, t, d):
    # goes down, up the second hill to the start height (~y 420), then rolls back
    k = clamp(t / (d * 0.8)); u = 0.62 * math.sin(math.pi * k) if k < 1 else 0
    u = 0.62 * (1 - abs(1 - 2 * k)) ** 0.8 if k < 1 else 0.02
    coaster(c, max(0.02, u), mouth="o" if k > 0.45 else "grin")
    if k > 0.5: big_text(c, "NOT ENOUGH!", 1300, 200, 56, (k - 0.5) * d, col=R)
def l5_why(c, t, d):
    k = (math.sin(t * 1.4) + 1) / 2; u = 0.1 + 0.4 * k
    coaster(c, u)
    x, y = tpt(u); h = clamp((857 - y) / 260); v = 1 - h
    for i, (lab, val, col) in enumerate((("HEIGHT", h, B), ("SPEED", v, R))):
        bx = 1350 + i * 300; c.rect(bx, 170, bx + 100, 470, fill=(40, 30, 60), w=6); c.rect(bx, 470 - 300 * val, bx + 100, 470, fill=col, w=0); c.text(lab, bx + 50, 520, 32, sw=5)
    label(c, "HEIGHT <-> SPEED", t - 0.2, y=560 if False else 200)
def ex_pendulum(c, t, d):
    a = 0.8 * math.sin(t * 2.4) * (0.97 ** t); px_, py = 960 + 500 * math.sin(a), 260 + 500 * math.cos(a)
    c.line([(960, 260), (px_, py)], fill=WHITE, w=6); ball(c, px_, py, 60, Y)
    c.line([(600, 610), (600, 680)], fill=R, w=6); c.line([(1320, 610), (1320, 680)], fill=R, w=6)
def ex_bounce(c, t, d):
    T = 0; h = 500; x = 300
    tt = t; hh = 500; dur = 2 * math.sqrt(hh / 400)
    while tt > dur and hh > 20: tt -= dur; hh *= 0.6; dur = 2 * math.sqrt(hh / 400)
    vy = hh * (1 - (2 * tt / dur - 1) ** 2) if hh > 20 else 0
    ball(c, 300 + t * 300, GY - 60 - vy, 60, R)
    bolto(c, 1700, GY, 1, flip=True, mouth="smile", look=-1)
def ex_perpetual(c, t, d):
    a = t * (2.5 * max(0, 1 - t / d))
    for k in range(8):
        ang = a + k * math.pi / 4; c.line([(960, 520), (960 + 260 * math.cos(ang), 520 + 260 * math.sin(ang))], fill=METALD, w=10)
        ball(c, 960 + 260 * math.cos(ang), 520 + 260 * math.sin(ang), 30, METAL)
    c.ell(960, 520, 40, 40, fill=INK, w=0)
    if t > d * 0.7: big_text(c, "STOPPED", 960, 860, 56, t - d * 0.7, col=R)

# ---------------- level 6: momentum ----------------
def l6_plan(c, t, d):
    truck(c, 1300, GY); car(c, 400, GY, Y, 0.6); bolto(c, 400, GY - 60, 1, mouth="grin")
    label(c, "PLAN: PUSH A TRUCK WITH A BUMPER CAR", t - 0.3)
def l6_fail(c, t, d):
    hit = 1.2
    if t < hit: x = lerp(200, 930, t / hit)
    else: x = 930 - 700 * (1 - (1 - clamp((t - hit) / 1.2)) ** 2)
    tx = 1300 + (8 * clamp((t - hit) / 0.3) if t > hit else 0)
    truck(c, tx, GY); car(c, x, GY, Y, 0.6); bolto(c, x, GY - 60, 1, mouth="o" if t > hit else "grin")
    if hit < t < hit + 0.6: big_text(c, "BOING!", 1000, 420, 64, t - hit)
def l6_why(c, t, d):
    big_text(c, "MOMENTUM = MASS x SPEED", 960, 330, 56, t - 0.2, col=WHITE)
    car(c, 600, GY, Y, 0.6); truck(c, 1450, GY)
    c.rect(500, 450, 560, 470, fill=Y, w=0); c.rect(1250, 450, 1650, 470, fill=B, w=0)
    c.text("TINY", 530, 500, 32, fill=Y, sw=5); c.text("HUGE", 1450, 500, 32, fill=B, sw=5)
def ex_pool(c, t, d):
    c.rect(200, 520, 1720, 840, fill=(40, 120, 70), w=8, r=20)
    hit = 1.4; x1 = lerp(320, 900, clamp(t / hit)) if t < hit else 900; x2 = 980 if t < hit else min(1600, 980 + 400 * (t - hit))
    ball(c, x1, 680, 40, WHITE); ball(c, x2, 680, 40, R)
def ex_cradle(c, t, d):
    c.rect(560, 260, 1360, 290, fill=METALD, w=6)
    ph = t * 3; L = math.sin(ph); left = min(0, L) * 0.6; right = max(0, L) * 0.6
    for i in range(5):
        a = left if i == 0 else right if i == 4 else 0; x0 = 760 + i * 100
        bx, by = x0 + 360 * math.sin(a), 290 + 360 * math.cos(a); c.line([(x0, 290), (bx, by)], fill=WHITE, w=4); ball(c, bx, by, 48, METAL)
def ex_bowling(c, t, d):
    k = clamp(t / 1.5); x = 300 + 1100 * k
    for i in range(6):
        hitp = k > 0.92; px_ = 1450 + (i % 3) * 70 + (hitp and i * 40 * (t - 1.4) or 0); py = GY - 90 - (hitp and 200 * (t - 1.4) * (1 + i % 2) or 0)
        c.rect(px_ - 18, py - 60, px_ + 18, py + 60, fill=WHITE, w=5, r=12); c.rect(px_ - 18, py - 30, px_ + 18, py - 20, fill=R, w=0)
    ball(c, x, GY - 70, 70, (60, 60, 80))

# ---------------- level 7: archimedes ----------------
def lake(c, t): water_block(c, -10, 640, 1930, GY + 210, t)
def l7_plan(c, t, d):
    lake(c, t); box(c, 700, 540, 260, 110, col=METAL, lab="STEEL"); bolto(c, 830, 544, 1, mouth="grin")
    label(c, "PLAN: SAIL ON A STEEL BLOCK", t - 0.3)
def l7_fail(c, t, d):
    a = clamp((t - 0.8) / 1.6); y = lerp(540, 900, a)
    lake(c, t); box(c, 700, y, 260, 110, col=METAL, lab="STEEL"); bolto(c, 830, y + 4, 1, mouth="o")
    if a > 0.3:
        for k in range(6): c.ell(780 + k * 30, 640 - ((t * 200 + k * 40) % 200), 12, 12, fill=None, ol=WHITE, w=3)
    if a >= 1: big_text(c, "GLUB GLUB", 960, 360, 64, t - 2.4, col=WHITE)
def l7_why(c, t, d):
    lake(c, t); by = 620 + 4 * math.sin(t * 2)
    c.poly([(700, by), (1220, by), (1140, by + 110), (780, by + 110)], fill=METAL, w=6)
    arrow(c, 960, by + 330, 960, by + 130, Y, 18); c.text("WATER PUSHES UP", 960, 380, 44, fill=Y, sw=6)
    label(c, "PUSH UP = WEIGHT OF WATER MOVED", t - 0.2)
def ex_ship(c, t, d):
    lake(c, t); y = 560 + 6 * math.sin(t * 1.5)
    c.poly([(300, y), (1600, y), (1500, y + 160), (400, y + 160)], fill=(60, 60, 80), w=7)
    for i in range(6): box(c, 450 + i * 180, y - 120, 170, 120, col=[R, B, Y, G, R, B][i])
    c.text("THOUSANDS OF TONS OF STEEL", 960, 330, 40, fill=WHITE, sw=6)
def ex_ice(c, t, d):
    c.rect(760, 380, 1160, GY, fill=None, ol=(220, 230, 255), w=10); water_block(c, 770, 520, 1150, GY - 6, t)
    c.rect(900, 480 + 4 * math.sin(t * 2), 1020, 580 + 4 * math.sin(t * 2), fill=(220, 240, 255), w=6)
    bolto(c, 400, GY, 1, mouth="smile", look=1)
def ex_deadsea(c, t, d):
    water_block(c, -10, 640, 1930, GY + 210, t); c.text("VERY SALTY WATER", 960, 340, 40, fill=WHITE, sw=6)
    bolto(c, 960, 700 + 6 * math.sin(t * 2), 1, mouth="grin", rot=80)

# ---------------- level 8: bernoulli ----------------
def plane(c, x, y, curved=False, rot=0):
    c.rect(x - 200, y - 40, x + 200, y + 40, fill=WHITE, w=6, r=30)
    if curved: c.poly([(x - 140, y), (x - 60, y - 50), (x + 120, y - 30), (x + 160, y), (x - 140, y + 10)], fill=Y, w=6)
    else: c.rect(x - 140, y - 10, x + 160, y + 10, fill=(150, 150, 160), w=6)
    c.poly([(x - 200, y - 40), (x - 240, y - 110), (x - 170, y - 40)], fill=R, w=5); c.ell(x + 150, y - 10, 20, 20, fill=(200, 230, 255), w=4)
def l8_plan(c, t, d):
    c.poly([(200, GY), (700, GY - 200), (700, GY)], fill=WOOD, w=6); plane(c, 500, GY - 160); bolto(c, 500, GY - 190, 1, mouth="grin")
    label(c, "PLAN: FLY WITH FLAT WINGS", t - 0.3)
def l8_fail(c, t, d):
    c.poly([(200, GY), (700, GY - 200), (700, GY)], fill=WOOD, w=6)
    a = clamp(t / 1.2); x = lerp(500, 800, a); y = GY - 160 - 60 * a
    if t > 1.2: b = t - 1.2; x = 800 + 300 * b; y = GY - 220 + 500 * b * b
    y = min(y, GY - 40); plane(c, x, y); bolto(c, x, y - 30, 1, mouth="o" if t > 1.4 else "grin")
    if y >= GY - 40: big_text(c, "THUD!", x, 420, 64, t - 2.0, col=R)
def l8_why(c, t, d):
    wy = 560
    top = [(460 + i * 50, wy - 90 * math.sin(math.pi * (i / 20) ** 0.7)) for i in range(21)]
    c.poly(top + [(1460, wy), (1460, wy + 6), (460, wy + 30)], fill=METAL, w=8)
    for k in range(6):
        y = wy - 210 + k * 20 if k < 3 else wy + 90 + (k - 3) * 45; sp = 900 if k < 3 else 450
        for j in range(5):
            x = 200 + ((t * sp + j * 380 + k * 70) % 1700); c.line([(x, y), (x + (90 if k < 3 else 45), y)], fill=WHITE, w=6)
    c.text("FAST AIR ABOVE = LOW PRESSURE", 960, 270, 36, fill=Y, sw=5)
    if t > 2: arrow(c, 960, wy + 260, 960, wy + 40, G, 22); c.text("LIFT!", 1100, wy + 160, 48, fill=G, sw=6)
def ex_plane(c, t, d):
    plane(c, 300 + 300 * t, 600 - 40 * t, curved=True); c.text("CURVED WINGS", 960, 330, 44, fill=Y, sw=6)
def ex_paper(c, t, d):
    bolto(c, 500, GY, 1, mouth="o")
    lift = ease((t - 0.6) / 0.8)
    c.line([(640, 560), (1000, lerp(760, 560, lift)), (1300, lerp(860, 580, lift))], fill=WHITE, w=12)
    for k in range(4): x = 650 + ((t * 600 + k * 160) % 640); c.line([(x, 520), (x + 50, 520)], fill=(200, 220, 255), w=5)
    c.text("BLOW OVER IT", 960, 330, 44, fill=Y, sw=6)
def ex_curtain(c, t, d):
    c.rect(700, 300, 1220, GY, fill=(200, 230, 255), w=8); bolto(c, 960, GY, 1, mouth="o")
    bulge = 60 + 30 * math.sin(t * 3)
    c.poly([(1220, 260), (1240, 260), (1240 - bulge, 580), (1240, GY), (1220, GY)], fill=(240, 140, 200), w=5)
    for k in range(8): c.line([(1100 + k * 12, 320 + ((t * 400 + k * 70) % 500)), (1100 + k * 12, 340 + ((t * 400 + k * 70) % 500))], fill=B, w=4)
    c.text("SHOWER CURTAIN", 960, 220 + 30, 40, fill=Y, sw=6) if False else None

# ---------------- level 9: gas laws ----------------
def balloon(c, x, y, r, col=(180, 80, 220)):
    c.line([(x, y + r), (x + 10, y + r + 200)], fill=WHITE, w=4); c.ell(x, y, r * 0.9, r, fill=col, w=7); c.ell(x - r * 0.35, y - r * 0.4, r * 0.15, r * 0.2, fill=(240, 200, 255), w=0)
def l9_plan(c, t, d):
    sun(c, 1500, 300, 120); balloon(c, 900, 420, 180); bolto(c, 1000, GY, 1, mouth="grin")
    label(c, "PLAN: SUMMER BALLOON TO A SNOW PARTY", t - 0.3)
def l9_fail(c, t, d):
    k = clamp((t - 0.5) / 2.5)
    c.poly([(100, GY), (600, 300), (1100, GY)], fill=(220, 230, 245), w=6); c.poly([(900, GY), (1400, 380), (1900, GY)], fill=(200, 215, 240), w=6)
    for i in range(14): c.text("*", (i * 157 + t * 50) % 1900, (i * 113 + t * 160) % 760 + 150, 40, fill=WHITE, sw=0)
    balloon(c, 960, 480, lerp(180, 70, k)); bolto(c, 1080, GY, 1, mouth="o" if k > 0.5 else "grin")
    if k >= 1: big_text(c, "SAD BALLOON", 960, 230, 56, t - 3.0, col=B)
def l9_why(c, t, d):
    heat = math.sin(t * 1.3)
    balloon(c, 760, 460, 150 + 80 * heat, R if heat > 0 else B)
    c.rect(1300, 260, 1360, 760, fill=WHITE, w=6, r=20); c.rect(1310, 520 - 220 * heat, 1350, 750, fill=R if heat > 0 else B, w=0)
    c.text("HOT = BIGGER" if heat > 0 else "COLD = SMALLER", 960, 220 + 60, 44, fill=R if heat > 0 else B, sw=6)
def ex_tire(c, t, d):
    flat = 0.5 + 0.5 * math.sin(t * 1.5)
    c.ell(960, GY - 140 + 30 * flat, 150, 140 - 30 * flat, fill=INK, w=6); c.ell(960, GY - 140 + 30 * flat, 60, 60 - 10 * flat, fill=METAL, w=5)
    c.text("COLD MORNING TIRE", 960, 330, 44, fill=B, sw=6)
def ex_chips(c, t, d):
    puff = ease(t / (d * 0.7))
    c.rect(1500, 300, 1560, 700, fill=None, ol=WHITE, w=6); c.text("HIGH UP", 1530, 260, 32, sw=4)
    c.rect(860 - 40 * puff, 380 - 50 * puff, 1060 + 40 * puff, 720 + 30 * puff, fill=Y, w=8, r=int(20 + 60 * puff))
    c.text("CHIPS", 960, 560, 48, fill=R, sw=6)
def ex_hotair(c, t, d):
    y = 700 - 300 * clamp(t / d)
    c.ell(960, y - 260, 220, 240, fill=R, w=8); [c.line([(960 - 200 + i * 80, y - 260), (960 - 200 + i * 80, y - 30)], fill=Y, w=6) for i in range(6)]
    c.line([(880, y - 40), (900, y + 40)], fill=WOOD, w=5); c.line([(1040, y - 40), (1020, y + 40)], fill=WOOD, w=5)
    c.rect(890, y + 40, 1030, y + 120, fill=WOOD, w=6)
    for k in range(5): c.ell(960 + (k - 2) * 12, y - 20 - ((t * 200 + k * 30) % 80), 14, 14, fill=(255, 170, 60), w=0)

# ---------------- level 10: entropy ----------------
MESS = [(random.Random(i).uniform(250, 1750), random.Random(i + 4).uniform(GY - 60, GY - 10), random.Random(i + 8).choice([R, B, G, Y, WHITE])) for i in range(30)]
def room(c, t, mess):
    c.rect(-10, 160, 1930, GY, fill=(70, 60, 100), w=0); c.rect(300, 300, 700, 560, fill=(200, 230, 255), w=8)
    c.rect(1300, 620, 1800, 780, fill=B, w=6, r=20)
    for x, y, col in MESS[: int(30 * mess)]: c.rect(x, y, x + 50, y + 30, fill=col, w=5)
def l10_plan(c, t, d):
    room(c, t, 0); bolto(c, 960, GY, 1, mouth="grin"); label(c, "PLAN: A ROOM THAT STAYS CLEAN FOREVER", t - 0.3)
    for k in range(5): c.text("*", 800 + k * 90, 500 - 30 * math.sin(t * 4 + k), 40, fill=Y, sw=0)
def l10_fail(c, t, d):
    m = clamp(t / (d * 0.7)); room(c, t, m)
    c.text(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"][min(6, int(m * 7))], 1700, 240, 48, fill=WHITE, sw=6)
    bolto(c, 960, GY, 1, mouth="o" if m > 0.5 else "smile")
def l10_why(c, t, d):
    c.rect(500, 560, 700, 800, fill=WHITE, w=8, r=16); c.rect(520, 600, 680, 640, fill=(150, 90, 50), w=0)
    for i in range(3): c.line([(540 + i * 50, 520 - ((t * 60 + i * 30) % 80)), (550 + i * 50, 480 - ((t * 60 + i * 30) % 80))], fill=WHITE, w=8)
    arrow(c, 760, 640, 1160, 640, R, 18); c.text("HOT -> COLD", 960, 560, 40, fill=R, sw=6)
    c.text("ORDER -> MESS", 960, 300, 56, fill=Y, sw=7)
    bolto(c, 1400, GY, 1, flip=True, mouth="smile", look=-1)
def ex_tea(c, t, d):
    cool = clamp(t / d); c.rect(800, 520, 1040, 800, fill=WHITE, w=8, r=16); c.rect(820, 560, 1020, 600, fill=(150, 90, 50), w=0)
    if cool < 0.7:
        for i in range(3): c.line([(840 + i * 60, 480 - ((t * 60 + i * 30) % 80)), (850 + i * 60, 440 - ((t * 60 + i * 30) % 80))], fill=WHITE, w=8)
    c.text(f"{int(lerp(80, 25, cool))}°C", 1250, 600, 56, fill=R if cool < 0.5 else B, sw=7)
def ex_ice2(c, t, d):
    k = clamp(1 - t / d); c.rect(860, GY - 160 * k - 20, 860 + 160 * k + 20, GY, fill=(220, 240, 255), w=6)
    c.ell(960, GY + 6, 260 * (1 - k) + 60, 20, fill=(150, 200, 240), w=0); sun(c, 1500, 300, 100)
def ex_sand(c, t, d):
    k = clamp(t / d)
    c.poly([(760, GY), (800, GY - 220 * (1 - k * 0.8)), (900, GY - 260 * (1 - k * 0.8)), (1020, GY - 220 * (1 - k * 0.8)), (1060, GY)], fill=(230, 190, 120), w=6)
    water_block(c, 1300, GY - 20, 1930, GY + 210, t); c.text("NEVER BUILDS ITSELF", 960, 330, 40, fill=Y, sw=6)

# ---------------- intro / outro ----------------
def intro(t, d):
    c = C(BG6); stars(c, t); sun(c, 960, 1000, 260)
    big_text(c, "BOLTO TRIES TO", 960, 190, 80, t, col=WHITE)
    big_text(c, "BREAK PHYSICS", 960, 310, 80, t - 0.4)
    bolto(c, 960, 950 + (-6 if int(t * 4) % 2 else 0), 2, mouth="grin", wink=2.0 < t < 2.8)
    if t > 3: heart(c, 1300, 640, 1.5); c.text("x10", 1390, 642, 64, fill=WHITE, sw=8, anchor="lm")
    caption(c, CAPS[0], d, t); return c.out()
def gameover(t, d):
    c = C(BG6); c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t)
    big_text(c, "GAME OVER", 960, 220, 140, t, col=R)
    big_text(c, "PHYSICS 10 - BOLTO 0", 960, 380, 64, t - 0.8, col=WHITE)
    bolto(c, 760, 940, 2, mouth="o" if t < 3 else "grin", wink=3.5 < t < 4.3)
    if t > 4.5:
        pp = 1 + 0.05 * math.sin(t * 7); c.rect(1360 - 300 * pp, 640 - 60 * pp, 1360 + 300 * pp, 640 + 60 * pp, fill=R, w=8, r=60); c.text("SUBSCRIBE", 1360, 642, 56, sw=0)
    heart(c, 1260, 820, 1.2, col=(90, 40, 50)); c.text("x0", 1330, 822, 48, fill=WHITE, sw=6, anchor="lm")
    caption(c, CAPS[-1], d, t); return c.out()

# ---------------- script ----------------
LEVELS = [
 ("THE SKATEBOARD", "Level one. The skateboard.",
  "Bolto's plan: ride as fast as he can, hit a rock, and stop instantly. What could go wrong?",
  "The board stopped. Bolto did not. He kept flying forward all by himself.",
  "That's called inertia. Anything that's moving wants to keep moving in a straight line, and anything sitting still wants to stay still. Nothing changes unless a force makes it change. The rock stopped the board, but nothing stopped Bolto.",
  [("BUS BRAKES", ex_bus, "Ever been on a bus that brakes hard? The bus stops, but your body keeps going, so you lurch forward."),
   ("SEATBELTS", ex_belt, "That's exactly why cars have seatbelts. In a crash the car stops, and the seatbelt is the force that stops you."),
   ("TABLECLOTH TRICK", ex_cloth, "And it's how magicians yank a tablecloth out from under the plates. Pull fast enough, and the plates just stay put.")]),
 ("THE GIANT BOX", "Level two. The giant box.",
  "Bolto wants to push a huge crate exactly as fast as a tiny box. Same push, same speed. Right?",
  "The tiny box flew. The huge crate didn't even notice him.",
  "Force equals mass times acceleration. The heavier something is, the more force you need to speed it up. Twice the mass needs twice the push for the same speed. Bolto pushed the same, so the giant crate barely moved.",
  [("TRUCK VS CAR", ex_trucks, "A loaded truck and a small car can have similar engines, but the car leaves the heavy truck behind at every green light."),
   ("SOCCER VS BOWLING", ex_balls, "Kick a soccer ball and it flies across the field. Kick a bowling ball just as hard and it barely rolls. Please don't try that."),
   ("FULL SHOPPING CART", ex_cart, "And every time you fill your shopping cart, it gets a little harder to push, and a little harder to stop.")]),
 ("THE WALL", "Level three. The wall.",
  "Bolto straps on roller skates and pushes a wall as hard as he can. Surely the wall will move.",
  "The wall didn't move. Bolto did, straight backwards, at full speed.",
  "Every push comes with an equal push in the opposite direction. Bolto pushed the wall, so the wall pushed Bolto just as hard. The wall is stuck to a building. Bolto was on wheels. Guess who moved.",
  [("ROCKETS", ex_rocket, "Rockets work exactly like this. They blast hot gas down, and the gas pushes the rocket up, even in space where there's nothing to push against."),
   ("SWIMMING", ex_swim, "Swimmers kick off the pool wall at every turn. They push the wall, and the wall launches them forward."),
   ("LOOSE BALLOON", ex_balloon, "And let go of a balloon without tying it. Air rushes out one way, and the balloon zooms the other way, all around the room.")]),
 ("THE BIG JUMP", "Level four. The big jump.",
  "Bolto's plan is simple: jump really, really hard, and keep going all the way to the Moon.",
  "He went up. Then he came straight back down. Face first.",
  "Everything with mass pulls on everything else. That's gravity. You pull on the Earth and the Earth pulls on you, but the Earth is way heavier, so you're the one who falls. It speeds you up by about ten meters per second, every second.",
  [("THE MOON", ex_moon, "That same pull reaches all the way to the Moon. The Moon is always falling toward us, but it's moving sideways so fast that it keeps missing. That's an orbit."),
   ("DROPPED PHONES", ex_phone, "It's why your phone ends up on the floor the moment it slips out of your hand. Gravity never takes a day off."),
   ("OCEAN TIDES", ex_tides, "And the Moon pulls back on us too. Its gravity tugs on our oceans and makes them bulge, giving us high tide and low tide every day.")]),
 ("THE COASTER", "Level five. The coaster.",
  "Bolto builds a roller coaster where the second hill is taller than the first. Free extra height!",
  "The cart rolled down, climbed, ran out of speed, and rolled right back.",
  "Energy can't be created from nothing. It only changes form. At the top, the cart has height. Rolling down, it trades that height for speed, and going up, speed turns back into height. It can never climb higher than it started, and friction steals a bit every time.",
  [("PENDULUMS", ex_pendulum, "A swing works the same way. Let it go from some height, and on its own it will never swing higher than that."),
   ("BOUNCING BALLS", ex_bounce, "Drop a ball and watch it bounce. Every bounce is a little lower, because some energy turns into heat and sound each time it hits the floor."),
   ("MAGIC WHEELS", ex_perpetual, "That's why every magic wheel that's supposed to spin forever always stops. There's no such thing as free energy.")]),
 ("THE BUMPER CAR", "Level six. The bumper car.",
  "Bolto rams a giant parked truck with a tiny bumper car, planning to shove it off the road.",
  "Boing. The truck barely wiggled, and Bolto bounced all the way back.",
  "Momentum is mass times speed. In a crash, the total momentum before equals the total momentum after. The truck has huge mass, and Bolto's little car had almost nothing to give, so the truck barely moved and Bolto bounced away.",
  [("POOL SHOTS", ex_pool, "Hit a still pool ball dead center, and the moving ball stops while the other one rolls away. The momentum just jumps from one ball to the next."),
   ("NEWTON'S CRADLE", ex_cradle, "Newton's cradle does it over and over. One ball swings in, and one ball flies out the other side."),
   ("BOWLING", ex_bowling, "And a heavy bowling ball carries so much momentum that the light pins don't stand a chance.")]),
 ("THE STEEL BOAT", "Level seven. The steel boat.",
  "Bolto wants to cross the lake on a solid block of steel. Steel is super strong, so it should be fine.",
  "Glub, glub, glub. Strong doesn't mean it floats.",
  "Water pushes up on anything you put in it, with a force equal to the weight of the water it moves out of the way. A solid steel block is small and heavy. It moves only a little water, so that push is much smaller than its weight. Down it goes.",
  [("GIANT SHIPS", ex_ship, "Now shape that same steel into a hollow hull. It moves a huge amount of water, so the push up wins. That's how ships made of thousands of tons of steel float."),
   ("ICE CUBES", ex_ice, "Ice floats in your drink because water expands when it freezes, so ice is a little lighter than the same amount of water."),
   ("SALTY SEAS", ex_deadsea, "And super salty water, like the Dead Sea, is heavier, so it pushes up harder. People float there like corks without even trying.")]),
 ("THE FLAT WING", "Level eight. The flat wing.",
  "Bolto builds an airplane with perfectly flat wings. A wing is a wing, right?",
  "Off the ramp, a short glide, and thud.",
  "Real wings are curved on top. Air rushing over the curve moves faster than the air underneath, and faster air has lower pressure. So the air below pushes the wing up harder than the air above pushes it down. That's lift, and flat wings barely make any.",
  [("AIRPLANES", ex_plane, "Every airplane in the sky, from small planes to giant jets, flies on curved wings like this."),
   ("BLOWING ON PAPER", ex_paper, "Hold a strip of paper under your lip and blow over the top. The paper rises, because the fast air above it has lower pressure."),
   ("SHOWER CURTAINS", ex_curtain, "It's also one reason a shower curtain creeps toward you. The moving air inside lowers the pressure, and the curtain gets pushed in.")]),
 ("THE BALLOON", "Level nine. The balloon.",
  "Bolto fills a big balloon on a hot summer day and takes it up the mountain to a snow party.",
  "By the time he got there, his balloon had shrunk into a sad little raisin.",
  "Gas is made of tiny bouncing particles. Heat them up and they bounce harder and spread out, so the gas expands. Cool them down and they slow down, so it shrinks. Bolto's balloon didn't break. It just got cold.",
  [("COLD TIRES", ex_tire, "That's why car tires look a little flat on freezing mornings. The air inside shrinks in the cold."),
   ("PUFFY CHIP BAGS", ex_chips, "Take a bag of chips up a mountain or onto a plane, and it puffs up like a pillow, because the air pressure outside drops."),
   ("HOT AIR BALLOONS", ex_hotair, "And hot air balloons fly because hot air spreads out, gets lighter than the cool air around it, and floats up.")]),
 ("THE CLEAN ROOM", "Final level. The clean room.",
  "Bolto cleans his room once and plans for it to stay perfectly clean forever.",
  "One week later. Yeah.",
  "This is the second law of thermodynamics. Things naturally go from order to mess, and heat always flows from hot to cold, never the other way. Keeping anything neat, cold or organized always takes energy. Sorry, Bolto.",
  [("HOT TEA", ex_tea, "Leave hot tea on the table, and it always cools down to room temperature. It never heats itself back up."),
   ("MELTING ICE", ex_ice2, "Ice cubes melt on a hot day, but a puddle never freezes itself back into an ice cube."),
   ("SANDCASTLES", ex_sand, "And waves knock sandcastles down all the time, but sand never builds a castle by itself.")]),
]
INTRO_V = "Today, Bolto is going to break the laws of physics. All ten of them. He has ten lives. How hard can it be?"
OUTRO_V = "Game over. Physics wins, ten to zero. But Bolto will be back to break something else. Subscribe so you don't miss it."

FAILS = [l1_fail, l2_fail, l3_fail, l4_fail, l5_fail, l6_fail, l7_fail, l8_fail, l9_fail, l10_fail]
PLANS = [l1_plan, l2_plan, l3_plan, l4_plan, l5_plan, l6_plan, l7_plan, l8_plan, l9_plan, l10_plan]
WHYS = [l1_why, l2_why, l3_why, l4_why, l5_why, l6_why, l7_why, l8_why, l9_why, l10_why]
LOSE = [0.15, 0.35, 0.3, 0.45, 0.5, 0.3, 0.5, 0.4, 0.6, 0.6]

VOICE, SCENES = [INTRO_V], [intro]
for i, (title, card_v, plan_v, fail_v, why_v, exs) in enumerate(LEVELS):
    n = i + 1; lives = 11 - n
    beats = [(level_card(n, title, lives), card_v), (scene(PLANS[i], lives, n), plan_v),
             (scene(FAILS[i], lives, n, lose_at=LOSE[i]), fail_v), (scene(WHYS[i], lives - 1, n), why_v)]
    for j, (lab, fn, v) in enumerate(exs): beats.append((ex_one(lab, fn, j + 1, len(exs), lives - 1, n), v))
    for fn, v in beats: SCENES.append(fn); VOICE.append(v)
VOICE.append(OUTRO_V); SCENES.append(gameover)
NUMS = {"ten meters": "10 meters", "Twice the mass": "2x the mass", "twice the push": "2x the push", "ten lives": "10 lives", "All ten of them": "All 10 of them", "ten to zero": "10 to 0", "Force equals mass times acceleration": "Force = mass x acceleration"}
CAPS = []
for v in VOICE:
    for a, b in NUMS.items(): v = v.replace(a, b)
    CAPS.append(v)
CAP = CAPS
for idx, fn in enumerate(SCENES): fn.__idx = idx
KEY = {"inertia.", "force", "mass", "push", "equal", "back.", "lift.", "pressure,", "energy", "momentum", "expands", "shrinks", "order", "mess,", "10", "lives.", "physics", "subscribe", "fails", "sinks.", "floats", "faster", "hot", "cold.", "moon", "tides.", "glub,", "thud.", "boing.", "double"}
STILLS = None

def sfx(put, S, durs, L):
    s = lambda lvl, beat: S[1 + lvl * 7 + beat]
    d = lambda lvl, beat: durs[1 + lvl * 7 + beat]
    for lvl in range(10):
        put(L.title_jingle(), s(lvl, 0) + 0.25, 1.0); put(L.coin(), s(lvl, 0) + 1.0, 0.6)
        put(L.blip() * 2, s(lvl, 1) + 0.4, 0.8)
        lose_t = s(lvl, 2) + LOSE[lvl] * d(lvl, 2)
        put(L.seq([392, 370, 349, 294], 0.13, 0.2), lose_t, 1.0); put(L.thump(), lose_t - 0.05, 1.0)
        put(L.chime(), s(lvl, 3) + 0.1, 0.5)
        for j in range(3): put(L.coin(), s(lvl, 4 + j) + 0.05, 0.4)
    put(L.zip_(d(0, 1)), s(0, 1), 0.5); put(L.thump(), s(0, 2) + 1.0, 1); put(L.whoosh(0.8), s(0, 2) + 1.05, 0.8); put(L.thump(), s(0, 2) + 2.2, 1)
    put(L.squeak(), s(0, 4) + d(0, 4) * 0.35, 1); put(L.whoosh(0.4), s(0, 6) + 1.0, 0.8); put(L.zip_(0.6), s(0, 5) + 0.2, 0.8)
    put(L.whoosh(0.5), s(1, 2) + 0.5, 0.8); put(L.thump(), s(1, 2) + 3.2, 1); put(L.zip_(d(1, 4) * 0.8), s(1, 4) + 0.2, 0.5); put(L.whoosh(0.6), s(1, 5) + 0.6, 0.8)
    put(L.thump(), s(2, 2) + 0.7, 1); put(L.whoosh(1.2), s(2, 2) + 0.8, 0.8); put(L.boom(), s(2, 2) + 2.2, 0.6)
    put(L.rumble(d(2, 4)), s(2, 4), 0.8); put(L.gush(d(2, 4)), s(2, 4), 0.4)
    put(L.splash(), s(2, 5) + 0.8, 0.6)
    for j in range(int(d(2, 5) / 1.1)): put(L.lap(), s(2, 5) + j * 1.1, 0.6)
    put(L.gush(d(2, 6) * 0.8), s(2, 6), 0.3)
    put(L.jump(), s(3, 2) + 0.6, 0.8); put(L.boom(), s(3, 2) + 2.23, 0.8); put(L.crack(), s(3, 5) + 1.2, 0.8)
    put(L.rise(2), s(4, 2) + 0.3, 1); put(L.zip_(2), s(4, 2) + 2.3, 0.6)
    for j in range(6): put(L.thump() * 0.5, s(4, 5) + 0.4 + j * 0.6 * (0.85 ** j), 0.6)
    put(L.crack(), s(5, 2) + 1.2, 0.6); put(L.jump(), s(5, 2) + 1.25, 0.8); put(L.crack(), s(5, 4) + 1.4, 0.6)
    for j in range(int(d(5, 5) / 0.5)): put(L.crack() * 0.4, s(5, 5) + j * 0.5 * (1.05), 0.4)
    for j in range(6): put(L.crack() * 0.6, s(5, 6) + 1.4 + j * 0.05, 0.5)
    put(L.splash(), s(6, 2) + 0.9, 0.9)
    for j in range(8): put(L.bubble(), s(6, 2) + 1.2 + j * 0.3, 0.8)
    for b in (1, 3, 4, 6):
        for j in range(int(d(6, b) / 1.1)): put(L.lap(), s(6, b) + j * 1.1, 0.6)
    put(L.whoosh(1.0), s(7, 2) + 0.2, 0.7); put(L.thump(), s(7, 2) + 2.0, 1); put(L.wind(d(7, 3)), s(7, 3), 0.9); put(L.wind(d(7, 4)), s(7, 4), 0.6); put(L.wind(d(7, 5)), s(7, 5), 0.7)
    put(L.squeak(), s(8, 2) + 1.0, 1); put(L.squeak(), s(8, 2) + 2.0, 1); put(L.wind(d(8, 6)), s(8, 6), 0.6)
    for j in range(int(d(9, 2) * 0.7 / 0.4)): put(L.thump() * 0.4, s(9, 2) + j * 0.4, 0.5)
    put(L.chime(), S[1] - 0.6, 0.6)
    put(L.seq([523, 494, 466, 440, 415, 392], 0.18, 0.18), S[-2] + 0.1, 1)
