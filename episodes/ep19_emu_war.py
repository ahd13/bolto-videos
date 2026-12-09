"""Episode 19: TRUE STORY - Australia's army vs the emus, and the emus won (1932)
(cold open: soldiers fire a machine gun across a wheat field, emus hop over the bullets, "the birds are winning" ->
 rewind, meet the enemy: emus, nearly 6 ft, can't fly but run -> WW1 veterans became wheat farmers, then a drought ->
 the emus show up for lunch, guess how many: about 20,000 -> the army sends 3 soldiers, 2 machine guns, 10,000 bullets
 -> Nov 2: the emus split up and run in every direction -> day 3, ambush at a dam, 1,000+ emus, the gun jams -> gun on
 a truck: emus too fast, ride too bumpy -> the major: "the invulnerability of tanks", tanks with feathers -> after about
 a month the army goes home, emus barely bothered -> wait, what? papers said the emus won; long fences worked instead
 -> team emu or team army? -> outro)
Facts (checked 2026-12-09):
- Campion district, Western Australia, 1932: about 20,000 emus moved into the farmland during a drought and damaged
  crops incl. wheat; the farmers were largely WW1 veterans settled on marginal land by a government program.
  (Britannica "Emu War"; National Geographic "The bizarre story of when Australia went to war with emus - and lost")
- Three men of the Royal Australian Artillery (Maj. G.P.W. Meredith, Sgt. S. McMurray, Gunner J. O'Halloran) with
  two Lewis machine guns and 10,000 rounds. 2 Nov 1932: first engagement, the emus split into small groups and ran out
  of range. 4 Nov: ambush at a dam, more than 1,000 emus approached, the gun jammed after only a few birds. A gun mounted
  on a truck failed: the truck could not keep up and the ride was too rough to fire. Operation 2 Nov - 10 Dec 1932;
  the emu population was barely affected. (Wikipedia "Emu War"; Britannica)
- Meredith: emus "could face machine guns with the invulnerability of tanks." (Britannica; National Geographic)
- Ornithologist D. Serventy: the force "withdrew from the combat area after about a month" (Wikipedia). The emus were
  widely described as the "victors"; long-distance fencing became the lasting solution. (Britannica)
- Emus stand nearly six feet tall and cannot fly. (National Geographic)
No real person's likeness: soldiers and farmers are generic pixel characters; nothing is shown getting hit.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, title as _title
from rig import bolto_anim, hop, SEAT
from people import person
from props import emu, old_truck, _shade

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)

OUT = "bolto_19_emu_war"
VOICE = [
 "Australia, nineteen thirty-two. Soldiers with machine guns... versus birds. And the birds are winning!",
 "Wait. Rewind. Let's meet the enemy.",
 "Emus! Giant birds, nearly six feet tall. They can't fly... but wow, can they run.",
 "After World War One, lots of old soldiers became wheat farmers in Western Australia. Then... a big drought.",
 "And the emus show up for lunch. Guess how many! Three... two... one... about twenty thousand!",
 "The farmers ask the army for help. And the army sends... three soldiers. Two machine guns. Ten thousand bullets.",
 "November second. First battle! They aim... and the emus split up and run in every direction. Rude.",
 "Day three: a sneaky ambush at a dam. More than a thousand emus walk right in... and the gun jams!",
 "New plan: put a gun on a truck! But the emus are too fast, and the bumpy ride makes aiming impossible.",
 "The major in charge said they could face machine guns with the invulnerability of tanks. Tanks! With feathers!",
 "After about a month, the army packs up and goes home. The emus? Barely bothered.",
 "Wait, what? Newspapers said it: the emus won the war. In the end, long fences did what the army couldn't.",
 "Be honest. Team emu, or team army? I'll read them all.",
 "Follow Bolto for more true stories!",
]
CAP = [
 "Australia, 1932. Soldiers with machine guns... versus birds. And the birds are winning!",
 "Wait. Rewind. Let's meet the enemy.",
 "Emus! Giant birds, nearly 6 feet tall. They can't fly... but wow, can they run.",
 "After World War 1, lots of old soldiers became wheat farmers in Western Australia. Then... a big drought.",
 "And the emus show up for lunch. Guess how many! 3... 2... 1... about 20,000!",
 "The farmers ask the army for help. And the army sends... 3 soldiers. 2 machine guns. 10,000 bullets.",
 "November 2. First battle! They aim... and the emus split up and run in every direction. Rude.",
 "Day 3: a sneaky ambush at a dam. More than 1,000 emus walk right in... and the gun jams!",
 "New plan: put a gun on a truck! But the emus are too fast, and the bumpy ride makes aiming impossible.",
 "The major in charge said they could face machine guns \"with the invulnerability of tanks.\" Tanks! With feathers!",
 "After about a month, the army packs up and goes home. The emus? Barely bothered.",
 "Wait, what? Newspapers said it: the emus won the war. In the end, long fences did what the army couldn't.",
 "Be honest. Team emu, or team army? I'll read them all.",
 "Follow Bolto for more true stories!",
]
KEY = {"australia", "1932.", "machine", "guns...", "birds.", "birds", "winning!", "rewind.", "enemy.", "emus!", "6",
       "feet", "tall.", "can't", "fly...", "run.", "world", "war", "1", "wheat", "farmers", "drought.", "lunch.",
       "guess", "many!", "3...", "2...", "1...", "20,000!", "army", "3", "soldiers.", "2", "guns.", "10,000",
       "bullets.", "november", "2.", "split", "every", "direction.", "rude.", "day", "3:", "ambush", "dam.", "1,000",
       "jams!", "truck!", "fast", "bumpy", "impossible.", "major", "\"with", "invulnerability", "tanks.\"",
       "tanks!", "feathers!", "month", "home.", "barely", "bothered.", "what?", "won", "war.", "fences", "couldn't.",
       "honest.", "emu", "army?", "true", "stories!"}
STILLS = [3.6, 1.4, 4.0, 5.0, 5.4, 5.6, 4.2, 5.0, 4.0, 5.4, 4.0, 5.0, 3.0, 1.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
DIRT = (196, 150, 96); DIRT_D = (168, 124, 78); WHEAT = (230, 194, 92); WHEAT_D = (196, 156, 64)
DRY = (176, 140, 84); KHAKI = (176, 156, 104); KHAKI_D = (132, 116, 78); HAT = (150, 120, 80)
BUSH = (86, 140, 70); BUSH_D = (60, 104, 52); WATER = (90, 150, 210)
FLOOR = 1250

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

def countdown(c, t, t0, step, y=640):
    u = t - t0
    if u < 0: return
    n = 3 - int(u / step)
    if n < 1: return
    v = (u % step) / step
    p = back(v / 0.4)
    c.rect(540 - 130 * p, y - 130 * p, 540 + 130 * p, y + 130 * p, fill=RED, w=10, r=130 * p)
    if p > 0.6: c.text(str(n), 540, y + 4, 130, fill=WHITE, sw=12)

def field(c, t, scroll=0.0, dry=0.0, wheat=True, cracks=0.0):
    """Wheat field: dirt from FLOOR down, a band of swaying wheat just behind the floor line."""
    col = tuple(int(lerp(a, b, dry)) for a, b in zip(DIRT, (206, 170, 120)))
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=col, w=6)
    rnd = random.Random(3)
    for k in range(22):
        x = (rnd.uniform(0, 1200) - scroll) % 1200 - 60; y = FLOOR + 40 + rnd.uniform(0, 600)
        c.rect(x, y, x + 30, y + 12, fill=_shade(col, 0.85), w=0)
    if cracks > 0:
        for k in range(6):
            x = 90 + k * 170 - scroll % 170; y = FLOOR + 90 + (k % 3) * 150
            L = 120 * cracks
            c.line([(x, y), (x + L * 0.4, y + 24), (x + L * 0.7, y + 4), (x + L, y + 30)], fill=_shade(col, 0.6), w=6)
    if not wheat: return
    wc = tuple(int(lerp(a, b, dry)) for a, b in zip(WHEAT, DRY)); wd = _shade(wc, 0.82)
    h = 110 * (1 - 0.45 * dry)
    c.rect(-10, FLOOR - h * 0.55, W + 10, FLOOR, fill=wd, w=0)
    for k in range(48):
        x = k * 24 - scroll % 24 * (1 if scroll else 0)
        x = (k * 24 - scroll) % 1176 - 48
        sway = 8 * math.sin(t * 2.4 + k * 0.7) * (1 - dry)
        hh = h * (0.8 + 0.2 * ((k * 7) % 5) / 4)
        c.line([(x, FLOOR - 4), (x + sway, FLOOR - hh)], fill=wd, w=6)
        if dry < 0.7: c.ell(x + sway, FLOOR - hh - 8, 7, 14, fill=wc, w=3)
        else: c.line([(x + sway, FLOOR - hh), (x + sway + 14, FLOOR - hh + 16)], fill=wd, w=5)
    c.line([(-10, FLOOR), (W + 10, FLOOR)], fill=INK, w=6)

def hat(c, x, hy, k=1.0, flip=False):
    """Slouch hat (one side pinned up) on a head centred at (x, hy)."""
    d = -1 if flip else 1
    c.rect(x - 34 * k, hy - 74 * k, x + 34 * k, hy - 34 * k, fill=HAT, w=5, r=10 * k)
    c.rect(x - 34 * k, hy - 46 * k, x + 34 * k, hy - 36 * k, fill=(90, 70, 50), w=0)
    c.rect(x - 64 * k, hy - 40 * k, x + 64 * k, hy - 28 * k, fill=HAT, w=5, r=6 * k)
    c.poly([(x - d * 64 * k, hy - 34 * k), (x - d * 50 * k, hy - 82 * k), (x - d * 30 * k, hy - 40 * k)], fill=HAT, w=5)

def _bob(t, walk, jump):
    if walk is not None: return -6 if abs(math.sin((walk % 1.0) * 2 * math.pi)) > 0.5 else 0
    if jump: return 0
    return -6 if (t % 1.8) < 0.9 else 0

def soldier(c, x, feet, t, s=1.0, flip=False, walk=None, jump=0.0, **kw):
    person(c, x, feet, t, shirt=KHAKI, pants=KHAKI_D, hair=(80, 60, 40), s=s, flip=flip, walk=walk, jump=jump, **kw)
    b = _bob(t, walk, jump)
    hy = feet - 205 * s + b - 40 * s + b * 0.5
    hat(c, x, hy, s, flip)

def lewis(c, x, y, floor, s=1.0, fire=False, t=0.0, flip=False, jam=False):
    """Cartoon light machine gun on a tripod, facing right. (x, y) = top of the tripod. Returns the muzzle point."""
    d = -1 if flip else 1; k = s
    X = lambda a: x + d * a * k
    for lx in (-60, 50):
        c.line([(x, y), (X(lx), floor)], fill=INK, w=16 * k); c.line([(x, y), (X(lx), floor)], fill=(80, 80, 84), w=8 * k)
    c.poly([(X(-50), y - 30 * k), (X(-130), y - 18 * k), (X(-130), y + 18 * k), (X(-50), y - 6 * k)], fill=(150, 100, 60), w=5)
    c.rect(min(X(-60), X(40)), y - 36 * k, max(X(-60), X(40)), y - 4 * k, fill=(64, 66, 62), w=5)
    c.rect(min(X(40), X(170)), y - 42 * k, max(X(40), X(170)), y + 2 * k, fill=(84, 88, 82), w=5, r=6 * k)
    for j in range(5): c.rect(min(X(52 + j * 24), X(60 + j * 24)), y - 40 * k, max(X(52 + j * 24), X(60 + j * 24)), y, fill=(60, 62, 58), w=0)
    c.rect(min(X(170), X(214)), y - 28 * k, max(X(170), X(214)), y - 14 * k, fill=(64, 66, 62), w=4)
    c.ell(X(-8), y - 48 * k, 50 * k, 13 * k, fill=(50, 52, 50), w=5)
    c.ell(X(-8), y - 52 * k, 14 * k, 6 * k, fill=(110, 110, 110), w=0)
    mx, my = X(220), y - 21 * k
    if fire and int(t * 14) % 2 == 0:
        c.poly([(mx, my - 26 * k), (mx + d * 30 * k, my - 8 * k), (mx + d * 64 * k, my), (mx + d * 30 * k, my + 8 * k),
                (mx, my + 26 * k), (mx + d * 12 * k, my)], fill=(255, 220, 90), w=4)
    if jam:
        for j in range(3):
            u = (t * 0.9 + j / 3) % 1
            c.ell(X(-8) + d * 20 * u, y - 70 * k - 120 * u, (18 + 26 * u) * k, (14 + 20 * u) * k, fill=(210, 210, 214), w=4)
    return mx, my

def bullets(c, t, t0, t1, mx, my, n_per_s=8, v=1700, d=1, wob=0):
    """White tracer dashes leaving the muzzle between t0 and t1 (they fly past, nothing is hit)."""
    k = 0
    while True:
        tf = t0 + k / n_per_s
        if tf > min(t, t1): break
        u = t - tf; x = mx + d * v * u
        y = my + wob * math.sin(k * 2.1) * u
        if -60 < x < W + 60: c.rect(x - 30, y - 4, x + 30, y + 4, fill=(255, 250, 200), w=0)
        k += 1

def dust(c, x, y, t, n=4, s=1.0):
    for k in range(n):
        u = (t * 3 + k / n) % 1
        c.ell(x - u * 90 * s, y - u * 40 * s, (22 * (1 - u) + 4) * s, (14 * (1 - u) + 3) * s, fill=(226, 206, 170), w=0)

def bush(c, x, floor, s=1.0):
    for dx, dy, r in ((-70, 50, 60), (60, 50, 60), (0, 80, 80), (-40, 120, 52), (40, 120, 52)):
        c.ell(x + dx * s, floor - dy * s, r * s, r * 0.8 * s, fill=BUSH, w=6)
    for dx, dy in ((-30, 90), (30, 60), (10, 130)):
        c.rect(x + dx * s, floor - dy * s, x + (dx + 14) * s, floor - (dy - 10) * s, fill=BUSH_D, w=0)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: soldiers fire across a wheat field, emus hop over the tracers, Bolto ducks and points
    c = sky(t, kind="noon")
    field(c, t)
    t_fire = 0.28 * dur
    soldier(c, 270, FLOOR, t, s=0.9, arms="pump" if t > t_fire else "point", flip=False, mouth="line")
    mx, my = lewis(c, 390, FLOOR - 110, FLOOR, s=0.85, fire=t > t_fire, t=t)
    if t > t_fire: bullets(c, t, t_fire, dur, mx, my, n_per_s=7)
    for j, ex in enumerate((660, 830, 990)):
        th = t_fire + 0.15 + j * 0.18
        hp = 0
        while th + 0.75 < t: th += 0.75
        if t > t_fire: hp, sq, st = hop(t, th, air=0.4, h=150)
        x = ex + 30 * math.sin(t * 2 + j)
        emu(c, x, FLOOR - hp, t, s=0.8, walk=t * 1.6 + j * 0.3 if hp == 0 else None, jump=1.0 if hp else 0.0,
            flip=True, mood="smug" if t > 0.65 * dur else ("shock" if t > t_fire else "normal"))
    hp, sq, st = hop(t, t_fire, air=0.3, h=60)
    arms = "talk" if t < t_fire else ("cover" if t < t_fire + 1.0 else "point")
    bolto_anim(c, 90, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=1, mouth="o" if t > t_fire else "smile",
               jump=1.0 if st == "air" else 0.0)
    title(c, t, "AUSTRALIA, 1932", y=200, col=WHITE, fg=INK)
    if t > t_fire and int(t * 6) % 2 == 0: c.text("RAT-TAT-TAT!", 540, 360, 48, fill=WHITE, sw=10)
    if t > 0.65 * dur: stamp(c, t - 0.65 * dur, "BIRDS WINNING?!", y=500, col=YEL, fg=INK, sz=52)
    for k in range(4): c.shake(t, t_fire + k * 0.3, dur=0.2, amp=10)
    if t > 0.65 * dur: c.shake(t, 0.65 * dur, dur=0.3, amp=14, zoom=1.0 + 0.15 * ease((t - 0.65 * dur) / 0.3), fx=760, fy=1000)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # rewind: film-strip arrows, Bolto and an emu moonwalk backwards together, THE ENEMY stamp
    c = sky(t)
    px.ground(c, FLOOR)
    x = 640 - 110 * t
    bolto_anim(c, x - 220, FLOOR, t, walk=-(110 * t) / 140, arms="point" if t < 0.5 * dur else "hips", talk=True,
               look=1, mouth="grin")
    emu(c, x + 140, FLOOR, t, s=0.9, walk=-(110 * t) / 120, flip=True, mood="smug" if t > 0.55 * dur else "normal")
    if int(t * 4) % 2 == 0:
        for k in range(2):
            ax = 420 + k * 90
            c.poly([(ax + 70, 340), (ax, 400), (ax + 70, 460)], fill=WHITE, w=6)
    for k in range(3):
        y = (t * 900 + k * 640) % 1920
        c.rect(-10, y, W + 10, y + 10, fill=WHITE, w=0)
    title(c, t, "REWIND!", y=200, col=YEL, fg=INK)
    if t > 0.55 * dur: stamp(c, t - 0.55 * dur, "THE ENEMY", y=640, col=RED, fg=WHITE, sz=56)
    c.shake(t, 0.55 * dur, dur=0.25, amp=10)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # meet the emu: it walks in, 6 FT ruler, flaps its tiny wings (can't fly), then zooms off
    c = sky(t, kind="day")
    field(c, t)
    t_stop = 0.25 * dur; t_fly = 0.45 * dur; t_run = 0.72 * dur
    if t < t_stop:
        ex = lerp(1180, 640, ease(t / t_stop)); emu(c, ex, FLOOR, t, walk=(1180 - ex) / 110, flip=True)
    elif t < t_run:
        hp = 0; flap = 0
        if t > t_fly:
            flap = 1
            hp, sq, st = hop(t, t_fly + 0.1, air=0.25, h=40)
            if st == "after": hp, sq, st = hop(t, t_fly + 0.75, air=0.25, h=34)
        emu(c, 640, FLOOR - hp, t, flip=True, flap=flap, mood="angry" if t > t_fly + 1.2 else "normal")
    else:
        u = t - t_run; ex = 640 + 1400 * u * u + 300 * u
        if ex < 1300: emu(c, ex, FLOOR, t, walk=(ex - 640) / 120, run=True, mood="smug")
        dust(c, min(ex, 1100) - 80, FLOOR - 10, t, n=5)
        for k in range(4):
            y = FLOOR - 260 + k * 50; xx = 640 + ((t * 1200 + k * 130) % 400)
            c.rect(xx - 100, y, xx, y + 8, fill=WHITE, w=0)
    if t_stop < t < t_fly + 0.3:                                      # height ruler next to the emu
        u = ease((t - t_stop) / 0.4); top = FLOOR - 330 * u
        c.rect(800, top, 812, FLOOR, fill=YEL, w=4); c.rect(784, top - 6, 828, top + 6, fill=YEL, w=4)
        if u > 0.95: pill(c, t - t_stop - 0.4, "NEARLY 6 FT", 820, 820, col=YEL, fg=INK, sz=36)
    if t_fly + 0.3 < t < t_run: pill(c, t - t_fly - 0.3, "CAN'T FLY", 640, 760, col=WHITE, fg=RED, sz=40)
    if t > t_run: stamp(c, t - t_run, "BUT RUNS!", y=480, col=YEL, fg=INK, sz=60)
    arms = "point" if t < t_fly else ("shrug" if t < t_run else ("flail" if t < t_run + 0.8 else "up"))
    bolto_anim(c, 280, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t_run else "grin")
    title(c, t, "MEET THE EMU", y=200, col=WHITE, fg=INK)
    c.shake(t, t_run, dur=0.3, amp=12)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def farmhouse(c, x, floor):
    c.rect(x - 160, floor - 230, x + 160, floor, fill=(220, 210, 190), w=6)
    c.poly([(x - 190, floor - 226), (x, floor - 340), (x + 190, floor - 226)], fill=(170, 70, 60), w=6)
    c.rect(x - 30, floor - 130, x + 30, floor, fill=(130, 86, 56), w=5)
    for wx in (-100, 100): c.rect(x + wx - 30, floor - 180, x + wx + 30, floor - 120, fill=(190, 220, 240), w=5)

def windmill(c, x, floor, t, spin=1.0):
    c.line([(x - 40, floor), (x, floor - 360)], fill=INK, w=10); c.line([(x + 40, floor), (x, floor - 360)], fill=INK, w=10)
    for j in range(8):
        a = t * 3 * spin + j * math.pi / 4
        c.line([(x, floor - 380), (x + 70 * math.cos(a), floor - 380 + 70 * math.sin(a))], fill=(200, 200, 206), w=10)
    c.ell(x, floor - 380, 12, 12, fill=INK, w=0)

def s4(t, dur):  # WW1 soldier hangs up his army hat, becomes a wheat farmer; then the drought dries everything out
    t_dry = 0.62 * dur
    dry = ease((t - t_dry) / 1.2) if t > t_dry else 0.0
    c = sky(t, kind="day" if t < t_dry else "noon")
    windmill(c, 120, FLOOR - 90, t, spin=1 - dry)
    farmhouse(c, 840, FLOOR - 60)
    field(c, t, dry=dry, cracks=dry)
    # the veteran: walks in wearing a slouch hat, at 0.3 swaps to a farmer cap and waves
    t_farm = 0.3 * dur
    if t < t_farm:
        x = lerp(-80, 560, ease(t / t_farm))
        soldier(c, x, FLOOR, t, walk=(x + 80) / 90, mouth="smile")
    else:
        u = t - t_farm
        arms = "wave" if u < 1.2 else ("pump" if t < t_dry else "cover")
        person(c, 560, FLOOR, t, shirt=(90, 130, 190), pants=(70, 80, 110), hair=(196, 150, 80), style="cap",
               arms=arms, mouth="smile" if t < t_dry else "o")
        if t > t_dry:                                               # sweat drops
            for j in range(2):
                v = (t * 1.5 + j / 2) % 1
                c.ell(530 + j * 60, FLOOR - 290 + 60 * v, 7, 10, fill=(150, 200, 255), w=3)
    pill(c, t - 0.3, "AFTER WW1", 540, 330, col=WHITE, fg=INK, sz=40)
    if t > t_farm: stamp(c, t - t_farm, "WHEAT FARMERS!", y=460, col=YEL, fg=INK, sz=48)
    # Bolto fans himself in the heat
    if t < t_dry: bolto_anim(c, 300, FLOOR, t, arms="talk", talk=True, look=1, mouth="smile")
    else:
        sw = math.sin(t * 14)
        bolto_anim(c, 300, FLOOR, t, arms=((30, 40), (100 + 30 * sw, 90)), talk=True, look=0, mouth="o")
    title(c, t, "WESTERN AUSTRALIA", y=200, col=WHITE, fg=INK)
    if t > t_dry:
        pill(c, t - t_dry, "DROUGHT!", 540, 600, col=(255, 140, 50), fg=WHITE, sz=52)
        for k in range(4):
            y = 700 + k * 70
            c.line([(x_, y + 8 * math.sin(x_ / 40 + t * 6)) for x_ in range(0, 1081, 40)], fill=(255, 236, 200), w=4)
    c.shake(t, t_dry, dur=0.3, amp=12)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # emus arrive on the horizon, more and more; guess with a countdown, then 20,000 floods the field
    c = sky(t, kind="noon")
    farmhouse(c, 900, FLOOR - 60)
    t_cd = 0.3 * dur; step = 0.11 * dur; t_rev = t_cd + 3 * step
    n_vis = 3 + int(30 * ease((t - t_rev) / 1.2)) if t > t_rev else 3 + int(4 * t / t_cd if t < t_cd else 4)
    rnd = random.Random(7)
    for j in range(40):                                             # far emus (behind the wheat)
        if j >= n_vis: break
        row = j % 3; xb = rnd.uniform(-40, 1120); sp = rnd.uniform(0.5, 1.2)
        x = (xb - 60 * t * sp) % 1200 - 60
        emu(c, x, FLOOR - 70 + row * 22, t + j, s=0.3 + 0.05 * row, walk=t * sp * 2 + j * 0.3, flip=True,
            peck=0.8 if (int(t * 1.5 + j) % 3 == 0) else 0.0)
    field(c, t, dry=1.0)
    emu(c, 760, FLOOR, t, s=0.9, flip=True, peck=0.9 if int(t * 2) % 2 else 0.4, mood="smug")       # one up close, eating
    for j in range(3):                                              # wheat bits flying from its beak
        v = (t * 2 + j / 3) % 1
        c.rect(640 - 60 * v + j * 20, FLOOR - 40 - 80 * v + 120 * v * v, 652 - 60 * v + j * 20, FLOOR - 28 - 80 * v + 120 * v * v, fill=WHEAT, w=0)
    if t < t_cd:
        bolto_anim(c, 280, FLOOR, t, arms="talk", talk=True, look=1, mouth="smile")
        title(c, t, "LUNCH TIME", y=200, col=YEL, fg=INK)
        pill(c, t - 0.6, "HOW MANY EMUS?", 540, 340, col=WHITE, fg=RED, sz=40)
    elif t < t_rev:
        arms, mouth = (("point", "o") if int((t - t_cd) / step) % 2 else ("pump", "grin"))
        bolto_anim(c, 280, FLOOR, t, arms=arms, talk=True, look=0, mouth=mouth)
        pill(c, t - 0.6, "COMMENT A GUESS!", 540, 340, col=WHITE, fg=RED, sz=36)
    else:
        hp, sq, st = hop(t, t_rev, air=0.4, h=110)
        bolto_anim(c, 280, FLOOR - hp, t, squash=sq, arms="cover" if st != "after" else "flail", talk=True, look=1,
                   mouth="o", jump=1.0 if st == "air" else 0.0)
        u = t - t_rev
        n = int(20000 * ease(u / 0.8))
        stamp(c, u, f"{n:,}!" if u < 0.8 else "20,000!", y=300, col=YEL, fg=INK, sz=80)
        pill(c, u - 0.6, "ABOUT", 540, 160, col=WHITE, fg=INK, sz=36)
    countdown(c, t, t_cd, step, y=640)
    for k in range(3): c.shake(t, t_cd + k * step, dur=0.15, amp=8)
    c.shake(t, t_rev, dur=0.5, amp=18, zoom=1.0 + 0.2 * ease((t - t_rev) / 0.3) if t > t_rev else 1.0, fx=540, fy=900)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def ammo_box(c, x, floor, s=1.0):
    c.rect(x - 60 * s, floor - 70 * s, x + 60 * s, floor, fill=(110, 120, 80), w=5)
    c.rect(x - 64 * s, floor - 80 * s, x + 64 * s, floor - 62 * s, fill=(90, 98, 64), w=5)
    c.rect(x - 14 * s, floor - 90 * s, x + 14 * s, floor - 80 * s, fill=(60, 60, 60), w=3)

def s6(t, dur):  # "the army!" fanfare... a truck pulls in and only 3 soldiers march out; 2 guns, ammo crates pop in
    c = sky(t, kind="day")
    field(c, t, dry=0.6)
    t_in = 0.28 * dur; t_s = 0.33 * dur; t_g = 0.58 * dur; t_b = 0.78 * dur
    tx = lerp(-320, 260, ease(t / t_in))
    old_truck(c, tx, FLOOR, s=0.9, spin=tx / 50)
    if t < t_in: dust(c, tx - 260, FLOOR - 10, t, n=5, s=1.2)
    if t > t_s:                                                     # three soldiers march out to their spots
        for j, gx in enumerate((560, 680, 800)):
            u = t - t_s - j * 0.25
            if u <= 0: continue
            x = min(gx, 420 + 260 * u)
            walking = x < gx
            soldier(c, x, FLOOR, t, s=0.8, walk=(x - 420) / 80 if walking else None,
                    arms=("down" if walking else ("pump" if t > t_g and j == 1 else "hips")), mouth="line")
    if t > t_g:                                                     # 2 guns pop onto the truck bed
        for j in range(2):
            q = back((t - t_g - j * 0.2) / 0.3)
            if q > 0.05: lewis(c, tx - 170 + j * 140, FLOOR - 108 * 0.9 - 70 * q, FLOOR - 108 * 0.9, s=0.5 * q)
    if t > t_b:                                                     # ammo boxes stack up
        for j in range(3):
            q = back((t - t_b - j * 0.15) / 0.3)
            if q > 0.05: ammo_box(c, 640 + j * 140, FLOOR + 110, s=q)
    hp, sq, st = hop(t, 0.2, air=0.35, h=90)
    arms = "up" if t < t_s else ("point_l" if t < t_b else "shrug")
    bolto_anim(c, 960, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=-1, mouth="grin" if t < t_s else "o",
               jump=1.0 if st == "air" else 0.0)
    title(c, t, "THE ARMY!", y=200, col=(116, 128, 84), fg=WHITE)
    pill(c, t - t_s - 0.4, "3 SOLDIERS", 540, 330, col=WHITE, fg=INK, sz=40)
    pill(c, t - t_g, "2 MACHINE GUNS", 540, 440, col=WHITE, fg=INK, sz=40)
    pill(c, t - t_b, "10,000 BULLETS", 540, 550, col=YEL, fg=INK, sz=40)
    if t > t_b + 0.8: bubble(c, t - t_b - 0.8, "THAT'S IT?", 860, 760, sz=34, tail=1)
    c.shake(t, t_in, dur=0.3, amp=12)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # Nov 2: soldier aims at a flock; on the first shot the emus scatter in every direction; RUDE.
    c = sky(t, kind="day")
    field(c, t, dry=0.4)
    t_aim = 0.25 * dur; t_fire = 0.42 * dur
    soldier(c, 110, FLOOR, t, arms="point" if t < t_fire else "flail", mouth="line" if t < t_fire else "o")
    mx, my = lewis(c, 220, FLOOR - 120, FLOOR, fire=t_fire < t < t_fire + 1.0, t=t)
    if t > t_fire: bullets(c, t, t_fire, t_fire + 1.0, mx, my, n_per_s=6, wob=60)
    flock = [(560, 0.85, 1), (680, 0.85, -1), (800, 0.85, 1), (620, 0.7, -1), (740, 0.7, 1), (860, 0.7, -1)]
    for j, (x0, s, dr) in enumerate(flock):
        if t < t_fire:
            emu(c, x0, FLOOR - (60 if s < 0.8 else 0), t + j, s=s, flip=dr < 0, peck=0.9 if (int(t * 1.3 + j) % 2) else 0.0)
        else:
            u = t - t_fire - 0.08 * j
            dirn = 1 if j % 2 == 0 else -1
            if j in (1, 3): dirn = -1
            x = x0 + dirn * (700 * u + 300 * u * u) if u > 0 else x0
            hp = 0
            if j in (2, 5) and u > 0:
                hp, sq, st = hop(u, 0.0, air=0.45, h=180)
            emu(c, x, FLOOR - (60 if s < 0.8 else 0) - hp, t, s=s, flip=dirn < 0, walk=max(0, u) * 7, run=True,
                mood="shock", jump=1.0 if hp else 0.0)
    if t < t_aim: bolto_anim(c, 990, FLOOR, t, arms="talk", talk=True, look=-1, mouth="smile")
    elif t < t_fire: bolto_anim(c, 990, FLOOR, t, arms="cover", talk=True, look=-1, mouth="o")
    else:
        spin = int((t - t_fire) * 6) % 2 if t < t_fire + 1.2 else 0
        bolto_anim(c, 990, FLOOR, t, arms="flail" if t < t_fire + 1.2 else "hips", talk=True,
                   look=(1 if spin else -1) if t < t_fire + 1.2 else -1, mouth="o" if t < t_fire + 1.2 else "grin")
    title(c, t, "NOV 2, 1932", y=200, col=WHITE, fg=INK)
    if t > t_aim: pill(c, t - t_aim, "FIRST BATTLE", 540, 330, col=(116, 128, 84), fg=WHITE, sz=40)
    if t > t_fire + 0.3 and t < 0.8 * dur: pill(c, t - t_fire - 0.3, "SCATTER!", 640, 560, col=WHITE, fg=RED, sz=44)
    if t > 0.8 * dur: stamp(c, t - 0.8 * dur, "RUDE.", y=520, col=RED, fg=WHITE, sz=70)
    c.shake(t, t_fire, dur=0.4, amp=14)
    c.shake(t, 0.8 * dur, dur=0.25, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # dawn ambush at a dam: gun hidden in a bush, a long line of emus drinks... the gun jams, emus scatter
    c = sky(t, kind="dawn")
    field(c, t, dry=0.5, wheat=False)
    c.ell(700, FLOOR + 140, 330, 70, fill=WATER, w=6)                 # the dam (a pond in front of the floor line)
    for k in range(4):
        x = 520 + k * 110 + 20 * math.sin(t * 2 + k)
        c.rect(x, FLOOR + 120 + (k % 2) * 30, x + 50, FLOOR + 126 + (k % 2) * 30, fill=(170, 210, 245), w=0)
    t_jam = 0.66 * dur; t_fire = t_jam - 0.5
    flee = t > t_jam + 0.4
    rnd = random.Random(2)
    for j in range(9):                                              # a line of emus walking in to drink
        x_goal = 440 + j * 90; s = 0.55 + 0.1 * (j % 2)
        x_in = 1250 + j * 90 - 260 * t
        x = max(x_goal, x_in)
        if flee:
            u = t - t_jam - 0.4 - 0.05 * j
            x = x + max(0, u) * (800 + 60 * j)
            emu(c, x, FLOOR - 20 * (j % 2), t + j, s=s, walk=max(0, u) * 6, run=True, mood="shock")
        else:
            emu(c, x, FLOOR - 20 * (j % 2), t + j, s=s, flip=True, walk=(1250 + j * 90 - x) / 70 if x > x_goal else None,
                peck=0.9 if x <= x_goal and int(t * 1.4 + j) % 2 else 0.0)
    bush(c, 220, FLOOR, 1.3)
    jam = t > t_jam
    mx, my = lewis(c, 300, FLOOR - 110, FLOOR, fire=t_fire < t < t_jam, t=t, jam=jam)
    if t > t_fire: bullets(c, t, t_fire, t_jam, mx, my, n_per_s=5, wob=-40)
    # soldier peeks over the bush, then pops up and bangs the gun
    if not jam: soldier(c, 170, FLOOR - 40, t, arms="down", mouth="line")
    else:
        hp, sq, st = hop(t, t_jam + 0.2, air=0.3, h=40)
        soldier(c, 170, FLOOR - 40 - hp, t, arms="pump", talk=True, mouth="o", jump=1.0 if st == "air" else 0.0)
    bush(c, 120, FLOOR, 1.0)
    # Bolto hides in a bush on the far right... then facepalms
    bolto_anim(c, 960, FLOOR, t, arms="talk" if t < 0.3 * dur else ("point_l" if not jam else "cover"), talk=True,
               look=-1, mouth="smile" if not jam else "o")
    bush(c, 960, FLOOR + 10, 0.85)
    title(c, t, "DAY 3: AMBUSH", y=200, col=WHITE, fg=INK)
    if t > 0.32 * dur: pill(c, t - 0.32 * dur, "1,000+ EMUS", 540, 330, col=WHITE, fg=INK, sz=44)
    if jam: stamp(c, t - t_jam, "JAMMED!", y=520, col=RED, fg=WHITE, sz=70)
    c.shake(t, t_jam, dur=0.4, amp=18, zoom=1.0 + 0.2 * ease((t - t_jam) / 0.25) * (1 - ease((t - t_jam - 1.6) / 0.4)) if jam else 1.0,
            fx=300, fy=1050)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # truck chase: ground scrolls, the truck bounces, the gunner flails, emus pull away; Bolto bounces on the bed
    c = sky(t, kind="noon")
    sc = t * 700
    field(c, t, scroll=sc, dry=0.5)
    t_bad = 0.5 * dur
    bump = abs(math.sin(t * 7)) * 34 * (1.0 if t > 0.25 * dur else 0.4)
    tx = 320; tf = FLOOR - bump
    deck = old_truck(c, tx, tf, s=0.9, spin=sc / 50)
    # gun + gunner on the bed (both bounce higher than the truck)
    jolt = abs(math.sin(t * 7 + 0.6)) * 40
    soldier(c, tx - 80, deck - jolt, t, s=0.75, arms="flail" if t > t_bad else "point", mouth="o" if t > t_bad else "line",
            jump=1.0 if jolt > 20 else 0.0)
    mx, my = lewis(c, tx + 10, deck - 80 - jolt, deck - jolt, s=0.6, fire=t > 0.2 * dur, t=t)
    if t > 0.2 * dur: bullets(c, t, 0.2 * dur, dur, mx, my, n_per_s=6, wob=160)
    # Bolto sits at the back of the bed, legs dangling, bouncing
    bj = abs(math.sin(t * 7 + 1.2)) * 30
    bolto_anim(c, tx - 210, deck + SEAT * 0.9 - bj, t, scale=1, sit=True, arms="cover" if t > t_bad else "talk", talk=True,
               look=1, mouth="o")
    dust(c, tx - 260, FLOOR - 20, t, n=6, s=1.4)
    for j in range(3):                                              # emus run ahead and pull away
        ex = 760 + j * 110 + 240 * ease(max(0, t - 0.3 * dur) / (0.7 * dur))
        emu(c, ex, FLOOR - 20 * (j % 2), t + j, s=0.7, walk=t * 4 + j * 0.3, run=True, mood="smug")
    for k in range(4):
        y = FLOOR - 300 + k * 60; xx = W - ((t * 1500 + k * 260) % (W + 200))
        c.rect(xx, y, xx + 120, y + 8, fill=WHITE, w=0)
    title(c, t, "NEW PLAN!", y=200, col=YEL, fg=INK)
    if t > t_bad: pill(c, t - t_bad, "TOO FAST!", 300, 400, col=WHITE, fg=RED, sz=44)
    if t > t_bad + 0.7: pill(c, t - t_bad - 0.7, "TOO BUMPY!", 760, 520, col=RED, fg=WHITE, sz=44)
    c.camera(sx=0, sy=round(bump / 12) * 6) if t > 0.25 * dur else None
    caption(c, CAP[8], dur, t, y=1480); return c.out()

def tank_emu(c, x, floor, t, s=1.0):
    """An emu riding on cartoon tank treads, wearing a helmet."""
    k = s
    tw, th = 240 * k, 80 * k
    c.rect(x - tw / 2, floor - th, x + tw / 2, floor, fill=(90, 100, 70), w=6, r=36 * k)
    for j in range(5):
        wx = x - tw / 2 + 30 * k + j * (tw - 60 * k) / 4
        c.ell(wx, floor - th / 2, 22 * k, 22 * k, fill=(60, 62, 58), w=4)
        a = -t * 8 + j
        c.line([(wx, floor - th / 2), (wx + 18 * k * math.cos(a), floor - th / 2 + 18 * k * math.sin(a))], fill=(150, 150, 150), w=4)
    hx, hy = emu(c, x, floor - th, t, s=s, mood="smug", walk=None)
    c.rect(hx - 30 * k, hy - 34 * k, hx + 26 * k, hy - 12 * k, fill=(100, 110, 76), w=5, r=12 * k)

def s10(t, dur):  # the major at a podium with a newspaper man; "LIKE TANKS!" bubble; an emu rolls in on tank treads
    c = sky(t, kind="day")
    field(c, t, dry=0.4)
    t_tank = 0.6 * dur
    c.rect(150, FLOOR - 150, 330, FLOOR, fill=(150, 104, 66), w=6)           # podium
    c.rect(130, FLOOR - 170, 350, FLOOR - 140, fill=(176, 124, 80), w=6)
    soldier(c, 240, FLOOR - 160, t, arms="talk" if t < t_tank else "point", talk=t < t_tank + 1.5, mouth="line", tie=(120, 90, 50))
    c.rect(150, FLOOR - 150, 330, FLOOR, fill=(150, 104, 66), w=6)            # podium front over his legs
    c.rect(130, FLOOR - 170, 350, FLOOR - 140, fill=(176, 124, 80), w=6)
    c.rect(220, FLOOR - 120, 260, FLOOR - 40, fill=YEL, w=4)
    bubble(c, t - 0.4, "LIKE TANKS!", 400, 680, sz=40, tail=-1)
    pill(c, t - 0.2, "THE MAJOR", 290, 560, col=(116, 128, 84), fg=WHITE, sz=34)
    if t > t_tank:
        u = t - t_tank; x = lerp(1300, 760, ease(u / 0.9))
        tank_emu(c, x, FLOOR, t, s=0.85)
        if u < 0.9: dust(c, x + 140, FLOOR - 10, t, n=4)
    hp, sq, st = hop(t, t_tank + 1.0, air=0.4, h=100)
    arms = "shrug" if t < t_tank else ("pump" if st in ("air", "land", "after") else "cover")
    bolto_anim(c, 560 if t < t_tank else 520, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=1,
               mouth="grin" if t > t_tank + 1.0 else "o", jump=1.0 if st == "air" else 0.0)
    title(c, t, "THE QUOTE", y=200, col=WHITE, fg=INK)
    if t > t_tank + 0.9: stamp(c, t - t_tank - 0.9, "WITH FEATHERS!", y=400, col=YEL, fg=INK, sz=48)
    c.shake(t, t_tank + 0.9, dur=0.35, amp=16, zoom=1.0 + 0.15 * ease((t - t_tank - 0.9) / 0.3) if t > t_tank + 0.9 else 1.0,
            fx=700, fy=1000)
    caption(c, CAP[9], dur, t, y=1480); return c.out()

def s11(t, dur):  # golden hour: the truck drives off left with sad soldiers; emus wave goodbye; Bolto waves too
    c = sky(t, kind="golden")
    field(c, t, dry=0.4)
    t_go = 0.25 * dur
    tx = 300 - (900 * (t - t_go) ** 1.4 if t > t_go else 0)
    deck = old_truck(c, tx, FLOOR, s=0.9, flip=True, spin=-tx / 50)
    if tx > -400:
        for j, dx in enumerate((-60, 60, 170)):
            soldier(c, tx + dx, deck, t, s=0.7, flip=False, arms="down", mouth="line")
        if t > t_go: dust(c, tx + 300, FLOOR - 10, t, n=5, s=1.3)
    for j, ex in enumerate((780, 900, 1010)):
        hp = 0
        if j == 1: hp, sq, st = hop(t, 0.62 * dur, air=0.4, h=80)
        emu(c, ex, FLOOR - hp, t + j, s=0.8, flip=True, flap=1.0 if j != 1 or t > 0.5 * dur else 0.0,
            mood="smug", peck=0.9 if j == 2 and t > 0.75 * dur else 0.0, jump=1.0 if hp else 0.0)
    bolto_anim(c, 610, FLOOR, t, arms="wave" if t < 0.7 * dur else "shrug", talk=True, look=-1 if t < 0.7 * dur else 0, mouth="grin")
    title(c, t, "ABOUT 1 MONTH", y=200, col=WHITE, fg=INK)
    if t > t_go: pill(c, t - t_go, "BYE, ARMY!", 540, 330, col=WHITE, fg=INK, sz=40)
    if t > 0.62 * dur: stamp(c, t - 0.62 * dur, "BARELY BOTHERED", y=480, col=YEL, fg=INK, sz=46)
    c.shake(t, 0.62 * dur + 0.14 + 0.4, dur=0.25, amp=10)
    caption(c, CAP[10], dur, t, y=1480); return c.out()

def newspaper(c, cx, cy, q, ang_t):
    w, h = 400 * q, 300 * q
    wig = 6 * math.sin(ang_t * 8)
    c.rect(cx - w, cy - h + wig, cx + w, cy + h + wig, fill=(244, 240, 228), w=8)
    if q < 0.85: return
    c.text("THE DAILY NEWS", cx, cy - 230 + wig, 36, fill=INK, sw=0)
    c.rect(cx - 360, cy - 196 + wig, cx + 360, cy - 188 + wig, fill=INK, w=0)
    c.text("EMUS WIN", cx, cy - 120 + wig, 64, fill=INK, sw=0)
    c.text("THE WAR!", cx, cy - 40 + wig, 64, fill=RED, sw=0)
    for j in range(3): c.rect(cx - 360, cy + 30 + j * 40 + wig, cx - 40, cy + 46 + j * 40 + wig, fill=(170, 166, 156), w=0)
    c.rect(cx + 0, cy + 20 + wig, cx + 360, cy + 170 + wig, fill=(214, 206, 186), w=5)
    emu(c, cx + 180, cy + 166 + wig, ang_t, s=0.4, mood="smug")

def fence(c, x0, x1, floor, n_up):
    posts = list(range(int(x0), int(x1) + 1, 120))
    for j, x in enumerate(posts):
        if j >= n_up: break
        c.rect(x - 10, floor - 200, x + 10, floor + 4, fill=(150, 104, 66), w=5)
    if n_up >= len(posts):
        for y in (floor - 170, floor - 120, floor - 70):
            c.line([(x0, y), (x1, y)], fill=(170, 170, 176), w=5)

def s12(t, dur):  # wait what: the newspaper spins in; then a long fence pops up and the emus bump into it
    c = sky(t)
    px.ground(c, FLOOR)
    t_f = 0.55 * dur
    if t < t_f:
        q = back(t / 0.45)
        newspaper(c, 540, 760, q, t)
        bolto_anim(c, 900, FLOOR, t, arms="point_l" if t < 0.3 * dur else "pump", talk=True, look=-1, mouth="grin")
    else:
        u = t - t_f
        for j, ex in enumerate((240, 420, 600)):                     # emus behind the fence
            x = ex + 60 * math.sin(t * 1.6 + j)
            emu(c, x, FLOOR - 50, t + j, s=0.6, walk=t * 1.5 + j, flip=math.cos(t * 1.6 + j) < 0, mood="angry")
        fence(c, 40, 1040, FLOOR, int(u / 0.12))
        hp, sq, st = hop(t, t_f + 1.2, air=0.35, h=80)
        bolto_anim(c, 860, FLOOR - hp, t, squash=sq, arms="point_l" if st == "before" else "pump", talk=True, look=-1,
                   mouth="grin", jump=1.0 if st == "air" else 0.0)
        pill(c, u - 0.6, "LONG FENCES", 540, 380, col=YEL, fg=INK, sz=48)
    title(c, t, "WAIT, WHAT?", y=200, col=YEL, fg=INK)
    c.shake(t, 0.3, dur=0.3, amp=12)
    for k in range(8): c.shake(t, t_f + k * 0.12, dur=0.1, amp=6)
    caption(c, CAP[11], dur, t, y=1480); return c.out()

def s13(t, dur):  # question card: an emu (smug) and a soldier on either side of Bolto
    c = sky(t)
    px.ground(c, FLOOR)
    emu(c, 170, FLOOR, t, s=0.85, flap=1.0 if int(t * 1.5) % 2 else 0.0, mood="smug")
    soldier(c, 920, FLOOR, t, s=0.85, flip=True, arms="hips" if t < 0.6 * dur else "pump", mouth="smile")
    arms = "point" if t < 0.3 * dur else ("shrug" if t < 0.65 * dur else "hips")
    bolto_anim(c, 540, FLOOR, t, arms=arms, talk=True, look=0, mouth="grin")
    if t < 0.3 * dur: stamp(c, t - 0.1, "BE HONEST", y=230, col=YEL, fg=INK, sz=60)
    else: comment_ask(c, t - 0.3 * dur, "EMU", "ARMY", "WHICH TEAM?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[12], dur, t, y=1480); return c.out()

def s14(t, dur):  # outro: BOLTO logo, big Bolto hops while two small emus run laps around him
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.2
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    runners = [(540 + 400 * math.sin(ang + k * math.pi), math.cos(ang + k * math.pi), k) for k in range(2)]
    for x, dpt, k in runners:
        if dpt < 0: emu(c, x, 1080, t + k, s=0.55, walk=t * 4, run=True, flip=math.cos(ang + k * math.pi) < 0, mood="smug")
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, dpt, k in runners:
        if dpt >= 0: emu(c, x, 1160, t + k, s=0.6, walk=t * 4, run=True, flip=math.cos(ang + k * math.pi) < 0, mood="smug")
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1300 - 70 * pp, 540 + 420 * pp, 1300 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1302, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[13], dur, t, y=1540); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

def sfx(put, S, durs, L):
    d = durs
    def rattle(t0, t1, rate=12, g=0.6):
        n = int((t1 - t0) * rate)
        for j in range(n):
            put(L.sq(1100 + 90 * (j % 3), 0.035, 0.25, 0.02), t0 + j / rate, g); put(L.crack() * 0.25, t0 + j / rate, g * 0.6)
    def steps(t0, t1, gap=0.14, g=0.4):
        for j in range(int((t1 - t0) / gap)): put(L.thump() * 0.3, t0 + j * gap, g)
    # s1: wind over the field, machine-gun rattle, emu hops
    t_fire = 0.28 * d[0]
    put(L.wind(d[0]), S[0], 0.3)
    rattle(S[0] + t_fire, S[0] + d[0])
    for j in range(int((d[0] - t_fire) / 0.75) + 1):
        for k in range(3): put(L.jump() * 0.6, S[0] + t_fire + 0.15 + k * 0.18 + j * 0.75 + 0.14, 0.4)
    put(L.jump(), S[0] + t_fire + 0.02, 0.4)
    put(L.thump(), S[0] + 0.65 * d[0], 0.9); put(L.seq([523, 659, 784], 0.1, 0.2), S[0] + 0.65 * d[0] + 0.05, 0.6)
    # s2: rewind zip, moonwalk taps, stamp
    put(L.tone(1600, 300, 0.8, 0.5) * 0.4, S[1] + 0.1, 0.6); put(L.zip_(0.5), S[1] + 0.3, 0.6)
    steps(S[1] + 0.2, S[1] + d[1] - 0.2, gap=0.25, g=0.3)
    put(L.thump(), S[1] + 0.55 * d[1], 0.9); put(L.sq(196, 0.3, 0.2, 0.2), S[1] + 0.55 * d[1], 0.5)
    # s3: emu footsteps, ruler zip, flapping, failed hops, zoom off
    t_stop = 0.25 * d[2]; t_fly = 0.45 * d[2]; t_run = 0.72 * d[2]
    steps(S[2], S[2] + t_stop, gap=0.22, g=0.45)
    put(L.rise(0.4), S[2] + t_stop, 0.5); put(L.ding(), S[2] + t_stop + 0.45, 0.5)
    for j in range(int((t_run - t_fly) / 0.08)): put(L.whoosh(0.06) * 0.5, S[2] + t_fly + j * 0.08, 0.35)
    put(L.jump(), S[2] + t_fly + 0.24, 0.5); put(L.thump(), S[2] + t_fly + 0.5, 0.6)
    put(L.jump(), S[2] + t_fly + 0.89, 0.5); put(L.thump(), S[2] + t_fly + 1.15, 0.6)
    put(L.seq([392, 370, 349], 0.14, 0.18), S[2] + t_fly + 0.4, 0.5)
    put(L.whoosh(0.5), S[2] + t_run, 0.9); steps(S[2] + t_run, S[2] + t_run + 0.6, gap=0.07, g=0.5)
    # s4: windmill creaks, happy ding for the farm, then heat (sizzle rise + sad notes)
    t_farm = 0.3 * d[3]; t_dry = 0.62 * d[3]
    put(L.wind(d[3]), S[3], 0.25)
    steps(S[3], S[3] + t_farm, gap=0.25, g=0.4)
    for j in range(3): put(L.squeak(), S[3] + 0.4 + j * 0.9, 0.4)
    put(L.coin(), S[3] + t_farm, 0.6); put(L.powerup(), S[3] + t_farm + 0.1, 0.4)
    put(L.tone(300, 1200, 1.0, 0.5) * 0.3, S[3] + t_dry, 0.6); put(L.thump(), S[3] + t_dry, 0.8)
    put(L.seq([330, 294, 262], 0.25, 0.14), S[3] + t_dry + 0.3, 0.5)
    # s5: pecking, countdown, reveal: counter blips + rumble of many feet
    t_cd = 0.3 * d[4]; step = 0.11 * d[4]; t_rev = t_cd + 3 * step
    for j in range(int(d[4] / 0.5)): put(L.pop() * 0.5, S[4] + j * 0.5, 0.35)
    put(L.pop(), S[4] + 0.6, 0.7)
    for k in range(3): put(L.sq(880, 0.12, 0.22, 0.1), S[4] + t_cd + k * step, 0.8)
    put(L.sq(1320, 0.3, 0.22, 0.2), S[4] + t_rev, 0.8); put(L.boom(), S[4] + t_rev, 0.6)
    for j in range(8): put(L.blip(), S[4] + t_rev + j * 0.1, 0.6)
    put(L.coin(), S[4] + t_rev + 0.8, 0.7); put(L.rumble(d[4] - t_rev), S[4] + t_rev, 0.5)
    steps(S[4] + t_rev, S[4] + d[4], gap=0.06, g=0.35)
    # s6: truck engine + brakes, fanfare, marching, pops for guns, thuds for crates
    t_in = 0.28 * d[5]; t_s = 0.33 * d[5]; t_g = 0.58 * d[5]; t_b = 0.78 * d[5]
    put(L.seq([523, 659, 784, 1047], 0.12, 0.2), S[5] + 0.1, 0.6)
    put(L.train(t_in) * 0.6, S[5], 0.4); put(L.brakes(0.6), S[5] + t_in - 0.3, 0.4)
    steps(S[5] + t_s, S[5] + t_g, gap=0.2, g=0.5)
    for j in range(2): put(L.pop(), S[5] + t_g + j * 0.2, 0.8)
    for j in range(3): put(L.thump(), S[5] + t_b + j * 0.15, 0.8)
    put(L.seq([392, 330], 0.2, 0.18), S[5] + t_b + 0.8, 0.5)
    # s7: tense tick-tock, rattle, scatter whooshes and feet, RUDE stamp
    t_fire = 0.42 * d[6]
    for j in range(int(t_fire / 0.4)): put(L.sq(660 if j % 2 else 520, 0.05, 0.2, 0.03), S[6] + j * 0.4, 0.5)
    rattle(S[6] + t_fire, S[6] + t_fire + 1.0)
    for j in range(6): put(L.whoosh(0.3), S[6] + t_fire + 0.1 + j * 0.08, 0.4)
    steps(S[6] + t_fire, S[6] + t_fire + 1.4, gap=0.06, g=0.4)
    put(L.jump(), S[6] + t_fire + 0.15, 0.5)
    put(L.thump(), S[6] + 0.8 * d[6], 1.0); put(L.sq(196, 0.35, 0.22, 0.25), S[6] + 0.8 * d[6] + 0.05, 0.6)
    # s8: crickets at dawn, water laps, emu sips, short rattle, JAM clunk + sad trombone, stampede
    t_jam = 0.66 * d[7]
    for j in range(int(d[7] / 0.6)): put(L.cricket(), S[7] + j * 0.6, 0.3)
    for j in range(int(d[7] / 0.9)): put(L.lap(), S[7] + j * 0.9, 0.35)
    for j in range(int(t_jam / 0.35)): put(L.bubble(), S[7] + 1.5 + j * 0.35, 0.3)
    rattle(S[7] + t_jam - 0.5, S[7] + t_jam)
    put(L.crack(), S[7] + t_jam, 0.9); put(L.thump(), S[7] + t_jam, 1.0)
    put(L.seq([392, 370, 349, 294], 0.18, 0.2), S[7] + t_jam + 0.15, 0.6)
    for j in range(3): put(L.thump() * 0.7, S[7] + t_jam + 0.34 + j * 0.2, 0.7)
    steps(S[7] + t_jam + 0.4, S[7] + d[7], gap=0.05, g=0.35)
    # s9: engine, bumps, rattle, emu feet
    put(L.train(d[8]) * 0.6, S[8], 0.4)
    for j in range(int(d[8] / (math.pi / 7))): put(L.thump(), S[8] + j * math.pi / 7, 0.6)
    rattle(S[8] + 0.2 * d[8], S[8] + d[8], rate=8, g=0.4)
    put(L.squeak(), S[8] + 0.5 * d[8], 0.6); put(L.pop(), S[8] + 0.5 * d[8], 0.7); put(L.pop(), S[8] + 0.5 * d[8] + 0.7, 0.7)
    # s10: crowd murmur-ish blips, tank treads rumbling in, stamp + laugh jingle
    t_tank = 0.6 * d[9]
    put(L.pop(), S[9] + 0.4, 0.8)
    put(L.rumble(1.2), S[9] + t_tank, 0.7)
    for j in range(10): put(L.sq(110, 0.05, 0.2, 0.03), S[9] + t_tank + j * 0.09, 0.5)
    put(L.boom(), S[9] + t_tank + 0.9, 0.6); put(L.thump(), S[9] + t_tank + 0.9, 0.9)
    put(L.seq([784, 988, 784, 988, 1175], 0.08, 0.18), S[9] + t_tank + 1.0, 0.5)
    put(L.jump(), S[9] + t_tank + 1.14, 0.5); put(L.thump(), S[9] + t_tank + 1.54, 0.6)
    # s11: truck drives off, sad trombone for the army, smug coin, hop
    t_go = 0.25 * d[10]
    put(L.train(d[10] - t_go) * 0.5, S[10] + t_go, 0.35)
    put(L.seq([392, 370, 349, 330], 0.22, 0.18), S[10] + t_go + 0.2, 0.5)
    for j in range(int(d[10] / 0.3)): put(L.whoosh(0.08) * 0.4, S[10] + j * 0.3, 0.3)
    put(L.jump(), S[10] + 0.62 * d[10] + 0.14, 0.5); put(L.thump(), S[10] + 0.62 * d[10] + 0.54, 0.7)
    put(L.coin(), S[10] + 0.62 * d[10], 0.6)
    # s12: paper spin + slap, fence posts hammered, ding
    t_f = 0.55 * d[11]
    put(L.whoosh(0.4), S[11], 0.7); put(L.thump(), S[11] + 0.3, 0.9); put(L.chime(), S[11] + 0.4, 0.5)
    for k in range(9): put(L.thump(), S[11] + t_f + k * 0.12, 0.8)
    put(L.ding(), S[11] + t_f + 1.1, 0.5); put(L.jump(), S[11] + t_f + 1.34, 0.5)
    # s13: stamp, card pop
    put(L.thump(), S[12] + 0.1, 0.9)
    put(L.pop(), S[12] + 0.3 * d[12], 0.9); put(L.chime(), S[12] + 0.3 * d[12] + 0.1, 0.5)
    # s14: outro landing, emu feet
    put(L.jump(), S[13] + 0.55, 0.6); put(L.thump(), S[13] + 1.09, 0.6)
    steps(S[13], S[13] + d[13], gap=0.12, g=0.25)
