extends Node2D
## Morrin vs the Thorn Fox, Hollow-Knight-style duel. Morrin is on autopilot (plays like a good player).

const G := 600.0
var morrin: Node2D
var fox: Node2D
var fx: Node2D
var cam: Camera2D
var hud: Node2D
var flash: ColorRect
var flash_a := 0.0
var shake_t := 0.0
var shake_dir := Vector2.ZERO
var hitstop := 0
var t := 0.0
var end_t := -1.0
var m_hp := 5
var ai_cool := 0.0
var air_hits := 0
var combo_left := 0
var pogo := false


func _ready() -> void:
	seed(5)
	var back := Sprite2D.new()
	back.texture = _tex("duel_back")
	back.centered = false
	back.z_index = -10
	add_child(back)
	morrin = preload("res://scripts/morrin.gd").new()
	morrin.position = Vector2(260, G)
	add_child(morrin)
	morrin.struck.connect(_on_struck)
	fox = preload("res://scripts/fox_duel.gd").new()
	add_child(fox)
	fox.setup(self, morrin)
	fx = preload("res://scripts/fx.gd").new()
	fx.z_as_relative = false
	fx.z_index = 40
	add_child(fx)
	fx.gear_tex = morrin.load_tex("gear")
	var front := Sprite2D.new()
	front.texture = _tex("duel_front")
	front.centered = false
	front.z_as_relative = false
	front.z_index = 60
	add_child(front)
	cam = Camera2D.new()
	cam.position = Vector2(640, 370)
	cam.zoom = Vector2(1.1, 1.1)
	add_child(cam)
	cam.make_current()
	var cl := CanvasLayer.new()
	cl.layer = 5
	add_child(cl)
	var vig := Sprite2D.new()
	vig.texture = _tex("duel_vignette")
	vig.centered = false
	cl.add_child(vig)
	flash = ColorRect.new()
	flash.size = Vector2(1280, 720)
	flash.color = Color(1, 1, 1, 0)
	cl.add_child(flash)
	hud = preload("res://scripts/arena_hud.gd").new()
	hud.boss = null
	cl.add_child(hud)


func _tex(n: String) -> Texture2D:
	return ImageTexture.create_from_image(Image.load_from_file(ProjectSettings.globalize_path("res://art/%s.png" % n)))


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


func dust(at: Vector2, _dir: float, n := 8) -> void:
	fx.dust(at, n)


func fx_streak(at: Vector2, dir: float) -> void:
	for i in range(2):
		fx.items.append({"k": "spark", "p": at + Vector2(randf_range(-30, 30), randf_range(-30, 30)), "v": Vector2(dir * 900.0, 0), "life": 0.0, "max": 0.12})


func dash_fx(at: Vector2, dir: int) -> void:
	fx.dust(at, 6)
	for i in range(4):
		fx.items.append({"k": "spark", "p": at + Vector2(0, randf_range(-140, -20)), "v": Vector2(-dir * 700.0, 0), "life": 0.0, "max": 0.14})


func _on_struck(idx: int, tip: Vector2) -> void:
	var hc: Vector2 = fox.center()
	var mp: Vector2 = morrin.position + Vector2(0, -80)
	var f: int = morrin.facing
	var ok := false
	if idx == 3:
		# down slash: fox must be below
		ok = absf(hc.x - morrin.position.x) < 95.0 and hc.y > morrin.position.y - 40.0 and hc.y - morrin.position.y < 105.0
	else:
		var dx: float = hc.x - morrin.position.x
		var vtol: float = 120.0 + maxf(0.0, G - morrin.position.y) * 1.2
		ok = dx * f > -20.0 and absf(dx) < 185.0 and absf(hc.y - mp.y) < vtol
	if not ok:
		return
	var r: String = fox.hit(f if idx != 3 else (1 if hc.x > morrin.position.x else -1), idx == 2)
	if r == "block" or r == "none":
		return
	var heavy := idx == 2
	fx.shards(hc, float(f) if idx != 3 else 0.0, 16 if heavy else 11)
	sfx("hit_heavy" if heavy else "hit", -1.0)
	hitstop = 6 if heavy else 4
	shake(0.12 if heavy else 0.08, Vector2(f, 0.3))
	morrin.kb_v = -f * 90.0   # small recoil like the nail
	if idx == 3:
		morrin.bounce()
		sfx("jump", -6.0, 1.3)
	if r == "dead":
		fx.burst(hc)
		fx.shards(hc, 0.0, 30)
		sfx("break", 0.0)
		hitstop = 14
		shake(0.3, Vector2(0, 1))
		flash_a = 0.6
		end_t = t


func _process(dt: float) -> void:
	t += dt
	if hitstop > 0:
		hitstop -= 1
		Engine.time_scale = 0.02
	else:
		Engine.time_scale = 1.0
	if fox.damages_morrin() and morrin.inv_t <= 0.0:
		var d: int = 1 if morrin.position.x > fox.center().x else -1
		morrin.hurt(d)
		m_hp = maxi(1, m_hp - 1)
		hud.m_hp = m_hp
		hitstop = 12            # the big freeze when he gets hit
		flash_a = 0.55
		shake(0.25, Vector2(d, 0.5))
		fx.shards(morrin.position + Vector2(0, -80), float(d), 18)
	morrin.position.x = clampf(morrin.position.x, 70.0, 1210.0)
	fox.position.x = clampf(fox.position.x, 170.0, 1110.0)
	_ai(dt)
	flash_a = maxf(0.0, flash_a - dt / maxf(Engine.time_scale, 0.05) * 2.5)
	flash.color = Color(1, 1, 1, flash_a)
	var follow: float = clampf((morrin.position.x + fox.position.x) * 0.5 - 640.0, -50.0, 50.0)
	cam.position.x = lerpf(cam.position.x, 640.0 + follow, 1.0 - pow(0.1, dt))
	if shake_t > 0.0:
		shake_t -= dt / maxf(Engine.time_scale, 0.05)
		var a: float = clampf(shake_t * 50.0, 0.0, 8.0)
		cam.offset = shake_dir * randf_range(-a, a) + Vector2(randf_range(-1, 1), randf_range(-1, 1)) * a * 0.3
	else:
		cam.offset = Vector2.ZERO
	if end_t >= 0.0 and t - end_t > 2.2:
		get_tree().quit()
	if t > 75.0:
		get_tree().quit()


# ---------------- Morrin autopilot ----------------
func go_to(x: float, tol := 12.0) -> bool:
	var dx: float = x - morrin.position.x
	if absf(dx) <= tol:
		morrin.target_vx = 0.0
		return true
	morrin.target_vx = signf(dx) * morrin.RUN_SPEED
	return false


func ground_combo(x: float, n := 3) -> void:
	var mx: float = morrin.position.x
	var side: float = signf(mx - x) if mx != x else -1.0
	if go_to(x + side * 115.0, 25.0) or absf(x - mx) < 140.0:
		morrin.target_vx = 0.0
		if not morrin.attacking and not morrin.airborne:
			morrin.face(1 if x > mx else -1)
			if combo_left <= 0:
				combo_left = n
				morrin.reset_combo()
			morrin.attack()
			combo_left -= 1


func air_strike(x: float, hits := 2) -> void:
	var mx: float = morrin.position.x
	if not morrin.airborne:
		var side: float = signf(mx - x) if mx != x else -1.0
		if go_to(x + side * 100.0, 25.0) or absf(x - mx) < 120.0:
			morrin.face(1 if x > mx else -1)
			morrin.jump()
			air_hits = hits
	else:
		morrin.target_vx = 0.0
		if air_hits > 0 and morrin.vy > -330.0 and not morrin.attacking:
			morrin.face(1 if x > mx else -1)
			morrin.attack()
			air_hits -= 1


func pogo_on(x: float) -> void:
	# jump over the fox and bounce on it with down slashes
	var mx: float = morrin.position.x
	if not morrin.airborne:
		if go_to(x - signf(x - mx) * 40.0, 50.0) or absf(x - mx) < 90.0:
			morrin.jump()
	else:
		morrin.target_vx = signf(x - mx) * morrin.RUN_SPEED if absf(x - mx) > 20.0 else 0.0
		var fox_top: float = fox.center().y - 30.0
		if morrin.vy > 0.0 and not morrin.attacking and absf(x - mx) < 80.0 and morrin.position.y > fox_top - 95.0:
			morrin.attack_down()


func _ai(dt: float) -> void:
	ai_cool -= dt
	if fox.dead:
		morrin.target_vx = 0.0
		return
	if morrin.is_busy():
		return
	var fxp: float = fox.position.x
	var mx: float = morrin.position.x
	var dist: float = absf(fxp - mx)
	var away: int = 1 if mx > fxp else -1
	if mx < 160.0: away = 1
	if mx > 1120.0: away = -1
	match fox.state:
		"dash_tele":
			combo_left = 0
			morrin.target_vx = 0.0
		"dash":
			# jump over the dash at the last moment
			if not morrin.airborne and dist < 230.0:
				morrin.jump()
				if randf() < 0.5:
					air_hits = 1
			elif morrin.airborne and air_hits > 0 and not morrin.attacking and dist < 90.0 and morrin.position.y > fox.center().y - 130.0:
				morrin.face(1 if fxp > mx else -1)
				morrin.attack_down()
				air_hits = 0
		"skid", "land", "throw":
			if fox.st < 0.28:
				if randf() < 0.012:
					air_strike(fxp, 2)
				else:
					ground_combo(fxp, 2)
			else:
				combo_left = 0
		"pounce_tele":
			combo_left = 0
			morrin.target_vx = 0.0
		"pounce":
			# get out from under the landing spot
			if ai_cool <= 0.0 and absf(fox.lock_x - mx) < 130.0 and fox.st > 0.2:
				var d2: int = 1 if mx > fox.lock_x else -1
				if mx < 170.0: d2 = 1
				if mx > 1110.0: d2 = -1
				morrin.dash(d2)
				ai_cool = 0.5
			else:
				morrin.target_vx = 0.0
		"whirl_tele", "whirl":
			combo_left = 0
			if dist < 200.0 and ai_cool <= 0.0:
				morrin.dash(away)
				ai_cool = 0.5
			else:
				go_to(fxp + away * 260.0, 40.0)
		"whirl_end":
			air_strike(fxp, 2)
		"throw_tele":
			combo_left = 0
			morrin.target_vx = 0.0
		"stagger":
			pogo_on(fxp)
		"evade":
			combo_left = 0
			go_to(fox.lock_x + signf(mx - fox.lock_x) * 140.0, 40.0)
		_:
			# pressure: close in and strike while the fox repositions
			if dist < 200.0 and ai_cool <= 0.0:
				if randf() < 0.5:
					air_strike(fxp, 2)
				else:
					ground_combo(fxp, 2)
			else:
				combo_left = 0
				go_to(fxp + signf(mx - fxp) * 150.0, 30.0)
	# thorns: jump or dash through when one is about to hit
	for th in fox.thorns:
		var tp: Vector2 = th[0]
		if absf(tp.x - mx) < 150.0 and signf(th[1].x) == signf(mx - tp.x) and ai_cool <= 0.0:
			if not morrin.airborne and randf() < 0.7:
				morrin.jump()
			else:
				morrin.dash(int(signf(tp.x - mx)))
			ai_cool = 0.4
			break
