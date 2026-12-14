extends Enemy
## Shield bug: a steel plate on its front blocks side hits. Hit it from above (down attack) or from behind.

var facing := -1          # -1 = shield points left


func _ready() -> void:
	super()
	touch_damage = false
	hp = 2
	hurt_rect = Rect2(-13, -16, 26, 16)
	make_sprite("res://art/shieldbug.png", 28, 18, 5, Vector2(-14, -17))


func think(delta: float) -> void:
	var dx := target.global_position.x - global_position.x
	facing = 1 if dx > 0 else -1
	sprite.flip_h = facing > 0
	var moving: bool = abs(dx) < 160.0 and abs(dx) > 26.0
	if moving:
		global_position.x += sign(dx) * 14.0 * delta
	sprite.speed_scale = 1.0 if moving else 0.0


func hit(dir: int, power: float, from_above: bool) -> bool:
	# a side hit coming from the side the shield faces is blocked
	if not from_above and dir == -facing:
		stagger = 0.3
		sparks(Color(0.85, 0.88, 0.95), 6, 70.0, Vector2(facing * 12, -9))
		sprite.position.x = -facing
		var tw := create_tween()
		tw.tween_property(sprite, "position", Vector2.ZERO, 0.1)
		return false
	return super(dir, power, from_above)
