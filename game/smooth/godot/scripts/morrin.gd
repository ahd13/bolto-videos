extends Node2D
## Cut-out Morrin: Node2D bones + smooth sprites, legs by 2-bone IK.

signal struck(hit_index: int, tip: Vector2)
signal started(hit_index: int)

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
var assist_dx := -1.0   # distance to the nearest enemy in front (set by main), used to close the gap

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
var buf_t := 0.0
var combo_idle := 0.0
const BUF := 0.22
const COMBO_WINDOW := 0.55

const ATK_0 := [
	# composed nail-fighter rhythm: almost no wind-up, one crisp horizontal arc, a short held
	# extension, then a deliberate recovery. No stabs. Slashes alternate up / down.
	# angles: 270 = arm level forward, lower = up, higher = down
	# keys: [time, shoulder, elbow, blade, lean, dip]
	# 1: quick straight cut forward
	{"keys": [[0.0, 380, 0, 0, 0.0, 0], [0.04, 318, -30, 20, -0.04, 1], [0.08, 268, 0, 0, 0.07, 0], [0.30, 330, -4, 0, 0.02, 0]],
	 "swing": [0.04, 0.08], "hit": 0.06, "lunge": 60.0, "dur": 0.30, "cancel": 0.22, "arc": true},
	# 2: low-to-high rising cut (arm starts low behind, sweeps up through the target)
	{"keys": [[0.0, 330, -4, 0, 0.02, 0], [0.05, 392, -10, 30, 0.0, 4], [0.10, 214, 0, 0, 0.09, -2], [0.32, 300, -4, 0, 0.02, 0]],
	 "swing": [0.05, 0.10], "hit": 0.075, "lunge": 80.0, "dur": 0.32, "cancel": 0.24, "arc": true},
	# 3: heavy overhead chop: rear back, then slam down hard
	{"keys": [[0.0, 340, -4, 0, 0.02, 0], [0.10, 200, -35, 40, -0.12, -3], [0.16, 312, 0, 0, 0.15, 7], [0.48, 336, -4, 0, 0.03, 0]],
	 "swing": [0.10, 0.16], "hit": 0.13, "lunge": 120.0, "dur": 0.48, "cancel": 0.48, "arc": true},
]

# set 1: fencer, quick and precise: wrist flick, full umbrella twirl, long lunge
const ATK_1 := [
	{"keys": [[0.0, 380, 0, 0, 0.0, 0], [0.04, 322, -40, -55, -0.04, 1], [0.08, 280, -8, 35, 0.06, 0], [0.26, 332, -4, 0, 0.02, 0]],
	 "swing": [0.04, 0.08], "hit": 0.06, "lunge": 90.0, "dur": 0.26, "cancel": 0.18, "arc": true},
	{"keys": [[0.0, 332, -4, 0, 0.02, 0], [0.03, 300, -20, 0, -0.02, 1], [0.12, 272, 0, -400, 0.07, 0], [0.30, 330, -4, 0, 0.02, 0]],
	 "swing": [0.03, 0.12], "hit": 0.09, "lunge": 100.0, "dur": 0.30, "cancel": 0.22, "arc": true},
	{"keys": [[0.0, 330, -4, 0, 0.02, 0], [0.07, 345, -50, 20, -0.10, 3], [0.12, 266, 0, -10, 0.20, -2], [0.40, 330, -4, 0, 0.03, 0]],
	 "swing": [0.07, 0.12], "hit": 0.10, "lunge": 340.0, "dur": 0.40, "cancel": 0.40, "arc": true},
]

# set 2: heavy, whole-body: overhead slam, backhand sweep, open-umbrella bash
const ATK_2 := [
	{"keys": [[0.0, 380, 0, 0, 0.0, 0], [0.09, 195, -35, 30, -0.14, -4], [0.15, 318, 0, 0, 0.16, 8], [0.42, 338, -4, 0, 0.03, 0]],
	 "swing": [0.09, 0.15], "hit": 0.12, "lunge": 130.0, "dur": 0.42, "cancel": 0.34, "arc": true},
	{"keys": [[0.0, 338, -4, 0, 0.03, 0], [0.08, 372, -20, 40, -0.12, 4], [0.14, 245, 0, -20, 0.14, -3], [0.40, 334, -4, 0, 0.03, 0]],
	 "swing": [0.08, 0.14], "hit": 0.11, "lunge": 130.0, "dur": 0.40, "cancel": 0.32, "arc": true},
	{"keys": [[0.0, 334, -4, 0, 0.03, 0], [0.10, 350, -60, 20, -0.14, 5], [0.17, 264, 0, 0, 0.22, -2], [0.52, 338, -4, 0, 0.03, 0]],
	 "swing": [0.10, 0.17], "hit": 0.14, "lunge": 230.0, "dur": 0.52, "cancel": 0.52, "arc": true},
]

# set 3: martial arts mix: double jab, backfist, rising kick-style finisher
const ATK_3 := [
	{"keys": [[0.0, 380, 0, 0, 0.0, 0], [0.03, 300, -45, 10, -0.03, 1], [0.065, 270, 0, 0, 0.08, 0], [0.18, 300, -10, 0, 0.02, 0]],
	 "swing": [0.03, 0.065], "hit": 0.05, "lunge": 70.0, "dur": 0.18, "cancel": 0.11, "arc": true},
	{"keys": [[0.0, 300, -10, 0, 0.02, 0], [0.03, 292, -40, 10, -0.03, 1], [0.065, 262, 0, 0, 0.09, 0], [0.18, 300, -10, 0, 0.02, 0]],
	 "swing": [0.03, 0.065], "hit": 0.05, "lunge": 70.0, "dur": 0.18, "cancel": 0.11, "arc": true},
	{"keys": [[0.0, 300, -10, 0, 0.02, 0], [0.08, 405, -10, 40, -0.10, 6], [0.14, 205, 0, -30, 0.16, -3], [0.46, 330, -4, 0, 0.03, 0]],
	 "swing": [0.08, 0.14], "hit": 0.11, "lunge": 170.0, "dur": 0.46, "cancel": 0.46, "arc": true},
]

const ATK_SETS := [ATK_0, ATK_1, ATK_2, ATK_3]
const ATK_DOWN := [
	# 4: down slash in the air (pogo)
	{"keys": [[0.0, 300, 0, 0, 0.0, 0], [0.05, 290, -25, 0, -0.04, 0], [0.10, 412, 0, 0, 0.04, 0], [0.26, 402, 0, 0, 0.02, 0]],
	 "swing": [0.05, 0.10], "hit": 0.075, "lunge": 0.0, "dur": 0.26, "cancel": 0.26}
]
var ATTACKS: Array = []


func _init() -> void:
	for a0 in OS.get_cmdline_user_args():
		if a0.begins_with("--turn="):
			turn_mode = int(a0.substr(7))
		if a0.begins_with("--um="):
			um_mode = int(a0.substr(5))
		if a0.begins_with("--stop="):
			stop_mode = int(a0.substr(7))
	var mv := 2
	for ar in OS.get_cmdline_user_args():
		if ar.begins_with("--mv="):
			mv = int(ar.substr(5))
	ATTACKS = ATK_SETS[mv] + ATK_DOWN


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
	rig.scale = Vector2(0.64, 0.64)   # shorter, more compact hero
	var hip := bone("hip", rig, Vector2(0, -68))
	# legs (far behind, near in front, both under the cloak)
	var tf := bone("thigh_f", hip, Vector2(-4, 0), "thigh_f", 10)
	var sf := bone("shin_f", tf, Vector2(0, L1), "shin_f", 10)
	bone("boot_f", sf, Vector2(0, L2), "boot_f", 11)
	var tn := bone("thigh_n", hip, Vector2(4, 0), "thigh_n", 13)
	var sn := bone("shin_n", tn, Vector2(0, L1), "shin_n", 13)
	bone("boot_n", sn, Vector2(0, L2), "boot_n", 14)
	var spine := bone("spine", hip, Vector2.ZERO)
	var neck := bone("neck", spine, Vector2(0, -50), "coat_torso", 16)
	bone("cape", neck, Vector2(-12, 8), "", 9)
	var skirt := bone("skirt", spine, Vector2(0, 0), "coat_skirt", 17)
	bone("watch", skirt, Vector2(20, 1), "", 18)
	var head := bone("head", neck, Vector2(1, 2), "head45", 20)
	bone("bangs", head, Vector2(3, -46), "bangs", 21)
	var hf := bone("headf", head, Vector2.ZERO, "head_front", 20)
	hf.visible = false
	var p1 := bone("pony1", head, Vector2(-27, -33), "pony1", 19)
	bone("pony2", p1, Vector2(0, 23), "pony2", 19)
	bone("collar", neck, Vector2(0, 0), "coat_collar", 21)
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
	var bl := bone("blade", fo, Vector2(0, 19), "umbrella", 23)
	# hidden sword-cane: a slim steel blade slides out of the umbrella shaft during attacks
	var edge := Polygon2D.new()
	edge.name = "edge"
	edge.polygon = PackedVector2Array([Vector2(-3.2, 60), Vector2(3.2, 60), Vector2(2.4, 86), Vector2(0, 94), Vector2(-2.4, 86)])
	edge.color = Color(0.07, 0.07, 0.11)
	edge.z_as_relative = false
	edge.z_index = 22
	bl.add_child(edge)
	var steel := Polygon2D.new()
	steel.name = "steel"
	steel.polygon = PackedVector2Array([Vector2(-1.6, 62), Vector2(1.6, 62), Vector2(1.0, 84), Vector2(0, 91), Vector2(-1.0, 84)])
	steel.color = Color(0.93, 0.95, 1.0)
	steel.z_as_relative = false
	steel.z_index = 22
	bl.add_child(steel)
	# scabbard for the umbrella: leather sheath on the belt, grip + crook poking out at the front hip
	var sheath := Node2D.new()
	sheath.name = "sheath"
	sheath.position = Vector2(15, -5)
	sheath.rotation = 0.81
	spine.add_child(sheath)
	bones["sheath"] = sheath
	var grip := Node2D.new()
	grip.name = "grip"
	sheath.add_child(grip)
	bones["grip"] = grip
	var dark := Color(0.05, 0.04, 0.09)
	var purple := Color(0.30, 0.15, 0.46)
	var fold := Color(0.20, 0.09, 0.32)
	# the whole umbrella rests here: furled canopy (clearly umbrella), crook handle, held by two leather loops
	var parts := [
		[sheath, [Vector2(-6.6, 3), Vector2(6.6, 3), Vector2(5.6, 40), Vector2(0, 58), Vector2(-5.6, 40)], dark, 19],       # outline
		[sheath, [Vector2(-5.2, 4), Vector2(5.2, 4), Vector2(4.4, 40), Vector2(0, 55), Vector2(-4.4, 40)], purple, 19],     # furled canopy
		[sheath, [Vector2(-5.2, 4), Vector2(-2.0, 4), Vector2(-1.4, 40), Vector2(0, 55), Vector2(-4.4, 40)], fold, 19],     # fold shadow
		[sheath, [Vector2(0.8, 6), Vector2(2.0, 6), Vector2(1.8, 40), Vector2(0.9, 50)], Color(0.45, 0.28, 0.62), 19],      # fold highlight
		[sheath, [Vector2(-6.0, 22), Vector2(6.0, 22), Vector2(5.8, 26), Vector2(-5.8, 26)], Color(0.85, 0.68, 0.3), 19],  # gold tie
		[sheath, [Vector2(-1.4, 55), Vector2(1.4, 55), Vector2(1.0, 66), Vector2(-1.0, 66)], Color(0.85, 0.68, 0.3), 19],  # ferrule tip
		[sheath, [Vector2(-7.4, 9), Vector2(7.4, 9), Vector2(7.4, 14), Vector2(-7.4, 14)], Color(0.1, 0.09, 0.13), 20],    # leather loop 1
		[sheath, [Vector2(-7.4, 33), Vector2(7.4, 33), Vector2(7.4, 38), Vector2(-7.4, 38)], Color(0.1, 0.09, 0.13), 20],  # leather loop 2
		[grip, [Vector2(-2.4, -12), Vector2(2.4, -12), Vector2(2.8, 4), Vector2(-2.8, 4)], Color(0.16, 0.09, 0.07), 19],   # handle shaft
		[grip, [Vector2(-3.4, 0), Vector2(3.4, 0), Vector2(3.4, 3.5), Vector2(-3.4, 3.5)], Color(0.85, 0.68, 0.3), 19],    # gold ring
	]
	for pt in parts:
		var pg := Polygon2D.new()
		pg.polygon = PackedVector2Array(pt[1])
		pg.color = pt[2]
		pg.z_as_relative = false
		pg.z_index = pt[3]
		pt[0].add_child(pg)
	# the curved crook of the handle (an umbrella's unmistakable J)
	var crook := Line2D.new()
	var cp := PackedVector2Array()
	for i in range(0, 11):
		var ang: float = PI * 0.0 + float(i) / 10.0 * PI * 1.15
		cp.append(Vector2(-6.0 + 6.0 * cos(PI - ang) * -1.0 * -1.0, -12.0 - 6.0 * sin(ang)))
	crook.points = cp
	crook.width = 4.6
	crook.default_color = Color(0.16, 0.09, 0.07)
	crook.z_as_relative = false
	crook.z_index = 19
	crook.begin_cap_mode = Line2D.LINE_CAP_ROUND
	crook.end_cap_mode = Line2D.LINE_CAP_ROUND
	grip.add_child(crook)
	sh.visible = false
	smear = preload("res://scripts/smear.gd").new()
	smear.z_as_relative = false
	smear.z_index = 30
	rig.add_child(smear)
	for k in ["cape", "skirt", "pony1", "pony2", "watch", "lean", "bangs", "ik"]:
		spr_state[k] = [0.0, 0.0]


func attack() -> void:
	if attacking:
		buf_t = BUF
		return
	_start_attack()


func _start_attack() -> void:
	atk_index = (atk_index + 1) % 3 if atk_index < 3 else 0
	buf_t = 0.0
	combo_idle = 0.0
	attacking = true
	atk_t = 0.0
	atk_hit_done = false
	var a: Dictionary = ATTACKS[atk_index]
	get_parent().sfx("swing_heavy" if atk_index == 2 else "swing", -4.0, [1.0, 1.15, 0.85][atk_index])
	smear.start(atk_index, a)
	started.emit(atk_index)


var jumps_left := 1
var jump_pre := 0.0
var jump_buf := 0.0
var launching := false
var flip_t := 0.0
var prev_facing := 1
var stop_mode := 0
var turn_mode := 3
var turn_dip := 0.0
var drawn_t := 0.0
var um_mode := 0
var stop_t := 9.0
var prev_wt := 0.0
var idle_w := 1.0
var turn_k := 1.0
var air_s := 0.0   # smoothed vertical speed, -1 falling .. 1 rising


func jump_release() -> void:
	# let go early = short hop (variable jump height)
	if airborne and vy < -220.0:
		vy *= 0.45


func jump() -> void:
	if airborne:
		if jumps_left <= 0 or hurt_t > 0.0:
			if position.y > ground_y - 90.0 and vy > 0.0:
				jump_buf = 0.12      # pressed just before landing: jump the moment he lands
			return
		# double jump: a lighter second push with a little ring of light under the feet
		jumps_left -= 1
		flip_t = 0.42
		vy = -520.0
		attacking = false
		buf_t = 0.0
		var par = get_parent()
		if par.get("fx") != null:
			par.fx.items.append({"k": "ring", "p": global_position + Vector2(0, -4), "life": 0.0, "max": 0.22, "r": 34.0})
		if par.has_method("sfx"):
			par.sfx("jump", -8.0, 1.25)
		return
	if not launching:
		if jump_pre <= 0.0:
			jump_pre = 0.05     # crouch first, then launch
		return
	airborne = true
	jumps_left = 1
	vy = -660.0
	air_vx = walk_speed * w_walk * facing
	if get_parent().has_method("sfx"):
		get_parent().sfx("jump", -6.0)


func dash(dir: int) -> void:
	if dash_t > 0.0:
		return
	if attacking and atk_t > ATTACKS[atk_index]["swing"][1]:
		attacking = false   # dash cancels swing recovery
		buf_t = 0.0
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
	vy = -500.0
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
	var w_target: float = (0.0 if (attacking and not airborne) else 1.0) if walking else 0.0
	inv_t = maxf(0.0, inv_t - dt)
	hurt_t = maxf(0.0, hurt_t - dt)
	land_t = maxf(0.0, land_t - dt)
	jump_buf = maxf(0.0, jump_buf - dt)
	if jump_pre > 0.0:
		jump_pre -= dt
		if jump_pre <= 0.0:
			launching = true
			jump()
			launching = false
	if dash_t > 0.0:
		dash_t -= dt
		position.x += dash_dir * 880.0 * dt
	if absf(kb_v) > 1.0:
		position.x += kb_v * dt
		kb_v = move_toward(kb_v, 0.0, 1400.0 * dt)
	if airborne:
		vy += (1750.0 if vy < 0.0 else 2350.0) * dt   # heavier fall: snappy, readable arc
		if attacking and vy > 0.0:
			vy = minf(vy, 210.0)   # a short hang while swinging in the air
		position.y += vy * dt
		if absf(target_vx) > 1.0 and hurt_t <= 0.0:
			air_vx = move_toward(air_vx, signf(target_vx) * 300.0, 1600.0 * dt)
		position.x += air_vx * dt
		if position.y >= ground_y:
			position.y = ground_y
			airborne = false
			land_t = 0.14
			jumps_left = 1
			vy = 0.0
			if jump_buf > 0.0:
				jump_buf = 0.0
				jump()
	tuck = move_toward(tuck, 1.0 if airborne else 0.0, dt * 9.0)
	# blink while invulnerable after a hit
	modulate = Color(1, 0.55, 0.55) if hurt_t > 0.2 else (Color(1, 1, 1, 0.45 if int(inv_t * 16.0) % 2 == 0 else 1.0) if inv_t > 0.25 and hurt_t <= 0.0 else Color.WHITE)
	if w_target < 0.5 and prev_wt >= 0.5 and w_walk > 0.6:
		stop_t = 0.0
		if stop_mode == 2 and get_parent() and get_parent().get("fx"):
			get_parent().fx.dust(global_position + Vector2(-facing * 10.0, 0.0), 6, 0.9)
	prev_wt = w_target
	stop_t += dt
	var stop_rate: float = [3.4, 5.0, 9.0, 2.4][stop_mode]
	w_walk = move_toward(w_walk, w_target, dt * (6.0 if w_target > w_walk else stop_rate))
	walk_phase = fposmod(walk_phase + dt / WALK_PERIOD * w_walk, 1.0)
	vel_x = 0.0
	var step: float = walk_speed * w_walk * dt
	walk_s += step
	position.x += (lunge_v * facing) * dt + step * facing
	lunge_v = move_toward(lunge_v, 0.0, 1800.0 * dt)
	if absf(target_vx) > 1.0 and not attacking and dash_t <= 0.0 and hurt_t <= 0.0:
		facing = 1 if target_vx > 0 else -1
	if facing != prev_facing:
		prev_facing = facing
		walk_phase = fposmod(walk_phase + 0.5, 1.0)   # mirrored feet swap roles so they stay where they were
		turn_k = -1.0     # keeps the old look for one frame, then rotates through side-on to the new side
		if turn_mode > 0:
			# hair, coat and watch keep their world position through the flip, then swing across (no mirror pop)
			for k in ["pony1", "pony2", "bangs", "cape", "skirt", "watch"]:
				spr_state[k][0] = -spr_state[k][0]
				spr_state[k][1] = -spr_state[k][1] + (6.0 if k != "skirt" else 3.0) + (4.0 if turn_mode == 6 else 0.0)
			spr_state["lean"][1] -= 3.0
			turn_dip = 1.0
			if (turn_mode != 2 and turn_mode < 4 or turn_mode == 6) and get_parent() and get_parent().get("fx"):
				get_parent().fx.dust(global_position + Vector2(-facing * 6.0, 0.0), 5, 0.8)
		if turn_mode == 1:
			turn_k = 1.0
	turn_dip = move_toward(turn_dip, 0.0, dt / 0.22)
	turn_k = move_toward(turn_k, 1.0, dt / [0.16, 0.16, 0.12, 0.15, 0.10, 0.13, 0.19][turn_mode])
	scale.x = facing
	var spd: float = absf(vel_x)
	w_run = w_walk
	phase = fposmod(phase + (spd + absf(lunge_v)) * dt / CYCLE, 1.0)

	# body height + lean
	var breathe: float = sin(t * 2.4)
	var hip_h := 0.0
	# lean is a spring: tips in when he starts, rocks back (skid) when he stops
	var lean_t: float = RUN_LEAN * w_walk + (0.32 if dash_t > 0.0 else 0.0) - (0.35 if hurt_t > 0.0 else 0.0) + (0.08 if airborne and vy < 0.0 else 0.0)
	if stop_mode == 2 and stop_t < 0.28 and w_target < 0.5:
		lean_t -= 0.16 * sin(PI * stop_t / 0.28)          # skid: rock back, planted
	elif stop_mode == 3 and stop_t < 0.4 and w_target < 0.5:
		lean_t += 0.10 * sin(PI * stop_t / 0.4)           # glide: momentum carries him forward a little
	var lean: float = spring("lean", lean_t, 140.0, 16.0, dt)
	# attack pose, blended in and out so the arm never pops
	var pose: Array = [20.0, 0.0, 0.0, 0.0, 0.0]
	if attacking:
		atk_t += dt
		var a: Dictionary = ATTACKS[atk_index]
		last_pose = sample_keys(a["keys"], atk_t)
		atk_blend = move_toward(atk_blend, 1.0, dt / 0.03)
		if not atk_hit_done and atk_t >= a["swing"][0]:
			lunge_v = a["lunge"]
			if assist_dx > 0.0 and atk_index != 3:
				# step in so the blade really lands: stop about 62 px from the target
				lunge_v = clampf(sqrt(2.0 * 1800.0 * maxf(assist_dx - 62.0, 0.0)), a["lunge"], 720.0)
			atk_hit_done = true
			# cloth follows the body a beat late, the heavy way
			spr_state["skirt"][1] += 3.5 * (1.5 if atk_index == 2 else 1.0)
			spr_state["cape"][1] += 3.0
			spr_state["bangs"][1] += 3.0
			var par = get_parent()
			if par.get("fx") != null and not airborne:
				par.fx.dust(global_position + Vector2(-facing * 8.0, 0.0), 3, 0.5)
			_check_hit(a)
		if buf_t > 0.0 and atk_index < 3 and atk_t >= a["cancel"] and hurt_t <= 0.0:
			_start_attack()
		elif atk_t >= a["dur"]:
			attacking = false
	else:
		buf_t = maxf(0.0, buf_t - dt)
		combo_idle += dt
		if combo_idle > COMBO_WINDOW and atk_index >= 0 and atk_index < 3:
			atk_index = -1
		atk_blend = move_toward(atk_blend, 0.0, dt / 0.10)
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
	# free arm while moving: swings against the legs, so the body never looks like a sliding picture
	var arm_k: float = 1.0 - e
	var arm_sw: float = -sin(TAU * walk_phase + 0.5)
	shoulder_ang += arm_k * (30.0 * arm_sw * w_run + 12.0 * arm_sw * w_walk * (1.0 - w_run) + 0.0 * sin(t * 1.7) * (1.0 - w_walk))
	elbow += arm_k * (-14.0 - 22.0 * maxf(arm_sw, 0.0)) * w_walk
	blade_rel += arm_k * (6.0 * arm_sw * w_walk)
	# standing presence: umbrella planted in front like a cane, both feet set, chin up, slow breath
	idle_w = move_toward(idle_w, 1.0 if w_target < 0.5 else 0.0, dt / (0.22 if w_target < 0.5 else 0.12))
	var idle_k: float = 0.0   # no special stop pose: the arm just stops swinging and stays as it is
	var t_sh := 352.0
	var t_el := -16.0
	var t_bl := 12.0
	if um_mode == 1:
		idle_k = clampf(spring("ik", 1.0 if w_target < 0.5 else 0.0, 150.0, 10.0, dt), 0.0, 1.08) * arm_k   # springy: settles with a small overshoot
	elif um_mode == 2:
		t_sh = 374.0; t_el = -8.0; t_bl = -8.0     # hangs relaxed at the side
	elif um_mode == 3:
		t_sh = 338.0; t_el = -30.0; t_bl = -22.0   # carried diagonally across the hip
	shoulder_ang = lerpf(shoulder_ang, t_sh, idle_k)
	elbow = lerpf(elbow, t_el, idle_k)
	blade_rel = lerpf(blade_rel, t_bl, idle_k)
	if stop_mode == 1 and stop_t > 0.12 and stop_t < 0.4 and w_target < 0.5:
		# cane tap: the umbrella tip lifts a hair and plants on the ground
		blade_rel += 14.0 * sin(PI * (stop_t - 0.12) / 0.28) * -1.0
	lean += pose[3] * e
	var dip: float = pose[4] * e
	bones["shoulder"].visible = true
	if attacking:
		drawn_t = 2.6
	else:
		drawn_t = maxf(0.0, drawn_t - dt)
	var drawn: bool = true   # sheath idea dropped: umbrella always in hand
	bones["blade"].get_child(0).visible = drawn       # umbrella in hand only while fighting
	bones["sheath"].visible = false
	var ext: float = clampf(atk_blend * 1.5, 0.0, 1.0)
	for nm in ["edge", "steel"]:
		bones["blade"].get_node(nm).visible = ext > 0.05 and atk_index != 3
	bones["shoulder"].modulate.a = 1.0
	var hip: Node2D = bones["hip"]
	hip.position = Vector2(0, -hip_h + dip)
	bones["spine"].rotation = lean
	bones["head"].rotation = -0.45 * lean - 0.05 * (1.0 - w_walk) * (1.0 - e)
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
	var sdip: float = 0.0
	if stop_mode == 1 and stop_t < 0.45 and w_target < 0.5:
		sdip = 4.5 * sin(PI * minf(stop_t / 0.45, 1.0)) # settle: weight sinks into the feet, then rises
	elif stop_mode == 2 and stop_t < 0.3 and w_target < 0.5:
		sdip = 3.0 * sin(PI * stop_t / 0.3)
	hip.position = Vector2(0, -lerpf(low, hh, w_walk) + dip + sdip + 5.0 * sin(PI * (1.0 - turn_dip)) * (1.0 if turn_dip > 0.0 else 0.0) * (1.0 if (turn_mode == 3 or turn_mode == 6) else 0.5))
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
	# air pose driven by vertical speed: stretch on the way up, tuck at the top, reach down when falling
	air_s = lerpf(air_s, clampf(-vy / 660.0, -1.0, 1.0) if airborne else 0.0, 1.0 - pow(0.0005, dt))
	if tuck > 0.001:
		var e2: float = ease_io(tuck)
		var rise: float = clampf(air_s, 0.0, 1.0)
		var fall: float = clampf(-air_s, 0.0, 1.0)
		var apex: float = 1.0 - absf(air_s)
		# near leg: knee drives up, then drops and reaches for the ground
		var n_th: float = -0.35 - 0.75 * rise * 0.8 - 0.45 * apex - 0.05 * fall
		var n_sh: float = 0.9 + 0.7 * apex + 0.4 * rise - 0.55 * fall
		# far leg: trails behind and bent while rising, swings under when falling
		var f_th: float = 0.35 * rise + 0.1 * apex - 0.25 * fall
		var f_sh: float = 1.3 * rise + 1.0 * apex + 0.45 * fall
		var kair: float = 1.0 - pow(0.00002, dt)
		for pair in [["n", n_th, n_sh], ["f", f_th, f_sh]]:
			var th: Node2D = bones["thigh_" + pair[0]]
			var sh2: Node2D = bones["shin_" + pair[0]]
			th.rotation = lerp_angle(th.rotation, lerp_angle(th.rotation, pair[1], e2), kair)
			sh2.rotation = lerp_angle(sh2.rotation, lerp_angle(sh2.rotation, pair[2], e2), kair)
			bones["boot_" + pair[0]].rotation = lerp_angle(bones["boot_" + pair[0]].rotation, 0.5 + 0.5 * rise - 0.4 * fall, kair * e2)
		hip.position.y = lerpf(hip.position.y, -66.0 + 2.0 * rise - 3.0 * fall, e2)
	# takeoff crouch (anticipation): sink and compress before the launch
	if jump_pre > 0.0:
		var cu: float = 1.0 - jump_pre / 0.05
		hip.position.y += 11.0 * sin(cu * PI * 0.5)
		for k in ["thigh_n", "thigh_f"]:
			bones[k].rotation -= 0.5 * cu
		for k in ["shin_n", "shin_f"]:
			bones[k].rotation += 0.9 * cu
		bones["neck"].scale.y = 1.0 - 0.05 * cu
	if land_t > 0.0:
		hip.position.y += sin(land_t / 0.14 * PI) * 12.0
		for k in ["thigh_n", "thigh_f"]:
			bones[k].rotation -= 0.35 * sin(land_t / 0.14 * PI)
		for k in ["shin_n", "shin_f"]:
			bones[k].rotation += 0.7 * sin(land_t / 0.14 * PI)
	# secondary motion (springs; cloth hangs back and down, never flies out)
	var bob: float = -cos(TAU * 2.0 * walk_phase) * w_run
	var cape_ang: float = spring("cape", 0.04 + 0.08 * w_run + 0.01 * bob + 0.03 * breathe * (1.0 - w_run), 90.0, 11.0, dt)
	bones["cape"].rotation = cape_ang
	var stride: float = sin(TAU * walk_phase + 0.5)
	bones["skirt"].rotation = spring("skirt", 0.07 * w_run + 0.10 * stride * w_run, 160.0, 13.0, dt)
	bones["neck"].rotation = -0.035 * stride * w_run
	bones["bangs"].rotation = spring("bangs", 0.05 + 0.10 * w_run - 0.5 * lean + 0.05 * bob - 0.00015 * (lunge_v if attacking else 0.0), 120.0, 9.0, dt)
	var sk_len: float = 1.14
	var hb: float = 0.0
	bones["skirt"].scale = Vector2(1.0 + 0.04 * w_run + 0.05 * absf(stride) * w_run - 0.02 * hb, sk_len * (1.0 + 0.03 * hb))
	var ss: float = air_s * tuck
	bones["skirt"].scale = Vector2(bones["skirt"].scale.x * (1.0 + 0.22 * maxf(-ss, 0.0) - 0.08 * maxf(ss, 0.0)), bones["skirt"].scale.y * (1.0 - 0.16 * maxf(-ss, 0.0) + 0.10 * maxf(ss, 0.0)))
	bones["skirt"].rotation += 0.0
	bones["neck"].scale = Vector2(1.0 - 0.012 * hb, (1.0 + 0.018 * hb) * (1.0 + 0.05 * maxf(ss, 0.0)) if jump_pre <= 0.0 else bones["neck"].scale.y)
	# double-jump somersault around the body centre
	if flip_t > 0.0:
		flip_t = maxf(0.0, flip_t - dt)
		var uu: float = 1.0 - flip_t / 0.42
		var ang: float = TAU * ease_io(uu)
		bones["rig"].rotation = ang
		bones["rig"].position = Vector2(0, -62) - Vector2(0, -62).rotated(ang)
	else:
		bones["rig"].rotation = 0.0
		bones["rig"].position = Vector2.ZERO
	# spin finisher: the whole body turns around once during the swing
	var sx := 0.64
	if false:
		var sa: Dictionary = ATTACKS[2]
		var sp: float = clampf((atk_t - 0.05) / (sa["swing"][1] - 0.05 + 0.05), 0.0, 1.0)
		sx = 0.64 * cos(TAU * sp)
	# turn: never thin like paper - only a soft squeeze (to 78%) with the sign flip hidden inside it, plus a small crouch
	# body flips a little after the head: the head turns first, then the shoulders follow (reads as a real turn, not a mirror)
	var sq: float = [0.30, 0.0, 0.50, 0.30, 0.34, 0.20, 0.0][turn_mode]
	if turn_mode == 6:
		# smooth bell squeeze (no sharp V), sign flip at the narrowest point, head leads, body follows
		var bell: float = cos(turn_k * PI * 0.5)
		sx *= (1.0 if turn_k >= 0.0 else -1.0) * (1.0 - 0.42 * bell * bell)
	else:
		sx *= (1.0 if turn_k >= 0.15 else -1.0) * (1.0 - sq * (1.0 - absf(turn_k)))
	bones["head"].scale.x = -1.0 if (turn_k >= -0.55 and turn_k < 0.15 and turn_mode != 1 and turn_mode != 6) else 1.0
	if turn_mode == 6:
		bones["head"].scale.x = (-1.0 if (turn_k >= -0.5 and turn_k < 0.0) else 1.0) * (0.9 if absf(turn_k) < 0.5 else 1.0)
	var front: bool = turn_mode == 5 and turn_k > -0.4 and turn_k < 0.4
	bones["headf"].visible = front
	bones["head"].get_child(0).visible = not front
	bones["bangs"].visible = not front
	bones["pony1"].visible = not front
	if turn_mode == 5:
		bones["head"].scale.x = 1.0 if front else (0.93 if turn_k < 1.0 else 1.0)
	if turn_mode == 4 and turn_k < 1.0:
		var step3: int = int(clampf((turn_k + 1.0) * 1.5, 0.0, 2.99))   # 3 poses: 3/4 -> front -> 3/4
		var hs: float = [0.92, 0.80, 0.92][step3]
		bones["head"].scale.x = (-1.0 if (turn_k >= -0.55 and turn_k < 0.15) else 1.0) * hs
		bones["head"].position.x = 1.0 + [0.0, 2.0, 1.0][step3]
	elif bones["head"].position.x != 1.0:
		bones["head"].position.x = 1.0
	bones["rig"].scale = Vector2(sx, 0.64 * (1.0 - 0.05 * (1.0 - absf(turn_k))))
	# 50/50 eyes: clock and blue lens equal size; the clock stays on the viewer's left in both directions (no jump when he turns)
	var vis_dir: float = float(facing) * (1.0 if sx >= 0.0 else -1.0) * (1.0 if bones["head"].scale.x >= 0.0 else -1.0)
	bones["head"].get_child(0).texture = tex["head_one_l"] if vis_dir < 0.0 else tex["head_one_r"]
	bones["bangs"].scale = Vector2(1.0, 1.0)
	bones["bangs"].position = Vector2(3.0, -46.0)
	bones["eyeglow"].position = Vector2(21.0, -29.0)
	var p1: float = spring("pony1", 0.12 + 0.32 * w_run - 0.04 * bob - lean, 70.0, 8.0, dt)
	bones["pony1"].rotation = p1
	bones["pony2"].rotation = spring("pony2", 0.05 + 0.16 * w_run + 0.03 * bob, 55.0, 6.0, dt)
	bones["watch"].rotation = spring("watch", 0.15 * w_run + 0.03 * bob - lean * 0.5, 60.0, 5.0, dt)
	bones["eyeglow"].modulate = Color(1, 1, 1, 0.6 + 0.15 * sin(t * 3.1)) if vis_dir < 0.0 else Color(1.0, 0.72, 0.30, 0.20 + 0.04 * sin(t * 1.3))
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
