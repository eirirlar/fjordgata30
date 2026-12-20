"""Working sketches of the proposed test pits in the cellar: one plan and three sections.

The sketches show how the proposal to Riksantikvaren (e-mail 18.12.2026) was understood. They are
not surveyed and not checked on site. Positions that are assumptions are listed in TASKS.md, in
the note under the task about section drawings for the proposal.

Revised 19.12.2026: the pits stop at the planned bottom. The section sent with the e-mail showed
them deeper.

Inputs (all in the repo):
- prosjektering/kjeller/skisser/grunnlag/stolpeplan_3dscan.svg
    Copy of data/plots/t18_posts_plan.svg from the neighbouring project 3dscan (post plan from the
    laser scan, K-102 frame, 10 mm per metre). The plan sketch is this drawing with an overlay.
- prosjektering/kjeller/tegninger/graveplan_grunnlag.json
    Levels: deck, present ground level, planned bottom, tide levels, top of the stone wall.

Outputs (committed, so run the script again after changing it or the inputs):
- prosjektering/kjeller/skisser/provehull_plan.svg
- prosjektering/kjeller/skisser/provehull_snitt.svg

Run from the project root: uv run scripts/kjeller_provehull_skisse.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

KJ =Path("prosjektering/kjeller")
BASE_PLAN = KJ / "skisser" / "grunnlag" / "stolpeplan_3dscan.svg"
GROUNDS = KJ / "tegninger" / "graveplan_grunnlag.json"
OUT_PLAN = KJ / "skisser" / "provehull_plan.svg"
OUT_SECTION = KJ / "skisser" / "provehull_snitt.svg"
SKETCH_DATE = "18.12.2026"

# Horizontal positions in the K-102 frame of the laser scan, read from the base drawing (metres).
# u runs from axis A (west) to G (east), v from row 9 at Fjordgata towards the river (north).
SOUTH_WALL_IN = 1.30    # cellar south wall, inside
SOUTH_WALL_OUT = 0.20   # outer south wall, inside measured on the first floor
WALL_A_IN = 0.14
WALL_G_IN = 17.47
STONE_FRONT = 18.17     # stone front of the transverse wall, excavated 2026
WALL_NORTH = 19.63      # north side of the transverse wall

# Hand-dug pits: a trench sloping down towards Fjordgata.
PIT_LENGTH = 2.0
PIT_TOP = 1.2
PIT_BOTTOM = 0.8
PIT_DEPTH = PIT_LENGTH  # 45 degrees. Capped at the planned bottom in the section (owner's decision 2026-12-19)
PITS = [
    {"name": "Hull 1", "u": 10.69, "v_start": 3.30,
     "where": "midt på sørveggen, mellom kolonnelinje D og E, fra rad 9 til sørveggen"},
    {"name": "Hull 2", "u": 7.31, "v_start": 6.00,
     "where": "mellom kolonnelinje C og D, mellom rad 8 og rad 9"},
    {"name": "Hull 3", "u": 16.87, "v_start": 3.30,
     "where": "det gravde hullet i hjørnet mot Fjordgata 28, utvidet til 1,2 m og gravd på skrå som de andre"},
]
EXISTING = {"u0": 16.47, "u1": 17.47, "v0": 1.30, "v1": 2.30, "depth": 0.3}  # size assumed
RIG = {"u": 10.65, "v": 15.2, "pit": 1.2}
RIG_ZONE = (STONE_FRONT - 3.0, STONE_FRONT - 2.0)  # notat_plassering_provehull.md
SOUNDING_2 = {"u": 10.65, "v": 30.0}               # location not decided
MASSES = {"u": 13.5, "v": 8.35, "ru": 0.95, "rv": 1.9}  # rows 7-8, columns E-F, stated by the project manager

# Assumed boundary between fill and clay (AN74 in notat_glidning.md).
CLAY, CLAY_SPAN = -1.5, (-0.5, -3.0)

PURPLE, PURPLE_D = "#8e24aa", "#6a1b9a"
TEAL, TEAL_D = "#00897b", "#00695c"
ORANGE, BROWN, BLUE = "#ef6c00", "#5d4037", "#1976d2"
FONT = 'font-family="Arial, Helvetica, sans-serif"'

grounds = json.loads(GROUNDS.read_text(encoding="utf-8"))
DECK = grounds["nivaaer"]["uk_dekke_i_dag"]["z"]
STREET = grounds["nivaaer"]["terreng_fjordgata"]["z"]
MHW = grounds["nivaaer"]["middel_hoyvann"]["z"]
MLW = grounds["nivaaer"]["middel_lavvann"]["z"]
WALL_TOP = grounds["murer"]["mur_topp_z"]["z"]
PROFILE = [tuple(p) for p in grounds["status_2026_11_24"]["profil"]["punkter"]]
_alt_b = grounds["alternativer"]["B"]
BOTTOM = round(_alt_b["gulv_kjeller"] - _alt_b["plate_t"] - grounds["oppbygging"]["xps_under_plate"]["t"]
               - grounds["oppbygging"]["renseskikt"]["t"], 2)
LEVEL_HIGH, LEVEL_LOW = PROFILE[0][1], PROFILE[-1][1]


def ground(v: float) -> float:
    """Present ground level at v, from the profile in the excavation plan."""
    for (v0, z0), (v1, z1) in zip(PROFILE, PROFILE[1:]):
        if v0 <= v <= v1:
            return z0 + (z1 - z0) * (v - v0) / (v1 - v0)
    return PROFILE[-1][1] if v > PROFILE[-1][0] else PROFILE[0][1]


def num(x: float, d: int = 2) -> str:
    return f"{x + 1e-9:.{d}f}".replace(".", ",").replace("-", "−")


def lvl(z: float, d: int = 2) -> str:
    return ("+" if z > 0 else "") + num(z, d)


class Svg:
    """Collects SVG elements as text."""

    def __init__(self):
        self.out: list[str] = []

    def add(self, s: str):
        self.out.append(s)

    def text(self, x, y, s, size=2.6, fill="#000", anchor="start", bold=False):
        w = ' font-weight="bold"' if bold else ""
        self.add(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}>{s}</text>')

    def line(self, x1, y1, x2, y2, stroke="#000", w=0.3, dash=None, extra=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{w}"{d}{extra}/>')

    def poly(self, points, fill, stroke, opacity=0.25, w=0.35, dash=None):
        p = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<polygon points="{p}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{w}"{d}/>')

    def rect(self, x, y, w, h, fill, stroke="none", opacity=1.0, sw=0.3, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, cx, cy, r, fill, stroke="none", opacity=1.0, sw=0.3, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def ellipse(self, cx, cy, rx, ry, fill, stroke="none", opacity=1.0, sw=0.3, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def marker(name: str, color: str, size: int = 5) -> str:
    return (f'<marker id="{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="{size}" markerHeight="{size}" '
            f'orient="auto"><path d="M0,1 L10,5 L0,9 z" fill="{color}"/></marker>')


# ---------------------------------------------------------------------------------------------
# Plan: overlay on the post plan from the laser scan. The base drawing maps x = 377 - 10 v and
# y = 234 - 10 u (v increases to the left, north is to the left).
# ---------------------------------------------------------------------------------------------

def PX(v: float) -> float:
    return 377.0 - 10.0 * v


def PY(u: float) -> float:
    return 234.0 - 10.0 * u


LEGEND_HEIGHT = 62.0  # mm added below the base drawing for the legend of the overlay
SIZE_RE = re.compile(r'height="([0-9.]+)mm" viewBox="0 0 ([0-9.]+) ([0-9.]+)"')


def build_plan() -> str:
    base = BASE_PLAN.read_text(encoding="utf-8")
    size = SIZE_RE.search(base)
    if not size:
        raise SystemExit(f"{BASE_PLAN}: height and viewBox not found")
    base_height = float(size.group(3))
    new_height = base_height + LEGEND_HEIGHT
    base = base.replace(size.group(0), f'height="{new_height:.1f}mm" viewBox="0 0 {size.group(2)} {new_height:.2f}"', 1)

    s = Svg()
    s.add("<!-- Overlay: test pits and rig sounding (sketch, not surveyed). Made by scripts/kjeller_provehull_skisse.py -->")
    s.add(f'<defs>{marker("ph-arrow", PURPLE_D)}</defs>')
    s.add(f"<g {FONT}>")

    # recommended zone for the rig hole, between wall A and wall G
    s.rect(PX(RIG_ZONE[1]), PY(WALL_G_IN), 10 * (RIG_ZONE[1] - RIG_ZONE[0]), 10 * (WALL_G_IN - WALL_A_IN),
           TEAL, TEAL, opacity=0.10, sw=0.15, dash="1.2 0.8")

    # masses and stones that have been taken out
    s.ellipse(PX(MASSES["v"]), PY(MASSES["u"]), 10 * MASSES["rv"], 10 * MASSES["ru"], "#757575", "#616161",
              opacity=0.18, dash="1.2 0.8")
    s.text(PX(MASSES["v"]), PY(MASSES["u"]) + 0.7, "Masser og stein som er tatt ut (ca.)", size=2.0, fill="#424242", anchor="middle")

    # existing pit in the south-east corner
    e = EXISTING
    s.rect(PX(e["v1"]), PY(e["u1"]), 10 * (e["v1"] - e["v0"]), 10 * (e["u1"] - e["u0"]), ORANGE, ORANGE, opacity=0.35, sw=0.35)
    lx = PX(SOUTH_WALL_IN) + 2.5
    s.text(lx, PY(e["u1"]) + 3.7, "Gravd hull", size=2.2, fill=ORANGE, bold=True)
    s.text(lx, PY(e["u1"]) + 6.3, f"ca. {num(e['depth'], 1)} m dypt, stein", size=1.8, fill=ORANGE)

    # proposed hand-dug pits
    for pit in PITS:
        v0, v1 = pit["v_start"], pit["v_start"] - PIT_LENGTH
        x0, x1 = PX(v0), PX(v1)
        yt, yb = PY(pit["u"] + PIT_TOP / 2), PY(pit["u"] - PIT_TOP / 2)
        inset = 10 * (PIT_TOP - PIT_BOTTOM) / 2
        s.rect(x0, yt, x1 - x0, yb - yt, PURPLE, PURPLE_D, opacity=0.22, sw=0.35)
        s.poly([(x0, yt), (x1, yt + inset), (x1, yb - inset), (x0, yb)], PURPLE, PURPLE_D, opacity=0.22, w=0.2, dash="0.8 0.6")
        s.line(x0 + 2, PY(pit["u"]), x1 - 1.5, PY(pit["u"]), stroke=PURPLE_D, w=0.35, extra=' marker-end="url(#ph-arrow)"')
        at_wall = abs(v1 - SOUTH_WALL_IN) < 0.05
        in_corner = at_wall and pit["u"] + PIT_TOP / 2 > e["u0"]
        if in_corner:
            s.text(lx, PY(e["u1"]) + 9.9, pit["name"], size=2.2, fill=PURPLE_D, bold=True)
        elif at_wall:
            s.text(lx, PY(pit["u"]) - 0.3, pit["name"], size=2.2, fill=PURPLE_D, bold=True)
            s.text(lx, PY(pit["u"]) + 2.3, "faller 45° mot sør", size=1.8, fill=PURPLE_D)
        else:
            s.text((x0 + x1) / 2, yt - 1.1, pit["name"], size=2.2, fill=PURPLE_D, anchor="middle", bold=True)

    # rig hole (test pit with sounding 1) and sounding 2
    rx, ry, half = PX(RIG["v"]), PY(RIG["u"]), 10 * RIG["pit"] / 2
    s.rect(rx - half, ry - half, 2 * half, 2 * half, TEAL, TEAL, opacity=0.15)
    s.circle(rx, ry, 2.5, TEAL, TEAL_D, opacity=0.45, sw=0.4)
    s.circle(rx, ry, 0.35, TEAL_D)
    s.text(rx, ry - half - 1.7, "Rigg", size=2.2, fill=TEAL_D, anchor="middle", bold=True)
    sx, sy = PX(SOUNDING_2["v"]), PY(SOUNDING_2["u"])
    s.circle(sx, sy, 2.5, "none", TEAL_D, sw=0.4, dash="1 0.7")
    s.circle(sx, sy, 0.35, TEAL_D)
    s.text(sx, sy - 4.7, "Sondering 2 (sted ikke bestemt)", size=2.0, fill=TEAL_D, anchor="middle")

    # legend, in the strip added below the base drawing
    x, xt, y = 22.0, 32.0, base_height + 6.0
    s.text(x, y, f"Prøvehull og sondering (skisse {SKETCH_DATE}, ikke målt på stedet)", size=3.0)
    y += 7.0
    s.rect(x, y - 2.4, 6, 2.8, ORANGE, ORANGE, opacity=0.35)
    s.text(xt, y, f"Gravd hull i sørøstre hjørne før befaringen 14.12.2026, ca. {num(e['depth'], 1)} m dypt. "
                  "Størrelsen 1,0 × 1,0 m er antatt. Stein i bunnen.", size=2.2)
    y += 5.0
    s.rect(x, y - 2.4, 6, 2.8, PURPLE, PURPLE_D, opacity=0.22)
    s.text(xt, y, f"Foreslått prøvehull, gravd for hånd: {num(PIT_LENGTH, 1)} m langt, {num(PIT_TOP, 1)} m bredt øverst, "
                  f"{num(PIT_BOTTOM, 1)} m bredt nederst (stiplet).", size=2.2)
    y += 3.6
    s.text(xt, y, "Bunnen faller ca. 45° mot Fjordgata (pil), så hullet er dypest i sørenden.", size=2.2)
    for pit in PITS:
        y += 3.6
        s.text(xt, y, f"{pit['name']}: {pit['where']} (v {num(pit['v_start'], 1)} til {num(pit['v_start'] - PIT_LENGTH, 1)}).", size=2.2)
    y += 5.0
    s.circle(x + 3, y - 0.8, 1.4, TEAL, TEAL_D, opacity=0.45)
    s.text(xt, y, f"Prøvehull med rigg (sondering 1): u {num(RIG['u'])}, v {num(RIG['v'], 1)}, ca. "
                  f"{num(STONE_FRONT - RIG['v'], 0)} m sør for steinfronten, mellom kolonnelinje D og E.", size=2.2)
    y += 3.6
    s.text(xt, y, f"Firkanten er en grop på {num(RIG['pit'], 1)} × {num(RIG['pit'], 1)} m. Sirkelen er tegnet større enn borehullet.", size=2.2)
    y += 5.0
    s.rect(x, y - 2.4, 6, 2.8, TEAL, TEAL, opacity=0.10, sw=0.15, dash="1.2 0.8")
    s.text(xt, y, "Anbefalt sone for hullet med rigg: 2–3 m sør for steinfronten (notat_plassering_provehull.md).", size=2.2)
    y += 5.0
    s.circle(x + 3, y - 0.8, 1.4, "none", TEAL_D, dash="1 0.7")
    s.text(xt, y, "Sondering 2 i landkaret ved kanalkanten, anbefalt i notatet. Stedet er ikke bestemt.", size=2.2)
    y += 5.0
    s.ellipse(x + 3, y - 0.8, 3.0, 1.4, "#757575", "#616161", opacity=0.18, dash="1.2 0.8")
    s.text(xt, y, "Masser og stein som er tatt ut, ca. ved rad 7–8 og kolonne E–F. Stedet er oppgitt av prosjektleder, ikke målt.", size=2.2)
    s.add("</g>")

    head, sep, tail = base.rpartition("</svg>")
    if not sep:
        raise SystemExit(f"{BASE_PLAN} has no closing </svg>")
    return head + "\n".join(s.out) + "\n</svg>" + tail


# ---------------------------------------------------------------------------------------------
# Sections along v (Fjordgata to the right), 1:50.
# ---------------------------------------------------------------------------------------------

SCALE = 20.0  # mm per metre
Z_TOP, Z_BOT = 5.2, -3.5


def panel(s: Svg, x0, y0, vmax, title, rows, features):
    X = lambda v: x0 - SCALE * v  # noqa: E731
    Z = lambda z: y0 - SCALE * z  # noqa: E731
    xl, xr = X(vmax), X(-1.0)
    s.text(xl, Z(Z_TOP) - 4, title, size=3.6, bold=True)
    for z in range(-3, 6):
        s.line(xl, Z(z), xr, Z(z), stroke="#e3e8ee", w=0.15)
        s.text(xr + 1.5, Z(z) + 0.9, ("+" if z > 0 else "") + num(z, 0), size=2.4, fill="#667")
    s.text(xr + 1.5, Z(Z_TOP) - 0.5, "kote", size=2.4, fill="#667")
    # assumed boundary between fill and clay
    s.rect(xl, Z(CLAY_SPAN[0]), X(SOUTH_WALL_IN) - xl, SCALE * (CLAY_SPAN[0] - CLAY_SPAN[1]), BROWN, opacity=0.08)
    s.line(xl, Z(CLAY), X(SOUTH_WALL_IN), Z(CLAY), stroke=BROWN, w=0.3, dash="2 1.2")
    s.text(xl + 1, Z(CLAY) - 1, f"antatt grense fyll/leire {lvl(CLAY, 1)} (spenn {lvl(CLAY_SPAN[0], 1)} til {lvl(CLAY_SPAN[1], 1)})",
           size=2.3, fill=BROWN)
    # tide levels
    for z, name in ((MHW, "middel høyvann"), (MLW, "middel lavvann")):
        s.line(xl, Z(z), X(SOUTH_WALL_IN), Z(z), stroke=BLUE, w=0.2, dash="0.8 0.8")
        s.text(xl + 1, Z(z) + 2.6, f"{name} {lvl(z)}", size=2.3, fill=BLUE)
    # south wall and street level
    s.poly([(X(SOUTH_WALL_IN), Z(DECK)), (X(SOUTH_WALL_OUT), Z(DECK)), (X(SOUTH_WALL_OUT), Z(2.0)), (X(SOUTH_WALL_IN), Z(2.0))],
           "#9e9e9e", "#424242", opacity=0.5)
    for v in (SOUTH_WALL_IN, SOUTH_WALL_OUT):
        s.line(X(v), Z(2.0), X(v), Z(0.0), stroke="#424242", w=0.25, dash="1 1")
    s.text(X(SOUTH_WALL_OUT) + 1.5, Z(3.3), "sørvegg", size=2.4, fill="#424242")
    s.text(X(SOUTH_WALL_OUT) + 1.5, Z(3.3) + 3, "fot ikke kjent", size=2.2, fill="#424242")
    s.line(X(SOUTH_WALL_OUT), Z(STREET), xr, Z(STREET), stroke="#424242", w=0.4)
    s.text(xr, Z(STREET) - 1.2, f"Fjordgata {lvl(STREET, 1)}", size=2.4, fill="#424242", anchor="end")
    # deck
    north = min(vmax, WALL_NORTH)
    s.line(X(north), Z(DECK), X(SOUTH_WALL_IN), Z(DECK), stroke="#000", w=0.6)
    s.text(X(north) + 1, Z(DECK) - 1.2, f"underkant dekke {lvl(DECK)}", size=2.4)
    # post rows behind the section
    for name, v in rows:
        s.line(X(v), Z(DECK), X(v), Z(ground(v)), stroke="#9aa5b1", w=0.5, dash="1.5 1")
        s.text(X(v), Z(DECK) - 1.2, name, size=2.3, fill="#667", anchor="middle")
    # transverse stone wall
    if vmax > WALL_NORTH:
        s.poly([(X(STONE_FRONT), Z(WALL_TOP)), (X(WALL_NORTH), Z(WALL_TOP)), (X(WALL_NORTH), Z(LEVEL_LOW)), (X(STONE_FRONT), Z(LEVEL_LOW))],
               "#bcaaa4", BROWN, opacity=0.7)
        for v in (STONE_FRONT, WALL_NORTH):
            s.line(X(v), Z(LEVEL_LOW), X(v), Z(0.2), stroke=BROWN, w=0.25, dash="1 1")
        s.text(X(WALL_NORTH) - 1, Z(WALL_TOP) - 1.5, f"Natursteinsmuren, topp {lvl(WALL_TOP, 1)}, fot ikke kjent", size=2.4, fill=BROWN)
        s.text(X(WALL_NORTH) - 1, Z(1.0), "landkaret (ikke tegnet)", size=2.3, fill="#777", anchor="end")
    # planned bottom and present level
    end = min(vmax, STONE_FRONT)
    s.line(X(end), Z(BOTTOM), X(SOUTH_WALL_IN), Z(BOTTOM), stroke="#000", w=0.35, dash="3 1.5")
    s.text(X(end) + 1, Z(BOTTOM) - 1, f"planlagt bunn {lvl(BOTTOM)}", size=2.4)
    pts = [(SOUTH_WALL_IN, ground(SOUTH_WALL_IN))] + [(v, z) for v, z in PROFILE if SOUTH_WALL_IN < v < end] + [(end, ground(end))]
    for (v0, z0), (v1, z1) in zip(pts, pts[1:]):
        s.line(X(v0), Z(z0), X(v1), Z(z1), stroke=BROWN, w=0.7)
    s.text(X(end) + 1, Z(LEVEL_LOW) - 1, f"dagens nivå {lvl(LEVEL_LOW)}", size=2.4, fill=BROWN)
    s.text(X(2.9), Z(LEVEL_HIGH) - 1.2, lvl(LEVEL_HIGH), size=2.4, fill=BROWN)
    for feature in features:
        feature(s, X, Z)


def sloped_pit(pit, note_dx):
    def draw(s: Svg, X, Z):
        v_start, v_end = pit["v_start"], pit["v_start"] - PIT_LENGTH
        z_start = ground(v_start)
        # The pits never go below the planned bottom (decided by the owner 2026-12-19).
        # The bottom slopes 45 degrees until it reaches that level and is flat from there.
        capped = z_start - PIT_DEPTH < BOTTOM
        z_end = BOTTOM if capped else z_start - PIT_DEPTH
        v_slope_end = v_start - (z_start - z_end)
        pts = ([(v_start, z_start)] + [(v, z) for v, z in reversed(PROFILE) if v_end < v < v_start]
               + [(v_end, ground(v_end)), (v_end, z_end)])
        if v_slope_end > v_end:
            pts.append((v_slope_end, z_end))
        s.poly([(X(v), Z(z)) for v, z in pts], PURPLE, PURPLE_D, opacity=0.3)
        s.line(X(v_start) + 2, Z(z_start) + 2, X(v_slope_end) - 2, Z(z_end) - 2, stroke=PURPLE_D, w=0.3, extra=' marker-end="url(#arr)"')
        s.text(X(v_start - 0.5), Z(z_start - 0.5) + 4.5, "45°", size=2.6, fill=PURPLE_D)
        s.text(X(v_start - PIT_LENGTH / 2), Z(ground(v_end)) - 5, pit["name"], size=3.0, fill=PURPLE_D, anchor="middle", bold=True)
        if capped:
            bottom_note = f"bunn {lvl(BOTTOM)}", "= planlagt bunn"
        else:
            bottom_note = f"bunn ca. {lvl(z_end, 1)}", f"{num(z_end - BOTTOM, 1)} m over planlagt bunn"
        s.text(X(v_end) + note_dx, Z(z_end) + 3.2, bottom_note[0], size=2.6, fill=PURPLE_D, anchor="middle", bold=True)
        s.text(X(v_end) + note_dx, Z(z_end) + 6.2, bottom_note[1], size=2.3, fill=PURPLE_D, anchor="middle")
        yd = Z(ground(v_end)) - 2
        s.line(X(v_start), yd, X(v_end), yd, stroke=PURPLE_D, w=0.2)
        for v in (v_start, v_end):
            s.line(X(v), yd - 1, X(v), yd + 1, stroke=PURPLE_D, w=0.2)
        s.text(X(v_start - PIT_LENGTH / 2), yd - 0.8, f"{num(PIT_LENGTH, 1)} m", size=2.3, fill=PURPLE_D, anchor="middle")
    return draw


def existing_pit(s: Svg, X, Z):
    """Existing corner pit with the stone met at its bottom (size and position of the stone not measured)."""
    e = EXISTING
    top = ground(e["v0"])
    s.poly([(X(e["v0"]), Z(top)), (X(e["v1"]), Z(top)), (X(e["v1"]), Z(top - e["depth"])), (X(e["v0"]), Z(top - e["depth"]))],
           ORANGE, ORANGE, opacity=0.45)
    vm, zm = (e["v0"] + e["v1"]) / 2, top - e["depth"] - 0.15
    s.ellipse(X(vm), Z(zm), 7, 3.2, "#9e9e9e", "#424242")
    s.line(X(vm), Z(zm), X(4.6), Z(3.1), stroke="#424242", w=0.2)
    s.text(X(4.6) - 1, Z(3.1) + 0.8, f"gravd hull, ca. {num(e['depth'], 1)} m dypt, med stein som kappes", size=2.3, fill="#424242", anchor="end")


def rig_hole(s: Svg, X, Z):
    v, half = RIG["v"], RIG["pit"] / 2
    s.poly([(X(v - half), Z(LEVEL_LOW)), (X(v + half), Z(LEVEL_LOW)), (X(v + half), Z(BOTTOM)), (X(v - half), Z(BOTTOM))],
           TEAL, TEAL_D, opacity=0.3)
    s.line(X(v), Z(BOTTOM), X(v), Z(CLAY), stroke=TEAL_D, w=1.0)
    s.line(X(v), Z(CLAY), X(v), Z(Z_BOT) - 2, stroke=TEAL_D, w=0.5, extra=' marker-end="url(#arrt)"')
    s.text(X(v), Z(LEVEL_LOW) - 2, "Rigg", size=3.0, fill=TEAL_D, anchor="middle", bold=True)
    s.text(X(v) + 2, Z(-0.2), "forboring gjennom fyllet", size=2.3, fill=TEAL_D)
    s.text(X(v) + 2, Z(-2.6), "sondering til ca. kote −15", size=2.3, fill=TEAL_D)
    s.text(X(v) + 2, Z(-2.6) + 3, "(dybden settes av geoteknikeren)", size=2.2, fill=TEAL_D)


def build_section() -> str:
    s = Svg()
    s.add('<svg xmlns="http://www.w3.org/2000/svg" width="560mm" height="500mm" viewBox="0 0 560 500">')
    s.add('<rect width="100%" height="100%" fill="#fff"/>')
    s.add(f'<defs>{marker("arr", PURPLE_D)}{marker("arrt", TEAL_D, 6)}</defs>')
    s.add(f"<g {FONT}>")
    p1, p2, p3 = PITS
    panel(s, 500, 134, 21.5, f"Snitt A – mellom kolonnelinje D og E (u ca. {num(p1['u'], 1)}), sett mot øst. Hull 1 og hullet med rigg",
          [("rad 9", 3.5), ("rad 8", 6.3), ("rad 7", 10.4), ("rad 6", 14.0), ("rad 5", 16.2)], [sloped_pit(p1, 22), rig_hole])
    panel(s, 500, 340, 9.0, f"Snitt B – mellom kolonnelinje C og D (u ca. {num(p2['u'], 1)}), sett mot øst. Hull 2",
          [("rad 9", 3.6), ("rad 8", 6.4)], [sloped_pit(p2, 0)])
    panel(s, 280, 340, 8.0, f"Snitt C – langs vegg G (u ca. {num(p3['u'], 1)}), sett mot øst. Hull 3",
          [("rad 9", 3.3), ("rad 8", 6.35)], [sloped_pit(p3, 22), existing_pit])

    lx, ly = 30, 432
    s.text(lx, ly, f"Prøvehull og sondering i snitt (skisse {SKETCH_DATE}, ikke målt på stedet)", size=3.6, bold=True)
    legend = [
        (PURPLE_D, f"Foreslått prøvehull gravd for hånd: {num(PIT_LENGTH, 1)} m langt, bunnen faller 45° mot Fjordgata"
                   " og stanser ved planlagt bunn (rettet 19.12.2026)."),
        (PURPLE_D, "Hull 1 starter ved rad 9 og er dypest inntil sørveggen. Hull 2 ligger mellom rad 8 og rad 9."),
        (PURPLE_D, f"Hull 3 er hullet i sørøstre hjørne. Det utvides til {num(PIT_TOP, 1)} m øverst og graves på skrå som hull 1."),
        (ORANGE, f"Oransje i snitt C: hullet slik det er gravd i dag, ca. {num(EXISTING['depth'], 1)} m dypt. Steinen er tegnet skjematisk, ikke målt."),
        (TEAL_D, f"Hullet med rigg: grop på {num(RIG['pit'], 1)} m ned til planlagt bunn, så forboring og sondering."),
        (BROWN, f"Dagens nivå: {lvl(LEVEL_HIGH)} innerst og {lvl(LEVEL_LOW)} fra v ca. 3–4, anslått fra statusmøtet 24.11.2026."),
        ("#000", f"Planlagt bunn {lvl(BOTTOM)} gjelder plata som såle (alternativ B)."),
        ("#000", "Kotene er fra graveplan_grunnlag.json. Vannrette mål er fra laserskanningen (K-102-rammen)."),
        ("#000", f"Sørveggen: innside v {num(SOUTH_WALL_IN)} i laserskanningen. Graveplanen har v {num(grounds['murer']['sydvegg_innside_v']['v'])}."),
        ("#000", "Stolperadene (grå stiplet) står bak snittet. Fjordgata er til høyre."),
        ("#000", "Målestokk 1:50 ved 560 × 500 mm."),
    ]
    for i, (color, line_text) in enumerate(legend):
        s.rect(lx, ly + 6 + i * 5.2, 4, 2.4, color)
        s.text(lx + 7, ly + 8.2 + i * 5.2, line_text, size=2.8)
    s.add("</g></svg>")
    return "\n".join(s.out)


def main() -> int:
    OUT_PLAN.parent.mkdir(parents=True, exist_ok=True)
    for path, content in ((OUT_PLAN, build_plan()), (OUT_SECTION, build_section())):
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
