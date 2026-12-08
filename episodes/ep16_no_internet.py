"""Episode 16: WHAT IF - What if the internet disappeared for a whole day?
(Bolto's wifi icon shatters, his phone becomes an expensive mirror -> 6 billion people offline, 3 of every 4 humans,
 crowd panics -> no maps: he asks a stranger, left? right? BONK into a lamppost -> plot twist: the internet runs on
 cables on the sea floor (Bolto walks the seabed in a snorkel mask) -> 2021: Facebook, WhatsApp, Instagram down for
 6 hours: guess how many joined Telegram in one day? 3-2-1: 70 million -> he goes outside, touches grass, a bird
 lands on his head -> could YOU survive 24 hours offline? yes / no -> outro)
Facts (checked 2026-12-08):
- ITU Facts and Figures 2025 (Nov 2025): about 6 billion people use the internet, almost three-quarters (74%) of
  the world's population ("Almost three-quarters of the population are online", itu.int).
- TeleGeography "2023 Mythbusting part 3": submarine cables carry over 99% of intercontinental data traffic (also
  ITU backgrounder on submarine cable resilience).
- 4 Oct 2021: Facebook, WhatsApp, Instagram (and Messenger) went down for about six hours. Pavel Durov said Telegram
  got a record 70 million new users in one day during the outage (TechCrunch 2021-10-05, Reuters via Inquirer).
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, title as _title

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)
from rig import bolto_anim, hop
from people import person

OUT = "bolto_16_no_internet"
VOICE = [
 "The internet just vanished. For a whole day. Bolto's phone? A very expensive mirror.",
 "Six billion people offline at once. Three out of every four humans. Panic!",
 "Worst part? No maps. Bolto asks a stranger, like a caveman. Left? Right? Bonk.",
 "Plot twist: it's not in the sky. Between continents, almost all of it runs on cables on the sea floor!",
 "In twenty twenty-one, Facebook and WhatsApp crashed for six hours. Guess how many joined Telegram that day? Seventy million!",
 "So Bolto goes outside, touches grass, makes a friend. Not bad!",
 "Could YOU survive twenty-four hours offline? Yes or no? Be honest.",
 "Follow Bolto for more!",
]
CAP = [
 "The internet just vanished. For a whole day. Bolto's phone? A very expensive mirror.",
 "6 billion people offline at once. 3 out of every 4 humans. Panic!",
 "Worst part? No maps. Bolto asks a stranger, like a caveman. Left? Right? Bonk.",
 "Plot twist: it's not in the sky. Between continents, almost all of it runs on cables on the sea floor!",
 "In 2021, Facebook and WhatsApp crashed for 6 hours. Guess how many joined Telegram that day? 70 million!",
 "So Bolto goes outside, touches grass, makes a friend. Not bad!",
 "Could YOU survive 24 hours offline? Yes or no? Be honest.",
 "Follow Bolto for more!",
]
KEY = {"internet", "vanished.", "whole", "day.", "expensive", "mirror.", "6", "billion", "offline", "3", "4", "panic!", "friend.", "offline?",
       "humans.", "panic!", "worst", "part?", "maps.", "caveman.", "left?", "right?", "bonk.", "plot", "twist:",
       "sky.", "almost", "all", "cables", "sea", "floor!", "2021,", "hours.", "guess", "1", "day?", "70",
       "million!", "outside,", "grass,", "friend.", "not", "bad.", "you", "24", "hours", "yes", "no?", "honest.",
       "more!"}
STILLS = [4.9, 4.6, 5.6, 6.2, 7.6, 4.0, 3.8, 1.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
PHONE = (34, 34, 44); SCREEN = (120, 200, 255); SCREEN_D = (30, 34, 52)
FLOOR = 1250
BX = 330

def hand_pos(x, feet, a1, b, side=1):
    """Where Bolto's hand ends up for arm angles (a1, b) (rig.py maths, scale 1)."""
    sh = (x + (57 if side > 0 else -63), feet - 135)
    e = (sh[0] + side * math.sin(math.radians(a1)) * 27.6, sh[1] + math.cos(math.radians(a1)) * 27.6)
    return (e[0] + side * math.sin(math.radians(a1 + b)) * 25.2, e[1] + math.cos(math.radians(a1 + b)) * 25.2)

# ---------------- props ----------------
def wifi(c, x, y, s=1.0, col=WHITE, bars=3):
    """Generic wifi fan: a dot and up to 3 arcs above it."""
    c.rect(x - 9 * s, y - 9 * s, x + 9 * s, y + 9 * s, fill=col, w=0)
    for k in range(bars):
        r = (32 + k * 26) * s
        c.arc(x, y, r, r, 225, 315, fill=col, w=max(6, 12 * s))

def phone(c, x, y, s=1.0, mode="on", t=0.0, ang_shine=0.0):
    """Upright smartphone centred at (x, y). mode: on (wifi + loading), x (red X), dark (black mirror)."""
    w, h = 80 * s, 150 * s
    c.rect(x - w, y - h, x + w, y + h, fill=PHONE, w=6, r=18 * s)
    sx0, sy0, sx1, sy1 = x - w + 12 * s, y - h + 26 * s, x + w - 12 * s, y + h - 26 * s
    c.rect(x - 18 * s, y - h + 10 * s, x + 18 * s, y - h + 16 * s, fill=(70, 70, 84), w=0)
    if mode == "dark":
        c.rect(sx0, sy0, sx1, sy1, fill=SCREEN_D, w=0)
        g = (t * 0.6) % 1.0                              # glare stripe sliding down the black glass
        gy = lerp(sy0 + 10 * s, sy1 - 40 * s, g)
        c.rect(sx0 + 10 * s, gy, sx1 - 10 * s, gy + 14 * s, fill=(80, 86, 110), w=0)
        c.rect(sx0 + 10 * s, gy + 24 * s, sx1 - 40 * s, gy + 32 * s, fill=(66, 72, 96), w=0)
        c.rect(sx0 + 12 * s, sy0 + 12 * s, sx0 + 22 * s, sy0 + 60 * s, fill=(90, 96, 124), w=0)
        return
    c.rect(sx0, sy0, sx1, sy1, fill=SCREEN if mode == "on" else (250, 240, 236), w=0)
    if mode == "on":
        wifi(c, x, y - 10 * s, 0.9 * s, col=WHITE)
        for k in range(8):                                # spinning loader
            a = k / 8 * 2 * math.pi + t * 6
            on = (k + int(t * 8)) % 8 < 3
            c.rect(x + 34 * s * math.cos(a) - 5 * s, y + 80 * s + 34 * s * math.sin(a) - 5 * s,
                   x + 34 * s * math.cos(a) + 5 * s, y + 80 * s + 34 * s * math.sin(a) + 5 * s,
                   fill=WHITE if on else (90, 160, 220), w=0)
    else:
        wifi(c, x, y - 10 * s, 0.9 * s, col=(200, 200, 210))
        c.line([(x - 46 * s, y - 70 * s), (x + 46 * s, y + 40 * s)], fill=RED, w=16 * s)
        c.line([(x + 46 * s, y - 70 * s), (x - 46 * s, y + 40 * s)], fill=RED, w=16 * s)

def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def pill(c, u, txt, x, y, col=WHITE, fg=INK, sz=40):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) / 2 + 36
    c.rect(x - wdt * q, y - 42 * q, x + wdt * q, y + 42 * q, fill=col, w=6, r=18)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=fg, sw=0)

def bubble(c, u, txt, x, y, sz=34, tail=-1):
    """Speech bubble centred at (x, y); tail points down-left (tail=-1) or down-right (tail=1)."""
    if u <= 0: return
    q = back(u / 0.3)
    bw = c.tw(txt, sz) / 2 + 34
    c.rect(x - bw * q, y - 46 * q, x + bw * q, y + 46 * q, fill=WHITE, w=6, r=20)
    tx = x + tail * 30
    c.poly([(tx - 16, y + 42 * q), (tx + 16, y + 42 * q), (tx + tail * 40, y + 90 * q)], fill=WHITE, w=0)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=INK, sw=0)

def countdown(c, t, t0, step, y=640):
    u = t - t0
    if u < 0: return
    n = 3 - int(u / step)
    if n < 1: return
    v = (u % step) / step
    p = back(v / 0.4)
    c.rect(540 - 130 * p, y - 130 * p, 540 + 130 * p, y + 130 * p, fill=RED, w=10, r=130 * p)
    if p > 0.6: c.text(str(n), 540, y + 4, 130, fill=WHITE, sw=12)

def confetti(c, t, t0, n=46, seed=5):
    u = t - t0
    if u <= 0: return
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(40, 1040) + 40 * math.sin(u * 4 + k)
        y = 300 - rnd.uniform(0, 400) + u * rnd.uniform(380, 640)
        if y > FLOOR - 10: continue
        col = (YEL, RED, GRN, BLUE, (255, 120, 200))[k % 5]
        c.rect(x - 9, y - 6, x + 9, y + 6, fill=col, w=0)

def street(c, night=False):
    """Pavement with a kerb line and a few low buildings in the back."""
    for k, (bx, bw, bh, col) in enumerate(((-20, 260, 520, (200, 140, 110)), (250, 230, 380, (150, 170, 200)),
                                           (490, 300, 600, (210, 190, 150)), (800, 300, 440, (170, 140, 180)))):
        if night: col = tuple(int(v * 0.55) for v in col)
        c.rect(bx, FLOOR - 120 - bh, bx + bw, FLOOR - 120, fill=col, w=6)
        for r in range(int(bh / 110)):
            for q in range(int(bw / 90)):
                wx = bx + 30 + q * 90; wy = FLOOR - 120 - bh + 40 + r * 110
                lit = night and (r + q + k) % 3 != 0
                c.rect(wx, wy, wx + 46, wy + 60, fill=(255, 220, 120) if lit else (120, 170, 210), w=4)
    c.rect(-10, FLOOR - 120, W + 10, FLOOR, fill=(186, 184, 178), w=6)           # pavement
    for k in range(7): c.line([(k * 170 + 40, FLOOR - 120), (k * 170 - 10, FLOOR)], fill=(160, 158, 152), w=4)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(80, 80, 90), w=6)                  # road
    for k in range(5): c.rect(k * 260 + 40, FLOOR + 160, k * 260 + 180, FLOOR + 180, fill=(230, 230, 230), w=0)

def lamppost(c, x, top=560):
    c.rect(x - 34, FLOOR - 20, x + 34, FLOOR, fill=(60, 64, 76), w=5)
    c.rect(x - 12, top, x + 12, FLOOR - 20, fill=(70, 76, 90), w=5)
    c.rect(x - 12, top - 10, x + 90, top + 12, fill=(70, 76, 90), w=5)
    c.rect(x + 56, top + 12, x + 110, top + 40, fill=(255, 236, 150), w=5, r=6)

def dizzy(c, x, y, t):
    for k in range(4):
        a = t * 6 + k * math.pi / 2
        sx, sy = x + 70 * math.cos(a), y + 22 * math.sin(a)
        c.poly([(sx, sy - 16), (sx + 6, sy - 5), (sx + 17, sy - 5), (sx + 8, sy + 3), (sx + 11, sy + 15),
                (sx, sy + 8), (sx - 11, sy + 15), (sx - 8, sy + 3), (sx - 17, sy - 5), (sx - 6, sy - 5)], fill=YEL, w=3)

def bird(c, x, y, t, flap=True, s=1.0, flip=False):
    """Small round pixel bird (blue, orange beak) centred on its feet at (x, y)."""
    d = -1 if flip else 1; k = s
    c.rect(x - 8 * k, y - 8 * k, x - 4 * k, y, fill=(240, 150, 40), w=0)
    c.rect(x + 4 * k, y - 8 * k, x + 8 * k, y, fill=(240, 150, 40), w=0)
    c.ell(x, y - 34 * k, 34 * k, 28 * k, fill=(90, 160, 230), w=5)
    c.ell(x + d * 4 * k, y - 26 * k, 18 * k, 14 * k, fill=(250, 240, 220), w=0)
    c.rect(x + d * 12 * k - 5, y - 50 * k, x + d * 12 * k + 5, y - 40 * k, fill=INK, w=0)
    c.poly([(x + d * 30 * k, y - 44 * k), (x + d * 50 * k, y - 38 * k), (x + d * 30 * k, y - 32 * k)], fill=(240, 150, 40), w=3)
    wy = (-24 if (flap and int(t * 14) % 2) else 4) * k
    c.poly([(x - d * 6 * k, y - 38 * k), (x - d * 46 * k, y - 38 * k + wy), (x - d * 10 * k, y - 22 * k)], fill=(60, 120, 200), w=4)

def fish(c, x, y, t, col=(255, 160, 60), s=1.0, flip=False):
    d = -1 if flip else 1; k = s
    c.ell(x, y, 40 * k, 24 * k, fill=col, w=5)
    tw = 8 * math.sin(t * 10)
    c.poly([(x - d * 34 * k, y), (x - d * 66 * k, y - 22 * k + tw), (x - d * 66 * k, y + 22 * k + tw)], fill=col, w=4)
    c.rect(x + d * 20 * k - 5, y - 10 * k - 5, x + d * 20 * k + 5, y - 10 * k + 5, fill=INK, w=0)

def mask(c, x, feet, t):
    """Snorkel mask on Bolto's face + snorkel tube + rising bubbles."""
    y = feet - 200
    c.rect(x - 60, y - 26, x + 56, y + 24, fill=(255, 200, 60), w=6, r=14)
    c.rect(x - 50, y - 18, x + 46, y + 14, fill=(170, 230, 255), w=0, r=10)
    c.rect(x - 40, y - 14, x - 24, y - 4, fill=WHITE, w=0)
    c.rect(x + 54, y - 110, x + 72, y + 30, fill=(255, 120, 60), w=5)
    for k in range(5):
        u = (t * 0.7 + k / 5) % 1
        bx = x + 64 + 16 * math.sin(t * 3 + k); by = y - 120 - u * 520
        r = 8 + 8 * u
        c.ell(bx, by, r, r, fill=None, ol=WHITE, w=4)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: Bolto holds his phone, the wifi icon shatters into the ground, screen goes black: MIRROR
    c = sky(t); px.ground(c, FLOOR)
    t_off = 0.2 * dur; t_dark = 0.5 * dur
    arms = ((8, 0), (88, 4))
    hx, hy = hand_pos(BX, FLOOR, *arms[1])
    pxx, pyy = hx + 96, hy - 60
    if t < t_off:
        bolto_anim(c, BX, FLOOR, t, arms=arms, talk=True, look=1, mouth="smile")
        phone(c, pxx, pyy, 1.3, "on", t)
        wifi(c, pxx, pyy - 330 + 8 * math.sin(t * 4), 1.4, col=WHITE)
    else:
        u = t - t_off
        if t < t_dark:
            hp, sq, st = hop(t, t_off, air=0.32, h=70)
            bolto_anim(c, BX, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=1, mouth="o", jump=1.0 if st == "air" else 0.0)
            phone(c, pxx, pyy - hp, 1.3, "x", t)
        else:
            bolto_anim(c, BX, FLOOR, t, arms=arms if (t - t_dark) < 0.5 else "shrug", talk=True, look=1, mouth="o")
            if (t - t_dark) < 0.5: phone(c, pxx, pyy, 1.3, "dark", t)
            else: phone(c, 760, 760 + 10 * math.sin(t * 3), 1.5, "dark", t)       # held up like a mirror, floats
        # the wifi icon falls and shatters into pixel bits
        if u < 0.45:
            wifi(c, pxx, lerp(pyy - 330, FLOOR - 30, (u / 0.45) ** 2), 1.4, col=WHITE)
        else:
            rnd = random.Random(3)
            for k in range(16):
                vx = rnd.uniform(-360, 360); vy = rnd.uniform(-520, -200); v = u - 0.45
                bx = pxx + vx * v; by = FLOOR - 30 + vy * v + 1400 * v * v
                if by < FLOOR - 8: c.rect(bx - 9, by - 9, bx + 9, by + 9, fill=WHITE, w=3)
                else: c.rect(bx - 9, FLOOR - 18, bx + 9, FLOOR, fill=WHITE, w=3) if abs(vx) < 300 else None
    if t < t_off: title(c, t - 0.2, "WIFI?", y=200, col=WHITE, fg=INK)
    elif t < t_dark: stamp(c, t - t_off - 0.3, "NO INTERNET!", y=210, col=RED, fg=WHITE, sz=60)
    else:
        stamp(c, t - t_dark - 0.4, "A MIRROR.", y=300, col=YEL, fg=INK, sz=64)
    c.shake(t, t_off + 0.45, dur=0.35, amp=18)
    z = 1.0 + 0.15 * ease((t - t_dark - 0.5) / 0.25) if t > t_dark + 0.5 else 1.0
    c.shake(t, t_dark + 0.5, dur=0.3, amp=10, zoom=z, fx=560, fy=900)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

PEEPS = [  # x0, speed, shirt, hair, style
    (-100, 330, (240, 110, 110), (40, 32, 30), "short"),
    (500, -300, (110, 200, 140), (230, 190, 90), "long"),
    (900, 360, (250, 220, 110), (60, 40, 30), "short"),
    (200, -280, (160, 130, 230), (30, 30, 36), "long"),
]

def s2(t, dur):  # crowd running around in panic holding dead phones; 6 BILLION; 3 of 4 people icons go red
    c = sky(t, kind="day"); street(c)
    t_meter = 0.42 * dur
    for k, (x0, v, shirt, hair, style) in enumerate(PEEPS):
        x = (x0 + v * t + 160) % 1400 - 160
        y = FLOOR - 40 + (k % 2) * 70
        person(c, x, y, t, shirt=shirt, hair=hair, style=style, arms="up" if k % 2 else "flail", walk=abs(v * t) / 120,
               flip=v < 0, talk=True, mouth="o", s=0.9)
        phone(c, x + (36 if v > 0 else -36), y - 300 - 10 * abs(math.sin(t * 8 + k)), 0.4, "x", t)
    bolto_anim(c, 540, FLOOR + 60, t, arms="flail", talk=True, look=0, mouth="o")
    stamp(c, t - 0.1, "6 BILLION", y=200, col=YEL, fg=INK, sz=64)
    pill(c, t - 0.5, "OFFLINE!", 540, 330, col=RED, fg=WHITE, sz=46)
    if t > t_meter:     # four little humans, 3 turn red with an X
        u = t - t_meter
        q = back(u / 0.3)
        c.rect(540 - 400 * q, 500 - 110 * q, 540 + 400 * q, 500 + 110 * q, fill=WHITE, w=6, r=24)
        if q > 0.8:
            for k in range(4):
                ix = 270 + k * 180; red = k < 3 and u > 0.4 + k * 0.25
                col = RED if red else (150, 150, 160)
                c.ell(ix, 450, 28, 28, fill=col, w=5)
                c.rect(ix - 40, 486, ix + 40, 570, fill=col, w=5, r=16)
                if red:
                    c.line([(ix - 22, 500), (ix + 22, 550)], fill=WHITE, w=8); c.line([(ix + 22, 500), (ix - 22, 550)], fill=WHITE, w=8)
        if u > 1.4: pill(c, u - 1.4, "3 OUT OF 4", 540, 680, col=RED, fg=WHITE, sz=46)
    c.shake(t, t_meter + 1.4, dur=0.3, amp=12, zoom=1.0 + 0.12 * ease((t - t_meter - 1.4) / 0.25) if t > t_meter + 1.4 else 1.0, fx=540, fy=600)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # no maps: walks to a stranger, LEFT? RIGHT? shrug, walks off, BONK on a lamppost
    c = sky(t, kind="day"); street(c)
    lamppost(c, 175)
    SX = 820
    t_arr = 1.1; t_l = 1.5; t_r = 2.3; t_go = 0.68 * dur; t_bonk = t_go + 0.9
    # stranger: points left, then right, then shrugs
    s_arms = "talk" if t < t_l else ("point" if t < t_r else ("point_r" if t < t_go - 0.2 else "shrug"))
    if s_arms == "point_r": s_arms = ((88, 4), (8, 0))     # flip=True swaps arms: this points screen-right
    person(c, SX, FLOOR, t, shirt=(90, 180, 200), pants=(70, 60, 50), hair=(80, 50, 30), arms=s_arms, flip=True,
           talk=t_l - 0.1 < t < t_go, mouth="line", style="short")
    if t < t_arr:
        a = ease(t / t_arr); x = lerp(-80, 560, a)
        bolto_anim(c, x, FLOOR, t, walk=(x + 80) / 140, arms="talk", talk=True, look=1, mouth="smile")
    elif t < t_go:
        bolto_anim(c, 560, FLOOR, t, arms="talk" if t < t_l else ("shrug" if t > t_r + 0.6 else "point"), talk=True,
                   look=1, mouth="o" if t > t_r else "smile")
        if t < t_l: bubble(c, t - t_arr, "WHERE IS...?", 470, 770, sz=32, tail=1)
    elif t < t_bonk:
        a = (t - t_go) / (t_bonk - t_go); x = lerp(560, 240, a)
        bolto_anim(c, x, FLOOR, t, walk=(560 - x) / 140, flip=True, arms="swing", talk=True, mouth="smile")
    else:
        u = t - t_bonk
        x = 240 + 30 * ease(u / 0.2)
        bolto_anim(c, x, FLOOR, t, flip=True, arms="cover", talk=True, mouth="o", squash=(1.15, 0.85) if u < 0.15 else None)
        dizzy(c, x - 10, FLOOR - 330, t)
        if u < 0.6: c.text("BONK!", 300, 640, 64, fill=YEL, sw=10)
    if t_l < t < t_r: bubble(c, t - t_l, "LEFT!", SX + 40, 770, tail=-1)
    elif t_r <= t < t_go: bubble(c, t - t_r, "RIGHT!", SX + 30, 770, tail=-1)
    if t < t_l: title(c, t - 0.1, "NO MAPS", y=200, col=RED, fg=WHITE)
    elif t > t_bonk + 0.3: stamp(c, t - t_bonk - 0.3, "CAVEMAN MODE", y=300, col=(150, 100, 60), fg=WHITE, sz=54)
    c.shake(t, t_bonk, dur=0.4, amp=20, zoom=1.0 + 0.3 * ease((t - t_bonk) / 0.2) * (1 - ease((t - t_bonk - 0.6) / 0.3)) if t > t_bonk else 1.0, fx=540, fy=900)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def cable(c, y, t, x0=-20, x1=W + 20):
    c.rect(x0, y - 22, x1, y + 22, fill=(40, 40, 52), w=6, r=20)
    c.line([(x0, y - 8), (x1, y - 8)], fill=(80, 84, 104), w=6)
    for k in range(10):                                        # glowing data blips racing along it
        bx = (k * 130 + t * 520) % (x1 - x0 + 120) + x0 - 60
        c.rect(bx - 16, y - 10, bx + 16, y + 10, fill=YEL if k % 2 else (120, 255, 200), w=0)

def s4(t, dur):  # plot twist: not the sky -> under the sea; Bolto walks the seabed in a mask, the glowing cable
    under = t > 0.28 * dur
    t_sw = 0.28 * dur
    if not under:
        c = sky(t, kind="day"); px.ground(c, FLOOR)
        for k in range(5): wifi(c, 160 + k * 190, 520 + 30 * math.sin(t * 3 + k), 0.9, col=WHITE)
        bolto_anim(c, 540, FLOOR, t, arms="up", talk=True, look=0, mouth="smile")
        title(c, t - 0.1, "IN THE SKY?", y=200)
        if t > t_sw - 0.5: c.text("NOPE!", 540, 760, 80, fill=RED, sw=12)
    else:
        u = t - t_sw
        c = sky(t, kind="underwater")
        c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(214, 196, 140), w=6)                        # sand
        for k in range(9): c.rect(k * 130 + 20, FLOOR + 50 + (k % 3) * 60, k * 130 + 44, FLOOR + 62 + (k % 3) * 60, fill=(190, 170, 116), w=0)
        for k, sx in enumerate((90, 980)):                                                     # seaweed
            for j in range(5):
                sw = 14 * math.sin(t * 2 + j * 0.8 + k)
                c.rect(sx + sw - 14, FLOOR - 70 - j * 70, sx + sw + 14, FLOOR - j * 70, fill=(60, 170, 90), w=5, r=8)
        fish(c, (t * 160) % 1400 - 160, 420, t, s=1.0)
        fish(c, 1200 - (t * 120) % 1400, 600, t, col=(250, 220, 90), s=0.8, flip=True)
        cable(c, FLOOR + 70, t)
        walk_d = min(u, 1.6) * 110
        x = 300 + walk_d
        bolto_anim(c, x, FLOOR, t, walk=walk_d / 140 if u < 1.6 else None, talk=True, look=1,
                   arms="swing" if u < 1.6 else ("point" if u < 2.8 else "pump"), mouth="grin")
        mask(c, x, FLOOR, t)
        stamp(c, u - 0.2, "SEA FLOOR!", y=200, col=BLUE, fg=WHITE, sz=60)
        if u > 1.4: pill(c, u - 1.4, "CABLES!", 820, 1060, col=YEL, fg=INK, sz=40)
        if u > 2.4: pill(c, u - 2.4, "ALMOST ALL OF IT", 540, 340, col=WHITE, fg=INK, sz=38)
    c.shake(t, t_sw, dur=0.4, amp=16, zoom=1.0 + 0.25 * (1 - ease((t - t_sw) / 0.6)) if t > t_sw else 1.0, fx=540, fy=1250)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def apps_down(c, t, x, y, k):
    """Generic app tile (no real logo): coloured rounded square that wobbles with a red X and a sad face."""
    col = ((70, 110, 220), (60, 190, 100), (220, 80, 160))[k]
    wob = 6 * math.sin(t * 8 + k)
    c.rect(x - 70, y - 70 + wob, x + 70, y + 70 + wob, fill=col, w=6, r=26)
    for sx in (-24, 24): c.rect(x + sx - 8, y - 22 + wob, x + sx + 8, y - 6 + wob, fill=WHITE, w=0)
    c.arc(x, y + 40 + wob, 26, 14, 200, 340, fill=WHITE, w=7)
    c.ell(x + 62, y - 62 + wob, 28, 28, fill=RED, w=5)
    c.text("X", x + 62, y - 60 + wob, 30, fill=WHITE, sw=0)

def s5(t, dur):  # 2021: three app tiles go down; "6 HOURS"; guess 3-2-1; 70 MILLION, a stampede of tiny people
    c = sky(t, kind="dusk_city"); street(c, night=True)
    t_cd = 0.5 * dur; step = 0.09 * dur; t_rev = t_cd + 3 * step
    if t < t_cd:
        title(c, t - 0.05, "2021", y=200, col=WHITE, fg=INK)
        for k in range(3):
            q = back((t - 0.4 - k * 0.25) / 0.3)
            if q > 0: apps_down(c, t, 260 + k * 280, 470 + (1 - q) * 300, k)
        pill(c, t - 1.4, "DOWN 6 HOURS", 540, 700, col=RED, fg=WHITE, sz=44)
        if t > t_cd - 1.4: pill(c, t - t_cd + 1.4, "GUESS FIRST!", 540, 830, col=YEL, fg=INK, sz=40)
    else:
        countdown(c, t, t_cd, step, y=560)
        if t < t_rev: pill(c, t - t_cd, "HOW MANY JOINED?", 540, 230, col=WHITE, fg=INK, sz=38)
    if t >= t_rev:
        u = t - t_rev
        stamp(c, u, "70 MILLION!", y=330, col=YEL, fg=INK, sz=70)
        pill(c, u - 0.4, "IN 1 DAY!", 540, 480, col=WHITE, fg=INK, sz=44)
        confetti(c, t, t_rev)
        for k in range(14):                      # stampede of tiny people running right
            rx = (k * 97 + u * 700) % 1300 - 160
            person(c, rx, FLOOR - 70 + (k % 3) * 30, t + k, shirt=((240, 110, 110), (110, 200, 140), (250, 220, 110), (160, 130, 230))[k % 4],
                   hair=(40, 32, 30), arms="up", walk=(k * 97 + u * 700) / 90, s=0.45, mouth="o")
    if t < t_cd:
        bolto_anim(c, 210, FLOOR, t, arms="talk" if t < 1.4 else "point", talk=True, look=1, mouth="smile")
    elif t < t_rev:
        arms, mouth = (("point", "o") if int((t - t_cd) / step) % 2 else ("pump", "grin"))
        bolto_anim(c, 210, FLOOR, t, arms=arms, talk=True, look=1, mouth=mouth)
    else:
        hp, sq, st = hop(t, t_rev, air=0.42, h=140)
        bolto_anim(c, 210, FLOOR - hp, t, squash=sq, arms="up" if st == "air" else "cover", talk=True, look=1,
                   mouth="o", jump=1.0 if st == "air" else 0.0)
    z = 1.0 + 0.25 * ease((t - t_rev) / 0.25) * (1 - ease((t - t_rev - 1.0) / 0.4)) if t > t_rev else 1.0
    c.shake(t, t_rev, dur=0.4, amp=18, zoom=z, fx=540, fy=420)
    c.shake(t, t_rev + 0.14 + 0.42, dur=0.2, amp=10) if t > t_rev + 0.56 else None
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # golden park: Bolto walks out, bends to touch grass, a bird flies in and lands on his head; hop
    c = sky(t, kind="golden")
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(96, 170, 80), w=6)
    for k in range(18): c.rect(k * 64 + 10, FLOOR - 16 - (k % 3) * 6, k * 64 + 22, FLOOR, fill=(70, 140, 60), w=0)
    for tx in (150, 930):                                                   # two trees
        c.rect(tx - 22, FLOOR - 300, tx + 22, FLOOR, fill=(130, 86, 56), w=5)
        c.ell(tx, FLOOR - 380, 120, 110, fill=(70, 150, 70), w=6)
        c.ell(tx - 40, FLOOR - 420, 60, 50, fill=(96, 176, 86), w=0)
    t_walk = 1.1; t_touch = t_walk; t_bird = 0.45 * dur; t_land = t_bird + 1.0; t_hop = 0.78 * dur
    if t < t_walk:
        x = lerp(-80, 500, ease(t / t_walk))
        bolto_anim(c, x, FLOOR, t, walk=(x + 80) / 140, arms="swing", talk=True, look=1, mouth="smile")
        hx = None
    else:
        x = 500
        if t < t_bird:
            sq = (1.06, 0.9) if t < t_bird - 0.3 else None
            bolto_anim(c, x, FLOOR, t, squash=sq, arms=((8, 0), (30, 0)) if t < t_bird - 0.3 else "talk", talk=True,
                       look=1, mouth="grin")
            if t < t_bird - 0.3:                      # little grass sparkle where he touches it
                for k in range(3):
                    a = t * 5 + k * 2
                    c.rect(x + 80 + 30 * math.cos(a) - 6, FLOOR - 20 + 14 * math.sin(a) - 6, x + 80 + 30 * math.cos(a) + 6, FLOOR - 20 + 14 * math.sin(a) + 6, fill=YEL, w=0)
        else:
            hp, sq, st = hop(t, t_hop, air=0.4, h=110)
            arms = "talk" if t < t_land else ("up" if st == "air" else ("pump" if st in ("land", "after") else "hips"))
            bolto_anim(c, x, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=0 if t > t_land else 1,
                       mouth="grin", jump=1.0 if st == "air" else 0.0)
            head = FLOOR - hp - 300
            if t < t_land:
                a = ease((t - t_bird) / (t_land - t_bird))
                bird(c, lerp(1150, x, a), lerp(380, head, a) - 80 * math.sin(a * math.pi), t, flap=True, flip=True, s=1.5)
            else:
                bird(c, x + 4, head, t, flap=st == "air", flip=True, s=1.5)
                if t < t_land + 0.8: c.text("CHIRP!", x + 170, head - 70, 40, fill=WHITE, sw=8)
    if t < t_bird: title(c, t - t_walk, "TOUCH GRASS", y=200, col=GRN, fg=WHITE)
    else: stamp(c, t - t_land - 0.3, "NEW FRIEND!", y=300, col=YEL, fg=INK, sz=60)
    if t > t_hop + 0.5: pill(c, t - t_hop - 0.5, "NOT BAD!", 540, 440, col=WHITE, fg=INK, sz=44)
    c.shake(t, t_hop + 0.14 + 0.4, dur=0.25, amp=12, zoom=1.0 + 0.2 * ease((t - t_land) / 0.3) if t > t_land else 1.0, fx=500, fy=FLOOR - 250)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # the question: dead phone hovering, Bolto points at viewer, comment card YES / NO
    c = sky(t); px.ground(c, FLOOR)
    phone(c, 820, 900 + 14 * math.sin(t * 3), 1.1, "x", t)
    arms = "point" if t < 0.3 * dur else ("shrug" if t < 0.65 * dur else "hips")
    bolto_anim(c, BX, FLOOR, t, arms=arms, talk=True, look=1 if t < 0.3 * dur else 0, mouth="grin")
    if t < 0.3 * dur: stamp(c, t - 0.1, "24H OFFLINE?", y=230, col=RED, fg=WHITE, sz=56)
    else: comment_ask(c, t - 0.3 * dur, "YES", "NO", "COULD YOU?", y=420)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # outro: BOLTO logo, big Bolto hops, wifi fans + phones orbit, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    obs = [(540 + 380 * math.sin(ang + k * math.pi), 820 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi), k) for k in range(2)]
    def draw(x, y, k):
        if k == 0: phone(c, x, y, 0.5, "on", t)
        else: wifi(c, x, y + 40, 1.0, col=YEL)
    for x, y, d, k in obs:
        if d < 0: draw(x, y, k)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d, k in obs:
        if d >= 0: draw(x, y, k)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    d = durs
    # s1: loader blips, glass shatter + thump, sad descending notes, mirror ding
    t_off = 0.2 * d[0]; t_dark = 0.5 * d[0]
    for j in range(int(t_off / 0.15)): put(L.blip(), S[0] + j * 0.15, 0.5)
    put(L.seq([784, 622, 523, 392], 0.08, 0.2), S[0] + t_off, 0.8); put(L.jump(), S[0] + t_off + 0.02, 0.4)
    put(L.crack(), S[0] + t_off + 0.45, 1.0); put(L.thump(), S[0] + t_off + 0.45, 0.9)
    for j in range(6): put(L.pop(), S[0] + t_off + 0.47 + j * 0.05, 0.4)
    put(L.tone(500, 120, 0.7, 0.4) * 0.5, S[0] + t_dark, 0.7)
    put(L.whoosh(0.3), S[0] + t_dark + 0.45, 0.6); put(L.ding(1760), S[0] + t_dark + 0.6, 0.7)
    # s2: running footsteps, alarm beeps, people icons popping red, stamp thump
    for j in range(int(d[1] / 0.18)): put(L.thump() * 0.25, S[1] + j * 0.18, 0.3)
    for j in range(6): put(L.sq(1200 if j % 2 else 900, 0.12, 0.2), S[1] + 0.1 + j * 0.2, 0.5)
    put(L.thump(), S[1] + 0.1, 0.8)
    t_m = 0.42 * d[1]
    put(L.pop(), S[1] + t_m, 0.8)
    for k in range(3): put(L.sq(300, 0.12, 0.25), S[1] + t_m + 0.4 + k * 0.25, 0.7)
    put(L.boom(), S[1] + t_m + 1.4, 0.5)
    # s3: footsteps, bubble pops, walk away, BONK
    for j in range(4): put(L.thump() * 0.35, S[2] + 0.1 + j * 0.27, 0.5)
    put(L.pop(), S[2] + 1.1, 0.7); put(L.pop(), S[2] + 1.5, 0.7); put(L.pop(), S[2] + 2.3, 0.7)
    t_go = 0.68 * d[2]; t_bonk = t_go + 0.9
    for j in range(3): put(L.thump() * 0.35, S[2] + t_go + 0.1 + j * 0.27, 0.5)
    put(L.thump(), S[2] + t_bonk, 1.0); put(L.ding(660), S[2] + t_bonk, 0.8); put(L.crack(), S[2] + t_bonk + 0.02, 0.4)
    put(L.seq([1047, 1319, 1047, 1319], 0.1, 0.12), S[2] + t_bonk + 0.2, 0.5)
    # s4: NOPE buzzer, big splash dive, bubbles, data zips, power-up
    t_sw = 0.28 * d[3]
    put(L.sq(160, 0.35, 0.25), S[3] + t_sw - 0.5, 0.6)
    put(L.splash(), S[3] + t_sw, 1.0); put(L.gush(0.8) * 0.5, S[3] + t_sw, 0.7); put(L.whoosh(0.4), S[3] + t_sw - 0.1, 0.6)
    for j in range(int((d[3] - t_sw) / 0.22)): put(L.bubble(), S[3] + t_sw + 0.2 + j * 0.22, 0.4)
    for j in range(4): put(L.zip_(0.2), S[3] + t_sw + 0.8 + j * 0.6, 0.4)
    put(L.pop(), S[3] + t_sw + 1.4, 0.7); put(L.powerup(), S[3] + t_sw + 2.4, 0.6)
    # s5: tiles pop + sad buzz, countdown beeps, reveal fanfare, stampede footsteps
    for k in range(3): put(L.pop(), S[4] + 0.4 + k * 0.25, 0.7); put(L.sq(180, 0.15, 0.2), S[4] + 0.5 + k * 0.25, 0.5)
    put(L.thump(), S[4] + 1.4, 0.6)
    t_cd = 0.5 * d[4]; step = 0.09 * d[4]; t_rev = t_cd + 3 * step
    for k in range(3): put(L.sq(880, 0.12, 0.25), S[4] + t_cd + k * step, 0.8)
    put(L.seq([523, 659, 784, 1047, 784, 1047], 0.09, 0.2), S[4] + t_rev, 0.8); put(L.boom(), S[4] + t_rev, 0.5)
    for j in range(8): put(L.pop(), S[4] + t_rev + 0.1 + j * 0.13, 0.5)
    for j in range(int((d[4] - t_rev) / 0.12)): put(L.thump() * 0.2, S[4] + t_rev + j * 0.12, 0.3)
    put(L.jump(), S[4] + t_rev + 0.14, 0.6); put(L.thump(), S[4] + t_rev + 0.56, 0.7)
    # s6: footsteps, sparkle, bird chirps + wing flaps, landing, hop
    for j in range(4): put(L.thump() * 0.35, S[5] + 0.1 + j * 0.27, 0.5)
    put(L.chime(), S[5] + 1.2, 0.5)
    t_bird = 0.45 * d[5]; t_land = t_bird + 1.0; t_hop = 0.78 * d[5]
    for j in range(6): put(L.whoosh(0.12) * 0.4, S[5] + t_bird + j * 0.16, 0.4)
    for j in range(3): put(L.chirp(), S[5] + t_land + j * 0.2, 0.7)
    put(L.pop(), S[5] + t_land + 0.3, 0.7)
    put(L.jump(), S[5] + t_hop + 0.14, 0.6); put(L.thump(), S[5] + t_hop + 0.54, 0.7)
    # s7: stamp slam, card pop
    put(L.thump(), S[6] + 0.1, 0.9); put(L.crack(), S[6] + 0.12, 0.4)
    put(L.pop(), S[6] + 0.3 * d[6], 0.9); put(L.chime(), S[6] + 0.3 * d[6] + 0.1, 0.5)
    # s8: outro landing
    put(L.jump(), S[7] + 0.55, 0.6); put(L.thump(), S[7] + 1.09, 0.6)
