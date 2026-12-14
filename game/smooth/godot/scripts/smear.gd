extends Node2D
## Filled crescent smear following the real blade path: thick middle, sharp ends,
## white core, blue edge. Fades and shrinks after the swing.

var samples: Array = []   # [shoulder, tip, grip]
var active := false
var swing: Array = [0.0, 0.0]
var t_end := 0.0
var fade := 1.0
var thrust := false
var down := false
var life := 0.0


func start(idx: int, a: Dictionary) -> void:
	samples.clear()
	swing = a["swing"]
	thrust = idx == 2
	down = idx == 3
	active = true
	fade = 1.0
	life = 0.0


func track(t: float, sh: Vector2, tip: Vector2, grip: Vector2) -> void:
	if t >= swing[0] - 0.01 and t <= swing[1] + 0.012:
		samples.append([sh, tip, grip])


func _process(dt: float) -> void:
	if not active:
		return
	life += dt
	var since_end: float = life - swing[1] - 0.012
	if since_end > 0.0:
		fade = 1.0 - since_end / 0.16
		if fade <= 0.0:
			active = false
			samples.clear()
	queue_redraw()


func _dense() -> Array:
	# interpolate in polar coords around the shoulder for a smooth arc
	var out: Array = []
	for i in range(samples.size() - 1):
		var a: Array = samples[i]
		var b: Array = samples[i + 1]
		for k in range(8):
			var u: float = k / 8.0
			var sh: Vector2 = a[0].lerp(b[0], u)
			var ta: Vector2 = a[1] - a[0]
			var tb: Vector2 = b[1] - b[0]
			var ga: Vector2 = a[2] - a[0]
			var gb: Vector2 = b[2] - b[0]
			var ang: float = lerp_angle(ta.angle(), tb.angle(), u)
			var tip: Vector2 = sh + Vector2.from_angle(ang) * lerpf(ta.length(), tb.length(), u)
			var gang: float = lerp_angle(ga.angle(), gb.angle(), u)
			var grip: Vector2 = sh + Vector2.from_angle(gang) * lerpf(ga.length(), gb.length(), u)
			out.append([tip, grip])
	if samples.size() > 0:
		var l: Array = samples[-1]
		out.append([l[1], l[2]])
	return out


func _draw() -> void:
	if not active:
		return
	if down:
		_draw_down()
		return
	if samples.size() < 2:
		return
	if thrust:
		_draw_thrust()
		return
	if down:
		_draw_down()
		return
	var pts := _dense()
	var n := pts.size()
	# shrink from the tail while fading
	var cut: int = int((1.0 - fade) * n * 0.85)
	var outer := PackedVector2Array()
	var inner := PackedVector2Array()
	var core_o := PackedVector2Array()
	var core_i := PackedVector2Array()
	for i in range(cut, n):
		var s: float = float(i - cut) / max(1, n - 1 - cut)
		var prof: float = pow(sin(PI * s), 0.7)
		var tip: Vector2 = pts[i][0]
		var grip: Vector2 = pts[i][1]
		var span: Vector2 = grip - tip
		var thick: float = (0.85 if thrust else 0.62) * prof * fade
		outer.append(tip + (tip - grip).normalized() * 3.0 * prof)
		inner.append(tip + span * thick)
		core_o.append(tip + span * 0.06 * prof)
		core_i.append(tip + span * thick * 0.55)
	var blue := Color(0.45, 0.82, 1.0, 0.85 * fade)
	var white := Color(1.0, 1.0, 1.0, 0.95 * fade)
	_strip(outer, inner, blue)
	_strip(core_o, core_i, white)


func _strip(a: PackedVector2Array, b: PackedVector2Array, col: Color) -> void:
	for i in range(a.size() - 1):
		var q := PackedVector2Array([a[i], a[i + 1], b[i + 1], b[i]])
		draw_primitive(q, PackedColorArray([col, col, col, col]), PackedVector2Array())


func _draw_thrust() -> void:
	var l: Array = samples[-1]
	var sh: Vector2 = l[0]
	var tip: Vector2 = l[1]
	var dir: Vector2 = (tip - sh).normalized()
	var nrm := Vector2(-dir.y, dir.x)
	var a: Vector2 = sh + dir * 10.0
	var b: Vector2 = tip + dir * (34.0 * fade + 8.0)
	var mid: Vector2 = a.lerp(b, 0.62)
	var w: float = 15.0 * fade
	var blue := Color(0.45, 0.82, 1.0, 0.85 * fade)
	var white := Color(1, 1, 1, 0.95 * fade)
	draw_primitive(PackedVector2Array([a, mid + nrm * w, b, mid - nrm * w]), PackedColorArray([blue, blue, blue, blue]), PackedVector2Array())
	var a2: Vector2 = a.lerp(b, 0.2)
	draw_primitive(PackedVector2Array([a2, mid + nrm * w * 0.4, b - dir * 4.0, mid - nrm * w * 0.4]), PackedColorArray([white, white, white, white]), PackedVector2Array())
	for k in [-1.0, 1.0]:
		var o: Vector2 = nrm * k * (w + 6.0)
		draw_line(a.lerp(b, 0.35) + o, a.lerp(b, 0.85) + o, Color(0.7, 0.92, 1, 0.7 * fade), 2.0, true)


func _draw_down() -> void:
	# a full crescent right under his feet, the classic downward slash
	var prog: float = clampf((life - swing[0]) / (swing[1] - swing[0]), 0.0, 1.0)
	if prog <= 0.0:
		return
	var c := Vector2(6, -46)
	var outer := PackedVector2Array()
	var inner := PackedVector2Array()
	var core_o := PackedVector2Array()
	var core_i := PackedVector2Array()
	var a0 := deg_to_rad(165.0)
	var a1 := deg_to_rad(15.0)
	var n := 28
	for i in range(n + 1):
		var u: float = float(i) / n
		if u > prog:
			break
		var a: float = lerpf(a0, a1, u)
		var prof: float = pow(sin(PI * u), 0.7) * fade
		var ro: float = 92.0
		outer.append(c + Vector2.from_angle(a) * ro)
		inner.append(c + Vector2.from_angle(a) * (ro - 44.0 * prof))
		core_o.append(c + Vector2.from_angle(a) * (ro - 4.0 * prof))
		core_i.append(c + Vector2.from_angle(a) * (ro - 22.0 * prof))
	if outer.size() < 2:
		return
	_strip(outer, inner, Color(0.45, 0.82, 1.0, 0.85 * fade))
	_strip(core_o, core_i, Color(1, 1, 1, 0.95 * fade))
