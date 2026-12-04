"""Episode 03: BRAIN - Why do you jerk awake right when you're falling asleep?
(dozing -> BAM jolt -> muscles melt -> brain panic button -> it has a name, 70% -> tree theory -> coffee -> dramatic bodyguard + outro)
Facts: the "hypnic jerk" (sleep start) happens as you fall asleep; up to 70% of people get them (Sleep Foundation;
Live Science: 60-70%). One theory: as muscles relax at sleep onset the brain misreads it as falling and twitches;
an evolutionary theory calls it a leftover reflex from primate ancestors falling from trees (Live Science).
Caffeine, stress, late exercise and too little sleep make them more likely; they are normal and harmless (Sleep Foundation).
"""
import math, random
from PIL import Image
from px import C, W, S, INK, SKY, ground, cloud, sun, stars, ease, back, lerp, caption
from scenes_lib import bolto, title, sky, big_x, check
import sprite as SP

OUT = "bolto_03_sleep_jerk"
VOICE = [
 "Bolto is finally falling asleep... and BAM! He jumps like he fell off a cliff.",
 "Here's what happened. As he dozes off, his muscles go floppy.",
 "His brain panics. Floppy? We're falling! And it smashes the emergency button.",
 "That jolt has a name: a hypnic jerk. Up to seventy percent of people get it. You're not weird!",
 "One theory: an old reflex from ape ancestors who slept in trees. Falling off? Bad news.",
 "Coffee, stress, or staying up late makes it worse. Bolto had four coffees... Oops.",
 "It's harmless. Your brain is just a very dramatic bodyguard. Follow for more.",
]
CAP = [
 "Bolto is finally falling asleep... and BAM! He jumps like he fell off a cliff.",
 "Here's what happened. As he dozes off, his muscles go floppy.",
 "His brain panics. Floppy? We're falling! And it smashes the emergency button.",
 "That jolt has a name: a hypnic jerk. Up to 70% of people get it. You're not weird!",
 "One theory: an old reflex from ape ancestors who slept in trees. Falling off? Bad news.",
 "Coffee, stress, or staying up late makes it worse. Bolto had 4 coffees... Oops.",
 "It's harmless. Your brain is just a very dramatic bodyguard. Follow for more.",
]
KEY = {"bam!", "cliff.", "floppy.", "floppy?", "falling!", "panics.", "emergency", "button.", "hypnic", "jerk.", "70%",
       "weird!", "theory:", "ape", "trees.", "bad", "news.", "coffee", "stress", "late", "worse.", "4", "coffees...", "oops.",
       "harmless.", "dramatic", "bodyguard.", "more."}
STILLS = [1.6, 2.0, 2.2, 3.0, 4.0, 3.2, 1.0]

YEL = (255, 214, 64); RED = (230, 60, 60); WOOD = (150, 95, 60); WOODD = (110, 66, 44)
BLANK = (95, 170, 140); BLANKD = (60, 125, 100); PINK = (245, 150, 170); PINKD = (200, 90, 120)

_cache = {}
def sprite_im(scale=1, **kw):
    key = (scale, tuple(sorted(kw.items())))
    if key not in _cache: _cache[key] = SP.render(SP.frame(**kw), scale)
    return _cache[key]

def bolto_lying(c, cx, cy, scale=1, **kw):
    """Bolto lying on his back, head to the left, centred at (cx, cy)."""
    im = sprite_im(scale, **kw).rotate(90, expand=True)
    c.im.paste(im, (round(cx * S - im.width / 2), round(cy * S - im.height / 2)), im)

def bolto_squash(c, cx, feet, sx=1.0, sy=1.0, **kw):
    """Bolto stretched / melted: sx, sy scale factors, feet stay on the ground."""
    im = sprite_im(1, **kw)
    w_, h_ = max(1, round(im.width * sx)), max(1, round(im.height * sy))
    im = im.resize((w_, h_), Image.NEAREST)
    c.im.paste(im, (round(cx * S - w_ / 2), round(feet * S - h_)), im)

def bed(c, x, y):
    """Side-view bed, x = left post, y = floor. Mattress top at y-170."""
    c.rect(x, y - 300, x + 40, y, fill=WOOD, w=6)
    c.rect(x + 620, y - 210, x + 660, y, fill=WOOD, w=6)
    c.rect(x + 30, y - 130, x + 630, y - 70, fill=WOODD, w=6)
    c.rect(x + 40, y - 180, x + 620, y - 120, fill=(245, 245, 250), w=6, r=8)
    c.rect(x + 50, y - 230, x + 200, y - 170, fill=(255, 255, 255), w=6, r=20)

def blanket(c, x, y):
    c.rect(x + 230, y - 215, x + 625, y - 120, fill=BLANK, w=6, r=14)
    for k in range(4): c.line([(x + 280 + k * 90, y - 200), (x + 280 + k * 90, y - 135)], fill=BLANKD, w=5)

def zzz(c, t, x, y, col=(255, 255, 255)):
    for k in range(3):
        a = (t * 0.8 + k / 3) % 1
        c.text("Z", x + 60 * a + k * 10, y - 160 * a, 40 + 40 * a, fill=col, sw=7)

def moon(c, x=200, y=300):
    c.ell(x, y, 70, 70, fill=(255, 245, 210), w=0); c.ell(x + 30, y - 15, 60, 60, fill=(70, 45, 110), w=0)

def brain(c, bx, by, s=1.0, col=PINK):
    c.ell(bx, by, 150 * s, 115 * s, fill=col, w=8)
    for dx, dy in ((-70, -30), (-10, 10), (50, -40), (-40, 50), (60, 40)):
        c.arc(bx + dx * s, by + dy * s, 40 * s, 28 * s, 200, 340, fill=PINKD, w=6)
    c.line([(bx, by - 5 * s), (bx, by + 110 * s)], fill=PINKD, w=6)

def mug(c, x, y, col=(240, 240, 245)):
    """Coffee mug, bottom-left at (x, y)."""
    c.rect(x, y - 90, x + 80, y, fill=col, w=6, r=6)
    c.rect(x + 8, y - 84, x + 72, y - 70, fill=(110, 70, 45), w=0)
    c.arc(x + 88, y - 45, 24, 24, 270, 90, w=9)

# ---------------- scenes ----------------
def s1(t, dur):  # dozing in bed, then BAM: he launches into the air
    c = sky(t, clouds=False); moon(c)
    ground(c, 1250)
    shake = 14 * math.sin(t * 70) if 1.35 < t < 1.9 else 0
    bx = 200 + shake
    bed(c, bx, 1250)
    if t < 1.35:
        bolto_lying(c, bx + 290, 1060, 1, blink=True, mouth="smile")
        blanket(c, bx, 1250)
        zzz(c, t, bx + 140, 900)
    else:
        blanket(c, bx, 1250)
        u = t - 1.35
        h = 520 * math.sin(math.pi * min(1, u / 1.1)) if u < 1.1 else 0
        bolto(c, bx + 230, 1080 - h, 1, mouth="o")
        if u < 1.4:
            p = back(u / 0.25)
            c.text("BAM!", 790, 470, 120 * p, fill=YEL, sw=14)
            for k in range(8):
                a = k / 8 * 2 * math.pi
                r0, r1 = 150 + 120 * u, 210 + 160 * u
                c.line([(790 + r0 * math.cos(a), 470 + r0 * math.sin(a)), (790 + r1 * math.cos(a), 470 + r1 * math.sin(a))], fill=(255, 255, 255), w=10)
        if u > 1.3:
            c.text("?!", bx + 470, 820, 70, fill=YEL, sw=9)
    title(c, t - 2.9, "SLEEP JUMP?!", y=230, col=(120, 90, 200), fg=(255, 255, 255))
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # muscles go floppy: Bolto melts like jelly, RELAX meter drains
    c = sky(t, sunx=880, suny=1220)
    ground(c, 1250)
    m = ease((t - 0.6) / 2.4)
    wob = 0.06 * math.sin(t * 9) * m
    bolto_squash(c, 470, 1250, sx=1 + 0.9 * m + wob, sy=1 - 0.6 * m - wob, blink=m > 0.3, mouth="o" if m > 0.5 else "smile")
    if m > 0.4:  # drip puddle
        c.ell(470, 1255, 200 * m, 22 * m, fill=(60, 60, 75), w=5)
    # muscle meter
    x0, y0 = 760, 430
    c.text("MUSCLES", x0 + 80, y0 - 50, 36, sw=7)
    c.rect(x0 + 10, y0, x0 + 150, y0 + 520, fill=(40, 40, 60), w=8, r=10)
    lvl = 1 - m
    col = (90, 220, 110) if lvl > 0.5 else (YEL if lvl > 0.2 else RED)
    if lvl > 0.02: c.rect(x0 + 24, y0 + 506 - 492 * lvl, x0 + 136, y0 + 506, fill=col, w=0, r=6)
    c.text(f"{round(lvl * 100)}%", x0 + 80, y0 + 590, 44, fill=YEL, sw=7)
    if t > 1.6: title(c, t - 1.6, "FLOPPY", y=260, col=(120, 200, 255))
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # brain control room: alarm, "WE'RE FALLING!", smashes the red button
    alarm = int(t * 5) % 2 and t > 0.8
    c = sky(t, clouds=False)
    if alarm:
        c.rect(-10, -10, W + 10, 1260, fill=None, ol=RED, w=40)
    ground(c, 1250)
    # siren on top of brain
    bx, by = 330, 700
    c.rect(bx - 40, by - 190, bx + 40, by - 120, fill=RED if alarm else (150, 60, 60), w=6, r=20)
    if alarm:
        for dx in (-1, 1): c.line([(bx + 60 * dx, by - 170), (bx + 140 * dx, by - 210)], fill=YEL, w=10)
    brain(c, bx, by)
    # angry eyes on brain
    c.rect(bx - 60, by - 20, bx - 30, by + 10, fill=(255, 255, 255), w=5); c.rect(bx + 30, by - 20, bx + 60, by + 10, fill=(255, 255, 255), w=5)
    c.rect(bx - 50, by - 10, bx - 38, by + 6, fill=INK, w=0); c.rect(bx + 40, by - 10, bx + 52, by + 6, fill=INK, w=0)
    # speech bubble
    if t > 0.9:
        p = back((t - 0.9) / 0.3)
        c.rect(540 - 380 * p, 330, 540 + 380 * p, 450, fill=(255, 255, 255), w=7, r=26)
        if p > 0.8: c.text("WE'RE FALLING!", 540, 392, 46, fill=RED, sw=0)
    # big red button on a console; a pixel fist slams it
    cx, cy = 720, 1060
    c.rect(cx - 220, cy, cx + 220, cy + 190, fill=(110, 110, 125), w=8, r=10)
    press = 2.4 < t < 2.9
    c.ell(cx, cy - (4 if press else 24), 110, 50, fill=(200, 30, 40), w=8)
    c.rect(cx - 200, cy + 60, cx + 200, cy + 130, fill=YEL, w=5)
    c.text("EMERGENCY", cx, cy + 96, 24, fill=INK, sw=0)
    fy = lerp(800, cy - 110, ease((t - 2.0) / 0.4)) if t < 2.9 else lerp(cy - 110, 820, ease((t - 2.9) / 0.4))
    if t > 1.8:
        c.rect(cx - 60, fy - 70, cx + 60, fy + 50, fill=PINK, w=7, r=16)
        for k in range(3): c.line([(cx - 40 + k * 40, fy + 10), (cx - 40 + k * 40, fy + 45)], fill=PINKD, w=5)
        c.rect(cx - 25, fy - 200, cx + 25, fy - 70, fill=PINK, w=6)
    if press:
        c.text("SMASH!", 330, 1000, 54, fill=YEL, sw=9)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # it has a name + 7 out of 10 people
    c = sky(t)
    ground(c, 1250)
    title(c, t - 0.2, "HYPNIC JERK", y=240, col=YEL)
    # 10 little people, 7 light up and jolt
    lit = int(ease((t - 2.2) / 1.3) * 7 + 0.001)
    for i in range(10):
        r_, k = divmod(i, 5)
        x = 190 + k * 175; y = 640 + r_ * 270
        on = i < lit
        j = -26 if on and int(t * 6 + i) % 3 == 0 else 0
        col = YEL if on else (150, 140, 170)
        c.ell(x, y - 85 + j, 42, 42, fill=col, w=6)
        c.rect(x - 45, y - 45 + j, x + 45, y + 70 + j, fill=col, w=6, r=16)
        if on and j: c.text("!", x + 55, y - 120, 40, fill=(255, 255, 255), sw=7)
    if t > 3.6:
        p = back((t - 3.6) / 0.3)
        c.text("70%", 540, 1110, 120 * p, fill=YEL, sw=14)
    if t > 4.6:
        bolto(c, 900, 1250, 1, flip=True, mouth="grin", wink=t > 5.0)
        check(c, t - 4.8, x=640, y=1120)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def ape(c, x, y, slip=0.0, grab=False, eyes_closed=True):
    """Original pixel ape sitting on a branch at (x, y) = seat point."""
    fur = (120, 80, 55); face = (215, 175, 140)
    y = y + slip
    c.ell(x, y - 70, 75, 80, fill=fur, w=7)                      # body
    c.ell(x, y - 175, 58, 52, fill=fur, w=7)                     # head
    c.ell(x, y - 165, 40, 32, fill=face, w=5)                    # face
    c.ell(x - 60, y - 190, 16, 16, fill=face, w=5); c.ell(x + 60, y - 190, 16, 16, fill=face, w=5)
    if eyes_closed:
        c.line([(x - 22, y - 175), (x - 8, y - 175)], w=6); c.line([(x + 8, y - 175), (x + 22, y - 175)], w=6)
    else:
        c.ell(x - 15, y - 177, 9, 11, fill=(255, 255, 255), w=4); c.ell(x + 15, y - 177, 9, 11, fill=(255, 255, 255), w=4)
    c.ell(x, y - 148, 10 if not eyes_closed else 6, 7, fill=(120, 36, 50), w=4)
    if grab:  # arms up, holding the branch
        c.line([(x - 50, y - 100), (x - 70, y - slip - 10)], fill=fur, w=22)
        c.line([(x + 50, y - 100), (x + 70, y - slip - 10)], fill=fur, w=22)
    else:
        c.line([(x - 60, y - 80), (x - 40, y - 20)], fill=fur, w=22); c.line([(x + 60, y - 80), (x + 40, y - 20)], fill=fur, w=22)

def s5(t, dur):  # one theory: sleepy ape slips off a branch, jolts and grabs on
    c = sky(t, sunx=200, suny=1180)
    ground(c, 1250)
    title(c, t, "ONE THEORY", y=210, col=(70, 200, 90), fg=(255, 255, 255))
    # tree
    c.rect(780, 560, 900, 1250, fill=(110, 70, 50), w=8)
    for dx, dy, r in ((-60, -60, 150), (80, -100, 140), (0, -180, 150), (140, 10, 110)):
        c.ell(840 + dx, 520 + dy, r, r * 0.8, fill=(70, 150, 80), w=7)
    by = 820
    c.rect(180, by, 800, by + 40, fill=(110, 70, 50), w=7, r=10)
    # ape: dozes, slips (2.0-3.0), jolt + grab at 3.0
    slip = 0 if t < 2.0 else (170 * ease((t - 2.0) / 0.9) if t < 3.0 else 170)
    if t < 2.0: ape(c, 430, by, 0)
    elif t < 3.0: ape(c, 430, by, slip * 0.4)
    else: _hang(c, t, by)
    if t < 2.2: zzz(c, t, 500, 560)
    if 3.0 < t < 3.8:
        c.text("JOLT!", 250, 520, 64, fill=YEL, sw=9)
    if t > 3.6: c.text("PHEW", 600, 600, 44, fill=(255, 255, 255), sw=8)
    bolto(c, 200, 1250, 1, mouth="o" if t < 3.8 else "grin", look=1)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def _hang(c, t, by):
    """Ape hanging under the branch by both arms, swinging a little."""
    fur = (120, 80, 55); face = (215, 175, 140)
    sw_ = 18 * math.sin((t - 3.0) * 6) * math.exp(-(t - 3.0) * 0.8)
    x = 430 + sw_; top = by + 40
    c.line([(x - 70, by + 10), (x - 45, top + 110)], fill=fur, w=22); c.line([(x + 70, by + 10), (x + 45, top + 110)], fill=fur, w=22)
    c.ell(x, top + 140, 58, 52, fill=fur, w=7)
    c.ell(x, top + 150, 40, 32, fill=face, w=5)
    c.ell(x - 15, top + 140, 9, 11, fill=(255, 255, 255), w=4); c.ell(x + 15, top + 140, 9, 11, fill=(255, 255, 255), w=4)
    c.ell(x, top + 168, 10, 8, fill=(120, 36, 50), w=4)
    c.ell(x, top + 270, 70, 78, fill=fur, w=7)

def s6(t, dur):  # four coffees: Bolto vibrates, eyes wide
    c = sky(t, clouds=False)
    ground(c, 1250)
    n = min(4, int(t / 0.55) + 1) if t > 0.2 else 0
    icons = [("COFFEE", 190), ("STRESS", 540), ("LATE", 890)]
    for i, (lbl, x) in enumerate(icons):
        p = back((t - 0.1 - i * 0.45) / 0.3)
        if p <= 0: continue
        c.rect(x - 150 * p, 300, x + 150 * p, 420, fill=(255, 255, 255), w=7, r=20)
        if p > 0.8: c.text(lbl, x, 362, 26, fill=INK, sw=0)
    # table with mugs stacked
    c.rect(560, 1060, 1000, 1110, fill=WOOD, w=7)
    c.rect(600, 1110, 640, 1250, fill=WOODD, w=6); c.rect(920, 1110, 960, 1250, fill=WOODD, w=6)
    cols = [(240, 240, 245), (240, 110, 110), (120, 180, 240), (250, 200, 80)]
    for k in range(n): mug(c, 620 + (k % 2) * 140 + (0 if k < 2 else 70), 1060 - (k // 2) * 100, cols[k])
    if t > 2.4:
        c.text(f"X{n}", 870, 800, 60, fill=YEL, sw=9)
    vib = 0 if t < 2.0 else 12 * math.sin(t * 80)
    bolto(c, 330 + vib, 1250, 1, mouth="grin" if t < 2.0 else "o")
    if t > 2.0:
        for k in range(3):
            c.line([(200 + 0, 900 + k * 70), (160, 920 + k * 70)], fill=(255, 255, 255), w=8)
            c.line([(460, 900 + k * 70), (500, 920 + k * 70)], fill=(255, 255, 255), w=8)
    if t > 3.4:
        c.text("OOPS", 330, 840, 60, fill=YEL, sw=9)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # brain in shades = dramatic bodyguard, then outro
    import px
    if t < 2.0:
        c = sky(t, sunx=860, suny=1220)
        ground(c, 1250)
        bolto(c, 300, 1250, 1, mouth="smile", blink=int(t * 3) % 3 == 0)
        bx, by = 760, 760
        brain(c, bx, by, 0.9)
        c.rect(bx - 110, by - 30, bx - 10, by + 20, fill=INK, w=0); c.rect(bx + 10, by - 30, bx + 110, by + 20, fill=INK, w=0)
        c.line([(bx - 10, by - 15), (bx + 10, by - 15)], w=8)
        # little legs + "STOP" hand
        c.line([(bx - 40, by + 95), (bx - 50, 1250)], fill=PINKD, w=12); c.line([(bx + 40, by + 95), (bx + 50, 1250)], fill=PINKD, w=12)
        c.line([(bx - 120, by + 20), (bx - 220, by - 60)], fill=PINKD, w=12)
        c.rect(bx - 260, by - 110, bx - 190, by - 40, fill=PINK, w=6, r=10)
        title(c, t - 0.2, "BODYGUARD", y=360, col=INK, fg=YEL)
    else:
        u = t - 2.0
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
    snore = lambda: L.tone(110, 90, 0.6, 0.3) * 0.5 + L.lp(rng.standard_normal(int(0.6 * L.SR)), 20) * 0.15
    # s1: snoring, then BAM jolt
    put(snore(), S[0] + 0.1, 0.7); put(snore(), S[0] + 0.8, 0.7)
    put(L.boom(), S[0] + 1.35, 1.0); put(L.thump(), S[0] + 1.35, 1); put(L.crack(), S[0] + 1.4, 0.6)
    put(L.jump(), S[0] + 1.4, 0.9); put(L.thump(), S[0] + 2.45, 1); put(L.squeak(), S[0] + 2.7, 1.5)
    put(L.ding(), S[0] + 2.9, 0.6)
    # s2: melting jelly: descending wobbles + drips
    put(L.tone(500, 120, 2.4, 2.0) * 0.25, S[1] + 0.6, 1)
    for k in range(8): put(L.bubble(), S[1] + 0.8 + k * 0.32, 0.8)
    put(L.splash(), S[1] + 2.9, 0.35); put(L.pop(), S[1] + 1.6, 0.8)
    # s3: alarm siren, then SMASH
    k = 0
    while 0.8 + k * 0.4 < durs[2]:
        put(L.sq(880 if k % 2 else 660, 0.2, 0.12), S[2] + 0.8 + k * 0.4, 0.8); k += 1
    put(L.whoosh(0.4), S[2] + 2.0, 0.9); put(L.boom(), S[2] + 2.4, 1.0); put(L.thump(), S[2] + 2.4, 1)
    # s4: name ding, people jolt one by one, 70% coin
    put(L.ding(), S[3] + 0.2, 0.8)
    for k in range(7): put(L.pop(), S[3] + 2.2 + k * 1.3 / 7, 0.8)
    put(L.coin(), S[3] + 3.6, 0.9); put(L.chime(), S[3] + 4.8, 0.6)
    # s5: birds, snore, slip, jolt, swing creaks
    for k in range(3): put(L.chirp(), S[4] + 0.3 + k * 0.6, 1)
    put(snore(), S[4] + 0.5, 0.5); put(snore(), S[4] + 1.3, 0.5)
    put(L.tone(900, 300, 0.9, 1) * 0.25, S[4] + 2.0, 1)
    put(L.thump(), S[4] + 3.0, 1); put(L.crack(), S[4] + 3.0, 0.5); put(L.jump(), S[4] + 3.05, 0.6)
    for k in range(3): put(L.squeak(), S[4] + 3.3 + k * 0.5, 1)
    # s6: mugs clink, jittery buzz, oops
    for k in range(4): put(L.ding(1800 + 200 * k), S[5] + 0.2 + k * 0.55, 0.5)
    for k in range(3): put(L.pop(), S[5] + 0.1 + k * 0.45, 0.6)
    put(L.zip_(max(0.5, durs[5] - 2.0)), S[5] + 2.0, 1.2)
    put(L.seq([392, 370, 349, 294], 0.14, 0.18), S[5] + 3.4, 0.9)
    # s7: bodyguard stop + power-up
    put(L.thump(), S[6] + 0.2, 0.9); put(L.ding(), S[6] + 0.4, 0.5)
