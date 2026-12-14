extends CanvasLayer
## Morrin's HUD (no hearts):
##  - the Eye Clock: the emblem; hands stuck at 6:47, they jump a minute for each big boss beaten.
##    When Morrin is hit the minute hand jerks and the glass shakes; at the last gear it ticks and its rim pulses red.
##  - the light fills the clock face from below like water (6 pips, the notches mark the half = one use).
##  - the Gear Chain: health. Brass gears that turn together; a hit cracks one, it shakes and stops.

var player: Node
var panel: Control
var last_hp := 5
var last_light := 0
var gear_fx := {}           # gear index -> [kind, time]
var hit_time := -10.0
var tick_time := 0.0
var shown_light := 0.0          # the fill level drawn; it drains smoothly instead of jumping
const GOLD := Color8(255, 196, 90)
const GOLD_HI := Color8(255, 236, 170)

const BRASS := Color8(200, 160, 80)
const BRASS_SH := Color8(130, 96, 48)
const BRASS_HI := Color8(246, 216, 140)
const DEAD := Color8(58, 50, 66)
const DEAD_HI := Color8(84, 74, 94)
const INK := Color8(18, 12, 24)
const GLASS := Color8(30, 40, 64)
const BLUE := Color8(80, 190, 250)
const BLUE_HI := Color8(160, 230, 255)
const CORE := Color8(235, 252, 255)
const FRAME := Color8(150, 146, 160)
const FRAME_SH := Color8(96, 92, 110)


func _ready() -> void:
	panel = Control.new()
	panel.set_anchors_preset(Control.PRESET_FULL_RECT)
	panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.draw.connect(_draw_hud)
	add_child(panel)
	_button("left", Vector2(6, 140), 14)
	_button("right", Vector2(44, 140), 14)
	_button("up", Vector2(25, 118), 10)
	_button("down", Vector2(25, 160), 9)
	_button("jump", Vector2(284, 138), 16)
	_button("attack", Vector2(252, 152), 13)
	_button("dash", Vector2(250, 120), 11)
	_button("spell", Vector2(282, 106), 10)


func _button(action: String, pos: Vector2, r: int) -> void:
	var b := TouchScreenButton.new()
	b.texture_normal = Util.circle_texture(r, Color(1, 1, 1, 0.12), Color(1, 1, 1, 0.45))
	b.texture_pressed = Util.circle_texture(r, Color(1, 1, 1, 0.32), Color(1, 1, 1, 0.8))
	b.action = action
	b.position = pos
	var shape := CircleShape2D.new()
	shape.radius = r
	b.shape = shape
	b.shape_centered = true
	add_child(b)


func _now() -> float:
	return Time.get_ticks_msec() / 1000.0


func _process(_delta: float) -> void:
	var now := _now()
	if player.hearts < last_hp:
		for i in range(player.hearts, last_hp):
			gear_fx[i] = ["crack", now]
		hit_time = now
	elif player.hearts > last_hp:
		for i in range(last_hp, player.hearts):
			gear_fx[i] = ["mend", now]
	last_hp = player.hearts
	last_light = player.light
	shown_light = move_toward(shown_light, float(player.light), _delta * (4.0 if shown_light > player.light else 12.0))
	# last gear: the clock ticks once a second
	if player.hearts == 1 and now - tick_time > 1.0:
		tick_time = now
		get_parent().sfx("clock", -18.0, 0.0)
	panel.queue_redraw()


# ------------------------------------------------------------------ pieces
func _px(x: float, y: float, c: Color) -> void:
	panel.draw_rect(Rect2(floor(x), floor(y), 1, 1), c)


func _eye_clock(c: Vector2, now: float) -> void:
	var r := 9.0
	var shake := Vector2.ZERO
	var since_hit := now - hit_time
	if since_hit < 0.3:
		shake = Vector2(randi_range(-1, 1), randi_range(-1, 1))
	c += shake
	var low: bool = player.hearts == 1
	var rim := BRASS
	if low:
		rim = BRASS.lerp(Color8(230, 70, 70), 0.5 + 0.5 * sin(now * 9.0))
	panel.draw_arc(c + Vector2(0, -r - 4), 2.0, 0, TAU, 10, BRASS, 1.0)         # bow ring
	panel.draw_rect(Rect2(c.x - 1, c.y - r - 3, 3, 2), BRASS_HI)                   # crown
	panel.draw_circle(c, r + 2, INK)
	panel.draw_circle(c, r + 1, rim)
	panel.draw_circle(c, r, GLASS)
	# the light fills the clock face from the bottom like water; its surface ripples
	var level: float = 2.0 * r * shown_light / 6.0
	if level > 0.0:
		for yy in range(int(-r), int(r) + 1):
			var depth: float = r - yy                        # distance up from the bottom
			var surface: float = level + sin(now * 5.0 + yy) * 0.4
			if depth <= surface:
				var half: float = sqrt(max(0.0, r * r - yy * yy)) - 0.5
				var col := Color(GOLD, 0.9) if depth < surface - 1.0 else GOLD_HI
				panel.draw_rect(Rect2(c.x - half, c.y + yy, half * 2.0, 1), col)
	# a small notch on each side of the rim marks the half: one flame or one heal
	_px(c.x - r - 1, c.y, GOLD_HI if player.light >= 3 else BRASS_SH)
	_px(c.x + r, c.y, GOLD_HI if player.light >= 3 else BRASS_SH)
	panel.draw_arc(c, r - 1, deg_to_rad(200), deg_to_rad(250), 6, Color(1, 1, 1, 0.25), 1.0)   # glass glint
	for k in 12:
		var a := k * TAU / 12.0
		var d := Vector2(cos(a), sin(a))
		if k % 3 == 0:
			_px(c.x + d.x * (r - 1.5), c.y + d.y * (r - 1.5), BRASS_HI)
	# hands: 6:47 plus one minute per big boss beaten; the minute hand jerks when Morrin is hit
	var minutes: float = 47.0 + player.bosses_beaten
	var jerk := 0.0
	if since_hit < 0.35:
		jerk = sin(since_hit * 60.0) * 0.35 * (1.0 - since_hit / 0.35)
	var since_rw: float = now - player.rewind_time
	var rewind_spin := 0.0
	if since_rw < 0.5:
		rewind_spin = -TAU * (1.0 - ease(since_rw / 0.5, 0.5))
	var ma := -PI / 2 + minutes / 60.0 * TAU + jerk + rewind_spin
	var ha := -PI / 2 + (6.0 + minutes / 60.0) / 12.0 * TAU
	var hand_col := INK if level > r - 1.0 else Color8(236, 220, 170)          # dark hands show through the light
	panel.draw_line(c, c + Vector2(cos(ha), sin(ha)) * (r - 4), hand_col, 1.0)
	panel.draw_line(c, c + Vector2(cos(ma), sin(ma)) * (r - 2), hand_col, 1.0)
	panel.draw_circle(c, 1.2, BRASS)
	if player.light >= 3:
		var pulse := 0.5 + 0.5 * sin(now * 7.0)
		panel.draw_arc(c, r + 2.5, 0, TAU, 32, Color(1.0, 0.86, 0.5, 0.25 + 0.5 * pulse), 1.0)
	_px(c.x, c.y, Color8(200, 60, 60))


func _lantern(o: Vector2, now: float) -> void:
	# small lantern: ring, cap, glass with 3 bars, base; the flame inside is the light
	var ready: bool = player.light >= 3
	_px(o.x + 5, o.y, FRAME); _px(o.x + 6, o.y, FRAME)
	panel.draw_colored_polygon(PackedVector2Array([o + Vector2(1, 4), o + Vector2(6, 1), o + Vector2(11, 4)]), FRAME)
	panel.draw_rect(Rect2(o + Vector2(1, 4), Vector2(11, 1)), FRAME_SH)
	panel.draw_rect(Rect2(o + Vector2(2, 5), Vector2(9, 11)), GLASS)
	var h: float = 10.0 * player.light / 6.0
	if h > 0.5:
		var fl := sin(now * 14.0) * 0.6
		var top := o.y + 16 - h
		panel.draw_colored_polygon(PackedVector2Array([
			Vector2(o.x + 3, o.y + 16), Vector2(o.x + 10, o.y + 16), Vector2(o.x + 10, top + 3),
			Vector2(o.x + 6.5 + fl, top), Vector2(o.x + 3, top + 3)]), BLUE)
		if h > 3:
			panel.draw_rect(Rect2(o.x + 5, top + 4, 3, o.y + 16 - top - 4), CORE)
	for i in 4:
		panel.draw_line(Vector2(o.x + 2 + i * 3, o.y + 5), Vector2(o.x + 2 + i * 3, o.y + 16), FRAME, 1.0)
	panel.draw_rect(Rect2(o + Vector2(1, 16), Vector2(11, 2)), FRAME_SH)
	# 6 notches: 3 + 3
	for i in 6:
		var y := o.y + 16 - i * 2 - (1 if i >= 3 else 0)
		panel.draw_rect(Rect2(o.x + 13, y, 2, 1), BLUE_HI if i < player.light else DEAD)
	if ready:
		var pulse := 0.5 + 0.5 * sin(now * 7.0)
		panel.draw_rect(Rect2(o + Vector2(0, 1), Vector2(13, 18)), Color(0.7, 0.95, 1.0, 0.3 + 0.45 * pulse), false, 1.0)


func _gear(c: Vector2, r: float, angle: float, col: Color, hi: Color, broken: bool) -> void:
	for k in 8:
		var a := angle + k * TAU / 8.0
		var p := c + Vector2(cos(a), sin(a)) * (r + 1)
		panel.draw_rect(Rect2(p.floor(), Vector2(1, 1)), col)
	panel.draw_circle(c, r, col)
	_px(c.x - 1, c.y - 1, hi)
	_px(c.x, c.y, INK)
	if broken:
		panel.draw_line(c + Vector2(-r, -1), c + Vector2(r, 1), INK, 1.0)


func _gears(o: Vector2, now: float) -> void:
	for i in player.max_hearts:
		var alive: bool = i < player.hearts
		var c := o + Vector2(i * 9, (0 if i % 2 == 0 else -1))
		# neighbouring gears turn in opposite directions, like a real chain
		var spin: float = now * 1.6 * (1 if i % 2 == 0 else -1) if alive else 0.4 * i
		if gear_fx.has(i):
			var kind: String = gear_fx[i][0]
			var age: float = now - gear_fx[i][1]
			if kind == "crack" and age < 0.45:
				c += Vector2(randi_range(-1, 1), age * 6.0)            # shakes and sags as it breaks
				if age < 0.08:
					alive = true
			elif kind == "mend" and age < 0.25:
				var k := age / 0.25                       # 4 broken pieces fly back into place
				for q in 4:
					var dir := Vector2.from_angle(q * TAU / 4.0 + 0.6)
					var p := c + dir * (9.0 * (1.0 - k))
					panel.draw_rect(Rect2(p.floor(), Vector2(2, 2)), BRASS_HI)
				continue
			elif kind == "mend" and age < 0.5:
				c.y -= 2.0 * (1.0 - (age - 0.25) / 0.25)        # locks in with a little hop
				spin += age * 30.0
				panel.draw_circle(c, 5.5, Color(1.0, 0.9, 0.6, 0.6 * (1.0 - (age - 0.25) / 0.25)))
		_gear(c, 3.5, spin, BRASS if alive else DEAD, BRASS_HI if alive else DEAD_HI, not alive)


func _draw_hud() -> void:
	var now := _now()
	panel.draw_rect(Rect2(2, 2, 73, 25), Color(0.06, 0.05, 0.1, 0.65))
	_eye_clock(Vector2(14, 14), now)
	_gears(Vector2(32, 15), now)
	# button icons
	var w := Color(1, 1, 1, 0.85)
	panel.draw_colored_polygon(PackedVector2Array([Vector2(24, 148), Vector2(15, 154), Vector2(24, 160)]), w)
	panel.draw_colored_polygon(PackedVector2Array([Vector2(54, 148), Vector2(63, 154), Vector2(54, 160)]), w)
	panel.draw_colored_polygon(PackedVector2Array([Vector2(35, 124), Vector2(30, 131), Vector2(40, 131)]), w)
	panel.draw_colored_polygon(PackedVector2Array([Vector2(30, 165), Vector2(38, 165), Vector2(34, 171)]), w)
	panel.draw_colored_polygon(PackedVector2Array([Vector2(300, 147), Vector2(293, 158), Vector2(307, 158)]), w)
	panel.draw_line(Vector2(258, 170), Vector2(272, 160), w, 2.0)
	panel.draw_line(Vector2(255, 131), Vector2(267, 131), w, 2.0)
	panel.draw_line(Vector2(263, 127), Vector2(267, 131), w, 2.0)
	panel.draw_line(Vector2(263, 135), Vector2(267, 131), w, 2.0)
	panel.draw_circle(Vector2(292, 116), 3.5, BLUE_HI if player.light >= 3 else Color(0.5, 0.5, 0.6))
