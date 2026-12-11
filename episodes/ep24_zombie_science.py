"""Episode 24: BOLTO TRIES - Bolto tries to survive a zombie apocalypse using science
(Zombies shuffle down the street, Bolto's only weapon is a SCIENCE book -> night, laptop: a real U.S. health agency
 posted a zombie survival guide in 2011 -> so many clicks the site crashed, laptop smokes -> the real tip: a kit of water,
 food, medicine and a radio, good for hurricanes too -> math experts in Canada did the math on an outbreak, who wins?
 3-2-1 -> zombies win, unless humans hit back fast and hard -> plot twist: real zombies exist, a fungus makes ants
 climb and bite a leaf -> relax, it can't get humans; would YOU survive? yes / no -> outro)
Facts (checked 2026-12-11):
- CDC "Preparedness 101: Zombie Apocalypse" blog post, May 2011 (Wikipedia; CS Monitor 2011-05-20 "Zombie apocalypse
  CDC campaign crashes website"; Live Science; Nextgov "Zombie Apocalypse Claims its First Victim: a CDC Blog"): the
  traffic crashed the CDC blog server. The post told readers to build an emergency kit (water, food, medications,
  tools and supplies such as a battery-powered radio, first aid...) and said that if you are ready for zombies you are
  ready for a hurricane, pandemic or other real emergency.
- Munz, Hudea, Imad & Smith? (2009) "When zombies attack!: Mathematical modelling of an outbreak of zombie infection"
  (University of Ottawa / Carleton, Canada; MAA news 2009-08-28; NPR): an outbreak is likely to lead to the collapse of
  civilisation unless it is dealt with quickly; only quick, aggressive attacks can stop the zombies.
- National Geographic / Penn State / Scientific American: the "zombie-ant fungus" Ophiocordyceps infects carpenter
  ants, makes them climb vegetation and clamp their jaws onto a leaf or twig (the "death grip"), then a fungal stalk
  grows out of the ant's head to rain spores. These fungi are specialised on ants (insects) and do not infect humans.
- No real people, brands or logos are drawn.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask
from rig import bolto_anim, hop, SEAT
from people import person
from props import laptop, backpack, ant

OUT = "bolto_24_zombie_science"
VOICE = [
 'Zombies are coming! And my only weapon is... science?!',
 'Good news! In 2011, a real U.S. health agency posted a zombie guide.',
 'So many people clicked, their website crashed! Bad sign.',
 'Its real tip? Pack a kit: water, food, medicine, a radio. Good for hurricanes too!',
 'Then math experts in Canada did zombie math. Who wins? Guess! Three, two, one...',
 'Zombies! Unless humans hit back fast. Waiting means game over.',
 'Plot twist: real zombies exist! A fungus makes ants climb up and bite a leaf.',
 "Relax, it can't infect humans. Would YOU survive a zombie apocalypse? Yes or no?",
 'Follow Bolto for more!',
]
CAP = [
 'Zombies are coming! And my only weapon is... science?!',
 'Good news! In 2011, a real U.S. health agency posted a zombie guide.',
 'So many people clicked, their website crashed! Bad sign.',
 'Its real tip? Pack a kit: water, food, medicine, a radio. Good for hurricanes too!',
 'Then math experts in Canada did zombie math. Who wins? Guess! 3, 2, 1...',
 'Zombies! Unless humans hit back fast. Waiting means game over.',
 'Plot twist: real zombies exist! A fungus makes ants climb up and bite a leaf.',
 "Relax, it can't infect humans. Would YOU survive a zombie apocalypse? Yes or no?",
 'Follow Bolto for more!',
]
KEY = {"zombies", "coming!", "weapon", "science?!", "2011,", "real", "health", "agency", "zombie", "survival", "guide.",
       "clicked", "crashed!", "bad", "sign.", "tip", "kit:", "good", "water", "food", "medicine", "radio.", "hurricanes",
       "too!", "math", "math.", "canada", "who", "wins?", "guess!", "3", "2", "1...", "zombies!", "unless", "fast.",
       "waiting", "game", "over.", "twist:", "exist!", "fungus", "ants", "climb", "bite", "leaf.",
       "relax,", "can't", "humans.", "you", "survive", "apocalypse?", "yes", "no?", "more!"}
STILLS = [0.4, 0.8, 0.4, 2.0, 0.6, 0.5, 2.0, 0.6, 0.3]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
ZSKIN = (150, 196, 120); ZSHIRT = [(120, 110, 130), (150, 96, 80), (90, 120, 150), (130, 130, 90)]
WOOD = (170, 110, 62); WOODD = (126, 78, 42)
FLOOR = 1250

# ---------------- helpers ----------------
def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    q = back(u / 0.3)
    if q <= 0: return
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def pill(c, x, y, u, txt, col=YEL, fg=INK, sz=34):
    q = back(u / 0.25)
    if q <= 0: return
    wd = c.tw(txt, sz) / 2 + 28
    c.rect(x - wd * q, y - 38 * q, x + wd * q, y + 38 * q, fill=col, w=6, r=18)
    if q > 0.8: c.text(txt, x, y, sz, fill=fg, sw=0)

def zombie(c, x, feet, t, i=0, s=1.0, walk=None, flip=True, mouth="o", reach=1.0):
    """Generic cartoon zombie (green skin, torn clothes), arms stretched out and swaying."""
    sway = 10 * math.sin(t * 3 + i)
    arms = ((70 + 25 * reach + sway, -10), (70 + 25 * reach - sway, -10))
    person(c, x, feet, t + i * 0.7, s=s, shirt=ZSHIRT[i % 4], pants=(70, 70, 80), hair=(60, 70, 50), skin=ZSKIN,
           arms=arms, walk=walk, flip=flip, mouth=mouth, shoes=(50, 46, 44))
    k = s
    for (dx, dy) in ((-24, 140), (14, 110)):                                   # torn patches
        c.rect(x + dx * k, feet - dy * k, x + (dx + 14) * k, feet - (dy - 12) * k, fill=ZSKIN, w=0)

def groan(c, x, y, t, t0, txt="UUURGH", sz=34):
    if t < t0: return
    q = back((t - t0) / 0.25)
    c.text(txt, x + 4 * math.sin(t * 20), y, sz * q, fill=(170, 230, 130), sw=6)

def street(c, night=False):
    """Suburban street: house silhouettes, sidewalk, road."""
    for (x0, x1, h) in ((-20, 260, 330), (300, 560, 260), (820, 1100, 360)):
        c.rect(x0, FLOOR - h, x1, FLOOR, fill=(92, 62, 96), w=6)
        c.poly([(x0 - 14, FLOOR - h), ((x0 + x1) / 2, FLOOR - h - 110), (x1 + 14, FLOOR - h)], fill=(70, 46, 76), w=6)
        for wx in (x0 + 50, x1 - 104):
            c.rect(wx, FLOOR - h + 70, wx + 54, FLOOR - h + 130, fill=(255, 200, 110), w=5)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(120, 110, 126), w=6)
    for k in range(6): c.line([(k * 200 + 40, FLOOR + 6), (k * 200 + 40, FLOOR + 90)], fill=(100, 92, 108), w=6)
    c.rect(-10, FLOOR + 90, W + 10, FLOOR + 110, fill=(150, 140, 156), w=5)
    c.rect(-10, FLOOR + 110, W + 10, px.H + 10, fill=(70, 66, 80), w=6)

def book(c, x, y, s=1.0, txt="SCIENCE"):
    k = s
    c.rect(x - 70 * k, y - 90 * k, x + 70 * k, y + 90 * k, fill=(60, 110, 200), w=6, r=6)
    c.rect(x - 70 * k, y - 90 * k, x - 50 * k, y + 90 * k, fill=(40, 80, 160), w=4)
    c.ell(x + 10 * k, y, 18 * k, 18 * k, fill=YEL, w=4)                        # atom on the cover
    for a in (0, 60, 120):
        pts = [(x + 10 * k + 46 * k * math.cos(u / 8 * math.pi) * math.cos(math.radians(a)) - 16 * k * math.sin(u / 8 * math.pi) * math.sin(math.radians(a)),
                y + 46 * k * math.cos(u / 8 * math.pi) * math.sin(math.radians(a)) + 16 * k * math.sin(u / 8 * math.pi) * math.cos(math.radians(a))) for u in range(17)]
        c.line(pts, fill=YEL, w=4)

def room(c):
    """Night bedroom wall with a window (draw over sky(kind='night'))."""
    c.rect(-10, -10, W + 10, 330, fill=(70, 78, 120), w=0); c.rect(-10, 330, 620, FLOOR, fill=(70, 78, 120), w=0)
    c.rect(960, 330, W + 10, FLOOR, fill=(70, 78, 120), w=0); c.rect(620, 700, 960, FLOOR, fill=(70, 78, 120), w=0)
    c.rect(620, 330, 960, 700, fill=None, ol=(170, 176, 210), w=14); c.line([(790, 330), (790, 700)], fill=(170, 176, 210), w=10)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(110, 76, 60), w=6)
    for k in range(7): c.line([(k * 170, FLOOR), (k * 170 - 90, px.H)], fill=(92, 62, 48), w=5)

def desk(c, x, floor, w=440, top=300):
    c.rect(x - w / 2 + 16, floor - top + 20, x - w / 2 + 44, floor, fill=WOODD, w=5)
    c.rect(x + w / 2 - 44, floor - top + 20, x + w / 2 - 16, floor, fill=WOODD, w=5)
    c.rect(x - w / 2, floor - top - 4, x + w / 2, floor - top + 24, fill=WOOD, w=6)
    return floor - top - 4

def chair(c, x, floor, back_side=-1):
    """Side chair: seat top at floor - SEAT, backrest on back_side (-1 = left)."""
    st = floor - SEAT
    c.rect(x - 100, st - 2, x + 100, st + 22, fill=(80, 120, 170), w=6, r=6)
    for sx in (-86, 70): c.rect(x + sx, st + 20, x + sx + 16, floor, fill=(60, 64, 76), w=4)
    bx = x + back_side * 100
    c.rect(bx - 10, st - 200, bx + 10, st + 4, fill=(60, 64, 76), w=4)
    c.rect(bx - 16, st - 210, bx + 16, st - 120, fill=(80, 120, 170), w=5, r=6)

def cursor(c, x, y, s=1.0):
    k = s
    c.poly([(x, y), (x, y + 44 * k), (x + 12 * k, y + 32 * k), (x + 22 * k, y + 52 * k), (x + 30 * k, y + 48 * k),
            (x + 20 * k, y + 28 * k), (x + 36 * k, y + 28 * k)], fill=WHITE, w=4)

def smoke(c, x, y, t, t0, n=6):
    if t < t0: return
    for k in range(n):
        u = ((t - t0) * 0.8 + k / n) % 1
        r = 20 + 50 * u
        c.ell(x + 30 * math.sin(k * 2 + t * 2) + 40 * u * (k % 2 * 2 - 1), y - 260 * u, r, r, fill=(120, 120, 130) if u < 0.6 else (160, 160, 170), w=0)

def item(c, kind, x, y, s=1.0):
    """Emergency-kit items centred on (x, y)."""
    k = s
    if kind == "water":
        c.rect(x - 30 * k, y - 60 * k, x + 30 * k, y + 70 * k, fill=(150, 210, 250), w=5, r=int(10 * k))
        c.rect(x - 14 * k, y - 84 * k, x + 14 * k, y - 60 * k, fill=BLUE, w=4)
        c.rect(x - 30 * k, y - 10 * k, x + 30 * k, y + 20 * k, fill=WHITE, w=3)
    elif kind == "food":
        c.rect(x - 44 * k, y - 50 * k, x + 44 * k, y + 50 * k, fill=(200, 200, 210), w=5, r=int(6 * k))
        c.rect(x - 44 * k, y - 26 * k, x + 44 * k, y + 26 * k, fill=(240, 130, 50), w=3)
        c.ell(x, y, 16 * k, 14 * k, fill=(230, 60, 60), w=3)
    elif kind == "meds":
        c.rect(x - 40 * k, y - 54 * k, x + 40 * k, y + 54 * k, fill=WHITE, w=5, r=int(8 * k))
        c.rect(x - 46 * k, y - 70 * k, x + 46 * k, y - 46 * k, fill=(240, 150, 50), w=4, r=int(4 * k))
        c.rect(x - 10 * k, y - 26 * k, x + 10 * k, y + 26 * k, fill=GRN, w=0)
        c.rect(x - 26 * k, y - 10 * k, x + 26 * k, y + 10 * k, fill=GRN, w=0)
    elif kind == "radio":
        c.line([(x + 30 * k, y - 50 * k), (x + 70 * k, y - 120 * k)], fill=INK, w=int(6 * k) + 1)
        c.rect(x - 70 * k, y - 50 * k, x + 70 * k, y + 50 * k, fill=(90, 90, 100), w=5, r=int(10 * k))
        c.ell(x - 28 * k, y, 30 * k, 30 * k, fill=(50, 50, 56), w=4)
        for j in range(3): c.rect(x + 14 * k, y - 30 * k + j * 22 * k, x + 54 * k, y - 22 * k + j * 22 * k, fill=YEL, w=0)

def board(c, x0, y0, x1, y1):
    c.rect(x0, y0, x1, y1, fill=(46, 84, 66), w=10)
    c.rect(x0 - 10, y1, x1 + 10, y1 + 22, fill=WOOD, w=5)

def graph(c, x0, y0, x1, y1, zs, hs, u, chalk=(240, 240, 230)):
    """Chalk graph: axes + zombie (red) and human (green) curves drawn up to fraction u. zs/hs: f(x in 0..1) -> 0..1."""
    c.line([(x0, y0), (x0, y1), (x1, y1)], fill=chalk, w=8)
    n = max(2, int(30 * u))
    for f, col in ((zs, RED), (hs, GRN)):
        pts = [(lerp(x0 + 10, x1, j / 30), y1 - 10 - f(j / 30) * (y1 - y0 - 30)) for j in range(n + 1)]
        c.line(pts, fill=col, w=12)
        if u > 0.05: c.ell(pts[-1][0], pts[-1][1], 12, 12, fill=col, w=4)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: zombies shuffle in, Bolto flails, pulls out a SCIENCE book, zoom on his face
    c = sky(t); street(c)
    t_see = 0.15 * dur; t_book = 0.55 * dur
    for i, (x0, sc) in enumerate(((820, 1.0), (960, 0.95), (1100, 1.05))):
        dist = 40 * t
        zombie(c, x0 - dist, FLOOR, t, i=i, s=sc, walk=dist / 70)
        if i < 2: groan(c, min(760, x0 - dist), FLOOR - 360 * sc - 110 * i, t, 0.1 + i * 0.5, ["UURGH", "BRAINS"][i], 30)
    bx = 260
    hp, sq, st = hop(t, t_see, air=0.3, h=90)
    if t < t_see: arms = "point"
    elif t < t_book: arms = "flail"
    else: arms = ((40, 110), (95, -10))
    bolto_anim(c, bx, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=1,
               mouth="o" if t < t_book else "grin", jump=1.0 if st == "air" else 0.0)
    if t > t_book:
        q = back((t - t_book) / 0.25)
        book(c, bx + 130, FLOOR - 190 - 30 * (1 - q), max(0.1, q) * 1.0)
        if q > 0.8:
            pill(c, bx + 40, FLOOR - 470, t - t_book - 0.2, "SCIENCE?!", BLUE, WHITE, 34)
    title(c, t, "ZOMBIE DAY 1", y=200, col=GRN, fg=WHITE)
    c.shake(t, t_see + 0.14 + 0.3, dur=0.3, amp=14)
    z = 1.0 + 0.2 * ease((t - t_book) / 0.3) if t > t_book else 1.0
    c.shake(t, t_book, dur=0.2, amp=8, zoom=z, fx=480, fy=FLOOR - 220)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # night room: Bolto on a chair at his desk, laptop opens the real zombie guide, 2011 pill
    c = sky(t, kind="night"); room(c)
    top = desk(c, 720, FLOOR, w=580, top=330)
    box = laptop(c, 720, top, s=1.8, lid=ease(t / 0.4))
    t_page = 0.25 * dur; t_real = 0.55 * dur
    if box:
        x0, y0, x1, y1 = box
        if t > t_page:
            c.rect(x0, y0, x1, y0 + 26, fill=(200, 206, 220), w=0)
            for j in range(3): c.ell(x0 + 18 + j * 22, y0 + 13, 6, 6, fill=[RED, YEL, GRN][j], w=0)
            q = back((t - t_page) / 0.3)
            c.text("ZOMBIE", (x0 + x1) / 2, y0 + 90, 48 * q, fill=(170, 230, 130), sw=0)
            c.text("SURVIVAL", (x0 + x1) / 2, y0 + 160, 40 * q, fill=WHITE, sw=0)
            c.text("GUIDE", (x0 + x1) / 2, y0 + 220, 40 * q, fill=WHITE, sw=0)
            c.rect(x0 + 40, y1 - 50, x1 - 40, y1 - 40, fill=(90, 110, 150), w=0)
        else:
            c.text("...", (x0 + x1) / 2, (y0 + y1) / 2, 40, fill=WHITE, sw=0)
    chair(c, 250, FLOOR, back_side=-1)
    arms = "talk" if t < t_page else ("point" if t < t_real else ("pump" if (t % 1.2) < 0.6 else "point"))
    bolto_anim(c, 250, FLOOR, t, sit=True, arms=arms, talk=True, look=1, mouth="grin" if t > t_real else "smile")
    if t > 0.12 * dur: pill(c, 540, 390, t - 0.12 * dur, "2011", YEL, INK, 46)
    if t > t_real: stamp(c, t - t_real, "REAL GOV GUIDE!", y=200, col=GRN, fg=WHITE, sz=40)
    if t < t_real: title(c, t, "GOOD NEWS!", y=200, col=BLUE, fg=WHITE)
    c.shake(t, t_real, dur=0.25, amp=10)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # clicks pour in, counter spins, laptop shows ERROR and smokes, Bolto hops off the chair
    c = sky(t, kind="night"); room(c)
    top = desk(c, 720, FLOOR, w=580, top=330)
    t_crash = 0.48 * dur
    box = laptop(c, 720 + (6 * math.sin(t * 60) if t > t_crash else 0), top, s=1.8,
                 screen=(30, 40, 60) if t < t_crash else (170, 30, 40))
    x0, y0, x1, y1 = box
    if t < t_crash:
        n = int(10 ** (1 + 4.9 * min(1, t / t_crash)))
        c.text("CLICKS", (x0 + x1) / 2, y0 + 70, 40, fill=WHITE, sw=0)
        c.text(f"{n:,}", (x0 + x1) / 2, y0 + 160, 40, fill=YEL, sw=0)
        c.rect(x0 + 30, y1 - 50, x0 + 30 + (x1 - x0 - 60) * min(1, t / t_crash), y1 - 34, fill=GRN, w=0)
    else:
        q = back((t - t_crash) / 0.25)
        c.text("ERROR", (x0 + x1) / 2, (y0 + y1) / 2 - 20, 44 * q, fill=WHITE, sw=0)
        c.text("x_x", (x0 + x1) / 2, (y0 + y1) / 2 + 50, 34 * q, fill=WHITE, sw=0)
    # a swarm of cursors flying in to click
    rnd = random.Random(5)
    for j in range(14):
        st = rnd.uniform(0, t_crash - 0.3); a = t - st
        if a < 0 or t > t_crash + 0.1: continue
        sx, sy = rnd.choice([(-80, rnd.uniform(300, 1100)), (1160, rnd.uniform(300, 1100)), (rnd.uniform(0, 1080), -60)])
        u = min(1, a / 0.6)
        tx, ty = rnd.uniform(x0 + 30, x1 - 30), rnd.uniform(y0 + 20, y1 - 20)
        if u < 1: cursor(c, lerp(sx, tx, u), lerp(sy, ty, u), 1.0)
    smoke(c, 740, y0 - 10, t, t_crash + 0.1)
    if t > t_crash:
        for j in range(5):                                                           # sparks
            u = ((t - t_crash) * 2 + j / 5) % 1
            c.rect(720 + (j - 2) * 60 * u * 2, y0 - 40 - 120 * u + 200 * u * u, 732 + (j - 2) * 60 * u * 2, y0 - 28 - 120 * u + 200 * u * u, fill=YEL, w=0)
    chair(c, 250, FLOOR, back_side=-1)
    hp, sq, st = hop(t, t_crash + 0.05, air=0.4, h=160)
    sit = st in ("before", "crouch")
    if t < t_crash: arms = "pump"
    else: arms = "up" if st == "air" else "flail"
    seat_off = 0 if sit else 0
    bolto_anim(c, 250, FLOOR - hp - seat_off, t, sit=sit, squash=sq, arms=arms, talk=True, look=1,
               mouth="grin" if t < t_crash else "o", jump=1.0 if st == "air" else 0.0)
    if t > t_crash: stamp(c, t - t_crash, "CRASHED!", y=420, col=RED, fg=WHITE, sz=60)
    if t > 0.78 * dur: pill(c, 540, 580, t - 0.78 * dur, "BAD SIGN...", WHITE, INK, 34)
    c.shake(t, t_crash, dur=0.5, amp=20, zoom=1.0 + 0.2 * ease((t - t_crash) / 0.2) if t > t_crash else 1.0, fx=700, fy=900)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # morning yard: kit items fly into the backpack one by one, then a hurricane cloud: "WORKS TOO!"
    c = sky(t, kind="day")
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(96, 150, 80), w=6)
    for k in range(9): c.rect(k * 130 + 20, FLOOR + 30 + (k % 3) * 40, k * 130 + 32, FLOOR + 54 + (k % 3) * 40, fill=(120, 176, 100), w=0)
    c.rect(-10, FLOOR - 120, W + 10, FLOOR - 100, fill=(240, 236, 228), w=5)          # fence
    for k in range(12): c.rect(k * 96, FLOOR - 160, k * 96 + 40, FLOOR, fill=(240, 236, 228), w=5)
    t_kit = 0.18 * dur; t_hur = 0.74 * dur
    bpx = 700
    backpack(c, bpx, FLOOR, s=1.15, open_=1.0 if t < t_hur else 0.0)
    kinds = ["water", "food", "meds", "radio"]; labels = ["WATER", "FOOD", "MEDICINE", "RADIO"]
    step = (t_hur - t_kit) / 4
    for j, (kd, lb) in enumerate(zip(kinds, labels)):
        t0 = t_kit + j * step
        if t < t0: continue
        u = min(1, (t - t0) / (step * 0.75))
        sx, sy = [(-60, 520), (1140, 560), (-60, 760), (1140, 820)][j]
        if u < 1:
            x = lerp(sx, bpx, u); y = lerp(sy, FLOOR - 300, u) - 260 * math.sin(u * math.pi)
            item(c, kd, x, y, 1.0)
        pill(c, [240, 840, 240, 840][j], [480, 480, 580, 580][j], t - t0, lb, WHITE, INK, 34)
    if t > t_hur:
        q = back((t - t_hur) / 0.3)
        cx = 540 + 10 * math.sin(t * 8)
        c.ell(cx - 90, 740, 110 * q, 70 * q, fill=(110, 116, 140), w=6); c.ell(cx + 70, 730, 130 * q, 80 * q, fill=(130, 136, 160), w=6)
        if q > 0.8:
            for j in range(5): c.line([(cx - 140 + j * 70, 820), (cx - 160 + j * 70, 870 + 20 * ((t * 6 + j) % 1))], fill=(120, 180, 250), w=6)
        stamp(c, t - t_hur - 0.2, "HURRICANE? TOO!", y=380, col=BLUE, fg=WHITE, sz=40)
    bx = 300
    arms = "talk" if t < t_kit else ("point" if t < t_hur else "hips")
    bolto_anim(c, bx, FLOOR, t, arms=arms, talk=True, look=1, mouth="smile" if t < t_hur else "grin")
    title(c, t, "THE REAL TIP", y=200, col=YEL, fg=INK)
    for j in range(4): c.shake(t, t_kit + j * step + step * 0.75, dur=0.15, amp=6)
    c.shake(t, t_hur, dur=0.3, amp=12)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def lecture(c):
    c.rect(-10, -10, W + 10, FLOOR, fill=(214, 196, 168), w=0)
    c.rect(-10, 980, W + 10, 996, fill=(190, 172, 144), w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(150, 110, 80), w=6)
    for k in range(7): c.line([(k * 170, FLOOR), (k * 170 - 90, px.H)], fill=(130, 94, 66), w=5)

def s5(t, dur):  # Canada 2009: a math expert chalks a graph, ZOMBIES vs HUMANS, who wins? 3-2-1 countdown
    c = sky(t, kind="day"); lecture(c)
    board(c, 120, 370, 960, 900)
    u = ease(t / (0.55 * dur))
    graph(c, 200, 430, 900, 840, lambda x: 0.1 + 0.25 * x, lambda x: 0.6 - 0.1 * x, u)
    if t > 0.3 * dur:
        c.text("ZOMBIES", 420, 470, 40, fill=RED, sw=0); c.text("HUMANS", 420, 540, 40, fill=GRN, sw=0)
        q = back((t - 0.3 * dur) / 0.3)
        c.text("?", 830, 520, 120 * q, fill=YEL, sw=8)
    t3, t2, t1 = 0.62 * dur, 0.74 * dur, 0.86 * dur
    pill(c, 540, 310, t - 0.08 * dur, "CANADA 2009", RED, WHITE, 36)
    # math expert at the board (generic, glasses) writing, then turning around
    px_ = 820
    writing = t < 0.55 * dur
    person(c, px_, FLOOR, t, s=1.1, shirt=(230, 230, 240), pants=(60, 66, 90), hair=(120, 110, 100), glasses=True,
           arms=((150, -20 + 20 * math.sin(t * 14)), (10, 0)) if writing else "shrug", flip=False, mouth="o" if not writing else "line")
    if t > t3:
        n = "3" if t < t2 else ("2" if t < t1 else "1")
        tk = t3 if n == "3" else (t2 if n == "2" else t1)
        q = max(0.1, back((t - tk) / 0.2))
        c.rect(540 - 100 * q, 1070 - 90 * q, 540 + 100 * q, 1070 + 90 * q, fill=RED, w=8, r=40 * q)
        if q > 0.7: c.text(n, 540, 1076, 96, fill=WHITE, sw=0)
    nail = (t * 4) % 1 < 0.5
    bx = 230
    arms = "point" if t < 0.5 * dur else ((25, 135), (25, 150 if nail else 120))
    bolto_anim(c, bx, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t3 else "smile")
    title(c, t, "WHO WINS?", y=200)
    for tk in (t3, t2, t1): c.shake(t, tk, dur=0.15, amp=8)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # reveal at dusk: the red line rockets up, ZOMBIES WIN; Bolto hops and slams, the horde flees, FAST!
    c = sky(t, kind="dusk_city"); street(c)
    t_fight = 0.40 * dur; t_wait = 0.72 * dur
    # graph billboard in the sky
    c.rect(150, 330, 930, 780, fill=(30, 34, 60), w=8, r=10)
    fast = t > t_fight
    if not fast:
        graph(c, 210, 380, 880, 740, lambda x: 0.05 + 0.95 * x ** 2, lambda x: 0.9 * (1 - x) ** 2, ease(t / 0.6))
    else:
        graph(c, 210, 380, 880, 740, lambda x: 0.4 * math.exp(-4 * x) + 0.02, lambda x: 0.55 + 0.35 * x, ease((t - t_fight) / 0.5))
    stamp(c, t, "ZOMBIES WIN!" if not fast else "HIT FAST = WIN", y=890, col=RED if not fast else GRN, fg=WHITE, sz=44)
    if t > t_wait: pill(c, 540, 1030, t - t_wait, "WAIT = GAME OVER", (40, 40, 50), YEL, 32)
    # horde: shuffles in, then flees right after the slam
    hp, sq, st = hop(t, t_fight - 0.3, air=0.35, h=150)
    t_land = t_fight - 0.3 + 0.14 + 0.35
    for i, x0 in enumerate((620, 780, 940)):
        if t < t_land:
            x = x0 + 120 - 60 * t; zombie(c, x, FLOOR, t, i=i, s=0.9, walk=(60 * t) / 60, flip=True)
        else:
            d = 260 * (t - t_land); zombie(c, x0 + 60 + d + 40 * i, FLOOR, t, i=i, s=0.9, walk=d / 60, flip=False, reach=0.3)
            if t - t_land < 0.6: c.text("!", x0 + 60 + d + 40 * i, FLOOR - 340, 50, fill=YEL, sw=6)
    bx = 300
    if t < t_fight - 0.3: arms = "cover"; mouth = "o"
    elif st == "air": arms = "up"; mouth = "grin"
    else: arms = "pump" if (t % 1.0) < 0.5 else "hips"; mouth = "grin"
    bolto_anim(c, bx, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=1, mouth=mouth, jump=1.0 if st == "air" else 0.0)
    c.shake(t, 0.0, dur=0.35, amp=16, zoom=1.0 + 0.15 * (1 - ease(t / 0.8)), fx=540, fy=560)
    c.shake(t, t_land, dur=0.35, amp=20)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def jungle(c, t):
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(70, 110, 60), w=6)
    for k in range(9): c.rect(k * 130 + 20, FLOOR + 30 + (k % 3) * 40, k * 130 + 32, FLOOR + 54 + (k % 3) * 40, fill=(96, 140, 80), w=0)
    for x in (-40, 1080):
        c.rect(x - 50, 300, x + 50, FLOOR, fill=(110, 76, 50), w=6)
        c.ell(x, 300, 220, 150, fill=(50, 110, 60), w=6)

LEAVES = [(860, 1070, 230), (600, 860, 240), (840, 640, 250)]   # (centre x, top y, half width) stepped leaves

def plant(c, sway=0.0):
    c.rect(708, 560, 738, FLOOR, fill=(60, 130, 60), w=5)
    for (lx, ly, hw) in LEAVES:
        c.ell(lx + sway, ly + 22, hw, 30, fill=(90, 180, 80), w=6)
        c.line([(lx - hw + 20 + sway, ly + 22), (lx + hw - 20 + sway, ly + 22)], fill=(60, 130, 60), w=5)

def s7(t, dur):  # plot twist: a zombie ant climbs leaf to leaf, bites the top leaf, a fungus stalk grows out of its head
    c = sky(t, kind="day"); jungle(c, t)
    plant(c)
    t_twist = 0.06 * dur
    t_bite = 0.66 * dur; t_stalk = 0.76 * dur
    hops = [0.22 * dur, 0.38 * dur, 0.54 * dur]
    seg = 0
    for hk in hops:
        if t > hk: seg += 1
    surfaces = [FLOOR] + [ly for (_, ly, _) in LEAVES]
    xs = [560, 760, 520, 760]
    sc = 1.1
    if seg < len(hops):
        hp, sq, st = hop(t, hops[seg] - 0.18, air=0.3, h=120)
        if st in ("air", "land", "after") and t > hops[seg] - 0.18:
            a = min(1, (t - hops[seg] + 0.18 - 0.14) / 0.3)
            fy = lerp(surfaces[seg], surfaces[seg + 1], a) - hp
            ax_ = lerp(xs[seg], xs[seg + 1], a)
        else:
            fy = surfaces[seg]; ax_ = xs[seg] + 30 * math.sin(t * 4)
    else:
        fy = surfaces[-1]; ax_ = xs[-1]
    walk = None if seg >= len(hops) else t * 3
    grip = ease((t - t_bite) / 0.3) if t > t_bite else 0.0
    ant(c, ax_, fy - 50 * sc, s=sc, t=t, flip=(seg % 2 == 1 and seg < 3), walk=walk, bite=(t * 2) % 1 if t > t_bite and grip < 1 else 0,
        stalk=ease((t - t_stalk) / 0.7) if t > t_stalk else 0.0, legs_out=grip, col=(70, 40, 36))
    if seg < 3 and t > 0.15 * dur: pill(c, 300, 760, t - 0.15 * dur, "CLIMB!", WHITE, INK, 34)
    if t > t_bite: pill(c, 330, 600, t - t_bite, "BITE!", RED, WHITE, 40)
    if t > t_stalk + 0.5: pill(c, 540, 380, t - t_stalk - 0.5, "ZOMBIE FUNGUS", (240, 150, 60), INK, 36)
    stamp(c, t - t_twist, "REAL ZOMBIES!", y=230, col=RED, fg=WHITE, sz=48)
    bx = 230
    if t < 0.3 * dur: arms = "cover"
    elif t < t_stalk: arms = "point"
    else: arms = "flail"
    bolto_anim(c, bx, FLOOR, t, arms=arms, talk=True, look=1, mouth="o")
    c.shake(t, t_twist, dur=0.3, amp=14)
    z = 1.0 + 0.2 * ease((t - t_stalk) / 0.4) if t > t_stalk else 1.0
    c.shake(t, t_stalk, dur=0.3, amp=8, zoom=z, fx=700, fy=700)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # sunset rooftop: Bolto safe with his kit, zombie hands reach over the edge; YES / NO card
    c = sky(t)
    for (x0, x1, h) in ((-20, 200, 520), (860, 1100, 600)):                         # far buildings
        c.rect(x0, FLOOR - h, x1, FLOOR, fill=(70, 46, 76), w=6)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(110, 90, 100), w=6)                  # roof slab and wall below
    c.rect(-10, FLOOR, W + 10, FLOOR + 30, fill=(150, 130, 140), w=5)
    for k in range(6): c.rect(60 + k * 180, FLOOR + 110, 140 + k * 180, FLOOR + 190, fill=(255, 200, 110), w=5)
    for i, hx in enumerate((150, 470, 820)):                                         # zombie hands over the edge
        up = 40 + 30 * math.sin(t * 4 + i * 2)
        c.rect(hx - 34, FLOOR - up + 20, hx + 34, FLOOR + 60, fill=ZSHIRT[i], w=6)
        c.rect(hx - 40, FLOOR - up - 40, hx + 40, FLOOR - up + 24, fill=ZSKIN, w=6, r=10)
        for f in range(4): c.rect(hx - 38 + f * 20, FLOOR - up - 76, hx - 24 + f * 20, FLOOR - up - 36, fill=ZSKIN, w=4)
    groan(c, 880, FLOOR - 330, t, 0.2, "UUUH", 30)
    backpack(c, 760, FLOOR, s=0.8)
    bx = 540
    t_ask = 0.30 * dur
    if t < t_ask: pill(c, 540, 380, t - 0.05, "ANTS ONLY. PHEW!", GRN, WHITE, 34)
    arms = "hips" if t < t_ask else ("shrug" if (t % 2.4) < 1.2 else "talk")
    hp, sq, st = hop(t, 0.12 * dur, air=0.3, h=70)
    bolto_anim(c, bx - 160, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=1, mouth="grin", jump=1.0 if st == "air" else 0.0)
    if t > t_ask: comment_ask(c, t - t_ask, "YES", "NO", "YOU'D SURVIVE?", y=620)
    c.shake(t, 0.12 * dur + 0.14 + 0.3, dur=0.2, amp=8)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

def s9(t, dur):  # outro: BOLTO logo, big Bolto hops, kit items orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    kinds = ["water", "radio", "food"]
    fs = [(540 + 380 * math.sin(ang + k * 2.094), 820 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * 2.094), kinds[k]) for k in range(3)]
    for x, y, d, kd in fs:
        if d < 0: item(c, kd, x, y, 1.0)
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d, kd in fs:
        if d >= 0: item(c, kd, x, y, 1.0)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[8], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]

def zgroan(L, dur=0.9):
    """Low wobbly zombie groan."""
    import numpy as np
    r = L.rumble(dur) * 0.5
    g = L.tone(150, 95, dur, dur * 0.7) * 0.8
    n = min(len(r), len(g))
    wob = 0.6 + 0.4 * np.sin(np.arange(n) / L.SR * 2 * np.pi * 6)
    return (r[:n] + g[:n]) * wob

def sfx(put, S, durs, L):
    d = durs
    # s1: groans, shuffling steps, panic hop + landing, book pop + zoom ding
    for i in range(3): put(zgroan(L, 1.0), S[0] + 0.1 + i * 0.4, 0.7)
    for k in range(int(d[0] / 0.4)): put(L.thump() * 0.3, S[0] + k * 0.4, 0.3)
    put(L.squeak(), S[0] + 0.15 * d[0], 0.9); put(L.jump(), S[0] + 0.15 * d[0] + 0.1, 0.5)
    put(L.thump(), S[0] + 0.15 * d[0] + 0.44, 0.8)
    put(L.pop(), S[0] + 0.55 * d[0], 0.8); put(L.ding(1760), S[0] + 0.55 * d[0] + 0.1, 0.5)
    # s2: laptop open, page load blips, 2011 pill, REAL stamp chime
    put(L.whoosh(0.3), S[1] + 0.05, 0.4)
    for k in range(5): put(L.sq(1200 + 100 * k, 0.03, 0.12), S[1] + 0.25 * d[1] - 0.3 + k * 0.06, 0.4)
    put(L.pop(), S[1] + 0.12 * d[1], 0.6); put(L.coin(), S[1] + 0.55 * d[1], 0.6); put(L.thump(), S[1] + 0.55 * d[1], 0.5)
    # s3: click storm, crash boom, sparks crackle, landing
    t_c = 0.48 * d[2]
    k = 0
    while k * 0.07 < t_c: put(L.sq(2400, 0.015, 0.1), S[2] + k * 0.07, 0.3); k += 1
    put(L.boom(), S[2] + t_c, 0.9); put(L.crack(), S[2] + t_c, 0.7)
    for k in range(6): put(L.crack() * 0.4, S[2] + t_c + 0.2 + k * 0.25, 0.3)
    put(L.jump(), S[2] + t_c + 0.05, 0.5); put(L.thump(), S[2] + t_c + 0.6, 0.8)
    put(L.sq(300, 0.5, 0.2, 0.4), S[2] + 0.78 * d[2], 0.4)
    # s4: whoosh + thud + coin for every item packed, storm rumble
    t_k = 0.18 * d[3]; t_h = 0.74 * d[3]; step = (t_h - t_k) / 4
    for j in range(4):
        put(L.whoosh(0.3), S[3] + t_k + j * step, 0.5)
        put(L.thump(), S[3] + t_k + j * step + step * 0.75, 0.6); put(L.coin(), S[3] + t_k + j * step + step * 0.75, 0.35)
    put(L.rumble(1.2), S[3] + t_h, 0.6); put(L.splash(), S[3] + t_h + 0.3, 0.4); put(L.chime(), S[3] + t_h + 0.3, 0.4)
    # s5: chalk scratches, question pop, countdown beeps
    for k in range(int(0.55 * d[4] / 0.15)): put(L.sq(3000 + 300 * (k % 3), 0.03, 0.06), S[4] + k * 0.15, 0.3)
    put(L.pop(), S[4] + 0.08 * d[4], 0.5); put(L.pop(), S[4] + 0.3 * d[4], 0.6)
    for f in (0.62, 0.74, 0.86): put(L.sq(660, 0.12, 0.25, 0.08), S[4] + f * d[4], 0.7)
    # s6: reveal sting, groans, Bolto's slam, horde flees, game-over tones
    put(L.boom(), S[5], 0.6); put(L.seq([523, 494, 466, 440], 0.12, 0.2), S[5] + 0.05, 0.6)
    put(zgroan(L, 1.0), S[5] + 0.2, 0.6)
    t_f = 0.40 * d[5]
    put(L.jump(), S[5] + t_f - 0.3 + 0.1, 0.6); put(L.boom(), S[5] + t_f - 0.3 + 0.49, 0.8); put(L.thump(), S[5] + t_f - 0.3 + 0.49, 0.9)
    put(L.powerup(), S[5] + t_f, 0.5)
    for k in range(4): put(L.squeak(), S[5] + t_f + 0.2 + k * 0.15, 0.6)
    put(L.seq([392, 330, 262], 0.18, 0.2), S[5] + 0.72 * d[5], 0.5)
    # s7: twist sting, ant hops, bite clicks, fungus grows (rising tone), pops
    put(L.thump(), S[6] + 0.06 * d[6], 0.9); put(L.ding(1320), S[6] + 0.06 * d[6], 0.5)
    for hk in (0.22, 0.38, 0.54): put(L.jump(), S[6] + hk * d[6] - 0.04, 0.5); put(L.thump() * 0.4, S[6] + hk * d[6] + 0.3, 0.5)
    for k in range(4): put(L.sq(1800, 0.02, 0.2), S[6] + 0.66 * d[6] + k * 0.12, 0.5)
    put(L.rise(0.7), S[6] + 0.76 * d[6], 0.5); put(L.pop(), S[6] + 0.76 * d[6] + 0.7, 0.8)
    put(L.chime(), S[6] + 0.76 * d[6] + 0.5, 0.4)
    # s8: relief hop, groans from below, card pop
    put(L.jump(), S[7] + 0.12 * d[7] + 0.1, 0.5); put(L.thump(), S[7] + 0.12 * d[7] + 0.44, 0.6)
    k = 0
    while k * 2.2 + 0.4 < d[7]: put(zgroan(L, 0.8) * 0.5, S[7] + 0.4 + k * 2.2, 0.5); k += 1
    put(L.pop(), S[7] + 0.30 * d[7], 0.9); put(L.chime(), S[7] + 0.30 * d[7] + 0.1, 0.5)
    # s9: outro landing
    put(L.jump(), S[8] + 0.55, 0.6); put(L.thump(), S[8] + 1.09, 0.6)
