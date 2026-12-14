extends Node2D
## Lantern fire: a flickering blue flame that carries a real light and lights up the street as it flies.

var direction := 1
var t := 0.0
var light: PointLight2D
var trail: CPUParticles2D


func _ready() -> void:
	light = PointLight2D.new()
	light.texture = load("res://art/light.png")
	light.color = Color(0.4, 0.8, 1.0)
	light.energy = 1.6
	light.texture_scale = 1.1
	add_child(light)
	trail = CPUParticles2D.new()
	trail.amount = 30
	trail.lifetime = 0.4
	trail.direction = Vector2(-direction, -0.3)
	trail.spread = 25.0
	trail.initial_velocity_min = 10.0
	trail.initial_velocity_max = 35.0
	trail.gravity = Vector2(0, -20)
	trail.color = Color(0.55, 0.85, 1.0)
	add_child(trail)


func _process(delta: float) -> void:
	t += delta
	position.x += 240.0 * direction * delta
	position.y = move_toward(position.y, 147.0, 30.0 * delta)
	queue_redraw()
	for e in get_tree().get_nodes_in_group("enemy"):
		if e.alive() and abs(e.global_position.x - global_position.x) < 8.0:
			e.die(Color(0.5, 0.85, 1.0))
			get_parent().add_shake(0.25)
			_burst()
			return
	if t > 2.0:
		queue_free()


func _draw() -> void:
	var cols := [Color(0.32, 0.75, 0.98), Color(0.63, 0.9, 1.0), Color(0.92, 0.99, 1.0)]
	var radii := [6.0, 4.0, 2.0]
	for i in 3:
		var r: float = radii[i]
		var f := sin(t * 40.0 + i)
		var tail := PackedVector2Array([
			Vector2(-r * 0.3 * direction, -r), Vector2((-r * 1.7 - 2 * f) * direction, -r * 0.7),
			Vector2((-r * 2.7 - 3 * f) * direction, 0), Vector2((-r * 1.7 + 2 * f) * direction, r * 0.7),
			Vector2(-r * 0.3 * direction, r)])
		draw_colored_polygon(tail, cols[i])
		draw_circle(Vector2.ZERO, r, cols[i])


func _burst() -> void:
	set_process(false)
	trail.emitting = false
	var p := CPUParticles2D.new()
	p.one_shot = true
	p.emitting = true
	p.amount = 40
	p.lifetime = 0.7
	p.explosiveness = 1.0
	p.spread = 180.0
	p.initial_velocity_min = 40.0
	p.initial_velocity_max = 130.0
	p.gravity = Vector2(0, 200)
	p.scale_amount_max = 2.0
	p.color = Color(0.6, 0.9, 1.0)
	add_child(p)
	var tw := create_tween()
	tw.tween_property(light, "energy", 3.0, 0.05)
	tw.tween_property(light, "energy", 0.0, 0.4)
	queue_redraw()
	await get_tree().create_timer(0.9).timeout
	queue_free()
