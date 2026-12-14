# Game-dev skills, MCP servers and AI tools: summary (research 2026-12-14)

Numbers (stars/installs) come from aggregator sites and are approximate.

## Active in this project (`game/.claude/skills/`)
- Subset of awesome-gamedev-agent-skills (Apache-2.0): router, godot-*, game-feel, physics-tuning, camera-systems,
  game-ai, audio-design, input-systems, level-design, game-ui-ux, save-systems, shader-programming, platformer, rpg, ...
- `combat-design` (omer-metin/skills-for-antigravity, Apache-2.0): hitbox/hurtbox, frame data, hit-stop, input buffer,
  cancel windows, parry, enemy and boss design. Self-contained markdown, reviewed: no shell commands.

## Reference only (`game/docs/studio-skills-reference/`)
- Claude-Code-Game-Studios (donchitos, MIT): 49 agents, ~72 skills, hooks. Its skills depend on its own hooks/config
  (each starts with a `!` shell directive), so only 6 are kept as reading material, not installed.

## Not installed (and why)
- `npx skills add ...` installers: run third-party code; we cloned and read the repos instead.
- Engine MCP servers (HaD0Yun/godot-mcp, Unity-MCP, Unreal MCP): need a running editor on the user's machine; this
  cloud session runs Godot headless, which already gives a feedback loop (record video, look at frames).
- Asset generators (Meshy, Tripo, Scenario, Layer.ai, Pixellab, Leonardo, Ludo): paid services; the project rule is
  free tools only, and Morrin's art is drawn in code (cairo). Pixelorama is the free pixel option.

## What matters for Morrin
1. Engine = Godot (plain-text files; headless recording works).
2. Combat/feel: `combat-design` + `game-feel` + `godot-animation`.
3. Biggest lever is the feedback loop: render a 60 fps video, look at the frames, adjust.
