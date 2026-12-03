"""Episode 01: Why are dams thick at the bottom? (problem -> why -> fix -> real example -> outro)"""
import math, random
from px import C, W, S, INK, SKY, WATERBG, ground, cloud, water_block, sun, stars, DAM, DAMD, CANYON, ease, back, lerp, caption
from scenes_lib import bolto, title, sky, outro

OUT = "bolto_01_dams"
VOICE = [
 "Bolto wants to hold back a lake... so he builds a wall.",
 "The water rises... and crack! It breaks right at the bottom.",
 "Why the bottom? Because the deeper the water, the harder it pushes. Every ten meters adds one whole atmosphere.",
 "At the top, water barely pushes. At the bottom, it pushes like crazy.",
 "So Bolto fixes it. Thin at the top, thick at the bottom. And now... it holds!",
 "That's why the Hoover Dam is two hundred meters thick at the base, and only fourteen at the top.",
 "Problem solved. Follow for more!",
]
CAP = [
 "Bolto wants to hold back a lake... so he builds a wall.",
 "The water rises... and CRACK! It breaks right at the bottom.",
 "Why the bottom? Because the deeper the water, the harder it pushes. Every 10 meters adds one whole atmosphere.",
 "At the top, water barely pushes. At the bottom, it pushes like crazy.",
 "So Bolto fixes it. Thin at the top, thick at the bottom. And now... it holds!",
 "That's why the Hoover Dam is 200 meters thick at the base, and only 14 at the top.",
 "Problem solved. Follow for more!",
]
KEY = {"lake...", "wall.", "crack!", "bottom.", "deeper", "harder", "atmosphere.", "barely", "crazy.", "thin", "thick", "holds!", "200", "14", "solved.", "more!", "bottom?", "top,", "bottom,"}
STILLS = [2.5, 1.6, 4.0, 3.5, 4.0, 4.5, 2.0]

def wall_poly(c, top_w, bot_w, x_face=600, top_y=520, bot_y=1250, shake=0):
    c.poly([(x_face + shake, top_y), (x_face + top_w + shake, top_y), (x_face + bot_w + shake, bot_y), (x_face + shake, bot_y)], fill=DAM, w=7)

def arrows(c, t, start, step=0.35, n=6):
    for i in range(n):
        y = 600 + i * 115
        p = ease((t - start - i * step) / 0.3)
        if p <= 0: continue
        L = (40 + (y - 560) * 0.62) * p
        col = (int(lerp(255, 230, i / 5)), int(lerp(214, 60, i / 5)), int(lerp(64, 50, i / 5)))
        c.arrow(592 - L, y, 592, y, col, w=10 + i * 2.2)

# ---------------- scenes ----------------
def s1(t, dur):  # builds a wall, water fills
    c = sky(t)
    lvl = lerp(1250, 600, ease((t - 1.3) / (dur - 1.3)))
    if lvl < 1248: water_block(c, -10, lvl, 600, 1250, t)
    h = ease((t - 0.2) / 1.0)
    if h > 0: c.rect(600, lerp(1250, 520, h), 660, 1250, fill=DAM, w=7)
    ground(c, 1250)
    bolto(c, 840, 1250 + (-6 if 0.2 < t < 1.2 and int(t * 8) % 2 else 0), 1, flip=True, mouth="grin")
    title(c, t, "WILL IT HOLD?")
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # crack + burst
    shake = 9 * math.sin(t * 70) if 0.9 < t < 1.8 else 0
    c = sky(t)
    water_block(c, -10, 600, 600, 1250, t)
    c.rect(600 + shake, 520, 660 + shake, 1250, fill=DAM, w=7)
    if t > 0.5:
        p = ease((t - 0.5) / 0.4)
        for path in (((660, 1080), (638, 1110), (652, 1140), (628, 1175)), ((600, 1150), (625, 1180), (612, 1215))):
            pts = [(x + shake, y) for x, y in path][:max(2, int(len(path) * p) + 1)]
            c.line(pts, fill=INK, w=5)
    if t > 1.0:
        rnd = random.Random(1)
        for i in range(110):
            st = 1.0 + rnd.uniform(0, 2.4); a = t - st
            if a < 0 or a > 1.4: continue
            vx = rnd.uniform(320, 720); vy = rnd.uniform(-420, -80)
            x = 662 + vx * a; y = rnd.uniform(1090, 1220) + vy * a + 700 * a * a
            if y > 1250: continue
            rr = rnd.uniform(9, 20)
            c.ell(x, y, rr, rr, fill=(150, 150, 230), ol=(60, 60, 140), w=3)
    ground(c, 1250)
    bolto(c, 860, 1250, 1, flip=True, mouth="o" if t > 0.6 else "grin", blink=0.3 < t < 0.4)
    if t > 1.1:
        p = back((t - 1.1) / 0.3)
        c.line([(200, 380), (200 + 160 * p, 380 + 160 * p)], fill=(230, 60, 60), w=30)
        c.line([(360, 380), (360 - 160 * p, 380 + 160 * p)], fill=(230, 60, 60), w=30)
    title(c, t - 0.9, "IT BROKE!", col=(230, 60, 60), fg=(255, 255, 255))
    caption(c, CAP[1], dur, t, y=1480); return c.out()

BUB = [(random.Random(i).uniform(150, 1000), random.Random(i + 99).uniform(0, 1), random.Random(i + 7).uniform(6, 16)) for i in range(26)]
def s3(t, dur):  # why the bottom? balloon
    c = C(SKY); stars(c, t); sun(c, 900, 300, 110)
    c.im.paste(WATERBG.crop((0, 0, 180, 270)), (0, 50))
    pts = [(x, 300 + 8 * math.sin(x / 50 + t * 4)) for x in range(0, W + 12, 12)]
    c.poly([(0, 300)] + pts + [(W, 300)], fill=(100, 105, 175), ol=None, w=0)
    c.line(pts, fill=(255, 190, 130), w=6)
    for bx, ph, r in BUB:
        yy = 1700 - ((t * 0.18 + ph) % 1) * 1380
        c.ell(bx, yy, r, r, fill=None, ol=(190, 190, 240), w=3)
    c.rect(330, 270, 590, 310, fill=(170, 110, 60), w=6, r=8)
    bolto(c, 460, 272, 1, mouth="grin" if t > 1.5 else "o", look=1)
    for dm in range(0, 50, 10):
        y = 300 + dm * 30
        c.line([(70, y), (120, y)], fill=(255, 255, 255), w=6)
        c.text(f"{dm} m", 135, y, 40, anchor="lm", sw=6)
    p = ease((t - 0.8) / (dur - 1.4)); y = lerp(390, 1290, p)
    d = (y - 300) / 30; atm = 1 + d / 10; r = 115 / atm ** (1 / 3)
    bx = 640 + 10 * math.sin(t * 2)
    c.line([(bx, y + r), (bx, y + r + 90)], fill=(255, 255, 255), w=4)
    c.rect(bx - 26, y + r + 90, bx + 26, y + r + 130, fill=(90, 90, 100), w=5, r=6)
    c.ell(bx, y, r * 0.9, r, fill=(235, 70, 80), w=6)
    c.ell(bx - r * 0.35, y - r * 0.4, r * 0.18, r * 0.26, fill=(255, 170, 175), w=0)
    c.rect(bx + r + 16, y - 45, bx + r + 340, y + 45, fill=(255, 214, 64), w=6, r=22)
    c.text(f"{atm:.1f}ATM", bx + r + 178, y, 50, fill=INK, sw=0)
    caption(c, CAP[2], dur, t, y=1630); return c.out()

def s4(t, dur):  # pressure arrows on thin wall
    c = sky(t)
    water_block(c, -10, 560, 600, 1250, t)
    c.rect(600, 520, 660, 1250, fill=DAM, w=7)
    arrows(c, t, 0.2, step=0.4)
    if t > 0.4: c.text("barely", 300, 520, 46, fill=(255, 214, 64), sw=7)
    if t > 2.4: c.text("A LOT!", 300, 1200, 56, fill=(255, 90, 80), sw=8)
    ground(c, 1250)
    bolto(c, 860, 1250, 1, flip=True, mouth="grin", look=-1)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # fix: morph into dam
    c = sky(t)
    water_block(c, -10, 600, 600, 1250, t)
    m = ease((t - 0.4) / 1.3)
    wall_poly(c, 60, lerp(60, 320, m))
    if m > 0.05:
        for yy in range(640, 1250, 110):
            c.line([(612, yy), (600 + lerp(60, 320, m) * (yy - 520) / 730 + 60 * (1 - (yy - 520) / 730) - 12, yy)], fill=DAMD, w=4)
    if t > 1.9: arrows(c, t, 1.9, step=0.12)
    ground(c, 1250)
    bolto(c, 1000, 1250, 1, flip=True, mouth="grin", wink=t > 3.6)
    if t > 1.0: c.text("THIN", 630, 460, 46, fill=(255, 255, 255), sw=7)
    if t > 2.0: c.text("THICK", 760, 1310, 56, fill=(255, 214, 64), sw=8)
    if t > 3.4:
        p = back((t - 3.4) / 0.3)
        c.line([(200, 420), (200 + 60 * p, 420 + 60 * p), (200 + 60 * p + 120 * p, 420 + 60 * p - 140 * p)], fill=(70, 200, 90), w=34)
    title(c, t - 3.4, "IT HOLDS!", col=(70, 200, 90), fg=(255, 255, 255))
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # hoover
    c = C(SKY); stars(c, t); sun(c, 980, 1180, 150)
    c.poly([(-10, 380), (120, 360), (180, 1330), (-10, 1330)], fill=CANYON, w=6)
    c.poly([(W + 10, 360), (950, 380), (900, 1330), (W + 10, 1330)], fill=CANYON, w=6)
    water_block(c, 120, 560, 230, 1300, t)
    c.poly([(230, 500), (279, 500), (930, 1300), (230, 1300)], fill=DAM, w=7)
    for yy in range(600, 1300, 120):
        c.line([(240, yy), (279 + (yy - 500) / 800 * 651 - 10, yy)], fill=DAMD, w=4)
    ground(c, 1300, col=(140, 88, 66))
    title(c, t, "HOOVER DAM", y=230)
    pt = ease((t - 3.4) / 0.6)
    if pt > 0:
        c.line([(230, 440), (230 + 49 * pt, 440)], fill=(255, 90, 80), w=8)
        c.line([(230, 420), (230, 460)], fill=(255, 90, 80), w=6)
        if pt > 0.95: c.line([(279, 420), (279, 460)], fill=(255, 90, 80), w=6)
        c.text("14 m", 360, 390, 64 * pt, fill=(255, 90, 80), sw=8)
    pb = ease((t - 1.0) / 1.2)
    if pb > 0:
        c.line([(230, 1360), (230 + 700 * pb, 1360)], fill=(255, 214, 64), w=10)
        c.line([(230, 1330), (230, 1390)], fill=(255, 214, 64), w=8)
        if pb > 0.97: c.line([(930, 1330), (930, 1390)], fill=(255, 214, 64), w=8)
        c.text("~200 m", 580, 1430, 76 * pb, fill=(255, 214, 64), sw=9)
    caption(c, CAP[5], dur, t, y=1590); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, lambda t, d: outro(t, d, CAP[6])]

def sfx(put, S, durs, L):
    rng = L.rng
    for tt in (S[0] + 2.4, S[3] + 3.0, S[5] + 4.5): put(L.chirp(), tt, 1)
    for sc in (0, 1, 3, 4):
        for k in range(int(durs[sc] / 1.1)): put(L.lap(), S[sc] + 0.2 + k * 1.1, 0.9)
    for k in range(7): put(L.thump(), S[0] + 0.25 + k * 0.15, 0.6)
    put(L.gush(durs[0] - 1.3), S[0] + 1.3, 0.35)
    put(L.crack(), S[1] + 0.5, 1); put(L.crack(), S[1] + 0.8, 1); put(L.boom(), S[1] + 1.0, 0.9)
    put(L.gush(2.4), S[1] + 1.0, 0.9); put(L.splash(), S[1] + 1.05, 0.7)
    put(L.seq([392, 370, 349, 294], 0.16, 0.18), S[1] + 1.3, 0.9)
    put(L.splash(), S[2] + 0.0, 0.8); put(L.rumble(durs[2]), S[2], 0.25)
    for k in range(int(durs[2] / 0.35)): put(L.bubble(), S[2] + 0.3 + k * 0.35 + rng.uniform(0, 0.15), 0.6)
    for k in range(5): put(L.squeak(), S[2] + 1.5 + k * 1.1, 1)
    for i in range(6): put(L.thump(), S[3] + 0.25 + i * 0.4, 0.45 + i * 0.1); put(L.whoosh(0.25), S[3] + 0.2 + i * 0.4, 0.3)
    put(L.zip_(1.3), S[4] + 0.4, 1); put(L.rise(1.3), S[4] + 0.4, 1)
    for i in range(6): put(L.thump(), S[4] + 1.95 + i * 0.12, 0.35)
    put(L.coin(), S[4] + 3.4, 0.9); put(L.powerup(), S[4] + 3.6, 0.8)
    put(L.zip_(1.2), S[5] + 1.0, 1); put(L.coin(), S[5] + 2.2, 0.8); put(L.coin(), S[5] + 3.95, 0.8)
