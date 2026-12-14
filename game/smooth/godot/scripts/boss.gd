extends Node2D
## Echo Forest mini-bosses, built from cut-out parts. One script, five behaviours.
## position = feet on the ground (owl: body centre). Art faces RIGHT; face = +1 means facing LEFT.

const G := 600.0
var kind := "owl"
var arena: Node
var m: Node2D
var body: Node2D
var parts := {}
var flashes: Array = []
var hp := 10
var max_hp := 10
var state := "intro"
var st := 0.0
var vulnerable := false
var dead := false
var flash_t := 0.0
var sq := Vector2.ONE
var sqv := Vector2.ZERO
var t := 0.0
var cycle := 0
var chain := 0
var lock_x := 0.0
var hits_taken := 0
var ring_r := -1.0
var ring2_r := -1.0
var waves: Array = []
var notes: Array = []
var spikes: Array = []
var spot := 0
var alpha := 1.0
var k := 0.72
var face := 1.0
var puff := 1.0
var moving := 0.0
var cyc := 0.0


func setup(kd: String, a: Node, morrin: Node2D) -> void:
	kind = kd
	arena = a
	m = morrin
	k = {"owl": 0.7, "piper": 0.72, "tortoise": 0.72, "fox": 0.78, "stump": 0.72}[kind]
	body = Node2D.new()
	add_child(body)
	_build()
	set_state("intro")


func enraged() -> bool:
	return hp <= max_hp / 2


func spd() -> float:
	return 1.3 if enraged() else 1.0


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


func _build() -> void:
	match kind:
		"owl":
			var o := Vector2(150, 140)
			parts.farwing = _part("p_owl_farwing", body, Vector2(146, 116), o, 5)
			parts.tail = _part("p_owl_tail", body, Vector2(112, 160), o, 5)
			parts.body = _part("p_owl_body", body, Vector2(150, 140), o, 6)
			parts.head = _part("p_owl_head", body, Vector2(166, 112), o, 7)
			parts.wing = _part("p_owl_wing", body, Vector2(154, 124), o, 8)
		"fox":
			var o := Vector2(150, 270)
			parts.tail = _part("p_fox_tail", body, Vector2(106, 222), o, 4)
			parts.lf1 = _part("p_fox_legf", body, Vector2(124, 238), o, 5)
			parts.lf2 = _part("p_fox_legf", body, Vector2(192, 238), o, 5)
			parts.body = _part("p_fox_body", body, Vector2(150, 224), o, 6)
			parts.ln1 = _part("p_fox_legn", body, Vector2(136, 238), o, 7)
			parts.ln2 = _part("p_fox_legn", body, Vector2(204, 238), o, 7)
			parts.head = _part("p_fox_head", parts.body, Vector2(214, 212), Vector2(150, 224), 8)
		"tortoise":
			var o := Vector2(150, 270)
			parts.l1 = _part("p_tor_leg", body, Vector2(84, 228), o, 4)
			parts.l3 = _part("p_tor_leg", body, Vector2(182, 228), o, 4)
			parts.head = _part("p_tor_head", body, Vector2(246, 212), o, 5)
			parts.shell = _part("p_tor_shell", body, Vector2(150, 226), o, 6)
			parts.l2 = _part("p_tor_leg", body, Vector2(122, 230), o, 7)
			parts.l4 = _part("p_tor_leg", body, Vector2(214, 230), o, 7)
		"piper":
			var o := Vector2(150, 270)
			parts.body = _part("p_piper_body", body, Vector2(150, 270), o, 6)
			parts.head = _part("p_piper_head", parts.body, Vector2(150, 106), Vector2(150, 270), 7)
		"stump":
			var o := Vector2(150, 270)
			parts.r1 = _part("p_stump_root", body, Vector2(96, 270), o, 5)
			parts.r2 = _part("p_stump_root", body, Vector2(206, 270), o, 5)
			parts.r2.scale.x = -1.0
			parts.trunk = _part("p_stump_trunk", body, Vector2(150, 270), o, 6)


func set_state(s: String) -> void:
	state = s
	st = 0.0


func hurt_center() -> Vector2:
	match kind:
		"owl": return position
		"piper": return position + Vector2(0, -110)
		"tortoise": return position + Vector2(-80.0 * face, -42)
		"fox": return position + Vector2(-20.0 * face, -38)
		"stump": return position + Vector2(0, -70)
	return position


func body_center() -> Vector2:
	match kind:
		"tortoise": return position + Vector2(0, -60)
	return hurt_center()


func hit(dir: int, heavy: bool) -> String:
	if dead:
		return "none"
	if not vulnerable:
		sq = Vector2(0.97, 1.03)
		return "block"
	hp -= 1
	hits_taken += 1
	flash_t = 0.09
	sq = Vector2(1.16, 0.86)
	sqv = Vector2.ZERO
	position.x += dir * (14.0 if heavy else 7.0)
	if hp <= 0:
		dead = true
		vulnerable = false
		return "dead"
	return "hit"


func damages_morrin() -> bool:
	if dead or alpha < 0.5:
		return false
	var mp: Vector2 = m.position + Vector2(0, -75)
	var on_ground: bool = m.position.y > G - 30.0
	match kind:
		"owl":
			if state == "swoop" and mp.distance_to(position) < 62.0:
				return true
			for r in [ring_r, ring2_r]:
				if r > 0.0 and on_ground and absf(m.position.x - position.x) > r - 18.0 and absf(m.position.x - position.x) < r + 18.0:
					return true
		"piper":
			for n in notes:
				if mp.distance_to(n[0]) < 30.0:
					return true
		"tortoise":
			for w in waves:
				if on_ground and absf(m.position.x - w[0]) < 20.0:
					return true
			if absf(m.position.x - position.x) < 80.0 and m.position.y > G - 50.0:
				return true
		"fox":
			if state == "bite" and mp.distance_to(position + Vector2(-30.0 * face, -40)) < 62.0:
				return true
			if state == "spin" and st > 0.12 and mp.distance_to(position + Vector2(0, -40)) < 100.0:
				return true
		"stump":
			for s in spikes:
				if t - s[1] > 0.0 and t - s[1] < 0.35 and absf(m.position.x - s[0]) < 30.0 and m.position.y > G - 70.0:
					return true
	return false


func _process(dt: float) -> void:
	t += dt
	st += dt
	flash_t -= dt
	for f in flashes:
		f.visible = flash_t > 0.0
	var acc := (Vector2.ONE - sq) * 380.0 - sqv * 16.0
	sqv += acc * dt
	sq += sqv * dt
	if dead:
		modulate.a = move_toward(modulate.a, 0.0, dt * 2.0)
		body.rotation += dt * 0.6 * face
		return
	match kind:
		"owl": _owl(dt)
		"piper": _piper(dt)
		"tortoise": _tortoise(dt)
		"fox": _fox(dt)
		"stump": _stump(dt)
	if state != "hoot_tele":
		puff = move_toward(puff, 1.0, dt * 3.0)
	body.scale = Vector2(-face * sq.x * puff, sq.y * puff) * k
	modulate.a = alpha
	queue_redraw()


func _face(dx: float) -> void:
	face = -1.0 if dx > 0.0 else 1.0


# ---------------- OWL ----------------
func _owl(dt: float) -> void:
	vulnerable = state in ["landed", "hover", "hoot_tele"]
	var flap_spd := 9.0
	var fold := 0.0
	match state:
		"intro":
			position = Vector2(1000, G - 230)
			set_state("hover")
		"hover":
			var side: float = 1.0 if cycle % 2 == 0 else -1.0
			var goal := Vector2(clampf(m.position.x + 140.0 * side, 160.0, 1120.0), G - 205.0 + sin(t * 3.0) * 14.0)
			position = position.lerp(goal, 1.0 - pow(0.05, dt))
			body.rotation = lerpf(body.rotation, 0.0, 0.1)
			_face(m.position.x - position.x)
			if st > 0.85 / spd():
				chain = 0
				set_state("hoot_tele" if cycle % 3 == 2 else "tele")
		"tele":
			position.y -= 50.0 * dt
			body.rotation = lerpf(body.rotation, -0.3, 0.15)
			flap_spd = 18.0
			if st > 0.38 / spd():
				lock_x = m.position.x
				arena.sfx("dash", -2.0, 0.7)
				set_state("swoop")
		"swoop":
			var target := Vector2(lock_x, G - 40.0)
			position = position.move_toward(target, 1050.0 * spd() * dt)
			body.rotation = lerpf(body.rotation, 0.45, 0.25)
			fold = 1.0
			if position.distance_to(target) < 2.0:
				chain += 1
				arena.shake(0.1, Vector2(0, 1))
				arena.sfx("block", -3.0, 0.7)
				if chain < (3 if enraged() else 2):
					set_state("rebound")
				else:
					set_state("landed")
		"rebound":
			var side2: float = signf(position.x - m.position.x) if position.x != m.position.x else 1.0
			position += Vector2(side2 * 380.0, -560.0) * dt
			position.x = clampf(position.x, 120.0, 1160.0)
			_face(m.position.x - position.x)
			body.rotation = lerpf(body.rotation, -0.2, 0.2)
			flap_spd = 16.0
			if st > 0.36:
				set_state("tele2")
		"tele2":
			flap_spd = 18.0
			if st > 0.26 / spd():
				lock_x = m.position.x
				arena.sfx("dash", -2.0, 0.8)
				set_state("swoop")
		"landed":
			body.rotation = lerpf(body.rotation, 0.1, 0.2)
			fold = 0.7
			if st > 0.8:
				cycle += 1
				set_state("hover")
		"hoot_tele":
			puff = 1.0 + st * 0.35
			flap_spd = 4.0
			if st > 0.4:
				ring_r = 10.0
				ring2_r = -160.0 if enraged() else -9999.0
				arena.sfx("clock", 0.0, 0.6)
				set_state("hoot")
		"hoot":
			ring_r += 620.0 * dt
			ring2_r += 620.0 * dt
			if ring_r > 520.0 and (ring2_r > 520.0 or ring2_r < -1000.0):
				ring_r = -1.0
				ring2_r = -1.0
				cycle += 1
				set_state("hover")
	var flap: float = sin(t * flap_spd)
	parts.wing.rotation = lerpf(-0.15 + 0.55 * flap, 0.35, fold)
	parts.farwing.rotation = lerpf(-0.1 + 0.5 * sin(t * flap_spd - 0.5), 0.3, fold)
	parts.tail.rotation = 0.08 * sin(t * 4.0)
	parts.head.rotation = 0.05 * sin(t * 2.3) - (0.25 if state in ["tele", "tele2"] else 0.0)


# ---------------- PIPER ----------------
func _piper(dt: float) -> void:
	vulnerable = state in ["idle", "play"] and alpha > 0.9
	var spots := [1010.0, 720.0, 420.0]
	match state:
		"intro":
			position = Vector2(spots[0], G)
			set_state("idle")
		"idle":
			_face(m.position.x - position.x)
			if hits_taken >= 2:
				hits_taken = 0
				set_state("hide")
			elif st > 0.45:
				set_state("play")
		"play":
			var count: int = 7 if enraged() else 5
			var iv: float = 0.24
			var n_before: int = int((st - dt) / iv)
			var n_now: int = int(st / iv)
			if n_now != n_before and n_now <= count:
				var high: bool = enraged() and n_now % 2 == 0
				notes.append([position + Vector2(-50.0 * face, -130.0), t, face, high, float(cycle % 2)])
				arena.sfx("mote", -5.0, 1.3 + n_now * 0.1)
			if hits_taken >= 2:
				hits_taken = 0
				set_state("hide")
			elif st > iv * count + 0.35:
				cycle += 1
				set_state("idle")
		"hide":
			alpha = move_toward(alpha, 0.0, dt * 5.0)
			if alpha <= 0.0:
				var choices: Array = []
				for i in range(spots.size()):
					if i != spot and absf(spots[i] - m.position.x) > 220.0:
						choices.append(i)
				spot = choices[cycle % choices.size()] if choices.size() > 0 else (spot + 1) % spots.size()
				position.x = spots[spot]
				_face(m.position.x - position.x)
				set_state("appear")
		"appear":
			alpha = move_toward(alpha, 1.0, dt * 5.0)
			if alpha >= 1.0:
				set_state("play")
	for n in notes:
		var age: float = t - n[1]
		n[0].x += -n[2] * 500.0 * spd() * dt
		var base: float = G - 190.0 if n[3] else G - 95.0
		n[0].y = lerpf(n[0].y, base + sin(age * 8.0 + n[4] * PI) * 38.0, clampf(age * 6.0, 0.0, 1.0))
	notes = notes.filter(func(n): return n[0].x > -40.0 and n[0].x < 1320.0)
	parts.body.rotation = sin(t * 2.0) * 0.03
	parts.head.rotation = (sin(t * 12.0) * 0.07) if state == "play" else sin(t * 2.5) * 0.04


# ---------------- TORTOISE ----------------
func _tortoise(dt: float) -> void:
	vulnerable = state == "roar"
	moving = 0.0
	var head_out := 0.0
	match state:
		"intro":
			position = Vector2(1040, G)
			set_state("walk")
		"walk":
			_face(m.position.x - position.x)
			position.x += signf(m.position.x - position.x) * 62.0 * spd() * dt
			moving = 1.0
			if st > 1.0 / spd():
				set_state("roar" if cycle % 3 == 2 else "stomp_tele")
		"stomp_tele":
			body.rotation = lerpf(body.rotation, 0.1 * face, 0.15)
			if st > 0.42 / spd():
				body.rotation = -0.03 * face
				arena.shake(0.18, Vector2(0, 1))
				arena.sfx("hit_heavy", 0.0, 0.6)
				var fx0: float = position.x - 90.0 * face
				waves.append([fx0, -1.0])
				waves.append([fx0, 1.0])
				chain += 1
				if enraged() and chain < 2:
					set_state("stomp_tele")
				else:
					chain = 0
					cycle += 1
					set_state("walk")
		"roar":
			head_out = 1.0
			if st < 0.05:
				arena.sfx("clock", -2.0, 0.45)
			if st > 0.95:
				cycle += 1
				set_state("walk")
	if state != "stomp_tele":
		body.rotation = lerpf(body.rotation, 0.0, 0.1)
	for w in waves:
		w[0] += w[1] * 560.0 * spd() * dt
	waves = waves.filter(func(w): return w[0] > -40.0 and w[0] < 1320.0)
	cyc += dt * 6.0 * moving
	var s1: float = sin(cyc) * 0.28 * moving
	parts.l1.rotation = s1
	parts.l4.rotation = s1
	parts.l2.rotation = -s1
	parts.l3.rotation = -s1
	parts.shell.position.y = -44.0 + absf(sin(cyc)) * -3.0 * moving
	parts.head.position.x = lerpf(parts.head.position.x, 96.0 + 24.0 * head_out, 0.15)
	parts.head.rotation = lerpf(parts.head.rotation, -0.25 * head_out + sin(t * 30.0) * 0.05 * head_out, 0.2)


# ---------------- FOX ----------------
func _fox(dt: float) -> void:
	vulnerable = state == "recover"
	moving = 0.0
	var head_r := 0.0
	match state:
		"intro":
			position = Vector2(1000, G)
			set_state("stalk")
		"stalk":
			_face(m.position.x - position.x)
			var side: float = signf(position.x - m.position.x) if position.x != m.position.x else 1.0
			var want: float = clampf(m.position.x + 300.0 * side, 140.0, 1140.0)
			var before: float = position.x
			position.x = move_toward(position.x, want, 260.0 * dt)
			moving = clampf(absf(position.x - before) / (260.0 * dt + 0.001), 0.0, 1.0)
			if st > 0.6 / spd():
				chain = 0
				set_state("feint" if cycle % 3 == 1 else "tele")
		"feint":
			body.position.x = sin(st / 0.4 * PI) * -36.0 * face
			if st > 0.4:
				body.position.x = 0.0
				cycle += 1
				set_state("tele")
		"tele":
			_face(m.position.x - position.x)
			sq = Vector2(1.12, 0.86)
			head_r = 0.25
			if st > (0.3 if chain == 0 else 0.18) / spd():
				lock_x = clampf(m.position.x + 70.0 * signf(m.position.x - position.x), 80.0, 1200.0)
				arena.sfx("dash", -2.0, 1.3)
				set_state("bite")
		"bite":
			position.x = move_toward(position.x, lock_x, 1250.0 * spd() * dt)
			body.position.y = -sin(clampf(st / 0.28, 0.0, 1.0) * PI) * 24.0
			moving = 1.0
			head_r = -0.3
			if absf(position.x - lock_x) < 2.0:
				body.position.y = 0.0
				chain += 1
				if chain < (3 if enraged() else 2):
					set_state("tele")
				else:
					hits_taken = 0
					set_state("recover")
		"recover":
			head_r = 0.35
			if hits_taken >= 2:
				set_state("spin_tele")
			elif st > 0.7:
				cycle += 1
				set_state("stalk")
		"spin_tele":
			body.rotation = sin(st * 60.0) * 0.06
			if st > 0.2:
				arena.sfx("swing_heavy", 0.0, 0.7)
				set_state("spin")
		"spin":
			body.rotation += 24.0 * dt
			body.position.y = -24.0
			if st > 0.6:
				body.rotation = 0.0
				body.position.y = 0.0
				hits_taken = 0
				cycle += 1
				set_state("stalk")
	cyc += dt * 16.0 * moving
	var a: float = sin(cyc) * 0.6 * moving
	parts.ln1.rotation = a
	parts.lf1.rotation = -a
	parts.ln2.rotation = -a * 0.8
	parts.lf2.rotation = a * 0.8
	parts.body.position.y = -46.0 - absf(sin(cyc)) * 5.0 * moving
	parts.tail.rotation = sin(t * 5.0) * 0.12 + 0.2 * moving
	parts.head.rotation = lerpf(parts.head.rotation, head_r, 0.25)


# ---------------- STUMP ----------------
func _stump(dt: float) -> void:
	vulnerable = state == "up"
	match state:
		"intro":
			position = Vector2(900, G)
			alpha = 0.0
			set_state("under")
		"under":
			alpha = 0.0
			if st > (0.6 if chain == 0 else 0.25):
				lock_x = clampf(m.position.x, 140.0, 1140.0)
				position.x = lock_x
				arena.sfx("clock", -6.0, 0.5)
				set_state("echo")
		"echo":
			if st > (0.55 if chain == 0 else 0.42) / spd():
				spikes = []
				for i in range(5):
					var off: float = [0.0, -60.0, 60.0, -120.0, 120.0][i]
					spikes.append([lock_x + off, t + [0.0, 0.07, 0.07, 0.14, 0.14][i]])
				arena.shake(0.18, Vector2(0, 1))
				arena.sfx("break", -2.0, 0.6)
				alpha = 1.0
				set_state("burst")
		"burst":
			body.position.y = (1.0 - clampf(st / 0.22, 0.0, 1.0)) * 120.0
			if st > 0.3:
				chain += 1
				if enraged() and chain < 2:
					set_state("burrow")
				else:
					set_state("up")
		"up":
			body.position.y = 0.0
			if st > 0.9:
				chain = 0
				set_state("burrow")
		"burrow":
			body.position.y = clampf(st / 0.3, 0.0, 1.0) * 130.0
			if st > 0.32:
				alpha = 0.0
				spikes = []
				body.position.y = 0.0
				set_state("under")
	parts.r1.rotation = sin(t * 3.0) * 0.08
	parts.r2.rotation = sin(t * 3.0 + 1.0) * 0.08
	parts.trunk.rotation = sin(t * 1.7) * 0.015


func _draw() -> void:
	var o := -position
	match kind:
		"owl":
			for r in [ring_r, ring2_r]:
				if r > 0.0:
					var gy: float = G - position.y
					for sgn in [-1.0, 1.0]:
						var x: float = sgn * r
						draw_line(Vector2(x, gy - 70), Vector2(x, gy), Color(0.6, 0.95, 1.0, 0.75), 6.0, true)
						draw_line(Vector2(x - sgn * 14.0, gy - 50), Vector2(x - sgn * 14.0, gy), Color(0.6, 0.95, 1.0, 0.3), 3.0, true)
			if state in ["tele", "tele2"]:
				draw_circle(Vector2(-26.0 * face, -26), 8.0 + st * 40.0, Color(1, 0.8, 0.3, 0.3))
		"piper":
			for n in notes:
				var p: Vector2 = n[0] + o
				draw_circle(p, 15.0, Color(0.55, 0.92, 1.0, 0.25))
				draw_circle(p, 7.0, Color(0.9, 0.98, 1.0, 1.0))
				draw_line(p + Vector2(6, 0), p + Vector2(6, -18), Color(0.9, 0.98, 1.0), 3.0, true)
				draw_line(p + Vector2(6, -18), p + Vector2(12, -13), Color(0.9, 0.98, 1.0), 3.0, true)
		"tortoise":
			for w in waves:
				var x: float = w[0] - position.x
				var pts := PackedVector2Array([Vector2(x - 24 * w[1], 0), Vector2(x - 4 * w[1], -38), Vector2(x + 10 * w[1], 0)])
				draw_colored_polygon(pts, Color(0.75, 0.62, 0.4, 0.95))
				draw_polyline(pts, Color(0.1, 0.08, 0.1), 2.5, true)
			if state == "stomp_tele":
				draw_circle(Vector2(-90.0 * face, -6), 6.0 + st * 50.0, Color(1, 0.8, 0.4, 0.22))
		"fox":
			if state == "spin":
				draw_arc(Vector2(0, -40), 96.0, 0, TAU, 48, Color(0.85, 0.9, 0.5, 0.55), 7.0, true)
				for i in range(10):
					var a2: float = t * 24.0 + i * TAU / 10.0
					draw_line(Vector2(0, -40) + Vector2.from_angle(a2) * 78.0, Vector2(0, -40) + Vector2.from_angle(a2) * 104.0, Color(0.9, 0.95, 0.6), 4.0, true)
			if state == "tele":
				draw_circle(Vector2(-58.0 * face, -56), 6.0 + st * 40.0, Color(1, 0.35, 0.3, 0.3))
		"stump":
			if state == "echo":
				for i in range(3):
					var r: float = fposmod(st * 300.0 + i * 50.0, 150.0)
					draw_arc(Vector2.ZERO, r, PI, TAU, 40, Color(0.6, 0.95, 1.0, 0.85 * (1.0 - r / 150.0)), 4.0, true)
				draw_rect(Rect2(-130, -3, 260, 5), Color(0.3, 0.2, 0.15, 0.55))
			var tex: Texture2D = m.load_tex("b_spike")
			var pv: Vector2 = Vector2(m.piv["b_spike"][0], m.piv["b_spike"][1])
			for s in spikes:
				var age: float = t - s[1]
				if age < 0.0:
					continue
				var grow: float = clampf(age / 0.1, 0.0, 1.0) * (1.0 - clampf((age - 0.5) / 0.25, 0.0, 1.0))
				if grow <= 0.0:
					continue
				draw_set_transform(Vector2(s[0] - position.x, 0), 0.0, Vector2(0.4, 0.4 * grow))
				draw_texture(tex, -pv * 2.0)
				draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
