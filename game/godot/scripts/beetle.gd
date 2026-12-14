extends Enemy
## Clockwork beetle: walks at Morrin. Teaches the basic hit.


func _ready() -> void:
	super()
	hp = 3
	make_sprite("res://art/beetle.png", 24, 16, 6, Vector2(-12, -14))


var lunge_t := -1.0
var lunge_cd := 1.6


func think(delta: float) -> void:
	var dx := target.global_position.x - global_position.x
	touch_damage = lunge_t >= 0.35                      # only the lunge itself hurts
	lunge_cd -= delta
	if lunge_t >= 0.0:
		lunge_t += delta
		if lunge_t < 0.35:                               # warning: shakes in place
			sprite.position = Vector2(randf_range(-1, 1), 0).round()
		elif lunge_t < 0.5:
			sprite.position = Vector2.ZERO
			global_position.x += sign(dx) * 150.0 * delta
		else:
			lunge_t = -1.0
			lunge_cd = 1.6
		return
	var moving: bool = abs(dx) < 110.0 and abs(dx) > 24.0
	if moving:
		global_position.x += sign(dx) * 30.0 * delta
	sprite.flip_h = dx > 0
	sprite.speed_scale = 1.0 if moving else 0.0
	if abs(dx) <= 30.0 and lunge_cd <= 0.0 and target.hearts > 0:
		lunge_t = 0.0
