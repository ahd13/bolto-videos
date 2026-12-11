"""Episode 25: WHAT IF - What if you fell into a black hole?
(Bolto walks off a space rock and a grinning black hole slurps him in, BAD IDEA -> small black hole: feet pulled way
 harder than the head, he stretches into a noodle -> scientists really call it SPAGHETTIFICATION, a giant fork twirls
 him in a pasta bowl -> giant black hole: he drifts over the edge and feels... nothing, the noodle part comes later ->
 a friend with a telescope watches: what do they see? guess, 3-2-1 -> FROZEN: he slows down, the clock stops, he never
 quite falls in -> relax on a rooftop at sunset: the closest known one is 1,560 light-years away -> small or big?
 -> outro)
Facts (checked 2026-12-11):
- Spaghettification: near a black hole gravity pulls much harder on the end of an object that is closer, stretching
  it "like noodles"; astrophysicists really call it spaghettification (NASA, "New NASA Black Hole Visualization Takes
  Viewers Beyond the Brink", 2024; NASA Science, "What happens when something gets too close to a black hole?").
- For a stellar (small) black hole the tidal forces spaghettify an astronaut BEFORE the event horizon; for a
  supermassive one an astronaut may cross the event horizon without noticing any squashing or pulling, and is
  stretched later, closer to the centre (Wikipedia "Spaghettification"; NASA visualization: stellar-mass black holes
  have "smaller event horizons and stronger tidal forces"; the camera falling into a 4.3-million-Sun black hole is
  destroyed by spaghettification 12.8 s after crossing the horizon).
- A far-away watcher sees the falling object "slow and then seem to freeze just shy of" the horizon; it "would never
  quite get there" (NASA visualization page; NASA Science: it "will appear completely frozen").
- Closest known black hole: Gaia BH1, about 1,560 light-years away, ~10 Suns (Space.com; Keck Observatory, 2022).
- No real brands, logos or people are drawn.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask
from rig import bolto_anim, hop, SEAT
from people import person
from props import black_hole

OUT = "bolto_25_black_hole"
VOICE = [
 "Oops. Bolto just walked into a black hole. Bad idea.",
 "Small black hole? It pulls your feet way harder than your head. Noodle time!",
 "Scientists really call it spaghettification. Yes. Like pasta.",
 "A giant one? You cross the edge and feel... nothing. The noodle part comes later!",
 "Your friend watches from far away. What do they see? Guess! Three, two, one...",
 "You freeze! To them, you slow down, and never quite fall in. Forever.",
 "Relax. The closest known one is one thousand five hundred sixty light-years away.",
 "Be honest. You have to jump into one. Small or big?",
 "Follow Bolto for more!",
]
CAP = [
 "Oops. Bolto just walked into a black hole. Bad idea.",
 "Small black hole? It pulls your feet way harder than your head. Noodle time!",
 "Scientists really call it spaghettification. Yes. Like pasta.",
 "A giant one? You cross the edge and feel... nothing. The noodle part comes later!",
 "Your friend watches from far away. What do they see? Guess! 3, 2, 1...",
 "You freeze! To them, you slow down, and never quite fall in. Forever.",
 "Relax. The closest known one is 1,560 light-years away.",
 "Be honest. You have to jump into one. Small or big?",
 "Follow Bolto for more!",
]
KEY = {"oops.", "black", "hole.", "bad", "idea.", "small", "feet", "harder", "head.", "stretch", "noodle", "time!",
       "really", "spaghettification.", "pasta.", "giant", "one?", "edge", "nothing.", "later!", "friend",
       "see?", "guess!", "3,", "2,", "1...", "freeze!", "slow", "never", "forever.", "relax.", "closest",
       "1,560", "light-years", "honest.", "jump", "big?", "more!"}
STILLS = [0.6, 1.2, 1.0, 1.0, 1.5, 0.8, 0.8, 0.5, 0.3]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
ROCK = (120, 116, 132); ROCK_D = (88, 84, 100); ROCK_L = (156, 152, 168)
PASTA = (250, 214, 110); PASTA_D = (214, 170, 70); SAUCE = (200, 50, 40)
CORE = (22, 10, 34)
FLOOR = 1250

# ---------------- helpers ----------------
def space(t):
    """Deep-space sky (the skies.py 'space' kind without its planet, so labels have room)."""
    import skies
    c = C(skies._grad(px, "space"))
    rnd = random.Random(11)
    for i in range(120):
        x = rnd.uniform(10, W - 10); y = rnd.uniform(10, px.H * 0.9); ph = rnd.uniform(0, 6)
        if math.sin(t * 3 + ph) > -0.4: c.rect(x, y, x + 6, y + 6, fill=(255, 245, 225), w=0)
    return c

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

def bubble(c, x, y, q, txt, sz=34, col=WHITE, fg=INK, tail=-1):
    if q <= 0: return
    wd = c.tw(txt, sz) / 2 + 36
    c.rect(x - wd * q, y - 50 * q, x + wd * q, y + 50 * q, fill=col, w=6, r=20)
    c.poly([(x - 20, y + 46 * q), (x + 14, y + 46 * q), (x + 40 * tail, y + 90 * q)], fill=col, w=0)
    if q > 0.8: c.text(txt, x, y, sz, fill=fg, sw=0)

def space_rock(c, x0, x1, top):
    """Grey space-rock ledge from x0 to x1 with its walking surface at `top`, craters on the face."""
    c.rect(x0, top, x1, px.H + 10, fill=ROCK, w=6)
    c.rect(x0, top, x1, top + 16, fill=ROCK_L, w=0)
    rnd = random.Random(7)
    for k in range(7):
        cx = rnd.uniform(x0 + 50, x1 - 50); cy = rnd.uniform(top + 70, top + 520)
        r = rnd.uniform(18, 40)
        c.ell(cx, cy, r, r * 0.6, fill=ROCK_D, w=4)

def countdown(c, t, x, y, t3, t2, t1):
    if t < t3: return
    n = "3" if t < t2 else ("2" if t < t1 else "1")
    tk = t3 if n == "3" else (t2 if n == "2" else t1)
    q = max(0.1, back((t - tk) / 0.2))
    c.rect(x - 100 * q, y - 90 * q, x + 100 * q, y + 90 * q, fill=RED, w=8, r=40 * q)
    if q > 0.7: c.text(n, x, y + 6, 96, fill=WHITE, sw=0)

def noodle(c, x, feet, t, k, **kw):
    """Bolto stretched by tides: k = 0 (normal) .. 1 (full noodle). He wobbles like a wet noodle."""
    sx, sy = 1 - 0.62 * k, 1 + 1.5 * k
    wob = 10 * k * math.sin(t * 9)
    bolto_anim(c, x + wob, feet, t, squash=(sx, sy), **kw)

def clock(c, x, y, ang, r=70):
    c.ell(x, y, r, r, fill=WHITE, w=8)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        c.rect(x + (r - 16) * math.sin(a) - 4, y - (r - 16) * math.cos(a) - 4, x + (r - 16) * math.sin(a) + 4,
               y - (r - 16) * math.cos(a) + 4, fill=INK, w=0)
    c.line([(x, y), (x + r * 0.7 * math.sin(ang), y - r * 0.7 * math.cos(ang))], fill=RED, w=8)
    c.line([(x, y), (x + r * 0.45 * math.sin(ang / 12), y - r * 0.45 * math.cos(ang / 12))], fill=INK, w=10)
    c.rect(x - 16, y - r - 30, x + 16, y - r, fill=YEL, w=5)

def telescope(c, x, floor, ang=-35):
    """Tripod telescope standing on `floor`; the tube points up-right at `ang` degrees."""
    top = floor - 230
    for dx in (-70, 0, 70): c.line([(x, top), (x + dx, floor)], fill=(70, 70, 84), w=10)
    a = math.radians(ang)
    ex, ey = x + 170 * math.cos(a), top + 170 * math.sin(a)
    bx, by = x - 60 * math.cos(a), top - 60 * math.sin(a)
    c.line([(bx, by), (ex, ey)], fill=INK, w=44)
    c.line([(bx, by), (ex, ey)], fill=(230, 230, 240), w=32)
    c.line([(ex - 30 * math.cos(a), ey - 30 * math.sin(a)), (ex, ey)], fill=BLUE, w=40)
    c.ell(x, top, 14, 14, fill=(70, 70, 84), w=4)

def rooftop(c):
    """Flat city rooftop at sunset with a parapet and buildings in the distance."""
    for (x0, x1, h) in ((-20, 180, 420), (200, 330, 560), (720, 880, 480), (900, 1100, 380)):
        c.rect(x0, FLOOR - h, x1, FLOOR, fill=(92, 62, 96), w=6)
        for wy in range(int(FLOOR - h) + 50, FLOOR - 80, 90):
            for wx in range(int(x0) + 30, int(x1) - 40, 70):
                if (wx * 7 + wy) % 3: c.rect(wx, wy, wx + 34, wy + 44, fill=(255, 200, 110), w=4)
    c.rect(-10, FLOOR - 70, W + 10, FLOOR, fill=(150, 120, 120), w=6)               # parapet
    for k in range(7): c.line([(k * 170 + 60, FLOOR - 70), (k * 170 + 60, FLOOR)], fill=(126, 98, 100), w=5)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(110, 90, 100), w=6)                # roof deck
    for k in range(6): c.line([(-10, FLOOR + 60 + k * 70), (W + 10, FLOOR + 60 + k * 70)], fill=(96, 78, 88), w=4)

def lawn_chair(c, x, floor, part="back"):
    """Folding lawn chair; seat top at floor - SEAT (Bolto sits with sit=True). part='back' = backrest + legs,
    'front' = seat edge stripes (drawn after Bolto so his legs sit in front of the frame)."""
    seat = floor - SEAT
    if part == "back":
        c.rect(x - 100, seat - 150, x + 100, seat, fill=(80, 170, 200), w=6, r=8)        # low striped backrest
        for k in range(3): c.rect(x - 94, seat - 132 + k * 44, x + 94, seat - 112 + k * 44, fill=WHITE, w=0)
        for dx in (-110, 110): c.rect(x + dx - 10, seat, x + dx + 10, floor, fill=(180, 180, 190), w=5)
    else:
        c.rect(x - 130, seat - 6, x + 130, seat + 18, fill=(80, 170, 200), w=6, r=6)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: Bolto walks to the edge of a space rock, steps off, a grinning black hole slurps him in
    c = space(t)
    HX, HY, HR = 720, 760, 120
    black_hole(c, HX, HY, HR, t, spin=1.5, face="grin" if t < 0.75 * dur else "o", core=CORE)
    space_rock(c, -20, 470, FLOOR)
    t_step = 0.18 * dur; t_pull = 0.30 * dur; t_in = 0.78 * dur
    if t < t_step:                                              # walking toward the edge, looking at the hole
        x = lerp(190, 400, t / t_step)
        bolto_anim(c, x, FLOOR, t, walk=(x - 190) / 140, arms="point", talk=True, look=1, mouth="smile")
    elif t < t_in:
        u = ease((t - t_pull) / (t_in - t_pull)) if t > t_pull else 0
        x0, y0 = 430, FLOOR + 60 * ease((t - t_step) / (t_pull - t_step))   # little stumble off the edge
        bx = lerp(x0, HX, u) + 40 * math.sin(u * math.pi)
        by = lerp(y0, HY + 120, u) - 260 * math.sin(u * math.pi)
        k = 0.3 * u
        sc = 1 - 0.75 * u
        bolto_anim(c, bx, by, t, squash=((1 - 0.5 * k) * sc, (1 + 0.8 * k) * sc), arms="flail", talk=True,
                   mouth="o", jump=1.0, look=1)
        if 0 < u < 0.9:                                          # speed lines toward the hole
            for k2 in range(3):
                v = (t * 3 + k2 / 3) % 1
                c.line([(bx - 160 + 60 * v, by - 120 - k2 * 60), (bx - 60 + 60 * v, by - 120 - k2 * 60)], fill=WHITE, w=6)
    if t > t_in:
        c.text("SLURP!", HX, HY - 230, 60, fill=YEL, sw=8)
    if t_step < t < t_pull + 0.6:
        bubble(c, 300, 960, back((t - t_step) / 0.2), "OOPS!", 46, WHITE, INK, tail=1)
    title(c, t, "BLACK HOLE!", y=200)
    if t > t_in + 0.1: stamp(c, t - t_in - 0.1, "BAD IDEA.", y=400, col=RED, fg=WHITE, sz=56)
    c.shake(t, t_step, dur=0.2, amp=8)
    z = 1.0 + 0.3 * ease((t - t_in) / 0.25) if t > t_in else 1.0
    c.shake(t, t_in, dur=0.4, amp=16, zoom=z, fx=HX, fy=HY)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # small black hole under his feet: feet pulled harder than head, he stretches into a noodle
    c = space(t)
    HX, HY = 540, 1290
    black_hole(c, HX, HY, 70, t, spin=2.5, core=(0, 0, 0))
    t_arrow = 0.20 * dur; t_str = 0.42 * dur; t_nood = 0.80 * dur
    feet = 1130 + 10 * math.sin(t * 2)
    k = ease((t - t_str) / (t_nood - t_str)) if t > t_str else 0
    noodle(c, HX, feet, t, k, arms="flail" if k > 0.2 else ("point" if t > t_arrow else "talk"), talk=True,
           mouth="o" if k > 0.1 else "smile", look=0, jump=0.6)
    head = feet - 276 * (1 + 1.5 * k)
    if t > t_arrow:                                              # pull arrows: big at the feet, small at the head
        q = ease((t - t_arrow) / 0.3)
        c.arrow(780, feet - 140, 780, feet - 140 + 170 * q, RED, w=26)
        pill(c, 870, feet - 210, t - t_arrow, "FEET", RED, WHITE, 30)
        c.arrow(300, head + 70, 300, head + 70 + 60 * q, YEL, w=12)
        pill(c, 230, head + 10, t - t_arrow - 0.2, "HEAD", YEL, INK, 30)
    title(c, t, "SMALL ONE", y=200, col=BLUE, fg=WHITE)
    if t > t_nood: stamp(c, t - t_nood, "NOODLE!", y=360, col=YEL, fg=INK, sz=70)
    c.shake(t, t_nood, dur=0.3, amp=14, zoom=1.0 + 0.15 * ease((t - t_nood) / 0.3) if t > t_nood else 1.0, fx=540, fy=900)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # SPAGHETTIFICATION: noodle-Bolto wobbles in a giant pasta bowl, a fork twirls the noodles
    c = space(t)
    BX, RIM = 540, 1040
    t_fork = 0.45 * dur
    c.ell(BX, RIM, 330, 70, fill=SAUCE, w=8)                         # inside of the bowl (sauce)
    for k in range(6):                                              # noodles behind Bolto
        x0 = BX - 260 + k * 100
        pts = [(x0 + 30 * math.sin(i * 0.9 + t * 3 + k), RIM - 10 - i * 18) for i in range(7)]
        c.line(pts, fill=PASTA, w=12)
    noodle(c, BX, RIM + 40, t, 0.9, arms="shrug" if (t % 1.6) < 0.8 else "talk", talk=True, mouth="grin", look=0)
    # bowl body in front (lower half of an ellipse, rim drawn over it)
    pts = [(BX + 330 * math.cos(a / 20 * math.pi), RIM + 260 * math.sin(a / 20 * math.pi)) for a in range(21)]
    c.poly(pts, fill=WHITE, w=8)
    c.rect(BX - 120, RIM + 230, BX + 120, RIM + 270, fill=WHITE, w=6, r=10)   # foot of the bowl
    for k in range(5): c.rect(BX - 240 + k * 110, RIM + 80, BX - 200 + k * 110, RIM + 110, fill=BLUE, w=0)
    for k in range(5):                                              # noodles hanging over the rim
        x0 = BX - 280 + k * 130
        c.line([(x0, RIM + 10), (x0 + 16 * math.sin(t * 3 + k), RIM + 60), (x0 - 10, RIM + 110 + 20 * (k % 2))], fill=PASTA_D, w=12)
    for k in range(3):                                              # steam
        v = (t * 0.8 + k / 3) % 1
        sx = BX - 240 + k * 240 + 20 * math.sin(t * 4 + k)
        c.line([(sx, RIM - 90 - 200 * v), (sx + 20, RIM - 140 - 200 * v)], fill=(240, 240, 250), w=10)
    # giant fork comes down and twirls next to him
    if t > t_fork:
        fy = lerp(-200, RIM - 160, ease((t - t_fork) / 0.4))
        FX = BX + 230
        c.rect(FX - 16, fy - 420, FX + 16, fy - 60, fill=(200, 204, 214), w=6)
        c.rect(FX - 60, fy - 80, FX + 60, fy - 40, fill=(200, 204, 214), w=6)
        sp = math.sin(t * 12)
        for k in range(4):
            tx = FX - 48 + k * 32 + sp * 8
            c.rect(tx - 8, fy - 50, tx + 8, fy + 50, fill=(200, 204, 214), w=5)
        if t > t_fork + 0.4:
            c.arc(FX, fy + 40, 80, 26, 0, 360, fill=PASTA, w=12)
            c.text("TWIRL!", FX - 20, fy - 160, 36, fill=YEL, sw=6)
    title(c, t, "LIKE PASTA", y=200, col=PASTA, fg=INK)
    pill(c, 540, 360, t - 0.12 * dur, "SPAGHETTIFICATION", WHITE, INK, 28)
    if t > 0.25 * dur: pill(c, 360, 490, t - 0.25 * dur, "REAL WORD!", GRN, WHITE, 30)
    c.shake(t, t_fork + 0.4, dur=0.25, amp=12)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # giant black hole: Bolto drifts over the glowing edge... nothing. NOODLE: LATER
    c = space(t)
    HX, HY, HR = 540, 1560, 560
    black_hole(c, HX, HY, HR, t, spin=0.4, core=CORE)
    EDGE = HY - HR
    for k in range(18):                                              # dashed edge line
        a = math.pi + (k + (t * 0.5) % 1) / 18 * math.pi
        if k % 2 == 0:
            c.arc(HX, HY, HR + 40, HR + 40, math.degrees(a), math.degrees(a) + 5, fill=WHITE, w=8)
    t_cross = 0.45 * dur; t_late = 0.72 * dur
    feet = lerp(620, EDGE + 160, ease(t / (t_cross + 0.4)))
    bx = 540 + 30 * math.sin(t * 1.5)
    if t < t_cross: arms = "point"
    elif t < t_late: arms = "shrug"
    else: arms = "hips" if (t % 1.2) < 0.6 else "talk"
    bolto_anim(c, bx, feet, t, arms=arms, talk=True, look=0 if t > t_cross else 1, mouth="o" if t < t_cross else "smile",
               jump=0.5)
    pill(c, 250, EDGE + 40, t - 0.15 * dur, "THE EDGE", WHITE, INK, 28)
    title(c, t, "GIANT ONE", y=200, col=(255, 150, 60), fg=INK)
    if t > t_cross: bubble(c, 820, 700, back((t - t_cross) / 0.25), "...MEH?", 34, WHITE, INK, tail=-1)
    if t > t_cross + 0.4: pill(c, 540, 380, t - t_cross - 0.4, "FEEL: NOTHING", GRN, WHITE, 34)
    if t > t_late: stamp(c, t - t_late, "NOODLE: LATER!", y=500, col=RED, fg=WHITE, sz=44)
    z = 1.0 + 0.2 * ease((t - t_cross) / 0.4) * (1 - ease((t - t_late) / 0.4)) if t > t_cross else 1.0
    c.shake(t, t_late, dur=0.3, amp=12, zoom=z, fx=540, fy=900)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # guess: a friend with a telescope watches Bolto drift toward a far black hole; 3-2-1
    c = space(t)
    HX, HY = 790, 560
    black_hole(c, HX, HY, 80, t, spin=1.0, core=CORE)
    space_rock(c, -20, W + 20, FLOOR)
    t3, t2, t1 = 0.55 * dur, 0.68 * dur, 0.81 * dur
    # Bolto far away (drawn small) drifting toward the hole
    u = t / dur
    bolto_anim(c, lerp(560, 690, u), lerp(860, 740, u), t, squash=(0.55, 0.55), arms="wave", talk=True, jump=0.6,
               mouth="smile", look=1)
    telescope(c, 340, FLOOR, ang=-40)
    look = 0.3 * dur < t
    person(c, 200, FLOOR, t, s=1.2, shirt=(90, 170, 110), pants=(60, 66, 90), hair=(30, 26, 24),
           arms=((60, 60), (90, 20)) if look else "down", talk=t > t1,
           mouth="o" if t > t3 else "line")
    if t > 0.3 * dur: bubble(c, 230, 880, back((t - 0.3 * dur) / 0.25), "???", 40, WHITE, INK, tail=-1)
    countdown(c, t, 540, 1080, t3, t2, t1)
    title(c, t, "GUESS FIRST!", y=200)
    for tk in (t3, t2, t1): c.shake(t, tk, dur=0.15, amp=8)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # FROZEN: Bolto slows down just above the edge, his clock stops, PAUSE; he never quite gets in
    c = space(t)
    HX, HY, HR = 540, 1420, 330
    black_hole(c, HX, HY, HR, t, spin=0.6, core=CORE)
    slow = 1 - math.exp(-t / 0.9)                                    # everything about him eases to a stop
    tt = 0.9 * slow * 2.2                                            # his own (frozen) animation time
    feet = lerp(760, HY - HR - 20, slow)
    frozen = slow > 0.92
    tint = int(120 * ease((t - 0.35 * dur) / 0.8))
    bolto_anim(c, 540, feet, tt if t > 0.35 * dur else t, arms="flail" if t < 0.35 * dur else ((150, 30), (60, 90)),
               talk=t < 0.35 * dur, mouth="o", look=0, jump=0.6, blink=False if frozen else None)
    if tint > 0:                                                     # icy sparkles pop around him as he "freezes"
        rnd = random.Random(3)
        for k in range(8):
            sx = 540 + rnd.choice((-1, 1)) * rnd.uniform(110, 170); sy = feet - rnd.uniform(30, 280)
            q = ease((tint - k * 12) / 40) * (0.7 + 0.3 * math.sin(t * 6 + k))
            if q > 0.05:
                c.rect(sx - 4, sy - 18 * q, sx + 4, sy + 18 * q, fill=(200, 235, 255), w=0)
                c.rect(sx - 18 * q, sy - 4, sx + 18 * q, sy + 4, fill=(200, 235, 255), w=0)
    clock(c, 880, 820, tt * 6)
    if frozen: c.text("II", 990, 720, 40, fill=YEL, sw=6)
    stamp(c, t, "FROZEN!", y=330, col=BLUE, fg=WHITE, sz=70)
    pill(c, 540, 470, t - 0.2 * dur, "TO YOUR FRIEND", GRN, WHITE, 28)
    if t > 0.5 * dur: pill(c, 540, 570, t - 0.5 * dur, "NEVER QUITE IN", WHITE, INK, 32)
    c.shake(t, 0.0, dur=0.3, amp=14, zoom=1.0 + 0.15 * (1 - ease(t / 0.8)), fx=540, fy=800)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # relax: sunset rooftop, Bolto lounges in a lawn chair; 1,560 LIGHT-YEARS away (tiny dot in the sky)
    c = sky(t); rooftop(c)
    BX = 380
    t_sit = 0.25 * dur
    lawn_chair(c, BX, FLOOR, "back")
    if t < t_sit:                                                  # walks in from the left and plops down
        x = lerp(120, BX, ease(t / t_sit))
        bolto_anim(c, x, FLOOR, t, walk=(x - 120) / 140, arms="talk", talk=True, look=1, mouth="smile")
    else:
        hp, sq, st = hop(t, t_sit, air=0.25, h=40)
        arms = ((150, 100), (150, 100)) if (t % 2.4) < 1.6 else "point"
        bolto_anim(c, BX, FLOOR - hp, t, squash=sq, sit=st not in ("before", "crouch", "air"), arms=arms, talk=True,
                   look=1, mouth="grin")
    if t >= t_sit: lawn_chair(c, BX, FLOOR, "front")
    # far-away black hole: a tiny dot with a ring, high in the sky
    black_hole(c, 860, 620, 14, t, spin=2.0, glow=False)
    if t > 0.45 * dur:
        c.arrow(800, 760, 850, 670, YEL, w=10)
        pill(c, 540, 420, t - 0.45 * dur, "1,560 LIGHT-YEARS", YEL, INK, 32)
    if t > 0.65 * dur: pill(c, 760, 860, t - 0.65 * dur, "PHEW!", GRN, WHITE, 30)
    title(c, t, "RELAX...", y=200)
    c.shake(t, t_sit + 0.14 + 0.25, dur=0.2, amp=8)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # question: small or big? a small and a giant black hole on each side; YES card style
    c = sky(t); rooftop(c)
    black_hole(c, 170, 930, 34, t, spin=2.5, glow=False)
    black_hole(c, 900, 900, 70, t, spin=1.0, glow=False, face="grin", core=CORE)
    arms = "point_l" if (t % 2.0) < 1.0 else "point"
    bolto_anim(c, 540, FLOOR, t, arms=arms, talk=True, look=-1 if arms == "point_l" else 1, mouth="smile")
    comment_ask(c, t - 0.3, "SMALL", "BIG", "WHICH ONE?", y=560)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # outro: BOLTO logo, big Bolto hops, two tiny black holes orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    gs = [(540 + 380 * math.sin(ang + k * math.pi), 820 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi)) for k in range(2)]
    for x, y, d in gs:
        if d < 0: black_hole(c, x, y, 34, t, spin=2.0, glow=False)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d in gs:
        if d >= 0: black_hole(c, x, y, 34, t, spin=2.0, glow=False)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[8], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]

def sfx(put, S, durs, L):
    d = durs
    # s1: footsteps, stumble, OOPS boing, whoosh pull into the hole, SLURP, BAD IDEA slam
    t_st = 0.18 * d[0]; t_p = 0.30 * d[0]; t_in = 0.78 * d[0]
    for k in range(3): put(L.sq(180, 0.05, 0.2, 0.03), S[0] + k * t_st / 3, 0.4)
    put(L.thump(), S[0] + t_st, 0.6); put(L.tone(600, 200, 0.3, 0.15) * 0.6, S[0] + t_st + 0.05, 0.7)
    put(L.rise(t_in - t_p) * 0.5, S[0] + t_p, 0.6); put(L.whoosh(t_in - t_p), S[0] + t_p, 0.8)
    put(L.rumble(d[0]) * 0.4, S[0], 0.5)
    put(L.tone(900, 120, 0.4, 0.25) * 0.7, S[0] + t_in, 0.9); put(L.bubble(), S[0] + t_in + 0.05, 0.6)
    put(L.boom(), S[0] + t_in, 0.7); put(L.thump(), S[0] + t_in + 0.1, 0.9)
    # s2: arrows zip, stretchy rising squeal, NOODLE slam
    t_a = 0.20 * d[1]; t_s = 0.42 * d[1]; t_n = 0.80 * d[1]
    put(L.whoosh(0.3), S[1] + t_a, 0.5); put(L.pop(), S[1] + t_a + 0.2, 0.5)
    put(L.rise(t_n - t_s) * 0.6, S[1] + t_s, 0.7); put(L.squeak(), S[1] + t_s + 0.3, 0.6); put(L.squeak(), S[1] + t_n - 0.3, 0.6)
    put(L.rumble(d[1]) * 0.3, S[1], 0.4)
    put(L.thump(), S[1] + t_n, 1.0); put(L.boom(), S[1] + t_n, 0.5); put(L.ding(1760), S[1] + t_n + 0.1, 0.4)
    # s3: label pops, bubbling sauce, fork whoosh + clang, twirl
    for k in range(int(d[2] / 0.45)): put(L.bubble(), S[2] + 0.1 + k * 0.45, 0.35)
    put(L.pop(), S[2] + 0.12 * d[2], 0.7); put(L.coin(), S[2] + 0.25 * d[2], 0.5)
    t_f = 0.45 * d[2]
    put(L.whoosh(0.4), S[2] + t_f, 0.7); put(L.crack(), S[2] + t_f + 0.4, 0.5); put(L.ding(2200), S[2] + t_f + 0.4, 0.5)
    put(L.rise(0.6) * 0.4, S[2] + t_f + 0.5, 0.5)
    # s4: deep hum, crossing chime, MEH pop, NOODLE LATER slam
    put(L.rumble(d[3]) * 0.5, S[3], 0.5)
    t_c = 0.45 * d[3]; t_l = 0.72 * d[3]
    put(L.chime(), S[3] + t_c, 0.6); put(L.pop(), S[3] + t_c + 0.05, 0.5); put(L.pop(), S[3] + t_c + 0.4, 0.5)
    put(L.thump(), S[3] + t_l, 0.9); put(L.crack(), S[3] + t_l, 0.4)
    # s5: footsteps, ??? pop, nervous ticks, countdown beeps
    for k in range(3): put(L.sq(180, 0.05, 0.2, 0.03), S[4] + k * 0.3 * d[4] / 3, 0.35)
    put(L.pop(), S[4] + 0.3 * d[4], 0.6)
    for k in range(int(d[4] * 0.25 / 0.25)): put(L.sq(1500, 0.03, 0.1), S[4] + 0.3 * d[4] + k * 0.25, 0.3)
    for f in (0.55, 0.68, 0.81): put(L.sq(660, 0.12, 0.25, 0.08), S[4] + f * d[4], 0.7)
    # s6: reveal slam, slowing clock ticks, freeze crackle
    put(L.boom(), S[5], 0.6); put(L.thump(), S[5], 0.8)
    tk, k = 0.1, 0
    while tk < 2.6 and tk < d[5]:
        put(L.sq(1200, 0.04, 0.15), S[5] + tk, 0.5); k += 1; tk += 0.2 * (1.45 ** k)
    put(L.crack(), S[5] + 0.35 * d[5] + 0.4, 0.5); put(L.tone(1400, 300, 0.5, 0.3) * 0.4, S[5] + 0.35 * d[5], 0.5)
    put(L.pop(), S[5] + 0.5 * d[5], 0.5)
    # s7: footsteps, chair creak + plop, distance ding, PHEW
    for k in range(3): put(L.sq(180, 0.05, 0.2, 0.03), S[6] + k * 0.25 * d[6] / 3, 0.35)
    put(L.squeak(), S[6] + 0.25 * d[6] + 0.3, 0.6); put(L.thump(), S[6] + 0.25 * d[6] + 0.39, 0.6)
    put(L.seq([659, 784, 988, 1319], 0.07, 0.18), S[6] + 0.45 * d[6], 0.5)
    put(L.coin(), S[6] + 0.65 * d[6], 0.5)
    # s8: card pop + chime, swirl hum
    put(L.pop(), S[7] + 0.3, 0.9); put(L.chime(), S[7] + 0.4, 0.5); put(L.rumble(d[7]) * 0.2, S[7], 0.4)
    # s9: outro landing
    put(L.jump(), S[8] + 0.55, 0.6); put(L.thump(), S[8] + 1.09, 0.6)
