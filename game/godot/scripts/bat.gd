extends Enemy
## Clockwork bat: hovers above, shakes as a warning, then swoops. Teaches the up attack.

var home := Vector2.ZERO
var state := "hover"
var t := 0.0
var swoop_to := Vector2.ZERO


func _ready() -> void:
	super()
	hp = 2
	hurt_rect = Rect2(-9, -9, 18, 14)
	make_sprite("res://art/bat.png", 22, 14, 10, Vector2(-11, -9))
	home = global_position


func think(delta: float) -> void:
	t += delta
	var dx := target.global_position.x - global_position.x
	match state:
		"hover":
			global_position = global_position.move_toward(Vector2(target.global_position.x if abs(dx) < 150 else home.x, home.y) + Vector2(0, sin(t * 3.0) * 3.0), 40.0 * delta)
			if abs(dx) < 60.0 and t > 1.2:
				state = "warn"
				t = 0.0
		"warn":
			sprite.position = Vector2(randf_range(-1, 1), randf_range(-1, 1)).round()
			if t > 0.45:
				sprite.position = Vector2.ZERO
				state = "swoop"
				t = 0.0
				swoop_to = target.global_position + Vector2(0, -14)
		"swoop":
			global_position = global_position.move_toward(swoop_to, 150.0 * delta)
			if global_position.distance_to(swoop_to) < 2.0:
				state = "back"
				t = 0.0
		"back":
			global_position = global_position.move_toward(Vector2(global_position.x, home.y), 70.0 * delta)
			if abs(global_position.y - home.y) < 1.0:
				state = "hover"
				t = 0.0
	sprite.flip_h = dx > 0
