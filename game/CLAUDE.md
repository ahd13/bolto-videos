# Morrin: Ahmed's metroidvania (read this first)

Talk to Ahmed in **Saudi Arabic dialect, always**. Never switch to English.

## His rules
- **Do not save or change the project until he agrees** ("لا تسوي شي لين نتفق"). Show him first (video or image), then save.
- **Free tools only** (Godot, Python, cairo, ffmpeg, Pixelorama). No paid services.
- No music, sound effects only. Never name another game in marketing. All names and art are original.
- He judges by watching: always send a 60 fps MP4 (H.264, `-preset veryfast -crf 16`, yuv420p), a big close-up plus the in-game view, and a half-speed replay when the motion is the point.
- He compares everything to **Hollow Knight**. You can watch HK footage on YouTube in the browser to study the motion; copy the feel, never the art.
- Work one thing at a time until it is really good, then make it the template.

## Where things are
- `../game_idea.md`: the whole design. The newest decisions are under "Decisions (Ahmed, 2026-12-04/05, night)": they override older ones.
- `smooth/`: **the current game (smooth cut-out style)**.
  - `art.py`: draws every Morrin part with cairo at 2x (`godot/art/*.png` + `pivots.json`). The 45-degree parts (`head45`, `torso45`, `skirt45`, `collar45`) and the `umbrella` are the ones in use.
  - `boss_parts.py`: the five Echo Forest mini-bosses as cut-out parts (`p_*`). `export_bosses.py`: older one-piece versions + the note and root-spike sprites.
  - `duel_bg.py`: the dark arena (back layer, foreground silhouettes, vignette). `forest_bg.py`: the older bright arena.
  - `poses.py`, `view34.py`, `proposals.py`, `echo_smooth.py`: still images / concept sheets.
  - Run order if you redraw: `art.py`, then `export_bosses.py`, then `boss_parts.py`, then `duel_bg.py` (each merges into `pivots.json`).
- `smooth/godot/` (Godot 4.x, GL Compatibility, 1280x720):
  - `scripts/morrin.gd`: Morrin's bone rig. Run from human running data (stance/flight, lean ~10 deg, feet pinned to the ground), 3-hit combo,
    jump, air attacks, down slash with bounce (`attack_down`, `bounce`), dash with i-frames, hurt/knockback/blink. Arm is blended out of the cloak only to strike.
  - `scripts/smear.gd`: the slash crescents (normal, thrust, down slash under the feet).
  - `scripts/fox_duel.gd` + `scripts/duel.gd` + `duel.tscn`: **the Thorn Fox duel, the current reference fight** (Hollow Knight Hornet bar).
  - `scripts/boss.gd` + `scripts/arena.gd` + `arena.tscn`: the other four mini-bosses, older and simpler; redo each one to the duel's level.
  - `scripts/main.gd` + `main.tscn`: Dusk Town street demo (run, combo on beetles).
  - Record a video: `xvfb-run -a godot --path . --rendering-driver opengl3 --write-movie out.avi --fixed-fps 60 --quit-after 4600 res://duel.tscn`
    (arena: `res://arena.tscn -- --boss=owl|piper|tortoise|fox|stump`; street close-up: `-- --close`), then ffmpeg to MP4.
- `godot/`, `studio/`, `concepts/`: the old pixel-art version. Kept only as reference (story, HUD, combat ideas still valid).

## What he rejected (do not repeat)
- Pixel art (moved to smooth). Hoods. A cape flying out like a flamingo. Pigeon head bob, chicken walk, grandma shuffle.
- Knees poking out of the cloak. Legs splayed like a compass. Bumps at the waist. Hitches between steps. Slow walking.
- Bosses that are big, cheap-looking (one sprite wobbling), or easy (wait for you to hit them).

## Next steps (agreed)
1. Raise the Thorn Fox art to Morrin's level, then build Hush Owl, Reed Piper, Mossback and Root Lurker as duels like the fox.
2. Umbrella ideas to build later: open it to parry, open it in the air to glide.
3. Still open: game title, money model (suggested: first two areas free, one purchase, no ads), tools order and map, death and save rules.
