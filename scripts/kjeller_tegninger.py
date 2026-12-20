# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy", "pillow"]
# ///
"""
Construction drawings for the new basement in Fjordgata 30 (shared design basis):

  K-100 plan overview, K-101 slab and foundation plan, K-200 cross section, K-201 long section,
  K-300 wall/slab against the stone wall, K-301 column penetration, K-302 construction joint,
  K-303 foundation towards the canal, K-500 services.

Geometry and levels come from prosjektering/kjeller/tegninger/graveplan_grunnlag.json and
tegninger_grunnlag.json (each value with its source). Writes SVG and PNG (no PDF) to the same
folder. The architect's plan E-16 is used as a light, locked underlay in K-100/K-101/K-500; it is
rendered once from the original PDF in temp/ with pdftoppm.

Usage (from the project root):
    uv run scripts/kjeller_tegninger.py [--date YYYY-MM-DD (default: tegningsdato in tegninger_grunnlag.json)] [--no-underlay]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent))
import kjeller_graveplan as gp  # noqa: E402

OUT = Path("prosjektering/kjeller/tegninger")
CONC = "#bdbdbd"
NEW = "#7a7a7a"
STONE = "#f2d0cb"


def load():
    g = json.loads((OUT / "graveplan_grunnlag.json").read_text(encoding="utf-8"))
    t = json.loads((OUT / "tegninger_grunnlag.json").read_text(encoding="utf-8"))
    return g, t


def levels(g):
    lv = gp.levels(g, g["alternativer"]["B"])
    la = gp.levels(g, g["alternativer"]["A"])
    return lv, la


# ---------------------------------------------------------------------------------------
# Plan frame (1:100)
# ---------------------------------------------------------------------------------------

def underlay_png(t) -> Path | None:
    u = t["underlag"]
    png = Path(u["png"])
    if png.exists():
        return png
    pdf = Path(u["pdf"])
    if not pdf.exists():
        raise SystemExit(
            f"Missing underlay for K-100/K-101/K-500: {pdf}. "
            "Fetch the architect's PDF from Drive (see scripts/build_figures.py --list), "
            "or run with --no-underlay to draw the plans without it.")
    png.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-png", "-r", str(u["dpi"]), "-f", str(u["side"]), "-l", str(u["side"]),
                    "-gray", "-singlefile", str(pdf), str(png.with_suffix(""))], check=True)
    return png if png.exists() else None


def plan_frame(ax, g, t, title, underlay=True, X0=32.0, Y0=92.0, S=10.0):
    V_MAX = 31.7

    def P(u, v):
        return X0 + (V_MAX - v) * S, Y0 + u * S

    def rect(u0, u1, v0, v1, **kw):
        xa, ya = P(u0, v1)
        xb, yb = P(u1, v0)
        ax.add_patch(Rectangle((xa, ya), xb - xa, yb - ya, **kw))

    if underlay:
        png = underlay_png(t)
        if png:
            from PIL import Image
            im = Image.open(png).convert("L")
            u = t["underlag"]
            k = 96.0 / u["dpi"]
            W96, H96 = im.size[0] * k, im.size[1] * k
            v_left = u["akse9_x96"] / u["px96_pr_m"]
            v_right = (u["akse9_x96"] - W96) / u["px96_pr_m"]
            u_top = u["akseA_y96"] / u["px96_pr_m"]
            u_bot = (u["akseA_y96"] - H96) / u["px96_pr_m"]
            xl, yt = P(u_top, v_left)
            xr, yb = P(u_bot, v_right)
            img = ax.imshow(np.asarray(im), cmap="gray", extent=(xl, xr, yb, yt), alpha=0.22, zorder=0,
                            interpolation="bilinear")
            clip = Rectangle((X0 - 12, Y0 - 8), V_MAX * S + 24, 17.4 * S + 16, transform=ax.transData)
            img.set_clip_path(clip)
    for a, v in g["akser_v"].items():
        x, _ = P(0, v)
        ax.plot([x, x], [Y0 - 10, Y0 + 17.4 * S + 10], color="#2e7d32", lw=0.35, ls="-.", zorder=1)
        gp.bubble(ax, x, Y0 + 17.4 * S + 14, a)
    for a, u in g["akser_u"].items():
        _, y = P(u, 0)
        ax.plot([X0 - 6, X0 + V_MAX * S + 6], [y, y], color="#2e7d32", lw=0.35, ls="-.", zorder=1)
        gp.bubble(ax, X0 + V_MAX * S + 10, y, a)
    keys = list(g["akser_v"].keys())
    for k1, k2 in zip(keys[:-1], keys[1:]):
        xa, xb = P(0, g["akser_v"][k1])[0], P(0, g["akser_v"][k2])[0]
        gp.dim_h(ax, xa, xb, Y0 + 17.4 * S + 5, gp.fmt(abs(g["akser_v"][k2] - g["akser_v"][k1]) * 1000, 0))
    nx, ny = X0 + 30, Y0 + 17.4 * S + 25
    ax.annotate("", xy=(nx - 8, ny), xytext=(nx + 2, ny), arrowprops=dict(arrowstyle="-|>", lw=0.8, color="black"))
    ax.text(nx - 11, ny, "N", fontsize=8, va="center", ha="right")
    ax.text(X0 + 2, Y0 + 17.4 * S + 25, "Nidelva", fontsize=7, style="italic")
    ax.text(X0 + V_MAX * S - 2, Y0 + 17.4 * S + 25, "Fjordgata", fontsize=7, style="italic", ha="right")
    ax.text(X0 + 2, Y0 + 17.4 * S + 33, title, fontsize=8, weight="bold")
    return P, rect


def stone_and_walls(ax, g, t, P, rect, fill_new=NEW):
    m = g["murer"]
    uA, uG, vS = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"], m["sydvegg_innside_v"]["v"]
    l16, vo = m["e16_murlinje"]["v"], m["mur_ytterside_v"]["v"]
    # existing stone walls (long walls and river wall band)
    rect(-0.25, uA - 0.30, 0.13, 32.4, color="#9e9e9e", lw=0)
    rect(uG + 0.30, 17.62 + 0.25, 0.13, 32.4, color="#9e9e9e", lw=0)
    rect(uA, 11.89, l16[1], vo, facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.4)
    rect(12.09, uG, l16[1], vo, fill=False, edgecolor=gp.RED, ls="--", lw=0.6)  # removed in E–G (N-01)
    ax.text(*P((12.09 + uG) / 2, (l16[1] + vo) / 2), "mur demonteres\n(N-01)", fontsize=4.6, color=gp.RED,
            ha="center", va="center", zorder=7)
    # new walls V-01/V-02 along the perimeter (0,30 m inside the existing walls)
    t_w = 0.30
    rect(uA - t_w, uA, vS, 19.45, color=fill_new, lw=0)
    rect(uG, uG + t_w, vS, 23.92, color=fill_new, lw=0)
    rect(uA - t_w, uG + t_w, vS - t_w, vS, color=fill_new, lw=0)
    rect(uA - t_w, 11.89, 19.45, 19.45 + t_w, color=fill_new, lw=0)
    for (u0, u1), (v0, v1) in t["utvidelse_vegger"]["uv"]:
        rect(u0, u1, v0, v1, color=fill_new, lw=0)
    rect(uG, uG + t_w, 24.12, 29.40, color=fill_new, lw=0)


def columns(ax, g, P, size=3.0):
    for u, v in g["soyler_ifc"]["uv"]:
        x, y = P(u, v)
        ax.add_patch(Rectangle((x - size / 2, y - size / 2), size, size, color="black", zorder=5))


# ---------------------------------------------------------------------------------------
# K-100 and K-101
# ---------------------------------------------------------------------------------------

def k100(g, t, date, underlay):
    fig, ax = gp.new_sheet()
    P, rect = plan_frame(ax, g, t, "Plan −1, oversikt – 1:100", underlay)
    stone_and_walls(ax, g, t, P, rect)
    # partition walls: around the lift they carry the shaft (solid black); the rest are permanent ballast against
    # sliding (hatched), see beregninger/delevegger.json and notat_fundamentering.md
    shaft = json.loads(Path("prosjektering/kjeller/beregninger/delevegger.json").read_text(encoding="utf-8"))["heissjakt"]["v"]
    for (u0, u1), (v0, v1) in t["delevegger"]["uv"]:
        rect(u0, u1, v0, v1, facecolor="white", edgecolor="black", hatch="//////", lw=0.4)
        cu0, cu1 = max(u0, shaft["u"][0]), min(u1, shaft["u"][1])
        cv0, cv1 = max(v0, shaft["v"][0]), min(v1, shaft["v"][1])
        if cu1 > cu0 and cv1 > cv0:
            rect(cu0, cu1, cv0, cv1, color="black", lw=0)
    columns(ax, g, P)
    for name, u, v in t["rom"]["liste"]:
        x, y = P(u, v)
        ax.text(x, y, name, fontsize=5.5, ha="center", va="center",
                bbox=dict(facecolor="white", edgecolor="none", alpha=0.8, pad=0.4))
    m = g["murer"]
    ax.text(*P(8.6, (m["e16_murlinje"]["v"][1] + m["mur_ytterside_v"]["v"]) / 2), "Natursteinsmur\n(AN11)",
            fontsize=5, color=gp.RED, ha="center", va="center", rotation=90)
    lx, ly = 12, 74
    ax.text(lx, ly + 6, "Tegnforklaring", fontsize=6, weight="bold")
    items = [(NEW, None, "Ny vegg V-01/V-02 (250–300 mm), V-04 rundt trapperommet"),
             ("black", None, "Ny delevegg V-03, betong 250 mm, bærende for heissjakta (lest av E-16, AN53)"),
             ("white", "ballast", "Ny delevegg V-03, betong 250 mm, PERMANENT BALLAST mot glidning: skal ikke rives eller byttes til lettere vegg\n"
                                  "uten ny beregning av glidningen (føres i FDV). Alternativer og valg: notat_fundamentering.md"),
             (STONE, "....", "Natursteinsmur mot elva, mellom E-16-linja og yttersiden fra IFC (AN11)"),
             ("#9e9e9e", None, "Eksisterende langvegger (natursteinsmur, i vest med betongvegg fra 1983)"),
             ("black", "sq", "Søyle fra IFC «eksisterende». Søylene innerst mot Fjordgata mangler (S8).")]
    for i, (c, h, lab) in enumerate(items):
        y = ly - 6 * i
        if h == "sq":
            ax.add_patch(Rectangle((lx + 1.5, y), 3, 3, color=c))
        elif h == "ballast":
            ax.add_patch(Rectangle((lx, y), 6, 3, facecolor=c, edgecolor="black", hatch="//////", lw=0.4))
        else:
            ax.add_patch(Rectangle((lx, y), 6, 3, facecolor=c, edgecolor=gp.RED if h else c, hatch=h, lw=0.4))
        ax.text(lx + 8, y + 1.5, lab, fontsize=5.2, va="center")
    gp.title_block(ax, "K-100", "Plan −1, oversikt", "1:100", date, [
        "Underlag (lyst): E-16 Plan −1. etasje planlagt (SAAHA, 14.08.2026). Nye bygningsdeler i egne lag med ID som i beskrivelsen.",
        "Gulv +1,70 (NN2000). Kjeller innenfor natursteinsmuren, med utvidelse og trapperom i akse E–G (E-16, V-04).",
        "Bygger på: AN11, AN13, AN53, AN54; avklaringer A5, A9, B1. Fundamentering: se K-101 (plate som såle, AN45).",
    ])
    gp.save(fig, OUT / "K-100_plan_oversikt")


def k101(g, t, date, underlay):
    lv, la = levels(g)
    fig, ax = gp.new_sheet()
    P, rect = plan_frame(ax, g, t, "Plan bunnplate og fundamentering – 1:100", underlay)
    m = g["murer"]
    uA, uG, vS = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"], m["sydvegg_innside_v"]["v"]
    # slab P-01 (main + E–G extension) and stair room slab V-04
    rect(uA, uG, vS, 19.45, facecolor="#e3e3e3", edgecolor="black", hatch="///", lw=0.8)
    rect(12.09, uG, 19.45, 23.92, facecolor="#e3e3e3", edgecolor="black", hatch="///", lw=0.8)
    rect(12.09, uG, 24.12, 29.40, facecolor="#ececec", edgecolor="black", hatch="\\\\\\", lw=0.8)
    stone_and_walls(ax, g, t, P, rect)
    # elevator pit
    h = g["heisgrube"]
    rect(h["u"][0], h["u"][1], h["v"][0], h["v"][1], facecolor="white", edgecolor=gp.RED, lw=1.0, hatch="xx")
    ax.text(*P(sum(h["u"]) / 2, sum(h["v"]) / 2), f"Heisgrube (lav)\nOK bunn {gp.kote(lv['gulv'] - g['alternativer']['B']['heis_dybde'])}",
            fontsize=5, ha="center", va="center", bbox=dict(facecolor="white", edgecolor="none", pad=0.3))
    # ISY point footings (alternative) dashed, columns
    b = g["oppbygging"]["fundament"]["b"]
    for u, v in g["soyler_ifc"]["uv"]:
        x0, y0 = P(u - b / 2, v + b / 2)
        ax.add_patch(Rectangle((x0, y0), b * 10, b * 10, fill=False, edgecolor=gp.BLUE, lw=0.5, ls="--"))
        x, y = P(u, v)
        ax.add_patch(Circle((x, y), 2.2, fill=False, edgecolor=gp.RED, lw=0.6))
    columns(ax, g, P, size=2.4)
    # flood openings
    for u, v in t["flomaapninger"]["uv"]:
        x, y = P(u, v)
        ax.add_patch(Polygon([[x - 2, y - 2], [x + 2, y - 2], [x, y + 2.5]], closed=True, color=gp.BLUE, zorder=6))
    # alternative 3: strip footings ("vange") under the column rows, dotted green
    for uc in (2.3, 5.5, 9.1, 12.5, 15.1):
        rect(uc - 0.65, uc + 0.65, vS, 19.45, fill=False, edgecolor="#2e7d32", ls=":", lw=0.7)
    # existing banquettes towards the canal (K-303), from IFC
    for u0, u1 in ((4.08, 5.80), (8.02, 9.56), (11.60, 12.99), (14.57, 16.13)):
        rect(u0, u1, 21.6, 32.4, facecolor="none", edgecolor="#8d6e63", hatch="..", lw=0.6)
    ax.text(*P(7.0, 30.6), "Banketter 1983 (IFC) – K-303", fontsize=5, color="#5d4037", ha="center",
            bbox=dict(facecolor="white", edgecolor="none", pad=0.3))
    # pump sump (lowering in the slab)
    x, y = P(*t["pumpekum"]["uv"])
    ax.add_patch(Rectangle((x - 3, y - 3), 6, 6, facecolor="white", edgecolor=gp.BLUE, lw=1.0, zorder=6))
    ax.text(x, y, "PK", fontsize=5, ha="center", va="center", color=gp.BLUE, zorder=7)
    # conflict column / elevator pit
    xc, yc = P(5.57, 10.40)
    ax.add_patch(Circle((xc, yc), 4.5, fill=False, edgecolor="#d50000", lw=1.0, ls="--", zorder=7))
    ax.text(xc + 5, yc + 5, "konflikt søyle/heisgrube\n(løses med fundamenteringen)", fontsize=4.6, color="#d50000")
    # dimension chains from the axes
    yd = P(0, 0)[1] - 8
    for a, b_ in [(0.0, vS), (vS, h["v"][0]), (h["v"][0], h["v"][1]), (h["v"][1], 19.45)]:
        gp.dim_h(ax, P(0, a)[0], P(0, b_)[0], yd, gp.fmt((b_ - a) * 1000, 0), fs=4.8)
    ax.text(P(0, 19.45)[0] - 2, yd - 4, "fra akse 9 (mm)", fontsize=4.6, ha="right")
    xd = P(0, -0.6)[0]
    for a, b_ in [(0.0, uA), (uA, h["u"][0]), (h["u"][0], h["u"][1]), (h["u"][1], uG), (uG, 17.4)]:
        ya_, yb_ = P(a, 0)[1], P(b_, 0)[1]
        ax.plot([xd, xd], [ya_, yb_], lw=0.35, color="black")
        ax.text(xd + 1.0, (ya_ + yb_) / 2, gp.fmt((b_ - a) * 1000, 0), fontsize=4.6, rotation=90, va="center")
    # section markers
    vt = g["snitt_tvers_v"]["v"]
    x, ya = P(-1.0, vt)
    _, yb = P(18.4, vt)
    ax.plot([x, x], [ya, yb], color=gp.BLUE, lw=0.6, ls="--")
    ax.text(x, yb + 1.5, "K-200", color=gp.BLUE, fontsize=6, ha="center")
    us = g["sok_snitt_langs_u"]["u"]
    x1, y1 = P(us, -1.2)
    x2, _ = P(us, 25.0)
    ax.plot([x2, x1], [y1, y1], color=gp.BLUE, lw=0.6, ls="--")
    ax.text(x1 + 1, y1, "K-201", color=gp.BLUE, fontsize=6, va="center")
    for txt, u, v in [(f"P-01: plate 0,70 m som såle\nOK {gp.kote(lv['gulv'])}  UK {gp.kote(lv['uk_plate'])}\n"
                       f"XPS 50 + renseskikt 100, bunn {gp.kote(lv['bunn_generelt'])}", 15.0, 7.0),
                      ("V-04 trapperom: del av karet\nplate 0,70 m på utstøping (AN54, AN56)", 14.7, 26.7)]:
        ax.text(*P(u, v), txt, fontsize=5.5, ha="center", va="center",
                bbox=dict(facecolor="white", edgecolor="black", lw=0.3, pad=0.6))
    lx, ly = 12, 74
    ax.text(lx, ly + 6, "Tegnforklaring", fontsize=6, weight="bold")
    items = [("///", "#e3e3e3", "Bunnplate P-01, B45 M40 Cl 0,10 XS3, helhetlig uten fuger (347 m²)"),
             ("\\\\\\", "#ececec", "Plate i trapperommet V-04 (27,8 m²), del av karet"),
             ("xx", "white", "Heisgrube, lav grube 0,5 m (AN10)"),
             ("--", "white", "Alternativ: punktfundament 2,0 × 2,0 m under hver søyle (ISY-løsningen; må være 2,4–3,1 m, beregninger § 2)"),
             (":", "white", "Alternativ: vange under søylerekkene, ca. 1,3–2,2 m (Kristian, statusmøte 14)"),
             ("PK", "white", "Pumpekum, senkning i plata (AN57, R-01)"),
             ("o", "white", "Søyle mot plata, detalj K-301 (innerste rad mot Fjordgata av stål og mangler i IFC)"),
             ("^", "white", f"Passiv flomåpning, terskel {gp.kote(t['flomaapninger']['terskel'])} (AN58), plugges når karet er koblet til bygget")]
    for i, (hch, c, lab) in enumerate(items):
        y = ly - 6 * i
        if hch == "--":
            ax.add_patch(Rectangle((lx, y), 6, 3, fill=False, edgecolor=gp.BLUE, ls="--", lw=0.5))
        elif hch == ":":
            ax.add_patch(Rectangle((lx, y), 6, 3, fill=False, edgecolor="#2e7d32", ls=":", lw=0.7))
        elif hch == "PK":
            ax.add_patch(Rectangle((lx + 1.5, y), 3, 3, fill=False, edgecolor=gp.BLUE, lw=0.8))
        elif hch == "o":
            ax.add_patch(Circle((lx + 3, y + 1.5), 1.5, fill=False, edgecolor=gp.RED, lw=0.6))
        elif hch == "^":
            ax.add_patch(Polygon([[lx + 1, y], [lx + 5, y], [lx + 3, y + 3]], closed=True, color=gp.BLUE))
        else:
            ax.add_patch(Rectangle((lx, y), 6, 3, facecolor=c, edgecolor="black", hatch=hch, lw=0.4))
        ax.text(lx + 8, y + 1.5, lab, fontsize=5.2, va="center")
    gp.title_block(ax, "K-101", "Plan bunnplate og fundamentering", "1:100", date, [
        "Fundamentering: plata er såle (AN45, beregninger § 2). Valget er ikke tatt (B1, egen oppgave). Punktfundament og vange er vist som alternativer.",
        "Skjøt plate/vegg og vertikale skjøter: fugeblikk, svelleprofil og injeksjonsslange (K-302, T-01). Lensing i byggefasen fra pumpekummen. Oppdrift: beregninger § 1.",
        "Bygger på: AN10, AN44, AN45, AN49, AN54, AN58; beregninger § 1–2; avklaringer B1, B11, B12, B14, D11.",
    ])
    gp.save(fig, OUT / "K-101_plan_bunnplate")


# ---------------------------------------------------------------------------------------
# Sections K-200 (cross) and K-201 (long)
# ---------------------------------------------------------------------------------------

def water_lines(ax, g, P, x_from, x_to, z_lo, z_hi, label_x):
    n = g["nivaaer"]
    for key, col, lab in [("middel_lavvann", gp.BLUE, "Middel lavvann"), ("middel_hoyvann", gp.BLUE, "Middel høyvann"),
                          ("hoyeste_astronomiske_tidevann", gp.BLUE, "Høyeste astronomiske tidevann"),
                          ("stormflo_200aar", "#00838f", "200-års stormflo med klima (F-04)"),
                          ("dim_vannstand", "#00838f", "Dim. vannstand (RIB)")]:
        z = n[key]["z"]
        if not z_lo < z < z_hi:
            continue
        ax.plot([x_from, x_to], [P(0, z)[1]] * 2, color=col, lw=0.35, ls=(0, (6, 3)))
        ax.text(label_x, P(0, z)[1] - 2.2, f"{lab} {gp.kote(z)}", fontsize=4.6, color=col)


def k200(g, t, date):
    lv, la = levels(g)
    n, m = g["nivaaer"], g["murer"]
    feet = gp.wall_feet()
    zt23 = float(gp.Terrain(g["terreng_e23"]["punkter"])(g["snitt_tvers_v"]["v"]))
    zfl = round(min(zt23, feet["langvegg_cap"]) - feet["langvegg_under_terreng"], 2)  # long-wall foot here (AN82)
    fig, ax = gp.new_sheet()
    S, U_L, U_R, Z_L, Z_H = 20.0, -0.9, 18.3, -0.3, 5.3
    X0, Y0 = 18.0, 72.0

    def P(u, z):
        return X0 + (u - U_L) * S, Y0 + (z - Z_L) * S

    def poly(pts, **kw):
        ax.add_patch(Polygon([P(u, z) for u, z in pts], closed=True, **kw))

    uA, uG = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"]
    # soil
    poly([(U_L, lv["bunn_generelt"]), (U_R, lv["bunn_generelt"]), (U_R, Z_L), (U_L, Z_L)], facecolor="none",
         edgecolor="#9e9e9e", hatch="////", lw=0)
    # renseskikt, XPS, slab
    poly([(uA - 0.3, lv["bunn_generelt"]), (uG + 0.3, lv["bunn_generelt"]), (uG + 0.3, lv["uk_plate"] - 0.05),
          (uA - 0.3, lv["uk_plate"] - 0.05)], facecolor="#d7ccc8", edgecolor="black", lw=0.3)
    poly([(uA - 0.3, lv["uk_plate"] - 0.05), (uG + 0.3, lv["uk_plate"] - 0.05), (uG + 0.3, lv["uk_plate"]),
          (uA - 0.3, lv["uk_plate"])], facecolor="#fff59d", edgecolor="black", lw=0.3)
    poly([(uA - 0.3, lv["uk_plate"]), (uG + 0.3, lv["uk_plate"]), (uG + 0.3, lv["gulv"]), (uA - 0.3, lv["gulv"])],
         facecolor=CONC, edgecolor="black", lw=0.6, hatch="..")
    # elevator pit
    h = g["heisgrube"]
    pit_ok = lv["gulv"] - g["alternativer"]["B"]["heis_dybde"]
    poly([(h["u"][0], pit_ok), (h["u"][1], pit_ok), (h["u"][1], pit_ok - 0.70), (h["u"][0], pit_ok - 0.70)],
         facecolor=CONC, edgecolor="black", lw=0.6, hatch="..")
    poly([(h["u"][0] + 0.25, pit_ok), (h["u"][1] - 0.25, pit_ok), (h["u"][1] - 0.25, lv["gulv"]),
          (h["u"][0] + 0.25, lv["gulv"])], facecolor="white", edgecolor="black", lw=0.4)
    # walls: existing stone/long walls outside, new V-01 to +2,90 and V-02 above
    zt = m["mur_topp_z"]["z"]
    for side in (-1, 1):
        u_in = uA if side < 0 else uG
        u_out = u_in + side * 0.30
        poly([(u_out, lv["gulv"]), (u_in, lv["gulv"]), (u_in, n["uk_dekke_planlagt"]["z"]),
              (u_out, n["uk_dekke_planlagt"]["z"])], facecolor=NEW, edgecolor="black", lw=0.4)
        u_st = u_out + side * 0.05
        poly([(u_st, zfl), (u_st + side * 0.8, zfl),
              (u_st + side * 0.8, zt), (u_st, zt)], facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.4)
        if zfl > lv["bunn_generelt"]:  # underpinning below the long wall down to the pit bottom (G-02, AN82)
            poly([(u_st, lv["bunn_generelt"]), (u_st + side * 0.8, lv["bunn_generelt"]),
                  (u_st + side * 0.8, zfl), (u_st, zfl)], facecolor="#cfd8dc", edgecolor="black", hatch="xx", lw=0.4)
        ax.plot([P(u_out, 0)[0]] * 2, [P(0, lv["gulv"])[1], P(0, zt)[1]], color="#f9a825", lw=1.2)
    # deck and beams
    poly([(-0.9, n["uk_dekke_planlagt"]["z"]), (18.3, n["uk_dekke_planlagt"]["z"]), (18.3, n["etasje1_planlagt"]["z"]),
          (-0.9, n["etasje1_planlagt"]["z"])], facecolor="#9e9e9e")
    zb = t["bjelker"]["uk_i_dag"]
    for u in (2.7, 5.4, 8.6, 11.8, 14.7):
        poly([(u - 0.12, zb), (u + 0.12, zb), (u + 0.12, n["uk_dekke_planlagt"]["z"]),
              (u - 0.12, n["uk_dekke_planlagt"]["z"])], facecolor="#616161")
    for u, v in g["soyler_ifc"]["uv"]:
        if abs(v - g["snitt_tvers_v"]["v"]) < 0.3:
            poly([(u - 0.15, lv["gulv"]), (u + 0.15, lv["gulv"]), (u + 0.15, zb), (u - 0.15, zb)], facecolor="#424242")
    # dims
    gp.dim_v(ax, P(9.6, 0)[0], P(0, lv["gulv"])[1], P(0, n["uk_dekke_planlagt"]["z"])[1], "2,80 til etasjeskiller")
    gp.dim_v(ax, P(10.4, 0)[0], P(0, lv["gulv"])[1], P(0, zb)[1], "ca. 2,40 under bjelker (AN1)")
    for z, lab, col, uu in [(lv["gulv"], "OK plate / ferdig gulv", "black", 13.0), (lv["uk_plate"], "UK plate", "black", 13.0),
                            (lv["bunn_generelt"], "Bunn grop", gp.RED, 15.2), (zt, "Murtopp (AN12)", gp.RED, 13.0),
                            (zb, "UK bjelker i dag", "black", 13.0), (n["uk_dekke_planlagt"]["z"], "UK etasjeskiller", "black", 13.0),
                            (pit_ok - 0.85, "Bunn heisgrube", gp.RED, 6.0)]:
        gp.level_mark(ax, P(uu, 0)[0], P(0, z)[1], f"{gp.kote(z)} {lab}", color=col)
    poly([(h["u"][0], pit_ok - 0.85), (h["u"][1], pit_ok - 0.85), (h["u"][1], pit_ok - 0.70), (h["u"][0], pit_ok - 0.70)],
         facecolor="#d7ccc8", edgecolor="black", lw=0.3)
    ax.text(P(0.5, 0)[0], P(0, 1.85)[1], "i vest: betongvegg fra 1983 på innsiden av muren, ses bare i den sørlige delen (K11, K139)", fontsize=4.6)
    water_lines(ax, g, P, P(U_L, 0)[0], P(U_R, 0)[0], Z_L, Z_H, P(U_L, 0)[0] + 1)
    for a, u in g["akser_u"].items():
        x = P(u, 0)[0]
        ax.plot([x, x], [P(0, Z_L)[1], P(0, Z_H)[1]], color="#2e7d32", lw=0.3, ls="-.")
        gp.bubble(ax, x, P(0, Z_H)[1] + 4, a)
    ax.text(X0, P(0, Z_H)[1] + 10, "Snitt tvers ved v = 10,40 m (mellom akse 6 og 7), sett mot Nidelva – 1:50",
            fontsize=7, weight="bold")
    ax.text(P(-0.8, 0)[0], P(0, 0.2)[1], "Fjordgata 32 (vest)", fontsize=6, style="italic")
    ax.text(P(16.3, 0)[0], P(0, 0.2)[1], "Fjordgata 28 (øst)", fontsize=6, style="italic")
    ax.text(P(0.5, 0)[0], P(0, 3.35)[1], "V-02 (250)", fontsize=5)
    ax.text(P(0.5, 0)[0], P(0, 2.3)[1], "V-01 (300) mot mur,\ntapt forskaling + XPS (gul)", fontsize=5)
    gp.title_block(ax, "K-200", "Snitt tvers, ferdig konstruksjon", "1:50", date, [
        "Plate 0,70 m som såle på XPS 50 og renseskikt 100 (AN44, AN45). Heisgrube med lav grube (AN10). Søyle i akse C (IFC).",
        f"Langveggene er natursteinsmur. Foten er estimert ut fra terrenget, ca. {gp.kote(zfl)} her (AN82), ikke sett. Under foten understøpes den ned til bunn grop (G-02). Ny vegg støpes mot tapt forskaling, så muren ikke belastes (beregninger § 4).",
        "Fri høyde: 2,80 m til etasjeskiller (E-25), ca. 2,40 m under bjelkene (S28). Vannstander i NN2000 (K129).",
    ])
    gp.save(fig, OUT / "K-200_snitt_tvers")


def k201(g, t, date):
    lv, la = levels(g)
    n, m = g["nivaaer"], g["murer"]
    t23 = gp.Terrain(g["terreng_e23"]["punkter"])
    fig, ax = gp.new_sheet()
    S, V_L, V_R, Z_L, Z_H = 10.0, 30.0, -2.0, -1.2, 5.3
    X0, Y0 = 50.0, 140.0

    def P(v, z):
        return X0 + (V_L - v) * S, Y0 + (z - Z_L) * S

    def poly(pts, **kw):
        ax.add_patch(Polygon([P(v, z) for v, z in pts], closed=True, **kw))

    vS, vW = m["sydvegg_innside_v"]["v"], m["ny_kjellervegg_mot_mur"]["v"][1]
    l16, vo = m["e16_murlinje"]["v"], m["mur_ytterside_v"]["v"]
    zt = m["mur_topp_z"]["z"]
    feet = gp.wall_feet()
    vs = np.linspace(V_R, V_L, 500)
    # soil below the new bottom inside, and terrain outside the wall
    poly([(vS, lv["bunn_generelt"]), (vW, lv["bunn_generelt"]), (vW, Z_L), (vS, Z_L)], facecolor="none",
         edgecolor="#9e9e9e", hatch="////", lw=0)
    out = [(v, float(t23(v))) for v in vs if v >= vo] + [(V_L, Z_L), (vo, Z_L)]
    poly(out, facecolor="none", edgecolor="#9e9e9e", hatch="////", lw=0)
    poly([(V_R, 4.6), (0.13, 4.6), (0.13, Z_L), (V_R, Z_L)], facecolor="none", edgecolor="#9e9e9e", hatch="////", lw=0)
    # slab, XPS, renseskikt
    poly([(vS, lv["bunn_generelt"]), (vW, lv["bunn_generelt"]), (vW, lv["uk_plate"]), (vS, lv["uk_plate"])],
         facecolor="#d7ccc8", edgecolor="black", lw=0.3)
    poly([(vS, lv["uk_plate"]), (vW, lv["uk_plate"]), (vW, lv["gulv"]), (vS, lv["gulv"])], facecolor=CONC,
         edgecolor="black", lw=0.6)
    # walls: river side V-01 (to +2,90) + V-02 above; south wall V-01 full height
    poly([(vW - 0.30, lv["gulv"]), (vW, lv["gulv"]), (vW, n["uk_dekke_planlagt"]["z"]),
          (vW - 0.30, n["uk_dekke_planlagt"]["z"])], facecolor=NEW, edgecolor="black", lw=0.4)
    poly([(vS, lv["gulv"]), (vS + 0.30, lv["gulv"]), (vS + 0.30, n["uk_dekke_planlagt"]["z"]),
          (vS, n["uk_dekke_planlagt"]["z"])], facecolor=NEW, edgecolor="black", lw=0.4)
    # existing south wall: slate dry-stone wall, concrete only at the top (K139), foot estimated (AN83)
    zs, z1 = feet["sydvegg"], n["etasje1_eksisterende"]["z"]
    poly([(0.13, zs), (vS, zs), (vS, z1 - 0.4), (0.13, z1 - 0.4)], facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.4)
    poly([(0.13, z1 - 0.4), (vS, z1 - 0.4), (vS, z1), (0.13, z1)], facecolor="#555555")
    # stone wall band, foot estimated (AN81)
    zf = feet["tverrmur"]
    poly([(vW, zt), (vo, zt), (vo, zf), (vW, zf)], facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.4)
    ax.plot([P(vW, 0)[0]] * 2, [P(0, lv["gulv"])[1], P(0, zt)[1]], color="#f9a825", lw=1.2)
    # deck, beams, crawl-space deck
    poly([(-0.2, n["uk_dekke_planlagt"]["z"]), (vo, n["uk_dekke_planlagt"]["z"]), (vo, n["etasje1_planlagt"]["z"]),
          (-0.2, n["etasje1_planlagt"]["z"])], facecolor="#9e9e9e")
    poly([(vo, 2.9), (V_L, 2.9), (V_L, 3.0), (vo, 3.0)], facecolor="#9e9e9e")
    zb = t["bjelker"]["uk_i_dag"]
    for v in np.arange(1.5, vW, 3.0):
        poly([(v - 0.12, zb), (v + 0.12, zb), (v + 0.12, n["uk_dekke_planlagt"]["z"]),
              (v - 0.12, n["uk_dekke_planlagt"]["z"])], facecolor="#616161")
    # flood opening
    x = P(vW - 0.15, 0)[0]
    ax.add_patch(Polygon([[x - 1.5, P(0, 2.30)[1]], [x + 1.5, P(0, 2.30)[1]], [x, P(0, 2.30)[1] + 2.5]],
                         closed=True, color=gp.BLUE))
    for z, lab, col in [(lv["gulv"], "Ferdig gulv", "black"), (lv["uk_plate"], "UK plate", "black"),
                        (lv["bunn_generelt"], "Bunn grop", gp.RED), (zb, "UK bjelker i dag", "black"),
                        (n["uk_dekke_planlagt"]["z"], "UK etasjeskiller", "black")]:
        gp.level_mark(ax, P(V_R, 0)[0] - 4, P(0, z)[1], f"{lab} {gp.kote(z)}", color=col, side="left")
    water_lines(ax, g, P, P(V_L, 0)[0], P(V_R, 0)[0], Z_L, Z_H, P(V_L, 0)[0] + 1)
    for a, v in g["akser_v"].items():
        if V_R <= v <= V_L:
            xx = P(v, 0)[0]
            ax.plot([xx, xx], [P(0, Z_L)[1], P(0, Z_H)[1]], color="#2e7d32", lw=0.3, ls="-.")
            gp.bubble(ax, xx, P(0, Z_H)[1] + 4, a, r=2.6)
    ax.text(*P((vW + vo) / 2, 1.5), "Natursteinsmur\n(AN11, AN81)", fontsize=5, ha="center", color=gp.RED)
    ax.text(*P(10.0, lv["gulv"] + 0.15), "P-01 plate 0,70 m som såle (AN45)", fontsize=5.5, ha="center")
    ax.text(*P(1.5, 2.2), "V-01 mot\nFjordgata,\nfull høyde", fontsize=5, ha="center")
    ax.text(*P(24.0, 1.8), "Krypkjeller (utenfor karet)", fontsize=5.5, ha="center")
    ax.text(X0, P(0, Z_H)[1] + 10, "Snitt langs, u = 6,76 m (mellom akse C og D) – 1:100", fontsize=7, weight="bold")
    gp.title_block(ax, "K-201", "Snitt langs, ferdig konstruksjon", "1:100", date, [
        "Plate 0,70 m som såle, flat bunn +0,85 (AN45). Veggen mot elva: V-01 mot muren til +2,90 og V-02 over. Mot Fjordgata: V-01 i full høyde mot jord.",
        f"Flomåpning i byggefasen med terskel +2,30 (AN58). Graveomfanget er vist på K-401. Foten er estimert, ikke sett: natursteinsmuren ca. {gp.kote(zf)} (AN81), sydveggen ca. {gp.kote(zs)} (AN83, tørrmur av skifer med betong øverst, K139).",
        "Bygger på: AN1, AN11, AN12 (murtopp), AN45, AN58, AN81, AN83; beregninger § 1, § 4; S28.",
    ])
    gp.save(fig, OUT / "K-201_snitt_langs")


# ---------------------------------------------------------------------------------------
# Details K-300–K-303 (schematic, mm)
# ---------------------------------------------------------------------------------------

def detail_sheet(number, title, scale, date, notes):
    fig, ax = gp.new_sheet()
    gp.title_block(ax, number, title, scale, date, notes)
    return fig, ax


def label(ax, x, y, tx, ty, text, fs=5.5):
    ax.annotate(text, xy=(x, y), xytext=(tx, ty), fontsize=fs, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.4, color="black"))


def k300(g, t, date):
    """Wall and slab against the stone wall, 1:25 (1 m = 40 mm)."""
    lv, _ = levels(g)
    n = g["nivaaer"]
    fig, ax = detail_sheet("K-300", "Detalj: vegg og plate mot natursteinsmuren", "1:25", date, [
        "Gjelder veggen mot natursteinsmuren mot elva, akse A–E ved v ≈ 19,45 (K-101). Muren belastes ikke: tapt bakforskaling med XPS-glidesjikt fra renseskiktet og opp (ISY 05.27/05.28), stagt til innerforskalingen (beregninger § 4).",
        "Veggen støpes i én høyde fra OK plate til UK etasjeskiller. Eneste horisontale skjøt er plate/vegg (K-302). Spalten mot dekket fylles via støpehull eller injeksjonsstusser. Graving langs muren i seksjoner (G-02).",
        "Bygger på: AN11, AN12 (murtopp), AN35, AN44, AN45, AN48, AN49, AN50, AN58, AN81; V-01, V-02, P-01, G-02; avklaringer B2, B12.",
    ])
    S = 40.0
    X0, Y0 = 210.0, 52.0
    z0 = 0.2

    def P(x, z):
        return X0 + x * S, Y0 + (z - z0) * S

    def box(x0, x1, z0_, z1, **kw):
        a, b = P(x0, z0_)
        c, d = P(x1, z1)
        ax.add_patch(Rectangle((a, b), c - a, d - b, **kw))

    zt = g["murer"]["mur_topp_z"]["z"]
    wb = 2.1  # AN11
    top = n["uk_dekke_planlagt"]["z"]
    zfoot = gp.wall_feet()["tverrmur"]  # estimated foot (AN81)
    box(-wb, 0.0, zfoot, zt, facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.5)     # stone wall
    box(-wb - 1.0, -wb, 0.3, 0.7, facecolor="none", edgecolor="#9e9e9e", hatch="////", lw=0)
    box(0.0, 0.05, lv["bunn_generelt"], zt, facecolor="#fff59d", edgecolor="black", lw=0.3)  # XPS
    box(0.05, 0.07, lv["bunn_generelt"], zt, facecolor="#8d6e63", lw=0)                       # lost formwork
    box(0.07, 0.37, lv["gulv"], top, facecolor=CONC, edgecolor="black", lw=0.6, hatch="..")   # wall, one pour
    box(0.07, 2.6, lv["uk_plate"], lv["gulv"], facecolor=CONC, edgecolor="black", lw=0.6, hatch="..")
    box(0.07, 2.6, lv["uk_plate"] - 0.05, lv["uk_plate"], facecolor="#fff59d", edgecolor="black", lw=0.3)
    box(0.0, 2.6, lv["bunn_generelt"], lv["uk_plate"] - 0.05, facecolor="#d7ccc8", edgecolor="black", lw=0.3)
    xm = P(0.075, 0)[0]
    ax.plot([xm, xm, P(2.6, 0)[0]], [P(0, lv["uk_plate"] + 0.5)[1], P(0, lv["uk_plate"])[1], P(0, lv["uk_plate"])[1]],
            color="#1565c0", lw=0.9)                                                            # membrane with upturn
    box(-0.5, 1.0, top, top + 0.40, facecolor="#9e9e9e", lw=0)                                 # deck
    box(0.45, 0.65, top - 0.40, top, facecolor="#616161", lw=0)                                # beam
    ax.plot([P(0.22, 0)[0]] * 2, [P(0, top + 0.40)[1], P(0, top - 0.05)[1]], color="#2e7d32", lw=1.2)  # casting hole
    xj = P(0.22, 0)[0]
    ax.plot([xj, xj], [P(0, lv["gulv"] - 0.08)[1], P(0, lv["gulv"] + 0.08)[1]], color="#ef6c00", lw=1.5)
    ax.add_patch(Circle(P(0.30, lv["gulv"] + 0.02), 0.8, color="#2e7d32"))
    ax.add_patch(Circle(P(0.14, lv["gulv"] + 0.02), 0.7, color="#6a1b9a"))
    zf = t["flomaapninger"]["terskel"]
    box(-0.15, 0.37, zf, zf + 0.15, facecolor="white", edgecolor=gp.BLUE, lw=0.8)              # sleeve through wall
    ax.plot([P(-0.15, 0)[0]] * 2, [P(0, zf)[1], P(0, zf + 0.15)[1]], color=gp.BLUE, lw=2, ls=":")  # grate
    for z, lab, col in [(top, "UK etasjeskiller", "black"), (lv["gulv"], "OK plate / ferdig gulv", "black"),
                        (lv["uk_plate"], "UK plate", "black"), (lv["bunn_generelt"], "Bunn grop", gp.RED),
                        (zt, "Murtopp (AN12)", gp.RED), (zf, "Terskel flomåpning", gp.BLUE),
                        (n["dim_vannstand"]["z"], "Dim. vannstand", "#00838f"), (zfoot, "Murfot, antatt (AN81)", gp.RED)]:
        gp.level_mark(ax, P(2.9, 0)[0], P(0, z)[1], f"{gp.kote(z)} {lab}", color=col)
    lx = X0 - 185
    for (x, z, ty, txt) in [(-1.0, 1.2, 1.0, f"Natursteinsmur (tørrmur), bredde ca. 2,1 m (AN11), fot antatt ca. {gp.kote(zfoot)} (AN81)"),
                            (0.02, 1.2, 1.55, "XPS 50 glidesjikt fra renseskiktet (ISY 05.27/05.28)"),
                            (0.06, 2.0, 2.0, "Tapt bakforskaling, stagt til innerforskaling"),
                            (0.25, 3.6, 3.6, "V-01/V-02 300 mm, én høyde til dekket, B45 M40 Cl 0,10 XS3, c ca. 60"),
                            (0.22, 4.45, 4.3, "Støpehull/injeksjonsstuss, spalte fylles med ekspanderende mørtel"),
                            (1.5, 1.4, 1.3, "P-01 plate 700 mm (AN45)"),
                            (0.075, 1.3, 0.75, "Radon-/fuktsperre med oppbrett 0,5 m"),
                            (1.5, 0.9, 0.45, "Renseskikt betong 100 mm (AN44) og XPS 500/700 (AN49)"),
                            (0.22, 1.70, 1.75, "Fugeblikk, svelleprofil, injeksjonsslange (K-302)"),
                            (0.1, zf + 0.07, 2.7, "Flomåpning: hylse gjennom vegg og XPS, rist mot muren (AN58); plugges tett")]:
        label(ax, *P(x, z), lx, P(0, ty)[1], txt, fs=5)
    ax.text(lx, Y0 + 222, "Snitt gjennom veggen mot natursteinsmuren (elvesiden) – 1:25", fontsize=7, weight="bold")
    gp.save(fig, OUT / "K-300_detalj_vegg_mot_mur")


def k301(g, t, date):
    lv, _ = levels(g)
    fig, ax = detail_sheet("K-301", "Detalj: søyler mot bunnplata", "1:10", date, [
        "Gjelder alle søyler i kjelleren (K-101). Plata er såle (AN45): søylelasten skal inn i plata, og bygget gir motvekt mot oppdrift gjennom søylene (beregninger § 1–2).",
        "A: søyle som kappes eller er ny, på fotplate med ankerbolter i plata (ingen gjennomføring). B: eksisterende betongsøyle som går dypere, støpes inn med dybler, svellering (ISY 05.8) og injeksjonsslange. Tresøyler skiftes.",
        "Innerste rad mot Fjordgata er av stål (statusmøte 13): type A. Bygger på: AN37, AN45, AN46; P-01, F-01, T-01; avklaringer B1, B12.",
    ])
    S = 90.0

    def make(X0, Y0):
        def P(x, z):
            return X0 + x * S, Y0 + (z - 0.75) * S

        def box(x0, x1, z0, z1, **kw):
            a, b = P(x0, z0)
            c, d = P(x1, z1)
            ax.add_patch(Rectangle((a, b), c - a, d - b, **kw))
        box(-0.8, 0.8, lv["uk_plate"], lv["gulv"], facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
        box(-0.8, 0.8, lv["uk_plate"] - 0.05, lv["uk_plate"], facecolor="#fff59d", edgecolor="black", lw=0.3)
        box(-0.8, 0.8, lv["bunn_generelt"], lv["uk_plate"] - 0.05, facecolor="#d7ccc8", edgecolor="black", lw=0.3)
        gp.level_mark(ax, P(0.9, 0)[0], P(0, lv["gulv"])[1], f"{gp.kote(lv['gulv'])} OK plate")
        gp.level_mark(ax, P(0.9, 0)[0], P(0, lv["uk_plate"])[1], f"{gp.kote(lv['uk_plate'])} UK plate")
        return P, box

    P, box = make(110.0, 70.0)
    box(-0.15, 0.15, lv["gulv"] + 0.02, lv["gulv"] + 0.9, facecolor="#424242", lw=0)
    box(-0.25, 0.25, lv["gulv"], lv["gulv"] + 0.02, facecolor="black", lw=0)
    for x in (-0.18, 0.18):
        box(x - 0.01, x + 0.01, lv["gulv"] - 0.35, lv["gulv"], facecolor="#c62828", lw=0)
    ax.text(*P(-0.8, lv["gulv"] + 1.05), "A: søyle på fotplate", fontsize=7, weight="bold")
    label(ax, *P(0.18, lv["gulv"] - 0.2), P(-0.8, 0)[0] - 5, P(0, 1.2)[1], "Ankerbolter innstøpt i plata", fs=5)
    label(ax, *P(0.0, lv["gulv"] + 0.01), P(-0.8, 0)[0] - 5, P(0, 1.85)[1], "Fotplate, underlagsmørtel", fs=5)

    P, box = make(290.0, 70.0)
    box(-0.15, 0.15, lv["bunn_generelt"] - 0.5, lv["gulv"] + 0.9, facecolor="#424242", lw=0)
    for side in (-1, 1):
        ax.add_patch(Circle(P(side * 0.19, (lv["gulv"] + lv["uk_plate"]) / 2), 1.4, color="#ef6c00"))
        ax.add_patch(Circle(P(side * 0.19, lv["uk_plate"] + 0.15), 1.1, color="#2e7d32"))
        for z in (1.2, 1.45):
            box(min(side * 0.15, side * 0.45), max(side * 0.15, side * 0.45), z - 0.005, z + 0.005, facecolor="#c62828", lw=0)
    ax.text(*P(-0.8, lv["gulv"] + 1.05), "B: eksisterende betongsøyle støpes inn", fontsize=7, weight="bold")
    label(ax, *P(0.19, (lv["gulv"] + lv["uk_plate"]) / 2), P(-0.8, 0)[0] - 5, P(0, 1.5)[1], "Svellering (ISY 05.8)", fs=5)
    label(ax, *P(0.19, lv["uk_plate"] + 0.15), P(-0.8, 0)[0] - 5, P(0, 1.05)[1], "Injeksjonsslange (AN37)", fs=5)
    label(ax, *P(0.35, 1.45), P(-0.8, 0)[0] - 5, P(0, 1.9)[1], "Innborede dybler, lastoverføring til plata", fs=5)
    gp.save(fig, OUT / "K-301_detalj_soyler_mot_plate")


def k304(g, t, date):
    """Top of wall against the floor structure along the long walls (after K03/K04), 1:25."""
    lv, _ = levels(g)
    n = g["nivaaer"]
    fig, ax = detail_sheet("K-304", "Detalj: topp vegg mot bjelkelaget, langvegg", "1:25", date, [
        "Gjelder langveggene mot Fjordgata 28 og 32 (K-101). Etter prosjekteringslederens snitt 28.08.2026 (K03, K04): ny betongvegg helt opp til etasjeskillet, gamle bjelker kappes der veggen kommer,",
        "vektergang for tekniske føringer mellom ny vegg og eksisterende yttervegg, klimaskille «litt inn og ut».",
        "Jernstagene i etasjeskillet tar strekket på langveggene (RIB, befaring 01.10.2026, post 08.02). De skal beholdes eller erstattes før bjelker kappes. Mål på vektergang og yttervegg er antatt (AN60).",
        "Bygger på: AN12 (murtopp), AN13, AN60, AN82; V-01, V-02, E-01; K03, K04.",
    ])
    S = 40.0
    X0, Y0 = 200.0, 55.0

    def P(x, z):
        return X0 + x * S, Y0 + (z - 1.2) * S

    def box(x0, x1, z0, z1, **kw):
        a, b = P(x0, z0)
        c, d = P(x1, z1)
        ax.add_patch(Rectangle((a, b), c - a, d - b, **kw))

    zt = g["murer"]["mur_topp_z"]["z"]
    top = n["uk_dekke_planlagt"]["z"]
    box(-1.6, 0.0, 1.2, zt, facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.5)
    box(-1.6, -1.35, zt, top + 0.4, facecolor="#a1887f", edgecolor="black", lw=0.5)          # log wall on the stone wall
    box(0.0, 0.05, lv["gulv"], top, facecolor="#fff59d", edgecolor="black", lw=0.3)
    box(0.07, 0.37, lv["gulv"], top, facecolor=CONC, edgecolor="black", lw=0.6, hatch="..")
    box(0.07, 2.2, 1.2, lv["gulv"], facecolor=CONC, edgecolor="black", lw=0.6, hatch="..")
    box(-1.6, 2.2, top, top + 0.40, facecolor="#9e9e9e", lw=0)
    box(-1.35, 0.0, top - 0.25, top, facecolor="white", edgecolor="#616161", ls="--", lw=0.6)  # cut joist end
    ax.plot([P(-1.6, 0)[0], P(2.2, 0)[0]], [P(0, top + 0.2)[1]] * 2, color="#c62828", lw=1.0)  # tie rod
    ax.plot([P(-1.35, 0)[0], P(-1.35, 0)[0], P(0.0, 0)[0]], [P(0, top + 0.4)[1], P(0, top - 0.1)[1], P(0, top - 0.1)[1]],
            color="#00838f", lw=1.0, ls="-.")                                                    # climate barrier
    lx = X0 - 175
    for (x, z, ty, txt) in [(-0.8, 2.3, 2.3, "Natursteinsmur (langvegg), fot følger terrenget, ca. 0,6 m under (AN82)"),
                            (-1.47, 3.6, 3.6, "Eksisterende yttervegg (laft) på muren"),
                            (-0.7, 3.4, 3.2, "Vektergang for føringer (K03), bredde antatt (AN60)"),
                            (-0.7, top - 0.12, 4.2, "Bjelke kappes ved ny vegg (K03)"),
                            (0.5, top + 0.2, 4.75, "Jernstag i etasjeskillet beholdes/erstattes (RIB 01.10)"),
                            (-0.7, top - 0.1, 3.95, "Klimaskille «litt inn og ut» (K04)"),
                            (0.22, 2.6, 2.75, "Ny vegg V-01/V-02 300 mm, én høyde, XPS mot muren")]:
        label(ax, *P(x, z), lx, P(0, ty)[1], txt, fs=5)
    for z, lab in [(top, "UK etasjeskiller"), (zt, "Murtopp (AN12)"), (lv["gulv"], "Ferdig gulv")]:
        gp.level_mark(ax, P(2.5, 0)[0], P(0, z)[1], f"{gp.kote(z)} {lab}")
    ax.text(lx, Y0 + 200, "Snitt gjennom langvegg ved etasjeskillet – 1:25 (prinsipp)", fontsize=7, weight="bold")
    gp.save(fig, OUT / "K-304_detalj_topp_vegg_langvegg")


def k305(g, t, date):
    """South wall towards Fjordgata: underpinning in sections, 1:25."""
    lv, _ = levels(g)
    mf = json.loads(Path("prosjektering/kjeller/beregninger/murfot.json").read_text(encoding="utf-8"))
    us = json.loads(Path("prosjektering/kjeller/beregninger/understoping_resultat.json").read_text(encoding="utf-8"))
    foot = mf["sydvegg"]["fot"][1]
    teeth = mf["bunn_tenner"]
    berm = us["sydvegg"]["berm_anbefalt"][f"bunn {teeth:+.2f}"]  # underpinning to the key bottom (B15)
    bz, bc = berm["topp_z"], berm["toppbredde_m"]
    fig, ax = detail_sheet("K-305", "Detalj: sydveggen mot Fjordgata", "1:25", date, [
        f"Gjelder veggen mot Fjordgata, akse A–G (K-101). Foten antas på ca. {gp.kote(foot)} (AN83), terreng ute +4,6 med trafikklast og ledninger. Det graves til +0,85. Mot gropa står en tørrmur av skifer, betong bare øverst (K139).",
        f"1) Understøping like bred som muren, minst 0,6 m, ned til {gp.kote(teeth)}: varig, første nøkkel mot glidning (B15), uarmert B45 M40 XS3. Seksjoner 1,0 m (maks 1,2), én av fire om gangen. Tørrpakking etter minst ett døgn.",
        f"2) Gropa graves med berm foran veggen: topp ca. {gp.kote(bz)}, toppbredde ca. {str(round(bc, 1)).replace('.', ',')} m, skråning 1:1,5. 3) Bermen fjernes i korte lengder, tennene støpes i grøftene i lavvannet og stripen etterpå. 4) V-01.",
        "Bermen tas bort i lengder på 2,1 m, én av fem, med stivere (+1,35) fra plata. Toppen holdes i alle faser (inntil ca. 62 kN/m). Jordveggen forbaues. Bygger på: AN61, AN83, AN87, AN89, AN100; G-02, V-01, P-01; F4, D13.",
    ])
    S = 40.0
    X0, Y0 = 200.0, 62.0

    def P(x, z):
        return X0 + x * S, Y0 + (z - 0.5) * S

    def box(x0, x1, z0, z1, **kw):
        a, b = P(x0, z0)
        c, d = P(x1, z1)
        ax.add_patch(Rectangle((a, b), c - a, d - b, **kw))

    top_conc = 4.3  # concrete only at the top towards the floor structure (K139: 0,2–0,5 m visible)
    pit = lv["bunn_generelt"]
    box(-2.5, 0.0, teeth - 0.05, 4.6, facecolor="none", edgecolor="#9e9e9e", hatch="////", lw=0)  # soil under street
    box(-0.32, 0.0, foot, top_conc, facecolor="#8d8d8d", edgecolor="black", hatch="oo", lw=0.3)   # existing slate dry-stone wall
    box(-0.32, 0.0, top_conc, 4.7, facecolor=CONC, edgecolor="black", hatch="..", lw=0.3)        # concrete at the top
    box(-0.62, 0.0, teeth, foot, facecolor="#cfd8dc", edgecolor="black", hatch="xx", lw=0.6)     # underpinning down to the key bottom (B15)
    box(0.0, 0.05, lv["gulv"], 4.5, facecolor="#fff59d", edgecolor="black", lw=0.3)
    box(0.05, 0.35, lv["gulv"], 4.5, facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
    box(0.0, 2.2, lv["uk_plate"], lv["gulv"], facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
    box(0.0, 2.2, pit, lv["uk_plate"], facecolor="#d7ccc8", edgecolor="black", lw=0.3)
    ax.plot([P(-2.5, 0)[0], P(-0.32, 0)[0]], [P(0, 4.6)[1]] * 2, color="black", lw=1.0)
    # Construction stage: berm in front of the wall until the plate strip is cast (dash-dot outline).
    toe = bc + 1.5 * (bz - pit)
    ax.plot([P(0, 0)[0], P(bc, 0)[0], P(toe, 0)[0]], [P(0, bz)[1], P(0, bz)[1], P(0, pit)[1]],
            color="#6d4c41", lw=0.9, ls="-.")
    # Strut at plate level from the plate cast first, while the berm is taken away (T197.80), cast into the strip.
    ax.plot([P(0.0, 0)[0], P(2.2, 0)[0]], [P(0, 1.35)[1]] * 2, color="#1565c0", lw=1.4, ls="--")
    ax.text(*P(0.6, 1.42), "Stiver CHS 139,7 × 8 c/c 1,0 m mens bermen tas bort (støpes inn)", fontsize=4.8, color="#1565c0",
            bbox=dict(fc="white", ec="none", pad=0.6))
    # Top held by the floor structure (or a raking shore from the plate).
    ax.annotate("", xy=P(0.0, 4.1), xytext=P(0.9, 4.1), arrowprops=dict(arrowstyle="-|>", lw=0.8, color=gp.RED))
    ax.plot([P(2.0, 0)[0], P(0.37, 0)[0]], [P(0, lv["gulv"])[1], P(0, 3.4)[1]], color=gp.RED, lw=0.8, ls=":")
    lx = X0 - 175
    for (x, z, ty, txt) in [(-1.5, 3.5, 3.6, "Fjordgata, terreng +4,6, trafikklast, ledninger (K40, K44)"),
                            (-0.16, 4.5, 4.1, "Betong øverst mot etasjeskillet (K139)"),
                            (-0.16, 3.4, 3.1, f"Eksisterende sydvegg, tørrmur av skifer, fot antatt ca. {gp.kote(foot)} (AN83)"),
                            (-0.3, 1.8, 2.0, "Understøping, seksjoner 1,0 m, én av fire, bredde = muren, minst 0,6 m"),
                            (-0.3, 0.6, 0.6, f"Understøpingen ført til {gp.kote(teeth)}: første nøkkel mot glidning (B15)"),
                            (-0.62, 1.0, 0.95, "Jordveggen forbaues i hver seksjon (planker/stålplater, blir stående)"),
                            (0.2, 3.0, 2.6, "V-01 300 mm ensidig mot understøping og XPS"),
                            (1.2, 1.35, 1.3, "P-01 plate 700 mm")]:
        label(ax, *P(x, z), lx, P(0, ty)[1], txt, fs=5)
    ax.text(*P(0.4, bz + 0.08), f"Berm i byggefasen, topp ca. {gp.kote(bz)}, fjernes i korte lengder før platestripen støpes",
            fontsize=4.8, color="#6d4c41")
    ax.text(*P(0.45, 4.18), "Toppen holdes: etasjeskillet eller skråstiver fra plata (AN87)", fontsize=4.8, color=gp.RED)
    for z, lab, col in [(4.6, "Terreng Fjordgata", "black"), (foot, "Fot eksisterende vegg (AN83)", gp.RED),
                        (lv["gulv"], "Ferdig gulv", "black"), (pit, "Bunn grop", gp.RED), (teeth, "Bunn understøping og tenner (B15)", "black")]:
        gp.level_mark(ax, P(4.0, 0)[0], P(0, z)[1], f"{gp.kote(z)} {lab}", color=col)
    ax.text(lx, Y0 + 200, "Snitt gjennom sydveggen mot Fjordgata – 1:25 (prinsipp)", fontsize=7, weight="bold")
    gp.save(fig, OUT / "K-305_detalj_sydvegg")


def k302(g, t, date):
    lv, _ = levels(g)
    fig, ax = detail_sheet("K-302", "Detalj: støpeskjøt plate/vegg", "1:10", date, [
        "Alle støpeskjøter i karet: fugeblikk (Master VB2 160 eller tilsvarende, ISY 05.7) midt i veggen, svelleprofil (SikaSwell P Type H, ISY 05.6) og injeksjonsslange.",
        "Gjelder skjøten plate/vegg langs hele omkretsen (81 m, K-101), vertikale skjøter (ca. 28 m), skjøter i heisgruben (10 m) og skjøter i plata der bermene graves bort (ca. 122 m, G-02), til sammen ca. 241 m (mengder T-01). Veggene støpes i én høyde, uten skjøt ved +2,90.",
        "Bygger på: AN37, AN41; T-01; beregninger § 6; avklaring B12.",
    ])
    S = 100.0
    X0, Y0 = 170.0, 70.0

    def P(x, z):
        return X0 + x * S, Y0 + (z - 0.9) * S

    def box(x0, x1, z0, z1, **kw):
        a, b = P(x0, z0)
        c, d = P(x1, z1)
        ax.add_patch(Rectangle((a, b), c - a, d - b, **kw))

    box(-0.3, 1.0, lv["uk_plate"], lv["gulv"], facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
    box(0.0, 0.30, lv["gulv"], 2.30, facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
    box(-0.05, 0.0, lv["gulv"], 2.30, facecolor="#fff59d", edgecolor="black", lw=0.3)
    box(0.14, 0.16, lv["gulv"] - 0.08, lv["gulv"] + 0.08, facecolor="#ef6c00", lw=0)
    ax.add_patch(Circle(P(0.24, lv["gulv"] + 0.02), 1.4, color="#2e7d32"))
    ax.add_patch(Circle(P(0.07, lv["gulv"] + 0.02), 1.0, color="#6a1b9a"))
    label(ax, *P(0.15, lv["gulv"] + 0.05), X0 + 80, P(0, 2.0)[1], "Fugeblikk 160 mm midt i veggen (ISY 05.7)")
    label(ax, *P(0.24, lv["gulv"] + 0.02), X0 + 80, P(0, 1.85)[1], "Svelleprofil (ISY 05.6)")
    label(ax, *P(0.07, lv["gulv"] + 0.02), X0 + 80, P(0, 1.55)[1], "Injeksjonsslange (AN37)")
    label(ax, *P(0.15, 2.1), X0 + 80, P(0, 2.2)[1], "V-01 300 mm")
    label(ax, *P(0.6, 1.4), X0 + 80, P(0, 1.3)[1], "P-01 plate 700 mm")
    gp.level_mark(ax, P(1.1, 0)[0], P(0, lv["gulv"])[1], f"{gp.kote(lv['gulv'])} OK plate")
    ax.text(X0 - 120, Y0 + 170, "Støpeskjøt mellom plate og vegg – 1:10", fontsize=7, weight="bold")
    gp.save(fig, OUT / "K-302_detalj_stopeskjot")


def k303(g, t, date):
    """Plate in the landkar binding the 1983 strips together (notat_fundamenter_kanal.md), 1:25."""
    n = g["nivaaer"]
    k = t["kanalfundament"]
    fk = json.loads(Path("prosjektering/kjeller/beregninger/fundamenter_kanal.json").read_text(encoding="utf-8"))
    pl = fk["plate_landkar"]["v"]
    tp, kb = pl["tykkelse_m"], pl["kantbjelke_mot_kanalen"]
    kz = pl.get("kantsone")
    if kz and pl["v_kanalkant"] - kz["bredde_m"] <= 27.0:   # the main section (v ≈ 27) lies in the edge zone
        tp = kz["tykkelse_m"]
    fig, ax = detail_sheet("K-303", "Detalj: fundamenter mot kanalen (plate i landkaret)", "1:25", date, [
        "Vangene fra 1983 (C–F) og punktfundamentene i B bindes sammen med en armert plate mellom vangene i hele landkaret, fra muren til kanalkanten (AN86, notat_fundamenter_kanal.md).",
        "Løst slam fjernes, og plata støpes på terrenget, tørt ved lavvann i seksjoner. Betongen må tåle å settes under vann etter noen timer. Eksponert armering i vangene mot elva repareres (K69).",
        "Armering er et overslag (Ø12 c250 i to lag, ca. 440 mm²/m). Søylene blir stående. Plata tar eksentrisiteten. Bygger på: AN59, AN84–AN86; F-02; S20; B4.",
        "Peler under plata de siste 6,4 m: 60 stk. stålrør Ø406×12,5 til ca. −22,5 (ca. 22,8 m), fire rader à 15 (v 26,2, 28,0, 29,85 og 31,7, ca. 1,16 m langs kanten).",
        "Åpne rør, forboret gjennom fyllet og presset i lengder på 1–1,5 m (fri høyde måles). De tar lasten forbi glideflatene ved kanten og er armering gjennom de dype glideflatene (betinget, notat_glidning.md).",
        "Leddet pelehode: toppen betongfylt 1,5 m, 4 Ø20 ført 0,25 m opp i plata, pelen 0,1 m inn i plata (notat_fundamenter_kanal.md; notat_glidning.md; AN91–AN93, AN106, AN126–AN134).",
    ])
    S = 40.0
    X0, Y0 = 52.0, 70.0

    def P(x, z):
        return X0 + x * S, Y0 + (z + 1.2) * S

    def box(x0, x1, z0, z1, **kw):
        a, b = P(x0, z0)
        c, d = P(x1, z1)
        ax.add_patch(Rectangle((a, b), c - a, d - b, **kw))

    # Section across the strips, mid landkar
    vb, sp = k["vange_bredde"], k["vangeavstand"]
    x_l, x_r = -0.9, sp + vb + 0.9
    ter, uk, top = k["terreng"], k["vange_uk"], k["vange_topp"]
    ax.add_patch(Polygon([P(x_l, ter), P(x_r, ter), P(x_r, -1.2), P(x_l, -1.2)], closed=True,
                         facecolor="none", edgecolor="#9e9e9e", hatch="////", lw=0))
    for x0 in (0.0, sp):
        box(x0, x0 + vb, uk, top, facecolor="#9e9e9e", edgecolor="black", lw=0.6)
        xs = x0 + vb - k["soyle_fra_kant"] - k["soyle_bredde"] / 2
        box(xs, xs + k["soyle_bredde"], top, 3.0, facecolor="#424242", lw=0)
    for xa, xb in ((x_l, 0.0), (vb, sp), (sp + vb, x_r)):
        box(xa, xb, ter, ter + tp, facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
    for z in (ter + 0.06, ter + tp - 0.06):
        ax.plot([P(x_l, 0)[0], P(x_r, 0)[0]], [P(0, z)[1]] * 2, color="#c62828", lw=0.8)
    for x0 in (0.0, sp):
        for xa, xb in ((x0 - 0.35, x0 + 0.3), (x0 + vb - 0.3, x0 + vb + 0.35)):
            ax.plot([P(xa, 0)[0], P(xb, 0)[0]], [P(0, ter + 0.15)[1]] * 2, color="#c62828", lw=1.4)
    for z, lab, col in [(top, "Topp vange (IFC, ca.)", "black"), (n["middel_hoyvann"]["z"], "Middel høyvann", gp.BLUE),
                        (ter + tp, "Topp plate", "black"), (ter, "Terreng (ca.)", "black"),
                        (n["middel_lavvann"]["z"], "Middel lavvann", gp.BLUE)]:
        gp.level_mark(ax, P(x_r + 0.2, 0)[0], P(0, z)[1], f"{gp.kote(z)} {lab}", color=col)
    gp.dim_h(ax, P(0, 0)[0], P(sp, 0)[0], P(0, 2.7)[1], f"ca. {gp.fmt(sp)} (lastbredde)")
    gp.dim_v(ax, P(x_l + 0.3, 0)[0], P(0, ter)[1], P(0, ter + tp)[1], gp.fmt(tp))
    label(ax, *P(vb / 2, 0.6), P(0.2, 0)[0], P(0, -0.9)[1], "Eksisterende vange fra 1983 (IFC), betongen brukes videre")
    label(ax, *P(sp / 2 + 0.6, ter + tp / 2), P(1.6, 0)[0], P(0, -0.55)[1], f"Ny armert plate {gp.fmt(tp)} m på terrenget, løst slam fjernet")
    label(ax, *P(vb + 0.2, ter + 0.15), P(2.6, 0)[0], P(0, 2.0)[1], "Innboret og innlimt armering langs begge sider av vangen")
    label(ax, *P(sp + vb - 0.45, 2.4), P(sp + vb + 0.2, 0)[0], P(0, 2.9)[1], "Søyle står skjevt på vangen (K14).\nBlir stående")
    ax.text(P(x_l, 0)[0], P(0, 3.25)[1], "Snitt på tvers av vangene midt i landkaret (v ≈ 27) – 1:25", fontsize=7, weight="bold")

    # Inset: edge beam towards the canal, section along a strip
    SI = 25.0

    def Q(x, z):
        return 326.0 + x * SI, 185.0 + (z + 1.2) * SI

    def qbox(x0, x1, z0, z1, **kw):
        a, b = Q(x0, z0)
        c, d = Q(x1, z1)
        ax.add_patch(Rectangle((a, b), c - a, d - b, **kw))

    # Edge beam depth from fundamenter_kanal.json and the stone protection from skraaning.json (kanalkant),
    # chosen with the stability of the canal edge (notat_fundamenter_kanal.md, "Kantbjelken og plastringen").
    sk = json.loads(Path("prosjektering/kjeller/beregninger/skraaning.json").read_text(encoding="utf-8"))["kanalkant"]
    st = next(s for s in sk["plastring"]["varianter"] if s["navn"] == sk["plastring"]["valgt"])
    L, ts = st["lengde_m"], st["tykkelse_m"]
    kt = k["kant_terreng"]
    zb = kt - kb["dybde_under_plata_m"]
    slope = k["kant_fall"]                              # fall of the canal bed in front of the edge (m per m)
    xr = max(L + 0.6, 1.6)
    zlow = min(zb, kt - slope * xr - ts) - 0.4
    ax.add_patch(Polygon([Q(-0.9, kt + 0.05), Q(0.0, kt), Q(xr, kt - slope * xr), Q(xr, zlow), Q(-0.9, zlow)], closed=True,
                         facecolor="none", edgecolor="#9e9e9e", hatch="////", lw=0))
    qbox(-0.9, 0.0, kt, kt + tp, facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
    qbox(-kb["bredde_m"], 0.0, zb, kt, facecolor=CONC, edgecolor="black", hatch="..", lw=0.6)
    # piles under the plate in the last 6.4 m (notat_fundamenter_kanal.md, «Pelene»), the row nearest the edge shown
    # (v 31.7, 0.5 m behind the edge, under the back of the edge beam)
    pc = json.loads(Path("prosjektering/kjeller/beregninger/kantsone.json").read_text(encoding="utf-8"))["peler"]
    dp, xp = pc["diameter_m"], pc["rader_v"][-1] - pl["v_kanalkant"]
    nf = lambda x: f"{round(x, 3):g}".replace(".", ",").replace("-", "−")   # noqa: E731
    qbox(xp - dp / 2, xp + dp / 2, zlow, kt + 0.1, facecolor="#9e9e9e", edgecolor="black", lw=0.4)
    # break line at the bottom of the inset: the pile goes on to the tip
    bx, by = Q(xp, zlow)
    ax.plot([bx - 8, bx - 3, bx - 1, bx + 1, bx + 3, bx + 8], [by, by, by + 1.5, by - 1.5, by, by], color="black", lw=0.6)
    label(ax, *Q(xp, zlow + 0.15), Q(-0.9, 0)[0] - 4, Q(0, zlow - 0.55)[1],
          f"Pel Ø{nf(dp * 1000)}×{nf(pc['vegg_mm'])}, fortsetter til ca. {nf(pc['spiss_kote'])} (ca. {nf(round(0.3 - pc['spiss_kote'], 1))} m)")

    # plan of the piles (1:250) and a pile from head to tip (not to scale)
    SP = 3.5

    def R(u, v):
        return 343.0 + u * SP, 140.0 - (v - pc["rader_v"][0] + 0.6) * SP
    width = pc["bredde_m"]
    ax.add_patch(Rectangle(R(0.0, pl["v_kanalkant"])[:1] + (R(0.0, pl["v_kanalkant"])[1],), width * SP,
                           (pl["v_kanalkant"] - pc["rader_v"][0] + 0.6) * SP, facecolor=CONC, edgecolor="black", lw=0.5))
    ax.add_patch(Rectangle(R(0.0, pl["v_kanalkant"]), width * SP, kb["bredde_m"] * SP, facecolor="#757575", lw=0))
    step = width / pc["per_rad"]
    for vr in pc["rader_v"]:
        for i in range(pc["per_rad"]):
            ax.add_patch(Circle(R(step * (i + 0.5), vr), dp * SP / 2 * 1.6, facecolor="#424242", lw=0))
    ax.text(R(0, 0)[0], R(0, pc["rader_v"][0] - 0.6)[1] + 4.5,
            f"Pelene i plan – ca. 1:285: {pc['antall_valgt']} stk.,\nrader à {pc['per_rad']} på v "
            + ", ".join(nf(v) for v in pc["rader_v"]) + f",\nca. {nf(round(step, 2))} m langs kanten (prikkene forstørret)", fontsize=5.5, weight="bold")
    ax.text(R(width / 2, 0)[0], R(0, pl["v_kanalkant"])[1] - 3.5, "Kanalkanten og kantbjelken", fontsize=5, ha="center")
    # pile column, schematic
    x0, ytop, ybot = 345.0, 100.0, 52.0
    ax.add_patch(Rectangle((x0, ybot), 3.0, ytop - ybot, facecolor="#9e9e9e", edgecolor="black", lw=0.4))
    for yy in np.linspace(ybot + 3, ytop - 3, 9):
        ax.plot([x0 - 1, x0 + 4], [yy, yy], color="#c62828", lw=0.5)
    ax.add_patch(Rectangle((x0 - 4, ytop - 1), 11, 3, facecolor=CONC, edgecolor="black", hatch="..", lw=0.4))
    for t_, y_ in (("Leddet hode: pelen 0,1 m inn i plata, toppen\nbetongfylt 1,5 m, 4 Ø20 ført 0,25 m opp i plata", ytop),
                   ("Skjøter hver 1–1,5 m (rød): full gjennomsveis\nmed bakstykke, eller skrudd/boltet med\ndokumentert momentkapasitet", ytop - 14),
                   ("Forboret gjennom fyllet. Presset med åpen\nspiss (ikke lukket) mot ramme i plata\nog peler som alt er presset ned", ytop - 30),
                   (f"Åpen spiss ca. {nf(pc['spiss_kote'])}.\nPel fra hode til spiss, ikke i målestokk", ybot + 2)):
        ax.text(x0 + 7, y_, t_, fontsize=5, va="center")
    if L > 0:
        ax.add_patch(Polygon([Q(0.0, kt), Q(L, kt - slope * L), Q(L, kt - slope * L - ts), Q(0.0, kt - ts)], closed=True,
                             facecolor="#8d6e63", edgecolor="black", lw=0.4))
    for z, lab, col in [(n["middel_hoyvann"]["z"], "MHV", gp.BLUE), (n["middel_lavvann"]["z"], "MLV", gp.BLUE),
                        (k["middel_spring_lavvann"], "MLWS", gp.BLUE), (zb, "UK kantbjelke", "black")]:
        gp.level_mark(ax, Q(xr + 0.05, 0)[0], Q(0, z)[1], f"{gp.kote(z)} {lab}", color=col)
    label(ax, *Q(-0.25, zb + 0.2), Q(0.45, 0)[0], Q(0, zlow - 0.3)[1],
          f"Kantbjelke {gp.fmt(kb['bredde_m'])} × {gp.fmt(kb['dybde_under_plata_m'])} m under plata, "
          f"støpt tørt ved springlavvann")
    if L > 0:
        label(ax, *Q(L / 2, kt - slope * L / 2 - ts / 2), Q(-0.6, 0)[0], Q(0, 0.75)[1],
              f"Plastring med stein på filterlag, {gp.fmt(L)} m ut og {gp.fmt(ts)} m tykk.\n"
              "Slammet graves ut. I flukt med dagens bunn")
    ax.text(Q(-0.9, 0)[0], Q(0, 1.15)[1], "Snitt ved kanalkanten (v ≈ 32) – 1:40", fontsize=7, weight="bold")
    gp.save(fig, OUT / "K-303_detalj_fundament_kanal")


# ---------------------------------------------------------------------------------------
# K-500 services
# ---------------------------------------------------------------------------------------

def k500(g, t, date, underlay):
    fig, ax = gp.new_sheet()
    P, rect = plan_frame(ax, g, t, "Plan −1, føringer – 1:100 (skjematisk)", underlay)
    stone_and_walls(ax, g, t, P, rect)
    for (u0, u1), (v0, v1) in t["delevegger"]["uv"]:
        rect(u0, u1, v0, v1, color="#555555", lw=0)
    for u, v in t["sluk"]["uv"]:
        x, y = P(u, v)
        ax.add_patch(Circle((x, y), 2.0, facecolor="white", edgecolor=gp.BLUE, lw=0.8))
        ax.text(x, y, "S", fontsize=5, ha="center", va="center", color=gp.BLUE)
    x, y = P(*t["pumpekum"]["uv"])
    ax.add_patch(Rectangle((x - 3, y - 3), 6, 6, facecolor="white", edgecolor=gp.BLUE, lw=1.0))
    ax.text(x, y, "PK", fontsize=5, ha="center", va="center", color=gp.BLUE)
    vS = g["murer"]["sydvegg_innside_v"]["v"]
    for name, u in t["gjennomforinger"]["liste"]:
        x, y = P(u, vS)
        ax.add_patch(Circle((x, y), 1.6, color=gp.RED, zorder=6))
        ax.annotate(name, xy=(x, y), xytext=(x - 4, y - 18 if u < 9 else y + 14), fontsize=5, ha="right",
                    arrowprops=dict(arrowstyle="-", lw=0.4))
    xs, ys = P(2.0, 16.0)
    xp, yp = P(*t["pumpekum"]["uv"])
    ax.plot([P(2.0, vS)[0], P(2.0, 9.5)[0], P(2.0, 16.0)[0], xp], [P(2.0, vS)[1], P(1.3, 9.5)[1], ys, yp],
            color=gp.BLUE, lw=0.6, ls="--")
    ax.text(*P(0.9, 3.0), "avløp/lensing\nmot kum i Fjordgata", fontsize=4.8, color=gp.BLUE)
    lx, ly = 12, 74
    ax.text(lx, ly + 6, "Tegnforklaring", fontsize=6, weight="bold")
    for i, (sym, lab) in enumerate([("S", "Sluk med tilbakeslagsventil, 3 stk (AN42, AN57)"),
                                    ("PK", "Pumpekum med lensepumpe, alarm (AN57)"),
                                    ("o", "Vanntett gjennomføring i sydveggen (AN57; C1–C4, C7)"),
                                    ("--", "Skjematisk føring for avløp og lensing")]):
        y = ly - 6 * i
        ax.text(lx + 3, y + 1.5, sym, fontsize=6, ha="center", va="center", color=gp.BLUE if sym != "o" else gp.RED)
        ax.text(lx + 8, y + 1.5, lab, fontsize=5.2, va="center")
    gp.title_block(ax, "K-500", "Føringer: sluk, pumpekum og gjennomføringer", "1:100", date, [
        "Skjematisk. Plasseringene er antatt (AN57) til VVS (K. Lund) og elektro (HRP) har prosjektert: C1 sprinklerledning, C2 avløp, C3 el-inntak, C4 vann, C7 fjernvarme.",
        "Gjennomføringer legges over +3,20 der det går (uten trykkvann). Under +3,20 trykktette mansjetter (T-01). Avløp 125 mm til kum 47706 (K32, K40); sprinklerinnlegg UK +1,28 påvises (K44).",
        "Tekniske føringer opp i vektergang mellom ny betongvegg og eksisterende yttervegg (K03). Bygger på: R-01, E-01, T-01.",
    ])
    gp.save(fig, OUT / "K-500_foringer")


def k102(g, t, date):
    """Column ID plan for marking and photographing the columns on site (T197.43)."""
    fig, ax = gp.new_sheet()
    P, rect = plan_frame(ax, g, t, "Plan −1, søyle-ID – 1:100 (for merking og fotografering)", underlay=False)
    m = g["murer"]
    uA, uG, vS = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"], m["sydvegg_innside_v"]["v"]
    l16, vo = m["e16_murlinje"]["v"], m["mur_ytterside_v"]["v"]
    # existing walls only: long walls, wall towards Fjordgata, stone wall towards the river
    rect(-0.25, uA, 0.0, 32.4, color="#9e9e9e", lw=0)
    rect(uG, 17.62 + 0.25, 0.0, 32.4, color="#9e9e9e", lw=0)
    rect(-0.25, 17.62 + 0.25, -0.3, vS, color="#9e9e9e", lw=0)
    rect(uA, uG, l16[1], vo, facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.4)
    ax.text(*P(8.6, (l16[1] + vo) / 2), "natursteinsmur / stone wall", fontsize=5, color=gp.RED,
            ha="center", va="center", rotation=90)
    # area of the new basement (inside the wall, and the extension in E–G)
    rect(uA, uG, vS, l16[1], fill=False, edgecolor="#1565c0", ls="--", lw=0.6)
    rect(12.09, uG, l16[1], 23.92, fill=False, edgecolor="#1565c0", ls="--", lw=0.6)
    # columns with ID; offsets keep labels apart where several stand at the same cross axis
    # "a" is nearest Fjordgata (right on the sheet), "c" nearest the river (left); "b" goes below in a triple
    ids = [c["id"] for c in t["soyle_id"]["liste"]]
    for c in t["soyle_id"]["liste"]:
        x, y = P(c["u"], c["v"])
        fc = "#90caf9" if c.get("kilde") == "Ole Mortens oppmåling" else "white"
        ax.add_patch(Circle((x, y), 1.6, facecolor=fc, edgecolor="black", lw=0.8, zorder=5))
        sfx, base = c["id"][-1], c["id"][:-1]
        if sfx == "a":
            dx, dy = 6.0, 0.0
        elif sfx == "b":
            dx, dy = (-6.5, -2.5) if base + "c" in ids else (-6.0, 0.0)
        elif sfx == "c":
            dx, dy = -6.0, 0.0
        else:
            dx, dy = 0.0, 4.0
        ax.text(x + dx, y + dy, c["id"], fontsize=6, weight="bold", ha="center", va="center", zorder=6,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.3, alpha=0.9))
    # photo directions
    cx, cy = 222, 62
    ax.text(cx, cy + 22, "Fotoretninger / photo directions", fontsize=6, weight="bold", ha="center")
    for (dx, dy), lab in [((-14, 0), "1: mot Fjordgata\n(towards Fjordgata)"), ((14, 0), "2: mot elva\n(towards the river)"),
                          ((0, -12), "3: mot akse A"), ((0, 12), "4: mot akse G")]:
        ax.annotate("", xy=(cx + dx, cy + dy), xytext=(cx, cy), arrowprops=dict(arrowstyle="-|>", lw=0.7))
        ax.text(cx + dx * 1.9, cy + dy * 1.6, lab, fontsize=4.8, ha="center", va="center")
    # legend for the column symbols
    gx, gy = 14, 46
    ax.add_patch(Circle((gx, gy), 1.6, facecolor="white", edgecolor="black", lw=0.8))
    ax.text(gx + 3, gy, "Søyle fra IFC (column from the 3D model)", fontsize=5, va="center")
    ax.add_patch(Circle((gx, gy - 5), 1.6, facecolor="#90caf9", edgecolor="black", lw=0.8))
    ax.text(gx + 3, gy - 5, "Bare i Ole Mortens oppmåling (only in the site survey)", fontsize=5, va="center")
    # boxes for columns found on site that are not on the plan
    lx, ly = 12, 74
    ax.text(lx, ly + 6, "Søyler som ikke står på planen / columns not on this plan:", fontsize=6, weight="bold")
    ax.text(lx, ly + 1, "Gi ID N1, N2 … og tegn dem inn på planen. Give ID N1, N2 … and draw them on the plan.",
            fontsize=5.2)
    for i in range(10):
        x0 = lx + (i % 5) * 34
        y0 = ly - 8 - (i // 5) * 9
        ax.add_patch(Rectangle((x0, y0), 32, 7, fill=False, lw=0.4))
        ax.text(x0 + 1.5, y0 + 3.5, f"N{i + 1}:", fontsize=5.2, va="center")
    gp.title_block(ax, "K-102", "Plan −1, søyle-ID", "1:100", date, [
        "Rev. A 2026-12-04: søylene fra Ole Mortens oppmåling er lagt til (blå). Søyler fra IFC «eksisterende» innenfor den nye kjelleren (blå stiplet).",
        "ID = rekke (nærmeste akse) – tverrakse, 9 = innerste rad mot Fjordgata, a/b/c fra Fjordgata. Søyler som ikke står her, får N1, N2 … på stedet.",
        "Kryssjekket mot E-9 og E-16 (SAAHA). Bruk: fotoinstruks for søylene (leveranser/). Bygger på AN24, AN66, AN67.",
    ])
    gp.save(fig, OUT / "K-102_plan_soyle_id")


def k104(g, t, date):
    """Plan for photographing the feet of the walls on site: the four existing walls numbered 1-4,
    columns with ID only for orientation, and room to mark each photo (T197.64)."""
    fig, ax = gp.new_sheet()
    P, rect = plan_frame(ax, g, t, "Plan −1, foten av murene – 1:100 (for fotografering)", underlay=False)
    m = g["murer"]
    uA, uG, vS = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"], m["sydvegg_innside_v"]["v"]
    l16, vo = m["e16_murlinje"]["v"], m["mur_ytterside_v"]["v"]
    wall = "#e57373"
    rect(-0.25, uA, 0.0, l16[1], color=wall, lw=0)
    rect(uG, 17.62 + 0.25, 0.0, l16[1], color=wall, lw=0)
    rect(-0.25, 17.62 + 0.25, -0.3, vS, color=wall, lw=0)
    rect(uA, uG, l16[1], vo, facecolor=STONE, edgecolor=gp.RED, hatch="....", lw=0.4)
    rect(uA, uG, vS, l16[1], fill=False, edgecolor="#9e9e9e", ls="--", lw=0.4)
    for c in t["soyle_id"]["liste"]:
        x, y = P(c["u"], c["v"])
        ax.add_patch(Circle((x, y), 1.0, facecolor="#bdbdbd", edgecolor="#757575", lw=0.4, zorder=5))
        ax.text(x, y + 2.8, c["id"], fontsize=4.2, color="#757575", ha="center", va="center", zorder=6)
    labels = [
        ((8.6, (l16[1] + vo) / 2), "1  Stone wall across\n(natursteinsmur)", 90),
        ((uA + 1.0, 11.0), "2  Side wall towards Fjordgata 32", 0),
        ((uG - 1.0, 11.0), "3  Side wall towards Fjordgata 28", 0),
        ((8.6, vS + 1.6), "4  End wall towards Fjordgata", 90),
    ]
    for (u, v), text, rot in labels:
        ax.text(*P(u, v), text, fontsize=7, weight="bold", color=gp.RED, ha="center", va="center", rotation=rot,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4, alpha=0.9))
    lx, ly = 12, 80
    ax.text(lx, ly, "For every photo / for hvert bilde:", fontsize=7, weight="bold")
    for i, s in enumerate(["×  where you stood / der du sto",
                           "→  the direction of the photo / retningen bildet er tatt",
                           "fot_1, fot_2 …  the photo name next to the cross / bildenavnet ved krysset"]):
        ax.text(lx, ly - 6 - 5 * i, s, fontsize=6)
    ax.add_patch(Circle((lx + 1.5, ly - 25), 1.0, facecolor="#bdbdbd", edgecolor="#757575", lw=0.4))
    ax.text(lx + 4, ly - 25, "Column with ID, for orientation only / søyle, bare for å orientere seg", fontsize=5.5,
            va="center")
    gp.title_block(ax, "K-104", "Plan −1, foten av murene (fotokontroll)", "1:100", date, [
        "For fotoinstruksen for foten av murene (leveranser/). Veggene 1–4 er de eksisterende murene rundt den nye kjelleren.",
        "Murenes plassering fra E-16 og IFC (AN11, AN13). Søylene fra K-102 (IFC og Ole Mortens oppmåling).",
        "Bygger på: AN11, AN13, AN81–AN83.",
    ])
    gp.save(fig, OUT / "K-104_plan_murfot_foto")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", default=None, help="date in the title blocks (default: tegningsdato in tegninger_grunnlag.json)")
    ap.add_argument("--no-underlay", action="store_true")
    args = ap.parse_args(argv)
    g, t = load()
    ul = not args.no_underlay
    dates = t["tegningsdato"]["v"]

    def date(num):
        return args.date or dates.get(num, dates["standard"])

    k100(g, t, date("K-100"), ul)
    k101(g, t, date("K-101"), ul)
    k102(g, t, date("K-102"))
    k104(g, t, date("K-104"))
    k200(g, t, date("K-200"))
    k201(g, t, date("K-201"))
    k300(g, t, date("K-300"))
    k301(g, t, date("K-301"))
    k302(g, t, date("K-302"))
    k303(g, t, date("K-303"))
    k304(g, t, date("K-304"))
    k305(g, t, date("K-305"))
    k500(g, t, date("K-500"), ul)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
