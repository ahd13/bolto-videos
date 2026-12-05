"""Episode 05: BOLTO TRIES - Bolto tries to survive 24 hours in the desert
(lost + 1 bottle -> noon heat, cactus idea -> cactus = barf -> rationing plan -> WRONG: drink when thirsty
 -> shade + walk at night -> the night freeze -> outro)
Facts (checked 2026-12-05):
- Most cacti contain acids/alkaloids too harsh to drink; some species cause vomiting, diarrhea (Britannica,
  "Can You Drink Water from a Cactus?").
- Don't ration water in hot weather: when thirsty, drink; stay in the shade; travel at night (City of Phoenix Fire Dept,
  "Desert survival"). "People have been found dead from dehydration with water in their canteens" (DesertUSA desert
  survival guide). Offgrid / Tim MacWelch: water rationing in the desert is a myth.
- Sahara: average high about 38 C by day, average low about -4 C at night (NASA, via Live Science
  "Why do deserts get so cold at night?").
"""
import math, random
from PIL import Image
import px
from px import C, W, S, INK, stars, sun, ease, back, lerp, caption
from scenes_lib import bolto, title, sky, big_x, check

OUT = "bolto_05_desert"
VOICE = [
 "Bolto got lost in the desert. One bottle of water. Twenty-four hours. Go!",
 "Noon. The sun is cooking him like a kebab. Plan A: drink from a cactus!",
 "Yeah... no. Most cactus juice is so harsh it can make you throw up.",
 "Plan B: save the water for later. Tiny sips only. Smart, right?",
 "Wrong! Lost people have been found with water still in their bottles. Thirsty? Drink!",
 "So Bolto drinks, hides in the shade, and walks at night. Easy!",
 "Then night falls... and he freezes. The Sahara: about thirty-eight degrees by day, minus four at night!",
 "He survived! Where should Bolto get lost next? Follow for more!",
]
CAP = [
 "Bolto got lost in the desert. 1 bottle of water. 24 hours. Go!",
 "Noon. The sun is cooking him like a kebab. Plan A: drink from a cactus!",
 "Yeah... no. Most cactus juice is so harsh it can make you throw up.",
 "Plan B: save the water for later. Tiny sips only. Smart, right?",
 "Wrong! Lost people have been found with water still in their bottles. Thirsty? Drink!",
 "So Bolto drinks, hides in the shade, and walks at night. Easy!",
 "Then night falls... and he freezes. The Sahara: about 38 degrees by day, -4 at night!",
 "He survived! Where should Bolto get lost next? Follow for more!",
]
KEY = {"go!", "survived!", "sahara:", "lost", "desert.", "1", "bottle", "24", "hours.", "survive?", "noon.", "kebab.", "cactus!", "yeah...", "no.",
       "harsh", "throw", "up.", "save", "later.", "tiny", "sips", "smart,", "right?", "wrong!", "still", "bottles.",
       "thirsty?", "drink!", "shade,", "night.", "easy!", "freezes.", "38", "-4", "night!", "alive.", "next?", "more!"}
STILLS = [3.5, 4.0, 3.0, 3.5, 2.0, 3.6, 6.0, 3.6]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); BLUE = (110, 170, 240); ICE = (200, 235, 255)
SAND = (232, 184, 112); SANDL = (246, 206, 140); SANDD = (196, 146, 88)
CACT = (80, 160, 90); CACTD = (50, 110, 64); ROCK = (150, 110, 100); ROCKD = (110, 78, 74)
FLOOR = 1250

def desert(c, t=0, y=FLOOR):
    """Dunes on the horizon + sand floor with ripples."""
    c.poly([(-10, y), (-10, y - 90), (160, y - 170), (380, y - 60), (520, y - 30), (700, y - 140), (900, y - 200), (1090, y - 80), (1090, y)], fill=SANDL, w=6)
    c.poly([(-10, y), (-10, y - 40), (260, y - 90), (520, y - 10), (820, y - 70), (1090, y - 20), (1090, y)], fill=SAND, w=0)
    c.rect(-10, y, W + 10, px.H + 10, fill=SAND, w=6)
    rnd = random.Random(5)
    for i in range(14):
        x = rnd.uniform(0, W); yy = rnd.uniform(y + 40, px.H - 40)
        c.arc(x, yy, 40, 12, 200, 340, fill=SANDD, w=6)

def bottle(c, x, y, fill_=1.0, s=1.0):
    """Water bottle, base at (x, y)."""
    w_, h_ = 44 * s, 130 * s
    c.rect(x - w_, y - h_, x + w_, y, fill=(225, 240, 250), w=6, r=10)
    if fill_ > 0: c.rect(x - w_ + 6, y - (h_ - 10) * fill_, x + w_ - 6, y - 6, fill=BLUE, w=0, r=6)
    c.rect(x - w_ * 0.5, y - h_ - 30 * s, x + w_ * 0.5, y - h_, fill=(225, 240, 250), w=6)
    c.rect(x - w_ * 0.6, y - h_ - 46 * s, x + w_ * 0.6, y - h_ - 26 * s, fill=(60, 120, 220), w=6, r=4)

def cactus(c, x, y, s=1.0):
    c.rect(x - 40 * s, y - 330 * s, x + 40 * s, y, fill=CACT, w=7, r=36 * s)
    c.rect(x - 130 * s, y - 230 * s, x - 70 * s, y - 120 * s, fill=CACT, w=7, r=28 * s)
    c.rect(x - 130 * s, y - 140 * s, x - 30 * s, y - 100 * s, fill=CACT, w=0)
    c.rect(x + 70 * s, y - 280 * s, x + 130 * s, y - 160 * s, fill=CACT, w=7, r=28 * s)
    c.rect(x + 30 * s, y - 180 * s, x + 130 * s, y - 140 * s, fill=CACT, w=0)
    for k in range(5):
        c.line([(x - 10 * s, y - (300 - k * 60) * s), (x - 10 * s, y - (280 - k * 60) * s)], fill=CACTD, w=6)
        c.line([(x + 14 * s, y - (270 - k * 60) * s), (x + 14 * s, y - (250 - k * 60) * s)], fill=CACTD, w=6)
    for k in range(6):  # spikes
        yy = y - (310 - k * 55) * s
        c.line([(x - 40 * s, yy), (x - 62 * s, yy - 10 * s)], fill=(250, 245, 220), w=5)
        c.line([(x + 40 * s, yy + 20 * s), (x + 62 * s, yy + 10 * s)], fill=(250, 245, 220), w=5)

def thermo(c, x, y, f, lbl, col=RED, h=360):
    """Thermometer, f = 0..1 fill, label under it."""
    c.rect(x - 34, y - h, x + 34, y, fill=(255, 255, 255), w=7, r=34)
    c.ell(x, y + 10, 56, 56, fill=col, w=7)
    hh = (h - 40) * max(0.02, min(1, f))
    c.rect(x - 16, y - hh, x + 16, y + 10, fill=col, w=0)
    if lbl: c.text(lbl, x, y + 110, 46, fill=YEL if col == RED else ICE, sw=8)

def sweat(c, t, cx, top, n=6):
    for k in range(n):
        a = (t * 1.4 + k / n) % 1
        side = -1 if k % 2 else 1
        x = cx + side * (70 + 120 * a); y = top + 60 - 80 * a + 300 * a * a
        c.ell(x, y, 10, 15, fill=BLUE, w=4)

def tint(c, col, a):
    """Blend the whole frame toward col (0..1)."""
    if a <= 0: return
    ov = Image.new("RGB", c.im.size, col)
    c.im = Image.blend(c.im, ov, a); import PIL.ImageDraw as D; c.d = D.Draw(c.im); c.d.fontmode = "1"

def bubble(c, x, y, w_, h_, l1, l2=None, col2=RED, tail=None):
    c.rect(x - w_ / 2, y - h_ / 2, x + w_ / 2, y + h_ / 2, fill=(255, 255, 255), w=7, r=26)
    if tail: c.poly([(tail[0] - 20, y + h_ / 2 - 4), (tail[0] + 20, y + h_ / 2 - 4), tail], fill=(255, 255, 255), w=0)
    if l2:
        c.text(l1, x, y - 32, 38, fill=INK, sw=0); c.text(l2, x, y + 32, 42, fill=col2, sw=0)
    else:
        c.text(l1, x, y, 42, fill=INK, sw=0)

import sprite as SP
SP.PAL["Q"] = (150, 205, 110); SP.PAL["q"] = (105, 160, 80)
_sick = {}
def sick_bolto(c, cx, feet, **kw):
    """Bolto with a green (sick) face: skin pixels of the head rows recolored."""
    key = tuple(sorted(kw.items()))
    if key not in _sick:
        rows = SP.frame(**kw)
        for y in range(20):
            rows[y] = ["Q" if ch == "S" else "q" if ch == "s" else ch for ch in rows[y]]
        _sick[key] = SP.render(rows, 1)
    im = _sick[key]
    c.im.paste(im, (round(cx * S - im.width / 2), round(feet * S - im.height)), im)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: LOST! Bolto alone in the dunes, 1 bottle, 24:00:00 timer counts down, vultures
    c = sky(t, sunx=860, suny=1130)
    desert(c, t)
    p = back(t / 0.35)
    if p > 0:
        c.rect(540 - 300 * p, 170, 540 + 300 * p, 320, fill=RED, w=8, r=30)
        if p > 0.6: c.text("LOST!", 540, 248, 90, sw=0)
    # countdown timer
    left = 24 * 3600 - int(t * 3000)
    hh, mm, ss = left // 3600, left // 60 % 60, left % 60
    c.rect(270, 380, 810, 480, fill=(30, 30, 46), w=8, r=16)
    c.text(f"{hh:02d}:{mm:02d}:{ss:02d}", 540, 432, 60, fill=(120, 255, 140), sw=0)
    # vultures circling
    for k in range(2):
        a = t * 1.3 + k * math.pi
        vx, vy = 540 + 300 * math.cos(a), 640 + 60 * math.sin(a)
        fl = 26 * math.sin(t * 10 + k)
        c.line([(vx - 60, vy - fl), (vx, vy), (vx + 60, vy - fl)], fill=(40, 30, 40), w=12)
    look = -1 if int(t * 1.5) % 2 else 1
    bolto(c, 470, FLOOR, 1, mouth="o", look=look if t < 2.6 else 0, blink=1.2 < t < 1.3)
    bottle(c, 640, FLOOR, 1.0)
    if t > 1.5:
        q = back((t - 1.5) / 0.3)
        c.text("x1", 640, 1040 - 20 * q, 44 * q, fill=YEL, sw=8)
    if t > 2.8:
        c.text("???", 470, 900, 54, fill=YEL, sw=9)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # noon: giant sun, heat waves, thermometer maxes, Bolto melting/sweating, then PLAN A cactus sparkles
    c = sky(t, sunx=540, suny=520, clouds=False)
    sun(c, 540, 520, 230 + 12 * math.sin(t * 6))
    title(c, t - 0.0, "NOON", y=200, col=(255, 120, 60), fg=(255, 255, 255))
    desert(c, t)
    for k in range(4):  # heat waves
        y = 960 + k * 60
        pts = [(x, y + 10 * math.sin(x / 40 + t * 8 + k)) for x in range(80, 1000, 30)]
        c.line(pts, fill=(255, 230, 170), w=5)
    sq = 1 - 0.08 * ease((t - 0.5) / 1.5)  # squash = melting
    im_y = FLOOR
    bolto(c, 360, im_y, 1, mouth="o", blink=int(t * 3) % 3 == 0)
    c.ell(360, FLOOR + 4, 80 + 70 * ease(t / 2.5), 14, fill=BLUE, w=4)  # sweat puddle
    sweat(c, t, 360, FLOOR - 290)
    thermo(c, 140, 1100, ease(t / 2.0), "HOT!" if t > 1.6 else "")
    if t > 0.9 and t < 3.2:
        c.text("SIZZLE", 360, 900, 40, fill=YEL, sw=8)
    if t > 3.0:
        u = t - 3.0
        cactus(c, 830, FLOOR, 1.0)
        title(c, u, "PLAN A", y=380, col=GRN, fg=(255, 255, 255))
        for k in range(5):
            a = k / 5 * 2 * math.pi + t * 2
            c.text("*", 830 + 200 * math.cos(a), 1060 + 170 * math.sin(a), 40, fill=YEL, sw=6)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # cactus: straw in, slurp, face turns green, BLEH, barf drops, YEAH... NO.
    c = sky(t, sunx=900, suny=1150)
    desert(c, t)
    cactus(c, 720, FLOOR, 1.15)
    sick = t > 1.2
    shake = 8 * math.sin(t * 60) if sick else 0
    if sick: sick_bolto(c, 380 + shake, FLOOR, mouth="o", blink=int(t * 4) % 2 == 0)
    else: bolto(c, 380, FLOOR, 1, mouth="smile")
    # straw from mouth to cactus
    if t < 1.2:
        c.line([(440, FLOOR - 168), (640, FLOOR - 240)], fill=(255, 120, 150), w=12)
        if t > 0.3: c.text("SLURP", 520, 900, 40, fill=YEL, sw=8)
    else:
        u = t - 1.2
        c.text("BLEH!", 380, 880, 60, fill=(150, 230, 100), sw=9)
        for k in range(8):  # barf arc
            a = (u * 1.8 + k / 8) % 1
            x = 300 - 260 * a; y = FLOOR - 170 - 60 * a + 260 * a * a
            if y < FLOOR: c.ell(x, y, 16, 12, fill=(150, 220, 90), w=4)
        c.ell(160, FLOOR + 6, 40 + 60 * ease(u / 1.5), 12, fill=(150, 220, 90), w=4)
    if t > 2.2:
        title(c, t - 2.2, "YEAH... NO.", y=260, col=YEL)
        big_x(c, t - 2.4, x=720, y=950, size=200)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # plan B: bottle locked in a mini safe, Bolto sips one drop with a tweezer-like face; halo "SMART?"
    c = sky(t, sunx=200, suny=1150)
    desert(c, t)
    title(c, t - 0.0, "PLAN B", y=230, col=(140, 110, 220), fg=(255, 255, 255))
    # safe with the bottle inside
    sx = 780
    c.rect(sx - 150, FLOOR - 300, sx + 150, FLOOR, fill=(120, 130, 150), w=8, r=10)
    c.rect(sx - 120, FLOOR - 270, sx + 120, FLOOR - 30, fill=(60, 66, 84), w=6)
    bottle(c, sx, FLOOR - 40, 1.0, 1.2)
    lock = t > 0.6
    if lock:
        q = back((t - 0.6) / 0.3)
        c.rect(sx - 60 * q, FLOOR - 200, sx + 60 * q, FLOOR - 110, fill=YEL, w=7, r=8)
        c.arc(sx, FLOOR - 200, 40 * q, 50 * q, 180, 360, fill=INK, w=12)
        if t < 1.2: c.text("CLICK", sx, FLOOR - 360, 40, fill=YEL, sw=8)
    bolto(c, 360, FLOOR, 1, mouth="grin" if t < 2.6 else "smile", wink=1.6 < t < 2.6)
    # one tiny drop falls into his mouth
    if 1.3 < t < 2.4:
        a = (t - 1.3) / 1.1
        c.ell(430, lerp(700, FLOOR - 165, a), 8, 12, fill=BLUE, w=4)
        c.text("1 DROP", 560, 760, 34, fill=(255, 255, 255), sw=7)
    if t > 2.6:  # halo + SMART?
        c.ell(360, FLOOR - 300, 90, 20, fill=None, ol=YEL, w=12)
        q = back((t - 2.6) / 0.3)
        bubble(c, 360, 520, 380 * q + 1, 130, "SMART?" if q > 0.7 else "", tail=(400, 640))
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # WRONG! buzzer, red flash, bottle still full beside a sad thirsty Bolto, then THIRSTY? DRINK! he chugs
    c = sky(t, clouds=False)
    if t < 0.8 and int(t * 8) % 2: c.rect(-10, -10, W + 10, FLOOR, fill=None, ol=RED, w=30)
    desert(c, t)
    title(c, t, "WRONG!", y=230, col=RED, fg=(255, 255, 255))
    if t < 2.8:
        # thirsty Bolto, full bottle next to him with a sign
        bolto(c, 400, FLOOR, 1, mouth="o", blink=int(t * 2) % 3 == 0)
        bottle(c, 640, FLOOR, 1.0, 1.1)
        c.rect(640, 760, 960, 900, fill=(255, 255, 255), w=7, r=14)
        c.text("STILL", 800, 800, 36, fill=INK, sw=0); c.text("FULL!", 800, 860, 40, fill=RED, sw=0)
        c.line([(760, 900), (670, 1070)], fill=(255, 255, 255), w=8)
        c.text("THIRSTY...", 330, 900, 36, fill=(255, 255, 255), sw=7)
    else:
        u = t - 2.8
        bolto(c, 470, FLOOR, 1, mouth="o")
        # bottle tipped up to his mouth (neck at the mouth, base up-right), emptying
        lvl = max(0.08, 1 - u / 1.6)
        mx, my = 500, FLOOR - 172
        ang = -0.55; ca, sa = math.cos(ang), math.sin(ang)
        def R(dx, dy): return (mx + dx * ca - dy * sa, my + dx * sa + dy * ca)
        c.poly([R(0, -14), R(40, -14), R(40, -40), R(220, -40), R(220, 40), R(40, 40), R(40, 14), R(0, 14)], fill=(225, 240, 250), w=6)
        c.poly([R(220 - 170 * lvl, -32), R(214, -32), R(214, 32), R(220 - 170 * lvl, 32)], fill=BLUE, w=0)
        c.poly([R(-6, -16), R(10, -16), R(10, 16), R(-6, 16)], fill=(60, 120, 220), w=0)
        c.text("GLUG", 640 + 20 * math.sin(u * 12), 860, 44, fill=YEL, sw=8)
        q = back(u / 0.35)
        c.rect(540 - 420 * q, 400, 540 + 420 * q, 580, fill=(255, 255, 255), w=8, r=26)
        if q > 0.8:
            c.text("THIRSTY?", 540, 455, 48, fill=INK, sw=0); c.text("DRINK!", 540, 525, 54, fill=GRN, sw=0)
        check(c, u - 0.5, x=170, y=900)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def rock_shade(c, x, y):
    c.poly([(x - 260, y), (x - 230, y - 200), (x - 80, y - 290), (x + 160, y - 250), (x + 260, y - 120), (x + 280, y)], fill=ROCK, w=7)
    c.poly([(x + 100, y - 250), (x + 160, y - 250), (x + 260, y - 120), (x + 280, y), (x + 180, y)], fill=ROCKD, w=0)

def s6(t, dur):  # three tips: drink (tick), shade under a rock overhang (tick), walk at night under the moon (tick)
    import px as P
    if t < 2.3:
        c = sky(t, sunx=900, suny=1150)
        desert(c, t)
        title(c, t, "SHADE", y=230, col=(90, 170, 230), fg=(255, 255, 255))
        # rock with an overhang casting shade; Bolto sits in the shadow
        c.poly([(80, FLOOR), (80, FLOOR - 420), (620, FLOOR - 470), (640, FLOOR - 360), (240, FLOOR - 330), (240, FLOOR)], fill=ROCK, w=7)
        c.rect(240, FLOOR - 320, 700, FLOOR, fill=(120, 90, 100), w=0)  # shadow
        bolto(c, 440, FLOOR, 1, mouth="smile", blink=1.0 < t < 1.1)
        bottle(c, 600, FLOOR, 0.6, 0.8)
        c.text("AHH...", 820, 900, 44, fill=YEL, sw=8)
        check(c, t - 0.6, x=760, y=560)
    else:
        u = t - 2.3
        c = C(px.vgrad((40, 30, 90), (150, 80, 140), h=1300).resize((180, 320))); stars(c, t)
        c.ell(820, 420, 90, 90, fill=(250, 245, 220), w=0); c.ell(860, 400, 80, 80, fill=(60, 44, 100), w=0)  # crescent moon
        desert(c, t)
        title(c, u, "WALK AT NIGHT", y=230, col=(70, 60, 140), fg=(255, 255, 255))
        x = 200 + 380 * min(1, u / 2.0)
        step = -10 if int(u * 6) % 2 else 0
        for k in range(int((x - 200) / 60)):  # footprints
            c.ell(160 + k * 60, FLOOR + 30 + (k % 2) * 24, 14, 8, fill=(170, 120, 80), w=0)
        bolto(c, x, FLOOR + step, 1, mouth="grin")
        if u > 1.0: c.text("EASY!", 760, 760, 60, fill=YEL, sw=9)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # sun drops, sky turns night-blue, frost: icicles, snowflakes, chattering; thermometer 38 -> -4
    c = sky(t, sunx=860, suny=lerp(1150, 1450, ease(t / 1.2)), clouds=False)
    desert(c, t)
    tint(c, (40, 70, 150), 0.45 * ease((t - 0.5) / 1.2))
    froze = t > 1.4
    shake = 7 * math.sin(t * 80) if froze else 0
    bolto(c, 330 + shake, FLOOR, 1, mouth="o" if froze else "smile")
    if froze:
        f = ease((t - 1.4) / 0.8)
        # frost cap on his hair + icicles on arms
        c.rect(330 + shake - 90, FLOOR - 286, 330 + shake + 70, FLOOR - 250, fill=ICE, w=5, r=14) if f > 0.3 else None
        for k in range(5):
            x = 330 + shake - 80 + k * 38
            c.poly([(x, FLOOR - 112), (x + 22, FLOOR - 112), (x + 11, FLOOR - 112 + 50 * f)], fill=ICE, w=4)
        c.text("BRRR!", 330, 880, 56, fill=ICE, sw=9)
        for k in range(14):  # snowflakes
            rnd = random.Random(k)
            x = (rnd.uniform(0, W) + 30 * math.sin(t * 2 + k)) % W; y = (rnd.uniform(0, 1250) + t * 160) % 1300
            c.rect(x - 6, y - 6, x + 6, y + 6, fill=(255, 255, 255), w=0)
    # thermometer: from 38 C down to -4 C
    k = ease((t - 2.4) / 1.6)
    temp = round(lerp(38, -4, k))
    col = RED if temp > 15 else BLUE
    thermo(c, 800, 1100, lerp(0.9, 0.12, k), f"{temp}°C", col=col)
    c.text("SAHARA", 800, 620, 40, fill=(255, 255, 255), sw=8)
    if t < 1.4: title(c, t, "NIGHT FALLS", y=230, col=(255, 140, 80), fg=(255, 255, 255))
    else: title(c, t - 1.4, "FREEZING!", y=230, col=BLUE, fg=(255, 255, 255))
    if t > 4.3:
        q = back((t - 4.3) / 0.3)
        c.text("DAY 38°C", 800, 380, 40 * q, fill=YEL, sw=8)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # sunrise: timer hits 00:00:00, SURVIVED!, then outro
    if t < 2.4:
        c = sky(t, sunx=540, suny=lerp(1350, 1180, ease(t / 1.2)))
        desert(c, t)
        c.rect(270, 380, 810, 480, fill=(30, 30, 46), w=8, r=16)
        c.text("00:00:00", 540, 432, 60, fill=(120, 255, 140) if int(t * 4) % 2 else YEL, sw=0)
        hop = 180 * abs(math.sin(t * 4)) if t > 0.6 else 0
        bolto(c, 540, FLOOR - hop, 1, mouth="grin", wink=t > 1.2)
        if t > 0.6:
            title(c, t - 0.6, "SURVIVED!", y=240, col=GRN, fg=(255, 255, 255))
            for k in range(8):
                a = k / 8 * 2 * math.pi + t * 1.5
                c.text("*", 540 + 300 * math.cos(a), 840 + 120 * math.sin(a), 40, fill=YEL, sw=6)
        caption(c, CAP[7], dur, t, y=1480); return c.out()
    return _outro(t, dur)

def _outro(t, dur):
    """Standard outro look, but caption timing kept relative to the whole line."""
    u = t - 2.4
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(u / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=(255, 255, 255), sw=14)
    bolto(c, 540, 1130 + (-6 if int(u * 4) % 2 else 0), 2, mouth="grin", wink=0.6 < u < 1.6)
    if u > 0.5:
        pp = 1 + 0.05 * math.sin(u * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    rng = L.rng
    # s1: alarm sting, timer ticks, vulture caws, "???" boing
    put(L.seq([392, 330, 262, 196], 0.12, 0.22), S[0] + 0.05, 0.8)
    for k in range(int(durs[0] / 0.5)): put(L.sq(1500, 0.03, 0.15), S[0] + 0.3 + k * 0.5, 0.5)
    for t0 in (0.8, 2.2): put(L.tone(900, 500, 0.25, 0.1) * 0.5, S[0] + t0, 0.6); put(L.tone(850, 450, 0.25, 0.1) * 0.5, S[0] + t0 + 0.28, 0.6)
    put(L.pop(), S[0] + 1.5, 0.8); put(L.tone(700, 300, 0.4, 0.3) * 0.4, S[0] + 2.8, 1)
    # s2: heat sizzle, sweat drips, thermometer rise, PLAN A sparkle
    put(L.lp(rng.standard_normal(int(2.5 * L.SR)), 2) * 0.12, S[1] + 0.7, 0.8)
    put(L.rise(1.8), S[1] + 0.2, 0.7)
    for k in range(6): put(L.bubble(), S[1] + 0.5 + k * 0.4, 0.8)
    put(L.powerup(), S[1] + 3.0, 0.8); put(L.chime(), S[1] + 3.2, 0.6)
    # s3: slurp, gag, splats, buzzer
    put(L.lp(rng.standard_normal(int(0.8 * L.SR)), 12) * 0.5, S[2] + 0.3, 0.7)
    put(L.tone(300, 120, 0.4, 0.2), S[2] + 1.2, 0.9); put(L.splash(), S[2] + 1.4, 0.4)
    for k in range(4): put(L.bubble(), S[2] + 1.5 + k * 0.25, 0.8)
    put(L.sq(140, 0.5, 0.3, 0.3), S[2] + 2.4, 1.0); put(L.sq(110, 0.5, 0.3, 0.3), S[2] + 2.55, 1.0)
    # s4: safe slam, lock click, single drip, ding of "smart"
    put(L.thump(), S[3] + 0.5, 1.0); put(L.crack(), S[3] + 0.62, 0.3); put(L.sq(2000, 0.03, 0.2), S[3] + 0.65, 0.8)
    put(L.bubble(), S[3] + 2.3, 1.0); put(L.ding(), S[3] + 2.6, 0.6)
    # s5: WRONG buzzer, sad notes, then glug-glug + success
    put(L.sq(140, 0.6, 0.3, 0.3), S[4] + 0.05, 1.0); put(L.sq(110, 0.6, 0.3, 0.3), S[4] + 0.25, 1.0)
    put(L.seq([330, 311, 294, 262], 0.2, 0.18), S[4] + 0.9, 0.7)
    for k in range(6): put(L.tone(220, 140, 0.12, 0.05) * 0.8, S[4] + 2.9 + k * 0.22, 0.9); put(L.bubble(), S[4] + 3.0 + k * 0.22, 0.7)
    put(L.powerup(), S[4] + 3.4, 0.8); put(L.coin(), S[4] + 3.4, 0.7)
    # s6: ahh chime in shade, whoosh to night, footsteps in sand
    put(L.chime(), S[5] + 0.6, 0.6); put(L.whoosh(0.5), S[5] + 2.2, 0.8)
    for k in range(int((durs[5] - 2.3) / (1 / 6))): put(L.lp(rng.standard_normal(int(0.08 * L.SR)), 8) * env_soft(L, 0.08), S[5] + 2.3 + k / 6, 0.6)
    put(L.ding(), S[5] + 3.3, 0.5)
    # s7: sunset falling tone, frost crackles, chattering teeth, thermometer dropping
    put(L.tone(800, 200, 1.2, 0.8) * 0.3, S[6] + 0.1, 0.7)
    put(L.wind(durs[6] - 1.0), S[6] + 1.0, 0.8)
    put(L.crack(), S[6] + 1.4, 0.5); put(L.crack(), S[6] + 1.7, 0.4)
    k = 0
    while 1.6 + k * 0.09 < durs[6] - 0.3:
        put(L.sq(1800, 0.02, 0.1), S[6] + 1.6 + k * 0.09, 0.4); k += 1
    put(L.tone(900, 250, 1.6, 2.0) * 0.25, S[6] + 2.4, 0.8)
    put(L.chime(), S[6] + 4.3, 0.5)
    # s8: sunrise ding, survival fanfare, hops
    put(L.seq([523, 659, 784, 1047], 0.1, 0.2), S[7] + 0.1, 0.9)
    for k in range(3): put(L.jump(), S[7] + 0.6 + k * 0.4, 0.5)

def env_soft(L, dur):
    import numpy as np
    n = int(dur * L.SR); return np.sin(np.pi * np.arange(n) / n)
