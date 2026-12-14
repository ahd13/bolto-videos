extends Node2D
## Impact flash at the point a blow lands: a bright 4-point star for a few frames, then streaks
## that fly in the direction of the hit.

var dir := 1
var heavy := false
var t := 0.0


func _ready() -> void:
	var p := CPUParticles2D.new()
	p.one_shot = true
	p.emitting = true
	p.amount = 12 if heavy else 7
	p.lifetime = 0.25
	p.explosiveness = 1.0
	p.direction = Vector2(dir, -0.15)
	p.spread = 28.0
	p.initial_velocity_min = 90.0
	p.initial_velocity_max = 200.0 if heavy else 150.0
	p.damping_min = 300.0
	p.damping_max = 400.0
	p.scale_amount_min = 1.0
	p.scale_amount_max = 2.0
	p.color = Color(1.0, 0.97, 0.85)
	add_child(p)


func _process(delta: float) -> void:
	t += delta
	queue_redraw()
	if t > 0.4:
		queue_free()


func _draw() -> void:
	if t > 0.07:
		return
	var s := 9.0 if heavy else 6.0
	var c := Color(1, 1, 1)
	draw_colored_polygon(PackedVector2Array([Vector2(-s, 0), Vector2(0, -1.5), Vector2(s, 0), Vector2(0, 1.5)]), c)
	draw_colored_polygon(PackedVector2Array([Vector2(0, -s * 0.8), Vector2(1.5, 0), Vector2(0, s * 0.8), Vector2(-1.5, 0)]), c)
	draw_circle(Vector2.ZERO, 2.5 if heavy else 1.8, c)
