extends Node2D

const GROUND := 600.0
var morrin: Node2D
var cam: Camera2D
var fx: Node2D
var beetles: Array = []
var shake := 0.0
var shake_dir := Vector2.ZERO
var hitstop := 0
var base_scale := 1.0
var close := false
var cam_x := 0.0

var steps := [
	["idle", 1.0], ["run_combo", 1700.0, 3], ["wait", 0.9],
	["run_to", 1550.0], ["wait", 0.5], ["slow", 0.5], ["run_combo", 2200.0, 3], ["wait", 0.5], ["slow", 1.0], ["wait", 1.0], ["end", 0],
]
var step_i := 0
var step_t := 0.0
var combo_left := 0


func _ready() -> void:
	close = "--close" in OS.get_cmdline_user_args()
	randomize()
	seed(3)
	_bg()
	morrin = preload("res://scripts/morrin.gd").new()
	morrin.position = Vector2(1150, GROUND)
	add_child(morrin)
	morrin.struck.connect(_on_struck)
	fx = preload("res://scripts/fx.gd").new()
	fx.z_as_relative = false
	fx.z_index = 40
	fx.gear_tex = morrin.load_tex("gear")
	add_child(fx)
	for x in [1830.0, 2330.0]:
		var b: Node2D = preload("res://scripts/beetle.gd").new()
		b.position = Vector2(x, GROUND)
		add_child(b)
		b.setup(morrin)
		beetles.append(b)
	cam = Camera2D.new()
	add_child(cam)
	cam.limit_left = 0
	cam.limit_right = 4200
	cam.limit_top = 0
	cam.limit_bottom = 720
	cam_x = morrin.position.x
	cam.zoom = Vector2(2.3, 2.3) if close else Vector2(1.25, 1.25)
	cam.make_current()


func _bg() -> void:
	var sky := Sprite2D.new()
	sky.texture = morrin_tex("sky")
	sky.centered = false
	var cl := CanvasLayer.new()
	cl.layer = -10
	add_child(cl)
	cl.add_child(sky)
	var far := Parallax2D.new()
	far.scroll_scale = Vector2(0.5, 1.0)
	far.z_index = -5
	add_child(far)
	var fs := Sprite2D.new()
	fs.texture = morrin_tex("far")
	fs.centered = false
	fs.position = Vector2(0, -30)
	far.add_child(fs)
	var st := Sprite2D.new()
	st.texture = morrin_tex("street")
	st.centered = false
	st.z_index = -2
	add_child(st)


func morrin_tex(n: String) -> Texture2D:
	return ImageTexture.create_from_image(Image.load_from_file(ProjectSettings.globalize_path("res://art/%s.png" % n)))


func sfx(n: String, db := 0.0, pitch := 1.0) -> void:
	var p := AudioStreamPlayer.new()
	p.stream = AudioStreamWAV.load_from_file(ProjectSettings.globalize_path("res://sfx/%s.wav" % n))
	p.volume_db = db
	p.pitch_scale = pitch * randf_range(0.97, 1.03)
	add_child(p)
	p.play()
	p.finished.connect(p.queue_free)


func _on_struck(idx: int, tip: Vector2) -> void:
	var f: int = morrin.facing
	for b in beetles:
		if b.dead:
			continue
		var reach: float = b.position.x - morrin.position.x
		if reach * f > -10.0 and absf(reach) < 175.0:
			var heavy := idx == 2
			var died: bool = b.hit(float(f), 2.0 if heavy else 1.0)
			var at := Vector2(b.position.x - f * 18.0, GROUND - 26.0)
			fx.sparks(at, float(f), heavy)
			sfx("hit_heavy" if heavy else "hit", -2.0)
			hitstop = 7 if heavy else 4
			shake = 0.16 if heavy else 0.1
			shake_dir = Vector2(f, 0.35)
			if died:
				b.dead = true
				b.visible = false
				fx.burst(Vector2(b.position.x, GROUND - 24.0))
				sfx("break", 0.0)
				hitstop = 9
				shake = 0.22


func _process(dt: float) -> void:
	# hitstop is counted in frames so it feels the same in slow motion
	if hitstop > 0:
		hitstop -= 1
		Engine.time_scale = 0.02
	else:
		Engine.time_scale = base_scale
	_demo(dt)
	# camera: smooth follow, slight look-ahead
	var look: float = 0.0 if close else morrin.facing * 110.0
	cam_x = lerpf(cam_x, morrin.position.x + look, 1.0 - pow(0.02, dt * (1.0 / max(Engine.time_scale, 0.05))))
	cam.position = Vector2(cam_x, GROUND - 70.0 if close else 382.0)
	if shake > 0.0:
		shake -= dt / max(Engine.time_scale, 0.05) * 0.5
		var a: float = clampf(shake * 40.0, 0.0, 6.0)
		cam.offset = shake_dir * randf_range(-a, a) + Vector2(randf_range(-1, 1), randf_range(-1, 1)) * a * 0.4
	else:
		cam.offset = Vector2.ZERO


func _demo(dt: float) -> void:
	if step_i >= steps.size():
		return
	var s: Array = steps[step_i]
	step_t += dt
	var done := false
	match s[0]:
		"idle", "wait":
			morrin.target_vx = 0.0
			done = step_t >= s[1]
		"run_to":
			var dx: float = s[1] - morrin.position.x
			if absf(dx) <= 30.0:
				morrin.target_vx = 0.0
				done = morrin.w_walk < 0.01
			else:
				morrin.target_vx = signf(dx) * morrin.RUN_SPEED
		"run_combo":
			# keep running and start swinging when the target is in reach
			if step_t < dt * 1.5:
				combo_left = s[2]
				morrin.reset_combo()
			var dx2: float = s[1] - morrin.position.x
			morrin.target_vx = signf(dx2) * morrin.RUN_SPEED if absf(dx2) > 30.0 else 0.0
			var near := 9999.0
			for b in beetles:
				if not b.dead:
					near = minf(near, absf(b.position.x - morrin.position.x))
			if combo_left > 0 and near < 200.0 and not morrin.attacking:
				morrin.attack()
				combo_left -= 1
			done = combo_left == 0 and not morrin.attacking and morrin.w_walk < 0.01
		"combo":
			if step_t < dt * 1.5:
				combo_left = s[1]
				morrin.reset_combo()
			if not morrin.attacking:
				if combo_left > 0:
					morrin.attack()
					combo_left -= 1
				else:
					done = true
		"slow":
			base_scale = s[1]
			done = true
		"end":
			get_tree().quit()
	if done:
		step_i += 1
		step_t = 0.0
