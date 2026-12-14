extends Node2D
## A clock face that flashes around Morrin during the clock moment: ring, 12 ticks, a hand sweeping.

var t := 0.0
var gold := false


func _process(delta: float) -> void:
	t += delta / max(Engine.time_scale, 0.01)        # runs in real time
	queue_redraw()
	if t > 1.0:
		queue_free()


func _draw() -> void:
	var r: float = 10.0 + 18.0 * minf(1.0, t * 3.0)
	var a: float = 1.0 - maxf(0.0, t - 0.6) / 0.4
	var col := Color(1.0, 0.85, 0.5, a) if gold else Color(0.85, 0.95, 1.0, a)
	draw_arc(Vector2.ZERO, r, 0, TAU, 40, col, 1.0)
	for k in 12:
		var ang := k * TAU / 12.0
		var d := Vector2(cos(ang), sin(ang))
		draw_line(d * (r - 3), d * r, col, 1.0)
	var hand := -PI / 2 + t * TAU
	draw_line(Vector2.ZERO, Vector2(cos(hand), sin(hand)) * (r - 4), Color(1.0, 0.85, 0.5, a), 1.0)
