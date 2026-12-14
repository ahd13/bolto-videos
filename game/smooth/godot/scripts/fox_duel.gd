extends Node2D
## Thorn Fox, built as a duelist: fast, mobile, always on the move.
## Moves: dash bite, pounce, thorn whirl, thorn throw, backflip evade. Staggers after enough hits.
## position = feet on the ground. Art faces RIGHT; face = +1 means facing LEFT.

const G := 600.0
var arena: Node
var m: Node2D
var body: Node2D
var parts := {}
var flashes: Array = []
var hp := 22
var max_hp := 22
var state := "intro"
var st := 0.0
var dead := false
var flash_t := 0.0
var sq := Vector2.ONE
var sqv := Vector2.ZERO
var t := 0.0
var k := 0.86
var face := 1.0
var moving := 0.0
var cyc := 0.0
var air := 0.0          # height above ground
var vx := 0.0
var lock_x := 0.0
var from_x := 0.0
var thorns: Array = []  # [pos, vel]
var trail: Array = []   # whirl ribbon samples
var stagger_dmg := 0
var kb := 0.0
var rng := RandomNumberGenerator.new()
var chain := 0
var vulnerable := true
var landed_t := -1.0


func setup(a: Node, morrin: Node2D) -> void:
	arena = a
	m = morrin
	rng.seed = 7
	body = Node2D.new()
	add_child(body)
	var o := Vector2(150, 270)
	parts.tail = _part("p_fox_tail", body, Vector2(106, 222), o, 4)
	parts.lf1 = _part("p_fox_legf", body, Vector2(124, 238), o, 5)
	parts.lf2 = _part("p_fox_legf", body, Vector2(192, 238), o, 5)
	parts.body = _part("p_fox_body", body, Vector2(150, 224), o, 6)
	parts.ln1 = _part("p_fox_legn", body, Vector2(136, 238), o, 7)
	parts.ln2 = _part("p_fox_legn", body, Vector2(204, 238), o, 7)
	parts.head = _part("p_fox_head", parts.body, Vector2(214, 212), Vector2(150, 224), 8)
	position = Vector2(1000, G)
	set_state("intro")


func _part(name: String, parent: Node2D, art_pos: Vector2, origin: Vector2, z: int) -> Node2D:
	var n := Node2D.new()
	n.position = art_pos - origin
	parent.add_child(n)
	for suffix in ["", "_flash"]:
		var s := Sprite2D.new()
		s.texture = m.load_tex(name + suffix)
		s.centered = false
		s.offset = -Vector2(m.piv[name][0], m.piv[name][1]) * 2.0
		s.scale = Vector2(0.5, 0.5)
		s.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
		s.z_as_relative = false
		s.z_index = z
		n.add_child(s)
		if suffix == "_flash":
			s.visible = false
			flashes.append(s)
	return n


func set_state(s: String) -> void:
	state = s
	st = 0.0


func enraged() -> bool:
	return hp <= max_hp / 2


func spd() -> float:
	return 1.22 if enraged() else 1.0


func center() -> Vector2:
	return position + Vector2(-10.0 * face, -40.0 - air)


func hurt_center() -> Vector2:
	return center()


func body_center() -> Vector2:
	return center()


func hit(dir: int, heavy: bool) -> String:
	if dead:
		return "none"
	if state == "evade":
		return "block"
	hp -= 1
	stagger_dmg += 1
	flash_t = 0.08
	sq = Vector2(1.14, 0.88)
	sqv = Vector2.ZERO
	kb = dir * (260.0 if heavy else 150.0)
	if hp <= 0:
		dead = true
		return "dead"
	if stagger_dmg >= 6 and state != "stagger":
		stagger_dmg = 0
		air = 0.0
		set_state("stagger")
		arena.sfx("break", -4.0, 1.4)
	return "hit"


func damages_morrin() -> bool:
	if dead:
		return false
	var mp: Vector2 = m.position + Vector2(0, -75)
	var c := center()
	match state:
		"dash":
			if mp.distance_to(c) < 60.0:
				return true
		"pounce":
			if mp.distance_to(c) < 58.0:
				return true
		"land":
			if st < 0.12 and absf(m.position.x - position.x) < 95.0 and m.position.y > G - 40.0:
				return true
		"whirl":
			if st > 0.08 and mp.distance_to(c + Vector2(0, -10)) < 118.0:
				return true
	for th in thorns:
		if mp.distance_to(th[0]) < 26.0:
			return true
	return false


func _choose() -> void:
	var dist: float = absf(m.position.x - position.x)
	var r: float = rng.randf()
	chain += 1
	if dist < 170.0:
		if r < 0.45: set_state("whirl_tele")
		elif r < 0.8: set_state("evade")
		else: set_state("dash_tele")
	elif dist < 460.0:
		if r < 0.4: set_state("dash_tele")
		elif r < 0.75: set_state("pounce_tele")
		else: set_state("throw_tele")
	else:
		if r < 0.5: set_state("throw_tele")
		else: set_state("dash_tele")


func _process(dt: float) -> void:
	t += dt
	st += dt
	flash_t -= dt
	for f in flashes:
		f.visible = flash_t > 0.0
	var acc := (Vector2.ONE - sq) * 420.0 - sqv * 16.0
	sqv += acc * dt
	sq += sqv * dt
	if absf(kb) > 1.0:
		position.x += kb * dt
		kb = move_toward(kb, 0.0, 1600.0 * dt)
	if dead:
		modulate.a = move_toward(modulate.a, 0.0, dt * 1.6)
		air = move_toward(air, 0.0, dt * 400.0)
		body.rotation = lerpf(body.rotation, PI * 0.5 * face, 0.08)
		_pose(dt, 0.0, 0.4)
		_apply()
		return
	var head_r := 0.0
	moving = 0.0
	match state:
		"intro":
			_face(m.position.x - position.x)
			head_r = -0.5 + sin(st * 18.0) * 0.08   # howl
			if st < 0.05:
				arena.sfx("clock", -2.0, 0.5)
			if st > 1.0:
				set_state("idle")
		"idle":
			_face(m.position.x - position.x)
			# keep moving: circle in and out at mid range, never stand still
			var side: float = signf(position.x - m.position.x) if position.x != m.position.x else 1.0
			var want: float = clampf(m.position.x + side * (260.0 + 80.0 * sin(t * 1.7)), 170.0, 1110.0)
			var before := position.x
			position.x = move_toward(position.x, want, 300.0 * spd() * dt)
			moving = clampf(absf(position.x - before) / (300.0 * dt + 0.001), 0.0, 1.0)
			if st > (0.32 if enraged() else 0.45):
				_choose()
		"dash_tele":
			_face(m.position.x - position.x)
			sq = Vector2(1.15, 0.84)
			head_r = 0.3
			if st > 0.26 / spd():
				var dirx: float = signf(m.position.x - position.x)
				lock_x = clampf(m.position.x + dirx * 160.0, 170.0, 1110.0)
				arena.sfx("dash", 0.0, 1.2)
				set_state("dash")
		"dash":
			position.x = move_toward(position.x, lock_x, 1350.0 * spd() * dt)
			moving = 1.0
			head_r = -0.25
			arena.fx_streak(center(), -face)
			if absf(position.x - lock_x) < 2.0:
				arena.dust(position, -face)
				set_state("skid")
		"skid":
			body.rotation = lerpf(body.rotation, 0.12 * face, 0.3)
			if st > 0.32:
				body.rotation = 0.0
				if enraged() and chain % 2 == 0:
					set_state("pounce_tele")
				else:
					set_state("idle")
		"pounce_tele":
			_face(m.position.x - position.x)
			sq = Vector2(1.18, 0.8)
			head_r = -0.3
			if st > 0.28 / spd():
				from_x = position.x
				lock_x = clampf(m.position.x, 170.0, 1110.0)
				arena.sfx("jump", -2.0, 0.8)
				set_state("pounce")
		"pounce":
			var dur: float = 0.58 / spd()
			var u: float = clampf(st / dur, 0.0, 1.0)
			position.x = lerpf(from_x, lock_x, u)
			air = sin(u * PI) * 210.0
			body.rotation = lerpf(-0.5, 0.6, u) * face
			if u >= 1.0:
				air = 0.0
				body.rotation = 0.0
				arena.dust(position, 0.0, 14)
				arena.shake(0.16, Vector2(0, 1))
				arena.sfx("hit_heavy", -2.0, 0.7)
				sq = Vector2(1.25, 0.75)
				set_state("land")
		"land":
			head_r = 0.3
			if st > 0.5:
				set_state("idle")
		"whirl_tele":
			parts.tail.modulate = Color(1.6, 1.6, 1.0)
			body.rotation = sin(st * 70.0) * 0.05
			if st > 0.32 / spd():
				parts.tail.modulate = Color.WHITE
				trail.clear()
				arena.sfx("swing_heavy", 0.0, 0.7)
				set_state("whirl")
		"whirl":
			air = minf(air + 300.0 * dt, 40.0)
			body.rotation += 26.0 * dt * -face
			if int(st * 10.0) != int((st - dt) * 10.0):
				arena.sfx("swing", -6.0, 0.8 + st)
			if st > 0.75:
				set_state("whirl_end")
		"whirl_end":
			air = move_toward(air, 0.0, 400.0 * dt)
			body.rotation = lerpf(body.rotation, 0.0, 0.3)
			if st > 0.4:
				body.rotation = 0.0
				set_state("idle")
		"throw_tele":
			_face(m.position.x - position.x)
			parts.tail.rotation = lerpf(parts.tail.rotation, -0.9, 0.3)
			if st > 0.24 / spd():
				var aim: Vector2 = (m.position + Vector2(0, -70) - center()).normalized()
				var n: int = 5 if enraged() else 3
				for i in range(n):
					var a: float = aim.angle() + (i - (n - 1) / 2.0) * 0.16
					thorns.append([center() + Vector2(30.0 * face, -30), Vector2.from_angle(a) * 720.0])
				arena.sfx("fire", -4.0, 1.4)
				set_state("throw")
		"throw":
			parts.tail.rotation = lerpf(parts.tail.rotation, 0.6, 0.4)
			if st > 0.3:
				set_state("idle")
		"evade":
			# backflip away
			var dur2: float = 0.42
			var u2: float = clampf(st / dur2, 0.0, 1.0)
			if st < 0.02:
				from_x = position.x
				lock_x = clampf(position.x + signf(position.x - m.position.x) * 240.0, 170.0, 1110.0)
				arena.sfx("jump", -4.0, 1.3)
			position.x = lerpf(from_x, lock_x, u2)
			air = sin(u2 * PI) * 120.0
			body.rotation = u2 * TAU * face
			if u2 >= 1.0:
				air = 0.0
				body.rotation = 0.0
				arena.dust(position, 0.0, 6)
				set_state("throw_tele" if rng.randf() < 0.6 else "idle")
		"stagger":
			head_r = 0.6
			body.rotation = lerpf(body.rotation, 0.15 * face, 0.2)
			air = 0.0
			if st > 1.6:
				body.rotation = 0.0
				set_state("evade")
	vulnerable = state != "evade"
	# thorn projectiles
	for th in thorns:
		th[0] += th[1] * dt
	thorns = thorns.filter(func(th): return th[0].x > -40.0 and th[0].x < 1320.0 and th[0].y < G + 10.0)
	# whirl ribbon
	if state == "whirl":
		for i in range(3):
			var a3: float = t * 20.0 + i * TAU / 3.0
			trail.append([center() + Vector2(0, -10) + Vector2.from_angle(a3) * 105.0, t, i])
	trail = trail.filter(func(p): return t - p[1] < 0.22)
	_pose(dt, moving, head_r)
	_apply()
	queue_redraw()


func _pose(dt: float, mv: float, head_r: float) -> void:
	cyc += dt * 17.0 * mv
	var a: float = sin(cyc) * 0.65 * mv
	var tuck: float = 0.9 if air > 20.0 else 0.0
	parts.ln1.rotation = lerpf(a, -0.9, tuck)
	parts.lf1.rotation = lerpf(-a, -0.7, tuck)
	parts.ln2.rotation = lerpf(-a * 0.8, 0.9, tuck)
	parts.lf2.rotation = lerpf(a * 0.8, 0.7, tuck)
	parts.body.position.y = -46.0 - absf(sin(cyc)) * 6.0 * mv
	if state != "throw_tele" and state != "throw":
		parts.tail.rotation = lerpf(parts.tail.rotation, sin(t * 6.0) * 0.15 + 0.25 * mv, 0.2)
	parts.head.rotation = lerpf(parts.head.rotation, head_r, 0.25)


func _apply() -> void:
	body.position.y = -air
	body.scale = Vector2(-face * sq.x, sq.y) * k


func _face(dx: float) -> void:
	face = -1.0 if dx > 0.0 else 1.0


func _draw() -> void:
	var o := -position
	# telegraph glints
	if state in ["dash_tele", "pounce_tele"]:
		var eye := center() + Vector2(-70.0 * face, -26) + o
		var r: float = 6.0 + st * 70.0
		draw_line(eye + Vector2(-r, 0), eye + Vector2(r, 0), Color(1, 0.5, 0.4, 0.9), 3.0, true)
		draw_line(eye + Vector2(0, -r * 0.5), eye + Vector2(0, r * 0.5), Color(1, 0.5, 0.4, 0.9), 3.0, true)
	# whirl ribbons: three thick thorn trails
	for i in range(3):
		var pts := PackedVector2Array()
		for p in trail:
			if p[2] == i:
				pts.append(p[0] + o)
		if pts.size() > 1:
			draw_polyline(pts, Color(0.75, 0.95, 0.55, 0.45), 14.0, true)
			draw_polyline(pts, Color(1, 1, 0.92, 0.95), 5.0, true)
	if state == "whirl_tele":
		draw_arc(center() + o + Vector2(0, -10), 110.0 * (st / 0.32), 0, TAU, 40, Color(0.8, 1, 0.6, 0.25), 3.0, true)
	# thorns
	for th in thorns:
		var p: Vector2 = th[0] + o
		var d: Vector2 = th[1].normalized()
		var nrm := Vector2(-d.y, d.x)
		draw_line(p - d * 46.0, p, Color(0.8, 1, 0.6, 0.35), 6.0, true)
		var tc := Color(0.92, 0.95, 0.6)
		draw_primitive(PackedVector2Array([p + d * 14.0, p + nrm * 4.0, p - d * 10.0, p - nrm * 4.0]), PackedColorArray([tc, tc, tc, tc]), PackedVector2Array())
		draw_polyline(PackedVector2Array([p + d * 14.0, p + nrm * 4.0, p - d * 10.0, p - nrm * 4.0, p + d * 14.0]), Color(0.1, 0.1, 0.08), 1.5, true)
	if state == "stagger":
		for i in range(3):
			var a4: float = t * 5.0 + i * TAU / 3.0
			var sp := center() + o + Vector2(0, -62) + Vector2(cos(a4) * 26.0, sin(a4) * 8.0)
			draw_circle(sp, 4.0, Color(1, 0.9, 0.5))
