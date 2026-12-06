"""Episode 08: BRAIN - Why do you forget why you walked into a room?
(Bolto walks into the kitchen for a cookie, the thought goes POOF in the doorway -> back on the couch, nothing ->
 police lineup: the suspect is the door, Notre Dame 2011 -> the test: Bolto x2 carries a box through a doorway vs the
 same distance in one room -> doorway Bolto forgets -> brain = movie scene change, old thoughts filed away ->
 Bolto rips out every door, Mom says no -> "why did you open this video?" -> outro)
Facts (checked 2026-12-06):
- Gabriel Radvansky (University of Notre Dame), Quarterly Journal of Experimental Psychology, 2011 ("Walking through
  doorways causes forgetting"): in a virtual world and in real rooms, people carrying objects (real rooms: in shoe
  boxes) forgot more about them after walking through a doorway than after walking the same distance inside one room.
  Radvansky: a doorway is an "event boundary" in the mind; the earlier decision gets "compartmentalized".
  Sources: Notre Dame news release (Nov 2011), Scientific American "Why Walking through a Doorway Makes You Forget".
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, title, big_x, check
from props import door as door_leaf
from rig import bolto_anim, hop, SEAT
from people import person

OUT = "bolto_08_doorway"
VOICE = [
 "Bolto walks into the kitchen on a mission... and forgets it. Instantly.",
 "He walks back to the couch. Stares at the TV. Nothing. Classic.",
 "The suspect? The door! Scientists at Notre Dame tested this in twenty eleven.",
 "People carried objects through a doorway, or walked the same distance in one room.",
 "The doorway group forgot more! Same steps. Worse memory.",
 "Your brain treats a doorway like a movie scene change. New room, new chapter. Old thoughts get filed away.",
 "Bolto's fix? Rip out every door in the house! Mom said... no.",
 "Wait, why did you open this video? What should Bolto try next? Follow for more!",
]
CAP = [
 "Bolto walks into the kitchen on a mission... and forgets it. Instantly.",
 "He walks back to the couch. Stares at the TV. Nothing. Classic.",
 "The suspect? The door! Scientists at Notre Dame tested this in 2011.",
 "People carried objects through a doorway, or walked the same distance in 1 room.",
 "The doorway group forgot more! Same steps. Worse memory.",
 "Your brain treats a doorway like a movie scene change. New room, new chapter. Old thoughts get filed away.",
 "Bolto's fix? Rip out every door in the house! Mom said... no.",
 "Wait, why did you open this video? What should Bolto try next? Follow for more!",
]
KEY = {"mission...", "forgets", "instantly.", "nothing.", "classic.", "suspect?", "door!", "notre", "dame", "2011.",
       "doorway,", "same", "distance", "1", "doorway", "forgot", "more!", "worse", "memory.", "scene", "change",
       "movie.", "new", "chapter.", "filed", "away.", "fix?", "every", "door", "no.", "open", "video?", "next?", "more!"}
STILLS = [1.3, 2.0, 1.2, 3.8, 2.0, 4.6, 1.0, 1.0]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255)
WALL_L = (84, 128, 140); WALL_L2 = (96, 142, 154); WALL_R = (238, 208, 150); WALL_R2 = (226, 192, 132)
WOOD = (150, 100, 70); WOODD = (118, 78, 56); DOOR = (176, 112, 70); DOORD = (136, 84, 52)
FLOOR = 1250; DOOR_X = 540; DOOR_TOP = 840

# ---------------- helpers ----------------
def window(c, x, y, w=110, h=110):
    c.rect(x - w, y - h, x + w, y + h, fill=(110, 55, 130), w=0)
    c.rect(x - w, y - h * 0.2, x + w, y + h * 0.4, fill=(215, 95, 115), w=0)
    c.rect(x - w, y + h * 0.4, x + w, y + h, fill=(255, 160, 90), w=0)
    c.ell(x + w * 0.4, y + h * 0.85, 46, 46, fill=(255, 220, 130), w=0)
    c.rect(x - w, y - h, x + w, y + h, fill=None, ol=(240, 240, 235), w=18)
    c.line([(x, y - h), (x, y + h)], fill=(240, 240, 235), w=12); c.line([(x - w, y), (x + w, y)], fill=(240, 240, 235), w=12)
    c.rect(x - w - 20, y - h - 16, x + w + 20, y + h + 16, fill=None, ol=INK, w=6)

def cookie(c, x, y, r=50):
    c.ell(x, y, r, r, fill=(205, 150, 90), w=6)
    for dx, dy in ((-0.4, -0.3), (0.3, -0.4), (0.1, 0.2), (-0.3, 0.4), (0.45, 0.3)):
        c.rect(x + dx * r - 7, y + dy * r - 7, x + dx * r + 7, y + dy * r + 7, fill=(90, 50, 30), w=0)

def duck(c, x, y, s=1.0):
    c.ell(x - 5 * s, y + 15 * s, 45 * s, 30 * s, fill=YEL, w=6)
    c.ell(x + 22 * s, y - 25 * s, 25 * s, 24 * s, fill=YEL, w=6)
    c.poly([(x + 44 * s, y - 28 * s), (x + 66 * s, y - 20 * s), (x + 44 * s, y - 14 * s)], fill=(255, 140, 40), w=4)
    c.rect(x + 24 * s, y - 34 * s, x + 32 * s, y - 26 * s, fill=INK, w=0)

def bubble(c, x, feet, p=1.0, kind="cookie", t=0.0):
    """Thought bubble above a character standing at (x, feet). kind: cookie, ?, ..., duck, none."""
    if p <= 0: return
    bx, by = x + 110, feet - 430
    c.ell(x + 34, feet - 300, 14 * p, 12 * p, fill=WHITE, w=5)
    c.ell(x + 62, feet - 336, 20 * p, 17 * p, fill=WHITE, w=5)
    c.ell(bx, by, 105 * p, 82 * p, fill=WHITE, w=6)
    if p < 0.7: return
    if kind == "cookie": cookie(c, bx, by, 46)
    elif kind == "?": c.text("?", bx, by + 4, 96, fill=RED, sw=0)
    elif kind == "...": c.text("." * (1 + int(t * 3) % 3), bx, by - 10, 64, fill=INK, sw=0)
    elif kind == "duck": duck(c, bx - 10, by, 0.8)

def poof(c, x, y, u):
    """Puff of smoke expanding for ~0.5 s."""
    if not 0 <= u < 0.6: return
    for k in range(8):
        a = k / 8 * 2 * math.pi; r = 40 + u * 260
        rr = 46 * (1 - u / 0.6) + 8
        c.ell(x + r * math.cos(a), y + r * 0.7 * math.sin(a), rr, rr, fill=(230, 230, 240), w=5)
    if u < 0.45: c.text("POOF!", x, y, 64, fill=YEL, sw=10)

def room(c, t, leaf=True):
    """Cross-section of a home: living room left, kitchen right, a doorway in the middle at DOOR_X."""
    c.rect(-10, -10, DOOR_X, FLOOR, fill=WALL_L, w=0)
    for k in range(6): c.rect(k * 96 + 20, -10, k * 96 + 50, FLOOR, fill=WALL_L2, w=0)
    c.rect(DOOR_X, -10, W + 10, FLOOR, fill=WALL_R, w=0)
    for i in range(6):
        for j in range(3): c.rect(620 + i * 80, 940 + j * 46, 690 + i * 80, 978 + j * 46, fill=WALL_R2, ol=None, w=0)
    window(c, 270, 600); window(c, 800, 590, 100, 100)
    # floor + baseboard
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=WOOD, w=6)
    for k in range(5): c.line([(-10, FLOOR + 40 + k * 70), (W + 10, FLOOR + 40 + k * 70)], fill=WOODD, w=6)
    for k in range(12): c.line([(k * 110 + (k % 2) * 50, FLOOR + 40), (k * 110 + (k % 2) * 50, FLOOR + 110)], fill=WOODD, w=6)
    c.rect(-10, FLOOR - 24, W + 10, FLOOR, fill=(240, 236, 228), w=5)
    # lamps
    for lx in (270, 820):
        c.line([(lx, -10), (lx, 360)], fill=INK, w=6)
        c.poly([(lx - 60, 420), (lx + 60, 420), (lx + 30, 360), (lx - 30, 360)], fill=(255, 220, 140), w=6)
    # partition wall with the doorway
    c.rect(DOOR_X - 36, -10, DOOR_X + 36, DOOR_TOP, fill=(120, 84, 60), w=6)
    c.rect(DOOR_X - 52, DOOR_TOP - 30, DOOR_X + 52, DOOR_TOP, fill=(240, 236, 228), w=6)
    for jx in (DOOR_X - 52, DOOR_X + 36):  # door frame jambs down to the floor
        c.rect(jx, DOOR_TOP, jx + 16, FLOOR - 24, fill=(240, 236, 228), w=5)
    if leaf:  # leaf swung open into the kitchen, standing on the floor (engine/props.py)
        door_leaf(c, DOOR_X + 52 + 75, FLOOR - 24, w=150, h=FLOOR - 24 - DOOR_TOP, open_=0.85, hinge="left", col=DOOR)

def kitchen(c, t):
    c.rect(900, 860, 1070, FLOOR, fill=(240, 244, 248), w=7, r=10)       # fridge
    c.line([(900, 1000), (1070, 1000)], fill=INK, w=6); c.rect(920, 900, 934, 970, fill=(150, 160, 175), w=0)
    c.rect(920, 1030, 934, 1110, fill=(150, 160, 175), w=0)
    c.rect(640, 1080, 870, FLOOR, fill=(190, 130, 90), w=7)               # counter
    c.rect(630, 1066, 880, 1090, fill=(235, 235, 240), w=6)
    c.line([(755, 1100), (755, FLOOR - 10)], fill=INK, w=6)
    c.rect(700, 980, 790, 1066, fill=(200, 230, 245), w=6, r=10)          # cookie jar
    c.rect(708, 966, 782, 984, fill=(230, 110, 100), w=5, r=6)
    cookie(c, 732, 1036, 18); cookie(c, 762, 1026, 16)

def couch(c):
    c.rect(110, 1060, 460, 1180, fill=(200, 80, 80), w=7, r=20)           # back
    c.rect(100, 1170, 470, 1220, fill=(220, 100, 96), w=7, r=10)          # seat (top = FLOOR - SEAT)
    c.rect(92, 1110, 150, 1236, fill=(190, 70, 70), w=7, r=14); c.rect(420, 1110, 478, 1236, fill=(190, 70, 70), w=7, r=14)
    for x in (120, 450): c.rect(x - 10, 1236, x + 10, FLOOR, fill=INK, w=0)

def tv(c, t):
    c.rect(-20, 1110, 70, FLOOR, fill=WOODD, w=6)
    c.rect(-40, 930, 80, 1100, fill=(40, 40, 52), w=7, r=8)
    rnd = random.Random(int(t * 12))
    for k in range(10):
        y = rnd.uniform(950, 1080); x = rnd.uniform(-20, 50)
        c.rect(x, y, x + 24, y + 6, fill=(200, 210, 230), w=0)

def lane(c, t, top, floor, door, label):
    c.rect(40, top, 1040, floor, fill=(222, 228, 242), w=7)
    for k in range(1, 6): c.line([(40 + k * 166, top + 6), (40 + k * 166, floor - 6)], fill=(205, 212, 230), w=6)
    c.rect(40, floor, 1040, floor + 46, fill=(130, 128, 150), w=7)
    if door:
        c.rect(DOOR_X - 30, top, DOOR_X + 30, floor - 320, fill=(120, 84, 60), w=6)
        for jx in (DOOR_X - 46, DOOR_X + 30): c.rect(jx, floor - 320, jx + 16, floor, fill=(240, 236, 228), w=5)
        door_leaf(c, DOOR_X + 46 + 65, floor, w=130, h=320, open_=0.85, hinge="left", col=DOOR)
    c.rect(56, top + 16, 380, top + 74, fill=(60, 64, 96), w=5, r=12)
    c.text(label, 218, top + 46, 30, fill=YEL if door else (140, 220, 255), sw=0)

def box_in_hands(c, x, feet, lid=0.0):
    c.rect(x - 52, feet - 150, x + 52, feet - 78, fill=(196, 150, 100), w=6)
    c.line([(x - 52, feet - 128), (x + 52, feet - 128)], fill=(150, 108, 70), w=6)

CARRY = ((25, -95), (25, -95))

def carry_bolto(c, x, feet, t, walk=None, **kw):
    bolto_anim(c, x, feet, t, arms=CARRY, walk=walk, **kw)
    box_in_hands(c, x, feet + (-6 if walk is not None and abs(math.sin((walk % 1) * 2 * math.pi)) > 0.5 else 0))

def stamp(c, u, txt, y=420, col=YEL, fg=INK, wdt=None):
    q = back(u / 0.3)
    if q <= 0: return
    wdt = wdt or (len(txt) * 44 + 120)
    c.rect(540 - wdt / 2 * q, y - 64, 540 + wdt / 2 * q, y + 64, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, 52, fill=fg, sw=0)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: walks from the couch area to the kitchen with a cookie thought; it goes POOF in the doorway
    c = sky(t); room(c, t); kitchen(c, t); couch(c); tv(c, t)
    x0, x1, t_end = 180, 700, 1.7
    x = lerp(x0, x1, min(1, t / t_end))
    cross = (DOOR_X - x0) / (x1 - x0) * t_end
    if t < t_end:
        bolto_anim(c, x, FLOOR, t, walk=(x - x0) / 140, arms="pump" if t < cross else "down", talk=True, mouth="grin", look=1)
    elif t < 2.3:
        bolto_anim(c, x, FLOOR, t, arms="down", talk=True, mouth="o")
    else:
        bolto_anim(c, x, FLOOR, t, arms="shrug", talk=True, mouth="o", look=-1 if int(t * 2) % 2 else 1)
    if t < cross:
        bubble(c, x, FLOOR, back(t / 0.3), "cookie")
        title(c, t, "MISSION: COOKIE", y=200)
    poof(c, x + 110, FLOOR - 430, t - cross)
    if t > t_end + 0.1: bubble(c, x, FLOOR, back((t - t_end - 0.1) / 0.3), "?")
    if t > 2.3: c.text("WAIT... WHAT?", 690, 790, 44, fill=YEL, sw=10)
    z = 1.0 + 0.4 * ease((t - 2.3) / 0.3) if t > 2.3 else 1.0
    c.shake(t, cross, dur=0.3, amp=14, zoom=z, fx=x + 40, fy=FLOOR - 240)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # walks back to the couch, sits, stares at the TV: "..." -> CLASSIC.
    c = sky(t); room(c, t); kitchen(c, t); couch(c); tv(c, t)
    x0, x1, t_end = 700, 290, 1.5
    if t < t_end:
        x = lerp(x0, x1, t / t_end)
        bolto_anim(c, x, FLOOR, t, walk=(x0 - x) / 140, arms="talk", talk=True, look=-1)
    else:
        arms = "down" if t < 2.6 else "shrug"
        bolto_anim(c, x1, FLOOR, t, sit=True, arms=arms, talk=True, look=-1, mouth="smile")
        bubble(c, x1, FLOOR - SEAT, back((t - t_end - 0.2) / 0.3), "...", t)
    if t > 2.6: stamp(c, t - 2.6, "CLASSIC.", y=300, col=(255, 140, 80), fg=WHITE)
    c.shake(t, t_end, dur=0.2, amp=8)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def lineup_door(c, x, y, t, angry=True, s=1.0):
    c.rect(x - 100 * s, y - 420 * s, x + 100 * s, y, fill=DOOR, w=7)
    c.rect(x - 70 * s, y - 380 * s, x + 70 * s, y - 250 * s, fill=DOORD, w=0)
    c.rect(x - 70 * s, y - 200 * s, x + 70 * s, y - 40 * s, fill=DOORD, w=0)
    c.ell(x + 70 * s, y - 210 * s, 12 * s, 12 * s, fill=YEL, w=4)
    ey = y - 300 * s; look = 8 * math.sin(t * 2)
    for sx in (-38, 38):
        c.rect(x + sx * s - 14 * s + look, ey - 14 * s, x + sx * s + 14 * s + look, ey + 18 * s, fill=WHITE, w=4)
        c.rect(x + sx * s - 5 * s + look, ey - 2 * s, x + sx * s + 7 * s + look, ey + 12 * s, fill=INK, w=0)
    if angry:
        c.line([(x - 62 * s, ey - 36 * s), (x - 16 * s, ey - 22 * s)], fill=INK, w=10)
        c.line([(x + 62 * s, ey - 36 * s), (x + 16 * s, ey - 22 * s)], fill=INK, w=10)
    c.line([(x - 30 * s, ey + 60 * s), (x + 30 * s, ey + 54 * s + 6 * math.sin(t * 9))], fill=INK, w=8)

def s3(t, dur):  # police lineup: the suspect is the door; Bolto points; NOTRE DAME 2011 card
    c = C(px.SKY); stars(c, t)
    c.rect(-10, 360, W + 10, FLOOR, fill=(92, 98, 124), w=6)
    for k in range(7):
        y = FLOOR - k * 120
        c.line([(-10, y), (W + 10, y)], fill=(130, 136, 160), w=6)
        c.text(f"{k}", 40, y - 30, 26, fill=(170, 176, 200), sw=0)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(60, 60, 78), w=6)
    # spotlight cone on the door
    c.poly([(560, 360), (700, 360), (900, FLOOR), (360, FLOOR)], fill=(118, 124, 150), ol=None, w=0)
    hp, sq, st = hop(t, 0.3, air=0.4, h=160)
    dy = hp if st == "air" else 0
    lineup_door(c, 630, FLOOR - dy, t, s=1.0)
    c.rect(560, FLOOR - 60, 700, FLOOR - 4, fill=WHITE, w=5) if st in ("after",) else None
    if st == "after": c.text("#1", 630, FLOOR - 32, 30, fill=INK, sw=0)
    arms = "talk" if t < 1.0 else ("point" if t < 3.0 else "hips")
    bolto_anim(c, 220, FLOOR, t, arms=arms, talk=True, look=1, mouth="smile")
    title(c, t - 0.2, "SUSPECT", y=230, col=RED, fg=WHITE)
    if t > 1.0: c.text("!!", 630, 740, 60, fill=YEL, sw=10)
    if t > 2.2: stamp(c, t - 2.2, "NOTRE DAME, 2011", y=430, col=WHITE, fg=INK, wdt=860)
    c.shake(t, 0.3 + 0.14 + 0.4, dur=0.3, amp=16)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

A_TOP, A_FL, B_TOP, B_FL = 420, 820, 900, 1300

def s4(t, dur):  # the test: Bolto x2 carries a box, top lane through a doorway, bottom lane same distance
    c = sky(t)
    lane(c, t, A_TOP, A_FL, True, "DOORWAY")
    lane(c, t, B_TOP, B_FL, False, "ONE ROOM")
    title(c, t, "THE TEST", y=230, col=(140, 110, 220), fg=WHITE)
    for k, (fl, t0) in enumerate(((A_FL, 0.3), (B_FL, 0.5))):
        u = max(0, t - t0); x = lerp(170, 880, min(1, u / 3.2))
        moving = 0 < u < 3.2
        carry_bolto(c, x, fl, t + k, walk=(x - 170) / 140 if moving else None, talk=True, look=1)
    if t > 3.6:
        q = ease((t - 3.6) / 0.4)
        c.arrow(170, B_FL + 90, lerp(170, 900, q), B_FL + 90, YEL, w=14)
        c.text("SAME STEPS", 540, B_FL + 130, 34, fill=WHITE, sw=8)
    caption(c, CAP[3], dur, t, y=1480 + 40); return c.out()

def s5(t, dur):  # quiz: doorway Bolto "?" + red X, one-room Bolto remembers the duck + check
    c = sky(t)
    lane(c, t, A_TOP, A_FL, True, "DOORWAY")
    lane(c, t, B_TOP, B_FL, False, "ONE ROOM")
    xa = xb = 860
    if t < 1.6: carry_bolto(c, xa, A_FL, t, talk=True, mouth="o", look=-1)
    else: bolto_anim(c, xa, A_FL, t, arms="flail", talk=True, mouth="o")
    bubble(c, xa - 230, A_FL + 40, back((t - 0.3) / 0.3), "?")
    if t < 1.0: carry_bolto(c, xb, B_FL, t + 1, talk=True, look=-1)
    else:
        bolto_anim(c, xb, B_FL, t, arms="pump", talk=True, mouth="grin")
    bubble(c, xb - 230, B_FL + 40, back((t - 0.6) / 0.3), "duck")
    if t > 0.9: big_x(c, t - 0.9, x=330, y=640, size=110)
    if t > 1.2: check(c, t - 1.2, x=250, y=1120)
    stamp(c, t - 0.2, "WHAT'S IN THE BOX?", y=230, col=WHITE, fg=INK, wdt=900)
    z = 1.0 + 0.35 * ease((t - 1.6) / 0.25) if 1.6 < t < 2.8 else 1.0
    c.shake(t, 1.6, dur=0.3, amp=14, zoom=z, fx=760, fy=640)
    if t > 2.8: stamp(c, t - 2.8, "WORSE MEMORY!", y=230, col=RED, fg=WHITE, wdt=760)
    caption(c, CAP[4], dur, t, y=1480 + 40); return c.out()

def frame_mini(c, x, y, kind, lab):
    c.rect(x - 150, y - 110, x + 150, y + 110, fill=WALL_L if kind == 0 else WALL_R, w=0)
    c.rect(x - 150, y + 60, x + 150, y + 110, fill=WOOD, w=0)
    if kind == 0: c.rect(x - 110, y + 10, x + 20, y + 60, fill=(200, 80, 80), w=4, r=8)
    else: c.rect(x + 30, y - 50, x + 120, y + 60, fill=(240, 244, 248), w=4)
    c.text(lab, x, y - 70, 18, fill=WHITE, sw=6)

def cabinet(c, x, y, open_):
    c.rect(x - 140, y - 380, x + 140, y, fill=(150, 158, 176), w=7, r=6)
    for k in range(3):
        dy = y - 360 + k * 120; ox = open_ * 110 if k == 0 else 0
        c.rect(x - 120 - ox, dy, x + 120 - ox, dy + 100, fill=(176, 184, 200), w=6, r=4)
        c.rect(x - 30 - ox, dy + 40, x + 30 - ox, dy + 56, fill=INK, w=0)
    c.rect(x - 90, y - 330, x + 90, y - 300, fill=WHITE, w=4)

def s6(t, dur):  # movie: film strip of rooms, clapperboard SCENE 2 slams, cookie thought filed away in a cabinet
    c = sky(t)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(120, 40, 56), w=6)
    for k in range(9): c.rect(k * 130, FLOOR + 40, k * 130 + 60, FLOOR + 60, fill=(150, 56, 72), w=0)
    # film strip scrolling left
    off = (t * 160) % 340
    c.rect(-10, 380, W + 10, 720, fill=(30, 30, 40), w=6)
    for k in range(12):
        hx = k * 100 - off % 100
        c.rect(hx, 396, hx + 50, 426, fill=(220, 220, 230), w=0); c.rect(hx, 674, hx + 50, 704, fill=(220, 220, 230), w=0)
    for k in range(5):
        fx = 170 + k * 340 - off
        frame_mini(c, fx, 550, k % 2, "1" if k % 2 == 0 else "2")
    # clapperboard snaps at t_snap
    t_snap = 1.6
    cx, cy = 260, 1000
    if t > 0.3:
        p = back((t - 0.3) / 0.3)
        ang = 0.6 if t < t_snap else 0.0
        c.rect(cx - 150 * p, cy - 40, cx + 150 * p, cy + 140, fill=(40, 40, 52), w=7)
        if p > 0.7:
            c.text("SCENE 2", cx, cy + 50, 34, fill=WHITE, sw=0)
            ca, sa = math.cos(-ang), math.sin(-ang)
            pts = [(cx - 150, cy - 40), (cx + 150, cy - 40), (cx + 150, cy - 90), (cx - 150, cy - 90)]
            R = lambda q: (cx - 150 + (q[0] - cx + 150) * ca - (q[1] - cy + 40) * sa, cy - 40 + (q[0] - cx + 150) * sa + (q[1] - cy + 40) * ca)
            c.poly([R(q) for q in pts], fill=WHITE, w=6)
            for k in range(4):
                a, b = R((cx - 120 + k * 75, cy - 40)), R((cx - 90 + k * 75, cy - 90))
                c.line([a, b], fill=INK, w=14)
        if t_snap <= t < t_snap + 0.5: c.text("CLACK!", cx, cy - 170, 52, fill=YEL, sw=10)
    # cabinet: drawer opens, cookie thought flies in, slams shut
    t_open, t_shut = 3.0, 4.3
    o = ease((t - t_open) / 0.3) if t < t_shut else max(0, 1 - (t - t_shut) / 0.12)
    cabinet(c, 880, FLOOR, o if t > t_open else 0)
    c.text("OLD", 880, FLOOR - 316, 22, fill=INK, sw=0)
    if t_open + 0.2 < t < t_shut + 0.05:
        a = ease((t - t_open - 0.2) / (t_shut - t_open - 0.3))
        kx = lerp(540, 770, a); ky = lerp(860, FLOOR - 320, a) - 160 * math.sin(a * math.pi)
        cookie(c, kx, ky, 40 * (1 - 0.4 * a))
    if t > t_shut: c.text("FILED!", 880, FLOOR - 470, 50, fill=YEL, sw=10)
    arms = "talk" if t < t_snap else ("point" if t < t_open else "talk")
    bolto_anim(c, 540, FLOOR, t, arms=arms, talk=True, look=1 if t > t_open else -1, mouth="smile")
    c.shake(t, t_snap, dur=0.25, amp=14); c.shake(t, t_shut, dur=0.25, amp=12) if t >= t_shut else None
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def door_overhead(c, x, y, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda dx, dy: (x + dx * ca - dy * sa, y + dx * sa + dy * ca)
    c.poly([R(-200, -50), R(200, -50), R(200, 30), R(-200, 30)], fill=DOOR, w=6)
    c.ell(*R(160, -10), 10, 10, fill=YEL, w=4)

def s7(t, dur):  # Bolto runs with a door over his head (doors pile up), Mom walks in: "NO." -> he drops it
    c = sky(t); room(c, t, leaf=False); kitchen(c, t); couch(c)
    for k in range(3):  # pile of ripped-out doors
        c.poly([(40, FLOOR - k * 34), (430, FLOOR - k * 34 - 10), (430, FLOOR - k * 34 - 44), (40, FLOOR - k * 34 - 34)], fill=DOOR if k % 2 else DOORD, w=6)
    t_mom, t_drop = 2.0, 3.0
    if t < t_mom:
        x = 760 - 260 * (t / t_mom)
        bolto_anim(c, x, FLOOR, t, walk=(760 - x) / 140, run=True, arms="up", talk=True, mouth="grin", look=-1)
        door_overhead(c, x, FLOOR - 300 + 8 * math.sin(t * 20), 0.05 * math.sin(t * 9))
        title(c, t, "NO MORE DOORS!", y=230, col=GRN, fg=WHITE)
    else:
        x = 500
        if t < t_drop:
            bolto_anim(c, x, FLOOR, t, arms="up", talk=True, mouth="o", look=1)
            door_overhead(c, x, FLOOR - 300, 0)
        else:
            u = t - t_drop; fy = min(FLOOR - 30, FLOOR - 300 + 2200 * u * u)
            door_overhead(c, x + 60 + 200 * min(1, u / 0.4), fy, min(0.15, u))
            bolto_anim(c, x, FLOOR, t, arms="cover", talk=True, mouth="o", look=1)
    # mom walks in from the right
    if t > t_mom - 0.6:
        u = t - (t_mom - 0.6); mx = max(830, 1180 - 350 * u / 0.8)
        walking = mx > 830
        person(c, mx, FLOOR, t, shirt=(120, 170, 120), pants=(70, 60, 90), hair=(70, 44, 30), style="long",
               arms="hips" if not walking else "down", walk=(1180 - mx) / 130 if walking else None, flip=True,
               talk=True if 2.4 < t < 3.2 else False, mouth="line")
    if t > 2.4:
        q = back((t - 2.4) / 0.25)
        c.rect(800 - 120 * q, 620 - 80 * q, 800 + 120 * q, 620 + 80 * q, fill=WHITE, w=8, r=30)
        c.poly([(780, 700), (830, 700), (820, 760)], fill=WHITE, w=0)
        if q > 0.7: c.text("NO.", 800, 622, 64, fill=RED, sw=0)
    c.shake(t, t_drop + 0.4, dur=0.3, amp=18)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # Bolto in the doorway, looks at the viewer with a "?" -> outro
    if t < 2.4:
        c = sky(t); room(c, t); kitchen(c, t); couch(c); tv(c, t)
        bolto_anim(c, DOOR_X, FLOOR, t, arms="shrug" if t < 1.2 else "point", talk=True, mouth="o" if t < 1.2 else "grin")
        bubble(c, DOOR_X, FLOOR, back((t - 0.2) / 0.3), "?")
        if t > 0.8: c.text("AND YOU?", 540, 300, 60, fill=YEL, sw=10)
        c.camera(1.0 + 0.25 * ease(t / 2.0), DOOR_X + 60, FLOOR - 300)
        caption(c, CAP[7], dur, t, y=1480); return c.out()
    u = t - 2.4
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(u / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    hp, sq, st = hop(u, 0.5, air=0.45, h=120)
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < u < 1.2, jump=1.0 if st == "air" else 0.0)
    if u > 0.5:
        pp = 1 + 0.05 * math.sin(u * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(u, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    rng = L.rng
    # s1: footsteps, happy hum notes, POOF (noise burst + down tone), confused boing
    for k in range(6): put(L.thump() * 0.35, S[0] + 0.1 + k * 0.28, 0.5)
    put(L.seq([659, 784, 880], 0.12, 0.16), S[0] + 0.2, 0.6)
    put(L.lp(rng.standard_normal(int(0.4 * L.SR)), 10) * L.env(int(0.4 * L.SR), 0.005, 0.1), S[0] + 1.02, 0.9)
    put(L.tone(900, 200, 0.4, 0.25) * 0.4, S[0] + 1.05, 0.9)
    put(L.tone(300, 600, 0.25, 0.15) * 0.4, S[0] + 1.85, 0.8); put(L.tone(600, 300, 0.25, 0.15) * 0.4, S[0] + 2.1, 0.8)
    put(L.whoosh(0.3), S[0] + 2.3, 0.7)
    # s2: footsteps, couch flop, TV static, crickets of silence, stamp
    for k in range(5): put(L.thump() * 0.35, S[1] + 0.1 + k * 0.28, 0.5)
    put(L.thump(), S[1] + 1.5, 0.9); put(L.squeak(), S[1] + 1.55, 0.8)
    put(L.lp(rng.standard_normal(int(max(0.5, durs[1] - 1.6) * L.SR)), 2) * 0.12, S[1] + 1.6, 0.6)
    for k in range(3): put(L.cricket(), S[1] + 1.9 + k * 0.3, 0.9)
    put(L.pop(), S[1] + 2.6, 0.9); put(L.thump(), S[1] + 2.65, 0.6)
    # s3: dun-dun-DUN, door hop landing, card pop
    put(L.seq([196, 185], 0.25, 0.25), S[2] + 0.05, 0.8); put(L.sq(147, 0.6, 0.25, 0.4), S[2] + 0.6, 0.9)
    put(L.jump(), S[2] + 0.35, 0.6); put(L.thump(), S[2] + 0.84, 1.0)
    put(L.pop(), S[2] + 2.2, 0.8); put(L.ding(), S[2] + 2.35, 0.6)
    # s4: two sets of footsteps, box rattle, arrow whoosh
    for k in range(11): put(L.thump() * 0.3, S[3] + 0.4 + k * 0.29, 0.5)
    for k in range(4): put(L.crack() * 0.3, S[3] + 0.6 + k * 0.8, 0.3)
    put(L.whoosh(0.4), S[3] + 3.6, 0.7); put(L.coin(), S[3] + 4.0, 0.5)
    # s5: quiz buzzer, wrong buzz, right ding, panic, stamp
    put(L.sq(880, 0.15, 0.2), S[4] + 0.2, 0.6); put(L.sq(1175, 0.2, 0.2), S[4] + 0.35, 0.6)
    put(L.sq(110, 0.45, 0.3, 0.3), S[4] + 0.9, 0.9); put(L.coin(), S[4] + 1.2, 0.7)
    put(L.tone(800, 400, 0.5, 0.3) * 0.4, S[4] + 1.6, 0.8); put(L.thump(), S[4] + 1.6, 0.7)
    put(L.pop(), S[4] + 2.8, 0.9)
    # s6: projector clatter, CLACK, drawer slide, cookie whoosh, slam
    for k in range(int(durs[5] / 0.12)): put(L.sq(60, 0.03, 0.08), S[5] + k * 0.12, 0.4)
    put(L.crack(), S[5] + 1.6, 1.0); put(L.thump(), S[5] + 1.6, 0.9)
    put(L.zip_(0.3), S[5] + 3.0, 0.9); put(L.whoosh(0.5), S[5] + 3.3, 0.8)
    put(L.thump(), S[5] + 4.3, 1.0); put(L.crack(), S[5] + 4.32, 0.6); put(L.ding(990), S[5] + 4.45, 0.5)
    # s7: running feet, power-up, mom footsteps, NO sting, door crash
    for k in range(7): put(L.thump() * 0.35, S[6] + 0.05 + k * 0.18, 0.5)
    put(L.powerup(), S[6] + 0.1, 0.6)
    for k in range(3): put(L.thump() * 0.3, S[6] + 1.5 + k * 0.27, 0.5)
    put(L.sq(220, 0.35, 0.25, 0.25), S[6] + 2.4, 0.8)
    put(L.whoosh(0.3), S[6] + 3.0, 0.6); put(L.boom(), S[6] + 3.4, 0.9); put(L.crack(), S[6] + 3.42, 0.7)
    put(L.seq([330, 311, 294], 0.16, 0.16), S[6] + 3.7, 0.6)
    # s8: question boing, jump on the outro
    put(L.tone(300, 700, 0.3, 0.2) * 0.4, S[7] + 0.2, 0.7); put(L.thump(), S[7] + 2.4 + 1.09, 0.6)
