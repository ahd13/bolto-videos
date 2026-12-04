"""Episode 04: EVERY TYPE OF - Every type of student in an exam
(speedrunner -> panicker -> ceiling starer -> highlighter -> PLOT TWIST tier list -> quizzing wins -> flashcards + outro)
Facts: Dunlosky et al. 2013 (Psychological Science in the Public Interest) rated 10 popular study techniques;
highlighting/underlining and rereading were rated LOW utility, practice testing (quizzing yourself, flashcards) and
distributed practice HIGH utility (APS press release "Which Study Strategies Make the Grade?").
Roediger & Karpicke 2006 (Psychological Science): on delayed tests (2 days, 1 week) prior testing produced substantially
greater retention than restudying, even though restudiers felt more confident (PubMed 16507066).
"""
import math
from PIL import Image
from px import C, W, S, INK, ground, sun, stars, ease, back, lerp, caption
from scenes_lib import bolto, title, sky, big_x, check
import sprite as SP

OUT = "bolto_04_exam_types"
VOICE = [
 "Every type of student in an exam. The Speedrunner: done in five minutes... on the wrong page.",
 "The Panicker. Reads question one... and forgets his own name.",
 "The Ceiling Starer. Looking for the answers up there. Yeah... no.",
 "And the Highlighter. Paints the whole book yellow. Feels like a genius.",
 "Plot twist! Scientists ranked ten study tricks. Highlighting? Rated low. Rereading? Also low.",
 "The winner? Quizzing yourself. A week later, quizzers remember way more than rereaders.",
 "So drop the highlighter, grab some flashcards. Which type are you? Follow for more.",
]
CAP = [
 "Every type of student in an exam. The Speedrunner: done in 5 minutes... on the wrong page.",
 "The Panicker. Reads question 1... and forgets his own name.",
 "The Ceiling Starer. Looking for the answers up there. Yeah... no.",
 "And the Highlighter. Paints the whole book yellow. Feels like a genius.",
 "Plot twist! Scientists ranked 10 study tricks. Highlighting? Rated low. Rereading? Also low.",
 "The winner? Quizzing yourself. A week later, quizzers remember way more than rereaders.",
 "So drop the highlighter, grab some flashcards. Which type are you? Follow for more.",
]
KEY = {"exam.", "speedrunner:", "5", "minutes...", "wrong", "page.", "panicker.", "forgets", "name.", "ceiling",
       "starer.", "yeah...", "no.", "highlighter.", "yellow.", "genius.", "plot", "twist!", "10", "highlighting?",
       "low.", "rereading?", "winner?", "quizzing", "yourself.", "week", "more", "flashcards.", "type", "more."}
STILLS = [4.0, 3.5, 3.6, 3.6, 5.5, 4.8, 2.3]

YEL = (255, 214, 64); RED = (230, 60, 60); GRN = (70, 200, 90)
WOOD = (176, 120, 72); WOODD = (120, 78, 48); PAPER = (250, 248, 238); CHAIR = (90, 110, 150); CHAIRD = (60, 76, 110)
PANTS = (46, 46, 58); SHOE = (242, 242, 246); BLUE = (110, 170, 240)
FLOOR = 1250

_cache = {}
def upper(scale=1, flip=False, **kw):
    """Bolto from the head down to the hips (sprite rows 0-35), for sitting poses."""
    key = (scale, flip, tuple(sorted(kw.items())))
    if key not in _cache:
        im = SP.render(SP.frame(**kw), scale)
        im = im.crop((0, 0, im.width, 36 * scale))
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        _cache[key] = im
    return _cache[key]

def seated(c, cx, t=0, shake=0, desk=True, paper=True, **kw):
    """Bolto sitting on a chair behind a school desk (front view). Seat at y=1150, shoes on the floor."""
    seat = 1150; x = cx + shake
    # chair back + seat (behind him)
    c.rect(x - 110, seat - 150, x + 110, seat - 20, fill=CHAIR, w=6, r=10)
    c.rect(x - 120, seat - 10, x + 120, seat + 10, fill=CHAIRD, w=6)
    # shins + shoes under the desk
    for dx in (-48, 48):
        c.rect(x + dx - 26, seat + 10, x + dx + 26, FLOOR - 26, fill=PANTS, w=5)
        c.rect(x + dx - 40 + (dx > 0) * 14, FLOOR - 30, x + dx + 26 + (dx > 0) * 14, FLOOR, fill=SHOE, w=5, r=6)
    # chair legs
    c.line([(x - 110, seat + 10), (x - 115, FLOOR)], fill=CHAIRD, w=10); c.line([(x + 110, seat + 10), (x + 115, FLOOR)], fill=CHAIRD, w=10)
    im = upper(1, **kw)
    c.im.paste(im, (round((x - 96) * S), round((seat - 216) * S)), im)
    if desk: school_desk(c, cx, paper=paper)

def school_desk(c, cx, paper=True):
    top = 1100
    c.rect(cx - 230, top, cx + 230, top + 26, fill=WOOD, w=6)
    c.rect(cx - 210, top + 26, cx + 210, top + 80, fill=WOODD, w=6)
    for dx in (-200, 200): c.rect(cx + dx - 10, top + 80, cx + dx + 10, FLOOR, fill=(120, 120, 135), w=5)
    if paper:
        c.poly([(cx - 120, top + 4), (cx + 60, top + 4), (cx + 80, top - 14), (cx - 100, top - 14)], fill=PAPER, w=4)

def pencil(c, x, y, ang=-0.6, L=110):
    dx, dy = math.cos(ang) * L, math.sin(ang) * L
    c.line([(x, y), (x + dx, y + dy)], fill=(250, 200, 60), w=16)
    c.line([(x, y), (x + dx * 0.12, y + dy * 0.12)], fill=(60, 50, 40), w=10)
    c.line([(x + dx * 0.9, y + dy * 0.9), (x + dx, y + dy)], fill=(240, 130, 150), w=16)

def clock(c, x, y, ang, r=80):
    c.ell(x, y, r, r, fill=(255, 255, 255), w=8)
    for k in range(12):
        a = k / 12 * 2 * math.pi; c.rect(x + 0.8 * r * math.sin(a) - 4, y - 0.8 * r * math.cos(a) - 4, x + 0.8 * r * math.sin(a) + 4, y - 0.8 * r * math.cos(a) + 4, fill=INK, w=0)
    c.line([(x, y), (x + 0.65 * r * math.sin(ang), y - 0.65 * r * math.cos(ang))], fill=RED, w=8)
    c.line([(x, y), (x + 0.4 * r * math.sin(ang / 12), y - 0.4 * r * math.cos(ang / 12))], w=10)

def sheet(c, x, y, w_=300, h_=380, txt="PAGE 1", col=PAPER):
    c.rect(x - w_ / 2, y - h_ / 2, x + w_ / 2, y + h_ / 2, fill=col, w=6)
    c.text(txt, x, y - h_ / 2 + 44, 30, fill=INK, sw=0)
    for k in range(5): c.line([(x - w_ / 2 + 30, y - h_ / 2 + 100 + k * 50), (x + w_ / 2 - 30, y - h_ / 2 + 100 + k * 50)], fill=(160, 160, 175), w=6)

def header(c, t):
    p = back(t / 0.3)
    if p > 0: c.text("EVERY TYPE OF STUDENT", 540, 120, 44 * p, fill=(255, 255, 255), sw=8)

# ---------------- scenes ----------------
def s1(t, dur):  # speedrunner: scribbles at light speed, jumps up "DONE!", then WRONG PAGE
    c = sky(t, sunx=900, suny=1220)
    ground(c, FLOOR)
    header(c, t)
    title(c, t - 0.5, "THE SPEEDRUNNER", y=270, col=(255, 120, 60), fg=(255, 255, 255))
    clock(c, 910, 470, t * 9)
    c.text("5 MIN", 910, 600, 40, fill=YEL, sw=8)
    if t < 2.3:
        sh = 6 * math.sin(t * 90)
        seated(c, 430, shake=sh, mouth="grin")
        px_ = 400 + 70 * math.sin(t * 40); py = 1080 + 6 * math.cos(t * 55)
        pencil(c, px_, py)
        for k in range(4):  # speed lines
            c.line([(560, 920 + k * 40), (640 + 30 * math.sin(t * 30 + k), 920 + k * 40)], fill=(255, 255, 255), w=8)
        if t > 0.6: c.text("SCRIBBLE", 430, 840, 34, fill=YEL, sw=7)
    else:
        u = t - 2.3
        school_desk(c, 430, paper=False)
        hop = 220 * math.sin(math.pi * min(1, u / 0.5)) if u < 0.5 else 0
        bolto(c, 760, FLOOR - hop, 1, mouth="grin", wink=u > 0.6)
        # holds paper up
        sheet(c, 560, 760 - hop, 220, 280, "PAGE 4" if u < 1.1 else "PAGE 4", PAPER if u < 1.1 else (255, 225, 225))
        c.text("DONE!", 760, 870 - hop, 60, fill=YEL, sw=9)
        if u > 1.1:
            p = back((u - 1.1) / 0.3)
            c.rect(400 - 300 * p, 460, 400 + 300 * p, 560, fill=RED, w=8, r=20)
            if p > 0.8: c.text("WRONG PAGE", 400, 512, 52, sw=0)
            big_x(c, u - 1.2, x=560, y=760, size=200)
    caption(c, CAP[0], dur, t, y=1480); return c.out()

def s2(t, dur):  # panicker: shaking, sweat flying, "MY NAME IS... ???"
    c = sky(t, clouds=False)
    if int(t * 6) % 2 and t > 1.2: c.rect(-10, -10, W + 10, FLOOR, fill=None, ol=RED, w=30)
    ground(c, FLOOR)
    title(c, t - 0.1, "THE PANICKER", y=230, col=RED, fg=(255, 255, 255))
    shake = (10 * math.sin(t * 70)) if t > 1.0 else 0
    seated(c, 420, shake=shake, mouth="o" if t > 1.0 else "smile", blink=0.3 < t < 0.4)
    # exam sheet held up big on the right
    sheet(c, 820, 810, 440, 300, "Q1: NAME?")
    # sweat drops flying off
    if t > 1.0:
        for k in range(6):
            a = (t * 1.6 + k / 6) % 1
            side = -1 if k % 2 else 1
            x = 420 + side * (90 + 160 * a); y = 900 - 120 * a + 380 * a * a
            c.ell(x, y, 12, 18, fill=BLUE, w=4)
    if t > 1.6:
        p = back((t - 1.6) / 0.3)
        c.rect(380 - 340 * p, 460, 380 + 340 * p, 640, fill=(255, 255, 255), w=7, r=26)
        if p > 0.8:
            c.text("MY NAME IS...", 380, 520, 34, fill=INK, sw=0)
            c.text("???", 380, 590, 44, fill=RED, sw=0)
        c.poly([(400, 640), (440, 640), (420, 720)], fill=(255, 255, 255), w=0)
    if t > 2.6:  # sweat puddle under the chair
        c.ell(420, FLOOR + 4, 60 + 120 * ease((t - 2.6) / 1.5), 16, fill=BLUE, w=4)
    caption(c, CAP[1], dur, t, y=1480); return c.out()

def s3(t, dur):  # ceiling starer: answers A/B/C/D float in the clouds, he reaches... they fly away
    c = sky(t, sunx=200, suny=1220)
    ground(c, FLOOR)
    title(c, t - 0.1, "CEILING STARER", y=230, col=(140, 110, 220), fg=(255, 255, 255))
    for i, L in enumerate("ABCD"):
        x = 260 + i * 190 + 30 * math.sin(t * 1.5 + i) + (1000 * ease((t - 2.6 - i * 0.08) / 0.8) if t > 2.6 else 0)
        y = 480 + 40 * math.sin(t * 2 + i * 1.3)
        c.ell(x, y, 70, 54, fill=(255, 190, 210), w=6)
        c.text(L + "?", x, y, 40, fill=INK, sw=0)
    seated(c, 540, mouth="o" if t < 2.6 else "smile", blink=int(t * 2) % 4 == 3)
    # dotted "look up" lines from his head to the clouds
    for k in range(5):
        a = ((t * 1.2) + k / 5) % 1
        c.rect(540 - 6, 900 - 280 * a - 6, 540 + 6, 900 - 280 * a + 6, fill=(255, 255, 255), w=0)
    if t < 2.4: c.text("HMMM...", 800, 820, 36, fill=(255, 255, 255), sw=7)
    if t > 2.8:
        c.text("YEAH... NO.", 540, 700, 54, fill=YEL, sw=9)
        big_x(c, t - 3.0, x=860, y=880, size=150)
    caption(c, CAP[2], dur, t, y=1480); return c.out()

def s4(t, dur):  # highlighter: giant marker paints the whole book yellow, Bolto proud with sparkles
    c = sky(t, sunx=880, suny=1220)
    ground(c, FLOOR)
    title(c, t - 0.1, "THE HIGHLIGHTER", y=230, col=YEL)
    # big open book on a small table
    c.rect(500, 1100, 1000, 1130, fill=WOOD, w=6)
    c.rect(530, 1130, 560, FLOOR, fill=WOODD, w=5); c.rect(940, 1130, 970, FLOOR, fill=WOODD, w=5)
    bx0, by0 = 520, 560
    c.rect(bx0, by0, bx0 + 230, 1090, fill=PAPER, w=7); c.rect(bx0 + 230, by0, bx0 + 460, 1090, fill=PAPER, w=7)
    n_lines = 9; prog = ease((t - 0.4) / 2.4) * n_lines * 2
    for side in range(2):
        for k in range(n_lines):
            idx = side * n_lines + k
            y = by0 + 50 + k * 54; x0 = bx0 + 20 + side * 230; x1 = x0 + 190
            if prog > idx:
                f = min(1, prog - idx)
                c.rect(x0 - 6, y - 16, x0 - 6 + (x1 - x0 + 12) * f, y + 16, fill=(255, 240, 80), w=0)
            c.line([(x0, y), (x1, y)], fill=(110, 110, 125), w=5)
    # the marker
    if t < 2.9:
        idx = min(n_lines * 2 - 1, int(prog)); f = prog - int(prog)
        side, k = divmod(idx, n_lines)
        mx = bx0 + 20 + side * 230 + 190 * f; my = by0 + 50 + k * 54
    else:
        mx, my = 330, 1110
    c.poly([(mx, my), (mx + 30, my - 40), (mx + 100, my - 150), (mx + 150, my - 110), (mx + 50, my - 10)], fill=(255, 230, 40), w=6)
    c.poly([(mx + 100, my - 150), (mx + 130, my - 200), (mx + 190, my - 160), (mx + 150, my - 110)], fill=INK, w=4)
    bolto(c, 260, FLOOR, 1, mouth="grin" if t > 2.9 else "smile", wink=t > 3.2, look=1 if t < 2.9 else 0)
    if t > 3.0:
        for k in range(6):
            a = k / 6 * 2 * math.pi + t
            r = 150 + 10 * math.sin(t * 8 + k)
            c.text("*", 260 + r * math.cos(a), 900 + r * 0.8 * math.sin(a), 40, fill=YEL, sw=6)
        c.text("GENIUS!", 260, 700, 50, fill=YEL, sw=9)
    caption(c, CAP[3], dur, t, y=1480); return c.out()

def card(c, x, y, txt, col, w_=300):
    c.rect(x - w_ / 2, y - 45, x + w_ / 2, y + 45, fill=col, w=6, r=12)
    c.text(txt, x, y, 30, fill=INK, sw=0)

def tiers(c, t):
    c.rect(60, 420, 1020, 620, fill=(40, 40, 60), w=8, r=14)
    c.rect(60, 680, 1020, 880, fill=(40, 40, 60), w=8, r=14)
    c.rect(60, 420, 220, 620, fill=GRN, w=8, r=14); c.text("HIGH", 140, 520, 38, sw=6)
    c.rect(60, 680, 220, 880, fill=RED, w=8, r=14); c.text("LOW", 140, 780, 38, sw=6)

def s5(t, dur):  # PLOT TWIST: tier list, HIGHLIGHT and REREAD cards slam into LOW, Bolto shocked
    c = sky(t, clouds=False)
    ground(c, FLOOR)
    title(c, t - 0.0, "PLOT TWIST!", y=230, col=RED, fg=(255, 255, 255))
    if t > 0.6:
        tiers(c, t)
        c.text("10 STUDY TRICKS", 540, 370, 36, fill=YEL, sw=8)
    # HIGHLIGHT card flies down into LOW around 2.4s, REREAD around 4.2s
    for txt, t0, x, cw in (("HIGHLIGHT", 2.2, 466, 470), ("REREAD", 4.0, 866, 300)):
        if t > t0 - 0.5:
            f = ease((t - (t0 - 0.5)) / 0.5)
            card(c, x, lerp(-60, 780, f), txt, (255, 240, 80) if txt == "HIGHLIGHT" else (200, 220, 255), cw)
            if t0 < t < t0 + 0.3: c.text("THUD!", x, 940, 44, fill=YEL, sw=8)
    if t < 2.2:
        bolto(c, 540, FLOOR, 1, mouth="smile")
        c.poly([(660, 1060), (690, 1020), (760, 910), (810, 950), (710, 1080)], fill=(255, 230, 40), w=6)  # proud marker
    else:
        bolto(c, 540, FLOOR, 1, mouth="o")
        drop = min(1, (t - 2.2) / 0.5)
        y = lerp(1020, FLOOR - 30, drop * drop)
        c.poly([(650, y), (690, y - 30), (820, y - 40), (830, y), (690, y + 10)], fill=(255, 230, 40), w=6)  # dropped marker
        c.text("WHAT?!", 540, 940, 50, fill=YEL, sw=9)
    caption(c, CAP[4], dur, t, y=1480); return c.out()

def s6(t, dur):  # winner: QUIZ YOURSELF card into HIGH with a crown, then "1 WEEK LATER" memory bars
    c = sky(t, sunx=860, suny=1220)
    ground(c, FLOOR)
    if t < 2.4:
        tiers(c, t)
        card(c, 466, 780, "HIGHLIGHT", (255, 240, 80), 470); card(c, 866, 780, "REREAD", (200, 220, 255), 300)
        f = back((t - 0.3) / 0.5)
        if f > 0:
            card(c, 620, lerp(-80, 520, min(1, f)), "QUIZ YOURSELF", (140, 240, 150), 670)
            if t > 0.9:  # crown
                cx, cy = 620, 450
                c.poly([(cx - 60, cy), (cx - 60, cy - 50), (cx - 30, cy - 25), (cx, cy - 60), (cx + 30, cy - 25), (cx + 60, cy - 50), (cx + 60, cy)], fill=YEL, w=6)
        title(c, t - 0.2, "THE WINNER", y=230, col=GRN, fg=(255, 255, 255))
    else:
        u = t - 2.4
        title(c, u, "1 WEEK LATER", y=230, col=(120, 90, 200), fg=(255, 255, 255))
        base = 1060
        for x, lbl, hgt, col in ((260, "QUIZ", 520, GRN), (640, "REREAD", 300, (170, 170, 190))):
            hh = hgt * ease((u - 0.3) / 1.2)
            c.rect(x - 110, base - hh, x + 110, base, fill=col, w=8, r=8)
            c.text(lbl, x, base + 50, 34, sw=7)
        if u > 1.6:
            c.text("WAY MORE!", 260, base - 580, 44, fill=YEL, sw=8)
        bolto(c, 950, FLOOR, 1, flip=True, mouth="grin", look=-1)
    caption(c, CAP[5], dur, t, y=1480); return c.out()

def s7(t, dur):  # tosses the highlighter, grabs flashcards, then outro
    import px
    if t < 2.6:
        c = sky(t, sunx=880, suny=1220)
        ground(c, FLOOR)
        # highlighter flying away
        a = min(1.2, t / 1.0)
        hx, hy = 400 - 500 * a, 900 - 500 * a + 400 * a * a
        c.poly([(hx, hy), (hx + 30, hy - 40), (hx + 100, hy - 150), (hx + 150, hy - 110), (hx + 50, hy - 10)], fill=(255, 230, 40), w=6)
        if t < 0.7: c.text("BYE!", 300, 700, 44, fill=YEL, sw=8)
        bolto(c, 540, FLOOR, 1, mouth="grin")
        if t > 0.9:  # flashcards fan in his hand
            p = back((t - 0.9) / 0.4)
            for k in range(3):
                ang = (k - 1) * 0.25
                x = 790 + 110 * math.sin(ang) * p; y = 900
                c.rect(x - 100 * p, y - 70 * p, x + 100 * p, y + 70 * p, fill=[(255, 255, 255), (255, 230, 120), (180, 230, 255)][k], w=6, r=8)
            if p > 0.8: c.text("Q?", 790 + 110 * math.sin(0.25), 900, 48, fill=INK, sw=0)
        if t > 1.5:
            p = back((t - 1.5) / 0.35)
            c.rect(540 - 420 * p, 380, 540 + 420 * p, 560, fill=(255, 255, 255), w=8, r=26)
            if p > 0.8:
                c.text("WHICH TYPE", 540, 440, 50, fill=INK, sw=0)
                c.text("ARE YOU?", 540, 505, 50, fill=RED, sw=0)
    else:
        u = t - 2.6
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
    # s1: tick-tock, frantic scribbling, jump, DONE, wrong-page buzzer
    for k in range(5): put(L.sq(1500, 0.03, 0.15), S[0] + 0.2 + k * 0.4, 0.6)
    put(L.lp(rng.standard_normal(int(1.8 * L.SR)), 3) * 0.2, S[0] + 0.4, 0.7)
    for k in range(10): put(L.pop(), S[0] + 0.4 + k * 0.18, 0.25)
    put(L.jump(), S[0] + 2.3, 0.9); put(L.thump(), S[0] + 2.8, 0.9); put(L.ding(), S[0] + 2.9, 0.6)
    put(L.sq(140, 0.5, 0.3, 0.3), S[0] + 3.4, 1.0); put(L.sq(110, 0.5, 0.3, 0.3), S[0] + 3.55, 1.0)
    # s2: heartbeat thumps, alarm, sweat drips, "???" boing
    for k in range(int(durs[1] / 0.5)): put(L.thump(), S[1] + 0.9 + k * 0.5, 0.6)
    k = 0
    while 1.2 + k * 0.35 < durs[1]:
        put(L.sq(880 if k % 2 else 700, 0.15, 0.1), S[1] + 1.2 + k * 0.35, 0.5); k += 1
    for k in range(6): put(L.bubble(), S[1] + 1.1 + k * 0.3, 0.9)
    put(L.tone(700, 300, 0.4, 0.3) * 0.4, S[1] + 1.7, 1); put(L.splash(), S[1] + 2.6, 0.3)
    # s3: dreamy chimes, crickets, answers float away (rising), buzzer
    for k in range(4): put(L.ding(1000 + 150 * k), S[2] + 0.3 + k * 0.45, 0.35)
    put(L.rise(0.8), S[2] + 2.6, 0.6); put(L.whoosh(0.5), S[2] + 2.6, 0.7)
    put(L.seq([392, 330, 262], 0.15, 0.2), S[2] + 2.9, 0.9)
    # s4: marker squeaks for every line, then sparkle + power-up
    for k in range(14): put(L.squeak(), S[3] + 0.4 + k * 0.17, 2.0)
    put(L.powerup(), S[3] + 3.0, 0.8); put(L.chime(), S[3] + 3.2, 0.6)
    # s5: dramatic sting, board pops, two THUDs, marker clatter
    put(L.seq([196, 185, 175, 147], 0.18, 0.22), S[4] + 0.05, 1.0)
    put(L.pop(), S[4] + 0.6, 0.8)
    for t0 in (2.2, 4.0):
        put(L.whoosh(0.4), S[4] + t0 - 0.5, 0.8); put(L.thump(), S[4] + t0, 1.0); put(L.boom(), S[4] + t0, 0.5)
    put(L.crack(), S[4] + 2.7, 0.4); put(L.pop(), S[4] + 2.75, 0.5)
    # s6: winner fanfare, crown coin, bars rising, ding
    put(L.whoosh(0.4), S[5] + 0.3, 0.8); put(L.powerup(), S[5] + 0.8, 0.8); put(L.coin(), S[5] + 0.9, 0.9)
    put(L.rise(1.2), S[5] + 2.7, 0.5); put(L.coin(), S[5] + 4.0, 0.8); put(L.chime(), S[5] + 4.1, 0.6)
    # s7: throw whoosh, card shuffle pops
    put(L.whoosh(0.5), S[6] + 0.05, 1.0); put(L.thump(), S[6] + 1.0, 0.4)
    for k in range(3): put(L.pop(), S[6] + 0.9 + k * 0.12, 0.7)
    put(L.ding(), S[6] + 1.5, 0.6)
