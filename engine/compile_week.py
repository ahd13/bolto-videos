"""Weekly long-form YouTube video: several Bolto Shorts in one 16:9 video with title and chapter cards.

  python3 engine/compile_week.py spec.json
spec.json = {"out": "bolto_weekly_01", "title": "BOLTO PROBLEMS #2-8",
             "items": [{"file": "videos/bolto_02_bridges.mp4", "n": 2, "q": "Why do bridges have gaps?"}, ...]}
Writes videos/<out>.mp4 and build/<out>/chapters.txt (paste into the YouTube description).
"""
import json, os, subprocess, sys, random, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
import sprite as SP, sfxlib as L
from px import SUNSET, lerp

FONT = os.path.join(HERE, "fonts", "PressStart2P.ttf"); INK = (22, 18, 28)
def f(sz): return ImageFont.truetype(FONT, sz)

def bg():
    w, h = 320, 180; im = Image.new("RGB", (w, h))
    for y in range(h):
        t = int(y / h * 9) / 8
        for j in range(len(SUNSET) - 1):
            p0, c0 = SUNSET[j]; p1, c1 = SUNSET[j + 1]
            if p0 <= t <= p1:
                u = (t - p0) / (p1 - p0); col = tuple(int(lerp(c0[k], c1[k], u)) for k in range(3)); break
        for x in range(w): im.putpixel((x, y), col)
    d = ImageDraw.Draw(im); r = random.Random(4)
    for i in range(50): d.point((r.randrange(w), r.randrange(h // 2)), fill=(255, 245, 220))
    d.ellipse([250, 150, 310, 210], fill=(255, 215, 120)); d.rectangle([0, h - 12, w, h], fill=(176, 118, 86))
    return im.resize((1920, 1080), Image.NEAREST)

def text(d, xy, s, sz, col=(255, 255, 255), anchor="mm", sw=None):
    d.fontmode = "1"; d.text(xy, s, font=f(sz), fill=col, stroke_width=sz // 8 if sw is None else sw, stroke_fill=INK, anchor=anchor)

def frame_png(path, n=None, q=None):
    im = bg(); d = ImageDraw.Draw(im)
    text(d, (328, 150), "BOLTO", 72)
    sp = SP.render(SP.frame(mouth="grin"), 8); im.paste(sp, (328 - sp.width // 2, 1080 - 96 - sp.height), sp)
    if n is not None:
        d.rounded_rectangle([1320, 330, 1860, 430], radius=24, fill=(255, 214, 64), outline=INK, width=6)
        text(d, (1590, 382), f"PROBLEM #{n}", 32, col=INK, sw=0)
        for i, line in enumerate(textwrap.wrap(q.upper(), 16)):
            text(d, (1590, 500 + i * 56), line, 32)
    im.save(path)

def card_png(path, big, small):
    im = bg(); d = ImageDraw.Draw(im)
    text(d, (960, 360), big, 72)
    if small:
        for i, line in enumerate(textwrap.wrap(small.upper(), 30)): text(d, (960, 480 + i * 60), line, 36, col=(255, 214, 64))
    sp = SP.render(SP.frame(mouth="grin", wink=True), 7); im.paste(sp, (960 - sp.width // 2, 1080 - 96 - sp.height), sp)
    im.save(path)

ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
def run(*a, cwd): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True, cwd=cwd)

def card_clip(wd, name, png, dur, sig):
    wav = os.path.join(wd, name + ".wav"); a = np.zeros(int(dur * L.SR)); a[: len(sig)] += sig[: len(a)]
    sf.write(wav, (a / max(1e-6, np.abs(a).max()) * 0.4).astype(np.float32), L.SR)
    run("-framerate", "30", "-i", png, "-i", wav, "-vf", f"format=yuv420p,loop=-1:1,trim=duration={dur}", *ENC, "-shortest", name + ".mp4", cwd=wd)

def main():
    spec = json.load(open(sys.argv[1])); out = spec["out"]
    wd = os.path.join(ROOT, "build", out); os.makedirs(wd, exist_ok=True)
    parts, chapters, t = [], [], 0.0
    card_png(os.path.join(wd, "intro.png"), spec["title"], "Science problems, solved")
    card_clip(wd, "intro", os.path.join(wd, "intro.png"), 3.0, L.title_jingle())
    parts.append("intro.mp4"); t += 3.0
    for i, it in enumerate(spec["items"]):
        png = os.path.join(wd, f"frame{i}.png"); frame_png(png, it["n"], it["q"])
        src = os.path.join(ROOT, it["file"])
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode())
        run("-framerate", "30", "-loop", "1", "-i", png, "-i", src, "-filter_complex",
            "[1:v]scale=608:1080:flags=neighbor[v];[0:v][v]overlay=656:0:shortest=1,format=yuv420p[o]",
            "-map", "[o]", "-map", "1:a", *ENC, "-shortest", f"seg{i}.mp4", cwd=wd)
        parts.append(f"seg{i}.mp4"); chapters.append((0 if i == 0 else t, f"Problem #{it['n']}: {it['q']}"))  # YouTube chapters must start at 0:00 and last >= 10 s; t += dur
    card_png(os.path.join(wd, "outro.png"), "SUBSCRIBE", "A new problem solved every day")
    card_clip(wd, "outro", os.path.join(wd, "outro.png"), 4.0, L.powerup())
    parts.append("outro.mp4")
    with open(os.path.join(wd, "parts.txt"), "w") as fh:
        for p in parts: fh.write(f"file '{p}'\n")
    os.makedirs(os.path.join(ROOT, "videos"), exist_ok=True)
    final = os.path.join(ROOT, "videos", out + ".mp4")
    run("-f", "concat", "-safe", "0", "-i", "parts.txt", "-c", "copy", "-movflags", "+faststart", "final.tmp.mp4", cwd=wd)
    os.replace(os.path.join(wd, "final.tmp.mp4"), final)
    ch = "\n".join(f"{int(s // 60)}:{int(s % 60):02d} {name}" for s, name in chapters)
    open(os.path.join(wd, "chapters.txt"), "w").write(ch + "\n"); print(ch); print("final", final)

if __name__ == "__main__":
    main()
