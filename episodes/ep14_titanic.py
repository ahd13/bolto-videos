"""Episode 14: BOLTO TRIES - Bolto tries to survive on the Titanic
(Bolto is on deck, April 14 1912, 11:40 p.m.: CRUNCH, an iceberg -> people say "it can't sink" and stay, Bolto RUNS
 -> guess how many lifeboats: 3-2-1, only 20, seats for about half -> the first boat left with 28 people in a boat
 for 65: Bolto hops in, free seats -> never touch the water: -2 C, people lasted only minutes -> 2:20 a.m. the ship
 sinks; around 4 a.m. Carpathia arrives: Bolto made it, barely -> boat or ship? -> outro)
Facts (checked 2026-12-08):
- Titanic hit the iceberg at 11:40 p.m. on 14 April 1912 and sank at 2:20 a.m. on 15 April; about 2,200 aboard,
  about 1,500 died; sea about -2 C; Carpathia picked up the first lifeboat at 4:10 a.m.
  (Royal Museums Greenwich, "RMS Titanic facts").
- 20 lifeboats that "could accommodate 1,178 people" for the 2,223 on board (about half). Boat 7 was the first
  launched, "a capacity of 65 people but was lowered with only 28 aboard"; officers "tried for some minutes to
  encourage passengers to board but they were reluctant"; Astor: "We are safer on board the ship than in that little
  boat"; Titanic "was considered almost unsinkable". "Carpathia did not reach the lifeboats until 4 a.m."
  (Wikipedia, "Lifeboats of the Titanic").
- In -2 C water most victims died within about 15-30 minutes (cold shock / hypothermia) - script says "only minutes".
"""
import math, random
from PIL import Image
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, title as _title

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)
from rig import bolto_anim, hop
from people import person
from props import iceberg, lifeboat, liner

OUT = "bolto_14_titanic"
VOICE = [
 "Bolto is on the Titanic. April fourteenth, nineteen twelve. Then... CRUNCH! Iceberg!",
 "Lots of people think this ship can't sink, so they stay. Bolto? Nope. He runs!",
 "Guess how many lifeboats it had. Three... two... one... only twenty! Seats for about half.",
 "The first boat left with twenty-eight people... in a boat for sixty-five! Bolto jumps in. Free seats!",
 "Never touch the water: minus two degrees Celsius. Most people lasted only minutes.",
 "Two twenty a.m.: the Titanic sinks. Around four, the Carpathia arrives. Bolto made it. Barely!",
 "Be honest. First boat, or stay on the big ship? Boat or ship?",
 "Follow Bolto for more!",
]
CAP = [
 "Bolto is on the Titanic. April 14, 1912. Then... CRUNCH! Iceberg!",
 "Lots of people think this ship can't sink, so they stay. Bolto? Nope. He runs!",
 "Guess how many lifeboats it had. 3... 2... 1... only 20! Seats for about half.",
 "The first boat left with 28 people... in a boat for 65! Bolto jumps in. Free seats!",
 "Never touch the water: -2°C. Most people lasted only minutes.",
 "2:20 a.m.: the Titanic sinks. Around 4, the Carpathia arrives. Bolto made it. Barely!",
 "Be honest. First boat, or stay on the big ship? Boat or ship?",
 "Follow Bolto for more!",
]
KEY = {"titanic.", "14,", "1912.", "crunch!", "iceberg!", "can't", "sink,", "nope.", "runs!", "guess",
       "lifeboats", "3...", "2...", "1...", "20!", "half", "first", "boat", "28", "65!", "jumps", "free", "seats!",
       "never", "touch", "water:", "-2°c.", "minutes.", "2:20", "sinks.", "half.", "4,", "carpathia", "made", "barely!",
       "honest.", "you", "ship?", "more!"}
STILLS = [4.1, 4.4, 4.6, 5.3, 2.7, 2.0, 3.0, 1.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
SEA = (16, 30, 72); SEA_L = (40, 64, 120); SEA_HI = (120, 150, 210)
DECK = (176, 128, 84); DECK_D = (140, 98, 62); HULL = (26, 26, 32); RAIL = (236, 234, 226)
FLOOR = 1250           # deck surface
HORIZON = 900          # sea horizon seen over the rail
EDGE = 600             # s4: where the deck ends (side cut)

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

def sea(c, t, y0, y1=None, col=SEA):
    """Night sea from y0 down, with moving moonlight glints."""
    y1 = y1 or px.H + 10
    c.rect(-10, y0, W + 10, y1, fill=col, w=0)
    c.line([(-10, y0), (W + 10, y0)], fill=SEA_L, w=6)
    rnd = random.Random(3)
    for k in range(14):
        gx = (rnd.uniform(0, W) + t * 40 * (1 + k % 3)) % (W + 100) - 50
        gy = y0 + 24 + rnd.uniform(0, max(10, min(y1, px.H) - y0 - 40))
        c.rect(gx, gy, gx + rnd.uniform(30, 90), gy + 6, fill=SEA_HI if k % 3 else SEA_L, w=0)

def deck(c, t, rail=True):
    """Ship deck: sea over the rail, white rail, wooden planks down to the bottom."""
    sea(c, t, HORIZON, FLOOR)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=DECK, w=6)
    for r in range(7):
        y = FLOOR + 30 + r * 100
        c.line([(-10, y), (W + 10, y)], fill=DECK_D, w=5)
        for k in range(5):
            xx = (k * 260 + r * 120) % 1200
            c.line([(xx, y), (xx, y + 100)], fill=DECK_D, w=5)
    if rail:
        for k in range(14): c.rect(k * 84 + 10, 1080, k * 84 + 22, FLOOR, fill=RAIL, w=4)
        c.rect(-10, 1068, W + 10, 1090, fill=RAIL, w=5)
        c.rect(-10, 1160, W + 10, 1172, fill=RAIL, w=4)

def chunk(c, x, y, r=18):
    c.rect(x - r, y - r, x + r, y + r, fill=(236, 246, 255), w=5)
    c.rect(x + r * 0.2, y - r + 4, x + r - 5, y + r - 5, fill=(170, 206, 236), w=0)

def ship_layer(c, x, water, s, ang, pivot, **kw):
    """Liner drawn on its own layer, rotated by ang degrees around pivot (logical px), then pasted (for sinking)."""
    lay = C(Image.new("RGBA", c.im.size, (0, 0, 0, 0)))
    liner(lay, x, water, s, **kw)
    im = lay.im
    if ang: im = im.rotate(ang, resample=Image.NEAREST, center=(pivot[0] * px.S, pivot[1] * px.S))
    c.im.paste(im, (0, 0), im)

def bubble(c, u, txt, x, y, sz=34, tail=-1):
    """Speech bubble centred at (x, y); the tail points down-left (tail=-1) or down-right (1)."""
    if u <= 0: return
    q = back(u / 0.3)
    bw = c.tw(txt, sz) / 2 + 34
    c.rect(x - bw * q, y - 48 * q, x + bw * q, y + 48 * q, fill=WHITE, w=6, r=20)
    c.poly([(x + tail * 20, y + 44 * q), (x + tail * 60, y + 44 * q), (x + tail * 30, y + 44 * q + 46)], fill=WHITE, w=0)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=INK, sw=0)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: night deck, the iceberg glides in from the right, CRUNCH, ice chunks rain on the deck
    c = sky(t, kind="night");
    t_hit = 0.62 * dur
    # iceberg glides toward the ship (behind the rail) and stops when it hits
    ix = lerp(1150, 840, ease(min(1, t / t_hit)))
    if t > t_hit: ix = 840 + 8 * math.sin((t - t_hit) * 30) * max(0, 1 - (t - t_hit) / 0.5)
    deck(c, t, rail=False)
    iceberg(c, ix, HORIZON + 120, 1.6, face="angry" if t > t_hit else "smug")
    sea(c, t, HORIZON + 112, HORIZON + 150)                                         # water hides its base
    c.rect(-10, HORIZON + 150, W + 10, FLOOR, fill=SEA, w=0)
    for k in range(14): c.rect(k * 84 + 10, 1080, k * 84 + 22, FLOOR, fill=RAIL, w=4)
    c.rect(-10, 1068, W + 10, 1090, fill=RAIL, w=5); c.rect(-10, 1160, W + 10, 1172, fill=RAIL, w=4)
    bx = 300
    if t < t_hit:
        bolto_anim(c, bx, FLOOR, t, arms="talk" if t < 0.35 * dur else "point", talk=True, look=1,
                   mouth="smile" if t < 0.35 * dur else "o")
    else:
        hp, sq, st = hop(t, t_hit, air=0.4, h=150)
        bolto_anim(c, bx, FLOOR - hp, t, squash=sq, arms="flail", jump=1.0 if st == "air" else 0.0, talk=True, look=1, mouth="o")
        rnd = random.Random(8)                                                       # ice chunks fall and bounce
        for k in range(7):
            x0 = rnd.uniform(440, 1000); t0 = t_hit + rnd.uniform(0, 0.4); y0 = rnd.uniform(560, 820); r = rnd.uniform(14, 24)
            u = t - t0
            if u < 0: continue
            land = FLOOR - r; tl = math.sqrt(2 * (land - y0) / 2400)
            if u < tl: y = y0 + 1200 * u * u
            else:
                b = u - tl; y = land - abs(math.sin(b * 9)) * 60 * math.exp(-b * 4)
            chunk(c, x0 - 30 * min(u, tl), y, r)
    title(c, t, "APRIL 14, 1912", y=200, col=WHITE, fg=INK)
    pill(c, t - 0.6, "11:40 PM", 540, 330, col=YEL)
    if t > t_hit:
        stamp(c, t - t_hit, "CRUNCH!", y=560, col=RED, fg=WHITE, sz=70)
    z = 1.0 + 0.2 * ease((t - t_hit) / 0.2) if t > t_hit else 1.0
    c.shake(t, t_hit, dur=0.5, amp=22, zoom=z, fx=560, fy=900)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # calm passengers: "IT CAN'T SINK!"; Bolto: NOPE, and he runs off to the right
    c = sky(t, kind="night"); deck(c, t)
    t_nope = 0.5 * dur; t_run = 0.7 * dur
    # a fancy gentleman and a lady stay calm, sipping tea
    person(c, 700, FLOOR, t, shirt=(40, 40, 52), pants=(30, 30, 40), hair=(70, 60, 56), tie=(240, 240, 240),
           arms="talk" if t < t_nope else "down", talk=t < t_nope, flip=True, mouth="smile")
    person(c, 900, FLOOR, t, shirt=(170, 70, 110), pants=(170, 70, 110), hair=(120, 70, 40), style="long", flip=True,
           arms="down", mouth="smile")
    cup_y = FLOOR - 120 + 4 * math.sin(t * 2)
    c.rect(880, cup_y, 910, cup_y + 26, fill=WHITE, w=4); c.arc(914, cup_y + 12, 8, 8, 270, 450, fill=INK, w=4)
    for k in range(2):
        sy = cup_y - 20 - ((t * 30 + k * 20) % 40)
        c.rect(888 + k * 12, sy, 894 + k * 12, sy + 10, fill=(220, 220, 230), w=0)
    bubble(c, t - 0.3, "IT CAN'T SINK!", 640, 760, sz=36, tail=1)
    if t < t_run:
        arms = "shrug" if t < t_nope else "hips"
        bolto_anim(c, 300, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t < t_nope else "grin")
        if t > t_nope: stamp(c, t - t_nope, "NOPE!", y=420, col=RED, fg=WHITE, sz=70)
    else:
        u = t - t_run; x = 300 - 650 * u                         # runs off to the LEFT, toward the boats
        bolto_anim(c, x, FLOOR, t, walk=(300 - x) / 110, run=True, flip=True, talk=True, mouth="grin")
        for k in range(4):                                                       # dust puffs behind him
            pu = (u * 3 + k / 4) % 1
            c.ell(x + 120 + pu * 80, FLOOR - 10 - pu * 30, 20 * (1 - pu) + 4, 14 * (1 - pu) + 3, fill=(220, 210, 190), w=0)
        stamp(c, u - 0.1, "RUN!", y=420, col=YEL, fg=INK, sz=70)
    title(c, t, "UNSINKABLE?", y=200, col=WHITE, fg=INK)
    c.shake(t, t_nope, dur=0.25, amp=10)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def countdown(c, t, t0, step, y=640):
    u = t - t0
    if u < 0: return
    n = 3 - int(u / step)
    if n < 1: return
    v = (u % step) / step
    p = back(v / 0.4)
    c.rect(540 - 130 * p, y - 130 * p, 540 + 130 * p, y + 130 * p, fill=RED, w=10, r=130 * p)
    if p > 0.6: c.text(str(n), 540, y + 4, 130, fill=WHITE, sw=12)

def mini_boat(c, x, y, s=0.32):
    lifeboat(c, x, y, s)

def s3(t, dur):  # GUESS how many lifeboats: 3-2-1 -> 20 boats pop in -> a seats bar fills only to HALF
    c = sky(t, kind="night"); deck(c, t)
    t_cd = 0.30 * dur; step = 0.094 * dur; t_rev = t_cd + 3 * step; t_half = 0.75 * dur
    if t < t_cd:
        title(c, t, "HOW MANY BOATS?", y=200)
        pill(c, t - 0.4, "COMMENT A GUESS!", 540, 360, col=WHITE, fg=RED, sz=34)
    countdown(c, t, t_cd, step, y=620)
    if t >= t_rev:
        u = t - t_rev
        stamp(c, u, "ONLY 20!", y=200, col=YEL, fg=INK, sz=70)
        for i in range(20):                                                      # 20 little boats pop in, 5 x 4
            q = back((u - i * 0.04) / 0.25)
            if q <= 0: continue
            bx = 150 + (i % 5) * 195; by = 370 + (i // 5) * 105 + 4 * math.sin(t * 4 + i)
            lifeboat(c, bx, by - 30 * (1 - q), 0.4 * q)
    if t >= t_half:                                                              # seats bar: only half full
        u = t - t_half
        q = back(u / 0.3)
        y = 860
        c.rect(540 - 440 * q, y - 50, 540 + 440 * q, y + 50, fill=(40, 40, 60), w=8, r=16)
        if q > 0.9:
            f = 0.53 * ease((u - 0.2) / 0.6)
            c.rect(108, y - 38, 108 + 864 * f, y + 38, fill=GRN, w=0, r=10)
            c.text("SEATS", 230, y + 2, 34, fill=WHITE, sw=6)
            pill(c, u - 0.7, "HALF!", 800, y, col=RED, fg=WHITE, sz=44)
    if t < t_cd: arms, mouth = ("talk", "smile")
    elif t < t_rev: arms, mouth = (("point", "o") if int((t - t_cd) / step) % 2 else ("pump", "grin"))
    elif t < t_half: arms, mouth = ("up", "o")
    else: arms, mouth = ("shrug", "o")
    hp, sq, st = hop(t, t_rev - 0.1, air=0.36, h=110)
    bolto_anim(c, 220, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1, mouth=mouth)
    for k in range(3): c.shake(t, t_cd + k * step, dur=0.15, amp=8)
    c.shake(t, t_rev, dur=0.3, amp=16)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def side_cut(c, t):
    """Side cut of the ship: deck on the left ending at EDGE, black hull with portholes under it, sea far below."""
    sea(c, t, 1640)
    c.rect(-10, FLOOR, EDGE, px.H + 10, fill=HULL, w=6)
    c.rect(-10, FLOOR, EDGE, FLOOR + 30, fill=DECK, w=6)
    for k in range(4):
        c.ell(80 + k * 140, FLOOR + 130, 18, 18, fill=(255, 220, 120), w=5)
        c.ell(80 + k * 140, FLOOR + 290, 18, 18, fill=(255, 220, 120), w=5)
    for k in range(6): c.rect(k * 84 + 10, 1080, k * 84 + 22, FLOOR, fill=RAIL, w=4)
    c.rect(-10, 1068, EDGE - 120, 1090, fill=RAIL, w=5)
    # davit: post on the deck edge, arm curving out over the boat
    c.rect(EDGE - 40, 760, EDGE - 10, FLOOR, fill=(220, 220, 214), w=5)
    c.rect(EDGE - 40, 760, 1000, 786, fill=(220, 220, 214), w=5)

def s4(t, dur):  # the first boat hangs beside the ship, nearly empty: 28 / 65; Bolto walks, hops in: FREE SEATS!
    c = sky(t, kind="night"); side_cut(c, t)
    t_walk0, t_walk1 = 0.38 * dur, 0.6 * dur; t_hop = 0.6 * dur
    bx0, bx1 = 760, 960   # boat centre (stays), Bolto's landing spot inside
    swing = 6 * math.sin(t * 2.2)
    top = 1190 + (8 * math.sin(max(0, t - t_hop - 0.5) * 12) * math.exp(-(t - t_hop - 0.5) * 3) if t > t_hop + 0.5 else 0)
    bc = 800 + swing
    for rx in (bc - 160, bc + 160):                                              # ropes up to the davit arm
        c.line([(rx, top - 12), (rx, 786)], fill=(200, 180, 140), w=5)
    lifeboat(c, bc, top, 1.0, part="back")
    # a few passengers, spread far apart (lots of empty seats)
    for i, (dx, sh) in enumerate(((-130, (90, 60, 120)), (110, (60, 110, 90)))):
        person(c, bc + dx, top + 64, t, shirt=sh, s=0.8, arms="down", hair=(60 + 30 * i, 40, 30), style="long" if i else "short")
    # Bolto: walk to the deck edge, hop over into the boat
    if t < t_walk0:
        bolto_anim(c, 200, FLOOR, t, arms="point", talk=True, look=1, mouth="o")
    elif t < t_hop:
        a = (t - t_walk0) / (t_walk1 - t_walk0); x = lerp(200, 470, a)
        bolto_anim(c, x, FLOOR, t, walk=(x - 200) / 140, arms="down", talk=True, look=1, mouth="grin")
    else:
        hp, sq, st = hop(t, t_hop, air=0.5, h=170)
        u = t - t_hop
        a = ease((u - 0.14) / 0.5) if st in ("air", "land", "after") else 0
        x = lerp(470, bc - 10, a); base = lerp(FLOOR, top + 64, a)
        if st in ("land", "after"):
            bolto_anim(c, bc - 10, top + 64, t, squash=sq, arms="pump" if st == "after" else "up", talk=True, look=0, mouth="grin")
        else:
            bolto_anim(c, x, base - hp, t, squash=sq, arms="up", jump=1.0 if st == "air" else 0.0, talk=True, look=1, mouth="grin")
    lifeboat(c, bc, top, 1.0, part="front", num=7)
    # occupancy sign above: 28 / 65
    pill(c, t - 0.15 * dur, "28 PEOPLE", 540, 360, col=WHITE, fg=INK, sz=44)
    pill(c, t - 0.45 * dur, "BOAT FOR 65!", 540, 480, col=YEL, fg=INK, sz=44)
    title(c, t, "FIRST BOAT", y=200, col=GRN, fg=WHITE)
    t_land = t_hop + 0.64
    if t > 0.82 * dur: stamp(c, t - 0.82 * dur, "FREE SEATS!", y=640, col=RED, fg=WHITE, sz=60)
    z = 1.0 + 0.15 * ease((t - t_land) / 0.25) if t > t_land else 1.0
    c.shake(t, t_land, dur=0.35, amp=16, zoom=z, fx=bc - 100, fy=900)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

WATER5 = 1200
def frost(c, x, y, u):
    for k in range(6):
        a = k / 6 * 2 * math.pi
        r = 60 + 60 * min(1, u / 0.4)
        sx, sy = x + r * math.cos(a), y + r * 0.8 * math.sin(a)
        c.line([(sx - 14, sy), (sx + 14, sy)], fill=WHITE, w=5); c.line([(sx, sy - 14), (sx, sy + 14)], fill=WHITE, w=5)

def thermometer(c, x, y, f):
    """Upright thermometer, top at y, bulb at the bottom; f = mercury level 0..1."""
    c.rect(x - 24, y, x + 24, y + 300, fill=WHITE, w=6, r=24)
    c.ell(x, y + 320, 42, 42, fill=WHITE, w=6)
    c.ell(x, y + 320, 30, 30, fill=BLUE, w=0)
    c.rect(x - 10, y + 300 - 260 * f, x + 10, y + 320, fill=BLUE, w=0)
    for k in range(5): c.line([(x + 24, y + 40 + k * 55), (x + 44, y + 40 + k * 55)], fill=INK, w=4)

def s5(t, dur):  # boat on the black sea; Bolto reaches a finger toward the water -> -2°C thermometer drops, BRRR, frost
    c = sky(t, kind="night")
    sea(c, t, WATER5)
    for k, (ix, s_) in enumerate(((900, 0.5), (150, 0.35))):                       # little bergs bobbing far away
        iceberg(c, ix + 10 * math.sin(t + k), WATER5 + 14 + 4 * math.sin(t * 2 + k), s_)
    sea(c, t, WATER5 + 12, WATER5 + 60)
    t_touch = 0.36 * dur
    bob = 8 * math.sin(t * 2.4)
    top = WATER5 + 60 + bob; bc = 470
    lifeboat(c, bc, top, 1.1, part="back")
    if t < t_touch:
        arms = ((8, 0), (60 + 40 * ease(t / t_touch), 20))                         # slowly reaching for the water
        bolto_anim(c, bc + 40, top + 66, t, arms=arms, talk=True, look=1, mouth="smile")
    else:
        u = t - t_touch
        bolto_anim(c, bc + 40 + (6 * math.sin(u * 60) if u < 0.8 else 0), top + 66, t,
                   arms="cover" if u < 1.4 else "hips", talk=True, look=0 if u < 1.4 else 1, mouth="o")
        frost(c, bc + 40, top - 140, u)
        if u < 1.2: c.text("BRRR!", bc + 40, top - 330, 54, fill=(170, 220, 255), sw=10)
    lifeboat(c, bc, top, 1.1, part="front")
    sea(c, t, top + 70)                                                          # the sea covers the boat bottom
    # thermometer pops in and the level drops
    q = back((t - 0.5) / 0.35)
    if q > 0:
        f = lerp(0.8, 0.12, ease((t - t_touch) / 0.8))
        thermometer(c, 840, 620 + (1 - q) * 400, f)
        if t > t_touch + 0.5: pill(c, t - t_touch - 0.5, "-2°C", 840, 560, col=BLUE, fg=WHITE, sz=50)
    title(c, t, "DON'T TOUCH!", y=200, col=WHITE, fg=INK)
    t_stamp = t_touch + 1.1
    if t > t_stamp: stamp(c, t - t_stamp, "ONLY MINUTES", y=360, col=RED, fg=WHITE, sz=54)
    z = 1.0 + 0.15 * ease((t - t_touch) / 0.25) * (1 - ease((t - t_touch - 1.2) / 0.4)) if t > t_touch else 1.0
    c.shake(t, t_touch, dur=0.4, amp=14, zoom=z, fx=540, fy=top - 160)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

WATER6 = 1080
def s6(t, dur):  # the Titanic tilts and sinks far away (night) -> dawn: rescue ship sails in, Bolto waves, SAVED
    t_dawn = 0.39 * dur
    night = t < t_dawn
    c = sky(t, kind="night" if night else "dawn")
    if night:
        a = ease(t / (t_dawn - 0.3))
        ang = -14 * a                                                            # bow (right) goes down first
        dy = 380 * a * a
        ship_layer(c, 560, WATER6 + dy, 0.85, ang, pivot=(560, WATER6 + dy))
        sea(c, t, WATER6)
        if a > 0.3:
            for k in range(6):                                                   # bubbles where it went down
                u = (t * 1.5 + k / 6) % 1
                c.ell(600 + k * 40 - 100, WATER6 - 20 - u * 40, 10, 10, fill=SEA_HI, w=3)
        pill(c, t - 0.2, "2:20 AM", 540, 330, col=WHITE, fg=INK, sz=48)
    else:
        u = t - t_dawn
        sx = lerp(1500, 760, ease(u / 1.6))
        liner(c, sx, WATER6, 0.55, funnels=1, funnel_col=(214, 80, 50))
        sea(c, t, WATER6)
        for k in range(3):                                                       # smoke puffs from the funnel
            pu = (t * 0.7 + k / 3) % 1
            c.ell(sx - pu * 120, WATER6 - 200 - pu * 120, 26 + 30 * pu, 20 + 20 * pu, fill=(200, 196, 206), w=0)
        pill(c, u, "4:00 AM", 540, 330, col=YEL, fg=INK, sz=48)
        pill(c, u - 0.6, "CARPATHIA", 760, 700, col=WHITE, fg=INK, sz=36)
    # Bolto's boat bobbing in front
    top = 1300 + 8 * math.sin(t * 2.4); bc = 300
    lifeboat(c, bc, top, 1.0, part="back")
    person(c, bc + 120, top + 64, t, shirt=(90, 60, 120), s=0.8, hair=(60, 40, 30), style="long",
           arms="down" if night else "wave", mouth="line" if night else "smile")
    if night:
        bolto_anim(c, bc - 60, top + 66, t, arms="cover" if t < 0.3 * dur else "shrug", talk=True, look=1, mouth="o")
    else:
        u = t - t_dawn
        hp, sq, st = hop(u, 2.0, air=0.4, h=90)
        arms = "wave" if u < 2.0 else ("up" if st == "air" else "pump")
        bolto_anim(c, bc - 60, top + 66 - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1, mouth="grin")
        if u > 2.3: stamp(c, u - 2.3, "SAVED! BARELY", y=200, col=GRN, fg=WHITE, sz=54)
    lifeboat(c, bc, top, 1.0, part="front")
    sea(c, t, top + 70)
    if night and t > 0.25 * dur: c.camera(zoom=1.0 + 0.2 * ease((t - 0.25 * dur) / 0.6), fx=560, fy=WATER6 - 100)
    c.shake(t, t_dawn - 0.6, dur=0.4, amp=12) if night else c.shake(t, t_dawn + 2.0 + 0.14 + 0.4, dur=0.25, amp=10)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # question: Bolto in the boat, a grumpy iceberg bobbing behind; BOAT or SHIP card
    c = sky(t)
    WATER = 1150
    iceberg(c, 840, WATER + 10 + 6 * math.sin(t * 2), 1.0, face="smug")
    sea(c, t, WATER, None, col=(70, 60, 130))
    top = 1250 + 8 * math.sin(t * 2.4); bc = 420
    lifeboat(c, bc, top, 1.1, part="back")
    arms = "point" if t < 0.3 * dur else ("shrug" if t < 0.65 * dur else "hips")
    bolto_anim(c, bc, top + 66, t, arms=arms, talk=True, look=1 if t < 0.3 * dur else 0, mouth="grin")
    lifeboat(c, bc, top, 1.1, part="front", num=7)
    sea(c, t, top + 76, None, col=(70, 60, 130))
    if t < 0.3 * dur: stamp(c, t - 0.1, "BE HONEST", y=230, col=YEL, fg=INK, sz=60)
    else: comment_ask(c, t - 0.3 * dur, "BOAT", "SHIP", "WHAT DO YOU DO?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # outro: BOLTO logo, big Bolto hops, two mini lifeboats orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    obs = [(540 + 380 * math.sin(ang + k * math.pi), 860 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi)) for k in range(2)]
    for x, y, d in obs:
        if d < 0: lifeboat(c, x, y, 0.45, num=7)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d in obs:
        if d >= 0: lifeboat(c, x, y, 0.45, num=7)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def horn(L, dur=1.3):
    """Deep ship horn: two low square-ish tones, softened."""
    import numpy as np
    a = L.sq(110, dur, 0.2) + L.sq(147, dur, 0.15)
    return L.lp(a, 6) * 0.9

def sfx(put, S, durs, L):
    d = durs
    # s1: waves lapping, ship horn, sliding iceberg rumble, CRUNCH (boom + crack), ice chunks clattering
    t_hit = 0.62 * d[0]
    for j in range(int(d[0] / 0.9)): put(L.lap(), S[0] + j * 0.9, 0.6)
    put(horn(L), S[0] + 0.2, 0.5)
    put(L.rumble(t_hit), S[0] + 0.1, 0.25)
    put(L.boom(), S[0] + t_hit, 1.0); put(L.crack(), S[0] + t_hit, 1.0); put(L.crack(), S[0] + t_hit + 0.15, 0.7)
    put(L.jump(), S[0] + t_hit + 0.02, 0.4)
    for j in range(7): put(L.thump() * 0.4, S[0] + t_hit + 0.35 + j * 0.09, 0.5); put(L.pop(), S[0] + t_hit + 0.4 + j * 0.09, 0.25)
    put(L.seq([392, 370, 349, 330], 0.14, 0.2), S[0] + t_hit + 0.6, 0.6)
    # s2: tea sips, bubble pop, NOPE slam, running footsteps + whoosh
    t_nope = 0.5 * d[1]; t_run = 0.7 * d[1]
    put(L.pop(), S[1] + 0.3, 0.8); put(L.squeak(), S[1] + 0.9, 0.6)
    put(L.thump(), S[1] + t_nope, 0.9); put(L.sq(220, 0.25, 0.2, 0.15), S[1] + t_nope, 0.5)
    for j in range(int((d[1] - t_run) / 0.12)): put(L.thump() * 0.35, S[1] + t_run + j * 0.12, 0.5)
    put(L.whoosh(0.35), S[1] + t_run, 0.8)
    for j in range(int(d[1] / 0.9)): put(L.lap(), S[1] + j * 0.9, 0.4)
    # s3: countdown beeps, reveal fanfare, 20 boat pops, sad meter
    t_cd = 0.30 * d[2]; step = 0.094 * d[2]; t_rev = t_cd + 3 * step; t_half = 0.75 * d[2]
    put(L.pop(), S[2] + 0.4, 0.7)
    for k in range(3): put(L.sq(880, 0.12, 0.22, 0.1), S[2] + t_cd + k * step, 0.8)
    put(L.sq(1320, 0.3, 0.22, 0.2), S[2] + t_rev, 0.8); put(L.thump(), S[2] + t_rev, 0.8)
    for i in range(20): put(L.pop(), S[2] + t_rev + i * 0.04, 0.35)
    put(L.jump(), S[2] + t_rev, 0.5)
    put(L.rise(0.6), S[2] + t_half + 0.2, 0.5); put(L.seq([392, 330, 262], 0.15, 0.2), S[2] + t_half + 0.8, 0.6)
    # s4: rope creaks, pops of the pills, footsteps, jump, landing thud + coin (free seats)
    for j in range(int(d[3] / 1.4)): put(L.squeak(), S[3] + 0.3 + j * 1.4, 0.5)
    put(L.pop(), S[3] + 0.15 * d[3], 0.8); put(L.pop(), S[3] + 0.45 * d[3], 0.8); put(L.ding(), S[3] + 0.45 * d[3] + 0.05, 0.4)
    t_w0 = 0.38 * d[3]; t_hop = 0.6 * d[3]
    for j in range(int((t_hop - t_w0) / 0.25)): put(L.thump() * 0.35, S[3] + t_w0 + j * 0.25, 0.5)
    put(L.jump(), S[3] + t_hop + 0.1, 0.8); put(L.whoosh(0.4), S[3] + t_hop + 0.14, 0.5)
    put(L.thump(), S[3] + t_hop + 0.64, 1.0); put(L.crack() * 0.4, S[3] + t_hop + 0.66, 0.5)
    put(L.coin(), S[3] + 0.82 * d[3], 0.7); put(L.powerup(), S[3] + 0.82 * d[3] + 0.2, 0.5)
    # s5: lapping water, ominous low notes, freezing hit, shiver, thermometer drop, stamp
    t_touch = 0.36 * d[4]
    for j in range(int(d[4] / 0.9)): put(L.lap(), S[4] + j * 0.9, 0.6)
    put(L.seq([196, 185, 175], 0.25, 0.18), S[4] + 0.3, 0.5)
    put(L.splash(), S[4] + t_touch, 0.8); put(L.tone(1400, 2600, 0.4, 0.2) * 0.3, S[4] + t_touch, 0.7)
    put(L.zip_(0.6), S[4] + t_touch + 0.1, 0.8); put(L.chime(), S[4] + t_touch + 0.15, 0.6)
    put(L.tone(900, 200, 0.7, 0.4) * 0.4, S[4] + t_touch + 0.4, 0.7)
    put(L.thump(), S[4] + t_touch + 1.3, 0.9); put(L.sq(220, 0.3, 0.2, 0.2), S[4] + t_touch + 1.3, 0.5)
    # s6: groaning hull rumble, big splash + bubbles; then the rescue horn, waves, landing pump
    t_dawn = 0.39 * d[5]
    put(L.rumble(t_dawn), S[5], 0.5); put(L.crack(), S[5] + 0.3 * d[5], 0.6)
    put(L.gush(1.2), S[5] + t_dawn - 1.0, 0.6)
    for j in range(8): put(L.bubble(), S[5] + t_dawn - 0.9 + j * 0.1, 0.6)
    put(horn(L, 1.0), S[5] + t_dawn + 0.3, 0.6); put(horn(L, 0.6), S[5] + t_dawn + 1.5, 0.5)
    put(L.chime(), S[5] + t_dawn + 0.1, 0.5)
    for j in range(int(d[5] / 0.9)): put(L.lap(), S[5] + j * 0.9, 0.4)
    put(L.jump(), S[5] + t_dawn + 2.1, 0.6); put(L.thump(), S[5] + t_dawn + 2.54, 0.8)
    put(L.seq([523, 659, 784, 1047], 0.09, 0.2), S[5] + t_dawn + 2.3, 0.7)
    # s7: stamp slam, waves, card pop
    put(L.thump(), S[6] + 0.1, 0.9)
    for j in range(int(d[6] / 0.9)): put(L.lap(), S[6] + j * 0.9, 0.5)
    put(L.pop(), S[6] + 0.3 * d[6], 0.9); put(L.chime(), S[6] + 0.3 * d[6] + 0.1, 0.5)
    # s8: outro landing
    put(L.jump(), S[7] + 0.55, 0.6); put(L.thump(), S[7] + 1.09, 0.6)
