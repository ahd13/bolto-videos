"""Episode 13: BRAIN - Why do onions make you cry?
(Bolto chops one onion and cries tear-fountains: the onion is attacking -> inside: tiny separate bags, the knife
 bursts them, they mix -> a sneaky gas floats up into his eyes, tears flood to wash it out -> it's the onion's alarm:
 a rabbit bites one and runs off crying -> scientists in Japan found the enzyme, Ig Nobel Prize 2013 -> fix: chill
 the onion, or ski goggles -> worst kitchen job? do onions make YOU cry? yes / no -> outro)
Facts (checked 2026-12-07):
- Cutting an onion damages its cells; chemicals kept apart in the cell mix and react (alliinase is released from
  little "bags" when a cell is damaged). The product, syn-propanethial-S-oxide, becomes airborne, reaches the eyes and
  makes the tear glands release tears "to wash the irritant away". It is "thought to be a natural defence against
  being eaten by animals". Cooling onions before chopping "might help" by making the gas less volatile.
  Sources: Royal Society of Chemistry "Why chopping onions can turn on the waterworks" (Magnificent molecules:
  propanethial-S-oxide); Library of Congress "Why does chopping an onion make you cry?".
- Imai et al. (House Foods, Japan), "An onion enzyme that makes the eyes water", Nature 419, 685 (2002): found
  lachrymatory-factor synthase. This work won the 2013 Ig Nobel Prize in Chemistry (Scientific American blog,
  "IgNobels 2013: The Tearless Onion").
"""
import math, random
import px
from px import C, W, INK, ease, back, lerp, caption, stars, sun
from scenes_lib import sky, comment_ask, title as _title

def title(c, u, *a, **k):
    if u > 0: _title(c, u, *a, **k)
from rig import bolto_anim, hop
from people import person
from props import onion, knife, door

OUT = "bolto_13_onions"
VOICE = [
 "Bolto chops ONE onion... and bursts into tears. He's not sad. He's under attack!",
 "Inside, an onion keeps its chemicals in tiny separate bags. One cut... the bags burst and mix.",
 "That makes a sneaky gas. It floats up into your eyes, and they flood to wash it out.",
 "It's the onion's alarm, to stop animals from eating it. Smart vegetable.",
 "Scientists in Japan found the enzyme behind it, and won an Ig Nobel Prize in twenty thirteen!",
 "Bolto's fix? Chill the onion first: less gas. Or... ski goggles. Fashion!",
 "Worst kitchen job ever. Fight me. Do onions make YOU cry? Yes or no?",
 "Follow Bolto for more!",
]
CAP = [
 "Bolto chops 1 onion... and bursts into tears. He's not sad. He's under attack!",
 "Inside, an onion keeps its chemicals in tiny separate bags. 1 cut... the bags burst and mix.",
 "That makes a sneaky gas. It floats up into your eyes, and they flood to wash it out.",
 "It's the onion's alarm, to stop animals from eating it. Smart vegetable.",
 "Scientists in Japan found the enzyme behind it, and won an Ig Nobel Prize in 2013!",
 "Bolto's fix? Chill the onion first: less gas. Or... ski goggles. Fashion!",
 "Worst kitchen job ever. Fight me. Do onions make YOU cry? Yes or no?",
 "Follow Bolto for more!",
]
KEY = {"1", "onion...", "bursts", "tears.", "sad.", "attack!", "tiny", "separate", "bags.", "cut...", "burst", "mix.",
       "sneaky", "gas.", "eyes,", "flood", "wash", "out.", "alarm,", "animals", "smart", "vegetable.",
       "japan", "enzyme", "2013!", "ig", "nobel", "prize", "fix?", "chill", "less", "gas.", "ski", "goggles.",
       "fashion!", "worst", "kitchen", "job", "ever.", "fight", "me.", "you", "cry?", "yes", "no?", "more!"}
STILLS = [4.2, 4.6, 3.2, 3.0, 4.6, 4.4, 4.4, 1.5]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90); WHITE = (255, 255, 255); BLUE = (80, 150, 240)
TEAR = (120, 200, 255); TEAR_D = (60, 130, 220)
WALL = (232, 200, 150); WALL2 = (220, 186, 134); TILE = (240, 238, 228); TILE_L = (214, 210, 200)
WOOD = (150, 100, 66); WOOD2 = (130, 84, 56); CAB = (96, 140, 150); CAB_D = (76, 116, 126)
GAS = (196, 230, 140); GAS_D = (150, 196, 100)
FLOOR = 1250
WIN = (90, 380, 470, 760)
CT_X0, CT_X1, CT_TOP = 420, 1010, FLOOR - 130      # counter (top surface line)
BOARD_TOP = CT_TOP - 16
BX = 330                                           # Bolto's usual spot, left of the counter

def hand_pos(x, feet, a1, b, side=1):
    """Where Bolto's hand ends up for arm angles (a1, b) (rig.py maths, scale 1)."""
    sh = (x + (57 if side > 0 else -63), feet - 135)
    e = (sh[0] + side * math.sin(math.radians(a1)) * 27.6, sh[1] + math.cos(math.radians(a1)) * 27.6)
    return (e[0] + side * math.sin(math.radians(a1 + b)) * 25.2, e[1] + math.cos(math.radians(a1 + b)) * 25.2)

# ---------------- kitchen ----------------
def kitchen(c, t, fridge_open=0.0):
    x0, y0, x1, y1 = WIN
    c.rect(-10, -10, W + 10, y0, fill=WALL, w=0)
    c.rect(-10, y0, x0, FLOOR, fill=WALL, w=0); c.rect(x1, y0, W + 10, FLOOR, fill=WALL, w=0)
    c.rect(x0, y1, x1, FLOOR, fill=WALL, w=0)
    for k in range(9): c.rect(k * 130 + 30, 0, k * 130 + 54, y0, fill=WALL2, w=0)
    c.rect(x0 - 14, y0 - 14, x1 + 14, y1 + 14, fill=None, ol=(250, 246, 236), w=16)
    c.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(250, 246, 236), w=10)
    c.rect(x0 - 30, y1 + 8, x1 + 30, y1 + 30, fill=(250, 246, 236), w=5)
    # backsplash tiles behind the counter
    c.rect(CT_X0, CT_TOP - 300, W + 10, CT_TOP, fill=TILE, w=0)
    for r in range(5):
        c.line([(CT_X0, CT_TOP - 300 + r * 60), (W + 10, CT_TOP - 300 + r * 60)], fill=TILE_L, w=4)
        for k in range(8):
            xx = CT_X0 + k * 90 + (45 if r % 2 else 0)
            c.line([(xx, CT_TOP - 300 + r * 60), (xx, CT_TOP - 240 + r * 60)], fill=TILE_L, w=4)
    # upper cabinets
    for k in range(3):
        cx = 560 + k * 170
        c.rect(cx, 380, cx + 160, 640, fill=CAB, w=6, r=6)
        c.rect(cx + 18, 400, cx + 142, 620, fill=CAB_D, w=0, r=4)
        c.rect(cx + 70, 600, cx + 90, 612, fill=YEL, w=3)
    # floor
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=WOOD, w=6)
    for r in range(6):
        y = FLOOR + 40 + r * 110
        c.line([(-10, y), (W + 10, y)], fill=WOOD2, w=6)
        for k in range(4):
            xx = (k * 300 + r * 140) % 1200
            c.line([(xx, y), (xx, y + 110)], fill=WOOD2, w=6)
    # counter: cabinet body standing on the floor, worktop, doors
    c.rect(CT_X0, CT_TOP, CT_X1, FLOOR, fill=CAB, w=6)
    c.rect(CT_X0 - 14, CT_TOP - 4, CT_X1 + 14, CT_TOP + 18, fill=(236, 232, 224), w=6)
    for k in range(3):
        dx = CT_X0 + 20 + k * 196
        c.rect(dx, CT_TOP + 34, dx + 176, FLOOR - 14, fill=CAB_D, w=4, r=4)
        c.rect(dx + 80, CT_TOP + 46, dx + 96, CT_TOP + 56, fill=YEL, w=3)

def board(c, x0=440, x1=760):
    c.rect(x0, BOARD_TOP, x1, CT_TOP - 4, fill=(206, 160, 104), w=5, r=4)
    c.rect(x1 - 30, BOARD_TOP + 4, x1 - 16, CT_TOP - 8, fill=(170, 120, 74), w=0)

def tear_fountain(c, x, feet, t, amt=1.0, n=10):
    """Two cartoon tear jets spraying out of Bolto's eyes (amt 0..1 sets how far they reach)."""
    if amt <= 0: return
    for side, ex in ((-1, x - 30), (1, x + 24)):
        for k in range(n):
            u = (t * 1.8 + k / n) % 1
            dx = side * (40 + 300 * u) * amt
            dy = -120 * amt * math.sin(u * math.pi) + 260 * u * u * amt
            yy = feet - 200 + dy
            if yy > FLOOR - 6: continue
            r = 10 + 6 * (1 - u)
            c.rect(ex + dx - r, yy - r, ex + dx + r, yy + r, fill=TEAR if k % 2 else WHITE, w=0)
        c.rect(ex - 10, feet - 206, ex + 10, feet - 190, fill=TEAR, w=0)
    # a puddle that grows on the floor
    pw = 60 + 120 * amt
    c.ell(x, FLOOR + 6, pw, 14, fill=TEAR, ol=TEAR_D, w=4)

def gas_cloud(c, x, y, t, s=1.0, eyes=True, fade=1.0):
    """Sneaky pale-green gas puff with shifty eyes."""
    if fade <= 0: return
    k = s * fade
    for dx, dy, r in ((-60, 10, 54), (0, -20, 64), (60, 6, 54), (20, 34, 50), (-30, 36, 44)):
        c.ell(x + dx * k + 6 * math.sin(t * 4 + dx), y + dy * k, r * k, r * 0.8 * k, fill=GAS, ol=GAS_D, w=4)
    for dx, dy, r in ((-60, 10, 44), (0, -20, 54), (60, 6, 44), (20, 34, 40), (-30, 36, 34)):
        c.ell(x + dx * k + 6 * math.sin(t * 4 + dx), y + dy * k, r * k, r * 0.8 * k, fill=GAS, w=0)
    if eyes and k > 0.6:
        lk = 8 * math.sin(t * 3)
        for sx in (-22, 22):
            c.rect(x + sx * k - 12 + lk, y - 14 * k, x + sx * k + 12 + lk, y + 6 * k, fill=WHITE, w=4)
            c.rect(x + sx * k - 4 + lk + 4, y - 8 * k, x + sx * k + 4 + lk + 4, y + 4 * k, fill=INK, w=0)
        c.line([(x - 36 * k, y - 26 * k), (x - 8 * k, y - 20 * k)], fill=INK, w=6)
        c.line([(x + 36 * k, y - 26 * k), (x + 8 * k, y - 20 * k)], fill=INK, w=6)
        c.arc(x, y + 22 * k, 16 * k, 8 * k, 10, 170, fill=INK, w=5)

def stamp(c, u, txt, y=420, col=YEL, fg=INK, sz=56):
    if u <= 0: return
    q = back(u / 0.3)
    wdt = c.tw(txt, sz) + 120
    c.rect(540 - wdt / 2 * q, y - 66, 540 + wdt / 2 * q, y + 66, fill=col, w=8, r=26)
    if q > 0.7: c.text(txt, 540, y, sz, fill=fg, sw=0)

def chop_arm(t, speed=7.0):
    """Right arm chopping up and down; returns (arm angles, hand pos offset fn)."""
    a1 = 110 - 18 * (0.5 + 0.5 * math.sin(t * speed * 2 * math.pi / 2))
    return ((8, 0), (a1, 0))

def goggles(c, x, feet, up=False):
    """Ski goggles on Bolto's face (or pushed up on his forehead)."""
    y = feet - (236 if up else 200)
    c.rect(x - 66, y - 10, x + 62, y + 8, fill=(40, 40, 52), w=0)
    c.rect(x - 58, y - 26, x + 54, y + 24, fill=(255, 140, 60), w=6, r=14)
    c.rect(x - 48, y - 18, x + 44, y + 14, fill=(120, 200, 255), w=0, r=10)
    c.rect(x - 36, y - 14, x - 18, y - 4, fill=WHITE, w=0)
    c.rect(x - 6, y - 4, x + 2, y + 24, fill=(255, 140, 60), w=0)

# ---------------- scenes ----------------
def s1(t, dur):  # hook: Bolto chops an onion, tear fountains, the onion turns angry: UNDER ATTACK!
    c = sky(t); kitchen(c, t); board(c)
    t_cry = 0.14 * dur; t_att = 0.62 * dur
    ox = 540
    if t < t_cry:
        onion(c, ox, BOARD_TOP, 1.0)
    else:
        onion(c, ox - 20, BOARD_TOP, 0.8, half=True)
        onion(c, ox + 110, BOARD_TOP, 1.0, face="angry" if t > t_att else None)
    if t < t_att:
        arms = chop_arm(t)
        bolto_anim(c, BX, FLOOR, t, arms=arms, talk=True, look=1, mouth="smile" if t < t_cry else "o")
        hx, hy = hand_pos(BX, FLOOR, *arms[1])
        knife(c, hx, hy, 1.3)
    else:
        bolto_anim(c, BX, FLOOR, t, arms="flail", talk=True, look=1, mouth="o")
    if t > t_cry: tear_fountain(c, BX, FLOOR, t, min(1, (t - t_cry) / 0.6))
    if t < t_att: title(c, t - t_cry, "WHY AM I CRYING?", y=200)
    else:
        stamp(c, t - t_att, "UNDER ATTACK!", y=220, col=RED, fg=WHITE, sz=60)
        if t > t_att + 0.3:
            for k in range(3):
                c.text("!", ox + 40 + k * 44, BOARD_TOP - 160 - 10 * math.sin(t * 9 + k), 50, fill=RED, sw=8)
    c.shake(t, t_cry, dur=0.3, amp=12)
    z = 1.0 + 0.3 * ease((t - t_att) / 0.25) if t > t_att else 1.0
    c.shake(t, t_att, dur=0.35, amp=16, zoom=z, fx=470, fy=1020)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

CELL_COLS, CELL_ROWS = 4, 3
PX0, PY0, PX1, PY1 = 100, 320, 980, 760

def s2(t, dur):  # inside the onion: cells with two kinds of bags; a giant knife slices; bags burst and swirl together
    c = sky(t)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(206, 160, 104), w=6)     # Bolto stands on a giant cutting board
    for k in range(6): c.line([(-10, FLOOR + 60 + k * 100), (W + 10, FLOOR + 60 + k * 100)], fill=(186, 140, 88), w=4)
    t_cut = 0.55 * dur
    # zoom panel ("inside the onion")
    q = back(t / 0.35)
    cx, cy = (PX0 + PX1) / 2, (PY0 + PY1) / 2
    c.rect(cx - (cx - PX0) * q, cy - (cy - PY0) * q, cx + (cx - PX0) * q, cy + (cy - PY0) * q, fill=(250, 240, 200), w=8, r=20)
    if q > 0.9:
        cw = (PX1 - PX0 - 40) / CELL_COLS; ch = (PY1 - PY0 - 40) / CELL_ROWS
        rnd = random.Random(4)
        for i in range(CELL_COLS):
            for j in range(CELL_ROWS):
                x0 = PX0 + 20 + i * cw; y0 = PY0 + 20 + j * ch
                c.rect(x0 + 6, y0 + 6, x0 + cw - 6, y0 + ch - 6, fill=(255, 250, 226), ol=(210, 190, 140), w=6, r=16)
                ax, ay = x0 + cw * 0.32, y0 + ch * 0.5; bx_, by_ = x0 + cw * 0.68, y0 + ch * 0.5
                u = t - t_cut - (i + j) * 0.04
                if u < 0:
                    wob = 3 * math.sin(t * 5 + i + j)
                    c.ell(ax, ay + wob, 30, 30, fill=YEL, w=5)
                    c.ell(bx_, by_ - wob, 30, 30, fill=(170, 110, 230), w=5)
                else:  # burst: dots fly out and swirl around the cell centre
                    mx, my = x0 + cw / 2, y0 + ch / 2
                    for k in range(10):
                        a = k / 10 * 2 * math.pi + u * 5
                        r = min(1, u / 0.3) * 46
                        col = YEL if k % 2 else (170, 110, 230)
                        dx_, dy_ = mx + r * math.cos(a), my + r * 0.7 * math.sin(a)
                        c.rect(dx_ - 8, dy_ - 8, dx_ + 8, dy_ + 8, fill=col, w=0)
                    if u < 0.25: c.ell(mx, my, 50 * u / 0.25 + 10, 40 * u / 0.25 + 8, fill=None, ol=WHITE, w=6)
        if t < t_cut: title(c, t - 0.3, "TINY BAGS", y=200, col=(170, 110, 230), fg=WHITE)
        else: stamp(c, t - t_cut - 0.2, "MIX!", y=200, col=GRN, fg=WHITE, sz=70)
    # giant onion on the board and the giant knife coming down
    ox = 760
    if t < t_cut + 0.1: onion(c, ox, FLOOR, 2.2)
    else:
        sep = min(1, (t - t_cut - 0.1) / 0.25) * 50
        onion(c, ox - 70 - sep, FLOOR, 1.6, half=True); onion(c, ox + 70 + sep, FLOOR, 1.6, half=True)
    ky = lerp(940, 1180, ease((t - t_cut + 0.25) / 0.25)) if t > t_cut - 0.25 else 940 - 20 * math.sin(t * 3)
    if t < t_cut + 0.9: knife(c, ox, ky - 120, 2.4)
    if t > t_cut and t < t_cut + 0.5: c.text("SNIP!", ox + 170, 940, 50, fill=YEL, sw=10)
    arms = "point" if t < t_cut - 0.3 else ("cover" if t < t_cut + 0.6 else "pump")
    bolto_anim(c, 230, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t > t_cut - 0.3 else "smile")
    c.shake(t, t_cut, dur=0.35, amp=18, zoom=1.15 if t_cut <= t < t_cut + 0.35 else 1.0, fx=540, fy=700)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # the sneaky gas floats up from the cut onion and sneaks into Bolto's eyes -> tears flood
    c = sky(t); kitchen(c, t); board(c)
    onion(c, 560, BOARD_TOP, 0.9, half=True); onion(c, 680, BOARD_TOP, 0.9, half=True)
    t_hit = 0.5 * dur
    # path: rises from the onion, loops up, then dives into Bolto's face
    if t < t_hit:
        a = ease(t / t_hit)
        gx = lerp(620, BX + 10, a) + 60 * math.sin(a * math.pi)
        gy = lerp(1060, FLOOR - 200, a) - 330 * math.sin(a * math.pi)
        gas_cloud(c, gx, gy, t, 0.5 + 0.6 * min(1, t / 0.6))
        if t > 0.4: c.text("SNEAKY GAS", gx, gy - 120, 34, fill=GAS, sw=8)
        bolto_anim(c, BX, FLOOR, t, arms="talk", talk=True, look=1, mouth="smile")
    else:
        u = t - t_hit
        gas_cloud(c, BX + 10, FLOOR - 200, t, 0.9, eyes=False, fade=max(0, 1 - u / 0.6))
        bolto_anim(c, BX, FLOOR, t, arms="cover" if u < 1.2 else "shrug", talk=True, look=1, mouth="o")
        tear_fountain(c, BX, FLOOR, t, min(1, u / 0.3), n=14)
        if u > 0.6: stamp(c, u - 0.6, "WASH IT OUT!", y=230, col=BLUE, fg=WHITE, sz=58)
    z = 1.0 + 0.45 * ease((t - t_hit) / 0.25) * (1 - ease((t - t_hit - 1.0) / 0.4)) if t > t_hit else 1.0
    c.shake(t, t_hit, dur=0.35, amp=16, zoom=z, fx=BX + 80, fy=FLOOR - 220)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def rabbit(c, x, base, t, flip=False, hopping=False, cry=False, s=1.0):
    """Side-view pixel rabbit with its feet on `base`, facing right (flip=True faces left)."""
    d = -1 if flip else 1; k = s
    hy = abs(math.sin(t * 10)) * 40 * k if hopping else 0
    b = base - hy
    def X(v): return x + d * v * k
    col = (236, 232, 226); shade = (206, 198, 190)
    c.ell(X(-50), b - 26 * k, 14 * k, 12 * k, fill=WHITE, w=4)                        # tail
    c.ell(X(-10), b - 50 * k, 56 * k, 46 * k, fill=col, w=6)                          # body
    c.rect(min(X(-40), X(-10)), b - 16 * k, max(X(-40), X(-10)), b, fill=shade, w=5, r=6)   # back foot
    c.rect(min(X(24), X(44)), b - 14 * k, max(X(24), X(44)), b, fill=shade, w=5, r=6)       # front foot
    for e in (14, 30):                                                                 # ears
        c.rect(min(X(e), X(e + 16)), b - 170 * k, max(X(e), X(e + 16)), b - 100 * k, fill=col, w=5, r=8)
        c.rect(min(X(e + 4), X(e + 12)), b - 160 * k, max(X(e + 4), X(e + 12)), b - 110 * k, fill=(250, 170, 180), w=0)
    c.ell(X(42), b - 92 * k, 36 * k, 32 * k, fill=col, w=6)                            # head
    c.rect(X(52) - 6, b - 104 * k, X(52) + 6, b - 90 * k, fill=INK, w=0)               # eye
    c.rect(X(76) - 6, b - 90 * k, X(76) + 4, b - 82 * k, fill=(250, 140, 160), w=0)    # nose
    if cry:
        for j in range(4):
            u = (t * 2 + j / 4) % 1
            c.rect(X(52 + 30 * u * (1 if j % 2 else -1)) - 6, b - 96 * k + 120 * u - 6, X(52 + 30 * u * (1 if j % 2 else -1)) + 6, b - 96 * k + 120 * u + 6, fill=TEAR, w=0)

def s4(t, dur):  # the onion's alarm: a rabbit hops in, bites the onion, gas puff, rabbit cries and runs away
    c = sky(t)
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=(96, 160, 80), w=6)
    for k in range(14): c.rect(k * 80 + 10, FLOOR - 14, k * 80 + 22, FLOOR, fill=(70, 130, 60), w=0)
    c.rect(-10, FLOOR + 40, W + 10, px.H + 10, fill=(120, 84, 60), w=0)                 # soil under the grass
    ox = 620
    for lx, h in ((-20, 220), (0, 260), (20, 200)):                                      # onion leaves
        sw = 8 * math.sin(t * 2 + lx)
        c.line([(ox + lx, FLOOR - 60), (ox + lx * 2 + sw, FLOOR - 60 - h)], fill=(70, 170, 70), w=16)
    t_bite = 0.38 * dur; t_run = t_bite + 0.7
    onion(c, ox, FLOOR + 30, 1.1, face="angry" if t > t_bite else "happy")
    if t < t_bite:
        a = ease(t / t_bite); rx = lerp(1180, ox + 130, a)
        rabbit(c, rx, FLOOR, t, flip=True, hopping=a < 1)
    elif t < t_run:
        rabbit(c, ox + 120 + 6 * math.sin(t * 40), FLOOR, t, flip=True, cry=t > t_bite + 0.3)
        gas_cloud(c, ox + 70, FLOOR - 160 - 120 * (t - t_bite), t, 0.6 + (t - t_bite) * 0.6, eyes=True)
        if t < t_bite + 0.4: c.text("CHOMP!", ox + 160, FLOOR - 300, 46, fill=YEL, sw=10)
    else:
        u = t - t_run
        rabbit(c, ox + 120 + 900 * u, FLOOR, t, flip=False, hopping=True, cry=True)
        gas_cloud(c, ox + 70, FLOOR - 244 - 60 * u, t, 1.0, eyes=True, fade=max(0, 1 - u / 1.2))
        stamp(c, u - 0.1, "ONION ALARM!", y=380, col=RED, fg=WHITE, sz=58)
    if t > t_run + 1.4: title(c, t - t_run - 1.4, "SMART VEGGIE", y=200, col=GRN, fg=WHITE)
    arms = "talk" if t < t_bite else ("cover" if t < t_run else ("point" if t < t_run + 1.4 else "hips"))
    bolto_anim(c, 220, FLOOR, t, arms=arms, talk=True, look=1, mouth="o" if t_bite < t < t_run else "grin")
    c.shake(t, t_bite, dur=0.3, amp=14, zoom=1.0 + 0.2 * ease((t - t_bite) / 0.2) if t_bite < t < t_run else 1.0, fx=ox, fy=FLOOR - 200)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def trophy(c, x, y, s=1.0):
    k = s
    c.rect(x - 40 * k, y + 50 * k, x + 40 * k, y + 70 * k, fill=(120, 78, 48), w=5)
    c.rect(x - 10 * k, y + 20 * k, x + 10 * k, y + 50 * k, fill=YEL, w=5)
    c.arc(x - 46 * k, y - 20 * k, 20 * k, 24 * k, 90, 270, fill=INK, w=12 * k)
    c.arc(x + 46 * k, y - 20 * k, 20 * k, 24 * k, 270, 450, fill=INK, w=12 * k)
    c.rect(x - 46 * k, y - 60 * k, x + 46 * k, y + 22 * k, fill=YEL, w=6, r=18 * k)
    c.rect(x - 30 * k, y - 50 * k, x - 18 * k, y + 6 * k, fill=(255, 240, 160), w=0)

def confetti(c, t, t0, n=46, seed=5):
    u = t - t0
    if u <= 0: return
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(40, 1040) + 40 * math.sin(u * 4 + k)
        y = 300 - rnd.uniform(0, 400) + u * rnd.uniform(380, 640)
        if y > FLOOR - 10: continue
        col = (YEL, RED, GRN, BLUE, (255, 120, 200))[k % 5]
        c.rect(x - 9, y - 6, x + 9, y + 6, fill=col, w=0)

def s5(t, dur):  # stage: scientist + crying onion, then the IG NOBEL PRIZE 2013 trophy, confetti, Bolto cheers
    c = C(px.SKY); stars(c, t)
    c.rect(-10, -10, W + 10, FLOOR, fill=(70, 30, 60), w=0)
    for k in range(9): c.rect(k * 130, -10, k * 130 + 60, FLOOR, fill=(100, 36, 70), w=0)        # curtain folds
    c.rect(-10, -10, W + 10, 120, fill=(150, 40, 60), w=6)
    for k in range(10): c.ell(k * 120 + 40, 120, 60, 40, fill=(150, 40, 60), w=6)
    c.poly([(560, 120), (780, 120), (980, FLOOR), (360, FLOOR)], fill=(118, 64, 96), ol=None, w=0)   # spotlight
    c.rect(-10, FLOOR, W + 10, px.H + 10, fill=WOOD, w=6)
    for r in range(5): c.line([(-10, FLOOR + 50 + r * 110), (W + 10, FLOOR + 50 + r * 110)], fill=WOOD2, w=6)
    t_rev = 0.5 * dur
    sx = 680
    a = ease(min(1, t / 1.0)); px_ = lerp(1160, sx, a)
    person(c, px_, FLOOR, t, shirt=(250, 250, 250), pants=(60, 66, 90), hair=(30, 30, 36), glasses=True, tie=(70, 90, 160),
           arms=("down" if t < t_rev else "up"), walk=(1160 - px_) / 130 if a < 1 else None, flip=True,
           talk=1.0 > t or t > t_rev, mouth="smile")
    onion(c, 900, FLOOR, 0.9, face="cry", t=t)
    if t < t_rev:
        if t > 1.0:
            q = back((t - 1.0) / 0.3)                            # "FOUND IT!" bubble from the scientist
            bw = c.tw("FOUND IT!", 36) / 2 + 40
            c.rect(sx - bw * q, 760 - 50 * q, sx + bw * q, 760 + 50 * q, fill=WHITE, w=6, r=20)
            c.poly([(sx - 10, 806), (sx + 20, 806), (sx - 10, 850)], fill=WHITE, w=0)
            if q > 0.8: c.text("FOUND IT!", sx, 762, 36, fill=INK, sw=0)
        title(c, t, "JAPAN", y=200, col=WHITE, fg=INK)
    else:
        u = t - t_rev
        hand_y = FLOOR - 205 - 100
        trophy(c, sx, hand_y - 60 - 10 * math.sin(t * 6), 1.3)
        stamp(c, u, "IG NOBEL PRIZE", y=230, col=YEL, fg=INK, sz=56)
        if u > 0.4:
            q = back((u - 0.4) / 0.3)
            c.rect(540 - 150 * q, 400 - 54 * q, 540 + 150 * q, 400 + 54 * q, fill=RED, w=6, r=24)
            if q > 0.8: c.text("2013", 540, 402, 50, fill=WHITE, sw=0)
        confetti(c, t, t_rev)
    hp, sq, st = hop(t, t_rev + 0.1, air=0.42, h=140)
    arms = "talk" if t < t_rev else ("up" if st == "air" else "pump")
    bolto_anim(c, 260, FLOOR - hp, t, squash=sq, arms=arms, jump=1.0 if st == "air" else 0.0, talk=True, look=1,
               mouth="grin" if t > t_rev else "smile")
    z = 1.0 + 0.2 * ease((t - t_rev) / 0.3) * (1 - ease((t - t_rev - 1.0) / 0.4)) if t > t_rev else 1.0
    c.shake(t, t_rev, dur=0.3, amp=14, zoom=z, fx=540, fy=650)
    c.shake(t, t_rev + 0.1 + 0.14 + 0.42, dur=0.2, amp=10) if t > t_rev + 0.66 else None
    caption(c, CAP[4], dur, t, y=1480); return c.out()

FR_X, FR_W, FR_H = 900, 200, 420

def fridge(c, t, open_):
    x0, x1 = FR_X - FR_W / 2, FR_X + FR_W / 2; y0 = FLOOR - FR_H
    c.rect(x0, y0, x1, FLOOR, fill=(240, 244, 248), w=7, r=10)
    c.rect(x0 + 14, y0 + 14, x1 - 14, FLOOR - 24, fill=(200, 232, 250), w=5)          # cold inside
    for k in range(3): c.line([(x0 + 14, y0 + 110 + k * 100), (x1 - 14, y0 + 110 + k * 100)], fill=(150, 190, 220), w=6)
    if open_ > 0.05:
        door(c, FR_X, FLOOR - 10, w=FR_W - 20, h=FR_H - 20, open_=open_, hinge="right", col=(240, 244, 248), knob=(150, 160, 175))
    else:  # closed fridge: freezer + main door, two handle bars, feet
        c.rect(x0, y0, x1, FLOOR - 10, fill=(240, 244, 248), w=7, r=10)
        c.line([(x0, y0 + 140), (x1, y0 + 140)], fill=INK, w=6)
        c.rect(x0 + 20, y0 + 40, x0 + 34, y0 + 110, fill=(150, 160, 175), w=4)
        c.rect(x0 + 20, y0 + 170, x0 + 34, y0 + 270, fill=(150, 160, 175), w=4)
        c.rect(x0 + 120, y0 + 30, x1 - 20, y0 + 60, fill=(200, 232, 250), w=4, r=6)
    for fx in (x0 + 20, x1 - 40): c.rect(fx, FLOOR - 12, fx + 20, FLOOR, fill=INK, w=0)

def snowflake(c, x, y, r=16):
    c.line([(x - r, y), (x + r, y)], fill=WHITE, w=5); c.line([(x, y - r), (x, y + r)], fill=WHITE, w=5)
    c.line([(x - r * 0.7, y - r * 0.7), (x + r * 0.7, y + r * 0.7)], fill=WHITE, w=4)
    c.line([(x - r * 0.7, y + r * 0.7), (x + r * 0.7, y - r * 0.7)], fill=WHITE, w=4)

def s6(t, dur):  # walks the onion to the fridge, CHILL IT; then he puts on ski goggles: FASHION!
    c = sky(t); kitchen(c, t)
    t_walk, t_in, t_gog = 1.2, 1.9, 0.62 * dur
    op = ease((t - t_walk + 0.2) / 0.3) if t < t_in + 0.4 else max(0, 1 - (t - t_in - 0.4) / 0.2)
    fridge(c, t, op if t > t_walk - 0.2 else 0)
    if t < t_walk:
        a = ease(t / t_walk); x = lerp(BX, 700, a)
        bolto_anim(c, x, FLOOR, t, walk=(x - BX) / 140, arms="point", talk=True, look=1, mouth="grin")
        hx, hy = hand_pos(x, FLOOR, 88, 4); onion(c, hx + 20, hy + 40, 0.6)
    elif t < t_gog:
        x = 700
        bolto_anim(c, x, FLOOR, t, arms="point" if t < t_in else "hips", talk=True, look=1, mouth="grin")
        if t < t_in:
            u = (t - t_walk) / (t_in - t_walk)
            hx, hy = hand_pos(x, FLOOR, 88, 4)
            onion(c, lerp(hx + 20, FR_X, u), lerp(hy + 40, FLOOR - FR_H + 210, u), 0.6)
        if t > t_in + 0.4:
            for k in range(5):
                u = (t * 0.8 + k / 5) % 1
                snowflake(c, FR_X - 90 + k * 45, FLOOR - FR_H - 20 - u * 220, 14)
        title(c, t - t_walk, "CHILL IT", y=200, col=BLUE, fg=WHITE)
    else:
        u = t - t_gog; x = 540
        hp, sq, st = hop(u, 0.0, air=0.4, h=120)
        bolto_anim(c, x, FLOOR - hp, t, squash=sq, arms="up" if st in ("crouch", "air") else "hips",
                   jump=1.0 if st == "air" else 0.0, talk=True, look=0, mouth="grin")
        goggles(c, x, FLOOR - hp)
        stamp(c, u - 0.7, "FASHION!", y=220, col=(255, 120, 200), fg=WHITE, sz=64)
        for k in range(6):
            a = k / 6 * 2 * math.pi + t * 3
            c.rect(x + 200 * math.cos(a) - 7, FLOOR - 200 + 140 * math.sin(a) - 7, x + 200 * math.cos(a) + 7, FLOOR - 200 + 140 * math.sin(a) + 7, fill=YEL, w=0)
    z = 1.0 + 0.4 * ease((t - t_gog - 0.6) / 0.25) if t > t_gog + 0.6 else 1.0
    c.shake(t, t_gog + 0.54, dur=0.3, amp=12, zoom=z, fx=540, fy=FLOOR - 220)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # worst kitchen job? onion bounces on the board, comment card YES / NO
    c = sky(t); kitchen(c, t); board(c)
    hp_o = abs(math.sin(t * 4)) * 60
    onion(c, 640, BOARD_TOP - hp_o, 1.0, face="angry", ang=10 * math.sin(t * 4))
    arms = "point" if t < 0.35 * dur else ("shrug" if t < 0.7 * dur else "hips")
    bolto_anim(c, BX, FLOOR, t, arms=arms, talk=True, look=1 if t < 0.35 * dur else 0, mouth="grin")
    goggles(c, BX, FLOOR, up=True)
    if t < 0.35 * dur: stamp(c, t - 0.1, "WORST JOB?", y=230, col=RED, fg=WHITE, sz=60)
    else: comment_ask(c, t - 0.35 * dur, "YES", "NO", "DO YOU CRY?", y=560)
    c.shake(t, 0.1, dur=0.25, amp=10)
    caption(c, CAP[6], dur, t, y=1480); return c.out()

def s8(t, dur):  # outro: BOLTO logo, big Bolto hops, two onions orbit him, FOLLOW pill
    c = C(px.BG6); stars(c, t); sun(c, 540, 1800, 260)
    p = back(t / 0.4)
    c.text("BOLTO", 540, 300, 150 * p, fill=WHITE, sw=14)
    ang = t * 2.4
    hp, sq, st = hop(t, 0.5, air=0.45, h=120)
    obs = [(540 + 380 * math.sin(ang + k * math.pi), 860 + 50 * math.sin(ang * 2 + k), math.cos(ang + k * math.pi)) for k in range(2)]
    for x, y, d in obs:
        if d < 0: onion(c, x, y, 0.8, face="happy")
    bolto_anim(c, 540, 1130 - hp, t, scale=2, squash=sq, arms="wave" if st in ("before", "crouch") else ("up" if st == "air" else "pump"),
               talk=True, mouth="grin", wink=0.4 < t < 1.2, jump=1.0 if st == "air" else 0.0)
    for x, y, d in obs:
        if d >= 0: onion(c, x, y, 0.8, face="happy")
    if t > 0.5:
        pp = 1 + 0.05 * math.sin(t * 7)
        c.rect(540 - 420 * pp, 1260 - 70 * pp, 540 + 420 * pp, 1260 + 70 * pp, fill=(230, 50, 60), w=8, r=70)
        c.text("FOLLOW FOR MORE", 540, 1262, 56, sw=0)
    c.shake(t, 0.5 + 0.14 + 0.45, dur=0.2, amp=10)
    caption(c, CAP[7], dur, t, y=1520); return c.out()

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def sfx(put, S, durs, L):
    d = durs; rng = L.rng
    # s1: chop-chop on the board, sob wail + splashes, attack sting
    t_cry = 0.14 * d[0]; t_att = 0.62 * d[0]
    k = 0
    while k * 0.29 < t_att:
        put(L.thump() * 0.5, S[0] + k * 0.29 + 0.14, 0.6); put(L.crack() * 0.25, S[0] + k * 0.29 + 0.14, 0.4); k += 1
    put(L.tone(700, 350, 0.6, 0.4) * 0.4, S[0] + t_cry, 0.8); put(L.tone(650, 300, 0.7, 0.5) * 0.35, S[0] + t_cry + 0.7, 0.7)
    for j in range(int((d[0] - t_cry) / 0.35)): put(L.splash() * 0.3, S[0] + t_cry + 0.2 + j * 0.35, 0.4)
    put(L.seq([196, 185, 147], 0.18, 0.25), S[0] + t_att, 0.8); put(L.boom(), S[0] + t_att, 0.5)
    # s2: panel pop, bubbles wobbling, knife whoosh + SNIP crack, bag pops, mix swirl
    t_cut = 0.55 * d[1]
    put(L.pop(), S[1] + 0.05, 0.8)
    for j in range(int(t_cut / 0.3)): put(L.bubble(), S[1] + 0.4 + j * 0.3, 0.4)
    put(L.whoosh(0.3), S[1] + t_cut - 0.3, 0.9); put(L.crack(), S[1] + t_cut, 1.0); put(L.thump(), S[1] + t_cut, 0.9)
    for j in range(12): put(L.pop(), S[1] + t_cut + j * 0.04, 0.5)
    put(L.rise(0.6), S[1] + t_cut + 0.3, 0.4); put(L.ding(), S[1] + t_cut + 0.2, 0.5)
    # s3: sneaky tiptoe notes, hit, tear flood
    t_hit = 0.5 * d[2]
    put(L.seq([330, 392, 330, 392, 440, 392], t_hit / 7, 0.14), S[2] + 0.1, 0.6)
    put(L.thump(), S[2] + t_hit, 0.9); put(L.tone(800, 300, 0.5, 0.3) * 0.4, S[2] + t_hit, 0.8)
    put(L.gush(1.4) * 0.6, S[2] + t_hit + 0.05, 0.7)
    for j in range(4): put(L.splash() * 0.4, S[2] + t_hit + 0.3 + j * 0.3, 0.5)
    put(L.pop(), S[2] + t_hit + 0.6, 0.8)
    # s4: rabbit hops, chomp, alarm beeps, rabbit runs, stamp
    t_bite = 0.38 * d[3]; t_run = t_bite + 0.7
    for j in range(int(t_bite / 0.31)): put(L.jump() * 0.5, S[3] + j * 0.31, 0.4)
    put(L.crack(), S[3] + t_bite, 0.9); put(L.thump(), S[3] + t_bite + 0.02, 0.7)
    for j in range(4): put(L.sq(1200 if j % 2 else 900, 0.12, 0.22), S[3] + t_bite + 0.15 + j * 0.15, 0.6)
    put(L.squeak(), S[3] + t_bite + 0.35, 0.8)
    for j in range(5): put(L.jump() * 0.5, S[3] + t_run + j * 0.15, 0.5)
    put(L.whoosh(0.4), S[3] + t_run, 0.7); put(L.pop(), S[3] + t_run + 0.1, 0.8)
    put(L.chime(), S[3] + t_run + 1.4, 0.5)
    # s5: footsteps of the scientist, discovery ding, drumroll, fanfare + confetti pops
    for j in range(4): put(L.thump() * 0.3, S[4] + 0.05 + j * 0.25, 0.5)
    put(L.ding(1760), S[4] + 1.0, 0.6)
    t_rev = 0.5 * d[4]
    for j in range(int((t_rev - 1.4) / 0.05)): put(L.thump() * 0.25, S[4] + 1.4 + j * 0.05, 0.3)
    put(L.seq([523, 659, 784, 1047, 784, 1047], 0.09, 0.2), S[4] + t_rev, 0.8); put(L.boom(), S[4] + t_rev, 0.5)
    for j in range(8): put(L.pop(), S[4] + t_rev + 0.1 + j * 0.13, 0.5)
    put(L.jump(), S[4] + t_rev + 0.24, 0.6); put(L.thump(), S[4] + t_rev + 0.66, 0.7)
    # s6: footsteps, fridge door, cold chime, goggle snap + power-up
    for j in range(4): put(L.thump() * 0.35, S[5] + 0.1 + j * 0.28, 0.5)
    put(L.squeak(), S[5] + 1.0, 0.7); put(L.whoosh(0.3), S[5] + 1.3, 0.5); put(L.chime(), S[5] + 2.1, 0.7)
    put(L.thump(), S[5] + 2.3, 0.6)
    t_gog = 0.62 * d[5]
    put(L.jump(), S[5] + t_gog + 0.1, 0.6); put(L.thump(), S[5] + t_gog + 0.54, 0.8); put(L.zip_(0.2), S[5] + t_gog + 0.5, 0.7)
    put(L.powerup(), S[5] + t_gog + 0.7, 0.7)
    # s7: stamp slam, onion bounces, card pop
    put(L.thump(), S[6] + 0.1, 0.9); put(L.crack(), S[6] + 0.12, 0.5)
    for j in range(int(d[6] / (math.pi / 4))): put(L.thump() * 0.3, S[6] + j * math.pi / 4, 0.4)
    put(L.pop(), S[6] + 0.35 * d[6], 0.9); put(L.chime(), S[6] + 0.35 * d[6] + 0.1, 0.5)
    # s8: outro landing
    put(L.jump(), S[7] + 0.55, 0.6); put(L.thump(), S[7] + 1.09, 0.6)
