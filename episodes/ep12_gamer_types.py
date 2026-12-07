"""Episode 12: EVERY TYPE OF - Every type of gamer
(Rage Quitter: GAME OVER -> controller thrown into orbit -> One More Game: 8 PM to sunrise, round 47 -> Lag Blamer
 yells at a perfectly fine router ("worst type?") -> Button Masher mashes everything and wins -> PLOT TWIST: action gamers
 track ~30% more moving things -> guess the average gamer's age: 3-2-1... 37, not a kid -> ever thrown a controller?
 yes / no -> outro)
Facts (checked 2026-12-07):
- Green & Bavelier, "Action video game modifies visual selective attention", Nature 423, 534-537 (2003). University of
  Rochester press release: action video game players "can track 30 percent more objects than nonplayers"; non-gamers who
  trained on an action game for about 10 hours also improved (Tetris players did not).
- ESA "Essential Facts" 2026 (reported by AFP, June 2026): the average American video game player is 37 years old,
  up from 29 about two decades ago; more than half of US players are 35 or older.
- No real games, consoles or logos are drawn (generic controller and TV).
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask
from rig import bolto_anim, hop, SEAT
from people import person
from props import gamepad as _gamepad, tv

PADC = (226, 230, 242)   # light controller so it reads against Bolto's black hoodie
def gamepad(*a, **k):
    k.setdefault("col", PADC); _gamepad(*a, **k)

OUT = "bolto_12_gamer_types"
VOICE = [
 "Every type of gamer. The Rage Quitter: loses one round... and the controller flies into orbit!",
 "The One More Game guy. Says it at eight p.m.... and then the sun comes up.",
 "The Lag Blamer. Every loss? My internet! His Wi-Fi is perfect. Worst type, sorry.",
 "The Button Masher. Presses everything at once... and somehow wins.",
 "Plot twist! Scientists found action gamers can keep track of about thirty percent more moving things!",
 "Now guess the average gamer's age in America. Three... two... one... thirty-seven! Not a kid!",
 "So be honest. Have YOU ever thrown a controller? Yes or no? I'll read them all.",
 "Follow Bolto for more!",
]
CAP = [
 "Every type of gamer. The Rage Quitter: loses 1 round... and the controller flies into orbit!",
 "The One More Game guy. Says it at 8 PM... and then the sun comes up.",
 "The Lag Blamer. Every loss? My internet! His Wi-Fi is perfect. Worst type, sorry.",
 "The Button Masher. Presses everything at once... and somehow wins.",
 "Plot twist! Scientists found action gamers can keep track of about 30% more moving things!",
 "Now guess the average gamer's age in America. 3... 2... 1... 37! Not a kid!",
 "So be honest. Have YOU ever thrown a controller? Yes or no? I'll read them all.",
 "Follow Bolto for more!",
]
KEY = {"gamer.", "rage", "quitter:", "controller", "orbit!", "one", "more", "game", "8", "pm...", "sun", "lag",
       "blamer.", "internet!", "perfect.", "worst", "type,", "button", "masher.", "everything", "wins.", "plot",
       "twist!", "action", "gamers", "30%", "track", "guess", "age", "3...", "2...", "1...", "37!", "kid!", "you",
       "thrown", "yes", "no?", "all.", "more!"}
STILLS = [4.0, 4.2, 4.0, 3.2, 4.5, 5.5, 3.5, 2.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
WALL = (84, 66, 120); WALL2 = (96, 76, 136); WOOD = (150, 100, 66); WOOD2 = (130, 84, 56)
COUCH = (200, 80, 80); COUCH2 = (220, 100, 96); COUCH3 = (180, 64, 64)
FLOOR = 1250
WIN = (110, 360, 560, 800)          # window opening (x0, y0, x1, y1)
TVX = 800
HOLD = ((-30, -90), (-30, -90))      # Bolto's hands together in front of his chest (holding a controller)
P_HOLD = ((10, -100), (10, -100))    # same for people.person

# ---------------- room ----------------
def room(c, t, led=True):
    """Gamer bedroom: purple wall with a window to the sky, LED strip, wood floor."""
    x0, y0, x1, y1 = WIN
    c.rect(-10, -10, W + 10, y0, fill=WALL, w=0)
    c.rect(-10, y0, x0, FLOOR, fill=WALL, w=0); c.rect(x1, y0, W + 10, FLOOR, fill=WALL, w=0)
    c.rect(x0, y1, x1, FLOOR, fill=WALL, w=0)
    for k in range(9): c.rect(k * 130 + 40, 0, k * 130 + 70, FLOOR, fill=WALL2, w=0)
    c.rect(x0 - 14, y0 - 14, x1 + 14, y1 + 14, fill=None, ol=(236, 230, 240), w=16)
    c.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(236, 230, 240), w=10)
    c.rect(x0 - 30, y1 + 8, x1 + 30, y1 + 30, fill=(236, 230, 240), w=5)
    if led:                                    # colour-cycling LED strip under the ceiling
        for k in range(12):
            hue = (k / 12 + t * 0.4) % 1
            col = (255, 80, 160) if hue < 0.33 else ((80, 200, 255) if hue < 0.66 else (150, 255, 120))
            c.rect(k * 92, 300, k * 92 + 92, 314, fill=col, w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=WOOD, w=6)
    for r in range(6):
        y = FLOOR + 40 + r * 110
        c.line([(-10, y), (W + 10, y)], fill=WOOD2, w=6)
        for k in range(4):
            xx = (k * 300 + r * 140) % 1200
            c.line([(xx, y), (xx, y + 110)], fill=WOOD2, w=6)
    c.rect(-10, FLOOR - 16, W + 10, FLOOR, fill=(60, 44, 70), w=5)

def couch(c):
    """Couch on the left; seat top is FLOOR - SEAT so a sitting Bolto lines up."""
    c.rect(110, 1060, 470, 1180, fill=COUCH, w=7, r=20)
    c.rect(100, FLOOR - SEAT - 0, 480, FLOOR - SEAT + 40, fill=COUCH2, w=7, r=10)
    c.rect(92, 1110, 150, FLOOR - 10, fill=COUCH3, w=7, r=14); c.rect(430, 1110, 488, FLOOR - 10, fill=COUCH3, w=7, r=14)
    for x in (120, 460): c.rect(x - 10, FLOOR - 12, x + 10, FLOOR, fill=INK, w=0)

def screen_text(c, box, txt, col, sz=40, dy=0):
    """Text on a TV screen; "\n" splits it into lines (the pixel font is never smaller than 48 px a letter)."""
    x0, y0, x1, y1 = box
    lines = txt.split("\n")
    for i, ln in enumerate(lines):
        c.text(ln, (x0 + x1) / 2, (y0 + y1) / 2 + dy + (i - (len(lines) - 1) / 2) * 60, sz, fill=col, sw=6)

def game_on_screen(c, box, t, hp_l=1.0, hp_r=1.0):
    """Two tiny pixel fighters bouncing at each other with health bars."""
    x0, y0, x1, y1 = box
    c.rect(x0 + 10, y0 + 12, x0 + 10 + 120 * hp_l, y0 + 26, fill=GRN, w=3)
    c.rect(x1 - 10 - 120 * hp_r, y0 + 12, x1 - 10, y0 + 26, fill=RED, w=3)
    gy = y1 - 20
    c.line([(x0, gy), (x1, gy)], fill=(80, 90, 140), w=4)
    for k, (fx, col) in enumerate(((x0 + 90 + 30 * math.sin(t * 6), (90, 200, 255)), (x1 - 90 - 30 * math.sin(t * 6 + 1), (255, 120, 90)))):
        jy = abs(math.sin(t * 5 + k)) * 30
        c.rect(fx - 18, gy - 70 - jy, fx + 18, gy - jy, fill=col, w=4)
        c.rect(fx - 12, gy - 96 - jy, fx + 12, gy - 70 - jy, fill=(255, 220, 180), w=4)

def bubble(c, x, y, q, txt, sz=34, col=WHITE, fg=INK):
    if q <= 0: return
    wd = c.tw(txt, sz) / 2 + 36
    c.rect(x - wd * q, y - 50 * q, x + wd * q, y + 50 * q, fill=col, w=6, r=20)
    c.poly([(x - 20, y + 46 * q), (x + 14, y + 46 * q), (x - 30, y + 90 * q)], fill=col, w=0)
    if q > 0.8: c.text(txt, x, y, sz, fill=fg, sw=0)

def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    q = back(u / 0.3)
    if q <= 0: return
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def held_pad(c, x, feet, t, sit=False, mash=0.0, lit=None):
    """Controller in Bolto's hands (use with arms=HOLD). Hands sit 120 px above the feet standing, 90 sitting."""
    j = mash * 6 * math.sin(t * 40)
    gamepad(c, x - 3 + j, feet - (90 if sit else 120) + (-6 if (t % 1.6) < 0.8 and not sit else 0) + abs(j) * 0.5, 0.42, lit=lit)

def sparkles(c, x, y, t, n=6, r=60, col=YEL):
    for k in range(n):
        a = k / n * 2 * math.pi + t * 3
        rr = r * (0.7 + 0.3 * math.sin(t * 9 + k))
        sx, sy = x + rr * math.cos(a), y + rr * math.sin(a)
        c.rect(sx - 6, sy - 6, sx + 6, sy + 6, fill=col, w=0)

def confetti(c, t, t0, n=40, seed=5, y0=300):
    u = t - t0
    if u <= 0: return
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(40, 1040) + 40 * math.sin(u * 4 + k)
        y = y0 - rnd.uniform(0, 400) + u * rnd.uniform(380, 640)
        if y > FLOOR - 10: continue
        col = (YEL, RED, GRN, BLUE, (255, 120, 200))[k % 5]
        c.rect(x - 9, y - 6, x + 9, y + 6, fill=col, w=0)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: Bolto plays, GAME OVER, he springs off the couch and hurls the controller into orbit
    c = sky(t); room(c, t); couch(c)
    box = tv(c, TVX, FLOOR)
    t_lose = 0.40 * dur; t_up = t_lose + 0.35; t_wind = 0.58 * dur; t_throw = t_wind + 0.3
    bx = 290
    if t < t_lose: game_on_screen(c, box, t, 0.3, 0.6)
    else:
        if int(t * 4) % 2 or t < t_lose + 0.5: screen_text(c, box, "GAME\nOVER", RED, 30)
    hp, sq, st = hop(t, t_up, air=0.38, h=110)
    if st == "before":
        bolto_anim(c, bx, FLOOR, t, sit=True, arms=HOLD, talk=True, look=1, mouth="smile" if t < t_lose else "o")
        held_pad(c, bx, FLOOR, t, sit=True, mash=1.0 if t < t_lose else 0, lit=int(t * 12) % 4)
    elif st == "crouch":
        bolto_anim(c, bx, FLOOR, t, sit=True, squash=sq, arms=HOLD, talk=True, look=1, mouth="o")
        held_pad(c, bx, FLOOR, t, sit=True)
    else:
        arms = ("up" if st == "air" else "hips") if t < t_wind else ("up" if t < t_throw else "point")
        bolto_anim(c, bx, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
                   mouth="o" if t < t_throw else "grin")
        if t < t_wind: held_pad(c, bx, FLOOR - hp, t)
        elif t < t_throw: gamepad(c, bx, FLOOR - 330, 0.42, ang=-20)
    if t > t_throw:                      # the throw: spins up and off the top of the frame
        u = t - t_throw
        if u < 0.6:
            gamepad(c, lerp(bx, 760, u / 0.6), FLOOR - 330 - 1900 * u + 900 * u * u, 0.5, ang=u * 1100)
        u2 = t - t_throw - 0.7           # ...then crosses the sky outside the window, tiny, in orbit
        if u2 > 0:
            ox = lerp(WIN[0] + 40, WIN[2] - 40, min(1, u2 / 1.6)); oy = 470 - 50 * math.sin(u2 * 2)
            for k in range(1, 5): c.rect(ox - k * 26 - 4, oy + k * 6 - 4, ox - k * 26 + 4, oy + k * 6 + 4, fill=YEL, w=0)
            gamepad(c, ox, oy, 0.28, ang=u2 * 400)
            sparkles(c, ox, oy, t, n=5, r=46)
            if u2 > 0.2: bubble(c, 820, 560, back((u2 - 0.2) / 0.3), "ORBIT!", 40, YEL)
    if t < 0.24 * dur: title(c, t, "GAMER TYPES", y=200)
    else: title(c, t - 0.24 * dur, "#1 RAGE QUIT", y=200, col=RED, fg=WHITE)
    c.shake(t, t_lose, dur=0.25, amp=10)
    c.shake(t, t_up + 0.14 + 0.38, dur=0.25, amp=14)
    z = 1.0 + 0.15 * ease((t - t_lose) / 0.25) * (1 - ease((t - t_up) / 0.3)) if t > t_lose else 1.0
    c.shake(t, t_throw, dur=0.3, amp=16, zoom=z, fx=540, fy=950)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # one more game: clock races from 8 PM to 6 AM, rounds count up, the sun rises in the window
    t_dawn = 0.64 * dur
    if t < t_dawn: c = sky(t, kind="night")
    else: c = sky(t, kind="dawn", sx=335, sy=lerp(860, 640, ease((t - t_dawn) / 1.0)))
    room(c, t); couch(c)
    box = tv(c, TVX, FLOOR)
    k = ease(min(1, max(0, (t - 0.2 * dur) / (t_dawn - 0.2 * dur))))
    mins = int(20 * 60 + k * 600)
    hh = (mins // 60) % 24; mm = (mins % 60) // 10 * 10
    h12 = hh % 12 or 12; ap = "PM" if 12 <= hh < 24 else "AM"
    c.rect(700, 560, 900, 660, fill=(30, 30, 40), w=6, r=10)          # digital wall clock
    c.text(f"{h12}:{mm:02d}", 800, 600, 34, fill=RED if t >= t_dawn else (120, 255, 140), sw=0)
    c.text(ap, 800, 640, 20, fill=WHITE, sw=0)
    rnd = int(1 + k * 46)
    game_on_screen(c, box, t)
    screen_text(c, box, f"RND {rnd}", YEL, 26, dy=-70)
    bx = 290
    if t < t_dawn:
        bolto_anim(c, bx, FLOOR, t, sit=True, arms=HOLD, talk=True, look=1, mouth="grin")
        held_pad(c, bx, FLOOR, t, sit=True, mash=0.6, lit=int(t * 10) % 4)
        if t > 0.18 * dur: bubble(c, bx, 860, back((t - 0.18 * dur) / 0.3), "ONE MORE...", 26)
    else:
        bolto_anim(c, bx, FLOOR, t, sit=True, arms="shrug", talk=True, look=-1, mouth="o")
        gamepad(c, bx + 6, FLOOR - SEAT - 14, 0.42)
        stamp(c, t - t_dawn - 0.2, "6 AM?!", y=430, col=(255, 160, 80), fg=WHITE, sz=64)
        for kk in range(2):                                            # birds fly past the window
            u = t - t_dawn - 0.3 - kk * 0.3
            if u > 0:
                bxx = WIN[0] + 30 + u * 260; byy = 450 + kk * 60 + 10 * math.sin(u * 8)
                if bxx < WIN[2] - 20:
                    wing = 14 if int(u * 8) % 2 else -6
                    c.line([(bxx - 20, byy - wing), (bxx, byy), (bxx + 20, byy - wing)], fill=INK, w=6)
    title(c, t, "#2 ONE MORE GAME", y=200, col=BLUE, fg=WHITE)
    if t >= t_dawn and t < t_dawn + 0.07: c.rect(0, 0, W, FLOOR, fill=(255, 240, 220), w=0)
    c.shake(t, t_dawn, dur=0.3, amp=12, zoom=1.0 + 0.15 * ease((t - t_dawn) / 0.3) * (1 - ease((t - t_dawn - 0.9) / 0.4)) if t > t_dawn else 1.0, fx=540, fy=900)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def side_table(c, x):
    c.rect(x - 56, FLOOR - 170, x + 56, FLOOR - 150, fill=(170, 120, 80), w=6)
    for lx in (x - 44, x + 44): c.rect(lx - 7, FLOOR - 150, lx + 7, FLOOR, fill=(130, 88, 56), w=5)

def router(c, x, base, t, mood="hurt", arcs=True):
    """Little Wi-Fi router with two antennas, sitting on `base`, with a cartoon face."""
    for ax in (x - 30, x + 30): c.rect(ax - 5, base - 110, ax + 5, base - 40, fill=(40, 40, 52), w=4)
    c.rect(x - 50, base - 48, x + 50, base, fill=(236, 236, 244), w=6, r=8)
    for k in range(4): c.rect(x - 34 + k * 16, base - 14, x - 26 + k * 16, base - 8, fill=GRN, w=0)
    ey = base - 32; look = -4
    for sx in (-16, 16): c.rect(x + sx - 5 + look, ey - 7, x + sx + 5 + look, ey + 5, fill=INK, w=0)
    if mood == "hurt":
        c.line([(x - 26, ey - 14), (x - 8, ey - 18)], fill=INK, w=5); c.line([(x + 26, ey - 14), (x + 8, ey - 18)], fill=INK, w=5)
        c.ell(x + 40, ey - 30 + (t * 60) % 30, 6, 9, fill=(140, 210, 255), w=3)
    if arcs:
        p = 0.5 + 0.5 * math.sin(t * 6)
        for k in range(3):
            r = 40 + k * 34
            c.arc(x, base - 120, r, r * 0.8, 220, 320, fill=GRN if p > k / 3 else (120, 200, 130), w=10)

def s3(t, dur):  # the lag blamer: storms in, points at the perfect router, MY WI-FI!; router: 100%; WORST TYPE?
    c = sky(t, kind="night"); room(c, t); couch(c)
    box = tv(c, 870, FLOOR, w=290)
    if int(t * 3) % 2 == 0 or t < 0.6: screen_text(c, box, "YOU\nLOSE", RED, 30)
    rx = 590
    side_table(c, rx); router(c, rx, FLOOR - 170, t)
    t_stop = 1.0
    a = ease(min(1, t / t_stop)); bx = lerp(60, 330, a)
    if t < t_stop:
        bolto_anim(c, bx, FLOOR, t, walk=(bx - 60) / 140, arms="flail", talk=True, look=1, mouth="o")
    else:
        arms = "point" if t < 0.66 * dur else "hips"
        bolto_anim(c, bx + (4 * math.sin(t * 40) if t < 0.4 * dur else 0), FLOOR, t, arms=arms, talk=True, look=1,
                   mouth="o" if t < 0.4 * dur else "smile")
    if 0.18 * dur < t < 0.5 * dur: bubble(c, 300, 880, back((t - 0.18 * dur) / 0.25), "MY WI-FI!!", 34, RED, WHITE)
    if t > 0.42 * dur:
        q = back((t - 0.42 * dur) / 0.3)
        if q > 0:
            c.rect(rx - 130 * q, 900 - 40 * q, rx + 130 * q, 900 + 40 * q, fill=GRN, w=6, r=16)
            if q > 0.8: c.text("100%", rx, 902, 34, fill=WHITE, sw=0)
    if t > 0.68 * dur: stamp(c, t - 0.68 * dur, "WORST TYPE?", y=440, col=RED, fg=WHITE, sz=50)
    title(c, t, "#3 LAG BLAMER", y=200, col=(255, 140, 80), fg=WHITE)
    c.shake(t, 0.18 * dur, dur=0.25, amp=12)
    z = 1.0 + 0.2 * ease((t - 0.68 * dur) / 0.3) * (1 - ease((t - 0.68 * dur - 0.9) / 0.4)) if t > 0.68 * dur else 1.0
    c.shake(t, 0.68 * dur, dur=0.3, amp=14, zoom=z, fx=480, fy=900)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # button masher: hands a blur, every button flashes, the TV goes COMBO x99... YOU WIN! He shrugs
    c = sky(t); room(c, t); couch(c)
    box = tv(c, TVX, FLOOR)
    t_win = 0.62 * dur
    bx = 290
    rnd = random.Random(int(t * 15))
    lit = {i for i in range(4) if rnd.random() < 0.5}
    if t < t_win:
        game_on_screen(c, box, t * 3, 0.5, max(0.05, 1 - t / t_win))
        if int(t * 6) % 2: screen_text(c, box, f"x{min(99, int(t * 30))}", YEL, 28, dy=-60)
        bolto_anim(c, bx + 3 * math.sin(t * 50), FLOOR, t, sit=True, arms=HOLD, talk=True, look=1, mouth="grin")
        held_pad(c, bx, FLOOR, t, sit=True, mash=2.0, lit=lit)
        q = back((t - 0.3) / 0.3)                      # close-up card of the controller
        if q > 0:
            c.rect(540 - 300 * q, 460 - 150 * q, 540 + 300 * q, 460 + 150 * q, fill=WHITE, w=8, r=30)
            if q > 0.8:
                gamepad(c, 540 + 8 * math.sin(t * 45), 470, 2.3, lit=lit)
                for k in range(5):
                    a = k * 1.3 + t * 7
                    c.text("!", 540 + 270 * math.cos(a) * 0.9, 470 + 120 * math.sin(a), 40, fill=RED, sw=6)
    else:
        screen_text(c, box, "YOU\nWIN!", YEL, 32)
        bolto_anim(c, bx, FLOOR, t, sit=True, arms="shrug", talk=True, look=-1, mouth="o")
        gamepad(c, bx + 6, FLOOR - SEAT - 14, 0.42)
        confetti(c, t, t_win)
        stamp(c, t - t_win - 0.1, "HOW?!", y=460, col=GRN, fg=WHITE, sz=64)
    title(c, t, "#4 BUTTON MASHER", y=200, col=GRN, fg=WHITE)
    z = 1.0 + 0.2 * ease((t - t_win) / 0.3) * (1 - ease((t - t_win - 0.8) / 0.4)) if t > t_win else 1.0
    c.shake(t, t_win, dur=0.3, amp=16, zoom=z, fx=540, fy=900)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def ball_pos(i, t, x0, y0, x1, y1, seed):
    rnd = random.Random(seed * 100 + i)
    vx, vy = rnd.uniform(120, 220) * rnd.choice((-1, 1)), rnd.uniform(110, 200) * rnd.choice((-1, 1))
    px0, py0 = rnd.uniform(0, 1), rnd.uniform(0, 1)
    wd, ht = x1 - x0 - 60, y1 - y0 - 60
    def tri(v, L):
        v = v % (2 * L); return v if v < L else 2 * L - v
    return x0 + 30 + tri(px0 * wd + vx * t, wd), y0 + 30 + tri(py0 * ht + vy * t, ht)

def s5(t, dur):  # PLOT TWIST: two screens of bouncing balls; the gamer keeps rings on more of them: +30%
    c = sky(t); px.ground(c, FLOOR)
    t_tw = 1.1; t_rev = 0.62 * dur
    panels = ((40, 520, 510, 900, "NON-GAMER", 3, 1), (570, 520, 1040, 900, "GAMER", 4, 2))
    if t > t_tw:
        for x0, y0, x1, y1, lab, ntr, seed in panels:
            q = back((t - t_tw - (0.15 if seed == 2 else 0)) / 0.3)
            if q <= 0: continue
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            c.rect(cx - (cx - x0) * q, cy - (cy - y0) * q, cx + (cx - x0) * q, cy + (cy - y0) * q, fill=(20, 24, 50), w=8, r=14)
            if q < 0.9: continue
            c.text(lab, cx, y0 - 34, 34, fill=WHITE if seed == 1 else YEL, sw=8)
            for i in range(8):
                bxp, byp = ball_pos(i, t, x0, y0, x1, y1, seed)
                c.ell(bxp, byp, 18, 18, fill=(150, 160, 210), w=4)
                if i < ntr:
                    c.ell(bxp, byp, 32, 32, fill=None, ol=YEL if seed == 2 else (255, 255, 255), w=6)
    if t < t_tw + 0.2:
        q = back(t / 0.25)
        c.rect(540 - 360 * q, 400 - 110 * q, 540 + 360 * q, 400 + 110 * q, fill=YEL, w=10, r=24)
        if q > 0.7: c.text("PLOT TWIST!", 540, 404, 64, fill=INK, sw=0)
    else: title(c, t - t_tw - 0.2, "ACTION GAMERS", y=200)
    if t > t_rev:
        stamp(c, t - t_rev, "+30% MORE!", y=380, col=GRN, fg=WHITE, sz=60)
        sparkles(c, 805, 710, t, n=8, r=200)
    person(c, 270, FLOOR, t, shirt=(120, 170, 120), hair=(140, 90, 50), arms="shrug" if t > t_rev else "down",
           mouth="o", talk=False)
    hp, sq, st = hop(t, t_rev - 0.1, air=0.42, h=150)
    bolto_anim(c, 800, FLOOR - hp, t, squash=sq, arms=("talk" if t < t_tw else "point_l") if st == "before" else ("up" if st == "air" else "pump"),
               jump=1.0 if st == "air" else 0.0, talk=True, look=-1, mouth="o" if t < t_tw else "grin")
    c.shake(t, 0.15, dur=0.3, amp=16, zoom=1.0 + 0.2 * ease(t / 0.2) if t < t_tw else 1.0)
    c.shake(t, t_rev - 0.1 + 0.14 + 0.42, dur=0.25, amp=12)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # guess the age: 3-2-1 pill, BIG 37, a grown-up gamer walks in with his controller
    c = sky(t); room(c, t); couch(c)
    box = tv(c, TVX, FLOOR)
    game_on_screen(c, box, t)
    t3, t2, t1, t_rev = 0.45 * dur, 0.55 * dur, 0.64 * dur, 0.73 * dur
    if t < t3: title(c, t, "AVERAGE AGE?", y=200)
    elif t < t_rev:
        n = "3" if t < t2 else ("2" if t < t1 else "1")
        tk = t3 if n == "3" else (t2 if n == "2" else t1)
        q = back((t - tk) / 0.2)
        c.rect(540 - 140 * q, 430 - 110 * q, 540 + 140 * q, 430 + 110 * q, fill=RED, w=8, r=60)
        if q > 0.7: c.text(n, 540, 436, 110, fill=WHITE, sw=0)
        title(c, t, "GUESS!", y=200)
    else:
        u = t - t_rev
        q = back(u / 0.3)
        c.rect(540 - 200 * q, 430 - 140 * q, 540 + 200 * q, 430 + 140 * q, fill=YEL, w=10, r=40)
        if q > 0.7: c.text("37", 540, 440, 150, fill=INK, sw=0)
        title(c, u - 0.3, "NOT A KID!", y=200, col=GRN, fg=WHITE)
        a = ease(min(1, u / 1.0)); gx = lerp(1150, 780, a)
        person(c, gx, FLOOR, t, shirt=(240, 240, 235), tie=(70, 90, 160), glasses=True, hair=(110, 80, 60),
               arms=P_HOLD, walk=(1150 - gx) / 160 if a < 1 else None, flip=True, mouth="smile", talk=a >= 1)
        bob = -6 if (t % 1.8) < 0.9 and a >= 1 else 0
        gamepad(c, gx, FLOOR - 144 + bob, 0.42, lit=int(t * 8) % 4)
    hp, sq, st = hop(t, t_rev - 0.14, air=0.42, h=150)
    arms = "talk" if t < t3 else ("cover" if st == "before" else ("up" if st == "air" else "point"))
    bolto_anim(c, 300, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="o" if t > t3 else "smile")
    z = 1.0 + 0.15 * ease((t - t_rev) / 0.25) * (1 - ease((t - t_rev - 0.8) / 0.4)) if t > t_rev else 1.0
    c.shake(t, t_rev, dur=0.3, amp=16, zoom=z, fx=540, fy=800)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # ever thrown a controller? Bolto juggles one; YES / NO comment card
    c = sky(t); room(c, t); couch(c)
    box = tv(c, TVX, FLOOR)
    screen_text(c, box, "PAUSED", WHITE, 34)
    bx = 560
    u = (t * 1.4) % 1
    gy = FLOOR - 330 - 260 * 4 * u * (1 - u)
    gamepad(c, bx + 70, gy, 0.42, ang=u * 360)
    arms = ((8, 0), (150, 10)) if u < 0.2 or u > 0.85 else ((8, 0), (120, 40))
    if t > 0.55 * dur: arms = ((55, 75), (150, 10) if (u < 0.2 or u > 0.85) else (120, 40))
    bolto_anim(c, bx, FLOOR, t, arms=arms, talk=True, look=1 if t < 0.55 * dur else 0, mouth="grin")
    comment_ask(c, t - 0.3, "YES", "NO", "EVER THROWN ONE?", y=560)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # outro: BOLTO logo, big Bolto hops, two controllers orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    pads = [(540 + 380 * math.sin(ang + k * math.pi), 820 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi), k) for k in range(2)]
    for x, y, d, k in pads:
        if d < 0: gamepad(c, x, y, 0.6, ang=t * 120 + k * 90, lit=int(t * 6) % 4)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d, k in pads:
        if d >= 0: gamepad(c, x, y, 0.6, ang=t * 120 + k * 90, lit=int(t * 6) % 4)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    rng = L.rng
    d = durs
    # s1: button clicks, GAME OVER jingle down, spring off the couch, landing, throw whoosh, orbit sparkle
    t_lose = 0.40 * d[0]; t_up = t_lose + 0.35; t_throw = 0.58 * d[0] + 0.3
    for k in range(int(t_lose / 0.09)): put(L.blip(), S[0] + k * 0.09, 0.3)
    put(L.seq([523, 440, 349, 262], 0.12, 0.22), S[0] + t_lose, 0.8); put(L.crack(), S[0] + t_lose, 0.5)
    put(L.jump(), S[0] + t_up + 0.1, 0.8); put(L.thump(), S[0] + t_up + 0.52, 0.9)
    put(L.whoosh(0.5), S[0] + t_throw, 0.9); put(L.tone(600, 1800, 0.6, 0.4) * 0.3, S[0] + t_throw + 0.1, 0.6)
    put(L.ding(1760), S[0] + t_throw + 0.75, 0.5); put(L.chime(), S[0] + t_throw + 1.0, 0.5)
    # s2: steady clicks, clock beeps racing, a whoosh into the dawn, birds chirping
    t_dawn = 0.64 * d[1]
    for k in range(int(t_dawn / 0.16)): put(L.blip(), S[1] + k * 0.16, 0.22)
    for k in range(12): put(L.sq(1500, 0.03, 0.12), S[1] + 0.2 * d[1] + k * (t_dawn - 0.2 * d[1]) / 12, 0.4)
    put(L.rise(0.6), S[1] + t_dawn - 0.6, 0.4); put(L.crack(), S[1] + t_dawn, 0.5)
    for k in range(5): put(L.chirp(), S[1] + t_dawn + 0.3 + k * 0.25, 0.6)
    # s3: losing buzzer, stomping footsteps, angry blips, error beep from the router, stamp slam
    put(L.sq(110, 0.5, 0.25, 0.3), S[2] + 0.05, 0.7)
    for k in range(5): put(L.thump() * 0.5, S[2] + 0.1 + k * 0.2, 0.6)
    for k in range(6): put(L.blip(), S[2] + 0.18 * d[2] + k * 0.07, 0.4)
    put(L.ding(1980), S[2] + 0.42 * d[2], 0.5); put(L.coin(), S[2] + 0.45 * d[2], 0.4)
    put(L.thump(), S[2] + 0.68 * d[2], 0.9); put(L.crack(), S[2] + 0.68 * d[2] + 0.02, 0.6)
    # s4: frantic button mashing, combo rise, win fanfare, confetti pops
    t_win = 0.62 * d[3]
    for k in range(int(t_win / 0.05)): put(L.blip(), S[3] + k * 0.05, 0.25)
    put(L.rise(t_win), S[3], 0.3)
    put(L.powerup(), S[3] + t_win, 0.8); put(L.boom(), S[3] + t_win, 0.4)
    for k in range(6): put(L.pop(), S[3] + t_win + 0.1 + k * 0.12, 0.6)
    # s5: twist slam, panels pop, balls bouncing ticks, +30% ding, jump
    put(L.boom(), S[4] + 0.15, 0.9); put(L.seq([988, 784, 988, 1319], 0.08, 0.18), S[4] + 0.3, 0.6)
    put(L.pop(), S[4] + 1.1, 0.8); put(L.pop(), S[4] + 1.25, 0.8)
    for k in range(int((d[4] - 1.4) / 0.3)): put(L.bubble(), S[4] + 1.4 + k * 0.3, 0.4)
    t_rev = 0.62 * d[4]
    put(L.coin(), S[4] + t_rev, 0.7); put(L.jump(), S[4] + t_rev - 0.1 + 0.14, 0.7); put(L.thump(), S[4] + t_rev + 0.46, 0.8)
    # s6: countdown beeps, reveal fanfare + slam, footsteps of the grown-up gamer
    for k, f in enumerate((0.45, 0.55, 0.64)): put(L.sq(660, 0.12, 0.25, 0.08), S[5] + f * d[5], 0.7)
    t_rev = 0.73 * d[5]
    put(L.sq(1320, 0.3, 0.25, 0.15), S[5] + t_rev, 0.7); put(L.boom(), S[5] + t_rev, 0.7)
    put(L.seq([659, 784, 988, 1319, 1568], 0.07, 0.18), S[5] + t_rev + 0.1, 0.6)
    for k in range(5): put(L.thump() * 0.3, S[5] + t_rev + 0.1 + k * 0.2, 0.5)
    # s7: card pop, controller toss whooshes and catch taps
    put(L.pop(), S[6] + 0.3, 0.9); put(L.chime(), S[6] + 0.4, 0.5)
    k = 0
    while k / 1.4 < d[6] - 0.3:
        put(L.whoosh(0.25) * 0.5, S[6] + k / 1.4 + 0.05, 0.4); put(L.squeak(), S[6] + (k + 1) / 1.4 - 0.02, 0.4); k += 1
    # s8: outro landing
    put(L.jump(), S[7] + 0.55, 0.6); put(L.thump(), S[7] + 1.09, 0.6)
