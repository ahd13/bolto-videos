extends Node2D
## Clock pulse (tap the spell button): a golden clock-face ring bursts out from Morrin.
## Every enemy it touches is struck once and frozen in time for a moment (shields don't stop it).

var radius := 0.0
var t := 0.0
var struck := {}
const MAX_R := 58.0
const LIFE := 0.32


func _process(delta: float) -> void:
	t += delta
	radius = MAX_R * ease(minf(1.0, t / LIFE), 0.4)
	for e in get_tree().get_nodes_in_group("enemy"):
		if e.alive() and not struck.has(e) and e.world_rect().get_center().distance_to(global_position) < radius + 8.0:
			struck[e] = true
			var dir := 1 if e.global_position.x > global_position.x else -1
			e.hit(dir, 60.0, true)
			if e.alive():
				e.freeze(1.0)
	queue_redraw()
	if t > LIFE + 0.2:
		queue_free()


func _draw() -> void:
	var a := 1.0 - maxf(0.0, t - LIFE) / 0.2
	var gold := Color(1.0, 0.82, 0.4, a)
	draw_arc(Vector2.ZERO, radius, 0, TAU, 48, gold, 2.0)
	draw_arc(Vector2.ZERO, radius * 0.82, 0, TAU, 40, Color(1.0, 0.95, 0.75, a * 0.5), 1.0)
	for k in 12:
		var ang := k * TAU / 12.0 + t * 2.0
		var d := Vector2(cos(ang), sin(ang))
		draw_line(d * (radius - 4), d * radius, Color(1, 1, 1, a), 1.0)
