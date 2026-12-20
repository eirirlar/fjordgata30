# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy"]
# ///
"""
Drawings for the proposal to Riksantikvaren about further digging in the cellar of Fjordgata 30
(proposal sent 18.12.2026): plan K-403, long section K-404 and sections K-405.

They show the ground as it lies now (estimated), the top ca. 20 cm to be removed, the three hand-dug
test pits, the pit for the drilling rig, the masses dug in 2026 that are not to be touched, the
points where the photos of 14.12.2026 were taken, the safety line 1:1 from the estimated foot of the
walls, and, as the later step, the rest of the excavation to the planned bottom with the trenches
for the shear keys, the elevator pit, the underpinning of the south wall and the loosest masses
against the stone wall, where the sections cut them.

Revision 2026-12-20 (after review): the pits and the 20 cm stay above a line 1:1 from the highest
estimated foot of the walls (no bracing is calculated), the masses dug in 2026 are not touched, and
the wedge against the stone wall is a later step.

Inputs (nothing is copied):
- prosjektering/kjeller/tegninger/graveplan_grunnlag.json and tegninger_grunnlag.json, read through
  scripts/kjeller_graveplan.py (levels, walls, ground before 2026, dig level 24.11.2026, shear keys)
- prosjektering/kjeller/beregninger/murfot.json (estimated wall feet with spans)
- scripts/kjeller_provehull_skisse.py (positions and shape of the test pits and the rig hole, and the
  inside of the south wall from the laser scan, v 1.30)
- constants below for what is decided in notes but not yet in the input files (elevator pit after
  notat_heis.md, 20 cm after S40, the stones after AN23, the photos after notat_bilder_grunn.md)

Writes SVG and PNG to prosjektering/kjeller/tegninger/ (no PDF until the owner asks for it) and
prints the areas and volumes shown on the drawings.

Usage (from the project root):
    uv run scripts/kjeller_snitt_riksantikvaren.py [--out <dir>] [--date YYYY-MM-DD]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kjeller_graveplan as gp  # noqa: E402
import kjeller_provehull_skisse as sk  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle  # noqa: E402

DATE = "2026-12-20"
OUT = Path("prosjektering/kjeller/tegninger")
REVISION = ("Rev. A 2026-12-20: erstatter skissene 18.12 og rettelsen 19.12. Hullene går ikke under +0,85 og ikke under "
            "1:1 fra antatt fot av veggene.")

# --- decided in notes, not yet in the input files -------------------------------------------
CUT = 0.20                 # S40: about 20 cm removed over the ground south of the stone wall
WEDGE_LEN = 2.0            # AN176: the loosest masses against the stone wall (later step), 2 m wide
WEDGE_DEPTH = 0.60         # AN176: 0.6 m below today's level at the wall (AN23, max thickness)
STONE_T = 0.40             # AN23: loose stone 0.2-0.6 m thick, drawn 0.4 m
STONE_ZONES = [            # AN23, high estimate in notat_bilder_grunn.md: (u0, u1, v0, v1)
    (11.8, 17.35, 13.7, 19.45),   # E-G from axis 6 to the wall
    (8.6, 11.8, 17.45, 19.45),    # D-E, 2 m along the wall
    (2.7, 5.4, 13.7, 16.7),       # B-C from axis 6 to 1 m north of axis 5
]
# elevator pit (notat_heis.md, "Alternativer og valg for heisen", valg 1): low pit 0.5 m is the project's
# solution, the ordinary pit 1.2 m is the largest intervention shown in the application to Riksantikvaren
LIFT_PITS = json.loads(Path("prosjektering/kjeller/beregninger/heisgrube.json").read_text(encoding="utf-8"))["grubedybde_m"]
LIFT_LOW, LIFT_MAX = LIFT_PITS["0.5"], LIFT_PITS["1.2"]
LIFT_DIG_BOTTOM, LIFT_INNER_BOTTOM = LIFT_MAX["bunn_utgraving"], LIFT_MAX["innvendig_bunn"]
LOW_DIG_BOTTOM, LOW_INNER_BOTTOM = LIFT_LOW["bunn_utgraving"], LIFT_LOW["innvendig_bunn"]
REKKE5_LOW = 0.10          # AN80 / AN173: the low reading of the top of the footings in row 5
HEAP = {"u": 13.25, "v": 6.75, "ru": 1.4, "rv": 1.75}  # rows 7-8, columns E-F as stated 18.12 (not measured)
SILL = {"u": (17.1, 17.35), "v": (1.30, 10.5)}  # sill lying on the ground along wall G (photos 1-5, Kristian Øst8-19)
HOLLOWS = [(6, "grop"), (14, "senkning"), (27, "kant")]  # notat_bilder_grunn.md, "Gravenivået"
IRON_PHOTO = 6             # iron ring and bar in the hollow on photo 6
CROSS_V = 11.5             # cross section through the elevator pit, between two shear keys
LASER_STONE_FRONT = sk.STONE_FRONT

# photos taken straight down 14.12.2026 kl. 11.50-11.56 (notat_bilder_grunn.md): number -> (field, v)
FIELDS = {"B–C": (2.7, 5.4), "C–D": (5.4, 8.6), "D–E": (8.6, 11.8), "E–F": (11.8, 14.7), "F–G": (14.7, 17.35)}
PHOTOS = {
    1: ("F–G", 2.0), 2: ("F–G", 3.6), 3: ("F–G", 5.0), 4: ("F–G", 6.8), 5: ("F–G", 10.0), 6: ("F–G", 12.4),
    7: ("F–G", 14.6), 8: ("F–G", 15.4), 9: ("F–G", 16.2),
    10: ("E–F", 2.4), 11: ("E–F", 4.0), 12: ("E–F", 6.8), 13: ("E–F", 9.8), 14: ("E–F", 12.2), 15: ("E–F", 14.2),
    16: ("E–F", 15.0), 17: ("E–F", 15.9),
    18: ("D–E", 2.4), 19: ("D–E", 4.0), 20: ("D–E", 11.0), 21: ("D–E", 15.7), 22: ("D–E", 17.4), 23: ("D–E", 18.8),
    24: ("C–D", 3.0), 25: ("C–D", 6.8), 26: ("C–D", 11.0), 27: ("C–D", 14.7), 28: ("C–D", 17.4), 29: ("C–D", 18.8),
    30: ("B–C", 3.0), 31: ("B–C", 6.8), 32: ("B–C", 11.0), 33: ("B–C", 14.7), 34: ("B–C", 15.7),
}
STRIP_PHOTOS = [("_134437, _134454", 0), ("_134635", 1)]  # photos with the white strip (AN172)

# --- colours ---------------------------------------------------------------------------------
RED, BLUE, GREY = gp.RED, gp.BLUE, gp.GREY
GREEN, GREEN_F = "#2e7d32", "#a5d6a7"
PURPLE, PURPLE_F = "#6a1b9a", "#ce93d8"
TEAL, TEAL_F = "#00695c", "#80cbc4"
LATER_F, LATER_E = "#fde0c5", "#e08a4a"
KEY_F = "#f6b98a"
BROWN = "#5d4037"
STONE_C = "#616161"
WALL_F = "#f2d0cb"
ORANGE = "#ef6c00"
NOTOUCH = "#b71c1c"
LATER_T = "#8a4b14"

fmt, kote = gp.fmt, gp.kote

# --- inputs ----------------------------------------------------------------------------------
D = json.loads(gp.DEFAULT_DATA.read_text(encoding="utf-8"))
RES = gp.compute(D)
LV = RES["nivaaer"]
BOTTOM = LV["bunn_generelt"]
FLOOR = LV["gulv"]
TK = gp.shear_keys(D)
KEYS_V = gp.key_positions(TK)
KEY_W = TK["bredde_m"]
KEY_BOTTOM = round(BOTTOM - TK["under_bunn_grop_m"], 2)
UNDERPIN_BOTTOM = TK["forste_nokkel"]["bunn"]
MF = json.loads(gp.WALL_FEET.read_text(encoding="utf-8"))
FEET = gp.wall_feet()
SOUTH_FOOT = MF["sydvegg"]["fot"][1]
SOUTH_FOOT_UP = MF["sydvegg"]["fot"][2]       # highest estimate, used for the safety line
LW = MF["langvegger"]
STONE_FOOT = FEET["tverrmur"]
N, M = D["nivaaer"], D["murer"]
UA, UG = M["sidevegg_A_innside_u"]["u"], M["sidevegg_G_innside_u"]["u"]
SOUTH_FACE = sk.SOUTH_WALL_IN                 # AN175: laser scan, v 1.30
SOUTH_FACE_IFC = M["sydvegg_innside_v"]["v"]  # AN13: IFC, v 0.45
SOUTH_OUT = 0.13
UNDERPIN_W = 0.6                              # notat_natursteinsmur.md: at least 0.6 m, flush with the inside
STONE_FACE = M["ny_kjellervegg_mot_mur"]["v"][1]
STONE_OUT = M["mur_ytterside_v"]["v"]
E16 = M["e16_murlinje"]["v"]
WALL_TOP = M["mur_topp_z"]["z"]
DECK = N["uk_dekke_i_dag"]["z"]
DECK_TOL = N["uk_dekke_i_dag"]["toleranse"]
STREET = N["terreng_fjordgata"]["z"]
MHW, MLW = N["middel_hoyvann"]["z"], N["middel_lavvann"]["z"]
LIFT = D["heisgrube"]
TODAY = gp.status_profile(D)
T23 = gp.Terrain(D["terreng_e23"]["punkter"])
AX_V, AX_U = D["akser_v"], D["akser_u"]
PITS = sk.PITS
PIT_LEN, PIT_TOP, PIT_BOT = sk.PIT_LENGTH, sk.PIT_TOP, sk.PIT_BOTTOM
RIG = sk.RIG
CORNER = dict(sk.EXISTING, u1=min(sk.EXISTING["u1"], UG))
BELOW_BEAMS = round(DECK - BOTTOM, 2)         # the stop level measured from the reference on site
SEC = {0: "S1", 1: "S2", 2: "S3"}             # section names (not A-G, which are axes)


def today(v):
    return TODAY(v)


def long_foot(v, which=1):
    """Foot of the long walls (AN82): terrain in E-23, capped, minus 0.3/0.6/0.8 m. which=0 is the highest."""
    return np.minimum(T23(v), LW["terreng_maks"]) - LW["fot_under_terreng_m"][which]


def south_line(v):
    """Safety line 1:1 down from the highest estimated foot of the south wall."""
    return SOUTH_FOOT_UP - (np.asarray(v) - SOUTH_FACE)


def wall_keep(v):
    """How far from the long walls the 20 cm stays, so it does not go below 1:1 from the highest foot."""
    return np.maximum(0.0, long_foot(v, 0) - (today(v) - CUT))


SOUTH_KEEP = max(0.0, SOUTH_FOOT_UP - (float(today(SOUTH_FACE)) - CUT))


def in_stones(u, v):
    """Masses dug in 2026 that are not touched: the stones (AN23) and the heap as stated 18.12."""
    in_heap = ((u - HEAP["u"]) / HEAP["ru"]) ** 2 + ((v - HEAP["v"]) / HEAP["rv"]) ** 2 <= 1.0
    return in_heap or any(u0 <= u <= u1 and v0 <= v <= v1 for u0, u1, v0, v1 in STONE_ZONES)


def cut_allowed(u, v):
    """Where the top 20 cm is part of the proposal."""
    if not (SOUTH_FACE + SOUTH_KEEP <= v <= STONE_FACE and UA <= u <= UG):
        return False
    if min(u - UA, UG - u) < float(wall_keep(v)):
        return False
    return not in_stones(u, v)


def pit_profile(pit, n=300):
    """Top (after the 20 cm) and bottom of a pit along v, on its centre line.
    S42: the bottom falls 45 degrees towards Fjordgata and never goes below the planned bottom.
    Revision 2026-12-20: and never below 1:1 from the highest estimated foot of the south wall and of
    wall G (measured from the centre line). Returns the S42 bottom too, to show what is left out."""
    v0, v1 = pit["v_start"], pit["v_start"] - PIT_LEN
    vs = np.linspace(v1, v0, n)
    top = today(vs) - CUT
    z0 = float(today(v0)) - CUT
    s42 = np.maximum(BOTTOM, z0 - (v0 - vs))
    d_g = UG - pit["u"]
    limit = np.maximum(south_line(vs), long_foot(vs, 0) - d_g)
    bot = np.minimum(top, np.maximum(s42, limit))
    return vs, top, bot, np.minimum(top, s42)


def pit_u(pit):
    return pit["u"] - PIT_TOP / 2, min(pit["u"] + PIT_TOP / 2, UG)


# ---------------------------------------------------------------------------------------------
# Quantities shown on the drawings
# ---------------------------------------------------------------------------------------------

def quantities() -> dict:
    du = dv = 0.05
    us = np.arange(UA + du / 2, UG, du)
    vs = np.arange(SOUTH_FACE + dv / 2, STONE_FACE, dv)
    area = sum(du * dv for u in us for v in vs if cut_allowed(u, v))
    width = UG - UA
    pits = {}
    for p in PITS:
        vv, top, bot, s42 = pit_profile(p)
        avg_w = (PIT_TOP + PIT_BOT) / 2
        k = int(np.argmin(bot))
        pits[p["name"]] = {"volum_m3": round(float(np.trapezoid(top - bot, vv)) * avg_w, 1),
                           "dypest_under_dagens_m": round(float(today(vv[k]) - bot[k]), 2),
                           "bunn": round(float(bot.min()), 2),
                           "volum_s42_m3": round(float(np.trapezoid(top - s42, vv)) * avg_w, 1)}
    rig = RIG["pit"] ** 2 * (float(today(RIG["v"])) - CUT - BOTTOM)
    lift_area = (LIFT["u"][1] - LIFT["u"][0]) * (LIFT["v"][1] - LIFT["v"][0])
    return {
        "areal_20cm_m2": round(area, 1),
        "volum_20cm_m3": round(area * CUT, 1),
        "avstand_sorveggen_m": round(SOUTH_KEEP, 2),
        "avstand_langveggene_maks_m": round(float(wall_keep(np.linspace(SOUTH_FACE, STONE_FACE, 400)).max()), 2),
        "avstand_langveggene_snitt_T_m": round(float(wall_keep(CROSS_V)), 2),
        "kile_mot_muren_m3_senere": round(0.5 * WEDGE_LEN * (WEDGE_DEPTH - CUT) * width, 1),
        "provehull": pits,
        "rigg_grop_m3": round(rig, 1),
        "heisgrube_under_bunn_m3": round(lift_area * (BOTTOM - LIFT_DIG_BOTTOM), 1),
        "heisgrube_lav_under_bunn_m3": round(lift_area * (BOTTOM - LOW_DIG_BOTTOM), 1),
        "planlagt_bunn": BOTTOM, "under_bjelker_m": BELOW_BEAMS, "bunn_tenner": KEY_BOTTOM,
        "fot_sorveggen": [MF["sydvegg"]["fot"][0], SOUTH_FOOT, SOUTH_FOOT_UP],
        "fot_langvegg_snitt_T": [round(float(long_foot(CROSS_V, i)), 2) for i in (2, 1, 0)],
        "fot_natursteinsmuren": STONE_FOOT,
    }


# ---------------------------------------------------------------------------------------------
# Sheet helpers
# ---------------------------------------------------------------------------------------------

def title_block(ax, number, title, scale, date, notes, notes_x=12, notes_top=None):
    x0, y0, w, h = gp.SHEET_W - 8 - 150, 8, 150, 34
    ax.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=0.6))
    ax.text(x0 + 3, y0 + h - 6, "Fjordgata 30 – kjelleren", fontsize=8, weight="bold")
    ax.text(x0 + 3, y0 + h - 12, title, fontsize=7.2)
    ax.text(x0 + 3, y0 + h - 17.5, "Byggherre: KodeWorks Eiendom AS", fontsize=6)
    ax.text(x0 + 3, y0 + 12.5, f"Målestokk {scale} (A3)   Dato {date}   Rev. A   Koter NN2000, estimert", fontsize=6)
    ax.text(x0 + 3, y0 + 7.5, "Erstatter skissene til e-posten 18.12.2026 (se revisjonsmerknaden)", fontsize=5.4)
    ax.text(x0 + 3, y0 + 3, "UTKAST – underlag til forslaget til Riksantikvaren om videre graving", fontsize=5.6, color=RED)
    ax.text(x0 + w - 3, y0 + h - 8, number, fontsize=14, weight="bold", ha="right")
    notes = [REVISION] + notes
    top = notes_top if notes_top is not None else 12 + 3.5 * (len(notes) - 1)
    for i, n in enumerate(notes):
        ax.text(notes_x, top - 3.5 * i, n, fontsize=5.4, va="bottom", color=RED if i == 0 else "black")


def label(ax, x, y, s, color="black", fs=5.0, ha="left", va="center", bg=True, **kw):
    bbox = dict(facecolor="white", edgecolor="none", pad=0.3, alpha=1.0) if bg else None
    return ax.text(x, y, s, fontsize=fs, color=color, ha=ha, va=va, bbox=bbox, **kw)


def leader(ax, xy_from, xy_to, color="black"):
    ax.plot([xy_from[0], xy_to[0]], [xy_from[1], xy_to[1]], color=color, lw=0.3)


def swatch(ax, x, y, face, edge="black", hatch=None, alpha=1.0, w=6, h=3.2, ls="-"):
    ax.add_patch(Rectangle((x, y - h / 2), w, h, facecolor=face, edgecolor=edge, hatch=hatch, lw=0.5, alpha=alpha, ls=ls))


def scale_bar(ax, x, y, S, metres, text):
    """Scale bar of `metres` metres at S mm per metre, alternating black and white per metre."""
    for i in range(metres):
        ax.add_patch(Rectangle((x + i * S, y), S, 1.2, facecolor="black" if i % 2 == 0 else "white", edgecolor="black", lw=0.4))
    for i in (0, metres):
        ax.text(x + i * S, y - 1.0, f"{i} m", fontsize=4.4, ha="center", va="top")
    ax.text(x + metres * S + 3, y + 0.6, text, fontsize=4.6, va="center")


def traffic_light(ax, x, y):
    """The green/yellow/red approach from the work instructions, applied to the proposal (AN177)."""
    ax.text(x, y, "Grønt, gult og rødt (arbeidsinstruksene, brukt på forslaget, AN177)", fontsize=5.8, weight="bold")
    rows = [
        ("#43a047", "GRØNT", "Når Riksantikvaren har svart: de øverste ca. 20 cm, antatt nyere fyll, ikke vurdert",
         "av arkeolog. For hånd, ingen maskin. Stans og ring ved tvil og ved stopptegnene, som i gult."),
        ("#fbc02d", "GULT", "Prøvehullene under de 20 cm og gropa for riggen: lagvis, stans ved stopptegnene",
         "(lag som ikke er nyere fyll, urørte lag, funn, foten av en vegg) og ring."),
        ("#c62828", "RØDT", "Ikke under planlagt bunn (unntak: borehullet), ikke under 1:1 fra foten av en vegg uten",
         "regnet avstiving, ikke i natursteinsmuren, ikke i massene gravd i 2026, ingen maskin på massene."),
    ]
    for i, (c, head, l1, l2) in enumerate(rows):
        yy = y - 5.5 - 8.0 * i
        ax.add_patch(Rectangle((x, yy - 2.0), 9, 4.0, color=c))
        ax.text(x + 4.5, yy, head, fontsize=4.6, color="white", weight="bold", ha="center", va="center")
        ax.text(x + 11, yy + 1.4, l1, fontsize=4.8, va="center")
        ax.text(x + 11, yy - 1.9, l2, fontsize=4.8, va="center")
    return y - 5.5 - 8.0 * len(rows)


def legend(ax, x, y, items, fs=5.0, gap=1.2):
    """Legend rows; multi-line texts push the next row down."""
    for kind, args, text in items:
        if kind == "patch":
            swatch(ax, x, y, **args)
        elif kind == "line":
            ax.plot([x, x + 6], [y, y], **args)
        elif kind == "dot":
            ax.add_patch(Circle((x + 3, y), 1.3, **args))
        lines = text.split("\n")
        for j, t in enumerate(lines):
            ax.text(x + 8, y - 3.2 * j, t, fontsize=fs, va="center")
        y -= 3.4 + 3.2 * (len(lines) - 1) + gap
    return y


def section_arrow(ax, x, y, dx, dy, name):
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", lw=0.7, color=BLUE, mutation_scale=7))
    ax.text(x - 1.2 * np.sign(dx) if dx else x, y - 1.2 * np.sign(dy) if dy else y, name, fontsize=5.8, color=BLUE,
            ha="right" if dx > 0 else ("left" if dx < 0 else "center"), va="top" if dy > 0 else ("bottom" if dy < 0 else "center"),
            weight="bold")


# ---------------------------------------------------------------------------------------------
# K-403 plan
# ---------------------------------------------------------------------------------------------

def draw_plan(date: str, q: dict, out: Path):
    fig, ax = gp.new_sheet()
    S = 10.0
    V_LEFT, V_RIGHT = 23.0, -1.2
    X0, Y0, U_LOW = 20.0, 66.0, -0.6

    def P(u, v):
        return X0 + (V_LEFT - v) * S, Y0 + (u - U_LOW) * S

    def rect(u0, u1, v0, v1, **kw):
        xa, ya = P(u0, v1)
        xb, yb = P(u1, v0)
        p = Rectangle((xa, ya), xb - xa, yb - ya, **kw)
        ax.add_patch(p)
        return p

    # top 20 cm, minus the strips along the walls and the masses dug in 2026
    rect(UA, UG, SOUTH_FACE, STONE_FACE, facecolor=GREEN_F, edgecolor=GREEN, lw=0.8, alpha=0.55)
    vv = np.linspace(SOUTH_FACE, STONE_FACE, 300)
    keep = wall_keep(vv)
    for u_wall, sgn in ((UA, 1), (UG, -1)):
        pts = [P(u_wall, v) for v in vv] + [P(u_wall + sgn * k, v) for v, k in zip(vv[::-1], keep[::-1])]
        ax.add_patch(Polygon(pts, closed=True, facecolor="white", edgecolor=RED, hatch="\\\\\\\\", lw=0.4))
    rect(UA, UG, SOUTH_FACE, SOUTH_FACE + SOUTH_KEEP, facecolor="white", edgecolor=RED, hatch="\\\\\\\\", lw=0.4)
    # masses dug in 2026: not touched until Riksantikvaren has answered
    for u0, u1, v0, v1 in STONE_ZONES:
        rect(u0, u1, v0, v1, facecolor="white", edgecolor=NOTOUCH, hatch="oo", lw=0.8, ls=(0, (3, 1.5)))
    xs, ys = P(15.2, 16.6)
    label(ax, xs, ys, "RØRES IKKE: steinene og\nmassene gravd i 2026 (AN23)", fs=4.8, color=NOTOUCH, ha="center", weight="bold")
    hx, hy = P(HEAP["u"], HEAP["v"])
    ax.add_patch(Ellipse((hx, hy), 2 * HEAP["rv"] * S, 2 * HEAP["ru"] * S, facecolor="none", edgecolor=NOTOUCH, lw=0.7,
                         ls=(0, (2, 1.5))))
    label(ax, hx, hy - 9.0, "dungen? oppgitt 18.12,\nbildene viser flat jord.\nRøres ikke", fs=4.2, color=NOTOUCH, ha="center")
    # later step: keys, lift pit, underpinning, wedge (outline only)
    for kv in KEYS_V:
        rect(UA, UG, kv - KEY_W / 2, kv + KEY_W / 2, facecolor="none", edgecolor=LATER_E, lw=0.35, ls=(0, (3, 2)))
    rect(UA, UG, SOUTH_FACE - UNDERPIN_W, SOUTH_FACE, facecolor="none", edgecolor=LATER_E, hatch="////", lw=0.4)
    rect(UA, UG, STONE_FACE - WEDGE_LEN, STONE_FACE, facecolor="none", edgecolor=LATER_E, lw=0.7, ls=(0, (4, 2)))
    rect(LIFT["u"][0], LIFT["u"][1], LIFT["v"][0], LIFT["v"][1], facecolor=LATER_F, edgecolor=LATER_E, hatch="xxx", lw=0.7)
    cx, cy = P(sum(LIFT["u"]) / 2, sum(LIFT["v"]) / 2)
    lu, lvv = LIFT["u"][1] - LIFT["u"][0], LIFT["v"][1] - LIFT["v"][0]
    label(ax, cx, cy + 9.0, f"Heisgrube (senere) {fmt(lvv, 1)} × {fmt(lu, 1)} m, bunn utgraving\n{kote(LOW_DIG_BOTTOM)} (lav grube, prosjektets løsning) "
          f"eller\n{kote(LIFT_DIG_BOTTOM)} (vanlig grube, største inngrep det søkes om)",
          fs=4.4, ha="center", color=LATER_T)
    gp.dim_h(ax, P(0, LIFT["v"][1])[0], P(0, LIFT["v"][0])[0], P(LIFT["u"][0], 0)[1] - 3, fmt(lvv * 1000, 0), fs=4.2)

    # walls
    rect(-0.05, UA, SOUTH_OUT, STONE_OUT, color="#555555", lw=0)
    rect(UG, 17.62, SOUTH_OUT, STONE_OUT, color="#555555", lw=0)
    rect(UA, UG, SOUTH_OUT, SOUTH_FACE, facecolor=WALL_F, edgecolor=RED, hatch="....", lw=0.5)
    x45 = P(0, SOUTH_FACE_IFC)[0]
    ax.plot([x45, x45], [P(UA, 0)[1], P(UG, 0)[1]], color=RED, lw=0.6, ls=(0, (2, 1.5)))
    rect(UA, UG, STONE_FACE, STONE_OUT, facecolor=WALL_F, edgecolor=RED, hatch="....", lw=0.5)
    for v in E16:
        x = P(0, v)[0]
        ax.plot([x, x], [P(UA, 0)[1], P(UG, 0)[1]], color=RED, lw=0.5, ls=(0, (4, 2)))
    xm = P(0, (STONE_FACE + STONE_OUT) / 2)[0]
    label(ax, xm, P(4.0, 0)[1], f"Natursteinsmuren\nfot ca. {kote(STONE_FOOT)} (AN81)\nbredde usikker", fs=4.6, color=RED,
          ha="center", rotation=90)
    xsw = P(0, (SOUTH_OUT + SOUTH_FACE) / 2)[0]
    label(ax, xsw, P(4.5, 0)[1], f"Sørveggen, tørrmur, fot ca. {kote(SOUTH_FOOT)} (AN83), ytterside anslått", fs=4.4, color=RED, ha="center",
          rotation=90)
    # sill along wall G
    rect(SILL["u"][0], SILL["u"][1], SILL["v"][0], SILL["v"][1], facecolor="#8d6e63", edgecolor=BROWN, lw=0.4)
    sx, sy = P(15.25, 8.3)
    label(ax, sx, sy, "svill på bakken langs vegg G\n(bilde 1–5, lengde anslått), gult", fs=4.0, color=BROWN, ha="center")

    # existing corner pit, test pits, rig
    rect(CORNER["u0"], CORNER["u1"], CORNER["v0"], CORNER["v1"], facecolor=ORANGE, edgecolor=ORANGE, alpha=0.45, lw=0.5)
    for i, p in enumerate(PITS):
        u0, u1 = pit_u(p)
        pv, ptop, pbot, _ = pit_profile(p)
        dug = pv[(ptop - pbot) > 0.01]
        if dug.size == 0:   # hull 3: not deeper than today without calculated bracing
            cx_, cy_ = P(15.5, 2.9)
            label(ax, cx_, cy_, f"Hull {i + 1}: hullet i dag,\nikke dypere enn i dag", fs=4.6, color=PURPLE, ha="center",
                  va="top", weight="bold")
            continue
        v0, v1 = float(dug.min()), float(dug.max())
        rect(u0, u1, v0, v1, facecolor=PURPLE_F, edgecolor=PURPLE, lw=0.7, alpha=0.75)
        xa, ya = P(p["u"], v1)
        xb, _ = P(p["u"], v0)
        ax.annotate("", xy=(xb - 1.0, ya), xytext=(xa + 1.5, ya),
                    arrowprops=dict(arrowstyle="-|>", lw=0.6, color=PURPLE, mutation_scale=6))
        tx, ty = P(u1 + 0.25, (v0 + v1) / 2)
        if i == 2:
            tx, ty = P(u0 - 0.6, (v0 + v1) / 2 + 1.7)
        label(ax, tx, ty, f"Hull {i + 1}", fs=5.4, color=PURPLE, ha="center", va="bottom", weight="bold")
    rect(RIG["u"] - RIG["pit"] / 2, RIG["u"] + RIG["pit"] / 2, RIG["v"] - RIG["pit"] / 2, RIG["v"] + RIG["pit"] / 2,
         facecolor=TEAL_F, edgecolor=TEAL, lw=0.7, alpha=0.8)
    rx, ry = P(RIG["u"], RIG["v"])
    ax.add_patch(Circle((rx, ry), 0.45, color=TEAL))
    label(ax, rx, ry + 8.0, "Rigg (grop + boring)", fs=5.0, color=TEAL, ha="center", weight="bold")

    # existing hollows and the iron ring (notat_bilder_grunn.md), photo points
    def photo_xy(num):
        field, v = PHOTOS[num]
        u0, u1 = FIELDS[field]
        same = [k for k, (f, w) in PHOTOS.items() if f == field and abs(w - v) < 0.9]
        off = (same.index(num) - (len(same) - 1) / 2) * 0.9 if len(same) > 1 else 0.0
        return P((u0 + u1) / 2 + off, v)

    for num, what in HOLLOWS:
        x, y = photo_xy(num)
        ax.add_patch(Ellipse((x + 4.5, y), 7, 5, facecolor="none", edgecolor=BROWN, lw=0.6, ls=(0, (1.5, 1))))
        if num != IRON_PHOTO:
            ax.text(x + 4.5, y - 3.6, f"{what} ({num}), anslått", fontsize=3.8, color=BROWN, ha="center", va="top")
    x, y = photo_xy(IRON_PHOTO)
    ax.plot([x + 3.3, x + 5.7], [y - 1.2, y + 1.2], color="black", lw=0.8)
    ax.plot([x + 3.3, x + 5.7], [y + 1.2, y - 1.2], color="black", lw=0.8)
    label(ax, x + 4.5, y - 6.0, "grop (6) med jernring og\njernstang, ikke flyttet, anslått sted", fs=3.8, ha="center", color=BROWN)
    for num in PHOTOS:
        x, y = photo_xy(num)
        ax.add_patch(Circle((x, y), 1.55, facecolor="white", edgecolor="#1565c0", lw=0.45))
        ax.text(x, y, str(num), fontsize=3.6, ha="center", va="center", color="#1565c0")
    for text, i in STRIP_PHOTOS:
        p = PITS[i]
        x, y = P(p["u"] - PIT_TOP / 2 - 0.55, p["v_start"] - PIT_LEN / 2)
        ax.add_patch(Rectangle((x - 2.0, y - 1.3), 4.0, 2.6, facecolor="#1565c0", edgecolor="none"))
        ax.add_patch(Circle((x, y), 0.8, facecolor="white", edgecolor="none"))
        label(ax, x, y - 3.8, text, fs=4.0, color="#1565c0", ha="center")

    # grid
    for a, v in AX_V.items():
        if V_RIGHT <= v <= V_LEFT:
            x, _ = P(0, v)
            ax.plot([x, x], [P(-0.6, 0)[1], P(18.0, 0)[1]], color="#2e7d32", lw=0.3, ls="-.")
            gp.bubble(ax, x, P(18.0, 0)[1] + 4, a)
    for a, u in AX_U.items():
        _, y = P(u, 0)
        ax.plot([P(0, V_LEFT)[0], P(0, V_RIGHT)[0]], [y, y], color="#2e7d32", lw=0.3, ls="-.")
        gp.bubble(ax, P(0, V_RIGHT)[0] + 4, y, a)
    yd = P(-0.6, 0)[1] - 4
    chain = [SOUTH_FACE, PITS[0]["v_start"], STONE_FACE]
    for a, b in zip(chain[:-1], chain[1:]):
        gp.dim_h(ax, P(0, b)[0], P(0, a)[0], yd, fmt((b - a) * 1000, 0), fs=4.6)
    gp.dim_h(ax, P(0, RIG["v"])[0], P(0, SOUTH_FACE)[0], yd - 6, fmt((RIG["v"] - SOUTH_FACE) * 1000, 0) + " til senter rigg",
             fs=4.6)
    gp.dim_h(ax, P(0, STONE_FACE)[0], P(0, RIG["v"])[0], yd - 6, fmt((STONE_FACE - RIG["v"]) * 1000, 0), fs=4.6)
    ax.text(P(0, V_LEFT)[0], yd - 11, "mål i mm fra innsiden av sørveggen. Riggen: 3 000 fra steinene i laserskanningen "
            "(v 18,17), som skissen 18.12 målte fra, og 4 250 fra innsiden av muren i graveplanen. Sonen som ikke røres "
            "(steinene, høyt anslag) begynner 2 250 fra senter rigg og 1 650 fra kanten av gropa", fontsize=4.4, va="center")

    # section lines with viewing direction
    for i, p in enumerate(PITS):
        _, y = P(p["u"], 0)
        xa, xb = P(0, V_LEFT - 0.3)[0], P(0, V_RIGHT + 0.2)[0]
        ax.plot([xa, xb], [y, y], color=BLUE, lw=0.6, ls=(0, (6, 2, 1, 2)))
        for x in (xa - 1.0, xb + 1.0):
            section_arrow(ax, x, y, 0, 4.0, SEC[i])
    x, _ = P(0, CROSS_V)
    ax.plot([x, x], [P(-0.6, 0)[1], P(17.9, 0)[1]], color=BLUE, lw=0.6, ls=(0, (6, 2, 1, 2)))
    for y in (P(17.9, 0)[1] + 1.0,):
        section_arrow(ax, x, y, -4.0, 0, "ST")

    # orientation, north arrow, scale bar
    ax.text(P(0, V_LEFT)[0], P(18.0, 0)[1] + 11, "Nidelva (nord)", fontsize=6.5, style="italic")
    ax.text(P(0, V_RIGHT)[0], P(18.0, 0)[1] + 11, "Fjordgata (sør)", fontsize=6.5, style="italic", ha="right")
    ax.text(P(0, 12.0)[0], P(18.0, 0)[1] + 11, "Fjordgata 28 (øst, akse G)", fontsize=5.6, style="italic", ha="center")
    ax.text(P(0, 6.0)[0], P(-0.6, 0)[1] - 18.5, "Fjordgata 32 (vest, akse A)", fontsize=5.6, style="italic", ha="center")
    nx, ny = P(0, V_LEFT)[0] + 34, P(18.0, 0)[1] + 12
    ax.annotate("", xy=(nx - 9, ny), xytext=(nx + 2, ny), arrowprops=dict(arrowstyle="-|>", lw=0.9, color="black"))
    ax.text(nx - 11, ny, "N", fontsize=8, va="center", ha="right", weight="bold")
    scale_bar(ax, P(0, V_LEFT)[0], 34, S, 5, "1:100")

    # legend (right column)
    lx, ly = 292, 276
    ax.text(lx, ly + 5, "Tegnforklaring", fontsize=6.2, weight="bold")
    items = [
        ("patch", dict(face=GREEN_F, edge=GREEN, alpha=0.8),
         f"De øverste ca. 20 cm, antatt nyere fyll, ikke vurdert av arkeolog:\nca. {fmt(q['areal_20cm_m2'], 0)} m², "
         f"ca. {fmt(q['volum_20cm_m3'], 0)} m³ (S40)"),
        ("patch", dict(face="white", edge=RED, hatch="\\\\\\\\"),
         f"Ikke graves: under 1:1 fra høyeste antatte fot av veggene\n(sørveggen {fmt(SOUTH_KEEP, 2)} m, langveggene opptil "
         f"{fmt(q['avstand_langveggene_maks_m'], 1)} m mot sør)"),
        ("patch", dict(face="white", edge=NOTOUCH, hatch="oo", ls=(0, (3, 1.5))),
         "Røres ikke: steinene og massene gravd i 2026 (AN23),\nhøyt anslag for utbredelsen. Dungen (oval) er ikke funnet"),
        ("patch", dict(face=PURPLE_F, edge=PURPLE),
         f"Prøvehull for hånd, 2 m langt, 1,2 m bredt øverst. Bunnen faller\n45° mot Fjordgata (pil), ikke under {kote(BOTTOM)} "
         "(S42), dvs. 3,25 m ±0,15 under underkant bjelker,\nog ikke under 1:1 fra foten av veggene (K-404, K-405)"),
        ("patch", dict(face=ORANGE, edge=ORANGE, alpha=0.5), "Hullet i hjørnet, gravd før 14.12, ca. 0,3 m"),
        ("patch", dict(face=TEAL_F, edge=TEAL),
         f"Grop for riggen {fmt(RIG['pit'], 1)} × {fmt(RIG['pit'], 1)} m til planlagt bunn, så boring"),
        ("patch", dict(face=LATER_F, edge=LATER_E, hatch="xxx"),
         "Senere steg, eget svar: heisgrube (lav grube +0,35 eller vanlig −0,35),\nunderstøping (skravert), grøfter for tenner og det løseste mot muren (stiplet)"),
        ("patch", dict(face="#8d6e63", edge=BROWN), "Svill på bakken langs vegg G (stokk delvis i jord: gult)"),
        ("dot", dict(facecolor="none", edgecolor=BROWN, lw=0.6, ls=(0, (1.5, 1))),
         "Grop, senkning eller kant på bildene, ikke målt. ×: jernring"),
        ("dot", dict(facecolor="white", edgecolor="#1565c0", lw=0.5),
         "Bilde rett ned 14.12 kl. 11.50–11.56, nr. som i\nnotat_bilder_grunn.md (felt trolig, rad ± én rad)"),
        ("patch", dict(face="#1565c0", edge="none"),
         "Bilde med hvit list 14.12 kl. 13.44–13.46\n(ikke tommestokk), trolig ved sørveggen (AN172)"),
        ("patch", dict(face=WALL_F, edge=RED, hatch="...."), "Tørrmur: sørveggen og natursteinsmuren"),
        ("line", dict(color=RED, lw=0.6, ls=(0, (2, 1.5))), "Innsiden av sørveggen i IFC, v 0,45 (AN13, A10)"),
        ("line", dict(color=RED, lw=0.5, ls=(0, (4, 2))), "Murlinja i arkitektens plan E-16"),
        ("line", dict(color=BLUE, lw=0.6, ls=(0, (6, 2, 1, 2))), "Snitt S1 (K-404), S2, S3 og ST (K-405), pil: synsretning"),
    ]
    yy = legend(ax, lx, ly, items, fs=4.8, gap=1.0)
    traffic_light(ax, lx, yy - 2)

    title_block(ax, "K-403", "Plan: forslag til videre graving", "1:100", date, [
        "Grunnlag: graveplanen K-400 (graveplan_grunnlag.json), skissene 18.12.2026, notat_bilder_grunn.md (bildene 14.12, steinene), notat_heis.md (heisgruben).",
        "Innsiden av sørveggen er tegnet på v 1,30 fra laserskanningen (AN175). Ligger den på v 0,45 (IFC, AN13), blir flaten 0,85 m lengre mot Fjordgata (A10).",
        "Ingenting er målt inn. Stedet for prøvehullene merkes på stedet. Steinene og dungen er anslått fra bilder og samtaler. Senere steg (oransje) krever eget svar.",
    ], notes_top=26)
    save(fig, out / "K-403_plan_forslag_graving")


# ---------------------------------------------------------------------------------------------
# Long sections (K-404, K-405 S2 and S3)
# ---------------------------------------------------------------------------------------------

def segments(mask):
    """Index ranges where mask is True."""
    out, start = [], None
    for i, m in enumerate(mask):
        if m and start is None:
            start = i
        if not m and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(mask) - 1))
    return out


def long_panel(ax, u, v_left, v_right, z_low, z_high, x0, y0, S, title):
    def P(v, z):
        return x0 + (v_left - v) * S, y0 + (z - z_low) * S

    def poly(pts, **kw):
        p = Polygon([P(v, z) for v, z in pts], closed=True, **kw)
        ax.add_patch(p)
        return p

    def hline(z, va, vb, **kw):
        ax.plot([P(va, 0)[0], P(vb, 0)[0]], [P(0, z)[1]] * 2, **kw)

    n_p, n_l, n_t = len(ax.patches), len(ax.lines), len(ax.texts)
    va_, vb_ = max(v_right, SOUTH_FACE), min(v_left, STONE_FACE)
    vs = np.linspace(va_, vb_, 600)
    tz = today(vs)
    # ground (hatched), also under the street and outside the stone wall
    poly([(v, z) for v, z in zip(vs, tz)] + [(vb_, z_low), (va_, z_low)], facecolor="none", edgecolor="#b0b0b0",
         hatch="////", lw=0)
    if v_right < SOUTH_OUT:
        poly([(v_right, STREET), (SOUTH_OUT, STREET), (SOUTH_OUT, z_low), (v_right, z_low)], facecolor="none",
             edgecolor="#b0b0b0", hatch="////", lw=0)
        hline(STREET, v_right, SOUTH_OUT, color="black", lw=0.8)
    if v_left > SOUTH_OUT and v_right < SOUTH_FACE:
        poly([(SOUTH_OUT, SOUTH_FOOT), (SOUTH_FACE, SOUTH_FOOT), (SOUTH_FACE, z_low), (SOUTH_OUT, z_low)],
             facecolor="none", edgecolor="#b0b0b0", hatch="////", lw=0)
    if v_left > STONE_OUT:
        vo = np.linspace(STONE_OUT, v_left, 50)
        poly([(v, float(T23(v))) for v in vo] + [(v_left, z_low), (STONE_OUT, z_low)], facecolor="none",
             edgecolor="#b0b0b0", hatch="////", lw=0)
        ax.plot(*zip(*[P(v, float(T23(v))) for v in vo]), color="black", lw=0.6)
    if v_left > STONE_FACE:
        poly([(STONE_FACE, STONE_FOOT), (STONE_OUT, STONE_FOOT), (STONE_OUT, z_low), (STONE_FACE, z_low)],
             facecolor="none", edgecolor="#b0b0b0", hatch="////", lw=0)

    # later step: excavation to the planned bottom, keys, lift pit, underpinning, wedge
    poly([(v, z) for v, z in zip(vs, tz)] + [(vb_, BOTTOM), (va_, BOTTOM)], facecolor=LATER_F, edgecolor="none")
    for kv in KEYS_V:
        if va_ < kv < vb_:
            poly([(kv - KEY_W / 2, BOTTOM), (kv + KEY_W / 2, BOTTOM), (kv + KEY_W / 2, KEY_BOTTOM), (kv - KEY_W / 2, KEY_BOTTOM)],
                 facecolor=KEY_F, edgecolor=LATER_E, lw=0.5)
    if LIFT["u"][0] <= u <= LIFT["u"][1]:
        lv0, lv1 = LIFT["v"]
        poly([(lv0, BOTTOM), (lv1, BOTTOM), (lv1, LIFT_DIG_BOTTOM), (lv0, LIFT_DIG_BOTTOM)], facecolor="none",
             edgecolor=LATER_E, lw=0.6, hatch="xx", ls=(0, (3, 1.5)))
        poly([(lv0, BOTTOM), (lv1, BOTTOM), (lv1, LOW_DIG_BOTTOM), (lv0, LOW_DIG_BOTTOM)], facecolor=KEY_F,
             edgecolor=LATER_E, lw=0.6)
    if v_right < SOUTH_FACE:
        poly([(SOUTH_FACE - UNDERPIN_W, SOUTH_FOOT), (SOUTH_FACE, SOUTH_FOOT), (SOUTH_FACE, UNDERPIN_BOTTOM),
              (SOUTH_FACE - UNDERPIN_W, UNDERPIN_BOTTOM)], facecolor=LATER_F, edgecolor=LATER_E, lw=0.6, hatch="////")
    if v_left > STONE_FACE - WEDGE_LEN:
        zw = float(today(STONE_FACE))
        poly([(STONE_FACE - WEDGE_LEN, float(today(STONE_FACE - WEDGE_LEN)) - CUT), (STONE_FACE, zw - CUT),
              (STONE_FACE, zw - WEDGE_DEPTH)], facecolor="none", edgecolor=LATER_E, lw=0.7, ls=(0, (3, 1.5)))

    # top 20 cm where it is part of the proposal
    ok = np.array([cut_allowed(u, v) for v in vs])
    for i0, i1 in segments(ok):
        sv, st = vs[i0:i1 + 1], tz[i0:i1 + 1]
        poly(list(zip(sv, st)) + list(zip(sv[::-1], st[::-1] - CUT)), facecolor=GREEN_F, edgecolor=GREEN, lw=0.4)
    # masses dug in 2026, not touched
    for u0, u1, v0, v1 in STONE_ZONES:
        if u0 <= u <= u1 and v0 < vb_ and v1 > va_:
            sv = np.linspace(max(v0, va_), min(v1, vb_), 100)
            poly([(v, float(today(v))) for v in sv] + [(v, float(today(v)) - STONE_T) for v in sv[::-1]],
                 facecolor="white", edgecolor=NOTOUCH, hatch="oo", lw=0.6, ls=(0, (3, 1.5)))

    # test pits on this line: S42 bottom that is left out (hatched red), and the pit as proposed now
    for p in PITS:
        if abs(p["u"] - u) < 0.3:
            pv, top, bot, s42 = pit_profile(p)
            poly(list(zip(pv, bot)) + list(zip(pv[::-1], s42[::-1])), facecolor="none", edgecolor=RED, hatch="\\\\\\\\",
                 lw=0.5, ls=(0, (2, 1)))
            poly(list(zip(pv, top)) + list(zip(pv[::-1], bot[::-1])), facecolor=PURPLE_F, edgecolor=PURPLE, lw=0.7)
    if CORNER["u0"] <= u <= CORNER["u1"]:
        zt = float(today(CORNER["v0"]))
        poly([(CORNER["v0"], zt), (CORNER["v1"], zt), (CORNER["v1"], zt - CORNER["depth"]), (CORNER["v0"], zt - CORNER["depth"])],
             facecolor="none", edgecolor=ORANGE, lw=0.8, ls=(0, (2, 1)))
    if abs(RIG["u"] - u) < 0.65 and v_right < RIG["v"] < v_left:
        h = RIG["pit"] / 2
        zt = float(today(RIG["v"])) - CUT
        poly([(RIG["v"] - h, zt), (RIG["v"] + h, zt), (RIG["v"] + h, BOTTOM), (RIG["v"] - h, BOTTOM)], facecolor=TEAL_F,
             edgecolor=TEAL, lw=0.7)
        xr = P(RIG["v"], 0)[0]
        ax.annotate("", xy=(xr, P(0, z_low)[1] + 0.5), xytext=(xr, P(0, BOTTOM)[1]),
                    arrowprops=dict(arrowstyle="-|>", lw=1.0, color=TEAL, mutation_scale=7))

    # lines: today, E-23, planned bottom, floor, safety line 1:1 from the south wall foot, wall G foot
    ax.plot(*zip(*[P(v, z) for v, z in zip(vs, tz)]), color=BROWN, lw=1.0)
    v23 = np.linspace(va_, vb_, 300)
    ax.plot(*zip(*[P(v, float(T23(v))) for v in v23]), color="black", lw=0.45, ls=(0, (3, 2)))
    hline(BOTTOM, va_, vb_, color=RED, lw=1.0)
    if v_right < SOUTH_FACE:
        vl = np.array([SOUTH_FACE, SOUTH_FACE + (SOUTH_FOOT_UP - BOTTOM)])
        ax.plot(*zip(*[P(v, z) for v, z in zip(vl, south_line(vl))]), color=RED, lw=0.7, ls=(0, (5, 1.5, 1, 1.5)))
    if UG - u < 1.0:
        vg = np.linspace(va_, min(vb_, 8.0), 200)
        ax.plot(*zip(*[P(v, float(long_foot(v))) for v in vg]), color=RED, lw=0.6, ls=(0, (1, 1)))
        sv = np.linspace(SILL["v"][0], min(SILL["v"][1], v_left), 120)
        poly([(v, float(today(v))) for v in sv] + [(v, float(today(v)) + 0.2) for v in sv[::-1]],
             facecolor="#8d6e63", edgecolor=BROWN, lw=0.3, alpha=0.45)
    if v_left > 13.7 and v_right < STONE_FACE:
        alt = [(13.7, float(today(13.7))), (15.7, REKKE5_LOW), (STONE_FACE, REKKE5_LOW)]
        ax.plot(*zip(*[P(v, z) for v, z in alt]), color="#6a1b9a", lw=0.6, ls=(0, (1, 1.2)))
        x5 = P(15.7, 0)[0]
        ax.plot([x5, x5], [P(0, REKKE5_LOW)[1], P(0, 1.7)[1]], color="#6a1b9a", lw=2.2, alpha=0.35, solid_capstyle="butt")

    # walls
    if v_left > SOUTH_OUT and v_right < SOUTH_FACE:
        poly([(SOUTH_OUT, SOUTH_FOOT), (SOUTH_FACE, SOUTH_FOOT), (SOUTH_FACE, DECK), (SOUTH_OUT, DECK)], facecolor=WALL_F,
             edgecolor=RED, lw=0.5, hatch="....")
        poly([(SOUTH_OUT, DECK), (SOUTH_FACE_IFC, DECK), (SOUTH_FACE_IFC, N["etasje1_eksisterende"]["z"]),
              (SOUTH_OUT, N["etasje1_eksisterende"]["z"])], facecolor="#777777", edgecolor="none")
        x45 = P(SOUTH_FACE_IFC, 0)[0]
        ax.plot([x45, x45], [P(0, SOUTH_FOOT)[1], P(0, DECK)[1]], color=RED, lw=0.6, ls=(0, (2, 1.5)))
    if v_left > STONE_FACE:
        poly([(STONE_FACE, STONE_FOOT), (STONE_OUT, STONE_FOOT), (STONE_OUT, WALL_TOP), (STONE_FACE, WALL_TOP)], facecolor=WALL_F,
             edgecolor=RED, lw=0.5, hatch="....")
        for v in E16:
            ax.plot([P(v, 0)[0]] * 2, [P(0, STONE_FOOT)[1], P(0, WALL_TOP)[1]], color=RED, lw=0.4, ls=(0, (4, 2)))
    if v_left > LASER_STONE_FRONT > v_right:
        xl = P(LASER_STONE_FRONT, 0)[0]
        ax.plot([xl, xl], [P(0, float(today(LASER_STONE_FRONT)))[1], P(0, WALL_TOP)[1]], color=STONE_C, lw=0.5,
                ls=(0, (1, 1)))
    hline(DECK, max(v_right, SOUTH_FACE), min(v_left, STONE_FACE), color="black", lw=0.7)
    hline(FLOOR, va_, vb_, color=GREY, lw=0.4, ls=(0, (8, 2, 1, 2)))
    for z in (MHW, MLW):
        if z_low < z < z_high:
            hline(z, v_left, v_right, color=BLUE, lw=0.4, ls=(0, (6, 3)))

    # clip to the panel frame
    xa, ya = P(v_left, z_low)
    xb, yb = P(v_right, z_high)
    frame = Rectangle((xa, ya), xb - xa, yb - ya, fill=False, lw=0.4, edgecolor="#bbbbbb")
    ax.add_patch(frame)
    for art in ax.patches[n_p:-1] + ax.lines[n_l:] + ax.texts[n_t:]:
        art.set_clip_path(frame)
    for a, v in AX_V.items():
        if v_right <= v <= v_left:
            x = P(v, 0)[0]
            ax.plot([x, x], [P(0, z_low)[1], P(0, z_high)[1]], color="#2e7d32", lw=0.3, ls="-.")
            gp.bubble(ax, x, P(0, z_high)[1] + 3.6, a, r=2.4)
    for z in range(int(np.ceil(z_low)), int(np.floor(z_high)) + 1):
        y = P(0, z)[1]
        ax.plot([xb, xb + 1.2], [y, y], color="#888", lw=0.3)
        ax.text(xb + 1.6, y, kote(z).replace(",00", ""), fontsize=4.2, va="center", color="#666")
    ax.text(xa, yb + 8.5, title, fontsize=6.6, weight="bold")
    for z, lab in ((MHW, "middel høyvann"), (MLW, "middel lavvann")):
        if z_low < z < z_high:
            ax.text(xa + 1, P(0, z)[1] - 0.6, f"{lab} {kote(z)}", fontsize=4.2, color=BLUE, va="top")
    return P


def place(ax, P, v, z, s, color="black", fs=4.8, ha="left", va="center", to=None, **kw):
    x, y = P(v, z)
    if to is not None:
        leader(ax, (x, y), P(*to), color=color)
    return label(ax, x, y, s, color=color, fs=fs, ha=ha, va=va, **kw)


def mark(ax, P, v, z, s, color="black", side="right", fs=4.6):
    x, y = P(v, z)
    gp.level_mark(ax, x, y, s, color=color, side=side, fs=fs)


def dimv(ax, P, v, za, zb, s, fs=4.4, color="black", side="left"):
    x = P(v, 0)[0]
    ya, yb = P(0, za)[1], P(0, zb)[1]
    ax.plot([x, x], [ya, yb], lw=0.35, color=color)
    for y in (ya, yb):
        ax.plot([x - 0.6, x + 0.6], [y - 0.6, y + 0.6], lw=0.5, color=color)
    off = -0.8 if side == "left" else 0.8
    ax.text(x + off, (ya + yb) / 2, s, fontsize=fs, ha="right" if side == "left" else "left", va="center", color=color,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.2, alpha=0.85))


E23_TEXT = "terreng i arkitektens snitt E-23 (06.02.2026), før gravingen høsten 2026.\nMellom den og dagens nivå er det gravd høsten 2026 (ca. 200 m³, AN22)"


def draw_long(date: str, q: dict, out: Path):
    fig, ax = gp.new_sheet()
    S = 20.0
    zl, zh = -0.6, 4.9
    p1 = PITS[0]
    u = p1["u"]
    h1 = q["provehull"]["Hull 1"]
    P = long_panel(ax, u, 10.6, -1.0, zl, zh, 14, 166, S,
                   f"Snitt S1, del 1 (u {fmt(u)}, mellom akse D og E), sett fra vest – 1:50 – hull 1 ved sørveggen")
    pv, top, bot, s42 = pit_profile(p1)
    k = int(np.argmin(bot))
    mark(ax, P, 2.9, float(today(2.9)), f"dagens nivå ca. {kote(float(today(2.9)))} (AN22)", color=BROWN, side="left")
    mark(ax, P, 7.0, float(today(7.0)), f"dagens nivå ca. {kote(float(today(7.0)))}", color=BROWN)
    place(ax, P, 9.6, 1.22, "etter 20 cm: " + kote(float(today(9.0)) - CUT), color=GREEN, fs=4.6)
    dimv(ax, P, 6.2, float(today(6.2)) - CUT, float(today(6.2)), "20 cm", color=GREEN)
    mark(ax, P, 8.0, BOTTOM, f"planlagt bunn {kote(BOTTOM)} = {fmt(BELOW_BEAMS)} m under underkant bjelker (rødt under)",
         color=RED)
    mark(ax, P, 5.2, KEY_BOTTOM, f"grøfter for tenner til {kote(KEY_BOTTOM)} (senere)", color=LATER_T)
    place(ax, P, 2.6, 3.45, f"Hull 1: 45° fra {kote(float(top[-1]))}, dypest ca. {kote(h1['bunn'])}\n"
          f"({fmt(h1['dypest_under_dagens_m'])} m under dagens nivå). Mot veggen stiger bunnen\n"
          "langs 1:1 fra foten. Rødt skravert: det som ellers ville\nvært gravd under foten (skissen 19.12)",
          color=PURPLE, fs=4.4, ha="right", to=(2.0, 1.9))
    dimv(ax, P, float(pv[k]), float(bot[k]), float(today(pv[k])), fmt(h1['dypest_under_dagens_m']) + " m", color=PURPLE,
         side="right")
    place(ax, P, 1.75, 0.55, f"1:1 fra høyeste\nantatte fot {kote(SOUTH_FOOT_UP)}", color=RED, fs=4.2, ha="center")
    place(ax, P, 0.7, 3.25, f"Sørveggen, tørrmur\nfot ca. {kote(SOUTH_FOOT)}\n(+2,2 til +2,5, AN83)", color=RED, fs=4.2,
          ha="center")
    place(ax, P, -0.5, 1.45, f"understøping\ntil {kote(UNDERPIN_BOTTOM)}\n(senere)", color=LATER_T, fs=4.2, ha="center")
    place(ax, P, 0.45, 4.78, "v 0,45 (IFC)", color=RED, fs=3.8, ha="center", bg=True)
    place(ax, P, -0.55, STREET + 0.12, f"Fjordgata {kote(STREET)}", fs=4.4, ha="center", va="bottom", bg=False)
    place(ax, P, 6.0, DECK - 0.12, f"underkant bjelker i dag ca. {kote(DECK)} (±{fmt(DECK_TOL)}), målereferansen på stedet",
          fs=4.4, va="top", bg=False)
    place(ax, P, 9.4, FLOOR + 0.06, f"nytt gulv {kote(FLOOR)}", color=GREY, fs=4.2, va="bottom", bg=False)
    place(ax, P, 9.4, 3.15, E23_TEXT, fs=4.0, to=(8.3, float(T23(8.3))), bg=True)
    place(ax, P, 9.8, 0.45, "senere: graving til planlagt bunn (oransje)", color=LATER_T, fs=4.4)

    P = long_panel(ax, u, 22.6, 11.0, zl, zh, 14, 36, S,
                   f"Snitt S1, del 2 (u {fmt(u)}), sett fra vest – 1:50 – riggen, steinene og natursteinsmuren")
    mark(ax, P, 11.9, float(today(11.9)), f"dagens nivå ca. {kote(float(today(11.9)))}", color=BROWN, side="left")
    dimv(ax, P, 12.6, float(today(12.6)) - CUT, float(today(12.6)), "20 cm", color=GREEN)
    mark(ax, P, 12.2, BOTTOM, f"planlagt bunn {kote(BOTTOM)}", color=RED)
    place(ax, P, 13.4, 3.05, f"Rigg: grop {fmt(RIG['pit'], 1)} × {fmt(RIG['pit'], 1)} m til {kote(BOTTOM)}, så boring gjennom\n"
          "masser som ikke er sett, til ca. kote −15. Øverste del tas som\nkjerneprøve til arkeolog. Diameter og dybde settes av\n"
          "geoteknikeren. Eneste inngrep under planlagt bunn (unntak fra rødt)", color=TEAL, fs=4.2, ha="center",
          to=(15.0, 1.15))
    dimv(ax, P, RIG["v"] + 0.9, BOTTOM, float(today(RIG["v"])), fmt(float(today(RIG["v"])) - BOTTOM) + " m", color=TEAL,
         side="right")
    place(ax, P, 18.25, 2.35, "senere steg: det løseste mot muren\n(stiplet), krever vurdering av muren\n(RIB) og eget svar",
          color=LATER_T, fs=4.0, ha="center", to=(18.9, 1.25))
    place(ax, P, 17.4, 0.25, f"RØRES IKKE: steinene (AN23),\ntegnet {fmt(STONE_T, 1)} m (0,2–0,6 m)", color=NOTOUCH, fs=4.0,
          ha="center", to=(18.0, 1.3))
    place(ax, P, 16.0, 4.5, f"Akse 5: kildene spriker. Ca. {kote(1.6)} (AN22, valgt) eller ca. {kote(REKKE5_LOW)} (AN80, AN173).\n"
          "Er bakken lavere enn planlagt bunn, graves det ikke der. Den lave verdien betyr i så\nfall trolig at bakken "
          "lå lavt fra før (fundamentene fra 1980-tallet står i flukt med\nbakken), ikke at det er gravd for dypt. "
          "Nivået måles fra bjelkene før arbeidet.", color="#6a1b9a", fs=4.0, ha="center", to=(15.7, 1.7))
    place(ax, P, 20.5, 2.6, f"Natursteinsmuren\ntopp {kote(WALL_TOP)}, fot ca.\n{kote(STONE_FOOT)} (AN81), bredde usikker",
          color=RED, fs=4.0, ha="center")
    place(ax, P, 18.17, 3.25, "stein fra v 18,17 i\nlaserskanningen", color=STONE_C, fs=3.9, ha="center")
    place(ax, P, 22.1, 0.95, "landkaret", fs=4.2, ha="center", bg=False)
    place(ax, P, 13.2, 0.45, f"tann til {kote(KEY_BOTTOM)} (senere)", color=LATER_T, fs=4.2)
    scale_bar(ax, 14, 20, S, 5, "1:50")

    lx = 262
    ax.text(lx, 282, "Tegnforklaring", fontsize=6.2, weight="bold")
    items = [
        ("line", dict(color=BROWN, lw=1.0), "Dagens nivå, anslått (AN22), ikke innmålt"),
        ("line", dict(color="black", lw=0.45, ls=(0, (3, 2))), "Terreng i E-23, før gravingen høsten 2026"),
        ("patch", dict(face="none", edge="#b0b0b0", hatch="////"), "Grunn som ikke røres (også under gata og i landkaret)"),
        ("patch", dict(face=GREEN_F, edge=GREEN), "De øverste ca. 20 cm, antatt nyere fyll (S40)"),
        ("patch", dict(face=PURPLE_F, edge=PURPLE), "Prøvehull for hånd, stanser ved planlagt bunn (S42)"),
        ("patch", dict(face="none", edge=RED, hatch="\\\\\\\\"), "Graves ikke uten regnet avstiving (under 1:1 fra foten)"),
        ("line", dict(color=RED, lw=0.7, ls=(0, (5, 1.5, 1, 1.5))), "Linje 1:1 fra høyeste antatte fot av veggen"),
        ("patch", dict(face=TEAL_F, edge=TEAL), "Grop for riggen, pil: boring og sondering"),
        ("patch", dict(face="white", edge=NOTOUCH, hatch="oo", ls=(0, (3, 1.5))), "Røres ikke: steinene, gravd i 2026 (AN23)"),
        ("line", dict(color=RED, lw=1.0), f"Planlagt bunn {kote(BOTTOM)} = {fmt(BELOW_BEAMS)} m ±{fmt(DECK_TOL)} under underkant bjelker"),
        ("patch", dict(face=LATER_F, edge="none"), "Senere steg, eget svar: graving til planlagt bunn"),
        ("patch", dict(face=KEY_F, edge=LATER_E), f"Senere steg: grøfter for tenner til {kote(KEY_BOTTOM)}"),
        ("patch", dict(face=LATER_F, edge=LATER_E, hatch="////"), "Senere steg: understøping av sørveggen"),
        ("line", dict(color="#6a1b9a", lw=0.6, ls=(0, (1, 1.2))), "Lav avlesning ved akse 5 (AN80), ikke valgt"),
        ("patch", dict(face=WALL_F, edge=RED, hatch="...."), "Tørrmur: sørveggen og natursteinsmuren"),
        ("line", dict(color=RED, lw=0.6, ls=(0, (2, 1.5))), "Innsiden av sørveggen i IFC v 0,45 (A10)"),
        ("line", dict(color=BLUE, lw=0.4, ls=(0, (6, 3))), "Middel høyvann og lavvann (Kartverket)"),
    ]
    yy = legend(ax, lx, 276, items, fs=4.8, gap=0.9)
    yy = traffic_light(ax, lx, yy - 3)
    q1 = q["provehull"]
    notes = [
        "Mengder (fast masse, anslått):",
        f"  20 cm: ca. {fmt(q['volum_20cm_m3'], 0)} m³ over ca. {fmt(q['areal_20cm_m2'], 0)} m²",
        f"  hull 1 og 2: ca. {fmt(q1['Hull 1']['volum_m3'], 1)} og {fmt(q1['Hull 2']['volum_m3'], 1)} m³, "
        "hull 3: ikke dypere enn i dag",
        f"  grop for riggen: ca. {fmt(q['rigg_grop_m3'], 1)} m³",
    ]
    for i, t in enumerate(notes):
        ax.text(lx, yy - 4 - 3.6 * i, t, fontsize=4.9, weight="bold" if i == 0 else None)

    title_block(ax, "K-404", "Snitt S1 langs: hull 1 og riggen", "1:50", date, [
        "Tegnet uten overhøyde. Snittet går gjennom hull 1 og riggen (plan K-403). Fjordgata til høyre.",
        "Ved veggene: graves ned til foten vises, ikke dypere, og ikke under 1:1 fra foten uten regnet avstiving.",
        "Sørveggen: innside v 1,30 fra laserskanningen (AN175), IFC har v 0,45 (A10). Foten av veggene er estimert.",
    ], notes_x=262, notes_top=60)
    save(fig, out / "K-404_snitt_langs_forslag")


def draw_sections(date: str, q: dict, out: Path):
    fig, ax = gp.new_sheet()
    S = 20.0
    zl, zh = -0.3, 4.8
    p2 = PITS[1]
    h2 = q["provehull"]["Hull 2"]
    P = long_panel(ax, p2["u"], 8.6, -1.0, zl, zh, 14, 176, S,
                   f"Snitt S2 (u {fmt(p2['u'])}, mellom akse C og D), sett fra vest – 1:50 – hull 2")
    pv, top, bot, s42 = pit_profile(p2)
    place(ax, P, 6.3, 3.0, f"Hull 2: 45° fra {kote(float(top[-1]))},\nbunn {kote(h2['bunn'])}, dypest "
          f"{fmt(h2['dypest_under_dagens_m'])} m\nunder dagens nivå", color=PURPLE, fs=4.5, to=(5.4, 1.1))
    dimv(ax, P, 3.6, float(today(3.6)) - CUT, float(today(3.6)), "20 cm", color=GREEN)
    mark(ax, P, 2.4, float(today(2.4)), f"dagens nivå ca. {kote(float(today(2.4)))}", color=BROWN, side="left")
    mark(ax, P, 8.3, float(today(8.3)), f"ca. {kote(float(today(8.3)))}", color=BROWN, side="right")
    mark(ax, P, 8.4, BOTTOM, f"planlagt bunn {kote(BOTTOM)}", color=RED)
    place(ax, P, 0.7, 3.25, f"Sørveggen\nfot ca. {kote(SOUTH_FOOT)}", color=RED, fs=4.2, ha="center")
    place(ax, P, 2.9, 0.2, f"tenner til {kote(KEY_BOTTOM)} (senere)", color=LATER_T, fs=4.2)
    place(ax, P, 7.9, 3.9, "E-23: terreng før gravingen høsten 2026", fs=4.0, bg=True)

    p3 = PITS[2]
    h3 = q["provehull"]["Hull 3"]
    P = long_panel(ax, p3["u"], 7.0, -1.0, zl, zh, 214, 176, S,
                   f"Snitt S3 (u {fmt(p3['u'])}, inntil vegg G), sett fra vest – 1:50 – hull 3")
    place(ax, P, 5.4, 3.55, "Hull 3 (hjørnet): i dag ca. 0,3 m (oransje stiplet). Foten av vegg G\nog sørveggen ligger "
          "trolig nær bakken, så hullet graves ikke dypere\nenn i dag uten regnet avstiving (rødt skravert: skissen 19.12).\n"
          "Steinen kappes ikke før da.", color=PURPLE, fs=4.2, to=(2.3, 1.9))
    place(ax, P, 4.6, 1.15, f"foten av vegg G (AN82, prikket),\n{fmt(UG - p3['u'])} m fra snittet", color=RED, fs=4.0,
          to=(3.6, float(long_foot(3.6))))
    place(ax, P, 6.4, 2.45, "svill på bakken, anslått (gult)", color=BROWN, fs=4.0, to=(5.6, float(today(5.6)) + 0.12))
    mark(ax, P, 6.8, BOTTOM, f"planlagt bunn {kote(BOTTOM)}", color=RED)
    place(ax, P, 0.7, 3.25, f"Sørveggen\nfot ca. {kote(SOUTH_FOOT)}", color=RED, fs=4.2, ha="center")

    # cross section ST through the lift pit
    U_LEFT, U_RIGHT, ZL, ZH = -0.9, 18.3, -0.9, 4.6
    X0, Y0 = 14.0, 52.0

    def T(uu, z):
        return X0 + (uu - U_LEFT) * S, Y0 + (z - ZL) * S

    def tpoly(pts, **kw):
        ax.add_patch(Polygon([T(a, b) for a, b in pts], closed=True, **kw))

    n_p, n_l, n_t = len(ax.patches), len(ax.lines), len(ax.texts)
    zt = float(today(CROSS_V))
    keep = float(wall_keep(CROSS_V))
    foot = [float(long_foot(CROSS_V, i)) for i in (1, 0)]
    tpoly([(U_LEFT, zt), (U_RIGHT, zt), (U_RIGHT, ZL), (U_LEFT, ZL)], facecolor="none", edgecolor="#b0b0b0", hatch="////", lw=0)
    tpoly([(UA, zt), (UG, zt), (UG, BOTTOM), (UA, BOTTOM)], facecolor=LATER_F, edgecolor="none")
    tpoly([(LIFT["u"][0], BOTTOM), (LIFT["u"][1], BOTTOM), (LIFT["u"][1], LIFT_DIG_BOTTOM), (LIFT["u"][0], LIFT_DIG_BOTTOM)],
          facecolor="none", edgecolor=LATER_E, lw=0.6, hatch="xx", ls=(0, (3, 1.5)))
    tpoly([(LIFT["u"][0], BOTTOM), (LIFT["u"][1], BOTTOM), (LIFT["u"][1], LOW_DIG_BOTTOM), (LIFT["u"][0], LOW_DIG_BOTTOM)],
          facecolor=KEY_F, edgecolor=LATER_E, lw=0.7)
    tpoly([(UA + keep, zt), (UG - keep, zt), (UG - keep, zt - CUT), (UA + keep, zt - CUT)], facecolor=GREEN_F, edgecolor=GREEN,
          lw=0.4)
    for uw, sgn in ((UA, 1), (UG, -1)):
        d1 = foot[1] - BOTTOM
        ax.plot([T(uw, 0)[0], T(uw + sgn * d1, 0)[0]], [T(0, foot[1])[1], T(0, BOTTOM)[1]], color=RED, lw=0.7,
                ls=(0, (5, 1.5, 1, 1.5)))
    ax.plot([T(UA, 0)[0], T(UG, 0)[0]], [T(0, zt)[1]] * 2, color=BROWN, lw=1.0)
    ax.plot([T(UA, 0)[0], T(UG, 0)[0]], [T(0, BOTTOM)[1]] * 2, color=RED, lw=1.0)
    ax.plot([T(UA, 0)[0], T(UG, 0)[0]], [T(0, KEY_BOTTOM)[1]] * 2, color=LATER_E, lw=0.5, ls=(0, (3, 2)))
    for zi in (LIFT_INNER_BOTTOM, LOW_INNER_BOTTOM):
        ax.plot([T(LIFT["u"][0], 0)[0], T(LIFT["u"][1], 0)[0]], [T(0, zi)[1]] * 2, color="black", lw=0.5, ls=(0, (4, 2)))
    zt23 = float(T23(CROSS_V))
    ax.plot([T(UA, 0)[0], T(UG, 0)[0]], [T(0, zt23)[1]] * 2, color="black", lw=0.45, ls=(0, (3, 2)))
    for a, b in [(-0.05, UA), (UG, 17.62)]:
        tpoly([(a, foot[0]), (b, foot[0]), (b, DECK), (a, DECK)], facecolor=WALL_F, edgecolor=RED, lw=0.5, hatch="....")
    ax.plot([T(UA, 0)[0], T(UG, 0)[0]], [T(0, DECK)[1]] * 2, color="black", lw=0.7)
    ax.plot([T(U_LEFT, 0)[0], T(U_RIGHT, 0)[0]], [T(0, MHW)[1]] * 2, color=BLUE, lw=0.4, ls=(0, (6, 3)))
    xa, ya = T(U_LEFT, ZL)
    xb, yb = T(U_RIGHT, ZH)
    frame = Rectangle((xa, ya), xb - xa, yb - ya, fill=False, lw=0.4, edgecolor="#bbbbbb")
    ax.add_patch(frame)
    for art in ax.patches[n_p:-1] + ax.lines[n_l:] + ax.texts[n_t:]:
        art.set_clip_path(frame)
    for a, uu in AX_U.items():
        x = T(uu, 0)[0]
        ax.plot([x, x], [T(0, ZL)[1], T(0, ZH)[1]], color="#2e7d32", lw=0.3, ls="-.")
        gp.bubble(ax, x, T(0, ZH)[1] + 3.6, a, r=2.4)
    for z in range(int(np.ceil(ZL)), int(np.floor(ZH)) + 1):
        y = T(0, z)[1]
        ax.plot([xb, xb + 1.2], [y, y], color="#888", lw=0.3)
        ax.text(xb + 1.6, y, kote(z).replace(",00", ""), fontsize=4.2, va="center", color="#666")
    ax.text(xa, yb + 8.5, f"Snitt ST tvers ved v {fmt(CROSS_V, 1)} (mellom akse 6 og 7, gjennom heisgruben), sett mot Nidelva – 1:50",
            fontsize=6.6, weight="bold")

    def tl(uu, z, s, color="black", fs=4.6, ha="left", va="center", to=None, bg=True):
        x, y = T(uu, z)
        if to is not None:
            leader(ax, (x, y), T(*to), color=color)
        label(ax, x, y, s, color=color, fs=fs, ha=ha, va=va, bg=bg)

    gp.level_mark(ax, *T(9.0, zt), f"dagens nivå ca. {kote(zt)} (AN22)", color=BROWN, fs=4.6)
    dimv(ax, lambda vv, z: (T(vv, z)), 14.0, zt - CUT, zt, "20 cm", color=GREEN)
    gp.level_mark(ax, *T(11.0, BOTTOM), f"planlagt bunn {kote(BOTTOM)}", color=RED, fs=4.6)
    tl(1.0, 3.1, f"langveggene: fot estimert ca. {kote(foot[0])} ({kote(float(long_foot(CROSS_V, 2)))} til {kote(foot[1])}, AN82), "
       "ikke sett. Den kan ligge nær eller over dagens nivå og kontrolleres på stedet før graving.\n"
       f"De 20 cm holdes {fmt(keep, 2)} m fra veggene (1:1 fra høyeste antatte fot, rød strek-prikk).", color=RED, fs=4.4)
    tl(8.9, 0.58, "senere: graving til planlagt bunn går under foten av langveggene: understøping eller avstiving forutsettes",
       color=LATER_T, fs=4.2)
    tl(8.9, 0.36, f"(B2, lokal understøping ved tennene etter beslutningsloggen 19.12, ikke tegnet). Bunn tenner {kote(KEY_BOTTOM)} stiplet.",
       color=LATER_T, fs=4.2)
    tl(6.0, -0.2, f"Heisgrube (senere). Prosjektets løsning: lav grube, bunn utgraving {kote(LOW_DIG_BOTTOM)}, innvendig "
       f"{kote(LOW_INNER_BOTTOM)}, {fmt(q['heisgrube_lav_under_bunn_m3'], 1)} m³ under planlagt bunn, støpt i ett med plata.",
       color=LATER_T, fs=4.4)
    tl(6.0, -0.47, f"Største inngrep det søkes om (stiplet): vanlig grube, bunn utgraving {kote(LIFT_DIG_BOTTOM)}, innvendig "
       f"{kote(LIFT_INNER_BOTTOM)}, {fmt(q['heisgrube_under_bunn_m3'], 1)} m³. Ingen prøveboring i gruben.", color=LATER_T, fs=4.4)
    tl(12.5, zt23 - 0.1, "E-23: terreng før gravingen høsten 2026; gravd ned til dagens nivå i høst (AN22)", fs=4.2, va="top",
       bg=False)
    tl(13.0, DECK - 0.12, f"underkant bjelker i dag ca. {kote(DECK)}", fs=4.4, va="top", bg=False)
    tl(15.0, MHW + 0.05, f"middel høyvann {kote(MHW)}", color=BLUE, fs=4.2, va="bottom", bg=False)

    legend(ax, 14, 42, [
        ("patch", dict(face=GREEN_F, edge=GREEN), "Øverste ca. 20 cm, antatt nyere fyll (S40)"),
        ("patch", dict(face=PURPLE_F, edge=PURPLE), "Prøvehull, ikke under planlagt bunn (S42)"),
        ("patch", dict(face="none", edge=RED, hatch="\\\\\\\\"), "Graves ikke uten regnet avstiving"),
    ], fs=4.6, gap=0.4)
    legend(ax, 90, 42, [
        ("patch", dict(face=LATER_F, edge="none"), "Senere steg: graving til planlagt bunn"),
        ("patch", dict(face=KEY_F, edge=LATER_E, hatch="xx"), "Senere steg: lav grube, tenner (stiplet: vanlig grube)"),
        ("line", dict(color=RED, lw=0.7, ls=(0, (5, 1.5, 1, 1.5))), "1:1 fra høyeste antatte fot"),
    ], fs=4.6, gap=0.4)
    legend(ax, 166, 42, [
        ("line", dict(color=BROWN, lw=1.0), "Dagens nivå, anslått (AN22)"),
        ("line", dict(color="black", lw=0.45, ls=(0, (3, 2))), "Terreng før graving (E-23)"),
        ("patch", dict(face=WALL_F, edge=RED, hatch="...."), "Tørrmur, fot estimert"),
    ], fs=4.6, gap=0.4)
    scale_bar(ax, 232, 46, S, 5, "1:50 (alle snitt på arket)")
    title_block(ax, "K-405", "Snitt S2 og S3 langs, snitt ST tvers", "1:50", date, [
        "Fullstendig tegnforklaring og grønt, gult og rødt: K-404. Plan med snittlinjer: K-403. Tegnet uten overhøyde, grunn skravert.",
        "Terrenget på tvers er antatt vannrett. Heisgruben etter notat_heis.md og heisgrube.json: lav grube er prosjektets løsning, vanlig grube det største inngrepet det søkes om.",
    ], notes_top=21)
    save(fig, out / "K-405_snitt_forslag")


def save(fig, stem: Path):
    from figure_io import save_figure
    save_figure(fig, stem, dpi=150)
    plt.close(fig)
    print(f"wrote {stem}.svg/.png")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--date", default=DATE, help="date in the title block")
    args = ap.parse_args(argv)
    out = Path(args.out)
    q = quantities()
    print(json.dumps(q, indent=1, ensure_ascii=False))
    draw_plan(args.date, q, out)
    draw_long(args.date, q, out)
    draw_sections(args.date, q, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
