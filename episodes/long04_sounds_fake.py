"""Long video 04: 3 Real Moments in History That Sound Fake (WEIRD HISTORY story collection, widescreen).
Story 1: the dancing plague of Strasbourg (July-Sept 1518, Frau Troffea, 30+ in a week, up to 400, doctors blamed
"hot blood", stage + musicians + professional dancers, ended at a mountain shrine in September; 1374 Rhine outbreak).
Story 2: Mike the headless chicken (Fruita, Colorado, 10 Sept 1945, Lloyd & Clara Olsen, mother-in-law who liked the
neck, eyedropper, ~2.5 lb -> almost 8 lb, University of Utah, brain stem + blood clot, 25-cent sideshow, valued at
$10,000, 18 months, choked in a Phoenix motel in 1947, yearly festival in Fruita).
Story 3: Jack the baboon signalman (James "Jumper" Wide, lost both legs below the knee, bought Jack in 1881 after seeing
him drive an ox cart at a market, trolley half a mile, whistle code, passenger complaint, tested, hired, 20 cents a day,
9 years, "never made a mistake" (told as "the story goes"), died 1890 of tuberculosis, skull at the Albany Museum).
Real people appear only as generic pixel characters (no likeness). No religious figures are shown (the shrine is a small
stone hut far away). Musicians are drawn, but the soundtrack has no music, only SFX.
Facts checked on: britannica.com (dancing plague 1518), history.com (dancing plague), britannica.com + smithsonianmag.com
+ guinnessworldrecords.com + mentalfloss.com (Mike), en.wikipedia.org + mentalfloss.com (Jack the baboon).
"""
import math, random
from pxw import C, W, INK, ground, cloud, sun, stars, ease, back, lerp, clamp, caption, BG6
from scenes_wide import sky, big_text
from rig import bolto_anim, hop
from people import person
from props import door, doorway, chicken, baboon, steam_loco, rail_track

WIDE = True
_rect0 = C.rect
def _rect_safe(self, x0, y0, x1, y1, fill=None, ol=INK, w=6, r=0):
    """Guard against tiny rounded rects (PIL refuses a radius bigger than the box)."""
    if x1 < x0: x0, x1 = x1, x0
    if y1 < y0: y0, y1 = y1, y0
    if x1 - x0 < 1 or y1 - y0 < 1: return
    r = max(0, min(r, (x1 - x0) / 2 - 6, (y1 - y0) / 2 - 6))
    _rect0(self, x0, y0, x1, y1, fill=fill, ol=ol, w=w, r=r)
C.rect = _rect_safe
OUT = "bolto_long_04_sounds_fake"
GY = 880
Y, R, G, B, WHITE, DARK = (255, 214, 64), (230, 60, 60), (70, 200, 90), (90, 150, 240), (250, 250, 250), (24, 18, 40)
WOOD, WOODD, METAL, GREY = (170, 110, 60), (130, 80, 46), (190, 190, 205), (120, 120, 140)
COBBLE = (150, 140, 130); GRASS = (110, 160, 90); DIRT = (196, 160, 110)
TROFFEA = dict(shirt=(170, 70, 90), pants=(120, 50, 70), hair=(110, 70, 40), style="long")
LLOYD = dict(shirt=(90, 130, 190), pants=(70, 90, 140), hair=(150, 100, 60), style="cap")
CLARA = dict(shirt=(240, 200, 120), pants=(150, 110, 70), hair=(120, 70, 40), style="long")
WIDE_ = dict(shirt=(60, 70, 110), hair=(90, 60, 40), style="cap")
FOLK = [dict(shirt=(90, 140, 90), hair=(60, 40, 30)), dict(shirt=(200, 140, 70), hair=(200, 200, 205), style="bald"),
        dict(shirt=(110, 110, 170), hair=(150, 90, 50), style="long"), dict(shirt=(190, 90, 70), hair=(40, 32, 30)),
        dict(shirt=(230, 220, 190), hair=(230, 190, 90), style="long"), dict(shirt=(120, 80, 60), hair=(80, 60, 50))]

def shade(col, k): return tuple(max(0, min(255, int(v * k))) for v in col)
def seq(t, d, poses):
    return poses[min(len(poses) - 1, int(t / max(0.01, d) * len(poses)))]

def pill(c, txt, t, x=960, y=110, col=Y, fg=INK):
    p = back(t / 0.3)
    if p <= 0: return
    w_ = 48 * len(txt) + 80
    c.rect(x - w_ / 2 * p, y - 50, x + w_ / 2 * p, y + 50, fill=col, w=7, r=24)
    if p > 0.7: c.text(txt, x, y, 48, fill=fg, sw=0)
def tag(c, txt, x, y, col=Y, t=1.0):
    p = back(t / 0.25)
    if p > 0.05: c.text(txt, x, y, 48 * min(1, p) if p < 0.6 else 48, fill=col, sw=7)
def bubble(c, txt, x, y, t, tail_x=None, sz=48, col=WHITE, fg=INK):
    p = back(t / 0.3)
    if p <= 0.05: return
    w_ = c.tw(txt, sz) + 70; h = sz + 50
    c.rect(x - w_ / 2 * p, y - h / 2 * p, x + w_ / 2 * p, y + h / 2 * p, fill=col, w=7, r=24)
    if tail_x is not None and p > 0.8: c.poly([(x - 20, y + h / 2 - 4), (x + 20, y + h / 2 - 4), (tail_x, y + h / 2 + 50)], fill=col, w=6); c.rect(x - 18, y + h / 2 - 10, x + 18, y + h / 2 + 2, fill=col, w=0)
    if p > 0.8: c.text(txt, x, y, sz, fill=fg, sw=0)

WIPE = [(x, y, random.Random(x * 31 + y).random()) for x in range(0, 1920, 120) for y in range(0, 1080, 120)]
def wipe_in(c, t, dur=0.45):
    if t >= dur: return
    for x, y, r in WIPE:
        if r > t / dur: c.rect(x, y, x + 120, y + 120, fill=DARK, w=0)

def dancer(c, x, t, k=0, s=1.0, tired=0.0, floor=GY, **look):
    """A townsperson who can't stop dancing: hops, kicks, flails. tired 0..1 slows and lowers the hops."""
    ph = t * (2.4 - 1.2 * tired) + k * 0.37
    j = abs(math.sin(ph * math.pi)) * (1 - 0.8 * tired)
    arms = ["up", "flail", ((150, 30), (40, 90)), ((40, 90), (150, 30))][int(ph + k) % 4]
    person(c, x + 14 * math.sin(ph * 1.3) * s, floor - 46 * s * j, t, s=s, walk=ph, arms=arms, mouth="o" if tired < 0.5 else "line", **look)
def lying(c, x, floor, col=(170, 70, 90), hair=(110, 70, 40), s=1.0, zz=None):
    """Someone flat on the ground (collapsed / asleep), head on the left."""
    k = s
    c.rect(x - 60 * k, floor - 44 * k, x + 80 * k, floor - 4 * k, fill=col, w=5, r=10 * k)
    c.rect(x + 80 * k, floor - 34 * k, x + 150 * k, floor - 4 * k, fill=shade(col, 0.7), w=5)
    c.rect(x + 146 * k, floor - 34 * k, x + 166 * k, floor - 2 * k, fill=(30, 30, 40), w=4)
    c.ell(x - 92 * k, floor - 34 * k, 34 * k, 32 * k, fill=(238, 188, 148), w=5)
    c.rect(x - 128 * k, floor - 70 * k, x - 80 * k, floor - 20 * k, fill=hair, w=4, r=10 * k)
    c.rect(x - 104 * k, floor - 40 * k, x - 92 * k, floor - 36 * k, fill=INK, w=0)
    if zz is not None:
        for i in range(3):
            u = (zz * 0.8 + i / 3) % 1
            c.text("Z", x - 80 * k + 60 * u, floor - 110 * k - 120 * u, int(32 + 24 * u), fill=WHITE, sw=5)

# ---------------- backgrounds ----------------
def town(t, kind="day", lit=False):
    """Strasbourg 1518: a row of half-timbered houses with steep roofs over a cobbled street."""
    c = sky(t, kind=kind)
    cols = [(236, 222, 190), (226, 200, 170), (240, 230, 206), (214, 190, 160), (232, 214, 182)]
    roofs = [(150, 70, 60), (120, 60, 56), (170, 90, 60), (130, 76, 64), (150, 70, 60)]
    for i, x0 in enumerate(range(-40, 1960, 400)):
        h = 430 + (i * 67) % 120; top = GY - 120 - h; wall = cols[i % 5]
        c.poly([(x0 - 14, top), (x0 + 190, top - 190), (x0 + 394, top)], fill=roofs[i % 5], w=7)
        c.rect(x0, top, x0 + 380, GY - 120, fill=wall, w=7)
        for fy in (top + 150, top + 300):
            c.line([(x0 + 6, fy), (x0 + 374, fy)], fill=(96, 60, 40), w=10)
        for fx in (x0 + 10, x0 + 190, x0 + 370):
            c.line([(fx, top + 6), (fx, GY - 126)], fill=(96, 60, 40), w=10)
        c.line([(x0 + 10, top + 150), (x0 + 190, top + 300)], fill=(96, 60, 40), w=8)
        c.line([(x0 + 370, top + 150), (x0 + 190, top + 300)], fill=(96, 60, 40), w=8)
        for wx in (x0 + 60, x0 + 250):
            for wy in (top + 40, top + 180):
                glow = lit and math.sin(t * 2 + wx * 0.01 + wy) > -0.6
                c.rect(wx, wy, wx + 70, wy + 80, fill=(255, 214, 120) if glow else ((60, 70, 110) if kind == "night" else (150, 190, 220)), w=6)
                c.line([(wx + 35, wy), (wx + 35, wy + 80)], fill=INK, w=4)
    c.rect(-10, GY - 120, 1930, GY, fill=(176, 164, 150), w=6)            # far pavement
    c.rect(-10, GY, 1930, 1090, fill=COBBLE if kind != "night" else (96, 92, 100), w=6)
    for row in range(4):
        for k in range(16):
            xx = k * 124 + (62 if row % 2 else 0); yy = GY + 26 + row * 46
            c.rect(xx, yy, xx + 100, yy + 30, fill=shade(COBBLE if kind != "night" else (96, 92, 100), 0.86), w=0, r=6)
    return c
def farm(t, kind="day"):
    c = sky(t, kind=kind); ground(c, GY, col=GRASS if kind != "dawn" else (96, 140, 86))
    c.rect(60, GY - 430, 520, GY, fill=(176, 56, 48), w=7)                    # barn
    c.poly([(30, GY - 430), (290, GY - 600), (550, GY - 430)], fill=(120, 40, 40), w=7)
    c.rect(200, GY - 260, 380, GY, fill=(140, 44, 40), w=6)
    c.line([(200, GY - 260), (380, GY)], fill=WHITE, w=8); c.line([(380, GY - 260), (200, GY)], fill=WHITE, w=8)
    c.rect(240, GY - 380, 340, GY - 310, fill=(250, 230, 170), w=6)
    for k in range(9):                                                        # fence
        fx = 640 + k * 150; c.rect(fx, GY - 130, fx + 24, GY, fill=(230, 220, 200), w=5)
    c.rect(620, GY - 110, 1940, GY - 90, fill=(230, 220, 200), w=5); c.rect(620, GY - 60, 1940, GY - 40, fill=(230, 220, 200), w=5)
    return c
def kitchen(t):
    c = C(BG6); c.rect(-10, -10, 1930, GY, fill=(232, 214, 176), w=0)
    for k in range(12): c.rect(k * 170, -10, k * 170 + 84, GY, fill=(222, 202, 162), w=0)
    c.rect(1180, 170, 1500, 460, fill=(150, 200, 245), w=0); c.rect(1180, 170, 1500, 460, fill=None, w=10, ol=WHITE)
    c.line([(1340, 170), (1340, 460)], fill=WHITE, w=10)
    cx = 1220 + (t * 25) % 200; c.ell(cx, 250, 46, 22, fill=WHITE, w=0)
    c.rect(-10, GY, 1930, 1090, fill=(150, 100, 70), w=6)
    for k in range(9): c.line([(k * 240 + 60, GY + 6), (k * 240 + 60, 1090)], fill=(124, 82, 58), w=6)
    return c
def railway(t, kind="day"):
    c = sky(t, kind=kind); ground(c, GY, col=(196, 170, 120)); return c
def signal_box(t, kind="day"):
    """Inside a little railway signal box: wooden walls, a big window onto the track, a row of levers."""
    c = C(BG6); c.rect(-10, -10, 1930, GY, fill=(160, 120, 80), w=0)
    for k in range(20): c.line([(k * 100, 0), (k * 100, GY)], fill=(140, 102, 66), w=6)
    skyc = {"day": (150, 200, 245), "golden": (250, 200, 140), "dusk": (90, 80, 140)}[kind]
    c.rect(500, 120, 1500, 470, fill=skyc, w=0)
    c.rect(500, 360, 1500, 470, fill=(196, 170, 120), w=0)
    c.rect(500, 400, 1500, 412, fill=(170, 170, 180), w=0)
    c.rect(500, 120, 1500, 470, fill=None, w=12, ol=(240, 236, 228))
    for wx in (750, 1000, 1250): c.line([(wx, 120), (wx, 470)], fill=(240, 236, 228), w=10)
    c.rect(480, 470, 1520, 500, fill=(240, 236, 228), w=6)
    c.rect(-10, GY, 1930, 1090, fill=(110, 80, 56), w=6)
    for k in range(9): c.line([(k * 240 + 60, GY + 6), (k * 240 + 60, 1090)], fill=(90, 64, 44), w=6)
    return c
def signal_post(c, x, ground_y, drop=0.0, s=1.0):
    """Railway semaphore signal: a post with an arm that drops (0 = horizontal = stop, 1 = lowered = go)."""
    k = s
    c.rect(x - 8 * k, ground_y - 300 * k, x + 8 * k, ground_y, fill=(230, 230, 230), w=5)
    a = math.radians(-40 * drop)
    ax, ay = x + 8 * k, ground_y - 270 * k
    pts = [(ax, ay - 12 * k), (ax + 110 * k * math.cos(a), ay - 12 * k - 110 * k * math.sin(a)),
           (ax + 110 * k * math.cos(a) + 24 * k * math.sin(a), ay + 12 * k - 110 * k * math.sin(a) + 0), (ax, ay + 12 * k)]
    c.poly(pts, fill=R, w=5)
    c.ell(x, ground_y - 270 * k, 10 * k, 10 * k, fill=(60, 60, 66), w=3)
    c.ell(x - 22 * k, ground_y - 240 * k, 12 * k, 12 * k, fill=G if drop > 0.5 else R, w=4)
def levers(c, x0, n, t, pulled=(), active=None, floor=GY):
    """Row of tall signal levers (handles at ~GY-330). pulled = indexes leaning back (towards the viewer's left)."""
    c.rect(x0 - 40, floor - 80, x0 + n * 90 + 10, floor, fill=(70, 70, 80), w=6)
    cols = [R, R, Y, B, R, G, Y, B]
    for i in range(n):
        bx = x0 + i * 90 + 10; lean = 1.0 if i in pulled else 0.0
        if active == i: lean = ease((t % 1.0) / 0.4) if isinstance(active, int) else lean
        top = (bx - 70 * lean, floor - 340 + 20 * lean)
        c.line([(bx, floor - 70), top], fill=INK, w=24); c.line([(bx, floor - 70), top], fill=cols[i % 8], w=12)
        c.rect(top[0] - 18, top[1] - 12, top[0] + 18, top[1] + 12, fill=(220, 220, 230), w=4)
def market(t):
    c = sky(t, kind="day"); ground(c, GY, col=(206, 176, 126))
    for i, (x0, col) in enumerate(((40, (220, 80, 70)), (560, (80, 140, 210)), (1120, (240, 190, 60)), (1640, (90, 170, 100)))):
        c.rect(x0 + 20, GY - 300, x0 + 36, GY, fill=WOODD, w=5); c.rect(x0 + 380, GY - 300, x0 + 396, GY, fill=WOODD, w=5)
        for k in range(6): c.rect(x0 + k * 70, GY - 360, x0 + k * 70 + 70, GY - 290, fill=col if k % 2 == 0 else WHITE, w=5)
        c.rect(x0, GY - 140, x0 + 420, GY - 110, fill=WOOD, w=6)
        for k in range(5):
            c.ell(x0 + 60 + k * 70, GY - 160, 26, 22, fill=[(240, 120, 60), (120, 200, 80), (230, 60, 60), (250, 210, 80), (170, 100, 200)][(k + i) % 5], w=4)
    return c
def dark(t):
    c = C(BG6); c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t); return c

# ---------------- STORY 1: THE DANCING PLAGUE ----------------
def s1_street(c, t, d):
    doorway(c, 640, GY - 120, w=150, h=250)
    out = d * 0.22; start = d * 0.38
    if t < out:
        pass
    x = lerp(640, 900, clamp((t - out) / (start - out)))
    if t < start:
        person(c, x, GY, t, walk=(x - 640) / 90 if t > out else None, arms="down", **TROFFEA) if t > out else None
    else:
        dancer(c, 900, t - start, 0, **TROFFEA)
        if t > start + 0.6: tag(c, "NO MUSIC?!", 900, 470, col=Y, t=t - start - 0.6)
    pill(c, "STRASBOURG, 1518", t - 0.3)
    if t > d * 0.3: pill(c, "FRAU TROFFEA", t - d * 0.3, x=900, y=210, col=WHITE)
    for i, (fx, fl) in enumerate(((260, True), (1250, False))):
        person(c, fx, GY, t, s=0.85, flip=fl, arms="cover" if t > start + 1 else "down", mouth="o" if t > start + 1 else "line", **FOLK[i])
    bolto_anim(c, 1650, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug", "cover"]), talk=True, mouth="o" if t > start + 1 else "smile", look=-1)
def s1_days(c, t, d):
    n = 1 + int(clamp(t / (d * 0.85)) * 5.99)
    cyc = (t / (d * 0.85) * 6) % 1
    if cyc > 0.62 and n < 6: lying(c, 760, GY, zz=t, **{"col": TROFFEA["shirt"], "hair": TROFFEA["hair"]})
    else: dancer(c, 860, t, 0, tired=0.3 + 0.1 * n / 6, **TROFFEA)
    if 0.62 < cyc < 0.7: c.shake(t, t - 0.01, dur=0.1, amp=10)
    c.rect(140, 150, 600, 290, fill=DARK, w=7, r=20); c.text(f"DAY {n}", 370, 222, 96, fill=Y if n >= 6 else WHITE, sw=0)
    if t > d * 0.55: tag(c, "OUCH. MY FEET.", 860, 480, col=WHITE, t=t - d * 0.55)
    bolto_anim(c, 1600, GY, t, arms=seq(t, d, ["talk", "shrug", "cover", "point_l"]), talk=True, mouth="o" if t > d * 0.5 else "smile", look=-1)
def s1_days_bg(t, d):
    cyc = (t / (d * 0.85) * 6) % 1
    return town(t, "night" if cyc > 0.5 else "day", lit=cyc > 0.5)
s1_days_bg._wd = True
def s1_spread(c, t, d):
    k = ease(clamp((t - d * 0.1) / (d * 0.6)))
    n = int(lerp(1, 400, k * k))
    rows = [(GY - 40, 0.55, 14), (GY + 20, 0.75, 9), (GY + 70, 0.95, 6)]
    shown = int(lerp(1, 29, k))
    idx = 0
    for ry, s, cnt in rows:
        for j in range(cnt):
            if idx >= shown: break
            x = 120 + j * (1300 / cnt) + (60 if ry == GY + 20 else 0)
            dancer(c, x, t, idx, s=s, floor=ry, **FOLK[idx % 6]); idx += 1
    c.rect(560, 150, 1100, 300, fill=DARK, w=7, r=20); c.text(f"{n}" if n < 400 else "400!", 830, 226, 96, fill=Y if n >= 30 else WHITE, sw=0)
    if t > d * 0.75: pill(c, "BY AUGUST", t - d * 0.75, x=830, y=380, col=WHITE)
    late = d * 0.72
    if t > late:
        dy, sq, st = hop(t, late + 0.2 + 0.7 * int((t - late - 0.2) / 0.7) if t > late + 0.2 else late + 0.2, air=0.5, h=120)
        bolto_anim(c, 1700, GY - dy, t, squash=sq, arms="flail", jump=1.0 if st == "air" else 0, talk=True, mouth="o", look=-1)
    else:
        bolto_anim(c, 1700, GY, t, arms=seq(t, late, ["talk", "point_l", "shrug"]), talk=True, look=-1)
def s1_doctors(c, t, d):
    for i, x in enumerate((180, 1200)): dancer(c, x, t, i + 3, s=0.7, floor=GY - 40, **FOLK[i + 2])
    for i, x in enumerate((560, 820)):
        person(c, x, GY, t, shirt=(40, 40, 50), pants=(40, 40, 50), hair=(160, 160, 170), flip=i == 1, arms=seq(t + i, d, ["talk", "point", "hips"]), talk=(t % 2.4 < 1.2) == (i == 0))
        c.rect(x - 34, GY - 330, x + 34, GY - 280, fill=(40, 40, 50), w=5); c.rect(x - 50, GY - 284, x + 50, GY - 272, fill=(40, 40, 50), w=5)
    a = d * 0.25; b = d * 0.5
    if t > a:
        p = back((t - a) / 0.4)
        c.rect(690 - 230 * p, 170, 690 + 230 * p, 330, fill=(245, 230, 190), w=7, r=10)
        c.rect(690 - 250 * p, 160, 690 - 220 * p, 340, fill=(220, 200, 150), w=6, r=10); c.rect(690 + 220 * p, 160, 690 + 250 * p, 340, fill=(220, 200, 150), w=6, r=10)
        if p > 0.8: c.text("HOT BLOOD", 690, 250, 48, fill=R, sw=0)
    if t > b:
        big_text(c, "MORE DANCING!", 960, 470, 96, t - b)
        c.shake(t, b, dur=0.3, amp=14, zoom=1.2 if b < t < b + 1.6 else 1.0, fx=900, fy=400)
    bolto_anim(c, 1650, GY, t, arms="talk" if t < b else seq(t - b, d - b, ["shrug", "cover", "hips"]), talk=True, mouth="o" if b < t < b + 1.5 else "smile", look=-1)
def stage_deck(c, x0, x1, top):
    for lx in (x0 + 30, (x0 + x1) / 2, x1 - 50): c.rect(lx, top, lx + 24, GY, fill=WOODD, w=5)
    c.rect(x0, top - 30, x1, top + 6, fill=WOOD, w=7)
    for k in range(int((x1 - x0) / 80)): c.line([(x0 + 40 + k * 80, top - 28), (x0 + 40 + k * 80, top + 4)], fill=WOODD, w=4)
def drum(c, x, base, t, hit):
    c.rect(x - 60, base - 110, x + 60, base, fill=(200, 60, 50), w=6, r=10); c.ell(x, base - 110, 60, 18, fill=(240, 230, 210), w=6)
    for k in range(4): c.line([(x - 60 + k * 40, base - 100), (x - 40 + k * 40, base - 10)], fill=(240, 210, 120), w=4)
    a = 0.6 * abs(math.sin(t * 8)) if hit else 0
    c.line([(x + 30, base - 120), (x + 90, base - 170 - 30 * a)], fill=WOODD, w=8)
def horn(c, x, y, t):
    c.line([(x, y), (x + 120, y - 10)], fill=(220, 180, 70), w=14); c.poly([(x + 110, y - 34), (x + 170, y - 60), (x + 170, y + 40), (x + 110, y + 14)], fill=(240, 200, 80), w=5)
def s1_stage(c, t, d):
    build = clamp(t / (d * 0.2)); top = GY - 140
    if build < 1:
        for k in range(int(build * 6)): c.rect(380 + k * 160, GY - 20 - 30 * k % 60, 500 + k * 160, GY, fill=WOOD, w=5)
    else:
        stage_deck(c, 340, 1260, top)
        for i in range(5): dancer(c, 420 + i * 190, t, i, s=0.8, floor=top - 30, **FOLK[i])
    c.shake(t, d * 0.2, dur=0.3, amp=16)
    if t > d * 0.3:
        person(c, 160, GY, t, s=0.8, arms=((60, 80), (60, 80)), **FOLK[5]); drum(c, 160, GY - 40, t, True)
        person(c, 1380, GY, t, s=0.8, flip=True, arms=((80, 60), (80, 60)), **FOLK[3]); horn(c, 1320, GY - 150, t)
    if t > d * 0.22: pill(c, "THE DANCE STAGE", t - d * 0.22)
    if t > d * 0.75:
        big_text(c, "WORSE!", 800, 330, 144, t - d * 0.75, col=R)
    c.shake(t, d * 0.75, dur=0.3, amp=14)
    bolto_anim(c, 1680, GY, t, arms=seq(t, d, ["talk", "hips", "point_l", "shrug"]), talk=True, mouth="o" if t > d * 0.75 else "smile", look=-1)
def s1_collapse(c, t, d):
    drops = [d * 0.15, d * 0.3, d * 0.45, d * 0.6]
    xs = [250, 560, 870, 1180]
    for i, x in enumerate(xs):
        if t < drops[i]: dancer(c, x, t, i, s=0.9, tired=clamp(t / drops[i]), **FOLK[i])
        else:
            lying(c, x - 40, GY, col=FOLK[i]["shirt"], hair=FOLK[i]["hair"], s=0.9)
            c.shake(t, drops[i], dur=0.2, amp=12)
            if t - drops[i] < 1.0: tag(c, "THUD", x, GY - 200, col=WHITE, t=t - drops[i])
    if t > d * 0.7:
        bubble(c, "WHO'S NEXT?", 900, 300, t - d * 0.7, tail_x=1000)
    bolto_anim(c, 1620, GY, t, arms=seq(t, d, ["talk", "cover", "talk", "cover"]), talk=True, mouth="o", look=-1)
def mountains(t):
    c = sky(t, kind="dawn")
    for i, (mx, mh, col) in enumerate(((200, 520, (110, 100, 150)), (700, 640, (96, 88, 140)), (1300, 560, (110, 100, 150)), (1800, 480, (96, 88, 140)))):
        c.poly([(mx - 420, GY), (mx, GY - mh), (mx + 420, GY)], fill=col, w=7)
        c.poly([(mx - 90, GY - mh + 110), (mx, GY - mh), (mx + 90, GY - mh + 110), (mx + 30, GY - mh + 90), (mx - 20, GY - mh + 115)], fill=(240, 236, 250), w=5)
    c.rect(1240, GY - 460, 1300, GY - 410, fill=(200, 196, 186), w=5); c.poly([(1230, GY - 460), (1270, GY - 490), (1310, GY - 460)], fill=(150, 90, 80), w=5)  # tiny stone hut far away
    ground(c, GY, col=(120, 140, 90)); return c
def wagon(c, x, floor, t, spin=0.0, riders=0):
    for i in range(riders):
        person(c, x - 120 + i * 110, floor - 110, t, s=0.6, arms="down", mouth="line", **FOLK[i % 6])
    c.rect(x - 200, floor - 150, x + 200, floor - 60, fill=WOOD, w=7)
    for k in range(4): c.line([(x - 190, floor - 130 + k * 20), (x + 190, floor - 130 + k * 20)], fill=WOODD, w=4)
    for wx in (-130, 130):
        cx, cy = x + wx, floor - 50
        c.ell(cx, cy, 50, 50, fill=WOODD, w=6); c.ell(cx, cy, 12, 12, fill=INK, w=0)
        for j in range(4):
            a = spin * 2 * math.pi + j * math.pi / 4
            c.line([(cx - 44 * math.cos(a), cy - 44 * math.sin(a)), (cx + 44 * math.cos(a), cy + 44 * math.sin(a))], fill=INK, w=5)
def s1_mountain(c, t, d):
    x = lerp(-300, 900, ease(clamp(t / (d * 0.55))))
    wagon(c, x, GY, t, spin=x / 300, riders=3)
    for i in range(2):
        px_ = x - 300 - i * 110
        person(c, px_, GY, t, walk=x / 90 + i * 0.5, arms=((70, 60), (70, 60)), s=0.9, flip=False, **FOLK[i + 3])
    if t > d * 0.6: pill(c, "SEPTEMBER 1518", t - d * 0.6, x=960, y=110, col=WHITE)
    if t > d * 0.75: big_text(c, "...IT STOPS.", 960, 260, 96, t - d * 0.75)
    bolto_anim(c, 1650, GY, t, arms=seq(t, d, ["talk", "point_l", "wave", "shrug"]), talk=True, look=-1)
def bread(c, x, y, t, mold=0.0):
    c.ell(x, y, 150, 80, fill=(210, 150, 80), w=7); c.ell(x, y - 30, 120, 40, fill=(230, 180, 110), w=0)
    for k in range(3): c.line([(x - 70 + k * 60, y - 50), (x - 40 + k * 60, y - 10)], fill=(170, 110, 60), w=6)
    for k in range(int(6 * mold)): c.ell(x - 90 + (k * 47) % 180, y - 20 + (k * 31) % 50, 14, 12, fill=(110, 90, 140), w=3)
def brain(c, x, y, t, stress=0.0):
    jit = 6 * stress * math.sin(t * 30)
    c.ell(x + jit, y, 150, 110, fill=(250, 170, 190), w=7)
    for k in range(5): c.arc(x - 90 + k * 45 + jit, y - 10, 30, 50, 200, 340, fill=(220, 120, 150), w=6)
    c.line([(x + jit, y - 100), (x + jit, y + 100)], fill=(220, 120, 150), w=6)
    if stress > 0:
        for i in range(3):
            cx = x - 160 + i * 160; cy = y - 210 + 10 * math.sin(t * 2 + i)
            c.ell(cx, cy, 80, 40, fill=(80, 84, 100), w=5); c.ell(cx + 40, cy - 16, 50, 30, fill=(80, 84, 100), w=0)
            if math.sin(t * 7 + i * 2) > 0.7: c.poly([(cx, cy + 30), (cx - 20, cy + 90), (cx + 4, cy + 86), (cx - 12, cy + 140), (cx + 30, cy + 70), (cx + 8, cy + 74)], fill=Y, w=4)
def s1_why(c, t, d):
    a = d * 0.25; b = d * 0.45
    bread(c, 420, 400, t, mold=clamp((t - a * 0.5) / 1.5))
    if t > a: tag(c, "MOLDY BREAD?", 420, 540, col=WHITE, t=t - a)
    if t > b:
        brain(c, 1080, 520, t, stress=clamp((t - b) / 1.5))
        tag(c, "HUNGER", 900, 200, col=R, t=t - b - 0.6); tag(c, "SICKNESS", 1340, 200, col=R, t=t - b - 1.0)
    if t > d * 0.75: big_text(c, "STRESS!", 1080, 760, 96, t - d * 0.75)
    c.shake(t, d * 0.75, dur=0.25, amp=10)
    bolto_anim(c, 1700, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug", "point_l"]), talk=True, look=-1)
def s1_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 110, 96, t - 0.1)
    pts = [(80, 300), (300, 360), (420, 480), (640, 520), (760, 640), (1000, 700), (1200, 820), (1420, 860)]
    c.line(pts, fill=(60, 110, 200), w=34); c.line(pts, fill=(110, 170, 240), w=20)
    if t > d * 0.15: tag(c, "RHINE RIVER", 330, 230, col=(150, 200, 255), t=t - d * 0.15)
    for i, (px_, py) in enumerate(pts[1:-1]):
        tt = t - d * 0.3 - i * 0.35
        if tt > 0:
            c.rect(px_ + 30, py - 40, px_ + 70, py, fill=(236, 222, 190), w=5); c.poly([(px_ + 24, py - 40), (px_ + 50, py - 64), (px_ + 76, py - 40)], fill=(150, 70, 60), w=5)
            dancer(c, px_ - 10, t, i, s=0.35, floor=py + 6, **FOLK[i % 6])
            c.shake(t, d * 0.3 + i * 0.35, dur=0.1, amp=5)
    if t > d * 0.25: big_text(c, "1374", 1120, 330, 144, t - d * 0.25)
    bolto_anim(c, 1680, GY, t, arms=seq(t, d, ["talk", "cover", "point_l", "shrug"]), talk=True, mouth="o" if d * 0.25 < t < d * 0.5 else "grin", look=-1)

# ---------------- STORY 2: THE HEADLESS CHICKEN ----------------
def stump(c, x, top=GY - 110):
    c.rect(x - 70, top, x + 70, GY, fill=(150, 100, 60), w=7); c.ell(x, top, 70, 18, fill=(210, 170, 120), w=6)
    c.ell(x, top, 40, 9, fill=None, ol=(170, 120, 80), w=4)
def axe(c, x, y, ang):
    """Axe held at (x, y) (the grip), rotated by ang degrees (0 = blade straight up)."""
    a = math.radians(ang); ux, uy = math.sin(a), -math.cos(a)
    tip = (x + ux * 150, y + uy * 150)
    c.line([(x - ux * 20, y - uy * 20), tip], fill=INK, w=18); c.line([(x - ux * 20, y - uy * 20), tip], fill=WOOD, w=10)
    px_, py_ = -uy, ux
    blade = [(tip[0] - ux * 10, tip[1] - uy * 10), (tip[0] + px_ * 60 - ux * 30, tip[1] + py_ * 60 - uy * 30),
             (tip[0] + px_ * 60 + ux * 30, tip[1] + py_ * 60 + uy * 30), (tip[0] + ux * 16, tip[1] + uy * 16)]
    c.poly(blade, fill=(200, 204, 214), w=5)
def s2_farm(c, t, d):
    for i, (x, f) in enumerate(((700, False), (900, True), (1080, False))):
        chicken(c, x + 30 * math.sin(t * 0.7 + i), GY, t + i, s=0.9, flip=f, peck=max(0, math.sin(t * 3 + i * 2)) ** 4)
    stop = d * 0.3; x = lerp(-120, 440, clamp(t / stop))
    person(c, x, GY, t, walk=(x + 120) / 90 if t < stop else None, arms="down" if t < stop else seq(t - stop, d - stop, ["talk", "point", "hips"]), talk=t > stop, **LLOYD)
    pill(c, "FRUITA, COLORADO, 1945", t - 0.3)
    if t > d * 0.45:
        person(c, 1320, GY, t, hair=(220, 220, 225), shirt=(170, 140, 200), style="long", flip=True, arms="talk" if t > d * 0.6 else "down", talk=t > d * 0.6, mouth="smile")
        if t > d * 0.6: bubble(c, "THE NECK, PLEASE!", 1320, 380, t - d * 0.6, tail_x=1320)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["wave", "talk", "point_l", "shrug"]), talk=True, look=-1)
def s2_chop(c, t, d):
    stump(c, 900)
    hit = d * 0.32
    wind = clamp((t - d * 0.1) / (hit - d * 0.1 - 0.15))
    ang = lerp(-30, -150, ease(wind)) if t < hit - 0.15 else lerp(-150, 40, clamp((t - hit + 0.15) / 0.15))
    if t > hit: ang = 40
    person(c, 700, GY, t, arms=((150, 0), (150, 0)) if t < hit else ((100, 10), (100, 10)), mouth="line" if t < hit + 0.8 else "o", **LLOYD)
    ax, ay = 700 + 60 * math.sin(math.radians(ang + 180)) * 0.6, GY - 330 + (0 if t < hit else 90)
    axe(c, ax, ay, ang)
    up = d * 0.6
    if t < hit: chicken(c, 940, GY - 110, t, s=0.9, flip=True)
    elif t < up:
        chicken(c, 950, GY - 110, t, s=0.9, flip=True, headless=True)
        if t > hit + 0.8: tag(c, "...", 950, GY - 320, col=WHITE, t=t - hit - 0.8)
    else:
        dy, sq, st = hop(t, up, air=0.5, h=180)
        xx = lerp(950, 1150, clamp((t - up) / 0.7))
        chicken(c, xx, GY - dy if xx > 970 else GY - 110 - dy, t, s=0.9, headless=True, flap=1.0 if st == "air" else 0.0, jump=1.0 if st == "air" else 0)
        big_text(c, "?!", 1150, 380, 144, t - up - 0.3)
    if hit < t < hit + 0.12: c.rect(-10, -10, 1930, 1090, fill=WHITE, w=0)
    if t > hit: big_text(c, "CHOP!", 900, 420, 144, t - hit, col=WHITE) if t < up else None
    c.shake(t, hit, dur=0.35, amp=26, zoom=1.3 if hit < t < hit + 1.2 else 1.0, fx=900, fy=GY - 200)
    bolto_anim(c, 1700, GY, t, arms="talk" if t < hit else ("cover" if t < up else "flail"), talk=True, mouth="o" if t > hit else "smile", look=-1)
def s2_walk(c, t, d):
    x = 200 + (t * 90) % 1300 if t < d * 0.7 else lerp(200 + (d * 0.7 * 90) % 1300, 760, clamp((t - d * 0.7) / 1.0))
    wk = t * 1.6
    pk = max(0, math.sin(t * 3)) ** 3 if t > d * 0.35 else 0
    chicken(c, x, GY, t, s=1.1, walk=wk if pk < 0.2 else None, headless=True, peck=pk)
    for i, xx in enumerate((1300, 1480)):
        chicken(c, xx, GY, t, s=0.8, flip=True, mood="shock")
    person(c, 120, GY, t, arms="cover", mouth="o", **LLOYD)
    if t > d * 0.4: tag(c, "PECK... WITH WHAT?!", 960, 300, col=Y, t=t - d * 0.4)
    if t > d * 0.75: tag(c, "NO HEAD. NO PROBLEM.", 960, 420, col=WHITE, t=t - d * 0.75)
    bolto_anim(c, 1730, GY, t, arms=seq(t, d, ["cover", "talk", "point_l", "shrug"]), talk=True, mouth="o", look=-1)
def s2_morning(c, t, d):
    door_x = 560
    doorway(c, door_x, GY, w=160, h=300)
    o = clamp((t - d * 0.1) / 0.5)
    door(c, door_x, GY, w=160, h=300, open_=o, hinge="left", col=(176, 56, 48))
    stop = d * 0.35; x = lerp(door_x, 760, clamp((t - d * 0.15) / (stop - d * 0.15)))
    if t > d * 0.15: person(c, x, GY, t, walk=(x - door_x) / 90 if t < stop else None, arms="down" if t < stop else ("cover" if t < d * 0.55 else "point"), mouth="o" if t > stop else "line", **LLOYD)
    crow = d * 0.45
    fl = 1.0 if crow < t < crow + 1.4 else 0.0
    chicken(c, 1100, GY, t, s=1.1, headless=True, flap=fl, peck=0.25 * fl)
    if fl: bubble(c, "COCK-A-GURGLE?", 1150, 420, t - crow, tail_x=1130)
    if t > d * 0.7:
        p = back((t - d * 0.7) / 0.4)
        c.rect(1100 - 120 * p, 560, 1100 + 120 * p, 640, fill=Y, w=7, r=20)
        if p > 0.8: c.text("MIKE", 1100, 600, 48, fill=INK, sw=0)
        c.shake(t, d * 0.7, dur=0.2, amp=8)
    bolto_anim(c, 1680, GY, t, arms=seq(t, d, ["talk", "shrug", "point_l", "pump"]), talk=True, mouth="grin" if t > d * 0.7 else "o", look=-1)
def crate(c, x, top, w_=200):
    c.rect(x - w_ / 2, top, x + w_ / 2, GY, fill=(196, 150, 96), w=7)
    for k in range(3): c.line([(x - w_ / 2 + 6, top + 20 + k * ((GY - top - 30) / 2)), (x + w_ / 2 - 6, top + 20 + k * ((GY - top - 30) / 2))], fill=(150, 110, 70), w=5)
def s2_dropper(c, t, d):
    top = GY - 130; crate(c, 820, top)
    g = ease(clamp((t - d * 0.35) / (d * 0.4)))
    s = lerp(0.8, 1.35, g)
    tipx, tipy = chicken(c, 830, top, t, s=s, headless=True, flip=False, flap=0.3 if g > 0 else 0)
    person(c, 520, GY, t, arms=((100, 20), (60, 60)), talk=(t % 3) < 1, mouth="smile", **LLOYD)
    dx, dy = 600, tipy - 140 + 6 * math.sin(t * 3)
    c.rect(dx - 10, dy - 70, dx + 10, dy, fill=(230, 240, 250), w=5); c.ell(dx, dy - 80, 18, 18, fill=R, w=5)
    c.line([(dx + 10, dy - 30), (tipx, tipy - 10)], fill=None, w=0) if False else None
    for k in range(3):
        u = (t * 1.5 + k / 3) % 1
        c.ell(lerp(dx, tipx, u), lerp(dy + 10, tipy - 10, u) + 40 * math.sin(u * math.pi) * -1, 7, 9, fill=(245, 245, 250), w=3)
    c.rect(1060, 160, 1740, 320, fill=DARK, w=7, r=20)
    lb = lerp(2.5, 7.9, g); c.text(f"{lb:.1f} LB" if g < 1 else "ALMOST 8 LB!", 1400, 240, 48 if g >= 1 else 96, fill=G if g >= 1 else WHITE, sw=0)
    if t > d * 0.78: big_text(c, "HE GREW!", 820, 420, 96, t - d * 0.78)
    c.shake(t, d * 0.78, dur=0.25, amp=10)
    bolto_anim(c, 1700, GY, t, arms=seq(t, d, ["talk", "point_l", "pump", "hips"]), talk=True, mouth="grin", look=-1)
def s2_science(c, t, d):
    # big side-view diagram of a chicken head: most of the brain sits at the back of the skull, low in the neck
    cx, cy = 720, 520
    c.ell(cx, cy, 300, 230, fill=(250, 246, 238), w=8)
    c.poly([(cx + 280, cy - 40), (cx + 470, cy + 10), (cx + 280, cy + 70)], fill=(250, 176, 50), w=7)
    c.rect(cx - 130, cy + 180, cx + 90, cy + 420, fill=(250, 246, 238), w=8)
    c.ell(cx + 120, cy - 60, 30, 30, fill=INK, w=0)
    br = clamp((t - d * 0.1) / 0.6)
    if br > 0:
        c.ell(cx - 80, cy + 60, 170 * br, 120 * br, fill=(250, 170, 190), w=6)
        c.ell(cx - 90, cy + 200, 60 * br, 80 * br, fill=(230, 110, 150), w=6)
    cut = d * 0.3
    if t > cut:
        u = clamp((t - cut) / 0.6)
        x0, y0, x1, y1 = cx - 360, cy - 40, cx + 420, cy + 120
        xe = lerp(x0, x1, u)
        for k in range(0, int((xe - x0) / 50) + 1):
            xa = x0 + k * 50; xb = min(xe, xa + 30)
            c.line([(xa, lerp(y0, y1, (xa - x0) / (x1 - x0))), (xb, lerp(y0, y1, (xb - x0) / (x1 - x0)))], fill=R, w=10)
        tag(c, "AXE", x1 + 60, y1 + 20, col=R, t=t - cut - 0.6)
        c.shake(t, cut + 0.6, dur=0.2, amp=10)
    if t > d * 0.45: tag(c, "BRAIN STEM: SAFE", 1360, 250, col=G, t=t - d * 0.45)
    if t > d * 0.7:
        p = back((t - d * 0.7) / 0.3); c.ell(cx - 20, cy + 150, 30 * p, 30 * p, fill=(200, 30, 40), w=5)
        tag(c, "CLOT", cx - 230, cy + 160, col=R, t=t - d * 0.7)
    pill(c, "UNIVERSITY OF UTAH", t - 0.3, col=WHITE)
    bolto_anim(c, 1650, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug", "point_l"]), talk=True, look=-1)
def tent(c, x, t):
    c.rect(x - 360, GY - 360, x + 360, GY, fill=(240, 230, 220), w=7)
    for k in range(6): c.rect(x - 360 + k * 120, GY - 360, x - 300 + k * 120, GY, fill=(220, 60, 60), w=0)
    c.rect(x - 360, GY - 360, x + 360, GY, fill=None, w=7)
    c.poly([(x - 400, GY - 360), (x, GY - 560), (x + 400, GY - 360)], fill=(220, 60, 60), w=7)
    c.line([(x, GY - 560), (x, GY - 640)], fill=INK, w=8); c.poly([(x, GY - 640), (x + 70, GY - 620), (x, GY - 600)], fill=Y, w=4)
    c.rect(x - 110, GY - 260, x + 110, GY, fill=(40, 30, 50), w=6)
    for k in range(10):
        lx = x - 380 + k * 84; on = math.sin(t * 6 + k) > 0
        c.ell(lx, GY - 370, 10, 10, fill=Y if on else (150, 120, 60), w=3)
def s2_tour(c, t, d):
    tent(c, 640, t)
    c.rect(560, GY - 90, 720, GY, fill=(120, 80, 160), w=6, r=6)
    chicken(c, 640, GY - 90, t, s=0.9, headless=True, flap=0.4 * max(0, math.sin(t * 2)))
    sign_p = back((t - 0.5) / 0.3)
    if sign_p > 0:
        c.rect(1040, GY - 470, 1500, GY - 290, fill=(250, 240, 200), w=7, r=10); c.rect(1260, GY - 290, 1280, GY, fill=WOODD, w=5)
        if sign_p > 0.8: c.text("SEE MIKE!", 1270, GY - 420, 48, fill=R, sw=0); c.text("25 CENTS", 1270, GY - 340, 48, fill=INK, sw=0)
    n = int(clamp((t - d * 0.2) / (d * 0.4)) * 4)
    for i in range(n):
        x = lerp(1500, 920 + i * 0, clamp((t - d * 0.2 - i * 0.8) / 2.0)) + i * 110
        person(c, x, GY, t, s=0.75, flip=True, walk=x / 70, arms="down", **FOLK[i % 6])
    if t > d * 0.55:
        p = back((t - d * 0.55) / 0.35)
        c.rect(230 - 200 * p, 160, 230 + 200 * p, 380, fill=(250, 250, 245), w=7)
        if p > 0.8:
            c.text("NEWS", 230, 200, 48, fill=INK, sw=0)
            c.text("HEADLESS", 230, 270, 40, fill=R, sw=0); c.text("WONDER!", 230, 320, 40, fill=R, sw=0)
    if t > d * 0.75: big_text(c, "$10,000", 960, 140, 144, t - d * 0.75, col=G)
    for k in range(3): c.shake(t, d * 0.75 + k * 0.3, dur=0.15, amp=8)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "pump", "shrug"]), talk=True, mouth="grin", look=-1)
def balloon(c, x, y, col, t, k=0):
    yy = y + 10 * math.sin(t * 2 + k)
    c.line([(x, yy + 60), (x + 6 * math.sin(t * 3 + k), yy + 220)], fill=INK, w=3); c.ell(x, yy, 46, 58, fill=col, w=5)
    c.rect(x - 22, yy - 34, x - 10, yy - 14, fill=WHITE, w=0)
def s2_wait(c, t, d):
    a = d * 0.45
    if t < a:
        big_text(c, "WAIT, WHAT?", 960, 110, 96, t - 0.1)
        m = 1 + int(clamp(t / (a * 0.8)) * 17.99)
        c.rect(460, 250, 1460, 450, fill=WHITE, w=7, r=10); c.rect(460, 250, 1460, 310, fill=R, w=7, r=10)
        c.text(f"{m} MONTHS", 960, 390, 96, fill=INK if m < 18 else (40, 140, 60), sw=0)
        chicken(c, 960, GY, t, s=1.0, headless=True, walk=t * 1.5)
    else:
        u = t - a
        for i, (bx, col) in enumerate(((160, R), (420, B), (1300, Y), (1520, G), (700, (200, 120, 220)))):
            balloon(c, bx, 300 + (i % 2) * 80, col, t, i)
        c.rect(520, 140, 1300, 260, fill=Y, w=7, r=20); c.text("MIKE FESTIVAL", 910, 200, 48, fill=INK, sw=0)
        for i in range(5):
            person(c, 280 + i * 260, GY, t, s=0.8, arms=["up", "wave", "pump", "up", "wave"][i], mouth="smile", **FOLK[i])
        chicken(c, lerp(-100, 900, clamp(u / 2.5)), GY, t, s=0.9, headless=True, walk=t * 2)
        rr = random.Random(4)
        for i in range(40):
            x = rr.uniform(0, 1920); y = (rr.uniform(-200, 900) + u * 300) % 1000
            c.rect(x, y, x + 14, y + 10, fill=[R, Y, G, B][i % 4], w=0)
        if u > 1.5: pill(c, "EVERY YEAR", u - 1.5, y=380, col=WHITE)
        c.shake(t, a, dur=0.3, amp=14)
    bolto_anim(c, 1700, GY, t, arms="talk" if t < a else seq(t - a, d - a, ["pump", "up", "wave"]), talk=True, mouth="smile" if t < a else "grin", look=-1)

# ---------------- STORY 3: THE BABOON SIGNALMAN ----------------
def trolley(c, x, t, spin=0.0, arms="talk", talk=False, mouth="line", rider=True, s=1.0):
    """Jumper Wide riding in his little wooden trolley (the box hides his legs); x = middle, wheels on GY."""
    k = s
    if rider: person(c, x, GY - 40 * k, t, s=k, arms=arms, talk=talk, mouth=mouth, **WIDE_)
    c.rect(x - 110 * k, GY - 160 * k, x + 110 * k, GY - 40 * k, fill=WOOD, w=7)
    for j in range(2): c.line([(x - 104 * k, GY - 120 * k + j * 40 * k), (x + 104 * k, GY - 120 * k + j * 40 * k)], fill=WOODD, w=4)
    c.line([(x - 110 * k, GY - 150 * k), (x - 170 * k, GY - 210 * k)], fill=INK, w=14 * k); c.line([(x - 110 * k, GY - 150 * k), (x - 170 * k, GY - 210 * k)], fill=GREY, w=7 * k)
    for wx in (-70, 70):
        cx, cy = x + wx * k, GY - 30 * k
        c.ell(cx, cy, 30 * k, 30 * k, fill=(60, 60, 66), w=5); c.ell(cx, cy, 8 * k, 8 * k, fill=GREY, w=0)
        a = spin * 2 * math.pi
        c.line([(cx - 22 * k * math.cos(a), cy - 22 * k * math.sin(a)), (cx + 22 * k * math.cos(a), cy + 22 * k * math.sin(a))], fill=GREY, w=4)
    return (x - 170 * k, GY - 210 * k)
def carriage(c, x, rail, col=(120, 60, 50), spin=0.0, face=None, t=0.0):
    c.rect(x - 230, rail - 260, x + 230, rail - 70, fill=col, w=7, r=8); c.rect(x - 250, rail - 280, x + 250, rail - 254, fill=(60, 50, 50), w=5)
    for k in range(4):
        wx = x - 180 + k * 110
        c.rect(wx, rail - 220, wx + 80, rail - 150, fill=(250, 230, 170), w=5)
        if face is not None and k == face:
            c.ell(wx + 40, rail - 180, 26, 28, fill=(238, 188, 148), w=4); c.ell(wx + 40, rail - 168, 9, 10, fill=(120, 36, 50), w=3)
            c.rect(wx + 26, rail - 196, wx + 34, rail - 186, fill=INK, w=0); c.rect(wx + 46, rail - 196, wx + 54, rail - 186, fill=INK, w=0)
    c.rect(x - 250, rail - 70, x + 250, rail - 50, fill=(40, 40, 46), w=5)
    for wx in (-160, 160):
        cx, cy = x + wx, rail - 36
        c.ell(cx, cy, 36, 36, fill=(200, 60, 50), w=6)
        a = spin * 2 * math.pi; c.line([(cx - 30 * math.cos(a), cy - 30 * math.sin(a)), (cx + 30 * math.cos(a), cy + 30 * math.sin(a))], fill=INK, w=4)
def s3_jumper(c, t, d):
    rail = GY - 10; rail_track(c, rail)
    sp = 220; tx = 1300 - ((t * sp) % 3200) + 800 if False else lerp(2600, -900, clamp(t / (d * 0.95)))
    steam_loco(c, tx - 560, rail, s=0.8, flip=True, t=t, spin=-tx / 60)
    for i in range(2): carriage(c, tx + i * 520, rail, col=[(120, 60, 50), (70, 100, 70)][i], spin=-tx / 50)
    roof = rail - 280
    fall = d * 0.68
    jt = [0.4 + 1.0 * j for j in range(int(fall / 1.0))]
    on = None
    for j0 in jt:
        if j0 <= t < j0 + 0.6: on = j0
    car = 0 if int((t - 0.4) / 1.0) % 2 == 0 else 1
    jx = tx + (260 if t < 0.4 else 260 + 0 * car) + 0
    if t < fall:
        if on is not None:
            u = (t - on) / 0.6; h = 160 * math.sin(u * math.pi)
            px_ = lerp(tx + 120, tx + 400, u) if car == 0 else lerp(tx + 400, tx + 120, u)
            person(c, px_, roof - h, t, s=0.8, jump=1.0, arms="up", mouth="smile", **WIDE_)
        else: person(c, tx + (120 if car == 0 else 400), roof, t, s=0.8, arms="pump", mouth="smile", **WIDE_)
        pill(c, "JAMES 'JUMPER' WIDE", t - 0.3, col=WHITE)
    else:
        c.rect(-10, -10, 1930, 1090, fill=DARK, w=0); stars(c, t)
        big_text(c, "ONE DAY...", 960, 300, 96, t - fall)
        if t > fall + 1.0: tag(c, "HE FELL.", 960, 450, col=R, t=t - fall - 1.0)
    c.shake(t, fall, dur=0.4, amp=28)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "talk", "cover"]), talk=True, mouth="o" if t > fall else "grin", look=-1)
def s3_job(c, t, d):
    levers(c, 330, 6, t, pulled=(2,) if (t % 4) > 2 else ())
    trolley(c, 980, t, arms=seq(t, d, ["talk", "point", "shrug"]), talk=(t % 3) < 1.5)
    pill(c, "SIGNALMAN", t - 0.3)
    if t > d * 0.55:
        p = clamp((t - d * 0.55) / (d * 0.35))
        c.rect(1080, 600, 1500, 650, fill=DARK, w=6, r=14)
        c.rect(1090, 608, 1090 + 400 * p * 0.25, 642, fill=R, w=0)
        tag(c, "HALF A MILE... HARD", 1290, 555, col=WHITE, t=t - d * 0.55)
        for k in range(3):
            u = (t * 1.2 + k / 3) % 1
            c.ell(1010 + k * 26, 520 + u * 60, 7, 10, fill=(140, 200, 255), w=3)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "shrug", "talk"]), talk=True, look=-1)
def ox(c, x, floor, t, walk=0.0):
    k = 1.0
    for i, lx in enumerate((-110, -60, 70, 120)):
        sw = 16 * math.sin(walk * 2 * math.pi + i * math.pi)
        c.rect(x + lx + sw - 14, floor - 120, x + lx + sw + 14, floor, fill=(110, 80, 60) if i % 2 else (140, 104, 76), w=5)
    c.ell(x, floor - 160, 170, 74, fill=(160, 120, 86), w=7)
    c.rect(x + 140, floor - 230, x + 240, floor - 140, fill=(160, 120, 86), w=7, r=20)
    c.line([(x + 150, floor - 226), (x + 120, floor - 270)], fill=(240, 230, 210), w=10); c.line([(x + 230, floor - 226), (x + 260, floor - 270)], fill=(240, 230, 210), w=10)
    c.rect(x + 200, floor - 200, x + 210, floor - 190, fill=INK, w=0)
    c.rect(x + 214, floor - 166, x + 246, floor - 140, fill=(230, 170, 150), w=4, r=6)
def s3_market(c, t, d):
    x = lerp(-500, 900, ease(clamp(t / (d * 0.45))))
    ox(c, x + 330, GY, t, walk=x / 140)
    c.line([(x + 170, GY - 160), (x + 260, GY - 150)], fill=WOODD, w=10)
    wagon(c, x, GY, t, spin=x / 300)
    baboon(c, x - 40, GY - 150, t, s=0.85, arms="reach", mouth="grin")
    c.line([(x + 40, GY - 270), (x + 470, GY - 200)], fill=(80, 50, 30), w=4)
    trolley(c, 300, t, arms="cover" if t > d * 0.25 else "down", mouth="o" if t > d * 0.25 else "line")
    if t > d * 0.3: tag(c, "A BABOON?!", 1000, 300, col=Y, t=t - d * 0.3)
    if t > d * 0.62:
        big_text(c, "SOLD!", 960, 180, 144, t - d * 0.62, col=G)
        c.shake(t, d * 0.62, dur=0.25, amp=14)
    if t > d * 0.78:
        p = back((t - d * 0.78) / 0.4)
        c.rect(x - 40 - 110 * p, GY - 520, x - 40 + 110 * p, GY - 440, fill=Y, w=7, r=20)
        if p > 0.8: c.text("JACK", x - 40, GY - 480, 48, fill=INK, sw=0)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "cover", "pump"]), talk=True, mouth="o" if d * 0.3 < t < d * 0.6 else "grin", look=-1)
def s3_trolley(c, t, d):
    off = t * 160
    for k in range(8):
        bx = (k * 300 - off) % 2400 - 200
        c.rect(bx, GY - 220, bx + 24, GY, fill=(120, 90, 60), w=5); c.ell(bx + 12, GY - 260, 70, 60, fill=(90, 140, 80), w=5)
    for k in range(10):
        sx = (k * 230 - off * 1.0) % 2300 - 100; c.rect(sx, GY + 30, sx + 60, GY + 44, fill=(170, 140, 100), w=0)
    tx = 760
    trolley(c, tx, t, spin=off / 190, arms=seq(t, d, ["wave", "talk", "pump"]), talk=(t % 3) < 1.5, mouth="smile")
    baboon(c, tx - 260, GY, t, s=1.0, walk=off / 120, arms="reach", mouth="grin")
    c.rect(560, 150, 1360, 280, fill=DARK, w=7, r=20); c.text(f"{0.5 * clamp(t / (d * 0.5)):.1f} MILE", 960, 215, 96, fill=G if t > d * 0.5 else WHITE, sw=0)
    if t > d * 0.6: tag(c, "BEST ROOMMATE EVER", 960, 380, col=Y, t=t - d * 0.6)
    bolto_anim(c, 1680, GY, t, walk=off / 140 if t < d * 0.5 else None, arms=seq(t, d, ["talk", "point_l", "pump", "hips"]), talk=True, mouth="grin", look=-1)
def whistle(c, n, t, t0, x=1000, y=240):
    for i in range(n):
        tt = t - t0 - i * 0.45
        if tt > 0: bubble(c, "TOOT!", x - (n - 1) * 130 + i * 260, y, tt, sz=48, col=WHITE)
def s3_levers(c, t, d):
    w0 = d * 0.15
    tr = lerp(2200, 1000, ease(clamp(t / (d * 0.4))))
    steam_loco(c, tr, 405, s=0.3, flip=True, t=t, spin=tr / 30)
    signal_post(c, 1380, 410, drop=clamp((t - d * 0.55) / 0.4), s=0.5)
    whistle(c, 3, t, w0, x=1000, y=600 - 340)
    pull = d * 0.5
    jx = lerp(1300, 520, clamp((t - w0 - 1.5) / 1.5))
    walking = w0 + 1.5 < t < w0 + 3
    levers(c, 330, 6, t, pulled=(2,) if t > pull + 0.4 else (), active=None)
    if pull < t < pull + 0.4:
        bx = 330 + 2 * 90 + 10; lean = ease((t - pull) / 0.4)
        c.line([(bx, GY - 70), (bx - 70 * lean, GY - 340 + 20 * lean)], fill=Y, w=8)
    baboon(c, jx if t < pull else 520 - 10 * clamp((t - pull) / 0.4), GY, t, s=1.1, flip=True, walk=jx / 80 if walking else None, arms="pull" if pull - 0.3 < t < pull + 0.8 else ("salute" if t > d * 0.7 else "down"), mouth="grin" if t > pull else "closed")
    if t > pull + 0.4: tag(c, "LEVER 3!", 260, 300, col=Y, t=t - pull - 0.4)
    c.shake(t, pull + 0.4, dur=0.2, amp=10)
    trolley(c, 1080, t, arms=((40, 120), (40, 120)) if t > d * 0.7 else "talk", mouth="smile")
    if t > d * 0.72:
        c.rect(1150, GY - 260, 1190, GY - 220, fill=WHITE, w=4); c.ell(1170, GY - 268, 22, 8, fill=(150, 90, 50), w=3)
        tag(c, "RELAXING", 1100, 580, col=WHITE, t=t - d * 0.72)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "pump", "shrug"]), talk=True, mouth="grin", look=-1)
def s3_complaint(c, t, d):
    rail = GY - 10; rail_track(c, rail)
    stopx = 420
    tx = lerp(2300, stopx, ease(clamp(t / (d * 0.3)))) if t < d * 0.75 else lerp(stopx, -1600, ease(clamp((t - d * 0.75) / (d * 0.25))))
    # signal hut on the right with Jack in the window
    c.rect(1250, GY - 420, 1600, GY, fill=(180, 120, 80), w=7); c.poly([(1220, GY - 420), (1425, GY - 540), (1630, GY - 420)], fill=(110, 60, 50), w=7)
    c.rect(1300, GY - 360, 1550, GY - 220, fill=(150, 200, 245), w=6)
    baboon(c, 1425, GY - 200, t, s=0.55, flip=True, arms="wave" if t > d * 0.4 else "pull", mouth="grin")
    c.rect(1300, GY - 230, 1550, GY - 220, fill=(240, 236, 228), w=4)
    signal_post(c, 1700, GY, drop=1.0 if (t % 3) > 1.5 else 0.0, s=0.9)
    steam_loco(c, tx - 560, rail, s=0.8, flip=True, t=t, spin=-tx / 60)
    carriage(c, tx, rail, spin=-tx / 50, face=3)
    if d * 0.35 < t < d * 0.75: bubble(c, "A BABOON?!", tx + 140, 330, t - d * 0.35, tail_x=tx + 140)
    if t > d * 0.55:
        u = clamp((t - d * 0.55) / 0.8)
        lx, ly = lerp(tx + 140, 960, u), lerp(GY - 200, 220, u) - 120 * math.sin(u * math.pi)
        c.rect(lx - 90, ly - 60, lx + 90, ly + 60, fill=(250, 248, 235), w=6); c.poly([(lx - 90, ly - 60), (lx, ly), (lx + 90, ly - 60)], fill=None, w=5)
        if u >= 1: tag(c, "COMPLAINT!", 1300, 220, col=R, t=t - d * 0.55 - 0.8)
    c.shake(t, d * 0.3, dur=0.3, amp=12)
    bolto_anim(c, 1780, GY, t, arms=seq(t, d, ["talk", "point_l", "cover", "shrug"]), talk=True, mouth="o" if d * 0.35 < t < d * 0.6 else "smile", look=-1)
def boss(c, x, t, flip, i, arms="down", talk=False, mouth="line"):
    person(c, x, GY, t, shirt=(40, 40, 60), pants=(40, 40, 60), hair=(200, 200, 205) if i else (60, 50, 40), flip=flip, arms=arms, talk=talk, mouth=mouth, tie=(150, 30, 40))
    c.rect(x - 34, GY - 340, x + 34, GY - 286, fill=(30, 30, 36), w=5); c.rect(x - 52, GY - 290, x + 52, GY - 278, fill=(30, 30, 36), w=5)
def check(c, x, y, t):
    p = back(t / 0.3)
    if p > 0.05: c.line([(x - 30 * p, y), (x - 6 * p, y + 26 * p), (x + 36 * p, y - 30 * p)], fill=G, w=14)
def s3_test(c, t, d):
    k = sum(1 for tt in (0.3, 0.45, 0.6) if t > d * tt)
    targets = [1, 3, 4]
    levers(c, 330, 6, t, pulled=tuple(targets[:k]))
    jx = 330 + targets[min(k, 2)] * 90 + 10 + 70
    baboon(c, jx, GY, t, s=1.0, flip=True, arms="pull" if any(d * tt - 0.4 < t < d * tt + 0.4 for tt in (0.3, 0.45, 0.6)) else "down", mouth="grin" if k == 3 else "closed")
    for j in range(k):
        tt = (0.3, 0.45, 0.6)[j]
        check(c, 330 + targets[j] * 90 + 10 - 70, GY - 420, t - d * tt)
        c.shake(t, d * tt, dur=0.15, amp=8)
    if d * 0.2 < t < d * 0.72: whistle(c, 2, t, d * 0.2, x=1000, y=230)
    boss(c, 1180, t, True, 0, arms="hips" if k < 3 else "up", mouth="o" if k == 3 else "line")
    boss(c, 1380, t, True, 1, arms="down" if k < 3 else "pump", mouth="o" if k == 3 else "line")
    if t > d * 0.75: big_text(c, "PASSED!", 960, 130, 144, t - d * 0.75, col=G)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "talk", "pump"]), talk=True, mouth="grin" if k == 3 else "smile", look=-1)
def s3_hired(c, t, d):
    baboon(c, 700, GY, t, s=1.3, arms="salute" if t < d * 0.4 else "up", mouth="grin", cap=(60, 80, 160))
    for k in range(int(clamp((t - d * 0.15) / (d * 0.3)) * 5)):
        cx = 980 + (k % 3) * 70; cy = GY - 30 - (k // 3) * 40
        c.ell(cx, cy, 30, 14, fill=(200, 200, 210), w=5)
    if t > d * 0.15: tag(c, "20 CENTS A DAY", 1200, 600, col=WHITE, t=t - d * 0.15)
    if t > d * 0.4:
        c.rect(300, 140, 1400, 300, fill=DARK, w=7, r=20)
        yrs = 1 + int(clamp((t - d * 0.4) / (d * 0.25)) * 8.99)
        c.text(f"{yrs} YEARS", 600, 220, 48, fill=WHITE, sw=0)
        c.text("MISTAKES: 0", 1080, 220, 48, fill=G if yrs == 9 else WHITE, sw=0)
    if t > d * 0.75:
        p = back((t - d * 0.75) / 0.3)
        c.rect(1450 - 190 * p, 330, 1450 + 190 * p, 420, fill=R, w=7, r=20)
        if p > 0.8: c.text("BOLTO: 3", 1450, 375, 48, fill=WHITE, sw=0)
        c.shake(t, d * 0.75, dur=0.2, amp=10)
    bolto_anim(c, 1720, GY, t, arms=seq(t, d, ["talk", "point_l", "pump", "shrug"]), talk=True, mouth="o" if t > d * 0.75 else "grin", look=-1)
def s3_wait(c, t, d):
    big_text(c, "WAIT, WHAT?", 960, 110, 96, t - 0.1)
    # museum: columns + a glass case on a stand
    c.rect(300, 220, 1300, GY, fill=(70, 64, 96), w=0)
    for k in range(5): c.rect(320 + k * 240, 260, 380 + k * 240, GY, fill=(210, 206, 196), w=6)
    c.rect(280, 220, 1320, 270, fill=(230, 226, 216), w=6)
    p = clamp((t - d * 0.3) / 0.5)
    c.rect(660, GY - 240, 940, GY, fill=WOODD, w=7)
    if p > 0:
        c.ell(800, GY - 300, 60 * p, 48 * p, fill=(240, 236, 220), w=5)
        c.poly([(800, GY - 296), (800 + 110 * p, GY - 300), (800 + 110 * p, GY - 270), (800, GY - 260)], fill=(240, 236, 220), w=5)
        c.ell(790, GY - 310, 14 * p, 12 * p, fill=INK, w=0)
    c.rect(640, GY - 420, 960, GY - 240, fill=None, ol=(200, 230, 255), w=6)
    c.line([(670, GY - 400), (720, GY - 350)], fill=WHITE, w=5)
    if t > d * 0.15: pill(c, "1890", t - d * 0.15, x=800, y=GY - 520, col=WHITE)
    if t > d * 0.5: tag(c, "ALBANY MUSEUM", 800, 245, col=Y, t=t - d * 0.5)
    if t > d * 0.75: big_text(c, "BEST EMPLOYEE EVER", 860, 600, 72, t - d * 0.75, col=G)
    bolto_anim(c, 1660, GY, t, arms=seq(t, d, ["talk", "point_l", "cover", "pump"]), talk=True, mouth="o" if d * 0.3 < t < d * 0.6 else "grin", look=-1)

# ---------------- title cards / wrappers ----------------
def story_card(n, title, sub, icon):
    def f(t, d):
        c = dark(t * 2)
        for i in range(12):
            x = (i * 173 + t * 400) % 2100 - 100; c.rect(x, GY + 20, x + 60, GY + 30, fill=(70, 60, 110), w=0)
        big_text(c, f"STORY {n}", 960, 200, 144, t - 0.2)
        big_text(c, title, 960, 380, 96, t - 0.5, col=WHITE)
        if t > 0.8: c.text(sub, 960, 500, 48, fill=(200, 190, 240), sw=6)
        icon(c, t)
        bolto_anim(c, 700, GY, t, arms=seq(t, d, ["wave", "talk", "point"]), talk=True, mouth="grin", look=1)
        wipe_in(c, t)
        c.shake(t, 0.75, dur=0.25, amp=14)
        caption(c, CAPS[f._i], d, t); return c.out()
    return f
def ic_dance(c, t):
    if t > 1.0: dancer(c, 1250, t, 0, s=1.0, **TROFFEA)
def ic_chicken(c, t):
    if t > 1.0:
        dy, sq, st = hop(t, 1.0 + 1.2 * int((t - 1.0) / 1.2), air=0.5, h=120)
        chicken(c, 1250, GY - dy, t, s=1.2, headless=True, flap=1.0 if st == "air" else 0.2, jump=1.0 if st == "air" else 0)
def ic_baboon(c, t):
    if t > 1.0:
        levers(c, 1120, 4, t, pulled=(1,) if (t % 2) > 1 else ())
        baboon(c, 1300 + 0 * t, GY, t, s=1.0, flip=True, arms="pull", mouth="grin", cap=(60, 80, 160))

def wrap(draw, bg):
    def f(t, d):
        c = bg(t, d) if getattr(bg, "_wd", False) else bg(t); draw(c, t, d); caption(c, CAPS[f._i], d, t); return c.out()
    return f
TOWN = lambda kind, lit=False: (lambda t: town(t, kind, lit))
FARM = lambda kind: (lambda t: farm(t, kind))
RAIL = lambda kind: (lambda t: railway(t, kind))
BOX = lambda kind: (lambda t: signal_box(t, kind))

# ---------------- intro / outro ----------------
def intro(t, d):
    c = C(BG6); stars(c, t); sun(c, 960, 1000, 260)
    big_text(c, "3 TRUE STORIES", 960, 90, 96, t, col=WHITE)
    big_text(c, "THAT SOUND", 960, 200, 96, t - 0.3, col=WHITE)
    big_text(c, "FAKE", 960, 330, 144, t - 0.6)
    for lx, t0 in ((330, 2.0), (1450, 3.0)):
        if t > t0:
            p = back((t - t0) / 0.3); c.rect(lx - 200 * p, 760, lx + 200 * p, 800, fill=(120, 90, 140), w=6, r=8)
    if t > 2.0: dancer(c, 330, t, 0, s=0.9, floor=760, **TROFFEA)
    if t > 3.0: chicken(c, 1560, 760, t, s=1.1, headless=True, walk=t * 1.5)
    if t > 4.0: baboon(c, 1330, 760, t, s=0.9, flip=True, arms="wave", mouth="grin", cap=(60, 80, 160))
    for tt in (2.0, 3.0, 4.0): c.shake(t, tt, dur=0.15, amp=8)
    bolto_anim(c, 960, 1030, t, scale=2, arms=seq(t, d, ["wave", "talk", "point", "talk", "pump"]), talk=True, mouth="grin", wink=5.0 < t < 5.6)
    caption(c, CAPS[0], d, t)
    return c.out()
def outro(t, d):
    c = dark(t)
    big_text(c, "HARDEST TO BELIEVE?", 960, 130, 96, t, col=WHITE)
    for i, s_ in enumerate(["1 DANCING TOWN", "2 HEADLESS CHICKEN", "3 BABOON AT WORK"]):
        tt = t - 0.6 - i * 0.5
        if tt > 0:
            p = back(tt / 0.3); yy = 280 + i * 130
            c.rect(1400 - 470 * p, yy - 50, 1400 + 470 * p, yy + 50, fill=[R, G, Y][i], w=7, r=20)
            if p > 0.8: c.text(s_, 1400, yy, 48, fill=INK if i == 2 else WHITE, sw=0)
    bolto_anim(c, 520, 940, t, scale=2, arms=seq(t, d, ["point", "talk", "shrug", "wave"]), talk=True, mouth="grin", wink=3.0 < t < 3.6)
    if t > 3:
        pp = 1 + 0.05 * math.sin(t * 7); c.rect(1400 - 300 * pp, 760 - 60 * pp, 1400 + 300 * pp, 760 + 60 * pp, fill=R, w=8, r=60); c.text("SUBSCRIBE", 1400, 762, 48, sw=0)
    caption(c, CAPS[-1], d, t); return c.out()

# ---------------- script ----------------
INTRO_V = "Some moments in history sound so fake, you'd think somebody made them up. A whole town that couldn't stop dancing. A chicken that lived without its head. And a baboon with a real job on the railway. All three are true, and each one ends with a wait-what fact. I'm Bolto, and today, history gets weird. Let's go."
STORIES = [
 (story_card(1, "THE DANCING PLAGUE", "STRASBOURG, 1518", ic_dance), "Story one. The dancing plague. Strasbourg, fifteen eighteen. Imagine your whole town starts dancing, and nobody can stop. Sounds like a party, right? Yeah... it was not a party.", [
  (s1_street, TOWN("day"), "July, fifteen eighteen. Strasbourg, a busy city on the Rhine river. A woman named Frau Troffea steps out into the street... and starts dancing. No music. No party. No reason. Just a normal summer day. Her neighbors just stare. Bolto stares too."),
  (s1_days, s1_days_bg, "She dances for hours. She collapses, sleeps, wakes up... and starts dancing again. Day and night. Day after day. Her feet are destroyed, and she still can't stop. And then, things get even stranger."),
  (s1_spread, TOWN("day"), "Other people start joining her. One, then five, then more than thirty within about a week. And by August, as many as four hundred people are dancing in the streets. Bakers, kids, grandpas. Nobody can stop. Oh no. Bolto's feet are moving too."),
  (s1_doctors, TOWN("golden"), "So the city calls in the doctors. They look very serious, and they say: it's hot blood. And their cure? More dancing! Dance it out, they said. Bolto is not a doctor. But even Bolto knows that is a terrible idea. Spoiler: it was."),
  (s1_stage, TOWN("golden"), "And the city actually goes for it. They build a stage, they hire musicians, and they even bring in professional dancers to keep everyone moving. Imagine a concert that you are not allowed to leave. Yeah. It made everything much, much worse."),
  (s1_collapse, TOWN("dusk_city", True), "People dance until they collapse from exhaustion. Some get badly hurt, and some reports say dancers even died. Historians still argue about how many. The whole city is terrified. Everyone is wondering the same thing. Who's next?"),
  (s1_mountain, lambda t: mountains(t), "Finally, in September, the dancers are loaded onto wagons and taken to a shrine up in the mountains. And slowly... the dancing stops. After about two months of nonstop dancing, it's over. Just like that."),
  (s1_why, lambda t: sky(t, kind="sunset"), "So why did it happen? Nobody knows for sure. Some people blame a poison mold in the bread. But many historians think it was stress. Years of hunger and sickness, and the brain just... snapped. And the fear spread from person to person, like a yawn. A scared, exhausted town... caught the panic from each other."),
  (s1_wait, dark, "Wait, what? This wasn't even the first time! In thirteen seventy-four, a dancing mania spread to towns all along the Rhine river. Outbreaks like this popped up in Europe again and again, for hundreds of years. Strasbourg's is just the best recorded one."),
 ]),
 (story_card(2, "THE HEADLESS CHICKEN", "COLORADO, 1945", ic_chicken), "Story two. The headless chicken. Colorado, nineteen forty-five. Warning: this one is a little weird. Okay, very weird. But it's one hundred percent true, and the chicken is the hero.", [
  (s2_farm, FARM("day"), "September tenth, nineteen forty-five. Fruita, Colorado. Farmer Lloyd Olsen and his wife Clara are getting chickens ready to cook. Clara's mother is visiting, and she loves one part of the chicken more than anything. The neck. Remember that. It matters. So Lloyd has a plan."),
  (s2_chop, FARM("day"), "He swings his axe, and he aims high, to save as much neck as possible for his mother-in-law. Chop! Job done. Or so he thinks. Because a moment later, the chicken... gets back up."),
  (s2_walk, FARM("day"), "The chicken shakes it off and walks around the yard. Without a head. Like nothing happened. It even tries to peck for food. With what?! Lloyd just stands there. Bolto just stands there. The other chickens are not okay."),
  (s2_morning, FARM("dawn"), "The next morning, Lloyd goes out to check... and the chicken is still alive. Trying to clean its feathers. Trying to crow, which sounds more like a gurgle. So Lloyd decides this chicken has earned a name. Mike."),
  (s2_dropper, lambda t: kitchen(t), "Lloyd feeds Mike with an eyedropper, dripping milk, water and tiny bits of grain straight down his neck. And Mike doesn't just survive. He grows! From about two and a half pounds, to almost eight pounds. A chicken with no head, gaining weight. Respect. Lloyd even cleans out Mike's throat with a syringe, to keep him breathing."),
  (s2_science, dark, "So how is this possible? Mike gets checked by scientists at the University of Utah. The axe missed most of his brain stem, the part at the back that runs breathing and the heartbeat. And a blood clot stopped him from bleeding. Pure, ridiculous luck. Mike was basically running on autopilot."),
  (s2_tour, lambda t: sky(t, kind="dusk_city"), "And Mike becomes a superstar. Lloyd and Clara take him on the road, to places like California and Arizona, and people pay twenty-five cents to see him. Magazines write about him. At one point, he's valued at ten thousand dollars. A chicken. Worth ten thousand dollars. Without a head."),
  (s2_wait, dark, "Wait, what? Mike lived like this for eighteen months, until he choked one night in a motel in Phoenix, in nineteen forty-seven. That night, the syringe had been left behind at the show. And today, his hometown, Fruita, throws a festival for him. Every year. A whole party, for a headless chicken."),
 ]),
 (story_card(3, "THE BABOON SIGNALMAN", "SOUTH AFRICA, 1880s", ic_baboon), "Story three. The baboon signalman. South Africa, the eighteen eighties. This is a railway worker who, the story goes, never made one mistake in nine years. Oh, and he was a baboon.", [
  (s3_jumper, RAIL("day"), "Meet James Wide, a railway worker in South Africa. Everyone called him Jumper, because he loved jumping between train cars while they were moving. Fun? Yes. Smart? No. And one day, he fell, and lost both of his legs below the knee."),
  (s3_job, BOX("day"), "The railway gives him a new job, as a signalman near Port Elizabeth. He pulls big levers that switch the tracks, so every train goes the right way. But getting to work every day is really hard now. He needs help."),
  (s3_market, lambda t: market(t), "Then, at a busy market, Jumper sees something wild. A baboon, driving an ox cart. Like a tiny truck driver. Jumper is amazed. He doesn't think twice. He buys the baboon, and gives him a name. Jack."),
  (s3_trolley, RAIL("golden"), "And Jack learns fast. Every day, he pushes Jumper to work in a little trolley, about half a mile. He even helps with the chores at home. Best roommate ever. But at work, Jack is quietly watching everything Jumper does."),
  (s3_levers, BOX("day"), "When a train comes, the driver blows the whistle a set number of times, to say which track it needs. Jack learns the code. He pulls the right lever, all by himself. Soon, Jack is doing most of the work, and Jumper is just relaxing."),
  (s3_complaint, RAIL("day"), "Then one day, a passenger looks out of the train window, and sees... a baboon, working the railway signals. Imagine expecting a person at the controls, and getting a baboon. The passenger panics, and complains to the railway. Honestly? Fair enough."),
  (s3_test, BOX("golden"), "The railway bosses come to check. They are not happy. But they decide to test Jack. Whistle, lever. Whistle, lever. And he gets every single one right. The bosses are so impressed, they give Jack a real job."),
  (s3_hired, BOX("golden"), "Jack becomes an official railway employee, paid twenty cents a day. And for nine years, the story goes, he never made a single mistake. Not one. Bolto has made three mistakes today. And it's not even lunch."),
  (s3_wait, dark, "Wait, what? Jack died in eighteen ninety. And his skull is still kept today, at the Albany Museum in South Africa. So the best employee in railway history... might just have been a baboon."),
 ]),
]
OUTRO_V = "So, which story is the hardest to believe? The dancing town, the headless chicken, or the baboon at work? Comment one, two, or three. Be honest. I'll read them all. And if you know a true story that sounds fake, drop it below, and Bolto might tell it next. Subscribe for more."

VOICE, SCENES = [INTRO_V], [intro]
STORY_START = []
for card, card_v, beats in STORIES:
    STORY_START.append(len(SCENES)); SCENES.append(card); VOICE.append(card_v)
    for draw, bg, v in beats: SCENES.append(wrap(draw, bg)); VOICE.append(v)
VOICE.append(OUTRO_V); SCENES.append(outro)

NUMS = {"Story one": "Story 1", "Story two": "Story 2", "Story three": "Story 3", "fifteen eighteen": "1518",
        "more than thirty": "more than 30", "four hundred": "400", "two months": "2 months", "thirteen seventy-four": "1374",
        "hundreds of years": "hundreds of years", "nineteen forty-five": "1945", "one hundred percent": "100%",
        "September tenth": "September 10", "two and a half pounds": "2.5 pounds", "almost eight pounds": "almost 8 pounds",
        "twenty-five cents": "25 cents", "ten thousand dollars": "$10,000", "eighteen months": "18 months",
        "nineteen forty-seven": "1947", "eighteen eighties": "1880s", "one mistake in nine years": "1 mistake in 9 years",
        "half a mile": "half a mile", "twenty cents": "20 cents", "nine years": "9 years", "three mistakes": "3 mistakes",
        "eighteen ninety": "1890", "Comment one, two, or three": "Comment 1, 2, or 3", "All three": "All 3"}
CAPS = []
for v in VOICE:
    for a, b in NUMS.items(): v = v.replace(a, b)
    CAPS.append(v)
CAP = CAPS
for idx, fn in enumerate(SCENES): fn._i = idx
KEY = {"fake,", "dancing.", "head.", "baboon", "true.", "weird.", "plague.", "1518.", "1518,", "party.", "troffea", "dancing.", "stare.",
       "collapses,", "again.", "30", "400", "stop.", "hot", "blood.", "more", "dancing!", "terrible", "stage,", "musicians,", "worse.",
       "exhaustion.", "died.", "next?", "september,", "shrine", "stops.", "stress.", "snapped.", "1374,", "rhine", "chicken.", "chicken",
       "1945.", "neck.", "chop!", "up.", "head.", "peck", "what?!", "alive.", "gurgle.", "mike.", "eyedropper,", "grows!", "2.5", "8",
       "brain", "stem,", "clot", "luck.", "superstar.", "25", "$10,000.", "18", "festival", "baboon.", "signalman.", "1880s.", "mistake",
       "jumper,", "jumping", "fell,", "levers", "help.", "ox", "cart.", "jack.", "trolley,", "chores", "whistle", "code.", "lever,",
       "relaxing.", "panics,", "complains", "test", "right.", "job.", "20", "9", "single", "3", "1890.", "skull", "albany", "museum",
       "believe?", "1,", "3.", "subscribe", "wait,", "what?"}
STILLS = None

def sfx(put, S, durs, L):
    def s(k, j): return S[STORY_START[k] + j]
    def d(k, j): return durs[STORY_START[k] + j]
    nb = [len(b) for _, _, b in STORIES]
    for k in range(3):
        put(L.title_jingle(), s(k, 0) + 0.25, 1.0); put(L.coin(), s(k, 0) + 0.75, 0.6); put(L.thump(), s(k, 0) + 0.75, 0.6)
        put(L.chime(), s(k, nb[k]) + 0.1, 0.6)
    def hops(t0, t1, every=0.42, g=0.35):
        for j in range(int(max(0, t1 - t0) / every)): put(L.thump() * g, t0 + j * every, 0.5)
    # ---- story 1: dancing feet everywhere (thumps), crowd, doctors, thuds
    put(L.squeak(), s(0, 1) + d(0, 1) * 0.3, 0.5); hops(s(0, 1) + d(0, 1) * 0.38, s(0, 2))
    put(L.seq([392, 330], 0.2, 0.18), s(0, 1) + d(0, 1) * 0.38 + 1.0, 0.5)
    hops(s(0, 2), s(0, 3), 0.42, 0.3)
    for j in range(6): put(L.crack() * 0.3, s(0, 2) + d(0, 2) * 0.85 / 6 * (j + 0.62), 0.6)
    for j in range(5): put(L.chirp(), s(0, 2) + d(0, 2) * 0.85 / 6 * (j + 0.2), 0.4)
    hops(s(0, 3), s(0, 4), 0.2, 0.25)
    for j in range(12): put(L.blip(), s(0, 3) + d(0, 3) * 0.1 + j * d(0, 3) * 0.05, 0.4)
    put(L.powerup(), s(0, 3) + d(0, 3) * 0.72, 0.6)
    for j in range(6): put(L.jump() * 0.5, s(0, 3) + d(0, 3) * 0.72 + 0.2 + j * 0.7, 0.5)
    put(L.pop(), s(0, 4) + d(0, 4) * 0.25, 0.7); put(L.ding(), s(0, 4) + d(0, 4) * 0.25 + 0.3, 0.5)
    put(L.boom() * 0.5, s(0, 4) + d(0, 4) * 0.5, 0.7); put(L.seq([262, 220, 196], 0.15, 0.2), s(0, 4) + d(0, 4) * 0.6, 0.6)
    hops(s(0, 4), s(0, 5), 0.6, 0.25)
    for j in range(6): put(L.thump() * 0.7, s(0, 5) + 0.2 + j * d(0, 5) * 0.033, 0.6)
    hops(s(0, 5) + d(0, 5) * 0.22, s(0, 6), 0.3, 0.3)
    put(L.boom() * 0.4, s(0, 5) + d(0, 5) * 0.75, 0.6); put(L.crack(), s(0, 5) + d(0, 5) * 0.75, 0.5)
    for k_, tt in enumerate((0.15, 0.3, 0.45, 0.6)): put(L.thump(), s(0, 6) + d(0, 6) * tt, 1.0); put(L.squeak(), s(0, 6) + d(0, 6) * tt - 0.15, 0.4)
    hops(s(0, 6), s(0, 6) + d(0, 6) * 0.6, 0.5, 0.25); put(L.wind(d(0, 6) * 0.4), s(0, 6) + d(0, 6) * 0.6, 0.6)
    for j in range(int(d(0, 7) * 0.55 / 0.35)): put(L.crack() * 0.2, s(0, 7) + j * 0.35, 0.4)
    put(L.chime(), s(0, 7) + d(0, 7) * 0.75, 0.6); put(L.chirp(), s(0, 7) + d(0, 7) * 0.8, 0.5)
    put(L.pop(), s(0, 8) + d(0, 8) * 0.25, 0.6); put(L.rumble(2.0), s(0, 8) + d(0, 8) * 0.45, 0.5)
    for j in range(4): put(L.crack() * 0.4, s(0, 8) + d(0, 8) * 0.45 + 0.4 + j * 0.5, 0.5)
    put(L.ding(), s(0, 8) + d(0, 8) * 0.75, 0.6)
    put(L.boom() * 0.6, s(0, 9) + d(0, 9) * 0.25, 0.7)
    for j in range(6): put(L.pop(), s(0, 9) + d(0, 9) * 0.3 + j * 0.35, 0.6); put(L.thump() * 0.4, s(0, 9) + d(0, 9) * 0.3 + j * 0.35, 0.5)
    # ---- story 2: clucks (squeaks), chop, gurgle, drips, crowd, party
    for j in range(int(d(1, 1) / 0.8)): put(L.squeak() * 0.7, s(1, 1) + j * 0.8 + 0.2, 0.5)
    hops(s(1, 1), s(1, 1) + d(1, 1) * 0.3, 0.45, 0.35); put(L.pop(), s(1, 1) + d(1, 1) * 0.6, 0.6)
    hit = s(1, 2) + d(1, 2) * 0.32
    put(L.whoosh(0.4), hit - 0.3, 0.8); put(L.crack(), hit, 1.0); put(L.thump(), hit, 1.0); put(L.boom() * 0.4, hit, 0.6)
    up = s(1, 2) + d(1, 2) * 0.6; put(L.jump(), up, 0.8); put(L.thump(), up + 0.5, 0.7); put(L.seq([523, 659, 523], 0.1, 0.2), up + 0.6, 0.6)
    for j in range(int(d(1, 3) / 0.33)): put(L.thump() * 0.25, s(1, 3) + j * 0.33, 0.4)
    for j in range(int(d(1, 3) * 0.6 / 0.65)): put(L.bubble(), s(1, 3) + d(1, 3) * 0.35 + j * 0.65, 0.6)
    put(L.squeak(), s(1, 3) + 0.3, 0.7); put(L.squeak(), s(1, 3) + 0.6, 0.7)
    for j in range(4): put(L.chirp(), s(1, 4) + j * 1.3 + 0.2, 0.5)
    put(L.squeak(), s(1, 4) + d(1, 4) * 0.1, 0.5)
    for j in range(8): put(L.bubble(), s(1, 4) + d(1, 4) * 0.45 + j * 0.12, 0.8)
    put(L.coin(), s(1, 4) + d(1, 4) * 0.7, 0.7); put(L.thump(), s(1, 4) + d(1, 4) * 0.7, 0.6)
    for j in range(int(d(1, 5) / (1 / 1.5 / 3))): put(L.bubble() * 0.6, s(1, 5) + j / 4.5, 0.4)
    put(L.rise(d(1, 5) * 0.4), s(1, 5) + d(1, 5) * 0.35, 0.5); put(L.powerup(), s(1, 5) + d(1, 5) * 0.78, 0.8)
    put(L.pop(), s(1, 6) + d(1, 6) * 0.1, 0.5); put(L.zip_(0.6), s(1, 6) + d(1, 6) * 0.3, 0.6); put(L.crack(), s(1, 6) + d(1, 6) * 0.3 + 0.6, 0.6)
    put(L.ding(), s(1, 6) + d(1, 6) * 0.45, 0.5); put(L.pop(), s(1, 6) + d(1, 6) * 0.7, 0.7)
    for j in range(int(d(1, 7) / 0.6)): put(L.blip() * 0.8, s(1, 7) + j * 0.6, 0.3)
    hops(s(1, 7) + d(1, 7) * 0.2, s(1, 7) + d(1, 7) * 0.6, 0.4, 0.3)
    for j in range(3): put(L.coin(), s(1, 7) + d(1, 7) * 0.75 + j * 0.3, 0.7)
    put(L.pop(), s(1, 7) + d(1, 7) * 0.55, 0.6)
    for j in range(18): put(L.blip(), s(1, 8) + j * d(1, 8) * 0.45 * 0.8 / 18, 0.4)
    put(L.seq([392, 330, 262], 0.2, 0.18), s(1, 8) + d(1, 8) * 0.35, 0.6)
    a2 = s(1, 8) + d(1, 8) * 0.45; put(L.powerup(), a2, 0.9); put(L.boom() * 0.4, a2, 0.6)
    for j in range(12): put(L.pop(), a2 + 0.3 + j * 0.3, 0.5)
    # ---- story 3: train chugs, whistles (dings), levers (cracks), clanks
    def chug(t0, t1, g=0.35):
        for j in range(int(max(0, t1 - t0) / 0.28)): put(L.thump() * g, t0 + j * 0.28, 0.5); put(L.gush(0.12) * 0.3, t0 + j * 0.28 + 0.1, 0.3)
    fall = s(2, 1) + d(2, 1) * 0.68
    chug(s(2, 1), fall)
    for j in range(int(d(2, 1) * 0.68 / 1.0)): put(L.jump() * 0.6, s(2, 1) + 0.4 + j * 1.0, 0.6)
    put(L.boom(), fall, 1.0); put(L.thump(), fall, 1.0); put(L.seq([330, 262, 196], 0.2, 0.18), fall + 1.0, 0.6)
    for j in range(3): put(L.crack() * 0.5, s(2, 2) + 2.1 + j * 4, 0.6)
    put(L.ding(), s(2, 2) + 0.3, 0.5)
    for j in range(5): put(L.bubble(), s(2, 2) + d(2, 2) * 0.55 + j * 0.4, 0.5)
    hops(s(2, 3), s(2, 3) + d(2, 3) * 0.45, 0.5, 0.45)
    put(L.squeak(), s(2, 3) + d(2, 3) * 0.3, 0.7); put(L.coin(), s(2, 3) + d(2, 3) * 0.62, 0.8); put(L.boom() * 0.4, s(2, 3) + d(2, 3) * 0.62, 0.5)
    put(L.ding(), s(2, 3) + d(2, 3) * 0.78, 0.6)
    for j in range(int(d(2, 4) / 0.45)): put(L.thump() * 0.25, s(2, 4) + j * 0.45, 0.4)
    for j in range(int(d(2, 4) / 1.1)): put(L.squeak() * 0.5, s(2, 4) + j * 1.1 + 0.3, 0.3)
    put(L.powerup(), s(2, 4) + d(2, 4) * 0.6, 0.6)
    chug(s(2, 5), s(2, 5) + d(2, 5) * 0.4, 0.2)
    for i in range(3): put(L.station_chime() if False else L.ding(1568), s(2, 5) + d(2, 5) * 0.15 + i * 0.45, 0.7)
    put(L.crack(), s(2, 5) + d(2, 5) * 0.5 + 0.4, 0.9); put(L.thump(), s(2, 5) + d(2, 5) * 0.5 + 0.4, 0.8); put(L.coin(), s(2, 5) + d(2, 5) * 0.55 + 0.4, 0.6)
    put(L.pop(), s(2, 5) + d(2, 5) * 0.72, 0.5)
    chug(s(2, 6), s(2, 6) + d(2, 6) * 0.3); put(L.brakes(1.0), s(2, 6) + d(2, 6) * 0.2, 0.6)
    put(L.squeak(), s(2, 6) + d(2, 6) * 0.35, 0.8); put(L.pop(), s(2, 6) + d(2, 6) * 0.35, 0.7)
    put(L.whoosh(0.6), s(2, 6) + d(2, 6) * 0.55, 0.7); put(L.thump(), s(2, 6) + d(2, 6) * 0.55 + 0.8, 0.7)
    chug(s(2, 6) + d(2, 6) * 0.75, s(2, 7))
    for i in range(2): put(L.ding(1568), s(2, 7) + d(2, 7) * 0.2 + i * 0.45, 0.6)
    for tt in (0.3, 0.45, 0.6): put(L.crack(), s(2, 7) + d(2, 7) * tt, 0.8); put(L.ding(), s(2, 7) + d(2, 7) * tt + 0.15, 0.5)
    put(L.powerup(), s(2, 7) + d(2, 7) * 0.75, 0.9)
    for j in range(5): put(L.coin(), s(2, 8) + d(2, 8) * 0.15 + j * d(2, 8) * 0.06, 0.6)
    for j in range(9): put(L.blip(), s(2, 8) + d(2, 8) * 0.4 + j * d(2, 8) * 0.25 / 9, 0.5)
    put(L.ding(), s(2, 8) + d(2, 8) * 0.65, 0.6); put(L.boom() * 0.4, s(2, 8) + d(2, 8) * 0.75, 0.6); put(L.seq([330, 262], 0.2, 0.18), s(2, 8) + d(2, 8) * 0.8, 0.6)
    put(L.rise(1.0), s(2, 9) + d(2, 9) * 0.3, 0.5); put(L.chime(), s(2, 9) + d(2, 9) * 0.5, 0.6); put(L.powerup(), s(2, 9) + d(2, 9) * 0.75, 0.8)
    # ---- intro
    for tt in (2.0, 3.0, 4.0): put(L.pop(), tt, 0.8); put(L.thump(), tt, 0.5)
    for i in range(3): put(L.pop(), S[-2] + 0.6 + i * 0.5, 0.8)
