"""Episode 22: BRAIN - Why does your stomach growl?
(Silent exam, GRRROWL, the whole class stares -> inside: gut muscles squeeze air and juice like a toothpaste tube ->
 full stomach still rumbles, food muffles it -> empty fridge at night, guess how long until the cleanup wave, 3-2-1 ->
 about 2 hours! the wave sweeps the empty gut every 1-2 hours, Bolto races it -> empty = echo, hunger hormone yells
 FEED ME -> ancient Greek names it "borborygmi", the word itself sounds like a growl -> ever growled in a silent room?
 yes / no -> outro)
Facts (checked 2026-12-10):
- Scientific American, "Why does your stomach growl?": the noise comes from contractions of the stomach and small
  intestine muscles pushing contents along (vibrations, rumbling); it can happen on an empty or full stomach, but is
  louder when the stomach and intestines are empty because there are no contents to muffle it. Activity increases after
  the stomach and small intestine have been empty for about two hours; the waves recur every one to two hours until you
  eat. The ancient Greeks named it borborygmi, an onomatopoeic word ("rumbling").
- Live Science, "Why do our stomachs growl?": growling (borborygmi) is caused by peristalsis; an empty digestive tract is
  much noisier; after a few hours empty, the stomach secretes the hunger hormone ghrelin, which signals hunger to the
  brain and stimulates peristalsis.
- No real people, brands or logos are drawn.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask
from rig import bolto_anim, hop, SEAT
from people import person

OUT = "bolto_22_stomach_growl"
VOICE = [
 'Silent exam. Then... GRRROWL! Why does your stomach DO that?!',
 'Not a monster! Your gut muscles squeeze air and juice along. Like toothpaste. Squish!',
 "Plot twist: it rumbles when you're full too. Food just muffles it.",
 "When it's empty, a cleanup starts. How long after? Guess! Three, two, one...",
 'About two hours! Then a cleanup wave sweeps by every one to two hours.',
 'Nothing inside? It echoes! And a hunger hormone yells to your brain: FEED ME!',
 'The Greeks named it borborygmi. Even the word sounds like a growl!',
 'Be honest. Has your stomach ever growled in a silent room? Yes or no?',
 'Follow Bolto for more!',
]
CAP = [
 'Silent exam. Then... GRRROWL! Why does your stomach DO that?!',
 'Not a monster! Your gut muscles squeeze air and juice along. Like toothpaste. Squish!',
 "Plot twist: it rumbles when you're full too. Food just muffles it.",
 "When it's empty, a cleanup starts. How long after? Guess! 3, 2, 1...",
 'About 2 hours! Then a cleanup wave sweeps by every 1 to 2 hours.',
 'Nothing inside? It echoes! And a hunger hormone yells to your brain: FEED ME!',
 'The Greeks named it borborygmi. Even the word sounds like a growl!',
 'Be honest. Has your stomach ever growled in a silent room? Yes or no?',
 'Follow Bolto for more!',
]
KEY = {"silent", "exam.", "grrrowl!", "stomach", "do", "that?!", "monster!", "muscles", "squeeze", "air", "juice",
       "toothpaste.", "squish!", "twist:", "rumbles", "full", "too.", "muffles", "empty,", "cleanup", "guess!", "3,",
       "2,", "1...", "about", "2", "hours!", "wave", "1", "hours.", "nothing", "inside?", "echoes!", "hunger",
       "hormone", "brain:", "feed", "me!", "greeks", "borborygmi.", "word", "growl!", "honest.", "growled", "room?",
       "yes", "no?", "more!"}
STILLS = [3.2, 3.5, 3.6, 5.0, 2.5, 4.2, 3.6, 2.0, 1.0]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
GUT = (150, 46, 70); GUT2 = (176, 62, 88); GUT3 = (110, 30, 52); FOLD = (206, 92, 116); MUSC = (196, 78, 102)
LUMEN = (70, 18, 36); JUICE = (226, 170, 90); PINK_L = (255, 190, 220)
WALL = (232, 214, 176); WALL2 = (214, 194, 156); WOOD = (170, 110, 62); WOODD = (126, 78, 42)
FLOOR = 1250

# ---------------- helpers ----------------
def bubble(c, x, y, q, txt, sz=34, col=WHITE, fg=INK, tail=-1):
    if q <= 0: return
    wd = c.tw(txt, sz) / 2 + 36
    c.rect(x - wd * q, y - 50 * q, x + wd * q, y + 50 * q, fill=col, w=6, r=20)
    c.poly([(x - 20, y + 46 * q), (x + 14, y + 46 * q), (x + 40 * tail, y + 90 * q)], fill=col, w=0)
    if q > 0.8: c.text(txt, x, y, sz, fill=fg, sw=0)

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

def growl_waves(c, x, y, t, t0, n=3, amp=1.0, col=YEL):
    """Pixel sound arcs spreading right and left from (x, y) after t0 (amp shrinks them for a muffled growl)."""
    if t < t0: return
    for k in range(n):
        u = ((t - t0) * 1.6 + k / n) % 1
        r = (40 + 160 * u) * amp
        for sd in (-1, 1):
            c.arc(x + sd * 20, y, r, r * 0.9, (-40 if sd > 0 else 140), (40 if sd > 0 else 220), fill=col, w=8)

def food(c, kind, x, y, s=1.0):
    """Simple generic foods centred on (x, y)."""
    k = s
    if kind == "apple":
        c.ell(x, y, 46 * k, 42 * k, fill=(220, 54, 54), w=5)
        c.ell(x - 16 * k, y - 14 * k, 10 * k, 8 * k, fill=(255, 140, 140), w=0)
        c.rect(x - 4 * k, y - 62 * k, x + 4 * k, y - 38 * k, fill=WOODD, w=3)
        c.ell(x + 18 * k, y - 50 * k, 16 * k, 8 * k, fill=(90, 190, 80), w=3)
    elif kind == "bread":
        c.rect(x - 52 * k, y - 34 * k, x + 52 * k, y + 34 * k, fill=(230, 176, 96), w=5, r=int(18 * k))
        c.rect(x - 40 * k, y - 22 * k, x + 40 * k, y + 24 * k, fill=(250, 226, 170), w=0, r=int(10 * k))
    elif kind == "carrot":
        c.poly([(x - 56 * k, y - 16 * k), (x + 50 * k, y), (x - 56 * k, y + 16 * k)], fill=(240, 130, 40), w=5)
        c.rect(x - 76 * k, y - 12 * k, x - 56 * k, y + 12 * k, fill=(90, 190, 80), w=4)
    elif kind == "rice":
        c.poly([(x, y - 46 * k), (x + 50 * k, y + 34 * k), (x - 50 * k, y + 34 * k)], fill=(248, 248, 240), w=5)
        c.rect(x - 26 * k, y + 6 * k, x + 26 * k, y + 34 * k, fill=(40, 70, 50), w=4)
    elif kind == "crumb":
        c.rect(x - 12 * k, y - 10 * k, x + 12 * k, y + 10 * k, fill=(230, 176, 96), w=4)

def clock(c, x, y, r, hand_a, min_a=None, face=WHITE):
    """Round wall clock; hand_a (hour hand) and min_a in turns (0 = 12 o'clock)."""
    c.ell(x, y, r, r, fill=face, w=8)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        c.rect(x + math.sin(a) * r * 0.8 - 5, y - math.cos(a) * r * 0.8 - 5, x + math.sin(a) * r * 0.8 + 5,
               y - math.cos(a) * r * 0.8 + 5, fill=INK, w=0)
    a = hand_a * 2 * math.pi
    c.line([(x, y), (x + math.sin(a) * r * 0.45, y - math.cos(a) * r * 0.45)], fill=INK, w=12)
    if min_a is not None:
        a = min_a * 2 * math.pi
        c.line([(x, y), (x + math.sin(a) * r * 0.7, y - math.cos(a) * r * 0.7)], fill=RED, w=8)
    c.ell(x, y, 10, 10, fill=INK, w=0)

def desk(c, x, floor, w=300, top=130, panel=True):
    """School desk centred on x: top board at floor-top, a front panel and two legs standing on the floor."""
    c.rect(x - w / 2 + 16, floor - top + 20, x - w / 2 + 40, floor, fill=WOODD, w=5)
    c.rect(x + w / 2 - 40, floor - top + 20, x + w / 2 - 16, floor, fill=WOODD, w=5)
    if panel: c.rect(x - w / 2 + 30, floor - top + 20, x + w / 2 - 30, floor - 40, fill=WOOD, w=5)
    c.rect(x - w / 2, floor - top - 4, x + w / 2, floor - top + 22, fill=WOOD, w=6)

def chair_back(c, x, floor):
    """Back of a school chair, seen behind a sitting person (its seat top is at floor - SEAT)."""
    c.rect(x - 110, floor - 250, x + 110, floor - 160, fill=(80, 120, 170), w=6, r=8)
    for sx in (-96, 82): c.rect(x + sx, floor - 165, x + sx + 14, floor - SEAT, fill=(60, 64, 76), w=4)

def gut_bg(c, t):
    c.rect(-10, -10, W + 10, px.H + 10, fill=GUT, w=0)
    for r in range(10):
        y = 40 + r * 150
        pts = [(x, y + 20 * math.sin(x / 90 + r * 1.3 + t * 1.2)) for x in range(-40, W + 80, 40)]
        c.line(pts, fill=GUT2 if r % 2 else FOLD, w=12)

def gut_tube(c, t, top, bot, xs=None, depth=0.0, width=170):
    """Horizontal gut tube from top to bot; a muscle squeeze centred at x=xs narrows it by `depth` (0..1)."""
    mid = (top + bot) / 2; half = (bot - top) / 2
    def inner(x):
        g = math.exp(-((x - xs) / width) ** 2) if xs is not None else 0
        return half * (1 - 0.82 * depth * g)
    xsamp = list(range(-40, W + 80, 30))
    c.rect(-10, top - 90, W + 10, bot + 90, fill=MUSC, w=6)
    for k in range(0, W + 80, 60):                          # muscle stripes
        c.line([(k, top - 84), (k, top - 10)], fill=FOLD, w=6); c.line([(k, bot + 10), (k, bot + 84)], fill=FOLD, w=6)
    up = [(x, mid - inner(x)) for x in xsamp]; dn = [(x, mid + inner(x)) for x in reversed(xsamp)]
    c.poly(up + dn, fill=LUMEN, w=6)
    return inner, mid

def blob_guy(c, x, y, t, s=1.0, col=(120, 210, 90), mouth="o"):
    """Little hormone messenger blob with eyes (no real character)."""
    k = s; bob = 6 * math.sin(t * 6)
    c.ell(x, y + bob, 60 * k, 54 * k, fill=col, w=6)
    c.ell(x - 18 * k, y - 18 * k + bob, 12 * k, 8 * k, fill=(200, 250, 180), w=0)
    blink = (t % 2.7) < 0.12
    for sx in (-1, 1):
        ex = x + sx * 20 * k
        if blink: c.line([(ex - 8 * k, y - 8 * k + bob), (ex + 8 * k, y - 8 * k + bob)], fill=INK, w=5)
        else:
            c.rect(ex - 8 * k, y - 20 * k + bob, ex + 8 * k, y + bob, fill=WHITE, w=4)
            c.rect(ex - 3 * k, y - 14 * k + bob, ex + 5 * k, y - 2 * k + bob, fill=INK, w=0)
    if mouth == "o": c.ell(x, y + 22 * k + bob, 12 * k, 12 * k, fill=INK, w=0)
    else: c.arc(x, y + 12 * k + bob, 16 * k, 10 * k, 10, 170, fill=INK, w=5)

def megaphone(c, x, y, s=1.0):
    k = s
    c.poly([(x, y - 16 * k), (x + 80 * k, y - 46 * k), (x + 80 * k, y + 46 * k), (x, y + 16 * k)], fill=(250, 200, 60), w=6)
    c.rect(x - 24 * k, y - 18 * k, x + 4 * k, y + 18 * k, fill=(230, 80, 60), w=5)

def brain(c, x, y, s=1.0, t=0.0):
    k = s; j = 4 * math.sin(t * 20)
    c.ell(x + j, y, 110 * k, 78 * k, fill=(250, 170, 190), w=6)
    c.line([(x + j, y - 76 * k), (x + j, y + 76 * k)], fill=(214, 120, 150), w=6)
    for sx in (-1, 1):
        c.arc(x + j + sx * 50 * k, y - 20 * k, 30 * k, 18 * k, 180, 360, fill=(214, 120, 150), w=6)
        c.arc(x + j + sx * 50 * k, y + 26 * k, 30 * k, 18 * k, 0, 180, fill=(214, 120, 150), w=6)

def column(c, x, floor, h=520, w=90):
    """Greek marble column standing on the floor."""
    c.rect(x - w / 2 - 20, floor - 40, x + w / 2 + 20, floor, fill=(236, 232, 222), w=6)
    c.rect(x - w / 2, floor - h + 40, x + w / 2, floor - 40, fill=(244, 240, 230), w=6)
    for k in (-24, 0, 24): c.line([(x + k, floor - h + 50), (x + k, floor - 50)], fill=(206, 200, 188), w=5)
    c.rect(x - w / 2 - 24, floor - h, x + w / 2 + 24, floor - h + 40, fill=(236, 232, 222), w=6)

def fridge(c, x, floor, open_=0.0, t=0.0):
    """Upright kitchen fridge standing on the floor; the door swings open (foreshortened, upright)."""
    w, h = 300, 560; x0, x1, y0 = x - w / 2, x + w / 2, floor - h
    c.rect(x0, y0, x1, floor, fill=(220, 226, 232), w=7, r=10)
    if open_ > 0.05:
        c.rect(x0 + 18, y0 + 18, x1 - 18, floor - 18, fill=(255, 250, 220), w=5)       # lit empty inside
        for sy in (y0 + 200, y0 + 380): c.rect(x0 + 18, sy, x1 - 18, sy + 12, fill=(200, 206, 214), w=3)
        food(c, "crumb", x + 40, y0 + 186, 0.8)
        for k in range(3):                                                             # cold light rays
            c.line([(x0 + 40 + k * 90, y0 + 30), (x0 + 10 + k * 110, floor - 30)], fill=(255, 255, 240), w=6)
        c.text("EMPTY", x, y0 + 300, 34, fill=(150, 156, 166), sw=0)
        vis = max(16, w * math.cos(open_ * math.radians(80)))
        c.rect(x1, y0, x1 + vis, floor, fill=(206, 212, 220), w=6, r=8)                  # door, hinge on the right
        c.rect(x1 + vis - 22, y0 + 240, x1 + vis - 10, y0 + 340, fill=(150, 156, 166), w=3)
    else:
        c.line([(x0, y0 + 220), (x1, y0 + 220)], fill=INK, w=6)
        c.rect(x1 - 40, y0 + 80, x1 - 26, y0 + 180, fill=(150, 156, 166), w=3)
        c.rect(x1 - 40, y0 + 260, x1 - 26, y0 + 380, fill=(150, 156, 166), w=3)

def shock(c, x, y, t, t0):
    q = back((t - t0) / 0.2)
    if q <= 0: return
    c.text("!", x - 14, y - 10 * q, 54 * q, fill=YEL, sw=6); c.text("!", x + 16, y - 24 * q, 54 * q, fill=YEL, sw=6)

# ---------------- scenes ----------------
def classroom(c, t):
    """Day classroom: window with the sky, chalkboard, wall clock, floor (call on top of sky(kind='day'))."""
    c.rect(-10, -10, W + 10, 300, fill=WALL, w=0); c.rect(-10, 300, 60, FLOOR, fill=WALL, w=0)
    c.rect(330, 300, W + 10, FLOOR, fill=WALL, w=0); c.rect(60, 640, 330, FLOOR, fill=WALL, w=0)
    c.rect(60, 300, 330, 640, fill=None, ol=(250, 250, 246), w=14)
    c.line([(195, 300), (195, 640)], fill=(250, 250, 246), w=10)
    c.rect(-10, 900, W + 10, 916, fill=WALL2, w=0)
    c.rect(390, 330, 1030, 640, fill=(46, 84, 66), w=10)                                  # chalkboard
    c.rect(380, 640, 1040, 662, fill=WOOD, w=5)
    c.text("EXAM", 610, 420, 56, fill=(240, 240, 230), sw=0)
    c.text("SILENCE!", 710, 540, 40, fill=(240, 240, 230), sw=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(150, 110, 80), w=6)
    for k in range(7): c.line([(k * 170, FLOOR), (k * 170 - 90, px.H)], fill=(130, 94, 66), w=5)

def s1(t, dur):  # hook: silent exam, Bolto writing, GRRROWL, classmates turn and stare, zoom on red-faced Bolto
    c = sky(t, kind="day"); classroom(c, t)
    t_gr = 0.22 * dur; t_stare = 0.42 * dur
    # classmates in the back row (behind their desks)
    for (x, sh, hr, fl) in ((150, (90, 160, 220), (60, 40, 30), False), (930, (230, 120, 80), (30, 24, 20), True)):
        look = t > t_stare
        person(c, x, FLOOR - 60, t, s=0.85, shirt=sh, hair=hr, flip=fl if look else not fl,
               arms="point" if (look and x < 540) else (((20, 120), (8, 0)) if not look else "down"),
               mouth="o" if look else "line", talk=False)
        desk(c, x, FLOOR - 10, w=260, top=120)
        if look: shock(c, x, FLOOR - 300, t, t_stare)
    bx = 540
    chair_back(c, bx, FLOOR)
    if t < t_gr: arms = ((30, 110), (30, 120 + 20 * math.sin(t * 18))); mouth = "smile"   # scribbling
    elif t < t_stare: arms = "cover"; mouth = "o"
    else: arms = "shrug" if (t % 1.4) < 0.7 else ((25, 135), (25, 135)); mouth = "o"
    jolt = 18 if t_gr < t < t_gr + 0.15 else 0
    bolto_anim(c, bx, FLOOR - jolt, t, sit=True, arms=arms, talk=True if t > t_gr else 0.0, mouth=mouth,
               look=0 if t < t_gr else (-1 if (t % 1.2) < 0.6 else 1))
    desk(c, bx, FLOOR, w=320, top=100, panel=False)
    c.rect(bx - 70, FLOOR - 122, bx + 60, FLOOR - 104, fill=WHITE, w=4)                  # exam paper
    if t < t_gr: c.rect(bx + 40 + 10 * math.sin(t * 18), FLOOR - 162, bx + 50 + 10 * math.sin(t * 18), FLOOR - 112, fill=YEL, w=3)
    if t > t_gr:
        growl_waves(c, bx, FLOOR - 120, t, t_gr, n=3, amp=1.6)
        q = back((t - t_gr) / 0.25)
        c.text("GRRROWL!", 540, 800 - 20 * q, 90 * q, fill=YEL, sw=10)
    if t > t_stare:                                                         # blush
        for sx in (-1, 1): c.rect(bx + sx * 46 - 14, FLOOR - 160, bx + sx * 46 + 14, FLOOR - 150, fill=(240, 120, 130), w=0)
    title(c, t, "STOMACH GROWL?", y=200)
    c.shake(t, t_gr, dur=0.45, amp=18)
    z = 1.0 + 0.35 * ease((t - t_stare) / 0.3) * (1 - ease((t - dur + 0.6) / 0.5)) if t > t_stare else 1.0
    c.shake(t, t_stare, dur=0.2, amp=8, zoom=z, fx=bx, fy=FLOOR - 180)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # inside: a muscle squeeze travels along the gut tube pushing air bubbles + juice; GRR pops; SQUISH
    c = C(px.SKY); gut_bg(c, t)
    top, bot = 560, 960
    per = 2.2
    xs = -200 + ((t % per) / per) * 1500
    inner, mid = gut_tube(c, t, top, bot, xs=xs, depth=0.95)
    # juice river along the bottom
    jpts = [(x, mid + inner(x) - 60 + 8 * math.sin(x / 50 + t * 6)) for x in range(-40, W + 80, 30)]
    c.poly(jpts + [(x, mid + inner(x)) for x in range(W + 50, -41, -30)], fill=JUICE, w=0)
    # air bubbles get pushed ahead of the squeeze
    for k in range(6):
        base = 100 + k * 170
        bxp = base if base > xs + 160 else xs + 160 + (k % 2) * 40
        if bxp < W + 60:
            r = 34 + 8 * (k % 3)
            c.ell(bxp, mid - 40 + 30 * math.sin(k + t * 3), r, r, fill=(250, 220, 230), w=5)
            c.ell(bxp - r * 0.3, mid - 40 - r * 0.4 + 30 * math.sin(k + t * 3), r * 0.25, r * 0.2, fill=WHITE, w=0)
    # GRR pops at the squeeze
    if 60 < xs < 1020:
        c.text("GRR", xs, top - 130, 44, fill=YEL, sw=8)
    t_sq = 0.62 * dur
    if t > 0.25 * dur: pill(c, 540, 330, t - 0.25 * dur, "NOT A MONSTER", WHITE, INK, 30)
    if t > t_sq: stamp(c, t - t_sq, "SQUISH!", y=1100 - 0, col=YEL, fg=INK, sz=56)
    bx = 860
    arms = "talk" if t < 0.25 * dur else ("point_l" if t < t_sq else "pump")
    bolto_anim(c, bx, 1380, t, arms=arms, talk=True, look=-1, mouth="smile" if t < t_sq else "grin")
    c.rect(680, 1380, 1100, 1440, fill=FOLD, w=6, r=16)                                  # fold he stands on
    title(c, t, "INSIDE YOU", y=200, col=(255, 120, 180), fg=WHITE)
    c.shake(t, t_sq, dur=0.3, amp=12, zoom=1.0 + 0.15 * ease((t - t_sq) / 0.2) if t > t_sq else 1.0, fx=540, fy=760)
    caption(c, CAP[1], dur, t, y=1520); return c.out()

def stomach_bag(c, cx, cy, rx, ry):
    c.ell(cx, cy, rx + 40, ry + 40, fill=MUSC, w=7)
    c.ell(cx, cy, rx, ry, fill=LUMEN, w=6)

def s3(t, dur):  # full stomach: food rains in and piles up; the growl waves shrink to a muffled "mmf"
    c = C(px.SKY); gut_bg(c, t)
    cx, cy, rx, ry = 600, 900, 400, 420
    stomach_bag(c, cx, cy, rx, ry)
    t_twist = 0.12 * dur
    items = ["bread", "apple", "rice", "carrot", "bread", "apple", "rice", "bread", "carrot", "apple"]
    slots = [(470, 1220), (600, 1230), (730, 1220), (530, 1130), (670, 1140), (800, 1150), (410, 1140),
             (600, 1050), (470, 1050), (730, 1060)]
    n_in = 0
    for k, (kind, (fx, fy)) in enumerate(zip(items, slots)):
        t0 = 0.25 * dur + k * 0.22
        if t < t0: continue
        n_in += 1
        u = min(1, (t - t0) / 0.35)
        y = lerp(300, fy, u * u)
        if u >= 1: y = fy - 20 * max(0, math.sin(min(1, (t - t0 - 0.35) / 0.2) * math.pi)) * (1 - min(1, (t - t0 - 0.35) / 0.2))
        food(c, kind, fx, y, 1.35)
    full = min(1, n_in / len(items))
    amp = 1.4 - 1.1 * full
    sx_, sy_ = 960, 900                                       # the growl comes from the stomach wall on the right
    growl_waves(c, sx_, sy_, t, 0.0, n=3, amp=amp, col=YEL if full < 0.8 else (200, 170, 120))
    if full < 0.8: c.text("GRRR", sx_ - 10, sy_ - 260 * amp, int(36 + 30 * (1 - full)), fill=YEL, sw=8)
    else: c.text("mmf..", sx_ - 30, sy_ - 120, 32, fill=(230, 210, 170), sw=6)
    if t > t_twist: stamp(c, t - t_twist, "PLOT TWIST!", y=330, col=RED, fg=WHITE, sz=48)
    if full >= 1: pill(c, 540, 470, t - (0.25 * dur + 10 * 0.22 + 0.2), "FULL = MUFFLED", GRN, WHITE, 32)
    bx = 210
    arms = "talk" if t < 0.25 * dur else ("point" if full < 1 else ("shrug" if (t % 1.6) < 0.8 else "hips"))
    bolto_anim(c, bx, 1440, t, arms=arms, talk=True, look=1, mouth="smile" if full < 1 else "o")
    c.rect(40, 1440, 380, 1500, fill=FOLD, w=6, r=16)
    c.shake(t, t_twist, dur=0.3, amp=14)
    c.shake(t, 0.25 * dur + 10 * 0.22 + 0.35, dur=0.25, amp=8)
    caption(c, CAP[2], dur, t, y=1600); return c.out()

def kitchen(c, t):
    c.rect(-10, -10, W + 10, 320, fill=(110, 120, 150), w=0); c.rect(-10, 320, 640, FLOOR, fill=(110, 120, 150), w=0)
    c.rect(960, 320, W + 10, FLOOR, fill=(110, 120, 150), w=0); c.rect(640, 640, 960, FLOOR, fill=(110, 120, 150), w=0)
    c.rect(640, 320, 960, 640, fill=None, ol=(200, 206, 220), w=14)                        # night window
    c.line([(800, 320), (800, 640)], fill=(200, 206, 220), w=10)
    for k in range(10): c.rect(-10 + k * 120, 980, 110 + k * 120, 1100, fill=(130, 140, 170), w=4)   # tiles
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(84, 80, 100), w=6)
    for k in range(7): c.line([(k * 170, FLOOR), (k * 170 - 90, px.H)], fill=(70, 66, 86), w=5)

def s4(t, dur):  # guess: night kitchen, empty fridge swings open (one crumb), clock spins, 3-2-1, Bolto bites nails
    c = sky(t, kind="night"); kitchen(c, t)
    t3, t2, t1 = 0.60 * dur, 0.72 * dur, 0.84 * dur
    fx = 760
    fridge(c, fx, FLOOR, open_=0.75 * ease((t - 0.08 * dur) / 0.4), t=t)
    clock(c, 330, 440, 110, t * 0.8, t * 6)
    if t > 0.25 * dur: pill(c, 540, 650, t - 0.25 * dur, "HOW LONG EMPTY?", BLUE, WHITE, 34)
    if t > t3:
        n = "3" if t < t2 else ("2" if t < t1 else "1")
        tk = t3 if n == "3" else (t2 if n == "2" else t1)
        q = max(0.1, back((t - tk) / 0.2))
        c.rect(540 - 100 * q, 840 - 90 * q, 540 + 100 * q, 840 + 90 * q, fill=RED, w=8, r=40 * q)
        if q > 0.7: c.text(n, 540, 846, 96, fill=WHITE, sw=0)
    nail = (t * 4) % 1 < 0.5
    arms = "point" if t < 0.4 * dur else ((25, 135), (25, 150 if nail else 120))
    bolto_anim(c, 330, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t3 else "smile")
    if t > 0.4 * dur:
        for k in range(2):
            u = (t * 1.5 + k * 0.5) % 1
            c.ell(250 - 30 * u, FLOOR - 300 + 120 * u, 9, 14, fill=(150, 210, 255), w=3)
    growl_waves(c, 330, FLOOR - 110, t, 0.2 * dur, n=2, amp=0.7)
    title(c, t, "GUESS FIRST!", y=200)
    for tk in (t3, t2, t1): c.shake(t, tk, dur=0.15, amp=8)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # reveal: 2 HOURS! stamp, then a cleanup wave sweeps crumbs through the gut while Bolto races it
    c = C(px.SKY); gut_bg(c, t)
    top, bot = 640, 1000
    t_go = 0.18 * dur; t_end = 0.80 * dur
    u = min(1, max(0, (t - t_go) / (t_end - t_go)))
    xs = lerp(-160, 1240, u)
    inner, mid = gut_tube(c, t, top, bot, xs=xs, depth=0.9 if t > t_go else 0.0, width=150)
    rnd = random.Random(3)
    for k in range(12):                                       # crumbs: pushed ahead of the squeeze
        base = rnd.uniform(80, 1000); yy = mid + rnd.uniform(40, 140)
        bxp = base if base > xs + 140 else xs + 140 + (k % 4) * 26
        if bxp < W + 40: food(c, "crumb", bxp, yy - (abs(math.sin(t * 9 + k)) * 30 if base <= xs + 140 else 0), 1.0)
    # Bolto runs alongside on the fold below the tube, keeping pace with the wave
    LED = 1360
    c.rect(-10, LED, W + 10, LED + 60, fill=FOLD, w=6)
    bx = lerp(120, 900, ease(u)) if t < t_end else 900
    if t_go < t < t_end:
        dist = (bx - 120)
        bolto_anim(c, bx, LED, t, walk=dist / 140, run=True, arms="down", talk=True, look=1, mouth="grin")
    else:
        hp, sq, st = hop(t, t_end + 0.1, air=0.4, h=130)
        arms = "pump" if t < t_go else ("up" if st == "air" else "hips")
        bolto_anim(c, bx, LED - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1, mouth="grin")
    if t_go < t < t_end: c.text("WHOOSH", xs, top - 140, 40, fill=WHITE, sw=8)
    stamp(c, t, "2 HOURS!", y=330, col=YEL, fg=INK, sz=72)
    if t > 0.45 * dur: pill(c, 540, 480, t - 0.45 * dur, "EVERY 1-2 HRS", GRN, WHITE, 34)
    c.shake(t, 0.0, dur=0.3, amp=16, zoom=1.0 + 0.15 * (1 - ease(t / 0.8)), fx=540, fy=500)
    c.shake(t, t_end + 0.1 + 0.14 + 0.4, dur=0.2, amp=10)
    caption(c, CAP[4], dur, t, y=1520); return c.out()

def s6(t, dur):  # empty stomach cave: HELLO echoes, growl echoes, hormone blob with megaphone yells FEED ME up to the brain
    c = C(px.SKY); gut_bg(c, t)
    stomach_bag(c, 540, 1000, 480, 360)
    t_gr = 0.22 * dur; t_horm = 0.50 * dur
    bx = 280; FL = 1290
    c.rect(-10, FL, 520, FL + 70, fill=FOLD, w=6, r=16)
    for k in range(3):                                        # echo: the growl repeats, smaller and fainter
        tk = t_gr + k * 0.35
        if t > tk:
            q = back((t - tk) / 0.2); s_ = [64, 44, 30][k]
            c.text(["GRRR!", "grrr..", "grr.."][k], 560 + k * 140, 840 + k * 90, int(s_ * q), fill=[YEL, (240, 200, 120), (200, 160, 120)][k], sw=6)
    if t < t_gr + 0.2: bubble(c, bx + 40, 860, back((t - 0.05 * dur) / 0.25), "HELLO?", 34, WHITE, INK, tail=-1)
    # hormone blob with megaphone, shouting up a pipe to the brain
    if t > t_horm:
        q = back((t - t_horm) / 0.3)
        hx, hy = 800, 1180
        blob_guy(c, hx, hy - 20 * (1 - q), t, s=max(0.1, q), mouth="o")
        megaphone(c, hx + 40, hy - 70, 0.9 * max(0.1, q))
        if q > 0.8:
            c.line([(hx + 110, hy - 110), (hx + 110, 420)], fill=(250, 220, 120), w=10)
            for k in range(4):
                v = ((t - t_horm) * 2 + k / 4) % 1
                c.rect(hx + 100, 1050 - v * 600, hx + 120, 1070 - v * 600, fill=YEL, w=3)
            brain(c, hx + 40, 330, 0.9, t)
            bubble(c, 420, 400, back((t - t_horm - 0.4) / 0.25), "FEED ME!", 50, YEL, INK, tail=1)
            pill(c, 540, 560, t - t_horm - 0.3, "HUNGER HORMONE", GRN, WHITE, 28)
    if t < t_gr: arms = ((60, 120), (60, 120))
    elif t < t_horm: arms = "cover"
    else: arms = "point" if (t % 1.6) < 0.9 else "flail"
    bolto_anim(c, bx, FL, t, arms=arms, talk=True, look=1, mouth="o")
    c.shake(t, t_gr, dur=0.4, amp=14)
    z = 1.0 + 0.15 * ease((t - t_horm - 0.4) / 0.25) * (1 - ease((t - t_horm - 1.4) / 0.4)) if t > t_horm + 0.4 else 1.0
    c.shake(t, t_horm + 0.4, dur=0.25, amp=10, zoom=z, fx=600, fy=700)
    caption(c, CAP[5], dur, t, y=1560); return c.out()

def s7(t, dur):  # ancient Greece: a scholar unrolls a scroll "BORBORYGMI", Bolto's belly growls the word back, he laughs
    c = sky(t, kind="day")
    FLR = 1250
    c.rect(-10, FLR, W + 10, px.H + 10, fill=(214, 196, 160), w=6)
    for k in range(8): c.line([(k * 150, FLR), (k * 150 - 70, px.H)], fill=(190, 172, 136), w=5)
    c.rect(-10, FLR - 30, W + 10, FLR, fill=(236, 232, 222), w=6)                         # temple step
    for x in (100, 980): column(c, x, FLR - 30, h=760)
    c.poly([(-20, FLR - 790), (540, FLR - 1000), (1100, FLR - 790)], fill=(240, 236, 226), w=6)   # pediment
    t_scroll = 0.15 * dur; t_say = 0.45 * dur; t_lol = 0.68 * dur
    # scholar in a white robe (generic), unrolling a scroll
    gx = 760
    person(c, gx, FLR - 30, t, s=1.15, shirt=(246, 244, 236), pants=(246, 244, 236), hair=(90, 80, 70), flip=True,
           arms=((70, 30), (70, 30)) if t > t_scroll else "talk", talk=t > t_scroll and t < t_say, mouth="o" if t > t_lol else "line",
           shoes=(150, 100, 60))
    if t > t_scroll:
        q = ease((t - t_scroll) / 0.5)
        sw_ = 300 * q
        c.rect(gx - 50 - sw_, 985, gx - 50 + sw_, 1095, fill=(246, 230, 190), w=6)
        c.rect(gx - 70 - sw_, 969, gx - 40 - sw_, 1111, fill=(200, 160, 110), w=5, r=8)
        c.rect(gx - 60 + sw_, 969, gx - 30 + sw_, 1111, fill=(200, 160, 110), w=5, r=8)
        if q > 0.95: c.text("BORBORYGMI", gx - 50, 1041, 42, fill=(110, 60, 30), sw=0)
    if t > t_say:
        growl_waves(c, 280, FLR - 150, t, t_say, n=2, amp=1.0)
        bubble(c, 420, 660, back((t - t_say) / 0.25), "BOR-BO-RYG-MI", 30, YEL, INK, tail=-1)
    if t > t_lol: pill(c, 540, 430, t - t_lol, "IT SOUNDS LIKE IT!", GRN, WHITE, 30)
    hp, sq, st = hop(t, t_lol + 0.1, air=0.4, h=110)
    arms = "talk" if t < t_scroll else ("point" if t < t_say else ("up" if st == "air" else ("pump" if t > t_lol else ((20, 140), (20, 140)))))
    bolto_anim(c, 280, FLR - 30 - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="grin" if t > t_lol else "smile")
    title(c, t, "ANCIENT GREECE", y=200, col=BLUE, fg=WHITE)
    c.shake(t, t_say, dur=0.3, amp=12)
    c.shake(t, t_lol + 0.1 + 0.14 + 0.4, dur=0.2, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def bench(c, x, floor, w=420):
    """Park bench whose seat top is at floor - SEAT (a sitting Bolto lines up)."""
    st = floor - SEAT
    c.rect(x - w / 2 + 20, st, x - w / 2 + 44, floor, fill=(60, 60, 70), w=4)
    c.rect(x + w / 2 - 44, st, x + w / 2 - 20, floor, fill=(60, 60, 70), w=4)
    c.rect(x - w / 2, st - 4, x + w / 2, st + 20, fill=WOOD, w=6)

def bench_back(c, x, floor, w=420):
    st = floor - SEAT
    c.rect(x - w / 2 + 30, st - 170, x - w / 2 + 50, st, fill=(60, 60, 70), w=4)
    c.rect(x + w / 2 - 50, st - 170, x + w / 2 - 30, st, fill=(60, 60, 70), w=4)
    for yy in (st - 170, st - 110): c.rect(x - w / 2, yy, x + w / 2, yy + 34, fill=WOOD, w=6)

def s8(t, dur):  # question: sunset park, Bolto on a bench, belly rumbles; YES / NO card
    c = sky(t)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(84, 120, 70), w=6)
    for k in range(9): c.rect(k * 130 + 20, FLOOR + 30 + (k % 3) * 40, k * 130 + 32, FLOOR + 54 + (k % 3) * 40, fill=(110, 150, 90), w=0)
    for x in (120, 960):                                      # trees
        c.rect(x - 24, FLOOR - 300, x + 24, FLOOR, fill=WOODD, w=5)
        c.ell(x, FLOOR - 380, 130, 120, fill=(70, 110, 70), w=6)
    bx = 540
    bench_back(c, bx, FLOOR)
    gr = (t % 2.0) < 0.6
    arms = ((25, 135), (25, 135)) if gr else ("shrug" if (t % 4) < 2 else "talk")
    bolto_anim(c, bx, FLOOR, t, sit=True, arms=arms, talk=True, look=0, mouth="o" if gr else "grin")
    bench(c, bx, FLOOR)
    if gr: growl_waves(c, bx, FLOOR - 120, t, 0, n=2, amp=0.9)
    comment_ask(c, t - 0.3, "YES", "NO", "EVER IN SILENCE?", y=560)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # outro: BOLTO logo, big Bolto hops, foods orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    kinds = ["apple", "bread", "carrot"]
    fs = [(540 + 380 * math.sin(ang + k * 2.094), 820 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * 2.094), kinds[k]) for k in range(3)]
    for x, y, d, kd in fs:
        if d < 0: food(c, kd, x, y, 1.1)
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d, kd in fs:
        if d >= 0: food(c, kd, x, y, 1.1)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[8], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]

def growl(L, dur=0.9):
    """Low wobbly belly growl: rumble noise plus a falling square-ish tone."""
    import numpy as np
    r = L.rumble(dur) * 0.8
    g = L.tone(110, 70, dur, dur * 0.6) * 0.7
    n = min(len(r), len(g))
    wob = 0.6 + 0.4 * np.sin(np.arange(n) / L.SR * 2 * np.pi * 9)
    return (r[:n] + g[:n]) * wob

def sfx(put, S, durs, L):
    d = durs
    # s1: pencil scratches, a huge growl, desk jolt, gasps (squeaks), zoom ding
    t_gr = 0.22 * d[0]; t_st = 0.42 * d[0]
    for k in range(int(t_gr / 0.12)): put(L.sq(2400, 0.02, 0.05), S[0] + 0.05 + k * 0.12, 0.25)
    put(growl(L, 1.2), S[0] + t_gr, 1.0); put(L.thump(), S[0] + t_gr, 0.8); put(L.boom(), S[0] + t_gr, 0.4)
    put(L.squeak(), S[0] + t_st, 0.9); put(L.squeak(), S[0] + t_st + 0.1, 0.8)
    put(L.ding(1760), S[0] + t_st + 0.1, 0.4)
    # s2: gurgles, a squish + growl on every squeeze pass, SQUISH stamp
    for k in range(int(d[1] / 0.35)): put(L.bubble(), S[1] + 0.1 + k * 0.35, 0.4)
    k = 0
    while k * 2.2 + 0.3 < d[1]: put(growl(L, 0.6) * 0.6, S[1] + k * 2.2 + 0.4, 0.6); put(L.splash(), S[1] + k * 2.2 + 0.6, 0.4); k += 1
    put(L.splash(), S[1] + 0.62 * d[1], 0.8); put(L.pop(), S[1] + 0.62 * d[1], 0.7)
    put(L.pop(), S[1] + 0.25 * d[1], 0.5)
    # s3: twist slam, food thuds as it lands, growl getting quieter
    put(L.thump(), S[2] + 0.12 * d[2], 1.0); put(L.crack(), S[2] + 0.12 * d[2], 0.4)
    for k in range(10): put(L.thump() * 0.6, S[2] + 0.25 * d[2] + k * 0.22 + 0.35, 0.6); put(L.pop(), S[2] + 0.25 * d[2] + k * 0.22 + 0.35, 0.25)
    put(growl(L, 0.9), S[2] + 0.05, 0.6); put(growl(L, 0.9), S[2] + 0.25 * d[2] + 1.2, 0.25)
    put(L.coin(), S[2] + 0.25 * d[2] + 2.4, 0.5)
    # s4: fridge creak, empty hum, clock ticks, small growl, countdown beeps
    put(L.squeak(), S[3] + 0.08 * d[3], 0.9); put(L.squeak(), S[3] + 0.08 * d[3] + 0.15, 0.7)
    put(L.tone(120, 120, 1.5, 1.0) * 0.15, S[3] + 0.2 * d[3], 0.5)
    for k in range(int(d[3] * 0.6 / 0.3)): put(L.sq(1500, 0.03, 0.1), S[3] + 0.3 + k * 0.3, 0.3)
    put(growl(L, 0.8) * 0.6, S[3] + 0.2 * d[3], 0.6)
    for f in (0.60, 0.72, 0.84): put(L.sq(660, 0.12, 0.25, 0.08), S[3] + f * d[3], 0.7)
    # s5: reveal fanfare, wave whoosh + gush, running steps, landing
    put(L.boom(), S[4], 0.6); put(L.seq([659, 784, 988, 1319, 1568], 0.07, 0.18), S[4] + 0.05, 0.6)
    t_go = 0.18 * d[4]; t_end = 0.80 * d[4]
    put(L.whoosh(0.6), S[4] + t_go, 0.7); put(L.gush(t_end - t_go) * 0.4, S[4] + t_go, 0.5)
    k = 0
    while t_go + k * 0.18 < t_end: put(L.thump() * 0.4, S[4] + t_go + k * 0.18, 0.4); k += 1
    put(L.chime(), S[4] + 0.45 * d[4], 0.5)
    put(L.jump(), S[4] + t_end + 0.1, 0.6); put(L.thump(), S[4] + t_end + 0.64, 0.7)
    # s6: hello echo (blips fading), growl echo, megaphone shout, brain ding
    for k in range(3): put(L.sq(700, 0.1, 0.2 * (0.6 ** k)), S[5] + 0.05 * d[5] + 0.3 + k * 0.3, 0.6)
    for k in range(3): put(growl(L, 0.6) * (0.6 ** k), S[5] + 0.22 * d[5] + k * 0.35, 0.9)
    put(L.pop(), S[5] + 0.50 * d[5], 0.8); put(L.sq(300, 0.5, 0.25, 0.3), S[5] + 0.50 * d[5] + 0.4, 0.6)
    put(L.powerup(), S[5] + 0.50 * d[5] + 0.6, 0.4); put(L.ding(1320), S[5] + 0.50 * d[5] + 1.0, 0.5)
    # s7: scroll unroll, growl that says the word, laugh hop
    put(L.whoosh(0.4), S[6] + 0.15 * d[6], 0.6); put(L.chime(), S[6] + 0.15 * d[6] + 0.5, 0.4)
    for k in range(4): put(growl(L, 0.3) * 0.7, S[6] + 0.45 * d[6] + k * 0.32, 0.7)
    put(L.coin(), S[6] + 0.68 * d[6], 0.5); put(L.jump(), S[6] + 0.68 * d[6] + 0.1, 0.6)
    put(L.thump(), S[6] + 0.68 * d[6] + 0.64, 0.7)
    # s8: card pop, recurring belly rumbles
    put(L.pop(), S[7] + 0.3, 0.9); put(L.chime(), S[7] + 0.4, 0.5)
    k = 0
    while k * 2.0 + 0.6 < d[7]: put(growl(L, 0.5) * 0.5, S[7] + k * 2.0, 0.5); k += 1
    # s9: outro landing
    put(L.jump(), S[8] + 0.55, 0.6); put(L.thump(), S[8] + 1.09, 0.6)
