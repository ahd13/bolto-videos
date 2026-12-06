import sys, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, 'engine')
from kokoro_onnx import Kokoro
from PIL import Image
import px, scenes_lib as SL
from rig import bolto_anim
k = Kokoro('engine/models/kokoro.onnx', 'engine/models/voices.bin')
TEXT = "Earth hits the brakes. For one second. Bad day for Bolto! He flies east, faster than sound... Yeah, no. Please, Earth, keep spinning!"
V = lambda n: k.get_voice_style(n)
S = [("1  MICHAEL (NOW)", "am_michael", 1.05, 0, ""),
     ("2  PUCK", "am_puck", 1.05, 0, ""),
     ("3  PUCK + PITCH UP", "am_puck", 1.08, 2, ""),
     ("4  FENRIR", "am_fenrir", 1.05, 0, ""),
     ("5  LIAM", "am_liam", 1.05, 0, ""),
     ("6  ERIC", "am_eric", 1.05, 0, ""),
     ("7  ADAM", "am_adam", 1.05, 0, ""),
     ("8  ECHO", "am_echo", 1.05, 0, ""),
     ("9  GEORGE (UK)", "bm_george", 1.05, 0, ""),
     ("10 MICHAEL+PUCK MIX", (V("am_michael") + V("am_puck")) / 2, 1.07, 1, ""),
     ("11 FENRIR+PUCK MIX", (V("am_fenrir") * 0.5 + V("am_puck") * 0.5), 1.07, 1, ""),
     ("12 PUCK+LIAM, FAST", (V("am_puck") * 0.6 + V("am_liam") * 0.4), 1.15, 2, "")]
out = "build/voices"; lst = open(f"{out}/list.txt", "w")
for i, (label, voice, sp, semi, _) in enumerate(S):
    a, sr = k.create(TEXT, voice=voice, speed=sp, lang="en-us")
    raw = f"{out}/v{i}_raw.wav"; sf.write(raw, a, sr)
    wav = f"{out}/v{i}.wav"
    flt = (f"rubberband=pitch={2 ** (semi / 12):.4f}," if semi else "") + "equalizer=f=3500:t=q:w=1:g=3,acompressor=threshold=0.1:ratio=3:attack=5:release=80,apad=pad_dur=0.6"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", flt, "-ar", "48000", wav], check=True)
    d = sf.info(wav).duration
    c = SL.sky(1.0); px.ground(c, 1250); bolto_anim(c, 540, 1250, 0.5, arms="wave", mouth="grin")
    c.rect(60, 420, 1020, 600, fill=(255, 255, 255), w=8, r=30); c.text(label, 540, 510, 48, fill=px.INK, sw=0)
    c.text("WHICH VOICE?", 540, 260, 64, fill=(255, 214, 64), sw=10)
    png = f"{out}/v{i}.png"; c.out().save(png)
    seg = f"{out}/v{i}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav, "-t", f"{d:.2f}", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", seg], check=True)
    lst.write(f"file 'v{i}.mp4'\n"); print(label, round(d, 1))
lst.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-c", "copy", "demo/voice_samples.mp4"], check=True)
