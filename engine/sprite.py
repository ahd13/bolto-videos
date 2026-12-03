"""Bolto character sprite (32x46 pixel map). frame(...) -> rows; render(rows, scale) -> RGBA image.
Expressions: mouth="smile"|"grin"|"o", blink, wink, look=-1|0|1, glasses=True (always on: it is part of the character)."""
from PIL import Image

PAL = {
    ".": None,
    "K": (22, 18, 28),
    "H": (48, 32, 30), "h": (92, 62, 50),
    "S": (238, 188, 148), "s": (204, 146, 112),
    "W": (250, 250, 250), "E": (24, 20, 30),
    "B": (34, 34, 42), "b": (66, 66, 82),
    "Y": (255, 208, 56), "y": (220, 150, 30),
    "P": (46, 46, 58), "p": (30, 30, 40),
    "G": (242, 242, 246), "g": (168, 168, 184),
    "M": (120, 36, 50), "L": (200, 230, 245), "F": (14, 12, 20), "T": (250, 250, 250), "R": (232, 110, 120),
}

BASE = [
    "..............KKK..KKKK.........",
    "...........KKKhhhKKhhhHK........",
    ".........KKhhHHHHhhHHHHHK.......",
    "........KhHHHHHHHHHHHhHHKK......",
    ".......KHHHHHHHHHHHHHHHHK.......",
    "......KHHHHHHHHHHHHHHHHHK.......",
    "......KHHHHHHHHHHHHHHHHHHK......",
    "......KHHHHSHHHHHHHHSHHHHK......",
    "......KHHSSSSHHHHHHSSSSHHK......",
    "......KHSSSSSSSHHSSSSSSSHK......",
    ".....KKSSKKKSSSSSSSSKKKSSKK.....",
    "....KSKSSSSSSSSSSSSSSSSSSKSK....",
    "....KSKSSSEWSSSSSSSSEWSSSKSK....",
    "....KsKSSSEESSSSSSSSEESSSKsK....",
    ".....KKSSSSSSSSsSSSSSSSSSKK.....",
    "......KSSSSSSSSsSSSSSSSSSK......",
    "......KSSSSSSSSSSSSSSSSSSK......",
    ".......KSSSSSKSSSSKSSSSSK.......",
    ".......KsSSSSSKKKKSSSSSsK.......",
    "........KKsSSSSSSSSSSsKK........",
    "......KKKbKKKSSSSSSKKKbKKK......",
    "....KKBBBbbBBKKKKKKBBbbBBBKK....",
    "...KBBBBBBTBBBBBBBBBBTBBBBBBK...",
    "..KBBBBBBBTBBBBBBBBBBTBBBBBBBK..",
    "..KBBbBBBBTBBBBYYBBBBTBBBBbBBK..",
    "..KBBbBBBBBBBBYYBBBBBBBBBBbBBK..",
    "..KBBbKBBBBBBYYYYYYBBBBBKbBBK...",
    "..KBBbKBBBBBBBBBYYBBBBBBKbBBK...",
    "..KBBbKBBBBBBBBYYBBBBBBBKbBBK...",
    "..KBBbKBBBBBBBBYBBBBBBBBKbBBK...",
    "..KSSKKBBBKKKKKKKKKKKKBBKKSSK...",
    "..KSSSKBBKbbbbbbbbbbbbKBBKSSSK..",
    "...KKKKBBKbBBBBBBBBBBbKBBKKKK...",
    "......KBBBKKKKKKKKKKKKBBBK......",
    "......KBBBBBBBBBBBBBBBBBBK......",
    "......KKKKKKKKKKKKKKKKKKKK......",
    "......KPPPPPPPPKKPPPPPPPPK......",
    "......KPPPPPPPpKKpPPPPPPPK......",
    "......KPPPPPPPpK.KpPPPPPPK......",
    "......KPPPPPPPpK.KpPPPPPPK......",
    "......KPPPPPPPpK.KpPPPPPPK......",
    ".....KKKKKKKKKKK.KKKKKKKKKK.....",
    "....KGGGGGGGGGGK.KGGGGGGGGGK....",
    "....KGGGGGGGGGGK.KGGGGGGGGGK....",
    "....KggggggggggK.KggggggggggK...",
    ".....KKKKKKKKKKK.KKKKKKKKKKK....",
]

def frame(blink=False, wink=False, mouth="smile", look=0, glasses=True):
    rows = [list(r.ljust(32, ".")[:32]) for r in BASE]
    def set_eye(c0, closed):
        if closed:
            rows[12][c0:c0 + 3] = list("SSS"); rows[13][c0:c0 + 3] = list("KKK")
        elif look:
            rows[12][c0:c0 + 3] = list("SEW") if look > 0 else list("EWS")
            rows[13][c0:c0 + 3] = list("SEE") if look > 0 else list("EES")
    set_eye(9, blink); set_eye(19, blink or wink)
    if glasses:
        for x in list(range(9, 12)) + list(range(20, 23)):
            rows[10][x] = "S"; rows[9][x] = "K"
        for i, c0 in enumerate((8, 19)):
            closed = blink or (wink and i == 1)
            for y in (12, 13):
                for x in range(c0 + 1, c0 + 4): rows[y][x] = "S"
            if closed:
                rows[13][c0 + 1:c0 + 4] = list("KKK")
            else:
                px = c0 + 2 + (1 if look > 0 else -1 if look < 0 else 0)
                rows[12][px] = "E"; rows[13][px] = "E"
                if px != c0 + 1: rows[12][c0 + 1] = "L"
            for x in range(c0, c0 + 5):
                rows[11][x] = "F"; rows[14][x] = "F"
            for y in (12, 13):
                rows[y][c0] = "F"; rows[y][c0 + 4] = "F"
        for x in range(13, 19): rows[12][x] = "F"
        rows[12][7] = "F"; rows[12][24] = "F"
    if mouth == "grin":
        rows[17][13:19] = list("KKKKKK"); rows[18][13:19] = list("KTTTTK"); rows[18][12] = "S"; rows[18][19] = "S"
        rows[19][14:18] = list("KRRK")
    elif mouth == "o":
        rows[17][13:19] = list("SSSSSS"); rows[17][15:17] = list("KK"); rows[18][14:18] = list("KMMK"); rows[19][15:17] = list("KK")
    return rows

def render(rows, px):
    h = len(rows); w = len(rows[0])
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            col = PAL.get(ch)
            if col: im.putpixel((x, y), col + (255,))
    return im.resize((w * px, h * px), Image.NEAREST)

