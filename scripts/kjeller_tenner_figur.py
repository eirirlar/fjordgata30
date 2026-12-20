# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy"]
# ///
"""
Sketch K-103 of the basement slab with the shear keys against sliding (Fjordgata 30, T197.58): plan, longitudinal
section along section A and a detail of one key, with levels, water levels and the layers under the slab.

Geometry: prosjektering/kjeller/tegninger/graveplan_grunnlag.json (walls, axes, lift pit, terrain, levels) and
tegninger_grunnlag.json (column IDs, "tenner": number, width and depth of the keys and the slab build-up).
Water levels from prosjektering/kjeller/beregninger/inndata.json.

Output: prosjektering/kjeller/tegninger/K-103_plan_snitt_tenner.svg and .png.

Usage (from the project root):
    uv run scripts/kjeller_tenner_figur.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402

DIR = Path("prosjektering/kjeller/tegninger")
OUT = DIR / "K-103_plan_snitt_tenner"

C_PLATE = "#b9b9b9"
C_KEY = "#7a7a7a"
C_XPS = "#f2c84b"
C_LEAN = "#d9cbb0"
C_SOIL = "#efe3c8"
C_WALL = "#8c8c8c"
C_MUR = "#c9a7a0"
C_WATER = "#1565c0"


def kote(z):
    return ("+" if z >= 0 else "−") + f"{abs(z):.2f}".replace(".", ",")


def main() -> int:
    gp = json.loads((DIR / "graveplan_grunnlag.json").read_text(encoding="utf-8"))
    tg = json.loads((DIR / "tegninger_grunnlag.json").read_text(encoding="utf-8"))
    inn = json.loads(Path("prosjektering/kjeller/beregninger/inndata.json").read_text(encoding="utf-8"))
    mf = json.loads(Path("prosjektering/kjeller/beregninger/murfot.json").read_text(encoding="utf-8"))["tverrmur"]
    z_foot = round(mf["terreng_utside"] - mf["fot_under_terreng_utside_m"][1], 2)  # estimated foot (AN81)
    t = tg["tenner"]
    m = gp["murer"]
    uA, uG = m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"]
    v0 = m["sydvegg_innside_v"]["v"]
    v1 = m["ny_kjellervegg_mot_mur"]["v"][1]
    eg = m["eg_utvidelse"]
    pit = gp["heisgrube"]
    floor, tp, tx, tl = t["gulv"], t["plate_t"], t["xps_t"], t["renseskikt_t"]
    uk = floor - tp
    bottom = uk - tx - tl
    key_bot = bottom - t["under_bunn_grop_m"]
    key_v = np.linspace(t["v_forste"], t["v_siste"], t["antall"])
    bw = t["bredde_m"]
    wl = inn["vannstander"]
    mhv = wl["middel_hoyvann"]["v"]
    dim = wl["dim_vannstand"]["v"]

    fig = plt.figure(figsize=(16.5, 11.7))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.15, 1], width_ratios=[1, 1, 1.25], hspace=0.3, wspace=0.12)

    # ---------------- plan ----------------
    ax = fig.add_subplot(gs[0, :2])
    ax.add_patch(Rectangle((v0, uA), v1 - v0, uG - uA, fc=C_PLATE, ec="black", lw=1.2, alpha=0.45))
    ax.add_patch(Rectangle((eg["v"][0], eg["u"][0]), eg["v"][1] - eg["v"][0], eg["u"][1] - eg["u"][0],
                           fc=C_PLATE, ec="black", lw=1.2, alpha=0.45))
    for i, kv in enumerate(key_v):
        ax.add_patch(Rectangle((kv - bw / 2, uA), bw, uG - uA, fc=C_KEY, ec="black", lw=0.6, hatch="////",
                               label=("Tann 0,5 m bred, bunn 0,5 m under bunn grop" if t.get("form") != "sagtann"
                                      else "Sagtann, 0,65 m bred under plata, spiss 0,5 m under bunn grop") if i == 0 else None))
        ax.text(kv, uG + 0.35, str(i + 1), ha="center", fontsize=7)
    fk = t.get("forste_nokkel")
    if fk:                                                    # underpinning of the south wall as the first key (B15)
        ax.add_patch(Rectangle((fk["v"][0], uA), fk["v"][1] - fk["v"][0], uG - uA, fc="#cfd8dc", ec="black", lw=0.6,
                               hatch="xx", label=f"Understøping av sydveggen til {kote(fk['bunn'])}, første nøkkel (K-305)"))
        ax.text(sum(fk["v"]) / 2, uG + 0.35, "0", ha="center", fontsize=7)
        for i, kv in enumerate(key_v):                        # local underpinning of the long walls where the keys meet them
            for u0 in (uA - 0.6, uG):
                ax.add_patch(Rectangle((kv - 0.5, u0), 1.0, 0.6, fc="#cfd8dc", ec="black", lw=0.5, hatch="xx"))
        ax.text(9.7, uA - 2.55, "langveggene understøpes lokalt til bunn tann der tennene møter dem (1,0 m)",
                ha="center", fontsize=6.5, va="top")
    ax.add_patch(Rectangle((pit["v"][0], pit["u"][0]), pit["v"][1] - pit["v"][0], pit["u"][1] - pit["u"][0],
                           fc="none", ec="#b71c1c", lw=1.4, ls="--", label=f"Heisgrube, bunn {kote(bottom - 0.5)}"))
    # stone wall, interrupted where the E-G extension goes through it (wall taken down there)
    vm = m["mur_ytterside_v"]["v"]
    ax.add_patch(Rectangle((19.45, -0.5), vm - 19.45, eg["u"][0] + 0.5, fc=C_MUR, ec="none", alpha=0.7,
                           label="Natursteinsmur"))
    ax.add_patch(Rectangle((19.45, eg["u"][0]), vm - 19.45, eg["u"][1] - eg["u"][0], fc="none", ec=C_MUR, lw=1,
                           ls="--", label="Mur demonteres (utvidelsen i E–G)"))
    ax.text((eg["v"][0] + eg["v"][1]) / 2, (eg["u"][0] + eg["u"][1]) / 2 - 1.2, "utvidelse E–G\n(uten tenner)",
            ha="center", fontsize=7)
    cols = tg["soyle_id"]["liste"]
    ax.scatter([c["v"] for c in cols], [c["u"] for c in cols], s=14, c="black", zorder=5, label="Søyle (K-102)")
    for name, av in gp["akser_v"].items():
        if av <= 31:
            ax.axvline(av, color="#2e7d32", lw=0.4, ls="-.")
            ax.text(av, -0.9, name, ha="center", fontsize=8, color="#2e7d32")
    for name, au in gp["akser_u"].items():
        ax.axhline(au, color="#2e7d32", lw=0.4, ls="-.")
        ax.text(-1.6, au, name, va="center", fontsize=8, color="#2e7d32")
    ax.annotate("", xy=(25.0, 6.0), xytext=(22.4, 6.0), arrowprops=dict(arrowstyle="-|>", lw=2, color="#b71c1c"))
    ax.text(23.7, 6.6, "glidning\nmot elva", ha="center", fontsize=8, color="#b71c1c")
    st = gp["murer"]["trappegang"]
    ax.add_patch(Rectangle((st["v"][0], st["u"][0]), st["v"][1] - st["v"][0], st["u"][1] - st["u"][0], fc="none",
                           ec="black", lw=0.8, ls=":", label="Trappehus (V-04), utenfor kjelleren"))
    ax.text((st["v"][0] + st["v"][1]) / 2, (st["u"][0] + st["u"][1]) / 2, "Trappehus", ha="center", va="center", fontsize=8)
    ax.text(9.7, uG + 1.25, "Fjordgata 28 (øst)", ha="center", fontsize=10, weight="bold")
    ax.text(9.7, uA - 1.75, "Fjordgata 32 (vest)", ha="center", va="top", fontsize=10, weight="bold")
    ax.text(-0.9, 8.7, "Fjordgata (sør)", ha="left", va="center", fontsize=10, weight="bold", rotation=90)
    ax.text(30.6, 8.7, "Nidelva (nord)", ha="right", va="center", fontsize=10, weight="bold", rotation=90)
    ua = gp["sok_snitt_langs_u"]["u"]
    ax.plot([-0.5, 21.6], [ua, ua], color="black", lw=0.8, ls=(0, (6, 3)))
    ax.text(21.8, ua, "A", fontsize=10, weight="bold", va="center", ha="right")
    sp = (t["v_siste"] - t["v_forste"]) / (t["antall"] - 1)
    ax.set_title(f"Plan: bunnplata med {t['antall']} tverrgående tenner" + (" og understøpingen som første nøkkel" if fk else "")
                 + ", senteravstand ca. " + f"{sp:.2f}".replace(".", ",") + " m, tvers over hele bredden", fontsize=11)
    ax.set_xlim(31.2, -2.2)                                   # north (Nidelva) to the left, as the architect's drawings
    ax.set_ylim(-3.2, 19.6)
    ax.set_aspect("equal")
    ax.set_xlabel("v (m) fra akse 9 (Fjordgata) mot elva – Nidelva til venstre, som arkitekttegningene")
    ax.set_ylabel("u (m) fra akse A (Fjordgata 32)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3, fontsize=7.5, framealpha=0.95)

    # ---------------- detail ----------------
    ad = fig.add_subplot(gs[0, 2])
    W = 1.0                                                   # half width of the detail
    ad.add_patch(Rectangle((-W, key_bot - 0.35), 2 * W, 0.35 + (bottom - key_bot), fc=C_SOIL, ec="none"))
    ad.add_patch(Rectangle((-W, bottom), 2 * W, tl, fc=C_LEAN, ec="black", lw=0.5))
    ad.add_patch(Rectangle((-W, bottom + tl), 2 * W, tx, fc=C_XPS, ec="black", lw=0.5))
    ad.add_patch(Rectangle((-W, uk), 2 * W, tp, fc=C_PLATE, ec="black", lw=0.8))
    if t.get("form") == "sagtann":                           # vertical face towards the canal (left), 45 degrees towards Fjordgata
        ad.add_patch(Polygon([(-bw / 2, uk), (-bw / 2 + (uk - key_bot), uk), (-bw / 2, key_bot)], closed=True,
                             fc=C_PLATE, ec="black", lw=0.8))
    else:
        ad.add_patch(Rectangle((-bw / 2, key_bot), bw, uk - key_bot, fc=C_PLATE, ec="black", lw=0.8))
    for z, lab in [(floor, f"Gulv {kote(floor)}"), (uk, f"Underkant plate {kote(uk)}"),
                   (bottom, f"Bunn grop {kote(bottom)}"), (key_bot, f"Bunn tann {kote(key_bot)}")]:
        ad.plot([W + 0.05, W + 0.2], [z, z], color="black", lw=0.8)
        ad.text(W + 0.25, z, lab, va="center", fontsize=8)
    ad.text(0, floor - tp / 2, f"Plate {tp:.2f} m, B45".replace(".", ","), ha="center", va="center", fontsize=9)
    for z, lab, dy in [(bottom + tl + tx / 2, "XPS 500, 50 mm, uten PE-folie", 0.62), (bottom + tl / 2, "Renseskikt 100 mm", 0.48)]:
        ad.annotate(lab, xy=(-0.7, z), xytext=(-W - 1.35, z + dy), fontsize=7.5, ha="left",
                    arrowprops=dict(arrowstyle="-", lw=0.6))
    ad.plot([-W - 1.35, W], [mhv, mhv], color=C_WATER, ls="--", lw=0.8)
    ad.text(-W - 1.35, mhv - 0.04, f"Middel høyvann {kote(mhv)}", fontsize=7, color=C_WATER, va="top")
    ad.annotate("Tann, støpt mot jorda", xy=(0.1, (bottom + key_bot) / 2), xytext=(W + 0.25, (bottom + key_bot) / 2 + 0.12),
                fontsize=7.5, va="center", arrowprops=dict(arrowstyle="-", lw=0.6))
    ad.annotate("", xy=(-bw / 2, key_bot - 0.08), xytext=(bw / 2, key_bot - 0.08), arrowprops=dict(arrowstyle="<->", lw=0.7))
    ad.text(0, key_bot - 0.2, f"{bw:.2f} m".replace(".", ","), ha="center", fontsize=7.5)
    ad.text(-W - 1.35, key_bot - 0.45, "Ingen membran eller PE-folie under plata (glidesjikt).\n"
            "Dispensasjon fra radonsperre søkes (B14).\nTannen går gjennom XPS og renseskikt.", fontsize=7.5, va="top")
    ad.set_xlim(-W - 1.45, W + 2.3)
    ad.set_ylim(key_bot - 1.15, floor + 0.15)
    ad.set_aspect("equal")
    ad.set_title("Detalj: én tann (Nidelva til venstre)", fontsize=10)
    ad.axis("off")

    # ---------------- longitudinal section ----------------
    asx = fig.add_subplot(gs[1, :])
    ter = np.array(gp["terreng_e23"]["punkter"])
    vv = np.linspace(-1, 24, 500)
    gz = np.interp(vv, ter[:, 0], ter[:, 1])
    asx.fill_between(vv, gz, key_bot - 1.2, color=C_SOIL, zorder=0, label="Terreng før graving (E-23)")
    asx.plot(vv, gz, color="#8d6e63", lw=0.8, ls=":")
    asx.add_patch(Rectangle((v0, key_bot - 1.2), v1 - v0, 6.5, fc="white", ec="none", zorder=1))
    asx.add_patch(Rectangle((v0, key_bot - 1.2), v1 - v0, bottom - key_bot + 1.2, fc=C_SOIL, ec="none", zorder=1))
    asx.add_patch(Rectangle((v0, bottom), v1 - v0, tl, fc=C_LEAN, ec="black", lw=0.4, zorder=2))
    asx.add_patch(Rectangle((v0, bottom + tl), v1 - v0, tx, fc=C_XPS, ec="black", lw=0.4, zorder=2))
    asx.add_patch(Rectangle((v0, uk), v1 - v0, tp, fc=C_PLATE, ec="black", lw=0.8, zorder=3, label="Plate 0,70 m"))
    for kv in key_v:
        if t.get("form") == "sagtann":
            vn = kv + bw / 2                                   # vertical face towards the canal (north, larger v)
            asx.add_patch(Polygon([(vn, uk), (vn - (uk - key_bot), uk), (vn, key_bot)], closed=True, fc=C_KEY,
                                  ec="black", lw=0.6, zorder=3))
        else:
            asx.add_patch(Rectangle((kv - bw / 2, key_bot), bw, uk - key_bot, fc=C_KEY, ec="black", lw=0.6, zorder=3))
    asx.add_patch(Rectangle((v0 - 0.3, uk), 0.3, 4.5 - uk, fc=C_WALL, ec="black", lw=0.6, zorder=3))
    if fk:
        asx.add_patch(Rectangle((fk["v"][0], fk["bunn"]), fk["v"][1] - fk["v"][0], 2.35 - fk["bunn"], fc="#cfd8dc",
                                ec="black", lw=0.6, hatch="xx", zorder=4, label="Understøping av sydveggen (første nøkkel)"))
    asx.add_patch(Rectangle((v1 - 0.2, uk), 0.2, 4.5 - uk, fc=C_WALL, ec="black", lw=0.6, zorder=3))
    z_top = m["mur_topp_z"]["z"]
    asx.add_patch(Rectangle((19.45, z_foot), m["mur_ytterside_v"]["v"] - 19.45, z_top - z_foot, fc=C_MUR, ec="black",
                            lw=0.5, zorder=2, label=f"Natursteinsmur (fot antatt {kote(z_foot)}, AN81)"))
    for z, lab, col, ls in [(dim, f"Dimensjonerende vannstand {kote(dim)}", C_WATER, "--"),
                            (mhv, f"Middel høyvann {kote(mhv)}", C_WATER, "--"),
                            (0.0, "Middelvann ±0,00", C_WATER, ":")]:
        asx.plot([-1, 24], [z, z], color=col, ls=ls, lw=0.8, zorder=4)
        asx.text(23.9, z + 0.05, lab, ha="left", fontsize=7, color=col)
    for z, lab in [(floor, f"Gulv {kote(floor)}"), (bottom, f"Bunn grop {kote(bottom)}"),
                   (key_bot, f"Bunn tenner {kote(key_bot)}")]:
        asx.text(-0.95, z + 0.12, lab, va="bottom", ha="right", fontsize=7.5, zorder=6,
                 bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.5))
    alt_bot = bottom - t["alternativ"]["under_bunn_grop_m"]  # alternative: 8 sawteeth to this level
    asx.plot([v0, v1], [alt_bot, alt_bot], color="#b71c1c", lw=0.8, ls=(0, (2, 2)), zorder=4)
    asx.text(v1 - 0.2, alt_bot - 0.18, f"Alternativ: {t['alternativ']['antall']} tenner til {kote(alt_bot)} "
             "(hvis RIB krever 20 kPa trafikk ved +3,20)", ha="left", fontsize=7, color="#b71c1c")
    for name, av in gp["akser_v"].items():
        if av <= 24:
            asx.axvline(av, color="#2e7d32", lw=0.4, ls="-.", zorder=0)
            asx.text(av, 4.75, name, ha="center", fontsize=8, color="#2e7d32")
    asx.set_xlim(24, -1)                                      # Nidelva to the left, seen from Fjordgata 32
    asx.text(23.8, 4.55, "Nidelva (nord)", fontsize=9, weight="bold")
    asx.text(-0.8, 4.55, "Fjordgata (sør)", fontsize=9, weight="bold", ha="right")
    asx.set_ylim(key_bot - 1.2, 5.0)
    asx.set_aspect("equal")
    asx.set_xlabel("v (m) fra akse 9 (Fjordgata) mot elva")
    asx.set_ylabel("Kote (NN2000)")
    asx.set_title("Snitt A (u ≈ 6,8 m), sett fra Fjordgata 32: plata som såle med tennene, lagene under og vannstandene", fontsize=11)
    asx.legend(loc="lower left", fontsize=7, framealpha=0.95)

    fig.suptitle("K-103 Bunnplate med tenner mot glidning – skisse (Fjordgata 30, kjeller). Grunnlag: notat_glidning.md, "
                 "notat_xps.md, P-01. Ikke til bygging.", fontsize=12)
    from figure_io import save_figure
    save_figure(fig, OUT)
    print(f"wrote {OUT}.svg/.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
