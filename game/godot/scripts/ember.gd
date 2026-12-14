extends Node2D
## The spitter's ember: slow, glowing, hurts Morrin on touch. Dash through it at the last moment for the clock moment.

var direction := -1
var target: Node2D
var t := 0.0
var light: PointLight2D


func _ready() -> void:
	add_to_group("ember")
	light = PointLight2D.new()
	light.texture = load("res://art/light.png")
	light.color = Color(1.0, 0.55, 0.25)
	light.energy = 0.9
	light.texture_scale = 0.5
	add_child(light)


func _process(delta: float) -> void:
	t += delta
	position.x += 85.0 * direction * delta
	queue_redraw()
	if target and Rect2(global_position - Vector2(3, 3), Vector2(6, 6)).intersects(target.body_rect()):
		if target.try_hurt(global_position.x):
			queue_free()
	if t > 3.5:
		queue_free()


func _draw() -> void:
	var f := sin(t * 30.0)
	draw_circle(Vector2.ZERO, 3.5 + f * 0.4, Color(1.0, 0.45, 0.2))
	draw_circle(Vector2.ZERO, 2.0, Color(1.0, 0.8, 0.5))
	draw_circle(Vector2(-4 * direction, 0), 1.5, Color(1.0, 0.5, 0.2, 0.6))
