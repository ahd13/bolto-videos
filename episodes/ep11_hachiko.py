"""Episode 11: TRUE STORY - The dog who waited at the station for almost 10 years (Hachiko)
(cold open: 1934, a crowd at Shibuya Station unveils a statue of a dog... and the dog is sitting right there ->
 rewind 10 years -> Professor Ueno gets an Akita puppy -> every evening Hachi meets his train -> May 1925 the professor
 collapses at work and never comes home -> the train arrives, no professor; next day, same spot -> guess how long ->
 9 years, 9 months, 15 days -> people shoo him and splash him -> 1932 newspaper, Japan falls in love -> back to the
 statue: guest of honor -> wait, what? 4 yakitori skewers in his stomach -> 2015 reunion statue -> love or snacks? -> outro)
Facts (checked 2026-12-07):
- Hachiko, Akita, born Nov 1923 near Odate; arrived in Tokyo on 15 Jan 1924 as a gift to Hidesaburo Ueno, a professor
  of agriculture at Tokyo Imperial University. He met Ueno at Shibuya Station at the end of the day. (Wikipedia
  "Hachiko"; nippon.com "Hachiko the faithful dog")
- Ueno died suddenly at work on 21 May 1925 (cerebral haemorrhage). Hachiko kept going to the station until his own
  death: 9 years, 9 months and 15 days. (Wikipedia)
- Many station workers and vendors treated him badly at first; yakitori vendors doused him with water; some fed him.
  (Wikipedia)
- 4 Oct 1932: an Asahi Shimbun article made him famous across Japan. (Wikipedia)
- 21 Apr 1934: bronze statue unveiled at Shibuya Station; Hachiko himself attended. (Wikipedia, Statue of Hachiko)
- Died 8 Mar 1935, aged 11. Four yakitori skewers were found in his stomach; they did not hurt him; the cause of death
  was cancer and heartworm (filaria). (Japan Times, 4 Mar 2011; CBS News 2011)
- 9 Mar 2015: the University of Tokyo unveiled a statue of Hachiko jumping up to greet Professor Ueno. (University of
  Tokyo; Wikipedia)
People are generic pixel characters (no likeness); the real names are only in the narration.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask
from rig import bolto_anim, hop
from people import person
from props import dog, BRONZE, BRONZE_D, BRONZE_L

OUT = "bolto_11_hachiko"
VOICE = [
 "Tokyo, nineteen thirty-four. A crowd unveils a statue of a dog... and the dog is sitting right there, watching!",
 "Wait. Rewind. Ten years earlier.",
 "Professor Ueno, in Tokyo, gets a fluffy Akita puppy. He names him Hachi.",
 "Every evening, Hachi runs to Shibuya Station. The train stops, the professor steps off. Best moment of the day!",
 "Then, May nineteen twenty-five. The professor collapses at work... and never comes home.",
 "The train arrives. No professor. Next day? Hachi is back. Same spot. Same train.",
 "Guess how long he kept coming back. Three... two... one!",
 "Nine years, nine months and fifteen days. Almost ten years!",
 "At first, people shoo him away. Some even splash him with water. Rude!",
 "Then in nineteen thirty-two, a newspaper tells his story... and all of Japan falls in love.",
 "So that statue? It's for him. Hachi is the guest of honor at his own statue!",
 "Wait, what? When he died, they found four yakitori skewers in his stomach. Some vendors fed him snacks!",
 "And in twenty fifteen, Tokyo gave them a reunion: a statue of Hachi jumping into the professor's arms.",
 "So be honest. Did Hachi wait for love... or for the snacks? Team love or team snacks?",
 "Follow Bolto for more true stories!",
]
CAP = [
 "Tokyo, 1934. A crowd unveils a statue of a dog... and the dog is sitting right there, watching!",
 "Wait. Rewind. 10 years earlier.",
 "Professor Ueno, in Tokyo, gets a fluffy Akita puppy. He names him Hachi.",
 "Every evening, Hachi runs to Shibuya Station. The train stops, the professor steps off. Best moment of the day!",
 "Then, May 1925. The professor collapses at work... and never comes home.",
 "The train arrives. No professor. Next day? Hachi is back. Same spot. Same train.",
 "Guess how long he kept coming back. 3... 2... 1!",
 "9 years, 9 months and 15 days. Almost 10 years!",
 "At first, people shoo him away. Some even splash him with water. Rude!",
 "Then in 1932, a newspaper tells his story... and all of Japan falls in love.",
 "So that statue? It's for him. Hachi is the guest of honor at his own statue!",
 "Wait, what? When he died, they found 4 yakitori skewers in his stomach. Some vendors fed him snacks!",
 "And in 2015, Tokyo gave them a reunion: a statue of Hachi jumping into the professor's arms.",
 "So be honest. Did Hachi wait for love... or for the snacks? Team love or team snacks?",
 "Follow Bolto for more true stories!",
]
KEY = {"tokyo,", "1934.", "statue", "dog...", "watching!", "rewind.", "10", "earlier.", "akita", "puppy.", "hachi.",
       "shibuya", "station.", "best", "day!", "1925.", "collapses", "never", "home.", "no", "professor.", "back.",
       "guess", "3...", "2...", "1!", "9", "years,", "months", "15", "days.", "years!", "water.", "rude!", "1932,",
       "newspaper", "love.", "guest", "honor", "what?", "4", "yakitori", "skewers", "snacks!", "2015,", "reunion:",
       "jumping", "arms.", "honest.", "love...", "snacks?", "true", "stories!"}
STILLS = [4.6, 1.2, 3.4, 3.2, 3.6, 3.4, 2.6, 2.6, 2.6, 3.4, 3.4, 3.4, 4.2, 4.0, 1.6]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); PINK = (255, 120, 160)
FLOOR = 1250
PLAT = (168, 160, 150); PLAT_TOP = (196, 188, 176); PLAT_D = (120, 114, 108)
SUIT = (70, 70, 84); PROF_HAIR = (110, 104, 100)

# ---------------- set pieces ----------------
def platform(c, t, roof=True, sign="SHIBUYA"):
    """Station platform seen from the side: canopy with pillars, a sign, the platform edge the train hides behind."""
    if roof:
        c.rect(-10, 250, W + 10, 310, fill=(120, 70, 60), w=6)
        c.rect(-10, 310, W + 10, 330, fill=(90, 52, 46), w=5)
        for x in (70, 1010): c.rect(x - 18, 330, x + 18, 1140, fill=(110, 110, 120), w=5)
        if sign:
            c.line([(440, 330), (440, 380)], fill=INK, w=6); c.line([(640, 330), (640, 380)], fill=INK, w=6)
            sw = c.tw(sign, 36) + 70
            c.rect(540 - sw / 2, 380, 540 + sw / 2, 450, fill=WHITE, w=6, r=8)
            c.text(sign, 540, 416, 36, fill=INK, sw=0)
    c.rect(-10, 1140, W + 10, FLOOR, fill=PLAT_TOP, w=6)
    c.rect(-10, 1150, W + 10, 1166, fill=YEL, w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=PLAT, w=6)
    for k in range(10): c.line([(k * 120 + 40, FLOOR + 20), (k * 120 + 40, px.H)], fill=PLAT_D, w=5)

def train(c, x, t, doors_open=0.0, col=(196, 120, 60), passengers=()):
    """Old train car (side view), left end at x, bottom hidden behind the platform at y=1140."""
    top, bot = 720, 1150
    for cx in (x, x + 760):
        c.rect(cx, top, cx + 740, bot, fill=col, w=7, r=24)
        c.rect(cx, top + 40, cx + 740, top + 70, fill=(240, 220, 170), w=0)
        c.rect(cx + 10, top - 26, cx + 730, top + 4, fill=(90, 90, 100), w=5, r=10)
        for k in range(4):
            wx = cx + 60 + k * 170
            c.rect(wx, top + 100, wx + 110, top + 220, fill=(170, 210, 240), w=6, r=8)
            c.line([(wx + 20, top + 120), (wx + 50, top + 150)], fill=WHITE, w=6)
        dx = cx + 600
        c.rect(dx, top + 90, dx + 110, bot - 10, fill=(60, 50, 60), w=6)
        o = 55 * doors_open
        c.rect(dx, top + 90, dx + 55 - o, bot - 10, fill=lerp_col(col, (0, 0, 0), 0.15), w=5)
        c.rect(dx + 55 + o, top + 90, dx + 110, bot - 10, fill=lerp_col(col, (0, 0, 0), 0.15), w=5)
    c.line([(x + 740, top + 200), (x + 760, top + 200)], fill=INK, w=14)

def lerp_col(a, b, u): return tuple(int(lerp(a[i], b[i], u)) for i in range(3))

def professor(c, x, feet, t, **kw):
    kw.setdefault("shirt", SUIT); kw.setdefault("hair", PROF_HAIR)
    person(c, x, feet, t, tie=(200, 60, 60), glasses=True, **kw)

def pedestal(c, x, floor, h=170, w=200):
    c.rect(x - w / 2, floor - h, x + w / 2, floor, fill=(160, 160, 168), w=6)
    c.rect(x - w / 2 - 16, floor - h - 20, x + w / 2 + 16, floor - h, fill=(190, 190, 198), w=6)
    for k in range(3): c.line([(x - w / 2 + 14, floor - h + 40 + k * 40), (x + w / 2 - 14, floor - h + 40 + k * 40)], fill=(140, 140, 150), w=4)

def statue_dog(c, x, floor, t, s=1.2):
    dog(c, x, floor, t, s=s, pose="sit", col=BRONZE, shade=BRONZE_D, belly=BRONZE_L, inner=BRONZE_D, wag=False, eyes=True)

def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=52):
    q = back(u / 0.3)
    if q <= 0: return
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 64, 540 + wdt / 2 * q, y + 64, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def heart(c, x, y, s, col=PINK):
    c.ell(x - 30 * s, y - 20 * s, 34 * s, 30 * s, fill=col, w=0); c.ell(x + 30 * s, y - 20 * s, 34 * s, 30 * s, fill=col, w=0)
    c.poly([(x - 62 * s, y - 12 * s), (x + 62 * s, y - 12 * s), (x, y + 60 * s)], fill=col, w=0)

def float_hearts(c, t, x, y, n=4, t0=0.0):
    for k in range(n):
        u = (t - t0 - k * 0.35) % 1.6
        if t - t0 - k * 0.35 < 0: continue
        heart(c, x + 40 * math.sin(u * 4 + k), y - u * 220, 0.35 + 0.1 * (k % 2))

def crowd(c, t, xs, cheer=False, seed=2):
    rnd = random.Random(seed)
    for i, x in enumerate(xs):
        sh = rnd.choice([(80, 120, 190), (200, 90, 80), (90, 150, 100), (220, 200, 120), (140, 100, 170), (230, 230, 225)])
        hr = rnd.choice([(40, 32, 30), (70, 50, 36), (30, 30, 34)])
        arms = ("up" if (int(t * 3) + i) % 2 else "pump") if cheer else rnd.choice(["down", "talk", "hips"])
        person(c, x, 1140 + 10, t + i * 0.7, shirt=sh, hair=hr, arms=arms, s=0.8, talk=cheer, mouth="smile",
               style=rnd.choice(["short", "short", "cap", "long"]), flip=x > 540)

def skewer(c, x, y, ang, s=1.0):
    dx, dy = math.cos(ang), math.sin(ang)
    c.line([(x - dx * 120 * s, y - dy * 120 * s), (x + dx * 120 * s, y + dy * 120 * s)], fill=(210, 180, 120), w=10)
    for k in (-1.6, -0.5, 0.6):
        c.ell(x + dx * k * 50 * s, y + dy * k * 50 * s, 26 * s, 24 * s, fill=(170, 100, 60), w=5)
        c.ell(x + dx * k * 50 * s - 6, y + dy * k * 50 * s - 8, 8 * s, 6 * s, fill=(210, 140, 90), w=0)

def news(c, x, y, s, ang_t):
    """Newspaper popping in with a spin (spin is faked by squashing the width)."""
    wq = abs(math.cos(ang_t)) if ang_t < math.pi * 3 else 1.0
    w, h = 300 * s * max(0.08, wq), 380 * s
    c.rect(x - w, y - h, x + w, y + h, fill=(240, 236, 220), w=7)
    if wq < 0.5 or s < 0.6: return
    c.text("1932", x, y - h + 40 * s, 34 * s, fill=INK, sw=0)
    c.rect(x - w + 20, y - h + 70 * s, x + w - 20, y - h + 78 * s, fill=INK, w=0)
    c.text("LOYAL DOG", x, y - h + 130 * s, 44 * s, fill=RED, sw=0)
    c.rect(x - 200 * s, y - 150 * s, x + 200 * s, y + 140 * s, fill=(210, 206, 196), w=5)
    dog(c, x, y + 120 * s, 0.0, s=1.0 * s, pose="sit", wag=False)
    for k in range(4): c.rect(x - w + 30, y + (180 + k * 40) * s, x + w - 30 - (k % 2) * 80, y + (196 + k * 40) * s, fill=(150, 146, 140), w=0)

def countdown(c, t, t0, step=0.55, y=640):
    u = t - t0
    if u < 0: return
    n = 3 - int(u / step)
    if n < 1: return
    v = (u % step) / step
    p = back(v / 0.4)
    c.rect(540 - 150 * p, y - 150 * p, 540 + 150 * p, y + 150 * p, fill=RED, w=10, r=150 * p)
    if p > 0.6: c.text(str(n), 540, y + 4, 150, fill=WHITE, sw=12)

# ---------------- scenes ----------------
def s1(t, dur):  # cold open: crowd, covered statue, cloth flies off at t_rev, the real dog sits beside it
    c = sky(t, kind="day"); platform(c, t)
    crowd(c, t, (190, 330, 470, 610, 750), cheer=t > 2.2)
    sx = 380; t_rev = 2.2
    pedestal(c, sx, FLOOR - 20)
    if t < t_rev:
        c.poly([(sx - 130, FLOOR - 210), (sx + 130, FLOOR - 210), (sx + 70, FLOOR - 470), (sx - 70, FLOOR - 470)], fill=(200, 60, 70), w=6)
        c.rect(sx - 76, FLOOR - 490, sx + 76, FLOOR - 450, fill=(200, 60, 70), w=6, r=16)
    else:
        statue_dog(c, sx, FLOOR - 210, t, 1.3)
        u = t - t_rev
        cy = FLOOR - 470 - 900 * u; cx = sx + 500 * u
        if cy > -200:
            c.rect(cx - 120, cy - 60, cx + 120, cy + 60 + 20 * math.sin(u * 20), fill=(200, 60, 70), w=6, r=20)
        for k in range(14):
            rnd = random.Random(k); ang = rnd.uniform(0, 6.28); sp = rnd.uniform(200, 600)
            x = sx + math.cos(ang) * sp * u; y = FLOOR - 400 + math.sin(ang) * sp * u + 500 * u * u
            if y < FLOOR: c.rect(x - 9, y - 9, x + 9, y + 9, fill=[YEL, RED, GRN, PINK][k % 4], w=0)
    dog(c, 620, FLOOR, t, s=1.2, pose="sit", tongue=t > t_rev + 0.8, look_up=0.3 if t > t_rev else 0)
    title(c, t, "TOKYO, 1934", y=170, col=WHITE)
    if t > t_rev + 0.9:
        c.arrow(620, 840 - 20 * abs(math.sin(t * 6)), 620, 950 - 20 * abs(math.sin(t * 6)), YEL, w=18)
        c.text("THE REAL DOG!", 560, 790, 40, fill=YEL, sw=10)
    arms = "talk" if t < t_rev else ("flail" if t < t_rev + 1.2 else "point_l")
    bolto_anim(c, 880, FLOOR, t, arms=arms, talk=True, look=-1, mouth="o" if t > t_rev else "smile")
    z = 1.0 + 0.3 * ease((t - t_rev - 1.0) / 0.4) if t > t_rev + 1.0 else 1.0
    c.shake(t, t_rev, dur=0.35, amp=16, zoom=z, fx=560, fy=1000)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # REWIND: VHS lines, a clock spinning backwards, calendar years flying 1934 -> 1924, Bolto spins
    c = sky(t)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(176, 118, 86), w=6)
    cx, cy = 540, 760
    c.ell(cx, cy, 230, 230, fill=WHITE, w=10)
    for k in range(12):
        a = k / 12 * 6.283
        c.rect(cx + 196 * math.sin(a) - 8, cy - 196 * math.cos(a) - 8, cx + 196 * math.sin(a) + 8, cy - 196 * math.cos(a) + 8, fill=INK, w=0)
    a1 = -t * 9; a2 = -t * 2
    c.line([(cx, cy), (cx + 170 * math.sin(a1), cy - 170 * math.cos(a1))], fill=INK, w=12)
    c.line([(cx, cy), (cx + 110 * math.sin(a2), cy - 110 * math.cos(a2))], fill=RED, w=16)
    c.ell(cx, cy, 18, 18, fill=INK, w=0)
    yr = 1934 - min(10, int(ease(t / max(0.3, dur - 0.5)) * 10))
    title(c, t, "<< REWIND", y=200, col=WHITE)
    c.rect(340, 1040, 740, 1150, fill=YEL, w=8, r=20); c.text(str(yr), 540, 1096, 64, fill=INK, sw=0)
    for k in range(6):  # VHS tracking lines
        y = (k * 330 + t * 1400) % 1920
        c.rect(-10, y, W + 10, y + 14, fill=(255, 255, 255), w=0)
    flip = int(t * 6) % 2 == 1
    bolto_anim(c, 860, FLOOR, t, arms="flail", talk=True, mouth="o", flip=flip)
    c.shake(t, 0.05, dur=0.3, amp=14)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def house(c, x, floor):
    c.rect(x - 230, floor - 340, x + 230, floor, fill=(236, 220, 196), w=7)
    c.poly([(x - 280, floor - 330), (x + 280, floor - 330), (x + 180, floor - 470), (x - 180, floor - 470)], fill=(70, 70, 90), w=7)
    c.rect(x - 60, floor - 210, x + 60, floor, fill=(150, 100, 70), w=6)
    c.ell(x + 36, floor - 100, 8, 8, fill=YEL, w=4)
    for wx in (x - 160, x + 160):
        c.rect(wx - 50, floor - 270, wx + 50, floor - 170, fill=(170, 210, 240), w=6)
        c.line([(wx, floor - 270), (wx, floor - 170)], fill=INK, w=5)

def garden(c):
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(96, 170, 80), w=6)
    for k in range(12): c.rect(k * 95 + 20, FLOOR + 30 + (k % 3) * 40, k * 95 + 32, FLOOR + 50 + (k % 3) * 40, fill=(70, 140, 60), w=0)

def s3(t, dur):  # Professor's garden: a crate pops open, a puppy hops out, wags, hearts; the professor kneels? (arms out)
    c = sky(t, kind="day"); house(c, 330, FLOOR); garden(c)
    t_pop = 1.0
    bx = 560
    professor(c, 300, FLOOR, t, arms="talk" if t < t_pop else "up", talk=True, mouth="smile" if t > t_pop else "line")
    # crate
    c.rect(bx - 90, FLOOR - 110, bx + 90, FLOOR, fill=(190, 140, 80), w=6)
    for k in range(3): c.line([(bx - 90, FLOOR - 30 - k * 35), (bx + 90, FLOOR - 30 - k * 35)], fill=(150, 104, 56), w=5)
    if t < t_pop:
        lid_y = FLOOR - 120 - (8 * abs(math.sin(t * 18)) if t > 0.4 else 0)
        c.rect(bx - 100, lid_y - 16, bx + 100, lid_y + 4, fill=(170, 120, 64), w=6)
    else:
        u = t - t_pop
        lx = bx + 160 + 260 * u; ly = FLOOR - 140 - 500 * u + 900 * u * u
        if ly < FLOOR + 100: c.rect(lx - 100, ly - 16, lx + 100, ly + 4, fill=(170, 120, 64), w=6)
        hp, sq, st = hop(t, t_pop, air=0.5, h=220)
        px_ = bx + (ease((t - t_pop - 0.14) / 0.5) * -90 if t > t_pop + 0.14 else 0)
        if st in ("before", "crouch"): py = FLOOR - 100
        else: py = FLOOR - hp
        dog(c, px_, py, t, s=0.7, pose="jump" if st == "air" else "stand", flip=True, tongue=st == "after",
            walk=(t * 2.5) if t > t_pop + 1.6 and int(t) % 2 else None)
        if st == "after": float_hearts(c, t, 380, 850, t0=t_pop + 0.8)
    title(c, t - 0.2, "1924", y=200, col=WHITE)
    if t > t_pop + 1.0: stamp(c, t - t_pop - 1.0, "HACHI", y=400, col=YEL, sz=64)
    bolto_anim(c, 880, FLOOR, t, arms="talk" if t < t_pop else ("cover" if t < t_pop + 1.0 else "pump"), talk=True,
               look=-1, mouth="o" if t_pop < t < t_pop + 1.0 else "grin")
    c.shake(t, t_pop, dur=0.25, amp=10)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # golden evening: Hachi runs in, the train slides in and brakes, doors open, professor steps off, Hachi jumps
    c = sky(t, kind="golden");
    t_run = 0.0; t_stop = 2.0; t_off = 2.6; t_jump = 3.4
    a = ease((t - 1.2) / 0.8) if t > 1.2 else 0
    tx = lerp(1200, -40, a) if t < t_stop else -40
    shake_dx = 6 * math.sin(t * 40) if t_stop - 0.3 < t < t_stop else 0
    train(c, tx + shake_dx, t, doors_open=ease((t - t_off + 0.3) / 0.3) if t > t_off - 0.3 else 0)
    platform(c, t)
    # Hachi runs in from the left to wait at x=320
    ra = ease(t / 1.1); hx = lerp(-120, 300, ra)
    hp, sq, st = hop(t, t_jump, air=0.45, h=140)
    if t < 1.1: dog(c, hx, FLOOR, t, s=0.8, walk=hx / 60, tongue=True)
    elif st == "air": dog(c, 330, FLOOR - hp, t, s=0.8, pose="jump", tongue=True)
    else: dog(c, 300 if t < t_jump else 330, FLOOR, t, s=0.8, pose="sit" if t < t_jump else "stand", tongue=t > t_jump)
    if t > t_off:  # professor steps off the train door (door at tx+600..710) and walks to Hachi
        pa = ease((t - t_off) / 0.8); pxp = lerp(615, 470, pa)
        professor(c, pxp, FLOOR, t, flip=True, walk=(615 - pxp) / 90 if pa < 1 else None,
                  arms="wave" if pa >= 1 else "down", mouth="smile")
    if t > t_jump + 0.6: float_hearts(c, t, 400, 900, t0=t_jump + 0.6)
    if t > t_jump + 0.3: stamp(c, t - t_jump - 0.3, "BEST MOMENT!", y=560, col=PINK, fg=WHITE, sz=48)
    else: title(c, t, "EVERY EVENING", y=560, col=WHITE)
    bolto_anim(c, 900, FLOOR, t, arms="point_l" if t < t_jump else "pump", talk=True, look=-1, mouth="grin")
    c.shake(t, t_stop - 0.05, dur=0.25, amp=12)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def office(c):
    c.rect(-10, -10, W + 10, FLOOR, fill=(120, 130, 150), w=0)
    c.rect(150, 300, 540, 640, fill=(190, 205, 225), w=8)
    c.line([(345, 300), (345, 640)], fill=INK, w=8)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(130, 96, 70), w=6)
    for k in range(9): c.line([(k * 130, FLOOR), (k * 130, px.H)], fill=(110, 80, 58), w=5)

def s5(t, dur):  # May 1925, an office: calendar, the professor's hat falls off the desk, the chair spins empty
    c = sky(t, kind="overcast"); office(c)
    t_hit = 1.6
    # calendar
    c.rect(640, 300, 900, 520, fill=WHITE, w=6, r=8); c.rect(640, 300, 900, 360, fill=RED, w=6, r=8)
    c.text("MAY", 770, 330, 30, fill=WHITE, sw=0); c.text("1925", 770, 440, 56, fill=INK, sw=0)
    # desk + chair
    dx = 360
    c.rect(dx - 220, 1010, dx + 220, 1040, fill=(150, 100, 64), w=6)
    for lx in (dx - 200, dx + 180): c.rect(lx, 1040, lx + 22, FLOOR, fill=(120, 80, 50), w=5)
    c.rect(dx - 160, 940, dx - 40, 1010, fill=WHITE, w=5)  # papers
    for k in range(3): c.line([(dx - 145, 960 + k * 16), (dx - 60, 960 + k * 16)], fill=(150, 150, 160), w=4)
    sp = t * 5 if t > t_hit else 0
    cw = 90 * abs(math.cos(sp))
    c.rect(dx + 40 - cw / 2, 1010, dx + 40 + cw / 2, 1080, fill=(90, 60, 50), w=5)
    c.rect(dx + 20, 1080, dx + 60, 1180, fill=(70, 70, 80), w=5); c.rect(dx - 20, 1180, dx + 100, FLOOR, fill=(70, 70, 80), w=5)
    # hat sliding off the desk and falling
    if t < t_hit: hx, hy = dx + 120, 1010
    else:
        u = t - t_hit; hx = dx + 120 + 140 * min(u, 0.5); hy = min(FLOOR, 1010 + 1100 * u * u)
    c.rect(hx - 60, hy - 16, hx + 60, hy, fill=(60, 50, 50), w=5, r=6)
    c.rect(hx - 36, hy - 70, hx + 36, hy - 12, fill=(60, 50, 50), w=5, r=10)
    c.rect(hx - 36, hy - 34, hx + 36, hy - 22, fill=(170, 60, 60), w=0)
    if t > t_hit + 0.8: stamp(c, t - t_hit - 0.8, "NEVER CAME HOME", y=700, col=INK, fg=WHITE, sz=38)
    bolto_anim(c, 860, FLOOR, t, arms="talk" if t < t_hit else "cover", talk=True, look=-1,
               mouth="o" if t > t_hit else "smile")
    t_land = t_hit + math.sqrt(240 / 1100)
    c.shake(t, t_land, dur=0.3, amp=14, zoom=1.0 + 0.12 * ease((t - t_land) / 0.3) if t > t_land else 1.0, fx=540, fy=1000)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # dusk: train passes/opens, nobody; Hachi looks left/right; day counter ticks; next day he walks back in
    c = sky(t, kind="dusk_city")
    t_doors = 0.6; half = dur * 0.5
    train(c, -40, t, doors_open=ease((t - t_doors) / 0.3) if t < half - 0.3 else max(0, 1 - (t - half + 0.3) / 0.3))
    platform(c, t)
    day = 1 + int(max(0, t - half) / 0.35) + (1 if t > half else 0)
    if t < half:
        look = int(t * 1.6) % 2 == 0
        dog(c, 420, FLOOR, t, s=0.9, pose="sit", flip=not look, wag=False, look_up=0.4)
        c.text("?", 520 if look else 320, 900 + 10 * math.sin(t * 8), 70, fill=YEL, sw=10)
        stamp(c, t - 1.0, "NO PROFESSOR", y=560, col=WHITE, fg=INK, sz=44)
    else:
        u = t - half; a = ease(u / 0.9); hx = lerp(-120, 420, a)
        dog(c, hx, FLOOR, t, s=0.9, walk=hx / 60 if a < 1 else None, pose="stand" if a < 1 else "sit", wag=a >= 1, look_up=0.3 if a >= 1 else 0)
        stamp(c, u, f"DAY {day}", y=560, col=YEL, sz=56)
    bolto_anim(c, 880, FLOOR, t, arms="shrug" if t < half else "point_l", talk=True, look=-1, mouth="o" if t < half else "smile")
    c.shake(t, half, dur=0.2, amp=8)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # GUESS: Bolto with a stopwatch vibe, years flicker on a sign, 3-2-1 countdown
    c = sky(t); platform(c, t, sign="HOW LONG?")
    dog(c, 360, FLOOR, t, s=1.0, pose="sit", look_up=0.4, wag=True)
    title(c, t, "GUESS FIRST!", y=200)
    t_cd = max(0.6, dur - 1.9)
    if t < t_cd:
        q = back((t - 0.4) / 0.3)
        if q > 0:
            c.rect(540 - 260 * q, 560, 540 + 260 * q, 700, fill=WHITE, w=8, r=30)
            if q > 0.8: c.text("COMMENT IT!", 540, 632, 40, fill=RED, sw=0)
    countdown(c, t, t_cd, step=0.55, y=700)
    bolto_anim(c, 860, FLOOR, t, arms="point" if t < t_cd else ("pump" if int(t * 4) % 2 else "up"), talk=True, look=-1, mouth="grin")
    for k in range(3): c.shake(t, t_cd + k * 0.55, dur=0.15, amp=8)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # reveal: sky flips day/night/snow quickly (seasons), counters run up, Hachi greys, Bolto jumps on ALMOST 10 YEARS
    kinds = ["day", "night", "overcast", "golden"]
    sp = min(t, 2.0)
    k = kinds[int(sp * 6) % 4] if t < 2.0 else "day"
    c = sky(t, kind=k, snow=(k == "overcast")) if k != "day" else sky(t, kind="day")
    platform(c, t, sign=None)
    yy = min(9, int(ease(t / 2.0) * 9)); mm = min(9, int(ease(t / 2.0) * 9)); dd = min(15, int(ease(t / 2.0) * 15))
    for i, (v, lab) in enumerate(((yy, "YEARS"), (mm, "MONTHS"), (dd, "DAYS"))):
        bx = 210 + i * 330
        c.rect(bx - 140, 520, bx + 140, 720, fill=WHITE, w=7, r=20)
        c.text(str(v), bx, 600, 80, fill=RED, sw=0); c.text(lab, bx, 680, 26, fill=INK, sw=0)
    dog(c, 380, FLOOR, t, s=1.0, pose="sit", grey=ease(t / 2.0), look_up=0.3)
    t_hit = 2.3
    if t > t_hit: stamp(c, t - t_hit, "ALMOST 10 YEARS!", y=300, col=YEL, sz=48)
    else: title(c, t, "THE ANSWER", y=300, col=WHITE)
    hp, sq, st = hop(t, t_hit - 0.14, air=0.45, h=180)
    bolto_anim(c, 860, FLOOR - hp, t, squash=sq, arms="up" if st == "air" else ("cover" if t > t_hit else "talk"),
               jump=1.0 if st == "air" else 0.0, talk=True, look=-1, mouth="o")
    c.shake(t, t_hit, dur=0.3, amp=16)
    c.shake(t, t_hit - 0.14 + 0.45 + 0.14, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # rude people: a commuter waves him off, a vendor throws a bucket of water, Hachi shakes off
    c = sky(t, kind="day"); platform(c, t)
    t_splash = 1.6
    # commuter walks past waving him off
    a = ease(t / 1.4); cx = lerp(-100, 240, a)
    person(c, cx, FLOOR, t, shirt=(90, 110, 160), hair=(40, 32, 30), walk=(cx + 100) / 90 if a < 1 else None,
           arms="point" if a >= 1 else "down", talk=a >= 1, style="cap")
    # vendor with bucket
    vx = 640
    swing = ease((t - t_splash + 0.3) / 0.3) if t > t_splash - 0.3 else 0
    person(c, vx, FLOOR, t, shirt=WHITE, hair=(30, 30, 34), arms=((8, 0), (40 + 90 * swing, 40)), flip=True, mouth="line")
    bxk, byk = vx - 70 - 40 * swing, FLOOR - 140 - 60 * swing
    c.rect(bxk - 34, byk - 40, bxk + 34, byk + 20, fill=(150, 160, 180), w=5)
    dx = 400
    if t > t_splash:
        u = t - t_splash
        for k in range(14):
            rnd = random.Random(k)
            x = bxk - (200 + rnd.uniform(0, 160)) * min(u, 0.5) * 2; y = byk - 40 + (rnd.uniform(-300, -100) * u + 1400 * u * u)
            if y < FLOOR: c.ell(x, y, 14, 18, fill=(140, 200, 255), w=4)
        c.ell(dx, FLOOR - 6, 160 * min(1, u * 2), 16, fill=(140, 200, 255), w=4)
    wet = t > t_splash + 0.2
    shake_x = 10 * math.sin(t * 50) if t_splash + 0.6 < t < t_splash + 1.4 else 0
    dog(c, dx + shake_x, FLOOR, t, s=0.9, pose="sit" if not wet else "stand", flip=False, wag=not wet,
        col=(210, 200, 180) if wet else None or (242, 222, 184))
    if t > t_splash + 1.0: stamp(c, t - t_splash - 1.0, "RUDE!", y=420, col=RED, fg=WHITE, sz=70)
    bolto_anim(c, 900, FLOOR, t, arms="hips" if t > t_splash + 0.6 else "talk", talk=True, look=-1,
               mouth="o" if t > t_splash else "smile")
    c.shake(t, t_splash + 0.15, dur=0.3, amp=14)
    caption(c, CAP[8], dur, t, y=1480); return c.out()

def s10(t, dur):  # 1932 newspaper spins in, hearts fly everywhere, readers react
    c = sky(t, kind="day"); platform(c, t, sign=None)
    q = back(t / 0.5)
    news(c, 470, 680, 0.95 * q, t * 12)
    t_love = 2.4
    for i, x in enumerate((160, 780)):
        person(c, x, FLOOR, t + i, shirt=[(200, 90, 80), (90, 150, 100)][i], hair=(40, 32, 30), s=0.9, flip=i == 1,
               arms="cover" if t > t_love else "talk", mouth="o" if t > t_love else "line", talk=t > t_love)
    if t > t_love:
        for k in range(10):
            u = (t - t_love - k * 0.12)
            if u < 0: continue
            rnd = random.Random(k); hx = rnd.uniform(80, 1000); hy = 1200 - u * 400 - rnd.uniform(0, 200)
            if hy > 150: heart(c, hx + 20 * math.sin(u * 5 + k), hy, 0.4 + 0.1 * (k % 3))
        stamp(c, t - t_love, "JAPAN IN LOVE", y=200, col=PINK, fg=WHITE, sz=48)
    bolto_anim(c, 470, FLOOR, t, arms="point_l" if t < t_love else "pump", talk=True, look=0, mouth="grin")
    c.shake(t, 0.5, dur=0.2, amp=10)
    caption(c, CAP[9], dur, t, y=1480); return c.out()

def s11(t, dur):  # back to 1934: statue revealed, Hachi wears a red ribbon, crowd cheers, Bolto points, confetti
    c = sky(t, kind="day"); platform(c, t)
    crowd(c, t, (150, 270, 590, 730), cheer=True, seed=5)
    sx = 430
    pedestal(c, sx, FLOOR - 20); statue_dog(c, sx, FLOOR - 210, t, 1.3)
    hx = 640
    t_bow = 1.6
    dog(c, hx, FLOOR, t, s=1.1, pose="sit", tongue=True, look_up=0.3)
    c.ell(hx + 30, FLOOR - 100, 22, 18, fill=RED, w=5)  # ribbon on the chest
    c.poly([(hx + 22, FLOOR - 90), (hx + 10, FLOOR - 50), (hx + 30, FLOOR - 66)], fill=RED, w=4)
    c.poly([(hx + 38, FLOOR - 90), (hx + 52, FLOOR - 50), (hx + 32, FLOOR - 66)], fill=RED, w=4)
    for k in range(18):
        rnd = random.Random(k); u = (t + rnd.uniform(0, 2)) % 2
        x = rnd.uniform(40, 1040) + 30 * math.sin(u * 4 + k); y = -40 + u * 700
        c.rect(x - 9, y - 9, x + 9, y + 9, fill=[YEL, RED, GRN, PINK][k % 4], w=0)
    if t < t_bow: title(c, t, "1934", y=200, col=WHITE)
    if t > t_bow: stamp(c, t - t_bow, "GUEST OF HONOR", y=560, col=YEL, sz=48)
    bolto_anim(c, 900, FLOOR, t, arms="talk" if t < t_bow else ("point_l" if t < t_bow + 1.2 else "pump"), talk=True, look=-1, mouth="grin")
    c.shake(t, t_bow, dur=0.25, amp=10, zoom=1.0 + 0.2 * ease((t - t_bow) / 0.3) if t > t_bow else 1.0, fx=560, fy=1000)
    caption(c, CAP[10], dur, t, y=1480); return c.out()

def cart(c, x, floor, t):
    c.rect(x - 160, floor - 230, x + 160, floor - 80, fill=(170, 60, 50), w=6)
    c.rect(x - 180, floor - 420, x + 180, floor - 380, fill=(220, 200, 160), w=6)
    for lx in (x - 160, x + 140): c.rect(lx, floor - 380, lx + 20, floor - 230, fill=(120, 80, 50), w=5)
    c.rect(x - 140, floor - 260, x + 140, floor - 230, fill=(60, 60, 64), w=5)  # grill
    for k in range(3):  # steam
        u = (t * 0.8 + k * 0.33) % 1
        c.ell(x - 80 + k * 80 + 20 * math.sin(u * 6), floor - 280 - u * 160, 18 + 14 * u, 14 + 10 * u, fill=(235, 235, 240), w=0)
    for k in range(2): c.ell(x - 100 + k * 200, floor - 40, 40, 40, fill=(80, 70, 70), w=6)
    c.ell(x + 200, floor - 440, 40, 50, fill=(255, 200, 120), w=5)  # paper lantern
    c.line([(x + 200, floor - 490), (x + 200, floor - 420)], fill=INK, w=4)

def s12(t, dur):  # night: yakitori cart, 4 skewers spin in one by one with a counter, Hachi licks his lips
    c = sky(t, kind="night"); platform(c, t, sign=None)
    cart(c, 300, FLOOR, t)
    dog(c, 620, FLOOR, t, s=1.0, pose="sit", tongue=int(t * 3) % 2 == 0, look_up=0.5, flip=True)
    t0 = 1.2
    n = 0
    for i in range(4):
        u = t - t0 - i * 0.45
        if u < 0: break
        n += 1
        q = back(u / 0.3)
        sx_ = 220 + i * 210; sy_ = 640 + 20 * math.sin(t * 4 + i)
        skewer(c, sx_, sy_, -0.8 + (1 - min(1, u / 0.3)) * 4, 0.8 * q)
    if n and t < t0 + 2.6: c.text(f"x{n}", 540, 420, 90, fill=YEL, sw=12)
    title(c, t, "WAIT, WHAT?", y=200, col=YEL)
    if t > t0 + 2.6: stamp(c, t - t0 - 2.6, "SNACKS!", y=420, col=GRN, fg=WHITE, sz=60)
    bolto_anim(c, 880, FLOOR, t, arms="flail" if t0 < t < t0 + 2.0 else ("talk" if t < t0 else "shrug"), talk=True,
               look=-1, mouth="o" if t > t0 else "smile")
    for i in range(4): c.shake(t, t0 + i * 0.45 + 0.3, dur=0.15, amp=8)
    caption(c, CAP[11], dur, t, y=1480); return c.out()

def campus(c):
    c.rect(-10, 640, W + 10, FLOOR, fill=(196, 160, 130), w=0)
    for k in range(5):
        wx = 60 + k * 210
        c.rect(wx, 720, wx + 120, 880, fill=(150, 190, 220), w=6, r=50)
    c.rect(-10, 630, W + 10, 660, fill=(150, 110, 90), w=5)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(96, 170, 80), w=6)

def s13(t, dur):  # 2015 University campus: a bronze statue of the professor with Hachi jumping up to him; cloth off, hearts
    c = sky(t, kind="day"); campus(c)
    sx = 400; t_rev = 1.0
    c.rect(sx - 240, FLOOR - 100, sx + 240, FLOOR, fill=(160, 160, 168), w=6)
    c.rect(sx - 256, FLOOR - 120, sx + 256, FLOOR - 100, fill=(190, 190, 198), w=6)
    top = FLOOR - 120
    if t > t_rev:
        person(c, sx - 80, top, 0.0, shirt=BRONZE, pants=BRONZE_D, hair=BRONZE_D, skin=BRONZE_L, shoes=BRONZE_D,
               arms=((20, 10), (95, 25)), mouth="smile", glasses=True, tie=BRONZE_D)
        c.rect(sx + 50, top - 92, sx + 110, top, fill=BRONZE_D, w=5, r=10)        # support under the leaping dog
        dog(c, sx + 80, top - 70, 0.0, s=1.0, pose="jump", col=BRONZE, shade=BRONZE_D, belly=BRONZE_L, inner=BRONZE_D,
            wag=False, flip=True, look_up=1.0)
        u = t - t_rev
        cy = top - 300 - 900 * u
        if cy > -200: c.rect(sx - 200 + 300 * u, cy - 60, sx + 40 + 300 * u, cy + 60, fill=(200, 60, 70), w=6, r=20)
        float_hearts(c, t, sx, top - 280, n=5, t0=t_rev + 0.3)
    else:
        c.rect(sx - 200, top - 300, sx + 200, top, fill=(200, 60, 70), w=6, r=30)
        c.ell(sx, top - 300, 60, 40, fill=(200, 60, 70), w=6)
    title(c, t, "2015", y=200, col=WHITE)
    if t > t_rev + 1.0: stamp(c, t - t_rev - 1.0, "REUNION", y=420, col=PINK, fg=WHITE, sz=64)
    bolto_anim(c, 860, FLOOR, t, arms="talk" if t < t_rev else ("cover" if t < t_rev + 2.0 else "wave"), talk=True,
               look=-1, mouth="o" if t_rev < t < t_rev + 2.0 else "smile")
    z = 1.0 + 0.3 * ease((t - t_rev) / 0.5) * (1 - ease((t - t_rev - 2.2) / 0.6)) if t > t_rev else 1.0
    c.shake(t, t_rev, dur=0.3, amp=12, zoom=z, fx=420, fy=900)
    caption(c, CAP[12], dur, t, y=1480); return c.out()

def s14(t, dur):  # LOVE or SNACKS? Hachi in the middle, a heart on one side, a skewer on the other; comment card
    c = sky(t); platform(c, t, sign=None)
    dog(c, 470, FLOOR, t, s=1.1, pose="sit", tongue=True, look_up=0.3, flip=int(t * 1.5) % 2 == 1)
    heart(c, 250, 1000 + 12 * math.sin(t * 5), 0.7)
    skewer(c, 690, 980 + 12 * math.sin(t * 5 + 2), -0.8, 0.7)
    comment_ask(c, t - 0.3, "LOVE", "SNACK", "WHY DID HE WAIT?", y=560)
    bolto_anim(c, 880, FLOOR, t, arms="shrug" if t < 2.0 else "point_l", talk=True, look=-1, mouth="grin", wink=2.6 < t < 3.0)
    caption(c, CAP[13], dur, t, y=1480); return c.out()

def s15(t, dur):  # outro: BOLTO logo, big Bolto hops, Hachi runs circles around him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.2
    dxp = 540 + 380 * math.sin(ang); behind = math.cos(ang) < 0
    def hachi(): dog(c, dxp, 1130, t, s=1.0, walk=t * 3, flip=math.cos(ang) < 0, tongue=True)
    if behind: hachi()
    hp, sq, st = hop(t, 0.4, air=0.45, h=120)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    if not behind: hachi()
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.4 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[14], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]

def sfx(put, S, durs, L):
    rng = L.rng
    crowd_noise = lambda d: L.lp(rng.standard_normal(int(d * L.SR)), 10) * 0.12
    # s1: crowd murmur, drumroll, cloth whoosh, cheer + bark
    put(crowd_noise(durs[0]), S[0], 0.6)
    for k in range(24): put(L.thump() * 0.25, S[0] + 0.8 + k * 0.06, 0.5)
    put(L.whoosh(0.4), S[0] + 2.2, 0.9); put(L.boom() * 0.5, S[0] + 2.2, 0.6); put(L.chime(), S[0] + 2.3, 0.7)
    put(crowd_noise(2.0) * 2, S[0] + 2.3, 0.8)
    put(L.bark(), S[0] + 3.1, 0.9); put(L.bark(), S[0] + 3.35, 0.8)
    # s2: rewind (falling zips + tape squeal)
    put(L.tone(1600, 300, durs[1], 10) * 0.12, S[1], 0.6)
    for k in range(int(durs[1] / 0.12)): put(L.zip_(0.05), S[1] + k * 0.12, 0.5)
    # s3: crate rattles, pop, puppy yips, hearts chime
    for k in range(4): put(L.thump() * 0.4, S[2] + 0.4 + k * 0.15, 0.5)
    put(L.pop(), S[2] + 1.0, 1.0); put(L.jump(), S[2] + 1.14, 0.7); put(L.thump(), S[2] + 1.64, 0.6)
    put(L.bark(), S[2] + 1.8, 0.7); put(L.bark(), S[2] + 2.05, 0.6); put(L.chime(), S[2] + 2.0, 0.6)
    put(L.coin(), S[2] + 2.2, 0.6)
    # s4: paws, train rumble + brakes, station chime, door slide, footsteps, jump, bark
    for k in range(6): put(L.thump() * 0.25, S[3] + k * 0.18, 0.4)
    put(L.train(1.0), S[3] + 1.0, 0.5); put(L.brakes(0.9), S[3] + 1.2, 0.6); put(L.thump(), S[3] + 1.95, 0.7)
    put(L.station_chime(), S[3] + 2.1, 0.6); put(L.whoosh(0.3), S[3] + 2.3, 0.5)
    for k in range(4): put(L.thump() * 0.3, S[3] + 2.6 + k * 0.2, 0.5)
    put(L.jump(), S[3] + 3.4, 0.7); put(L.bark(), S[3] + 3.5, 0.9); put(L.chime(), S[3] + 3.7, 0.6)
    # s5: clock tick, chair squeak, hat falls (whoosh + thump), low sad tone
    for k in range(int(durs[4] / 0.5)): put(L.sq(1800, 0.02, 0.15), S[4] + k * 0.5, 0.4)
    put(L.squeak(), S[4] + 1.6, 0.8); put(L.whoosh(0.3), S[4] + 1.6, 0.5); put(L.thump(), S[4] + 2.07, 0.9)
    put(L.seq([392, 330, 262], 0.18, 0.18), S[4] + 2.4, 0.6)
    # s6: doors, silence, whimper (falling tone), next day paws + ding
    put(L.whoosh(0.3), S[5] + 0.6, 0.5); put(L.station_chime(), S[5] + 0.3, 0.5)
    put(L.tone(900, 600, 0.35, 0.2) * 0.3, S[5] + 1.4, 0.7); put(L.tone(900, 550, 0.4, 0.2) * 0.3, S[5] + 1.9, 0.7)
    h = durs[5] * 0.5
    for k in range(5): put(L.thump() * 0.25, S[5] + h + k * 0.18, 0.4)
    put(L.ding(), S[5] + h + 0.1, 0.6)
    # s7: ticking + countdown beeps + go
    t_cd = max(0.6, durs[6] - 1.9)
    for k in range(int(t_cd / 0.25)): put(L.sq(1500, 0.02, 0.12), S[6] + k * 0.25, 0.4)
    for k in range(3): put(L.sq(660, 0.15, 0.25, 0.1), S[6] + t_cd + k * 0.55, 0.8)
    put(L.sq(1320, 0.3, 0.25, 0.2), S[6] + t_cd + 1.65, 0.8)
    # s8: counters roll, slam, jump
    for k in range(20): put(L.blip(), S[7] + k * 0.1, 0.4)
    put(L.boom(), S[7] + 2.3, 0.8); put(L.powerup(), S[7] + 2.35, 0.6); put(L.jump(), S[7] + 2.3, 0.6); put(L.thump(), S[7] + 2.75, 0.7)
    # s9: footsteps, "hey!" tone, splash, shake-off, buzzer
    for k in range(5): put(L.thump() * 0.3, S[8] + k * 0.28, 0.5)
    put(L.whoosh(0.3), S[8] + 1.4, 0.6); put(L.splash(), S[8] + 1.6, 1.0)
    put(L.lp(rng.standard_normal(int(0.8 * L.SR)), 3) * 0.15, S[8] + 2.2, 0.6)
    put(L.sq(110, 0.4, 0.3, 0.3), S[8] + 2.6, 0.8)
    # s10: paper spin whooshes, thump, hearts (bubbles + chime)
    put(L.whoosh(0.5), S[9] + 0.0, 0.7); put(L.thump(), S[9] + 0.5, 0.7)
    for k in range(10): put(L.bubble(), S[9] + 2.4 + k * 0.12, 0.6)
    put(L.chime(), S[9] + 2.4, 0.7); put(crowd_noise(1.5) * 2, S[9] + 2.4, 0.5)
    # s11: crowd cheer, applause crackle, fanfare
    put(crowd_noise(durs[10]) * 2, S[10], 0.6)
    for k in range(int(durs[10] / 0.07)): put(L.crack() * 0.08, S[10] + k * 0.07, 0.5)
    put(L.seq([523, 659, 784, 1047], 0.1, 0.2), S[10] + 1.6, 0.7); put(L.bark(), S[10] + 2.2, 0.8)
    # s12: sizzling grill, 4 pops + coin counters, slurp
    put(L.lp(rng.standard_normal(int(durs[11] * L.SR)), 2) * 0.05, S[11], 0.6)
    for i in range(4): put(L.whoosh(0.25), S[11] + 1.2 + i * 0.45, 0.5); put(L.coin(), S[11] + 1.5 + i * 0.45, 0.6)
    put(L.tone(300, 700, 0.3, 0.2) * 0.4, S[11] + 3.8, 0.6)
    # s13: drumroll, cloth whoosh, chime, hearts
    for k in range(14): put(L.thump() * 0.25, S[12] + 0.15 + k * 0.06, 0.5)
    put(L.whoosh(0.4), S[12] + 1.0, 0.8); put(L.chime(), S[12] + 1.05, 0.8)
    for k in range(6): put(L.bubble(), S[12] + 1.4 + k * 0.3, 0.6)
    put(L.ding(1568), S[12] + 2.0, 0.6)
    # s14: card pop, two choice blips, ticking
    put(L.pop(), S[13] + 0.3, 0.9); put(L.sq(784, 0.1, 0.2, 0.08), S[13] + 0.75, 0.6); put(L.sq(988, 0.1, 0.2, 0.08), S[13] + 0.9, 0.6)
    put(L.bark(), S[13] + 1.6, 0.7)
    # s15: outro paws + bark
    for k in range(int(durs[14] / 0.2)): put(L.thump() * 0.15, S[14] + k * 0.2, 0.3)
    put(L.bark(), S[14] + 0.6, 0.7); put(L.thump(), S[14] + 1.03, 0.6)
