extends Node2D
## Filled crescent smear following the real blade path: thick middle, sharp ends,
## white core, blue edge. Fades and shrinks after the swing.

var samples: Array = []   # [shoulder, tip, grip]
var active := false
var swing: Array = [0.0, 0.0]
var t_end := 0.0
var fade := 1.0
var thrust := false
var arc := false
var down := false
var life := 0.0
var idx := 0
var fxstyle := 1


func _ready() -> void:
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--fx="):
			fxstyle = int(a.substr(5))
		if a.begins_with("--mv="):
			var m := int(a.substr(5))
			fxstyle = [1, 2, 1, 4][m]


func start(idx: int, a: Dictionary) -> void:
	samples.clear()
	swing = a["swing"]
	thrust = a.get("thrust", false)
	arc = a.get("arc", false)
	down = idx == 3
	self.idx = idx
	active = true
	fade = 1.0
	life = 0.0


func track(t: float, sh: Vector2, tip: Vector2, grip: Vector2) -> void:
	if t >= swing[0] - 0.01 and t <= swing[1] + 0.02:
		samples.append([sh, tip, grip])


func _process(dt: float) -> void:
	if not active:
		return
	life += dt
	var since_end: float = life - swing[1] - 0.02
	if since_end > 0.0:
		fade = 1.0 - since_end / (0.03 if arc else 0.10)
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
	_draw_slash()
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
		var thick: float = (0.62 if arc else 0.2) * prof * fade
		outer.append(tip + (tip - grip).normalized() * 3.0 * prof)
		inner.append(tip + span * thick)
		core_o.append(tip + span * 0.06 * prof)
		core_i.append(tip + span * thick * 0.55)
	var blue := Color(0.80, 0.88, 1.0, 0.55 * fade)
	var white := Color(1, 1, 1, 1.0 * fade)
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
	var w: float = 9.0 * fade
	var blue := Color(0.62, 0.80, 1.0, 0.85 * fade)
	var white := Color(1, 1, 1, 0.95 * fade)
	draw_primitive(PackedVector2Array([a, mid + nrm * w, b, mid - nrm * w]), PackedColorArray([blue, blue, blue, blue]), PackedVector2Array())
	var a2: Vector2 = a.lerp(b, 0.2)
	draw_primitive(PackedVector2Array([a2, mid + nrm * w * 0.4, b - dir * 4.0, mid - nrm * w * 0.4]), PackedColorArray([white, white, white, white]), PackedVector2Array())
	for k in [-1.0, 1.0]:
		var o: Vector2 = nrm * k * (w + 6.0)
		draw_line(a.lerp(b, 0.35) + o, a.lerp(b, 0.85) + o, Color(0.8, 0.85, 1, 0.5 * fade), 1.5, true)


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
	_strip(outer, inner, Color(0.62, 0.80, 1.0, 0.85 * fade))
	_strip(core_o, core_i, Color(1, 1, 1, 0.95 * fade))


func _draw_slash() -> void:
	# a clean ")" crescent in front of the body at chest height: appears fast, thick in the
	# middle, sharp at both ends, white core with a pale blue edge. Does not depend on the arm.
	var sh: Vector2 = samples[0][0]
	var span: float = swing[1] - swing[0]
	var prog: float = 1.0 if life >= swing[0] else 0.0   # like the real game: the cut snaps on fully, no slow draw-in
	if prog <= 0.0:
		return
	if fxstyle != 1:
		_draw_alt(sh, prog)
		return
	var heavy: bool = idx == 2
	var R: float = 112.0 if heavy else 96.0
	var T: float = 46.0 if heavy else 38.0
	var half: float = deg_to_rad(64.0 if heavy else 56.0)
	var tilt: float = deg_to_rad(-6.0 if idx == 0 else (-38.0 if idx == 1 else 0.0))
	var c := Vector2(sh.x + 4.0 - R * 0.30, sh.y + (34.0 if idx == 1 else 22.0))
	if idx == 2:
		half = deg_to_rad(85.0)
		tilt = deg_to_rad(-65.0)
		R = 92.0
		c = Vector2(sh.x - 8.0, sh.y + 22.0)
	var up_first: bool = idx != 1
	var outer := PackedVector2Array()
	var inner := PackedVector2Array()
	var core_i := PackedVector2Array()
	var n := 24
	for i in range(n + 1):
		var u: float = float(i) / n
		if u > prog:
			break
		var uu: float = u if up_first else 1.0 - u
		var a: float = lerpf(-half, half, uu) + tilt
		var prof: float = pow(sin(PI * u), 0.75) * fade
		var d := Vector2.from_angle(a)
		outer.append(c + d * R)
		inner.append(c + d * (R - T * prof))
		core_i.append(c + d * (R - T * prof * 0.5))
	if outer.size() < 2:
		return
	_strip(outer, inner, Color(0.78, 0.88, 1.0, 0.6 * fade))
	_strip(outer, core_i, Color(1, 1, 1, 1.0 * fade))


func _draw_alt(sh: Vector2, prog: float) -> void:
	var heavy: bool = idx == 2
	var c := Vector2(sh.x + 6.0, sh.y + (34.0 if idx == 1 else 22.0))
	var tilt: float = deg_to_rad(-6.0 if idx == 0 else (-38.0 if idx == 1 else -55.0))
	if fxstyle == 2:
		# thin precise line cut with a faint ghost trail (clean, deadly)
		var R := 150.0 if heavy else 124.0
		var half := deg_to_rad(38.0)
		for g in range(3):
			var o := PackedVector2Array()
			var n := 20
			for i in range(n + 1):
				var a: float = lerpf(-half, half, float(i) / n) + tilt - g * 0.05
				o.append(c + Vector2.from_angle(a) * R)
			var al: float = fade * (1.0 - g * 0.35)
			draw_polyline(o, Color(1, 1, 1, al), 3.5 - g, true)
		draw_circle(c + Vector2.from_angle(tilt) * R, 5.0 * fade, Color(1, 1, 1, fade))
	elif fxstyle == 3:
		# umbrella canopy bursts open: a scalloped fan snaps out and shoves the target
		var R := 118.0 if heavy else 96.0
		var half := deg_to_rad(52.0)
		var pts := PackedVector2Array([c])
		var n := 30
		for i in range(n + 1):
			var u := float(i) / n
			var a: float = lerpf(-half, half, u) + tilt * 0.4
			var scallop: float = 1.0 - 0.08 * absf(sin(u * PI * 4.0))
			pts.append(c + Vector2.from_angle(a) * R * scallop)
		draw_colored_polygon(pts, Color(0.30, 0.22, 0.55, 0.85 * fade))
		var rim := PackedVector2Array()
		for i in range(1, pts.size()):
			rim.append(pts[i])
		draw_polyline(rim, Color(1, 1, 1, fade), 3.0, true)
		for k in range(1, 6):
			var a2: float = lerpf(-half, half, k / 6.0) + tilt * 0.4
			draw_line(c, c + Vector2.from_angle(a2) * R * 0.95, Color(0.85, 0.8, 1, 0.55 * fade), 1.5, true)
	elif fxstyle == 4:
		# Morrin's own signature: a thin gold arc ticking like a clock dial, pale core
		var R := 112.0 if heavy else 92.0
		var half := deg_to_rad(62.0)
		var outer := PackedVector2Array()
		var inner := PackedVector2Array()
		var n := 30
		for i in range(n + 1):
			var u := float(i) / n
			var a: float = lerpf(-half, half, u) + tilt
			var prof: float = pow(sin(PI * u), 0.8) * fade
			outer.append(c + Vector2.from_angle(a) * R)
			inner.append(c + Vector2.from_angle(a) * (R - 16.0 * prof))
		_strip(outer, inner, Color(1.0, 0.82, 0.38, 0.9 * fade))
		for i in range(0, n + 1, 3):
			var a3: float = lerpf(-half, half, float(i) / n) + tilt
			draw_line(c + Vector2.from_angle(a3) * (R + 2.0), c + Vector2.from_angle(a3) * (R + 12.0), Color(1, 0.9, 0.55, fade), 2.0, true)
		draw_arc(c, R - 22.0, -half + tilt, half + tilt, 24, Color(1, 1, 1, 0.8 * fade), 2.0, true)
