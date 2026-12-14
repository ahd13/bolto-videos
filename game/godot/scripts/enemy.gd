class_name Enemy
extends Node2D
## Shared enemy behaviour: hurt box, contact damage, flash + squash on hit, knockback, death burst.

var target: Node2D
var hp := 3
var kb := Vector2.ZERO
var dead := false
var sprite: AnimatedSprite2D
var hurt_rect := Rect2(-12, -14, 24, 14)     # relative to position
var touch_damage := true
var flip_faces_right := false                 # sprite art faces left by default
var stagger := 0.0                            # after a hit the enemy can't act for a moment


func _ready() -> void:
	add_to_group("enemy")


func alive() -> bool:
	return not dead


func world_rect() -> Rect2:
	return Rect2(global_position + hurt_rect.position, hurt_rect.size)


func make_sprite(path: String, w: int, h: int, fps: float, offset: Vector2) -> void:
	var frames := SpriteFrames.new()
	frames.remove_animation("default")
	Util.strip_frames(frames, "a", path, w, h, fps, true)
	sprite = AnimatedSprite2D.new()
	sprite.sprite_frames = frames
	sprite.centered = false
	sprite.offset = offset
	add_child(sprite)
	sprite.play("a")


## Returns true if the hit landed; false if it was blocked (shield).
func hit(dir: int, power: float, from_above: bool) -> bool:
	hp -= 1
	stagger = 0.55
	kb = Vector2(power * dir, 0)
	sprite.modulate = Color(5, 5, 5)
	sprite.scale = Vector2(1.25, 0.75) if from_above else Vector2(0.75, 1.25)
	var tw := create_tween()
	tw.tween_property(sprite, "modulate", Color(1.6, 0.6, 0.6), 0.05)        # white, then a red flush
	tw.tween_property(sprite, "modulate", Color(1, 1, 1), 0.15)
	var tw2 := create_tween()
	tw2.tween_property(sprite, "scale", Vector2(1.1, 0.92), 0.06)
	tw2.tween_property(sprite, "scale", Vector2.ONE, 0.1)
	var tw3 := create_tween()                                                  # a little hop from the blow
	tw3.tween_property(sprite, "position:y", -3.0, 0.06)
	tw3.tween_property(sprite, "position:y", 0.0, 0.1)
	if hp <= 0:
		die(Color(0.8, 0.6, 0.3))
	return true


## Frozen by the clock pulse: can't act, tinted cold, a little shiver.
func freeze(t: float) -> void:
	stagger = max(stagger, t)
	var tw := create_tween()
	tw.tween_property(sprite, "modulate", Color(0.6, 0.75, 1.0), 0.05)
	tw.tween_interval(t - 0.15)
	tw.tween_property(sprite, "modulate", Color(1, 1, 1), 0.1)


func die(col: Color) -> void:
	if dead:
		return
	dead = true
	var m := get_tree().current_scene
	if m and m.has_method("sfx"):
		m.sfx("break", -2.0)
	sparks(col, 26, 110.0)
	sparks(Color(0.45, 0.28, 0.38), 14, 80.0)
	sprite.visible = false
	await get_tree().create_timer(1.0).timeout
	queue_free()


func sparks(col: Color, n: int, speed: float, at := Vector2(0, -8)) -> void:
	var p := CPUParticles2D.new()
	p.one_shot = true
	p.emitting = true
	p.amount = n
	p.lifetime = 0.6
	p.explosiveness = 1.0
	p.direction = Vector2(0, -1)
	p.spread = 180.0
	p.initial_velocity_min = speed * 0.4
	p.initial_velocity_max = speed
	p.gravity = Vector2(0, 300)
	p.scale_amount_min = 1.0
	p.scale_amount_max = 2.0
	p.color = col
	p.position = at
	add_child(p)


func _physics_process(delta: float) -> void:
	if dead:
		return
	global_position += kb * delta
	kb = kb.move_toward(Vector2.ZERO, 420.0 * delta)
	stagger = max(0.0, stagger - delta)
	if stagger > 0.0:
		return
	if touch_damage and target and target.has_method("try_hurt"):
		if world_rect().intersects(target.body_rect()):
			target.try_hurt(global_position.x)
	think(delta)


func think(_delta: float) -> void:
	pass
