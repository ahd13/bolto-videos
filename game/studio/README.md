# Morrin Studio — أداة التحريك المجانية حقتنا

كل فريم ينرسم **يدوياً بكسل بكسل** كنص: كل حرف = لون من `palette.json`، و`.` = شفاف.
الأداة بعدها تراجع وتعاين وتصدّر للعبة. كلها مجانية (Python + Pillow + ffmpeg).

## الملفات
```
game/studio/
  palette.json              ألوان اللعبة المعتمدة (ممنوع أي لون برّاها)
  studio.py                 الأداة
  animations/<name>/        anim.json + فريم لكل ملف (01.txt, 02.txt ...)
  refs/dusk_street.png      خلفية الشارع للمعاينة
  build/<name>/             اللي يطلع: PNG، onion، preview.mp4، sprite sheet، .tres
```

## anim.json
- `size`: عرض وطول الفريم.
- `origin`: نقطة القدم على الأرض (x, صف الأرض).
- `fps`: سرعة الفريمات لما يكون واقف.
- `step_px`: كم بكسل تتحرك الرجل اللي على الأرض في كل فريم. إذا موجود، المعاينة تحرك الشخصية وتربط الفريم بالمسافة، فالرجل ما تزحلق.
- `outline`: يضيف الإطار الغامق تلقائياً.

## الأوامر
```bash
python3 studio.py new     <name> --size 36 40 --frames 6        # فريمات فاضية للرسم
python3 studio.py check   <name>                                # المقاسات، الألوان، الرجول على الأرض
python3 studio.py onion   <name>                                # كل فريم وتحته شبح الفريم اللي قبله بالأحمر
python3 studio.py preview <name> --bg refs/dusk_street.png --speed 90 --seconds 5   # فيديو 60 فريم
python3 studio.py export  <name>                                # sprite sheet + JSON + SpriteFrames لـ Godot
python3 studio.py render  <name>                                # كل فريم PNG
python3 studio.py import  <name> file.png --frames 8 --strip-outline   # من Pixelorama أو أي PNG إلى نص
```

## الشغل مع Pixelorama (مجاني)
1. `export` أو `render`، وافتح الـ PNG في Pixelorama وعدّل.
2. صدّر من Pixelorama صورة وحدة فيها الفريمات جنب بعض.
3. `import` يرجعها نصوص بأقرب ألوان من الباليت، وبعدها `check` و`onion` و`preview`.

## Godot
`export` يطلع `<name>.png` و`<name>.tres`. حط الاثنين في مجلد `art/` داخل مشروع Godot،
وحط الـ `.tres` في خانة SpriteFrames حق AnimatedSprite2D.

## الموجود الحين
- `morrin_run`: ٨ فريمات ركض (العباية تغطي الجسم، رجول إنسان، ذيل حصان)، ٢٠ فريم بالثانية، step_px = 4.5.
- `morrin_idle`: ٤ فريمات وقفة: تنفس (الراس والعباية ينزلون بكسل)، ذيل الحصان يتمرجح، الفانوس يومض.
