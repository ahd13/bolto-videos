"""Episode 27: TRUE STORY - the craziest Olympic marathon ever (St. Louis, 1904)
(cold open: the 'winner' jogs across the finish line looking fresh... then the car he rode in rolls up behind him ->
 rewind 3 hours -> 32 runners, boiling heat, dust, cars in front of them -> one well halfway, the organizer wants to
 test thirst -> Felix Carvajal, Cuban mailman, lost his money gambling, snips his long pants into shorts -> rotten
 apples, cramps, a nap mid-race -> a dog chases a South African runner a mile off course -> Fred Lorz: cramps at mile
 9, hops in a car, it breaks down, he jogs in and 'wins' -> busted, disqualified -> Thomas Hicks: egg whites, brandy
 and strychnine (rat poison), practically carried over the line -> guess his time: 3:28 -> wait, what? the napper
 still finished 4th -> car guy or nap guy? -> outro)
Facts (checked 2026-12-12):
- 30 Aug 1904, St. Louis Olympics. About 90 F (32 C) at the 3 p.m. start, dusty country roads, officials' and
  doctors' cars drove ahead kicking up dust. 32 starters, 14 finishers. The only water was a well at about the
  halfway mark (12 miles); organizer James E. Sullivan wanted to study purposeful dehydration. (Wikipedia "Athletics
  at the 1904 Summer Olympics - Men's marathon"; Smithsonian Magazine "The 1904 Olympic Marathon May Have Been the
  Strangest Ever")
- Fred Lorz dropped out with cramps after 9 miles and rode in a car (an "11-mile ride", Smithsonian); the car broke
  down around mile 19, he jogged back in, crossed first (3:13) and was hailed as the winner, then disqualified when
  the truth came out.
- Thomas Hicks won in 3:28:53, the slowest winning time in Olympic marathon history. His handlers gave him several
  doses of strychnine (a rat poison) mixed with egg whites and brandy; he had to be held up / carried over the line.
- Felix Carvajal, a Cuban postman, lost his money gambling in New Orleans and hitchhiked to St. Louis; ran in street
  clothes with his trousers cut into shorts; ate rotten apples from an orchard, got cramps, lay down for a nap, and
  still finished 4th.
- A South African runner (Len Taunyane / "Len Tau") was chased about a mile off course by a dog and finished 9th.
No real person's likeness: all runners, officials and the crowd are generic pixel characters. No brands or logos.
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, big_x, title as _title
from rig import bolto_anim, hop, SEAT
from people import person
from props import dog, old_car, apple_tree, apple, well, _shade

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)

OUT = "bolto_27_marathon_1904"
VOICE = [
 "Nineteen oh four, the Olympic marathon. The winner crosses the line looking super fresh. Funny thing... he rode eleven miles in a car.",
 "Wait. Rewind. Three hours earlier.",
 "Thirty-two runners. Boiling heat, roads made of dust, and cars driving right in front of them. Cough, cough.",
 "Water? Just one well, halfway. The organizer wanted to test thirst. Great plan, buddy.",
 "Meet Felix Carvahal, a Cuban mailman. He lost his money gambling on the way, so he runs in street clothes, long pants cut into shorts.",
 "Starving, he grabs some apples. They're rotten. Cramps! So he lies down... and takes a nap. In the Olympics!",
 "Then a dog chases a South African runner a whole mile off the course. Yeah... this race is cursed.",
 "And Fred Lorz? Cramps at mile nine, so he hops in a car. The car breaks down, he jogs the rest... and wins?",
 "The crowd cheers, until they find out. Busted! Disqualified!",
 "The real winner, Thomas Hicks? His trainers gave him egg whites, brandy, and strychnine. That's rat poison! His team practically carries him over the line.",
 "Guess his time! Three... two... one... three hours, twenty-eight minutes! The slowest Olympic marathon win ever.",
 "Wait, what? Carvahal, the guy who took a nap, still finished fourth!",
 "Be honest. Your champion: the car guy or the nap guy? Car or nap? I'll read them all.",
 "Follow Bolto for more true stories!",
]
CAP = [
 "1904, the Olympic marathon. The winner crosses the line looking super fresh. Funny thing... he rode 11 miles in a car.",
 "Wait. Rewind. 3 hours earlier.",
 "32 runners. Boiling heat, roads made of dust, and cars driving right in front of them. Cough, cough.",
 "Water? Just 1 well, halfway. The organizer wanted to test thirst. Great plan, buddy.",
 "Meet Felix Carvajal, a Cuban mailman. He lost all his money gambling on the way, so he runs in his street clothes, with his long pants cut into shorts.",
 "Starving, he grabs some apples. They're rotten. Cramps! So he lies down... and takes a nap. In the Olympics!",
 "Then a dog chases a South African runner a whole mile off the course. Yeah... this race is cursed.",
 "And Fred Lorz? Cramps at mile 9, so he hops in a car. The car breaks down, he jogs the rest... and wins?",
 "The crowd cheers, until they find out. Busted! Disqualified!",
 "The real winner, Thomas Hicks? His trainers gave him egg whites, brandy, and strychnine. That's rat poison! His team practically carries him over the line.",
 "Guess his time! 3... 2... 1... 3 hours, 28 minutes! The slowest Olympic marathon win ever.",
 "Wait, what? Carvajal, the guy who took a nap, still finished 4th!",
 "Be honest. Your champion: the car guy or the nap guy? Car or nap? I'll read them all.",
 "Follow Bolto for more true stories!",
]
KEY = {"1904.", "olympic", "marathon", "louis.", "winner", "fresh.", "11", "miles", "car.", "rewind.", "3", "hours",
       "earlier.", "32", "runners", "boiling", "hot,", "dust,", "cars", "heat,", "dust,", "cough.", "water?", "1", "well,", "halfway.",
       "test", "thirst.", "great", "plan,", "buddy.", "felix", "carvajal,", "cuban", "mailman.", "money", "gambling",
       "street", "clothes,", "shorts.", "starving,", "apples.", "rotten.", "cramps!", "nap.", "olympics!", "dog",
       "mile", "off", "course.", "cursed.", "fred", "lorz?", "9,", "rest...", "car.", "breaks", "down,", "jogs", "wins?",
       "cheers,", "busted!", "disqualified!", "real", "thomas", "hicks?", "egg", "whites,", "brandy,", "strychnine.",
       "rat", "poison!", "carries", "line.", "guess", "time!", "3...", "2...", "1...", "28", "minutes!", "slowest",
       "win", "ever.", "what?", "carvajal,", "4th!", "honest.", "champion:", "car", "nap", "nap?", "true",
       "stories!"}
STILLS = [8.0, 1.6, 6.0, 5.0, 7.5, 6.0, 4.5, 6.5, 3.2, 4.2, 7.0, 3.5, 4.5, 2.3]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
DIRT = (206, 170, 120); DIRT_D = (180, 144, 98)
HAIR = (40, 30, 26); SK1 = (238, 188, 148); SK2 = (200, 150, 110); SK3 = (120, 80, 56)
FLOOR = 1250
LORZ = dict(shirt=(240, 240, 235), pants=(40, 60, 120), skin=SK1, hair=(120, 80, 40))
HICKS = dict(shirt=(200, 200, 206), pants=(70, 70, 80), skin=SK1, hair=HAIR)
CARV = dict(shirt=(250, 250, 248), pants=(60, 56, 70), skin=SK2, hair=HAIR)
TAU = dict(shirt=(230, 120, 60), pants=(250, 250, 248), skin=SK3, hair=HAIR)

# ---------------- helpers ----------------
def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def pill(c, u, txt, x, y, col=WHITE, fg=INK, sz=40):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) / 2 + 36
    c.rect(x - wdt * q, y - 42 * q, x + wdt * q, y + 42 * q, fill=col, w=6, r=18)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=fg, sw=0)

def bubble(c, u, txt, x, y, sz=34, tail=-1):
    if u <= 0: return
    q = back(u / 0.3)
    bw = c.tw(txt, sz) / 2 + 34
    x = max(bw + 24, min(W - bw - 24, x))
    c.rect(x - bw * q, y - 48 * q, x + bw * q, y + 48 * q, fill=WHITE, w=6, r=20)
    c.poly([(x + tail * 20, y + 44 * q), (x + tail * 60, y + 44 * q), (x + tail * 30, y + 44 * q + 46)], fill=WHITE, w=0)
    if q > 0.8: c.text(txt, x, y + 2, sz, fill=INK, sw=0)

def countdown(c, t, t0, step, x=540, y=640):
    u = t - t0
    if u < 0: return
    n = 3 - int(u / step)
    if n < 1: return
    v = (u % step) / step
    p = back(v / 0.4)
    c.rect(x - 110 * p, y - 110 * p, x + 110 * p, y + 110 * p, fill=RED, w=10, r=110 * p)
    if p > 0.6: c.text(str(n), x, y + 4, 110, fill=WHITE, sw=12)

def road(c, floor=FLOOR):
    c.rect(-10, floor, W + 10, px.H + 10, fill=DIRT, w=6)
    rnd = random.Random(7)
    for k in range(30):
        x = rnd.uniform(0, W); y = floor + 30 + rnd.uniform(0, 600)
        c.rect(x, y, x + rnd.uniform(16, 40), y + 10, fill=DIRT_D, w=0)

def runner(c, x, feet, t, look, bib=None, dist=None, s=0.9, arms=None, **kw):
    """A 1904 runner: person() in the given look, legs cycling when dist is given, pumping arms, a paper bib."""
    if arms is None:
        if dist is not None:
            ph = math.sin((dist % 1.0) * 2 * math.pi)
            arms = ((20 + 40 * max(0, ph), 90), (20 + 40 * max(0, -ph), 90))
        else: arms = "down"
    person(c, x, feet, t, s=s, arms=arms, walk=dist, **look, **kw)
    if bib is not None:
        bob = -6 if dist is not None and abs(math.sin((dist % 1.0) * 2 * math.pi)) > 0.5 else 0
        top = feet - 205 * s + bob
        c.rect(x - 24 * s, top + 34 * s, x + 24 * s, top + 70 * s, fill=WHITE, w=4)
        c.text(str(bib), x, top + 53 * s, 22 * s, fill=INK, sw=0)

def beret(c, x, feet, s=0.9):
    hy = feet - 245 * s
    c.ell(x + 6 * s, hy - 34 * s, 40 * s, 14 * s, fill=(40, 40, 60), w=4)

def sleeper(c, x, floor, t, look=CARV, s=1.0, zz=True):
    """Carvajal lying on his back on `floor`, head on the left, chest rising and falling; Zzz floats up."""
    k = s; br = 4 * math.sin(t * 3)
    c.rect(x + 70 * k, floor - 34 * k, x + 170 * k, floor - 8 * k, fill=look["skin"], w=5)       # bare shins
    c.rect(x + 160 * k, floor - 40 * k, x + 190 * k, floor, fill=(30, 30, 40), w=4)               # shoes up
    c.rect(x + 10 * k, floor - 44 * k, x + 80 * k, floor - 4 * k, fill=look["pants"], w=5)       # shorts
    c.rect(x - 110 * k, floor - 70 * k - br, x + 20 * k, floor, fill=look["shirt"], w=5, r=10 * k)   # torso
    c.ell(x - 150 * k, floor - 40 * k, 40 * k, 38 * k, fill=look["skin"], w=5)                     # head
    c.ell(x - 168 * k, floor - 60 * k, 24 * k, 14 * k, fill=look["hair"], w=0)
    for ex in (-160, -140): c.rect(x + (ex - 5) * k, floor - 48 * k, x + (ex + 5) * k, floor - 44 * k, fill=INK, w=0)
    c.ell(x - 150 * k, floor - 26 * k, 6 * k, 4 * k, fill=INK, w=0)
    if zz:
        for j in range(3):
            u = (t * 0.7 + j / 3) % 1
            c.text("Z", x - 120 * k + 60 * u * k + j * 20, floor - 120 * k - 220 * u * k, (26 + 24 * u) * k, fill=WHITE, sw=6)

def stands(c, t, y0=800, y1=1150, cheer=0.0, boo=0.0):
    """Wooden grandstand behind the finish with rows of bobbing heads (arms up when cheering)."""
    c.rect(-10, y0, W + 10, y1, fill=(150, 104, 66), w=6)
    rnd = random.Random(3)
    cols = [(230, 80, 70), (80, 120, 210), (240, 200, 80), (90, 170, 100), (240, 240, 235), (170, 90, 170)]
    rows = 4
    for r in range(rows):
        yy = y0 + 70 + r * (y1 - y0 - 60) / rows
        c.rect(-10, yy + 30, W + 10, yy + 40, fill=(120, 80, 50), w=0)
        for j in range(12):
            x = 40 + j * 90 + (45 if r % 2 else 0) + rnd.uniform(-10, 10)
            jmp = (10 * abs(math.sin(t * 9 + j + r))) * cheer
            col = cols[(j + r) % 6]
            c.rect(x - 22, yy - 4 - jmp, x + 22, yy + 32 - jmp, fill=col, w=4)
            c.ell(x, yy - 22 - jmp, 15, 15, fill=rnd.choice([SK1, SK2, SK3]), w=4)
            if cheer > 0.5 and (j + r) % 3 == 0:
                c.line([(x - 18, yy - jmp), (x - 26, yy - 50 - jmp)], fill=INK, w=8)
                c.line([(x + 18, yy - jmp), (x + 26, yy - 50 - jmp)], fill=INK, w=8)
            if boo > 0.5 and (j + r) % 4 == 0:
                c.ell(x, yy - 18 - jmp, 5, 5, fill=INK, w=0)

def finish(c, x0=260, x1=820, top=640, floor=FLOOR, label="FINISH"):
    for px_ in (x0, x1): c.rect(px_ - 16, top, px_ + 16, floor, fill=(240, 236, 228), w=5)
    c.rect(x0 - 30, top - 30, x1 + 30, top + 70, fill=(230, 60, 60), w=6)
    c.text(label, (x0 + x1) / 2, top + 20, 50, fill=WHITE, sw=0)

def dust(c, x, y, t, s=1.0, seed=0):
    rnd = random.Random(seed)
    for j in range(5):
        u = (t * 1.5 + j / 5) % 1
        r = (30 + 50 * u) * s
        c.ell(x - 160 * u * s + rnd.uniform(-20, 20), y - 40 * u * s - rnd.uniform(0, 30), r, r * 0.8,
              fill=(222, 200, 160), w=4)

def heat(c, t, y0=900):
    for j in range(5):
        x = 120 + j * 210; y = y0 + 30 * math.sin(t * 2 + j)
        c.line([(x, y), (x + 20, y - 30), (x, y - 60), (x + 20, y - 90)], fill=(255, 240, 200), w=6)

def stopwatch(c, x, y, r, t, ang):
    c.rect(x - 24, y - r - 50, x + 24, y - r - 10, fill=(200, 200, 206), w=5)
    c.ell(x, y, r, r, fill=(200, 200, 206), w=8)
    c.ell(x, y, r - 26, r - 26, fill=WHITE, w=6)
    for j in range(12):
        a = j * math.pi / 6
        c.rect(x + (r - 46) * math.sin(a) - 5, y - (r - 46) * math.cos(a) - 5, x + (r - 46) * math.sin(a) + 5,
               y - (r - 46) * math.cos(a) + 5, fill=INK, w=0)
    c.line([(x, y), (x + (r - 60) * math.sin(ang), y - (r - 60) * math.cos(ang))], fill=RED, w=12)
    c.ell(x, y, 14, 14, fill=INK, w=0)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: 'winner' jogs under FINISH, crowd cheers... then the car he rode in rolls up: BY CAR?!
    c = sky(t, kind="golden")
    road(c)
    t_car = 0.66 * dur; t_st = 0.8 * dur
    stands(c, t, cheer=1.0 if t < t_car + 0.4 else 0.0)
    finish(c)
    x = max(560, 1220 - t * 300)
    jog = x > 560
    runner(c, x, FLOOR, t, LORZ, bib=31, dist=(1220 - x) / 90 if jog else None,
           arms=None if jog else ("wave" if t < t_car + 0.3 else "shrug"), mouth="smile", flip=True)
    if t > t_car:
        u = t - t_car
        cx = max(900, 1500 - u * 900)
        old_car(c, cx, FLOOR + 110, s=0.75, t=t, spin=(1500 - cx) / 260, flip=True)
        if cx > 900: dust(c, cx + 200, FLOOR + 60, t, s=0.7)
        if u > 0.4: bubble(c, u - 0.4, "HONK!", 980, 920, sz=34, tail=1)
    arms = "talk" if t < 0.35 * dur else ("point" if t < t_car else "cover")
    bolto_anim(c, 120, FLOOR + 40, t, arms=arms, talk=True, look=1, mouth="o" if t > t_car else "grin")
    title(c, t, "ST. LOUIS, 1904", y=200, col=WHITE, fg=INK)
    pill(c, t - 0.8, "OLYMPIC MARATHON", 540, 330, col=YEL, fg=INK, sz=36)
    if 0.3 * dur < t < t_st: pill(c, t - 0.3 * dur, "THE WINNER!", 560, 470, col=GRN, fg=WHITE, sz=40)
    if t > t_st:
        stamp(c, t - t_st, "BY CAR?!", y=430, col=RED, fg=WHITE, sz=70)
        pill(c, t - t_st - 0.3, "11 MILES", 540, 550, col=WHITE, fg=INK, sz=40)
    c.shake(t, t_car + 0.5, dur=0.3, amp=12)
    c.shake(t, t_st, dur=0.35, amp=16, zoom=1.0 + 0.14 * ease((t - t_st) / 0.3) if t > t_st else 1.0, fx=540, fy=700)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # rewind: Bolto and the runner moonwalk back, film lines, 3 HOURS EARLIER
    c = sky(t)
    px.ground(c, FLOOR)
    x = 640 - 110 * t
    bolto_anim(c, x - 240, FLOOR, t, walk=-(110 * t) / 140, arms="point" if t < 0.5 * dur else "hips", talk=True,
               look=1, mouth="grin")
    runner(c, x + 160, FLOOR, t, LORZ, bib=31, dist=-(110 * t) / 90, mouth="smile")
    if int(t * 4) % 2 == 0:
        for k in range(2):
            ax = 420 + k * 90
            c.poly([(ax + 70, 340), (ax, 400), (ax + 70, 460)], fill=WHITE, w=6)
    for k in range(3):
        y = (t * 900 + k * 640) % 1920
        c.rect(-10, y, W + 10, y + 10, fill=WHITE, w=0)
    title(c, t, "REWIND!", y=200, col=YEL, fg=INK)
    if t > 0.5 * dur: stamp(c, t - 0.5 * dur, "3 HOURS EARLIER", y=640, col=WHITE, fg=INK, sz=50)
    c.shake(t, 0.5 * dur, dur=0.25, amp=10)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # start line: 5 runners, BANG, heat waves, a car drives in front, dust everywhere, cough cough
    c = sky(t, kind="noon")
    road(c)
    t_go = 0.22 * dur; t_car = 0.5 * dur; t_cough = 0.78 * dur
    c.rect(300, FLOOR - 6, 1080, FLOOR + 6, fill=WHITE, w=0)                     # start line
    looks = [LORZ, HICKS, CARV, TAU, dict(shirt=(90, 150, 220), pants=(40, 40, 50), skin=SK1, hair=(200, 160, 80))]
    for j, lk in enumerate(looks):
        x0 = 360 + j * 160
        u = max(0.0, t - t_go - j * 0.05)
        dx = 60 * u                                                          # they run slowly to the right
        coughing = t > t_cough and j % 2 == 0
        runner(c, x0 + dx, FLOOR, t, lk, bib=[31, 20, 3, 35, 12][j], dist=(u * 260) / 90 if u > 0 else None,
               arms="cover" if coughing else None, mouth="o" if coughing else "line")
        if lk is CARV: beret(c, x0 + dx, FLOOR)
    if t > t_go:
        heat(c, t, y0=760)
    if t > t_car:                                                           # car rolls by in front, dust behind it
        u = t - t_car
        cx = -300 + u * 520
        dust(c, cx - 150, FLOOR + 120, t, s=1.3, seed=2)
        dust(c, cx - 300, FLOOR + 80, t + 0.3, s=1.6, seed=3)
        old_car(c, cx, FLOOR + 190, s=0.8, t=t, spin=u * 2)
        if u > 0.6:
            for j in range(4):
                v = (t * 0.6 + j / 4) % 1
                c.ell(200 + j * 230, FLOOR - 140 - 60 * v, 90, 60, fill=(230, 210, 170), w=0)
    arms = "talk" if t < t_go else ("point" if t < t_car else ("flail" if t < t_cough else "cover"))
    bolto_anim(c, 130, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t_car else "smile")
    title(c, t, "THE START", y=200, col=WHITE, fg=INK)
    if t < t_go + 0.4: pill(c, t - 0.3, "32 RUNNERS", 540, 340, col=YEL, fg=INK, sz=44)
    if t_go < t < t_go + 0.6: bubble(c, t - t_go, "BANG!", 300, 760, sz=40, tail=-1)
    if t_go + 0.4 < t < t_car + 0.3: pill(c, t - t_go - 0.4, "BOILING HOT!", 540, 340, col=RED, fg=WHITE, sz=44)
    if t > t_car + 0.3: pill(c, t - t_car - 0.3, "DUST!", 540, 340, col=(150, 110, 70), fg=WHITE, sz=48)
    if t > t_cough: bubble(c, t - t_cough, "COUGH!", 300, 820, sz=36, tail=-1)
    c.shake(t, t_go, dur=0.25, amp=12)
    c.shake(t, t_cough, dur=0.3, amp=8)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # the only well: runner cranks the bucket, organizer with clipboard: TEST: THIRST; Bolto facepalms
    c = sky(t, kind="noon")
    road(c)
    t_org = 0.35 * dur; t_fp = 0.75 * dur
    bk = 0.5 + 0.5 * math.sin(t * 2.2)
    well(c, 560, FLOOR, s=0.95, bucket=bk)
    x = max(400, 760 - t * 240) if t < 1.6 else 400
    lk = HICKS
    runner(c, 400 if t >= 1.5 else x, FLOOR, t, lk, bib=20, dist=None if t >= 1.5 else (760 - x) / 90,
           arms="flail" if t >= 1.5 else None, mouth="o")
    if t >= 1.5:                                                             # tongue out
        c.rect(394, FLOOR - 245 * 0.9 + 22, 406, FLOOR - 245 * 0.9 + 40, fill=(230, 100, 110), w=3)
    if t > t_org:
        ox = max(850, 1250 - (t - t_org) * 600)
        person(c, ox, FLOOR, t, shirt=(50, 50, 64), pants=(50, 50, 64), tie=(200, 50, 50), skin=SK1, hair=(90, 80, 70),
               style="bald", s=0.95, flip=True, walk=(1250 - ox) / 90 if ox > 850 else None,
               arms="down" if ox > 850 else ((10, 0), (40, 100)), talk=ox <= 850, mouth="smile")
        if ox <= 850:
            c.rect(ox - 70, FLOOR - 170, ox - 20, FLOOR - 110, fill=(240, 236, 220), w=4)       # clipboard
            c.rect(ox - 62, FLOOR - 178, ox - 28, FLOOR - 168, fill=(140, 140, 146), w=3)
            bubble(c, t - t_org - 0.7, "TEST: THIRST!", 760, 780, sz=32, tail=1)
    arms = "talk" if t < t_org else ("point" if t < t_fp else "cover")
    bolto_anim(c, 130, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t_fp else "smile")
    title(c, t, "WATER?", y=200, col=WHITE, fg=INK)
    pill(c, t - 0.4, "ONLY 1 WELL", 540, 340, col=BLUE, fg=WHITE, sz=44)
    if t < t_fp: pill(c, t - 1.2, "HALFWAY", 540, 450, col=WHITE, fg=INK, sz=36)
    if t > t_fp: stamp(c, t - t_fp, "GREAT PLAN, BUDDY", y=470, col=YEL, fg=INK, sz=44)
    c.shake(t, t_fp, dur=0.3, amp=12, zoom=1.0 + 0.1 * ease((t - t_fp) / 0.3) if t > t_fp else 1.0, fx=400, fy=900)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def s5(t, dur):  # Carvajal: CUBA pill, coins fly out of his pocket (gambling), scissors SNIP long pants into shorts
    c = sky(t, kind="day")
    road(c)
    t_money = 0.25 * dur; t_snip = 0.68 * dur
    cut = t > t_snip + 0.25
    look = dict(CARV)
    if cut: look["pants"] = look["skin"]
    x = 600
    hp, sq, st = hop(t, t_snip + 0.3, air=0.35, h=70)
    runner(c, x, FLOOR - hp, t, look, s=1.0, arms=("shrug" if t_money < t < t_snip else ("pump" if cut else "wave")),
           mouth="o" if t_money < t < t_snip else "smile", jump=1.0 if st == "air" else 0.0)
    beret(c, x, FLOOR - hp, s=1.0)
    if cut:                                                                  # the new shorts
        hip = FLOOR - hp - 95
        c.rect(x - 32, hip - 4, x + 32, hip + 40, fill=CARV["pants"], w=5)
        c.line([(x, hip + 8), (x, hip + 40)], fill=INK, w=4)
    else:
        c.rect(x + 42, FLOOR - 200, x + 92, FLOOR - 150, fill=(150, 110, 70), w=4)     # mail bag
        c.line([(x - 30, FLOOR - 205), (x + 60, FLOOR - 200)], fill=(110, 80, 50), w=6)
    if t > t_money:                                                          # coins fly away, one by one
        for j in range(5):
            u = t - t_money - j * 0.15
            if 0 < u < 1.4:
                cx = x + 40 + 500 * u; cy = FLOOR - 120 - 500 * u + 380 * u * u
                c.ell(cx, cy, 22, 22, fill=YEL, w=4); c.text("$", cx, cy + 2, 20, fill=INK, sw=0)
    if t_snip - 0.3 < t < t_snip + 0.6:                                      # scissors sweep across the knees
        u = (t - (t_snip - 0.3)) / 0.9
        sx = lerp(300, 900, u); sy = FLOOR - 50
        op = 20 * abs(math.sin(t * 30))
        c.line([(sx - 60, sy - op), (sx + 40, sy + 6)], fill=(190, 190, 200), w=10)
        c.line([(sx - 60, sy + op), (sx + 40, sy - 6)], fill=(190, 190, 200), w=10)
        c.ell(sx - 76, sy - op - 8, 16, 12, fill=RED, w=4); c.ell(sx - 76, sy + op + 8, 16, 12, fill=RED, w=4)
    arms = "talk" if t < t_money else ("shrug" if t < t_snip else "point")
    bolto_anim(c, 160, FLOOR, t, arms=arms, talk=True, look=1, mouth="grin")
    title(c, t, "FELIX CARVAJAL", y=200, col=WHITE, fg=INK)
    if t < t_money + 0.2: pill(c, t - 0.3, "MAILMAN, CUBA", 540, 340, col=YEL, fg=INK, sz=40)
    elif t < t_snip: pill(c, t - t_money - 0.2, "LOST HIS MONEY", 540, 340, col=RED, fg=WHITE, sz=40)
    else: pill(c, t - t_snip, "SNIP! SHORTS!", 540, 340, col=WHITE, fg=INK, sz=40)
    c.shake(t, t_snip + 0.2, dur=0.25, amp=10)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # orchard: grabs an apple, it turns rotten, CRAMPS, he lies down: Zzz, A NAP?! IN THE OLYMPICS
    c = sky(t, kind="day")
    road(c)
    apple_tree(c, 780, FLOOR, s=1.05, t=t)
    t_grab = 0.12 * dur; t_rot = 0.3 * dur; t_cr = 0.42 * dur; t_nap = 0.58 * dur
    look = dict(CARV); look["pants"] = look["skin"]
    x = 600
    if t < t_nap:
        hold = t_grab < t < t_cr
        runner(c, x, FLOOR, t, look, s=1.0, arms=((10, 0), (60, 110)) if hold else ("cover" if t > t_cr else "up"),
               mouth="o" if t > t_rot else "smile")
        beret(c, x, FLOOR, s=1.0)
        c.rect(x - 32, FLOOR - 99, x + 32, FLOOR - 55, fill=CARV["pants"], w=5)
        if hold:
            rot = ease((t - t_rot) / 0.4) if t > t_rot else 0.0
            apple(c, x + 70, FLOOR - 190, s=1.2, rotten=rot)
            if t > t_rot + 0.3:
                for j in range(3):
                    v = (t * 1.5 + j / 3) % 1
                    c.line([(x + 50 + j * 20, FLOOR - 230 - 80 * v), (x + 60 + j * 20, FLOOR - 250 - 80 * v)],
                           fill=(120, 200, 80), w=6)
    else:
        sleeper(c, x + 20, FLOOR, t, look=look)
    arms = "talk" if t < t_rot else ("cover" if t < t_nap else ("shrug" if t < t_nap + 1.2 else "hips"))
    bolto_anim(c, 160, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t_rot else "smile")
    title(c, t, "STARVING", y=200, col=WHITE, fg=INK)
    if t_rot < t < t_cr: pill(c, t - t_rot, "ROTTEN!", 540, 340, col=(130, 100, 50), fg=WHITE, sz=44)
    if t_cr < t < t_nap: stamp(c, t - t_cr, "CRAMPS!", y=360, col=RED, fg=WHITE, sz=60)
    if t > t_nap:
        stamp(c, t - t_nap, "A NAP?!", y=360, col=YEL, fg=INK, sz=64)
        pill(c, t - t_nap - 0.8, "IN THE OLYMPICS!", 540, 500, col=WHITE, fg=RED, sz=38)
    c.shake(t, t_cr, dur=0.3, amp=12)
    c.shake(t, t_nap, dur=0.3, amp=10, zoom=1.0 + 0.12 * ease((t - t_nap) / 0.3) if t > t_nap else 1.0, fx=560, fy=1000)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def sign(c, x, floor, txt="COURSE", left=True):
    c.rect(x - 10, floor - 300, x + 10, floor, fill=(130, 86, 54), w=5)
    w = c.tw(txt, 30) / 2 + 30
    c.poly([(x - w - 40, floor - 295), (x - w, floor - 330), (x + w, floor - 330), (x + w, floor - 260), (x - w, floor - 260)],
           fill=(240, 230, 200), w=5)
    c.text(txt, x + 6, floor - 294, 30, fill=INK, sw=0)

def road_scroll(c, off, floor=FLOOR):
    c.rect(-10, floor, W + 10, px.H + 10, fill=DIRT, w=6)
    rnd = random.Random(7)
    for k in range(30):
        x = (rnd.uniform(0, W + 200) - off) % (W + 200) - 100; y = floor + 30 + rnd.uniform(0, 600)
        c.rect(x, y, x + rnd.uniform(16, 40), y + 10, fill=DIRT_D, w=0)

def bush(c, x, floor):
    for dx, r in ((-50, 50), (0, 70), (50, 50)): c.ell(x + dx, floor - r * 0.7, r, r * 0.8, fill=(80, 150, 70), w=5)

def s7(t, dur):  # dog chase, tracking shot: the COURSE sign scrolls away behind; runner, dog AND Bolto all running
    c = sky(t, kind="day")
    t_run = 0.1 * dur; t_cu = 0.75 * dur
    u = max(0.0, t - t_run); v = 520                                   # ground speed px/s
    off = u * v
    road_scroll(c, off)
    for j in range(3): bush(c, (900 + j * 520 - off) % 1560 - 240, FLOOR)
    sign(c, 520 - off, FLOOR, "COURSE")
    rx = 760 + 14 * math.sin(t * 3)
    runner(c, rx, FLOOR, t, TAU, bib=35, dist=off / 90 if u > 0 else None, mouth="o",
           arms="flail" if u > 0 and int(t * 2) % 3 == 0 else None)
    dx = 480 + 30 * math.sin(t * 2.3)
    dog(c, dx, FLOOR, t=t, s=0.8, walk=off / 60 if u > 0 else None, col=(150, 120, 90), shade=(110, 86, 64),
        belly=(200, 180, 150), tongue=True)
    if int(t * 3) % 2 and u > 0: bubble(c, 1, "WOOF!", dx + 60, 800, sz=32, tail=-1)
    if u > 0:
        bolto_anim(c, 170, FLOOR, t, walk=off / 140, run=True, talk=True, look=1, mouth="o" if t < t_cu else "grin")
    else:
        bolto_anim(c, 170, FLOOR, t, arms="talk", talk=True, look=1, mouth="smile")
    title(c, t, "RUN!", y=200, col=YEL, fg=INK)
    if t < t_cu: pill(c, t - 0.5, "1 MILE OFF COURSE!", 540, 340, col=WHITE, fg=RED, sz=36)
    else: stamp(c, t - t_cu, "CURSED.", y=360, col=(90, 50, 120), fg=WHITE, sz=64)
    c.shake(t, t_cu, dur=0.3, amp=12)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def milepost(c, x, floor, n):
    c.rect(x - 14, floor - 160, x + 14, floor, fill=WHITE, w=5)
    c.rect(x - 50, floor - 220, x + 50, floor - 150, fill=WHITE, w=5)
    c.text(str(n), x, floor - 184, 34, fill=INK, sw=0)

def s8(t, dur):  # Lorz: cramps at MILE 9, hops into a car, posts fly by, the car smokes and dies, he jogs off: WINS?
    c = sky(t, kind="golden")
    road(c)
    t_car = 0.15 * dur; t_in = 0.3 * dur; t_brk = 0.6 * dur; t_out = 0.72 * dur; t_win = 0.88 * dur
    # mileposts: one at 9 before the ride, then they scroll by while driving
    if t < t_in + 0.2: milepost(c, 860, FLOOR, 9)
    elif t < t_brk:
        u = t - t_in - 0.2
        for j in range(3):
            mx = 1300 - ((u * 900 + j * 500) % 1500)
            milepost(c, mx, FLOOR, 10 + int(u * 3) + j)
    else: milepost(c, 860, FLOOR, 19)
    cx_stop = 560
    smoke = ease((t - t_brk) / 0.3) if t > t_brk else 0.0
    if t > t_car:
        cx = min(cx_stop, -300 + (t - t_car) * 1500)
        moving = cx < cx_stop or t_in < t < t_brk
        seat, _, _ = old_car(c, -9999, FLOOR + 140, s=0.9)                   # seat height only
        driver_x = cx - 20
        person(c, driver_x, seat + 76, t, shirt=(90, 70, 50), pants=(60, 50, 40), skin=SK1, hair=HAIR, style="cap",
               s=0.75, arms=((60, 70), (60, 70)), mouth="smile")
        if t_in + 0.2 < t < t_out:
            runner(c, cx - 110, seat + 76, t, LORZ, s=0.75, arms="wave" if t < t_brk else "shrug",
                   mouth="grin" if t < t_brk else "o")
        old_car(c, cx, FLOOR + 140, s=0.9, t=t, spin=(t * 3) if moving and t < t_brk else 0, smoke=smoke)
        if t_in < t < t_brk:
            for j in range(4):
                y = FLOOR - 40 + j * 50; xx = ((t * 1600 + j * 300) % 1400) - 200
                c.rect(xx, y, xx + 140, y + 8, fill=WHITE, w=0)
    # Lorz on foot: before the ride (cramp walk, then hop in) and after (jogs off right)
    if t < t_in + 0.2:
        hp, sq, st = hop(t, t_in - 0.1, air=0.25, h=80)
        lx = min(cx_stop - 100, 760 - 0) if t < t_in - 0.1 else lerp(760, cx_stop - 100, min(1, (t - t_in + 0.1) / 0.4))
        runner(c, lx, FLOOR - hp, t, LORZ, bib=31, dist=None, arms="cover" if t < t_car + 0.5 else "point_l" if False else "wave",
               mouth="o", jump=1.0 if st == "air" else 0.0)
    elif t > t_out:
        u = t - t_out
        lx = cx_stop - 100 + u * 220
        runner(c, lx, FLOOR + 200, t, LORZ, bib=31, dist=(u * 220) / 90, mouth="grin")
    arms = "talk" if t < t_in else ("point" if t < t_brk else ("cover" if t < t_win else "shrug"))
    bolto_anim(c, 130, FLOOR + 60, t, arms=arms, talk=True, look=1, mouth="o" if t > t_brk else "grin")
    title(c, t, "FRED LORZ", y=200, col=WHITE, fg=INK)
    if t < t_in: pill(c, t - 0.3, "CRAMPS!", 540, 340, col=RED, fg=WHITE, sz=44)
    elif t < t_brk: pill(c, t - t_in, "HOP IN!", 540, 340, col=YEL, fg=INK, sz=44)
    elif t < t_win: pill(c, t - t_brk, "CAR BREAKS DOWN", 540, 340, col=(120, 120, 126), fg=WHITE, sz=36)
    else: stamp(c, t - t_win, "WINS?!", y=360, col=YEL, fg=INK, sz=64)
    c.shake(t, t_brk, dur=0.35, amp=14)
    c.shake(t, t_win, dur=0.3, amp=12, zoom=1.0 + 0.12 * ease((t - t_win) / 0.3) if t > t_win else 1.0, fx=560, fy=900)
    caption(c, CAP[7], dur, t, y=1480); return c.out()

def trophy(c, x, y, s=1.0):
    c.ell(x, y, 50 * s, 40 * s, fill=YEL, w=5)
    c.rect(x - 50 * s, y - 50 * s, x + 50 * s, y, fill=YEL, w=5)
    c.rect(x - 10 * s, y + 30 * s, x + 10 * s, y + 70 * s, fill=YEL, w=4)
    c.rect(x - 40 * s, y + 70 * s, x + 40 * s, y + 90 * s, fill=(150, 100, 60), w=4)

def s9(t, dur):  # busted: Lorz on the podium with a trophy, crowd cheers, official: HE TOOK A CAR! trophy flies off
    c = sky(t, kind="golden")
    road(c)
    t_bust = 0.45 * dur; t_dq = 0.62 * dur
    stands(c, t, cheer=1.0 if t < t_bust else 0.0, boo=1.0 if t > t_bust else 0.0)
    c.rect(430, FLOOR - 120, 650, FLOOR, fill=(240, 236, 228), w=6)            # podium
    c.text("1", 540, FLOOR - 60, 60, fill=YEL, sw=6)
    feet = FLOOR - 120
    runner(c, 540, feet, t, LORZ, bib=31, arms=((10, 0), (150, 10)) if t < t_bust else "cover",
           mouth="grin" if t < t_bust else "o")
    if t < t_bust: trophy(c, 610, feet - 330, s=0.8)
    else:
        u = t - t_bust
        if u < 1.2:
            tx = 610 + 600 * u; ty = feet - 330 - 600 * u + 500 * u * u
            trophy(c, tx, ty, s=0.8)
    if t > t_bust - 0.4:
        ox = max(860, 1250 - (t - t_bust + 0.4) * 700)
        person(c, ox, FLOOR, t, shirt=(50, 50, 64), pants=(50, 50, 64), tie=(200, 50, 50), skin=SK1, style="bald",
               s=0.95, flip=True, walk=(1250 - ox) / 90 if ox > 860 else None, arms="point" if ox <= 860 else "down",
               talk=ox <= 860, mouth="o")
        if ox <= 860: bubble(c, t - t_bust, "HE TOOK A CAR!", 760, 760, sz=30, tail=1)
    arms = "pump" if t < t_bust else ("point" if t < t_dq else "hips")
    bolto_anim(c, 140, FLOOR + 60, t, arms=arms, talk=True, look=1, mouth="grin" if t < t_bust else "o")
    if t < t_bust: title(c, t, "THE CROWD CHEERS", y=200, col=GRN, fg=WHITE)
    else: pill(c, t - t_bust, "BUSTED!", 540, 200, col=RED, fg=WHITE, sz=48)
    if t > t_dq: stamp(c, t - t_dq, "DISQUALIFIED!", y=380, col=RED, fg=WHITE, sz=56)
    c.shake(t, t_bust, dur=0.3, amp=10)
    c.shake(t, t_dq, dur=0.35, amp=16, zoom=1.0 + 0.14 * ease((t - t_dq) / 0.3) if t > t_dq else 1.0, fx=540, fy=900)
    caption(c, CAP[8], dur, t, y=1480); return c.out()

def bottle(c, x, y, s=1.0, col=(120, 70, 40), label=None):
    c.rect(x - 10 * s, y - 70 * s, x + 10 * s, y - 40 * s, fill=col, w=4)
    c.rect(x - 28 * s, y - 44 * s, x + 28 * s, y + 40 * s, fill=col, w=5, r=8 * s)
    if label: c.rect(x - 20 * s, y - 14 * s, x + 20 * s, y + 18 * s, fill=label, w=3)

def s10(t, dur):  # Hicks: three items pop (egg, brandy, RAT POISON), he wobbles, two trainers carry him through the tape
    c = sky(t, kind="golden")
    road(c)
    t_items = [0.18 * dur, 0.27 * dur, 0.36 * dur]; t_walk = 0.55 * dur; t_tape = 0.85 * dur
    # finish tape posts
    for px_ in (860, 1040): c.rect(px_ - 12, FLOOR - 260, px_ + 12, FLOOR, fill=(240, 236, 228), w=5)
    u = max(0.0, t - t_walk)
    gx = 420 + u * 220
    if t < t_tape:
        c.line([(860, FLOOR - 170), (1040, FLOOR - 170)], fill=RED, w=8)
    else:
        v = min(1, (t - t_tape) / 0.3)
        c.line([(860, FLOOR - 170), (860 + 40, FLOOR - 170 + 80 * v)], fill=RED, w=8)
        c.line([(1040, FLOOR - 170), (1040 - 40, FLOOR - 170 + 80 * v)], fill=RED, w=8)
    wob = 18 * math.sin(t * 5)
    walking = u > 0
    for side in (-1, 1):                                                     # trainers hold his arms
        person(c, gx + side * 130, FLOOR, t, shirt=(90, 120, 90), pants=(60, 60, 70), skin=SK1, hair=HAIR, s=0.9,
               walk=(u * 220) / 90 if walking else None, arms=((8, 0), (80, 10)) if side < 0 else ((80, 10), (8, 0)),
               mouth="line")
    runner(c, gx + wob, FLOOR, t, HICKS, bib=20, arms=((70, 0), (70, 0)), mouth="o",
           dist=(u * 220) / 120 if walking else None)
    # dizzy stars over his head
    for j in range(3):
        a = t * 4 + j * 2.1
        sx, sy = gx + wob + 60 * math.cos(a), FLOOR - 290 + 18 * math.sin(a)
        c.rect(sx - 6, sy - 14, sx + 6, sy + 14, fill=YEL, w=0); c.rect(sx - 14, sy - 6, sx + 14, sy + 6, fill=YEL, w=0)
    for k, ti in enumerate(t_items):                                         # the 'drinks' pop in a row
        q = back((t - ti) / 0.3) if t > ti else 0
        if q > 0.05 and t < t_walk + 0.6:
            ix = [180, 440, 850][k]; iy = 620
            if k == 0: c.ell(ix, iy, 46 * q, 56 * q, fill=(250, 248, 240), w=5)
            elif k == 1: bottle(c, ix, iy, s=1.2 * q, col=(140, 80, 40), label=(240, 220, 160))
            else:
                bottle(c, ix, iy, s=1.2 * q, col=(80, 150, 80), label=WHITE)
                if q > 0.8:                                                # skull on the label
                    c.ell(ix, iy - 2, 13, 11, fill=INK, w=0); c.rect(ix - 7, iy + 6, ix + 7, iy + 14, fill=INK, w=0)
            if q > 0.8: c.text(["EGG", "BRANDY", "STRYCHNINE"][k], ix, iy + (110 if k < 2 else 160), 14, fill=WHITE, sw=6)
    arms = "talk" if t < t_items[2] else ("cover" if t < t_walk else ("point" if t < t_tape else "shrug"))
    bolto_anim(c, 120, FLOOR + 60, t, arms=arms, talk=True, look=1, mouth="o" if t > t_items[2] else "smile")
    title(c, t, "THOMAS HICKS", y=200, col=WHITE, fg=INK)
    if t_items[2] + 0.3 < t < t_walk + 0.6: pill(c, t - t_items[2] - 0.3, "= RAT POISON!", 540, 340, col=RED, fg=WHITE, sz=40)
    if t_items[2] + 0.9 < t < t_walk + 0.6: pill(c, t - t_items[2] - 0.9, "DON'T TRY THIS", 540, 450, col=WHITE, fg=RED, sz=34)
    if t > t_walk + 0.6: pill(c, t - t_walk - 0.6, "CARRIED IN!", 540, 360, col=YEL, fg=INK, sz=44)
    for ti in t_items: c.shake(t, ti, dur=0.2, amp=8)
    c.shake(t, t_tape, dur=0.3, amp=12)
    caption(c, CAP[9], dur, t, y=1480); return c.out()

def s11(t, dur):  # guess: stopwatch spins, 3-2-1, 3:28:53 slam, SLOWEST WIN EVER
    c = sky(t, kind="golden")
    road(c)
    t_cd = 0.157 * dur; step = 0.063 * dur; t_rev = t_cd + 3 * step
    ang = t * 6 if t < t_rev else t_rev * 6
    stopwatch(c, 640, 800, 210, t, ang)
    person(c, 900, FLOOR, t, s=0.9, arms="flail" if t > t_rev else "down", mouth="o", **HICKS)
    if t < t_cd:
        bolto_anim(c, 160, FLOOR, t, arms="talk", talk=True, look=1, mouth="smile")
        pill(c, t - 0.4, "HIS TIME?", 540, 360, col=WHITE, fg=RED, sz=44)
    elif t < t_rev:
        arms, mouth = (("point", "o") if int((t - t_cd) / step) % 2 else ("pump", "grin"))
        bolto_anim(c, 160, FLOOR, t, arms=arms, talk=True, look=1, mouth=mouth)
        pill(c, t - t_cd, "COMMENT A GUESS!", 540, 360, col=WHITE, fg=RED, sz=36)
        countdown(c, t, t_cd, step, x=220, y=640)
    else:
        hp, sq, st = hop(t, t_rev, air=0.4, h=110)
        bolto_anim(c, 160, FLOOR - hp, t, squash=sq, arms="up" if st == "air" else "point", talk=True, look=1,
                   mouth="o", jump=1.0 if st == "air" else 0.0)
        stamp(c, t - t_rev, "3:28:53", y=380, col=YEL, fg=INK, sz=80)
        pill(c, t - t_rev - 0.6, "SLOWEST WIN EVER!", 540, 490, col=RED, fg=WHITE, sz=38)
    title(c, t, "GUESS!", y=200, col=YEL, fg=INK)
    for k in range(3): c.shake(t, t_cd + k * step, dur=0.15, amp=8)
    c.shake(t, t_rev, dur=0.4, amp=16, zoom=1.0 + 0.15 * ease((t - t_rev) / 0.3) if t > t_rev else 1.0, fx=480, fy=860)
    caption(c, CAP[10], dur, t, y=1480); return c.out()

def s12(t, dur):  # wait what: the napper wakes up (!), jumps, sprints under FINISH, 4TH PLACE!
    c = sky(t, kind="golden")
    road(c)
    finish(c, x0=600, x1=960, top=760, label="FINISH")
    t_wake = 0.2 * dur; t_run = 0.35 * dur; t_4 = 0.65 * dur
    look = dict(CARV); look["pants"] = look["skin"]
    if t < t_wake + 0.3:
        sleeper(c, 500, FLOOR, t, look=look, zz=t < t_wake)
        if t > t_wake: bubble(c, t - t_wake, "!", 380, 1000, sz=50, tail=-1)
    else:
        u = max(0.0, t - t_run)
        x = min(780, 500 + u * 420)
        hp, sq, st = hop(t, t_wake + 0.3, air=0.3, h=60)
        if x >= 780: hp2, sq2, st2 = hop(t, t_run + (780 - 500) / 420, air=0.45, h=120); hp, sq, st = hp2, sq2, st2
        runner(c, x, FLOOR - hp, t, look, s=1.0, dist=(u * 420) / 80 if 0 < u and x < 780 else None,
               arms="up" if x >= 780 else None, mouth="grin", jump=1.0 if st == "air" else 0.0)
        beret(c, x, FLOOR - hp, s=1.0)
        hip = FLOOR - hp - 95
        c.rect(x - 32, hip - 4, x + 32, hip + 40, fill=CARV["pants"], w=5)
    arms = "point" if t < t_4 else "pump"
    bolto_anim(c, 130, FLOOR + 60, t, arms=arms, talk=True, look=1, mouth="o" if t < t_4 else "grin")
    title(c, t, "WAIT, WHAT?", y=200, col=YEL, fg=INK)
    if t > t_4: stamp(c, t - t_4, "4TH PLACE!", y=420, col=YEL, fg=INK, sz=64)
    pill(c, t - t_wake - 0.6, "THE NAP GUY", 540, 560 if t > t_4 else 360, col=WHITE, fg=INK, sz=40)
    c.shake(t, t_4, dur=0.35, amp=16, zoom=1.0 + 0.14 * ease((t - t_4) / 0.3) if t > t_4 else 1.0, fx=520, fy=900)
    caption(c, CAP[11], dur, t, y=1480); return c.out()

def s13(t, dur):  # question card: the car on the left, the sleeper on the right, Bolto in the middle
    c = sky(t)
    px.ground(c, FLOOR)
    old_car(c, 190, FLOOR, s=0.7, t=t, spin=0, smoke=0.0)
    sleeper(c, 900, FLOOR + 80, t, look=dict(CARV, pants=CARV["skin"]), s=0.8)
    arms = "point" if t < 0.3 * dur else ("shrug" if t < 0.65 * dur else "hips")
    bolto_anim(c, 540, FLOOR, t, arms=arms, talk=True, look=0, mouth="grin")
    if t < 0.3 * dur: stamp(c, t - 0.1, "BE HONEST", y=230, col=YEL, fg=INK, sz=60)
    else: comment_ask(c, t - 0.3 * dur, "CAR", "NAP", "YOUR CHAMPION?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[12], dur, t, y=1480); return c.out()

def s14(t, dur):  # outro: BOLTO logo, big Bolto hops, a tiny old car drives across
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    cx = -300 + (t * 400) % 1700
    old_car(c, cx, 1160, s=0.55, t=t, spin=t * 2)
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1300 - 70 * pp, 540 + 420 * pp, 1300 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1302, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[13], dur, t, y=1540); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

def sfx(put, S, durs, L):
    d = durs
    def steps(t0, t1, gap=0.14, g=0.4):
        for j in range(int((t1 - t0) / gap)): put(L.thump() * 0.3, t0 + j * gap, g)
    def honk(t0, g=0.6): put(L.sq(330, 0.18, 0.25, 0.1), t0, g); put(L.sq(262, 0.22, 0.25, 0.12), t0 + 0.2, g)
    def cheer(t0, dur, g=0.35):
        for j in range(int(dur / 0.09)): put(L.sq([660, 784, 880, 988][j % 4], 0.05, 0.12, 0.03), t0 + j * 0.09, g)
    # s1: crowd cheers, jogging steps, car rattle + honk, BY CAR stamp
    t_car = 0.66 * d[0]; t_st = 0.8 * d[0]
    put(L.wind(d[0]), S[0], 0.25)
    cheer(S[0] + 0.2, t_car, 0.3)
    steps(S[0], S[0] + 2.2, gap=0.22, g=0.4)
    for j in range(8): put(L.crack() * 0.15, S[0] + t_car + j * 0.06, 0.4)
    honk(S[0] + t_car + 0.4, 0.7)
    put(L.thump(), S[0] + t_st, 1.0); put(L.seq([392, 330, 262], 0.12, 0.2), S[0] + t_st + 0.05, 0.6)
    # s2: rewind
    put(L.tone(1600, 300, 0.8, 0.5) * 0.4, S[1] + 0.1, 0.6); put(L.zip_(0.5), S[1] + 0.3, 0.6)
    steps(S[1] + 0.2, S[1] + d[1] - 0.2, gap=0.25, g=0.3)
    put(L.thump(), S[1] + 0.5 * d[1], 0.9)
    # s3: BANG, many footsteps, car rattle, coughs
    t_go = 0.22 * d[2]; t_car = 0.5 * d[2]; t_cough = 0.78 * d[2]
    put(L.boom(), S[2] + t_go, 0.7); put(L.crack(), S[2] + t_go, 0.8)
    steps(S[2] + t_go + 0.1, S[2] + d[2], gap=0.11, g=0.3)
    put(L.wind(d[2] - t_car), S[2] + t_car, 0.5)
    for j in range(int((t_cough - t_car) / 0.08)): put(L.crack() * 0.1, S[2] + t_car + j * 0.08, 0.35)
    honk(S[2] + t_car + 0.5, 0.5)
    for j in range(3): put(L.sq(180, 0.08, 0.25, 0.05), S[2] + t_cough + j * 0.25, 0.7); put(L.thump() * 0.4, S[2] + t_cough + j * 0.25, 0.5)
    # s4: bucket squeaks, steps, splash drip, facepalm slap
    t_org = 0.35 * d[3]; t_fp = 0.75 * d[3]
    put(L.wind(d[3]), S[3], 0.3)
    for j in range(int(d[3] / 1.4)): put(L.squeak(), S[3] + 0.3 + j * 1.4, 0.6)
    steps(S[3], S[3] + 1.5, gap=0.2, g=0.35)
    put(L.bubble(), S[3] + 1.8, 0.7); put(L.bubble(), S[3] + 2.0, 0.6)
    steps(S[3] + t_org, S[3] + t_org + 0.7, gap=0.18, g=0.4)
    put(L.pop(), S[3] + t_org + 0.7, 0.7)
    put(L.thump(), S[3] + t_fp, 1.0); put(L.seq([392, 370, 349, 294], 0.15, 0.18), S[3] + t_fp + 0.1, 0.5)
    # s5: coin pings flying off, sad notes, scissor snips, hop
    t_money = 0.25 * d[4]; t_snip = 0.68 * d[4]
    for j in range(5): put(L.coin(), S[4] + t_money + j * 0.15, 0.4)
    put(L.seq([392, 330, 262], 0.15, 0.18), S[4] + t_money + 0.9, 0.5)
    for j in range(4): put(L.sq(2200, 0.03, 0.2, 0.02), S[4] + t_snip - 0.3 + j * 0.18, 0.7)
    put(L.jump(), S[4] + t_snip + 0.44, 0.5); put(L.thump(), S[4] + t_snip + 0.79, 0.6); put(L.chime(), S[4] + t_snip + 0.5, 0.4)
    # s6: crunch, rotten squish, cramp groan, snoring
    t_grab = 0.12 * d[5]; t_rot = 0.3 * d[5]; t_cr = 0.42 * d[5]; t_nap = 0.58 * d[5]
    put(L.pop(), S[5] + t_grab, 0.7)
    for j in range(3): put(L.crack() * 0.3, S[5] + t_grab + 0.2 + j * 0.12, 0.5)
    put(L.tone(500, 120, 0.4, 0.2) * 0.5, S[5] + t_rot, 0.7)
    put(L.thump(), S[5] + t_cr, 1.0); put(L.rumble(0.8), S[5] + t_cr, 0.7)
    put(L.thump(), S[5] + t_nap, 0.8)
    for j in range(int((d[5] - t_nap) / 1.0)):
        put(L.tone(110, 90, 0.5, 0.3) * 0.5, S[5] + t_nap + 0.3 + j * 1.0, 0.6)
        put(L.tone(600, 900, 0.25, 0.15) * 0.2, S[5] + t_nap + 0.8 + j * 1.0, 0.5)
    # s7: barks, fast steps, CURSED stamp
    t_cu = 0.75 * d[6]
    steps(S[6] + 0.1 * d[6], S[6] + d[6], gap=0.1, g=0.35)
    for j in range(int(d[6] / 0.66)): put(L.bark(), S[6] + 0.3 + j * 0.66, 0.6)
    put(L.thump(), S[6] + t_cu, 1.0); put(L.seq([330, 311, 294, 277], 0.15, 0.18), S[6] + t_cu + 0.05, 0.5)
    # s8: car arrives (rattle, brakes), hop, driving whoosh, breakdown bang + hiss, steps, stamp
    t_car = 0.15 * d[7]; t_in = 0.3 * d[7]; t_brk = 0.6 * d[7]; t_out = 0.72 * d[7]; t_win = 0.88 * d[7]
    for j in range(int((t_in - t_car) / 0.07)): put(L.crack() * 0.12, S[7] + t_car + j * 0.07, 0.35)
    put(L.brakes(0.6), S[7] + t_car + 0.3, 0.4); honk(S[7] + t_car + 0.2, 0.5)
    put(L.jump(), S[7] + t_in, 0.5); put(L.thump(), S[7] + t_in + 0.3, 0.6)
    put(L.wind(t_brk - t_in), S[7] + t_in, 0.6)
    for j in range(int((t_brk - t_in) / 0.4)): put(L.whoosh(0.3), S[7] + t_in + 0.2 + j * 0.4, 0.4)
    put(L.boom(), S[7] + t_brk, 0.8); put(L.gush(0.8) * 0.4, S[7] + t_brk + 0.1, 0.5)
    steps(S[7] + t_out, S[7] + d[7], gap=0.22, g=0.4)
    put(L.thump(), S[7] + t_win, 0.9); put(L.ding(), S[7] + t_win + 0.1, 0.6)
    # s9: cheering, whistle, boo blips, trophy whoosh, DQ stamp
    t_bust = 0.45 * d[8]; t_dq = 0.62 * d[8]
    cheer(S[8], t_bust, 0.35)
    put(L.tone(2400, 2000, 0.4, 0.3) * 0.5, S[8] + t_bust - 0.2, 0.7)
    put(L.whoosh(0.5), S[8] + t_bust, 0.7)
    for j in range(8): put(L.sq(150, 0.1, 0.2, 0.08), S[8] + t_bust + 0.1 + j * 0.12, 0.4)
    put(L.thump(), S[8] + t_dq, 1.0); put(L.seq([523, 392, 262], 0.12, 0.2), S[8] + t_dq + 0.05, 0.6)
    # s10: three pops, a dizzy warble, dragging steps, tape snap
    t_items = [0.18 * d[9], 0.27 * d[9], 0.36 * d[9]]; t_walk = 0.55 * d[9]; t_tape = 0.85 * d[9]
    for k, ti in enumerate(t_items): put(L.pop(), S[9] + ti, 0.8); put(L.blip(), S[9] + ti + 0.1, 0.5)
    put(L.sq(140, 0.35, 0.25, 0.3), S[9] + t_items[2] + 0.3, 0.6)
    for j in range(4): put(L.tone(700, 500, 0.3, 0.2) * 0.3, S[9] + t_walk - 1.2 + j * 0.3, 0.5)
    steps(S[9] + t_walk, S[9] + d[9], gap=0.3, g=0.45)
    put(L.crack(), S[9] + t_tape, 0.8); put(L.chime(), S[9] + t_tape + 0.1, 0.5)
    # s11: ticking stopwatch, countdown beeps, reveal
    t_cd = 0.157 * d[10]; step = 0.063 * d[10]; t_rev = t_cd + 3 * step
    for j in range(int(t_rev / 0.25)): put(L.sq(2000, 0.015, 0.15, 0.01), S[10] + j * 0.25, 0.5)
    for k in range(3): put(L.sq(880, 0.12, 0.22, 0.1), S[10] + t_cd + k * step, 0.8)
    put(L.sq(1320, 0.3, 0.22, 0.2), S[10] + t_rev, 0.8); put(L.thump(), S[10] + t_rev, 1.0)
    put(L.jump(), S[10] + t_rev + 0.14, 0.5); put(L.thump(), S[10] + t_rev + 0.54, 0.6)
    put(L.seq([392, 370, 349, 330], 0.14, 0.16), S[10] + t_rev + 0.7, 0.4)
    # s12: snore, wake ding, steps, big landing, power-up
    t_wake = 0.2 * d[11]; t_run = 0.35 * d[11]; t_4 = 0.65 * d[11]
    put(L.tone(110, 90, 0.5, 0.3) * 0.5, S[11] + 0.1, 0.6)
    put(L.ding(), S[11] + t_wake, 0.7); put(L.jump(), S[11] + t_wake + 0.44, 0.5)
    steps(S[11] + t_run, S[11] + t_run + 1.0, gap=0.1, g=0.4)
    put(L.powerup(), S[11] + t_4, 0.6); put(L.thump(), S[11] + t_4, 0.9); put(L.coin(), S[11] + t_4 + 0.3, 0.5)
    # s13: stamp, card pop
    put(L.thump(), S[12] + 0.1, 0.9)
    put(L.pop(), S[12] + 0.3 * d[12], 0.9); put(L.chime(), S[12] + 0.3 * d[12] + 0.1, 0.5)
    for j in range(int(d[12] / 1.2)): put(L.tone(110, 90, 0.5, 0.3) * 0.3, S[12] + 0.5 + j * 1.2, 0.4)
    # s14: outro landing + honk
    put(L.jump(), S[13] + 0.55, 0.6); put(L.thump(), S[13] + 1.09, 0.6); honk(S[13] + 1.4, 0.4)
