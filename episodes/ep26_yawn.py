"""Episode 26: BRAIN - Why is yawning contagious?
(Bolto yawns once at a bus stop and the whole line yawns back, YAWN ATTACK -> your brain sees a yawn and smashes a big
 COPY button -> test lab: people watch yawn videos, how often do they yawn? guess, 3-2-1 -> 55%! smile videos only 21%
 -> park: his friend yawns back, a stranger just stares, FRIENDSHIP TEST -> three dogs yawn back one by one, counter
 ticks to 21/29 -> night bench: just reading about yawning works, YAWN. YAWN. YAWN. -> did you yawn? yes or no -> outro)
Facts (checked 2026-12-12):
- Contagious yawning: about 40-60% of people are susceptible (Neuroscience for Kids, Univ. of Washington, "Contagious
  Yawning"). Why exactly is still debated (empathy / social bonding, brain cooling...), so the script only says
  "scientists still argue why".
- Robert Provine (American Scientist, 2005, "Yawning"): subjects watching a five-minute series of videotaped yawns
  yawned 55% of the time, versus 21% for a series of smiles. Reading about yawning triggers yawns (30% vs 11% for
  reading about hiccups; 75% counting those tempted to yawn).
- Norscia & Palagi (PLoS ONE, 2011), >100 adults observed for a year: contagious yawning is highest for kin, then
  friends, then acquaintances, lowest for strangers (National Geographic, 2011-12-13).
- Joly-Mascheroni et al. (Birkbeck, Biology Letters 2008): 21 of 29 dogs yawned when a person yawned in front of
  them (National Geographic, "Dogs catch yawns from humans").
- No real brands, logos or people are drawn.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask, big_x, check
from rig import bolto_anim, hop, SEAT
from people import person
from props import dog

OUT = "bolto_26_yawn"
VOICE = [
 "Bolto yawned once at the bus stop... and the whole line yawned back!",
 "Yawns are contagious. Scientists still argue why, but your brain loves to copy them.",
 "In one test, people watched yawn videos. How often did they yawn? Guess! Three, two, one...",
 "Fifty-five percent of the time! Smile videos? Only twenty-one.",
 "Family and friends catch it most. Strangers? Not so much. It's a friendship test!",
 "Even dogs catch it! Twenty-one out of twenty-nine dogs yawned back.",
 "And just reading about yawning can do it. Yawn. Yawn. Yawn.",
 "Be honest. Did you yawn watching this? Yes or no?",
 "Follow Bolto for more!",
]
CAP = [
 "Bolto yawned once at the bus stop... and the whole line yawned back!",
 "Yawns are contagious. Scientists still argue why, but your brain loves to copy them.",
 "In one test, people watched yawn videos. How often did they yawn? Guess! 3, 2, 1...",
 "55% of the time! Smile videos? Only 21%.",
 "Family and friends catch it most. Strangers? Not so much. It's a friendship test!",
 "Even dogs catch it! 21 out of 29 dogs yawned back.",
 "And just reading about yawning can do it. Yawn. Yawn. Yawn.",
 "Be honest. Did you yawn watching this? Yes or no?",
 "Follow Bolto for more!",
]
KEY = {"yawned", "once", "whole", "line", "back!", "contagious.", "argue", "brain", "copy", "test,", "videos",
       "yawns.", "often", "guess!", "3,", "2,", "1...", "55%", "smile", "21%.", "family", "friends.", "strangers?",
       "friendship", "test!", "most.", "catch", "dogs", "21", "29", "reading", "yawn.", "honest.", "yawn", "yes", "no?", "more!"}
STILLS = [0.55, 0.6, 0.8, 0.7, 0.6, 0.85, 0.75, 0.6, 0.4]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
PINK = (246, 150, 180); PINK_D = (214, 104, 140); MOUTH = (120, 36, 50); TONGUE = (230, 110, 120)
FLOOR = 1250
STRETCH = ((158, 30), (158, 30))           # both arms up in a big yawn stretch

# ---------------- helpers ----------------
def pill(c, x, y, u, txt, col=YEL, fg=INK, sz=34):
    q = back(u / 0.25)
    if q <= 0: return
    wd = c.tw(txt, sz) / 2 + 28
    c.rect(x - wd * q, y - 38 * q, x + wd * q, y + 38 * q, fill=col, w=6, r=18)
    if q > 0.8: c.text(txt, x, y, sz, fill=fg, sw=0)

def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    q = back(u / 0.3)
    if q <= 0: return
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def bubble(c, x, y, q, txt, sz=34, col=WHITE, fg=INK, tail=-1):
    if q <= 0: return
    wd = c.tw(txt, sz) / 2 + 36
    c.rect(x - wd * q, y - 50 * q, x + wd * q, y + 50 * q, fill=col, w=6, r=20)
    c.poly([(x - 20, y + 46 * q), (x + 14, y + 46 * q), (x + 40 * tail, y + 90 * q)], fill=col, w=0)
    if q > 0.8: c.text(txt, x, y, sz, fill=fg, sw=0)

def yawn_word(c, x, y, u, sz=34, col=WHITE):
    """'YAWN' that pops above a yawner and floats up while it fades out (u = time since the yawn started)."""
    if u < 0 or u > 1.1: return
    q = back(u / 0.2)
    c.text("YAWN", x + 6 * math.sin(u * 12), y - 40 * u, sz * q, fill=col, sw=6)

def yawning(t, t0, dur=1.0):
    return t0 <= t < t0 + dur

def bolto_yawn(c, x, feet, t, on, scale=1, sit=False, **kw):
    """Bolto with a big yawn when `on`: arms stretched up, eyes shut, a tall open mouth drawn over the sprite mouth."""
    if not on:
        bolto_anim(c, x, feet, t, scale=scale, sit=sit, **kw); return
    kw.pop("arms", None); kw.pop("talk", None); kw.pop("mouth", None)
    bolto_anim(c, x, feet, t, scale=scale, sit=sit, arms=((170, -10), (170, -10)), talk=False, mouth="o", blink=True, **kw)
    my = feet - (168 - (30 if sit else 0)) * scale
    c.ell(x - 3 * scale, my, 14 * scale, 19 * scale, fill=MOUTH, w=4)
    c.ell(x - 3 * scale, my + 9 * scale, 8 * scale, 5 * scale, fill=TONGUE, w=0)

def bus_stop(c, x, floor):
    """Bus-stop pole with a round sign and a small timetable box."""
    c.rect(x - 9, floor - 470, x + 9, floor, fill=(150, 154, 166), w=5)
    c.rect(x - 88, floor - 570, x + 88, floor - 470, fill=(60, 140, 90), w=7, r=14)
    c.rect(x - 74, floor - 556, x + 74, floor - 484, fill=WHITE, w=0, r=8)
    c.text("BUS", x, floor - 518, 20, fill=(60, 140, 90), sw=0)
    c.rect(x - 34, floor - 360, x + 34, floor - 270, fill=YEL, w=5, r=4)
    for k in range(3): c.rect(x - 22, floor - 344 + k * 22, x + 22, floor - 334 + k * 22, fill=INK, w=0)

def pavement(c, top=FLOOR, col=(150, 140, 150)):
    c.rect(-10, top, W + 10, px.H + 10, fill=col, w=6)
    c.rect(-10, top, W + 10, top + 22, fill=(186, 176, 184), w=0)
    for k in range(7): c.line([(k * 170 + 40, top + 22), (k * 170 - 20, px.H)], fill=(126, 118, 128), w=5)

def city_back(c):
    for (x0, x1, h) in ((-20, 160, 380), (180, 300, 520), (760, 900, 440), (920, 1100, 340)):
        c.rect(x0, FLOOR - h, x1, FLOOR, fill=(96, 66, 100), w=6)
        for wy in range(int(FLOOR - h) + 50, FLOOR - 80, 90):
            for wx in range(int(x0) + 30, int(x1) - 40, 70):
                if (wx * 7 + wy) % 3: c.rect(wx, wy, wx + 34, wy + 44, fill=(255, 200, 110), w=4)

def brain(c, x, y, r, t, look=0, mouth="smile", squash=1.0):
    """Cartoon brain buddy: pink lobes with wiggly folds and a face. look = -1 left / 1 right."""
    ry = r * 0.78 * squash
    c.ell(x, y, r, ry, fill=PINK, w=8)
    c.line([(x, y - ry + 10), (x + 8, y - ry * 0.4), (x - 6, y), (x + 4, y + ry * 0.4)], fill=PINK_D, w=8)
    for sx in (-1, 1):
        for k in range(3):
            a0 = 0.6 + k * 0.9
            px0 = x + sx * r * 0.55 * math.cos(a0); py0 = y - ry * 0.55 * math.sin(a0)
            c.arc(px0, py0, r * 0.22, ry * 0.16, 200, 340, fill=PINK_D, w=7)
    blink = (t % 2.9) < 0.12
    for sx in (-0.3, 0.3):
        ex = x + sx * r + look * 10
        if blink: c.rect(ex - 14, y + 6, ex + 14, y + 14, fill=INK, w=0)
        else:
            c.ell(ex, y + 10, 20, 22, fill=WHITE, w=5)
            c.ell(ex + look * 8, y + 12, 9, 11, fill=INK, w=0)
    if mouth == "o": c.ell(x + look * 10, y + ry * 0.6, 16, 18, fill=MOUTH, w=5)
    else: c.arc(x + look * 10, y + ry * 0.48, 28, 18, 20, 160, fill=INK, w=7)

def big_button(c, x, floor, press=0.0, label="COPY"):
    """Red arcade-style push button on a grey pedestal standing on `floor`; press 0..1 pushes it down."""
    c.rect(x - 70, floor - 230, x + 70, floor, fill=(130, 134, 148), w=6)
    c.rect(x - 110, floor - 260, x + 110, floor - 220, fill=(170, 174, 188), w=6, r=8)
    h = 70 * (1 - 0.7 * press)
    c.rect(x - 80, floor - 260 - h, x + 80, floor - 252, fill=RED, w=6, r=24)
    c.rect(x - 60, floor - 252 - h, x + 60, floor - 240 - h, fill=(255, 130, 120), w=0, r=6)
    c.text(label, x, floor - 140, 30, fill=WHITE, sw=6)

def countdown(c, t, x, y, t3, t2, t1):
    if t < t3: return
    n = "3" if t < t2 else ("2" if t < t1 else "1")
    tk = t3 if n == "3" else (t2 if n == "2" else t1)
    q = max(0.1, back((t - tk) / 0.2))
    c.rect(x - 90 * q, y - 85 * q, x + 90 * q, y + 85 * q, fill=RED, w=8, r=36 * q)
    if q > 0.7: c.text(n, x, y + 6, 90, fill=WHITE, sw=0)

def lab(c):
    """Indoor test lab: pale wall, skirting, tiled floor."""
    c.rect(-10, -10, W + 10, FLOOR, fill=(200, 210, 222), w=0)
    for k in range(9): c.line([(k * 130, -10), (k * 130, FLOOR)], fill=(188, 198, 212), w=4)
    c.rect(-10, FLOOR - 30, W + 10, FLOOR, fill=(120, 130, 150), w=5)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(220, 222, 230), w=6)
    for k in range(8): c.line([(k * 150 - 30, FLOOR), (k * 150 - 30, px.H)], fill=(190, 194, 206), w=4)
    for k in range(5): c.line([(-10, FLOOR + 80 + k * 110), (W + 10, FLOOR + 80 + k * 110)], fill=(190, 194, 206), w=4)

def screen(c, x0=230, y0=330, x1=850, y1=760):
    c.rect(x0 - 18, y0 - 18, x1 + 18, y1 + 18, fill=(40, 40, 52), w=7, r=8)
    c.rect(x0, y0, x1, y1, fill=(24, 30, 60), w=0)
    c.rect((x0 + x1) / 2 - 8, y1 + 18, (x0 + x1) / 2 + 8, y1 + 70, fill=(40, 40, 52), w=4)
    return x0, y0, x1, y1

def screen_face(c, cx, cy, t, r=130):
    """Big yawning face on the lab screen: the mouth opens and closes in a slow yawn loop."""
    c.ell(cx, cy, r, r * 1.08, fill=(238, 188, 148), w=6)
    c.rect(cx - r, cy - r * 1.1, cx + r, cy - r * 0.45, fill=(70, 50, 40), w=5, r=40)
    op = 0.5 + 0.5 * math.sin(t * 2.6)
    for sx in (-0.4, 0.4):
        c.rect(cx + sx * r - 20, cy - 10, cx + sx * r + 20, cy - 2, fill=INK, w=0)
    c.ell(cx, cy + r * 0.45, r * 0.24, r * (0.12 + 0.3 * op), fill=MOUTH, w=5)
    c.text("YAWN VIDEO", cx, cy - r - 40, 26, fill=YEL, sw=0)

def tree(c, x, floor, s=1.0, t=0.0):
    c.rect(x - 20 * s, floor - 220 * s, x + 20 * s, floor, fill=(120, 80, 56), w=6)
    sw = 6 * math.sin(t * 1.4 + x)
    c.ell(x + sw, floor - 300 * s, 130 * s, 110 * s, fill=(70, 160, 80), w=7)
    c.ell(x - 50 * s + sw, floor - 340 * s, 60 * s, 50 * s, fill=(100, 190, 100), w=0)

def heart(c, x, y, s=1.0):
    c.ell(x - 14 * s, y - 8 * s, 16 * s, 16 * s, fill=RED, w=0)
    c.ell(x + 14 * s, y - 8 * s, 16 * s, 16 * s, fill=RED, w=0)
    c.poly([(x - 29 * s, y - 2 * s), (x + 29 * s, y - 2 * s), (x, y + 30 * s)], fill=RED, w=0)

def dog_yawn(c, x, floor, s, t, on, flip=True):
    """Sitting dog (facing left when flip); when `on` it lifts its head and opens a big yawn under the snout."""
    dog(c, x, floor, t, s=s, pose="sit", flip=flip, look_up=1 if on else 0, eyes=not on, tongue=False)
    if on:
        d = -1 if flip else 1
        lu = 18
        mx = x + d * 80 * s; my = floor - (134 + lu) * s
        c.ell(mx, my, 20 * s, 15 * s, fill=MOUTH, w=4)
        c.ell(mx, my + 6 * s, 10 * s, 5 * s, fill=TONGUE, w=0)
        for ex in (42, 50):                                         # squeezed-shut eye
            pass
        c.rect(x + d * 40 * s - 6 * s, floor - (128 + 36 + lu) * s, x + d * 52 * s + 6 * s, floor - (128 + 32 + lu) * s,
               fill=(30, 30, 36), w=0)

def street_lamp(c, x, floor, t):
    c.rect(x - 10, floor - 560, x + 10, floor, fill=(60, 62, 74), w=5)
    c.rect(x - 10, floor - 570, x + 110, floor - 550, fill=(60, 62, 74), w=5)
    c.rect(x + 70, floor - 560, x + 130, floor - 520, fill=(255, 230, 140), w=5)
    gl = 1 + 0.04 * math.sin(t * 9)                                 # warm pool of light on the pavement
    c.ell(x + 100, floor + 40, 230 * gl, 34 * gl, fill=(150, 140, 120), w=0)
    for k in range(4):                                              # little glow rays around the bulb
        a = k / 4 * math.pi + 0.2
        c.line([(x + 100 + 50 * math.cos(a), floor - 510 + 50 * math.sin(a)),
                (x + 100 + 74 * gl * math.cos(a), floor - 510 + 74 * gl * math.sin(a))], fill=(255, 230, 140), w=6)

def bench(c, x, floor, part="back"):
    """Park bench; seat top at floor - SEAT (Bolto sits with sit=True). 'back' = backrest + legs, 'front' = seat slat."""
    seat = floor - SEAT
    if part == "back":
        c.rect(x - 170, seat - 140, x + 170, seat - 100, fill=(160, 104, 62), w=6, r=6)
        c.rect(x - 170, seat - 80, x + 170, seat - 40, fill=(160, 104, 62), w=6, r=6)
        for dx in (-150, 150):
            c.rect(x + dx - 9, seat - 150, x + dx + 9, floor, fill=(60, 62, 74), w=5)
    else:
        c.rect(x - 190, seat - 4, x + 190, seat + 22, fill=(180, 120, 74), w=6, r=6)

def book(c, x, y, ang=0.0, s=1.0, title_txt="YAWNS"):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    def R(px_, py): return (x + (px_ * ca - py * sa) * s, y + (px_ * sa + py * ca) * s)
    c.poly([R(-70, -50), R(70, -50), R(70, 50), R(-70, 50)], fill=(80, 120, 220), w=6)
    c.line([R(0, -50), R(0, 50)], fill=INK, w=5)
    if abs(ang) < 4: c.text(title_txt, x, y, 20 * s, fill=YEL, sw=0)

# ---------------- scenes ----------------
CROWD = [  # x, shirt, hair, style, glasses, tie
    (380, (90, 170, 220), (40, 32, 30), "short", False, None),
    (560, (230, 120, 60), (200, 150, 70), "long", False, None),
    (740, (120, 200, 110), (30, 26, 24), "cap", True, None),
    (920, (240, 240, 235), (90, 90, 96), "bald", False, (200, 60, 60)),
]

def crowd(c, t, starts, ydur=0.95):
    for i, ((x, shirt, hair, style, gl, tie), t0) in enumerate(zip(CROWD, starts)):
        on = yawning(t, t0, ydur)
        person(c, x, FLOOR, t, shirt=shirt, hair=hair, style=style, glasses=gl, tie=tie,
               arms=STRETCH if on else "down", mouth="yawn" if on else ("o" if t > t0 + ydur else "line"))
        yawn_word(c, x, FLOOR - 340 - 60 * (i % 2), t - t0, 30)

def s1(t, dur):  # hook: Bolto yawns at the bus stop, the whole line yawns back one after another
    c = sky(t); city_back(c); pavement(c)
    bus_stop(c, 984, FLOOR)
    t_y = 0.06 * dur
    starts = [0.30 * dur + i * 0.13 * dur for i in range(4)]
    bolto_yawn(c, 170, FLOOR, t, yawning(t, t_y, 1.1), arms="talk" if t < starts[-1] else "shrug", talk=True,
               mouth="grin", look=1)
    yawn_word(c, 170, FLOOR - 360, t - t_y, 40, YEL)
    crowd(c, t, starts)
    title(c, t - 0.1, "YAWN ATTACK!", y=200)
    for s in starts: c.shake(t, s, dur=0.15, amp=6)
    t_end = starts[-1] + 0.3
    if t > t_end: stamp(c, t - t_end, "EVERYONE!", y=420, col=RED, fg=WHITE, sz=56)
    z = 1.0 + 0.15 * ease((t - t_end) / 0.3) if t > t_end else 1.0
    c.shake(t, t_end, dur=0.3, amp=12, zoom=z, fx=540, fy=1000)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # your brain sees a yawn and smashes the big COPY button; Bolto yawns
    c = sky(t); pavement(c)
    t_see = 0.15 * dur; t_press = 0.55 * dur
    person(c, 190, FLOOR, t, shirt=(230, 120, 60), hair=(200, 150, 70), style="long",
           arms=STRETCH if t < t_press else "down", mouth="yawn" if t < t_press else "smile")
    bob = 8 * math.sin(t * 3)
    hit = yawning(t, t_press - 0.12, 0.3)
    brain(c, 560, 560 + bob, 150, t, look=-1 if t < t_press - 0.3 else 1, mouth="o" if hit else "smile",
          squash=0.85 if hit else 1.0)
    if t > t_see:
        q = ease((t - t_see) / 0.3)
        c.arrow(250, 780, 250 + 160 * q, 780 - 120 * q, YEL, w=14)
        pill(c, 200, 840, t - t_see, "SEE IT", YEL, INK, 28)
    press = 1.0 if t_press < t < t_press + 0.25 else (0.0 if t < t_press else 0.4)
    if t > t_press - 0.35:                                          # a pink "hand" slams down on the button
        u = ease((t - (t_press - 0.35)) / 0.35)
        hy = lerp(820, FLOOR - 360 + 70 * press * 0.7, u)
        c.line([(560, 670 + bob), (560, hy)], fill=PINK_D, w=26)
        c.ell(560, hy + 10, 34, 26, fill=PINK, w=6)
    big_button(c, 560, FLOOR, press)
    on = t > t_press + 0.1 and yawning(t, t_press + 0.1, 1.3)
    bolto_yawn(c, 880, FLOOR, t, on, arms="point_l" if t < t_press else "shrug", talk=True, mouth="smile", look=-1)
    yawn_word(c, 900, FLOOR - 330, t - t_press - 0.1, 40, YEL)
    if t > t_press: c.text("CLICK!", 740, 780, 40, fill=YEL, sw=8)
    title(c, t, "WHY?!", y=200)
    pill(c, 540, 360, t - 0.30 * dur, "SCIENTISTS ARGUE", WHITE, INK, 28)
    zp = 1.0 + 0.12 * ease((t - t_press) / 0.3) * (1 - ease((t - t_press - 1.2) / 0.4)) if t > t_press else 1.0
    c.shake(t, t_press, dur=0.3, amp=14, zoom=zp, fx=540, fy=1000)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

LAB_PEOPLE = [(340, (90, 170, 220), (40, 32, 30), "short"), (540, (200, 90, 160), (30, 26, 24), "long"),
              (740, (120, 200, 110), (200, 150, 70), "short")]

def s3(t, dur):  # test lab: people watch a yawn video; how often do they yawn? 3-2-1
    c = C(px.BG6); lab(c)
    x0, y0, x1, y1 = screen(c)
    screen_face(c, (x0 + x1) / 2, (y0 + y1) / 2 + 40, t)
    t3, t2, t1 = 0.55 * dur, 0.68 * dur, 0.81 * dur
    for k, (x, shirt, hair, style) in enumerate(LAB_PEOPLE):
        person(c, x, FLOOR, t, s=0.9, shirt=shirt, hair=hair, style=style,
               arms="cover" if t > t3 + k * 0.1 else "down", mouth="o" if t > t3 else "line")
    bolto_anim(c, 940, FLOOR, t, arms="point_l" if t < 0.4 * dur else ("shrug" if t < t3 else "hips"), talk=True,
               look=-1, mouth="smile")
    if t > 0.25 * dur: bubble(c, 920, 900, back((t - 0.25 * dur) / 0.25), "???", 40, WHITE, INK, tail=1)
    countdown(c, t, 120, 1000, t3, t2, t1)
    title(c, t, "GUESS FIRST!", y=200)
    for tk in (t3, t2, t1): c.shake(t, tk, dur=0.15, amp=8)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # reveal: 55%! bars grow on the screen (yawns 55 vs smiles 21), the testers yawn one by one
    c = C(px.BG6); lab(c)
    x0, y0, x1, y1 = screen(c)
    base = y1 - 60; top = y0 + 70
    g1 = ease((t - 0.05) / 0.6); g2 = ease((t - 0.45 * dur) / 0.5)
    for k, (bx, val, col, lab_, g) in enumerate(((410, 55, YEL, "YAWN", g1), (670, 21, BLUE, "SMILE", g2))):
        h = (base - top) * val / 60 * g
        if h > 2: c.rect(bx - 80, base - h, bx + 80, base, fill=col, w=6)
        c.text(lab_, bx, base + 32, 26, fill=WHITE, sw=0)
        if g > 0.6: c.text(f"{val}%", bx, base - h - 34, 40 * back((g - 0.6) / 0.4), fill=WHITE, sw=6)
    c.line([(x0 + 40, base), (x1 - 40, base)], fill=WHITE, w=5)
    starts = [0.15 * dur + k * 0.16 * dur for k in range(3)]
    for (x, shirt, hair, style), t0 in zip(LAB_PEOPLE, starts):
        on = yawning(t, t0, 0.9)
        person(c, x, FLOOR, t, s=0.9, shirt=shirt, hair=hair, style=style, arms=STRETCH if on else "down",
               mouth="yawn" if on else "line")
        yawn_word(c, x, FLOOR - 300, t - t0, 28)
    t_b = 0.72 * dur
    bolto_yawn(c, 940, FLOOR, t, yawning(t, t_b, 1.0), arms="pump" if t < 0.4 * dur else "point_l", talk=True,
               look=-1, mouth="grin")
    title(c, t, "55%!", y=200, col=GRN, fg=WHITE)
    c.shake(t, 0.0, dur=0.35, amp=16, zoom=1.0 + 0.2 * (1 - ease(t / 0.6)), fx=410, fy=600)
    c.shake(t, 0.45 * dur, dur=0.2, amp=8)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # park: Bolto yawns, his friend yawns back (heart), the stranger just stares; FRIENDSHIP TEST
    c = sky(t, kind="day")
    tree(c, 120, FLOOR - 40, 1.0, t); tree(c, 960, FLOOR - 60, 0.9, t)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(96, 170, 84), w=6)
    for k in range(14): c.line([(k * 80 + 20, FLOOR + 20), (k * 80 + 30, FLOOR + 4)], fill=(70, 140, 64), w=5)
    t_y = 0.08 * dur; t_f = 0.30 * dur; t_s = 0.50 * dur; t_test = 0.75 * dur
    bolto_yawn(c, 540, FLOOR, t, yawning(t, t_y, 1.1), arms="point_l" if t < t_s else ("point" if t < t_test else "shrug"),
               talk=True, look=-1 if t < t_s else 1, mouth="grin")
    fon = yawning(t, t_f, 1.0)
    person(c, 230, FLOOR, t, shirt=(90, 170, 220), hair=(40, 32, 30), arms=STRETCH if fon else "wave",
           mouth="yawn" if fon else "smile")
    yawn_word(c, 230, FLOOR - 340, t - t_f, 30)
    if t > t_f + 0.6:
        q = back((t - t_f - 0.6) / 0.3)
        heart(c, 330, 900 - 20 * math.sin(t * 4), q)
        pill(c, 230, 1380 - 60, t - t_f - 0.6, "FRIEND", GRN, WHITE, 28)
    person(c, 850, FLOOR, t, shirt=(70, 70, 84), hair=(30, 26, 24), style="cap", glasses=True, arms="hips", flip=True,
           mouth="line")
    if t > t_s:
        bubble(c, 860, 890, back((t - t_s) / 0.25), "...", 40, WHITE, INK, tail=-1)
        pill(c, 850, 1380 - 60, t - t_s, "STRANGER", RED, WHITE, 28)
    title(c, t, "WHO CATCHES IT?", y=200, col=BLUE, fg=WHITE)
    if t > t_test: stamp(c, t - t_test, "FRIENDSHIP TEST!", y=400, col=YEL, fg=INK, sz=44)
    c.shake(t, t_test, dur=0.3, amp=12, zoom=1.0 + 0.1 * ease((t - t_test) / 0.3) * (1 - ease((t - t_test - 0.6) / 0.3)) if t > t_test else 1.0, fx=540, fy=900)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # golden-hour yard: Bolto yawns, three dogs yawn back one by one, counter ticks to 21/29 DOGS
    c = sky(t, kind="golden")
    c.rect(-10, FLOOR - 200, W + 10, FLOOR, fill=(200, 150, 100), w=6)              # wooden fence
    for k in range(12): c.rect(k * 95 - 10, FLOOR - 240, k * 95 + 60, FLOOR, fill=(214, 168, 112), w=6)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(110, 160, 80), w=6)
    t_y = 0.05 * dur
    starts = [0.22 * dur + k * 0.17 * dur for k in range(3)]
    bolto_yawn(c, 190, FLOOR, t, yawning(t, t_y, 1.0), arms="point" if t < 0.6 * dur else "pump", talk=True, look=1,
               mouth="grin")
    for (x, col, sh), t0 in zip(((520, (242, 222, 184), (214, 172, 120)), (720, (150, 100, 70), (110, 70, 50)),
                                  (920, (90, 90, 96), (60, 60, 66))), starts):
        on = yawning(t, t0, 0.9)
        if col == (242, 222, 184): dog_yawn(c, x, FLOOR, 1.3, t, on)
        else:
            dog(c, x, FLOOR, t, s=1.3, pose="sit", flip=True, look_up=1 if on else 0, eyes=not on, col=col, shade=sh)
            if on:
                mx = x - 80 * 1.3; my = FLOOR - 152 * 1.3
                c.ell(mx, my, 26, 20, fill=MOUTH, w=4); c.ell(mx, my + 8, 13, 6, fill=TONGUE, w=0)
                c.rect(x - 52 * 1.3 - 8, FLOOR - 200 * 1.3, x - 40 * 1.3 + 8, FLOOR - 195 * 1.3, fill=(30, 30, 36), w=0)
        yawn_word(c, x - 60, FLOOR - 330, t - t0, 30)
    n = int(round(21 * ease((t - 0.2 * dur) / (0.6 * dur)))) if t > 0.2 * dur else 0
    q = back((t - 0.15 * dur) / 0.25)
    if q > 0:
        c.rect(540 - 300 * q, 360 - 56 * q, 540 + 300 * q, 360 + 56 * q, fill=WHITE, w=7, r=24)
        if q > 0.8: c.text(f"{n} / 29 DOGS", 540, 362, 36, fill=INK, sw=0)
    title(c, t, "DOGS TOO?!", y=200)
    t_done = 0.8 * dur
    if t > t_done: pill(c, 540, 490, t - t_done, "YAWNED BACK!", GRN, WHITE, 32)
    for t0 in starts: c.shake(t, t0, dur=0.15, amp=6)
    c.shake(t, t_done, dur=0.25, amp=10)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # night bench under a street lamp: Bolto reads a book about yawns... YAWN. YAWN. YAWN. book drops
    c = sky(t, kind="night"); pavement(c, col=(90, 86, 104))
    street_lamp(c, 820, FLOOR, t)
    BX = 470
    bench(c, BX, FLOOR, "back")
    t_y = [0.40 * dur, 0.58 * dur, 0.76 * dur]
    on = t > t_y[0] - 0.1
    feet = FLOOR
    if not on:
        bolto_anim(c, BX, feet, t, sit=True, arms=((25, 75), (25, 75)), talk=True, look=1, mouth="smile")
        book(c, BX, feet - 105 + 4 * math.sin(t * 2), 0, 0.9)
    else:
        bolto_yawn(c, BX, feet, t, True, sit=True)
        u = t - (t_y[0] - 0.1)                                          # book falls and bounces on the pavement
        if u < 0.45:
            by = lerp(feet - 105, FLOOR - 45, (u / 0.45) ** 2); ang = 180 * u / 0.45
        else:
            by = FLOOR - 45 - 40 * abs(math.sin((u - 0.45) * 8)) * math.exp(-(u - 0.45) * 5); ang = 180
        book(c, BX + 60 + 330 * min(u, 0.6), by, ang, 0.9)
    bench(c, BX, FLOOR, "front")
    for k, (ty, (x, y, sz)) in enumerate(zip(t_y, ((300, 760, 50), (720, 640, 66), (540, 480, 86)))):
        if t > ty:
            q = back((t - ty) / 0.25)
            c.text("YAWN.", x, y, sz * q, fill=YEL, sw=8)
    title(c, t, "READ THIS...", y=200)
    if t > 0.15 * dur and t < t_y[0]: pill(c, 540, 380, t - 0.15 * dur, "READING ABOUT YAWNS", WHITE, INK, 28)
    for ty in t_y: c.shake(t, ty, dur=0.2, amp=8)
    z = 1.0 + 0.4 * ease((t - t_y[2]) / 0.4) if t > t_y[2] else 1.0
    c.shake(t, t_y[2], dur=0.3, amp=10, zoom=z, fx=BX, fy=FLOOR - 200)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # question: did you yawn? Bolto points at the viewer, crowd behind keeps yawning
    c = sky(t); city_back(c); pavement(c)
    bus_stop(c, 984, FLOOR)
    loop = [0.5, 1.3, 2.1, 2.9]
    for (x, shirt, hair, style, gl, tie), t0 in zip(CROWD, loop):
        on = yawning(t % 3.6, t0, 0.8)
        person(c, x, FLOOR, t, s=0.8, shirt=shirt, hair=hair, style=style, glasses=gl, tie=tie,
               arms=STRETCH if on else "down", mouth="yawn" if on else "line")
    arms = "point" if (t % 2.0) < 1.0 else "hips"
    bolto_anim(c, 200, FLOOR, t, arms=arms, talk=True, look=1, mouth="smile")
    comment_ask(c, t - 0.3, "YES", "NO", "DID YOU YAWN?", y=560)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # outro: BOLTO logo, big Bolto hops (and sneaks one last yawn), FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    hp, sq, st = hop(t, 0.4, air=0.45, h=120)
    late_yawn = t > 1.4 and yawning(t, 1.4, 0.9)
    if late_yawn:
        bolto_yawn(c, 540, 1130, t, True, scale=2)
        yawn_word(c, 760, 760, t - 1.4, 44, YEL)
    else:
        bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq,
                   arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
                   talk=True, mouth="grin", wink=0.3 < t < 0.9, jump=1.0 if st == "air" else 0.0)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.4 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[8], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]

def sfx(put, S, durs, L):
    d = durs
    def yawn(): return L.tone(420, 170, 0.9, 0.7) * 0.35 + L.tone(300, 140, 0.9, 0.7) * 0.2
    # s1: Bolto's yawn, then a chain of yawns with blips, EVERYONE slam
    put(yawn(), S[0] + 0.06 * d[0], 0.8)
    for i in range(4):
        st = S[0] + (0.30 + i * 0.13) * d[0]
        put(yawn(), st, 0.6); put(L.pop(), st, 0.4); put(L.sq(660 + 110 * i, 0.06, 0.18), st, 0.4)
    te = S[0] + (0.30 + 3 * 0.13) * d[0] + 0.3
    put(L.thump(), te, 0.9); put(L.boom(), te, 0.4); put(L.ding(1760), te + 0.05, 0.4)
    # s2: SEE whoosh, hand whoosh, CLICK, Bolto yawn
    put(L.whoosh(0.3), S[1] + 0.15 * d[1], 0.5); put(L.pop(), S[1] + 0.30 * d[1], 0.5)
    tp = S[1] + 0.55 * d[1]
    put(L.whoosh(0.35), tp - 0.35, 0.6); put(L.sq(1200, 0.05, 0.3), tp, 0.7); put(L.thump(), tp, 0.8)
    put(yawn(), tp + 0.1, 0.8)
    # s3: ??? pop, nervous ticks, countdown beeps, gasps
    put(L.pop(), S[2] + 0.25 * d[2], 0.6)
    for k in range(int(0.3 * d[2] / 0.25)): put(L.sq(1500, 0.03, 0.1), S[2] + 0.25 * d[2] + k * 0.25, 0.3)
    for f in (0.55, 0.68, 0.81): put(L.sq(660, 0.12, 0.25, 0.08), S[2] + f * d[2], 0.7)
    # s4: reveal slam, bar rise, yawns, ONLY 21% pop
    put(L.boom(), S[3], 0.6); put(L.thump(), S[3], 0.8); put(L.rise(0.6) * 0.5, S[3] + 0.05, 0.5)
    put(L.coin(), S[3] + 0.5, 0.6)
    for k in range(3): put(yawn(), S[3] + (0.15 + k * 0.16) * d[3], 0.5)
    put(L.rise(0.5) * 0.4, S[3] + 0.45 * d[3], 0.4); put(L.pop(), S[3] + 0.45 * d[3], 0.6)
    put(yawn(), S[3] + 0.72 * d[3], 0.6)
    # s5: birds, Bolto yawn, friend yawn + heart chime, stranger ... cricket, test slam
    put(L.chirp(), S[4] + 0.2, 0.4); put(L.chirp(), S[4] + 1.6, 0.3)
    put(yawn(), S[4] + 0.08 * d[4], 0.7); put(yawn(), S[4] + 0.30 * d[4], 0.6)
    put(L.chime(), S[4] + 0.30 * d[4] + 0.6, 0.5)
    put(L.cricket(), S[4] + 0.50 * d[4], 0.5); put(L.pop(), S[4] + 0.50 * d[4], 0.5)
    put(L.thump(), S[4] + 0.75 * d[4], 0.9); put(L.ding(1320), S[4] + 0.75 * d[4] + 0.05, 0.4)
    # s6: Bolto yawn, dog yawns (little whines), counter blips, YAWNED BACK coin
    put(yawn(), S[5] + 0.05 * d[5], 0.7)
    for k in range(3):
        st = S[5] + (0.22 + k * 0.17) * d[5]
        put(L.tone(900, 500, 0.5, 0.4) * 0.35, st, 0.6); put(L.pop(), st, 0.4)
    for k in range(10): put(L.blip(), S[5] + 0.2 * d[5] + k * 0.06 * d[5], 0.3)
    put(L.bark(), S[5] + 0.8 * d[5] - 0.2, 0.4); put(L.coin(), S[5] + 0.8 * d[5], 0.6)
    # s7: crickets, page flip, yawn, book thud, three YAWN pops
    put(L.cricket(), S[6] + 0.1, 0.4); put(L.cricket(), S[6] + 1.2, 0.3)
    put(L.whoosh(0.2) * 0.5, S[6] + 0.2 * d[6], 0.4)
    put(yawn(), S[6] + 0.40 * d[6] - 0.1, 0.8)
    put(L.thump(), S[6] + 0.40 * d[6] + 0.35, 0.8)
    for k, f in enumerate((0.40, 0.58, 0.76)): put(L.pop(), S[6] + f * d[6], 0.7); put(L.sq(523 * (k + 1), 0.08, 0.2), S[6] + f * d[6], 0.4)
    # s8: card pop + chime, background yawns
    put(L.pop(), S[7] + 0.3, 0.9); put(L.chime(), S[7] + 0.4, 0.5)
    for t0 in (0.5, 1.3, 2.1): put(yawn(), S[7] + t0, 0.25)
    # s9: outro landing, sneaky last yawn
    put(L.jump(), S[8] + 0.45, 0.6); put(L.thump(), S[8] + 0.99, 0.6); put(yawn(), S[8] + 1.4, 0.6)
