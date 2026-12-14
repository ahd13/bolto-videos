extends Node2D
## A golden second: pops out of a struck enemy, arcs through the air and flies into Morrin's pocket watch.
## When it arrives the watch gains one second-pip. This is how the watch is filled.

var player: Node2D
var vel := Vector2.ZERO
var t := 0.0
var trail: Array[Vector2] = []


func _ready() -> void:
	vel = Vector2(randf_range(-50, 50), randf_range(-110, -60))


func _process(delta: float) -> void:
	t += delta
	var goal: Vector2 = player.lantern_world()
	var to := goal - global_position
	# first it floats up, then it is pulled harder and harder toward the lantern
	var pull := clampf((t - 0.12) * 5.0, 0.0, 1.0)
	vel = vel.lerp(to.normalized() * 260.0, pull * 0.25)
	vel.y += 120.0 * delta * (1.0 - pull)
	global_position += vel * delta
	trail.push_front(global_position)
	if trail.size() > 5:
		trail.pop_back()
	queue_redraw()
	if to.length() < 5.0 or t > 1.2:
		player.gain_light(1)
		queue_free()


func _draw() -> void:
	for i in trail.size():
		var p: Vector2 = trail[i] - global_position
		draw_circle(p, 1.4 - i * 0.22, Color(1.0, 0.8, 0.4, 0.8 - i * 0.15))
	draw_circle(Vector2.ZERO, 1.6, Color(1.0, 0.97, 0.82))
