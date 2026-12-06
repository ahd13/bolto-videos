"""Build a Bolto video from an episode file.

  python3 engine/make_video.py episodes/ep02_x.py --stills   # contact sheet only (fast check)
  python3 engine/make_video.py episodes/ep02_x.py            # full render -> videos/<OUT>.mp4

An episode module defines:
  OUT        output name, e.g. "bolto_02_ice"
  VOICE      list of narration lines (spoken; write numbers as words: "ten meters")
  CAP        list of caption lines, same length as VOICE (numbers as digits: "10 meters")
  KEY        set of caption words to color yellow (lowercase, include punctuation as written)
  SCENES     list of functions f(t, dur) -> PIL.Image (1080x1920), one per line; the last is usually scenes_lib.outro
  sfx(put, S, durs, L)   episode sound effects: put(signal, time_s, gain); S = scene start times; L = sfxlib
  STILLS     optional list of times (seconds into each scene) for the contact sheet
"""
import importlib.util, json, os, subprocess, sys, hashlib
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import numpy as np, soundfile as sf
from PIL import Image
import px as _px_tall
px = _px_tall

def load(path):
    global px
    spec = importlib.util.spec_from_file_location("episode", path); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    if getattr(m, "WIDE", False):
        import pxw; px = pxw
    px.KEY |= set(getattr(m, "KEY", set())); return m

VOICE_NAME = "am_michael"   # narrator voice (Ahmed kept sample 1 "Michael" after hearing 12 samples, 2026-12-06)

def tts(lines, workdir):
    from kokoro_onnx import Kokoro
    k = None; durs = []
    for i, t in enumerate(lines):
        f = os.path.join(workdir, f"vo{i+1}.wav")
        h = hashlib.md5((VOICE_NAME + "|" + t).encode()).hexdigest()[:10]; hf = f + "." + h
        if not (os.path.exists(f) and os.path.exists(hf)):
            if k is None: k = Kokoro(os.path.join(HERE, "models/kokoro.onnx"), os.path.join(HERE, "models/voices.bin"))
            a, sr = k.create(t, voice=VOICE_NAME, speed=1.05, lang="en-us")
            a = np.concatenate([a, np.zeros(int(sr * 0.3), dtype=a.dtype)]); sf.write(f, a, sr)
            for old in os.listdir(workdir):
                if old.startswith(f"vo{i+1}.wav."): os.remove(os.path.join(workdir, old))
            open(hf, "w").close()
        d, sr = sf.read(f); durs.append(round(len(d) / sr, 3))
    return durs

EP = None
def vo_envelopes(workdir, n):
    """Loudness of each narration line per video frame (0..1), so mouths can follow the voice."""
    out = {}
    for i in range(n):
        d, sr = sf.read(os.path.join(workdir, f"vo{i+1}.wav"))
        if d.ndim > 1: d = d.mean(axis=1)
        hop = int(sr / px.FPS); m = len(d) // hop
        r = np.sqrt(np.mean(d[: m * hop].reshape(m, hop) ** 2, axis=1)) if m else np.zeros(1)
        r = r / max(1e-6, np.percentile(r, 95)); r = np.clip(r, 0, 1)
        out[i] = np.maximum(r, np.concatenate([[0], r[:-1]]) * 0.6)  # a little hold so the mouth doesn't flicker
    return out

def render_scene(args):
    i, dur, workdir = args
    _px_tall.SCENE_I = i
    n = int(round(dur * px.FPS)); tmp = os.path.join(workdir, f"scene{i+1}.tmp.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{px.W}x{px.H}", "-r", str(px.FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n): ff.stdin.write(EP.SCENES[i](f / px.FPS, dur).convert("RGB").tobytes())
    ff.stdin.close()
    if ff.wait() != 0: raise RuntimeError(f"ffmpeg failed on scene {i+1}")
    os.replace(tmp, os.path.join(workdir, f"scene{i+1}.mp4")); return i

def base_sfx(put, S, durs, L, ep):
    T = S[-1]
    put(L.wind(T), 0, 0.5)
    for k in range(int(T / 0.7)): put(L.cricket(), k * 0.7 + L.rng.uniform(0, 0.2), 0.45)
    put(L.title_jingle(), 0.05, 0.9)
    for i in range(1, len(durs)): put(L.whoosh(0.35), S[i] - 0.12, 0.45)
    for i, line in enumerate(ep.CAP):
        for t0, t1, ws in px.chunks(line, durs[i]): put(L.blip(), S[i] + t0, 0.7)
    # outro
    put(L.jump(), S[-2] + 0.05, 0.6); put(L.powerup(), S[-2] + 0.8, 0.8); put(L.coin(), S[-2] + 1.05, 0.7)

def main():
    global EP
    ep_path = sys.argv[1]; EP = load(ep_path)
    assert len(EP.VOICE) == len(EP.CAP) == len(EP.SCENES), "VOICE, CAP and SCENES must have the same length"
    workdir = os.path.join(ROOT, "build", EP.OUT); os.makedirs(workdir, exist_ok=True)
    durs = tts(EP.VOICE, workdir); json.dump(durs, open(os.path.join(workdir, "durs.json"), "w"))
    print("durations", durs, "total", round(sum(durs), 2))
    _px_tall.VO_ENV.update(vo_envelopes(workdir, len(durs)))
    if "--stills" in sys.argv:
        times = getattr(EP, "STILLS", None) or [d * 0.7 for d in durs]
        tw, th = (480, 270) if px.W > px.H else (270, 480)
        tiles = []
        for i in range(len(durs)):
            _px_tall.SCENE_I = i; tiles.append(EP.SCENES[i](min(times[i], durs[i] - 0.05), durs[i]).resize((tw, th)))
        cols = 4; rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (tw * cols, th * rows))
        for i, t in enumerate(tiles): sheet.paste(t, ((i % cols) * tw, (i // cols) * th))
        out = os.path.join(workdir, "sheet.png"); sheet.save(out); print("sheet", out); return
    with Pool(min(8, len(durs))) as pool:
        for i in pool.imap_unordered(render_scene, [(i, d, workdir) for i, d in enumerate(durs)]): print("scene", i + 1, "done")
    import sfxlib as L
    S = np.concatenate([[0], np.cumsum(durs)])
    out = np.zeros(int((S[-1] + 0.5) * L.SR))
    def put(sig, t, g=1.0):
        a = int(t * L.SR); b = min(len(out), a + len(sig))
        if b > a: out[a:b] += sig[: b - a] * g
    base_sfx(put, S, durs, L, EP); EP.sfx(put, S, durs, L)
    out = out / max(1e-6, np.abs(out).max()) * 0.5
    sf.write(os.path.join(workdir, "sfx.wav"), out.astype(np.float32), L.SR)
    with open(os.path.join(workdir, "list.txt"), "w") as f:
        for i in range(len(durs)): f.write(f"file 'scene{i+1}.mp4'\n")
    with open(os.path.join(workdir, "alist.txt"), "w") as f:
        for i in range(len(durs)): f.write(f"file 'vo{i+1}.wav'\n")
    run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True, cwd=workdir)
    run("-f", "concat", "-safe", "0", "-i", "alist.txt", "-c:a", "pcm_s16le", "vo.wav")
    run("-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "video.mp4")
    os.makedirs(os.path.join(ROOT, "videos"), exist_ok=True)
    final = os.path.join(ROOT, "videos", EP.OUT + ".mp4"); tmp = os.path.join(workdir, "final.tmp.mp4")
    run("-i", "video.mp4", "-i", "vo.wav", "-i", "sfx.wav", "-filter_complex",
        "[1:a]equalizer=f=3500:t=q:w=1:g=3,acompressor=threshold=0.1:ratio=3:attack=5:release=80,volume=1.0[v];[2:a]volume=0.7[s];[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95,loudnorm=I=-15:TP=-1.5[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", tmp)
    os.replace(tmp, final); print("final", final, round(S[-1], 2), "s")

if __name__ == "__main__":
    main()
