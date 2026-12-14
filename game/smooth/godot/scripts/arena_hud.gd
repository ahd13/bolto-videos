extends Node2D
var boss: Node2D
var m_hp := 5


func _process(_dt: float) -> void:
	queue_redraw()


func _draw() -> void:
	if boss != null:
		_boss_bar()
	_gears()


func _boss_bar() -> void:
	var w := 420.0
	var x0 := 640.0 - w / 2.0
	draw_rect(Rect2(x0 - 4, 26, w + 8, 22), Color(0.05, 0.05, 0.08, 0.85))
	var seg: float = w / boss.max_hp
	for i in range(boss.max_hp):
		var col := Color(0.95, 0.75, 0.3) if i < boss.hp else Color(0.25, 0.22, 0.28)
		draw_rect(Rect2(x0 + i * seg + 2, 30, seg - 4, 14), col)


func _gears() -> void:
	# Morrin's five brass gears
	for i in range(5):
		var c := Vector2(40 + i * 34, 40)
		var on: bool = i < m_hp
		var col := Color(0.94, 0.74, 0.31) if on else Color(0.25, 0.22, 0.28)
		for k in range(8):
			var a: float = k * TAU / 8.0
			draw_rect(Rect2(c + Vector2.from_angle(a) * 12.0 - Vector2(3, 3), Vector2(6, 6)), col)
		draw_circle(c, 11.0, col)
		draw_circle(c, 11.0, Color(0.07, 0.07, 0.1), false, 2.0, true)
		draw_circle(c, 4.0, Color(0.07, 0.07, 0.1))
