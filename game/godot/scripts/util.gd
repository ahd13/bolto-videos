class_name Util
extends RefCounted

## Builds SpriteFrames from a horizontal strip PNG.
static func strip_frames(frames: SpriteFrames, anim: String, path: String, w: int, h: int, fps: float, loop: bool) -> void:
	var tex: Texture2D = load(path)
	var n := int(tex.get_width() / w)
	frames.add_animation(anim)
	frames.set_animation_speed(anim, fps)
	frames.set_animation_loop(anim, loop)
	for i in n:
		var a := AtlasTexture.new()
		a.atlas = tex
		a.region = Rect2(i * w, 0, w, h)
		frames.add_frame(anim, a)


## Solid colour rectangle texture (used for simple shapes like touch buttons).
static func circle_texture(r: int, fill: Color, edge: Color) -> ImageTexture:
	var img := Image.create(r * 2, r * 2, false, Image.FORMAT_RGBA8)
	for y in r * 2:
		for x in r * 2:
			var d := Vector2(x - r + 0.5, y - r + 0.5).length()
			if d <= r - 1.5:
				img.set_pixel(x, y, fill)
			elif d <= r:
				img.set_pixel(x, y, edge)
	return ImageTexture.create_from_image(img)
