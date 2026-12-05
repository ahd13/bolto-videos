"""Episode 06: WHAT IF - What if the Earth stopped spinning for one second?
(brakes screech -> ground already moves 1,670 km/h -> you don't feel it (plane) -> Earth stops, Bolto doesn't:
 faster than sound -> winds 3x the strongest tornado -> only safe spot: North Pole -> Earth restarts, everything flies
 the OTHER way -> outro)
Facts (checked 2026-12-05):
- A point on the Equator moves at 465.1 m/s = 1,674 km/h; at other latitudes multiply by cos(latitude), so it drops
  to zero at the poles (Britannica, "What is Earth's velocity?"; Space.com "What would happen if Earth suddenly stopped
  spinning?": air and anything not anchored would keep moving at that speed).
- Speed of sound at sea level is about 1,235 km/h (343 m/s), so 1,674 km/h is faster than sound.
- Fastest tornado winds ever recorded: 302 mph / 486 km/h, Bridge Creek, Oklahoma, 1999 (Live Science, WMO archive).
  1,674 / 486 = 3.4 -> "more than 3 times faster".
"""
import math, random
from PIL import Image
import px
from px import C, W, S, INK, stars, sun, ease, back, lerp, caption
from scenes_lib import bolto, title, sky, big_x, check

OUT = "bolto_06_earth_stops"
VOICE = [
 "Earth hits the brakes. For one second. Bad day for Bolto.",
 "The equator is already spinning at about one thousand six hundred seventy kilometers an hour!",
 "You don't feel it. You move with it, like sipping juice on a smooth plane.",
 "Earth stops. Bolto doesn't! He flies east, faster than sound!",
 "So does the air. Winds over three times faster than the strongest tornado ever measured.",
 "Safe spot? The North Pole! The ground there barely moves. Bolto just... wobbles.",
 "Then Earth spins again... and everything flies the other way. Yeah... no.",
 "Please, Earth, keep spinning. What should Bolto break next? Follow for more!",
]
CAP = [
 "Earth hits the brakes. For 1 second. Bad day for Bolto.",
 "The equator is already spinning at about 1,670 km/h!",
 "You don't feel it. You move with it, like sipping juice on a smooth plane.",
 "Earth stops. Bolto doesn't! He flies east, faster than sound!",
 "So does the air. Winds over 3 times faster than the strongest tornado ever measured.",
 "Safe spot? The North Pole! The ground there barely moves. Bolto just... wobbles.",
 "Then Earth spins again... and everything flies the other way. Yeah... no.",
 "Please, Earth, keep spinning. What should Bolto break next? Follow for more!",
]
KEY = {"brakes.", "1", "second.", "bad", "day", "spinning", "1,670", "km/h!", "equator", "already", "feel", "it.", "smooth", "plane.",
       "stops.", "doesn't!", "east,", "sound!", "air.", "3", "times", "tornado", "safe", "spot?", "north", "pole!", "barely",
       "wobbles.", "again...", "other", "way.", "yeah...", "no.", "keep", "spinning.", "next?", "more!"}
STILLS = [2.6, 2.0, 2.2, 1.6, 1.4, 4.8, 2.5, 4.2]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); BLUE = (110, 170, 240); ICE = (225, 240, 255)
OCEAN = (70, 120, 210); LAND = (90, 180, 100); LANDD = (60, 130, 74)
GRASS = (110, 170, 90); GRASSD = (80, 130, 70); ROAD = (90, 84, 100)
FLOOR = 1250

# ---------------- helpers ----------------
def globe(c, x, y, r, rot=0.0, ice=True):
    """Pixel Earth: ocean disc, continents sliding with rot (radians), ice caps."""
    c.ell(x, y, r, r, fill=OCEAN, w=8)
    for k, (lon, lat, s) in enumerate(((0.0, -0.25, 0.32), (0.9, 0.35, 0.22), (1.6, 0.15, 0.40), (2.5, -0.3, 0.26),
                                       (3.4, -0.05, 0.28), (4.1, 0.4, 0.2), (4.6, 0.3, 0.22), (5.5, -0.2, 0.3))):
        a = lon + rot
        cx = x + r * 0.8 * math.sin(a); vis = math.cos(a)
        if vis < 0.1: continue
        rw = r * s * vis; rh = r * s * 0.8
        cy = y + r * lat
        c.ell(cx, cy, rw, rh, fill=LAND, w=5)
        c.ell(cx + rw * 0.3, cy + rh * 0.4, rw * 0.5, rh * 0.45, fill=LAND, w=0)
        c.ell(cx - rw * 0.2, cy - rh * 0.1, rw * 0.3, rh * 0.25, fill=LANDD, w=0)
    if ice:
        c.ell(x, y - r * 0.9, r * 0.42, r * 0.14, fill=ICE, w=0)
        c.ell(x, y + r * 0.9, r * 0.42, r * 0.14, fill=ICE, w=0)
    c.ell(x, y, r, r, fill=None, ol=INK, w=8)

def gauge(c, x, y, f, label, sub="KM/H", col=RED):
    """Speedometer: half dial, needle at f (0..1), big digits under it."""
    c.ell(x, y, 230, 230, fill=(40, 36, 60), w=8)
    for k in range(9):
        a = math.pi + k / 8 * math.pi
        c.line([(x + 190 * math.cos(a), y + 190 * math.sin(a)), (x + 215 * math.cos(a), y + 215 * math.sin(a))],
               fill=(255, 255, 255) if k < 6 else RED, w=8)
    a = math.pi + min(1.05, f) * math.pi
    c.line([(x, y), (x + 170 * math.cos(a), y + 170 * math.sin(a))], fill=col, w=14)
    c.ell(x, y, 26, 26, fill=YEL, w=6)
    c.text(label, x, y + 90, 50, fill=YEL, sw=8)
    c.text(sub, x, y + 160, 34, fill=(255, 255, 255), sw=6)

def field(c, t, scroll=0.0, y=FLOOR):
    """Grass floor with a road and fence posts that scroll with `scroll` (logical px)."""
    c.rect(-10, y, W + 10, px.H + 10, fill=GRASS, w=6)
    c.rect(-10, y + 70, W + 10, y + 150, fill=ROAD, w=5)
    for k in range(-1, 9):
        x = (k * 160 - scroll) % 1440 - 180
        c.rect(x, y + 104, x + 80, y + 116, fill=YEL, w=0)
    for k in range(-1, 8):
        x = (k * 200 - scroll * 0.9) % 1400 - 160
        c.rect(x - 10, y - 90, x + 10, y, fill=(150, 100, 70), w=5)
    c.line([(-10, y - 70), (W + 10, y - 70)], fill=(150, 100, 70), w=8)

def speed_lines(c, t, y0, y1, n=8, d=1, col=(255, 255, 255)):
    rnd = random.Random(7)
    for k in range(n):
        y = rnd.uniform(y0, y1); ln = rnd.uniform(120, 260)
        x = (rnd.uniform(0, W) - d * t * 2200) % (W + 400) - 200
        c.line([(x, y), (x + ln, y)], fill=col, w=6)

def house(c, x, y, s=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(dx, dy): return (x + (dx * ca - dy * sa) * s, y + (dx * sa + dy * ca) * s)
    c.poly([R(-70, 0), R(70, 0), R(70, -110), R(-70, -110)], fill=(240, 220, 190), w=6)
    c.poly([R(-90, -110), R(90, -110), R(0, -190)], fill=(200, 80, 70), w=6)
    c.poly([R(-20, 0), R(20, 0), R(20, -60), R(-20, -60)], fill=(130, 90, 70), w=4)

def cow(c, x, y, s=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(dx, dy): return (x + (dx * ca - dy * sa) * s, y + (dx * sa + dy * ca) * s)
    c.poly([R(-60, -30), R(60, -30), R(60, 30), R(-60, 30)], fill=(250, 250, 250), w=6)
    c.poly([R(-20, -30), R(20, -30), R(10, 10), R(-30, 0)], fill=INK, w=0)
    c.poly([R(60, -50), R(100, -50), R(100, -10), R(60, -10)], fill=(250, 250, 250), w=6)
    for lx in (-45, 35): c.line([R(lx, 30), R(lx, 60)], fill=INK, w=8)

def tree(c, x, y, lean=0.0):
    c.line([(x, y), (x + lean * 40, y - 150)], fill=(120, 80, 60), w=18)
    c.ell(x + lean * 120, y - 210, 90 + 30 * abs(lean), 70, fill=(70, 150, 80), w=6)

def tornado(c, x, y, h, t, col=(170, 170, 190)):
    for k in range(7):
        f = k / 6
        w_ = lerp(30, 150, f) * h / 400
        yy = y - f * h
        off = 18 * math.sin(t * 8 + k)
        c.ell(x + off, yy, w_, 22 * h / 400, fill=col, w=5)

def snow_floor(c, y=FLOOR):
    c.rect(-10, y, W + 10, px.H + 10, fill=ICE, w=6)
    c.poly([(-10, y), (-10, y - 60), (180, y - 130), (380, y - 40), (600, y - 20), (820, y - 110), (1090, y - 50), (1090, y)], fill=(245, 250, 255), w=6)
    rnd = random.Random(2)
    for i in range(10):
        x = rnd.uniform(0, W); yy = rnd.uniform(y + 40, px.H - 40)
        c.arc(x, yy, 40, 10, 200, 340, fill=(170, 200, 230), w=6)

def pole_sign(c, x, y):
    c.rect(x - 14, y - 330, x + 14, y, fill=(255, 255, 255), w=6)
    for k in range(5): c.rect(x - 14, y - 320 + k * 64, x + 14, y - 288 + k * 64, fill=RED, w=0)
    c.ell(x, y - 340, 30, 30, fill=YEL, w=6)
    c.rect(x + 24, y - 300, x + 300, y - 220, fill=(255, 255, 255), w=6, r=10)
    c.text("N.POLE", x + 162, y - 258, 26, fill=INK, sw=0)

def flying(c, t, items, d=1):
    """Debris crossing the screen: d=1 to the right (east), -1 to the left."""
    for k, (kind, y0, sp, ph) in enumerate(items):
        x = (ph * W + d * t * sp) % (W + 500) - 250
        if d < 0: x = W - x
        ang = t * 6 * d + k
        if kind == "cow": cow(c, x, y0, 0.9, ang)
        elif kind == "house": house(c, x, y0, 0.8, ang)
        else: c.rect(x - 30, y0 - 30, x + 30, y0 + 30, fill=(200, 150, 90), w=6)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: a giant brake pedal stomps, Earth grinds to a halt with sparks, Bolto on top of the planet
    c = sky(t, sunx=880, suny=1200)
    stop = min(1, t / 1.4)
    rot = 3.0 * (1 - (1 - stop) ** 2)  # decelerating spin
    shake = 10 * math.sin(t * 70) if t < 1.6 else 0
    gx, gy, r = 540 + shake, 1110, 290
    globe(c, gx, gy, r, rot)
    # sparks at the "brake" (left edge of globe)
    if t < 1.7:
        rnd = random.Random(int(t * 20))
        for k in range(10):
            a = rnd.uniform(0, 1)
            sx_ = gx - r * 0.7 - 40 - 160 * a; sy_ = gy + r * 0.7 - 160 * a + rnd.uniform(-60, 60)
            c.rect(sx_, sy_, sx_ + 16, sy_ + 16, fill=YEL, w=0)
        c.text("SCREECH!", 540, 420, 64 * (1 + 0.05 * math.sin(t * 30)), fill=YEL, sw=10)
    # STOP sign pops
    p = back(t / 0.35)
    if p > 0:
        c.rect(540 - 320 * p, 160, 540 + 320 * p, 320, fill=RED, w=8, r=30)
        if p > 0.6: c.text("EARTH STOPS!", 540, 242, 58, sw=0)
    # Bolto standing on top of the globe, surprised
    bolto(c, gx, gy - r + 6, 1, mouth="o" if t > 0.8 else "smile", blink=0.4 < t < 0.5, look=1 if t > 1.8 else 0)
    if t > 1.9:
        c.text("UH-OH!", gx + 250, gy - r - 150, 46, fill=(255, 255, 255), sw=8)
    if t > 2.4:
        c.text("1 SECOND", 540, 420, 52 * back((t - 2.4) / 0.3), fill=YEL, sw=9)
    caption(c, CAP[0], dur, t, y=1520); return c.out()

def s2(t, dur):  # the ground is already zooming: road and fence scroll by, Bolto chill, gauge climbs to 1,670
    c = sky(t, sunx=860, suny=1200)
    field(c, t, scroll=t * 900)
    f = ease(t / 2.4)
    gauge(c, 540, 690, f * 0.9, f"{int(1670 * f):,}")
    title(c, t, "RIGHT NOW", y=230, col=(255, 140, 80), fg=(255, 255, 255))
    bolto(c, 300, FLOOR, 1, mouth="smile", blink=int(t * 2) % 4 == 0)
    if t > 2.6:
        c.text("ZOOM!", 800, 1000, 60, fill=YEL, sw=9)
        speed_lines(c, t, 1020, 1200, n=6, d=1)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # plane cabin: clouds whoosh past the window, Bolto sips juice, not a drop spills
    c = C(px.SKY)
    stars(c, t)
    # cabin wall
    c.rect(-10, 300, W + 10, FLOOR, fill=(225, 215, 230), w=8)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(120, 100, 140), w=6)
    for k in range(int(W / 60) + 1): c.rect(k * 60, FLOOR + 10, k * 60 + 30, FLOOR + 40, fill=(140, 120, 160), w=0)
    # windows with moving clouds
    for wx in (230, 540, 850):
        c.rect(wx - 110, 450, wx + 110, 720, fill=(250, 170, 130), w=8, r=60)
        for k in range(3):
            cx = (wx + 200 - ((t * 500 + k * 140) % 420))
            if wx - 90 < cx < wx + 90: c.ell(cx, 520 + k * 70, 40, 22, fill=(255, 230, 230), w=0)
        c.rect(wx - 110, 450, wx + 110, 720, fill=None, ol=INK, w=8, r=60)
    c.text("SPEED: 900 KM/H", 540, 380, 34, fill=INK, sw=0)
    bolto(c, 420, FLOOR, 1, mouth="smile", wink=1.4 < t < 2.2)
    # juice cup in hand, level stays flat
    cx, cy = 520, FLOOR - 140
    c.rect(cx - 30, cy - 70, cx + 30, cy, fill=(255, 255, 255), w=6)
    c.rect(cx - 24, cy - 56, cx + 24, cy - 6, fill=(255, 160, 40), w=0)
    c.line([(cx + 10, cy - 70), (cx + 24, cy - 110)], fill=(255, 120, 150), w=8)
    if t > 0.8: c.text("SLURP", 640, 960, 40, fill=YEL, sw=8)
    if t > 1.6: check(c, t - 1.6, x=720, y=1060)
    if t > 1.8: c.text("NO SPILL!", 830, 860, 40, fill=GRN, sw=8)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # the stop: ground freezes, Bolto launched east past the camera, sonic boom ring, gauge "> SOUND"
    c = sky(t, sunx=860, suny=1200)
    field(c, t, scroll=0)
    if t < 0.9:
        title(c, t, "STOP!", y=230, col=RED, fg=(255, 255, 255))
        bolto(c, 300, FLOOR, 1, mouth="o")
        c.text("?!", 300, 900, 60, fill=YEL, sw=9)
    else:
        u = t - 0.9
        title(c, u, "HE DOESN'T!", y=230, col=(140, 110, 220), fg=(255, 255, 255))
        # Bolto flies to the right in a loop across the screen with speed lines
        x = (300 + u * 900) % (W + 400) - 200 if u < 3.5 else 540
        y = FLOOR - 120 - 140 * math.sin(min(1, u / 0.6) * math.pi / 2)
        speed_lines(c, u, y - 260, y + 10, n=7, d=1)
        for k in range(4):  # trail
            c.line([(x - 140 - k * 60, y - 240 + k * 70), (x - 80 - k * 60, y - 240 + k * 70)], fill=YEL, w=8)
        bolto(c, x, y, 1, mouth="o", blink=False)
        if u > 0.6:
            rr = 80 + ((u - 0.6) * 600) % 500
            c.ell(x - 80, y - 140, rr, rr * 0.8, fill=None, ol=(255, 255, 255), w=6)
            c.text("BOOM!", 540, 560, 70, fill=YEL, sw=10)
        if u > 1.3:
            c.rect(140, 380, 940, 470, fill=(30, 30, 46), w=6, r=16)
            c.text("> SPEED OF SOUND", 540, 427, 36, fill=(120, 255, 140), sw=0)
        c.text("EAST →", 880, 680, 44, fill=(255, 255, 255), sw=8)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # winds: trees bend, cows and houses fly; then bar chart tornado 486 vs Earth-stop wind 1,670
    c = sky(t, sunx=860, suny=1200, clouds=False)
    field(c, t, scroll=0)
    if t < 2.0:
        title(c, t, "MEGA WIND", y=230, col=(90, 170, 230), fg=(255, 255, 255))
        for k, x in enumerate((140, 560, 940)): tree(c, x, FLOOR, lean=1.4 + 0.2 * math.sin(t * 20 + k))
        flying(c, t, [("cow", 700, 1500, 0.1), ("house", 980, 1200, 0.5), ("box", 560, 1800, 0.8)], d=1)
        speed_lines(c, t, 420, 1200, n=12, d=1)
        bolto(c, 420 + 6 * math.sin(t * 40), FLOOR, 1, mouth="o", blink=int(t * 4) % 2 == 0)
        c.text("WHOOSH", 540, 760, 56, fill=YEL, sw=9)
    else:
        u = t - 2.0
        title(c, u, "WIND x3", y=230, col=(90, 170, 230), fg=(255, 255, 255))
        # bar chart sitting on the ground
        g = ease(u / 1.0)
        b1 = 290 * g; b2 = 1000 * ease((u - 0.6) / 1.2) * 0.75
        c.rect(150, FLOOR - b1, 400, FLOOR, fill=(170, 170, 190), w=7)
        tornado(c, 275, FLOOR - b1 - 20, 220, t)
        c.text("486", 275, FLOOR - b1 - 290, 48, fill=(255, 255, 255), sw=8)
        if b1 > 200:
            c.text("TOR-", 275, FLOOR - b1 + 60, 34, fill=INK, sw=0)
            c.text("NADO", 275, FLOOR - b1 + 110, 34, fill=INK, sw=0)
        if b2 > 1:
            c.rect(620, FLOOR - b2, 920, FLOOR, fill=RED, w=7)
            c.text("1,670", 770, max(380, FLOOR - b2 - 50), 48, fill=YEL, sw=8)
            if b2 > 200:
                c.text("EARTH", 770, FLOOR - b2 + 60, 34, fill=(255, 255, 255), sw=6)
                c.text("STOPS", 770, FLOOR - b2 + 110, 34, fill=(255, 255, 255), sw=6)
        bolto(c, 470, FLOOR, 0.7 if False else 1, mouth="o", look=1, blink=int(u * 3) % 3 == 0)
    caption(c, CAP[4], dur, t, y=1520); return c.out()

def s6(t, dur):  # North Pole: snow, striped pole, polar view globe; Bolto barely wobbles, thumbs up
    c = sky(t, sunx=880, suny=1220)
    snow_floor(c)
    title(c, t, "NORTH POLE", y=230, col=(70, 140, 220), fg=(255, 255, 255))
    pole_sign(c, 760, FLOOR)
    # little speed card: equator vs pole
    if t > 1.0:
        q = back((t - 1.0) / 0.3)
        c.rect(540 - 380 * q, 380, 540 + 380 * q, 560, fill=(255, 255, 255), w=7, r=24)
        if q > 0.8:
            c.text("EQUATOR: 1,670", 540, 435, 38, fill=RED, sw=0)
            c.text("POLE: ~0", 540, 505, 42, fill=GRN, sw=0)
    wob = 10 * math.sin(t * 8) if t > 2.2 else 0
    bolto(c, 400 + wob, FLOOR, 1, mouth="grin" if t > 2.6 else "smile", blink=0.6 < t < 0.7)
    if t > 2.2: c.text("WOBBLE", 400, 900, 44, fill=YEL, sw=8)
    if t > 2.8: check(c, t - 2.8, x=120, y=760)
    for k in range(10):  # falling snow
        rnd = random.Random(k)
        x = (rnd.uniform(0, W) + 20 * math.sin(t * 2 + k)) % W; y = (rnd.uniform(0, 1250) + t * 120) % 1260
        c.rect(x - 5, y - 5, x + 5, y + 5, fill=(255, 255, 255), w=0)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # restart: globe jolts back into spin, debris flies WEST now; Bolto hugs the pole, deadpan "YEAH... NO."
    c = sky(t, sunx=880, suny=1220, clouds=False)
    snow_floor(c)
    if t < 1.2:
        title(c, t, "SPIN AGAIN!", y=230, col=GRN, fg=(255, 255, 255))
        globe(c, 540, 680, 230, rot=-t * 6)
        for k in range(3): c.arc(540, 680, 290 + k * 20, 290 + k * 20, 200 + k * 30, 280 + k * 30, fill=YEL, w=8)
        bolto(c, 400, FLOOR, 1, mouth="o")
        pole_sign(c, 760, FLOOR)
    else:
        u = t - 1.2
        title(c, u, "← THE OTHER WAY", y=230, col=(255, 140, 80), fg=(255, 255, 255))
        speed_lines(c, u, 420, 1200, n=12, d=-1)
        flying(c, u, [("cow", 640, 1400, 0.3), ("house", 900, 1100, 0.7), ("box", 500, 1700, 0.1), ("box", 1100, 1500, 0.55)], d=-1)
        pole_sign(c, 640, FLOOR)
        # Bolto clinging to the pole, body stretched sideways by the wind (feet still down on the snow)
        bolto(c, 560 + 6 * math.sin(u * 30), FLOOR, 1, mouth="o", blink=int(u * 4) % 2 == 0)
        if u > 1.6:
            q = back((u - 1.6) / 0.3)
            c.rect(540 - 340 * q, 380, 540 + 340 * q, 520, fill=YEL, w=8, r=30)
            if q > 0.7: c.text("YEAH... NO.", 540, 452, 56, fill=INK, sw=0)
    caption(c, CAP[6], dur, t, y=1520); return c.out()

def s8(t, dur):  # Bolto hugs a spinning globe "KEEP SPINNING!" with hearts, then outro
    if t < 2.4:
        c = sky(t, sunx=540, suny=1220)
        field(c, t, scroll=t * 200)
        globe(c, 640, 980, 230, rot=t * 2)
        bolto(c, 330, FLOOR, 1, mouth="grin", wink=t > 1.2)
        q = back(t / 0.35)
        c.rect(540 - 400 * q, 170, 540 + 400 * q, 310, fill=GRN, w=8, r=30)
        if q > 0.7: c.text("KEEP SPINNING!", 540, 242, 52, sw=0)
        for k in range(4):
            a = (t * 0.8 + k / 4) % 1
            hx = 520 + 120 * math.sin(k * 2 + t * 3); hy = 780 - 260 * a
            c.text("♥", hx, hy, 50, fill=(255, 100, 140), sw=6)
        caption(c, CAP[7], dur, t, y=1480); return c.out()
    return _outro(t, dur)

def _outro(t, dur):
    """Standard outro look, caption timing kept relative to the whole line."""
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
    # s1: tire screech (falling noisy tone), grinding rumble, sparks crackle, uh-oh boing
    put(L.tone(2400, 900, 1.4, 1.2) * 0.25, S[0] + 0.05, 0.7)
    put(L.lp(rng.standard_normal(int(1.5 * L.SR)), 4) * 0.25, S[0] + 0.05, 0.7)
    put(L.rumble(1.6), S[0] + 0.1, 0.9)
    for k in range(6): put(L.crack(), S[0] + 0.2 + k * 0.22, 0.3)
    put(L.thump(), S[0] + 1.5, 1.0)
    put(L.tone(700, 300, 0.4, 0.3) * 0.4, S[0] + 1.9, 1.0)
    put(L.sq(1500, 0.05, 0.2), S[0] + 2.4, 0.7)
    # s2: gauge ticking up, engine whoosh, ZOOM
    for k in range(10): put(L.sq(600 + k * 90, 0.04, 0.12), S[1] + 0.2 + k * 0.22, 0.6)
    put(L.rise(2.2), S[1] + 0.2, 0.6); put(L.whoosh(0.6), S[1] + 2.6, 0.9); put(L.ding(), S[1] + 2.5, 0.5)
    # s3: plane hum, slurp, ding-dong cabin chime, success
    put(L.lp(rng.standard_normal(int(durs[2] * L.SR)), 30) * 0.3, S[2], 0.5)
    put(L.lp(rng.standard_normal(int(0.6 * L.SR)), 12) * 0.5, S[2] + 0.8, 0.7)
    put(L.seq([880, 698], 0.35, 0.18), S[2] + 0.1, 0.6)
    put(L.coin(), S[2] + 1.6, 0.6)
    # s4: brake thump, launch jump, whoosh, sonic BOOM, rising whistle
    put(L.thump(), S[3] + 0.05, 1.0); put(L.sq(140, 0.3, 0.3, 0.2), S[3] + 0.1, 0.8)
    put(L.jump(), S[3] + 0.9, 0.9); put(L.whoosh(0.7), S[3] + 1.0, 1.0)
    put(L.boom(), S[3] + 1.5, 1.0); put(L.tone(600, 1800, 1.0, 0.8) * 0.3, S[3] + 1.6, 0.7)
    put(L.whoosh(0.5), S[3] + 2.6, 0.8)
    # s5: howling wind, moo-ish low tones, crashes, bar grows, alarm
    put(L.wind(min(2.2, durs[4])), S[4], 1.0); put(L.wind(min(2.2, durs[4])), S[4] + 0.2, 0.7)
    put(L.tone(220, 160, 0.5, 0.4) * 0.5, S[4] + 0.6, 0.7)
    put(L.crack(), S[4] + 1.0, 0.6); put(L.thump(), S[4] + 1.4, 0.7)
    put(L.rise(1.0), S[4] + 2.0, 0.6); put(L.rise(1.4), S[4] + 2.6, 0.7)
    put(L.sq(988, 0.12, 0.2), S[4] + 4.0, 0.6); put(L.sq(988, 0.12, 0.2), S[4] + 4.25, 0.6)
    # s6: snowy chime, card pop, wobble boings, success
    put(L.chime(), S[5] + 0.1, 0.6); put(L.pop(), S[5] + 1.0, 0.8)
    for k in range(4): put(L.tone(400, 600, 0.12, 0.08) * 0.4, S[5] + 2.2 + k * 0.2, 0.6)
    put(L.powerup(), S[5] + 2.8, 0.7)
    # s7: spin-up whirr, giant whoosh, debris crashes, sad trombone-ish notes
    put(L.tone(200, 1200, 1.1, 1.0) * 0.3, S[6] + 0.05, 0.8)
    put(L.wind(max(0.5, durs[6] - 1.2)), S[6] + 1.2, 1.0); put(L.whoosh(0.8), S[6] + 1.2, 1.0)
    for k in range(3): put(L.thump(), S[6] + 1.6 + k * 0.4, 0.6); put(L.crack(), S[6] + 1.7 + k * 0.4, 0.4)
    put(L.seq([330, 311, 294, 262], 0.18, 0.18), S[6] + 2.8, 0.7)
    # s8: happy jingle, heart pops
    put(L.seq([523, 659, 784, 1047], 0.1, 0.2), S[7] + 0.1, 0.9)
    for k in range(3): put(L.bubble(), S[7] + 0.5 + k * 0.4, 0.7)
