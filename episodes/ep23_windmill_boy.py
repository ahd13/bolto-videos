"""Episode 23: TRUE STORY - the boy who built a windmill from junk (William Kamkwamba, Malawi)
(cold open: a 14-year-old builds a tower of junk while the village laughs "crazy!" -> rewind one year -> 2001 the rains
 fail, the corn dies, famine, one meal a day -> no money for school fees, he drops out -> secret weapon: a tiny village
 library -> a book called "Using Energy", he studies the pictures, a windmill! -> junk hunt: broken bicycle, tractor
 fan, plastic pipes, tree poles -> the village calls him "misala" (crazy), even his mom -> guess how tall: about 5 m ->
 he climbs up, wires, wind... a light turns on -> 4 lights, 2 radios, neighbours charge phones -> wait, what? the
 world hears, the dropout graduates from Dartmouth -> could YOU build one from junk? yes or no -> outro)
Facts (checked 2026-12-11):
- William Kamkwamba, born 5 Aug 1987 in Malawi. A famine began in 2001 when he was 14; his family could no longer
  pay for school, so he dropped out. He kept learning with books from a small village library; an American textbook
  called "Using Energy" inspired the windmill, and since he couldn't read English well he relied on its pictures.
  Built from scrap: tractor and bicycle parts, plastic pipes, tree branches. 16 ft (5 m) high, powered four lights and
  two radios; neighbours came to charge their cell phones. The story ran in Malawi's Daily Times, then spread
  worldwide; he returned to school and earned a degree from Dartmouth College in 2014. (Britannica "William Kamkwamba")
- 2001: the rains failed and the maize crop collapsed; by 2002 families in Wimbe were eating one meal a day.
  Materials: a broken bicycle with one wheel, a rusted tractor cooling fan, blue gum poles, melted plastic pipes, a
  bicycle dynamo. The village word for him was "misala", crazy; at times even his mother thought he had lost his mind.
  (ScienceBlog "Only 2% of Malawi had electricity in 2002..."; Yale Global / WSJ 2007: blue-gum trunks for the base,
  flattened plastic pipes for the blades, his mother: "At first, we were laughing at him")
- Built at 14 (TED speaker page: "At age 14, in poverty and famine, a Malawian boy built a windmill"); first windmill
  powered his family's home (Scientific American).
No real person's likeness: William, his mother and the villagers are generic pixel characters.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, big_x, title as _title
from rig import bolto_anim, hop, SEAT
from people import person
from props import hut, junk_windmill, bicycle, fan, radio, bookshelf, lightbulb, phone, doorway, door, _shade

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)

OUT = "bolto_23_windmill_boy"
VOICE = [
 "Malawi, two thousand two. A fourteen-year-old boy is building a giant tower out of junk. And the whole village thinks he's crazy.",
 "Wait. Rewind. One year earlier.",
 "Two thousand one. The rains fail, the corn dies, and a terrible famine hits. Soon his family eats just one meal a day.",
 "Then, more bad news. His family can't pay the school fees. So William has to drop out. Ouch.",
 "But William has a secret weapon: a tiny village library.",
 "He finds a book called Using Energy. His English isn't great, so he studies the pictures. And one picture changes everything. A windmill!",
 "No money? No problem. He hunts for junk. A broken bicycle. An old tractor fan. Plastic pipes. Tree poles.",
 "The village has a word for him: misala. Crazy! Even his mom thinks he's lost it.",
 "Guess how tall his tower is! Three... two... one... about five meters!",
 "He climbs up, connects the wires, the wind blows... and a light bulb turns on!",
 "Four lights and two radios! Neighbors line up to charge their phones. Not so crazy now, huh?",
 "Wait, what? The story spreads around the world, and the boy who dropped out ends up graduating from Dartmouth, a top college in America.",
 "Be honest. Could YOU build a windmill from junk? Yes or no? I'll read them all.",
 "Follow Bolto for more true stories!",
]
CAP = [
 "Malawi, 2002. A 14-year-old boy is building a giant tower out of junk. And the whole village thinks he's crazy.",
 "Wait. Rewind. 1 year earlier.",
 "2001. The rains fail, the corn dies, and a terrible famine hits. Soon his family eats just 1 meal a day.",
 "Then, more bad news. His family can't pay the school fees. So William has to drop out. Ouch.",
 "But William has a secret weapon: a tiny village library.",
 "He finds a book called \"Using Energy.\" His English isn't great, so he studies the pictures. And 1 picture changes everything. A windmill!",
 "No money? No problem. He hunts for junk. A broken bicycle. An old tractor fan. Plastic pipes. Tree poles.",
 "The village has a word for him: \"misala.\" Crazy! Even his mom thinks he's lost it.",
 "Guess how tall his tower is! 3... 2... 1... about 5 meters!",
 "He climbs up, connects the wires, the wind blows... and a light bulb turns on!",
 "4 lights and 2 radios! Neighbors line up to charge their phones. Not so crazy now, huh?",
 "Wait, what? The story spreads around the world, and the boy who dropped out ends up graduating from Dartmouth, a top college in America.",
 "Be honest. Could YOU build a windmill from junk? Yes or no? I'll read them all.",
 "Follow Bolto for more true stories!",
]
KEY = {"malawi,", "2002.", "14-year-old", "tower", "junk.", "village", "crazy.", "rewind.", "1", "year", "earlier.",
       "2001.", "rains", "fail,", "corn", "dies,", "famine", "meal", "day.", "bad", "news.", "can't", "pay", "school",
       "fees.", "drop", "out.", "ouch.", "secret", "weapon:", "library.", "\"using", "energy.\"", "pictures.",
       "everything.", "windmill!", "money?", "problem.", "junk.", "broken", "bicycle.", "tractor", "fan.", "plastic",
       "pipes.", "tree", "poles.", "\"misala.\"", "crazy!", "mom", "lost", "guess", "tall", "3...", "2...", "1...",
       "5", "meters!", "climbs", "wires,", "wind", "light", "bulb", "on!", "4", "lights", "radios!", "charge",
       "phones.", "crazy", "what?", "world,", "dropped", "graduating", "dartmouth,", "top", "college", "honest.",
       "you", "windmill", "yes", "no?", "true", "stories!"}
STILLS = [7.5, 2.2, 7.5, 6.0, 1.5, 8.5, 7.3, 5.2, 2.2, 1.0, 6.3, 8.5, 4.5, 2.3]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
EARTH = (190, 112, 72); EARTH_DRY = (206, 150, 100); CORN = (90, 170, 70); CORN_DRY = (176, 140, 84)
SKD = (128, 84, 58); SKM = (150, 100, 70); HAIR = (30, 24, 22)
WALL = (232, 206, 160); WOOD = (150, 100, 62)
FLOOR = 1250

def william(c, x, feet, t, **kw):
    """William: generic boy (green tee, brown shorts), slightly smaller than an adult."""
    kw.setdefault("s", 0.8)
    person(c, x, feet, t, shirt=(70, 160, 96), pants=(110, 86, 60), hair=HAIR, skin=SKD, **kw)

def villager(c, x, feet, t, j=0, **kw):
    shirts = [(220, 120, 60), (90, 120, 200), (200, 190, 80), (170, 80, 150)]
    skins = [SKD, SKM, (110, 72, 50), SKM]
    person(c, x, feet, t, shirt=shirts[j % 4], pants=(70, 66, 80), hair=HAIR, skin=skins[j % 4], **kw)

def mom(c, x, feet, t, **kw):
    person(c, x, feet, t, shirt=(210, 80, 120), pants=(230, 150, 60), hair=HAIR, skin=SKM, style="long", **kw)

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

def countdown(c, t, t0, step, x=540, y=640):
    u = t - t0
    if u < 0: return
    n = 3 - int(u / step)
    if n < 1: return
    v = (u % step) / step
    p = back(v / 0.4)
    c.rect(x - 120 * p, y - 120 * p, x + 120 * p, y + 120 * p, fill=RED, w=10, r=120 * p)
    if p > 0.6: c.text(str(n), x, y + 4, 120, fill=WHITE, sw=12)

def land(c, dry=0.0):
    col = tuple(int(lerp(a, b, dry)) for a, b in zip(EARTH, EARTH_DRY))
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=col, w=6)
    rnd = random.Random(5)
    for k in range(26):
        x = rnd.uniform(0, W); y = FLOOR + 40 + rnd.uniform(0, 600)
        c.rect(x, y, x + 30, y + 12, fill=_shade(col, 0.85), w=0)

def corn(c, x, floor, t, h=300, dry=0.0, j=0):
    """A maize plant: upright stalk, broad leaves that droop as it dries, a cob. Stands on `floor`."""
    col = tuple(int(lerp(a, b, dry)) for a, b in zip(CORN, CORN_DRY)); dk = _shade(col, 0.75)
    hh = h * (1 - 0.2 * dry)
    sway = 5 * math.sin(t * 2 + j) * (1 - dry)
    for k in range(4):                                                 # leaves first, stalk over them
        y = floor - hh * (0.22 + 0.2 * k); side = 1 if (k + j) % 2 else -1
        L = 70 - 8 * k
        tip = (x + side * L + sway, y - 34 + (10 + 80 * dry))
        mid = (x + side * L * 0.5 + sway * 0.5, y - 30 + 20 * dry)
        c.line([(x, y), mid, tip], fill=INK, w=22); c.line([(x, y), mid, tip], fill=col, w=12)
    c.rect(x - 9, floor - hh, x + 9, floor, fill=col, w=5)
    c.rect(x - 9, floor - hh, x - 3, floor, fill=_shade(col, 1.15), w=0)
    c.rect(x - 4 + sway, floor - hh - 40, x + 4 + sway, floor - hh, fill=dk, w=3)        # tassel
    if dry < 0.5: c.ell(x + 16, floor - hh * 0.5, 12, 30, fill=(240, 210, 90), w=4)

def wind_lines(c, t, y0=320, n=5, speed=1300, length=160):
    for k in range(n):
        y = y0 + k * 90; xx = ((t * speed + k * 290) % (W + 400)) - 200
        c.rect(xx, y, xx + length, y + 8, fill=WHITE, w=0)

def junk_pile(c, x, floor, s=1.0):
    rnd = random.Random(11)
    cols = [(130, 130, 136), (150, 100, 70), (100, 104, 110), (170, 80, 60), (120, 140, 160)]
    for k in range(14):
        dx = rnd.uniform(-170, 170) * s; dy = (90 - abs(dx) / s * 0.45) * s * rnd.uniform(0.4, 1.0)
        c.ell(x + dx, floor - dy, rnd.uniform(30, 60) * s, rnd.uniform(18, 34) * s, fill=cols[k % 5], w=5)
    c.rect(x - 200 * s, floor - 6, x + 200 * s, floor + 4, fill=None, ol=None, w=0)

def bowl(c, x, y, s=1.0, food=0.3):
    k = s
    c.ell(x, y - 30 * k, 110 * k, 26 * k, fill=(250, 240, 220), w=6)
    if food > 0: c.ell(x, y - 34 * k, 50 * k * food + 10, 16 * k, fill=(250, 250, 240), w=4)
    c.poly([(x - 110 * k, y - 30 * k), (x + 110 * k, y - 30 * k), (x + 70 * k, y + 30 * k), (x - 70 * k, y + 30 * k)], fill=(200, 110, 70), w=6)

def mortarboard(c, x, hy, k=0.8):
    c.rect(x - 30 * k, hy - 60 * k, x + 30 * k, hy - 36 * k, fill=(30, 30, 40), w=4)
    c.poly([(x - 80 * k, hy - 62 * k), (x, hy - 84 * k), (x + 80 * k, hy - 62 * k), (x, hy - 44 * k)], fill=(30, 30, 40), w=5)
    c.line([(x, hy - 64 * k), (x + 60 * k, hy - 60 * k), (x + 62 * k, hy - 20 * k)], fill=YEL, w=5)

def person_head_y(feet, s=1.0):
    return feet - 205 * s - 40 * s

# ---------------- scenes ----------------
def s1(t, dur):  # hook: William hammers on a half-built pole tower; villagers point and laugh; CRAZY?!
    c = sky(t, kind="golden")
    land(c)
    hut(c, 1010, FLOOR, w=300, h=200)
    junk_windmill(c, 800, FLOOR, h=700, built=0.9, rotor=False)
    bicycle(c, 950, FLOOR + 70, s=0.5, wheels=1)
    fan(c, 660, FLOOR + 40, s=0.5, ang=0.1)
    # William on the ladder, hammering (arm pumps on a 0.5 s beat)
    hit = (t % 0.5) < 0.25
    william(c, 800, FLOOR - 7 * 70, t, arms=((20, 0), (150, 20)) if hit else ((20, 0), (110, 80)), mouth="line")
    hy = person_head_y(FLOOR - 490, 0.8)
    hx, hyy = (860, hy - 30) if hit else (880, hy - 70)
    c.rect(hx - 8, hyy, hx + 8, hyy + 50, fill=WOOD, w=4); c.rect(hx - 26, hyy - 10, hx + 26, hyy + 8, fill=(140, 140, 146), w=4)
    t_laugh = 0.42 * dur; t_cr = 0.72 * dur
    for j, vx in enumerate((330, 480)):
        lg = t > t_laugh
        villager(c, vx, FLOOR, t, j=j, s=0.85, arms=("point" if j == 1 else "shrug") if lg else "down",
                 talk=lg, mouth="o" if lg and j == 0 else "smile", flip=False)
    if t > t_laugh:
        bubble(c, t - t_laugh, "HA HA!", 330, 860, sz=34, tail=-1)
        bubble(c, t - t_laugh - 0.4, "CRAZY!", 500, 740, sz=34, tail=-1)
    arms = "talk" if t < 0.3 * dur else ("point" if t < t_cr else "shrug")
    bolto_anim(c, 140, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t_cr else "grin")
    title(c, t, "MALAWI, 2002", y=200, col=WHITE, fg=INK)
    pill(c, t - 0.9, "AGE 14", 260, 360, col=YEL, fg=INK, sz=40)
    if t > t_cr: stamp(c, t - t_cr, "CRAZY?!", y=520, col=RED, fg=WHITE, sz=70)
    for k in range(int(dur / 0.5)): c.shake(t, k * 0.5 + 0.02, dur=0.12, amp=4)
    if t > t_cr: c.shake(t, t_cr, dur=0.35, amp=16, zoom=1.0 + 0.12 * ease((t - t_cr) / 0.3), fx=420, fy=900)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # rewind: Bolto and William moonwalk back, film lines, 1 YEAR EARLIER
    c = sky(t)
    px.ground(c, FLOOR)
    x = 640 - 110 * t
    bolto_anim(c, x - 240, FLOOR, t, walk=-(110 * t) / 140, arms="point" if t < 0.5 * dur else "hips", talk=True,
               look=1, mouth="grin")
    william(c, x + 160, FLOOR, t, walk=-(110 * t) / 90, mouth="smile")
    if int(t * 4) % 2 == 0:
        for k in range(2):
            ax = 420 + k * 90
            c.poly([(ax + 70, 340), (ax, 400), (ax + 70, 460)], fill=WHITE, w=6)
    for k in range(3):
        y = (t * 900 + k * 640) % 1920
        c.rect(-10, y, W + 10, y + 10, fill=WHITE, w=0)
    title(c, t, "REWIND!", y=200, col=YEL, fg=INK)
    if t > 0.5 * dur: stamp(c, t - 0.5 * dur, "1 YEAR EARLIER", y=640, col=WHITE, fg=INK, sz=52)
    c.shake(t, 0.5 * dur, dur=0.25, amp=10)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # famine: a cloud drifts by without rain, the corn wilts; one tiny meal a day
    t_dry = 0.18 * dur; t_meal = 0.62 * dur
    dry = ease((t - t_dry) / (0.35 * dur)) if t > t_dry else 0.0
    c = sky(t, kind="noon", clouds=False)
    # the tease cloud: slides across, squeezes out one drop, leaves
    cx = lerp(-200, 1300, t / (0.6 * dur))
    if cx < 1250:
        for dx, dy, r in ((0, 0, 70), (70, -30, 60), (140, 0, 70), (70, 20, 64)):
            c.ell(cx + dx, 420 + dy, r, r * 0.8, fill=(220, 224, 232), w=5)
        dt = t - 0.3 * dur
        if 0 < dt < 0.6: c.ell(cx + 70, 500 + 900 * dt * dt, 10, 16, fill=(120, 180, 250), w=3)
    land(c, dry)
    for j in range(6):
        corn(c, 90 + j * 180, FLOOR, t, h=300 + 30 * (j % 3), dry=dry, j=j)
    william(c, 760, FLOOR, t, arms="cover" if t > t_dry + 1.0 else "down", mouth="o" if t > t_dry + 1.0 else "smile")
    if t < t_meal:
        bolto_anim(c, 300, FLOOR, t, arms="talk" if t < t_dry + 1.0 else "flail", talk=True, look=1,
                   mouth="smile" if t < t_dry + 1.0 else "o")
    else:
        bolto_anim(c, 300, FLOOR, t, arms=((25, 100), (25, 100)), talk=True, look=0, mouth="o")   # hugs his tummy
        q = back((t - t_meal) / 0.35)
        if q > 0.05: bowl(c, 540, 800, s=q, food=0.3)
        pill(c, t - t_meal - 0.3, "1 MEAL A DAY", 540, 600, col=WHITE, fg=RED, sz=44)
    title(c, t, "2001", y=200, col=WHITE, fg=INK)
    if 0.3 * dur + 0.6 < t < t_meal: pill(c, t - 0.3 * dur - 0.6, "NO RAIN", 540, 600, col=WHITE, fg=INK, sz=40)
    if t > t_dry + 1.2: stamp(c, t - t_dry - 1.2, "FAMINE", y=360, col=RED, fg=WHITE, sz=64)
    c.shake(t, t_dry + 1.2, dur=0.3, amp=12)
    c.shake(t, t_meal, dur=0.25, amp=8)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def school(c, x, floor, open_=0.0):
    c.rect(x - 260, floor - 360, x + 260, floor, fill=(236, 222, 190), w=6)
    c.rect(x - 290, floor - 400, x + 290, floor - 350, fill=(170, 70, 60), w=6)
    c.rect(x - 160, floor - 470, x + 160, floor - 400, fill=(90, 130, 190), w=6)
    c.text("SCHOOL", x, floor - 434, 40, fill=WHITE, sw=0)
    for wx in (x - 170, x + 170):
        c.rect(wx - 50, floor - 270, wx + 50, floor - 180, fill=(190, 220, 240), w=5)
        c.line([(wx, floor - 270), (wx, floor - 180)], fill=INK, w=4)
    doorway(c, x, floor, w=130, h=250)
    door(c, x, floor, w=130, h=250, open_=open_, hinge="left", col=(150, 96, 60))

def s4(t, dur):  # school fees: a FEES bill pops, red X, William walks out of the school with his bag, OUCH.
    c = sky(t, kind="day")
    land(c)
    t_x = 0.38 * dur; t_out = 0.48 * dur; t_ouch = 0.85 * dur
    op = ease((t - t_out) / 0.3) if t > t_out else 0.0
    school(c, 760, FLOOR, open_=op)
    if t > t_out:
        u = t - t_out - 0.2
        x = 760 - max(0, u) * 170
        if u > 0: william(c, x, FLOOR, t, walk=(760 - x) / 90, mouth="line", flip=True)
        if u > 0: c.rect(x + 22, FLOOR - 160, x + 56, FLOOR - 100, fill=(90, 80, 160), w=4, r=6)   # school bag
    pill(c, t - 0.3, "SCHOOL FEES", 540, 340, col=WHITE, fg=INK, sz=44)
    for j in range(3):                                                  # coins pop up and vanish
        u = t - 0.6 - j * 0.2
        if 0 < u < t_x - 0.6:
            q = back(u / 0.3)
            c.ell(420 + j * 120, 470, 36 * q, 36 * q, fill=YEL, w=5); c.text("$", 420 + j * 120, 472, 30 * q + 1, fill=INK, sw=0)
    if t > t_x: big_x(c, t - t_x, x=540, y=480, size=150)
    if t > t_ouch: stamp(c, t - t_ouch, "OUCH.", y=620, col=RED, fg=WHITE, sz=64)
    arms = "talk" if t < t_x else ("cover" if t < t_ouch else "shrug")
    bolto_anim(c, 200, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t_x else "smile")
    title(c, t, "BAD NEWS", y=200, col=WHITE, fg=INK)
    c.shake(t, t_x, dur=0.3, amp=12)
    c.shake(t, t_ouch, dur=0.3, amp=12, zoom=1.0 + 0.12 * ease((t - t_ouch) / 0.3) if t > t_ouch else 1.0, fx=400, fy=700)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def library(c, x, floor):
    c.rect(x - 200, floor - 340, x + 200, floor, fill=(220, 190, 150), w=6)
    c.poly([(x - 240, floor - 330), (x, floor - 460), (x + 240, floor - 330)], fill=(170, 70, 60), w=6)
    c.rect(x - 170, floor - 316, x + 170, floor - 248, fill=(80, 140, 90), w=5)
    c.text("LIBRARY", x, floor - 281, 30, fill=WHITE, sw=0)
    doorway(c, x - 70, floor, w=110, h=212)
    c.rect(x + 50, floor - 170, x + 150, floor - 90, fill=(190, 220, 240), w=5)
    for j in range(4): c.rect(x + 58 + j * 22, floor - 150, x + 72 + j * 22, floor - 98, fill=[RED, BLUE, YEL, GRN][j], w=0)

def s5(t, dur):  # the library drops from the sky with a bounce, sparkles; William walks over; Bolto pumps
    c = sky(t, kind="day")
    land(c)
    t_drop = 0.2 * dur
    u = t - t_drop
    if u > 0:
        y_off = -1200 * (1 - ease(min(1, u / 0.35))) if u < 0.35 else -40 * math.sin(min(1, (u - 0.35) / 0.3) * math.pi)
        library(c, 700, FLOOR + y_off)
        if u > 0.5:
            for j in range(6):
                a = j * math.pi / 3 + t * 1.5; r = 300 + 20 * math.sin(t * 6 + j)
                sx, sy = 700 + r * math.cos(a), 1000 + 0.6 * r * math.sin(a)
                if int(t * 5 + j) % 2: c.rect(sx - 6, sy - 18, sx + 6, sy + 18, fill=YEL, w=0); c.rect(sx - 18, sy - 6, sx + 18, sy + 6, fill=YEL, w=0)
    if u > 0.8:
        x = min(630, 330 + (u - 0.8) * 200)
        william(c, x, FLOOR, t, walk=(x - 330) / 90 if x < 630 else None, mouth="smile",
                arms="down" if x < 630 else "up")
    hp, sq, st = hop(t, t_drop + 0.45, air=0.35, h=90)
    bolto_anim(c, 180, FLOOR - hp, t, squash=sq, arms="talk" if st == "before" else ("pump" if st == "air" else "point"),
               talk=True, look=1, mouth="grin", jump=1.0 if st == "air" else 0.0)
    title(c, t, "SECRET WEAPON", y=200, col=YEL, fg=INK)
    if u > 0.5: pill(c, u - 0.5, "TINY LIBRARY!", 540, 360, col=WHITE, fg=INK, sz=44)
    c.shake(t, t_drop + 0.35, dur=0.35, amp=18)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # inside the library: William holds up "Using Energy", it opens, pictures, a windmill pops out
    c = C(px.SKY)
    c.rect(-10, -10, W + 10, FLOOR, fill=WALL, w=0)
    for k in range(5): c.rect(-10, 260 + k * 200, W + 10, 268 + k * 200, fill=_shade(WALL, 0.92), w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=WOOD, w=6)
    for k in range(6): c.line([(k * 200, FLOOR), (k * 200, px.H)], fill=_shade(WOOD, 0.8), w=4)
    bookshelf(c, 170, FLOOR, w=300, h=520)
    t_open = 0.3 * dur; t_pic = 0.62 * dur
    hold = ((30, 60), (30, 60))
    william(c, 560, FLOOR, t, s=0.9, arms=hold, mouth="o" if t > t_pic else "line")
    by = FLOOR - 60
    if t < t_open:                                                       # closed book, cover facing us
        c.rect(486, by - 116, 634, by, fill=(200, 70, 60), w=6, r=6)
        c.rect(506, by - 98, 614, by - 84, fill=WHITE, w=0); c.rect(506, by - 74, 614, by - 64, fill=WHITE, w=0)
        c.ell(560, by - 32, 18, 18, fill=YEL, w=4)
    else:
        q = ease((t - t_open) / 0.25)
        w = 74 + 126 * q
        c.rect(560 - w, by - 116, 560 + w, by + 6, fill=(250, 246, 232), w=6)
        c.line([(560, by - 116), (560, by + 6)], fill=INK, w=4)
        if q > 0.9:
            c.rect(390, by - 100, 470, by - 50, fill=(180, 210, 240), w=4)          # little pictures
            junk_windmill(c, 650, by - 8, h=56, t=t, spin=t * 0.8, s=0.2)
            for j in range(3): c.rect(390, by - 36 + j * 12, 540, by - 31 + j * 12, fill=(180, 180, 186), w=0)
    if t > t_open + 0.4: pill(c, t - t_open - 0.4, "USING ENERGY", 560, 330, col=(200, 70, 60), fg=WHITE, sz=40)
    if t > t_pic:                                                       # the big picture pops out of the book
        q = back((t - t_pic) / 0.4)
        if q > 0.2:
            cx, cy = 560, 620
            c.rect(cx - 220 * q, cy - 200 * q, cx + 220 * q, cy + 160 * q, fill=WHITE, w=8, r=16)
            if q > 0.7:
                c.rect(cx - 200, cy - 180, cx + 200, cy + 140, fill=(180, 214, 246), w=0)
                c.rect(cx - 200, cy + 100, cx + 200, cy + 140, fill=(120, 180, 90), w=0)
                junk_windmill(c, cx, cy + 100, h=150, t=t, spin=t * 1.2, s=0.45)
        lightbulb(c, 820, 470, s=0.8, lit=True, t=t)
        stamp(c, t - t_pic - 0.6, "A WINDMILL!", y=880, col=YEL, fg=INK, sz=52)
    arms = "talk" if t < t_open else ("point_l" if t < t_pic else "up")
    bolto_anim(c, 900, FLOOR, t, arms=arms, talk=True, look=-1, mouth="o" if t > t_pic else "smile")
    title(c, t, "THE BOOK", y=200, col=WHITE, fg=INK)
    c.shake(t, t_pic, dur=0.35, amp=14, zoom=1.0 + 0.15 * ease((t - t_pic) / 0.3) if t > t_pic else 1.0, fx=560, fy=700)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # junk hunt: William digs in a pile, 4 items fly out one by one and land in a row in front
    c = sky(t, kind="golden")
    land(c)
    junk_pile(c, 640, FLOOR + 20, s=1.2)
    william(c, 640, FLOOR - 60, t, arms="flail", mouth="o")
    junk_pile(c, 640, FLOOR + 60, s=0.9)
    starts = [0.3 * dur + k * 0.15 * dur for k in range(4)]
    names = ["BROKEN BIKE", "TRACTOR FAN", "PLASTIC PIPES", "TREE POLES"]
    spots = [(260, FLOOR + 140), (500, FLOOR + 110), (720, FLOOR + 150), (920, FLOOR + 110)]
    for k, (t0, (gx, gy)) in enumerate(zip(starts, spots)):
        u = t - t0
        if u < 0: continue
        a = min(1, u / 0.5)
        x = lerp(640, gx, a); y = lerp(FLOOR - 40, gy, a) - 500 * 4 * a * (1 - a)
        if k == 0: bicycle(c, x, y, s=0.55, wheels=1, spin=t * 0.3)
        elif k == 1: fan(c, x, y - 50, s=0.6, ang=t * 0.6)
        elif k == 2:
            for j in range(3): c.rect(x - 110, y - 26 - j * 30, x + 110, y - 2 - j * 30, fill=(230, 232, 236), w=5)
        else:
            for j in range(2): c.rect(x - 130, y - 30 - j * 34, x + 130, y - 4 - j * 34, fill=(150, 104, 62), w=5)
        if k == 3 or t < starts[k + 1]: pill(c, u, names[k], 540, 360, col=WHITE, fg=INK, sz=44)
    arms = "talk" if t < starts[0] else ("pump" if int((t - starts[0]) / 0.4) % 2 else "point")
    bolto_anim(c, 130, FLOOR, t, arms=arms, talk=True, look=1, mouth="grin")
    title(c, t, "JUNK HUNT", y=200, col=YEL, fg=INK)
    if t < starts[0]: pill(c, t - 0.3, "NO MONEY?", 540, 360, col=WHITE, fg=RED, sz=44)
    for t0 in starts: c.shake(t, t0 + 0.5, dur=0.2, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # misala: villagers laugh at William by his poles; MISALA = CRAZY; mom facepalms; Bolto shrugs
    c = sky(t, kind="day")
    land(c)
    hut(c, 860, FLOOR - 60, w=300, h=200)
    junk_windmill(c, 960, FLOOR, h=420, built=0.7, rotor=False, s=0.8)
    william(c, 840, FLOOR, t, arms="hips" if t < 0.6 * dur else "shrug", mouth="line")
    t_word = 0.2 * dur; t_cr = 0.45 * dur; t_mom = 0.6 * dur
    for j, vx in enumerate((310, 460)):
        villager(c, vx, FLOOR, t, j=j + 2, s=0.85, arms="point" if (j == 0) else "shrug", talk=t > t_word, mouth="smile")
    if t > t_mom:
        x = max(620, 1200 - (t - t_mom) * 600)
        mom(c, x, FLOOR, t, flip=True, walk=(1200 - x) / 90 if x > 620 else None,
            arms="down" if x > 620 else "cover", mouth="o")
        if x <= 620: pill(c, t - t_mom - 1.0, "EVEN MOM!", 680, 620, col=WHITE, fg=INK, sz=36)
    bubble(c, t - t_word, "MISALA!", 360, 820, sz=38, tail=-1)
    if t > t_cr: stamp(c, t - t_cr, "= CRAZY!", y=420, col=RED, fg=WHITE, sz=60)
    bolto_anim(c, 130, FLOOR, t, arms="talk" if t < t_cr else ("shrug" if t < t_mom else "cover"), talk=True, look=1,
               mouth="grin" if t < t_mom else "o")
    title(c, t, "THE VILLAGE", y=200, col=WHITE, fg=INK)
    c.shake(t, t_cr, dur=0.3, amp=12)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # guess how tall: finished tower, countdown, ruler grows, ABOUT 5 M
    c = sky(t, kind="golden")
    land(c)
    t_cd = 0.3 * dur; step = 0.13 * dur; t_rev = t_cd + 3 * step
    junk_windmill(c, 760, FLOOR, h=700, t=t, spin=t * 0.3)
    william(c, 600, FLOOR, t, arms="hips" if t < t_rev else "up", mouth="smile")
    if t < t_cd:
        bolto_anim(c, 200, FLOOR, t, arms="talk", talk=True, look=1, mouth="smile")
        pill(c, t - 0.5, "HOW TALL?", 300, 360, col=WHITE, fg=RED, sz=44)
    elif t < t_rev:
        arms, mouth = (("point", "o") if int((t - t_cd) / step) % 2 else ("pump", "grin"))
        bolto_anim(c, 200, FLOOR, t, arms=arms, talk=True, look=1, mouth=mouth)
        pill(c, t - t_cd, "COMMENT A GUESS!", 540, 360, col=WHITE, fg=RED, sz=36)
    else:
        hp, sq, st = hop(t, t_rev, air=0.4, h=110)
        bolto_anim(c, 200, FLOOR - hp, t, squash=sq, arms="up" if st == "air" else "point", talk=True, look=1,
                   mouth="o", jump=1.0 if st == "air" else 0.0)
        u = ease((t - t_rev) / 0.6); top = FLOOR - 700 * u                     # ruler to the platform
        c.rect(984, top, 1000, FLOOR, fill=YEL, w=4)
        c.rect(964, top - 6, 1020, top + 6, fill=YEL, w=4); c.rect(964, FLOOR - 6, 1020, FLOOR + 6, fill=YEL, w=4)
        stamp(c, t - t_rev - 0.3, "ABOUT 5 METERS!", y=360, col=YEL, fg=INK, sz=52)
    countdown(c, t, t_cd, step, x=360, y=760)
    title(c, t, "GUESS!", y=200, col=YEL, fg=INK)
    for k in range(3): c.shake(t, t_cd + k * step, dur=0.15, amp=8)
    c.shake(t, t_rev, dur=0.4, amp=16, zoom=1.0 + 0.15 * ease((t - t_rev) / 0.3) if t > t_rev else 1.0, fx=560, fy=800)
    caption(c, CAP[8], dur, t, y=1480); return c.out()

def s10(t, dur):  # climb, wires, wind, the rotor spins up, a spark runs down the wire, the bulb lights: IT WORKS!
    c = sky(t, kind="golden")
    land(c)
    t_top = 0.3 * dur; t_wind = 0.5 * dur; t_on = 0.75 * dur
    lit = ease((t - t_on) / 0.2) if t > t_on else 0.0
    if t_on < t < t_on + 0.5 and int(t * 16) % 2: lit = 0.3                 # flicker
    wx, wy = hut(c, 220, FLOOR, w=320, h=220, lit=lit)
    u = max(0.0, t - t_wind)
    ang = 0.1 + 2.2 * (u * u / 1.6 if u < 0.8 else u - 0.4)
    hx, hy, gap, poles = junk_windmill(c, 700, FLOOR, h=650, t=t, spin=ang)
    # the wire from the platform down to the hut roof
    wire = [(640, FLOOR - 620), (480, FLOOR - 420), (330, FLOOR - 330)]
    c.line(wire, fill=INK, w=6)
    if t > t_on - 0.4 and t < t_on:
        u = (t - (t_on - 0.4)) / 0.4
        sx = lerp(640, 330, u); sy = lerp(FLOOR - 620, FLOOR - 330, u)
        c.ell(sx, sy, 16, 16, fill=YEL, w=4)
    # William climbs rung by rung, then reaches up to the hub
    rung = min(7, int(t / (t_top / 7)))
    climb = (t % (t_top / 7)) / (t_top / 7) if t < t_top else 0
    feet = FLOOR - rung * gap
    arms = ((160, 0), (120, 30)) if (rung % 2 or t > t_top) else ((120, 30), (160, 0))
    william(c, 700, feet, t, arms=arms if t < t_on else "pump", mouth="o" if t > t_on else "line")
    if t > t_wind: wind_lines(c, t, y0=330, n=4)
    if t > t_on:
        lightbulb(c, wx, wy - 230, s=0.9, lit=True, t=t)
        stamp(c, t - t_on - 0.2, "IT WORKS!", y=380, col=YEL, fg=INK, sz=60)
    if t_top < t < t_wind + 0.6: pill(c, t - t_top, "WIRES", 540, 380, col=WHITE, fg=INK, sz=40)
    if t_wind < t < t_on: pill(c, t - t_wind - 0.3, "WHOOSH!", 300, 520, col=WHITE, fg=BLUE, sz=40)
    hp, sq, st = hop(t, t_on + 0.1, air=0.4, h=110)
    arms = "talk" if t < t_wind else ("point_l" if st == "before" else ("up" if st == "air" else "pump"))
    bolto_anim(c, 940, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=-1, mouth="o" if t > t_wind else "smile",
               jump=1.0 if st == "air" else 0.0)
    title(c, t, "POWER ON?", y=200, col=WHITE, fg=INK)
    c.shake(t, t_on, dur=0.4, amp=16, zoom=1.0 + 0.2 * ease((t - t_on) / 0.3) if t > t_on else 1.0, fx=560, fy=900)
    caption(c, CAP[9], dur, t, y=1480); return c.out()

def s11(t, dur):  # night: 4 bulbs pop on, 2 radios crackle, neighbours queue with phones; NOT SO CRAZY NOW
    c = sky(t, kind="night")
    land(c, 0.0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(110, 70, 56), w=6)
    junk_windmill(c, 900, FLOOR, h=600, t=t, spin=t * 1.6, s=0.85)
    wx, wy = hut(c, 300, FLOOR, w=340, h=230, lit=1.0)
    t_b = [0.05 * dur + k * 0.08 * dur for k in range(4)]
    for k, tb in enumerate(t_b):
        q = back((t - tb) / 0.3)
        if q > 0.05: lightbulb(c, 220 + k * 200, 420, s=0.6 * q, lit=True, t=t + k)
    t_r = 0.38 * dur
    for k, rx in enumerate((160, 440)):
        q = back((t - t_r - k * 0.25) / 0.3)
        if q > 0.05:
            radio(c, rx, FLOOR + 170, s=0.8 * q)
            if q > 0.9:
                for j in range(3):
                    v = (t * 2 + j / 3) % 1
                    c.line([(rx + 90 + 40 * v, FLOOR + 40 - 60 * v + 8 * math.sin(t * 20 + j)),
                            (rx + 110 + 40 * v, FLOOR + 30 - 60 * v - 8 * math.sin(t * 20 + j))], fill=YEL, w=5)
    t_n = 0.55 * dur
    for j, qx in enumerate((560, 690, 820)):
        u = t - t_n - j * 0.2
        if u <= 0: continue
        x = max(qx, 1250 - u * 500)
        walking = x > qx
        villager(c, x, FLOOR, t, j=j, s=0.75, flip=True, walk=(1250 - x) / 80 if walking else None,
                 arms=((8, 0), (40, 110)) if not walking else "down", mouth="smile")
        if not walking: phone(c, x - 34, FLOOR - 150, s=0.8, t=t)
    hp, sq, st = hop(t, 0.85 * dur - 0.1, air=0.3, h=60)
    bolto_anim(c, 120, FLOOR - hp + 160, t, squash=sq, arms="pump" if t < 0.85 * dur else "hips", talk=True, look=1,
               mouth="grin", jump=1.0 if st == "air" else 0.0)
    pill(c, t - t_b[0], "4 LIGHTS", 300, 640, col=YEL, fg=INK, sz=40)
    pill(c, t - t_r, "2 RADIOS", 760, 640, col=WHITE, fg=INK, sz=40)
    if t > t_n + 0.4: pill(c, t - t_n - 0.4, "CHARGING!", 700, 760, col=GRN, fg=WHITE, sz=36)
    if t > 0.85 * dur: stamp(c, t - 0.85 * dur, "NOT SO CRAZY!", y=300, col=YEL, fg=INK, sz=52)
    else: title(c, t, "THAT NIGHT", y=200, col=WHITE, fg=INK)
    for tb in t_b: c.shake(t, tb, dur=0.15, amp=6)
    c.shake(t, 0.85 * dur, dur=0.3, amp=12)
    caption(c, CAP[10], dur, t, y=1480); return c.out()

def news(c, cx, cy, q, tt):
    w, h = 400 * q, 300 * q
    wig = 6 * math.sin(tt * 8)
    c.rect(cx - w, cy - h + wig, cx + w, cy + h + wig, fill=(244, 240, 228), w=8)
    if q < 0.85: return
    c.text("WORLD NEWS", cx, cy - 230 + wig, 36, fill=INK, sw=0)
    c.rect(cx - 360, cy - 196 + wig, cx + 360, cy - 188 + wig, fill=INK, w=0)
    c.text("BOY BUILDS", cx, cy - 120 + wig, 52, fill=INK, sw=0)
    c.text("A WINDMILL!", cx, cy - 50 + wig, 52, fill=RED, sw=0)
    for j in range(3): c.rect(cx - 360, cy + 30 + j * 40 + wig, cx - 40, cy + 46 + j * 40 + wig, fill=(170, 166, 156), w=0)
    c.rect(cx + 0, cy + 20 + wig, cx + 360, cy + 190 + wig, fill=(214, 206, 186), w=5)
    junk_windmill(c, cx + 180, cy + 186 + wig, h=60, t=tt, spin=tt, s=0.22)

def s12(t, dur):  # wait what: the newspaper spins in; then William graduates in a gown, caps fly
    c = sky(t)
    px.ground(c, FLOOR)
    t_g = 0.45 * dur
    if t < t_g:
        news(c, 540, 760, back(t / 0.45), t)
        bolto_anim(c, 900, FLOOR, t, arms="point_l" if t < 0.25 * dur else "talk", talk=True, look=-1, mouth="grin")
    else:
        u = t - t_g
        hp, sq, st = hop(t, t_g + 1.0, air=0.45, h=120)
        gx = 560
        person(c, gx, FLOOR - hp, t, shirt=(40, 40, 56), pants=(40, 40, 56), hair=HAIR, skin=SKD, s=0.95,
               arms="up" if st in ("air", "land") else "wave", mouth="smile", jump=1.0 if st == "air" else 0.0)
        mortarboard(c, gx, person_head_y(FLOOR - hp, 0.95), k=0.95)
        for j in range(5):                                            # caps thrown in the air
            v = u - 1.0 - j * 0.12
            if v > 0:
                x = 200 + j * 170 + 40 * math.sin(j); y = 760 - 900 * v + 700 * v * v
                if y < FLOOR - 50: mortarboard(c, x, y + 80, k=0.6)
        pill(c, u, "DARTMOUTH, 2014", 540, 360, col=(40, 120, 70), fg=WHITE, sz=40)
        pill(c, u - 0.5, "TOP U.S. COLLEGE", 540, 470, col=WHITE, fg=INK, sz=36)
        bolto_anim(c, 900, FLOOR, t, arms="pump" if st != "before" else "point_l", talk=True, look=-1, mouth="grin")
    title(c, t, "WAIT, WHAT?", y=200, col=YEL, fg=INK)
    c.shake(t, 0.3, dur=0.3, amp=12)
    c.shake(t, t_g + 1.0 + 0.6, dur=0.3, amp=12, zoom=1.0 + 0.12 * ease((t - t_g - 1.6) / 0.3) if t > t_g + 1.6 else 1.0,
            fx=560, fy=950)
    caption(c, CAP[11], dur, t, y=1480); return c.out()

def s13(t, dur):  # question card: windmill on the left, junk pile on the right, Bolto in the middle
    c = sky(t)
    px.ground(c, FLOOR)
    junk_windmill(c, 150, FLOOR, h=560, t=t, spin=t * 0.9, s=0.7)
    junk_pile(c, 920, FLOOR + 10, s=0.9)
    bicycle(c, 930, FLOOR - 60 + 4 * math.sin(t * 3), s=0.45, wheels=1, spin=t * 0.5)
    arms = "point" if t < 0.3 * dur else ("shrug" if t < 0.65 * dur else "hips")
    bolto_anim(c, 540, FLOOR, t, arms=arms, talk=True, look=0, mouth="grin")
    if t < 0.3 * dur: stamp(c, t - 0.1, "BE HONEST", y=230, col=YEL, fg=INK, sz=60)
    else: comment_ask(c, t - 0.3 * dur, "YES", "NO", "COULD YOU?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[12], dur, t, y=1480); return c.out()

def s14(t, dur):  # outro: BOLTO logo, big Bolto hops between two spinning junk windmills
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    for x in (150, 930): junk_windmill(c, x, 1160, h=420, t=t, spin=t * 1.5 * (1 if x < 500 else -1), s=0.6)
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1300 - 70 * pp, 540 + 420 * pp, 1300 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1302, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[13], dur, t, y=1540); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

def sfx(put, S, durs, L):
    d = durs
    def steps(t0, t1, gap=0.14, g=0.4):
        for j in range(int((t1 - t0) / gap)): put(L.thump() * 0.3, t0 + j * gap, g)
    def clank(t0, g=0.6): put(L.sq(1400, 0.04, 0.2, 0.02), t0, g); put(L.crack() * 0.3, t0, g * 0.6)
    # s1: wind, hammer clanks on the beat, laughter blips, CRAZY stamp
    put(L.wind(d[0]), S[0], 0.3)
    for k in range(int(d[0] / 0.5)): clank(S[0] + k * 0.5 + 0.02, 0.5)
    t_laugh = 0.42 * d[0]
    for j in range(8): put(L.sq(660 if j % 2 else 560, 0.06, 0.18, 0.04), S[0] + t_laugh + j * 0.11, 0.45)
    put(L.pop(), S[0] + t_laugh, 0.7); put(L.pop(), S[0] + t_laugh + 0.4, 0.7)
    put(L.thump(), S[0] + 0.72 * d[0], 1.0); put(L.seq([392, 330], 0.15, 0.2), S[0] + 0.72 * d[0] + 0.05, 0.6)
    # s2: rewind
    put(L.tone(1600, 300, 0.8, 0.5) * 0.4, S[1] + 0.1, 0.6); put(L.zip_(0.5), S[1] + 0.3, 0.6)
    steps(S[1] + 0.2, S[1] + d[1] - 0.2, gap=0.25, g=0.3)
    put(L.thump(), S[1] + 0.5 * d[1], 0.9)
    # s3: hot wind, single drip, sad notes, FAMINE thump, bowl pop + stomach growl
    t_dry = 0.18 * d[2]; t_meal = 0.62 * d[2]
    put(L.wind(d[2]), S[2], 0.35)
    put(L.bubble(), S[2] + 0.3 * d[2] + 0.5, 0.8)
    put(L.seq([392, 370, 349], 0.2, 0.16), S[2] + 0.3 * d[2] + 0.7, 0.5)
    put(L.thump(), S[2] + t_dry + 1.2, 1.0); put(L.sq(196, 0.4, 0.2, 0.3), S[2] + t_dry + 1.25, 0.5)
    put(L.pop(), S[2] + t_meal, 0.8); put(L.rumble(0.8), S[2] + t_meal + 0.6, 0.6)
    # s4: coin pings, X buzz, door creak, footsteps, OUCH
    t_x = 0.38 * d[3]; t_out = 0.48 * d[3]
    for j in range(3): put(L.coin(), S[3] + 0.6 + j * 0.2, 0.4)
    put(L.sq(140, 0.35, 0.25, 0.3), S[3] + t_x, 0.7); put(L.thump(), S[3] + t_x, 0.7)
    put(L.squeak(), S[3] + t_out, 0.8); put(L.squeak(), S[3] + t_out + 0.12, 0.6)
    steps(S[3] + t_out + 0.2, S[3] + d[3], gap=0.3, g=0.4)
    put(L.thump(), S[3] + 0.85 * d[3], 1.0); put(L.seq([330, 262], 0.15, 0.2), S[3] + 0.85 * d[3] + 0.05, 0.5)
    # s5: falling whistle, big landing, sparkle chime, hop
    t_drop = 0.2 * d[4]
    put(L.tone(1400, 500, 0.35, 0.3) * 0.5, S[4] + t_drop, 0.6)
    put(L.boom(), S[4] + t_drop + 0.35, 0.7); put(L.thump(), S[4] + t_drop + 0.35, 1.0)
    put(L.chime(), S[4] + t_drop + 0.5, 0.6); put(L.jump(), S[4] + t_drop + 0.59, 0.5); put(L.thump(), S[4] + t_drop + 0.94, 0.6)
    steps(S[4] + t_drop + 0.8, S[4] + d[4], gap=0.3, g=0.3)
    # s6: book thump, page flips, idea power-up + ding
    t_open = 0.3 * d[5]; t_pic = 0.62 * d[5]
    put(L.thump(), S[5] + 0.2, 0.6)
    for j in range(4): put(L.whoosh(0.12) * 0.5, S[5] + t_open + j * 0.12, 0.5)
    put(L.pop(), S[5] + t_open + 0.4, 0.6)
    put(L.powerup(), S[5] + t_pic, 0.6); put(L.ding(), S[5] + t_pic + 0.35, 0.6); put(L.thump(), S[5] + t_pic + 0.6, 0.8)
    # s7: rummaging clanks, each item: whoosh up + clatter on landing
    for j in range(int(d[6] / 0.18)): clank(S[6] + 0.3 + j * 0.18, 0.25)
    for k in range(4):
        t0 = S[6] + 0.3 * d[6] + k * 0.15 * d[6]
        put(L.jump(), t0, 0.5); put(L.thump(), t0 + 0.5, 0.9); clank(t0 + 0.5, 0.7); put(L.blip(), t0 + 0.55, 0.6)
    # s8: laughter blips, CRAZY stamp, mom's steps, sad trombone
    t_word = 0.2 * d[7]; t_cr = 0.45 * d[7]; t_mom = 0.6 * d[7]
    put(L.pop(), S[7] + t_word, 0.8)
    for j in range(10): put(L.sq(700 if j % 2 else 600, 0.06, 0.18, 0.04), S[7] + t_word + 0.2 + j * 0.11, 0.4)
    put(L.thump(), S[7] + t_cr, 1.0); put(L.seq([523, 392], 0.12, 0.2), S[7] + t_cr + 0.05, 0.6)
    steps(S[7] + t_mom, S[7] + t_mom + 1.0, gap=0.2, g=0.45)
    put(L.seq([392, 370, 349, 294], 0.18, 0.18), S[7] + t_mom + 1.0, 0.5)
    # s9: creaky rotor, countdown beeps, reveal: ruler zip + coin
    t_cd = 0.3 * d[8]; step = 0.13 * d[8]; t_rev = t_cd + 3 * step
    put(L.wind(d[8]), S[8], 0.25)
    for j in range(3): put(L.squeak(), S[8] + 0.5 + j * 1.2, 0.4)
    for k in range(3): put(L.sq(880, 0.12, 0.22, 0.1), S[8] + t_cd + k * step, 0.8)
    put(L.sq(1320, 0.3, 0.22, 0.2), S[8] + t_rev, 0.8); put(L.rise(0.6), S[8] + t_rev, 0.6)
    put(L.coin(), S[8] + t_rev + 0.6, 0.7); put(L.jump(), S[8] + t_rev + 0.14, 0.5); put(L.thump(), S[8] + t_rev + 0.54, 0.6)
    # s10: climbing taps, wire clicks, wind gust, rotor whir, spark zip, bulb power-up
    t_top = 0.3 * d[9]; t_wind = 0.5 * d[9]; t_on = 0.75 * d[9]
    for j in range(7): put(L.thump() * 0.5, S[9] + j * t_top / 7, 0.5)
    for j in range(3): put(L.sq(1800, 0.03, 0.2, 0.02), S[9] + t_top + 0.2 + j * 0.15, 0.6)
    put(L.wind(d[9] - t_wind), S[9] + t_wind, 0.6); put(L.whoosh(0.8), S[9] + t_wind, 0.8)
    for j in range(int((d[9] - t_wind) / 0.1)): put(L.whoosh(0.08) * 0.4, S[9] + t_wind + 0.4 + j * 0.1, 0.3)
    put(L.zip_(0.4), S[9] + t_on - 0.4, 0.6)
    for j in range(3): put(L.sq(1000, 0.03, 0.2, 0.02), S[9] + t_on + j * 0.12, 0.5)
    put(L.powerup(), S[9] + t_on + 0.1, 0.7); put(L.ding(), S[9] + t_on + 0.45, 0.7)
    put(L.jump(), S[9] + t_on + 0.24, 0.5); put(L.thump(), S[9] + t_on + 0.64, 0.6)
    # s11: crickets, bulb pings, radio static crackle, neighbour steps, phone beeps, stamp
    for j in range(int(d[10] / 0.6)): put(L.cricket(), S[10] + j * 0.6, 0.3)
    for k in range(4): put(L.ding(1320 + k * 110), S[10] + 0.05 * d[10] + k * 0.08 * d[10], 0.5)
    for k in range(2):
        t0 = S[10] + 0.38 * d[10] + k * 0.25
        put(L.pop(), t0, 0.7)
        for j in range(6): put(L.crack() * 0.15, t0 + 0.1 + j * 0.07, 0.4)
    steps(S[10] + 0.55 * d[10], S[10] + 0.55 * d[10] + 1.4, gap=0.18, g=0.35)
    for j in range(3): put(L.blip(), S[10] + 0.55 * d[10] + 1.5 + j * 0.25, 0.6)
    put(L.thump(), S[10] + 0.85 * d[10], 0.9); put(L.coin(), S[10] + 0.85 * d[10] + 0.1, 0.6)
    # s12: paper spin + slap, then fanfare-free celebration: whoosh, pops for flying caps
    t_g = 0.45 * d[11]
    put(L.whoosh(0.4), S[11], 0.7); put(L.thump(), S[11] + 0.3, 0.9); put(L.chime(), S[11] + 0.4, 0.5)
    put(L.ding(), S[11] + t_g, 0.6); put(L.jump(), S[11] + t_g + 1.14, 0.5); put(L.thump(), S[11] + t_g + 1.6, 0.7)
    for j in range(5): put(L.pop(), S[11] + t_g + 1.0 + j * 0.12, 0.6)
    # s13: stamp, card pop
    put(L.thump(), S[12] + 0.1, 0.9)
    put(L.pop(), S[12] + 0.3 * d[12], 0.9); put(L.chime(), S[12] + 0.3 * d[12] + 0.1, 0.5)
    for j in range(int(d[12] / 1.2)): put(L.squeak(), S[12] + j * 1.2, 0.3)
    # s14: outro landing
    put(L.jump(), S[13] + 0.55, 0.6); put(L.thump(), S[13] + 1.09, 0.6)
