"""Episode 18: MYTH OR TRUE - Can you see the Great Wall of China from space?
(hook on the wall at sunset: MYTH OR TRUE? guess now 3-2-1 -> Bolto bets his lunch, climbs into a homemade rocket,
 blast-off, BAD IDEA -> 400 km up in a fishbowl helmet with binoculars: NOPE, NOTHING -> MYTH! super long, but end-on
 the wall is only 6 m wide, same color as the land -> like spotting a pencil from half a kilometer away -> 2003, a
 suited astronaut at a porthole (Yang Liwei, face hidden by the visor): didn't see it -> what you CAN see: city lights
 at night; from the Moon (low-gravity hop): zero buildings -> what did you guess? myth / true, a friend eats Bolto's
 lunch -> outro)
Facts (checked 2026-12-09):
- Most of the Great Wall is less than 20 feet (6 m) wide; low orbits like the ISS are about 400 km (250 miles) up
  (Live Science, "Is the Great Wall of China really visible from space?").
- Scale: 6 m seen from 400 km = 1.5e-5 of the distance; a 7 mm pencil at that ratio is ~470 m away -> "a pencil from
  half a kilometer away". The wall is built from local earth and stone, so it blends with the land around it
  (NASA, "China's Wall Less Great in View from Space", 2005).
- China's first astronaut, Yang Liwei (Shenzhou 5, October 2003): "The Earth looked very beautiful from space, but I
  did not see our Great Wall" (BBC Sky at Night; NASA; Scientific American).
- From low Earth orbit the most visible human features are city lights at night (NASA). From the Moon: "No man-made
  object is visible at this scale" (Apollo 12 astronaut Alan Bean, quoted by NASA).
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, big_x, title as _title
from rig import bolto_anim, hop
from people import person
from props import rocket, earth

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)

OUT = "bolto_18_great_wall"
VOICE = [
 "Myth or true: you can see the Great Wall of China from space! Guess now! Three, two, one!",
 "Bolto bets his lunch on true and blasts off. Bad idea.",
 "Four hundred kilometers up, he looks down and sees... nope. Nothing!",
 "Myth! It's super long, but mostly under six meters wide, and the same color as the land.",
 "From space, that's like spotting a pencil from half a kilometer away. Good luck!",
 "In two thousand three, China's first astronaut, Yang Liwei, looked too. He didn't see it!",
 "What can you see? City lights at night! From the Moon? Not one building.",
 "So, what did you guess? Myth or true? Be honest. Bolto lost his lunch!",
 "Follow Bolto for more!",
]
CAP = [
 "Myth or true: you can see the Great Wall of China from space! Guess now! 3, 2, 1!",
 "Bolto bets his lunch on TRUE and blasts off. Bad idea.",
 "400 kilometers up, he looks down and sees... nope. Nothing!",
 "MYTH! It's super long, but mostly under 6 meters wide, and the same color as the land.",
 "From space, that's like spotting a pencil from half a kilometer away. Good luck!",
 "In 2003, China's first astronaut, Yang Liwei, looked too. He didn't see it!",
 "What CAN you see? City lights at night! From the Moon? Not one building.",
 "So, what did you guess? Myth or true? Be honest. Bolto lost his lunch!",
 "Follow Bolto for more!",
]
KEY = {"myth", "true:", "great", "wall", "space!", "guess", "now!", "3,", "2,", "1!", "lunch", "true", "off.",
       "bad", "idea.", "400", "kilometers", "nope.", "nothing!", "myth!", "long,", "6", "meters", "wide,", "color",
       "land.", "pencil", "half", "kilometer", "luck!", "2003,", "astronaut,", "yang", "liwei,", "didn't", "it!", "looked",
       "can", "city", "lights", "night!", "moon?", "building.", "guess?", "true?", "honest.", "lunch!", "more!"}
STILLS = [1.0, 1.0, 0.5, 2.0, 1.0, 1.0, 1.2, 1.2, 0.3]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
ORANGE = (255, 150, 50)
FLOOR = 1250
HEAD = 215          # Bolto's head centre is about this far above his feet (scale 1)
EARTHY = (196, 150, 96); EARTHY_D = (160, 118, 72)

# ---------------- small helpers ----------------
def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.9: c.text(txt, 540, y, sz, fill=fg, sw=0)

def pill(c, u, txt, x, y, col=WHITE, fg=INK, sz=40):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) / 2 + 36
    c.rect(x - wdt * q, y - 42 * q, x + wdt * q, y + 42 * q, fill=col, w=6, r=18)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=fg, sw=0)

def fishbowl(c, x, feet, scale=1):
    """Round glass space helmet over Bolto's head."""
    hy = feet - HEAD * scale
    c.ell(x, hy, 100 * scale, 100 * scale, fill=None, ol=(210, 236, 255), w=7)
    c.rect(x - 70 * scale, hy - 60 * scale, x - 52 * scale, hy - 30 * scale, fill=WHITE, w=0)
    c.rect(x - 80 * scale, hy + 86 * scale, x + 80 * scale, hy + 106 * scale, fill=(170, 176, 190), w=5)

def binoculars(c, x, feet, dx=26):
    ey = feet - HEAD - 6
    for bx in (x - 30 + dx, x + 30 + dx):
        c.rect(bx - 24, ey - 22, bx + 24, ey + 22, fill=(50, 54, 70), w=5, r=6)
        c.ell(bx + 18, ey, 8, 14, fill=(140, 200, 240), w=3)
    c.rect(x - 8 + dx, ey - 8, x + 8 + dx, ey + 8, fill=(50, 54, 70), w=4)

def sandwich(c, x, y, s=1.0):
    k = s
    c.rect(x - 60 * k, y + 6 * k, x + 60 * k, y + 26 * k, fill=(230, 180, 100), w=5, r=8 * k)
    c.rect(x - 64 * k, y - 4 * k, x + 64 * k, y + 8 * k, fill=(90, 190, 80), w=4)
    c.rect(x - 58 * k, y - 12 * k, x + 58 * k, y - 2 * k, fill=(220, 80, 70), w=0)
    c.rect(x - 60 * k, y - 34 * k, x + 60 * k, y - 10 * k, fill=(240, 196, 110), w=5, r=12 * k)

def pencil(c, x, base, h=160, w=22):
    """Pencil standing on its end in the ground: eraser on top, point down in the dirt."""
    c.rect(x - w / 2, base - h, x + w / 2, base - h + w, fill=(240, 140, 160), w=4)
    c.rect(x - w / 2, base - h + w, x + w / 2, base - h + w + 10, fill=(190, 196, 206), w=3)
    c.rect(x - w / 2, base - h + w + 10, x + w / 2, base, fill=YEL, w=4)
    c.line([(x, base - h + w + 14), (x, base - 4)], fill=(220, 170, 40), w=3)

def puff(c, x, y, r, col=(236, 232, 226)):
    c.ell(x, y, r, r * 0.8, fill=col, w=5)

# ---------------- the Great Wall ----------------
def hills(c, base, col=(150, 110, 90), t=0.0):
    pts = [(x, base - 150 - 90 * math.sin(x / 190 + 0.8) - 40 * math.sin(x / 70)) for x in range(-20, W + 40, 40)]
    c.poly([(-20, base + 10)] + pts + [(W + 40, base + 10)], fill=col, w=6)
    return pts

def wall_far(c, base, col=EARTHY, s=1.0):
    """The wall winding over the hills: blocky segments along a ridge line, with crenels and watchtowers."""
    def ry(x): return base - 120 * s - 80 * s * math.sin(x / 190 + 0.8) - 30 * s * math.sin(x / 70)
    step = 30
    for x in range(-30, W + 30, step):
        y0 = ry(x)
        c.rect(x, y0 - 34 * s, x + step, y0 + 6, fill=col, ol=None, w=0)
        if (x // step) % 2 == 0: c.rect(x + 6, y0 - 50 * s, x + step - 6, y0 - 34 * s, fill=col, ol=None, w=0)
        c.line([(x, y0 - 34 * s), (x + step, ry(x + step) - 34 * s)], fill=EARTHY_D, w=5)
    for tx in (150, 520, 900):
        y0 = ry(tx)
        c.rect(tx - 40 * s, y0 - 110 * s, tx + 40 * s, y0 + 4, fill=col, w=5)
        c.rect(tx - 48 * s, y0 - 124 * s, tx + 48 * s, y0 - 104 * s, fill=EARTHY_D, w=5)
        c.rect(tx - 12 * s, y0 - 80 * s, tx + 12 * s, y0 - 50 * s, fill=INK, w=0)

def wall_scene(c, t, kind="sunset"):
    hills(c, FLOOR - 60, col=(140, 96, 90) if kind == "sunset" else (170, 140, 96))
    wall_far(c, FLOOR - 60)
    c.rect(-10, FLOOR - 60, W + 10, FLOOR, fill=(186, 140, 96), w=6)
    px.ground(c, FLOOR)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: on a hill in front of the winding wall at sunset: MYTH OR TRUE? GUESS NOW! 3-2-1
    c = sky(t); wall_scene(c, t)
    t_guess = 0.5 * dur; tc = [0.62 * dur, 0.74 * dur, 0.86 * dur]
    arms = "up" if t < 0.25 * dur else ("point" if t < t_guess else ("pump" if int(t * 3) % 2 else "hips"))
    bolto_anim(c, 300, FLOOR, t, arms=arms, talk=True, look=1 if t < t_guess else 0, mouth="grin" if t < t_guess else "o")
    # a big "?" bounces over the wall
    qy = 640 + 20 * math.sin(t * 5)
    if t < t_guess: c.text("?", 760, qy, 160 * back((t - 0.2) / 0.4) if t > 0.2 else 0, fill=YEL, sw=14)
    title(c, t - 0.05, "MYTH OR TRUE?", y=260, col=YEL, fg=INK)
    if t > t_guess:
        pill(c, t - t_guess, "GUESS NOW!", 540, 420, col=WHITE, fg=INK, sz=48)
        n = sum(1 for x in tc if t > x)
        if n:
            u = t - tc[n - 1]
            r = 110 * back(u / 0.25)
            c.ell(760, 720, r, r, fill=RED if n == 3 else ORANGE, w=8)
            if r > 90: c.text(str(4 - n), 760, 724, 110, fill=WHITE, sw=10)
    for x in tc: c.shake(t, x, dur=0.2, amp=10)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # bet the lunch, hop into a homemade rocket, blast-off with a wobble: BAD IDEA
    c = sky(t, kind="day"); wall_scene(c, t, kind="day")
    RX = 720
    t_bet = 0.05; t_walk0 = 0.32 * dur; t_walk1 = 0.48 * dur; t_hop = t_walk1; air = 0.55
    t_launch = 0.68 * dur; t_bad = 0.86 * dur
    rise = 0.0 if t < t_launch else 1100 * ((t - t_launch) / (dur - t_launch)) ** 2
    wob = 0 if t < t_launch else 24 * math.sin(t * 18) * min(1, (t - t_launch) * 2)
    base = FLOOR - rise; rx = RX + wob
    top = base - 330
    # smoke on the ground after launch
    if t > t_launch:
        for k in range(6):
            u = min(1, (t - t_launch) / 0.8)
            puff(c, RX + (k - 2.5) * 70 * (0.6 + u), FLOOR - 30 - 20 * (k % 2), 50 + 40 * u)
    inside = False
    if t < t_walk0:
        bolto_anim(c, 260, FLOOR, t, arms="pump" if t > 0.6 else "talk", talk=True, look=1, mouth="grin")
        sandwich(c, 420, 800 + 8 * math.sin(t * 4), 1.0)
        pill(c, t - t_bet - 0.2, "BET: MY LUNCH", 540, 260, col=WHITE, fg=INK, sz=44)
        bx, by = None, None
    elif t < t_hop:
        x = lerp(260, 560, (t - t_walk0) / (t_walk1 - t_walk0))
        bolto_anim(c, x, FLOOR, t, walk=(x - 260) / 140, arms="down", talk=True, look=1, mouth="grin")
    else:
        u = t - t_hop
        if u < 0.14:
            bolto_anim(c, 560, FLOOR, t, squash=(1.12, 0.86), arms="down", talk=True, look=1)
        elif u < 0.14 + air:
            a = (u - 0.14) / air
            x = lerp(560, RX, a); fy = lerp(FLOOR, top + 170, a) - 380 * 4 * a * (1 - a)
            if a < 0.8:
                rocket(c, rx, base, open_top=True, window=True)
                bolto_anim(c, x, fy, t, arms="up", talk=True, mouth="grin", jump=1.0)
                inside = None
            else:
                bolto_anim(c, x, fy, t, arms="up", talk=True, mouth="grin", jump=1.0); inside = True
        else:
            bolto_anim(c, rx, top + 170, t, arms="up" if t < t_launch else "flail", talk=True, look=0,
                       mouth="grin" if t < t_launch else "o")
            inside = True
    if inside is not None:
        rocket(c, rx, base, open_top=True, window=True, flame=min(1, (t - t_launch) * 4) if t > t_launch else 0, t=t)
    if t > t_launch: title(c, t - t_launch, "BLAST OFF!", y=260, col=ORANGE, fg=INK)
    if t > t_bad: stamp(c, t - t_bad, "BAD IDEA.", y=420, col=RED, fg=WHITE, sz=60)
    c.shake(t, t_hop + 0.14 + air, dur=0.25, amp=10)
    c.shake(t, t_launch, dur=dur - t_launch, amp=14)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # 400 km up: floating in a fishbowl helmet, binoculars at the Earth: NOPE. NOTHING!
    c = sky(t, kind="space")
    earth(c, 540, 2620, 1500, t=t)
    t_look = 0.3 * dur; t_nope = 0.62 * dur
    fy = 980 + 18 * math.sin(t * 2.2)
    rocket(c, 840, 1120 + 14 * math.sin(t * 1.7 + 1), s=0.7, window=True)
    if t < t_look:
        bolto_anim(c, 400, fy, t, arms="wave", talk=True, look=1, mouth="grin", jump=0.6)
    elif t < t_nope:
        bolto_anim(c, 400, fy, t, arms="cover", talk=True, look=0, mouth="smile", jump=0.6)
        binoculars(c, 400, fy, dx=0)
    else:
        bolto_anim(c, 400, fy, t, arms="shrug", talk=True, look=0, mouth="o", jump=0.6)
    fishbowl(c, 400, fy)
    title(c, t - 0.05, "400 KM UP", y=260, col=WHITE, fg=INK)
    if t_look < t < t_nope:   # a search circle sweeping over the Earth
        sx = 540 + 300 * math.sin((t - t_look) * 3)
        c.ell(sx, 1290, 80, 50, fill=None, ol=YEL, w=8)
    if t > t_nope:
        stamp(c, t - t_nope, "NOPE.", y=420, col=WHITE, fg=INK, sz=64)
        stamp(c, t - t_nope - 0.5, "NOTHING!", y=580, col=RED, fg=WHITE, sz=64)
    z = 1.0 + 0.25 * ease((t - t_nope) / 0.3) if t > t_nope else 1.0
    c.shake(t, t_nope, dur=0.3, amp=14, zoom=z, fx=420, fy=800)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

WALL_TOP = 1020
def s4(t, dur):  # MYTH! -> long winding wall -> end-on: 6 m wide (Bolto walks across) -> same color as the land
    t_long = 0.16 * dur; t_wide = 0.45 * dur; t_col = 0.78 * dur
    if t < t_wide:
        c = sky(t, kind="day"); wall_scene(c, t, kind="day")
        if t < t_long:
            stamp(c, t - 0.02, "MYTH!", y=420, col=RED, fg=WHITE, sz=90)
            big_x(c, t - 0.1, x=540, y=760, size=200)
        else:
            # an arrow runs along the ridge and off screen: SUPER LONG
            u = ease((t - t_long) / 0.8)
            c.arrow(60, 700, 60 + 940 * u, 700, YEL, w=16)
            pill(c, t - t_long, "SUPER LONG", 540, 420, col=YEL, fg=INK, sz=52)
            bolto_anim(c, 200, FLOOR, t, arms="point", talk=True, look=1, mouth="grin")
        c.shake(t, 0.02, dur=0.3, amp=16)
    else:
        c = sky(t, kind="day")
        # land around the wall: same earthy color as the wall itself
        c.rect(-10, WALL_TOP + 120, W + 10, px.H + 10, fill=EARTHY, w=6)
        for k in range(10): c.rect(k * 120 + 20, WALL_TOP + 170 + (k % 3) * 40, k * 120 + 60, WALL_TOP + 184 + (k % 3) * 40, fill=EARTHY_D, w=0)
        # the wall seen end-on: a block 6 m wide, with merlons on both sides
        c.rect(60, WALL_TOP, 1020, WALL_TOP + 220, fill=EARTHY, w=7)
        for y in range(WALL_TOP + 40, WALL_TOP + 220, 40):
            off = 0 if (y // 40) % 2 else 40
            c.line([(60, y), (1020, y)], fill=EARTHY_D, w=4)
            for x in range(60 + off, 1020, 80): c.line([(x, y - 40), (x, y)], fill=EARTHY_D, w=4)
        for x0 in (60, 960): c.rect(x0, WALL_TOP - 70, x0 + 60, WALL_TOP, fill=EARTHY, w=6)
        # width arrow
        aw = ease((t - t_wide) / 0.5)
        if aw > 0:
            c.arrow(540, 680, 540 - 460 * aw, 680, YEL, w=12); c.arrow(540, 680, 540 + 460 * aw, 680, YEL, w=12)
            if aw > 0.9: pill(c, t - t_wide - 0.5, "6 METERS", 540, 560, col=YEL, fg=INK, sz=48)
        # Bolto walks across the whole width (about 6 m) in a few steps
        if t < t_col:
            x = lerp(160, 900, (t - t_wide) / (t_col - t_wide))
            bolto_anim(c, x, WALL_TOP, t, walk=(x - 160) / 140, arms="down", talk=True, look=1, mouth="smile")
        else:
            bolto_anim(c, 900, WALL_TOP, t, arms="shrug" if t < t_col + 0.6 else "point_l", talk=True, look=0, mouth="o")
            pill(c, t - t_col, "SAME COLOR AS LAND", 540, 420, col=WHITE, fg=INK, sz=40)
        title(c, t - t_wide, "THAT'S IT?", y=260, col=WHITE, fg=INK)
        c.shake(t, t_wide, dur=0.2, amp=10)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # binoculars at a tiny pencil half a kilometer away; camera punches in; GOOD LUCK!
    c = sky(t, kind="day")
    c.rect(-10, FLOOR - 40, W + 10, px.H + 10, fill=(110, 180, 90), w=6)
    for k in range(18): c.rect(k * 64 + 10, FLOOR + 10 + (k % 3) * 30, k * 64 + 22, FLOOR + 26 + (k % 3) * 30, fill=(80, 150, 70), w=0)
    t_zoom = 0.55 * dur; t_luck = 0.8 * dur
    PX = 960
    pencil(c, PX, FLOOR - 30, h=48, w=8)
    if t < t_zoom:
        bolto_anim(c, 150, FLOOR, t, arms="cover" if t > 0.6 else "talk", talk=True, look=0 if t > 0.6 else 1, mouth="smile")
        if t > 0.6: binoculars(c, 150, FLOOR, dx=10)
    else:
        bolto_anim(c, 150, FLOOR, t, arms="shrug" if t > t_luck else "cover", talk=True, look=0, mouth="o")
        if t < t_luck: binoculars(c, 150, FLOOR, dx=10)
    aw = ease((t - 0.4) / 0.6)
    if aw > 0 and not (t_zoom < t < t_luck):
        c.arrow(560, FLOOR + 80, 560 - 320 * aw, FLOOR + 80, YEL, w=10); c.arrow(560, FLOOR + 80, 560 + 360 * aw, FLOOR + 80, YEL, w=10)
    if not (t_zoom < t < t_luck): pill(c, t - 0.9, "HALF A KM", 560, FLOOR - 70, col=WHITE, fg=INK, sz=36)
    else: c.ell(PX, FLOOR - 54, 40 + 4 * math.sin(t * 12), 40 + 4 * math.sin(t * 12), fill=None, ol=RED, w=4)
    title(c, t - 0.05, "SPOT THE PENCIL", y=260, col=YEL, fg=INK)
    if t_zoom < t < t_luck:
        z = 1.0 + 1.6 * ease((t - t_zoom) / 0.35)
        c.camera(z, PX - 40, FLOOR - 60)
    if t > t_luck: stamp(c, t - t_luck, "GOOD LUCK!", y=420, col=RED, fg=WHITE, sz=60)
    c.shake(t, t_luck, dur=0.3, amp=12)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

CAP_FLOOR = 1300
def capsule(c, t):
    c.rect(-10, -10, W + 10, px.H + 10, fill=(150, 156, 170), w=0)
    for y in range(120, CAP_FLOOR, 160): c.line([(-10, y), (W + 10, y)], fill=(126, 132, 148), w=5)
    for x in (20, 1000): c.rect(x, 100, x + 60, CAP_FLOOR, fill=(120, 126, 140), w=5)
    # porthole with Earth inside
    c.ell(300, 640, 170, 170, fill=(170, 176, 190), w=8)
    c.ell(300, 640, 140, 140, fill=(8, 8, 24), w=6)
    c.ell(300, 760, 110, 70, fill=(50, 110, 210), w=0)
    c.ell(270, 740, 40, 20, fill=(90, 170, 80), w=0)
    c.rect(240, 560, 252, 572, fill=WHITE, w=0); c.rect(360, 520, 366, 526, fill=WHITE, w=0)
    for a in range(8):
        ang = a * math.pi / 4
        c.ell(300 + 155 * math.cos(ang), 640 + 155 * math.sin(ang), 8, 8, fill=(100, 104, 116), w=3)
    # control panel with blinking lights at the bottom
    c.rect(-10, CAP_FLOOR, W + 10, px.H + 10, fill=(90, 96, 110), w=6)
    for k in range(9):
        on = int(t * 4 + k) % 3 == 0
        c.rect(80 + k * 110, CAP_FLOOR + 40, 120 + k * 110, CAP_FLOOR + 70, fill=(GRN if k % 2 else RED) if on else (60, 64, 76), w=4)

def astronaut(c, x, feet, t, arms="down", s=1.0):
    """Suited astronaut (white suit, big helmet with a gold visor, so no face is shown)."""
    person(c, x, feet, t, shirt=(236, 238, 242), pants=(226, 228, 234), hair=(236, 238, 242), style="bald",
           arms=arms, shoes=(120, 124, 136), s=s)
    hy = feet - 245 * s
    c.ell(x, hy, 62 * s, 64 * s, fill=(240, 242, 246), w=6)
    c.ell(x - 6 * s, hy + 4 * s, 44 * s, 36 * s, fill=(230, 170, 60), w=5)
    c.rect(x - 34 * s, hy - 16 * s, x - 22 * s, hy - 4 * s, fill=(255, 236, 160), w=0)
    c.rect(x - 30 * s, feet - 190 * s, x + 30 * s, feet - 150 * s, fill=(180, 186, 200), w=4)   # chest panel

def s6(t, dur):  # 2003: an astronaut floats to the porthole, looks... shrugs: DIDN'T SEE IT
    c = sky(t, kind="space"); capsule(c, t)
    t_look = 0.35 * dur; t_no = 0.68 * dur
    ax = lerp(680, 580, ease(t / 1.2)); af = 1150 + 16 * math.sin(t * 2)
    arms = "down" if t < t_look else ((("point_l") if t < t_no else "shrug"))
    astronaut(c, ax, af, t, arms=arms)
    pill(c, t - 0.4, "YANG LIWEI", ax - 60, af - 380, col=WHITE, fg=INK, sz=28)
    bf = 1080 + 20 * math.sin(t * 2.3 + 1)
    bolto_anim(c, 900, bf, t, arms="talk" if t < t_look else ("point_l" if t < t_no else "shrug"), talk=True, look=0,
               mouth="smile" if t < t_no else "o", jump=0.6, flip=True)
    fishbowl(c, 900, bf)
    title(c, t - 0.05, "2003", y=220, col=YEL, fg=INK)
    if t_look < t < t_no:
        c.text("?", 300, 640, 100 * back((t - t_look) / 0.3), fill=YEL, sw=10)
    if t > t_no: stamp(c, t - t_no, "DIDN'T SEE IT!", y=380, col=RED, fg=WHITE, sz=50)
    z = 1.0 + 0.15 * ease((t - t_no) / 0.3) if t > t_no else 1.0
    c.shake(t, t_no, dur=0.3, amp=12, zoom=z, fx=540, fy=800)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # night side of Earth: city lights pop on; then the Moon: low-gravity hop, ZERO BUILDINGS
    t_moon = 0.5 * dur; t_zero = 0.75 * dur
    if t < t_moon:
        c = sky(t, kind="space")
        earth(c, 540, 2620, 1500, t=t, night=1.0, lights=ease((t - 0.4) / 1.2))
        fy = 900 + 18 * math.sin(t * 2.2)
        bolto_anim(c, 540, fy, t, arms="up" if t > 0.8 else "talk", talk=True, look=0, mouth="o" if t > 0.8 else "smile", jump=0.6)
        fishbowl(c, 540, fy)
        title(c, t - 0.05, "WHAT CAN YOU SEE?", y=240, col=WHITE, fg=INK)
        stamp(c, t - 0.9, "CITY LIGHTS!", y=420, col=YEL, fg=INK, sz=56)
        c.shake(t, 0.9, dur=0.25, amp=10)
    else:
        u = t - t_moon
        c = sky(t, kind="space", clouds=False)
        earth(c, 330, 620, 110, t=t)
        c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(150, 150, 160), w=6)                      # moon ground
        for cx, cy, r in ((160, FLOOR + 80, 60), (600, FLOOR + 160, 90), (920, FLOOR + 60, 50)):
            c.ell(cx, cy, r, r * 0.35, fill=(120, 120, 132), w=5)
        hp, sq, st = hop(u, 0.2, air=1.1, h=260)
        arms = "up" if st == "air" else ("hips" if t > t_zero + 0.5 else "pump")
        bolto_anim(c, 300, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=1, mouth="grin", jump=1.0 if st == "air" else 0.0)
        fishbowl(c, 300, FLOOR - hp)
        title(c, u - 0.05, "FROM THE MOON", y=240, col=WHITE, fg=INK)
        if t > t_zero:
            stamp(c, t - t_zero, "0 BUILDINGS", y=400, col=RED, fg=WHITE, sz=56)
            big_x(c, t - t_zero - 0.1, x=330, y=620, size=110)
        c.shake(t, t_moon + 0.2 + 0.14 + 1.1, dur=0.3, amp=12)
        z = 1.0 + 0.2 * ease((t - t_zero) / 0.3) if t > t_zero else 1.0
        c.shake(t, t_zero, dur=0.3, amp=10, zoom=z, fx=400, fy=600)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # the question at sunset: a friend munches Bolto's lunch, comment card MYTH / TRUE
    c = sky(t); wall_scene(c, t)
    t_card = 0.3 * dur
    arms = "point" if t < t_card else ("shrug" if t < 0.7 * dur else "hips")
    bolto_anim(c, 300, FLOOR, t, arms=arms, talk=True, look=1 if t < t_card else 0, mouth="grin" if t < t_card else "o")
    # a friend walks in and munches the sandwich
    fx = lerp(1180, 820, ease(t / 1.0)) if t < 1.0 else 820
    person(c, fx, FLOOR, t, shirt=(90, 170, 230), pants=(60, 66, 90), hair=(40, 32, 30), style="short", flip=True,
           arms=((8, 0), (60, 110)), walk=(1180 - fx) / 120 if t < 1.0 else None, mouth="o" if int(t * 5) % 2 else "line")
    bites = min(3, int(max(0, t - 1.0) / 0.8))
    sw_ = 1.0 - bites * 0.25
    sandwich(c, fx - 70, FLOOR - 245 + 4 * math.sin(t * 10), sw_)
    if t < t_card: stamp(c, t - 0.1, "BE HONEST...", y=230, col=WHITE, fg=INK, sz=56)
    else: comment_ask(c, t - t_card, "MYTH", "TRUE", "YOUR GUESS?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # outro: BOLTO logo, big Bolto hops, a rocket and a pencil orbit, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    obs = [(540 + 380 * math.sin(ang + k * math.pi), 760 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi), k) for k in range(2)]
    def draw(x, y, k):
        if k == 0: rocket(c, x, y + 120, s=0.45, flame=1.0, t=t)
        else: pencil(c, x, y + 60, h=150, w=24)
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
    caption(c, CAP[8], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]

def sfx(put, S, durs, L):
    d = durs
    # s1: title pop, wind over the wall, countdown beeps (last one higher), shake thumps
    put(L.pop(), S[0] + 0.05, 0.8); put(L.wind(d[0]) * 0.6, S[0], 0.6)
    put(L.pop(), S[0] + 0.2, 0.6); put(L.chime(), S[0] + 0.5 * d[0], 0.5)
    for j, x in enumerate((0.62, 0.74, 0.86)):
        put(L.sq(660 if j < 2 else 990, 0.18, 0.25), S[0] + x * d[0], 0.9); put(L.thump(), S[0] + x * d[0], 0.5)
    # s2: coin for the bet, footsteps, jump + clang landing, countdown rumble, launch boom + rocket roar
    put(L.coin(), S[1] + 0.25, 0.7)
    t_walk0 = 0.32 * d[1]; t_walk1 = 0.48 * d[1]; t_launch = 0.68 * d[1]; t_bad = 0.86 * d[1]
    for j in range(int((t_walk1 - t_walk0) / 0.25)): put(L.thump() * 0.3, S[1] + t_walk0 + j * 0.25, 0.5)
    put(L.jump(), S[1] + t_walk1 + 0.14, 0.7); put(L.thump(), S[1] + t_walk1 + 0.69, 0.8); put(L.squeak(), S[1] + t_walk1 + 0.7, 0.6)
    put(L.boom(), S[1] + t_launch, 1.0); put(L.rumble(d[1] - t_launch) * 0.8, S[1] + t_launch, 0.9)
    put(L.rise(d[1] - t_launch) * 0.5, S[1] + t_launch, 0.7)
    put(L.seq([392, 370, 349, 330], 0.15, 0.2), S[1] + t_bad, 0.7)
    # s3: floaty space blips, binocular zoom squeaks, NOPE buzzer
    for j in range(4): put(L.sq(1200 + 200 * j, 0.06, 0.1), S[2] + 0.2 + j * 0.5, 0.4)
    t_look = 0.3 * d[2]; t_nope = 0.62 * d[2]
    put(L.squeak(), S[2] + t_look, 0.8); put(L.squeak(), S[2] + t_look + 0.15, 0.8)
    for j in range(int((t_nope - t_look) / 0.3)): put(L.blip(), S[2] + t_look + 0.3 + j * 0.3, 0.4)
    put(L.sq(140, 0.4, 0.3), S[2] + t_nope, 0.9); put(L.thump(), S[2] + t_nope, 0.7)
    put(L.sq(120, 0.5, 0.3), S[2] + t_nope + 0.5, 0.8)
    # s4: MYTH buzzer + crack, arrow whoosh, wall stamp, footsteps across 6 m, shrug blip
    put(L.sq(150, 0.5, 0.3), S[3] + 0.02, 0.9); put(L.crack(), S[3] + 0.1, 0.8)
    t_long = 0.16 * d[3]; t_wide = 0.45 * d[3]; t_col = 0.78 * d[3]
    put(L.whoosh(0.8), S[3] + t_long, 0.7); put(L.pop(), S[3] + t_long, 0.6)
    put(L.thump(), S[3] + t_wide, 0.8); put(L.pop(), S[3] + t_wide + 0.5, 0.6)
    for j in range(int((t_col - t_wide) / 0.3)): put(L.thump() * 0.35, S[3] + t_wide + 0.1 + j * 0.3, 0.5)
    put(L.pop(), S[3] + t_col, 0.7)
    # s5: binocular squeak, zoom rise, GOOD LUCK sad notes
    t_zoom = 0.55 * d[4]; t_luck = 0.8 * d[4]
    put(L.squeak(), S[4] + 0.6, 0.8); put(L.pop(), S[4] + 0.9, 0.6)
    put(L.rise(0.35), S[4] + t_zoom, 0.8); put(L.ding(1568), S[4] + t_zoom + 0.35, 0.5)
    put(L.seq([523, 494, 466, 440], 0.12, 0.2), S[4] + t_luck, 0.7); put(L.thump(), S[4] + t_luck, 0.6)
    # s6: capsule hum + panel blips, porthole ding, no-buzzer
    put(L.rumble(d[5]) * 0.25, S[5], 0.5)
    for j in range(int(d[5] / 0.5)): put(L.blip(), S[5] + 0.2 + j * 0.5, 0.3)
    t_look = 0.35 * d[5]; t_no = 0.68 * d[5]
    put(L.ding(988), S[5] + t_look, 0.6); put(L.pop(), S[5] + 0.4, 0.5)
    put(L.sq(140, 0.45, 0.3), S[5] + t_no, 0.9); put(L.thump(), S[5] + t_no, 0.6)
    # s7: city lights twinkle on, moon hop (slow), landing thump, zero-buildings buzzer
    t_moon = 0.5 * d[6]; t_zero = 0.75 * d[6]
    for j in range(8): put(L.ding(1320 + 110 * (j % 4)) * 0.6, S[6] + 0.4 + j * 0.15, 0.4)
    put(L.chime(), S[6] + 0.9, 0.6)
    put(L.whoosh(), S[6] + t_moon - 0.1, 0.6)
    put(L.jump(), S[6] + t_moon + 0.34, 0.7); put(L.thump(), S[6] + t_moon + 0.2 + 0.14 + 1.1, 0.8)
    put(L.sq(140, 0.45, 0.3), S[6] + t_zero, 0.9); put(L.crack(), S[6] + t_zero + 0.1, 0.6)
    # s8: munching, card pop
    for j in range(int((d[7] - 1.0) / 0.4)): put(L.crack() * 0.25, S[7] + 1.0 + j * 0.4, 0.4)
    put(L.thump(), S[7] + 0.1, 0.9)
    put(L.pop(), S[7] + 0.3 * d[7], 0.9); put(L.chime(), S[7] + 0.3 * d[7] + 0.1, 0.5)
    # s9: outro landing
    put(L.jump(), S[8] + 0.55, 0.6); put(L.thump(), S[8] + 1.09, 0.6)
