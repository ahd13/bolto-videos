#!/usr/bin/env python3
"""Morrin Studio: a small, free pixel-animation pipeline.

Every frame is hand-drawn as a text grid (one character = one palette colour),
so each pixel is placed on purpose. The tool then reviews, previews and exports.

Layout of one animation:
    animations/<name>/anim.json     settings (size, origin, fps, loop, outline, step_px)
    animations/<name>/01.txt ...    one text grid per frame, all the same size

Commands:
    studio.py new     <name> --size W H --frames N      empty frames to start drawing
    studio.py check   <name>                            sizes, unknown colours, feet on the ground line
    studio.py render  <name>                            frames as PNGs (with outline) in build/<name>/
    studio.py onion   <name>                            review sheet: each frame over a ghost of the previous one
    studio.py preview <name> [--bg img] [--seconds S]   60 fps MP4, moves by step_px per frame if set
    studio.py export  <name>                            sprite sheet PNG + JSON + Godot SpriteFrames (.tres)
    studio.py import  <name> <png> [--frames N] [--strip-outline]
                                                        PNG (e.g. edited in Pixelorama) -> text grids
"""
import argparse, json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.abspath(__file__))
ANIMS = os.path.join(ROOT, "animations")
BUILD = os.path.join(ROOT, "build")
PALETTE = {k: (tuple(v) if v else None) for k, v in json.load(open(os.path.join(ROOT, "palette.json"))).items() if not k.startswith("_")}
OUTLINE = PALETTE["o"]


# ------------------------------------------------------------------ loading
def anim_dir(name):
    return os.path.join(ANIMS, name)


def load_meta(name):
    meta = json.load(open(os.path.join(anim_dir(name), "anim.json")))
    meta.setdefault("fps", 12)
    meta.setdefault("loop", True)
    meta.setdefault("outline", True)
    meta.setdefault("step_px", 0)
    return meta


def frame_files(name):
    d = anim_dir(name)
    return sorted(f for f in os.listdir(d) if f.endswith(".txt"))


def load_grid(path):
    lines = [l.rstrip("\n") for l in open(path) if not l.startswith(";")]
    return lines


def grid_to_image(lines, outline=True):
    h, w = len(lines), max(len(l) for l in lines)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(lines):
        for x, ch in enumerate(row):
            col = PALETTE.get(ch)
            if col:
                px[x, y] = col + (255,)
    if outline:
        a = im.split()[3].point(lambda v: 255 if v else 0)
        ring = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(3)), a)
        base = Image.new("RGBA", im.size, (0, 0, 0, 0))
        base.paste(Image.new("RGBA", im.size, OUTLINE + (255,)), (0, 0), ring)
        im = Image.alpha_composite(base, im)
    return im


def load_frames(name):
    meta = load_meta(name)
    out = []
    for f in frame_files(name):
        out.append(grid_to_image(load_grid(os.path.join(anim_dir(name), f)), meta["outline"]))
    return meta, out


def out_dir(name):
    d = os.path.join(BUILD, name)
    os.makedirs(d, exist_ok=True)
    return d


# ------------------------------------------------------------------ commands
def cmd_new(a):
    d = anim_dir(a.name)
    os.makedirs(d, exist_ok=True)
    w, h = a.size
    meta = {"name": a.name, "size": [w, h], "origin": [w // 2, h - 1], "fps": 12, "loop": True, "outline": True, "step_px": 0}
    json.dump(meta, open(os.path.join(d, "anim.json"), "w"), indent=2)
    for i in range(a.frames):
        open(os.path.join(d, f"{i + 1:02d}.txt"), "w").write("\n".join("." * w for _ in range(h)) + "\n")
    print(f"created {a.name}: {a.frames} empty frames of {w}x{h}")


def cmd_check(a):
    meta = load_meta(a.name)
    w, h = meta["size"]
    ok = True
    gy = meta["origin"][1]
    for f in frame_files(a.name):
        lines = load_grid(os.path.join(anim_dir(a.name), f))
        if len(lines) != h or any(len(l) != w for l in lines):
            print(f"  {f}: size is {max(len(l) for l in lines)}x{len(lines)}, expected {w}x{h}"); ok = False
        bad = sorted({ch for l in lines for ch in l if ch not in PALETTE})
        if bad:
            print(f"  {f}: unknown colour letters {bad}"); ok = False
        low = max((y for y, l in enumerate(lines) if l.strip(".")), default=-1)
        if meta.get("grounded", True) and low not in (gy, gy - 1) and low >= 0:
            print(f"  {f}: lowest pixel at row {low}, ground row is {gy} (floating or sinking?)")
    print("OK" if ok else "problems found")
    return ok


def cmd_render(a):
    meta, frames = load_frames(a.name)
    d = out_dir(a.name)
    for i, im in enumerate(frames):
        im.save(os.path.join(d, f"{i + 1:02d}.png"))
    print(f"rendered {len(frames)} frames to {d}")


def cmd_onion(a):
    """Each frame at 10x with the previous frame as a red ghost, a pixel grid, the ground line and origin."""
    meta, frames = load_frames(a.name)
    S = a.scale
    w, h = frames[0].size
    cols = min(len(frames), a.cols)
    rows = math.ceil(len(frames) / cols)
    pad = 24
    sheet = Image.new("RGBA", (cols * (w * S + pad) + pad, rows * (h * S + pad + 16) + pad), (34, 30, 44, 255))
    d = ImageDraw.Draw(sheet)
    ox, oy = meta["origin"]
    for i, fr in enumerate(frames):
        cx, cy = pad + (i % cols) * (w * S + pad), pad + (i // cols) * (h * S + pad + 16)
        cell = Image.new("RGBA", (w, h), (236, 160, 96, 255))
        prev = frames[i - 1] if (i > 0 or meta["loop"]) and len(frames) > 1 else None
        if prev is not None:
            ghost = Image.new("RGBA", (w, h), (220, 40, 60, 0))
            ghost.putalpha(prev.split()[3].point(lambda v: 90 if v else 0))
            cell = Image.alpha_composite(cell, ghost)
        cell = Image.alpha_composite(cell, fr)
        big = cell.resize((w * S, h * S), Image.NEAREST)
        gd = ImageDraw.Draw(big)
        for x in range(0, w * S, S):
            gd.line([(x, 0), (x, h * S)], fill=(0, 0, 0, 28))
        for y in range(0, h * S, S):
            gd.line([(0, y), (w * S, y)], fill=(0, 0, 0, 28))
        gd.line([(0, (oy + 1) * S), (w * S, (oy + 1) * S)], fill=(40, 200, 120, 255), width=2)
        gd.line([(ox * S + S // 2, (oy - 2) * S), (ox * S + S // 2, (oy + 1) * S)], fill=(40, 200, 120, 255), width=2)
        sheet.alpha_composite(big, (cx, cy))
        d.text((cx, cy + h * S + 3), f"{i + 1:02d}", fill=(230, 230, 240))
    p = os.path.join(out_dir(a.name), "onion.png")
    sheet.save(p)
    print(p)


def cmd_preview(a):
    meta, frames = load_frames(a.name)
    Z, W, H, FPS = 4, 320, 180, 60
    ground = a.ground
    if a.bg:
        bg = Image.open(a.bg).convert("RGBA")
        bg = bg.resize((bg.width * H // bg.height, H), Image.NEAREST) if bg.height != H else bg
    else:
        bg = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(bg)
        for y in range(H):
            t = y / H
            d.line([(0, y), (W, y)], fill=(int(70 + 170 * t), int(40 + 100 * t), int(110 - 20 * t)))
        d.rectangle([0, ground, W, H], fill=(58, 40, 62))
        d.line([(0, ground), (W, ground)], fill=(160, 134, 150))
    bgz = bg.resize((bg.width * Z, H * Z), Image.NEAREST).convert("RGB")
    big = [f.resize((f.width * Z, f.height * Z), Image.NEAREST) for f in frames]
    ox, oy = meta["origin"]
    step, fps = meta["step_px"], meta["fps"]
    out = os.path.join(out_dir(a.name), "preview.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * Z}x{H * Z}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    hero_screen = W // 3
    for i in range(int(a.seconds * FPS)):
        t = i / FPS
        if step:
            dist = a.speed * t                                     # world px travelled
            k = int(dist / step) % len(frames)                     # frame follows distance: no foot sliding
            cam = dist % max(1, bg.width - W) if bg.width > W else 0
        else:
            dist, cam = 0, 0
            k = int(t * fps) % len(frames)
        img = Image.new("RGB", (W * Z, H * Z))
        cx = int(cam * Z)
        img.paste(bgz.crop((cx, 0, cx + W * Z, H * Z)) if bg.width > W else bgz, (0, 0))
        img = img.convert("RGBA")
        img.alpha_composite(big[k], ((hero_screen - ox) * Z, (ground - oy) * Z))
        proc.stdin.write(img.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait()
    print(out)


def cmd_export(a):
    meta, frames = load_frames(a.name)
    w, h = frames[0].size
    sheet = Image.new("RGBA", (w * len(frames), h), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        sheet.alpha_composite(f, (i * w, 0))
    d = out_dir(a.name)
    png = os.path.join(d, f"{a.name}.png")
    sheet.save(png)
    json.dump({"name": a.name, "frame_size": [w, h], "frames": len(frames), "fps": meta["fps"], "loop": meta["loop"],
               "origin": meta["origin"], "step_px": meta["step_px"]}, open(os.path.join(d, f"{a.name}.json"), "w"), indent=2)
    # Godot 4 SpriteFrames resource; the PNG is expected next to the .tres in the Godot project
    lines = [f'[gd_resource type="SpriteFrames" load_steps={len(frames) + 2} format=3]', "",
             f'[ext_resource type="Texture2D" path="res://art/{a.name}.png" id="1"]', ""]
    for i in range(len(frames)):
        lines += [f'[sub_resource type="AtlasTexture" id="f{i}"]', 'atlas = ExtResource("1")',
                  f"region = Rect2({i * w}, 0, {w}, {h})", ""]
    fr = ", ".join(f'{{"duration": 1.0, "texture": SubResource("f{i}")}}' for i in range(len(frames)))
    lines += ["[resource]", "animations = [{", f'"frames": [{fr}],', f'"loop": {"true" if meta["loop"] else "false"},',
              f'"name": &"{a.name}",', f'"speed": {float(meta["fps"])}', "}]", ""]
    open(os.path.join(d, f"{a.name}.tres"), "w").write("\n".join(lines))
    print(f"exported {png}, .json and .tres")


def nearest(c):
    best, bd = ".", 1e9
    for ch, col in PALETTE.items():
        if col is None:
            continue
        dd = sum((c[i] - col[i]) ** 2 for i in range(3))
        if dd < bd:
            best, bd = ch, dd
    return best, bd


def cmd_import(a):
    im = Image.open(a.png).convert("RGBA")
    n = a.frames
    fw = im.width // n
    d = anim_dir(a.name)
    os.makedirs(d, exist_ok=True)
    worst = 0
    for i in range(n):
        fr = im.crop((i * fw, 0, (i + 1) * fw, im.height))
        px = fr.load()
        rows = []
        for y in range(fr.height):
            row = ""
            for x in range(fr.width):
                c = px[x, y]
                if c[3] < 128:
                    row += "."
                    continue
                ch, dist = nearest(c[:3])
                worst = max(worst, dist)
                row += ch
            rows.append(row)
        if a.strip_outline:
            # the outline is the dark ring reachable from outside through 'o' pixels; dark 'o' pixels
            # enclosed inside the shape are folds and become the darkest cloak shade
            g = [list(r) for r in rows]
            H_, W_ = len(g), len(g[0])
            seen, stack = set(), [(x, y) for y in range(H_) for x in range(W_)
                                  if g[y][x] == "." or (g[y][x] == "o" and (x in (0, W_ - 1) or y in (0, H_ - 1)))]
            while stack:
                x, y = stack.pop()
                if (x, y) in seen:
                    continue
                seen.add((x, y))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < W_ and 0 <= ny < H_ and (nx, ny) not in seen and g[ny][nx] == "o":
                        stack.append((nx, ny))
            for y in range(H_):
                for x in range(W_):
                    if g[y][x] == "o":
                        g[y][x] = "." if (x, y) in seen else "n"
            rows = ["".join(r) for r in g]
        open(os.path.join(d, f"{i + 1:02d}.txt"), "w").write("\n".join(rows) + "\n")
    meta_p = os.path.join(d, "anim.json")
    if not os.path.exists(meta_p):
        json.dump({"name": a.name, "size": [fw, im.height], "origin": [fw // 2, im.height - 1], "fps": 12, "loop": True,
                   "outline": True, "step_px": 0}, open(meta_p, "w"), indent=2)
    print(f"imported {n} frames into {d}" + ("" if worst < 600 else f"  (warning: some colours were far from the palette, max distance {worst})"))


def main():
    p = argparse.ArgumentParser(description="Morrin Studio")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("new"); s.add_argument("name"); s.add_argument("--size", nargs=2, type=int, required=True); s.add_argument("--frames", type=int, default=1)
    for c in ("check", "render", "export"):
        s = sub.add_parser(c); s.add_argument("name")
    s = sub.add_parser("onion"); s.add_argument("name"); s.add_argument("--scale", type=int, default=10); s.add_argument("--cols", type=int, default=4)
    s = sub.add_parser("preview"); s.add_argument("name"); s.add_argument("--bg"); s.add_argument("--seconds", type=float, default=4)
    s.add_argument("--speed", type=float, default=90.0); s.add_argument("--ground", type=int, default=156)
    s = sub.add_parser("import"); s.add_argument("name"); s.add_argument("png"); s.add_argument("--frames", type=int, default=1)
    s.add_argument("--strip-outline", action="store_true")
    a = p.parse_args()
    globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    main()
