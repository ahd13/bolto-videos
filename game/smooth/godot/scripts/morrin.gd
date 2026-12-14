extends Node2D
## Cut-out Morrin: Node2D bones + smooth sprites, legs by 2-bone IK.

signal struck(hit_index: int, tip: Vector2)

const L1 := 34.0          # thigh
const L2 := 30.0          # shin (knee -> ankle)
const ANKLE_H := 9.0      # ankle above ground
var CYCLE := 110.0      # px per full run cycle (two steps)
const STANCE := 0.40
const RUN_SPEED := 300.0

var tex := {}
var piv := {}
var bones := {}
var vel_x := 0.0
var target_vx := 0.0
var facing := 1
var phase := 0.0
var w_run := 0.0
var t := 0.0
var lunge := 0.0
var lunge_v := 0.0

# springs: [angle, velocity]
var spr_state := {}

# attack
var attacking := false
# air / dash / hurt
var airborne := false
var vy := 0.0
var air_vx := 0.0
var ground_y := 0.0
var land_t := 0.0
var dash_t := 0.0
var dash_dir := 1
var hurt_t := 0.0
var inv_t := 0.0
var kb_v := 0.0
var tuck := 0.0
var atk_blend := 0.0
var last_pose: Array = [20.0, 0.0, 0.0, 0.0, 0.0]
var atk_index := -1
var atk_t := 0.0
var atk_hit_done := false
var smear: Node2D

const ATTACKS := [
	# keys: [time, shoulder, elbow, blade, lean, dip]
	{"keys": [[0.0, 20, 0, 0, 0.0, 0], [0.10, 160, -50, -10, -0.06, 2], [0.17, 318, 0, 0, 0.10, -1], [0.34, 330, 8, 0, 0.04, 0]],
	 "swing": [0.10, 0.17], "hit": 0.14, "lunge": 90.0, "dur": 0.36},
	{"keys": [[0.0, 330, 8, 0, 0.04, 0], [0.09, 356, -20, 10, 0.08, 2], [0.16, 205, 0, 0, -0.04, -1], [0.33, 196, -10, 0, 0.0, 0]],
	 "swing": [0.09, 0.16], "hit": 0.13, "lunge": 90.0, "dur": 0.35},
	{"keys": [[0.0, 196, -10, 0, 0.0, 0], [0.13, 285, -115, 100, -0.10, 3], [0.19, 270, 0, 0, 0.16, -2], [0.42, 272, 0, 0, 0.06, 0]],
	 "swing": [0.13, 0.19], "hit": 0.17, "lunge": 300.0, "dur": 0.46},
	# 3: down slash in the air (pogo)
	{"keys": [[0.0, 300, 0, 0, 0.0, 0], [0.05, 290, -25, 0, -0.05, 0], [0.12, 412, 0, 0, 0.06, 0], [0.28, 402, 0, 0, 0.02, 0]],
	 "swing": [0.05, 0.12], "hit": 0.08, "lunge": 0.0, "dur": 0.28},
]


func _ready() -> void:
	mid = "--mid" in OS.get_cmdline_user_args()
	foot_keys = FOOT_KEYS_MID if mid else FOOT_KEYS
	hip_keys = HIP_KEYS_MID if mid else HIP_KEYS
	if mid:
		CYCLE = 160.0
	var f := FileAccess.open("res://art/pivots.json", FileAccess.READ)
	piv = JSON.parse_string(f.get_as_text())
	for n in piv.keys():
		var img := Image.load_from_file(ProjectSettings.globalize_path("res://art/%s.png" % n))
		img.generate_mipmaps()
		tex[n] = ImageTexture.create_from_image(img)
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--gait="):
			var v := a.substr(7).split(",")
			WALK_PERIOD = float(v[0])
			GAIT_AMP = float(v[1])
	_build()
	for k in ["boot_f", "boot_n"]:
		bones[k].get_child(0).scale = Vector2(0.425, 0.5)
	var a0: Vector2 = leg_fk(0.0, 1.0, 0.0)["ankle"]
	var a1: Vector2 = leg_fk(RUN_STANCE, 1.0, 0.0)["ankle"]
	walk_speed = (a0.x - a1.x) / (RUN_STANCE * WALK_PERIOD)
	print("walk speed ", walk_speed)


func load_tex(n: String) -> Texture2D:
	return tex[n]


func bone(name: String, parent: Node2D, pos: Vector2, part: String = "", z: int = 0) -> Node2D:
	var b := Node2D.new()
	b.name = name
	b.position = pos
	parent.add_child(b)
	if part != "":
		var s := Sprite2D.new()
		s.texture = tex[part]
		s.centered = false
		s.offset = -Vector2(piv[part][0], piv[part][1]) * 2.0
		s.scale = Vector2(0.5, 0.5)
		s.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
		s.z_as_relative = false
		s.z_index = z
		b.add_child(s)
	bones[name] = b
	return b


func _build() -> void:
	var rig := bone("rig", self, Vector2.ZERO)
	var hip := bone("hip", rig, Vector2(0, -68))
	# legs (far behind, near in front, both under the cloak)
	var tf := bone("thigh_f", hip, Vector2(-4, 0), "thigh_f", 10)
	var sf := bone("shin_f", tf, Vector2(0, L1), "shin_f", 10)
	bone("boot_f", sf, Vector2(0, L2), "boot_f", 11)
	var tn := bone("thigh_n", hip, Vector2(4, 0), "thigh_n", 13)
	var sn := bone("shin_n", tn, Vector2(0, L1), "shin_n", 13)
	bone("boot_n", sn, Vector2(0, L2), "boot_n", 14)
	var spine := bone("spine", hip, Vector2.ZERO)
	var neck := bone("neck", spine, Vector2(0, -50), "torso45", 16)
	bone("cape", neck, Vector2(-12, 8), "cape", 9)
	var skirt := bone("skirt", spine, Vector2(0, 0), "skirt45", 17)
	bone("watch", skirt, Vector2(20, 1), "watch", 18)
	var head := bone("head", neck, Vector2(1, 2), "head45", 20)
	var p1 := bone("pony1", head, Vector2(-27, -33), "pony1", 19)
	bone("pony2", p1, Vector2(0, 23), "pony2", 19)
	bone("collar", neck, Vector2(0, 0), "collar45", 21)
	# eye glow
	var g := Sprite2D.new()
	g.texture = tex["glow"]
	g.scale = Vector2(0.5, 0.5)
	g.position = Vector2(21, -29)
	g.modulate = Color(1, 1, 1, 0.75)
	var mat := CanvasItemMaterial.new()
	mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	g.material = mat
	g.z_as_relative = false
	g.z_index = 22
	head.add_child(g)
	bones["eyeglow"] = g
	# arm + clock-hand blade (only out while attacking)
	var sh := bone("shoulder", neck, Vector2(3, 11), "upper", 24)
	var fo := bone("fore", sh, Vector2(0, 21), "fore", 25)
	bone("blade", fo, Vector2(0, 19), "umbrella", 23)
	sh.visible = false
	smear = preload("res://scripts/smear.gd").new()
	smear.z_as_relative = false
	smear.z_index = 30
	rig.add_child(smear)
	for k in ["cape", "skirt", "pony1", "pony2", "watch", "lean"]:
		spr_state[k] = [0.0, 0.0]


func attack() -> void:
	if attacking:
		return
	atk_index = (atk_index + 1) % 3 if atk_index < 3 else 0
	attacking = true
	atk_t = 0.0
	atk_hit_done = false
	var a: Dictionary = ATTACKS[atk_index]
	get_parent().sfx("swing_heavy" if atk_index == 2 else "swing", -4.0, [1.0, 1.15, 0.85][atk_index])
	smear.start(atk_index, a)


func jump() -> void:
	if airborne:
		return
	airborne = true
	vy = -660.0
	air_vx = walk_speed * w_walk * facing
	if get_parent().has_method("sfx"):
		get_parent().sfx("jump", -6.0)


func dash(dir: int) -> void:
	if dash_t > 0.0:
		return
	dash_t = 0.2
	dash_dir = dir
	facing = dir
	inv_t = maxf(inv_t, 0.22)   # dash passes through attacks
	if get_parent().has_method("sfx"):
		get_parent().sfx("dash", -4.0)
	if get_parent().has_method("dash_fx"):
		get_parent().dash_fx(global_position, dir)


func hurt(dir: int) -> void:
	if inv_t > 0.0:
		return
	hurt_t = 0.35
	inv_t = 1.1
	kb_v = dir * 420.0
	attacking = false
	if not airborne:
		airborne = true
		vy = -280.0
		air_vx = 0.0
	if get_parent().has_method("sfx"):
		get_parent().sfx("hurt", -2.0)


func face(dir: int) -> void:
	facing = dir


func is_busy() -> bool:
	return hurt_t > 0.0 or dash_t > 0.0


func attack_down() -> void:
	if attacking:
		return
	atk_index = 3
	attacking = true
	atk_t = 0.0
	atk_hit_done = false
	var a: Dictionary = ATTACKS[3]
	get_parent().sfx("swing", -4.0, 1.25)
	smear.start(3, a)


func bounce() -> void:
	vy = -640.0
	airborne = true


func reset_combo() -> void:
	atk_index = -1


static func ease_io(x: float) -> float:
	return x * x * (3.0 - 2.0 * x)


func sample_keys(keys: Array, tt: float) -> Array:
	if tt <= keys[0][0]:
		return keys[0].slice(1)
	for i in range(keys.size() - 1):
		var k0: Array = keys[i]
		var k1: Array = keys[i + 1]
		if tt <= k1[0]:
			var u: float = (tt - k0[0]) / (k1[0] - k0[0])
			# swing segment: fast-out curve; others smooth
			var e: float = 1.0 - pow(1.0 - u, 3.0) if i == 1 else ease_io(u)
			var out := []
			for j in range(1, k0.size()):
				out.append(lerpf(k0[j], k1[j], e))
			return out
	return keys[-1].slice(1)


func spring(key: String, target: float, k: float, damp: float, dt: float) -> float:
	var s: Array = spr_state[key]
	var acc: float = (target - s[0]) * k - s[1] * damp
	s[1] += acc * dt
	s[0] += s[1] * dt
	return s[0]


func solve_leg(thigh: Node2D, shin: Node2D, boot: Node2D, hip_pos: Vector2, ankle: Vector2, foot_ang: float, body_rot: float) -> void:
	var d := ankle - hip_pos
	var dist: float = clampf(d.length(), 8.0, L1 + L2 - 0.05)
	var base: float = d.angle()
	var cb: float = clampf((L1 * L1 + dist * dist - L2 * L2) / (2.0 * L1 * dist), -1.0, 1.0)
	var thigh_dir: float = base - acos(cb)  # knee forward
	var knee := hip_pos + Vector2.from_angle(thigh_dir) * L1
	var shin_dir: float = (ankle - knee).angle()
	var tr: float = thigh_dir - PI / 2 - body_rot
	thigh.rotation = tr
	shin.rotation = shin_dir - thigh_dir
	boot.rotation = foot_ang - (shin_dir - PI / 2) - body_rot


const FOOT_KEYS_MID := [
	[20.0, 0.0, -0.15], [0.0, 0.0, 0.0], [-20.0, 0.0, 0.2], [-34.0, 8.0, 0.65],
	[-30.0, 18.0, 0.85], [-14.0, 26.0, 0.9], [4.0, 20.0, 0.4], [18.0, 8.0, -0.15],
]
const HIP_KEYS_MID := [66.0, 62.0, 66.0, 70.0]
var mid := false
const GAIT_HIP := [27.0, 24.0, 16.0, 6.0, -4.0, -12.0, -10.0, 9.0, 25.0, 31.0]
const GAIT_KNEE := [3.0, 15.0, 17.0, 10.0, 5.0, 12.0, 38.0, 62.0, 46.0, 14.0]
const GAIT_ANKLE := [0.0, -6.0, 2.0, 7.0, 10.0, 4.0, -15.0, -10.0, 2.0, 1.0]
var WALK_PERIOD := 0.40
var GAIT_AMP := 1.1
const RUN_H := 61.0
const RUN_HIP := [28.0, 20.0, 8.0, -6.0, -16.0, -12.0, 8.0, 30.0, 40.0, 36.0]
const RUN_KNEE := [20.0, 34.0, 26.0, 16.0, 24.0, 62.0, 100.0, 96.0, 60.0, 28.0]
const RUN_ANK := [2.0, 12.0, 14.0, 0.0, -22.0, -15.0, 0.0, 5.0, 3.0, 0.0]
const RUN_STANCE := 0.38
const RUN_LEAN := 0.17   # about 15 degrees forward, like a real runner
var walking := false
var w_walk := 0.0
var walk_phase := 0.0
var lock_leg := -1
var lock_x := 0.0
const FAR_DY := -5.0
var walk_s := 0.0
var walk_speed := 100.0
var leg_stance := [false, false]
var anchor := [0.0, 0.0]
var swing_off := [0.0, 0.0]
var foot_keys: Array = []
var hip_keys: Array = []
const FOOT_KEYS := [
	# one foot over a full cycle: as the front leg (poses 1-4), then as the back leg (poses 1-4)
	[13.0, 0.0, -0.12], [5.0, 0.0, 0.0], [-3.0, 0.0, 0.05], [-13.0, 4.0, 0.5],
	[-15.0, 3.0, 0.45], [-11.0, 15.0, 0.75], [0.0, 11.0, 0.45], [12.0, 7.0, -0.15],
]
const HIP_KEYS := [69.0, 64.0, 69.0, 74.0]
const KNEE_MAX := 13.0   # knee never goes further forward than this: stays under the cloak


static func cr(p0: float, p1: float, p2: float, p3: float, u: float) -> float:
	return 0.5 * (2.0 * p1 + (p2 - p0) * u + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * u * u + (3.0 * p1 - p0 - 3.0 * p2 + p3) * u * u * u)


func key_foot(p: float) -> Array:
	var n := foot_keys.size()
	var f: float = fposmod(p, 1.0) * n
	var i: int = int(f)
	var u: float = f - i
	var out := []
	for j in range(3):
		out.append(cr(foot_keys[(i - 1 + n) % n][j], foot_keys[i][j], foot_keys[(i + 1) % n][j], foot_keys[(i + 2) % n][j], u))
	out[1] = maxf(out[1], 0.0)
	return out


func key_hip(p: float) -> float:
	var n := hip_keys.size()
	var f: float = fposmod(p * 2.0, 1.0) * n
	var i: int = int(f)
	var u: float = f - i
	return cr(hip_keys[(i - 1 + n) % n], hip_keys[i], hip_keys[(i + 1) % n], hip_keys[(i + 2) % n], u)


func knee_x(hip_pos: Vector2, ankle: Vector2) -> float:
	var d := ankle - hip_pos
	var dist: float = clampf(d.length(), 8.0, L1 + L2 - 0.05)
	var cb: float = clampf((L1 * L1 + dist * dist - L2 * L2) / (2.0 * L1 * dist), -1.0, 1.0)
	return hip_pos.x + cos(d.angle() - acos(cb)) * L1


func gait(arr: Array, p: float) -> float:
	var n := arr.size()
	var f: float = fposmod(p, 1.0) * n
	var i: int = int(f)
	var u: float = f - i
	return cr(arr[(i - 1 + n) % n], arr[i], arr[(i + 1) % n], arr[(i + 2) % n], u)


func leg_fk(p: float, w: float, idle_x: float) -> Dictionary:
	# angles in radians: thigh (abs, 0 = straight down, + = back), knee (rel), ankle (rel)
	var hipf: float = deg_to_rad(gait(RUN_HIP, p)) * w * GAIT_AMP
	var knee: float = deg_to_rad(gait(RUN_KNEE, p)) * w * lerpf(1.0, GAIT_AMP, 0.6) + deg_to_rad(3.0) * (1.0 - w)
	var ank: float = deg_to_rad(gait(RUN_ANK, p)) * w
	var idle_th: float = -asin(clampf(idle_x / (L1 + L2), -1.0, 1.0)) * (1.0 - w)
	var th: float = -hipf - idle_th
	var sh: float = knee
	var ft: float = -ank
	var kn := Vector2(0, L1).rotated(th)
	var an := kn + Vector2(0, L2).rotated(th + sh)
	var fa: float = th + sh + ft
	var heel := an + Vector2(-7, 9).rotated(fa)
	var toe := an + Vector2(16, 9).rotated(fa)
	return {"th": th, "sh": sh, "ft": ft, "ankle": an, "heel": heel, "toe": toe,
		"fa": fa}


func foot_cycle(p: float) -> Array:
	# returns [x, lift, angle] relative to hip for a running foot at phase p (0..1)
	var a: float = CYCLE * STANCE * 0.5
	p = fposmod(p, 1.0)
	if p < STANCE:
		var u: float = p / STANCE
		var x: float = lerpf(a, -a, u)
		var ang := 0.0
		var lift := 0.0
		if u > 0.6:
			var r: float = (u - 0.6) / 0.4
			ang = 0.4 * r * r
			lift = 11.0 * sin(ang)
		return [x, lift, ang]
	var s: float = (p - STANCE) / (1.0 - STANCE)
	# x: stays back while the heel kicks up, then swings through and reaches forward
	var e: float = ease_io(clampf((s - 0.08) / 0.84, 0.0, 1.0))
	var xs: float = lerpf(-a, a + 2.0, e)
	# lift peaks early (heel kick behind), back near the ground before the reach
	var lift2: float = 0.0
	if s < 0.78:
		lift2 = 13.0 * pow(sin(PI * s / 0.78), 0.9)
	var ang2: float = 0.0
	if s < 0.45:
		ang2 = lerpf(0.4, 0.5, s / 0.45)
	elif s < 0.85:
		ang2 = lerpf(0.5, -0.12, ease_io((s - 0.45) / 0.4))
	else:
		ang2 = lerpf(-0.12, 0.0, (s - 0.85) / 0.15)
	return [xs, lift2, ang2]


func _process(dt: float) -> void:
	t += dt
	# movement
	var accel: float = 2400.0 if absf(target_vx) > absf(vel_x) else 2000.0
	vel_x = move_toward(vel_x, target_vx, accel * dt)
	# he can swing while running (legs keep going, a bit slower), like a real action game
	if ground_y == 0.0:
		ground_y = position.y
	walking = absf(target_vx) > 1.0 and not airborne and dash_t <= 0.0 and hurt_t <= 0.0
	var w_target: float = (0.75 if attacking else 1.0) if walking else 0.0
	inv_t = maxf(0.0, inv_t - dt)
	hurt_t = maxf(0.0, hurt_t - dt)
	land_t = maxf(0.0, land_t - dt)
	if dash_t > 0.0:
		dash_t -= dt
		position.x += dash_dir * 880.0 * dt
	if absf(kb_v) > 1.0:
		position.x += kb_v * dt
		kb_v = move_toward(kb_v, 0.0, 1400.0 * dt)
	if airborne:
		vy += 1750.0 * dt
		if attacking and vy > 0.0:
			vy = minf(vy, 170.0)   # a short hang while swinging in the air
		position.y += vy * dt
		if absf(target_vx) > 1.0 and hurt_t <= 0.0:
			air_vx = move_toward(air_vx, signf(target_vx) * 300.0, 1600.0 * dt)
		position.x += air_vx * dt
		if position.y >= ground_y:
			position.y = ground_y
			airborne = false
			land_t = 0.14
			vy = 0.0
	tuck = move_toward(tuck, 1.0 if airborne else 0.0, dt * 9.0)
	# blink while invulnerable after a hit
	modulate = Color(1, 0.55, 0.55) if hurt_t > 0.2 else (Color(1, 1, 1, 0.45 if int(inv_t * 16.0) % 2 == 0 else 1.0) if inv_t > 0.25 and hurt_t <= 0.0 else Color.WHITE)
	w_walk = move_toward(w_walk, w_target, dt * 6.0)  # snappy start/stop
	walk_phase = fposmod(walk_phase + dt / WALK_PERIOD * w_walk, 1.0)
	vel_x = 0.0
	var step: float = walk_speed * w_walk * dt
	walk_s += step
	position.x += (lunge_v * facing) * dt + step * facing
	lunge_v = move_toward(lunge_v, 0.0, 1800.0 * dt)
	if absf(target_vx) > 1.0 and not attacking and dash_t <= 0.0 and hurt_t <= 0.0:
		facing = 1 if target_vx > 0 else -1
	scale.x = facing
	var spd: float = absf(vel_x)
	w_run = w_walk
	phase = fposmod(phase + (spd + absf(lunge_v)) * dt / CYCLE, 1.0)

	# body height + lean
	var breathe: float = sin(t * 2.4)
	var hip_h := 0.0
	# lean is a spring: tips in when he starts, rocks back (skid) when he stops
	var lean_t: float = RUN_LEAN * w_walk + (0.32 if dash_t > 0.0 else 0.0) - (0.35 if hurt_t > 0.0 else 0.0) + (0.08 if airborne and vy < 0.0 else 0.0)
	var lean: float = spring("lean", lean_t, 140.0, 16.0, dt)
	# attack pose, blended in and out so the arm never pops
	var pose: Array = [20.0, 0.0, 0.0, 0.0, 0.0]
	if attacking:
		atk_t += dt
		var a: Dictionary = ATTACKS[atk_index]
		last_pose = sample_keys(a["keys"], atk_t)
		atk_blend = move_toward(atk_blend, 1.0, dt / 0.05)
		if not atk_hit_done and atk_t >= a["swing"][0]:
			lunge_v = a["lunge"]
			atk_hit_done = true
			_check_hit(a)
		if atk_t >= a["dur"]:
			attacking = false
	else:
		atk_blend = move_toward(atk_blend, 0.0, dt / 0.18)
		# settle the arm back toward rest while it fades
		last_pose[0] = lerpf(last_pose[0], 380.0 if last_pose[0] > 200.0 else 20.0, 1.0 - pow(0.001, dt))
		last_pose[1] = lerpf(last_pose[1], 0.0, 1.0 - pow(0.001, dt))
		last_pose[2] = lerpf(last_pose[2], 0.0, 1.0 - pow(0.001, dt))
	var e: float = ease_io(atk_blend)
	for j in range(5):
		pose[j] = lerpf(pose[j], last_pose[j], e) if j > 0 else last_pose[0]
	var shoulder_ang: float = pose[0]
	var elbow: float = pose[1]
	var blade_rel: float = pose[2]
	lean += pose[3] * e
	var dip: float = pose[4] * e
	bones["shoulder"].visible = atk_blend > 0.01
	bones["shoulder"].modulate.a = clampf(atk_blend * 1.6, 0.0, 1.0)
	var hip: Node2D = bones["hip"]
	hip.position = Vector2(0, -hip_h + dip)
	bones["spine"].rotation = lean
	bones["head"].rotation = -0.45 * lean
	# legs: human walk from gait angle curves (FK), feet locked to the ground
	var wide: float = e * (1.0 - w_walk)
	var stance_x := [lerpf(-6.0, -13.0, wide), lerpf(7.0, 13.0, wide)]
	var legs := []
	for i in range(2):
		legs.append(leg_fk(walk_phase + 0.5 * i, w_walk, stance_x[i]))
	# smooth ground contact (soft max of heels/toes) so the body never jolts
	var kk := 1.4
	var acc := 0.0
	for li in range(2):
		var L: Dictionary = legs[li]
		var dy := 0.0
		acc += exp(kk * (L["heel"].y - dy)) + exp(kk * (L["toe"].y - dy))
	var low: float = log(acc) / kk - 0.6
	# real run: body dips while a foot is on the ground, rises in the air (both feet off)
	var q: float = fposmod(walk_phase * 2.0, 1.0)
	var st2: float = RUN_STANCE * 2.0
	# one smooth wave per step: lowest mid-stance, highest mid-flight
	var hh: float = RUN_H - 1.8 * cos(TAU * (q - st2 * 0.5))
	hip.position = Vector2(0, -lerpf(low, hh, w_walk) + dip)
	for i in range(2):
		var key := "f" if i == 0 else "n"
		var L: Dictionary = legs[i]
		var hp := hip.position + (Vector2(-7.0, FAR_DY) if i == 0 else Vector2(9.0, 0.0))
		var ank: Vector2 = hp + L["ankle"]
		var p_leg: float = fposmod(walk_phase + 0.5 * i, 1.0)
		var stance: bool = p_leg < RUN_STANCE and w_walk > 0.05
		if stance:
			if not leg_stance[i]:
				anchor[i] = walk_s + ank.x          # foot strike: pin the foot to the ground
			ank.x = anchor[i] - walk_s
			# planted: ankle on the ground, heel lifts as the foot rolls to the toes
			var roll: float = maxf(0.0, sin(L["fa"])) * 14.0
			ank.y = lerpf(ank.y, -ANKLE_H - roll, w_walk)
		else:
			if leg_stance[i]:
				swing_off[i] = (anchor[i] - walk_s) - ank.x   # toe off: start from where the foot was
			var u: float = clampf((p_leg - RUN_STANCE) / 0.3, 0.0, 1.0)
			ank.x += swing_off[i] * (1.0 - ease_io(u))
			# reach down for the next foot strike, never through the ground
			if p_leg > 0.86:
				ank.y = lerpf(ank.y, -ANKLE_H, ease_io((p_leg - 0.86) / 0.14) * w_walk)
			ank.y = minf(ank.y, -ANKLE_H - maxf(0.0, sin(L["fa"])) * 14.0)
		leg_stance[i] = stance
		solve_leg(bones["thigh_" + key], bones["shin_" + key], bones["boot_" + key], hp, ank, L["fa"], 0.0)
		bones["thigh_" + key].position = Vector2(-7.0, FAR_DY) if i == 0 else Vector2(9.0, 0.0)
	# air pose: knees tucked; landing squash
	if tuck > 0.001:
		var e2: float = ease_io(tuck)
		hip.position.y = lerpf(hip.position.y, -66.0, e2)
		for pair in [["f", -1.0, 1.7], ["n", -0.35, 1.0]]:
			var th: Node2D = bones["thigh_" + pair[0]]
			var sh2: Node2D = bones["shin_" + pair[0]]
			th.rotation = lerp_angle(th.rotation, pair[1], e2)
			sh2.rotation = lerp_angle(sh2.rotation, pair[2], e2)
			bones["boot_" + pair[0]].rotation = lerp_angle(bones["boot_" + pair[0]].rotation, 0.35, e2)
	if land_t > 0.0:
		hip.position.y += sin(land_t / 0.14 * PI) * 7.0
	# secondary motion (springs; cloth hangs back and down, never flies out)
	var bob: float = -cos(TAU * 2.0 * walk_phase) * w_run
	var cape_ang: float = spring("cape", 0.04 + 0.08 * w_run + 0.01 * bob + 0.03 * breathe * (1.0 - w_run), 90.0, 11.0, dt)
	bones["cape"].rotation = cape_ang
	bones["skirt"].rotation = spring("skirt", 0.08 * w_run + 0.012 * sin(TAU * 2.0 * walk_phase) * w_run, 90.0, 14.0, dt)
	var sk_len: float = 1.22
	var hb: float = 0.0
	bones["skirt"].scale = Vector2(1.0 + 0.04 * w_run - 0.02 * hb, sk_len * (1.0 + 0.03 * hb))
	bones["neck"].scale = Vector2(1.0 - 0.012 * hb, 1.0 + 0.018 * hb)
	var p1: float = spring("pony1", 0.12 + 0.32 * w_run - 0.04 * bob - lean, 70.0, 8.0, dt)
	bones["pony1"].rotation = p1
	bones["pony2"].rotation = spring("pony2", 0.05 + 0.16 * w_run + 0.03 * bob, 55.0, 6.0, dt)
	bones["watch"].rotation = spring("watch", 0.15 * w_run + 0.03 * bob - lean * 0.5, 60.0, 5.0, dt)
	bones["eyeglow"].modulate.a = 0.6 + 0.15 * sin(t * 3.1)
	# arm
	bones["shoulder"].rotation = deg_to_rad(shoulder_ang)
	bones["fore"].rotation = deg_to_rad(elbow)
	bones["blade"].rotation = deg_to_rad(blade_rel)
	if attacking:
		smear.track(atk_t, shoulder_world(), blade_tip(), blade_grip())


func shoulder_world() -> Vector2:  # in rig space
	return bones["rig"].to_local(bones["shoulder"].global_position)


func blade_tip() -> Vector2:
	return bones["rig"].to_local(bones["blade"].to_global(Vector2(0, 66)))


func blade_grip() -> Vector2:
	return bones["rig"].to_local(bones["blade"].to_global(Vector2(0, 8)))


func _check_hit(a: Dictionary) -> void:
	# deferred to the hit moment
	var delay: float = a["hit"] - a["swing"][0]
	get_tree().create_timer(delay, false).timeout.connect(func():
		struck.emit(atk_index, bones["blade"].to_global(Vector2(0, 50))))
