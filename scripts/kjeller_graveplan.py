# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy"]
# ///
"""
Excavation plan (K-400) and sections (K-401 long, K-402 cross) for the new basement in
Fjordgata 30, plus excavation volumes.

All input numbers live in prosjektering/kjeller/tegninger/graveplan_grunnlag.json, each with
its source, except the estimated wall feet, which are read from
prosjektering/kjeller/beregninger/murfot.json (AN81-AN83). Coordinates: u along grid A->G (A = 0), v along grid 9->1 (grid 9 = 0 at
Fjordgata, grid 1 = 31.7 at the river). Levels in NN2000.

Writes SVG and PNG for each sheet (no PDF until the owner asks for it) to prosjektering/kjeller/tegninger/ and the computed
levels and volumes to graveplan_resultat.json in the same folder.

Usage (from the project root):
    uv run scripts/kjeller_graveplan.py [--data <json>] [--out <dir>] [--date YYYY-MM-DD (default: tegningsdato in the data file)]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

DEFAULT_DATA = Path("prosjektering/kjeller/tegninger/graveplan_grunnlag.json")
WALL_FEET = Path("prosjektering/kjeller/beregninger/murfot.json")  # estimated wall feet (AN81-AN83)
SHEET_W, SHEET_H = 420.0, 297.0  # A3 landscape, mm

RED = "#c0392b"
BLUE = "#1f5fa8"
GREY = "#808080"
DEPTH_CLASSES = [  # (min depth, max depth, colour, label)
    (0.0, 0.5, "#fde0c5", "0–0,5 m"),
    (0.5, 1.0, "#facba0", "0,5–1,0 m"),
    (1.0, 1.5, "#f6a66b", "1,0–1,5 m"),
    (1.5, 2.0, "#ef7d3c", "1,5–2,0 m"),
    (2.0, 9.9, "#d9541e", "over 2,0 m"),
]


def fmt(x: float, nd: int = 2) -> str:
    """Norwegian decimal comma."""
    return f"{x:.{nd}f}".replace(".", ",").replace("-", "−")


def kote(z: float) -> str:
    return ("+" if z >= 0 else "") + fmt(z)


def wall_feet() -> dict:
    """Middle estimates of the wall feet from murfot.json: river wall (AN81), south wall (AN83),
    and the long walls as depth below terrain, capped (AN82)."""
    mf = json.loads(WALL_FEET.read_text(encoding="utf-8"))
    tw, lw = mf["tverrmur"], mf["langvegger"]
    return {"tverrmur": round(tw["terreng_utside"] - tw["fot_under_terreng_utside_m"][1], 2),
            "sydvegg": mf["sydvegg"]["fot"][1],
            "langvegg_cap": lw["terreng_maks"], "langvegg_under_terreng": lw["fot_under_terreng_m"][1]}


# ---------------------------------------------------------------------------------------
# Calculations
# ---------------------------------------------------------------------------------------

class Terrain:
    def __init__(self, points):
        p = sorted(points)
        self.v = np.array([a for a, _ in p])
        self.z = np.array([b for _, b in p])

    def __call__(self, v):
        return np.interp(v, self.v, self.z)


def levels(d: dict, alt: dict) -> dict:
    """Levels for one alternative: slab thickness, optional pad footings, elevator pit depth."""
    o = d["oppbygging"]
    floor, t = alt["gulv_kjeller"], alt["plate_t"]
    below = o["xps_under_plate"]["t"] + o["renseskikt"]["t"]
    slab_uk = floor - t
    general = slab_uk - below
    if alt["fundamenter"]:
        footing = slab_uk - o["fundament"]["t"] - o["xps_under_fundament"]["t"] - o["renseskikt"]["t"]
    else:
        footing = general
    pit = floor - alt["heis_dybde"] - t - below
    return {"gulv": floor, "uk_plate": slab_uk, "bunn_generelt": general,
            "bunn_fundament": footing, "bunn_heisgrube": pit, "fundamenter": alt["fundamenter"]}


def shear_keys(d: dict) -> dict | None:
    """Shear keys against sliding (plate as raft only), from tegninger_grunnlag.json next to the data file."""
    p = Path(d.get("_tegninger_grunnlag", "prosjektering/kjeller/tegninger/tegninger_grunnlag.json"))
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8")).get("tenner")


def key_positions(tk: dict) -> np.ndarray:
    return np.linspace(tk["v_forste"], tk["v_siste"], tk["antall"])


def status_profile(d: dict) -> Terrain:
    """Dig level reported 24.11.2026 (not surveyed)."""
    return Terrain(d["status_2026_11_24"]["profil"]["punkter"])


def volumes(d: dict, terrain: Terrain, lv: dict) -> dict:
    m = d["murer"]
    u0, u1 = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"]
    v0 = m["sydvegg_innside_v"]["v"]
    v1 = m["ny_kjellervegg_mot_mur"]["v"][1]
    vs = np.linspace(v0, v1, 2001)
    depth = np.clip(terrain(vs) - lv["bunn_generelt"], 0, None)
    width = u1 - u0
    main = float(np.trapezoid(depth, vs) * width)
    area_main = (v1 - v0) * width
    dug = vs[depth > 0]
    area_dug = float((dug.max() - dug.min()) * width) if len(dug) else 0.0

    eg = m["eg_utvidelse"]
    vs2 = np.linspace(*eg["v"], 401)
    d2 = np.clip(terrain(vs2) - lv["bunn_generelt"], 0, None)
    ext = float(np.trapezoid(d2, vs2) * (eg["u"][1] - eg["u"][0]))

    f = d["oppbygging"]["fundament"]
    footing = f["antall"] * f["b"] ** 2 * (lv["bunn_generelt"] - lv["bunn_fundament"]) if lv["fundamenter"] else 0.0
    tk = shear_keys(d)
    teeth = tk["antall"] * width * tk["bredde_m"] * tk["under_bunn_grop_m"] if (tk and not lv["fundamenter"]) else 0.0
    h = d["heisgrube"]
    pit_area = (h["u"][1] - h["u"][0]) * (h["v"][1] - h["v"][0])
    pit = pit_area * (lv["bunn_generelt"] - lv["bunn_heisgrube"])
    # Upper bound for what may already be removed: terrain above the reported dig level
    st = status_profile(d)
    removed_max = float(np.trapezoid(np.clip(terrain(vs) - np.maximum(st(vs), lv["bunn_generelt"]), 0, None), vs) * width)
    rest_max = float(np.max(np.minimum(terrain(vs), st(vs)) - lv["bunn_generelt"]))
    return {
        "hovedareal_m2": round(area_main, 1),
        "areal_med_graving_m2": round(area_dug, 1),
        "hovedareal_m3": round(main, 1),
        "utvidelse_EG_m3": round(ext, 1),
        "fundamenter_m3": round(footing, 1),
        "heisgrube_m3": round(pit, 1),
        "tenner_m3": round(teeth, 1),
        "sum_m3": round(main + ext + footing + pit + teeth, 1),
        "kan_vaere_fjernet_maks_m3": round(removed_max, 1),
        "gjenstaaende_dybde_under_dagens_nivaa_m": round(rest_max, 2),
        "storste_gravedybde_m": round(float(depth.max()), 2),
    }


def compute(d: dict) -> dict:
    t23, t25 = Terrain(d["terreng_e23"]["punkter"]), Terrain(d["terreng_e25"]["punkter"])
    base = levels(d, d["alternativer"]["B"])
    alt = levels(d, d["alternativer"]["A"])
    roof = d["nivaaer"]["uk_dekke_i_dag"]["z"]
    return {
        "nivaaer": {k: (round(v, 2) if isinstance(v, float) else v) for k, v in base.items()},
        "nivaaer_A": {k: (round(v, 2) if isinstance(v, float) else v) for k, v in alt.items()},
        "volum_E23": volumes(d, t23, base),
        "volum_E25": volumes(d, t25, base),
        "volum_A_E23": volumes(d, t23, alt),
        "dybde_under_tak": {k: round(roof - base[k], 2) for k in ("gulv", "bunn_generelt", "bunn_fundament", "bunn_heisgrube")},
        "dybde_under_tak_A": {k: round(roof - alt[k], 2) for k in ("gulv", "bunn_generelt", "bunn_fundament", "bunn_heisgrube")},
        "terreng_E23_ved_akser": {a: round(float(t23(v)), 2) for a, v in d["akser_v"].items() if v <= 24},
    }


# ---------------------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------------------

def new_sheet():
    fig = plt.figure(figsize=(SHEET_W / 25.4, SHEET_H / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, SHEET_W)
    ax.set_ylim(0, SHEET_H)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((8, 8), SHEET_W - 16, SHEET_H - 16, fill=False, lw=0.6))
    return fig, ax


def title_block(ax, number: str, title: str, scale: str, date: str, notes: list[str]):
    x0, y0, w, h = SHEET_W - 8 - 150, 8, 150, 34
    ax.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=0.6))
    ax.text(x0 + 3, y0 + h - 6, "Fjordgata 30 – ny kjeller", fontsize=8, weight="bold")
    ax.text(x0 + 3, y0 + h - 12, title, fontsize=7.5)
    ax.text(x0 + 3, y0 + h - 18, "Byggherre: KodeWorks Eiendom AS", fontsize=6)
    ax.text(x0 + 3, y0 + 9, f"Målestokk {scale} (A3)   Dato {date}   Koter NN2000", fontsize=6)
    ax.text(x0 + 3, y0 + 3, "UTKAST – til kontroll av prosjekteringsleder og RIB", fontsize=6, color=RED)
    ax.text(x0 + w - 3, y0 + h - 8, number, fontsize=14, weight="bold", ha="right")
    for i, n in enumerate(notes):
        ax.text(12, 12 + 3.6 * (len(notes) - 1 - i), n, fontsize=5.6, va="bottom")


def bubble(ax, x, y, label, r=3.2):
    ax.add_patch(Circle((x, y), r, fill=False, lw=0.5, color="black"))
    ax.text(x, y, label, ha="center", va="center", fontsize=6)


def dim_h(ax, xa, xb, y, text, fs=5.5, tick=1.2):
    ax.plot([xa, xb], [y, y], lw=0.35, color="black")
    for x in (xa, xb):
        ax.plot([x - tick / 2, x + tick / 2], [y - tick / 2, y + tick / 2], lw=0.5, color="black")
    ax.text((xa + xb) / 2, y + 0.8, text, ha="center", va="bottom", fontsize=fs)


def dim_v(ax, x, ya, yb, text, fs=5.5, tick=1.2):
    ax.plot([x, x], [ya, yb], lw=0.35, color="black")
    for y in (ya, yb):
        ax.plot([x - tick / 2, x + tick / 2], [y - tick / 2, y + tick / 2], lw=0.5, color="black")
    ax.text(x - 0.8, (ya + yb) / 2, text, ha="right", va="center", fontsize=fs, rotation=90)


def level_mark(ax, x, y, text, color="black", side="right", fs=5.5):
    ax.add_patch(Polygon([[x - 1.2, y + 1.6], [x + 1.2, y + 1.6], [x, y]], closed=True, color=color))
    ax.text(x + (1.8 if side == "right" else -1.8), y + 1.0, text, fontsize=fs, color=color,
            ha="left" if side == "right" else "right", va="bottom")


def depth_colour(dz: float):
    for lo, hi, c, _ in DEPTH_CLASSES:
        if lo < dz <= hi or (lo == 0 and dz > 0 and dz <= hi):
            return c
    return None


# ---------------------------------------------------------------------------------------
# K-400 plan
# ---------------------------------------------------------------------------------------

def draw_plan(d, res, date, out: Path):
    fig, ax = new_sheet()
    S = 10.0  # mm per metre at 1:100
    X0, Y0 = 32.0, 92.0
    V_MAX = 31.7

    def P(u, v):
        return X0 + (V_MAX - v) * S, Y0 + u * S

    def rect(u0, u1, v0, v1, **kw):
        xa, ya = P(u0, v1)
        xb, yb = P(u1, v0)
        ax.add_patch(Rectangle((xa, ya), xb - xa, yb - ya, **kw))

    m = d["murer"]
    lv = res["nivaaer"]
    t23 = Terrain(d["terreng_e23"]["punkter"])
    uA, uG = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"]
    vS = m["sydvegg_innside_v"]["v"]
    vW = m["ny_kjellervegg_mot_mur"]["v"][1]

    # depth bands (terrain from E-23, assumed constant across the width)
    vs = np.linspace(vS, vW, 381)
    for a, b in zip(vs[:-1], vs[1:]):
        dz = float(t23((a + b) / 2)) - lv["bunn_generelt"]
        c = depth_colour(dz)
        if c:
            rect(uA, uG, a, b, color=c, lw=0)
    # outline of excavation
    rect(uA, uG, vS, vW, fill=False, lw=1.2, edgecolor=RED)

    # E–G extension past the wall line
    eg = m["eg_utvidelse"]
    rect(eg["u"][0], eg["u"][1], eg["v"][0], eg["v"][1], fill=False, hatch="////", edgecolor=GREY, lw=0.6)
    xa, ya = P(eg["u"][0], eg["v"][1])
    ax.text(xa + 1, ya + 49, "E–G forbi murlinja (E-16):", fontsize=4.8)
    ax.text(xa + 1, ya + 45.5, f"terreng under {kote(lv['bunn_generelt'])}, ingen", fontsize=4.8)
    ax.text(xa + 1, ya + 42, "graving i masser. Muren", fontsize=4.8)
    ax.text(xa + 1, ya + 38.5, "krysses – avklares (A9, B2)", fontsize=4.8)
    tg = m["trappegang"]
    rect(tg["u"][0], tg["u"][1], tg["v"][0], tg["v"][1], fill=False, ls="--", edgecolor=GREY, lw=0.6)
    xa, ya = P(tg["u"][0], tg["v"][1])
    ax.text(xa + 2, ya + 30, "Trappegang (E-16)", fontsize=5)
    ax.text(xa + 2, ya + 26, "del av karet (AN54), terreng under bunn:", fontsize=5)
    ax.text(xa + 2, ya + 22, "ingen graving, utstøping ca. 15 m³ (A9)", fontsize=5)

    # existing side walls and south wall
    rect(-0.05, uA, 0.13, 32.4, color="#555555", lw=0)
    rect(uG, 17.62, 0.13, 32.4, color="#555555", lw=0)
    rect(-0.05, 17.62, 0.13, vS, color="#555555", lw=0)
    # new wall against the stone wall (E-16)
    nw = m["ny_kjellervegg_mot_mur"]
    rect(nw["u"][0], nw["u"][1], nw["v"][0], nw["v"][1], color="black", lw=0)

    # stone wall: E-16 line and outer face from IFC/E-25
    l16 = m["e16_murlinje"]["v"]
    vo = m["mur_ytterside_v"]["v"]
    rect(uA, uG, l16[1], vo, fill=False, hatch="....", edgecolor=RED, lw=0)
    for v in l16:
        x, _ = P(0, v)
        ax.plot([x, x], [P(-0.2, 0)[1], P(17.6, 0)[1]], color=RED, lw=0.6, ls=(0, (4, 2)))
    x, _ = P(0, vo)
    ax.plot([x, x], [P(-0.2, 0)[1], P(17.6, 0)[1]], color=RED, lw=0.9, ls=(0, (6, 2)))
    xm = (P(0, l16[1])[0] + x) / 2
    ax.text(xm, P(3.2, 0)[1], "Natursteinsmur\n(bredde usikker,\nse notat)", fontsize=4.8, color=RED,
            ha="center", va="center", rotation=90,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.4))

    # footings at IFC columns (indicative), elevator pit
    b = d["oppbygging"]["fundament"]["b"]
    for u, v in d["soyler_ifc"]["uv"]:
        uu0, uu1 = max(uA, u - b / 2), min(uG, u + b / 2)
        vv0, vv1 = max(vS, v - b / 2), min(vW, v + b / 2)
        if lv["fundamenter"]:
            rect(uu0, uu1, vv0, vv1, fill=False, hatch="xxxx", edgecolor="#5a2d0c", lw=0.5)
        cx, cy = P(u, v)
        ax.add_patch(Rectangle((cx - 1.5, cy - 1.5), 3, 3, color="black"))
    tk = shear_keys(d)
    if tk and not lv["fundamenter"]:
        for kv in key_positions(tk):
            rect(uA, uG, kv - tk["bredde_m"] / 2, kv + tk["bredde_m"] / 2, facecolor="#8d3b12", edgecolor="#5a2d0c", lw=0.4,
                 alpha=0.85)
        x0, y0 = P(uG, key_positions(tk)[-1])
        ax.text(*P(uG + 0.35, key_positions(tk)[len(key_positions(tk)) // 2]),
                f"{tk['antall']} grøfter for tenner mot glidning, {fmt(tk['bredde_m'])} m brede, bunn {kote(lv['bunn_generelt'] - tk['under_bunn_grop_m'])}"
                + (" – første nøkkel er understøpingen av sydveggen (K-305)" if tk.get("forste_nokkel") else ""),
                fontsize=5, color="#5a2d0c", ha="center", va="bottom")
    h = d["heisgrube"]
    rect(h["u"][0], h["u"][1], h["v"][0], h["v"][1], fill=False, hatch="xxxx", edgecolor="#5a2d0c", lw=0.8)
    cx, cy = P(sum(h["u"]) / 2, sum(h["v"]) / 2)
    ax.text(cx, cy, f"Heisgrube\nbunn ca. {kote(lv['bunn_heisgrube'])}", fontsize=5, ha="center", va="center",
            bbox=dict(facecolor="white", edgecolor="none", pad=0.4))

    # grid
    for a, v in d["akser_v"].items():
        x, _ = P(0, v)
        ax.plot([x, x], [Y0 - 12, Y0 + 17.4 * S + 12], color="#2e7d32", lw=0.35, ls="-.")
        bubble(ax, x, Y0 + 17.4 * S + 16, a)
    for a, u in d["akser_u"].items():
        _, y = P(u, 0)
        ax.plot([X0 - 6, X0 + V_MAX * S + 6], [y, y], color="#2e7d32", lw=0.35, ls="-.")
        bubble(ax, X0 + V_MAX * S + 10, y, a)
    # dimension chains
    keys = list(d["akser_v"].keys())
    for k1, k2 in zip(keys[:-1], keys[1:]):
        xa, xb = P(0, d["akser_v"][k1])[0], P(0, d["akser_v"][k2])[0]
        dim_h(ax, xa, xb, Y0 + 17.4 * S + 6, fmt(abs(d["akser_v"][k2] - d["akser_v"][k1]) * 1000, 0))
    yd = Y0 - 6
    chain = [("9", 0.0), ("vegg", vS), ("akse 4", 18.9), ("ny vegg", vW), ("E-16 mur", l16[1]), ("mur ytterside", vo)]
    for (n1, a), (n2, bb) in zip(chain[:-1], chain[1:]):
        dim_h(ax, P(0, a)[0], P(0, bb)[0], yd, fmt((bb - a) * 1000, 0), fs=4.8)
    ax.text(P(0, vo)[0] - 1, yd - 4, "mål fra akse 9 mot elva (mm)", fontsize=4.6, ha="left")

    # spot levels of existing terrain along section A and excavation bottom
    us = d["sok_snitt_langs_u"]["u"]
    for v in [1.0, 3.0, 5.0, 7.0, 9.0, 11.0, 13.0, 15.0, 17.0, 18.9]:
        x, y = P(us, v)
        ax.plot(x, y, marker="+", color="black", ms=3, mew=0.5)
        ax.text(x + 0.8, y + 0.8, kote(float(t23(v))), fontsize=4.6)
    ax.text(P(us, 8.0)[0], P(us, 0)[1] + 4.5, "terreng langs snitt A (E-23), før gravingen høsten 2026", fontsize=4.6)
    vz = float(np.interp(lv["bunn_generelt"], t23.z[::-1], t23.v[::-1]))
    if vW - vz > 0.8:
        ax.text(*P(9.0, (vz + vW) / 2), "ingen graving\n(terreng under\nbunn grop)", fontsize=4.8, ha="center", va="center", rotation=90)
    ax.text(*P(15.6, 4.0), f"Bunn grop {kote(lv['bunn_generelt'])}", fontsize=6.5, weight="bold", color="#5a1a00",
            bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    if lv["fundamenter"]:
        ax.text(*P(15.6, 12.5), f"Bunn fundamenter {kote(lv['bunn_fundament'])}", fontsize=5.5, color="#5a1a00",
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    else:
        ax.text(*P(15.6, 12.5), "Plate 0,70 m som såle – flat bunn med grøfter for tenner, ingen fundamentgroper", fontsize=5.5,
                color="#5a1a00", bbox=dict(facecolor="white", edgecolor="none", pad=0.5))

    # section markers
    x1, y1 = P(us, -1.2)
    x2, _ = P(us, 25.0)
    ax.plot([x2, x1], [y1, y1], color=BLUE, lw=0.6, ls="--")
    ax.text(x1 + 1, y1, "K-401", color=BLUE, fontsize=6, va="center")
    vt = d["snitt_tvers_v"]["v"]
    x, ya = P(-1.0, vt)
    _, yb = P(18.4, vt)
    ax.plot([x, x], [ya, yb], color=BLUE, lw=0.6, ls="--")
    ax.text(x, yb + 1.5, "K-402", color=BLUE, fontsize=6, ha="center")

    # north arrow (north = towards the river = left)
    nx, ny = X0 + 30, Y0 + 17.4 * S + 25
    ax.annotate("", xy=(nx - 8, ny), xytext=(nx + 2, ny), arrowprops=dict(arrowstyle="-|>", lw=0.8, color="black"))
    ax.text(nx - 11, ny, "N", fontsize=8, va="center", ha="right")
    ax.text(X0 + 2, Y0 + 17.4 * S + 24, "Nidelva", fontsize=7, style="italic")
    ax.text(X0 + V_MAX * S - 2, Y0 + 17.4 * S + 24, "Fjordgata", fontsize=7, style="italic", ha="right")
    ax.text(X0 + 150, Y0 + 17.4 * S + 24, "Fjordgata 28 (øst)", fontsize=6, style="italic")
    ax.text(X0 + 45, Y0 - 8, "Fjordgata 32 (vest)", fontsize=6, style="italic")

    # legend
    lx, ly = 12, 70
    ax.text(lx, ly + 8, "Gravedybde fra terreng før gravingen høsten 2026 (E-23) til bunn grop (plate som såle)", fontsize=6, weight="bold")
    for i, (_, _, c, lab) in enumerate(DEPTH_CLASSES):
        ax.add_patch(Rectangle((lx + i * 22, ly), 6, 4, color=c))
        ax.text(lx + i * 22 + 7, ly + 2, lab, fontsize=5.2, va="center")
    items = [
        ("xxxx", "#5a2d0c", "Heisgrube (lav grube 0,5 m, antatt). Svarte ruter: søyler fra IFC"),
        ("....", RED, "Natursteinsmur mellom E-16-linja og yttersiden fra IFC/E-25"),
        ("////", GREY, "Kjeller forbi murlinja i akse E–G (E-16)"),
        ("", "#8d3b12", "Grøfter for tenner mot glidning, 0,5 m brede, 0,5 m under bunn grop (notat om glidning)"),
    ]
    for i, (hatch, col, lab) in enumerate(items):
        ax.add_patch(Rectangle((lx, ly - 7 - 6 * i), 6, 4, fill=not hatch, facecolor=col, hatch=hatch or None,
                               edgecolor=col, lw=0.5))
        ax.text(lx + 8, ly - 5 - 6 * i, lab, fontsize=5.2, va="center")

    v23 = res["volum_E23"]
    vol = [
        "Volum med plate som såle (fast masse, fra terreng før høsten 2026):",
        f"  hovedareal {fmt(v23['hovedareal_m3'], 0)} m³ + fundamenter {fmt(v23['fundamenter_m3'], 0)} m³ "
        f"+ heisgrube {fmt(v23['heisgrube_m3'], 0)} m³ + tenner {fmt(v23['tenner_m3'], 0)} m³ = {fmt(v23['sum_m3'], 0)} m³",
        f"  med terrenget fra E-25: {fmt(res['volum_E25']['sum_m3'], 0)} m³. "
        f"ISY-løsningen (plate 0,45 m + punktfundamenter): {fmt(res['volum_A_E23']['sum_m3'], 0)} m³",
    ]
    for i, t in enumerate(vol):
        ax.text(150, 70 + 8 - 4.2 * i, t, fontsize=5.6, weight="bold" if i == 0 else None)

    title_block(ax, "K-400", "Graveplan, plan −1", "1:100", date, [
        "Grunnlag: E-16 (14.08.2026), E-23 (06.02.2026), E-25 (14.08.2026), IFC «eksisterende»/«standard» (SAAHA 2023), ISY 19.10.2026. Se graveplan_grunnlag.json.",
        "Bunn grop = gulv +1,70 − plate 0,70 (såle) − XPS 0,05 − renseskikt 0,10. ISY-løsningen (plate 0,45 + fundamenter): bunn +1,10 / fundament +0,70. Se notat.",
        "Terrenget er bare kjent langs snitt A og er antatt vannrett på tvers. Det som er gravd ut høsten 2026, er ikke målt inn.",
        "Murens plassering og bredde er usikker (to tolkninger, se notat om natursteinsmuren). Søyler innerst mot Fjordgata mangler i IFC.",
    ])
    save(fig, out / "K-400_graveplan")


# ---------------------------------------------------------------------------------------
# K-401 long section and K-402 cross section
# ---------------------------------------------------------------------------------------

def draw_long(d, res, date, out: Path):
    fig, ax = new_sheet()
    lv = res["nivaaer"]
    t23 = Terrain(d["terreng_e23"]["punkter"])
    t25 = Terrain(d["terreng_e25"]["punkter"])
    m, n = d["murer"], d["nivaaer"]
    feet = wall_feet()

    def panel(S, V_LEFT, V_RIGHT, Z_LOW, Z_HIGH, X0, Y0, title, detail=False):
        def P(v, z):
            return X0 + (V_LEFT - v) * S, Y0 + (z - Z_LOW) * S

        def poly(pts, **kw):
            ax.add_patch(Polygon([P(v, z) for v, z in pts], closed=True, **kw))

        n_p, n_l, n_t = len(ax.patches), len(ax.lines), len(ax.texts)
        vs = np.linspace(V_RIGHT, V_LEFT, 600)
        # soil below terrain (E-23)
        poly([(v, float(t23(v))) for v in vs] + [(V_LEFT, Z_LOW), (V_RIGHT, Z_LOW)],
             facecolor="none", edgecolor="#9e9e9e", hatch="////", lw=0)
        # excavation between terrain and bottom
        vS, vW = m["sydvegg_innside_v"]["v"], m["ny_kjellervegg_mot_mur"]["v"][1]
        ve = np.linspace(vS, vW, 400)
        top = np.maximum(t23(ve), lv["bunn_generelt"])
        poly([(v, z) for v, z in zip(ve, top)] + [(vW, lv["bunn_generelt"]), (vS, lv["bunn_generelt"])],
             facecolor="#f6a66b", edgecolor="none", alpha=0.85)
        # terrain lines
        ax.plot(*zip(*[P(v, float(t23(v))) for v in vs]), color="black", lw=0.8)
        v25 = np.linspace(max(V_RIGHT, 0.57), min(V_LEFT, 22.17), 300)
        ax.plot(*zip(*[P(v, float(t25(v))) for v in v25]), color="black", lw=0.5, ls=(0, (3, 2)))
        # reported dig level 24.11 (not surveyed)
        st = status_profile(d)
        vv = np.linspace(vS, vW, 400)
        zz = np.minimum(st(vv), t23(vv))
        ax.plot(*zip(*[P(v, z) for v, z in zip(vv, zz)]), color="#6a1b9a", lw=0.7, ls=(0, (1, 1.5)))
        if not detail:
            ax.text(P(12.0, 0)[0], P(0, 1.60)[1] + 0.6, "ca. +1,60 / +2,35: gravd hit pr. 24.11 (estimat, ikke innmålt)",
                    fontsize=4.6, color="#6a1b9a")
        # alternative A bottom (project manager's numbers)
        lA = res["nivaaer_A"]
        ax.plot([P(vS, 0)[0], P(vW, 0)[0]], [P(0, lA["bunn_generelt"])[1]] * 2, color=RED, lw=0.6, ls=(0, (5, 2)))
        ax.text(P(vS + 0.5, 0)[0], P(0, lA["bunn_generelt"])[1] + 0.5, f"ISY-løsning {kote(lA['bunn_generelt'])}", fontsize=4.6,
                color=RED, ha="right")
        # planned slab, insulation, bottom
        poly([(vS, lv["gulv"]), (vW, lv["gulv"]), (vW, lv["uk_plate"]), (vS, lv["uk_plate"])],
             facecolor="#bdbdbd", edgecolor="black", lw=0.5)
        ax.plot([P(vS, 0)[0], P(vW, 0)[0]], [P(0, lv["bunn_generelt"])[1]] * 2, color=RED, lw=1.1)
        # projected footings (columns 1.2 m off the section line)
        b = d["oppbygging"]["fundament"]["b"]
        for u, v in d["soyler_ifc"]["uv"]:
            if lv["fundamenter"] and abs(u - d["sok_snitt_langs_u"]["u"]) < 1.5:
                v0, v1 = max(vS, v - b / 2), min(vW, v + b / 2)
                poly([(v0, lv["uk_plate"]), (v1, lv["uk_plate"]), (v1, lv["bunn_fundament"]),
                      (v0, lv["bunn_fundament"])], facecolor="none", edgecolor=RED, lw=0.6, ls="--")
        # shear keys below the pit bottom (plate as raft)
        tk = shear_keys(d)
        if tk and not lv["fundamenter"]:
            kb_ = lv["bunn_generelt"] - tk["under_bunn_grop_m"]
            for kv in key_positions(tk):
                poly([(kv - tk["bredde_m"] / 2, lv["bunn_generelt"]), (kv + tk["bredde_m"] / 2, lv["bunn_generelt"]),
                      (kv + tk["bredde_m"] / 2, kb_), (kv - tk["bredde_m"] / 2, kb_)], facecolor="#f6a66b",
                     edgecolor=RED, lw=0.6)
            if not detail:
                ax.text(P(10.0, 0)[0], P(0, kb_)[1] - 1.2, f"grøfter for {tk['antall']} tenner mot glidning, bunn {kote(kb_)}",
                        fontsize=4.6, color=RED, ha="center", va="top")
        # new walls: against stone wall and towards Fjordgata
        nw = m["ny_kjellervegg_mot_mur"]["v"]
        poly([(nw[0], lv["uk_plate"]), (nw[1], lv["uk_plate"]), (nw[1], n["uk_dekke_planlagt"]["z"]),
              (nw[0], n["uk_dekke_planlagt"]["z"])], facecolor="black")
        # stone wall (two interpretations)
        l16, vo = m["e16_murlinje"]["v"], m["mur_ytterside_v"]["v"]
        zt = m["mur_topp_z"]["z"]
        zf = feet["tverrmur"]
        poly([(nw[1], zt), (vo, zt), (vo, zf), (nw[1], zf)], facecolor="#f2d0cb", edgecolor=RED, lw=0.5,
             hatch="....")
        ax.plot([P(vo, 0)[0], P(nw[1], 0)[0]], [P(0, zf)[1]] * 2, color="white", lw=1.2)
        ax.plot([P(vo, 0)[0], P(nw[1], 0)[0]], [P(0, zf)[1]] * 2, color=RED, lw=0.5, ls=":")
        for v in l16:
            ax.plot([P(v, 0)[0]] * 2, [P(0, zf)[1], P(0, zt)[1]], color=RED, lw=0.5, ls=(0, (4, 2)))
        ax.text(*P((nw[1] + vo) / 2, 1.6), f"Natursteinsmur\nfot antatt\nca. {kote(zf)} (AN81)",
                fontsize=4.6 if not detail else 6, ha="center", va="center", color=RED)
        # south wall (Fjordgata): slate dry-stone wall, concrete only at the top (K139), foot estimated (AN83)
        zs, z1 = feet["sydvegg"], n["etasje1_eksisterende"]["z"]
        poly([(0.13, zs), (0.45, zs), (0.45, z1 - 0.4), (0.13, z1 - 0.4)], facecolor="#f2d0cb", edgecolor=RED,
             lw=0.5, hatch="....")
        poly([(0.13, z1 - 0.4), (0.45, z1 - 0.4), (0.45, z1), (0.13, z1)], facecolor="#555555")
        ax.plot([P(0.13, 0)[0], P(0.45, 0)[0]], [P(0, zs)[1]] * 2, color=RED, lw=0.5, ls=":")
        # deck over the basement (planned) and crawl space deck
        poly([(-0.2, n["uk_dekke_planlagt"]["z"]), (vo, n["uk_dekke_planlagt"]["z"]),
              (vo, n["etasje1_planlagt"]["z"]), (-0.2, n["etasje1_planlagt"]["z"])], facecolor="#9e9e9e")
        if V_LEFT > vo:
            poly([(vo, 2.9), (V_LEFT, 2.9), (V_LEFT, 3.0), (vo, 3.0)], facecolor="#9e9e9e")
        # street
        if V_RIGHT < 0:
            ax.plot([P(V_RIGHT, 0)[0], P(-0.0, 0)[0]], [P(0, n["terreng_fjordgata"]["z"])[1]] * 2, color="black",
                    lw=0.8)
        # water levels
        for key, col, lab in [("middel_lavvann", BLUE, "Middel lavvann"), ("middel_hoyvann", BLUE, "Middel høyvann"),
                              ("stormflo_200aar_i_dag", "#00838f", "200-års stormflo i dag"),
                              ("stormflo_200aar", "#00838f", "200-års stormflo med klima (F-04)"),
                              ("dim_vannstand", "#00838f", "Dim. vannstand (RIB)")]:
            z = n[key]["z"]
            if not Z_LOW < z < Z_HIGH:
                continue
            ax.plot([P(V_LEFT, 0)[0], P(V_RIGHT, 0)[0]], [P(0, z)[1]] * 2, color=col, lw=0.4, ls=(0, (6, 3)))
            ax.text(P(V_LEFT, 0)[0] + 0.5, P(0, z)[1] + 0.4, f"{lab} {kote(z)}", fontsize=4.4, color=col)
        # clip the geometry to the panel frame
        xa, ya = P(V_LEFT, Z_LOW)
        xb, yb = P(V_RIGHT, Z_HIGH)
        frame = Rectangle((xa, ya), xb - xa, yb - ya, fill=False, lw=0.4, edgecolor="#bbbbbb")
        ax.add_patch(frame)
        for art in ax.patches[n_p:-1] + ax.lines[n_l:] + ax.texts[n_t:]:
            art.set_clip_path(frame)
        # axes
        for a, v in d["akser_v"].items():
            if V_RIGHT <= v <= V_LEFT:
                x = P(v, 0)[0]
                ax.plot([x, x], [P(0, Z_LOW)[1], P(0, Z_HIGH)[1]], color="#2e7d32", lw=0.3, ls="-.")
                bubble(ax, x, P(0, Z_HIGH)[1] + 4, a, r=2.6)
        # level marks
        xr = P(V_RIGHT, 0)[0] - (2 if detail else 4)
        for z, lab, col in [(lv["gulv"], "Ferdig gulv", "black"), (lv["bunn_generelt"], "Bunn grop", RED),
                            (lv["bunn_fundament"], "Bunn fundament", RED) if lv["fundamenter"] else (lv["uk_plate"], "UK plate", "black"),
                            (n["uk_dekke_planlagt"]["z"], "UK dekke", "black")]:
            if detail:
                level_mark(ax, P(17.4, 0)[0], P(0, z)[1], f"{kote(z)} {lab}", color=col)
            else:
                level_mark(ax, xr, P(0, z)[1], f"{lab} {kote(z)}", color=col, side="left")
        ax.text(X0, P(0, Z_HIGH)[1] + 9, title, fontsize=7, weight="bold")
        return P

    panel(10.0, 26.0, -2.0, -1.0, 5.5, 14, 190, "Snitt A langs (u = 6,76 m, mellom akse C og D) – 1:100")
    # detail at 1:50 around the stone wall
    panel(20.0, 24.5, 15.5, -0.5, 4.8, 24, 50, "Detalj ved natursteinsmuren – 1:50", detail=True)

    ax.text(230, 112, "Tegnforklaring", fontsize=6, weight="bold")
    leg = [
        ("—", "black", "Terreng før graving, E-23 (eksisterende, NN2000)"),
        ("- -", "black", "Terreng etter E-25 (rød stiplet linje, 0,1–0,2 m høyere)"),
        ("▇", "#f6a66b", "Graveomfang ned til bunn grop"),
        ("—", RED, "Bunn grop med plate 0,70 m som såle; stiplet: ISY-løsningen (plate 0,45 m + fundamenter)"),
        ("▇", "#f6a66b", "Grøfter for tenner mot glidning under bunn grop (0,5 × 0,5 m, ca. 1,8 m avstand)"),
        ("▒", RED, "Tørrmur: natursteinsmuren mellom E-16-linja og yttersiden fra IFC/E-25, og sydveggen"),
        ("···", "#6a1b9a", "Gravenivå rapportert 24.11.2026 (ikke innmålt)"),
    ]
    for i, (sym, col, lab) in enumerate(leg):
        ax.text(230, 107 - 4.2 * i, sym, color=col, fontsize=6)
        ax.text(238, 107 - 4.2 * i, lab, fontsize=5.3)
    title_block(ax, "K-401", "Snitt langs med graveomfang", "se snitt", date, [
        "Snittet er tegnet uten overhøyde: øvre del i 1:100, detaljen i 1:50.",
        "Terreng: E-23 (eksisterende snitt A). Bunn grop fra gulv +1,70 (E-25), plate 0,70 m som såle, XPS og renseskikt. ISY-løsningen stiplet.",
        "Natursteinsmuren: den røde linja i E-16 (ved akse 4) og yttersiden fra skanningen (IFC) er tegnet. Bredden er ikke målt.",
        f"Foten er estimert, ikke sett: natursteinsmuren ca. {kote(feet['tverrmur'])} (AN81), sydveggen ca. {kote(feet['sydvegg'])} (AN83, tørrmur av skifer med betong øverst, K139).",
    ])
    save(fig, out / "K-401_snitt_langs")


def draw_cross(d, res, date, out: Path):
    fig, ax = new_sheet()
    lv = res["nivaaer"]
    n, m = d["nivaaer"], d["murer"]
    vt = d["snitt_tvers_v"]["v"]
    t23 = Terrain(d["terreng_e23"]["punkter"])
    t25 = Terrain(d["terreng_e25"]["punkter"])
    S, U_LEFT, U_RIGHT, Z_LOW, Z_HIGH = 20.0, -0.9, 18.3, -0.8, 5.3
    X0, Y0 = 18.0, 62.0

    def P(u, z):
        return X0 + (u - U_LEFT) * S, Y0 + (z - Z_LOW) * S

    def poly(pts, **kw):
        ax.add_patch(Polygon([P(u, z) for u, z in pts], closed=True, **kw))

    uA, uG = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"]
    zt, zt25 = float(t23(vt)), float(t25(vt))
    poly([(U_LEFT, zt), (U_RIGHT, zt), (U_RIGHT, Z_LOW), (U_LEFT, Z_LOW)], facecolor="none", edgecolor="#9e9e9e",
         hatch="////", lw=0)
    poly([(uA, zt), (uG, zt), (uG, lv["bunn_generelt"]), (uA, lv["bunn_generelt"])], facecolor="#f6a66b",
         edgecolor="none", alpha=0.85)
    ax.plot([P(uA, 0)[0], P(uG, 0)[0]], [P(0, zt)[1]] * 2, color="black", lw=0.8)
    ax.plot([P(uA, 0)[0], P(uG, 0)[0]], [P(0, zt25)[1]] * 2, color="black", lw=0.5, ls=(0, (3, 2)))
    ax.text(P(8.6, 0)[0], P(0, zt25)[1] + 1, f"terreng E-25 {kote(zt25)} / E-23 {kote(zt)} (antatt vannrett på tvers)",
            fontsize=5.5, ha="center")
    # slab and bottom
    poly([(uA, lv["gulv"]), (uG, lv["gulv"]), (uG, lv["uk_plate"]), (uA, lv["uk_plate"])], facecolor="#bdbdbd",
         edgecolor="black", lw=0.5)
    ax.plot([P(uA, 0)[0], P(uG, 0)[0]], [P(0, lv["bunn_generelt"])[1]] * 2, color=RED, lw=1.1)
    b = d["oppbygging"]["fundament"]["b"]
    for u, v in d["soyler_ifc"]["uv"]:
        if abs(v - vt) < 0.3 and lv["fundamenter"]:
            poly([(u - b / 2, lv["uk_plate"]), (u + b / 2, lv["uk_plate"]), (u + b / 2, lv["bunn_fundament"]),
                  (u - b / 2, lv["bunn_fundament"])], facecolor="#9e9e9e", edgecolor=RED, lw=0.6)
            poly([(u - 0.15, lv["gulv"]), (u + 0.15, lv["gulv"]), (u + 0.15, n["uk_dekke_planlagt"]["z"]),
                  (u - 0.15, n["uk_dekke_planlagt"]["z"])], facecolor="#555555")
            ax.text(*P(u, lv["bunn_fundament"] - 0.25), f"fundament 2,0 × 2,0 × 0,40\nbunn {kote(lv['bunn_fundament'])}",
                    fontsize=5, ha="center", va="top")
    h = d["heisgrube"]
    if h["v"][0] <= vt <= h["v"][1]:
        poly([(h["u"][0], lv["gulv"]), (h["u"][1], lv["gulv"]), (h["u"][1], lv["bunn_heisgrube"]),
              (h["u"][0], lv["bunn_heisgrube"])], facecolor="#f6a66b", edgecolor=RED, lw=0.6, hatch="xx")
        ax.text(*P(sum(h["u"]) / 2, lv["bunn_heisgrube"] - 0.15), f"heisgrube (antatt)\nbunn {kote(lv['bunn_heisgrube'])}",
                fontsize=5, ha="center", va="top")
    # existing side walls: part modelled in IFC, below it the stone wall down to the estimated foot (AN82)
    feet = wall_feet()
    zfl = round(min(zt, feet["langvegg_cap"]) - feet["langvegg_under_terreng"], 2)
    for u0, u1 in [(-0.05, uA), (uG, 17.62)]:
        poly([(u0, 2.95), (u1, 2.95), (u1, n["etasje1_eksisterende"]["z"]), (u0, n["etasje1_eksisterende"]["z"])],
             facecolor="#555555")
        poly([(u0, zfl), (u1, zfl), (u1, 2.95), (u0, 2.95)], facecolor="#f2d0cb", edgecolor=RED, lw=0.5,
             hatch="....")
    ax.text(P(-0.8, 0)[0], P(0, 0.4)[1], "Fjordgata 32\n(vest)", fontsize=6, style="italic")
    ax.text(P(17.7, 0)[0], P(0, 0.4)[1], "Fjordgata 28\n(øst)", fontsize=6, style="italic")
    ax.text(P(0.4, 0)[0], P(0, 3.4)[1], f"eksisterende langvegg: natursteinsmur (IFC modellerer fra +2,95), fot antatt ca. {kote(zfl)} her (AN82);\n"
            "i vest betongvegg fra 1983 på innsiden, sett bare i den sørlige delen (K139) – understøping eller avstivning må forutsettes (B2)",
            fontsize=5)
    # deck
    poly([(-0.05, n["uk_dekke_planlagt"]["z"]), (17.62, n["uk_dekke_planlagt"]["z"]), (17.62, n["etasje1_planlagt"]["z"]),
          (-0.05, n["etasje1_planlagt"]["z"])], facecolor="#9e9e9e")
    # water levels
    for key, col, lab in [("middel_lavvann", BLUE, "Middel lavvann"), ("middel_hoyvann", BLUE, "Middel høyvann"),
                          ("stormflo_200aar_i_dag", "#00838f", "200-års stormflo i dag"),
                          ("stormflo_200aar", "#00838f", "200-års stormflo med klima"), ("dim_vannstand", "#00838f", "Dim. vannstand")]:
        z = n[key]["z"]
        ax.plot([P(U_LEFT, 0)[0], P(U_RIGHT, 0)[0]], [P(0, z)[1]] * 2, color=col, lw=0.4, ls=(0, (6, 3)))
        ax.text(P(13.0, 0)[0], P(0, z)[1] + 0.5, f"{lab} {kote(z)}", fontsize=5, color=col, va="bottom")
    for a, u in d["akser_u"].items():
        x = P(u, 0)[0]
        ax.plot([x, x], [P(0, Z_LOW)[1], P(0, Z_HIGH)[1]], color="#2e7d32", lw=0.3, ls="-.")
        bubble(ax, x, P(0, Z_HIGH)[1] + 4, a)
    for z, lab, col in [(lv["gulv"], "Ferdig gulv", "black"), (lv["bunn_generelt"], "Bunn grop", RED),
                        (n["uk_dekke_planlagt"]["z"], "UK dekke", "black")]:
        level_mark(ax, P(8.0, 0)[0], P(0, z)[1], f"{lab} {kote(z)}", color=col)
    dim_v(ax, P(15.8, 0)[0], P(0, lv["bunn_generelt"])[1], P(0, zt)[1], f"{fmt(zt - lv['bunn_generelt'])} m")
    ax.text(X0, P(0, Z_HIGH)[1] + 10, f"Snitt tvers ved v = {fmt(vt)} m (mellom akse 6 og 7), sett mot Nidelva – 1:50 (A3)",
            fontsize=7, weight="bold")
    title_block(ax, "K-402", "Snitt tvers med graveomfang", "1:50", date, [
        "Terrenget på tvers er ikke kjent. Det er antatt vannrett med verdien fra snitt A (E-23). Fundamenter vist ved søylene fra IFC.",
        "Heisgruben er lagt etter E-16 med antatt dybde 1,2 m under gulv (heistype ikke valgt).",
        "Eksisterende langvegger er modellert fra +2,95 i IFC. Foten under er estimert ut fra terrenget (AN82), ikke sett.",
    ])
    save(fig, out / "K-402_snitt_tvers")


def save(fig, stem: Path):
    from figure_io import save_figure
    save_figure(fig, stem, dpi=150)
    plt.close(fig)
    print(f"wrote {stem}.svg/.png")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=str(DEFAULT_DATA))
    ap.add_argument("--out", default=None, help="output folder (default: folder of --data)")
    ap.add_argument("--date", default=None, help="date in the title block (default: tegningsdato in the data file)")
    args = ap.parse_args(argv)
    data_path = Path(args.data)
    out = Path(args.out) if args.out else data_path.parent
    d = json.loads(data_path.read_text(encoding="utf-8"))
    res = compute(d)
    (out / "graveplan_resultat.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))
    dates = d["tegningsdato"]["v"]

    def date(num):
        return args.date or dates.get(num, dates["standard"])

    draw_plan(d, res, date("K-400"), out)
    draw_long(d, res, date("K-401"), out)
    draw_cross(d, res, date("K-402"), out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
