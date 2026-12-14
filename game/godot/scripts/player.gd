extends CharacterBody2D
## Morrin: run, jump, dash, 3-hit combo, up / down (pogo) attacks, lantern tap = fire / hold = heal,
## getting hurt, and the clock moment (a perfect dodge slows time).

const SPEED := 90.0
const JUMP_V := -235.0
const GRAVITY := 620.0
const STEP_PX := 4.5
const ANT := 0.08
const SWING := 0.07
const FOLLOW := 0.15
const COMBO_WINDOW := 0.28
const DASH_T := 0.18
const DASH_V := 260.0
const HOLD_HEAL := 0.5

var demo := false
var facing := 1
var dist := 0.0
var light := 0                  # lantern light pips, 0..6; one flame or one heal costs 3
const LIGHT_MAX := 6
const LIGHT_COST := 3
var hearts := 5
var max_hearts := 5
var bosses_beaten := 0          # each big boss moves the clock hands one minute

# attack state
var attack_t := -1.0
var attack_dir := "side"          # side / up / down
var combo := 0                    # 0, 1, 2 (2 = heavy finisher)
var combo_timer := 0.0
var queued := false
var hit_done := false
# other states
var dash_t := -1.0
var dash_cd := 0.0
var air_dashed := false
var invuln := 0.0
var hurt_t := 0.0
var perfect_used := false
var spell_hold := -1.0
var cast_t := -1.0
var heal_t := -1.0
var coyote := 0.0
var jump_buffer := 0.0
var ghost_t := 0.0
var history: Array = []          # recent positions, used by the rewind
var rewind_time := -10.0        # when the last rewind happened (the HUD animates from it)
var tick_t := 0.0

var body: AnimatedSprite2D
var act: AnimatedSprite2D
var act_ud: AnimatedSprite2D
var act_combo: AnimatedSprite2D
var smear_tex: Texture2D
var thrust_tex: Texture2D
var smear: Sprite2D
var lantern: PointLight2D
var main: Node


func _ready() -> void:
	add_to_group("player")
	main = get_parent()
	var col := CollisionShape2D.new()
	var cap := CapsuleShape2D.new()
	cap.radius = 6
	cap.height = 30
	col.shape = cap
	col.position = Vector2(0, -15)
	add_child(col)
	var frames := SpriteFrames.new()
	frames.remove_animation("default")
	Util.strip_frames(frames, "run", "res://art/morrin_run.png", 36, 40, 20, true)
	Util.strip_frames(frames, "idle", "res://art/morrin_idle.png", 36, 40, 5, true)
	body = AnimatedSprite2D.new()
	body.sprite_frames = frames
	body.centered = false
	body.offset = Vector2(-17, -38)
	add_child(body)
	body.play("idle")
	act = _strip_sprite("res://art/morrin_attack.png")
	act_ud = _strip_sprite("res://art/morrin_attack_ud.png")
	act_combo = _strip_sprite("res://art/morrin_combo.png")
	smear_tex = load("res://art/smear.png")
	thrust_tex = load("res://art/thrust.png")
	smear = Sprite2D.new()
	smear.texture = load("res://art/smear.png")
	var mat := CanvasItemMaterial.new()
	mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	smear.material = mat
	smear.visible = false
	add_child(smear)
	lantern = PointLight2D.new()
	lantern.texture = load("res://art/light.png")
	lantern.color = Color(1.0, 0.8, 0.45)
	lantern.texture_scale = 0.5
	lantern.energy = 0.3
	lantern.position = Vector2(8, -9)
	add_child(lantern)


func _strip_sprite(path: String) -> AnimatedSprite2D:
	var f := SpriteFrames.new()
	f.remove_animation("default")
	Util.strip_frames(f, "a", path, 64, 48, 1, false)
	var s := AnimatedSprite2D.new()
	s.sprite_frames = f
	s.centered = false
	s.offset = Vector2(-31, -42)
	s.visible = false
	add_child(s)
	return s


func lantern_world() -> Vector2:
	return global_position + Vector2(8 * facing, -9)


func gain_light(n: int) -> void:
	var before := light
	light = mini(LIGHT_MAX, light + n)
	if light > before:
		main.sfx("mote", -6.0, 0.15)


## Release light motes from a point; each one flies into the lantern and adds a pip when it arrives.
func gain_motes_at(at: Vector2, n: int) -> void:
	for i in n:
		var m := preload("res://scripts/mote.gd").new()
		m.player = self
		m.global_position = at + Vector2(randf_range(-3, 3), randf_range(-3, 3))
		main.add_child(m)


func body_rect() -> Rect2:
	return Rect2(global_position + Vector2(-5, -30), Vector2(10, 30))


# ------------------------------------------------------------------ main loop
func _physics_process(delta: float) -> void:
	if demo:
		_demo_inputs(delta)
	invuln = max(0.0, invuln - delta)
	hurt_t = max(0.0, hurt_t - delta)
	dash_cd = max(0.0, dash_cd - delta)
	combo_timer = max(0.0, combo_timer - delta)
	if combo_timer <= 0.0 and attack_t < 0.0:
		combo = 0
	if is_on_floor():
		air_dashed = false

	var dir := Input.get_axis("left", "right")
	var locked := (attack_t >= 0.0 and is_on_floor()) or cast_t >= 0.0 or heal_t >= 0.0 or spell_hold >= 0.0
	if hurt_t > 0.0:
		velocity.y += GRAVITY * delta                   # knocked back, no control
	elif dash_t >= 0.0:
		_update_dash(delta)
	else:
		velocity.x = 0.0 if locked else dir * SPEED
		if dir != 0.0 and attack_t < 0.0:
			facing = 1 if dir > 0.0 else -1
		velocity.y += GRAVITY * delta
	coyote = 0.1 if is_on_floor() else coyote - delta
	jump_buffer = 0.12 if Input.is_action_just_pressed("jump") else jump_buffer - delta
	if jump_buffer > 0.0 and coyote > 0.0 and dash_t < 0.0 and not locked:
		velocity.y = JUMP_V
		main.sfx("jump", -6.0, 0.1)
		jump_buffer = 0.0
		coyote = 0.0
	if Input.is_action_just_released("jump") and velocity.y < -80.0:
		velocity.y *= 0.5
	if Input.is_action_just_pressed("dash") and dash_cd <= 0.0 and dash_t < 0.0 and not air_dashed and hurt_t <= 0.0:
		_start_dash(dir)
	if Input.is_action_just_pressed("attack") and hurt_t <= 0.0 and dash_t < 0.0:
		if attack_t < 0.0:
			_start_attack()
		else:
			queued = true
	_handle_spell(delta)
	move_and_slide()
	history.push_front(global_position)
	if history.size() > 50:
		history.pop_back()
	dist += abs(velocity.x) * delta
	_update_attack(delta)
	_update_cast(delta)
	_update_visuals(delta)


# ------------------------------------------------------------------ dash
func _start_dash(dir: float) -> void:
	if dir != 0.0:
		facing = 1 if dir > 0.0 else -1
	dash_t = 0.0
	dash_cd = 0.4
	main.sfx("dash", -3.0)
	perfect_used = false
	attack_t = -1.0
	if not is_on_floor():
		air_dashed = true


func _update_dash(delta: float) -> void:
	dash_t += delta
	velocity = Vector2(DASH_V * facing, 0)
	ghost_t -= delta
	if ghost_t <= 0.0:
		ghost_t = 0.03
		_afterimage()
	if dash_t >= DASH_T:
		dash_t = -1.0
		velocity.x = SPEED * facing


func _afterimage() -> void:
	var g := Sprite2D.new()
	g.texture = body.sprite_frames.get_frame_texture(body.animation, body.frame)
	g.centered = false
	g.offset = body.offset
	g.flip_h = body.flip_h
	g.global_position = global_position
	g.modulate = Color(0.5, 0.85, 1.0, 0.6)
	main.add_child(g)
	var tw := g.create_tween()
	tw.tween_property(g, "modulate:a", 0.0, 0.25)
	tw.tween_callback(g.queue_free)


# ------------------------------------------------------------------ hurt + clock moment
func try_hurt(from_x: float) -> bool:
	if OS.get_environment("DBG") != "": print("%.2f try_hurt from %.0f dash=%s inv=%.2f" % [demo_time, from_x, dash_t >= 0.0, invuln])
	if dash_t >= 0.0:
		if not perfect_used:
			perfect_used = true
			main.clock_moment(global_position)
		return false
	if invuln > 0.0 or hearts <= 0:
		return false
	if spell_hold >= 0.0:
		main.sfx("block", -4.0, 0.0, 0.55)               # the watch snaps shut, nothing is spent
	hearts -= 1
	invuln = 1.0
	hurt_t = 0.25
	var away := 1.0 if global_position.x > from_x else -1.0
	velocity = Vector2(140.0 * away, -150.0)
	attack_t = -1.0
	cast_t = -1.0
	heal_t = -1.0
	spell_hold = -1.0
	main.add_shake(0.25, Vector2(-away, 0.4))
	main.sfx("hurt")
	_hitstop(0.09)
	return true


# ------------------------------------------------------------------ attacks
func _start_attack() -> void:
	attack_t = 0.0
	hit_done = false
	queued = false
	if Input.is_action_pressed("up"):
		attack_dir = "up"
	elif Input.is_action_pressed("down") and not is_on_floor():
		attack_dir = "down"
	else:
		attack_dir = "side"
		if combo_timer <= 0.0:
			combo = 0


func _hit_rect() -> Rect2:
	var p := global_position
	match attack_dir:
		"up":
			return Rect2(p + Vector2(-16, -64), Vector2(32, 38))
		"down":
			return Rect2(p + Vector2(-13, -6), Vector2(26, 32))
	var w := 54.0 if combo == 2 else 40.0
	return Rect2(p + Vector2(0 if facing > 0 else -w, -32), Vector2(w, 30))


func _update_attack(delta: float) -> void:
	if attack_t < 0.0:
		return
	var prev_t := attack_t
	attack_t += delta
	if prev_t < ANT and attack_t >= ANT:
		var heavy_swing := attack_dir == "side" and combo == 2
		var pitches := [1.0, 1.15, 0.85]
		main.sfx("swing_heavy" if heavy_swing else "swing", -4.0, 0.05, pitches[combo] if attack_dir == "side" else 1.05)
		if attack_dir == "side" and is_on_floor():
			move_and_collide(Vector2([2, 2, 5][combo], 0) * facing)   # lunge into the blow; the thrust lunges furthest
	if attack_t >= ANT and not hit_done:
		hit_done = true
		var heavy := attack_dir == "side" and combo == 2
		var landed := false
		for e in get_tree().get_nodes_in_group("enemy"):
			if e.alive() and _hit_rect().intersects(e.world_rect()):
				var ok: bool = e.hit(facing, 150.0 if heavy else 70.0, attack_dir == "down")
				var r: Rect2 = e.world_rect()
				var at := Vector2(r.position.x + (2.0 if facing > 0 else r.size.x - 2.0), r.get_center().y)
				if attack_dir == "up":
					at = Vector2(r.get_center().x, r.end.y - 2)
				elif attack_dir == "down":
					at = Vector2(r.get_center().x, r.position.y + 2)
				if ok:
					landed = true
					var fx := preload("res://scripts/impact.gd").new()
					fx.dir = facing if attack_dir == "side" else 0
					fx.heavy = heavy
					fx.global_position = at
					main.add_child(fx)
					main.sfx("hit_heavy" if heavy else "hit")
					gain_motes_at(at, 2 if not e.alive() else 1)      # a kill gives an extra mote
					if attack_dir == "side" and is_on_floor():
						velocity.x = -40.0 * facing                 # small recoil back from the blow
				else:
					velocity.x = -90.0 * facing                     # bounced off the shield
					main.sfx("block", -2.0)
					main.add_shake(0.08, Vector2(facing, 0))
				if attack_dir == "down":
					velocity.y = -230.0                              # pogo off the enemy
					air_dashed = false
				break
	if attack_t >= ANT + SWING + FOLLOW:
		attack_t = -1.0
		if attack_dir == "side":
			combo = (combo + 1) % 3
			combo_timer = COMBO_WINDOW
		if queued:
			_start_attack()


# ------------------------------------------------------------------ lantern: tap = fire, hold = heal
func _handle_spell(delta: float) -> void:
	if Input.is_action_just_pressed("spell") and light >= LIGHT_COST and attack_t < 0.0 and cast_t < 0.0 and hurt_t <= 0.0:
		spell_hold = 0.0
	if spell_hold >= 0.0:
		spell_hold += delta
		if spell_hold > 0.12 and randf() < 0.6:
			_charge_spark()
		tick_t -= delta
		if spell_hold > 0.1 and tick_t <= 0.0:
			main.sfx("mote", -8.0, 0.0, 1.6 + spell_hold)
			tick_t = 0.16 - spell_hold * 0.2                 # ticks speed up as it charges
		if spell_hold >= HOLD_HEAL:
			spell_hold = -1.0
			if hearts < max_hearts:
				heal_t = 0.0
			else:
				cast_t = 0.0
		elif not Input.is_action_pressed("spell"):
			spell_hold = -1.0
			cast_t = 0.0


func _update_cast(delta: float) -> void:
	if cast_t >= 0.0:
		var before := cast_t
		cast_t += delta
		if before < 0.15 and cast_t >= 0.15:
			var pulse := preload("res://scripts/pulse.gd").new()
			pulse.global_position = global_position + Vector2(0, -16)
			main.add_child(pulse)
			light -= LIGHT_COST
			main.sfx("clock", -2.0, 0.0, 1.3)
			main.sfx("fire", -6.0, 0.0, 1.4)
			main.add_shake(0.14, Vector2(1, 0.5))
			_hitstop(0.05)
		if cast_t >= 0.4:
			cast_t = -1.0
	if heal_t >= 0.0:
		var before_h := heal_t
		heal_t += delta
		if before_h < 0.05 and heal_t >= 0.05:
			hearts = min(max_hearts, hearts + 1)
			light -= LIGHT_COST
			rewind_time = Time.get_ticks_msec() / 1000.0
			main.rewind_fx(history, act.sprite_frames.get_frame_texture("a", 3), facing < 0, act.offset)
		if heal_t >= 0.45:
			heal_t = -1.0


func _charge_spark() -> void:
	var s := Node2D.new()
	var c := lantern_world() + Vector2.from_angle(randf() * TAU) * randf_range(10, 16)
	s.global_position = c
	s.draw.connect(func(): s.draw_rect(Rect2(-0.5, -0.5, 1, 1), Color(1.0, 0.85, 0.5)))
	main.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "global_position", lantern_world(), 0.22)
	tw.tween_callback(s.queue_free)


func _heal_burst() -> void:
	var p := CPUParticles2D.new()
	p.one_shot = true
	p.emitting = true
	p.amount = 24
	p.lifetime = 0.7
	p.explosiveness = 0.9
	p.direction = Vector2(0, -1)
	p.spread = 60.0
	p.initial_velocity_min = 30.0
	p.initial_velocity_max = 80.0
	p.gravity = Vector2(0, -40)
	p.color = Color(0.7, 0.95, 1.0)
	p.position = Vector2(0, -16)
	add_child(p)


# ------------------------------------------------------------------ visuals
func _update_visuals(_delta: float) -> void:
	var combo_act := attack_t >= 0.0 and attack_dir == "side"
	var side_act := cast_t >= 0.0 or heal_t >= 0.0 or spell_hold >= 0.0
	var ud_act := attack_t >= 0.0 and attack_dir != "side"
	body.visible = not (side_act or ud_act or combo_act)
	act.visible = side_act
	act_ud.visible = ud_act
	act_combo.visible = combo_act
	for s in [body, act, act_ud, act_combo]:
		s.flip_h = facing < 0
	body.offset.x = -17 if facing > 0 else -19
	for s in [act, act_ud, act_combo]:
		s.offset.x = -31 if facing > 0 else -33
	smear.visible = false
	var phase := 0 if attack_t < ANT else (1 if attack_t < ANT + SWING else 2)
	if attack_t >= 0.0:
		if attack_dir == "side":
			act_combo.frame = combo * 3 + phase
		else:
			act_ud.frame = (0 if phase == 0 else 1) if attack_dir == "up" else 2
		if phase >= 1 and attack_t < ANT + SWING + FOLLOW * 0.6:
			smear.visible = true
			var fade := 1.0 if phase == 1 else 1.0 - (attack_t - ANT - SWING) / (FOLLOW * 0.6)
			smear.modulate = Color(1, 1, 1, fade)
			smear.flip_h = facing < 0
			var big := 1.35 if attack_dir == "side" and combo == 2 else 1.0
			smear.scale = Vector2(big, big)
			match attack_dir:
				"side":
					smear.rotation = 0.0
					if combo == 2:                                   # thrust: a long straight streak of light
						smear.texture = thrust_tex
						smear.centered = false
						smear.offset = Vector2(0, -5) if facing > 0 else Vector2(-48, -5)
						smear.position = Vector2(10 * facing, -21)
						smear.scale = Vector2(1.0 + 0.3 * (1.0 - fade), 1.0)
						smear.flip_v = false
					else:
						smear.texture = smear_tex
						smear.centered = true
						smear.offset = Vector2.ZERO
						smear.position = Vector2(4 * facing, -18)
						smear.flip_v = combo == 1                       # the second hit rises from below
				"up":
					smear.texture = smear_tex
					smear.centered = true
					smear.offset = Vector2.ZERO
					smear.rotation = -PI / 2 * facing
					smear.position = Vector2(0, -36)
					smear.flip_v = false
				"down":
					smear.texture = smear_tex
					smear.centered = true
					smear.offset = Vector2.ZERO
					smear.rotation = PI / 2 * facing
					smear.position = Vector2(0, 4)
					smear.flip_v = false
	elif cast_t >= 0.0 or heal_t >= 0.0 or spell_hold >= 0.0:
		act.frame = 3
	elif dash_t >= 0.0:
		body.play("run")
		body.pause()
		body.frame = 2
	elif hurt_t > 0.0 or not is_on_floor():
		body.play("run")
		body.pause()
		body.frame = 3
	elif abs(velocity.x) > 1.0:
		body.play("run")
		body.pause()
		body.frame = int(dist / STEP_PX) % 8
	elif body.animation != "idle" or not body.is_playing():
		body.play("idle")
	# blink while invulnerable after a hit
	var blink := invuln > 0.0 and hurt_t <= 0.0 and int(invuln * 20) % 2 == 0
	for s in [body, act, act_ud, act_combo]:
		s.modulate = Color(1, 0.6, 0.6, 0.35) if blink else Color(1, 1, 1, 1)
	var charging := 0.0
	if spell_hold >= 0.0:
		charging = spell_hold / HOLD_HEAL * 2.5
	lantern.energy = (0.2 + 0.06 * light) + charging * 0.5
	lantern.position.x = 8 * facing


func _hitstop(t: float) -> void:
	Engine.time_scale = 0.05
	await get_tree().create_timer(t, true, false, true).timeout
	if not main.in_clock_moment:
		Engine.time_scale = 1.0


# ------------------------------------------------------------------ demo pilot (records the preview video)
var demo_time := 0.0
var demo_step := 0
var demo_wait := 0.0
var demo_count := 0


func _press(a: String, on: bool) -> void:
	if on:
		Input.action_press(a)
	else:
		Input.action_release(a)


func _tap(a: String) -> void:
	Input.action_press(a)
	_release_later(a)


func _release_later(a: String) -> void:
	await get_tree().process_frame
	await get_tree().process_frame
	Input.action_release(a)


func _enemy(kind: String) -> Node2D:
	for e in get_tree().get_nodes_in_group("enemy"):
		if e.alive() and e.name.begins_with(kind):
			return e
	return null


func _demo_inputs(delta: float) -> void:
	demo_time += delta
	demo_wait -= delta
	var steps: Array = main.DEMO_STEPS
	if demo_step >= steps.size():
		_press("right", false)
		return
	var s: Array = steps[demo_step]
	var done := false
	match s[0]:
		"run_to":
			_press("right", true)
			for cx in [292.0, 852.0]:
				if global_position.x > cx and global_position.x < cx + 5.0 and is_on_floor():
					_press("jump", true)
					demo_wait = 0.3
			if demo_wait < 0.0:
				_press("jump", false)
			if global_position.x >= s[1]:
				_press("right", false)
				_press("jump", false)
				done = true
		"combo":
			if demo_count >= s[2]:
				if attack_t < 0.0 and demo_wait <= 0.0:
					done = true
			elif demo_wait <= 0.0:
				var near: Node2D = null
				for en in get_tree().get_nodes_in_group("enemy"):
					if en.alive() and en.global_position.y > global_position.y - 30 and (near == null or abs(en.global_position.x - global_position.x) < abs(near.global_position.x - global_position.x)):
						near = en
				var gap: float = 0.0 if near == null else near.global_position.x - global_position.x
				if not is_on_floor():
					pass
				elif abs(gap) > 32.0 and attack_t < 0.0:
					_press("right", gap > 0)                   # step in again after knockback
				else:
					_press("right", false)
					_tap("attack")
					demo_count += 1
					demo_wait = s[1]
		"wait":
			if demo_wait <= -s[1]:
				done = true
		"wait_bat":
			var b := _enemy("Bat")
			if b == null:
				_press("up", false)
				done = true
			elif b.global_position.y < global_position.y - 28 and abs(b.global_position.x - global_position.x) < 14 and attack_t < 0.0:
				_press("up", true)
				_tap("attack")
				demo_wait = 0.2
			elif demo_wait < 0.0:
				_press("up", false)
		"pogo":
			var e := _enemy(s[1])
			if e == null:
				_press("down", false)
				_press("right", false)
				done = true
			else:
				var dxe: float = e.global_position.x - global_position.x
				if is_on_floor() and attack_t < 0.0 and demo_wait <= 0.0:
					_press("down", false)
					_tap("jump")
					demo_wait = 0.3
				_press("right", dxe > 3.0 and not is_on_floor())
				if not is_on_floor() and velocity.y > 0.0 and abs(dxe) < 12.0 and attack_t < 0.0:
					_press("down", true)
					_tap("attack")
		"dash_ember":
			for em in get_tree().get_nodes_in_group("ember"):
				if abs(em.global_position.x - global_position.x) < 16.0:
					_tap("dash")
					done = true
		"hold_spell":
			_press("spell", true)
			if demo_wait <= -s[1]:
				_press("spell", false)
				done = true
		"close_in":
			var tgt: Node2D = null
			for en in get_tree().get_nodes_in_group("enemy"):
				if en.alive() and (tgt == null or abs(en.global_position.x - global_position.x) < abs(tgt.global_position.x - global_position.x)):
					tgt = en
			if tgt == null:
				done = true
			else:
				var ddx: float = tgt.global_position.x - global_position.x
				_press("right", ddx > 30.0)
				_press("left", ddx < -30.0)
				if abs(ddx) <= 30.0:
					_press("right", false)
					_press("left", false)
					if ddx * facing < 0:
						_tap("right" if ddx > 0 else "left")
					done = true
		"tap_spell":
			_tap("spell")
			done = true
		"face":
			_tap("left" if s[1] < 0 else "right")
			done = true
	if done:
		if OS.get_environment("DBG") != "": print("%.2f step done %s x=%.0f" % [demo_time, str(s), global_position.x])
		demo_step += 1
		demo_wait = 0.0
		demo_count = 0
