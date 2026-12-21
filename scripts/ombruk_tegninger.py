# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=10.1", "matplotlib"]
# ///
"""Drawings of the existing building for the reuse study (Enova), made from the architect's drawings.

The architect's sheets from the framework application (SAAHA, PNG in tegninger/, committed) are cropped
to the drawing field and given place names where the study needs them. The originals are not changed.

Coordinates in the tables below are pixels in the architect's PNG (3308 x 2339, before cropping), so each label can be checked against the original sheet. Positions outside the sheet are
allowed for labels in the margin; the canvas is padded with white.

    crop        the part of the sheet that is kept (x0, y0, x1, y1); may reach outside the sheet
    whiteout    rectangles painted white (or the colour given) first: sheet number, notes, title block rule
    bands       polygons filled with semi-transparent orange (the natural stone wall, which the
                architect's plan and section do not show); zones are the same in another colour
    labels      text, centre of the label (at), and the points the leader lines go to (to)
    brackets    a vertical bracket from y0 to y1 at x, with the text to the right of it (section only)
    axes        axis bubbles drawn again, larger, over the architect's small ones
    north       a north arrow at (x, y), pointing to the left (north is to the left on the plans)
    size        text size in sheet pixels (about 9 pt in the PDF's text column)
    width       width of the finished PNG in pixels

Sources for where each place is: prosjektering/kjeller/notat_natursteinsmur.md (the cross wall between
v 19.45 and 21.6 m from axis 9, axis 4 being at v 18.9: the inner face where the excavation plan puts it,
the outer face where the scan and the strip foundations from 1983 end; so the wall stands between axis 3
and axis 4, just north of axis 4; the long walls and the wall towards Fjordgata are natural stone wall
too), prosjektering/kjeller/notat_fundamenter_kanal.md (the piles under the last 6.4 m of the slab towards
the canal, rows at v 26.2-31.7; the slab runs under the whole crawl space), prosjektering/kjeller/
beregninger/soyler_maal_resultat.json (the coordinator's rows: row 1 at axis 9 to row 4 at axis 6, place
1 at axis F to place 5 at axis B), prosjektering/kjeller/tegninger/K-104 (the walls around the cellar),
prosjektering/kjeller/avklaringer.md S11 (north is the canal, east is Fjordgata 28, west Fjordgata 32),
prosjektering/kjeller/antakelser.md AN180 and prosjektering/ombruk/fleksibilitet.md (the crawl space is
the part of plan -1 towards the canal), prosjektering/ombruk/rehabilitering_mot_nytt.md 2.1-2.2 (the
timber deck under the cellar floor inside the wall, the posts under the part towards the canal) and
E-23/E-24 for the floor levels.

Usage (from the project root):
    uv run scripts/ombruk_tegninger.py

Outputs (PNG, not committed; also made by scripts/build_figures.py):
    prosjektering/ombruk/tegninger/<name>.png for each sheet in SHEETS
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
from PIL import Image, ImageDraw, ImageFont

TEG = Path("tegninger")
OUT = Path("prosjektering/ombruk/tegninger")

INK = (150, 20, 30)          # labels and leader lines
WALL = (240, 130, 30, 115)   # natural stone wall, semi-transparent
PILES = (40, 110, 200, 60)   # the pile zone towards the canal, semi-transparent
# DejaVu Sans comes with matplotlib and has the Norwegian letters; Pillow's built-in font does not.
FONT_FILE = Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf"

# Plans E-09..E-14 (sheet pixels): axes 1 x341, 2 x707, 3 x982, 4 x1358, 5 x1611, 6 x1768, 7 x2177,
# 8 x2454, 9 x2849; rows G y517, F y728, E y957, D y1209, C y1462, B y1675, A y1886. 79.1 px per metre
# along the building: v (metres from axis 9 towards the canal) -> x = 2849 - 79.1 v. The cross wall
# stands between v 19.45 and 21.6, that is x 1140-1310; the pile zone between v 25.3 and 31.7 (axis 1),
# that is x 342-848. The plans keep the architect's orientation (north
# to the left, as in the section): the PDF template limits the height of a figure, so a landscape
# drawing gets the most room in the text column.
PLAN_CROP = (40, -110, 3240, 2200)
PLAN_SIZE = 90
PLAN_WHITEOUT = [(2880, 60, 3240, 240),     # sheet number E-x
                 (1820, 2030, 2540, 2120),  # note on the height datum
                 (2930, 1955, 3150, 2080),  # the architect's small north symbol, drawn again larger
                 (0, 2120, 3308, 2200)]     # top rule of the title block
PLAN_NORTH = (3080, 2020)
ORIENT = [
    {"text": "\u2190 Kanalen (nord)", "at": (480, -40)},
    {"text": "Fjordgata (sør) \u2192", "at": (2780, -40)},
]
# The architect's axis bubbles are too small to read in the PDF, so they are drawn again, larger, on top
# of the originals: the numbers along the top edge (y 190), the letters along the right edge (x 3168).
PLAN_AXES = {
    "numbers": [("1", 341), ("2", 707), ("3", 982), ("4", 1358), ("5", 1611), ("6", 1768), ("7", 2177),
                ("8", 2454), ("9", 2849)],
    "letters": [("G", 517), ("F", 728), ("E", 957), ("D", 1209), ("C", 1462), ("B", 1675), ("A", 1886)],
    "number_y": 190, "letter_x": 3168, "radius": 58, "size": 76,
}
NEIGHBOURS = [
    {"text": "Fjordgata 28 (øst)", "at": (1700, 328), "size": 70},
    {"text": "Fjordgata 32 (vest)", "at": (2300, 2045), "size": 70},
]
# 1st floor (E-10): the walls, the neighbours and the earlier use. The rooms of the shops and offices are not
# told apart in the sources, so the use is given for the floor as a whole.
PLAN_1_LABELS = NEIGHBOURS + [
    {"text": "Østre langvegg", "at": (1750, 700), "size": 76, "to": [(1750, 530)]},
    {"text": "Butikker og kontor\nfram til 2025", "at": (1050, 1190), "size": 76},
    {"text": "Sørgavlen mot Fjordgata", "at": (2250, 1330), "size": 76, "to": [(2830, 1330)]},
    {"text": "Nordgavlen", "at": (640, 1600), "size": 76, "to": [(290, 1600)]},
    {"text": "Vestre langvegg", "at": (2300, 1760), "size": 76, "to": [(2300, 1850)]},
]
# The 20 columns in the cellar (K-102, the site survey): four rows across the building between axes 6 and 9,
# one column in each of the rows B-F. x from K-102 mapped linearly between the axes.
CELLAR_ROWS_X = (2577, 2339, 2021, 1741)   # the coordinator's rows 1-4, from Fjordgata towards the canal
CELLAR_COLUMNS = [(x, y) for x in CELLAR_ROWS_X for y in (728, 957, 1209, 1462, 1675)]

# Section E-23 (sheet pixels): axes 1 x569, 4 x1577, 9 x3066, 78.8 px per metre; levels +3.0 y1484,
# +4.7 y1348, +7.6 y1127, +9.6 y955, +11.9 y786, +14.1 y614, roof y393. Ground about +0.9 (y1652) at
# the cross wall, which stands between v 19.8 and 21.6 (x 1364-1506).
SECTION_FLOORS = [("5. etasje", 503), ("4. etasje", 700), ("3. etasje", 870), ("2. etasje", 1041),
                  ("1. etasje", 1237), ("Kjelleretasjen", 1416)]

SHEETS = [
    {
        "name": "kjeller_stedsnavn",
        "src": TEG / "2026-09-24_E-09_plan_minus_1_etasje_eksisterende.png",
        "crop": PLAN_CROP, "width": 1500, "size": PLAN_SIZE, "whiteout": PLAN_WHITEOUT,
        "zones": [[(342, 540), (848, 540), (848, 1862), (342, 1862)]],   # piles, v 25.3-31.7
        "bands": [
            [(1140, 525), (1310, 525), (1310, 1872), (1140, 1872)],    # cross wall, v 19.45-21.6
            [(1310, 492), (2840, 492), (2840, 540), (1310, 540)],      # east long wall
            [(1310, 1862), (2840, 1862), (2840, 1905), (1310, 1905)],  # west long wall
            [(2800, 492), (2848, 492), (2848, 1905), (2800, 1905)],    # wall towards Fjordgata
        ],
        "axes": PLAN_AXES,
        "north": PLAN_NORTH,
        # the columns in the cellar; the posts in the crawl space are the architect's own dots and squares
        "marks": [{"points": CELLAR_COLUMNS, "radius": 24}],
        "labels": ORIENT + NEIGHBOURS + [
            # crawl space, x 230-1140: rows of posts at y about 711 (F), 893 (E), 1170 (D), 1464 (C), 1714 (B)
            {"text": "Ytre stolperekke", "at": (680, 805), "size": 68, "to": [(787, 711)]},
            {"text": "Krypkjelleren", "at": (690, 1030)},
            {"text": "Tverrmuren", "at": (800, 1320), "to": [(1140, 1320)]},
            {"text": "Nordgavlen", "at": (600, 1590), "to": [(322, 1590)]},
            {"text": "Ytre stolperekke", "at": (680, 1805), "size": 68, "to": [(838, 1714)]},
            # cellar, x 1283-2840
            {"text": "Ny trappegang (planlagt)", "at": (1760, 630), "size": 66, "to": [(1212, 630)]},
            {"text": "Østre langvegg", "at": (2620, 620), "to": [(2620, 530)]},
            {"text": "Sørgavlen\nmot Fjordgata", "at": (2700, 1085), "size": 66, "to": [(2830, 1180)]},
            {"text": "Kjelleren: her lå bolverket\nog kavlegulvet under gulvet", "at": (2050, 1335), "size": 76},
            {"text": "Vestre langvegg", "at": (2200, 1790), "to": [(2200, 1880)]},
            {"text": "Pelesonen, 6,4 m", "at": (595, 2050), "size": 70, "to": [(595, 1862)]},
        ] + [
            # the coordinator's numbering of the columns, between rows C and B
            # (rows 1 and 2 are only 3 m apart, so their labels are moved a little outwards)
            {"text": f"Rekke {n}", "at": (x + dx, 1568), "size": 60}
            for n, (x, dx) in enumerate(zip(CELLAR_ROWS_X, (50, -25, -5, -40)), start=1)
        ],
    },
    {
        "name": "snitt_stedsnavn",
        "src": TEG / "2026-05-12_E-23_snitt_a.png",
        "crop": (-260, 70, 3560, 2060), "width": 1800, "size": 92,
        "whiteout": [(2880, 70, 3240, 240),   # sheet number E-23
                     (100, 2040, 900, 2130)],  # note on the height datum
        "bands": [[(1364, 1500), (1533, 1500), (1533, 1690), (1364, 1690)]],  # cross wall, v 19.45-21.6
        # the architect's bubbles are at y 260; the section is taken between axes C and D, looking east
        "axes": {"numbers": [("1", 570), ("2", 923), ("3", 1198), ("4", 1577), ("5", 1830), ("6", 1985),
                             ("7", 2395), ("8", 2671), ("9", 3066)],
                 "letters": [], "number_y": 262, "letter_x": 0, "radius": 52, "size": 68},
        "labels": (
            [{"text": "\u2190 Kanalen (nord)", "at": (760, 125)},
             {"text": "Fjordgata (sør) \u2192", "at": (2650, 125)}]
            + [{"text": t, "at": (110, y), "to": [(533, y)]} for t, y in SECTION_FLOORS]
            + [{"text": "Taket", "at": (1700, 125), "to": [(1700, 400)]},
               {"text": "Krypkjelleren", "at": (1000, 1421), "size": 80},
               {"text": "Stolper under\nkrypkjelleren", "at": (560, 1920), "to": [(886, 1600)]},
               {"text": "Tverrmuren", "at": (1250, 1800), "to": [(1435, 1640)]},
               {"text": "Bolverket lå her,\nunder kjellergulvet", "at": (2250, 1900), "to": [(1800, 1560)]},
               {"text": "Kjelleren", "at": (2900, 1600), "to": [(2560, 1420)]}]
        ),
        "brackets": [
            {"x": 3140, "y0": 393, "y1": 782, "text": "Påbygd\n1904"},
            {"x": 3140, "y0": 790, "y1": 1500, "text": "Laftet\n1857"},
        ],
    },
    {
        "name": "situasjonsplan",
        "src": TEG / "2026-09-24_D-02_situasjonsplan.png",
        "crop": (620, 83, 3225, 2070), "width": 1500, "size": 62,
        "whiteout": [(2980, 83, 3225, 200, (242, 246, 247))],  # sheet number D-02, in the colour of the water
        "labels": [
            {"text": "Kanalen", "at": (1250, 230)},
            {"text": "Fjordgata 30", "at": (1640, 1180)},
            {"text": "Fjordgata", "at": (2550, 1990)},
        ],
    },
] + [
    {
        "name": f"plan_{n}_etasje",
        "src": TEG / f"2026-09-24_E-{sheet}_plan_{n}_etasje_eksisterende.png",
        "crop": PLAN_CROP, "width": 1500, "size": PLAN_SIZE, "whiteout": PLAN_WHITEOUT,
        "axes": PLAN_AXES, "north": PLAN_NORTH,
        "labels": ORIENT + (PLAN_1_LABELS if n == 1 else []),
    }
    for n, sheet in ((1, 10), (2, 11), (3, 12), (4, 13), (5, 14))
] + [
    # The planned 2nd floor with storage units (E-18). This sheet lies about 14 px to the left and 27 px lower
    # than E-09..E-14, so its axes, crop and white-outs are measured on the sheet itself: axes 1 x336,
    # 2 x692, 3 x967, 4 x1345, 5 x1597, 6 x1754, 7 x2165, 8 x2440, 9 x2834 (bubbles at y 219); rows G y544,
    # F y757, E y985, D y1237, C y1489, B y1700, A y1914. The cores: stair and shaft towards the canal
    # x 517-1007, y 775-972; shaft, lift and stair towards Fjordgata x 1813-2491, y 1478-1705 (lift x 1871-2078).
    {
        "name": "plan_2_etasje_planlagt",
        "src": TEG / "2026-09-24_E-18_plan_2_etasje_planlagt.png",
        "crop": (26, -83, 3226, 2227), "width": 1500, "size": PLAN_SIZE,
        "whiteout": [(2870, 60, 3230, 260),      # sheet number E-18
                     (2930, 1940, 3150, 2085),   # the architect's small north symbol, drawn again larger
                     (0, 2120, 3308, 2339)],     # title block
        "axes": {"numbers": [("1", 336), ("2", 692), ("3", 967), ("4", 1345), ("5", 1597), ("6", 1754),
                             ("7", 2165), ("8", 2440), ("9", 2834)],
                 "letters": [("G", 544), ("F", 757), ("E", 985), ("D", 1237), ("C", 1489), ("B", 1700),
                             ("A", 1914)],
                 "number_y": 219, "letter_x": 3155, "radius": 58, "size": 76},
        "north": (3066, 2030),
        "labels": [
            {"text": "\u2190 Kanalen (nord)", "at": (466, -13)},
            {"text": "Fjordgata (sør) \u2192", "at": (2766, -13)},
            {"text": "Trapperom og sjakt", "at": (690, 450), "size": 76, "to": [(690, 800)]},
            {"text": "Boder", "at": (1560, 450), "size": 76, "to": [(1560, 870)]},
            {"text": "Korridor", "at": (2450, 450), "size": 76, "to": [(2450, 715)]},
            {"text": "Heis og sjakt", "at": (1750, 2040), "size": 76, "to": [(1975, 1620)]},
            {"text": "Trapperom", "at": (2550, 2040), "size": 76, "to": [(2300, 1640)]},
        ],
    },
]


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_FILE), size)


def crop_padded(img: Image.Image, box) -> Image.Image:
    x0, y0, x1, y1 = box
    canvas = Image.new("RGB", (x1 - x0, y1 - y0), "white")
    canvas.paste(img, (-x0, -y0))
    return canvas


def transform(sheet):
    """Map sheet pixels to pixels in the cropped canvas."""
    x0, y0 = sheet["crop"][:2]
    return lambda p: (p[0] - x0, p[1] - y0)


def nearest_on_box(box, p):
    x0, y0, x1, y1 = box
    return (min(max(p[0], x0), x1), min(max(p[1], y0), y1))


def draw_label(draw, f, label, default_size):
    size = label.get("size", default_size)
    fnt = font(size)
    lines = label["text"].split("\n")
    widths = [draw.textlength(line, font=fnt) for line in lines]
    line_h = int(size * 1.2)
    w, h = max(widths), line_h * len(lines)
    cx, cy = f(label["at"])
    pad = int(size * 0.3)
    box = (cx - w / 2 - pad, cy - h / 2 - pad * 0.6, cx + w / 2 + pad, cy + h / 2 + pad * 0.4)
    stroke = max(1, size // 45)
    for target in label.get("to", []):
        t = f(target)
        draw.line([nearest_on_box(box, t), t], fill=INK, width=max(3, size // 14))
        r = max(5, size // 8)
        draw.ellipse([t[0] - r, t[1] - r, t[0] + r, t[1] + r], fill=INK)
    draw.rectangle(box, fill="white", outline=INK, width=max(2, size // 25))
    for i, line in enumerate(lines):
        draw.text((cx - widths[i] / 2, box[1] + pad * 0.6 + i * line_h), line, font=fnt, fill=INK,
                  stroke_width=stroke, stroke_fill=INK)


def draw_axes(draw, f, axes):
    """Axis bubbles: a white circle with the axis name, over the architect's small bubble."""
    r, fnt = axes["radius"], font(axes["size"])
    bubbles = [(t, (x, axes["number_y"])) for t, x in axes["numbers"]]
    bubbles += [(t, (axes["letter_x"], y)) for t, y in axes["letters"]]
    for text, at in bubbles:
        cx, cy = f(at)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill="white", outline=INK, width=max(3, r // 12))
        draw.text((cx, cy), text, font=fnt, fill=INK, anchor="mm", stroke_width=1, stroke_fill=INK)


def draw_north(draw, f, at, size):
    """North arrow pointing to the left: a white circle with an arrow and the letter N at the tip."""
    cx, cy = f(at)
    r = 62
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill="white", outline=INK, width=5)
    draw.line([(cx - r + 30, cy), (cx + r - 12, cy)], fill=INK, width=9)
    draw.polygon([(cx - r + 6, cy), (cx - r + 44, cy - 24), (cx - r + 44, cy + 24)], fill=INK)
    draw.text((cx - r - 12, cy), "N", font=font(size), fill=INK, anchor="rm", stroke_width=1,
              stroke_fill=INK)


def draw_marks(draw, f, mark):
    r = mark["radius"]
    for p in mark["points"]:
        cx, cy = f(p)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)


def draw_bracket(draw, f, b, default_size):
    size = b.get("size", default_size)
    (px, py0), (_, py1) = f((b["x"], b["y0"])), f((b["x"], b["y1"]))
    tick = size // 3
    draw.line([(px - tick, py0), (px, py0), (px, py1), (px - tick, py1)], fill=INK, width=max(3, size // 14))
    fnt = font(size)
    lines = b["text"].split("\n")
    line_h = int(size * 1.2)
    top = (py0 + py1) / 2 - line_h * len(lines) / 2
    for i, line in enumerate(lines):
        draw.text((px + size * 0.3, top + i * line_h), line, font=fnt, fill=INK,
                  stroke_width=max(1, size // 45), stroke_fill=INK)


def build(sheet) -> Path:
    Image.MAX_IMAGE_PIXELS = None
    src = Image.open(sheet["src"]).convert("RGB")
    draw = ImageDraw.Draw(src)
    for rect in sheet.get("whiteout", []):
        draw.rectangle(rect[:4], fill=rect[4] if len(rect) > 4 else "white")
    if sheet.get("bands") or sheet.get("zones"):
        overlay = Image.new("RGBA", src.size, (0, 0, 0, 0))
        odraw = ImageDraw.Draw(overlay)
        for poly in sheet.get("zones", []):
            odraw.polygon(poly, fill=PILES)
        for poly in sheet.get("bands", []):
            odraw.polygon(poly, fill=WALL)
        src = Image.alpha_composite(src.convert("RGBA"), overlay).convert("RGB")
    canvas = crop_padded(src, sheet["crop"])
    f = transform(sheet)
    draw = ImageDraw.Draw(canvas)
    if sheet.get("axes"):
        draw_axes(draw, f, sheet["axes"])
    if sheet.get("north"):
        draw_north(draw, f, sheet["north"], 76)
    for mark in sheet.get("marks", []):
        draw_marks(draw, f, mark)
    for b in sheet.get("brackets", []):
        draw_bracket(draw, f, b, sheet["size"])
    for label in sheet.get("labels", []):
        draw_label(draw, f, label, sheet["size"])
    w = sheet["width"]
    canvas = canvas.resize((w, round(canvas.height * w / canvas.width)), Image.Resampling.LANCZOS)
    # a small palette keeps the files small; the drawings are line work in a few colours
    canvas = canvas.quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{sheet['name']}.png"
    canvas.save(path, optimize=True)
    return path


def main() -> None:
    for sheet in SHEETS:
        path = build(sheet)
        print(f"{path} ({path.stat().st_size // 1024} kB)")


if __name__ == "__main__":
    main()
