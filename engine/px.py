"""Bolto pixel engine: low-res canvas (180x320, 6px grid) drawn in 1080x1920 logical coords.
All drawing helpers take LOGICAL coordinates (0..1080, 0..1920). The canvas is upscaled with NEAREST.
"""
import json, math, random, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, S = 1080, 1920, 30, 1/6
PX = 6
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "PressStart2P.ttf")
INK = (30, 42, 56)
_fc = {}
def font(sz):
    k = max(8, int(round(sz * S / 8)) * 8)
    if k not in _fc: _fc[k] = ImageFont.truetype(FONT, k)
    return _fc[k]

def P(pts): return [(x * S, y * S) for x, y in pts]
def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def back(t):
    t = clamp(t); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t

def mgrad(stops, h=H, bands=10):
    hh = round(h * S); im = Image.new("RGB", (1, hh))
    for i in range(hh):
        f = int(i / hh * bands) / (bands - 1)
        for j in range(len(stops) - 1):
            p0, c0 = stops[j]; p1, c1 = stops[j + 1]
            if p0 <= f <= p1:
                u = (f - p0) / (p1 - p0); im.putpixel((0, i), tuple(int(lerp(c0[k], c1[k], u)) for k in range(3))); break
    return im.resize((round(W * S), hh))
SUNSET = [(0, (40, 30, 90)), (0.3, (110, 55, 130)), (0.55, (215, 95, 115)), (0.78, (255, 150, 85)), (1, (255, 205, 120))]
def sun(c, x=820, y=1170, r=150):
    c.ell(x, y, r + 40, r + 40, fill=(255, 175, 100), w=0)
    c.ell(x, y, r, r, fill=(255, 215, 120), w=0)
    c.ell(x, y, r * 0.7, r * 0.7, fill=(255, 238, 170), w=0)
STARS = [(random.Random(i).uniform(20, 1060), random.Random(i + 50).uniform(20, 420), random.Random(i + 9).uniform(0, 6)) for i in range(22)]
def stars(c, t):
    for x, y, ph in STARS:
        if math.sin(t * 3 + ph) > -0.3: c.rect(x, y, x + 6, y + 6, fill=(255, 245, 220), w=0)
def vgrad(c1, c2, h=H):
    hh = round(h * S); im = Image.new("RGB", (1, hh)); bands = 7
    for i in range(hh):
        f = int(i / hh * bands) / (bands - 1)
        im.putpixel((0, i), tuple(int(lerp(c1[k], c2[k], f)) for k in range(3)))
    return im.resize((round(W * S), hh))

class C:
    def __init__(self, bg):
        self.im = bg.copy(); self.d = ImageDraw.Draw(self.im); self.d.fontmode = "1"; self.caps = []; self.cam = None
    def camera(self, zoom=1.0, fx=540, fy=960, sx=0, sy=0):
        """Camera for this frame: zoom in on (fx, fy) and/or shake by (sx, sy) logical px. Captions stay fixed."""
        self.cam = (zoom, fx, fy, sx, sy)
    def shake(self, t, t0, dur=0.25, amp=12, zoom=1.0, fx=540, fy=960):
        """Screen shake starting at t0 that decays over dur (amp in logical px, snapped to the pixel grid)."""
        u = t - t0
        if 0 <= u < dur:
            k = (1 - u / dur) * amp
            sx = round(k * math.sin(u * 90) / 6) * 6; sy = round(k * math.cos(u * 77) / 6) * 6
            self.camera(max(zoom, 1.04), fx, fy, sx, sy)
        elif zoom != 1.0: self.camera(zoom, fx, fy)
    def ell(self, cx, cy, rx, ry, fill=None, ol=INK, w=6):
        self.d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=ol if w else None, width=max(1, round(w * S)))
    def poly(self, pts, fill=None, ol=INK, w=6):
        self.d.polygon(P(pts), fill=fill)
        if w and ol: self.d.line(P(pts + [pts[0]]), fill=ol, width=max(1, round(w * S)), joint="curve")
    def rect(self, x0, y0, x1, y1, fill=None, ol=INK, w=6, r=0):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=fill, outline=ol if w else None, width=max(1, round(w * S)))
    def line(self, pts, fill=INK, w=6):
        self.d.line(P(pts), fill=fill, width=max(1, round(w * S)), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.d.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=fill)
    def arc(self, cx, cy, rx, ry, a0, a1, fill=INK, w=6):
        self.d.arc([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], a0, a1, fill=fill, width=max(1, round(w * S)))
    def text(self, s, cx, cy, sz, fill=(255, 255, 255), stroke=INK, sw=8, anchor="mm"):
        if sz < 2: return
        self.d.text((cx * S, cy * S), s, font=font(sz), fill=fill, stroke_width=max(0, round(sw * S)), stroke_fill=stroke, anchor=anchor)
    def tw(self, s, sz): return self.d.textlength(s, font=font(sz)) / S
    def arrow(self, x0, y0, x1, y1, col, w=14):
        ang = math.atan2(y1 - y0, x1 - x0); hl = w * 2.4
        bx, by = x1 - hl * math.cos(ang), y1 - hl * math.sin(ang)
        self.line([(x0, y0), (bx, by)], col, w)
        px, py = -math.sin(ang), math.cos(ang)
        self.poly([(x1, y1), (bx + px * w * 1.5, by + py * w * 1.5), (bx - px * w * 1.5, by - py * w * 1.5)], fill=col, ol=None, w=0)
    def out(self):
        im = self.im.resize((W, H), Image.NEAREST)
        if self.cam:
            z, fx, fy, sx, sy = self.cam
            bw, bh = W / z, H / z
            x0 = min(max(fx - bw / 2, 0), W - bw) + sx; y0 = min(max(fy - bh / 2, 0), H - bh) + sy
            x0 = min(max(x0, 0), W - bw); y0 = min(max(y0, 0), H - bh)
            im = im.resize((W, H), Image.NEAREST, box=(x0, y0, x0 + bw, y0 + bh))
        if self.caps:
            d = ImageDraw.Draw(im); d.fontmode = "1"
            for txt, x, y, sz, col in self.caps:
                d.text((x, y), txt, font=ImageFont.truetype(FONT, sz), fill=col, stroke_width=sz // 8, stroke_fill=INK, anchor="lm")
        return im

# ---------------- captions ----------------
VO_ENV = {}; SCENE_I = 0   # narration loudness per scene (0..1 per video frame), set by make_video
def vo_level(t):
    env = VO_ENV.get(SCENE_I)
    if env is None: return 0.0
    i = int(t * FPS)
    return float(env[i]) if 0 <= i < len(env) else 0.0
KEY = set()  # words (lowercase, as written incl. punctuation) shown in yellow; episodes add to it
def chunks(line, dur):
    words = line.split(); out = []; cur = []
    for w_ in words:
        if cur and len(" ".join(cur + [w_])) > 15:
            out.append(cur); cur = []
        cur.append(w_)
        if len(" ".join(cur)) >= 11 or w_.endswith((".", "?", ",", "!")):
            out.append(cur); cur = []
    if cur: out.append(cur)
    tot = sum(len(" ".join(c)) + 4 for c in out); t = 0.05; res = []
    for c in out:
        d = (len(" ".join(c)) + 4) / tot * (dur - 0.35)
        res.append((t, t + d, c)); t += d
    return res
def caption(c, line, dur, t, y=1480):
    for t0, t1, ws in chunks(line, dur):
        if t0 <= t < t1 or (t >= t1 and ws is chunks(line, dur)[-1][2]):
            pass
    cs = chunks(line, dur)
    cur = None
    for t0, t1, ws in cs:
        if t >= t0: cur = (t0, ws)
    if not cur: return
    t0, ws = cur
    words = [w_.upper() for w_ in ws]
    sz = 64 if t - t0 > 0.08 else 56
    f = ImageFont.truetype(FONT, sz)
    total = sum(f.getlength(w_) for w_ in words) + f.getlength(" ") * (len(words) - 1)
    if total > 960:
        sz = 48 if total * 48 / sz <= 960 else 40; f = ImageFont.truetype(FONT, sz)
        total = sum(f.getlength(w_) for w_ in words) + f.getlength(" ") * (len(words) - 1)
    x = round((540 - total / 2) / 8) * 8; y = round(y / 8) * 8
    for w_, raw in zip(words, ws):
        col = (255, 214, 64) if raw.lower().strip(",") in KEY else (255, 255, 255)
        c.caps.append((w_, x, y, sz, col)); x += f.getlength(w_ + " ")

# ---------------- world pieces ----------------
SKY = mgrad(SUNSET, h=1300).resize((180, 320))
WATERBG = vgrad((100, 105, 175), (18, 20, 60))
def ground(c, y, col=(176, 118, 86)):
    c.rect(-10, y, W + 10, H + 10, fill=col, w=6)
    random.seed(3)
    for i in range(40):
        x = random.uniform(0, W); yy = random.uniform(y + 30, H - 20)
        c.ell(x, yy, random.uniform(6, 14), random.uniform(4, 8), fill=(140, 90, 70), w=0)
def cloud(c, x, y, s=1):
    for dx, dy, r in ((0, 0, 60), (55, -25, 50), (105, 5, 55), (50, 20, 55)):
        c.ell(x + dx * s, y + dy * s, r * s, r * s * 0.85, fill=(250, 170, 160), w=0)
    for dx, dy, r in ((10, -8, 45), (60, -30, 36), (100, -2, 40)):
        c.ell(x + dx * s, y + dy * s, r * s, r * s * 0.6, fill=(255, 205, 175), w=0)
DAM = (205, 180, 172); DAMD = (160, 132, 140); WATER = (85, 85, 160)
def water_block(c, x0, y0, x1, y1, t):
    c.rect(x0, y0, x1, y1, fill=WATER, w=0)
    pts = [(x, y0 + 7 * math.sin(x / 45 + t * 4)) for x in range(int(x0), int(x1) + 1, 12)]
    c.poly([(x0, y1)] + pts + [(x1, y1)], fill=(110, 100, 175), ol=None, w=0)
    c.line(pts, fill=(255, 190, 130), w=6)
    for k_ in range(5):
        yy = y0 + 40 + k_ * 55; ww = 160 - k_ * 25 + 30 * math.sin(t * 3 + k_)
        cx_ = x0 + (x1 - x0) * 0.6
        c.rect(cx_ - ww / 2, yy, cx_ + ww / 2, yy + 8, fill=(240, 150, 110), w=0)

CANYON = (160, 78, 68)
BG6 = mgrad(SUNSET)
