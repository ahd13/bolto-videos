extends Node2D
## Mini-boss arena: Morrin (autopilot) vs one Echo Forest mini-boss. Run with -- --boss=<kind>.

const G := 600.0
var morrin: Node2D
var boss: Node2D
var fx: Node2D
var cam: Camera2D
var hud: Node2D
var shake_t := 0.0
var shake_dir := Vector2.ZERO
var hitstop := 0
var kind := "owl"
var end_t := -1.0
var t := 0.0
var combo_left := 0
var ai_cool := 0.0
var mash := 0          # fox: first time he mashes (gets punished), then he learns
var m_hp := 5
var air_hits := 0


func _ready() -> void:
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--boss="):
			kind = a.substr(7)
	seed(11)
	var bg := Sprite2D.new()
	bg.texture = ImageTexture.create_from_image(Image.load_from_file(ProjectSettings.globalize_path("res://art/forest_bg.png")))
	bg.centered = false
	bg.z_index = -10
	add_child(bg)
	morrin = preload("res://scripts/morrin.gd").new()
	morrin.position = Vector2(260, G)
	add_child(morrin)
	morrin.struck.connect(_on_struck)
	fx = preload("res://scripts/fx.gd").new()
	fx.z_as_relative = false
	fx.z_index = 40
	add_child(fx)
	fx.gear_tex = morrin.load_tex("gear")
	boss = preload("res://scripts/boss.gd").new()
	add_child(boss)
	boss.setup(kind, self, morrin)
	cam = Camera2D.new()
	cam.position = Vector2(640, 413)
	cam.zoom = Vector2(1.35, 1.35)
	cam.limit_left = 0
	cam.limit_right = 1280
	cam.limit_top = 0
	cam.limit_bottom = 720
	add_child(cam)
	cam.make_current()
	hud = preload("res://scripts/arena_hud.gd").new()
	var cl := CanvasLayer.new()
	cl.layer = 5
	add_child(cl)
	cl.add_child(hud)
	hud.boss = boss


func sfx(n: String, db := 0.0, pitch := 1.0) -> void:
	var p := AudioStreamPlayer.new()
	p.stream = AudioStreamWAV.load_from_file(ProjectSettings.globalize_path("res://sfx/%s.wav" % n))
	p.volume_db = db
	p.pitch_scale = pitch * randf_range(0.97, 1.03)
	add_child(p)
	p.play()
	p.finished.connect(p.queue_free)


func shake(time: float, dir: Vector2) -> void:
	shake_t = maxf(shake_t, time)
	shake_dir = dir


func dash_fx(at: Vector2, dir: int) -> void:
	fx.sparks(at + Vector2(-dir * 20, -20), float(-dir), false)


func _on_struck(idx: int, tip: Vector2) -> void:
	var hc: Vector2 = boss.hurt_center()
	var mp: Vector2 = morrin.position + Vector2(0, -80)
	var f: int = morrin.facing
	var dx: float = hc.x - morrin.position.x
	var vtol: float = 130.0 + maxf(0.0, G - morrin.position.y) * 1.2
	var reach_ok: bool = dx * f > -20.0 and absf(dx) < 190.0 and absf(hc.y - mp.y) < vtol
	if kind == "tortoise" and not boss.vulnerable:
		# hitting the shell
		var bc: Vector2 = boss.body_center()
		reach_ok = (bc.x - morrin.position.x) * f > -20.0 and absf(bc.x - morrin.position.x) < 220.0
	if not reach_ok:
		return
	var heavy := idx == 2
	var r: String = boss.hit(f, heavy)
	if r == "block":
		fx.sparks(hc.lerp(mp, 0.4), float(-f), false)
		sfx("block", -2.0)
		hitstop = 3
		morrin.kb_v = -f * 160.0
		return
	if r == "none":
		return
	fx.sparks(hc + Vector2(-f * 20, 0), float(f), heavy)
	sfx("hit_heavy" if heavy else "hit", -2.0)
	hitstop = 7 if heavy else 4
	shake(0.14 if heavy else 0.09, Vector2(f, 0.3))
	if r == "dead":
		fx.burst(hc)
		sfx("break", 0.0)
		hitstop = 10
		shake(0.25, Vector2(0, 1))
		end_t = t


func _process(dt: float) -> void:
	t += dt
	if hitstop > 0:
		hitstop -= 1
		Engine.time_scale = 0.02
	else:
		Engine.time_scale = 1.0
	if boss.damages_morrin() and morrin.inv_t <= 0.0:
		var d: int = 1 if morrin.position.x > boss.body_center().x else -1
		morrin.hurt(d)
		m_hp = maxi(1, m_hp - 1)
		hud.m_hp = m_hp
		hitstop = 5
		shake(0.15, Vector2(d, 0.4))
	morrin.position.x = clampf(morrin.position.x, 60.0, 1220.0)
	_ai(dt)
	var mid: float = lerpf(morrin.position.x, boss.body_center().x, 0.4)
	cam.position.x = lerpf(cam.position.x, mid, 1.0 - pow(0.05, dt))
	if shake_t > 0.0:
		shake_t -= dt / maxf(Engine.time_scale, 0.05)
		var a: float = clampf(shake_t * 50.0, 0.0, 7.0)
		cam.offset = shake_dir * randf_range(-a, a) + Vector2(randf_range(-1, 1), randf_range(-1, 1)) * a * 0.3
	else:
		cam.offset = Vector2.ZERO
	if end_t >= 0.0 and t - end_t > 1.6:
		get_tree().quit()
	if t > 40.0:
		get_tree().quit()


# ---------------- Morrin autopilot (reads the boss like a good player would) ----------------
func go_to(x: float, tol := 12.0) -> bool:
	var dx: float = x - morrin.position.x
	if absf(dx) <= tol:
		morrin.target_vx = 0.0
		return true
	morrin.target_vx = signf(dx) * morrin.RUN_SPEED
	return false


func swing_at(x: float, n := 3) -> void:
	# get in reach then swing
	var side: float = signf(morrin.position.x - x) if morrin.position.x != x else -1.0
	var stand: float = x + side * 120.0
	if go_to(stand, 30.0) or absf(x - morrin.position.x) < 150.0:
		morrin.target_vx = 0.0
		if not morrin.attacking and not morrin.is_busy():
			morrin.face(1 if x > morrin.position.x else -1)
			if combo_left <= 0:
				combo_left = n
				morrin.reset_combo()
			morrin.attack()
			combo_left -= 1


func air_strike(x: float, hits := 2) -> void:
	# run in, jump, and swing in the air (up high, like he wants)
	var mx: float = morrin.position.x
	if not morrin.airborne:
		var side: float = signf(mx - x) if mx != x else -1.0
		if go_to(x + side * 105.0, 25.0) or absf(x - mx) < 125.0:
			morrin.target_vx = 0.0
			morrin.face(1 if x > mx else -1)
			morrin.jump()
			air_hits = hits
	else:
		morrin.target_vx = 0.0
		if air_hits > 0 and morrin.vy > -330.0 and not morrin.attacking:
			morrin.face(1 if x > mx else -1)
			if air_hits == hits:
				morrin.reset_combo()
			morrin.attack()
			air_hits -= 1


func _ai(dt: float) -> void:
	ai_cool -= dt
	if boss.dead or morrin.is_busy():
		if boss.dead:
			morrin.target_vx = 0.0
		return
	var bx: float = boss.position.x
	var mx: float = morrin.position.x
	var away: int = 1 if mx > bx else -1
	match kind:
		"owl":
			match boss.state:
				"landed":
					if boss.st < 0.6:
						air_strike(bx, 2)
					else:
						combo_left = 0
						morrin.target_vx = 0.0
				"tele", "tele2":
					combo_left = 0
					morrin.target_vx = 0.0
					if boss.st > (0.26 if boss.state == "tele" else 0.16) and ai_cool <= 0.0 and not morrin.attacking:
						var d: int = away if mx > 180.0 and mx < 1100.0 else (1 if mx < 640.0 else -1)
						morrin.dash(d)
						ai_cool = 0.45
				"swoop", "rebound":
					combo_left = 0
					morrin.target_vx = 0.0
				"hoot", "hoot_tele":
					combo_left = 0
					morrin.target_vx = 0.0
					for r in [boss.ring_r, boss.ring2_r]:
						var dist: float = absf(mx - bx)
						if r > 0.0 and dist - r < 95.0 and dist - r > 0.0 and not morrin.airborne:
							morrin.jump()
				"hover":
					# the owl hangs above him: jump and hit it up there
					if boss.st > 0.15 and boss.st < 0.6 and absf(bx - mx) < 220.0:
						air_strike(bx, 2)
					else:
						go_to(clampf(bx, 200.0, 1080.0), 90.0)
				_:
					combo_left = 0
					morrin.target_vx = 0.0
		"piper":
			var danger := false
			for n in boss.notes:
				if absf(n[0].x - mx) < 150.0 and signf(n[0].x - mx) == signf(bx - mx) and absf(n[0].y - (morrin.position.y - 75.0)) < 70.0:
					danger = true
			if danger and ai_cool <= 0.0 and not morrin.attacking:
				combo_left = 0
				morrin.dash(1 if bx > mx else -1)
				ai_cool = 0.4
			elif boss.alpha > 0.9 and boss.state in ["idle", "play"]:
				air_strike(bx, 2)
			else:
				combo_left = 0
				morrin.target_vx = 0.0
		"tortoise":
			var wave_near := false
			for w in boss.waves:
				if absf(w[0] - mx) < 110.0 and signf(mx - w[0]) == signf(w[1]):
					wave_near = true
			if wave_near and not morrin.airborne:
				morrin.jump()
			elif boss.state == "roar" and boss.st < 0.7:
				air_strike(boss.hurt_center().x, 2)
			else:
				combo_left = 0
				go_to(bx + away * 230.0, 40.0)
		"fox":
			match boss.state:
				"tele":
					combo_left = 0
					morrin.target_vx = 0.0
				"bite":
					if not morrin.airborne and absf(bx - mx) < 240.0:
						morrin.jump()
				"recover":
					if boss.hits_taken < 2:
						air_strike(boss.hurt_center().x, 2)
				"spin_tele":
					combo_left = 0
					if mash >= 1 and ai_cool <= 0.0:
						morrin.dash(away)
						ai_cool = 0.6
					mash += 1
				_:
					combo_left = 0
					morrin.target_vx = 0.0
		"stump":
			match boss.state:
				"echo":
					combo_left = 0
					if ai_cool <= 0.0 and boss.st > 0.12:
						var d2: int = 1 if mx < boss.lock_x else -1
						if mx < 220.0: d2 = 1
						if mx > 1060.0: d2 = -1
						if absf(mx - boss.lock_x) < 140.0:
							morrin.dash(-d2 if absf(mx - boss.lock_x) < 1.0 else (1 if mx > boss.lock_x else -1))
						ai_cool = 0.5
				"up":
					if boss.st > 0.05 and boss.st < 0.7:
						air_strike(bx, 2)
					else:
						combo_left = 0
						morrin.target_vx = 0.0
				_:
					combo_left = 0
					morrin.target_vx = 0.0
