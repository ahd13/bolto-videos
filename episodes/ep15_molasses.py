"""Episode 15: TRUE STORY - The day a wave of molasses flooded Boston (1919)
(cold open: Boston 1919, a giant brown wave rolls down the street... it's molasses, Bolto runs -> rewind, meet the
 villain -> a 50-ft steel tank by the harbor, 2.3 million gallons -> it leaked from day one, so they painted it brown
 -> Jan 15, warm day, 1 p.m., a rumble, "just the train" -> rivets shoot out like bullets, the tank bursts -> guess the
 speed: 35 mph -> it smashes buildings and knocks a train off the elevated tracks -> cold makes it thick like glue,
 21 died -> salt water from the harbor, weeks of cleanup -> they blamed a bomb, 1925 court: bad tank -> wait, what?
 people say on hot days you can still smell it -> could you outrun it? -> outro)
Facts (checked 2026-12-08):
- 15 Jan 1919, about 1 p.m., North End of Boston (Commercial St, by the harbor): a 50-ft steel tank (Purity
  Distilling, built 1915) burst and released about 2.3 million gallons of molasses; the wave moved at about 35 mph;
  21 killed, about 150 injured; it knocked a Boston Elevated train off its tracks; people first thought the rumble was
  an Elevated train; unseasonably warm weather; workers found salt water (harbor water, fireboat) cut the molasses;
  the owners first blamed an anarchist bomb; in 1925 a court-appointed auditor ruled the owners negligent.
  (boston.gov "100 years ago today molasses crashes through Boston's North End")
- The tank leaked from the first day; the owner painted it brown instead of fixing it; wave about 30 ft; locals say
  you can still smell molasses when it gets hot enough. (NPR, 15 Jan 2019, "A deadly tsunami of molasses")
- Wave 15-40 ft; cleanup took several weeks; Boston smelled of molasses for years; a 2016 study: winter cold made
  the molasses thicker, which badly slowed rescuers. (Britannica "Great Molasses Flood")
- Witnesses described a machine-gun sound as the rivets shot out of the tank (widely reported, e.g. Wikipedia).
People are generic pixel characters (no likeness).
"""
import math, random
from PIL import Image
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, title as _title
from rig import bolto_anim, hop
from people import person
from props import tank, el_track, el_train, _shade

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)

OUT = "bolto_15_molasses"
VOICE = [
 "Boston, nineteen nineteen. A giant brown wave rolls down the street... and it's not water. It's molasses!",
 "Wait. Rewind. Let's meet the villain.",
 "A huge steel tank by the harbor. Fifty feet tall, full of sticky molasses. Two point three million gallons!",
 "Fun fact: it leaked from day one. The owners' fix? Paint it brown, so nobody sees the leaks. Genius.",
 "January fifteenth, around one p.m. A weirdly warm winter day. Then... a deep rumble. Just the train, right?",
 "Nope! Rivets shoot out like bullets... and the whole tank bursts open!",
 "Guess how fast the wave was. Three... two... one... thirty-five miles an hour!",
 "It smashes buildings, and even knocks a train right off the elevated tracks!",
 "Then the cold makes the molasses thick, like glue. People get stuck. Sadly, twenty-one people died.",
 "The fix? Firefighters spray salt water from the harbor, and the goo finally washes away. It takes weeks!",
 "The company blamed a bomb. But in nineteen twenty-five, a court said: nope, your tank was just bad.",
 "Wait, what? For years, the streets smelled sweet. Some locals say on hot days... you can still smell it!",
 "Be honest. Could YOU outrun a molasses wave? Yes or no? I'll read them all.",
 "Follow Bolto for more true stories!",
]
CAP = [
 "Boston, 1919. A giant brown wave rolls down the street... and it's not water. It's molasses!",
 "Wait. Rewind. Let's meet the villain.",
 "A huge steel tank by the harbor. 50 feet tall, full of sticky molasses. 2.3 million gallons!",
 "Fun fact: it leaked from day 1. The owners' fix? Paint it brown, so nobody sees the leaks. Genius.",
 "January 15, around 1 p.m. A weirdly warm winter day. Then... a deep rumble. Just the train, right?",
 "Nope! Rivets shoot out like bullets... and the whole tank bursts open!",
 "Guess how fast the wave was. 3... 2... 1... 35 miles an hour!",
 "It smashes buildings, and even knocks a train right off the elevated tracks!",
 "Then the cold makes the molasses thick, like glue. People get stuck. Sadly, 21 people died.",
 "The fix? Firefighters spray salt water from the harbor, and the goo finally washes away. It takes weeks!",
 "The company blamed a bomb. But in 1925, a court said: nope, your tank was just bad.",
 "Wait, what? For years, the streets smelled sweet. Some locals say on hot days... you can still smell it!",
 "Be honest. Could YOU outrun a molasses wave? Yes or no? I'll read them all.",
 "Follow Bolto for more true stories!",
]
KEY = {"boston,", "1919.", "wave", "not", "water.", "molasses!", "rewind.", "villain.", "tank", "50", "feet",
       "2.3", "million", "gallons!", "leaked", "day", "1.", "brown,", "genius.", "january", "15,", "1", "p.m.", "warm",
       "rumble.", "train,", "nope!", "rivets", "bullets...", "bursts", "open!", "guess", "fast", "3...", "2...",
       "1...", "35", "miles", "hour!", "smashes", "train", "off", "tracks!", "cold", "thick,", "glue.", "stuck.",
       "21", "salt", "water", "weeks!", "bomb.", "1925,", "court", "bad.", "what?", "sweet.", "hot", "still",
       "smell", "it!", "honest.", "you", "outrun", "yes", "no?", "true", "stories!"}
STILLS = [3.6, 1.4, 4.2, 4.6, 4.4, 2.8, 4.0, 3.2, 4.4, 4.6, 4.4, 4.4, 3.4, 1.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
MOL = (78, 40, 20); MOL_L = (122, 66, 32); MOL_HI = (196, 128, 64)
COBBLE = (128, 124, 130); COBBLE_D = (96, 92, 100); COBBLE_L = (156, 152, 158)
BRICK = (150, 72, 58); BRICK_D = (116, 54, 46); WIN = (250, 226, 150); WIN_D = (60, 56, 70)
HARBOR = (60, 110, 170)
FLOOR = 1250
EL_Y = 700            # elevated track deck top

# ---------------- helpers ----------------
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
    if u <= 0: return
    q = back(u / 0.3)
    bw = c.tw(txt, sz) / 2 + 34
    c.rect(x - bw * q, y - 48 * q, x + bw * q, y + 48 * q, fill=WHITE, w=6, r=20)
    c.poly([(x + tail * 20, y + 44 * q), (x + tail * 60, y + 44 * q), (x + tail * 30, y + 44 * q + 46)], fill=WHITE, w=0)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=INK, sw=0)

def street(c, scroll=0.0, col=COBBLE, dark=COBBLE_D):
    """Cobblestone street from FLOOR down (scroll moves the stones left)."""
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=col, w=6)
    c.rect(-10, FLOOR, W + 10, FLOOR + 22, fill=_shade(col, 1.15), w=0)
    for r in range(6):
        y = FLOOR + 40 + r * 70
        off = (r % 2) * 50 - scroll % 100
        for k in range(13):
            x = off + k * 100
            c.rect(x, y, x + 80, y + 44, fill=dark, w=0)

def building(c, x0, x1, top, col=BRICK, floor=FLOOR, lit=False):
    c.rect(x0, top, x1, floor, fill=col, w=6)
    c.rect(x0 - 12, top - 20, x1 + 12, top + 6, fill=_shade(col, 0.75), w=5)
    nx = max(1, int((x1 - x0 - 30) / 90))
    gap = (x1 - x0) / nx
    y = top + 50
    while y + 90 < floor - 40:
        for k in range(nx):
            wx = x0 + gap * k + gap / 2
            c.rect(wx - 22, y, wx + 22, y + 70, fill=WIN if lit else WIN_D, w=4)
            c.rect(wx - 30, y + 70, wx + 30, y + 80, fill=_shade(col, 0.7), w=0)
        y += 130

def city(c, lit=False):
    building(c, -20, 260, 640, BRICK, lit=lit)
    building(c, 270, 520, 760, (120, 96, 80), lit=lit)
    building(c, 530, 820, 600, BRICK_D, lit=lit)
    building(c, 830, 1100, 720, (138, 110, 92), lit=lit)

def goo(c, x0, x1, top, t, front=True, floor=FLOOR + 40, amp=14, col=MOL, curl=1.0):
    """Molasses mass from x0 to x1: wavy glossy top at `top`; front=True adds a curling wave front at x1."""
    if x1 - x0 < 30: x1 = x0 + 30
    pts = [(x, top + amp * math.sin(x / 70 + t * 5)) for x in range(int(x0), int(x1) + 1, 12)]
    poly = [(x0, floor)] + pts
    if front:
        h = (floor - top)
        poly += [(x1 + 50 * curl, top - 40 * curl), (x1 + 110 * curl, top + 10 * curl), (x1 + 60 * curl, top + 30),
                 (x1 + 70 * curl, top + h * 0.5), (x1 + 40 * curl, floor)]
    else:
        poly += [(x1, floor)]
    c.poly(poly, fill=col, w=6)
    if len(pts) > 5: c.line(pts[2:-2], fill=MOL_L, w=8)
    rnd = random.Random(int(x0) % 7)
    for k in range(int((x1 - x0) / 120) + 1):
        gx = x0 + 40 + k * 120 + 20 * math.sin(t * 2 + k)
        gy = top + 40 + (k % 3) * 50
        if gy < floor - 20 and gx < x1:
            c.rect(gx, gy, gx + 40, gy + 10, fill=MOL_HI, w=0)
    if front:
        c.rect(x1 + 40 * curl, top - 22 * curl, x1 + 80 * curl, top - 12 * curl, fill=MOL_HI, w=0)

def drip(c, x, y, r=10):
    c.ell(x, y, r * 0.8, r, fill=MOL, w=4)
    c.rect(x - r * 0.3, y - r * 0.5, x, y - r * 0.2, fill=MOL_HI, w=0)

def barrel(c, x, y, s=1.0, ang=0.0):
    c.rect(x - 30 * s, y - 40 * s, x + 30 * s, y + 40 * s, fill=(170, 110, 60), w=5, r=10)
    for dy in (-22, 22): c.rect(x - 32 * s, y + dy * s - 4, x + 32 * s, y + dy * s + 4, fill=(80, 80, 88), w=0)

def countdown(c, t, t0, step, y=640):
    u = t - t0
    if u < 0: return
    n = 3 - int(u / step)
    if n < 1: return
    v = (u % step) / step
    p = back(v / 0.4)
    c.rect(540 - 130 * p, y - 130 * p, 540 + 130 * p, y + 130 * p, fill=RED, w=10, r=130 * p)
    if p > 0.6: c.text(str(n), 540, y + 4, 130, fill=WHITE, sw=12)

def thermometer(c, x, y, f, col=BLUE):
    c.rect(x - 24, y, x + 24, y + 300, fill=WHITE, w=6, r=24)
    c.ell(x, y + 320, 42, 42, fill=WHITE, w=6)
    c.ell(x, y + 320, 30, 30, fill=col, w=0)
    c.rect(x - 10, y + 300 - 260 * f, x + 10, y + 320, fill=col, w=0)
    for k in range(5): c.line([(x + 24, y + 40 + k * 55), (x + 44, y + 40 + k * 55)], fill=INK, w=4)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: street, a brown wave crashes in from the left, Bolto looks, freaks out and runs right
    c = sky(t, kind="day")
    t_see = 0.3 * dur; t_run = 0.56 * dur
    city(c); street(c)
    xf = -60 + 300 * max(0, t - t_see) if t > t_see else -400        # wave front
    if t > t_see:
        goo(c, -40, xf, FLOOR - 330, t, curl=1.6)
        for k, (bx, by) in enumerate(((xf - 260, FLOOR - 380), (xf - 520, FLOOR - 360))):     # barrels riding it
            barrel(c, bx, by + 10 * math.sin(t * 6 + k), 0.9)
    if t < t_see:
        bolto_anim(c, 640, FLOOR, t, arms="talk", talk=True, look=0, mouth="smile")
    elif t < t_run:
        hp, sq, st = hop(t, t_see + 0.05, air=0.3, h=80)
        bolto_anim(c, 640, FLOOR - hp, t, squash=sq, arms="cover" if t < t_see + 0.6 else "flail", talk=True, look=-1,
                   mouth="o", jump=1.0 if st == "air" else 0.0)
    else:
        u = t - t_run; x = 640 + 760 * u
        bolto_anim(c, x, FLOOR, t, walk=(x - 640) / 110, run=True, talk=True, mouth="o")
        for k in range(4):
            pu = (u * 3 + k / 4) % 1
            c.ell(x - 110 - pu * 80, FLOOR - 10 - pu * 30, 20 * (1 - pu) + 4, 14 * (1 - pu) + 3, fill=(220, 210, 190), w=0)
    title(c, t, "BOSTON, 1919", y=200, col=WHITE, fg=INK)
    if t > t_see + 0.4: stamp(c, t - t_see - 0.4, "MOLASSES?!", y=460, col=MOL_L, fg=WHITE, sz=64)
    if t > t_run + 0.2: pill(c, t - t_run - 0.2, "RUN!", 820, 620, col=RED, fg=WHITE, sz=50)
    z = 1.0 + 0.15 * ease((t - t_see) / 0.25) * (1 - ease((t - t_run) / 0.3)) if t > t_see else 1.0
    c.shake(t, t_see, dur=0.6, amp=20, zoom=z, fx=540, fy=500)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # rewind: VHS stripes, clock spins backwards, Bolto moonwalks backwards
    c = sky(t)
    px.ground(c, FLOOR)
    # clock
    cx, cy = 540, 640
    q = back(t / 0.3)
    c.ell(cx, cy, 190 * q, 190 * q, fill=WHITE, w=10)
    if q > 0.8:
        for k in range(12):
            a = k / 12 * 2 * math.pi
            c.rect(cx + 160 * math.sin(a) - 6, cy - 160 * math.cos(a) - 6, cx + 160 * math.sin(a) + 6, cy - 160 * math.cos(a) + 6, fill=INK, w=0)
        a1 = -t * 9; a2 = -t * 1.2
        c.line([(cx, cy), (cx + 140 * math.sin(a1), cy - 140 * math.cos(a1))], fill=INK, w=12)
        c.line([(cx, cy), (cx + 90 * math.sin(a2), cy - 90 * math.cos(a2))], fill=RED, w=16)
        c.ell(cx, cy, 16, 16, fill=INK, w=0)
    # << arrows flashing
    if int(t * 4) % 2 == 0:
        for k in range(2):
            x = 180 + k * 70
            c.poly([(x + 50, 360), (x, 400), (x + 50, 440)], fill=WHITE, w=6)
    # Bolto moonwalks backwards (faces right, moves left)
    x = 760 - 120 * t
    bolto_anim(c, x, FLOOR, t, walk=-(760 - x) / 140, arms="point" if t < 0.5 * dur else "hips", talk=True, look=1,
               mouth="grin")
    # VHS stripes
    for k in range(3):
        y = (t * 900 + k * 640) % 1920
        c.rect(-10, y, W + 10, y + 10, fill=(255, 255, 255), w=0)
    title(c, t, "REWIND!", y=200, col=YEL, fg=INK)
    if t > 0.55 * dur: stamp(c, t - 0.55 * dur, "THE VILLAIN", y=960, col=RED, fg=WHITE, sz=54)
    c.shake(t, 0.55 * dur, dur=0.25, amp=10)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def harbor_bg(c, t, y=1000):
    c.rect(-10, y, W + 10, FLOOR, fill=HARBOR, w=5)
    for k in range(8):
        gx = (k * 150 + t * 40) % 1200 - 60
        c.rect(gx, y + 40 + (k % 3) * 60, gx + 60, y + 48 + (k % 3) * 60, fill=(150, 190, 230), w=0)

def s3(t, dur):  # the tank pops up by the harbor, a smug face; 50 FT tall ruler; 2.3 MILLION GALLONS counter
    c = sky(t, kind="day")
    harbor_bg(c, t)
    street(c)
    q = back(t / 0.45)
    h = 640 * max(0.05, q)
    tank(c, 640, FLOOR, w=440, h=h, face="smug" if t > 0.25 * dur else None, t=t)
    # ruler on the left of the tank
    if t > 0.3 * dur:
        u = ease((t - 0.3 * dur) / 0.4)
        top = FLOOR - 24 - 640 * u
        c.rect(380, top, 392, FLOOR - 24, fill=YEL, w=4)
        c.rect(364, top - 6, 408, top + 6, fill=YEL, w=4)
        if u > 0.95: pill(c, t - 0.3 * dur - 0.4, "50 FT", 300, 800, col=YEL, fg=INK, sz=44)
    hp, sq, st = hop(t, 0.05, air=0.35, h=90)
    arms = "up" if t < 0.3 * dur else ("point" if t < 0.6 * dur else "shrug")
    bolto_anim(c, 170, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="o" if t < 0.3 * dur else "grin")
    title(c, t, "THE TANK", y=200, col=MOL_L, fg=WHITE)
    if t > 0.6 * dur:
        n = int(2300000 * ease((t - 0.6 * dur) / (0.25 * dur)))
        pill(c, t - 0.6 * dur, f"{n:,} GAL", 540, 360, col=WHITE, fg=MOL, sz=44)
    c.shake(t, 0.45 * 0.45, dur=0.3, amp=14)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # leaks dripping; a painter paints the tank brown (drips vanish into it); Bolto facepalms: GENIUS?!
    c = sky(t, kind="day")
    harbor_bg(c, t); street(c)
    t_p0, t_p1 = 0.38 * dur, 0.78 * dur
    paint = ease((t - t_p0) / (t_p1 - t_p0)) if t > t_p0 else 0.0
    tx, tw = 560, 440
    tank(c, tx, FLOOR, w=tw, h=640, paint=paint, t=t)
    # drips from the seams, falling into a puddle
    rnd = random.Random(5)
    for k in range(8):
        x = tx - tw / 2 + 40 + rnd.uniform(0, tw - 80)
        y0 = FLOOR - 24 - (rnd.randint(1, 5) / 6) * 616
        u = (t * 0.8 + rnd.random()) % 1
        drip(c, x, y0 + u * (FLOOR - 40 - y0), 10)
    c.ell(tx, FLOOR + 30, 220, 22, fill=MOL, w=5)
    # painter with a long roller pole
    py = FLOOR - 24 - 616 * paint
    if t > 0.25 * dur:
        u = t - 0.25 * dur
        x = max(900, 1180 - 600 * u)
        walking = x > 900
        person(c, x, FLOOR, t, shirt=(240, 240, 235), pants=(70, 70, 90), hair=(200, 60, 50), style="cap",
               arms="up" if not walking else "down", walk=(1180 - x) / 90 if walking else None, flip=True, mouth="smile")
        if not walking:
            ry = max(py, FLOOR - 600) - 10 + 12 * math.sin(t * 10)
            c.line([(x - 10, FLOOR - 250), (tx + tw / 2 + 20, ry)], fill=(150, 110, 70), w=8)
            c.rect(tx + tw / 2 - 10, ry - 40, tx + tw / 2 + 30, ry + 40, fill=(116, 70, 42), w=5)
    # Bolto
    if t < 0.7 * dur:
        bolto_anim(c, 170, FLOOR, t, arms="point" if t < 0.35 * dur else "talk", talk=True, look=1, mouth="o")
    else:
        bolto_anim(c, 170, FLOOR, t, arms="cover", talk=True, look=0, mouth="o")
    pill(c, t - 0.1, "LEAKED FROM DAY 1", 540, 200, col=WHITE, fg=MOL, sz=40)
    if t > t_p0: pill(c, t - t_p0, "THE FIX:", 540, 320, col=YEL, fg=INK, sz=40)
    if t > 0.82 * dur: stamp(c, t - 0.82 * dur, "GENIUS?!", y=460, col=RED, fg=WHITE, sz=60)
    c.shake(t, 0.82 * dur, dur=0.25, amp=10)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # Jan 15, 1 PM, warm: a train rolls over the elevated tracks; rumble; a man: "JUST THE TRAIN!"
    c = sky(t, kind="day")
    tank(c, 120, FLOOR, w=300, h=560)
    building(c, 300, 560, 820, (138, 110, 92)); building(c, 570, 880, 700, BRICK); building(c, 890, 1110, 780, BRICK_D)
    street(c)
    el_track(c, EL_Y, FLOOR, x0=220)
    tx = lerp(1300, 520, ease(t / (0.5 * dur)))
    el_train(c, tx, EL_Y - 8, 1.0)
    t_rum = 0.55 * dur
    # man sitting on a crate eating lunch, then pointing up at the train
    c.rect(780, FLOOR - 70, 900, FLOOR, fill=(170, 120, 70), w=5)
    person(c, 840, FLOOR - 70 + 95 * 0.0 + 0, t, shirt=(90, 120, 170), pants=(70, 60, 50), hair=(60, 40, 30), style="cap",
           arms="talk" if t > t_rum else "down", talk=t > t_rum + 0.3, flip=True, mouth="smile")
    if t < t_rum:
        bolto_anim(c, 420, FLOOR, t, arms="talk" if t < 0.3 * dur else "hips", talk=True, look=0, mouth="smile")
    else:
        u = t - t_rum
        bolto_anim(c, 420 + (5 * math.sin(u * 50) if u < 1.0 else 0), FLOOR, t, arms="shrug", talk=True, look=1, mouth="o")
        for k in range(3):                                          # rumble lines on the ground
            c.line([(200 + k * 120, FLOOR + 30), (240 + k * 120, FLOOR + 20), (280 + k * 120, FLOOR + 30)], fill=INK, w=5)
        bubble(c, u - 0.5, "JUST THE TRAIN!", 620, 880, sz=32, tail=1)
    title(c, t, "JAN 15, 1919", y=200, col=WHITE, fg=INK)
    pill(c, t - 0.5, "1 PM", 540, 330, col=YEL, sz=44)
    pill(c, t - 0.9, "WARM DAY!", 540, 450, col=(255, 160, 60), fg=WHITE, sz=40)
    if t > t_rum:
        for k in range(6): c.shake(t, t_rum + k * 0.2, dur=0.2, amp=8)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # cracks, rivets shoot out like bullets (RAT-TAT-TAT), the tank splits and molasses gushes out
    c = sky(t, kind="day")
    harbor_bg(c, t); street(c)
    t_riv = 0.12 * dur; t_burst = 0.55 * dur
    tx, tw, th = 620, 460, 640
    if t < t_burst:
        wob = 6 * math.sin(t * 40) if t > t_riv else 0
        tank(c, tx + wob, FLOOR, w=tw, h=th, paint=1.0, face="scared", t=t, cracks=(t - t_riv) / (t_burst - t_riv) if t > t_riv else 0)
        rnd = random.Random(2)
        for k in range(14):                                        # rivets fly out like bullets
            t0 = t_riv + k * (t_burst - t_riv) / 14; u = t - t0
            if u < 0: continue
            side = 1 if k % 2 else -1
            y = FLOOR - 24 - rnd.randint(1, 5) / 6 * 616
            x = tx + side * (tw / 2) + side * 1600 * u
            if -50 < x < 1130:
                c.line([(x - side * 70, y), (x, y)], fill=WHITE, w=5)
                c.rect(x - 10, y - 10, x + 10, y + 10, fill=(200, 200, 210), w=4)
        if int(t * 6) % 2 == 0 and t > t_riv:
            c.text("RAT-TAT-TAT!", 540, 380, 50, fill=WHITE, sw=10)
    else:
        u = t - t_burst
        dx = 380 * ease(u / 0.6); dy = 200 * ease(u / 0.8) ** 2
        # gush in the middle
        hgt = lerp(th, 360, ease(u / 1.0))
        goo(c, tx - 120 - dx * 1.4, tx + 120 + dx * 1.4, FLOOR - hgt, t, front=False)
        for side in (-1, 1):                                       # wall halves fall outward
            x0 = tx + side * (dx + 10) - (tw / 2 if side < 0 else 0); x1 = x0 + tw / 2
            top = FLOOR - 24 - th + dy
            c.rect(x0, max(top, FLOOR - th - 24), x1, FLOOR - 24, fill=(116, 70, 42), w=6)
            for r in range(1, 6):
                yy = top + (FLOOR - 24 - top) * r / 6
                if yy > top: c.line([(x0, yy), (x1, yy)], fill=INK, w=5)
        for k in range(10):                                        # splashing drops
            a = k / 10 * math.pi
            r_ = 700 * u
            x = tx + math.cos(a) * r_; y = FLOOR - 500 - math.sin(a) * 300 * u + 900 * u * u
            if y < FLOOR: drip(c, x, y, 16)
        stamp(c, u, "BANG!", y=500, col=RED, fg=WHITE, sz=80)
    hp, sq, st = hop(t, t_burst, air=0.45, h=160)
    bolto_anim(c, 150, FLOOR - hp, t, squash=sq, arms="cover" if t < t_burst else "flail", jump=1.0 if st == "air" else 0.0,
               talk=True, look=1, mouth="o")
    title(c, t, "NOPE!", y=200, col=RED, fg=WHITE)
    z = 1.0 + 0.15 * ease((t - t_burst) / 0.2) if t > t_burst else 1.0
    c.shake(t, t_burst, dur=0.7, amp=26, zoom=z, fx=540, fy=700)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def gauge(c, x, y, v, vmax=50):
    c.rect(x - 230, y - 40, x + 230, y + 60, fill=(40, 40, 50), w=6, r=20)
    c.ell(x, y, 220, 220, fill=WHITE, w=8)
    c.rect(x - 230, y + 4, x + 230, y + 240, fill=(40, 40, 50), w=0)
    c.line([(x - 226, y + 4), (x + 226, y + 4)], fill=INK, w=8)
    for k in range(6):
        a = math.pi * (1 - k / 5)
        c.line([(x + 180 * math.cos(a), y - 180 * math.sin(a)), (x + 210 * math.cos(a), y - 210 * math.sin(a))], fill=INK, w=8)
    a = math.pi * (1 - min(v, vmax) / vmax)
    c.line([(x, y), (x + 170 * math.cos(a), y - 170 * math.sin(a))], fill=RED, w=14)
    c.ell(x, y, 22, 22, fill=INK, w=0)

def s7(t, dur):  # guess the speed: 3-2-1 -> gauge swings to 35 MPH (56 KM/H); Bolto runs in place, the wave behind
    c = sky(t, kind="day")
    t_cd = 0.32 * dur; step = 0.1 * dur; t_rev = t_cd + 3 * step
    sc = t * 400
    city(c); street(c, scroll=sc)
    # wave chasing
    if t > t_rev:
        u = t - t_rev
        goo(c, -40, 160 + 140 * ease(u / 1.0) + 20 * math.sin(t * 3), FLOOR - 300, t, curl=1.3)
    if t < t_cd:
        title(c, t, "HOW FAST?", y=200)
        pill(c, t - 0.4, "COMMENT A GUESS!", 540, 360, col=WHITE, fg=RED, sz=34)
    countdown(c, t, t_cd, step, y=620)
    if t >= t_rev:
        u = t - t_rev
        v = 35 * ease(u / 0.5) + (1.5 * math.sin(t * 20) if u > 0.5 else 0)
        gauge(c, 540, 700, v)
        stamp(c, u, "35 MPH!", y=200, col=YEL, fg=INK, sz=70)
        pill(c, u - 0.5, "56 KM/H", 540, 820, col=WHITE, fg=INK, sz=44)
    if t < t_cd:
        bolto_anim(c, 620, FLOOR, t, arms="talk", talk=True, look=0, mouth="smile")
    elif t < t_rev:
        arms, mouth = (("point", "o") if int((t - t_cd) / step) % 2 else ("pump", "grin"))
        bolto_anim(c, 620, FLOOR, t, arms=arms, talk=True, look=0, mouth=mouth)
    else:
        bolto_anim(c, 620, FLOOR, t, walk=(t - t_rev) * 6, run=True, talk=True, mouth="o")
        for k in range(3):                                              # speed lines
            y = FLOOR - 220 + k * 60
            xx = 470 - ((t * 900 + k * 100) % 200)
            c.rect(xx - 80, y, xx, y + 8, fill=WHITE, w=0)
    for k in range(3): c.shake(t, t_cd + k * step, dur=0.15, amp=8)
    c.shake(t, t_rev, dur=0.3, amp=16)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def train_layer(c, x, bottom, ang, pivot):
    lay = C(Image.new("RGBA", c.im.size, (0, 0, 0, 0)))
    el_train(lay, x, bottom, 1.0, col=(76, 140, 90))
    im = lay.im
    if ang: im = im.rotate(ang, resample=Image.NEAREST, center=(pivot[0] * px.S, pivot[1] * px.S))
    c.im.paste(im, (0, 0), im)

def s8(t, dur):  # wave smashes a wooden shed and hits the elevated track: the train tips off; Bolto on a roof
    c = sky(t, kind="day")
    building(c, -20, 300, 640, BRICK_D)
    street(c)
    t_hit = 0.42 * dur
    xf = -300 + 700 * (t / t_hit) if t < t_hit else 400 + 260 * ease((t - t_hit) / 1.5)
    # wooden shed in the middle (smashed at t_hit)
    if t < t_hit:
        c.rect(380, 1000, 640, FLOOR, fill=(176, 120, 70), w=6)
        c.poly([(360, 1004), (510, 900), (660, 1004)], fill=(130, 80, 50), w=6)
        c.rect(470, 1110, 550, FLOOR, fill=(110, 70, 44), w=5)
    el_track(c, EL_Y, FLOOR, x0=-20, x1=1100, off=120)
    # train: sits on the track, then gets knocked off (tilts and drops)
    u = max(0, t - t_hit - 0.15)
    a = ease(u / 0.6)
    train_layer(c, 520 - 80 * a, EL_Y - 8 + 120 * a * a, 18 * a, pivot=(520, EL_Y))
    # flying planks
    if t > t_hit:
        rnd = random.Random(4)
        for k in range(8):
            v = t - t_hit
            x = 500 + rnd.uniform(-120, 160) + rnd.uniform(200, 500) * v
            y = 1050 - rnd.uniform(300, 600) * v + 900 * v * v
            if y < FLOOR:
                c.rect(x - 40, y - 10, x + 40, y + 10, fill=(176, 120, 70), w=4)
    goo(c, -40, xf, FLOOR - 250 - (40 if t > t_hit else 0), t, curl=1.3)
    barrel(c, xf - 200, FLOOR - 280 + 10 * math.sin(t * 6), 0.8)
    # Bolto on the rooftop at the right
    building(c, 800, 1100, 980, (138, 110, 92))
    bolto_anim(c, 930, 980, t, arms="point_l" if t < t_hit else ("cover" if t < t_hit + 1.2 else "flail"), talk=True,
               look=-1, mouth="o")
    if t > t_hit + 0.4: stamp(c, t - t_hit - 0.4, "OFF THE TRACKS!", y=400, col=RED, fg=WHITE, sz=46)
    title(c, t, "SMASH!", y=200, col=MOL_L, fg=WHITE)
    z = 1.0 + 0.2 * ease((t - t_hit) / 0.2) if t > t_hit else 1.0
    c.shake(t, t_hit, dur=0.6, amp=24, zoom=z, fx=560, fy=800)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # Bolto stuck knee-deep in thickening goo; thermometer drops; quiet "21 DIED" pill
    c = sky(t, kind="golden")
    city(c); street(c)
    t_cold = 0.15 * dur; t_stuck = 0.45 * dur; t_sad = 0.75 * dur
    k = ease((t - t_cold) / (0.3 * dur)) if t > t_cold else 0
    col = tuple(int(lerp(a, b, k)) for a, b in zip(MOL_L, MOL))
    surf = FLOOR - 120
    # Bolto tugging his legs (body bobs up a little, legs stay in the goo)
    tug = 10 * abs(math.sin(t * 6)) if t_stuck < t < t_sad else 0
    arms = "talk" if t < t_stuck else ("flail" if t < t_sad else "down")
    bolto_anim(c, 540, FLOOR - tug, t, arms=arms, talk=True, look=0, mouth="o" if t < t_sad else "smile")
    goo(c, -40, W + 40, surf, t * (1 - 0.8 * k), front=False, amp=10 * (1 - 0.7 * k), col=col)
    for j in range(4):                                            # slow bubbles
        u = (t * 0.5 + j / 4) % 1
        c.ell(150 + j * 250, surf + 30 - 10 * u, 12 * u + 4, 10 * u + 3, fill=MOL_L, w=4)
    if t > 0.1 * dur:
        f = lerp(0.75, 0.15, k)
        q = back((t - 0.1 * dur) / 0.35)
        thermometer(c, 900, 560 + (1 - q) * 300, f)
    if t > t_cold + 0.3 and t < t_sad: stamp(c, t - t_cold - 0.3, "THICK LIKE GLUE", y=380, col=MOL_L, fg=WHITE, sz=44)
    if t > t_stuck + 0.3 and t < t_sad: pill(c, t - t_stuck - 0.3, "STUCK!", 360, 560, col=RED, fg=WHITE, sz=48)
    if t > t_sad: pill(c, t - t_sad, "21 DIED, 150 HURT", 540, 380, col=(40, 40, 52), fg=WHITE, sz=40)
    title(c, t, "COLD AIR", y=200, col=BLUE, fg=WHITE)
    c.shake(t, t_stuck, dur=0.25, amp=10)
    caption(c, CAP[8], dur, t, y=1480); return c.out()

def fireboat(c, x, water, t):
    y = water + 4 * math.sin(t * 2)
    c.poly([(x - 150, y - 50), (x + 170, y - 50), (x + 120, y + 10), (x - 120, y + 10)], fill=(200, 50, 50), w=6)
    c.rect(x - 60, y - 130, x + 60, y - 50, fill=WHITE, w=6)
    c.rect(x - 40, y - 110, x - 10, y - 80, fill=(120, 190, 240), w=4); c.rect(x + 10, y - 110, x + 40, y - 80, fill=(120, 190, 240), w=4)
    c.rect(x - 10, y - 180, x + 10, y - 130, fill=(60, 60, 70), w=4)

def spray(c, x0, y0, x1, y1, t, h=200):
    for k in range(14):
        a = ((t * 2 + k / 14) % 1)
        x = lerp(x0, x1, a); y = lerp(y0, y1, a) - h * 4 * a * (1 - a)
        c.rect(x - 12, y - 12, x + 12, y + 12, fill=(150, 200, 255) if k % 2 else WHITE, w=0)

def s10(t, dur):  # dusk: fireboat in the harbor, firefighter sprays harbor water; goo level drops; Bolto sweeps
    c = sky(t, kind="dusk_city")
    harbor_bg(c, t, y=1040)
    fireboat(c, 860, 1080, t)
    street(c)
    lvl = ease(t / (0.8 * dur))
    surf = lerp(FLOOR - 110, FLOOR + 10, lvl)
    # firefighter on the left with a hose
    person(c, 160, FLOOR, t, shirt=(40, 50, 80), pants=(40, 50, 80), hair=(210, 50, 40), style="cap", arms="point",
           mouth="smile")
    spray(c, 250, FLOOR - 140, 640, surf, t, h=260)
    spray(c, 820, 900, 560, surf, t + 0.3, h=220)
    # Bolto sweeps, walking slowly right
    x = 420 + 120 * ease(t / dur)
    sw = math.sin(t * 6)
    bolto_anim(c, x, FLOOR, t, walk=(x - 420) / 140, arms=((20 + 30 * sw, 60), (40 - 30 * sw, 60)), talk=True, look=1,
               mouth="grin")
    c.line([(x + 40, FLOOR - 140), (x + 110 + 30 * sw, FLOOR - 10)], fill=(170, 120, 70), w=8)
    c.rect(x + 80 + 30 * sw, FLOOR - 30, x + 150 + 30 * sw, FLOOR, fill=(230, 200, 90), w=5)
    if surf < FLOOR:
        goo(c, -40, W + 40, surf, t, front=False, amp=8, col=MOL_L)
    for k in range(5):                                            # foam where the salt water hits
        fx = 560 + 70 * math.sin(t * 3 + k); c.ell(fx + k * 30 - 60, min(surf, FLOOR) + 4, 24, 12, fill=WHITE, w=0)
    title(c, t, "SALT WATER!", y=200, col=BLUE, fg=WHITE)
    if t > 0.7 * dur: stamp(c, t - 0.7 * dur, "WEEKS!", y=400, col=YEL, fg=INK, sz=64)
    c.shake(t, 0.7 * dur, dur=0.25, amp=10)
    caption(c, CAP[9], dur, t, y=1480); return c.out()

def s11(t, dur):  # courtroom: company man "IT WAS A BOMB!", judge bangs the gavel: 1925, BAD TANK!
    c = C(px.BG6)
    WALL = (120, 80, 56); WALL_D = (96, 62, 44); FLR = (150, 104, 66)
    c.rect(-10, -10, W + 10, FLOOR, fill=WALL, w=0)
    for k in range(7): c.rect(k * 170, 300, k * 170 + 20, FLOOR, fill=WALL_D, w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=FLR, w=6)
    for r in range(5): c.line([(-10, FLOOR + 60 + r * 90), (W + 10, FLOOR + 60 + r * 90)], fill=_shade(FLR, 0.8), w=5)
    t_bang = 0.55 * dur
    # judge stands on a dais behind the bench
    person(c, 540, FLOOR - 270, t, shirt=(30, 30, 36), pants=(30, 30, 36), hair=(220, 220, 220), style="bald",
           arms="pump" if t_bang - 0.3 < t < t_bang + 0.6 else "down", talk=t > t_bang, mouth="line", glasses=True)
    c.rect(360, FLOOR - 330, 720, FLOOR, fill=(110, 70, 44), w=6)
    c.rect(340, FLOOR - 350, 740, FLOOR - 320, fill=(140, 92, 58), w=6)
    c.rect(450, FLOOR - 250, 630, FLOOR - 100, fill=(90, 56, 36), w=0)
    # gavel
    lift = 60 * (1 - ease((t - (t_bang - 0.3)) / 0.3)) if t_bang - 0.3 < t < t_bang else (60 if t < t_bang - 0.3 else 0)
    gy = FLOOR - 380 - lift
    c.rect(590, gy - 22, 670, gy + 18, fill=(150, 100, 60), w=5)
    c.rect(624, gy + 18, 636, gy + 40, fill=(150, 100, 60), w=4)
    # company man on the left with a sign
    person(c, 170, FLOOR, t, shirt=(60, 60, 80), pants=(40, 40, 50), hair=(60, 40, 30), tie=(200, 40, 40), arms="up",
           talk=t < t_bang, mouth="smile")
    c.rect(50, 780, 290, 870, fill=WHITE, w=6); c.text("BOMB!", 170, 826, 34, fill=RED, sw=0)
    bubble(c, t - 0.2, "IT WAS A BOMB!", 400, 640, sz=30, tail=-1)
    # Bolto on the right
    bolto_anim(c, 880, FLOOR, t, arms="shrug" if t < t_bang else "point_l", talk=True, look=-1,
               mouth="o" if t < t_bang else "grin")
    pill(c, t - 0.4, "1925", 540, 200, col=WHITE, fg=INK, sz=50)
    if t > t_bang: stamp(c, t - t_bang, "BAD TANK!", y=420, col=RED, fg=WHITE, sz=64)
    c.shake(t, t_bang, dur=0.35, amp=18)
    caption(c, CAP[10], dur, t, y=1480); return c.out()

def s12(t, dur):  # hot day, years later: sweet smell waves rise from the street, Bolto walks in, sniffs, loves it
    c = sky(t, kind="noon")
    city(c, lit=False); street(c, col=(150, 144, 140), dark=(118, 112, 110))
    t_stop = 0.35 * dur
    for k in range(5):                                           # smell lines
        x = 140 + k * 200; ph = t * 2 + k
        pts = [(x + 26 * math.sin(ph + j * 0.8), FLOOR - 20 - j * 50 - (t * 60 % 50)) for j in range(7)]
        c.line(pts, fill=MOL_HI, w=8)
    for k in range(4):                                           # heat shimmer
        y = 520 + k * 70; c.line([(x_, y + 8 * math.sin(x_ / 40 + t * 6)) for x_ in range(0, 1081, 40)], fill=(255, 236, 200), w=4)
    if t < t_stop:
        x = lerp(-100, 520, t / t_stop)
        bolto_anim(c, x, FLOOR, t, walk=(x + 100) / 140, talk=True, look=1, mouth="smile")
    else:
        u = t - t_stop
        sniff = int(u * 5) % 2
        arms = "talk" if u < 1.0 else ("pump" if u < 2.2 else "up")
        hp, sq, st = hop(u, 2.2, air=0.4, h=100)
        bolto_anim(c, 520, FLOOR - hp - (6 if sniff and u < 1.0 else 0), t, squash=sq, arms=arms,
                   jump=1.0 if st == "air" else 0.0, talk=True, look=0, mouth="o" if u < 1.0 else "grin")
        if u > 1.0:                                                     # little hearts
            for j in range(3):
                hu = (u * 0.8 + j / 3) % 1
                hx = 520 + (j - 1) * 120; hy = FLOOR - 340 - hu * 200
                c.rect(hx - 16, hy - 10, hx - 2, hy + 4, fill=(255, 100, 140), w=0); c.rect(hx + 2, hy - 10, hx + 16, hy + 4, fill=(255, 100, 140), w=0)
                c.rect(hx - 12, hy + 4, hx + 12, hy + 14, fill=(255, 100, 140), w=0)
    title(c, t, "WAIT, WHAT?", y=200, col=YEL, fg=INK)
    pill(c, t - 0.5, "HOT DAY", 540, 330, col=(255, 160, 60), fg=WHITE, sz=40)
    if t > 0.7 * dur: stamp(c, t - 0.7 * dur, "STILL SWEET?!", y=460, col=MOL_L, fg=WHITE, sz=56)
    c.shake(t, t_stop + 2.2 + 0.14 + 0.4, dur=0.25, amp=10)
    if t > t_stop: c.camera(zoom=1.0 + 0.2 * ease((t - t_stop) / 0.5) * (1 - ease((t - t_stop - 1.2) / 0.4)), fx=520, fy=1050)
    caption(c, CAP[11], dur, t, y=1480); return c.out()

def s13(t, dur):  # question card; a goofy molasses wave with eyes creeps in behind Bolto
    c = sky(t)
    px.ground(c, FLOOR)
    xf = 260 + 40 * math.sin(t * 1.5)
    goo(c, -40, xf, FLOOR - 300, t, curl=1.2, floor=FLOOR + 10)
    for sx in (-60, 20):
        c.rect(xf + sx - 18, FLOOR - 250, xf + sx + 18, FLOOR - 214, fill=WHITE, w=5)
        c.rect(xf + sx - 2, FLOOR - 240, xf + sx + 12, FLOOR - 222, fill=INK, w=0)
    arms = "point" if t < 0.3 * dur else ("shrug" if t < 0.65 * dur else "hips")
    bolto_anim(c, 640, FLOOR, t, arms=arms, talk=True, look=1 if t < 0.3 * dur else 0, mouth="grin")
    if t < 0.3 * dur: stamp(c, t - 0.1, "BE HONEST", y=230, col=YEL, fg=INK, sz=60)
    else: comment_ask(c, t - 0.3 * dur, "YES", "NO", "OUTRUN IT?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[12], dur, t, y=1480); return c.out()

def s14(t, dur):  # outro: BOLTO logo, big Bolto hops, molasses drops orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    obs = [(540 + 380 * math.sin(ang + k * math.pi), 860 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi)) for k in range(2)]
    for x, y, d in obs:
        if d < 0: drip(c, x, y, 34)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d in obs:
        if d >= 0: drip(c, x, y, 34)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[13], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

def sfx(put, S, durs, L):
    d = durs
    # s1: wind, rumble of the wave, crash, gush, running feet
    t_see = 0.3 * d[0]; t_run = 0.56 * d[0]
    put(L.rumble(d[0]), S[0], 0.4)
    put(L.boom(), S[0] + t_see, 0.9); put(L.crack(), S[0] + t_see + 0.05, 0.6); put(L.gush(d[0] - t_see), S[0] + t_see, 0.6)
    put(L.jump(), S[0] + t_see + 0.1, 0.4)
    for j in range(int((d[0] - t_run) / 0.12)): put(L.thump() * 0.35, S[0] + t_run + j * 0.12, 0.5)
    put(L.whoosh(0.35), S[0] + t_run, 0.7)
    put(L.seq([392, 370, 349, 330], 0.14, 0.2), S[0] + t_see + 0.4, 0.6)
    # s2: rewind zip
    put(L.tone(1600, 300, 0.8, 0.5) * 0.4, S[1] + 0.1, 0.6); put(L.zip_(0.5), S[1] + 0.3, 0.6)
    put(L.thump(), S[1] + 0.55 * d[1], 0.9); put(L.sq(196, 0.3, 0.2, 0.2), S[1] + 0.55 * d[1], 0.5)
    # s3: tank lands, waves lapping, ruler zip, counter coins
    put(L.thump(), S[2] + 0.2, 1.0); put(L.boom(), S[2] + 0.2, 0.5); put(L.jump(), S[2] + 0.1, 0.4)
    for j in range(int(d[2] / 0.9)): put(L.lap(), S[2] + j * 0.9, 0.4)
    put(L.rise(0.4), S[2] + 0.3 * d[2], 0.5); put(L.ding(), S[2] + 0.3 * d[2] + 0.45, 0.5)
    for j in range(8): put(L.blip(), S[2] + 0.6 * d[2] + j * 0.12, 0.6)
    put(L.coin(), S[2] + 0.85 * d[2], 0.7)
    # s4: drips, painter footsteps, roller squeaks, sad trombone
    for j in range(int(d[3] / 0.3)): put(L.bubble(), S[3] + j * 0.3, 0.35)
    for j in range(4): put(L.thump() * 0.3, S[3] + 0.25 * d[3] + j * 0.2, 0.5)
    for j in range(int((0.4 * d[3]) / 0.3)): put(L.squeak(), S[3] + 0.38 * d[3] + j * 0.3, 0.6)
    put(L.thump(), S[3] + 0.82 * d[3], 0.9); put(L.seq([392, 370, 349, 294], 0.18, 0.2), S[3] + 0.82 * d[3] + 0.1, 0.6)
    # s5: train on the elevated track, then the rumble
    put(L.train(0.5 * d[4]), S[4], 0.35); put(L.brakes(1.0), S[4] + 0.5 * d[4] - 0.8, 0.3)
    put(L.rumble(0.45 * d[4]), S[4] + 0.55 * d[4], 0.8)
    put(L.pop(), S[4] + 0.55 * d[4] + 0.5, 0.7)
    # s6: rivets like a machine gun, then the burst
    t_riv = 0.12 * d[5]; t_b = 0.55 * d[5]
    for k in range(14): put(L.sq(1200 + 80 * (k % 3), 0.04, 0.25, 0.02), S[5] + t_riv + k * (t_b - t_riv) / 14, 0.8)
    for k in range(14): put(L.crack() * 0.3, S[5] + t_riv + k * (t_b - t_riv) / 14, 0.5)
    put(L.boom(), S[5] + t_b, 1.0); put(L.crack(), S[5] + t_b, 1.0); put(L.gush(1.6), S[5] + t_b + 0.05, 0.9)
    put(L.splash(), S[5] + t_b + 0.2, 0.7); put(L.jump(), S[5] + t_b + 0.14, 0.4)
    # s7: countdown, reveal, engine whine
    t_cd = 0.32 * d[6]; step = 0.1 * d[6]; t_rev = t_cd + 3 * step
    put(L.pop(), S[6] + 0.4, 0.7)
    for k in range(3): put(L.sq(880, 0.12, 0.22, 0.1), S[6] + t_cd + k * step, 0.8)
    put(L.sq(1320, 0.3, 0.22, 0.2), S[6] + t_rev, 0.8); put(L.thump(), S[6] + t_rev, 0.8)
    put(L.rise(0.5), S[6] + t_rev, 0.5); put(L.gush(d[6] - t_rev), S[6] + t_rev, 0.5)
    for j in range(int((d[6] - t_rev) / 0.1)): put(L.thump() * 0.3, S[6] + t_rev + j * 0.1, 0.5)
    # s8: wave rolling, crash, wood cracks, train screech and crash
    t_hit = 0.42 * d[7]
    put(L.gush(d[7]), S[7], 0.5)
    put(L.boom(), S[7] + t_hit, 1.0); put(L.crack(), S[7] + t_hit, 0.9); put(L.crack(), S[7] + t_hit + 0.2, 0.7)
    put(L.brakes(0.8), S[7] + t_hit + 0.1, 0.4); put(L.thump(), S[7] + t_hit + 0.75, 1.0); put(L.crack(), S[7] + t_hit + 0.75, 0.6)
    for j in range(5): put(L.thump() * 0.4, S[7] + t_hit + 0.4 + j * 0.12, 0.5)
    # s9: slow goo bubbles, cold zip, sad notes
    for j in range(int(d[8] / 0.5)): put(L.bubble(), S[8] + j * 0.5, 0.5)
    put(L.tone(900, 200, 0.7, 0.4) * 0.4, S[8] + 0.15 * d[8], 0.6); put(L.chime(), S[8] + 0.15 * d[8] + 0.3, 0.4)
    put(L.squeak(), S[8] + 0.45 * d[8], 0.6); put(L.squeak(), S[8] + 0.45 * d[8] + 0.3, 0.6)
    put(L.seq([330, 294, 262], 0.3, 0.14), S[8] + 0.75 * d[8], 0.5)
    # s10: hoses spraying, waves, foghorn-ish boat toot, stamp
    put(L.gush(d[9]), S[9], 0.5)
    for j in range(int(d[9] / 0.9)): put(L.lap(), S[9] + j * 0.9, 0.4)
    put(L.sq(147, 0.6, 0.18, 0.4), S[9] + 0.4, 0.4)
    for j in range(int(d[9] / 0.5)): put(L.whoosh(0.25) * 0.4, S[9] + j * 0.5, 0.4)
    put(L.thump(), S[9] + 0.7 * d[9], 0.9); put(L.ding(), S[9] + 0.7 * d[9] + 0.05, 0.5)
    # s11: bubble pop, gavel bangs, stamp
    t_bang = 0.55 * d[10]
    put(L.pop(), S[10] + 0.2, 0.8)
    for k in range(3): put(L.thump(), S[10] + t_bang + k * 0.18, 1.0)
    put(L.sq(220, 0.25, 0.2, 0.15), S[10] + t_bang, 0.5)
    # s12: footsteps, sniffs, happy jingle
    t_stop = 0.35 * d[11]
    for j in range(int(t_stop / 0.25)): put(L.thump() * 0.3, S[11] + j * 0.25, 0.5)
    for j in range(5): put(L.zip_(0.08) * 0.5, S[11] + t_stop + j * 0.2, 0.5)
    put(L.powerup(), S[11] + t_stop + 1.0, 0.6); put(L.jump(), S[11] + t_stop + 2.3, 0.5); put(L.thump(), S[11] + t_stop + 2.74, 0.7)
    put(L.coin(), S[11] + 0.7 * d[11], 0.6)
    # s13: stamp, goo bubbles, card pop
    put(L.thump(), S[12] + 0.1, 0.9)
    for j in range(int(d[12] / 0.6)): put(L.bubble(), S[12] + j * 0.6, 0.4)
    put(L.pop(), S[12] + 0.3 * d[12], 0.9); put(L.chime(), S[12] + 0.3 * d[12] + 0.1, 0.5)
    # s14: outro landing
    put(L.jump(), S[13] + 0.55, 0.6); put(L.thump(), S[13] + 1.09, 0.6)
