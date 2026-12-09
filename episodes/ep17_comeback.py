"""Episode 17: BRAIN - Why do you think of the perfect comeback too late?
(a kid roasts Bolto: NICE GLASSES, NERD! -> loading bar stuck, tumbleweed, ERROR -> 3 hours later, in the shower
 (fully dressed, in the tub): DING, perfect comeback, way too late -> the brain: siren, stress chemicals flood in,
 the clever front part goes OFFLINE -> walking home at night: REBOOTING 100%, bulbs pop, COMEDY GENIUS ->
 France, 1700s: Diderot left speechless at a fancy dinner -> walks down the staircase, AHA at the bottom, shakes his
 fist at the door: STAIRCASE WIT -> ever won an argument in the shower? yes / no -> outro)
Facts (checked 2026-12-09):
- "L'esprit de l'escalier" (staircase wit) comes from Denis Diderot's Paradoxe sur le comedien (text dated 1773,
  revised 1778): at a dinner at statesman Jacques Necker's home a remark left him speechless, and he says a sensitive
  man like him "loses his head and only finds himself again at the bottom of the stairs" (Wikipedia, L'esprit de
  l'escalier). 1773 -> 2026 = 253 years, so "over 250 years ago".
- Acute stress floods the brain with stress chemicals (catecholamines, cortisol) and quickly impairs the prefrontal
  cortex (the part behind the forehead used for flexible thinking); "even quite mild acute uncontrollable stress"
  causes a rapid loss of prefrontal abilities (Arnsten, Nature Reviews Neuroscience 2009; Scientific American,
  "Everyday stress can shut down the brain's chief command center"). Once the stress passes, it recovers.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, title as _title
from rig import bolto_anim, hop
from people import person
from props import lightbulb, staircase, stair_y, door

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)

OUT = "bolto_17_comeback"
VOICE = [
 "Someone roasts Bolto. Nice glasses, nerd! His brain? Loading... loading... nothing.",
 "Three hours later, in the shower: boom! The perfect comeback. Way too late.",
 "Why? On the spot, stress chemicals flood your brain, and the clever part behind your forehead goes offline.",
 "Later you calm down, it reboots, and suddenly you're a comedy genius. Thanks, brain.",
 "Over two hundred fifty years ago, the French writer Diderot was left speechless at a fancy dinner.",
 "He found the perfect reply... at the bottom of the stairs. Now it's called staircase wit!",
 "Be honest: ever won an argument in the shower? Yes or no? Shower wins count!",
 "Follow Bolto for more!",
]
CAP = [
 "Someone roasts Bolto. Nice glasses, nerd! His brain? Loading... loading... nothing.",
 "3 hours later, in the shower: BOOM! The perfect comeback. Way too late.",
 "Why? On the spot, stress chemicals flood your brain, and the clever part behind your forehead goes offline.",
 "Later you calm down, it reboots, and suddenly you're a comedy genius. Thanks, brain.",
 "Over 250 years ago, the French writer Diderot was left speechless at a fancy dinner.",
 "He found the perfect reply... at the bottom of the stairs. Now it's called staircase wit!",
 "Be honest: ever won an argument in the shower? Yes or no? Shower wins count!",
 "Follow Bolto for more!",
]
KEY = {"roasts", "nerd!", "brain?", "nothing.", "3", "hours", "shower:", "boom!", "perfect", "comeback.", "late.",
       "why?", "spot,", "stress", "chemicals", "brain,", "clever", "forehead", "offline.", "calm", "reboots,",
       "comedy", "genius.", "250", "years", "diderot", "speechless", "dinner.", "reply...", "bottom", "stairs.",
       "staircase", "wit!", "honest:", "shower?", "yes", "no?", "count!", "more!"}
STILLS = [3.9, 2.0, 5.5, 3.2, 3.6, 4.4, 4.0, 1.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
ORANGE = (255, 150, 50)
FLOOR = 1250
BX = 330

# ---------------- small helpers ----------------
def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.9: c.text(txt, 540, y, sz, fill=fg, sw=0)

def pill(c, u, txt, x, y, col=WHITE, fg=INK, sz=40):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) / 2 + 36
    c.rect(x - wdt * q, y - 42 * q, x + wdt * q, y + 42 * q, fill=col, w=6, r=18)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=fg, sw=0)

def bubble(c, u, txt, x, y, sz=34, tail=-1, tx=None):
    """Speech bubble centred at (x, y); the tail points down toward tx (default x + tail * 30)."""
    if u <= 0: return
    q = back(u / 0.3)
    bw = c.tw(txt, sz) / 2 + 34
    c.rect(x - bw * q, y - 46 * q, x + bw * q, y + 46 * q, fill=WHITE, w=6, r=20)
    tx = x + tail * 30 if tx is None else tx
    c.poly([(tx - 16, y + 42 * q), (tx + 16, y + 42 * q), (tx + tail * 40, y + 90 * q)], fill=WHITE, w=0)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=INK, sw=0)

def loading(c, x, y, frac, label="LOADING", col=GRN, w=300):
    """Progress bar box with a label above it."""
    c.rect(x - w / 2, y - 34, x + w / 2, y + 34, fill=(30, 34, 52), w=6, r=10)
    f = max(0.0, min(1.0, frac))
    if f > 0.02: c.rect(x - w / 2 + 12, y - 20, x - w / 2 + 12 + (w - 24) * f, y + 20, fill=col, w=0)
    c.text(label, x, y - 70, 34, fill=WHITE, sw=8)

def sweat(c, x, y, t, n=2):
    for k in range(n):
        u = (t * 1.4 + k * 0.5) % 1
        dx = x + k * 50; dy = y + u * 70
        c.poly([(dx, dy - 18), (dx + 11, dy + 2), (dx, dy + 12), (dx - 11, dy + 2)], fill=(140, 210, 255), w=4)

def tumbleweed(c, x, y, t):
    a = t * 8
    c.ell(x, y, 46, 46, fill=(196, 160, 100), w=5)
    for k in range(4):
        ang = a + k * math.pi / 4
        c.line([(x - 40 * math.cos(ang), y - 40 * math.sin(ang)), (x + 40 * math.cos(ang), y + 40 * math.sin(ang))], fill=(150, 112, 64), w=6)

def drops(c, x, y0, y1, t, n=9, spread=90):
    rnd = random.Random(4)
    for k in range(n):
        ox = rnd.uniform(-spread, spread); ph = rnd.uniform(0, 1)
        u = (t * 2.2 + ph) % 1
        dy = lerp(y0, y1, u)
        c.rect(x + ox - 4, dy - 14, x + ox + 4, dy + 6, fill=(150, 210, 255), w=0)

def shower_head(c, x, y, pipe_top=0):
    c.rect(x + 50, pipe_top, x + 70, y - 10, fill=(180, 186, 198), w=5)                    # pipe down from the ceiling
    c.rect(x - 10, y - 26, x + 70, y - 6, fill=(180, 186, 198), w=5)
    c.rect(x - 70, y - 10, x + 30, y + 24, fill=(200, 206, 218), w=6, r=8)                  # head
    for k in range(5): c.rect(x - 58 + k * 20, y + 12, x - 50 + k * 20, y + 18, fill=INK, w=0)

# ---------------- scenes ----------------
def schoolyard(c):
    c.rect(-10, 640, W + 10, FLOOR - 100, fill=(220, 180, 140), w=6)                       # school wall
    c.rect(-10, 600, W + 10, 650, fill=(170, 80, 70), w=6)                                  # roof edge
    for k in range(5):
        wx = 40 + k * 215
        c.rect(wx, 720, wx + 140, 880, fill=(150, 200, 240), w=6)
        c.line([(wx + 70, 720), (wx + 70, 880)], fill=INK, w=5)
    c.rect(-10, FLOOR - 100, W + 10, FLOOR, fill=(186, 184, 178), w=6)                      # yard pavement
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(96, 170, 80), w=6)                          # grass
    for k in range(18): c.rect(k * 64 + 10, FLOOR + 10 + (k % 3) * 6, k * 64 + 22, FLOOR + 26, fill=(70, 140, 60), w=0)

def s1(t, dur):  # hook: the roast, Bolto's brain loads... and loads... nothing. tumbleweed, ERROR.
    c = sky(t, kind="day"); schoolyard(c)
    t_load = 0.25 * dur; t_stuck = 0.55 * dur; t_err = 0.78 * dur
    # the roaster walks in, points and laughs
    rx = lerp(1180, 800, ease(t / 0.8)) if t < 0.8 else 800
    r_arms = "point_l" if 0.6 < t < t_load + 0.6 else ("hips" if t > t_err else "talk")
    if r_arms == "point_l": r_arms = ((8, 0), (88, 4))   # flip=True mirrors: this points screen-left at Bolto
    person(c, rx, FLOOR, t, shirt=(240, 120, 90), pants=(60, 66, 90), hair=(230, 190, 90), style="cap", flip=True,
           arms=r_arms, walk=(1180 - rx) / 120 if t < 0.8 else None, talk=t < t_load + 0.6 or t > t_err, mouth="smile")
    if t < t_load + 0.6: bubble(c, t - 0.2, "NICE GLASSES, NERD!", 560, 330, sz=32, tail=1, tx=760)
    # Bolto: smiling, then frozen mouth-open while the bar loads
    if t < t_load:
        bolto_anim(c, BX, FLOOR, t, arms="talk", talk=True, look=1, mouth="smile")
    elif t < t_err:
        bolto_anim(c, BX, FLOOR, t, arms="down", talk=True, look=1, mouth="o", blink=False)
        f = min(0.99, (t - t_load) / (t_stuck - t_load) * 0.99)
        f += 0.004 * math.sin(t * 30) if t > t_stuck else 0
        loading(c, BX, 700, f, "LOADING...")
        if t > t_stuck: tumbleweed(c, lerp(1200, -120, (t - t_stuck) / (dur - t_stuck)), FLOOR - 46 - abs(60 * math.sin(t * 5)), t)
    else:
        bolto_anim(c, BX, FLOOR, t, arms="shrug", talk=True, look=1, mouth="o")
        loading(c, BX, 700, 0.99, "LOADING...", col=RED)
        tumbleweed(c, lerp(1200, -120, (t - t_stuck) / (dur - t_stuck)), FLOOR - 46 - abs(60 * math.sin(t * 5)), t)
        stamp(c, t - t_err, "ERROR: NOTHING", y=300, col=RED, fg=WHITE, sz=52)
    c.shake(t, 0.3, dur=0.25, amp=12)
    z = 1.0 + 0.15 * ease((t - t_err) / 0.25) if t > t_err else 1.0
    c.shake(t, t_err, dur=0.3, amp=14, zoom=z, fx=540, fy=820)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

TUB_X0, TUB_X1, TUB_TOP = 140, 760, FLOOR - 170

def bathroom(c, t):
    # tiled wall with a small window showing the night sky (the sky canvas shows through the window hole)
    c.rect(-10, -10, W + 10, 380, fill=(190, 222, 230), w=0)
    c.rect(-10, 560, W + 10, FLOOR, fill=(190, 222, 230), w=0)
    c.rect(-10, 380, 720, 560, fill=(190, 222, 230), w=0)
    c.rect(960, 380, W + 10, 560, fill=(190, 222, 230), w=0)
    for y in range(0, FLOOR, 90): c.line([(-10, y), (W + 10, y)], fill=(160, 196, 206), w=5)
    for x in range(0, W, 90): c.line([(x, 0), (x, FLOOR)], fill=(160, 196, 206), w=5)
    c.rect(720, 380, 960, 560, fill=None, w=10)                                             # window frame
    c.line([(840, 380), (840, 560)], fill=(240, 240, 240), w=10)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(120, 130, 150), w=6)                        # floor tiles
    for x in range(0, W, 120): c.line([(x, FLOOR), (x - 40, px.H)], fill=(100, 110, 130), w=5)
    # towel on a rail on the right wall
    c.rect(860, 760, 1040, 776, fill=(180, 186, 198), w=4)
    c.rect(890, 776, 1010, 1000, fill=(240, 120, 150), w=5)
    c.rect(890, 950, 1010, 966, fill=(255, 255, 255), w=0)
    # curtain rail + curtain bunched on the left
    c.rect(TUB_X0 - 20, 420, TUB_X1 + 20, 436, fill=(180, 186, 198), w=4)
    for k in range(4):
        c.rect(TUB_X0 - 10 + k * 36, 436, TUB_X0 + 30 + k * 36, TUB_TOP + 40 + 10 * math.sin(t * 2 + k), fill=(250, 200, 90) if k % 2 else (255, 225, 130), w=5)

def tub_front(c):
    c.rect(TUB_X0, TUB_TOP, TUB_X1, FLOOR - 30, fill=(250, 250, 252), w=8, r=30)
    c.rect(TUB_X0 + 30, TUB_TOP + 24, TUB_X1 - 30, TUB_TOP + 40, fill=(220, 226, 236), w=0)
    for fx in (TUB_X0 + 60, TUB_X1 - 90):                                                  # little feet on the floor
        c.rect(fx, FLOOR - 36, fx + 40, FLOOR, fill=(200, 170, 80), w=5, r=8)

def s2(t, dur):  # 3 hours later: in the shower (fully dressed), DING, comeback, way too late
    c = sky(t, kind="night"); bathroom(c, t)
    sx = 460
    shower_head(c, sx, 470, pipe_top=-10)
    feet = FLOOR - 60                       # standing on the tub floor, behind the tub front
    t_idea = 0.4 * dur; t_late = 0.72 * dur
    drops(c, sx - 20, 500, feet - 300, t, n=10, spread=70)
    if t < t_idea:
        bolto_anim(c, sx - 20, feet, t, arms="talk", talk=True, look=1, mouth="smile")
    elif t < t_late:
        hp, sq, st = hop(t, t_idea + 0.15, air=0.36, h=70)
        bolto_anim(c, sx - 20, feet - hp, t, squash=sq, arms="pump" if st != "crouch" else "down", talk=True, look=1,
                   mouth="grin", jump=1.0 if st == "air" else 0.0)
        lightbulb(c, sx - 20, feet - hp - 420, 1.0, lit=True, t=t)
        bubble(c, t - t_idea - 0.5, "OH YEAH?! WELL...", 560, 640, sz=30, tail=-1, tx=520)
    else:
        bolto_anim(c, sx - 20, feet, t, arms="cover", talk=True, look=0, mouth="o")
        lightbulb(c, sx - 20, feet - 420, 1.0, lit=False, t=t)
        sweat(c, sx + 60, feet - 330, t, 1)
    drops(c, sx - 20, 500, feet - 300, t + 0.37, n=6, spread=60)
    tub_front(c)
    if t < t_idea: title(c, t - 0.1, "3 HOURS LATER", y=220, col=WHITE, fg=INK)
    elif t < t_late: stamp(c, t - t_idea, "PERFECT COMEBACK!", y=220, col=YEL, fg=INK, sz=46)
    else: stamp(c, t - t_late, "WAY TOO LATE", y=220, col=RED, fg=WHITE, sz=54)
    c.shake(t, t_idea, dur=0.3, amp=16, zoom=1.0 + 0.1 * ease((t - t_idea) / 0.25) * (1 - ease((t - t_late) / 0.3)) if t > t_idea else 1.0,
            fx=540, fy=feet - 300)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

PINK = (246, 160, 180); PINK_D = (214, 112, 140)

def brain(c, x, y, t, front_on=True, sweat_=False, siren=False, face="ok"):
    """Big cartoon brain seen from the side, facing LEFT (the front, behind the forehead, is on the left)."""
    wob = 4 * math.sin(t * 3)
    c.ell(x, y + wob, 300, 210, fill=PINK, w=8)
    c.ell(x + 170, y + 150 + wob, 110, 70, fill=PINK, w=7)                                  # back-bottom bump
    c.rect(x + 40, y + 180 + wob, x + 90, y + 300, fill=PINK_D, w=6)                         # stem
    rnd = random.Random(7)
    for k in range(9):                                                                     # folds
        fx = x - 200 + k * 50 + rnd.uniform(-10, 10); fy = y - 90 + (k % 3) * 70 + wob
        c.arc(fx, fy, 50, 30, 200, 340, fill=PINK_D, w=8)
    # the front part: a little "screen" on the forehead side
    fx0, fy0 = x - 260, y - 70 + wob
    c.rect(fx0, fy0, fx0 + 190, fy0 + 110, fill=(30, 34, 52), w=6, r=12)
    if front_on:
        c.text("ON", fx0 + 95, fy0 + 57, 48, fill=GRN, sw=0)
    else:
        if int(t * 6) % 2: c.text("OFF", fx0 + 95, fy0 + 57, 48, fill=RED, sw=0)
        for k in range(3):                                                                  # smoke puffs
            u = (t * 0.9 + k / 3) % 1
            c.ell(fx0 + 60 + k * 30 + 20 * math.sin(t * 3 + k), fy0 - 20 - u * 160, 18 + 18 * u, 18 + 18 * u, fill=(150, 150, 160), w=4)
    # face
    ey = y + 40 + wob
    for ex in (x - 40, x + 60):
        c.rect(ex - 22, ey - 26, ex + 22, ey + 26, fill=WHITE, w=5)
        if face == "panic": c.rect(ex - 8, ey - 8, ex + 8, ey + 8, fill=INK, w=0)
        else: c.rect(ex - 12 - 6, ey - 10, ex + 2 - 6, ey + 14, fill=INK, w=0)
    if face == "panic": c.ell(x + 10, ey + 80, 30, 26, fill=(120, 36, 50), w=5)
    else: c.arc(x + 10, ey + 60, 40, 22, 20, 160, fill=INK, w=7)
    if sweat_: sweat(c, x + 200, y - 120 + wob, t, 2)
    if siren:
        on = int(t * 8) % 2
        c.rect(x - 40, y - 260 + wob, x + 40, y - 200 + wob, fill=(80, 80, 90), w=5)
        c.ell(x, y - 270 + wob, 46, 46, fill=RED if on else (150, 40, 40), w=6)
        if on:
            for k in range(6):
                a = k * math.pi / 3 + t * 4
                c.line([(x + 60 * math.cos(a), y - 270 + wob + 60 * math.sin(a)), (x + 100 * math.cos(a), y - 270 + wob + 100 * math.sin(a))], fill=RED, w=10)

def flood(c, level_y, t, col=ORANGE):
    pts = [(x, level_y + 12 * math.sin(x / 70 + t * 5)) for x in range(-12, W + 24, 24)]
    c.poly([(-12, px.H + 10)] + pts + [(W + 12, px.H + 10)], fill=col, w=6)
    for k in range(8):
        u = (t * 0.8 + k / 8) % 1
        bx = 60 + k * 135; by = lerp(px.H - 40, level_y + 30, u)
        if by > level_y + 20: c.ell(bx, by, 10 + 8 * u, 10 + 8 * u, fill=None, ol=(255, 220, 160), w=4)

def s3(t, dur):  # the brain on the spot: siren, stress chemicals flood in, the smart zone goes OFFLINE
    c = sky(t); px.ground(c, FLOOR)
    t_sir = 0.12 * dur; t_flood = 0.32 * dur; t_off = 0.68 * dur
    lvl = FLOOR + 40 - 360 * ease((t - t_flood) / 1.2) if t > t_flood else px.H + 40
    off = t > t_off
    brain(c, 600, 700, t, front_on=not off, sweat_=t > t_sir, siren=t > t_sir, face="panic" if t > t_sir else "ok")
    # Bolto: points at the brain, then the flood lifts him -> he flails, then points at the OFF screen
    if t < t_flood:
        bolto_anim(c, 200, FLOOR, t, flip=False, arms="point" if t > t_sir else "talk", talk=True, look=1, mouth="o" if t > t_sir else "smile")
    else:
        bob = 8 * math.sin(t * 4)
        fy = min(FLOOR, lvl + 70 + bob)                       # floating, sunk to the waist in the orange flood
        bolto_anim(c, 200, fy, t, arms="flail" if t < t_off else "point", talk=True, look=1, mouth="o")
    if t > t_flood: flood(c, lvl, t)
    if t < t_sir: title(c, t - 0.05, "ON THE SPOT", y=200, col=WHITE, fg=INK)
    elif t < t_flood: stamp(c, t - t_sir, "PANIC!", y=200, col=RED, fg=WHITE, sz=64)
    elif t < t_off:
        stamp(c, t - t_flood, "STRESS CHEMICALS", y=200, col=ORANGE, fg=INK, sz=46)
    else:
        stamp(c, t - t_off, "OFFLINE!", y=200, col=RED, fg=WHITE, sz=64)
        pill(c, t - t_off - 0.5, "BEHIND FOREHEAD", 540, 330, col=WHITE, fg=INK, sz=40)
    c.shake(t, t_sir, dur=0.3, amp=14)
    c.shake(t, t_off, dur=0.35, amp=16, zoom=1.0 + 0.3 * ease((t - t_off) / 0.25) * (1 - ease((t - dur + 0.6) / 0.4)) if t > t_off else 1.0,
            fx=540, fy=760)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def night_street(c):
    for k, (bx, bw, bh, col) in enumerate(((-20, 300, 420, (110, 80, 90)), (300, 260, 320, (70, 84, 110)),
                                           (580, 240, 460, (100, 90, 70)), (840, 260, 360, (84, 70, 100)))):
        y1 = FLOOR - 110
        c.rect(bx, y1 - bh, bx + bw, y1, fill=col, w=6)
        c.poly([(bx - 10, y1 - bh), (bx + bw / 2, y1 - bh - 90), (bx + bw + 10, y1 - bh)], fill=(60, 40, 50), w=6)
        for r in range(2):
            for q in range(2):
                wx = bx + 50 + q * (bw - 150); wy = y1 - bh + 60 + r * 150
                lit = (r + q + k) % 3 != 0
                c.rect(wx, wy, wx + 60, wy + 80, fill=(255, 214, 120) if lit else (40, 46, 70), w=5)
    c.rect(-10, FLOOR - 110, W + 10, FLOOR, fill=(110, 110, 120), w=6)                       # pavement (darker at night)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(50, 52, 64), w=6)                            # road
    for k in range(5): c.rect(k * 260 + 40, FLOOR + 170, k * 260 + 180, FLOOR + 188, fill=(200, 200, 200), w=0)

def s4(t, dur):  # walking home at night: REBOOTING bar fills, bulbs pop, COMEDY GENIUS, thanks brain
    c = sky(t, kind="night"); night_street(c)
    t_walk = 0.45 * dur; t_gen = t_walk + 0.2; t_thx = 0.76 * dur
    if t < t_walk:
        x = lerp(-60, 540, t / t_walk)
        bolto_anim(c, x, FLOOR, t, walk=(x + 60) / 140, arms="down", talk=True, look=1, mouth="smile")
        loading(c, x, 820, t / t_walk, "REBOOTING", col=GRN, w=280)
    else:
        x = 540
        hp, sq, st = hop(t, t_gen, air=0.42, h=120)
        arms = "up" if st == "air" else ("pump" if t < t_thx else "hips")
        bolto_anim(c, x, FLOOR - hp, t, squash=sq, arms=arms, talk=True, look=0, mouth="grin", wink=t > t_thx + 0.3,
                   jump=1.0 if st == "air" else 0.0)
        for k in range(5):                                                                  # bulbs pop around his head
            q = back((t - t_gen - k * 0.12) / 0.3)
            if q <= 0: continue
            a = -math.pi / 2 + (k - 2) * 0.55
            bx = x + math.cos(a) * 300 * q; by = FLOOR - 470 - hp * 0.5 + math.sin(a) * 200 * q + 10 * math.sin(t * 4 + k)
            lightbulb(c, bx, by, 0.6, lit=True, t=t + k)
        stamp(c, t - t_gen, "COMEDY GENIUS", y=240, col=YEL, fg=INK, sz=56)
        if t > t_thx: pill(c, t - t_thx, "THANKS, BRAIN.", 540, 370, col=WHITE, fg=INK, sz=36)
    if t < t_walk: title(c, t - 0.1, "CALM DOWN...", y=220, col=WHITE, fg=INK)
    c.shake(t, t_gen + 0.14 + 0.42, dur=0.3, amp=12, zoom=1.0 + 0.15 * ease((t - t_gen) / 0.3) if t > t_gen else 1.0, fx=540, fy=FLOOR - 400)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

WALL = (120, 40, 50); WALL_D = (96, 30, 42); GOLD = (230, 190, 80); BACK_FLOOR = FLOOR - 250

def salon(c, t):
    c.rect(-10, -10, W + 10, BACK_FLOOR, fill=WALL, w=0)
    for x in range(30, W, 120): c.rect(x, 0, x + 50, BACK_FLOOR, fill=WALL_D, w=0)               # wallpaper stripes
    c.rect(-10, BACK_FLOOR - 40, W + 10, BACK_FLOOR, fill=(90, 60, 40), w=6)                   # skirting board
    for fx in (110, 820):                                                                     # gold frames (generic landscapes)
        c.rect(fx, 520, fx + 160, 700, fill=GOLD, w=6)
        c.rect(fx + 18, 538, fx + 142, 682, fill=(120, 170, 200), w=0)
        c.rect(fx + 18, 630, fx + 142, 682, fill=(90, 150, 80), w=0)
    c.rect(-10, BACK_FLOOR, W + 10, px.H + 10, fill=(150, 100, 60), w=6)                       # parquet
    for k in range(14): c.line([(k * 90, BACK_FLOOR), (k * 90 - 120, px.H)], fill=(126, 82, 50), w=5)
    # chandelier with flickering candles
    c.line([(540, 0), (540, 330)], fill=GOLD, w=8)
    c.rect(380, 330, 700, 350, fill=GOLD, w=5, r=8)
    for k in range(5):
        cx = 400 + k * 70
        c.rect(cx - 8, 290, cx + 8, 330, fill=(250, 245, 230), w=4)
        f = 6 * math.sin(t * 14 + k * 2)
        c.ell(cx, 274 + f * 0.3, 10, 16 + f * 0.5, fill=(255, 190, 70), w=3)
    # dinner table against the back wall, standing on the parquet
    ty = BACK_FLOOR + 40
    c.rect(300, ty - 150, 780, ty - 110, fill=(250, 248, 240), w=6)                            # tablecloth top
    c.rect(310, ty - 110, 770, ty - 60, fill=(240, 236, 226), w=5)
    for lx in (330, 730): c.rect(lx, ty - 60, lx + 20, ty, fill=(110, 70, 40), w=4)
    c.ell(420, ty - 164, 50, 16, fill=(255, 255, 255), w=4)                                    # plates + roast chicken
    c.ell(660, ty - 164, 50, 16, fill=(255, 255, 255), w=4)
    c.ell(540, ty - 182, 56, 34, fill=(200, 120, 60), w=5)
    for cx in (470, 610):                                                                       # candles
        c.rect(cx - 7, ty - 230, cx + 7, ty - 150, fill=(250, 245, 230), w=4)
        c.ell(cx, ty - 244 + 2 * math.sin(t * 13 + cx), 8, 14, fill=(255, 190, 70), w=3)

def s5(t, dur):  # France, 1700s, a fancy dinner: a guest makes a clever remark, Diderot is left speechless
    c = sky(t, kind="night"); salon(c, t)
    t_rem = 0.3 * dur; t_dumb = 0.62 * dur
    DX, HX = 520, 840
    # host (white wig = long white hair, purple coat) talks and points at Diderot
    person(c, HX, FLOOR, t, shirt=(130, 70, 160), pants=(50, 40, 60), hair=(236, 236, 240), style="long", flip=True,
           arms=((8, 0), (88, 4)) if t_rem < t < t_dumb else ("hips" if t > t_dumb else "talk"), talk=t < t_dumb + 0.3, mouth="smile", tie=(255, 255, 255))
    # Diderot (generic 1700s writer: brown coat, white wig), walks in, then frozen with sweat
    if t < 0.9:
        dx = lerp(380, DX, ease(t / 0.9))
        person(c, dx, FLOOR, t, shirt=(150, 96, 60), pants=(70, 50, 40), hair=(230, 230, 236), style="long",
               walk=(dx - 380) / 90, arms="down", mouth="smile", tie=(255, 255, 255))
    else:
        person(c, DX, FLOOR, t, shirt=(150, 96, 60), pants=(70, 50, 40), hair=(230, 230, 236), style="long",
               arms="shrug" if t > t_dumb else "down", talk=False, mouth="o" if t > t_rem + 0.4 else "smile", tie=(255, 255, 255))
        if t > t_rem + 0.4: sweat(c, DX + 60, FLOOR - 300, t, 2)
    pill(c, t - 0.3, "DIDEROT", DX, FLOOR - 340, col=WHITE, fg=INK, sz=26)
    if t_rem < t < t_dumb: bubble(c, t - t_rem, "*CLEVER REMARK*", 600, 640, sz=30, tail=1, tx=800)
    if t > t_dumb: bubble(c, t - t_dumb - 0.2, "...", DX - 30, 760, sz=44, tail=1, tx=DX - 10)
    # Bolto at the left edge, narrating
    bolto_anim(c, 160, FLOOR, t, arms="talk" if t < t_rem else ("point" if t < t_dumb else "cover"), talk=True, look=1,
               mouth="smile" if t < t_dumb else "o")
    if t < t_rem: title(c, t - 0.1, "FRANCE, 1700S", y=200, col=GOLD, fg=INK)
    elif t > t_dumb: stamp(c, t - t_dumb, "SPEECHLESS", y=200, col=RED, fg=WHITE, sz=60)
    z = 1.0 + 0.2 * ease((t - t_dumb) / 0.25) if t > t_dumb else 1.0
    c.shake(t, t_dumb, dur=0.3, amp=12, zoom=z, fx=540, fy=FLOOR - 300)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

ST_X0, ST_N, ST_W, ST_H = 330, 7, 80, 60

def s6(t, dur):  # down the staircase, AHA at the bottom, turns and shakes his fist at the door: STAIRCASE WIT
    c = sky(t, kind="night")
    c.rect(-10, -10, W + 10, FLOOR, fill=WALL, w=0)
    for x in range(30, W, 120): c.rect(x, 0, x + 50, FLOOR, fill=WALL_D, w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(150, 100, 60), w=6)
    top = FLOOR - ST_N * ST_H; land_x = ST_X0 + ST_N * ST_W
    door(c, land_x + 85, top, w=150, h=330, open_=max(0.0, 1 - t / 0.6), hinge="right", col=(110, 70, 44))
    # wall sconce (candle) by the door
    c.rect(land_x - 40, top - 260, land_x - 20, top - 200, fill=GOLD, w=4)
    c.ell(land_x - 30, top - 276 + 2 * math.sin(t * 13), 9, 15, fill=(255, 190, 70), w=3)
    staircase(c, ST_X0, FLOOR, n=ST_N, step_w=ST_W, step_h=ST_H, landing=170, col=(150, 96, 62))
    t_down = 0.42 * dur; t_aha = t_down + 0.2; t_fist = 0.72 * dur
    # Diderot walks from the landing down the stairs to the floor
    if t < t_down:
        x = lerp(land_x + 85, 290, t / t_down)
        fy = stair_y(x, ST_X0, FLOOR, ST_N, ST_W, ST_H)
        person(c, x, fy, t, shirt=(150, 96, 60), pants=(70, 50, 40), hair=(230, 230, 236), style="long", flip=True,
               walk=(land_x + 85 - x) / 90, arms="down", mouth="line", tie=(255, 255, 255), s=0.9)
    else:
        hp, sq, st = hop(t, t_aha, air=0.3, h=50)
        arms = "up" if t < t_fist else (((8, 0), (150, 30 + 30 * math.sin(t * 20))))
        person(c, 290, FLOOR - hp, t, shirt=(150, 96, 60), pants=(70, 50, 40), hair=(230, 230, 236), style="long",
               flip=False, arms=arms, mouth="o", talk=t > t_fist, tie=(255, 255, 255), s=0.9, jump=1.0 if st == "air" else 0.0)
        lightbulb(c, 290, FLOOR - 330 - hp, 0.8, lit=True, t=t)
        if t > t_fist: bubble(c, t - t_fist, "AND ANOTHER THING!", 560, 380, sz=28, tail=-1, tx=380)
    # Bolto on the floor at the far left, narrating
    bolto_anim(c, 110, FLOOR, t, arms="talk" if t < t_aha else ("point" if t < t_fist else "shrug"), talk=True,
               look=1, mouth="smile" if t < t_fist else "grin")
    if t < t_aha: title(c, t - 0.1, "THE STAIRS", y=200, col=WHITE, fg=INK)
    elif t < t_fist: stamp(c, t - t_aha, "AHA!", y=200, col=YEL, fg=INK, sz=70)
    else: stamp(c, t - t_fist, "STAIRCASE WIT", y=200, col=YEL, fg=INK, sz=58)
    c.shake(t, t_aha + 0.14 + 0.3, dur=0.25, amp=12)
    z = 1.0 + 0.1 * ease((t - t_fist) / 0.3) if t > t_fist else 1.0
    c.shake(t, t_fist, dur=0.3, amp=10, zoom=z, fx=540, fy=800)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # the question: Bolto under a shower head on the sunset ground, comment card YES / NO
    c = sky(t); px.ground(c, FLOOR)
    shower_head(c, BX + 40, 520, pipe_top=-10)
    drops(c, BX + 20, 550, FLOOR - 320, t, n=8, spread=60)
    t_card = 0.32 * dur
    arms = "point" if t < t_card else ("pump" if t < 0.7 * dur else "hips")
    bolto_anim(c, BX, FLOOR, t, arms=arms, talk=True, look=1 if t < t_card else 0, mouth="grin")
    if t < t_card: stamp(c, t - 0.1, "BE HONEST...", y=230, col=WHITE, fg=INK, sz=56)
    else: comment_ask(c, t - t_card, "YES", "NO", "SHOWER WINS?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # outro: BOLTO logo, big Bolto hops, a light bulb and a shower head orbit, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    obs = [(540 + 380 * math.sin(ang + k * math.pi), 760 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi), k) for k in range(2)]
    def draw(x, y, k):
        if k == 0: lightbulb(c, x, y, 0.7, lit=True, t=t)
        else: c.text("WIT!", x, y, 50, fill=YEL, sw=10)
    for x, y, d, k in obs:
        if d < 0: draw(x, y, k)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d, k in obs:
        if d >= 0: draw(x, y, k)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    d = durs
    # s1: roaster footsteps, laugh blips, loading ticks, crickets + wind for the silence, error buzzer
    for j in range(3): put(L.thump() * 0.35, S[0] + 0.05 + j * 0.25, 0.5)
    put(L.pop(), S[0] + 0.2, 0.8); put(L.thump(), S[0] + 0.3, 0.6)
    put(L.seq([784, 659, 784, 659], 0.07, 0.18), S[0] + 0.5, 0.6)
    t_load = 0.25 * d[0]; t_stuck = 0.55 * d[0]; t_err = 0.78 * d[0]
    for j in range(int((t_stuck - t_load) / 0.12)): put(L.blip(), S[0] + t_load + j * 0.12, 0.5)
    for j in range(4): put(L.cricket(), S[0] + t_stuck + j * 0.25, 0.9)
    put(L.wind(t_err - t_stuck) * 0.8, S[0] + t_stuck, 0.8)
    put(L.sq(140, 0.45, 0.3), S[0] + t_err, 0.8); put(L.thump(), S[0] + t_err, 0.8)
    # s2: shower hiss, DING, jump + landing splash, sad trombone notes
    put(L.gush(d[1]) * 0.35, S[1], 0.5)
    t_idea = 0.4 * d[1]; t_late = 0.72 * d[1]
    put(L.ding(1568), S[1] + t_idea, 1.0); put(L.chime(), S[1] + t_idea + 0.05, 0.6)
    put(L.jump(), S[1] + t_idea + 0.29, 0.6); put(L.splash(), S[1] + t_idea + 0.65, 0.6)
    put(L.pop(), S[1] + t_idea + 0.5, 0.6)
    put(L.seq([392, 370, 349, 330], 0.2, 0.2), S[1] + t_late, 0.8); put(L.thump(), S[1] + t_late, 0.6)
    # s3: siren wails, gushing flood, bubbles, power-down + smoke
    t_sir = 0.12 * d[2]; t_flood = 0.32 * d[2]; t_off = 0.68 * d[2]
    for j in range(5): put(L.tone(700, 1100, 0.25, 0.2) * 0.35, S[2] + t_sir + j * 0.3, 0.6)
    put(L.gush(1.4), S[2] + t_flood, 0.7); put(L.splash(), S[2] + t_flood + 0.2, 0.7)
    for j in range(int((d[2] - t_flood) / 0.25)): put(L.bubble(), S[2] + t_flood + 0.3 + j * 0.25, 0.4)
    put(L.tone(800, 90, 0.7, 0.5) * 0.5, S[2] + t_off, 0.9); put(L.crack(), S[2] + t_off + 0.05, 0.6)
    put(L.thump(), S[2] + t_off, 0.7)
    # s4: footsteps, reboot blips, power-up, bulbs popping, landing
    t_walk = 0.45 * d[3]; t_gen = t_walk + 0.2; t_thx = 0.76 * d[3]
    for j in range(int(t_walk / 0.3)): put(L.thump() * 0.3, S[3] + 0.1 + j * 0.3, 0.5); put(L.blip(), S[3] + 0.15 + j * 0.3, 0.4)
    put(L.powerup(), S[3] + t_walk, 0.8)
    for k in range(5): put(L.pop(), S[3] + t_gen + k * 0.12, 0.7); put(L.ding(1320 + k * 110), S[3] + t_gen + k * 0.12 + 0.03, 0.3)
    put(L.jump(), S[3] + t_gen + 0.14, 0.5); put(L.thump(), S[3] + t_gen + 0.56, 0.7)
    put(L.coin(), S[3] + t_thx, 0.5)
    # s5: footsteps, candle crackle-ish pops, the remark (blips), gasp, silence crickets, zoom thump
    for j in range(3): put(L.thump() * 0.3, S[4] + 0.1 + j * 0.3, 0.5)
    t_rem = 0.3 * d[4]; t_dumb = 0.62 * d[4]
    put(L.pop(), S[4] + t_rem, 0.8)
    for j in range(5): put(L.sq(660 + 110 * (j % 3), 0.05, 0.15), S[4] + t_rem + 0.1 + j * 0.09, 0.5)
    put(L.tone(600, 1200, 0.2, 0.15) * 0.4, S[4] + t_rem + 0.5, 0.6)
    put(L.thump(), S[4] + t_dumb, 0.8); put(L.pop(), S[4] + t_dumb + 0.2, 0.6)
    for j in range(3): put(L.cricket(), S[4] + t_dumb + 0.3 + j * 0.25, 0.9)
    # s6: door creak, footsteps down each step, AHA ding + jump, fist-shake blips
    put(L.squeak(), S[5] + 0.05, 0.9); put(L.squeak(), S[5] + 0.2, 0.7)
    t_down = 0.42 * d[5]; t_aha = t_down + 0.2; t_fist = 0.72 * d[5]
    for j in range(int(t_down / 0.22)): put(L.thump() * 0.45, S[5] + 0.1 + j * 0.22, 0.6)
    put(L.ding(1568), S[5] + t_aha, 1.0); put(L.jump(), S[5] + t_aha + 0.14, 0.5); put(L.thump(), S[5] + t_aha + 0.44, 0.7)
    put(L.pop(), S[5] + t_fist, 0.7)
    for j in range(5): put(L.sq(300 + 40 * (j % 2), 0.08, 0.2), S[5] + t_fist + 0.1 + j * 0.12, 0.5)
    put(L.seq([523, 659, 784, 1047], 0.08, 0.2), S[5] + t_fist + 0.1, 0.6)
    # s7: shower hiss, stamp slam, card pop
    put(L.gush(d[6]) * 0.25, S[6], 0.4)
    put(L.thump(), S[6] + 0.1, 0.9)
    put(L.pop(), S[6] + 0.32 * d[6], 0.9); put(L.chime(), S[6] + 0.32 * d[6] + 0.1, 0.5)
    # s8: outro landing
    put(L.jump(), S[7] + 0.55, 0.6); put(L.thump(), S[7] + 1.09, 0.6)
