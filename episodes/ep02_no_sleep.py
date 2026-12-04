"""Episode 02: WHAT IF you didn't sleep for a week? (challenge -> microsleeps -> grumpy -> hallucinations -> true story -> crash -> outro)
Facts: Randy Gardner, 17, stayed awake 11 days (264.4 h) in Dec 1963 - Jan 1964; hallucinated on day 4 that he was a pro football player
(IFLScience / Wikipedia); afterwards slept 14 h 46 min (Wikipedia). Microsleeps = lapses of a few seconds, can happen with eyes open.
Guinness stopped monitoring the record in 1997 because of the dangers (guinnessworldrecords.com, 2023).
"""
import math, random
from px import C, W, S, INK, SKY, ground, cloud, sun, stars, ease, back, lerp, caption
from scenes_lib import bolto, title, sky, outro, big_x

OUT = "bolto_02_no_sleep"
VOICE = [
 "Bolto will stay awake for a whole week. Easy, right?",
 "Day two. His brain takes secret naps called microsleeps. A few seconds... with his eyes open!",
 "Day three. Grumpy. Forgetful. He tries to brush his teeth with a sock.",
 "Day four. The lamp starts talking to him. Yep... hallucinations.",
 "Sounds fake? In nineteen sixty four, a teen named Randy stayed awake eleven days. On day four, he thought he was a football star!",
 "When he finally crashed, he slept almost fifteen hours. Guinness stopped tracking this record. Too dangerous.",
 "Bolto quits on day five. Goodnight! Follow for more.",
]
CAP = [
 "Bolto will stay awake for a whole week. Easy, right?",
 "Day 2. His brain takes secret naps called microsleeps. A few seconds... with his eyes open!",
 "Day 3. Grumpy. Forgetful. He tries to brush his teeth with a sock.",
 "Day 4. The lamp starts talking to him. Yep... hallucinations.",
 "Sounds fake? In 1964, a teen named Randy stayed awake 11 days. On day 4, he thought he was a football star!",
 "When he finally crashed, he slept almost 15 hours. Guinness stopped tracking this record. Too dangerous.",
 "Bolto quits on day 5. Goodnight! Follow for more.",
]
KEY = {"week.", "easy,", "secret", "naps", "microsleeps.", "open!", "grumpy.", "forgetful.", "sock.", "lamp", "hallucinations.",
       "fake?", "1964,", "11", "days.", "football", "star!", "15", "hours.", "dangerous.", "quits", "goodnight!", "more."}
STILLS = [1.6, 1.3, 3.0, 2.6, 6.5, 4.5, 1.2]

YEL = (255, 214, 64); RED = (230, 60, 60); PURP = (90, 60, 120); WOOD = (150, 95, 60); WOODD = (110, 66, 44)
BLANK = (120, 160, 230); BLANKD = (80, 115, 190)

def eyebags(c, cx, feet, scale=1, col=PURP):
    """Tired purple bags under Bolto's glasses."""
    u = 6 * scale; top = feet - 46 * u
    for x0 in (9, 20):
        c.rect(cx - 16 * u + x0 * u, top + 15 * u, cx - 16 * u + (x0 + 3) * u, top + 16 * u, fill=col, w=0)

def day_tag(c, t, n, col=YEL):
    """Calendar page with DAY n, top left."""
    p = back(t / 0.35)
    if p <= 0: return
    x, y, w_, h_ = 70, 120, 260 * p, 230 * p
    c.rect(x, y, x + w_, y + h_, fill=(250, 245, 235), w=7, r=10)
    c.rect(x, y, x + w_, y + 70 * p, fill=RED, w=7, r=10)
    for k in (0.3, 0.7): c.rect(x + w_ * k - 8, y - 20 * p, x + w_ * k + 8, y + 22 * p, fill=(120, 120, 130), w=4)
    if p > 0.7:
        c.text("DAY", x + 130, y + 37, 36, sw=0)
        c.text(str(n), x + 130, y + 155, 100, fill=INK, sw=0)

def zzz(c, t, x, y, col=(255, 255, 255)):
    for k in range(3):
        a = (t * 0.8 + k / 3) % 1
        c.text("Z", x + 60 * a + k * 10, y - 160 * a, 40 + 40 * a, fill=col, sw=7)

def bed(c, x, y, lump=False, t=0):
    """Pixel bed, x = left, y = floor."""
    c.rect(x, y - 260, x + 40, y, fill=WOOD, w=6)
    c.rect(x + 520, y - 170, x + 560, y, fill=WOOD, w=6)
    c.rect(x + 30, y - 150, x + 530, y - 70, fill=WOODD, w=6)
    c.rect(x + 40, y - 200, x + 520, y - 140, fill=(245, 245, 250), w=6, r=8)
    c.rect(x + 50, y - 230, x + 190, y - 170, fill=(255, 255, 255), w=6, r=20)
    if lump:
        br = 10 * math.sin(t * 2.5)
        c.ell(x + 330, y - 205 - br * 0.5, 190, 60 + br, fill=BLANK, w=6)
        c.ell(x + 140, y - 215, 55, 50, fill=(92, 62, 50), w=6)
    else:
        c.rect(x + 200, y - 205, x + 520, y - 140, fill=BLANK, w=6, r=8)

# ---------------- scenes ----------------
def s1(t, dur):  # the challenge: kicks the bed away, giant clock spinning
    c = sky(t)
    ground(c, 1250)
    bx = lerp(-40, -900, ease((t - 1.6) / 0.6))
    if bx > -700:
        bed(c, bx, 1250)
    # big clock spinning faster and faster
    cx, cy, r = 760, 620, 170
    c.ell(cx, cy, r, r, fill=(250, 245, 235), w=10)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        c.rect(cx + (r - 30) * math.sin(a) - 7, cy - (r - 30) * math.cos(a) - 7, cx + (r - 30) * math.sin(a) + 7, cy - (r - 30) * math.cos(a) + 7, fill=INK, w=0)
    ang = t * t * 6
    c.line([(cx, cy), (cx + 70 * math.sin(ang / 12), cy - 70 * math.cos(ang / 12))], fill=INK, w=14)
    c.line([(cx, cy), (cx + 120 * math.sin(ang), cy - 120 * math.cos(ang))], fill=RED, w=8)
    c.ell(cx, cy, 14, 14, fill=INK, w=0)
    kick = 1.4 < t < 1.9
    bolto(c, 560 + (-30 if kick else 0), 1250 + (-30 if kick else 0), 1, flip=True, mouth="grin", wink=t > 2.6)
    if kick:
        c.text("KICK!", 330, 900, 60, fill=YEL, sw=8)
    title(c, t - 0.1, "7 DAYS AWAKE", y=220)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # microsleeps: eyes snap shut for a moment, brain bulb flickers
    c = sky(t, clouds=False)
    ground(c, 1250)
    # desk
    nap = (t % 1.6) > 1.1 and t > 1.0
    bob = 24 if nap else 0
    bolto(c, 540, 1200 + bob, 1, mouth="o" if nap else "smile", blink=nap)
    eyebags(c, 540, 1200 + bob, 1)
    c.rect(150, 1060, 930, 1110, fill=WOOD, w=7)
    c.rect(190, 1110, 230, 1250, fill=WOODD, w=6); c.rect(850, 1110, 890, 1250, fill=WOODD, w=6)
    # mug + book
    c.rect(720, 960, 810, 1060, fill=(240, 90, 90), w=6, r=6); c.arc(820, 1010, 30, 30, 270, 90, w=10)
    for k in range(3):
        c.line([(745 + k * 22, 940 - 15 * math.sin(t * 4 + k)), (750 + k * 22, 900 - 15 * math.sin(t * 4 + k + 1))], fill=(255, 255, 255), w=6)
    c.rect(260, 1020, 480, 1060, fill=(80, 140, 200), w=6)
    # brain with flickering bulb
    bx, by = 800, 520
    c.ell(bx, by, 150, 115, fill=(245, 150, 170), w=8)
    for dx, dy in ((-70, -30), (-10, 10), (50, -40), (-40, 50), (60, 40)):
        c.arc(bx + dx, by + dy, 40, 28, 200, 340, fill=(200, 90, 120), w=6)
    c.line([(bx, by - 5), (bx, by + 110)], fill=(200, 90, 120), w=6)
    c.text("OFF" if nap else "ON", bx, by + 175, 54, fill=RED if nap else (90, 220, 110), sw=8)
    if nap:
        c.rect(-10, 1290, W + 10, 1390, fill=INK, w=0)
        c.text("MICROSLEEP", 540, 1340, 64, fill=YEL, sw=0)
        zzz(c, t, 330, 900)
    day_tag(c, t, 2)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # grumpy: rain cloud over head, brushing teeth with a sock
    c = sky(t, clouds=False)
    ground(c, 1250)
    # mirror + sink
    c.rect(620, 480, 960, 900, fill=(190, 225, 240), w=8, r=20)
    c.line([(680, 560), (760, 520)], fill=(255, 255, 255), w=8); c.line([(680, 620), (820, 540)], fill=(255, 255, 255), w=6)
    c.rect(600, 1000, 980, 1060, fill=(240, 240, 245), w=7, r=10)
    c.rect(760, 1060, 820, 1250, fill=(200, 200, 210), w=6)
    bolto(c, 420, 1250, 1, mouth="o", look=1)
    eyebags(c, 420, 1250, 1)
    # sock as toothbrush, scrubbing
    sx = 470 + 18 * math.sin(t * 18) if t > 1.2 else 520
    c.poly([(sx - 20, 1060), (sx + 110, 1060), (sx + 110, 1150), (sx + 60, 1150), (sx + 60, 1105), (sx - 20, 1105)], fill=(240, 240, 250), w=6)
    c.rect(sx + 80, 1066, sx + 104, 1102, fill=RED, w=0)
    c.text("SOCK", sx + 60, 1200, 36, fill=YEL, sw=6)
    if t > 1.4:
        rnd = random.Random(int(t * 6))
        for k in range(6):
            c.ell(sx + rnd.uniform(-40, 30), 1060 + rnd.uniform(-30, 20), rnd.uniform(8, 16), rnd.uniform(8, 16), fill=(255, 255, 255), ol=(170, 190, 230), w=3)
    # grumpy rain cloud
    cl = ease((t - 0.3) / 0.5)
    if cl > 0:
        cx = 330
        for dx, dy, r in ((0, 0, 70), (70, -30, 60), (130, 0, 65)):
            c.ell(cx + dx, 830 + dy, r * cl, r * 0.8 * cl, fill=(110, 110, 135), w=6)
        rnd = random.Random(5)
        for k in range(10):
            x = cx - 40 + rnd.uniform(0, 220); y = 900 + ((t * 600 + rnd.uniform(0, 300)) % 200)
            c.line([(x, y), (x - 6, y + 30)], fill=(120, 170, 255), w=6)
    if t > 2.0:
        c.text("??", 560, 900, 64, fill=YEL, sw=8)
    day_tag(c, t, 3)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # talking lamp, swirls
    c = sky(t, clouds=False)
    rnd = random.Random(2)
    for k in range(7):  # floating swirls
        x = rnd.uniform(80, 1000); y = rnd.uniform(500, 1100) + 30 * math.sin(t * 2 + k)
        col = [(255, 120, 200), (120, 230, 255), (180, 255, 120)][k % 3]
        a = t * 200 + k * 50
        c.arc(x, y, 30, 30, a, a + 270, fill=col, w=8)
    ground(c, 1250)
    # lamp with face
    lx = 760; sway = 8 * math.sin(t * 5)
    c.rect(lx - 70, 1220, lx + 70, 1250, fill=(90, 90, 100), w=6)
    c.rect(lx - 10, 900, lx + 10, 1220, fill=(90, 90, 100), w=4)
    c.poly([(lx - 70 + sway, 760), (lx + 70 + sway, 760), (lx + 120 + sway, 900), (lx - 120 + sway, 900)], fill=YEL, w=7)
    c.rect(lx - 40 + sway, 800, lx - 22 + sway, 830, fill=INK, w=0); c.rect(lx + 22 + sway, 800, lx + 40 + sway, 830, fill=INK, w=0)
    talk = int(t * 8) % 2 and t > 0.6
    c.ell(lx + sway, 865, 26, 18 if talk else 6, fill=(120, 36, 50), w=5)
    # lamp arm waving
    wv = math.sin(t * 9) * 40
    c.line([(lx - 10, 1000), (lx - 110, 960 + wv), (lx - 140, 900 + wv)], fill=(90, 90, 100), w=10)
    if t > 0.6:
        p = back((t - 0.6) / 0.3)
        c.rect(560, 520, 560 + 440 * p, 650, fill=(255, 255, 255), w=7, r=26)
        c.poly([(700, 648), (760, 648), (740, 720)], fill=(255, 255, 255), w=0)
        c.line([(700, 650), (740, 720), (760, 650)], w=7)
        if p > 0.8: c.text("HI BOLTO!", 780, 585, 44, fill=INK, sw=0)
    bolto(c, 340, 1250, 1, mouth="o" if t < 2.0 else "grin", look=1)
    eyebags(c, 340, 1250, 1)
    if t > 2.0:
        c.text("HI LAMP!", 340, 900, 46, fill=YEL, sw=8)
    day_tag(c, t, 4)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # true story: calendar flips to 11, football + helmet
    c = sky(t, sunx=200, suny=1180)
    ground(c, 1250)
    title(c, t, "TRUE STORY", y=210, col=(70, 200, 90), fg=(255, 255, 255))
    if t > 0.3:
        p = back((t - 0.3) / 0.3)
        c.text("1964", 540, 400, 110 * p, fill=YEL, sw=12)
    # big flipping calendar
    n = 1 + int(10 * ease((t - 2.2) / 3.0))
    flip = (t * 3) % 1 if 2.2 < t < 5.2 else 0
    x0, y0 = 300, 520
    c.rect(x0, y0, x0 + 480, y0 + 460, fill=(250, 245, 235), w=8, r=14)
    c.rect(x0, y0, x0 + 480, y0 + 120, fill=RED, w=8, r=14)
    c.text("DAY", x0 + 240, y0 + 62, 56, sw=0)
    c.text(str(n), x0 + 240, y0 + 300, 190, fill=RED if n == 11 else INK, sw=0)
    if flip:
        c.poly([(x0, y0 + 120), (x0 + 480, y0 + 120), (x0 + 480, y0 + 120 + 340 * (1 - flip)), (x0, y0 + 120 + 340 * (1 - flip))], fill=(235, 230, 220), w=6)
    for k in (0.25, 0.75): c.rect(x0 + 480 * k - 10, y0 - 30, x0 + 480 * k + 10, y0 + 30, fill=(120, 120, 130), w=5)
    bolto(c, 930, 1250, 1, flip=True, mouth="o" if t < 5.6 else "grin", look=-1)
    # day 4: a football flies in with a helmet
    if t > 5.6:
        p = back((t - 5.6) / 0.4)
        fx = lerp(1200, 700, p); fy = 1120 - 40 * abs(math.sin(t * 4))
        c.ell(fx, fy, 85, 52, fill=(150, 80, 40), w=7)
        c.line([(fx - 40, fy), (fx + 40, fy)], fill=(255, 255, 255), w=6)
        for k in range(-2, 3): c.line([(fx + k * 14, fy - 12), (fx + k * 14, fy + 12)], fill=(255, 255, 255), w=4)
        hx = lerp(-200, 190, p)
        c.ell(hx, 1110, 105, 95, fill=(60, 110, 220), w=7)
        c.rect(hx - 10, 1110, hx + 115, 1135, fill=(220, 220, 230), w=5)
        c.rect(hx + 60, 1080, hx + 80, 1180, fill=(220, 220, 230), w=5)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # crash: sleeps 14h46 (counter), trophy crossed out
    c = C(SKY); stars(c, t); sun(c, 880, 1220, 120)
    c.ell(220, 300, 70, 70, fill=(255, 245, 210), w=0); c.ell(250, 285, 60, 60, fill=(120, 70, 140), w=0)  # moon
    ground(c, 1250)
    fall = ease(t / 0.4)
    bed(c, 260, 1250, lump=True, t=t)
    if fall < 1: c.text("THUD!", 540, 820, 70, fill=YEL, sw=9)
    zzz(c, t, 520, 900)
    hrs = min(14, int(t / 2.6 * 14)); mins = 46 if t > 2.6 else int((t / 2.6 * 14 % 1) * 60)
    c.rect(300, 450, 780, 600, fill=INK, w=8, r=16)
    c.text(f"{hrs:02d}H {mins:02d}M", 540, 527, 64, fill=(120, 255, 140), sw=0)
    if t > 3.4:
        tx, ty = 880, 760
        c.rect(tx - 70, ty - 60, tx + 70, ty + 50, fill=YEL, w=7, r=10)
        c.arc(tx - 70, ty - 20, 35, 35, 90, 270, fill=YEL, w=12); c.arc(tx + 70, ty - 20, 35, 35, 270, 90, fill=YEL, w=12)
        c.rect(tx - 15, ty + 50, tx + 15, ty + 100, fill=YEL, w=6); c.rect(tx - 60, ty + 100, tx + 60, ty + 130, fill=WOOD, w=6)
        big_x(c, t - 3.6, x=tx, y=ty + 30, size=220)
    title(c, t - 3.6, "TOO DANGEROUS", y=230, col=RED, fg=(255, 255, 255))
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # Bolto dives into bed, then the standard outro look (logo, big Bolto, FOLLOW pill)
    import px
    if t < 1.7:
        c = C(SKY); stars(c, t); sun(c, 860, 1220, 120)
        ground(c, 1250)
        bed(c, 260, 1250, lump=t > 0.9, t=t)
        if t <= 0.9:
            p = ease(t / 0.9)
            x = lerp(950, 600, p); y = 1250 - 260 * math.sin(math.pi * p)
            bolto(c, x, y, 1, flip=True, mouth="grin"); eyebags(c, x, y, 1)
        else:
            zzz(c, t, 450, 900)
        day_tag(c, t, 5)
        title(c, t - 0.9, "GOODNIGHT!", y=560, col=(120, 90, 200), fg=(255, 255, 255))
    else:
        u = t - 1.7
        c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
        p = back(u / 0.4)
        c.text("BOLTO", 540, 300, 150 * p, fill=(255, 255, 255), sw=14)
        bolto(c, 540, 1130 + (-6 if int(u * 4) % 2 else 0), 2, mouth="grin", wink=0.6 < u < 1.6)
        if u > 0.5:
            pp = 1 + 0.05 * math.sin(u * 7)
            c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
            c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    caption(c, CAP[6], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7]

def sfx(put, S, durs, L):
    rng = L.rng
    # s1: ticking clock speeding up, kick + bed sliding away
    tt = 0.1; gap = 0.35
    while tt < durs[0]:
        put(L.sq(1800, 0.02, 0.15), S[0] + tt, 0.8); tt += gap; gap = max(0.08, gap * 0.9)
    put(L.thump(), S[0] + 1.5, 1); put(L.whoosh(0.5), S[0] + 1.6, 0.9); put(L.boom(), S[0] + 2.2, 0.4)
    put(L.chirp(), S[0] + 2.6, 1)
    # s2: microsleep naps (power-down) and wake ups (pop)
    k = 0
    while 1.1 + k * 1.6 < durs[1]:
        a = S[1] + 1.1 + k * 1.6
        if a - S[1] >= 1.1:
            put(L.tone(600, 150, 0.35, 0.2) * 0.4, a, 1); put(L.pop(), a + 0.5, 0.9)
        k += 1
    put(L.rumble(durs[1]), S[1], 0.15)
    # s3: rain, scrubbing, grumpy honk
    put(L.gush(durs[2] - 0.3), S[2] + 0.3, 0.25)
    for k in range(int((durs[2] - 1.2) / 0.12)): put(L.lap(), S[2] + 1.2 + k * 0.25, 0.25)
    for k in range(10): put(L.bubble(), S[2] + 1.4 + k * 0.2, 0.6)
    put(L.seq([330, 311, 294, 262], 0.14, 0.2), S[2] + 2.0, 0.8)
    # s4: weird wobbly sounds, lamp chatter
    for k in range(int(durs[3] / 0.5)): put(L.tone(400 + 300 * math.sin(k), 900, 0.3, 0.2) * 0.12, S[3] + k * 0.5, 1)
    for k in range(10): put(L.blip(), S[3] + 0.6 + k * 0.12, 0.8)
    put(L.squeak(), S[3] + 2.0, 1.5); put(L.chime(), S[3] + 2.1, 0.6)
    # s5: true story ding, calendar flips, football
    put(L.ding(), S[4] + 0.1, 0.8); put(L.coin(), S[4] + 0.4, 0.7)
    for k in range(10): put(L.whoosh(0.15), S[4] + 2.2 + k * 0.3, 0.5); put(L.sq(1200, 0.02, 0.15), S[4] + 2.25 + k * 0.3, 0.6)
    put(L.powerup(), S[4] + 5.2, 0.8)
    put(L.whoosh(0.4), S[4] + 5.5, 0.9); put(L.thump(), S[4] + 5.9, 1)
    for k in range(4): put(L.thump(), S[4] + 6.2 + k * 0.25, 0.5)
    # s6: thud into bed, snoring, counter blips, buzzer
    put(L.boom(), S[5] + 0.1, 0.9); put(L.thump(), S[5] + 0.15, 1)
    for k in range(int(durs[5] / 1.3)):
        put(L.tone(110, 90, 0.6, 0.3) * 0.5 + L.lp(rng.standard_normal(int(0.6 * L.SR)), 20) * 0.15, S[5] + 0.5 + k * 1.3, 0.8)
    for k in range(14): put(L.sq(1500, 0.03, 0.12), S[5] + k * 2.6 / 14, 0.6)
    put(L.coin(), S[5] + 2.6, 0.7)
    put(L.seq([392, 370, 349, 294], 0.16, 0.18), S[5] + 3.6, 0.9); put(L.crack(), S[5] + 3.6, 0.6)
    # s7: jump into bed, poof, snore
    put(L.jump(), S[6] + 0.05, 0.8); put(L.thump(), S[6] + 0.9, 1); put(L.splash(), S[6] + 0.9, 0.4)
    put(L.tone(110, 90, 0.6, 0.3) * 0.5, S[6] + 1.6, 0.8)
