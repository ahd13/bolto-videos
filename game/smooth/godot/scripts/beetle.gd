extends Node2D
## Brass beetle target (smooth style). Flash, squash, knockback, gear burst on death.

var body: Sprite2D
var flash: Sprite2D
var hp := 3
var kb := 0.0
var sq := Vector2.ONE
var sqv := Vector2.ZERO
var flash_t := 0.0
var t := 0.0
var dead := false
var home_x := 0.0
var walk_dir := -1.0


func setup(m: Node) -> void:
	body = _mk(m, "beetle")
	flash = _mk(m, "beetle_flash")
	flash.visible = false
	home_x = position.x


func _mk(m: Node, n: String) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = m.load_tex(n)
	s.centered = false
	s.offset = -Vector2(m.piv[n][0], m.piv[n][1]) * 2.0
	s.scale = Vector2(0.5, 0.5)
	s.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	s.z_as_relative = false
	s.z_index = 6
	add_child(s)
	return s


func hit(dir: float, power: float) -> bool:
	if dead:
		return false
	hp -= 1
	flash_t = 0.09
	kb = dir * (260.0 if power > 1.0 else 150.0)
	sq = Vector2(1.25, 0.78)
	sqv = Vector2.ZERO
	return hp <= 0


func _process(dt: float) -> void:
	if dead:
		return
	t += dt
	flash_t -= dt
	flash.visible = flash_t > 0.0
	position.x += kb * dt
	kb = move_toward(kb, 0.0, 1500.0 * dt)
	if absf(kb) < 1.0:
		# slow patrol, facing left toward Morrin
		position.x += walk_dir * 22.0 * dt
		if absf(position.x - home_x) > 40.0:
			walk_dir = -signf(position.x - home_x)
	# squash spring back
	var acc := (Vector2.ONE - sq) * 420.0 - sqv * 18.0
	sqv += acc * dt
	sq += sqv * dt
	scale = Vector2(-sq.x, sq.y)  # art faces right; beetle faces left
	var bob := sin(t * 14.0) * 0.8
	body.position.y = bob
	flash.position.y = bob
