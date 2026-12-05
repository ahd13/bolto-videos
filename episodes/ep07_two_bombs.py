"""Episode 07: TRUE STORY - The man who survived both atomic bombs (Tsutomu Yamaguchi, 1945)
(cold open: Aug 9 1945, a bandaged man tells his boss a crazy story, the window flashes -> rewind 3 days ->
 ship engineer on a 3-month work trip in Hiroshima -> last day, forgot his name stamp -> 8:15 flash ~3 km away ->
 thrown into a potato field, burned, alive -> shelter, train home to Nagasaki -> tells his boss, boss: "crazy" ->
 flash again, same distance, survives -> 2009 official -> lived to 93, "never again" -> outro)
Told with respect: no jokes about the bombings themselves, no injuries shown beyond bandages. The man is drawn as a
generic pixel person (no likeness); his real name is in the narration.
Facts (checked 2026-12-05):
- Tsutomu Yamaguchi, 29, engineer/draftsman designing oil tankers for Mitsubishi Heavy Industries, on a roughly
  three-month business trip in Hiroshima; 6 Aug 1945 was meant to be his last day (History.com, Evan Andrews,
  "The Man Who Survived Two Atomic Bombs"; Wikipedia "Tsutomu Yamaguchi").
- On the way out he realised he had forgotten his hanko (name stamp) and went back to the workplace (Wikipedia).
- 8:15 a.m., about 3 km (under 2 miles) from ground zero; thrown into a potato patch; burns to the upper body,
  both eardrums ruptured (History.com; Wikipedia).
- Spent the night in an air-raid shelter, then took a train back home to Nagasaki (History.com: overnight train).
- 9 Aug, about 11 a.m., describing the Hiroshima blast to his director, who called him crazy (mad); the Nagasaki
  bomb exploded, again about 3 km away; he dropped to the floor and survived (History.com; Wikipedia).
- 24 March 2009: Japan officially recognised him as a survivor of both bombings, the only person so recognised
  (Wikipedia; Guinness World Records "First confirmed person to survive two nuclear attacks").
- Died 4 January 2010 in Nagasaki, aged 93; in his later years he campaigned against nuclear weapons and spoke at
  the United Nations in 2006 (Wikipedia; History.com).
"""
import math, random
import px
from px import C, W, S, INK, stars, sun, ease, back, lerp, caption
from scenes_lib import bolto, title, sky, check

OUT = "bolto_07_two_bombs"
VOICE = [
 "August ninth, nineteen forty-five. A man tells his boss a crazy story... and then the window flashes white.",
 "Wait. Rewind. Three days earlier.",
 "Meet Tsutomu Yamaguchi. Twenty-nine, ship engineer, on a three-month work trip in Hiroshima.",
 "August sixth is his last day. Bags packed... and he forgot his name stamp. Classic. He walks back to get it.",
 "Eight fifteen in the morning. A blinding flash. He's about three kilometers away.",
 "The blast throws him into a potato field. Burned, ears ringing... but alive.",
 "He spends the night in a shelter, then takes a train home... to Nagasaki.",
 "Home at last. Bandages on. Nobody knows what's coming next.",
 "August ninth. He goes to work and tells his boss: one bomb wiped out a whole city.",
 "His boss says he's crazy. And right then... a flash. Again.",
 "Same distance. About three kilometers. He drops to the floor... and survives. Again.",
 "In two thousand nine, Japan made it official. The only person recognized as surviving both bombs.",
 "He lived to ninety-three, and spent his last years telling the world: never again.",
 "Luckiest or unluckiest man ever? Tell us below, and follow for more true stories!",
]
CAP = [
 "August 9, 1945. A man tells his boss a crazy story... and then the window flashes white.",
 "Wait. Rewind. 3 days earlier.",
 "Meet Tsutomu Yamaguchi. 29, ship engineer, on a 3-month work trip in Hiroshima.",
 "August 6 is his last day. Bags packed... and he forgot his name stamp. Classic. He walks back to get it.",
 "8:15 in the morning. A blinding flash. He's about 3 km away.",
 "The blast throws him into a potato field. Burned, ears ringing... but alive.",
 "He spends the night in a shelter, then takes a train home... to Nagasaki.",
 "Home at last. Bandages on. Nobody knows what's coming next.",
 "August 9. He goes to work and tells his boss: one bomb wiped out a whole city.",
 "His boss says he's crazy. And right then... a flash. Again.",
 "Same distance. About 3 km. He drops to the floor... and survives. Again.",
 "In 2009, Japan made it official. The only person recognized as surviving both bombs.",
 "He lived to 93, and spent his last years telling the world: never again.",
 "Luckiest or unluckiest man ever? Tell us below, and follow for more true stories!",
]
KEY = {"9,", "1945.", "crazy", "story...", "flashes", "white.", "rewind.", "3", "days", "earlier.", "tsutomu", "yamaguchi.",
       "29,", "3-month", "hiroshima.", "6", "last", "day.", "name", "stamp.", "classic.", "8:15", "blinding", "flash.", "km",
       "away.", "potato", "field.", "alive.", "shelter,", "train", "nagasaki.", "nobody", "next.", "9.", "one", "bomb",
       "whole", "city.", "crazy.", "again.", "same", "distance.", "km.", "survives.", "2009,", "official.", "only", "both",
       "bombs.", "93,", "never", "luckiest", "unluckiest", "below,", "true", "stories!"}
STILLS = [1.5, 0.4, 1.0, 1.5, 0.8, 1.0, 0.8, 1.0, 1.0, 1.0, 0.8, 0.8, 1.0, 1.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255)
SKIN = (238, 188, 148); HAIR = (40, 32, 30); SHIRT = (240, 240, 235); PANTS = (60, 66, 90)
BOSS = (110, 120, 150); WALL = (226, 210, 190); WALLD = (196, 176, 158); WOOD = (150, 100, 70); WOODD = (110, 72, 52)
SOIL = (150, 104, 72); LEAF = (90, 160, 80); LEAFD = (60, 120, 60); NIGHT = (34, 28, 70)
FLOOR = 1250

# ---------------- helpers ----------------
def person(c, x, feet, shirt=SHIRT, hair=HAIR, pants=PANTS, s=1.0, arms=0, glasses=False, bandage=False, mouth=False,
           flip=False, case=False):
    """Generic pixel person (no likeness). arms: 0 down, 1 one arm out (talking/pointing), 2 both up."""
    d = -1 if flip else 1
    c.rect(x - 28 * s, feet - 95 * s, x - 4 * s, feet, fill=pants, w=5)
    c.rect(x + 4 * s, feet - 95 * s, x + 28 * s, feet, fill=pants, w=5)
    c.rect(x - 32 * s, feet - 14 * s, x - 2 * s, feet, fill=INK, w=0); c.rect(x + 2 * s, feet - 14 * s, x + 32 * s, feet, fill=INK, w=0)
    back_arm = (x - d * 58 * s, x - d * 38 * s); front_arm = (x + d * 38 * s, x + d * 58 * s)
    if arms == 2:
        for ax in (back_arm, front_arm): c.rect(min(ax), feet - 300 * s, max(ax), feet - 180 * s, fill=shirt, w=5)
    else:
        c.rect(min(back_arm), feet - 195 * s, max(back_arm), feet - 105 * s, fill=shirt, w=5)
        if arms == 1:
            x0 = x + d * 40 * s; x1 = x + d * 130 * s
            c.rect(min(x0, x1), feet - 195 * s, max(x0, x1), feet - 172 * s, fill=shirt, w=5)
            c.rect(min(x1, x1 + d * 22 * s), feet - 198 * s, max(x1, x1 + d * 22 * s), feet - 170 * s, fill=SKIN, w=4)
        else:
            c.rect(min(front_arm), feet - 195 * s, max(front_arm), feet - 105 * s, fill=shirt, w=5)
            if case:
                cx = x + d * 48 * s
                c.rect(cx - 40 * s, feet - 110 * s, cx + 40 * s, feet - 40 * s, fill=(140, 90, 60), w=5, r=6 * s)
                c.rect(cx - 14 * s, feet - 122 * s, cx + 14 * s, feet - 110 * s, fill=None, ol=INK, w=4)
    c.rect(x - 40 * s, feet - 205 * s, x + 40 * s, feet - 90 * s, fill=shirt, w=5, r=10 * s)
    c.rect(x - 6 * s, feet - 200 * s, x + 6 * s, feet - 150 * s, fill=(70, 80, 110), w=0)  # tie
    c.ell(x, feet - 245 * s, 38 * s, 42 * s, fill=SKIN, w=5)
    c.rect(x - 16 * s, feet - 252 * s, x - 8 * s, feet - 238 * s, fill=INK, w=0); c.rect(x + 8 * s, feet - 252 * s, x + 16 * s, feet - 238 * s, fill=INK, w=0)
    if glasses: c.rect(x - 26 * s, feet - 258 * s, x + 26 * s, feet - 234 * s, fill=None, ol=INK, w=4)
    if mouth: c.rect(x - 8 * s, feet - 224 * s, x + 8 * s, feet - 212 * s, fill=(120, 36, 50), w=0)
    else: c.rect(x - 10 * s, feet - 220 * s, x + 10 * s, feet - 216 * s, fill=INK, w=0)
    c.rect(x - 40 * s, feet - 292 * s, x + 40 * s, feet - 258 * s, fill=hair, w=5, r=14 * s)
    if bandage:
        c.rect(x - 41 * s, feet - 268 * s, x + 41 * s, feet - 256 * s, fill=WHITE, w=4)
        c.rect(x - 58 * s, feet - 180 * s, x - 38 * s, feet - 140 * s, fill=WHITE, w=4)
        c.rect(x - 24 * s, feet - 236 * s, x - 6 * s, feet - 226 * s, fill=WHITE, w=3)

def lying(c, x, y, s=1.0, bandage=False):
    """Person lying on their front, head on the right."""
    c.rect(x - 130 * s, y - 34 * s, x - 30 * s, y - 6 * s, fill=PANTS, w=5)
    c.rect(x - 40 * s, y - 50 * s, x + 70 * s, y - 4 * s, fill=SHIRT, w=5, r=10 * s)
    c.ell(x + 105 * s, y - 36 * s, 36 * s, 32 * s, fill=SKIN, w=5)
    c.rect(x + 80 * s, y - 70 * s, x + 140 * s, y - 46 * s, fill=HAIR, w=4, r=8 * s)
    c.rect(x + 50 * s, y - 14 * s, x + 110 * s, y, fill=SHIRT, w=4)
    if bandage: c.rect(x + 74 * s, y - 52 * s, x + 142 * s, y - 42 * s, fill=WHITE, w=3)

def bubble(c, x, y, lines, tail, p=1.0, col=WHITE, fg=INK):
    """Speech bubble centred at (x, y); tail points to (tail_x, tail_y). Each line <= 18 chars."""
    if p <= 0: return
    wd = max(len(l) for l in lines) * 48 + 80; ht = len(lines) * 64 + 50
    c.poly([(x - 40, y + ht / 2 - 8), (x + 30, y + ht / 2 - 8), tail], fill=col, w=6)
    c.rect(x - wd / 2 * p, y - ht / 2 * p, x + wd / 2 * p, y + ht / 2 * p, fill=col, w=7, r=24)
    if p > 0.8:
        for k, l in enumerate(lines): c.text(l, x, y - (len(lines) - 1) * 32 + k * 64, 48, fill=fg, sw=0)

def skyline(c, y, col=(70, 50, 100), seed=4, h=1.0):
    rnd = random.Random(seed); x = -20
    while x < W + 20:
        bw = rnd.uniform(60, 130); bh = rnd.uniform(60, 190) * h
        c.rect(x, y - bh, x + bw, y, fill=col, w=0)
        for k in range(int(bh // 50)):
            if rnd.random() < 0.5: c.rect(x + 16, y - bh + 20 + k * 50, x + 34, y - bh + 38 + k * 50, fill=(255, 200, 120), w=0)
        x += bw + rnd.uniform(4, 20)

def hills(c, y, col=(110, 70, 120)):
    c.poly([(-10, y), (-10, y - 90), (200, y - 170), (420, y - 80), (640, y - 150), (880, y - 60), (1090, y - 130), (1090, y)], fill=col, w=0)

def street(c, y=FLOOR):
    c.rect(-10, y, W + 10, px.H + 10, fill=(120, 110, 125), w=6)
    for k in range(8): c.rect(k * 150 - 20, y + 20, k * 150 + 60, y + 44, fill=(150, 140, 155), w=0)

def office(c, t, glow=0.0):
    """Office wall with a window looking at hills and the sunset; glow 0..1 turns the window white."""
    c.rect(-10, 300, W + 10, FLOOR, fill=WALL, w=6)
    for k in range(7): c.rect(-10, 300 + k * 140, W + 10, 304 + k * 140, fill=WALLD, w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=WOOD, w=6)
    for k in range(9): c.rect(k * 130, FLOOR, k * 130 + 6, px.H, fill=WOODD, w=0)
    wx0, wy0, wx1, wy1 = 330, 400, 900, 820
    if glow < 0.5:
        c.rect(wx0, wy0, wx1, wy1, fill=(255, 160, 100), w=0)
        c.rect(wx0, wy0, wx1, wy0 + 140, fill=(160, 80, 140), w=0)
        c.rect(wx0, wy0 + 140, wx1, wy0 + 260, fill=(230, 110, 120), w=0)
        c.ell(760, 760, 70, 70, fill=(255, 225, 140), w=0)
        c.poly([(wx0, wy1), (wx0, 730), (480, 680), (640, 750), (780, 700), (wx1, 740), (wx1, wy1)], fill=(110, 70, 120), w=0)
    else:
        c.rect(wx0, wy0, wx1, wy1, fill=(255, 255, 235), w=0)
    c.rect(wx0, wy0, wx1, wy1, fill=None, ol=INK, w=10)
    c.line([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], fill=INK, w=10)
    c.line([(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], fill=INK, w=10)
    c.rect(wx0 - 20, wy1, wx1 + 20, wy1 + 24, fill=WOOD, w=5)

def desk(c, x, y=FLOOR):
    c.rect(x - 150, y - 170, x + 150, y - 140, fill=WOOD, w=6)
    c.rect(x - 140, y - 140, x - 110, y, fill=WOODD, w=5); c.rect(x + 110, y - 140, x + 140, y, fill=WOODD, w=5)
    c.rect(x - 90, y - 210, x - 10, y - 170, fill=WHITE, w=5)   # papers
    c.rect(x + 40, y - 230, x + 100, y - 170, fill=(110, 90, 70), w=5)  # pen pot

def flash_over(c, t, at, hold=0.5):
    """Full-screen white flash that fades out in pixel bands."""
    u = t - at
    if u < 0: return
    if u < hold: c.rect(-10, -10, W + 10, px.H + 10, fill=(255, 255, 240), w=0); return
    f = (u - hold) / 0.6
    if f >= 1: return
    for k in range(20):
        if random.Random(k).random() > f: c.rect(-10, k * 96, W + 10, k * 96 + 96, fill=(255, 255, 240), w=0)

def far_cloud(c, x, y, p):
    """Distant pale mushroom-shaped cloud rising over the horizon (p 0..1)."""
    if p <= 0: return
    h = 420 * p
    c.rect(x - 30 - 20 * p, y - h, x + 30 + 20 * p, y, fill=(235, 220, 210), ol=(180, 160, 170), w=5)
    c.ell(x, y - h, 90 + 90 * p, 60 + 50 * p, fill=(245, 230, 220), ol=(180, 160, 170), w=5)
    c.ell(x - 50 * p, y - h - 30 * p, 60 * p + 10, 40 * p + 10, fill=(255, 240, 230), w=0)

def train(c, x, y):
    for k in range(3):
        x0 = x + k * 330
        c.rect(x0, y - 190, x0 + 310, y - 30, fill=(60, 90, 70) if k else (40, 60, 50), w=7, r=14)
        for j in range(3): c.rect(x0 + 30 + j * 92, y - 160, x0 + 90 + j * 92, y - 110, fill=(255, 210, 130), w=5)
        for wx in (x0 + 60, x0 + 250): c.ell(wx, y - 24, 26, 26, fill=(50, 50, 60), w=5)
    c.rect(x + 990, y - 120, x + 1030, y - 40, fill=(40, 60, 50), w=6)

def rails(c, y):
    c.rect(-10, y, W + 10, px.H + 10, fill=(90, 74, 90), w=6)
    c.rect(-10, y - 8, W + 10, y + 6, fill=(170, 170, 185), w=4)
    for k in range(10): c.rect(k * 120, y + 10, k * 120 + 60, y + 26, fill=(120, 90, 70), w=0)

def clock(c, x, y, r, h, m):
    c.ell(x, y, r, r, fill=WHITE, w=8)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        c.rect(x + (r - 26) * math.sin(a) - 5, y - (r - 26) * math.cos(a) - 5, x + (r - 26) * math.sin(a) + 5, y - (r - 26) * math.cos(a) + 5, fill=INK, w=0)
    am = m / 60 * 2 * math.pi; ah = (h % 12 + m / 60) / 12 * 2 * math.pi
    c.line([(x, y), (x + r * 0.75 * math.sin(am), y - r * 0.75 * math.cos(am))], fill=INK, w=10)
    c.line([(x, y), (x + r * 0.5 * math.sin(ah), y - r * 0.5 * math.cos(ah))], fill=RED, w=12)
    c.ell(x, y, 12, 12, fill=INK, w=0)

def date_pill(c, t, txt, y=230, col=(40, 34, 60)):
    title(c, t, txt, y=y, col=col, fg=WHITE)

def stamp(c, x, y, s=1.0, ang=0.0):
    """Little name stamp (hanko): wooden handle on a red base."""
    c.rect(x - 22 * s, y - 110 * s, x + 22 * s, y - 20 * s, fill=(190, 140, 90), w=5, r=10 * s)
    c.rect(x - 30 * s, y - 24 * s, x + 30 * s, y, fill=RED, w=5)

# ---------------- scenes ----------------
def s1(t, dur):  # cold open: office, bandaged man talks to his boss, then the window flashes white
    flash_at = dur - 1.7
    c = sky(t)
    office(c, t, glow=1.0 if t >= flash_at else 0.0)
    date_pill(c, t, "AUG 9, 1945")
    desk(c, 930)
    person(c, 700, FLOOR, shirt=BOSS, glasses=True, flip=True, mouth=2.8 < t < flash_at and int(t * 6) % 2 == 0)
    person(c, 360, FLOOR, bandage=True, arms=1, mouth=t < 2.8 and int(t * 6) % 2 == 0)
    if 0.6 < t < 2.8: bubble(c, 420, 560, ["ONE BOMB...", "A WHOLE CITY!"], (380, 900), back((t - 0.6) / 0.3))
    if 2.8 < t < flash_at: bubble(c, 700, 560, ["CRAZY!"], (720, 920), back((t - 2.8) / 0.3), col=YEL)
    flash_over(c, t, flash_at, hold=0.9)
    if t > flash_at + 1.0: c.text("WAIT, WHAT?", 540, 1000, 64, fill=YEL, sw=9)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # rewind: Bolto in the sunset, VHS-style rewind lines, big ◀◀ and "3 DAYS EARLIER"
    c = sky(t)
    px.ground(c, FLOOR)
    for k in range(6):  # rewind scan lines
        y = (k * 330 - t * 1400) % 1920
        c.rect(-10, y, W + 10, y + 18, fill=(255, 255, 255), w=0)
    p = back(t / 0.3)
    for k in range(2):
        x0 = 400 + k * 170 - 90 * (1 - p)
        c.poly([(x0 + 150, 480), (x0 + 150, 760), (x0, 620)], fill=YEL, w=8)
    c.text("REWIND", 540, 860, 72, fill=WHITE, sw=10)
    if t > 0.9: title(c, t - 0.9, "3 DAYS EARLIER", y=230, col=(140, 110, 220), fg=WHITE)
    bolto(c, 540, FLOOR, 1, mouth="o" if t < 0.9 else "smile", look=-1, blink=1.4 < t < 1.5)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # meet him: name card, tanker blueprint, HIROSHIMA sign, Bolto points
    c = sky(t, sunx=900, suny=1150)
    skyline(c, FLOOR, seed=7)
    street(c)
    p = back(t / 0.35)
    c.rect(540 - 460 * p, 170, 540 + 460 * p, 360, fill=WHITE, w=8, r=24)
    if p > 0.8:
        c.text("TSUTOMU YAMAGUCHI", 540, 230, 48, fill=INK, sw=0)
        c.text("AGE 29", 540, 305, 48, fill=RED, sw=0)
    # blueprint with an oil tanker outline
    if t > 1.6:
        q = back((t - 1.6) / 0.3)
        c.rect(560 - 300 * q, 430, 560 + 300 * q, 700, fill=(50, 90, 170), w=8, r=10)
        if q > 0.8:
            for k in range(5): c.line([(280, 460 + k * 50), (840, 460 + k * 50)], fill=(80, 120, 200), w=4)
            c.poly([(320, 600), (800, 600), (760, 660), (360, 660)], fill=None, ol=WHITE, w=6)
            c.rect(680, 540, 740, 600, fill=None, ol=WHITE, w=6)
            c.text("SHIP ENGINEER", 560, 480, 48, fill=YEL, sw=0)
    person(c, 640, FLOOR, case=t > 3.2, mouth=False)
    bolto(c, 260, FLOOR, 1, mouth="grin", look=1, wink=2.2 < t < 2.6)
    if t > 3.6: c.text("HIROSHIMA", 540, 790, 64, fill=WHITE, sw=9)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # last day: walks with suitcase, "!" -> thought bubble with stamp, turns back. Bolto facepalm grin
    c = sky(t, sunx=880, suny=1150)
    skyline(c, FLOOR, seed=11)
    street(c)
    date_pill(c, t, "AUG 6, 1945")
    turn = 3.6
    if t < turn: x = 300 + 100 * t; flip = False
    else: x = 300 + 100 * turn - 160 * (t - turn); flip = True
    step = -8 if int(t * 6) % 2 else 0
    person(c, x, FLOOR + step, case=True, flip=flip, mouth=2.4 < t < turn)
    if t > 2.3:
        c.text("!", x, FLOOR - 360, 96, fill=YEL, sw=10)
    if 2.6 < t:
        q = back((t - 2.6) / 0.3)
        bx, by = 540, 500
        c.ell(bx, by, 170 * q, 130 * q, fill=WHITE, w=7)
        for k, (dx, dy, r) in enumerate(((-160, 140, 22), (-200, 190, 14))): c.ell(bx + dx * q, by + dy * q, r * q, r * q, fill=WHITE, w=5)
        if q > 0.8:
            stamp(c, bx - 30, by + 60, 1.2)
            c.text("?", bx + 90, by - 10, 72, fill=RED, sw=8)
    bolto(c, 900, FLOOR, 1, mouth="grin" if t > 4.0 else "smile", look=-1, blink=1.0 < t < 1.1, wink=t > 4.6)
    if t > 4.0: c.text("CLASSIC.", 800, 880, 48, fill=YEL, sw=8)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # 8:15: clock, distant city under a flash, 3 km arrow, pale cloud rising far away
    flash_at = 1.6
    c = sky(t, clouds=t < flash_at)
    hills(c, 1000)
    skyline(c, 1000, col=(80, 60, 110), seed=3, h=0.6)
    c.rect(-10, 1000, W + 10, FLOOR, fill=(120, 90, 110), w=0)
    px.ground(c, FLOOR, col=(150, 110, 90))
    if t < flash_at + 0.2:
        clock(c, 540, 560, 190, 8, 15)
        c.text("8:15 AM", 540, 840, 64, fill=WHITE, sw=9)
    else:
        far_cloud(c, 270, 1000, ease((t - flash_at - 0.2) / 2.5))
        a = ease((t - flash_at - 0.6) / 0.6)
        if a > 0:
            c.arrow(330, 1120, 330 + 480 * a, 1120, YEL, w=12)
            c.text("~3 KM", 600, 1060, 64, fill=YEL, sw=9)
    person(c, 860, FLOOR, flip=True, mouth=t > flash_at)
    flash_over(c, t, flash_at, hold=0.5)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # potato field: he lies among plants, ringing ears, then sits up: ALIVE. Bolto relieved
    c = sky(t, sunx=880, suny=1150, clouds=False)
    hills(c, FLOOR - 40, col=(120, 80, 110))
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=SOIL, w=6)
    for row in range(3):
        for k in range(7):
            x = k * 160 + (row % 2) * 80 + 20; y = FLOOR + 30 + row * 70
            c.ell(x, y, 50, 14, fill=(120, 80, 56), w=0)
            c.ell(x - 14, y - 20, 22, 16, fill=LEAF, w=4); c.ell(x + 16, y - 24, 22, 16, fill=LEAFD, w=4)
    title(c, t, "POTATO FIELD", y=230, col=(140, 100, 60), fg=WHITE)
    for k in range(7):  # foreground plants on the ground line
        x = 80 + k * 150
        c.ell(x - 18, FLOOR - 26, 26, 20, fill=LEAF, w=4); c.ell(x + 18, FLOOR - 32, 26, 20, fill=LEAFD, w=4)
    if t < 2.2:
        lying(c, 470, FLOOR, 1.3, bandage=False)
        if t > 0.8:
            for k in range(3):
                r = 40 + ((t * 120 + k * 40) % 120)
                c.arc(650, FLOOR - 60, r, r, -60, 60, fill=WHITE, w=6)
            c.text("EEEEEE", 760, 860, 48, fill=WHITE, sw=8)
    else:
        person(c, 470, FLOOR, bandage=True, arms=0)
        check(c, t - 2.4, x=640, y=700)
        if t > 2.6: c.text("ALIVE", 760, 900, 72, fill=GRN, sw=10)
    bolto(c, 900, FLOOR, 1, mouth="o" if t < 2.4 else "smile", look=-1, blink=1.2 < t < 1.3)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # night shelter, then a train rolls toward "NAGASAKI" under the sunset
    if t < 1.6:
        c = C(px.SKY); c.rect(-10, -10, W + 10, px.H + 10, fill=NIGHT, w=0); stars(c, t)
        c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(70, 60, 80), w=6)
        c.poly([(220, FLOOR), (220, FLOOR - 260), (540, FLOOR - 380), (860, FLOOR - 260), (860, FLOOR)], fill=(90, 80, 90), w=8)
        c.rect(440, FLOOR - 220, 640, FLOOR, fill=(30, 24, 40), w=6, r=60)
        c.ell(540, FLOOR - 120, 40, 30, fill=(255, 200, 110), w=0)
        title(c, t, "SHELTER", y=230, col=(90, 80, 140), fg=WHITE)
        c.text("ZZZ", 700, FLOOR - 460, 48, fill=WHITE, sw=8)
        bolto(c, 160, FLOOR, 1, mouth="smile", blink=True)
    else:
        u = t - 1.6
        c = sky(t, sunx=860, suny=1100)
        hills(c, FLOOR - 160)
        rails(c, FLOOR - 160)
        x = -1100 + u * 420
        train(c, x, FLOOR - 170)
        for k in range(4):  # steam puffs
            a = (u * 1.2 + k * 0.25) % 1
            c.ell(x + 1010 - a * 160, FLOOR - 400 - a * 200, 30 + 40 * a, 24 + 30 * a, fill=(240, 230, 235), w=0)
        # station sign
        q = back((u - 0.6) / 0.3)
        if q > 0:
            c.rect(560, 400, 1040, 520, fill=WHITE, w=8, r=12)
            c.rect(796, 520, 804, FLOOR - 160, fill=(80, 80, 90), w=4)
            if q > 0.8: c.text("NAGASAKI", 800, 462, 48, fill=INK, sw=0)
        c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(176, 118, 86), w=6)
        bolto(c, 220, FLOOR, 1, mouth="o" if u > 1.8 else "smile", look=1)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # home: a little house, bandaged man waves; Bolto nervous, "..." and a ticking calendar 8 -> 9
    c = sky(t, sunx=880, suny=1150)
    hills(c, FLOOR, col=(110, 70, 120))
    px.ground(c, FLOOR, col=(160, 120, 90))
    hx = 420
    c.rect(hx - 190, FLOOR - 260, hx + 190, FLOOR, fill=(240, 222, 196), w=7)
    c.poly([(hx - 240, FLOOR - 250), (hx + 240, FLOOR - 250), (hx + 170, FLOOR - 380), (hx - 170, FLOOR - 380)], fill=(70, 70, 90), w=7)
    c.rect(hx + 60, FLOOR - 170, hx + 150, FLOOR, fill=WOODD, w=5)
    c.rect(hx - 150, FLOOR - 200, hx - 40, FLOOR - 110, fill=(255, 210, 130), w=5)
    title(c, t, "HOME", y=230, col=(255, 140, 80), fg=WHITE)
    person(c, hx - 20, FLOOR, bandage=True, arms=2 if int(t * 3) % 2 else 0)
    # calendar flipping 8 -> 9
    cx, cy = 780, 540
    c.rect(cx - 110, cy - 120, cx + 110, cy + 120, fill=WHITE, w=7, r=10)
    c.rect(cx - 110, cy - 120, cx + 110, cy - 60, fill=RED, w=7, r=10)
    c.text("AUG", cx, cy - 88, 48, fill=WHITE, sw=0)
    c.text("8" if t < dur - 1.0 else "9", cx, cy + 30, 96, fill=INK, sw=0)
    bolto(c, 850, FLOOR, 1, mouth="o", look=-1, blink=int(t * 2) % 5 == 0)
    if t > 1.8:
        n = 1 + int((t - 1.8) * 3) % 3
        c.text("." * n, 850, 860, 72, fill=WHITE, sw=9)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # the meeting: office, he explains with a drawing (city -> cloud), boss raises an eyebrow
    c = sky(t)
    office(c, t)
    date_pill(c, t, "AUG 9, 11 AM")
    desk(c, 930)
    person(c, 700, FLOOR, shirt=BOSS, glasses=True, flip=True)
    person(c, 360, FLOOR, bandage=True, arms=1, mouth=int(t * 6) % 2 == 0)
    if t > 0.8:
        q = back((t - 0.8) / 0.3)
        bubble(c, 330, 560, ["ONE BOMB =", "WHOLE CITY"], (380, 900), q)
    if t > 2.6:
        q = back((t - 2.6) / 0.3)
        c.text("?", 740, 870 - 20 * q, 72, fill=RED, sw=9)
    caption(c, CAP[8], dur, t, y=1480); return c.out()

def s10(t, dur):  # "YOU'RE CRAZY!" -> the window glows white again; 2nd flash
    flash_at = dur - 1.5
    c = sky(t)
    office(c, t, glow=1.0 if t >= flash_at - 0.3 else 0.0)
    desk(c, 930)
    person(c, 700, FLOOR, shirt=BOSS, glasses=True, flip=True, arms=1 if t < flash_at else 0, mouth=t < flash_at and int(t * 6) % 2 == 0)
    person(c, 300, FLOOR, bandage=True, mouth=t > flash_at - 0.4)
    if 0.3 < t < flash_at - 0.3: bubble(c, 640, 560, ["YOU'RE CRAZY!"], (680, 900), back((t - 0.3) / 0.3), col=YEL)
    if flash_at - 0.3 <= t < flash_at: c.text("...!", 540, 600, 96, fill=RED, sw=10)
    flash_over(c, t, flash_at, hold=0.6)
    if t > flash_at + 0.7: c.text("AGAIN?!", 540, 1000, 72, fill=YEL, sw=10)
    caption(c, CAP[9], dur, t, y=1480); return c.out()

def s11(t, dur):  # he dives to the floor, glass bits fly, "~3 KM AGAIN", then stands: 2 FOR 2
    c = sky(t)
    office(c, t, glow=0.0)
    desk(c, 930)
    rnd = random.Random(5)
    if t < 1.4:
        for k in range(16):  # glass shards flying from the window
            vx = rnd.uniform(-500, 500); vy = rnd.uniform(-200, 300)
            x = 615 + vx * t; y = 610 + vy * t + 500 * t * t
            if y < FLOOR: c.rect(x - 8, y - 8, x + 8, y + 8, fill=(200, 230, 250), w=3)
    for k in range(10):  # shards on the floor
        x = rnd.uniform(120, 980); c.rect(x - 8, FLOOR - 10, x + 8, FLOOR, fill=(200, 230, 250), w=3)
    c.rect(330, 400, 900, 820, fill=(70, 60, 80), w=0)  # broken window, dark
    c.rect(330, 400, 900, 820, fill=None, ol=INK, w=10)
    title(c, t, "~3 KM AGAIN", y=230, col=RED, fg=WHITE)
    if t < 2.6:
        lying(c, 330, FLOOR, 1.3, bandage=True)
    else:
        person(c, 330, FLOOR, bandage=True, arms=2)
        q = back((t - 2.6) / 0.3)
        c.rect(615 - 300 * q, 550, 615 + 300 * q, 670, fill=GRN, w=8, r=24)
        if q > 0.8: c.text("SURVIVED x2", 615, 610, 48, fill=WHITE, sw=0)
    person(c, 700, FLOOR, shirt=BOSS, glasses=True, flip=True, mouth=True)
    caption(c, CAP[10], dur, t, y=1480); return c.out()

def s12(t, dur):  # official certificate gets a big red stamp (callback), "2009", "THE ONLY ONE"
    c = sky(t)
    px.ground(c, FLOOR)
    date_pill(c, t, "2009")
    c.rect(200, 400, 800, 1140, fill=(250, 244, 225), w=8, r=10)
    c.text("OFFICIAL", 500, 480, 48, fill=INK, sw=0)
    for k in range(5): c.rect(280, 580 + k * 60, 720 - (k % 2) * 120, 596 + k * 60, fill=(190, 180, 160), w=0)
    c.text("x2", 380, 980, 96, fill=INK, sw=0)
    st = 1.4
    if t < st:
        stamp(c, 620, 700 + 280 * ease(t / st), 1.6)
    else:
        c.ell(620, 980, 90, 90, fill=None, ol=RED, w=14)
        c.text("OK", 620, 980, 64, fill=RED, sw=0)
        stamp(c, 620, 820 - 120 * ease((t - st) / 0.5), 1.6)
    if t > 2.6:
        q = back((t - 2.6) / 0.3)
        c.rect(500 - 300 * q, 1160, 500 + 300 * q, 1240, fill=YEL, w=8, r=24)
        if q > 0.8: c.text("THE ONLY ONE", 500, 1200, 48, fill=INK, sw=0)
    bolto(c, 940, FLOOR, 1, mouth="o" if t < st + 0.3 else "grin", look=-1)
    caption(c, CAP[11], dur, t, y=1480); return c.out()

def s13(t, dur):  # older man (grey hair) at a podium with a mic, "NEVER AGAIN" banner; Bolto listens, respectful
    c = sky(t, sunx=540, suny=1150)
    px.ground(c, FLOOR, col=(150, 110, 100))
    title(c, t, "AGE 93", y=230, col=(140, 110, 220), fg=WHITE)
    person(c, 380, FLOOR, hair=(200, 200, 205), mouth=int(t * 5) % 2 == 0)
    c.rect(480, FLOOR - 170, 660, FLOOR, fill=WOOD, w=7)
    c.rect(460, FLOOR - 190, 680, FLOOR - 160, fill=WOODD, w=6)
    c.line([(500, FLOOR - 190), (470, FLOOR - 300)], fill=INK, w=8); c.ell(466, FLOOR - 306, 14, 14, fill=(80, 80, 90), w=4)
    if t > 1.6:
        q = back((t - 1.6) / 0.35)
        c.rect(540 - 380 * q, 420, 540 + 380 * q, 580, fill=WHITE, w=8, r=30)
        if q > 0.8: c.text("NEVER AGAIN", 540, 500, 64, fill=RED, sw=0)
    for k in range(3):  # sound waves from the mic
        r = 40 + ((t * 90 + k * 40) % 120)
        c.arc(470, FLOOR - 306, r, r, -150, -30, fill=WHITE, w=5)
    bolto(c, 860, FLOOR, 1, mouth="smile", look=-1, blink=2.0 < t < 2.1)
    caption(c, CAP[12], dur, t, y=1480); return c.out()

def s14(t, dur):  # question card, then the standard outro
    if t < 2.4:
        c = sky(t)
        px.ground(c, FLOOR)
        q = back(t / 0.35)
        c.rect(540 - 300 * q, 400, 540 + 300 * q, 520, fill=GRN, w=8, r=30)
        c.rect(540 - 340 * q, 600, 540 + 340 * q, 720, fill=RED, w=8, r=30)
        if q > 0.8:
            c.text("LUCKIEST?", 540, 460, 64, fill=WHITE, sw=0)
            c.text("UNLUCKIEST?", 540, 660, 64, fill=WHITE, sw=0)
        bolto(c, 540, FLOOR, 1, mouth="o", look=1 if int(t * 2) % 2 else -1)
        caption(c, CAP[13], dur, t, y=1480); return c.out()
    return _outro(t, dur)

def _outro(t, dur):
    """Standard outro look, caption timing kept relative to the whole line."""
    u = t - 2.4
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(u / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    bolto(c, 540, 1130 + (-6 if int(u * 4) % 2 else 0), 2, mouth="grin", wink=0.6 < u < 1.6)
    if u > 0.5:
        pp = 1 + 0.05 * math.sin(u * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    caption(c, CAP[13], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

def sfx(put, S, durs, L):
    rng = L.rng
    def flash_boom(t0):
        put(L.tone(3000, 2600, 0.5, 0.4) * 0.15, t0, 0.8)   # high whine of the flash
        put(L.boom(), t0 + 0.05, 1.0); put(L.rumble(2.0), t0 + 0.1, 1.0)
        put(L.lp(rng.standard_normal(int(1.2 * L.SR)), 6) * 0.3, t0 + 0.1, 0.8)
    # s1: office murmur, chair creak, typing ticks, then the flash
    for k in range(6): put(L.sq(1800 + 200 * (k % 3), 0.02, 0.08), S[0] + 0.3 + k * 0.18, 0.5)
    put(L.pop(), S[0] + 0.6, 0.6); put(L.squeak(), S[0] + 2.0, 0.7); put(L.pop(), S[0] + 2.8, 0.6)
    flash_boom(S[0] + durs[0] - 1.7)
    # s2: tape rewind squeal and clicks
    put(L.tone(400, 2400, 1.0, 0.9) * 0.3, S[1] + 0.05, 0.8)
    for k in range(8): put(L.sq(1200, 0.02, 0.1), S[1] + 0.1 + k * 0.1, 0.5)
    put(L.ding(), S[1] + 0.9, 0.6)
    # s3: name card pop, paper unroll, suitcase click, chime
    put(L.pop(), S[2] + 0.05, 0.8); put(L.whoosh(0.3), S[2] + 1.6, 0.6); put(L.pop(), S[2] + 1.7, 0.6)
    put(L.sq(900, 0.05, 0.2), S[2] + 3.2, 0.7); put(L.sq(600, 0.05, 0.2), S[2] + 3.28, 0.7); put(L.chime(), S[2] + 4.6, 0.6)
    # s4: footsteps, "!" sting, thought bubble, comedic slide-whistle turn
    for k in range(int(durs[3] / 0.33)): put(L.thump() * 0.4, S[3] + k * 0.33, 0.5)
    put(L.seq([1047, 1319], 0.08, 0.2), S[3] + 2.3, 0.8); put(L.bubble(), S[3] + 2.6, 0.8)
    put(L.tone(1200, 500, 0.5, 0.45) * 0.3, S[3] + 3.6, 0.8); put(L.coin(), S[3] + 4.0, 0.5)
    # s5: clock ticks, flash and deep rumble
    for k in range(5): put(L.sq(2000 if k % 2 else 1600, 0.025, 0.12), S[4] + 0.1 + k * 0.3, 0.6)
    flash_boom(S[4] + 1.6); put(L.wind(2.5), S[4] + 2.2, 0.6)
    # s6: thump into the field, ear ringing, relief chime
    put(L.thump(), S[5] + 0.05, 1.0); put(L.crack(), S[5] + 0.1, 0.4)
    put(L.tone(3500, 3400, 1.6, 1.4) * 0.12, S[5] + 0.8, 0.6)
    put(L.powerup(), S[5] + 2.4, 0.6)
    # s7: crickets at night, then train chugs and a whistle
    for k in range(4): put(L.cricket(), S[6] + 0.1 + k * 0.35, 0.6)
    for k in range(int((durs[6] - 1.6) / 0.25)): put(L.lp(rng.standard_normal(int(0.08 * L.SR)), 3) * 0.5, S[6] + 1.6 + k * 0.25, 0.6)
    put(L.seq([784, 659], 0.25, 0.2), S[6] + 2.2, 0.7); put(L.pop(), S[6] + 2.2, 0.6)
    # s8: door creak, clock ticking tension, calendar flip
    put(L.squeak(), S[7] + 0.1, 0.8)
    for k in range(int(durs[7] / 0.5)): put(L.sq(1400 if k % 2 else 1100, 0.03, 0.12), S[7] + 0.3 + k * 0.5, 0.6)
    put(L.whoosh(0.25), S[7] + durs[7] - 1.0, 0.6)
    # s9: office ambience, pen scribble, suspicious "?" bonk
    put(L.lp(rng.standard_normal(int(0.8 * L.SR)), 2) * 0.15, S[8] + 0.8, 0.6); put(L.pop(), S[8] + 0.8, 0.6)
    put(L.tone(500, 800, 0.2, 0.15) * 0.4, S[8] + 2.6, 0.7)
    # s10: "crazy" pop, rising tension tone, second flash
    put(L.pop(), S[9] + 0.3, 0.8); put(L.rise(1.0), S[9] + durs[9] - 2.5, 0.6)
    flash_boom(S[9] + durs[9] - 1.5)
    # s11: glass shatter, thud to the floor, slow relief
    for k in range(6): put(L.crack(), S[10] + 0.02 + k * 0.08, 0.6)
    for k in range(10): put(L.sq(rng.uniform(2500, 4000), 0.03, 0.08), S[10] + 0.1 + k * 0.07, 0.5)
    put(L.thump(), S[10] + 0.1, 1.0); put(L.coin(), S[10] + 2.6, 0.6); put(L.powerup(), S[10] + 2.8, 0.5)
    # s12: big STAMP thunk, certificate ding
    put(L.whoosh(0.4), S[11] + 1.0, 0.6); put(L.thump(), S[11] + 1.4, 1.0); put(L.ding(), S[11] + 1.6, 0.6)
    put(L.chime(), S[11] + 2.6, 0.6)
    # s13: mic tap, soft crowd-like noise, gentle chime on NEVER AGAIN
    put(L.thump() * 0.4, S[12] + 0.1, 0.6); put(L.thump() * 0.4, S[12] + 0.3, 0.6)
    put(L.lp(rng.standard_normal(int(1.5 * L.SR)), 20) * 0.15, S[12] + 0.5, 0.5)
    put(L.chime(), S[12] + 1.6, 0.8)
    # s14: two question boings
    put(L.tone(400, 700, 0.15, 0.1) * 0.4, S[13] + 0.1, 0.7); put(L.tone(700, 400, 0.15, 0.1) * 0.4, S[13] + 0.4, 0.7)
