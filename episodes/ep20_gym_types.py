"""Episode 20: EVERY TYPE OF - Every type of person at the gym
(Grunter: tiny pink dumbbell, HNNNGH!, the whole gym turns -> Mirror Guy: one rep, ten minutes of flexing with his
 reflection -> Phone Guy sits on the machine and scrolls while someone waits 20 minutes ("worst type?") -> January Guy:
 NEW ME! on the treadmill in the snow, then the calendar flips to December and his money flies away -> real study: $70+
 a month, about 4 visits -> guess the price per visit 3-2-1... $17+, a pass was $10 -> plot twist: grunting works,
 tennis players hit 3.8% faster -> ever paid for a gym and skipped it? yes / no -> outro)
Facts (checked 2026-12-10):
- DellaVigna & Malmendier, "Paying Not to Go to the Gym", American Economic Review 96(3), 694-719 (2006): members who
  chose a flat monthly fee of over $70 attended on average 4.3 times per month, a price per expected visit of more than
  $17, even though they could pay $10 per visit with a 10-visit pass.
- Callison, Berg & Slivka, "Grunting in tennis increases ball velocity but not oxygen cost", Journal of Strength and
  Conditioning Research 28(7), 1915-1919 (2014): grunting increased ball velocity 3.8% vs not grunting.
- No real gyms, brands or logos are drawn.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask
from rig import bolto_anim, hop, SEAT
from people import person
from props import dumbbell, barbell, treadmill, weight_machine, phone

OUT = "bolto_20_gym_types"
VOICE = [
 "Every type of gym person. The Grunter: tiniest weight... HNNNGH! Everyone turns.",
 "The Mirror Guy. One rep... then ten minutes of flexing.",
 "The Phone Guy. Takes your machine... and scrolls. Twenty minutes. Worst type?",
 "The January Guy. New year, new me! Goes twice... pays all year.",
 "Real study: people paying over seventy dollars a month went only about four times!",
 "Guess the price per visit. Three, two, one... over seventeen dollars! A pass was ten!",
 "Plot twist: grunting works! Tennis players hit almost four percent faster when they grunt!",
 "Be honest. Ever paid for a gym and skipped it? Yes or no?",
 "Follow Bolto for more!",
]
CAP = [
 "Every type of gym person. The Grunter: tiniest weight... HNNNGH! Everyone turns.",
 "The Mirror Guy. 1 rep... then 10 minutes of flexing.",
 "The Phone Guy. Takes your machine... and scrolls. 20 minutes. Worst type?",
 "The January Guy. New year, new me! Goes twice... pays all year.",
 "Real study: people paying over $70 a month went only about 4 times!",
 "Guess the price per visit. 3, 2, 1... over $17! A pass was $10!",
 "Plot twist: grunting works! Tennis players hit almost 4% faster when they grunt!",
 "Be honest. Ever paid for a gym and skipped it? Yes or no?",
 "Follow Bolto for more!",
]
KEY = {"gym", "grunter:", "tiniest", "hnnngh!", "turns.", "mirror", "guy.", "1", "rep...", "10", "flexing.",
       "phone", "machine...", "scrolls.", "20", "worst", "type?", "january", "new", "me!", "twice...", "all", "year.",
       "real", "study:", "$70", "only", "4", "times!", "guess", "price", "visit.", "3,", "2,", "1...", "$17!",
       "$10!", "plot", "twist:", "grunting", "works!", "tennis", "faster", "4%", "grunt!", "honest.", "skipped",
       "yes", "no?", "more!"}
STILLS = [3.6, 3.4, 3.8, 3.3, 4.0, 4.4, 4.6, 3.5, 2.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
PINK = (255, 130, 190); ORANGE = (255, 150, 70)
WALL = (66, 80, 108); WALL2 = (74, 90, 120); STRIPE = (210, 70, 70); RUB = (52, 54, 64); RUB2 = (44, 46, 56)
FLOOR = 1250
WINS = ((70, 330, 470, 700), (610, 330, 1010, 700))

# ---------------- helpers ----------------
def breath(t): return -1 if (t % 1.6) < 0.8 else 0

def bhand(cx, feet, ang, side, t, sit=False, flip=False):
    """Logical position of Bolto's hand (side -1 = screen-left arm, +1 = right) for arm angles ang, so props can be held."""
    bob = (5 + (0 if (t % 1.6) < 0.8 else -1)) if sit else breath(t)
    shx = (-10.5 if side < 0 else 9.5) * 6; shy = feet + (-22.5 + bob) * 6
    a1, b = ang; a2 = a1 + b
    ex = shx + side * math.sin(math.radians(a1)) * 27.6; ey = shy + math.cos(math.radians(a1)) * 27.6
    hx = ex + side * math.sin(math.radians(a2)) * 25.2; hy = ey + math.cos(math.radians(a2)) * 25.2
    return (cx - hx if flip else cx + hx), hy

def phand(x, feet, ang, side, t, s=1.0):
    """Hand position of people.person (no walk, not flipped) for arm angles ang on `side`."""
    bob = -6 if (t % 1.8) < 0.9 else 0
    top = feet - 205 * s + bob
    sh = (x + side * 40 * s, top + 14 * s); a1, b = ang; a2 = a1 + b
    e = (sh[0] + side * math.sin(math.radians(a1)) * 48 * s, sh[1] + math.cos(math.radians(a1)) * 48 * s)
    return e[0] + side * math.sin(math.radians(a2)) * 44 * s, e[1] + math.cos(math.radians(a2)) * 44 * s

def gym(c, t, sign=True):
    """Gym hall: blue wall with two big windows to the sky, red stripe, rubber floor."""
    (a0, ay0, a1, ay1), (b0, by0, b1, by1) = WINS
    c.rect(-10, -10, W + 10, ay0, fill=WALL, w=0)
    c.rect(-10, ay1, W + 10, FLOOR, fill=WALL, w=0)
    c.rect(-10, ay0, a0, ay1, fill=WALL, w=0); c.rect(a1, ay0, b0, ay1, fill=WALL, w=0); c.rect(b1, ay0, W + 10, ay1, fill=WALL, w=0)
    for k in range(9): c.rect(k * 130 + 20, ay1 + 40, k * 130 + 34, FLOOR, fill=WALL2, w=0)
    for (x0, y0, x1, y1) in WINS:
        c.rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12, fill=None, ol=(220, 224, 232), w=14)
        c.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(220, 224, 232), w=10)
    c.rect(-10, 800, W + 10, 836, fill=STRIPE, w=0)
    c.rect(-10, 836, W + 10, 848, fill=(240, 240, 240), w=0)
    if sign:
        c.rect(460, 730, 620, 786, fill=(30, 34, 44), w=5, r=8)
        c.text("GYM", 540, 759, 34, fill=YEL, sw=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=RUB, w=6)
    for r in range(5):
        y = FLOOR + 50 + r * 120
        c.line([(-10, y), (W + 10, y)], fill=RUB2, w=6)
        for k in range(5):
            xx = (k * 260 + r * 130) % 1300
            c.line([(xx, y), (xx, y + 120)], fill=RUB2, w=6)
    c.rect(-10, FLOOR - 14, W + 10, FLOOR, fill=(36, 38, 46), w=5)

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

def sparkles(c, x, y, t, n=6, r=60, col=YEL):
    for k in range(n):
        a = k / n * 2 * math.pi + t * 3
        rr = r * (0.7 + 0.3 * math.sin(t * 9 + k))
        sx, sy = x + rr * math.cos(a), y + rr * math.sin(a)
        c.rect(sx - 6, sy - 6, sx + 6, sy + 6, fill=col, w=0)

def confetti(c, t, t0, n=40, seed=5, y0=300, cols=None):
    u = t - t0
    if u <= 0: return
    rnd = random.Random(seed)
    cols = cols or (YEL, RED, GRN, BLUE, PINK)
    for k in range(n):
        x = rnd.uniform(40, 1040) + 40 * math.sin(u * 4 + k)
        y = y0 - rnd.uniform(0, 400) + u * rnd.uniform(380, 640)
        if y > FLOOR - 10: continue
        c.rect(x - 9, y - 6, x + 9, y + 6, fill=cols[k % len(cols)], w=0)

def coin(c, x, y, s=1.0, spin=0.0):
    wd = 26 * s * max(0.25, abs(math.cos(spin)))
    c.ell(x, y, wd, 26 * s, fill=YEL, w=5)
    if wd > 14 * s: c.text("$", x, y + 2, 24 * s, fill=(180, 130, 20), sw=0)

def shock(c, x, y, t, t0):
    """'!' marks popping above a head."""
    q = back((t - t0) / 0.2)
    if q <= 0: return
    c.text("!", x - 14, y - 10 * q, 54 * q, fill=YEL, sw=6); c.text("!", x + 16, y - 24 * q, 54 * q, fill=YEL, sw=6)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: Bolto curls a tiny pink dumbbell, HNNNGH!, the strongman and a jogger turn around
    c = sky(t); gym(c, t)
    t_g = 0.42 * dur
    # strongman in the back pressing a huge barbell, silently... until he stops and stares
    sx = 800
    if t < t_g:
        ph = 0.5 + 0.5 * math.sin(t * 3)
        ang = (lerp(20, 160, ph), lerp(110, 0, ph))
    else:
        ang = (20, 110)
    hx, hy = phand(sx, FLOOR, ang, 1, t, 1.15)
    person(c, sx, FLOOR, t, s=1.15, shirt=(90, 110, 200), pants=(40, 44, 60), hair=(30, 24, 22), style="bald",
           arms=(ang, ang), flip=t > t_g + 0.1, mouth="o" if t > t_g else "line")
    barbell(c, sx, hy, 0.95)
    if t > t_g + 0.1: shock(c, sx, FLOOR - 340, t, t_g + 0.1)
    # Bolto with a tiny pink dumbbell doing curls
    bx = 300
    if t < t_g: curl = 0.5 - 0.5 * math.cos(t * 4.5)
    else: curl = ease((t - t_g) / 0.25)
    rarm = (10, 10 + 135 * curl)
    if t > t_g + 0.9: arms = ((8, 0), rarm) if (t * 2) % 2 < 1 else ((60, 80), rarm)
    else: arms = ((8, 0), rarm)
    shake = 5 * math.sin(t * 60) if t_g < t < t_g + 0.8 else 0
    bolto_anim(c, bx + shake, FLOOR, t, arms=arms, talk=True, look=1 if t < t_g else 0,
               mouth="o" if t_g < t < t_g + 0.9 else "grin")
    dx, dy = bhand(bx + shake, FLOOR, rarm, 1, t)
    dumbbell(c, dx, dy, 0.32, col=PINK)
    if t > 0.25 * dur: pill(c, dx + 130, dy - 40, t - 0.25 * dur, "1 KG", PINK, WHITE, 26)
    if t > t_g:
        q = back((t - t_g) / 0.25)
        bubble(c, 330, 840, q, "HNNNGH!!", 50, RED, WHITE, tail=-1)
        for k in range(3):                                   # shout lines
            a = -2.4 + k * 0.5; r0 = 170 + 40 * ((t * 6) % 1)
            c.line([(bx + r0 * math.cos(a), 1000 + r0 * math.sin(a)), (bx + (r0 + 50) * math.cos(a), 1000 + (r0 + 50) * math.sin(a))], fill=YEL, w=10)
    if t < 0.22 * dur: title(c, t, "GYM TYPES", y=200)
    else: title(c, t - 0.22 * dur, "#1 THE GRUNTER", y=200, col=RED, fg=WHITE)
    z = 1.0 + 0.25 * ease((t - t_g) / 0.2) * (1 - ease((t - t_g - 1.0) / 0.4)) if t > t_g else 1.0
    c.shake(t, t_g, dur=0.6, amp=16, zoom=z, fx=420, fy=1000)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

FLEX = ((90, 95), (90, 95))
def mirror(c, x0, y0, x1, y1, t):
    c.rect(x0 - 16, y0 - 16, x1 + 16, y1 + 16, fill=(170, 176, 190), w=8, r=10)
    c.rect(x0, y0, x1, y1, fill=(170, 210, 230), w=4)
    for k in range(3):
        sx = x0 + 60 + k * 70 + ((t * 40) % 40)
        c.line([(sx, y0 + 20), (sx - 60, y0 + 120)], fill=(220, 240, 250), w=10)

def s2(t, dur):  # mirror guy: one curl (REP 1), then flexing with his reflection while a timer races to 10:00
    c = sky(t, kind="golden"); gym(c, t, sign=False)
    MX0, MY0, MX1, MY1 = 80, 400, 560, 1180
    mirror(c, MX0, MY0, MX1, MY1, t)
    t_flex = 0.34 * dur
    bx = 760; rx = 320                     # real Bolto and his reflection (mirror image)
    if t < t_flex:
        curl = 0.5 - 0.5 * math.cos(min(1, t / (t_flex - 0.2)) * 2 * math.pi)
        arms = ((8, 0), (10, 10 + 135 * curl)) if False else ((10, 10 + 135 * curl), (8, 0))
        mouth = "smile"
    else:
        wob = 6 * math.sin(t * 5)
        arms = ((90 + wob, 95), (90 - wob, 95)) if int((t - t_flex) / 1.0) % 2 == 0 else ((90, 95), (150, 10))
        mouth = "grin"
    # reflection: same pose mirrored, standing on the mirror's floor line
    bolto_anim(c, rx, MY1 - 20, t, arms=arms, talk=True, look=1, mouth=mouth, flip=True, wink=t > t_flex + 0.6 and (t % 2) < 0.4)
    bolto_anim(c, bx, FLOOR, t, arms=arms, talk=True, look=-1, mouth=mouth)
    if t < t_flex:
        for (cx, fl, fp) in ((bx, FLOOR, False), (rx, MY1 - 20, True)):
            hx, hy = bhand(cx, fl, arms[0], -1, t, flip=fp)
            dumbbell(c, hx, hy, 0.4)
        pill(c, bx, 860, t - 0.5, "REP 1", WHITE, INK, 30)
    else:
        dumbbell(c, bx + 130, FLOOR - 18, 0.4)                # put down on the floor
        sparkles(c, bx, FLOOR - 190, t, n=8, r=170)
        sparkles(c, rx, MY1 - 210, t + 1, n=6, r=150, col=WHITE)
        k = ease(min(1, (t - t_flex) / (dur - t_flex - 0.5)))
        secs = int(k * 600)
        c.rect(640, 450, 900, 560, fill=(30, 30, 40), w=6, r=10)
        c.text(f"{secs // 60}:{secs % 60:02d}", 770, 506, 40, fill=(255, 90, 90) if secs >= 600 else (120, 255, 140), sw=0)
        c.text("FLEX TIME", 770, 600, 24, fill=WHITE, sw=6)
        bubble(c, rx + 40, 780, back((t - t_flex - 0.4) / 0.3), "LOOKIN GOOD", 24, WHITE, INK, tail=-1)
    title(c, t, "#2 MIRROR GUY", y=200, col=BLUE, fg=WHITE)
    z = 1.0 + 0.2 * ease((t - t_flex) / 0.3) * (1 - ease((t - t_flex - 1.2) / 0.5)) if t > t_flex else 1.0
    c.shake(t, t_flex, dur=0.25, amp=10, zoom=z, fx=540, fy=950)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

HOLD = ((-30, -90), (-30, -90))       # Bolto's hands together in front of his chest

def s3(t, dur):  # phone guy: Bolto sits on the machine scrolling, a guy waits 20 minutes and grows cobwebs
    c = sky(t, kind="dusk_city"); gym(c, t)
    mx = 300; seat = FLOOR - SEAT
    weight_machine(c, mx, FLOOR, seat)
    t_worst = 0.70 * dur
    if t < t_worst:
        bolto_anim(c, mx - 20, FLOOR, t, sit=True, arms=HOLD, talk=True, look=0, mouth="smile")
        hx, hy = bhand(mx - 20, FLOOR, HOLD[0], -1, t, sit=True)
        hx2, _ = bhand(mx - 20, FLOOR, HOLD[1], 1, t, sit=True)
        phone(c, (hx + hx2) / 2, hy - 20, 1.0, t)
        for k in range(2):                                    # scroll flicks
            u = (t * 2 + k * 0.5) % 1
            c.line([(mx - 20 + 40, 1010 - u * 50), (mx - 20 + 40, 990 - u * 50)], fill=WHITE, w=6)
    else:
        bolto_anim(c, mx - 20, FLOOR, t, sit=True, arms="shrug", talk=True, look=1, mouth="o")
        phone(c, mx + 60, seat - 6 - 38, 1.0, t, glow=True)   # phone lying... standing on the pad
    # the guy who needs the machine
    k = ease(min(1, max(0, (t - 0.25 * dur) / (t_worst - 0.25 * dur))))
    wx = 820
    tap = (t * 4) % 1 < 0.5
    arms = "hips" if t < 0.5 * dur else ("cover" if t > t_worst else ((25, 135), (8, 0)))
    person(c, wx, FLOOR, t, shirt=(110, 190, 120), hair=(120, 70, 40), arms=arms, flip=True,
           mouth="o" if t > t_worst else "line")
    if t < t_worst and tap: c.rect(wx - 40, FLOOR - 10, wx - 6, FLOOR, fill=YEL, w=0)
    mins = int(1 + k * 19)
    pill(c, 700, 900, t - 0.25 * dur, f"WAIT: {mins} MIN", (40, 44, 60), WHITE, 24)
    if k > 0.3:                                            # cobwebs grow on the waiting guy
        r = 90 * (k - 0.3) / 0.7
        cx, cy = wx + 40, FLOOR - 250
        for a in range(-30, 61, 30):
            aa = math.radians(a)
            c.line([(cx, cy), (cx + r * math.cos(aa), cy + r * math.sin(aa))], fill=(235, 235, 240), w=3)
        c.line([(cx + r * 0.6 * math.cos(math.radians(a)), cy + r * 0.6 * math.sin(math.radians(a))) for a in range(-30, 61, 30)], fill=(235, 235, 240), w=3)
        c.text("Z", wx + 70, FLOOR - 290 - 20 * math.sin(t * 3), 30, fill=WHITE, sw=6)
    if t > t_worst: stamp(c, t - t_worst, "WORST TYPE?", y=440, col=RED, fg=WHITE, sz=50)
    title(c, t, "#3 PHONE GUY", y=200, col=ORANGE, fg=WHITE)
    z = 1.0 + 0.2 * ease((t - t_worst) / 0.3) * (1 - ease((t - t_worst - 0.9) / 0.4)) if t > t_worst else 1.0
    c.shake(t, t_worst, dur=0.3, amp=14, zoom=z, fx=540, fy=900)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

def calendar(c, x, y, mon, flip=0.0):
    c.rect(x - 90, y - 100, x + 90, y + 100, fill=WHITE, w=6, r=8)
    c.rect(x - 90, y - 100, x + 90, y - 50, fill=RED, w=6, r=8)
    c.text(mon, x, y - 74, 30, fill=WHITE, sw=0)
    for i in range(3):
        for j in range(4): c.rect(x - 70 + j * 36, y - 34 + i * 40, x - 46 + j * 36, y - 14 + i * 40, fill=(210, 210, 220), w=0)
    if flip > 0:                                           # page flying off upward
        c.rect(x - 90, y - 100 - 160 * flip, x + 90, y + 100 - 160 * flip - 160 * flip, fill=(250, 250, 250), w=5, r=8)
    for hx in (x - 50, x + 50): c.rect(hx - 6, y - 112, hx + 6, y - 92, fill=INK, w=0)

def s4(t, dur):  # January guy: snow outside, NEW YEAR NEW ME on the treadmill, then months flip and money flies off
    c = sky(t, kind="overcast", snow=True); gym(c, t)
    tx = 330
    t_off = 0.40 * dur
    k = min(1, max(0, (t - t_off - 0.6) / (dur - t_off - 1.2)))
    mi = 0 if t < t_off + 0.6 else min(11, int(k * 11.99))
    calendar(c, 840, 600, MONTHS[mi])
    if t < t_off:
        top = treadmill(c, tx, FLOOR, t, speed=420, screen="GO!")
        bolto_anim(c, tx - 30, top, t, walk=t * 2.6, run=True, talk=True, look=1, mouth="grin")
        bubble(c, 420, 820, back((t - 0.15 * dur) / 0.3), "NEW YEAR, NEW ME!", 24, YEL, INK, tail=-1)
        pill(c, 840, 980, t - 0.25 * dur, "VISIT 1", GRN, WHITE, 24)
        if t > 0.33 * dur: pill(c, 840, 980, t - 0.33 * dur, "VISIT 2", GRN, WHITE, 24)
    else:
        top = treadmill(c, tx, FLOOR, t, speed=0, dust=k)
        # hops off the treadmill and walks right, then stands while coins fly out of his pocket
        hp, sq, st = hop(t, t_off, air=0.35, h=90)
        if st in ("before", "crouch"):
            bolto_anim(c, tx - 30, top, t, squash=sq, talk=True, look=1, arms="wave")
        elif st == "air":
            a = (t - t_off - 0.14) / 0.35
            fy = lerp(top, FLOOR, a) - hp
            bolto_anim(c, lerp(tx - 30, 560, a), fy, t, squash=sq, jump=1.0, talk=True, look=1, arms="up")
        else:
            a = ease(min(1, (t - t_off - 0.49) / 0.8)); bx = lerp(560, 700, a)
            if a < 1: bolto_anim(c, bx, FLOOR, t, squash=sq, walk=(bx - 560) / 140, talk=True, look=1)
            else:
                bolto_anim(c, bx, FLOOR, t, talk=True, look=-1, arms="cover", mouth="o")
                for j in range(12):                         # one coin flies away per month
                    u = t - (t_off + 0.6) - j * (dur - t_off - 1.2) / 12
                    if 0 < u < 1.0:
                        coin(c, bx + 70 + 300 * u, FLOOR - 100 - 600 * u + 300 * u * u, 1.0, u * 12)
                        if u < 0.5: c.text("-$", bx + 100 + 300 * u, FLOOR - 170 - 600 * u + 300 * u * u, 26, fill=RED, sw=6)
        if mi >= 1: pill(c, 820, 880, t - t_off - 0.7, "VISITS: 2", (40, 44, 60), WHITE, 22)
    title(c, t, "#4 JANUARY GUY", y=200, col=(120, 200, 255), fg=INK)
    if mi == 11: stamp(c, t - (dur - 0.8), "ALL YEAR!", y=400, col=RED, fg=WHITE, sz=54)
    c.shake(t, t_off + 0.49, dur=0.25, amp=12)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # real study: monthly bill $70+ and a month calendar with about 4 check marks; ONLY 4?!
    c = sky(t, kind="day"); px.ground(c, FLOOR, col=(150, 160, 120))
    # gym building in the background (generic)
    c.rect(560, 760, 1060, FLOOR, fill=(200, 196, 210), w=6)
    c.rect(560, 720, 1060, 770, fill=STRIPE, w=6)
    c.text("GYM", 810, 746, 30, fill=WHITE, sw=0)
    c.rect(760, 1030, 860, FLOOR, fill=(60, 66, 90), w=6)
    for wx in (620, 920): c.rect(wx - 40, 840, wx + 60, 960, fill=(170, 210, 240), w=5)
    t_bill = 0.10 * dur; t_cal = 0.45 * dur; t_rev = 0.78 * dur
    q = back((t - t_bill) / 0.3)                          # the bill card
    if q > 0:
        c.rect(300 - 230 * q, 460 - 140 * q, 300 + 230 * q, 460 + 140 * q, fill=WHITE, w=8, r=20)
        if q > 0.8:
            c.text("GYM FEE", 300, 370, 30, fill=INK, sw=0)
            c.text("$70+", 300, 450, 80, fill=RED, sw=0)
            c.text("A MONTH", 300, 540, 30, fill=INK, sw=0)
    q2 = back((t - t_cal) / 0.3)                          # month calendar with check marks
    if q2 > 0:
        cx, cy = 790, 470
        c.rect(cx - 230 * q2, cy - 170 * q2, cx + 230 * q2, cy + 170 * q2, fill=WHITE, w=8, r=20)
        if q2 > 0.8:
            c.rect(cx - 230, cy - 170, cx + 230, cy - 110, fill=BLUE, w=8, r=20)
            c.text("VISITS", cx, cy - 138, 30, fill=WHITE, sw=0)
            cells = [(i, j) for i in range(4) for j in range(7)]
            ticks = {(0, 1), (1, 3), (2, 2), (3, 5)}
            for n, (i, j) in enumerate(cells):
                x0 = cx - 200 + j * 58; y0 = cy - 90 + i * 62
                c.rect(x0, y0, x0 + 46, y0 + 48, fill=(226, 228, 236), w=0)
                if (i, j) in ticks:
                    tk = t_cal + 0.4 + sorted(ticks).index((i, j)) * 0.3
                    p = ease((t - tk) / 0.15)
                    if p > 0: c.line([(x0 + 8, y0 + 26), (x0 + 20, y0 + 26 + 12 * p), (x0 + 20 + 22 * p, y0 + 38 - 34 * p)], fill=GRN, w=10)
    if t > t_rev: stamp(c, t - t_rev, "ONLY ABOUT 4!", y=760, col=YEL, fg=INK, sz=48)
    # Bolto points at the cards, then hops in shock
    hp, sq, st = hop(t, t_rev - 0.1, air=0.4, h=130)
    if st == "before": arms = "point_l" if t < t_cal else "point"
    else: arms = "up" if st == "air" else "flail"
    bolto_anim(c, 330, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="o" if t > t_rev else "smile")
    title(c, t, "REAL GYM STUDY", y=200)
    c.shake(t, t_rev - 0.1 + 0.14 + 0.4, dur=0.25, amp=12)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # guess: 3-2-1 pill, BIG $17+, a $10 pass card, coins rain
    c = sky(t); gym(c, t)
    t3, t2, t1, t_rev = 0.30 * dur, 0.40 * dur, 0.50 * dur, 0.60 * dur
    t_pass = 0.80 * dur
    if t < t3: title(c, t, "PRICE PER VISIT?", y=200)
    elif t < t_rev:
        n = "3" if t < t2 else ("2" if t < t1 else "1")
        tk = t3 if n == "3" else (t2 if n == "2" else t1)
        q = back((t - tk) / 0.2)
        c.rect(540 - 140 * q, 470 - 110 * q, 540 + 140 * q, 470 + 110 * q, fill=RED, w=8, r=60)
        if q > 0.7: c.text(n, 540, 476, 110, fill=WHITE, sw=0)
        title(c, t, "GUESS!", y=200)
    else:
        u = t - t_rev
        q = back(u / 0.3)
        c.rect(540 - 250 * q, 470 - 140 * q, 540 + 250 * q, 470 + 140 * q, fill=YEL, w=10, r=40)
        if q > 0.7: c.text("$17+", 540, 480, 130, fill=INK, sw=0)
        title(c, u - 0.3, "PER VISIT!", y=200, col=RED, fg=WHITE)
        for j in range(14):                                 # coins rain down
            rnd = random.Random(j)
            x = rnd.uniform(80, 1000); y0 = -rnd.uniform(0, 500)
            y = y0 + u * 900
            if y < FLOOR - 26: coin(c, x, y, 0.9, u * 8 + j)
            else: coin(c, x, FLOOR - 26, 0.9, 1.57)
    if t > t_pass:                                         # 10-visit pass card next to the gym fee
        q = back((t - t_pass) / 0.3)
        c.rect(800 - 180 * q, 790 - 80 * q, 800 + 180 * q, 790 + 80 * q, fill=GRN, w=8, r=20)
        if q > 0.8:
            c.text("PASS", 800, 760, 30, fill=WHITE, sw=6)
            c.text("$10", 800, 820, 50, fill=WHITE, sw=6)
    hp, sq, st = hop(t, t_rev - 0.14, air=0.42, h=150)
    arms = "talk" if t < t3 else ("cover" if st == "before" else ("up" if st == "air" else ("point" if t > t_pass else "shrug")))
    bolto_anim(c, 330, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="o" if t > t3 else "smile")
    z = 1.0 + 0.15 * ease((t - t_rev) / 0.25) * (1 - ease((t - t_rev - 0.8) / 0.4)) if t > t_rev else 1.0
    c.shake(t, t_rev, dur=0.3, amp=16, zoom=z, fx=540, fy=800)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def racket(c, hx, hy, ang):
    a = math.radians(ang)
    ex, ey = hx + 70 * math.sin(a), hy - 70 * math.cos(a)
    c.line([(hx, hy), (ex, ey)], fill=(60, 60, 70), w=10)
    cx, cy = hx + 120 * math.sin(a), hy - 120 * math.cos(a)
    c.ell(cx, cy, 44, 44, fill=(240, 240, 230), ol=(230, 60, 60), w=10)
    for d in (-20, 0, 20):
        c.line([(cx + d, cy - 38), (cx + d, cy + 38)], fill=(190, 190, 190), w=3)
        c.line([(cx - 38, cy + d), (cx + 38, cy + d)], fill=(190, 190, 190), w=3)

def s7(t, dur):  # plot twist: tennis court, quiet hit vs grunt hit, speed meter shows +3.8%
    c = sky(t, kind="day")
    CT = 1180
    c.rect(-10, CT, W + 10, px.H + 10, fill=(70, 140, 90), w=6)
    c.rect(-10, CT + 40, W + 10, CT + 52, fill=WHITE, w=0)
    c.rect(-10, 1000, W + 10, CT, fill=(60, 120, 80), w=5)          # back fence
    for k in range(12): c.line([(k * 100, 1000), (k * 100 + 100, CT)], fill=(80, 150, 100), w=3)
    c.rect(920, 980, 940, CT + 70, fill=(200, 200, 205), w=5)        # net post
    c.rect(930, 1060, W + 10, CT + 70, fill=None, ol=WHITE, w=6)
    t_tw = 0.9; t_q = 0.30 * dur; t_g = 0.62 * dur
    fl = CT + 70
    # tennis player swinging (two swings)
    px_ = 640
    sw1 = ease((t - t_q) / 0.25) if t > t_q else 0
    sw2 = ease((t - t_g) / 0.2) if t > t_g else 0
    swing = sw2 if t > t_g - 0.3 else sw1
    wind = 1 - ease(((t_g if t > t_q + 0.6 else t_q) - t) / 0.4) if t < (t_g if t > t_q + 0.6 else t_q) else 0
    a1 = lerp(lerp(40, 150, wind), 100, swing)
    rang = (a1, 30)
    hx, hy = phand(px_, fl, rang, 1, t)
    person(c, px_, fl, t, shirt=WHITE, pants=(40, 60, 120), hair=(160, 100, 60), style="cap", arms=((20, 20), rang),
           mouth="o" if t_g < t < t_g + 0.7 else "line")
    racket(c, hx, hy, lerp(lerp(60, -120, wind), 60, swing))
    for (tt, spd) in ((t_q, 1500), (t_g, 1560)):           # balls flying right
        u = t - tt - 0.12
        if 0 < u < 0.5: c.ell(hx + 60 + spd * u, hy - 60 + 60 * u, 16, 16, fill=(220, 240, 70), w=4)
    if t > t_g: bubble(c, px_ - 30, 820, back((t - t_g) / 0.2), "HNGH!", 40, RED, WHITE, tail=1)
    # speed meter
    def meter(y, lab, val, col, u):
        q = back(u / 0.25)
        if q <= 0: return
        c.rect(540 - 340 * q, y - 50, 540 + 340 * q, y + 50, fill=(30, 34, 44), w=6, r=16)
        if q > 0.8:
            c.text(lab, 315, y, 26, fill=WHITE, sw=0)
            fillw = 400 * val * ease(u / 0.5)
            c.rect(440, y - 20, 440 + fillw, y + 20, fill=col, w=0)
    meter(450, "QUIET", 0.90, (150, 160, 200), t - t_q - 0.2)
    meter(580, "GRUNT", 0.94, YEL, t - t_g - 0.2)
    if t > t_g + 0.7: pill(c, 760, 690, t - t_g - 0.7, "+3.8% FASTER", GRN, WHITE, 32)
    if t < t_tw:
        q = back(t / 0.25)
        c.rect(540 - 360 * q, 300 - 110 * q, 540 + 360 * q, 300 + 110 * q, fill=YEL, w=10, r=24)
        if q > 0.7: c.text("PLOT TWIST!", 540, 304, 64, fill=INK, sw=0)
    else: title(c, t - t_tw, "GRUNTING WORKS", y=200, col=GRN, fg=WHITE)
    # Bolto courtside cheering
    hp, sq, st = hop(t, t_g + 0.6, air=0.4, h=130)
    arms = ("talk" if t < t_g else "point_l") if st == "before" else ("up" if st == "air" else "pump")
    bolto_anim(c, 200, fl - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="o" if t < t_tw else "grin")
    c.shake(t, 0.1, dur=0.3, amp=14, zoom=1.0 + 0.15 * ease(t / 0.2) if t < t_tw else 1.0)
    z = 1.0 + 0.15 * ease((t - t_g) / 0.2) * (1 - ease((t - t_g - 0.7) / 0.4)) if t > t_g else 1.0
    c.shake(t, t_g, dur=0.3, amp=14, zoom=z, fx=640, fy=900)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # question: Bolto sits on a bench with a pizza slice next to the dusty treadmill; YES / NO card
    c = sky(t); gym(c, t, sign=False)
    treadmill(c, 830, FLOOR, t, dust=1.0)
    bx = 420; seat = FLOOR - SEAT
    c.rect(bx - 170, FLOOR - 12, bx + 170, FLOOR, fill=(70, 72, 86), w=5, r=4)          # low padded bench
    c.rect(bx - 160, seat, bx + 160, FLOOR - 8, fill=(200, 60, 60), w=6, r=8)
    bite = int(t * 1.2) % 3
    rarm = (20, 120) if (t % 1.6) < 1.0 else (20, 70)
    arms = ("talk" if t < 0.4 * dur else "shrug") if False else (((8, 0) if t < 0.5 * dur else (55, 75)), rarm)
    bolto_anim(c, bx, FLOOR, t, sit=True, arms=arms, talk=True, look=1, mouth="grin")
    hx, hy = bhand(bx, FLOOR, rarm, 1, t, sit=True)
    c.poly([(hx - 10, hy + 4), (hx + 46, hy - 14), (hx + 12, hy - 70 + 10 * bite)], fill=(240, 190, 90), w=5)
    c.ell(hx + 16, hy - 26, 7, 7, fill=RED, w=0); c.ell(hx + 26, hy - 10, 6, 6, fill=RED, w=0)
    comment_ask(c, t - 0.3, "YES", "NO", "PAID & SKIPPED?", y=560)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # outro: BOLTO logo, big Bolto hops, two dumbbells orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    dbs = [(540 + 380 * math.sin(ang + k * math.pi), 820 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi), k) for k in range(2)]
    for x, y, d, k in dbs:
        if d < 0: dumbbell(c, x, y, 0.7, col=PINK if k else (80, 80, 96))
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d, k in dbs:
        if d >= 0: dumbbell(c, x, y, 0.7, col=PINK if k else (80, 80, 96))
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[8], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]

def sfx(put, S, durs, L):
    d = durs
    # s1: curl squeaks, the big grunt (boom + low buzz), "!" dings, title
    t_g = 0.42 * d[0]
    for k in range(int(t_g / 0.7)): put(L.squeak(), S[0] + 0.35 + k * 0.7, 0.6)
    put(L.boom(), S[0] + t_g, 0.9); put(L.sq(90, 0.7, 0.3, 0.4), S[0] + t_g, 0.7); put(L.crack(), S[0] + t_g, 0.5)
    put(L.ding(1760), S[0] + t_g + 0.12, 0.5); put(L.ding(1980), S[0] + t_g + 0.25, 0.4)
    put(L.pop(), S[0] + 0.25 * d[0], 0.6)
    # s2: one curl squeak, flex sparkle chimes, timer ticks racing
    t_f = 0.34 * d[1]
    put(L.squeak(), S[1] + 0.4, 0.6); put(L.pop(), S[1] + 0.5, 0.6)
    put(L.powerup(), S[1] + t_f, 0.7); put(L.chime(), S[1] + t_f + 0.4, 0.5)
    for k in range(int((d[1] - t_f - 0.5) / 0.15)): put(L.sq(1500, 0.03, 0.1), S[1] + t_f + 0.2 + k * 0.15, 0.35)
    put(L.ding(1320), S[1] + d[1] - 0.5, 0.5)
    # s3: phone taps and swipes, foot taps, snore, stamp slam
    t_w = 0.70 * d[2]
    for k in range(int(t_w / 0.5)): put(L.blip(), S[2] + 0.2 + k * 0.5, 0.35)
    for k in range(int(t_w / 0.25)): put(L.thump() * 0.25, S[2] + 0.1 + k * 0.25, 0.4)
    put(L.whoosh(0.3) * 0.4, S[2] + 0.4 * d[2], 0.4)
    put(L.thump(), S[2] + t_w, 0.9); put(L.crack(), S[2] + t_w + 0.02, 0.6)
    # s4: treadmill hum + running steps, NEW ME jingle, jump off, calendar flips + coin losses, ALL YEAR slam
    t_o = 0.40 * d[3]
    put(L.rumble(t_o) * 0.4, S[3], 0.5)
    for k in range(int(t_o / 0.19)): put(L.thump() * 0.35, S[3] + k * 0.19, 0.45)
    put(L.title_jingle(), S[3] + 0.15 * d[3], 0.5)
    put(L.jump(), S[3] + t_o + 0.1, 0.7); put(L.thump(), S[3] + t_o + 0.49, 0.8)
    for j in range(12):
        tt = t_o + 0.6 + j * (d[3] - t_o - 1.2) / 12
        put(L.whoosh(0.15) * 0.4, S[3] + tt, 0.4); put(L.coin(), S[3] + tt + 0.05, 0.35)
    put(L.thump(), S[3] + d[3] - 0.8, 0.8); put(L.sq(220, 0.3, 0.25, 0.2), S[3] + d[3] - 0.8, 0.5)
    # s5: bill pop, calendar pop, tick pops, shock jump
    put(L.pop(), S[4] + 0.10 * d[4], 0.8); put(L.coin(), S[4] + 0.10 * d[4] + 0.1, 0.5)
    put(L.pop(), S[4] + 0.45 * d[4], 0.8)
    for k in range(4): put(L.ding(1200 + k * 150), S[4] + 0.45 * d[4] + 0.4 + k * 0.3, 0.4)
    t_r = 0.78 * d[4]
    put(L.jump(), S[4] + t_r, 0.7); put(L.thump(), S[4] + t_r + 0.44, 0.8); put(L.crack(), S[4] + t_r, 0.4)
    # s6: countdown beeps, reveal slam + fanfare, coin rain, pass pop
    for f in (0.30, 0.40, 0.50): put(L.sq(660, 0.12, 0.25, 0.08), S[5] + f * d[5], 0.7)
    t_r = 0.60 * d[5]
    put(L.sq(1320, 0.3, 0.25, 0.15), S[5] + t_r, 0.7); put(L.boom(), S[5] + t_r, 0.7)
    put(L.seq([659, 784, 988, 1319, 1568], 0.07, 0.18), S[5] + t_r + 0.1, 0.6)
    for k in range(8): put(L.coin(), S[5] + t_r + 0.3 + k * 0.12, 0.3)
    put(L.pop(), S[5] + 0.80 * d[5], 0.8)
    # s7: twist slam, two racket hits (second with a grunt buzz), meter rises, cheer jump
    put(L.boom(), S[6] + 0.1, 0.9); put(L.seq([988, 784, 988, 1319], 0.08, 0.18), S[6] + 0.25, 0.6)
    t_q = 0.30 * d[6]; t_g = 0.62 * d[6]
    put(L.whoosh(0.25), S[6] + t_q - 0.1, 0.5); put(L.crack(), S[6] + t_q + 0.1, 0.6)
    put(L.rise(0.5), S[6] + t_q + 0.2, 0.3)
    put(L.whoosh(0.25), S[6] + t_g - 0.1, 0.6); put(L.sq(110, 0.35, 0.3, 0.2), S[6] + t_g, 0.6); put(L.crack(), S[6] + t_g + 0.1, 0.8)
    put(L.rise(0.5), S[6] + t_g + 0.2, 0.35); put(L.coin(), S[6] + t_g + 0.7, 0.6)
    put(L.jump(), S[6] + t_g + 0.74, 0.6); put(L.thump(), S[6] + t_g + 1.14, 0.7)
    # s8: card pop, chewing blips
    put(L.pop(), S[7] + 0.3, 0.9); put(L.chime(), S[7] + 0.4, 0.5)
    for k in range(int(d[7] / 0.83)): put(L.bubble(), S[7] + 0.5 + k * 0.83, 0.4)
    # s9: outro landing
    put(L.jump(), S[8] + 0.55, 0.6); put(L.thump(), S[8] + 1.09, 0.6)
