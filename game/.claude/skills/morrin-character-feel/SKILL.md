---
name: morrin-character-feel
description: >
  Morrin's smooth cut-out hero (Godot bone rig in game/smooth/godot): what is approved, what was
  rejected, how to render and show previews. Use when touching the hero's look, walk, idle, turn,
  umbrella, head/eyes or combat feel. Reply to the user in Saudi Arabic.
---

# Morrin character: approved state and lessons

Project: `game/smooth/godot` (Godot 4.7, GL Compatibility, 1280x720). Rig code: `scripts/morrin.gd`.
Talk to Ahmed in Saudi Arabic only. Do not save to the repo until he agrees. Show a video or image first.

## Approved (do not change without asking)
- Rig scale 0.64, `RUN_LEAN` 0.17, coat length `sk_len` 1.14, straight black coat, black boots.
- Umbrella: slim black furled umbrella, silver strap, black crook handle, gold ferrule (`art/umbrella.png`; old purple one is `umbrella.purple.png`). Idle: umbrella static; only the walk swing moves it. No sheath.
- Head: original head with a slate mask on the lower face. Side view shows ONE eye only, at the old blue-lens spot (front of the face).
  - Facing left: blue eye with a blue additive glow (`eyeglow`).
  - Facing right: brass pocket-watch lens (crown, notched rim, ticks, hands at 6:47, thin crack), with a very weak warm gold glow (alpha about 0.2).
  - Textures: `head_one_l.png` / `head_one_r.png`, picked by `vis_dir` in `morrin.gd`. Other head variants were rejected.
- Turn: on a facing change swap `walk_phase` by 0.5, negate and kick the hair/cloth spring states, small hip dip, dust. `--turn=N` selects a mode; mode 6 (soft bell squeeze) is the smoothest.
- Original designs only. Never copy another game's character; references give feel, not art.

## Rejected
Pixel art, hoods, cape flying out, pigeon head bob, chicken walk, grandma shuffle, paper-thin turn, code-drawn front faces, murky beige haze on the lens, idle poses/stop motions, slow walking, feminine look.

## Eye position lesson
Guessing the position failed 4 times. Use the user's own reference image, or give a numbered sheet of candidate spots and let him pick.

## Recording and preview
- Render: `xvfb-run -a -s "-screen 0 1280x720x24" godot --path . --rendering-driver opengl3 --write-movie X.avi --fixed-fps 60 --quit-after 400 res://main.tscn -- --close --idle`
  (`--idle` runs right then left to test the turn; the demo is 980 frames).
- After changing a texture delete `.godot/imported/<name>*` before rendering.
- Crop with ffmpeg, send MP4 H.264 `-preset veryfast -crf 16 -pix_fmt yuv420p` at 60 fps, plus a close-up still.
- Syntax check: `godot --headless --path . --check-only --script res://scripts/morrin.gd`.
- Pillow/cairo art: text labels must be numbers or letters (no Arabic font in cairo).
