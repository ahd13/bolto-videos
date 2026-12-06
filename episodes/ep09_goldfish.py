"""Episode 09: MYTH OR TRUE - Do goldfish really have a 3-second memory?
(goldfish in a bowl: "WHOA! A CASTLE!" every lap -> Bolto: myth or true? -> Australia: Rory, 15, red block at every
 feeding for 3 weeks -> block hidden 6 days, comes back, fish zooms to it in 4.4 s -> Israel: fish learn a feeding sound,
 still come back to it months later in the open sea -> verdict MYTH -> the fish remembers you forgot to feed it -> outro)
Facts (checked 2026-12-06):
- Rory Stokes, 15, Australian Science and Mathematics School, Adelaide (Feb 2008): put a red beacon/block in his goldfish
  tank at every feeding for 3 weeks; time to reach the food fell from about a minute to a few seconds. He removed the
  beacon for 6 days; when it came back the fish swam to it in 4.4 seconds. (Neatorama / Mental Floss / Oneindia 2008)
- Technion (Israel), reported Jan 2009: fish trained to link a sound with feeding (a month of training), released into
  the open sea, still responded to the sound months later; memories of up to 4-5 months. (Jerusalem Post, Practical
  Fishkeeping)
- Conclusion: the 3-second memory is a myth; fish remember for months.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, big_x
from rig import bolto_anim, hop

OUT = "bolto_09_goldfish"
VOICE = [
 "They say goldfish forget everything in three seconds. Every lap: whoa, a castle!",
 "Bolto doesn't buy it. Myth... or true?",
 "In Australia, fifteen-year-old Rory put a red block in his goldfish tank at every meal, for three weeks.",
 "He hid it for six days. When it came back, the fish zoomed to it in four point four seconds!",
 "In Israel, scientists taught fish a dinner sound. Months later, out at sea, they still swam back to it!",
 "Verdict: myth! Fish can remember things for months.",
 "So that goldfish totally remembers you forgot to feed it yesterday.",
 "Myth or true, what should Bolto test next? Follow for more!",
]
CAP = [
 "They say goldfish forget everything in 3 seconds. Every lap: whoa, a castle!",
 "Bolto doesn't buy it. Myth... or true?",
 "In Australia, 15-year-old Rory put a red block in his goldfish tank at every meal, for 3 weeks.",
 "He hid it for 6 days. When it came back, the fish zoomed to it in 4.4 seconds!",
 "In Israel, scientists taught fish a dinner sound. Months later, out at sea, they still swam back to it!",
 "Verdict: MYTH! Fish can remember things for months.",
 "So that goldfish totally remembers you forgot to feed it yesterday.",
 "Myth or true, what should Bolto test next? Follow for more!",
]
KEY = {"forget", "everything", "3", "seconds.", "castle!", "myth...", "true?", "australia,", "15-year-old", "red",
       "block", "weeks.", "6", "days.", "zoomed", "4.4", "seconds!", "israel,", "dinner", "sound.", "months", "later,",
       "sea,", "swam", "myth!", "months.", "remembers", "forgot", "yesterday.", "next?", "more!"}
STILLS = [3.2, 2.6, 0.4, 3.3, 1.5, 2.8, 3.3, 3.2]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255)
ORG = (255, 140, 40); ORGD = (220, 96, 30)
WALL = (86, 96, 140); WALL2 = (98, 108, 152); WOOD = (150, 100, 70); WOODD = (118, 78, 56)
GLASS = (200, 232, 246); WATER = (110, 190, 230); WATERD = (80, 160, 210)
FLOOR = 1250
BX, BY, BRX, BRY = 470, 920, 230, 200          # fishbowl centre / radii (bottom sits on the table at 1110)
TBL = BY + BRY - 10

# ---------------- helpers ----------------
def fish(c, x, y, t, s=1.0, d=1, body=ORG, fin=ORGD, angry=False, mouth="smile", speed=0.0):
    """Cartoon fish facing d (+1 right, -1 left). speed>0 draws speed lines behind it."""
    wig = math.sin(t * (14 + speed * 10)) * 0.25
    if speed > 0:
        for k in range(3):
            yy = y + (k - 1) * 26 * s
            c.line([(x - d * (110 + k * 12) * s, yy), (x - d * (210 + k * 30) * s, yy)], fill=WHITE, w=8)
    tx = x - d * 62 * s
    c.poly([(tx + d * 10 * s, y), (tx - d * 52 * s, y - (40 + 18 * wig) * s), (tx - d * 40 * s, y), (tx - d * 52 * s, y + (40 - 18 * wig) * s)], fill=fin, w=5)
    c.poly([(x - d * 20 * s, y - 34 * s), (x + d * 6 * s, y - 62 * s), (x + d * 26 * s, y - 34 * s)], fill=fin, w=5)
    c.ell(x, y, 70 * s, 46 * s, fill=body, w=6)
    c.poly([(x - d * 10 * s, y + 8 * s), (x - d * 34 * s, y + 30 * s + 8 * wig * s), (x + d * 4 * s, y + 22 * s)], fill=fin, w=4)
    ex, ey = x + d * 34 * s, y - 12 * s
    c.ell(ex, ey, 16 * s, 16 * s, fill=WHITE, w=4)
    c.rect(ex + d * 2 * s - 5 * s, ey - 6 * s, ex + d * 2 * s + 6 * s, ey + 6 * s, fill=INK, w=0)
    if angry:
        c.line([(ex - 20 * s, ey - 26 * s - d * 6 * s), (ex + 20 * s, ey - 26 * s + d * 6 * s)], fill=INK, w=8)
    mx, my = x + d * 58 * s, y + 14 * s
    if mouth == "o": c.ell(mx, my, 8 * s, 9 * s, fill=(120, 36, 50), w=4)
    elif mouth == "flat": c.line([(mx - 10 * s, my), (mx + 2 * s, my)], fill=INK, w=5)
    else: c.arc(mx - d * 6 * s, my - 6 * s, 10 * s, 8 * s, 20, 160, fill=INK, w=4)

def bubbles(c, t, x, y, n=4, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * 0.7 + rnd.random()) % 1
        c.ell(x + rnd.uniform(-30, 30) + 6 * math.sin(t * 4 + k), y - ph * 220, 8, 8, fill=None, ol=WHITE, w=4)

def castle(c, x, y, s=1.0):
    c.rect(x - 50 * s, y - 80 * s, x + 50 * s, y, fill=(170, 170, 190), w=5)
    for k in (-1, 1): c.rect(x + k * 50 * s - 18 * s, y - 120 * s, x + k * 50 * s + 18 * s, y, fill=(150, 150, 172), w=5)
    for k in range(3): c.rect(x - 40 * s + k * 30 * s, y - 96 * s, x - 24 * s + k * 30 * s, y - 80 * s, fill=(150, 150, 172), w=3)
    c.rect(x - 16 * s, y - 40 * s, x + 16 * s, y, fill=INK, w=0, r=12 * s)
    c.line([(x + 50 * s, y - 120 * s), (x + 50 * s, y - 160 * s)], fill=INK, w=4)
    c.poly([(x + 50 * s, y - 160 * s), (x + 84 * s, y - 150 * s), (x + 50 * s, y - 140 * s)], fill=RED, w=3)

def bowl(c, t, inner=None):
    """Big round fishbowl on its table; inner(c) draws what swims inside (between water and glass shine)."""
    c.rect(BX - 290, TBL, BX + 290, TBL + 34, fill=WOOD, w=6)
    for lx in (BX - 260, BX + 240): c.rect(lx, TBL + 34, lx + 20, FLOOR, fill=WOODD, w=5)
    c.ell(BX, BY, BRX, BRY, fill=GLASS, w=0)
    wl = BY - BRY * 0.62 + 6 * math.sin(t * 2)
    pts = []
    for k in range(41):
        a = k / 40 * 2 * math.pi
        pts.append((BX + BRX * math.cos(a), max(wl, BY + BRY * math.sin(a))))
    c.poly(pts, fill=WATER, ol=None, w=0)
    c.rect(BX - 150, BY + BRY - 60, BX + 150, BY + BRY - 18, fill=(230, 180, 90), w=0, r=14)
    for k in range(9): c.rect(BX - 130 + k * 30, BY + BRY - 50 + (k % 2) * 12, BX - 116 + k * 30, BY + BRY - 36 + (k % 2) * 12, fill=(255, 120, 140) if k % 3 else (120, 200, 120), w=0)
    castle(c, BX - 90, BY + BRY - 44, 0.8)
    c.line([(BX + 120, BY + BRY - 40), (BX + 110 + 10 * math.sin(t * 2), BY + 40)], fill=(70, 170, 90), w=14)
    bubbles(c, t, BX + 60, BY + BRY - 60)
    if inner: inner(c)
    c.line([(BX - 160, wl + 4), (BX + 160, wl + 4)], fill=WHITE, w=5)
    c.arc(BX - 40, BY - 10, BRX - 40, BRY - 40, 200, 250, fill=WHITE, w=10)
    c.ell(BX, BY, BRX, BRY, fill=None, ol=INK, w=7)
    c.ell(BX, BY - BRY * 0.86, BRX * 0.55, 22, fill=GLASS, ol=INK, w=6)

def room(c, t, window=True):
    """Living-room wall with a big window to the sky, wooden floor."""
    c.rect(-10, -10, W + 10, 320, fill=WALL, w=0)
    c.rect(-10, 320, 600, 780, fill=None, ol=None, w=0)
    c.rect(-10, 320, 80, FLOOR, fill=WALL, w=0); c.rect(600, 320, W + 10, FLOOR, fill=WALL, w=0)
    c.rect(-10, 780, W + 10, FLOOR, fill=WALL, w=0)
    for k in range(7): c.rect(k * 160 + 40, 780, k * 160 + 70, FLOOR, fill=WALL2, w=0)
    c.rect(80, 320, 600, 780, fill=None, ol=(240, 240, 235), w=18)
    c.line([(340, 320), (340, 780)], fill=(240, 240, 235), w=12)
    c.rect(60, 300, 620, 800, fill=None, ol=INK, w=6)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=WOOD, w=6)
    for k in range(5): c.line([(-10, FLOOR + 40 + k * 70), (W + 10, FLOOR + 40 + k * 70)], fill=WOODD, w=6)
    c.rect(-10, FLOOR - 24, W + 10, FLOOR, fill=(240, 236, 228), w=5)

def speech(c, x, y, txt, p, sz=32, tail=(0, 1)):
    if p <= 0: return
    wd = c.tw(txt, sz) / 2 + 40
    c.rect(x - wd * p, y - 50 * p, x + wd * p, y + 50 * p, fill=WHITE, w=6, r=24)
    c.poly([(x - 20 + tail[0] * 40, y + 46), (x + 20 + tail[0] * 40, y + 46), (x + tail[0] * 90, y + 96)], fill=WHITE, w=0)
    if p > 0.95: c.text(txt, x, y + 2, sz, fill=INK, sw=0)

def stamp(c, u, txt, y=420, col=YEL, fg=INK, wdt=None, sz=52):
    q = back(u / 0.3)
    if q <= 0: return
    wdt = wdt or (c.tw(txt, sz) + 120)
    c.rect(540 - wdt / 2 * q, y - 64, 540 + wdt / 2 * q, y + 64, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def bowl_fish_path(t, w=3.6):
    """Laps around the bowl: returns x, y, dir."""
    x = BX + 120 * math.sin(t * w)
    d = 1 if math.cos(t * w) >= 0 else -1
    return x, BY + 40 + 18 * math.sin(t * w * 2), d

# ---------------- scenes ----------------
def s1(t, dur):  # hook: goldfish laps the bowl, every lap "WHOA! A CASTLE!"
    c = sky(t); room(c, t)
    fx, fy, fd = bowl_fish_path(t)
    lap = t * 3.6 / (2 * math.pi) + 0.25
    ph = lap % 1
    bowl(c, t, lambda c: fish(c, fx, fy, t, 0.9, fd, mouth="o" if ph < 0.4 else "smile"))
    if lap > 1:
        speech(c, BX, 520, "WHOA! A CASTLE!", back(ph / 0.15) if ph < 0.6 else 0, sz=24, tail=(-1, 1))
        c.text(f"LAP {int(lap)}", 880, 700, 34, fill=YEL, sw=8)
    title(c, t, "3-SEC MEMORY?", y=200)
    arms = "point_l" if t < 2.2 else ("shrug" if t < 3.6 else "talk")
    bolto_anim(c, 880, FLOOR, t, arms=arms, talk=True, look=-1, mouth="grin" if t > 3.6 else "smile")
    pops = [(k + 0.75) * 2 * math.pi / 3.6 for k in range(1, 4)]
    for tp in pops: c.shake(t, tp, dur=0.2, amp=8)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def sign(c, x, y, txt, col, q, tilt=0.0):
    if q <= 0: return
    c.line([(x, y + 60), (x, y + 60 + 180 * q)], fill=WOODD, w=16)
    c.rect(x - 150 * q, y - 70 * q + tilt, x + 150 * q, y + 70 * q - tilt, fill=col, w=8, r=16)
    if q > 0.7: c.text(txt, x, y, 54, fill=WHITE, sw=8)

def s2(t, dur):  # MYTH / TRUE signs pop, Bolto shakes his head, hops between them
    c = sky(t); room(c, t)
    fx, fy, fd = bowl_fish_path(t)
    bowl(c, t, lambda c: fish(c, fx, fy, t, 0.9, fd))
    sign(c, 250, 440, "MYTH", RED, back((t - 0.9) / 0.3))
    sign(c, 830, 440, "TRUE", GRN, back((t - 1.3) / 0.3))
    if t > 1.3: c.text("?", 540, 420, 110 + 10 * math.sin(t * 8), fill=YEL, sw=10)
    hp, sq, st = hop(t, 1.6, air=0.45, h=150)
    if t < 0.9:
        bolto_anim(c, 860, FLOOR, t, arms="hips", talk=True, look=-1 if int(t * 5) % 2 else 1, mouth="smile")
    else:
        bolto_anim(c, 860, FLOOR - hp, t, squash=sq, arms="up" if st == "air" else "shrug", talk=True, mouth="o",
                   jump=1.0 if st == "air" else 0.0)
    if t < 0.9: title(c, t, "NOPE.", y=200, col=WHITE)
    z = 1.0 + 0.2 * ease((t - 2.3) / 0.3) if t > 2.3 else 1.0
    c.shake(t, 1.6 + 0.14 + 0.45, dur=0.25, amp=14, zoom=z, fx=540, fy=960)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

TK = (300, 760, 820, 1110)  # aquarium box x0, y0, x1, y1
def tank(c, t, inner=None):
    x0, y0, x1, y1 = TK
    c.rect(x0 - 40, y1, x1 + 40, y1 + 34, fill=WOOD, w=6)
    for lx in (x0 - 20, x1): c.rect(lx, y1 + 34, lx + 20, FLOOR, fill=WOODD, w=5)
    c.rect(x0, y0, x1, y1, fill=GLASS, w=0)
    c.rect(x0, y0 + 40 + 4 * math.sin(t * 2), x1, y1, fill=WATER, w=0)
    c.rect(x0, y1 - 40, x1, y1, fill=(230, 180, 90), w=0)
    c.line([(x0 + 60, y1 - 40), (x0 + 50 + 10 * math.sin(t * 2), y0 + 120)], fill=(70, 170, 90), w=14)
    bubbles(c, t, x0 + 120, y1 - 50, seed=5)
    if inner: inner(c)
    c.line([(x0 + 30, y0 + 30), (x0 + 90, y0 + 30)], fill=WHITE, w=6)
    c.rect(x0, y0, x1, y1, fill=None, ol=INK, w=8)
    c.rect(x0 - 10, y0 - 14, x1 + 10, y0 + 6, fill=(60, 64, 80), w=5)

def red_block(c, x, y):
    c.rect(x - 34, y - 34, x + 34, y + 34, fill=RED, w=6)
    c.rect(x - 22, y - 22, x - 6, y - 6, fill=(255, 120, 120), w=0)

def flakes(c, t, x, y0, start, seed=1):
    rnd = random.Random(seed)
    for k in range(8):
        u = t - start - k * 0.04
        if u < 0 or u > 0.9: continue
        fx = x + rnd.uniform(-40, 40)
        c.rect(fx - 6, y0 + u * 260 - 6, fx + 6, y0 + u * 260 + 4, fill=(230, 170, 60), w=0)

def calendar(c, x, y, top, big, flip_u=1.0):
    c.rect(x - 140, y - 110, x + 140, y + 110, fill=WHITE, w=6, r=8)
    c.rect(x - 140, y - 110, x + 140, y - 50, fill=RED, w=6, r=8)
    c.text(top, x, y - 80, 24, fill=WHITE, sw=0)
    if flip_u < 1: c.rect(x - 110, y - 40, x + 110, y - 40 + 140 * (1 - flip_u), fill=(220, 220, 228), w=0)
    c.text(big, x, y + 30, 64, fill=INK, sw=0)
    for k in (-60, 60): c.ell(x + k, y - 110, 10, 14, fill=(150, 150, 160), w=4)

def s3(t, dur):  # Australia: Rory (15) feeds the fish next to a red block, 3 weeks of training flip by
    c = sky(t, kind="day"); room(c, t)
    week = min(3, 1 + int(t / max(0.8, (dur - 1.2) / 3)))
    period = 1.3; u = t % period; n = int(t / period)
    speed_k = 1.0 + 0.5 * min(n, 3)
    a = ease(min(1, u * speed_k / 0.9))
    fx = lerp(390, 640, a); fd = 1 if a < 1 else (1 if int(t * 4) % 2 else -1)
    def inner(c):
        red_block(c, 680, 850)
        flakes(c, t, 690, 800, n * period + 0.05, seed=n)
        fish(c, fx, 980, t, 0.75, fd, speed=1 if 0.05 < a < 0.95 else 0, mouth="o" if a >= 1 else "smile")
    tank(c, t, inner)
    rx = 150
    from people import person
    person(c, rx + 40, FLOOR, t, shirt=(70, 140, 210), pants=(60, 66, 90), hair=(196, 140, 70), arms="point" if u < 0.5 else "talk", talk=False, mouth="smile")
    c.text("RORY, 15", rx + 50, 860, 22, fill=YEL, sw=8)
    calendar(c, 880, 460, "WEEK", f"{week}", ease((t % ((dur - 1.2) / 3)) / 0.2))
    title(c, t, "AUSTRALIA", y=200, col=GRN, fg=WHITE)
    bolto_anim(c, 940, FLOOR, t, arms="talk" if t < 2.0 else "point_l", talk=True, look=-1, mouth="smile")
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def stopwatch(c, x, y, val, hot=False):
    c.rect(x - 14, y - 128, x + 14, y - 100, fill=(150, 150, 160), w=5)
    c.ell(x, y, 100, 100, fill=WHITE, w=8)
    c.text(f"{val:.1f}s", x, y + 4, 40, fill=RED if hot else INK, sw=0)

def s4(t, dur):  # block hidden 6 days (fish bored), block drops back in, fish ZOOMS, stopwatch stops at 4.4 s
    c = sky(t, kind="day"); room(c, t)
    t_drop = 1.7; t_land = t_drop + 0.35; t_arrive = t_land + 0.55
    day = min(6, 1 + int(t / (t_drop / 6)))
    if t < t_land:
        by = 850 if t < 0 else (lerp(560, 850, min(1, ((t - t_drop) / 0.35) ** 2)) if t > t_drop else None)
    else:
        by = 850 - 30 * abs(math.sin((t - t_land) * 12)) * max(0, 1 - (t - t_land) / 0.4)
    if t < t_arrive - 0.45:
        fx = 400 + 30 * math.sin(t * 1.5); fy = 1000; fd = 1 if math.cos(t * 1.5) > 0 else -1; spd = 0
    else:
        a = ease((t - (t_arrive - 0.45)) / 0.45); fx = lerp(400, 630, a); fy = lerp(1000, 960, a); fd = 1; spd = 1 if a < 1 else 0
    def inner(c):
        if by is not None: red_block(c, 680, by)
        fish(c, fx, fy, t, 0.75, fd, speed=spd, mouth="flat" if t < t_drop else "o")
        if t < t_drop: c.text("z", fx - 40 + 10 * math.sin(t * 3), fy - 90 - (t * 60) % 60, 30, fill=WHITE, sw=6)
    tank(c, t, inner)
    if t < t_drop + 0.3:
        calendar(c, 880, 460, "DAY", f"{day}", ease((t % (t_drop / 6)) / 0.12))
    if t > t_land:
        val = min(4.4, 4.4 * (t - t_land) / 0.55)
        stopwatch(c, 820, 540, val, hot=val >= 4.4)
    if t > t_arrive + 0.2: stamp(c, t - t_arrive - 0.2, "4.4 SECONDS!", y=330, col=YEL)
    elif t < t_land: title(c, t, "6 DAYS LATER", y=200, col=WHITE)
    arms = "talk" if t < t_drop else ("flail" if t < t_arrive + 0.4 else "up")
    bolto_anim(c, 940, FLOOR, t, arms=arms, talk=True, look=-1, mouth="o" if t > t_drop else "smile")
    z = 1.0 + 0.2 * ease((t - t_arrive) / 0.25) if t > t_arrive else 1.0
    c.shake(t, t_arrive, dur=0.3, amp=16, zoom=z, fx=660, fy=960)
    c.shake(t, t_land, dur=0.2, amp=8) if t < t_arrive else None
    caption(c, CAP[3], dur, t, y=1480); return c.out()

SEA = 800
def s5(t, dur):  # Israel: Bolto on a boat, a loudspeaker under water plays the dinner sound, a school of fish returns
    c = sky(t, kind="day")
    for k in range(7):
        col = tuple(int(lerp(a_, b_, k / 6)) for a_, b_ in zip((70, 160, 210), (20, 60, 120)))
        c.rect(-10, SEA + k * 100, W + 10, SEA + (k + 1) * 100 + 4, fill=col, w=0)
    c.rect(-10, 1400, W + 10, px.H + 10, fill=(214, 186, 120), w=6)
    for k in range(10): c.ell(60 + k * 110, 1430 + (k % 3) * 18, 18, 8, fill=(190, 160, 100), w=0)
    for k in range(5):
        c.line([(k * 230 + 40, 1400), (k * 230 + 40 + 14 * math.sin(t * 2 + k), 1260)], fill=(60, 150, 80), w=16)
    bob = 8 * math.sin(t * 2.2)
    deck = SEA - 30 + bob
    c.poly([(120, deck), (560, deck), (500, deck + 90), (170, deck + 90)], fill=(190, 80, 60), w=7)
    c.rect(110, deck - 16, 570, deck, fill=(240, 236, 228), w=6)
    for k in range(8): c.line([(k * 150 - (t * 60) % 150, SEA), (k * 150 + 60 - (t * 60) % 150, SEA)], fill=WHITE, w=6)
    c.line([(480, deck + 40), (480, 960 + bob)], fill=INK, w=5)
    sx, sy = 480, 1000 + bob
    c.rect(sx - 50, sy - 40, sx + 50, sy + 40, fill=(60, 60, 72), w=6, r=8)
    c.ell(sx + 20, sy, 26, 26, fill=(150, 150, 170), w=5)
    for k in range(3):
        r = 40 + ((t * 120 + k * 50) % 150)
        c.arc(sx + 30, sy, r, r, -40, 40, fill=YEL, w=6)
    nx, ny = (sx + 120, sy - 70) if int(t * 3) % 2 else (sx + 170, sy - 40)
    c.ell(nx, ny, 16, 12, fill=YEL, w=4); c.line([(nx + 14, ny), (nx + 14, ny - 60)], fill=INK, w=6)
    c.line([(nx + 14, ny - 60), (nx + 36, ny - 44)], fill=INK, w=6)
    t_come = 1.2
    rnd = random.Random(7)
    for k in range(7):
        oy = 900 + rnd.uniform(0, 340); ox = rnd.uniform(0, 260); dl = rnd.uniform(0, 0.8)
        a = ease((t - t_come - dl) / 1.8)
        fx = lerp(1250 + ox, 640 + ox * 0.6, a) + 10 * math.sin(t * 5 + k)
        fish(c, fx, oy + 8 * math.sin(t * 3 + k), t + k, 0.55, -1, body=(170, 180, 196), fin=(120, 130, 150), speed=1 if 0.05 < a < 0.95 else 0)
    bolto_anim(c, 330, deck - 16, t, arms="talk" if t < 2.6 else "pump", talk=True, look=1, mouth="grin" if t > 2.6 else "smile")
    title(c, t, "ISRAEL", y=200, col=(70, 120, 220), fg=WHITE)
    if t > 2.6: stamp(c, t - 2.6, "MONTHS LATER!", y=370, col=YEL)
    caption(c, CAP[4], dur, t, y=1520); return c.out()

def s6(t, dur):  # Verdict: MYTH! stamp slams; the goldfish leaps out of the bowl in victory and splashes back
    c = sky(t); room(c, t)
    t_jump = 1.1
    u = t - t_jump
    if 0 < u < 0.9:
        a = u / 0.9; jx = BX + lerp(-60, 60, a); jy = BY - 40 - 520 * 4 * a * (1 - a)
        bowl(c, t)
        fish(c, jx, jy, t, 0.9, 1, mouth="o")
        c.text("YEAH!", jx, jy - 110, 40, fill=YEL, sw=8) if 0.2 < a < 0.8 else None
    else:
        fx, fy, fd = bowl_fish_path(t)
        bowl(c, t, lambda c: fish(c, fx, fy, t, 0.9, fd, mouth="smile"))
    if u > 0.9:
        for k in range(6):
            q = (u - 0.9) / 0.5
            if q < 1:
                ang = math.pi * (0.15 + 0.7 * k / 5)
                c.ell(BX + 60 + math.cos(ang) * 160 * q, BY - BRY * 0.6 - math.sin(ang) * 160 * q + 300 * q * q, 12, 12, fill=WATER, w=3)
    q = back(t / 0.25)
    if q > 0:
        c.rect(540 - 280 * q, 460 - 110 * q, 540 + 280 * q, 460 + 110 * q, fill=RED, w=10, r=20)
        if q > 0.7: c.text("MYTH!", 540, 464, 100, fill=WHITE, sw=10)
    title(c, t - 0.1, "VERDICT", y=170, col=WHITE)
    if t > 2.2: c.text("MONTHS OF MEMORY", 540, 640, 40, fill=YEL, sw=10)
    bolto_anim(c, 880, FLOOR, t, arms="pump" if t < 2.2 else "point_l", talk=True, mouth="grin", look=-1)
    c.shake(t, 0.25, dur=0.3, amp=18)
    c.shake(t, t_jump + 0.9, dur=0.2, amp=10) if t > t_jump + 0.9 else None
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def food_can(c, x, y, s=1.0):
    c.rect(x - 40 * s, y - 50 * s, x + 40 * s, y + 50 * s, fill=(240, 200, 60), w=5)
    c.rect(x - 40 * s, y - 60 * s, x + 40 * s, y - 44 * s, fill=RED, w=5)
    fish(c, x, y + 8 * s, 0, 0.3 * s, 1)

def s7(t, dur):  # the goldfish glares at Bolto; thought bubble: empty food can, YESTERDAY; Bolto backs away sweating
    c = sky(t); room(c, t)
    t_glare = 1.0
    def inner(c):
        if t < t_glare:
            fx, fy, fd = bowl_fish_path(t)
            fish(c, fx, fy, t, 0.9, fd)
        else:
            fish(c, BX + 90 + 4 * math.sin(t * 30) * (t < t_glare + 0.3), BY + 30, t, 1.1, 1, angry=True, mouth="flat")
    bowl(c, t, inner)
    if t > t_glare + 0.2:
        p = back((t - t_glare - 0.2) / 0.3)
        c.ell(BX + 170, BY - 250, 14 * p, 12 * p, fill=WHITE, w=5)
        c.ell(BX + 120, BY - 310, 22 * p, 18 * p, fill=WHITE, w=5)
        c.ell(BX - 10, BY - 470, 250 * p, 140 * p, fill=WHITE, w=6)
        if p > 0.9:
            food_can(c, BX - 10, BY - 510, 0.7)
            big_x(c, t - t_glare - 0.5, x=BX + 40, y=BY - 490, size=70)
            c.text("YESTERDAY", BX - 10, BY - 400, 20, fill=RED, sw=0)
    if t < t_glare:
        bolto_anim(c, 860, FLOOR, t, arms="talk", talk=True, look=-1, mouth="smile")
    else:
        x0, x1 = 860, 960; a = min(1, (t - t_glare - 0.6) / 1.0) if t > t_glare + 0.6 else 0
        x = lerp(x0, x1, a)
        bolto_anim(c, x, FLOOR, t, arms="cover", walk=(x - x0) / 140 if 0 < a < 1 else None, talk=True, mouth="o", look=-1)
        c.ell(x + 70, FLOOR - 250 + ((t * 80) % 40), 10, 14, fill=(140, 210, 255), w=4)
    if t > t_glare + 1.6: stamp(c, t - t_glare - 1.6, "IT REMEMBERS.", y=200, col=RED, fg=WHITE)
    z = 1.0 + 0.35 * ease((t - t_glare) / 0.3) if t_glare < t < t_glare + 1.6 else 1.0
    c.shake(t, t_glare, dur=0.3, amp=12, zoom=z, fx=BX + 120, fy=BY - 120)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # Bolto feeds the fish (finally), then the outro with a goldfish swimming around him
    if t < 2.2:
        c = sky(t); room(c, t)
        fx, fy, fd = bowl_fish_path(t, 5)
        def inner(c):
            flakes(c, t, BX + 40, BY - BRY * 0.6, 0.3, seed=9); flakes(c, t, BX - 20, BY - BRY * 0.6, 0.7, seed=4)
            fish(c, fx, fy, t, 0.9, fd, mouth="o")
        bowl(c, t, inner)
        bolto_anim(c, 820, FLOOR, t, arms="point_l" if t < 1.1 else "shrug", talk=True, mouth="grin", look=-1)
        if t > 0.8: c.text("TEST NEXT?", 540, 300, 56, fill=YEL, sw=10)
        c.camera(1.0 + 0.2 * ease(t / 2.0), 640, 950)
        caption(c, CAP[7], dur, t, y=1480); return c.out()
    u = t - 2.2
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(u / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = u * 2.4
    fd = -1 if math.cos(ang) > 0 else 1
    fy = 820 + 60 * math.sin(ang * 2)
    hp, sq, st = hop(u, 0.5, air=0.45, h=120)
    if math.sin(ang) < 0: fish(c, 540 + 360 * math.sin(ang + math.pi / 2), fy, t, 0.7, fd)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < u < 1.2, jump=1.0 if st == "air" else 0.0)
    if math.sin(ang) >= 0: fish(c, 540 + 360 * math.sin(ang + math.pi / 2), fy, t, 0.7, fd)
    if u > 0.5:
        pp = 1 + 0.05 * math.sin(u * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(u, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    rng = L.rng
    # s1: bubbles, water swirl, a "whoa" boing at every lap
    for k in range(int(durs[0] / 0.35)): put(L.bubble(), S[0] + 0.1 + k * 0.35, 0.5)
    for k in range(1, 4): put(L.tone(400, 900, 0.2, 0.12) * 0.4, S[0] + (k + 0.75) * 2 * math.pi / 3.6, 0.8); put(L.ding(1568), S[0] + (k + 0.75) * 2 * math.pi / 3.6 + 0.1, 0.4)
    # s2: head-shake swish, sign pops, quiz tones, jump + landing
    put(L.whoosh(0.25), S[1] + 0.2, 0.5); put(L.pop(), S[1] + 0.9, 0.9); put(L.pop(), S[1] + 1.3, 0.9)
    put(L.sq(880, 0.15, 0.2), S[1] + 1.0, 0.6); put(L.sq(1175, 0.2, 0.2), S[1] + 1.4, 0.6)
    put(L.jump(), S[1] + 1.75, 0.7); put(L.thump(), S[1] + 1.6 + 0.14 + 0.45, 1.0)
    # s3: flakes sprinkle, fish dashes, calendar flips
    for k in range(int(durs[2] / 1.3) + 1):
        put(L.lp(rng.standard_normal(int(0.25 * L.SR)), 3) * L.env(int(0.25 * L.SR), 0.01, 0.08) * 0.4, S[2] + k * 1.3 + 0.05, 0.6)
        put(L.splash() * 0.3, S[2] + k * 1.3 + 0.5, 0.5); put(L.coin(), S[2] + k * 1.3 + 0.9, 0.35)
    for k in range(3): put(L.zip_(0.12), S[2] + k * max(0.8, (durs[2] - 1.2) / 3), 0.5)
    # s4: calendar flips, block splash, zoom, stopwatch ding
    for k in range(6): put(L.zip_(0.08), S[3] + k * 1.7 / 6, 0.5)
    put(L.whoosh(0.3), S[3] + 1.7, 0.6); put(L.splash(), S[3] + 2.05, 0.9)
    put(L.rise(0.45), S[3] + 2.15, 0.6); put(L.ding(), S[3] + 2.6, 0.9); put(L.thump(), S[3] + 2.6, 0.7)
    put(L.powerup(), S[3] + 2.85, 0.6)
    # s5: waves, underwater speaker beeps (the dinner sound), fish swooshes, chime
    put(L.wind(durs[4]) * 0.5, S[4], 0.5)
    for k in range(int(durs[4] / 0.6)): put(L.seq([523, 784], 0.1, 0.14), S[4] + 0.2 + k * 0.6, 0.6)
    for k in range(10): put(L.bubble(), S[4] + rng.uniform(0, durs[4]), 0.5)
    put(L.whoosh(0.6), S[4] + 1.2, 0.7); put(L.whoosh(0.5), S[4] + 1.8, 0.6)
    put(L.chime(), S[4] + 2.6, 0.7)
    # s6: verdict slam, fish jump + splash, cheer jingle
    put(L.boom(), S[5] + 0.2, 0.9); put(L.crack(), S[5] + 0.25, 0.7)
    put(L.jump(), S[5] + 1.1, 0.8); put(L.splash(), S[5] + 2.0, 1.0)
    put(L.seq([523, 659, 784, 1047], 0.09, 0.18), S[5] + 2.2, 0.6)
    # s7: glare sting, thought pop, X buzz, nervous footsteps, sweat drips
    put(L.sq(147, 0.5, 0.25, 0.3), S[6] + 1.0, 0.9); put(L.thump(), S[6] + 1.0, 0.6)
    put(L.pop(), S[6] + 1.2, 0.8); put(L.sq(110, 0.4, 0.3, 0.3), S[6] + 1.5, 0.8)
    for k in range(4): put(L.thump() * 0.3, S[6] + 1.65 + k * 0.25, 0.5)
    for k in range(3): put(L.tone(1400, 700, 0.1, 0.05) * 0.3, S[6] + 1.4 + k * 0.5, 0.5)
    put(L.pop(), S[6] + 2.6, 0.8)
    # s8: food sprinkle, happy gulps, outro jump
    put(L.lp(rng.standard_normal(int(0.5 * L.SR)), 3) * L.env(int(0.5 * L.SR), 0.01, 0.2) * 0.4, S[7] + 0.3, 0.6)
    for k in range(3): put(L.bubble(), S[7] + 0.9 + k * 0.2, 0.8)
    put(L.thump(), S[7] + 2.2 + 1.09, 0.6)
