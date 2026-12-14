extends Enemy
## Spitter: a clockwork chimney pot. Glows as a warning, then spits an ember. Teaches the dash.

var t := 0.0
var cooldown := 2.2


func _ready() -> void:
	super()
	hp = 2
	hurt_rect = Rect2(-9, -22, 18, 22)
	make_sprite("res://art/spitter.png", 20, 24, 1, Vector2(-10, -23))
	sprite.pause()


func think(delta: float) -> void:
	t += delta
	var dx := target.global_position.x - global_position.x
	sprite.flip_h = dx > 0
	if abs(dx) > 220.0 or abs(dx) < 34.0:              # too close: it can't aim at you, so rushing in is safe
		t = min(t, cooldown - 0.5)
		sprite.frame = 0
		return
	if t > cooldown - 0.4:
		sprite.frame = 1                                 # mouth glows: warning
	if t > cooldown:
		t = 0.0
		sprite.frame = 0
		var e := preload("res://scripts/ember.gd").new()
		e.direction = 1 if dx > 0 else -1
		e.global_position = global_position + Vector2(-8 * (-1 if dx > 0 else 1), -13)
		e.target = target
		get_parent().add_child(e)
