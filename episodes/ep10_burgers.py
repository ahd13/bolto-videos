"""Episode 10: WHAT IF - What if you ate only burgers for 30 days?
(burgers rain onto Bolto's plate, day counter runs to 30 -> 2003: a filmmaker eats 3 fast food meals a day for a month
 -> calorie meter blows past "normal" -> scale: +11 kg, cholesterol up -> treadmill for 14 months -> PLOT TWIST: an Iowa
 teacher eats the same fast food 90 days and loses ~17 kg -> 2,000 calories + walking; the 5th burger is the villain -> outro)
Facts (checked 2026-12-06):
- Super Size Me (Morgan Spurlock): Feb 1 - Mar 2, 2003, three fast food meals a day for 30 days, claimed ~5,000 kcal/day
  (a man is generally advised ~2,500), gained 24.5 lb (11.1 kg), cholesterol rose to 230 mg/dL; took 5 months to lose
  20.1 lb and 9 more months for the last 4.5 lb (14 months). (Wikipedia, CBS, Scientific American)
- John Cisna, science teacher, Iowa (fall 2013, reported Jan 2014): ate only food from the same chain for 90 days,
  2,000 kcal/day limit, walked 45 minutes a day 4-5 days a week, lost 37 lb (16.8 kg). (CBS News, Washington Times, TIME)
- No brand names or logos are drawn.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title
from rig import bolto_anim, hop
from people import person

OUT = "bolto_10_burgers"
VOICE = [
 "Burgers for breakfast, lunch and dinner. For thirty days. What could go wrong?",
 "In two thousand three, a filmmaker tried it: three fast food meals a day.",
 "About five thousand calories a day. That's two days of food... every day!",
 "After thirty days: eleven extra kilos! And his cholesterol shot way up.",
 "Losing it all? That took him more than a year.",
 "Plot twist! A teacher in Iowa ate the same fast food for ninety days... and lost almost seventeen kilos!",
 "His trick? Two thousand calories a day, plus walking. The burger isn't the villain... the fifth one is.",
 "What should Bolto try next? Follow for more!",
]
CAP = [
 "Burgers for breakfast, lunch and dinner. For 30 days. What could go wrong?",
 "In 2003, a filmmaker tried it: 3 fast food meals a day.",
 "About 5,000 calories a day. That's 2 days of food... every day!",
 "After 30 days: 11 extra kilos! And his cholesterol shot way up.",
 "Losing it all? That took him more than a year.",
 "Plot twist! A teacher in Iowa ate the same fast food for 90 days... and lost almost 17 kilos!",
 "His trick? 2,000 calories a day, plus walking. The burger isn't the villain... the fifth one is.",
 "What should Bolto try next? Follow for more!",
]
KEY = {"burgers", "30", "days.", "wrong?", "2003,", "filmmaker", "3", "meals", "month.", "5,000", "calories", "2",
       "food...", "every", "day!", "11", "kilos!", "cholesterol", "year.", "plot", "twist!", "iowa", "90", "days,",
       "days...", "lost", "17", "2,000", "walking.", "villain...", "fifth", "is.", "day.", "next?", "more!"}
STILLS = [3.0, 3.0, 3.2, 2.6, 2.0, 6.2, 5.6, 3.0]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255)
BUN = (226, 150, 64); BUND = (190, 112, 44); PATTY = (110, 62, 40); LETT = (90, 190, 80); CHEESE = (255, 200, 50)
TOM = (220, 64, 56)
WALL = (150, 70, 70); WALL2 = (170, 86, 82); TILE1 = (186, 176, 178); TILE2 = (128, 118, 132)
FLOOR = 1250
TBL = 1010   # table top y

# ---------------- helpers ----------------
def burger(c, x, y, s=1.0, face=True, angry=False, mouth="smile", t=0.0):
    """Cartoon burger standing with its bottom at (x, y)."""
    k = s
    c.rect(x - 80 * k, y - 34 * k, x + 80 * k, y, fill=BUN, w=5, r=14 * k)                  # bottom bun
    c.rect(x - 90 * k, y - 56 * k, x + 90 * k, y - 30 * k, fill=PATTY, w=5, r=10 * k)        # patty
    c.poly([(x - 86 * k, y - 56 * k), (x + 86 * k, y - 56 * k), (x + 40 * k, y - 40 * k), (x, y - 50 * k), (x - 50 * k, y - 38 * k)], fill=CHEESE, w=4)
    for i in range(5):
        lx = x - 80 * k + i * 40 * k
        c.ell(lx, y - 62 * k, 24 * k, 9 * k, fill=LETT, w=4)
    c.ell(x, y - 66 * k, 88 * k, 62 * k, fill=BUN, w=0)
    c.rect(x - 92 * k, y - 66 * k, x + 92 * k, y - 60 * k, fill=BUN, w=0)
    c.arc(x, y - 66 * k, 88 * k, 62 * k, 180, 360, fill=INK, w=5)
    c.line([(x - 90 * k, y - 64 * k), (x + 90 * k, y - 64 * k)], fill=INK, w=5)
    for sx, sy in ((-40, -100), (-5, -114), (32, -102), (56, -84), (-62, -80)):
        c.rect(x + (sx - 5) * k, y + (sy - 3) * k, x + (sx + 5) * k, y + (sy + 3) * k, fill=(255, 240, 200), w=0)
    if not face: return
    ey = y - 88 * k
    for sx in (-24, 24):
        c.rect(x + (sx - 6) * k, ey - 9 * k, x + (sx + 6) * k, ey + 9 * k, fill=INK, w=0)
    if angry:
        c.line([(x - 40 * k, ey - 26 * k), (x - 10 * k, ey - 14 * k)], fill=INK, w=8)
        c.line([(x + 40 * k, ey - 26 * k), (x + 10 * k, ey - 14 * k)], fill=INK, w=8)
    my = y - 50 * k
    if mouth == "o": c.ell(x, my, 10 * k, 10 * k, fill=(120, 36, 50), w=4)
    elif mouth == "evil":
        c.rect(x - 34 * k, my - 6 * k, x + 34 * k, my + 10 * k, fill=(120, 36, 50), w=4)
        for i in range(4): c.rect(x + (-28 + i * 16) * k, my - 6 * k, x + (-18 + i * 16) * k, my, fill=WHITE, w=0)

def diner(c, t, window=True):
    """Diner: red wall, big window to the sky, chequered floor."""
    c.rect(-10, -10, W + 10, 340, fill=WALL, w=0)
    c.rect(-10, 340, 110, FLOOR, fill=WALL, w=0); c.rect(970, 340, W + 10, FLOOR, fill=WALL, w=0)
    c.rect(-10, 760, W + 10, FLOOR, fill=WALL, w=0)
    c.rect(-10, 940, W + 10, 980, fill=(240, 236, 228), w=5)
    for k in range(10): c.rect(k * 120, 980, k * 120 + 60, FLOOR, fill=WALL2, w=0)
    c.rect(110, 340, 970, 760, fill=None, ol=(240, 240, 235), w=18)
    c.line([(540, 340), (540, 760)], fill=(240, 240, 235), w=12)
    c.rect(90, 320, 990, 780, fill=None, ol=INK, w=6)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=TILE1, w=6)
    for r in range(6):
        for k in range(10):
            if (r + k) % 2: c.rect(k * 120, FLOOR + r * 120, k * 120 + 120, FLOOR + r * 120 + 120, fill=TILE2, w=0)
    c.rect(-10, FLOOR - 20, W + 10, FLOOR, fill=(60, 60, 70), w=5)

def table(c, x, wd=230):
    c.rect(x - wd, TBL, x + wd, TBL + 30, fill=(230, 230, 236), w=6)
    c.rect(x - 16, TBL + 30, x + 16, FLOOR - 16, fill=(150, 150, 160), w=5)
    c.rect(x - 90, FLOOR - 22, x + 90, FLOOR, fill=(120, 120, 130), w=5)

def plate(c, x):
    c.ell(x, TBL - 6, 130, 18, fill=WHITE, w=5)

def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=52):
    q = back(u / 0.3)
    if q <= 0: return
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 64, 540 + wdt / 2 * q, y + 64, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def calendar(c, x, y, top, big, flip_u=1.0, sz=64):
    c.rect(x - 130, y - 100, x + 130, y + 100, fill=WHITE, w=6, r=8)
    c.rect(x - 130, y - 100, x + 130, y - 44, fill=RED, w=6, r=8)
    c.text(top, x, y - 72, 22, fill=WHITE, sw=0)
    if flip_u < 1: c.rect(x - 110, y - 36, x + 110, y - 36 + 130 * (1 - flip_u), fill=(220, 220, 228), w=0)
    c.text(big, x, y + 28, sz, fill=INK, sw=0)
    for k in (-60, 60): c.ell(x + k, y - 100, 10, 14, fill=(150, 150, 160), w=4)

def belly(c, x, feet, grow, shirt):
    """Puffs a person's belly out (grow 0..1) on top of a person drawn at (x, feet), scale 1."""
    if grow <= 0.02: return
    c.ell(x, feet - 130, 40 + 46 * grow, 44 + 26 * grow, fill=shirt, w=5)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: burgers rain onto Bolto's plate, stack grows, day counter races to 30
    c = sky(t); diner(c, t)
    table(c, 400); plate(c, 400)
    drops = [0.25 + i * 0.55 for i in range(6)]
    h = 0
    for i, td in enumerate(drops):
        u = t - td
        if u < 0: break
        y_land = TBL - 12 - h
        if u < 0.35: y = lerp(-120, y_land, (u / 0.35) ** 2)
        else: y = y_land - 40 * abs(math.sin((u - 0.35) * 12)) * max(0, 1 - (u - 0.35) / 0.35)
        burger(c, 400 + (8 if i % 2 else -8), y, 0.62, mouth="o" if u < 0.5 else "smile")
        h += 72
        c.shake(t, td + 0.35, dur=0.18, amp=9)
    day = min(30, 1 + int(t / max(0.1, dur - 0.6) * 30))
    calendar(c, 820, 520, "DAY", f"{day}", ease((t * 8) % 1), sz=60)
    title(c, t, "ONLY BURGERS?", y=200)
    arms = "pump" if t < 1.6 else ("point_l" if t < 3.2 else "shrug")
    bolto_anim(c, 820, FLOOR, t, arms=arms, talk=True, look=-1, mouth="grin" if t < 3.2 else "o")
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def film_cam(c, x, y, t):
    c.line([(x, y + 60), (x - 60, FLOOR)], fill=INK, w=8); c.line([(x, y + 60), (x + 60, FLOOR)], fill=INK, w=8)
    c.line([(x, y + 60), (x, FLOOR)], fill=INK, w=8)
    c.rect(x - 70, y - 30, x + 60, y + 60, fill=(60, 60, 72), w=6, r=6)
    c.poly([(x + 60, y), (x + 120, y - 26), (x + 120, y + 86), (x + 60, y + 60)], fill=(80, 80, 96), w=5)
    for k, ox in enumerate((-40, 20)):
        a = t * 6 + k
        c.ell(x + ox, y - 74, 40, 40, fill=(80, 80, 96), w=6)
        c.line([(x + ox, y - 74), (x + ox + 30 * math.cos(a), y - 74 + 30 * math.sin(a))], fill=WHITE, w=6)
    if int(t * 2) % 2: c.ell(x - 50, y - 12, 8, 8, fill=RED, w=0)

def clapper(c, x, y, u, txt):
    q = back(u / 0.3)
    if q <= 0: return
    ang = 0 if u > 0.55 else 18 * (1 - ease((u - 0.3) / 0.25)) if u > 0.3 else 18
    c.rect(x - 150 * q, y, x + 150 * q, y + 130 * q, fill=(40, 40, 48), w=6)
    if q > 0.7: c.text(txt, x, y + 70, 56, fill=WHITE, sw=0)
    ex = x + 150 * math.cos(math.radians(-ang)); ey = y - 300 * math.sin(math.radians(ang)) / 2
    c.poly([(x - 150 * q, y - 36), (ex, ey - 36), (ex, ey), (x - 150 * q, y)], fill=WHITE, w=6)
    for k in range(4): c.line([(x - 120 + k * 80, y - 36), (x - 90 + k * 80, y)], fill=INK, w=10)

def s2(t, dur):  # 2003: a filmmaker films himself eating; clapper claps; 3 meals a day pop in
    c = sky(t, kind="day"); diner(c, t)
    table(c, 640, 130); plate(c, 640)
    for i in range(2): burger(c, 610 + i * 60, TBL - 12, 0.32, face=False)
    film_cam(c, 170, 900, t)
    bite = int(t * 2.2) % 2
    hx = 420
    person(c, hx, FLOOR, t, shirt=(70, 120, 200), hair=(60, 44, 36), arms=((8, 0), (60, 120 if bite else 70)), talk=bite == 1, mouth="o" if bite else "smile")
    if bite: burger(c, hx + 78, FLOOR - 190, 0.3, face=False)
    else: burger(c, hx + 112, FLOOR - 172, 0.3, face=False)
    clapper(c, 540, 220, t - 0.2, "2003")
    c.shake(t, 0.75, dur=0.2, amp=12)
    for i, (lab, td) in enumerate((("8 AM", 2.2), ("1 PM", 2.7), ("7 PM", 3.2))):
        q = back((t - td) / 0.3)
        if q <= 0: continue
        bx = 230 + i * 310; by = 560
        c.rect(bx - 120 * q, by - 110 * q, bx + 120 * q, by + 110 * q, fill=WHITE, w=6, r=20)
        if q > 0.8:
            burger(c, bx, by + 30 + 6 * math.sin(t * 6 + i), 0.55, mouth="smile")
            c.text(lab, bx, by - 80, 26, fill=RED, sw=0)
    a = ease(t / 1.2); bx = lerp(1060, 900, a)
    bolto_anim(c, bx, FLOOR, t, arms="point_l" if t > 2.2 else "talk", walk=(1060 - bx) / 140 if a < 1 else None,
               talk=True, look=-1, mouth="smile")
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # calorie meter: burgers feed it, it passes NORMAL 2,500 and blows the top off at 5,000
    c = sky(t, kind="day"); diner(c, t)
    mx, y0, y1 = 330, 1160, 420                     # meter: bottom y0, top y1
    t_boom = 2.6
    lvl = min(1.0, ease(t / t_boom) * 1.0)
    cal = int(5000 * lvl / 50) * 50
    c.rect(mx - 90, y1, mx + 90, y0, fill=(230, 236, 246), w=8, r=20)
    fy = lerp(y0, y1 + 10, lvl)
    col = GRN if cal < 2500 else (ORG if cal < 4200 else RED)
    if fy < y0 - 12: c.rect(mx - 80, fy, mx + 80, y0 - 8, fill=col, w=0, r=14)
    my = (y0 + y1) / 2
    c.line([(mx - 110, my), (mx + 110, my)], fill=INK, w=8)
    c.text("NORMAL", mx + 210, my - 20, 26, fill=WHITE, sw=8); c.text("2,500", mx + 210, my + 22, 30, fill=GRN, sw=8)
    c.rect(mx - 110, y0, mx + 110, y0 + 60, fill=(80, 80, 96), w=6)
    c.text(f"{cal:,}", mx, y0 + 32, 32, fill=YEL, sw=0)
    for i in range(5):  # burgers flying into the meter top
        u = t - 0.2 - i * 0.45
        if 0 < u < 0.5:
            a = u / 0.5
            burger(c, lerp(900, mx, a), lerp(900, y1 - 30, a) - 260 * 4 * a * (1 - a), 0.4, mouth="o")
    if t > t_boom:
        u = t - t_boom
        rnd = random.Random(3)
        for k in range(10):
            vx = rnd.uniform(-420, 420); vy = rnd.uniform(-700, -300)
            x = mx + vx * u; y = y1 + vy * u + 900 * u * u
            if y < FLOOR: c.rect(x - 12, y - 12, x + 12, y + 12, fill=RED if k % 2 else YEL, w=4)
        stamp(c, u - 0.3, "2 DAYS OF FOOD!", y=260, col=RED, fg=WHITE, sz=44)
    else:
        title(c, t, "CALORIES", y=200, col=WHITE)
    bolto_anim(c, 860, FLOOR, t, arms="talk" if t < t_boom else "flail", talk=True, look=-1, mouth="o" if t > t_boom else "smile")
    zb = (ease((t - t_boom) / 0.2) * (1 - ease((t - t_boom - 0.7) / 0.4))) if t > t_boom else 0
    c.shake(t, t_boom, dur=0.35, amp=20, zoom=1.0 + 0.2 * zb, fx=540, fy=800)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

ORG = (255, 140, 40)

def scale_box(c, x, val, hot):
    c.rect(x - 130, FLOOR - 50, x + 130, FLOOR, fill=(230, 230, 236), w=6, r=10)
    c.rect(x - 60, FLOOR - 44, x + 60, FLOOR - 14, fill=(40, 50, 60), w=4, r=4)
    c.text(val, x, FLOOR - 29, 20, fill=RED if hot else GRN, sw=0)

def heart(c, x, y, s, col=RED):
    c.ell(x - 30 * s, y - 20 * s, 34 * s, 30 * s, fill=col, w=0); c.ell(x + 30 * s, y - 20 * s, 34 * s, 30 * s, fill=col, w=0)
    c.poly([(x - 62 * s, y - 12 * s), (x + 62 * s, y - 12 * s), (x, y + 60 * s)], fill=col, w=0)

def s4(t, dur):  # bathroom scale: he steps on, belly puffs, +11 KG slam, cholesterol heart sweats, arrow up
    c = sky(t); diner(c, t)
    t_on = 1.0; t_hit = 1.6
    sx = 420
    a = ease(t / t_on); x = lerp(120, sx, a)
    on = t > t_on
    grow = ease((t - t_on) / 0.6) if on else 0
    feet = FLOOR - 50 if on else FLOOR
    if t_on - 0.15 < t < t_on + 0.1: feet = FLOOR - 50 + 20  # step up
    scale_box(c, sx, f"{int(67 + 11 * grow)} KG" if on else "-- KG", hot=t > t_hit)
    person(c, x, feet, t, shirt=(70, 120, 200), hair=(60, 44, 36), walk=(x - 120) / 140 if t < t_on else None,
           arms="up" if t > t_hit else "down", mouth="o" if t > t_hit else "line")
    belly(c, x, feet, grow, (70, 120, 200))
    if t > t_hit: stamp(c, t - t_hit, "+11 KG!", y=430, col=RED, fg=WHITE, sz=70)
    else: title(c, t, "DAY 30", y=200, col=WHITE)
    if t > 2.3:
        q = back((t - 2.3) / 0.3)
        hx, hy = 780, 640
        heart(c, hx, hy + 4 * math.sin(t * 20), q)
        if q > 0.8:
            c.text("CHOLESTEROL", hx, hy + 110, 26, fill=YEL, sw=8)
            c.arrow(hx + 110, hy + 40, hx + 110, hy - 80 - 20 * ease((t - 2.5) / 0.4), RED, w=16)
            c.ell(hx - 60, hy - 70 + (t * 90) % 40, 8, 12, fill=(140, 210, 255), w=4)
    bolto_anim(c, 860, FLOOR, t, arms="talk" if t < t_hit else ("cover" if t < 2.3 else "point_l"), talk=True, look=-1,
               mouth="o" if t > t_hit else "smile")
    c.shake(t, t_hit, dur=0.3, amp=18, zoom=1.0 + 0.3 * ease((t - t_hit) / 0.25) if t_hit < t < 2.3 else 1.0, fx=sx, fy=1000)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def treadmill(c, x, t):
    c.rect(x - 200, FLOOR - 60, x + 200, FLOOR - 20, fill=(60, 60, 72), w=6, r=16)
    for k in range(8):
        lx = x - 190 + ((k * 50 - t * 400) % 380)
        c.line([(lx, FLOOR - 56), (lx, FLOOR - 24)], fill=(110, 110, 124), w=5)
    c.rect(x - 200, FLOOR - 20, x + 200, FLOOR, fill=(90, 90, 104), w=5)
    c.line([(x + 180, FLOOR - 60), (x + 230, FLOOR - 300)], fill=INK, w=12)
    c.rect(x + 200, FLOOR - 330, x + 290, FLOOR - 280, fill=(60, 60, 72), w=5, r=6)

def s5(t, dur):  # treadmill at night, months flip 1..14, he jogs and sweats
    c = sky(t, kind="night"); diner(c, t)
    tx = 380
    treadmill(c, tx, t)
    person(c, tx, FLOOR - 60, t, shirt=(70, 120, 200), hair=(60, 44, 36), walk=t * 2.6,
           arms=((40 + 30 * math.sin(t * 16), 90), (40 - 30 * math.sin(t * 16), 90)), mouth="o")
    belly(c, tx, FLOOR - 60, max(0, 1 - t / dur), (70, 120, 200))
    for k in range(3):
        c.ell(tx + 60 - k * 40, FLOOR - 300 + ((t * 120 + k * 30) % 60), 8, 12, fill=(140, 210, 255), w=4)
    m = min(14, 1 + int(t / max(0.1, dur - 0.5) * 14))
    calendar(c, 820, 520, "MONTH", f"{m}", ease((t * 6) % 1))
    title(c, t, "LOSE IT ALL?", y=200, col=WHITE)
    bolto_anim(c, 860, FLOOR, t, arms="shrug" if t < 1.3 else "hips", talk=True, look=-1, mouth="o" if t < 1.3 else "smile")
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # PLOT TWIST slam, Iowa teacher with a chalkboard, 90 days, belly shrinks, -17 KG, Bolto jumps
    c = sky(t, kind="day"); diner(c, t)
    t_tw = 0.0
    q = back(t / 0.25)
    # chalkboard
    c.rect(130, 380, 560, 700, fill=(40, 80, 60), w=8)
    c.text("IOWA", 345, 450, 40, fill=WHITE, sw=0)
    d = min(90, int(ease((t - 1.4) / 3.0) * 90)) if t > 1.4 else 0
    c.text(f"DAY {d}", 345, 540, 40, fill=YEL, sw=0)
    c.text("2,000 CAL", 345, 630, 30, fill=WHITE, sw=0)
    if t < 1.4:
        c.rect(540 - 360 * q, 520 - 120 * q, 540 + 360 * q, 520 + 120 * q, fill=YEL, w=10, r=24)
        if q > 0.7: c.text("PLOT TWIST!", 540, 524, 64, fill=INK, sw=0)
    shrink = ease((t - 1.4) / 3.2) if t > 1.4 else 0
    a = ease((t - 0.6) / 1.4); px_ = lerp(-80, 360, a)
    person(c, px_, FLOOR, t, shirt=(240, 240, 235), tie=(200, 50, 50), glasses=True, hair=(120, 110, 100),
           walk=(px_ + 80) / 140 if 0 < a < 1 else None, arms="point" if a >= 1 else "down", talk=a >= 1, mouth="smile")
    belly(c, px_, FLOOR, 1 - shrink, (240, 240, 235))
    burger(c, px_ + 100, FLOOR - 140 + 6 * math.sin(t * 5), 0.3, face=False) if a >= 1 else None
    t_hit = 5.6
    if t > t_hit:
        stamp(c, t - t_hit, "-17 KG!", y=300, col=GRN, fg=WHITE, sz=70)
    elif t > 1.4: title(c, t - 1.4, "90 DAYS", y=200, col=WHITE)
    hp, sq, st = hop(t, t_hit - 0.3, air=0.45, h=160)
    bolto_anim(c, 860, FLOOR - hp, t, squash=sq, arms="up" if st == "air" else ("cover" if t < 1.4 else "talk"),
               jump=1.0 if st == "air" else 0.0, talk=True, look=-1, mouth="o" if t < 1.4 or st == "air" else "grin")
    c.shake(t, 0.2, dur=0.3, amp=16, zoom=1.0 + 0.2 * ease(t / 0.2) if t < 1.4 else 1.0)
    c.shake(t, t_hit - 0.3 + 0.14 + 0.45, dur=0.25, amp=12)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def shoe(c, x, y, s=1.0):
    c.rect(x - 60 * s, y - 30 * s, x + 40 * s, y, fill=WHITE, w=5, r=12 * s)
    c.rect(x - 60 * s, y - 70 * s, x - 10 * s, y - 24 * s, fill=WHITE, w=5, r=10 * s)
    c.rect(x - 64 * s, y - 6 * s, x + 46 * s, y + 6 * s, fill=(200, 60, 60), w=4)

def s7(t, dur):  # 2,000 + a walking shoe; then 5 burgers stack, the 5th one turns out to be the villain
    c = sky(t); diner(c, t)
    table(c, 420, 220); plate(c, 420)
    t_stack = 2.4; t_evil = 4.7
    if t < t_stack:
        q = back(t / 0.3)
        c.rect(420 - 200 * q, 520 - 80 * q, 420 + 200 * q, 520 + 80 * q, fill=WHITE, w=6, r=20)
        if q > 0.8: c.text("2,000", 420, 520, 60, fill=GRN, sw=0)
        q2 = back((t - 0.9) / 0.3)
        if q2 > 0:
            shoe(c, 420 + 30 * math.sin(t * 8), 760 - abs(math.sin(t * 8)) * 30, 1.2 * q2)
        burger(c, 420, TBL - 12, 0.62, mouth="smile")
    else:
        h = 0
        for i in range(5):
            td = t_stack + i * 0.3
            u = t - td
            if u < 0: break
            y_land = TBL - 12 - h
            y = lerp(-120, y_land, min(1, (u / 0.25) ** 2)) if u < 0.25 else y_land
            evil = i == 4 and t > t_evil
            wob = 10 * math.sin(t * 18) if evil else 0
            burger(c, 420 + wob, y - (abs(math.sin(t * 9)) * 20 if evil else 0), 0.62,
                   angry=evil, mouth="evil" if evil else ("o" if i == 4 else "smile"))
            h += 72
            c.shake(t, td + 0.25, dur=0.15, amp=7)
        if t > t_evil:
            c.text("MWAHAHA", 420, TBL - 72 * 5 - 120, 34, fill=RED, sw=8)
            stamp(c, t - t_evil - 0.3, "THE VILLAIN", y=220, col=RED, fg=WHITE)
    if t < t_stack: title(c, t, "HIS TRICK", y=200, col=GRN, fg=WHITE)
    arms = "talk" if t < t_stack else ("point_l" if t < t_evil else "hips")
    bolto_anim(c, 860, FLOOR, t, arms=arms, talk=True, look=-1, mouth="o" if t > t_evil else "smile")
    z = 1.0 + 0.2 * ease((t - t_evil) / 0.3) if t > t_evil else 1.0
    c.shake(t, t_evil, dur=0.3, amp=14, zoom=z, fx=560, fy=TBL - 330)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # Bolto takes ONE burger, happy; then the outro with burgers orbiting
    if t < 1.6:
        c = sky(t); diner(c, t)
        table(c, 420, 220); plate(c, 420)
        burger(c, 420, TBL - 12, 0.62, mouth="smile")
        bolto_anim(c, 820, FLOOR, t, arms="pump" if t < 0.8 else "shrug", talk=True, mouth="grin", look=-1)
        c.text("JUST ONE!", 540, 300, 56, fill=YEL, sw=10)
        c.camera(1.0 + 0.15 * ease(t / 1.5), 600, 950)
        caption(c, CAP[7], dur, t, y=1480); return c.out()
    u = t - 1.6
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(u / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = u * 2.4
    by = 820 + 50 * math.sin(ang * 2)
    bxp = 540 + 360 * math.sin(ang + math.pi / 2)
    hp, sq, st = hop(u, 0.5, air=0.45, h=120)
    if math.sin(ang) < 0: burger(c, bxp, by, 0.5, mouth="smile")
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < u < 1.2, jump=1.0 if st == "air" else 0.0)
    if math.sin(ang) >= 0: burger(c, bxp, by, 0.5, mouth="smile")
    if u > 0.5:
        pp = 1 + 0.05 * math.sin(u * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(u, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    rng = L.rng
    # s1: each burger falls (whoosh) and lands (thump + squeak), calendar flicks, ding at 30
    for i in range(6):
        put(L.tone(1200, 500, 0.3, 0.2) * 0.25, S[0] + 0.25 + i * 0.55, 0.5)
        put(L.thump(), S[0] + 0.6 + i * 0.55, 0.8); put(L.squeak(), S[0] + 0.62 + i * 0.55, 0.6)
    for k in range(int(durs[0] / 0.25)): put(L.blip(), S[0] + k * 0.25, 0.25)
    put(L.ding(), S[0] + durs[0] - 0.6, 0.7)
    # s2: footsteps, clapper clap, camera whirr, chomps, three meal pops
    for k in range(4): put(L.thump() * 0.3, S[1] + 0.1 + k * 0.3, 0.5)
    put(L.crack(), S[1] + 0.75, 0.9)
    put(L.lp(rng.standard_normal(int(durs[1] * L.SR)), 8) * 0.05, S[1], 0.4)
    for k in range(int(durs[1] / 0.9)): put(L.crack() * 0.3, S[1] + 0.45 + k * 0.9, 0.5)
    for k, td in enumerate((2.2, 2.7, 3.2)): put(L.pop(), S[1] + td, 0.9); put(L.sq(660 + k * 220, 0.12, 0.2), S[1] + td + 0.05, 0.5)
    # s3: burgers fly into the meter, rising tone, boom at 5,000
    for i in range(5): put(L.whoosh(0.3), S[2] + 0.2 + i * 0.45, 0.5); put(L.coin(), S[2] + 0.65 + i * 0.45, 0.35)
    put(L.rise(2.4), S[2] + 0.2, 0.5)
    put(L.boom(), S[2] + 2.6, 1.0); put(L.crack(), S[2] + 2.62, 0.7); put(L.pop(), S[2] + 2.9, 0.8)
    # s4: steps, scale creak, spring, buzzer, heartbeat
    for k in range(4): put(L.thump() * 0.35, S[3] + 0.1 + k * 0.25, 0.5)
    put(L.tone(200, 900, 0.5, 0.3) * 0.4, S[3] + 1.0, 0.6)
    put(L.sq(110, 0.4, 0.3, 0.3), S[3] + 1.6, 0.9); put(L.thump(), S[3] + 1.6, 0.8)
    for k in range(4): put(L.thump() * 0.6, S[3] + 2.3 + k * 0.35, 0.6)
    # s5: treadmill hum + jog steps, page flips, tired sigh tone
    put(L.lp(rng.standard_normal(int(durs[4] * L.SR)), 6) * 0.08, S[4], 0.5)
    for k in range(int(durs[4] / 0.19)): put(L.thump() * 0.25, S[4] + k * 0.19, 0.4)
    for k in range(14): put(L.zip_(0.06), S[4] + k * max(0.1, durs[4] - 0.5) / 14, 0.35)
    put(L.tone(500, 200, 0.5, 0.3) * 0.3, S[4] + 1.3, 0.5)
    # s6: twist slam, chalk ticks, footsteps, jump, power-up at -17 KG
    put(L.boom(), S[5] + 0.15, 0.9); put(L.seq([988, 784, 988, 1319], 0.08, 0.18), S[5] + 0.3, 0.6)
    for k in range(5): put(L.thump() * 0.3, S[5] + 0.7 + k * 0.28, 0.5)
    for k in range(15): put(L.blip(), S[5] + 1.4 + k * 0.2, 0.25)
    put(L.jump(), S[5] + 5.4, 0.8); put(L.powerup(), S[5] + 5.6, 0.7); put(L.thump(), S[5] + 5.89, 0.8)
    # s7: "2,000" ding, shoe squeaks, stack thumps, villain sting + evil laugh blips
    put(L.ding(), S[6] + 0.1, 0.7)
    for k in range(4): put(L.squeak(), S[6] + 1.0 + k * 0.39, 0.7)
    for i in range(5): put(L.thump(), S[6] + 2.65 + i * 0.3, 0.7)
    put(L.sq(147, 0.6, 0.28, 0.4), S[6] + 4.7, 0.9); put(L.crack(), S[6] + 4.7, 0.6)
    put(L.seq([330, 294, 262, 247, 220], 0.09, 0.2), S[6] + 5.0, 0.7)
    # s8: happy chime, outro jump
    put(L.chime(), S[7] + 0.1, 0.6); put(L.thump(), S[7] + 1.6 + 1.09, 0.6)
