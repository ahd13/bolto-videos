extends Node2D
## Impact sparks, ring, and gear burst. Drawn in world space.

var items: Array = []  # dicts
var gear_tex: Texture2D


func sparks(at: Vector2, dir: float, heavy: bool) -> void:
	var n := 9 if heavy else 6
	for i in range(n):
		var a := randf_range(-0.9, 0.9) + (0.0 if dir > 0 else PI)
		var sp := randf_range(380, 720) * (1.3 if heavy else 1.0)
		items.append({"k": "spark", "p": at, "v": Vector2.from_angle(a) * sp, "life": 0.0, "max": randf_range(0.10, 0.18)})
	items.append({"k": "ring", "p": at, "life": 0.0, "max": 0.18, "r": 46.0 if heavy else 30.0})


func cut(at: Vector2, dir: float) -> void:
	# a thin clean cut line across the enemy: composed, not flashy
	items.append({"k": "cutline", "p": at, "life": 0.0, "max": 0.14, "d": dir})


func clock(at: Vector2, big: bool) -> void:
	# Morrin's signature: every hit stamps a ticking clock face; the finisher is a big one with gears
	items.append({"k": "clock", "p": at, "life": 0.0, "max": 0.42 if big else 0.26, "r": 58.0 if big else 40.0, "big": big})
	var n := 9 if big else 4
	for i in range(n):
		var a := randf_range(-PI * 0.95, -PI * 0.05)
		items.append({"k": "gear", "p": at, "v": Vector2.from_angle(a) * randf_range(180, 520),
			"life": 0.0, "max": randf_range(0.5, 0.8), "rot": randf() * TAU, "spin": randf_range(-16, 16), "s": randf_range(0.22, 0.4)})


func burst(at: Vector2) -> void:
	for i in range(14):
		var a := randf_range(-PI, 0)
		items.append({"k": "gear", "p": at + Vector2(randf_range(-14, 14), randf_range(-10, 4)),
			"v": Vector2.from_angle(a) * randf_range(160, 430), "life": 0.0, "max": randf_range(0.7, 1.1),
			"rot": randf() * TAU, "spin": randf_range(-14, 14), "s": randf_range(0.35, 0.7)})
	items.append({"k": "ring", "p": at, "life": 0.0, "max": 0.3, "r": 80.0})
	items.append({"k": "puff", "p": at, "life": 0.0, "max": 0.35})


func shards(at: Vector2, dir: float, n := 14) -> void:
	for i in range(n):
		var a := randf_range(-1.1, 1.1) + (0.0 if dir > 0 else PI)
		items.append({"k": "shard", "p": at, "v": Vector2.from_angle(a) * randf_range(300, 900), "life": 0.0,
			"max": randf_range(0.15, 0.3), "rot": randf() * TAU, "s": randf_range(4, 9)})
	items.append({"k": "ring", "p": at, "life": 0.0, "max": 0.16, "r": 40.0})


func dust(at: Vector2, n := 8, spread := 1.0) -> void:
	for i in range(n):
		var a := randf_range(PI * 1.05, PI * 1.95)
		items.append({"k": "dust", "p": at + Vector2(randf_range(-20, 20) * spread, 0), "v": Vector2(cos(a) * randf_range(60, 220) * spread, sin(a) * randf_range(30, 120)),
			"life": 0.0, "max": randf_range(0.35, 0.6), "s": randf_range(8, 16)})


func _process(dt: float) -> void:
	for it in items:
		it["life"] += dt
		if it.has("v"):
			if it["k"] == "gear":
				it["v"].y += 1100.0 * dt
				it["rot"] += it["spin"] * dt
				if it["p"].y > 600.0 - 4.0 and it["v"].y > 0:
					it["v"].y *= -0.35
					it["v"].x *= 0.6
					it["spin"] *= 0.5
			elif it["k"] == "dust":
				it["v"] *= pow(0.05, dt)
			else:
				it["v"] *= pow(0.02, dt)
			it["p"] += it["v"] * dt
	items = items.filter(func(it): return it["life"] < it["max"])
	queue_redraw()


func _draw() -> void:
	for it in items:
		var u: float = it["life"] / it["max"]
		match it["k"]:
			"spark":
				var p: Vector2 = it["p"]
				var tail: Vector2 = p - it["v"] * 0.035
				draw_line(tail, p, Color(1, 0.97, 0.8, 1.0 - u), 3.0 * (1.0 - u) + 1.0, true)
			"cutline":
				var cc: Vector2 = it["p"]
				var fdir: float = it["d"]
				var fu: float = minf(u * 4.0, 1.0)
				var fa: float = 1.0 - pow(u, 1.6)
				# thick white flash at the contact point
				draw_circle(cc, 15.0 * (1.0 - u * 0.6), Color(1, 1, 1, fa))
				draw_circle(cc, 24.0 * fu * (1.0 - u), Color(1, 1, 1, fa * 0.35))
				# one long thin line through the enemy (slightly rising), like a clean cut
				var dd := Vector2(fdir, -0.22).normalized()
				var ln: float = 120.0 * fu
				draw_line(cc - dd * ln * 0.55, cc + dd * ln, Color(1, 1, 1, fa), 3.5 * (1.0 - u) + 1.0, true)
				draw_arc(cc, 20.0 + 26.0 * fu, 0, TAU, 32, Color(1.0, 0.85, 0.45, fa * 0.9), 1.6, true)
				# a few short spikes
				for sp in [-40.0, 40.0]:
					var sd := Vector2.from_angle(deg_to_rad(sp - 90.0)).rotated(0.0)
					draw_line(cc + sd * 12.0, cc + sd * (12.0 + 30.0 * fu), Color(1, 1, 1, fa), 2.2 * (1.0 - u) + 0.8, true)
			"clock":
				var cp: Vector2 = it["p"]
				var r: float = it["r"] * (0.55 + 0.45 * (1.0 - pow(1.0 - minf(u * 2.5, 1.0), 3.0)))
				var al: float = 1.0 - pow(u, 2.0)
				var gold := Color(1.0, 0.85, 0.45, al)
				draw_arc(cp, r, 0, TAU, 48, gold, 3.0, true)
				draw_arc(cp, r * 0.82, 0, TAU, 48, Color(0.6, 0.88, 1, al * 0.6), 2.0, true)
				for i in range(12):
					var an := TAU * i / 12.0 - PI * 0.5
					var d2 := Vector2.from_angle(an)
					draw_line(cp + d2 * r * (0.82 if i % 3 == 0 else 0.9), cp + d2 * r, gold, 3.0 if i % 3 == 0 else 2.0, true)
				var spin: float = u * (TAU * 1.5 if it["big"] else TAU * 0.75)
				draw_line(cp, cp + Vector2.from_angle(spin - PI * 0.5) * r * 0.75, Color(1, 1, 1, al), 3.0, true)
				draw_line(cp, cp + Vector2.from_angle(spin * 0.2 - PI * 0.5) * r * 0.5, gold, 4.0, true)
			"ring":
				draw_arc(it["p"], it["r"] * (0.4 + u), 0, TAU, 40, Color(0.6, 0.88, 1, 0.9 * (1.0 - u)), 4.0 * (1.0 - u) + 1.0, true)
			"shard":
				var p2: Vector2 = it["p"]
				var d: Vector2 = it["v"].normalized()
				var nrm := Vector2(-d.y, d.x)
				var sz: float = it["s"] * (1.0 - u)
				var sc := Color(1, 1, 1, 1.0 - u * 0.6)
				draw_primitive(PackedVector2Array([p2 + d * sz * 2.2, p2 + nrm * sz * 0.5, p2 - d * sz, p2 - nrm * sz * 0.5]), PackedColorArray([sc, sc, sc, sc]), PackedVector2Array())
			"dust":
				draw_circle(it["p"], it["s"] * (0.6 + u), Color(0.6, 0.7, 0.62, 0.35 * (1.0 - u)))
			"puff":
				draw_circle(it["p"], 50.0 * (0.5 + u), Color(1, 0.95, 0.85, 0.35 * (1.0 - u)))
			"gear":
				var a: float = clampf((1.0 - u) * 3.0, 0.0, 1.0)
				draw_set_transform(it["p"], it["rot"], Vector2.ONE * it["s"])
				draw_texture(gear_tex, -gear_tex.get_size() * 0.5, Color(1, 1, 1, a))
				draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
