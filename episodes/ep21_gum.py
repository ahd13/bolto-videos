"""Episode 21: WHAT IF - What happens if you swallow gum?
(Bolto blows a bubble, POP, GULP, "7 YEARS?!" -> inside the stomach the acid splashes the gum: NOPE, gum base can't
 be digested -> sugar and flavour fly off, Bolto surfs the rubbery leftover down the gut -> guess how long it stays,
 3-2-1 -> DAYS! it walks out the EXIT door within a week, in one piece -> MYTH stamp: doctors with tiny cameras never
 find years-old gum -> but a 1998 report: 3 kids blocked by big gum balls, Bolto can't push it -> did you believe the
 myth? yes / no -> outro)
Facts (checked 2026-12-10):
- Mayo Clinic, "Swallowing gum: Is it harmful?": the body can't digest gum, but it does not stay in the stomach for
  seven years; it moves through the digestive system mostly intact and leaves in the stool. Very rarely, large amounts
  swallowed (with constipation) have blocked children's intestines.
- Scientific American, "Fact or Fiction?: Chewing Gum Takes Seven Years to Digest": the 7-year idea has little basis
  in fact (pediatric gastroenterologist David Milov); doctors doing colonoscopies and capsule endoscopy don't find
  years-old gum, the gum they see is usually no more than a week old. Sweeteners are broken down, the gum base is
  largely indigestible (FDA: "nonnutritive masticatory substance").
- Milov, Andres, Erhart & Bailey, "Chewing gum bezoars of the gastrointestinal tract", Pediatrics 102(2), 1998:
  three children with blockages from swallowed gum.
- No real brands or logos are drawn.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, comment_ask
from rig import bolto_anim, hop, SEAT
from people import person
from props import doorway, door

OUT = "bolto_21_gum"
VOICE = [
 "Oops. Bolto just swallowed his gum. Does it really stay in you for seven years?!",
 "Stomach acid attacks it... and fails. Your body can't digest gum base!",
 "The sugar and flavor? Gone fast. The rubbery part just rides along. Surf's up!",
 "So how long does it stay? Guess first. Three, two, one...",
 "Days! Doctors say it usually comes out within a week. In one piece. Bye!",
 "Seven years? Total myth. Doctors with tiny cameras never find years-old gum.",
 "But don't swallow tons! In nineteen ninety-eight, doctors reported three kids blocked by gum balls!",
 "Be honest. Did you believe the seven-year myth? Yes or no?",
 "Follow Bolto for more!",
]
CAP = [
 "Oops. Bolto just swallowed his gum. Does it really stay in you for 7 years?!",
 "Stomach acid attacks it... and fails. Your body can't digest gum base!",
 "The sugar and flavor? Gone fast. The rubbery part just rides along. Surf's up!",
 "So how long does it stay? Guess first. 3, 2, 1...",
 "Days! Doctors say it usually comes out within a week. In one piece. Bye!",
 "7 years? Total myth. Doctors with tiny cameras never find years-old gum.",
 "But don't swallow tons! In 1998, doctors reported 3 kids blocked by gum balls!",
 "Be honest. Did you believe the 7-year myth? Yes or no?",
 "Follow Bolto for more!",
]
KEY = {"oops.", "swallowed", "gum.", "7", "years?!", "acid", "fails.", "can't", "digest", "base!", "sugar", "flavor?",
       "gone", "fast.", "rubbery", "rides", "surf's", "up!", "long", "guess", "first.", "3,", "2,", "1...", "days!",
       "week.", "one", "piece.", "bye!", "years?", "total", "myth.", "tiny", "cameras", "never", "years-old",
       "tons!", "1998,", "3", "kids", "blocked", "balls!", "honest.", "7-year", "myth?", "yes", "no?", "more!"}
STILLS = [4.6, 4.8, 4.8, 1.0, 4.6, 5.5, 6.3, 0.6, 1.0]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
PINK = (255, 120, 180); PINK_D = (214, 80, 140); PINK_L = (255, 190, 220)
GUT = (150, 46, 70); GUT2 = (176, 62, 88); GUT3 = (120, 34, 58); FOLD = (206, 92, 116)
ACID = (120, 210, 60); ACID_D = (80, 160, 40)
FLOOR = 1250

# ---------------- helpers ----------------
def breath(t): return -1 if (t % 1.6) < 0.8 else 0

def bhand(cx, feet, ang, side, t, flip=False):
    """Logical position of Bolto's hand (side -1 = screen-left arm, +1 = right) for arm angles ang."""
    shx = (-10.5 if side < 0 else 9.5) * 6; shy = feet + (-22.5 + breath(t)) * 6
    a1, b = ang; a2 = a1 + b
    ex = shx + side * math.sin(math.radians(a1)) * 27.6; ey = shy + math.cos(math.radians(a1)) * 27.6
    hx = ex + side * math.sin(math.radians(a2)) * 25.2; hy = ey + math.cos(math.radians(a2)) * 25.2
    return (cx - hx if flip else cx + hx), hy

def mouth_xy(cx, feet, t):
    """Where Bolto's mouth is (logical px), for bubbles and the gulp."""
    return cx + 3, feet - 186 + breath(t) * 6

def gum(c, x, y, r=60, face="happy", t=0.0, sq=1.0):
    """Pink gum blob with a cartoon face, centred on (x, y). sq < 1 squashes it flatter."""
    rx, ry = r * (2 - sq), r * sq
    c.ell(x, y, rx, ry, fill=PINK, w=6)
    c.ell(x - rx * 0.35, y - ry * 0.4, rx * 0.25, ry * 0.18, fill=PINK_L, w=0)
    c.ell(x + rx * 0.3, y + ry * 0.35, rx * 0.2, ry * 0.12, fill=PINK_D, w=0)
    if not face or r < 22: return
    k = r / 60; blink = (t % 3.1) < 0.12
    for sx in (-1, 1):
        ex = x + sx * 20 * k
        if blink or (face == "wink" and sx > 0): c.line([(ex - 8 * k, y - 8 * k), (ex + 8 * k, y - 8 * k)], fill=INK, w=5)
        else:
            c.rect(ex - 8 * k, y - 18 * k, ex + 8 * k, y + 2 * k, fill=WHITE, w=4)
            c.rect(ex - 3 * k, y - 12 * k, ex + 5 * k, y, fill=INK, w=0)
    if face in ("happy", "wink"): c.arc(x, y + 12 * k, 16 * k, 10 * k, 10, 170, fill=INK, w=5)
    elif face == "o": c.ell(x, y + 20 * k, 8 * k, 10 * k, fill=INK, w=0)
    elif face == "smug": c.line([(x - 14 * k, y + 20 * k), (x + 16 * k, y + 14 * k)], fill=INK, w=5)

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

def shock(c, x, y, t, t0):
    q = back((t - t0) / 0.2)
    if q <= 0: return
    c.text("!", x - 14, y - 10 * q, 54 * q, fill=YEL, sw=6); c.text("!", x + 16, y - 24 * q, 54 * q, fill=YEL, sw=6)

def street(c):
    """Sunset street: low houses in silhouette and a pavement."""
    for (x0, x1, h, roof) in ((-20, 240, 300, True), (260, 470, 220, False), (640, 900, 340, True), (910, 1100, 250, False)):
        c.rect(x0, FLOOR - h, x1, FLOOR, fill=(92, 62, 96), w=6)
        if roof: c.poly([(x0 - 14, FLOOR - h), ((x0 + x1) / 2, FLOOR - h - 110), (x1 + 14, FLOOR - h)], fill=(70, 46, 76), w=6)
        for wx in range(int(x0) + 50, int(x1) - 50, 110):
            c.rect(wx, FLOOR - h + 60, wx + 54, FLOOR - h + 120, fill=(255, 200, 110), w=5)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(120, 110, 126), w=6)
    for k in range(6): c.line([(k * 200 + 40, FLOOR + 6), (k * 200 + 40, FLOOR + 90)], fill=(100, 92, 108), w=6)
    c.rect(-10, FLOOR + 90, W + 10, FLOOR + 110, fill=(150, 140, 156), w=5)
    c.rect(-10, FLOOR + 110, W + 10, px.H + 10, fill=(70, 66, 80), w=6)

def gut_wall(c, t, scroll=0.0):
    """Inside the body: dark red wall with wavy pink folds (they slide left by `scroll` px)."""
    c.rect(-10, -10, W + 10, px.H + 10, fill=GUT, w=0)
    for r in range(9):
        y = 60 + r * 150
        off = (scroll * (0.6 + 0.1 * r)) % 240
        pts = [(x - off, y + 22 * math.sin((x - off) / 80 + r + t * 1.5)) for x in range(-240, W + 260, 40)]
        c.line(pts, fill=GUT2 if r % 2 else FOLD, w=14)
    for k in range(5):                                    # little glistening dots
        x = (k * 260 + 90 - scroll * 0.8) % 1200 - 60
        c.rect(x, 330 + (k % 3) * 300, x + 12, 342 + (k % 3) * 300, fill=PINK_L, w=0)

def acid_pool(c, t, y=1180, x0=-10, x1=W + 10):
    pts = [(x, y + 10 * math.sin(x / 70 + t * 4)) for x in range(int(x0), int(x1) + 40, 40)]
    c.poly(pts + [(x1, px.H + 10), (x0, px.H + 10)], fill=ACID, w=6)
    for k in range(8):                                    # rising bubbles
        rnd = random.Random(k)
        bx = rnd.uniform(x0 + 40, x1 - 40); ph = (t * rnd.uniform(0.6, 1.1) + rnd.random()) % 1
        by = y + 300 - ph * 300
        c.ell(bx, by, 10 + 6 * ph, 10 + 6 * ph, fill=None, ol=ACID_D, w=4)

def calendar(c, x, y, top, big, s=1.0, col=RED):
    """Wall calendar. Canvas text is 48 or 96 px wide per letter: top <= 8 letters, big <= 8 (<= 4 at 96)."""
    hw = 220 * s
    c.rect(x - hw, y - 160 * s, x + hw, y + 160 * s, fill=WHITE, w=8, r=12)
    c.rect(x - hw, y - 160 * s, x + hw, y - 76 * s, fill=col, w=8, r=12)
    if s > 0.6:
        c.text(top, x, y - 118 * s, 48, fill=WHITE, sw=0)
        bs = 96 if c.tw(big, 96) <= 2 * hw - 30 else 48
        c.text(big, x, y + 40 * s, bs, fill=INK, sw=0)
    for hx in (x - 120 * s, x + 120 * s): c.rect(hx - 8 * s, y - 182 * s, hx + 8 * s, y - 146 * s, fill=INK, w=0)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: bubble grows, POP, GULP (gum slides down), 7 YEARS?! calendar slams, Bolto panics
    c = sky(t); street(c)
    bx = 420
    t_pop = 0.22 * dur; t_gulp = 0.36 * dur; t_7 = 0.62 * dur
    mx, my = mouth_xy(bx, FLOOR, t)
    hp, sq, st = hop(t, t_7 + 0.1, air=0.4, h=140)
    if t < t_pop: arms = ((8, 0), (40, 60)); mouth = "o"
    elif t < t_gulp: arms = "shrug"; mouth = "o"
    elif t < t_7: arms = ((20, 150), (8, 0)); mouth = "o"
    else: arms = "up" if st == "air" else ("flail" if st == "before" else ((25, 135) if (t * 3) % 2 < 1 else (60, 80), (25, 135)))
    bolto_anim(c, bx, FLOOR - hp, t, squash=sq, arms=arms, talk=True if t > t_gulp else False, mouth=mouth if t < t_7 else "o",
               look=0, jump=1.0 if st == "air" else 0.0)
    if t < t_pop:                                            # the bubble grows in front of his face
        r = 20 + 95 * ease(t / t_pop)
        c.ell(mx + r * 0.85, my, r, r * 0.92, fill=PINK, w=6)
        c.ell(mx + r * 0.6, my - r * 0.4, r * 0.25, r * 0.16, fill=PINK_L, w=0)
    elif t < t_pop + 0.35:                                   # POP burst
        u = (t - t_pop) / 0.35
        for k in range(8):
            a = k / 8 * 2 * math.pi
            c.rect(mx + 90 + 160 * u * math.cos(a) - 12, my + 160 * u * math.sin(a) - 12,
                   mx + 90 + 160 * u * math.cos(a) + 12, my + 160 * u * math.sin(a) + 12, fill=PINK, w=4)
        c.text("POP!", mx + 160, my - 140, 60, fill=WHITE, sw=8)
    if t_pop + 0.3 < t < t_gulp + 0.8:                       # gum ball on his lips, then sliding down
        g = ease((t - t_gulp) / 0.6) if t > t_gulp else 0
        gum(c, mx, my + g * 120, 18, None, t)
        if t > t_gulp: bubble(c, 740, 820, back((t - t_gulp) / 0.25), "GULP!", 54, YEL, INK, tail=-1)
    if t > t_7:
        q = back((t - t_7) / 0.3)
        calendar(c, 790, 640, "STAYS", "7 YRS?!", 0.95 * q if q > 0.05 else 0.05)
        shock(c, bx, FLOOR - 330 - hp, t, t_7 + 0.1)
    title(c, t, "SWALLOWED GUM?", y=200)
    c.shake(t, t_pop, dur=0.2, amp=10)
    z = 1.0 + 0.3 * ease((t - t_gulp) / 0.2) * (1 - ease((t - t_gulp - 0.9) / 0.4)) if t > t_gulp else 1.0
    c.shake(t, t_gulp, dur=0.3, amp=10, zoom=z, fx=bx, fy=FLOOR - 200)
    c.shake(t, t_7, dur=0.35, amp=16)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # stomach: acid splashes the gum, it sizzles... and grins. NOPE!
    c = C(px.SKY); gut_wall(c, t)
    LEDGE = 1150
    c.rect(-10, LEDGE, 380, px.H + 10, fill=FOLD, w=6, r=30)              # pink fold to stand on
    c.rect(-10, LEDGE + 40, 360, LEDGE + 54, fill=GUT2, w=0)
    acid_pool(c, t, y=1200, x0=380)
    gx = 720; gy = 1150 + 8 * math.sin(t * 3)
    t_hit = 0.30 * dur; t_nope = 0.55 * dur
    # acid splashes arc onto the gum
    for k in range(3):
        u = (t - t_hit - k * 0.25) / 0.5
        if 0 < u < 1:
            sx = lerp(540, gx, u); sy = 1200 - 340 * 4 * u * (1 - u) * 0.8 - 100 * u
            c.ell(sx, sy, 22, 22, fill=ACID, w=5)
    sizz = t_hit + 0.4 < t < t_nope + 0.3
    face = "o" if sizz else ("wink" if t > t_nope else "happy")
    gum(c, gx + (6 * math.sin(t * 50) if sizz else 0), gy, 80, face, t)
    if sizz:
        for k in range(4):
            u = (t * 2 + k * 0.25) % 1
            c.ell(gx - 60 + k * 40, gy - 90 - u * 120, 12 + 10 * u, 12 + 10 * u, fill=(220, 240, 210), w=3)
        c.text("SSSS", gx, gy - 180, 36, fill=ACID, sw=6)
    if t > t_nope:
        bubble(c, gx + 60, 740, back((t - t_nope) / 0.25), "NOPE!", 50, WHITE, INK, tail=-1)
        pill(c, 540, 400, t - t_nope - 0.4, "CAN'T DIGEST IT", RED, WHITE, 30)
    arms = "talk" if t < t_hit else ("point" if t < t_nope else ("shrug" if (t % 1.6) < 1.0 else "hips"))
    bolto_anim(c, 200, LEDGE, t, arms=arms, talk=True, look=1, mouth="o" if t > t_nope else "smile")
    title(c, t, "IN YOUR STOMACH", y=200, col=PINK, fg=WHITE)
    z = 1.0 + 0.2 * ease((t - t_nope) / 0.25) * (1 - ease((t - t_nope - 0.9) / 0.4)) if t > t_nope else 1.0
    c.shake(t, t_nope, dur=0.3, amp=12, zoom=z, fx=gx - 100, fy=1000)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # sugar + flavour fly off the gum, it flattens into a board and Bolto surfs it down the gut
    t_flat = 0.42 * dur
    scroll = 0 if t < t_flat else (t - t_flat) * 420
    c = C(px.SKY); gut_wall(c, t, scroll)
    LIQ = 1210
    pts = [(x, LIQ + 12 * math.sin((x + scroll) / 90 + t * 5)) for x in range(-20, W + 60, 40)]
    c.poly(pts + [(W + 20, px.H + 10), (-20, px.H + 10)], fill=(214, 140, 90), w=6)     # gut juice river
    for k in range(6):
        x = (k * 210 - scroll) % 1260 - 80
        c.line([(x, LIQ + 80), (x + 70, LIQ + 80)], fill=(240, 180, 130), w=8)
    gx = 540
    if t < t_flat:
        gum(c, gx, LIQ - 70 + 6 * math.sin(t * 3), 80, "happy", t)
        for k, (lab, col) in enumerate((("SUGAR", WHITE), ("FLAVOR", YEL))):    # bits fly off and vanish
            u = (t - 0.12 * dur - k * 0.5) / 1.1
            if 0 < u < 1:
                sx = gx + (-1 if k == 0 else 1) * 380 * u; sy = LIQ - 120 - 500 * u + 260 * u * u
                c.rect(sx - 26, sy - 26, sx + 26, sy + 26, fill=col, w=5)
                c.text(lab, sx, sy - 60, 26, fill=col, sw=6)
        if t > 0.30 * dur: pill(c, 540, 860, t - 0.30 * dur, "GONE!", GRN, WHITE, 34)
        bolto_anim(c, 180, LIQ - 40, t, arms="point", talk=True, look=1, mouth="smile")
        c.rect(60, LIQ - 40, 300, LIQ + 30, fill=FOLD, w=6, r=16)                # little fold he stands on
    else:
        u = t - t_flat
        board_y = LIQ - 30 + 14 * math.sin(t * 5)
        c.rect(gx - 220, board_y - 20, gx + 220, board_y + 20, fill=PINK, w=6, r=20)   # the gum, flattened
        c.rect(gx - 170, board_y - 14, gx + 60, board_y - 6, fill=PINK_L, w=0)
        hp, sq, st = hop(t, t_flat + 0.05, air=0.4, h=160)
        if st in ("before", "crouch", "air"):
            a = ease((t - t_flat) / 0.6)
            bolto_anim(c, lerp(180, gx, a), lerp(LIQ - 40, board_y - 20, a) - hp, t, squash=sq, arms="up",
                       jump=1.0 if st == "air" else 0.0, talk=True, look=1)
        else:
            lean = "pump" if (t % 1.2) < 0.6 else ((100, 20), (100, 20))
            bolto_anim(c, gx, board_y - 20, t, squash=sq, arms=lean, talk=True, look=1, mouth="grin")
            for k in range(3):                                     # spray behind the board
                v = (t * 3 + k / 3) % 1
                c.ell(gx - 240 - 120 * v, board_y - 10 - 60 * v + 80 * v * v, 12, 12, fill=(240, 180, 130), w=3)
        if u > 0.6: stamp(c, u - 0.6, "SURF'S UP!", y=520, col=YEL, fg=INK, sz=56)
    title(c, t, "RUBBER RIDE", y=200, col=PINK, fg=WHITE)
    c.shake(t, t_flat + 0.05 + 0.14 + 0.4, dur=0.25, amp=12)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # guess: big calendar with question marks, 3-2-1 countdown, Bolto bites his nails
    c = sky(t, kind="golden"); street(c)
    t3, t2, t1 = 0.52 * dur, 0.66 * dur, 0.80 * dur
    flick = int(t * 6) % 3
    calendar(c, 790, 640, "STAYS", ["???", "? ??", "?? ?"][flick], 0.95, col=BLUE)
    if t > t3:
        n = "3" if t < t2 else ("2" if t < t1 else "1")
        tk = t3 if n == "3" else (t2 if n == "2" else t1)
        q = max(0.1, back((t - tk) / 0.2))
        c.rect(280 - 110 * q, 560 - 100 * q, 280 + 110 * q, 560 + 100 * q, fill=RED, w=8, r=45 * q)
        if q > 0.7: c.text(n, 280, 566, 100, fill=WHITE, sw=0)
    nail = (t * 4) % 1 < 0.5
    arms = "talk" if t < 0.3 * dur else (((25, 135), (25, 150 if nail else 120)))
    bolto_anim(c, 330, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t3 else "smile")
    if t > 0.3 * dur:                                           # sweat drops
        for k in range(2):
            u = (t * 1.5 + k * 0.5) % 1
            c.ell(250 - 30 * u, FLOOR - 300 + 120 * u, 9, 14, fill=(150, 210, 255), w=3)
    title(c, t, "GUESS FIRST!", y=200)
    for tk in (t3, t2, t1): c.shake(t, tk, dur=0.15, amp=8)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # DAYS! the gum waves bye and hops out through the EXIT door; WITHIN A WEEK pill
    c = C(px.SKY); gut_wall(c, t)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=GUT3, w=6)
    c.rect(-10, FLOOR, W + 10, FLOOR + 16, fill=FOLD, w=0)
    dx = 860
    t_open = 0.40 * dur; t_out = 0.80 * dur
    doorway(c, dx, FLOOR, w=170, h=380, trim=(250, 220, 230), dark=(30, 20, 30))
    if t > t_open:                                              # light behind the open door
        c.rect(dx - 85, FLOOR - 380, dx + 85, FLOOR, fill=(255, 240, 200), w=0)
    door(c, dx, FLOOR, w=170, h=380, open_=ease((t - t_open) / 0.4), hinge="right", col=(120, 160, 200))
    c.rect(dx - 120, FLOOR - 476, dx + 120, FLOOR - 414, fill=GRN, w=5, r=6)
    c.text("EXIT", dx, FLOOR - 444, 30, fill=WHITE, sw=0)
    # the gum hops toward the door, waves, and goes through
    a = ease(min(1, max(0, (t - 0.25 * dur) / (t_out - 0.25 * dur))))
    gx = lerp(520, dx, a)
    hopy = abs(math.sin(t * 7)) * 50 if 0 < a < 1 else 0
    if t < t_out + 0.3:
        gum(c, gx, FLOOR - 50 - hopy, 50, "happy", t, sq=0.85 if hopy < 8 else 1.0)
        if t > t_open:                                          # little waving arm
            wv = math.sin(t * 10) * 20
            c.line([(gx - 40, FLOOR - 70 - hopy), (gx - 80, FLOOR - 120 - hopy + wv)], fill=PINK_D, w=10)
            bubble(c, gx - 20, FLOOR - 200 - hopy, back((t - t_open) / 0.25), "BYE!", 34, WHITE, INK, tail=1)
    if t >= t_out + 0.3:
        doorway(c, dx, FLOOR, w=170, h=380, trim=(250, 220, 230), dark=(30, 20, 30), inside=False)
    stamp(c, t, "DAYS!", y=420, col=YEL, fg=INK, sz=80)
    if t > 0.25 * dur: pill(c, 540, 580, t - 0.25 * dur, "WITHIN A WEEK", GRN, WHITE, 36)
    if t > 0.6 * dur: pill(c, 540, 690, t - 0.6 * dur, "IN ONE PIECE", PINK, WHITE, 30)
    hp, sq, st = hop(t, 0.05, air=0.4, h=150)
    arms = "up" if st == "air" else ("pump" if t < t_open else "wave")
    bolto_anim(c, 230, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1, mouth="grin")
    c.shake(t, 0.0, dur=0.3, amp=16, zoom=1.0 + 0.15 * (1 - ease(t / 0.8)), fx=540, fy=700)
    c.shake(t, 0.05 + 0.14 + 0.4, dur=0.2, amp=10)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # clinic: doctor drives a tiny camera, the screen scans the gut, OLD GUM FOUND: 0, MYTH stamp
    c = sky(t, kind="day")
    c.rect(-10, -10, W + 10, 760, fill=(206, 226, 222), w=0)                     # clinic wall (window shows the sky)
    c.rect(-10, 760, W + 10, FLOOR, fill=(206, 226, 222), w=0)
    c.rect(-10, -10, 60, FLOOR, fill=(206, 226, 222), w=0); c.rect(380, -10, W + 10, 760, fill=(206, 226, 222), w=0)
    c.rect(60, 330, 380, 620, fill=None, ol=(240, 244, 246), w=14)               # window frame
    c.rect(60, 620, 380, 760, fill=(206, 226, 222), w=0)
    c.rect(-10, 900, W + 10, 916, fill=(150, 196, 190), w=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(170, 182, 196), w=6)
    for k in range(7): c.line([(k * 170, FLOOR), (k * 170 - 80, px.H)], fill=(150, 162, 178), w=5)
    # monitor on a stand
    MX = 720
    c.rect(MX - 14, 860, MX + 14, FLOOR - 30, fill=(90, 96, 110), w=5)
    c.rect(MX - 90, FLOOR - 30, MX + 90, FLOOR, fill=(90, 96, 110), w=5, r=6)
    c.rect(MX - 230, 470, MX + 230, 870, fill=(40, 44, 56), w=8, r=14)
    c.rect(MX - 205, 495, MX + 205, 845, fill=(120, 40, 60), w=0)
    for r in range(4):                                                            # tunnel rings rushing past
        k = (t * 0.8 + r / 4) % 1
        rw, rh = 30 + 170 * k, 22 + 150 * k
        c.ell(MX, 670, min(rw, 200), min(rh, 170), fill=None, ol=(200, 90, 110), w=6)
    c.ell(MX, 670, 26, 20, fill=(60, 16, 30), w=0)
    t_found = 0.45 * dur; t_myth = 0.10 * dur
    c.text("OLD GUM", MX, 530, 48, fill=WHITE, sw=4)
    c.text("FOUND:", MX, 590, 48, fill=WHITE, sw=4)
    if t > t_found: c.text("0", MX, 740, 96, fill=YEL, sw=8)
    # tiny capsule camera in the doctor's hand
    dx_ = 520
    ang = ((20, 120), (8, 0)) if (t % 2) < 1 else ((20, 100), (8, 0))
    person(c, dx_, FLOOR, t, s=1.2, shirt=(245, 248, 250), pants=(80, 140, 150), hair=(60, 40, 30), glasses=True,
           arms=ang, flip=False, mouth="line" if t < t_found else "o")
    c.ell(dx_ - 66, FLOOR - 230, 22, 12, fill=(230, 232, 240), w=4); c.ell(dx_ - 82, FLOOR - 230, 6, 6, fill=BLUE, w=0)
    pill(c, 430, FLOOR - 410, t - 0.3 * dur, "TINY CAM", WHITE, INK, 30)
    stamp(c, t - t_myth, "7 YEARS = MYTH!", y=360, col=RED, fg=WHITE, sz=50)
    hp, sq, st = hop(t, t_found + 0.2, air=0.4, h=120)
    arms = "point" if st == "before" else ("up" if st == "air" else ("hips" if (t % 1.4) < 0.7 else "pump"))
    bolto_anim(c, 215, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="grin" if t > t_found else "smile")
    c.shake(t, t_myth, dur=0.3, amp=14)
    z = 1.0 + 0.2 * ease((t - t_found) / 0.25) * (1 - ease((t - t_found - 0.9) / 0.4)) if t > t_found else 1.0
    c.shake(t, t_found, dur=0.2, amp=8, zoom=z, fx=560, fy=800)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # warning: a giant ball of swallowed gum jams the gut tube; food piles up; Bolto can't push it
    c = C(px.SKY); gut_wall(c, t)
    T0, T1 = 760, 1250                                     # gut tube walls
    c.rect(-10, T0 - 60, W + 10, T0, fill=FOLD, w=6)
    c.rect(-10, T0, W + 10, T1, fill=GUT3, w=0)
    c.rect(-10, T1, W + 10, T1 + 60, fill=FOLD, w=6)
    c.rect(-10, T1 + 60, W + 10, px.H + 10, fill=GUT, w=0)
    t_ball = 0.22 * dur; t_push = 0.50 * dur
    # gum pieces fall in and stack into one giant ball
    bx_, by_ = 760, (T0 + T1) / 2
    n = int(min(1, max(0, (t - 0.05) / (t_ball - 0.05))) * 9)
    rnd = random.Random(4)
    big = ease((t - t_ball) / 0.4)
    if big < 1:
        for k in range(9):
            ox, oy = rnd.uniform(-150, 150), rnd.uniform(-150, 150)
            if k < n: gum(c, bx_ + ox * (1 - big), by_ + oy * (1 - big), 50, None, t)
    if big > 0:
        push = 6 * math.sin(t * 20) if t > t_push else 0
        gum(c, bx_ + push * 0.3, by_ + 4, 236 * big, "smug" if big > 0.9 else None, t)
    # food bits pile up on the right behind the jam
    for k in range(int(min(6, max(0, (t - t_push) * 3)))):
        fx = 1040 - (k % 3) * 60; fy = T1 - 40 - (k // 3) * 70
        c.rect(fx - 26, fy - 26, fx + 26, fy + 26, fill=[(240, 190, 90), (120, 200, 90), (220, 120, 70)][k % 3], w=5, r=8)
    # Bolto pushing against the ball from the left
    bxp = 410 + (8 * math.sin(t * 20) if t > t_push else 0)
    if t < t_push: arms = "talk" if t < t_ball else "point"
    else: arms = ((80, 10), (80, 10))
    bolto_anim(c, bxp, T1, t, arms=arms, talk=True, look=1, mouth="o" if t > t_push else "smile",
               walk=(t * 1.5) if t > t_push else None)
    if t > t_push:
        for k in range(2):
            u = (t * 1.5 + k * 0.5) % 1
            c.ell(bxp - 90 - 30 * u, T1 - 300 + 110 * u, 9, 14, fill=(150, 210, 255), w=3)
        stamp(c, t - t_push - 0.6, "STUCK!", y=1080 - 420, col=RED, fg=WHITE, sz=46)
    pill(c, 540, 380, t - 0.35 * dur, "1998: 3 KIDS", WHITE, INK, 40)
    title(c, t, "DON'T OVERDO IT", y=200, col=RED, fg=WHITE)
    c.shake(t, t_ball, dur=0.35, amp=16)
    c.shake(t, t_push + 0.6, dur=0.25, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # question: Bolto blows a huge bubble in the sunset street; YES / NO card
    c = sky(t); street(c)
    bx = 300
    mx, my = mouth_xy(bx, FLOOR, t)
    cyc = (t % 2.4) / 2.4
    arms = ((8, 0), (40, 60)) if cyc < 0.7 else "shrug"
    bolto_anim(c, bx, FLOOR, t, arms=arms, talk=True, look=1, mouth="smile")
    if 0.35 < cyc < 0.85 and t > 0.8:
        r = 18 + 110 * ease((cyc - 0.35) / 0.5)
        c.ell(mx + r * 0.75, my, r, r * 0.92, fill=PINK, w=6)
        c.ell(mx + r * 0.5, my - r * 0.4, r * 0.25, r * 0.16, fill=PINK_L, w=0)
    elif 0.85 <= cyc < 0.95 and t > 0.8:
        c.text("POP!", mx + 130, my - 120, 44, fill=WHITE, sw=6)
    comment_ask(c, t - 0.3, "YES", "NO", "BELIEVED IT?", y=560)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def s9(t, dur):  # outro: BOLTO logo, big Bolto hops, two gum blobs orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    gs = [(540 + 380 * math.sin(ang + k * math.pi), 820 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi)) for k in range(2)]
    for x, y, d in gs:
        if d < 0: gum(c, x, y, 50, "wink", t)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d in gs:
        if d >= 0: gum(c, x, y, 50, "happy", t)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[8], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]

def sfx(put, S, durs, L):
    d = durs
    # s1: bubble stretch squeak, POP, gulp (low falling tone), calendar slam + panic jump
    t_pop = 0.22 * d[0]; t_g = 0.36 * d[0]; t_7 = 0.62 * d[0]
    put(L.rise(t_pop) * 0.4, S[0] + 0.05, 0.5); put(L.squeak(), S[0] + t_pop * 0.6, 0.5)
    put(L.pop(), S[0] + t_pop, 1.0); put(L.crack(), S[0] + t_pop, 0.4)
    put(L.tone(500, 120, 0.35, 0.2) * 0.6, S[0] + t_g, 0.9); put(L.bubble(), S[0] + t_g + 0.1, 0.6)
    put(L.thump(), S[0] + t_7, 1.0); put(L.boom(), S[0] + t_7, 0.6)
    put(L.jump(), S[0] + t_7 + 0.1, 0.6); put(L.thump(), S[0] + t_7 + 0.64, 0.7)
    put(L.ding(1760), S[0] + t_7 + 0.15, 0.4); put(L.ding(1980), S[0] + t_7 + 0.28, 0.35)
    # s2: stomach gurgles, acid splashes + sizzle, NOPE boing
    for k in range(int(d[1] / 0.5)): put(L.bubble(), S[1] + 0.1 + k * 0.5, 0.35)
    put(L.rumble(0.8) * 0.5, S[1] + 0.2, 0.5)
    t_h = 0.30 * d[1]; t_n = 0.55 * d[1]
    for k in range(3): put(L.splash(), S[1] + t_h + k * 0.25 + 0.45, 0.5)
    put(L.gush(t_n - t_h) * 0.3, S[1] + t_h + 0.4, 0.4)
    put(L.tone(200, 700, 0.25, 0.12) * 0.6, S[1] + t_n, 0.8); put(L.pop(), S[1] + t_n, 0.6)
    put(L.pop(), S[1] + t_n + 0.4, 0.6)
    # s3: sugar/flavour zips away, GONE ding, jump on the board, surf swoosh + splashes
    t_f = 0.42 * d[2]
    put(L.whoosh(0.3), S[2] + 0.12 * d[2], 0.5); put(L.whoosh(0.3), S[2] + 0.12 * d[2] + 0.5, 0.5)
    put(L.coin(), S[2] + 0.30 * d[2], 0.5)
    put(L.jump(), S[2] + t_f + 0.1, 0.7); put(L.splash(), S[2] + t_f + 0.6, 0.8)
    put(L.gush(d[2] - t_f - 0.6) * 0.35, S[2] + t_f + 0.6, 0.5)
    put(L.powerup(), S[2] + t_f + 0.6, 0.5)
    # s4: nervous ticks, countdown beeps
    for k in range(int(d[3] * 0.52 / 0.25)): put(L.sq(1500, 0.03, 0.1), S[3] + 0.3 + k * 0.25, 0.3)
    for f in (0.52, 0.66, 0.80): put(L.sq(660, 0.12, 0.25, 0.08), S[3] + f * d[3], 0.7)
    # s5: reveal fanfare, boing hops of the gum, door creak, bye
    put(L.boom(), S[4], 0.6); put(L.seq([659, 784, 988, 1319, 1568], 0.07, 0.18), S[4] + 0.05, 0.6)
    put(L.jump(), S[4] + 0.1, 0.5); put(L.thump(), S[4] + 0.6, 0.6)
    a0, a1 = 0.25 * d[4], 0.80 * d[4]
    k = 0
    while a0 + k * 0.45 < a1: put(L.tone(300, 600, 0.1, 0.05) * 0.4, S[4] + a0 + k * 0.45, 0.6); k += 1
    put(L.squeak(), S[4] + 0.40 * d[4], 0.9); put(L.squeak(), S[4] + 0.40 * d[4] + 0.15, 0.7)
    put(L.chime(), S[4] + 0.40 * d[4] + 0.2, 0.5); put(L.whoosh(0.3), S[4] + a1, 0.6)
    put(L.pop(), S[4] + 0.6 * d[4], 0.5)
    # s6: MYTH stamp slam, scanner beeps, zero ding, jump
    put(L.thump(), S[5] + 0.10 * d[5], 1.0); put(L.crack(), S[5] + 0.10 * d[5], 0.5)
    for k in range(int(d[5] / 0.4)): put(L.sq(1200, 0.04, 0.12), S[5] + 0.2 + k * 0.4, 0.35)
    put(L.ding(880), S[5] + 0.45 * d[5], 0.6); put(L.ding(660), S[5] + 0.45 * d[5] + 0.15, 0.5)
    put(L.jump(), S[5] + 0.45 * d[5] + 0.3, 0.6); put(L.thump(), S[5] + 0.45 * d[5] + 0.74, 0.6)
    # s7: gum pieces plop in, the big ball forms with a boom, straining grunts, food thuds, STUCK slam
    t_b = 0.22 * d[6]; t_p = 0.50 * d[6]
    for k in range(9): put(L.pop(), S[6] + 0.05 + k * (t_b - 0.05) / 9, 0.4)
    put(L.boom(), S[6] + t_b, 0.8); put(L.thump(), S[6] + t_b, 0.8)
    put(L.pop(), S[6] + 0.35 * d[6], 0.6)
    put(L.sq(110, 0.6, 0.25, 0.3), S[6] + t_p, 0.5); put(L.sq(100, 0.6, 0.25, 0.3), S[6] + t_p + 1.0, 0.5)
    for k in range(6): put(L.thump() * 0.5, S[6] + t_p + k / 3, 0.5)
    put(L.thump(), S[6] + t_p + 0.6, 0.9); put(L.crack(), S[6] + t_p + 0.6, 0.4)
    # s8: card pop, bubble inflate/pop loops
    put(L.pop(), S[7] + 0.3, 0.9); put(L.chime(), S[7] + 0.4, 0.5)
    k = 0
    while k * 2.4 + 2.2 < d[7]:
        if k * 2.4 + 0.84 > 0.8: put(L.rise(1.1) * 0.25, S[7] + k * 2.4 + 0.84, 0.4)
        put(L.pop(), S[7] + k * 2.4 + 2.04, 0.8); k += 1
    # s9: outro landing
    put(L.jump(), S[8] + 0.55, 0.6); put(L.thump(), S[8] + 1.09, 0.6)
