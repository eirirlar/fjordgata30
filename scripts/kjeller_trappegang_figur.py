# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy"]
# ///
"""
Sketches of the stairwell towards the north-east and the settlement problem (Fjordgata 30, T197.70).

Three sheets, all read from the calculation files so the numbers stand in one place:
  trappegang_iso      isometric view from the north-west (Nidelva / Fjordgata 32)
  trappegang_riss     plan, long section seen from Fjordgata 32 (west), cross section seen from Nidelva
  trappegang_problem  settlement with and without the heavy stairwell, and the alternatives A-E

Inputs: tegninger/graveplan_grunnlag.json, beregninger/vanger_ifc.json, trappegang.json,
trappegang_resultat.json, fundamenter_kanal.json.
Output: prosjektering/kjeller/beregninger/trappegang_{iso,riss,problem}.svg/.png (not in git).

Usage (from the project root):
    uv run scripts/kjeller_trappegang_figur.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_io import save_figure  # noqa: E402

KJ = Path("prosjektering/kjeller")
BER = KJ / "beregninger"

C_KAR, C_UTV, C_TRAPP = "#90a4ae", "#b39ddb", "#ef9a9a"
C_PLATE, C_VANGE, C_MUR, C_FILL = "#bcaaa4", "#616161", "#d7ccc8", "#f5e6c8"
C_UTST, C_LEIRE, C_WATER, RED = "#ffcc80", "#c5cae9", "#1f5fa8", "#c0392b"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def kote(z):
    return ("+" if z >= 0 else "−") + f"{abs(z):.2f}".replace(".", ",")


def data():
    g = load(KJ / "tegninger/graveplan_grunnlag.json")
    vi = load(BER / "vanger_ifc.json")
    tg = load(BER / "trappegang.json")
    tr = load(BER / "trappegang_resultat.json")
    fk = load(BER / "fundamenter_kanal.json")
    m, n = g["murer"], g["nivaaer"]
    t23 = np.array(g["terreng_e23"]["punkter"])
    d = {
        "kar_u": (m["sidevegg_A_innside_u"]["u"], m["sidevegg_G_innside_u"]["u"]),
        "kar_v": (m["sydvegg_innside_v"]["v"], m["ny_kjellervegg_mot_mur"]["v"][1]),
        "mur_v": (m["ny_kjellervegg_mot_mur"]["v"][1], m["mur_ytterside_v"]["v"]),
        "mur_top": m["mur_topp_z"]["z"], "utv_u": tuple(m["eg_utvidelse"]["u"]), "utv_v": tuple(m["eg_utvidelse"]["v"]),
        "tr_u": tuple(tg["rom"]["u"]), "tr_v": tuple(tg["rom"]["v"]),
        "gulv": n["gulv_kjeller"]["z"], "uk": tg["karplate"]["uk"], "bunn": tg["bunn_renseskikt_utvidelsen"]["v"],
        "dekke": n["uk_dekke_planlagt"]["z"], "dim": n["dim_vannstand"]["z"], "mhv": n["middel_hoyvann"]["z"],
        "hat": n["hoyeste_astronomiske_tidevann"]["z"], "kanal": fk["plate_landkar"]["v"]["v_kanalkant"],
        "t_pl": fk["plate_landkar"]["v"]["tykkelse_m"], "vanger": vi["vanger"], "t23": t23,
        "terr_tr": tg["terreng_under_rommet"]["valgt"], "res": tr, "akser_u": g["akser_u"], "akser_v": g["akser_v"],
        "pts": tg["setningspunkter"]["v"], "u_snitt": tg["setningspunkter"]["v"]["midt i trapperommet"][0],
        "v_snitt": tg["setningspunkter"]["v"]["midt i trapperommet"][1], "rom1": (tg["rom"]["v"][1], 31.9),
    }
    return d


def terrain(d, v):
    return float(np.interp(v, d["t23"][:, 0], d["t23"][:, 1]))


def strip_z(st, v, which):
    """which=0 bottom, 1 top, linear from the wall end to the canal end."""
    (v0, v1), a, b = st["v"], st["z_mur"][which], st["z_kanal"][which]
    return a + (b - a) * (v - v0) / (v1 - v0)


# ----------------------------------------------------------------------------- isometric view
# Own axonometric projection with painter's sorting (matplotlib's 3D module sorts overlapping boxes
# badly). Viewer at the north-west (Nidelva / Fjordgata 32), looking south-east, from above.
EL = np.radians(30)
ZX = 2.0  # vertical exaggeration


def proj(u, v, z):
    """Screen x, y and nearness (larger = nearer the viewer)."""
    away = (u - v) / np.sqrt(2)            # towards the south-east = away from the viewer
    x = -(u + v) / np.sqrt(2)              # right on the screen = towards the south-west
    y = ZX * z * np.cos(EL) + away * np.sin(EL)
    near = -away * np.cos(EL) + ZX * z * np.sin(EL)
    return x, y, near


class Iso:
    def __init__(self):
        self.faces = []  # (nearness, xy, kwargs)

    def quad(self, pts, **kw):
        xyz = [proj(*p) for p in pts]
        self.faces.append((float(np.mean([q[2] for q in xyz])), [(q[0], q[1]) for q in xyz], kw))

    def box(self, u0, u1, v0, v1, z0, z1, color, step=None, alpha=1.0, z1_at_v1=None, z0_at_v1=None, lw=0.3):
        """Box, optionally tiled (step) for better sorting. z0/z1 may vary linearly along v (sloped strips).
        Only the faces the viewer sees are drawn: top, west (-u) and north (+v)."""
        nu = max(1, int(np.ceil((u1 - u0) / step))) if step else 1
        nv = max(1, int(np.ceil((v1 - v0) / step))) if step else 1
        zt = lambda v: z1 if z1_at_v1 is None else z1 + (z1_at_v1 - z1) * (v - v0) / (v1 - v0)  # noqa: E731
        zb = lambda v: z0 if z0_at_v1 is None else z0 + (z0_at_v1 - z0) * (v - v0) / (v1 - v0)  # noqa: E731
        us, vs = np.linspace(u0, u1, nu + 1), np.linspace(v0, v1, nv + 1)
        kw = dict(facecolor=color, edgecolor="#333333", linewidth=lw, alpha=alpha)
        for a, b in zip(us[:-1], us[1:]):
            for c, e in zip(vs[:-1], vs[1:]):
                self.quad([(a, c, zt(c)), (b, c, zt(c)), (b, e, zt(e)), (a, e, zt(e))], **kw)   # top
                if a == u0:
                    self.quad([(a, c, zb(c)), (a, e, zb(e)), (a, e, zt(e)), (a, c, zt(c))], **kw)  # west
                if e == v1:
                    self.quad([(a, e, zb(e)), (b, e, zb(e)), (b, e, zt(e)), (a, e, zt(e))], **kw)  # north

    def draw(self, ax):
        for _, xy, kw in sorted(self.faces, key=lambda f: f[0]):
            ax.add_patch(Polygon(xy, closed=True, **kw))


def sheet_iso(d):
    fig, ax = plt.subplots(figsize=(16.5, 11.7))
    (ku0, ku1), (kv0, kv1) = d["kar_u"], d["kar_v"]
    (uu0, uu1), (uv0, uv1) = d["utv_u"], d["utv_v"]
    (tu0, tu1), (tv0, tv1) = d["tr_u"], d["tr_v"]
    gulv, uk, dim = d["gulv"], d["uk"], d["dim"]
    tz = d["terr_tr"]
    iso = Iso()
    # outer zone: slab on the terrain, the 1983 strips, the stone wall (open in E-G)
    iso.box(0.0, 17.4, d["mur_v"][1], d["kanal"], tz, tz + d["t_pl"], C_PLATE, step=1.2, lw=0.15)
    for st in d["vanger"]:
        iso.box(st["u"][0], st["u"][1], st["v"][0], st["v"][1], st["z_mur"][0], st["z_mur"][1], C_VANGE, step=1.0,
                z0_at_v1=st["z_kanal"][0], z1_at_v1=st["z_kanal"][1])
    iso.box(0.0, uu0, d["mur_v"][0], d["mur_v"][1], 0.5, d["mur_top"], C_MUR, step=1.0, lw=0.2)
    # main tank: slab, far walls high (south, east), near wall low (west) so the inside shows
    iso.box(ku0, ku1, kv0, kv1, uk, gulv, C_KAR, step=1.5, lw=0.15)
    iso.box(ku0, ku1, kv0 - 0.3, kv0, gulv, dim, C_KAR, step=1.5, alpha=0.6, lw=0.15)
    iso.box(ku1, ku1 + 0.3, kv0, uv1, gulv, dim, C_KAR, step=1.5, alpha=0.6, lw=0.15)
    iso.box(ku0 - 0.3, ku0, kv0, kv1, uk, gulv + 0.4, C_KAR, step=1.5, lw=0.15)
    # E-G extension (part of the main slab)
    iso.box(uu0, uu1, uv0, uv1, uk, gulv, C_UTV, step=1.0, lw=0.2)
    # stairwell: infill, slab, east wall high, west and north walls cut low; the joint wall in red
    iso.box(tu0, tu1, tv0, tv1, tz + d["t_pl"], uk, C_UTST, step=1.0, lw=0.2)
    iso.box(tu0, tu1, tv0, tv1, uk, gulv, C_TRAPP, step=1.0, lw=0.2)
    iso.box(tu1 - 0.25, tu1, tv0, tv1, gulv, dim, C_TRAPP, step=1.0, alpha=0.75, lw=0.2)
    iso.box(tu0, tu0 + 0.25, tv0, tv1, gulv, gulv + 0.5, C_TRAPP, step=1.0, lw=0.2)
    iso.box(tu0, tu1, tv1 - 0.25, tv1, gulv, gulv + 0.5, C_TRAPP, step=1.0, lw=0.2)
    iso.box(tu0, tu1, uv1, tv0, uk, dim, RED, step=1.0, alpha=0.55, lw=0.2)
    iso.draw(ax)
    # water levels beyond the canal edge
    for z, lab in [(d["hat"], "vannflate ved høyeste astr. tidevann +1,71\n(= gulvet i kjelleren og trapperommet)"),
                   (dim, "vannflate ved dim. vannstand +3,20\n(karet og trapperommet er tette hit)")]:
        pts = [proj(u, v, z)[:2] for u, v in [(-1, d["kanal"]), (18.4, d["kanal"]), (18.4, 35.5), (-1, 35.5)]]
        ax.add_patch(Polygon(pts, closed=True, facecolor=C_WATER, alpha=0.10, edgecolor=C_WATER, lw=0.6, ls="--"))
        x, y = proj(18.4, 35.5, z)[:2]
        ax.text(x - 0.5, y, lab, color=C_WATER, fontsize=8, va="center", ha="right")
    # labels with leaders
    def label(u, v, z, text, dx, dy, color="black"):
        x, y = proj(u, v, z)[:2]
        ax.annotate(text, xy=(x, y), xytext=(x + dx, y + dy), fontsize=9, color=color, ha="center",
                    arrowprops=dict(arrowstyle="-", color=color, lw=0.7))
    label(8, 10, gulv, "Hovedkaret innenfor muren\nplate 0,70 m som såle, gulv +1,70", 6, 5)
    label((uu0 + uu1) / 2, (uv0 + uv1) / 2, gulv, "Utvidelsen E–G\n(en del av hovedplata)", 4, 6.5)
    label((tu0 + tu1) / 2, (tv0 + tv1) / 2, gulv, "Trapperommet\neget kar til +3,20 (plate 0,70 m)", -6, 7)
    label((tu0 + tu1) / 2, tv1, (tz + d["t_pl"] + uk) / 2, "utstøping 0,1–0,7 m", -8, -1.5)
    label(14.0, (uv1 + tv0) / 2, dim, "skjøten og døra mellom\nkaret og trapperommet", -3, 3.5, RED)
    label(5, d["mur_v"][1], d["mur_top"], "Natursteinsmuren\n(demonteres i E–G)", -6, 3)
    label(6, 30, tz + d["t_pl"], "Plata i landkaret, 0,30 m på terrenget", -7, -4)
    for i, st in enumerate(d["vanger"]):
        label(sum(st["u"]) / 2, st["v"][1] - 0.5, st["z_kanal"][0], f"vange {'CDEF'[i]}", -1.5 - i * 0.6, -3 - i * 0.8, "#424242")
    x, y = proj(9, d["kanal"] + 1.5, -0.5)[:2]
    ax.text(x, y - 1.5, "Nidelva / kanalen", fontsize=10, style="italic", color=C_WATER, ha="center")
    x, y = proj(-1.5, 10, 1.0)[:2]
    ax.text(x, y - 1.2, "Fjordgata 32 (vest)", fontsize=9, style="italic", ha="center")
    x, y = proj(9, -1, 1.0)[:2]
    ax.text(x, y, "Fjordgata", fontsize=9, style="italic", ha="center")
    # north arrow
    x0, y0 = proj(-1, 2, 4.5)[:2]
    x1, y1 = proj(-1, 5, 4.5)[:2]
    ax.annotate("N", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="->"), fontsize=10, ha="center")
    ax.set_aspect("equal")
    ax.autoscale_view()
    ax.axis("off")
    fig.suptitle("Trappegangen mot nordøst – isometrisk skisse sett fra nordvest (Nidelva / Fjordgata 32). Høyden er overdrevet 2×.",
                 fontsize=12)
    fig.text(0.02, 0.03, "Hovedkaret (grå) står på plata som såle innenfor muren. Utvidelsen (lilla) er en del av samme plate og går forbi muren i akse E–G. "
             "Trapperommet (rosa) er et eget kar på utstøping (oransje) og plata i landkaret.\n"
             "Betongvangene fra 1983 (mørk grå) går under utvidelsen og trapperommet. De nærmeste veggene er kuttet lavt så innsiden synes. "
             f"Terrenget under trapperommet er satt til {kote(tz)} (AN56). Skisse, ikke til bygging.", fontsize=8)
    return fig


# ----------------------------------------------------------------------------- 2D sheets
def rect(ax, x0, x1, y0, y1, **kw):
    ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), **kw))


def sheet_riss(d):
    fig = plt.figure(figsize=(16.5, 11.7))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1], width_ratios=[1.35, 1], hspace=0.28, wspace=0.12)
    (ku0, ku1), (kv0, kv1) = d["kar_u"], d["kar_v"]
    (uu0, uu1), (uv0, uv1) = d["utv_u"], d["utv_v"]
    (tu0, tu1), (tv0, tv1) = d["tr_u"], d["tr_v"]
    gulv, uk, bunn, dim = d["gulv"], d["uk"], d["bunn"], d["dim"]
    us, vsn = d["u_snitt"], d["v_snitt"]

    # (a) plan from above: north (river) up, east right
    ax = fig.add_subplot(gs[:, 1])
    rect(ax, 0, 17.4, d["mur_v"][1], d["kanal"], facecolor=C_PLATE, alpha=0.4, edgecolor="none")
    for st in d["vanger"]:
        rect(ax, st["u"][0], st["u"][1], st["v"][0], st["v"][1], facecolor=C_VANGE, alpha=0.55, edgecolor="black", lw=0.4)
    rect(ax, ku0, ku1, kv0, kv1, facecolor=C_KAR, alpha=0.6, edgecolor="black")
    rect(ax, 0, uu0, d["mur_v"][0], d["mur_v"][1], facecolor=C_MUR, edgecolor="black", hatch="..")
    rect(ax, uu0, uu1, d["mur_v"][0], d["mur_v"][1], facecolor="none", edgecolor=RED, ls="--")
    rect(ax, uu0, uu1, uv0, uv1, facecolor=C_UTV, alpha=0.8, edgecolor="black")
    rect(ax, tu0, tu1, tv0, tv1, facecolor=C_TRAPP, alpha=0.9, edgecolor="black")
    rect(ax, tu0, tu1, d["rom1"][0], d["rom1"][1], facecolor="white", edgecolor="black", ls=":")
    ax.plot([-0.5, 18], [d["kanal"]] * 2, color=C_WATER, lw=2)
    ax.plot([us, us], [0, 33], color=RED, lw=1, ls="-.")
    ax.plot([-0.5, 18], [vsn, vsn], color=RED, lw=1, ls="-.")
    ax.text(us + 0.2, 0.6, "snitt 1", color=RED, fontsize=8)
    ax.text(0.1, vsn + 0.3, "snitt 2", color=RED, fontsize=8)
    for t, x, y in [("Hovedkaret", 6, 9), ("Utvidelsen E–G", (uu0 + uu1) / 2, (uv0 + uv1) / 2),
                    ("Trapperommet", (tu0 + tu1) / 2, (tv0 + tv1) / 2), ("Rom mot akse 1\n(ca. +3,0)", (tu0 + tu1) / 2, 30.6),
                    ("Natursteinsmuren", 5, 20.5), ("muren\ndemonteres", 14.7, 20.5), ("Plata i landkaret", 5.5, 27),
                    ("Nidelva", 9, 33.2), ("Fjordgata", 9, -0.9)]:
        ax.text(x, y, t, ha="center", va="center", fontsize=8)
    for name, u in d["akser_u"].items():
        ax.text(u, 34.2, name, ha="center", fontsize=7, color="#2e7d32")
    ax.text(-0.9, 16, "Fjordgata 32 (vest)", rotation=90, va="center", fontsize=8, style="italic")
    ax.text(18.3, 16, "Fjordgata 28 (øst)", rotation=90, va="center", fontsize=8, style="italic")
    ax.set_xlim(-1.2, 18.8)
    ax.set_ylim(-1.5, 34.8)
    ax.set_aspect("equal")
    ax.set_title("Plan ovenfra (nord opp)", fontsize=10)
    ax.set_xlabel("u (m)")
    ax.set_ylabel("v (m)")

    # (b) long section at u = us, seen from Fjordgata 32 (west): north (river) to the left
    ax = fig.add_subplot(gs[0, 0])
    X = lambda v: -v  # noqa: E731
    rect(ax, X(0), X(34), -4, -1.5, facecolor=C_LEIRE, alpha=0.6, edgecolor="none")
    vv = np.linspace(0, 34, 300)
    ax.fill_between([X(x) for x in vv], [-1.5] * len(vv), [min(terrain(d, x), 0.85) if x < kv1 else terrain(d, x) for x in vv],
                    color=C_FILL, alpha=0.8, lw=0)
    ax.text(X(5), -2.8, "leire (bløt til middels, ikke målt)", fontsize=7)
    ax.text(X(5), -0.6, "fyll", fontsize=7)
    ax.plot([X(x) for x in vv], [terrain(d, x) for x in vv], color="black", lw=0.6, ls=":")
    vF = d["vanger"][3]
    vvs = np.linspace(vF["v"][0], vF["v"][1], 50)
    ax.fill_between([X(x) for x in vvs], [strip_z(vF, x, 0) for x in vvs], [strip_z(vF, x, 1) for x in vvs], color=C_VANGE, alpha=0.8)
    vE = d["vanger"][2]
    vve = np.linspace(vE["v"][0], vE["v"][1], 50)
    ax.plot([X(x) for x in vve], [strip_z(vE, x, 1) for x in vve], color=RED, lw=1.2, ls="--")
    ax.text(X(21.0), 1.45, "topp vange E\n(bak snittet)", color=RED, fontsize=7, ha="center")
    rect(ax, X(d["mur_v"][1]), X(d["kanal"]), d["terr_tr"], d["terr_tr"] + d["t_pl"], facecolor=C_PLATE, edgecolor="black", lw=0.4)
    rect(ax, X(kv0), X(uv1), bunn, uk, facecolor="#fff59d", edgecolor="black", lw=0.3)
    rect(ax, X(kv0), X(kv1), uk, gulv, facecolor=C_KAR, edgecolor="black")
    rect(ax, X(uv0), X(uv1), uk, gulv, facecolor=C_UTV, edgecolor="black")
    rect(ax, X(d["mur_v"][0]), X(d["mur_v"][1]), gulv, d["mur_top"], facecolor="none", edgecolor=RED, ls="--")
    zt = d["terr_tr"] + d["t_pl"]
    rect(ax, X(tv0), X(tv1), zt, uk, facecolor=C_UTST, edgecolor="black", lw=0.4)
    rect(ax, X(tv0), X(tv1), uk, gulv, facecolor=C_TRAPP, edgecolor="black")
    for v0, v1 in [(uv1, tv0), (tv1 - 0.25, tv1)]:
        rect(ax, X(v0), X(v1), gulv, d["dekke"], facecolor=C_TRAPP, edgecolor="black", alpha=0.6)
    rect(ax, X(kv0 - 0.3), X(kv0), gulv, d["dekke"], facecolor=C_KAR, edgecolor="black", alpha=0.6)
    for z, lab in [(d["mhv"], "middel høyvann +0,86"), (d["hat"], "høyeste astr. tidevann +1,71"), (dim, "dim. vannstand +3,20")]:
        ax.plot([X(34), X(0)], [z, z], color=C_WATER, lw=0.6, ls="--")
        ax.text(X(0.3), z + 0.05, lab, color=C_WATER, fontsize=7, ha="right")
    for t, x, y in [("hovedkaret", 10, 1.35), ("utvidelsen", 21.7, 1.35), ("trapperommet", 26.8, 1.35),
                    ("utstøping", 26.8, 0.82), ("plata i landkaret", 31, 0.5), ("muren\ndemonteres", 20.5, 2.4),
                    ("vange F", 30.0, 0.3)]:
        ax.text(X(x), y, t, ha="center", va="center", fontsize=7)
    ax.set_xlim(X(34), X(0))
    ax.set_ylim(-4, 4.8)
    ax.set_xticks([X(v) for v in d["akser_v"].values()])
    ax.set_xticklabels([f"akse {k}" for k in d["akser_v"]], fontsize=7)
    ax.set_ylabel("kote (m)")
    ax.set_title(f"Snitt 1 langs (u = {us:.2f}), sett fra Fjordgata 32 (vest). Nidelva til venstre, Fjordgata til høyre", fontsize=10)

    # (c) cross section at v = vsn, seen from Nidelva (north): east (Fjordgata 28) to the left
    ax = fig.add_subplot(gs[1, 0])
    X = lambda u: -u  # noqa: E731
    tz = d["terr_tr"]
    rect(ax, X(-1), X(18.4), -4, -1.5, facecolor=C_LEIRE, alpha=0.6, edgecolor="none")
    rect(ax, X(-1), X(18.4), -1.5, tz, facecolor=C_FILL, alpha=0.8, edgecolor="none")
    rect(ax, X(0), X(17.4), tz, tz + d["t_pl"], facecolor=C_PLATE, edgecolor="black", lw=0.4)
    for i, st in enumerate(d["vanger"]):
        if st["v"][0] <= vsn <= st["v"][1]:
            rect(ax, X(st["u"][0]), X(st["u"][1]), strip_z(st, vsn, 0), strip_z(st, vsn, 1), facecolor=C_VANGE, edgecolor="black")
            ax.text(X(sum(st["u"]) / 2), strip_z(st, vsn, 0) - 0.25, f"vange {'CDEF'[i]}", ha="center", fontsize=7)
    zt = d["terr_tr"] + d["t_pl"]
    rect(ax, X(tu0), X(tu1), zt, uk, facecolor=C_UTST, edgecolor="black", lw=0.4)
    rect(ax, X(tu0), X(tu1), uk, gulv, facecolor=C_TRAPP, edgecolor="black")
    for u0, u1 in [(tu0, tu0 + 0.25), (tu1 - 0.25, tu1)]:
        rect(ax, X(u0), X(u1), gulv, d["dekke"], facecolor=C_TRAPP, edgecolor="black", alpha=0.6)
    for z, lab in [(d["mhv"], "+0,86"), (d["hat"], "+1,71"), (dim, "+3,20")]:
        ax.plot([X(18.4), X(-1)], [z, z], color=C_WATER, lw=0.6, ls="--")
        ax.text(X(-0.9), z + 0.05, lab, color=C_WATER, fontsize=7, ha="right")
    ax.text(X((tu0 + tu1) / 2), 1.35, "trapperommet (plate 0,70)", ha="center", fontsize=7)
    ax.text(X((tu0 + tu1) / 2), (zt + uk) / 2, "utstøping", ha="center", fontsize=7)
    ax.text(X(6), tz + 0.6, "krypkjelleren (landkaret)", ha="center", fontsize=7)
    ax.set_xlim(X(18.4), X(-1))
    ax.set_ylim(-4, 4.8)
    ax.set_xticks([X(u) for u in d["akser_u"].values()])
    ax.set_xticklabels([f"akse {k}" for k in d["akser_u"]], fontsize=7)
    ax.set_ylabel("kote (m)")
    ax.set_title(f"Snitt 2 tvers (v = {vsn:.2f}), sett fra Nidelva (nord). Fjordgata 28 til venstre, Fjordgata 32 til høyre", fontsize=10)
    fig.suptitle("Trappegangen mot nordøst – plan og snitt (skisse, høyden overdrevet i snittene)", fontsize=12)
    return fig


def sheet_problem(d):
    fig = plt.figure(figsize=(16.5, 11.7))
    gs = fig.add_gridspec(2, 5, height_ratios=[1.15, 1], hspace=0.35, wspace=0.25)
    r = d["res"]["setning"]
    ax = fig.add_subplot(gs[0, :])
    names = list(d["pts"])
    vs = [d["pts"][n][1] for n in names]
    for key, lab, col in [(None, "med trapperommet slik det er beskrevet (ca. 39 kPa egenvekt)", RED),
                          ("uten_trapperommet", "uten den lokale lasten fra trapperommet", "#2e7d32")]:
        src = r if key is None else r[key]
        lo = [-src["punkter"]["faktisk"][n]["min_mm"] for n in names]
        hi = [-src["punkter"]["faktisk"][n]["maks_mm"] for n in names]
        ax.fill_between([-v for v in vs], lo, hi, color=col, alpha=0.18)
        ax.plot([-v for v in vs], lo, color=col, lw=1.5, marker="o", label=lab + " – minst (stivere leire, 5 MPa)")
        ax.plot([-v for v in vs], hi, color=col, lw=1.5, ls="--", marker="o", label=lab + " – mest (bløt leire, 2 MPa)")
        for v, a, b in zip(vs, lo, hi):
            ax.text(-v, b - 6, f"{-a}–{-b} mm", color=col, ha="center", fontsize=7)
    (uv0, uv1), (tv0, tv1) = d["utv_v"], d["tr_v"]
    for x0, x1, lab, col in [(d["kar_v"][0], d["kar_v"][1], "hovedkaret", C_KAR), (uv0, uv1, "utvidelsen", C_UTV), (tv0, tv1, "trapperommet", C_TRAPP)]:
        rect(ax, -x1, -max(x0, 17.5), 8, 18, facecolor=col, edgecolor="black")
        ax.text(-(max(x0, 17.5) + x1) / 2, 13, lab, ha="center", va="center", fontsize=8)
    ax.axvline(-23.92, color="black", lw=1)
    ax.text(-23.75, -8, "skjøten / døra", ha="left", va="top", fontsize=8, color=RED)
    ax.axhline(0, color="black", lw=0.5)
    ax.set_xlim(-30.5, -17.5)
    ax.set_ylim(-175, 22)
    ax.set_xticks([-v for v in vs])
    ax.set_xticklabels([n.replace(" (innenfor)", "").replace("utvidelsen ved veggen mot trapperommet", "\n\nutvidelsen ved veggen") for n in names], fontsize=7)
    ax.set_ylabel("setning (mm, faktisk last)")
    ax.legend(fontsize=8, loc="lower left")
    f = r["forskjeller"]["karet ved muren (innenfor) → trapperommet ved døra"]["faktisk"]
    f0 = r["uten_trapperommet"]["forskjeller"]["karet ved muren (innenfor) → trapperommet ved døra"]["faktisk"]
    ax.set_title(f"Setning langs snitt 1 (sett fra vest, Nidelva til venstre). Fra karet ved muren til trapperommet ved døra: "
                 f"{f['forskjell_mm'][0]}–{f['forskjell_mm'][1]} mm ({f['helning']}) med trapperommet, "
                 f"{f0['forskjell_mm'][0]}–{f0['forskjell_mm'][1]} mm ({f0['helning']}) uten", fontsize=10)

    alts = [
        ("A. Bevegelsesfuge", "Vanntett fuge mellom karet og\ntrapperommet tar 1–6 cm.",
         "Utvidelsen dras fortsatt med\n(13–45 mm over 4,7 m).\nFuge under vann er sårbar."),
        ("B. Lettere trapperom", "Karplate ca. 0,5 m (det oppdriften\nkrever) og lettfyll i stedet\nfor utstøping.",
         "Halverer tilleggslasten\n(ca. 1/170). Neppe nok alene."),
        ("C. Trapperommet utenfor karet", "Vanntett dør/flomluke i veggen\nmot kjelleren. Lett trapperom.",
         "Gulvet +1,70 er på høyeste\ntidevann: rommet blir vått.\nDøra må holde 1,5 m vann."),
        ("D. Forbelastning", "Støp trapperommet først, la det\nsette seg, lukk skjøten etterpå.",
         "Ukjent hvor lang tid leira\ntrenger. Framdriften usikker."),
        ("E. Peler", "Trapperommet på peler\nned i fastere grunn.",
         "Ikke påvist berg til −15,7.\nBoring gjennom kulturlag\n(Riksantikvaren). Dyrt."),
    ]
    for i, (title, idea, problem) in enumerate(alts):
        ax = fig.add_subplot(gs[1, i])
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")
        rect(ax, 0.3, 4.6, 4.0, 5.0, facecolor=C_UTV, edgecolor="black")
        rect(ax, 0.3, 4.6, 5.0, 6.8, facecolor="white", edgecolor="black", lw=0.5)
        heavy = i in (0, 3, 4)
        rect(ax, 5.0, 9.7, 3.4 if heavy else 4.0, 5.0, facecolor=C_UTST if heavy else "#ffe0b2", edgecolor="black")
        rect(ax, 5.0, 9.7, 5.0, 6.8, facecolor=C_TRAPP if i != 2 else "#e3f2fd", edgecolor="black", lw=0.5)
        ax.text(2.45, 5.9, "karet", ha="center", fontsize=7)
        ax.text(7.35, 5.9, "trapperom", ha="center", fontsize=7)
        if i == 0:
            ax.plot([4.8, 4.8], [3.4, 6.8], color="#2e7d32", lw=3)
            ax.text(4.8, 7.1, "fuge", ha="center", color="#2e7d32", fontsize=7)
        if i == 1:
            ax.text(7.35, 4.2, "lettfyll", ha="center", fontsize=7)
        if i == 2:
            ax.plot([4.8, 4.8], [5.0, 6.8], color=RED, lw=3)
            ax.text(4.8, 7.1, "flomdør", ha="center", color=RED, fontsize=7)
            ax.plot([5.0, 9.7], [5.3, 5.3], color=C_WATER, lw=1.5)
            ax.text(7.35, 5.45, "vann ved flo", ha="center", color=C_WATER, fontsize=6)
        if i == 3:
            ax.annotate("", xy=(7.35, 2.6), xytext=(7.35, 3.3), arrowprops=dict(arrowstyle="->", color=RED))
            ax.text(7.35, 2.2, "venter på setning", ha="center", color=RED, fontsize=6)
        if i == 4:
            for x in (5.6, 7.35, 9.1):
                ax.plot([x, x], [0.5, 3.4], color="black", lw=2)
        ax.text(5, 9.6, title, ha="center", fontsize=9, weight="bold")
        ax.text(5, 8.9, idea, ha="center", va="top", fontsize=7)
        ax.text(5, 1.9 if i != 4 else 0.1, problem, ha="center", va="top", fontsize=7, color=RED)
    fig.suptitle("Problemet: trapperommet setter seg mer enn karet – og alternativene (skisse)", fontsize=12)
    fig.text(0.02, 0.015, "Setningene er regnet med scripts/kjeller_trappegang.py (samme metode som kjeller_setning.py). "
             "Leira er ikke målt (2–5 MPa). Trykksonderingen kan endre tallene, men forholdet mellom alternativene står. Anbefaling: B og A sammen.",
             fontsize=8)
    return fig


def main() -> int:
    d = data()
    for stem, fn in (("trappegang_iso", sheet_iso), ("trappegang_riss", sheet_riss), ("trappegang_problem", sheet_problem)):
        fig = fn(d)
        for p in save_figure(fig, BER / stem):
            print(f"wrote {p}")
        plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
