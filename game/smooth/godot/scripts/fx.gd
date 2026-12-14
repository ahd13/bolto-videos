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
