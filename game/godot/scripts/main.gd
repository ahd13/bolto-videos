extends Node2D
## Builds the Dusk Town street, lights, player, enemies and HUD from code.

const GROUND := 156.0
const WORLD_W := 1100.0
const LAMPS := [151.0, 471.0, 791.0]
const CRATES := [Rect2(320, 140, 27, 16), Rect2(880, 140, 27, 16)]

var player: CharacterBody2D
var cam: Camera2D
var shake := 0.0
var shake_dir := Vector2.ZERO
var sounds := {}
var demo := false
var in_clock_moment := false
var clock_fx: Node2D

const DEMO_STEPS := [
	["run_to", 150.0], ["combo", 0.3, 3], ["wait", 0.4],
	["run_to", 382.0], ["wait_bat"], ["wait", 0.3],
	["run_to", 470.0], ["wait", 0.6], ["combo", 0.4, 2], ["pogo", "Shield"], ["wait", 0.3],
	["run_to", 600.0], ["dash_ember"], ["wait", 0.8], ["run_to", 682.0], ["combo", 0.3, 2], ["wait", 0.3],
	["run_to", 790.0], ["wait", 1.0], ["close_in"], ["combo", 0.28, 3], ["wait", 0.3], ["hold_spell", 0.75], ["wait", 0.6],
	["run_to", 960.0], ["close_in"], ["combo", 0.28, 1], ["wait", 0.35], ["tap_spell"], ["wait", 0.7], ["close_in"], ["combo", 0.28, 2], ["wait", 1.0],
]


func _ready() -> void:
	demo = "--demo" in OS.get_cmdline_user_args()
	_make_inputs()
	_make_background()
	_make_ground()
	_make_lights()
	player = preload("res://scripts/player.gd").new()
	player.position = Vector2(60, GROUND)
	player.demo = demo
	add_child(player)
	var spawns := [
		["Beetle", "res://scripts/beetle.gd", Vector2(205, GROUND)],
		["Bat", "res://scripts/bat.gd", Vector2(440, 96)],
		["Shield", "res://scripts/shieldbug.gd", Vector2(525, GROUND)],
		["Spitter", "res://scripts/spitter.gd", Vector2(705, GROUND)],
		["Beetle2", "res://scripts/beetle.gd", Vector2(835, GROUND)],
		["Beetle3", "res://scripts/beetle.gd", Vector2(1030, GROUND)],
	]
	for s in spawns:
		var en: Node2D = load(s[1]).new()
		en.name = s[0]
		en.position = s[2]
		en.target = player
		add_child(en)
	cam = Camera2D.new()
	cam.limit_left = 0
	cam.limit_right = int(WORLD_W)
	cam.limit_top = 0
	cam.limit_bottom = 180
	cam.position_smoothing_enabled = true
	cam.position_smoothing_speed = 8.0
	player.add_child(cam)
	cam.offset = Vector2(40, 0)
	var hud := preload("res://scripts/hud.gd").new()
	hud.player = player
	add_child(hud)


func _process(delta: float) -> void:
	if shake > 0.0:
		shake = max(0.0, shake - delta)
		var amp := 1.0 + shake * 8.0
		var jitter := Vector2(randf_range(-1, 1), randf_range(-1, 1)) * 0.6
		cam.offset = Vector2(40, 0) + ((shake_dir * randf_range(0.5, 1.0) * (1 if randf() < 0.6 else -1) + jitter) * amp).round()
	else:
		cam.offset = Vector2(40, 0)


func add_shake(t: float, dir := Vector2.ZERO) -> void:
	shake = max(shake, t)
	shake_dir = dir if dir != Vector2.ZERO else Vector2(1, 0.5)


## Play a sound effect with a little random pitch so repeats don't sound robotic.
func sfx(sound: String, volume_db := 0.0, pitch_spread := 0.06, pitch := 1.0) -> void:
	if not sounds.has(sound):
		sounds[sound] = load("res://sfx/%s.wav" % sound)
	var p := AudioStreamPlayer.new()
	p.stream = sounds[sound]
	p.volume_db = volume_db
	p.pitch_scale = pitch * (1.0 + randf_range(-pitch_spread, pitch_spread))
	add_child(p)
	p.play()
	p.finished.connect(p.queue_free)


func _make_inputs() -> void:
	var keys := {
		"left": [KEY_A, KEY_LEFT], "right": [KEY_D, KEY_RIGHT],
		"jump": [KEY_SPACE], "attack": [KEY_J, KEY_X], "spell": [KEY_K, KEY_C],
		"up": [KEY_W, KEY_UP], "down": [KEY_S, KEY_DOWN], "dash": [KEY_L, KEY_SHIFT],
	}
	for action in keys:
		if not InputMap.has_action(action):
			InputMap.add_action(action)
		for k in keys[action]:
			var e := InputEventKey.new()
			e.physical_keycode = k
			InputMap.action_add_event(action, e)


func _make_background() -> void:
	# sky stays fixed, the far town moves at half speed, the street is the world itself
	var sky_layer := Parallax2D.new()
	sky_layer.scroll_scale = Vector2(0, 0)
	var sky := Sprite2D.new()
	sky.texture = load("res://art/sky.png")
	sky.centered = false
	sky_layer.add_child(sky)
	add_child(sky_layer)
	var far_layer := Parallax2D.new()
	far_layer.scroll_scale = Vector2(0.5, 1)
	var far := Sprite2D.new()
	far.texture = load("res://art/far.png")
	far.centered = false
	far_layer.add_child(far)
	add_child(far_layer)
	var street := Sprite2D.new()
	street.texture = load("res://art/street.png")
	street.centered = false
	add_child(street)


func _make_ground() -> void:
	var body := StaticBody2D.new()
	var shapes := [Rect2(-50, GROUND, WORLD_W + 100, 40), Rect2(-20, -200, 20, 400), Rect2(WORLD_W, -200, 20, 400)]
	shapes.append_array(CRATES)
	for r in shapes:
		var cs := CollisionShape2D.new()
		var rect := RectangleShape2D.new()
		rect.size = r.size
		cs.shape = rect
		cs.position = r.position + r.size / 2
		body.add_child(cs)
	add_child(body)


func _make_lights() -> void:
	# darken the scene a little so real lights stand out
	var mod := CanvasModulate.new()
	mod.color = Color(0.80, 0.74, 0.88)
	add_child(mod)
	var tex: Texture2D = load("res://art/light.png")
	for x in LAMPS:
		var l := PointLight2D.new()
		l.texture = tex
		l.position = Vector2(x, GROUND - 70)
		l.color = Color(1.0, 0.78, 0.45)
		l.energy = 0.9
		l.texture_scale = 1.3
		add_child(l)


## The clock moment: a perfect dodge makes the clock in Morrin's eye tick and slows time for one second.
func clock_moment(at: Vector2) -> void:
	if in_clock_moment:
		return
	in_clock_moment = true
	sfx("clock", 0.0, 0.0)
	player.gain_motes_at(at + Vector2(0, -20), 2)
	Engine.time_scale = 0.3
	var layer := CanvasLayer.new()
	var tint := ColorRect.new()
	tint.color = Color(0.35, 0.65, 1.0, 0.0)
	tint.set_anchors_preset(Control.PRESET_FULL_RECT)
	tint.mouse_filter = Control.MOUSE_FILTER_IGNORE
	layer.add_child(tint)
	add_child(layer)
	clock_fx = preload("res://scripts/clock_ring.gd").new()
	clock_fx.global_position = at + Vector2(0, -18)
	add_child(clock_fx)
	var tw := create_tween().set_ignore_time_scale(true)
	tw.tween_property(tint, "color:a", 0.22, 0.08)
	tw.tween_interval(0.8)
	tw.tween_property(tint, "color:a", 0.0, 0.2)
	await get_tree().create_timer(1.0, true, false, true).timeout
	Engine.time_scale = 1.0
	in_clock_moment = false
	layer.queue_free()


## Rewind time (the heal): a warm old-photo tint, see-through copies of Morrin sliding back
## along where he just was, a golden clock ring, one loud tick.
func rewind_fx(history: Array, frame_tex: Texture2D, flip: bool, offset: Vector2) -> void:
	var layer := CanvasLayer.new()
	var tint := ColorRect.new()
	tint.color = Color(0.85, 0.6, 0.3, 0.0)
	tint.set_anchors_preset(Control.PRESET_FULL_RECT)
	tint.mouse_filter = Control.MOUSE_FILTER_IGNORE
	layer.add_child(tint)
	add_child(layer)
	var tw := create_tween()
	tw.tween_property(tint, "color:a", 0.28, 0.05)
	tw.tween_interval(0.2)
	tw.tween_property(tint, "color:a", 0.0, 0.25)
	tw.tween_callback(layer.queue_free)
	# ghosts: oldest positions appear last, so they seem to run backwards in time
	var n := 5
	for i in n:
		var idx := int(float(i + 1) / n * (history.size() - 1))
		var g := Sprite2D.new()
		g.texture = frame_tex
		g.centered = false
		g.offset = offset
		g.flip_h = flip
		g.global_position = history[idx]
		if history[0].distance_to(history[history.size() - 1]) < 6.0:
			g.global_position += Vector2((i + 1) * 4.0 * (1 if flip else -1), 0)   # standing still: ghosts slide back behind him
		g.modulate = Color(1.0, 0.85, 0.5, 0.0)
		add_child(g)
		var gt := g.create_tween()
		gt.tween_interval(i * 0.04)
		gt.tween_property(g, "modulate:a", 0.55, 0.04)
		gt.tween_property(g, "modulate:a", 0.0, 0.2)
		gt.tween_callback(g.queue_free)
	var ring := preload("res://scripts/clock_ring.gd").new()
	ring.gold = true
	ring.global_position = player.global_position + Vector2(0, -18)
	add_child(ring)
	sfx("clock", 0.0, 0.0, 0.8)
	sfx("heal", -2.0)
