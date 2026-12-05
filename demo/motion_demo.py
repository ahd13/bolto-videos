"""Motion test (not an episode): new animated Bolto rig, animated people, camera zoom and shake."""
import math, random
import px
from px import C, W, INK, ease, back, caption
from scenes_lib import sky, title
from rig import bolto_anim
from people import person

OUT = "demo_motion"
VOICE = ["Meet the new Bolto. He can finally walk, wave, and talk!",
         "He talks with his hands... and jumps when he's excited!",
         "And when things go wrong? He totally freaks out!",
         "Everyone moves now. Even the people in the story!"]
CAP = VOICE
KEY = {"walk,", "wave,", "talk!", "hands...", "jumps", "excited!", "wrong?", "freaks", "out!", "everyone", "moves", "story!"}
STILLS = [1.0, 2.5, 1.5, 2.0]
FLOOR = 1250; YEL = (255, 214, 64)

def scene_base(t):
    c = sky(t); px.ground(c, FLOOR); return c

def s1(t, dur):  # walks in (stride by distance), stops, waves while talking
    c = scene_base(t)
    stop = 1.6
    x = -120 + 420 * min(t, stop)
    walk = (x + 120) / 140 if t < stop else None
    arms = "down" if t < stop else ("wave" if t < stop + 1.4 else "talk")
    bolto_anim(c, x, FLOOR, t, walk=walk, arms=arms, talk=True, look=1 if t < stop else 0)
    if t > stop: title(c, t - stop, "HI!", y=300)
    caption(c, CAP[0], dur, t); return c.out()

def s2(t, dur):  # talking gestures, then anticipation -> jump -> land squash + shake
    c = scene_base(t)
    j0 = 1.6; air = 0.55
    u = t - j0; feet = FLOOR; sq = None; kw = dict(arms="talk", talk=True)
    if 0 <= u < 0.14: sq = (1.12, 0.86); kw = dict(arms="down", talk=True, mouth="grin")
    elif 0.14 <= u < 0.14 + air:
        a = (u - 0.14) / air; feet = FLOOR - 300 * 4 * a * (1 - a)
        sq = (0.9, 1.1) if a < 0.5 else None; kw = dict(arms="up", jump=1.0, mouth="grin")
    elif 0.14 + air <= u < 0.30 + air: sq = (1.2, 0.8); kw = dict(arms="up", mouth="grin")
    elif u >= 0.30 + air: kw = dict(arms="pump", talk=True, mouth="grin")
    bolto_anim(c, 540, feet, t, squash=sq, **kw)
    if 0.14 + air <= u < 0.6 + air:
        for k in range(6):
            a = k / 6 * math.pi; r = 90 + (u - 0.14 - air) * 500
            c.rect(540 + r * math.cos(a) - 8, FLOOR - 10 - r * 0.3 * math.sin(a) - 8, 540 + r * math.cos(a) + 8, FLOOR - 10 - r * 0.3 * math.sin(a) + 8, fill=(220, 200, 170), w=0)
    c.shake(t, j0 + 0.14 + air, dur=0.25, amp=18)
    caption(c, CAP[1], dur, t); return c.out()

def s3(t, dur):  # a crate falls next to him -> flail, camera punches in on his face + shake
    c = scene_base(t)
    hit = 0.9
    y = min(FLOOR, -200 + 2600 * t * t) if t < hit else FLOOR
    c.rect(760, y - 180, 940, y, fill=(170, 120, 80), w=8); c.line([(760, y - 180), (940, y)], fill=(120, 80, 50), w=8)
    if t < hit: bolto_anim(c, 480, FLOOR, t, arms="talk", talk=True, look=1)
    else:
        bolto_anim(c, 480 + 6 * math.sin(t * 40), FLOOR, t, arms="flail", talk=True, mouth="o")
        c.text("AAAH!", 480, 820, 64, fill=YEL, sw=9)
    z = 1.0 + 0.5 * ease((t - hit - 0.1) / 0.25) if t > hit else 1.0
    c.shake(t, hit, dur=0.35, amp=24, zoom=z, fx=480, fy=1050)
    caption(c, CAP[2], dur, t); return c.out()

def s4(t, dur):  # two people walk across, one points and talks; Bolto turns to watch and waves
    c = scene_base(t)
    x1 = 1200 - 260 * t; x2 = -150 + 225 * min(t, 2.0)
    person(c, x1, FLOOR, t, shirt=(90, 140, 210), walk=(1200 - x1) / 160, flip=True, style="cap", hair=(200, 60, 60))
    if t < 2.0: person(c, x2, FLOOR, t, shirt=(240, 240, 235), tie=(70, 80, 110), walk=(x2 + 150) / 160, glasses=True)
    else: person(c, x2, FLOOR, t, shirt=(240, 240, 235), tie=(70, 80, 110), arms="point", talk=True, glasses=True)
    bolto_anim(c, 720, FLOOR, t, arms="wave" if t > 1.0 else "talk", talk=True, look=1 if t < 1.5 else -1)
    caption(c, CAP[3], dur, t); return c.out()

SCENES = [s1, s2, s3, s4]
def sfx(put, S, durs, L):
    for k in range(5): put(L.thump() * 0.3, S[0] + 0.15 + k * 0.33, 0.5)
    put(L.seq([659, 784], 0.08, 0.2), S[0] + 1.7, 0.7)
    put(L.jump(), S[1] + 1.74, 0.9); put(L.thump(), S[1] + 2.25, 1.0); put(L.coin(), S[1] + 2.4, 0.6)
    put(L.whoosh(0.4), S[2] + 0.4, 0.7); put(L.thump(), S[2] + 0.9, 1.0); put(L.crack(), S[2] + 0.92, 0.7)
    put(L.tone(900, 400, 0.4, 0.3) * 0.4, S[2] + 1.0, 0.7)
    for k in range(6): put(L.thump() * 0.25, S[3] + k * 0.3, 0.4)
