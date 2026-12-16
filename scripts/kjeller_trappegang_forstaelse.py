# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy", "pillow"]
# ///
"""
The project's reading of the stairwell towards the north-east, drawn on top of the architect's plan E-16,
for the owner to comment on (Fjordgata 30, T197.77).

One sheet: E-16 (plan -1, SAAHA) cut out around the stairwell with the project's interpretation on top
(which floor areas are at +1.70 and about +3.0, the flights and their direction, doors), a long section
and a cross section, and a numbered list of the reading with the source of each point, for confirmation. All
points are read from E-16, E-17 and E-25 (storey levels and drawing conventions), revised 2026-12-15.
The architect's PNG is in git (tegninger/); the axes are placed with the calibration in
tegninger_grunnlag.json (underlag: axis 9 and axis A read from the vector PDF, px per m at 96 dpi).

Output: prosjektering/kjeller/beregninger/trappegang_forstaelse.svg/.png (not in git).

Usage (from the project root):
    uv run scripts/kjeller_trappegang_forstaelse.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_io import save_figure  # noqa: E402

KJ = Path("prosjektering/kjeller")
E16 = Path("tegninger/2026-09-24_E-16_plan_minus_1_etasje_planlagt.png")
E16_DPI = 200  # A3 (420 mm) at 3308 px

GREEN, ORANGE, RED, BLUE, GREY = "#2e7d32", "#ef6c00", "#c0392b", "#1f5fa8", "#757575"

# The project's reading of E-16 (u from axis A, v from axis 9), measured on the plan.
ROOM_U, ROOM_V = (12.09, 17.35), (24.12, 29.40)       # stairwell, inside walls (V-04)
DOOR_KJ = (13.7, 15.1)                                 # door to the basement, in the wall at v 24.12
FLIGHT_U, FLIGHT_V = (13.30, 14.55), (25.90, 27.44)    # lower flight: start (circle) at v 25.90, 6 treads
TREADS = 6
EDGE_V = 27.44                                         # thin line across the plan at the top of the flight
ENTRY_V = (29.40, 31.90)                               # room towards axis 1 with the entrance from the quay
DOOR_ENTRY = (13.35, 14.05)                            # door between the entrance room and the stairwell
UPPER_START = (14.80, 28.50)                           # circle of the upper (L-shaped) flight
LEVELS = {"kjeller": 1.70, "oppe": 3.0, "1. etasje": 4.9}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def plan_transform():
    t = load(KJ / "tegninger/tegninger_grunnlag.json")["underlag"]
    k = E16_DPI / 96.0
    x9, ya, ppm = t["akse9_x96"] * k, t["akseA_y96"] * k, t["px96_pr_m"] * k
    return lambda u, v: (x9 - v * ppm, ya - u * ppm), ppm


def label(ax, xy, text, xytext, color="black", fs=8):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=color, lw=0.8),
                arrowprops=dict(arrowstyle="-", color=color, lw=0.8))


def qmark(ax, xy, n, fs=11):
    ax.text(*xy, f"?{n}", fontsize=fs, weight="bold", color="white", ha="center", va="center",
            bbox=dict(boxstyle="circle,pad=0.25", fc=RED, ec=RED))


def panel_plan(ax):
    P, ppm = plan_transform()
    img = Image.open(E16).convert("RGB")
    x0, y0 = P(18.6, 32.6)
    x1, y1 = P(10.4, 21.0)
    crop = img.crop((int(x0), int(y0), int(x1), int(y1)))
    ax.imshow(crop, extent=(x0, x1, y1, y0), alpha=0.55)

    def rect(u0, u1, v0, v1, **kw):
        pts = [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]
        ax.add_patch(Polygon(pts, closed=True, **kw))

    # read from the plan: the south part, from the basement door to the top of the lower flight, at +1.70.
    # Drawing convention: a change of level is always drawn as an edge line; there is none here, and the
    # only stair in this part (the lower flight) goes up towards the river.
    rect(ROOM_U[0], ROOM_U[1], ROOM_V[0], EDGE_V, facecolor=GREEN, alpha=0.30, edgecolor=GREEN, lw=1.5)
    # inferred: the north platform at about +3.0
    rect(ROOM_U[0], ROOM_U[1], EDGE_V, ROOM_V[1], facecolor=ORANGE, alpha=0.25, edgecolor=ORANGE, lw=1.5)
    rect(ROOM_U[0], ROOM_U[1], ENTRY_V[0], ENTRY_V[1], facecolor=ORANGE, alpha=0.18, edgecolor=ORANGE, lw=1.0)
    # lower flight: arrow up, from the circle towards the river
    a, b = P(sum(FLIGHT_U) / 2, FLIGHT_V[0]), P(sum(FLIGHT_U) / 2, FLIGHT_V[1])
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=22, color=GREEN, lw=2.5))
    # upper flight: from its circle on the platform, up to 1st floor (above the cut)
    a = P(*UPPER_START[::-1][::-1]) if False else P(UPPER_START[0], UPPER_START[1])
    b = P(16.2, 25.95)
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=18, color=ORANGE, lw=2, ls="--",
                                 connectionstyle="angle,angleA=-90,angleB=180"))
    # doors
    ax.add_patch(FancyArrowPatch(P(sum(DOOR_KJ) / 2, 22.9), P(sum(DOOR_KJ) / 2, 24.6), arrowstyle="<|-|>",
                                 mutation_scale=14, color=BLUE, lw=1.5))
    ax.add_patch(FancyArrowPatch(P(sum(DOOR_ENTRY) / 2, 30.0), P(sum(DOOR_ENTRY) / 2, 28.9), arrowstyle="<|-|>",
                                 mutation_scale=14, color=BLUE, lw=1.5))
    # the thin line at the top of the flight (level edge?)
    ax.plot([P(ROOM_U[0], EDGE_V)[0]] * 2, [P(ROOM_U[0], EDGE_V)[1], P(ROOM_U[1], EDGE_V)[1]], color=ORANGE, lw=2.0)

    label(ax, P(16.3, 24.9), "LEST AV PLANEN:\ngulv +1,70 i hele\nden sørlige delen", P(10.95, 22.75), GREEN)
    label(ax, P(sum(FLIGHT_U) / 2, 26.7), "LEST: nedre trapp\n6 inntrinn / 7 opptrinn\nopp mot Nidelva", P(10.95, 26.05), GREEN)
    label(ax, P(15.5, 28.6), "LEST: platå +3,0\n(E-25 «Krypkjeller 3,0»;\n7 opptrinn fra +1,70)", P(18.0, 30.9), ORANGE)
    label(ax, P(16.0, 26.6), "øvre trapp (L) opp\ntil 1. etasje +4,9", P(18.1, 27.3), ORANGE)
    label(ax, P(sum(DOOR_KJ) / 2, 23.4), "dør til kjelleren\n(kjelleren +1,70)", P(18.1, 22.6), BLUE)
    label(ax, P(sum(DOOR_ENTRY) / 2, 30.6), "inngangsrommet +3,0\n(inngang fra brygga)", P(11.0, 31.8), BLUE)
    for name, v in (("akse 1", 31.7), ("akse 2", 27.2), ("akse 3", 23.7)):
        x, y = P(18.55, v)
        ax.text(x, y, name, fontsize=7, ha="center", va="bottom", color="#2e7d32")
    ax.set_xlim(x0, x1)
    ax.set_ylim(y1, y0)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Plan −1 (E-16, SAAHA) med prosjektets tolkning oppå.  Nidelva til venstre, Fjordgata 28 øverst", fontsize=10)


def panel_long(ax):
    """Long section through the lower flight (u = 13.9), seen from Fjordgata 32 (west): Nidelva to the left."""
    X = lambda v: -v  # noqa: E731
    k, op, e1 = LEVELS["kjeller"], LEVELS["oppe"], LEVELS["1. etasje"]
    floor = dict(facecolor="#cfd8dc", edgecolor="black", lw=0.6)
    ax.add_patch(Rectangle((X(24.12), k - 0.7), X(19.45) - X(24.12), 0.7, **floor))       # basement extension
    ax.add_patch(Rectangle((X(EDGE_V), k - 0.7), X(24.12) - X(EDGE_V), 0.7, facecolor="#a5d6a7", edgecolor=GREEN, lw=1.2))
    # solid concrete under the platform and under the lower flight, part of the tank (owner 2026-12-15):
    # no void below +3.0 that the water can reach at spring tide
    conc = dict(facecolor="#bdbdbd", edgecolor="black", lw=0.8, hatch="..")
    ax.add_patch(Rectangle((X(ROOM_V[1]), k - 0.7), X(EDGE_V) - X(ROOM_V[1]), op - k + 0.7, **conc))
    ax.plot([X(ROOM_V[1]), X(EDGE_V)], [op, op], color=ORANGE, lw=3)
    ax.add_patch(Rectangle((X(ENTRY_V[1]), op - 0.3), X(ROOM_V[1]) - X(ENTRY_V[1]), 0.3, facecolor="#ffcc80", edgecolor=ORANGE, lw=1.2))
    # lower flight: 7 risers, cast on concrete
    rise, run = (op - k) / (TREADS + 1), (FLIGHT_V[1] - FLIGHT_V[0]) / TREADS
    xs, zs = [X(FLIGHT_V[0])], [k]
    for i in range(TREADS + 1):
        z = k + rise * (i + 1)
        v = FLIGHT_V[0] + run * i
        xs += [X(v), X(min(v + run, FLIGHT_V[1]))]
        zs += [z, z]
    ax.add_patch(Polygon(list(zip(xs, zs)) + [(X(FLIGHT_V[1]), k)], closed=True, **conc))
    ax.plot(xs, zs, color=GREEN, lw=2)
    ax.text(X(28.4), 1.9, "betong\n(en del av karet)", fontsize=7, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.8))
    ax.text(X(30.65), op - 0.7, "krypkjeller under\n(utenfor karet)", fontsize=6.5, ha="center", va="center", color=GREY)
    qmark(ax, (X(ROOM_V[1]) - 0.45, 3.55), 1, fs=9)
    # walls and doors
    for v, z0, lab in ((24.12, k, "dør til\nkjelleren"), (ROOM_V[1], op, "dør til\ninngangs-\nrommet")):
        top = z0 + 2.1                     # door opening about 2.1 m high, wall only above it
        if top < e1:
            ax.add_patch(Rectangle((X(v) - 0.1, top), 0.2, e1 - top, facecolor="#424242"))
        ax.plot([X(v)] * 2, [z0, min(top, e1)], color="#424242", lw=0.8, ls=":")
        ax.text(X(v) + 0.15, z0 + 0.9, lab, fontsize=7, ha="left")
    ax.add_patch(Rectangle((X(33.0), e1), X(19.45) - X(33.0), 0.25, facecolor="#9e9e9e"))
    ax.plot([X(ROOM_V[1]), X(FLIGHT_V[0])], [op, e1], color=ORANGE, lw=1.5, ls="--")
    ax.text(X(27.6), 4.05, "øvre trapp (skjematisk)", color=ORANGE, fontsize=7, rotation=28)
    for z, lab, xx, ha in ((k, "+1,70 kjeller", 19.6, "right"), (op, "+3,0 krypkjeller (E-25)", 19.6, "right"),
                           (e1, "+4,9 1. etasje", 19.6, "right"), (3.2, "+3,20 dim. vannstand", 33.1, "left")):
        ax.axhline(z, color=BLUE if z == 3.2 else GREY, lw=0.5, ls="--")
        ax.text(X(xx), z + 0.05, lab, fontsize=7, color=BLUE if z == 3.2 else GREY, ha=ha)
    ax.text(X(21.8), k + 0.3, "utvidelsen (karet)", fontsize=7, ha="center")
    ax.text(X(25.0), k + 0.3, "+1,70", fontsize=8, color=GREEN, ha="center", weight="bold")
    ax.text(X(28.4), op + 0.15, "platå +3,0", fontsize=8, color=ORANGE, ha="center", va="bottom", weight="bold")
    ax.text(X(30.65), op - 0.15, "inngangsrom", fontsize=7, ha="center", va="center", color="black")
    ax.text(X(32.6), op + 0.6, "brygga /\nNidelva", fontsize=7, ha="center", style="italic")
    ax.set_xlim(X(33.2), X(19.3))
    ax.set_ylim(0.6, 5.5)
    ax.set_xticks([X(v) for v in (31.7, 27.2, 23.7)])
    ax.set_xticklabels(["akse 1", "akse 2", "akse 3"], fontsize=7)
    ax.set_ylabel("kote (m)", fontsize=8)
    ax.set_title("Snitt langs gjennom nedre trapp (u ≈ 13,9), sett fra Fjordgata 32. Nidelva til venstre", fontsize=9)


def panel_cross(ax):
    """Cross section through the lower flight (v = 26.7), seen from Nidelva: Fjordgata 28 to the left."""
    X = lambda u: -u  # noqa: E731
    k, op = LEVELS["kjeller"], LEVELS["oppe"]
    z_flight = k + (op - k) * (26.7 - FLIGHT_V[0]) / (FLIGHT_V[1] - FLIGHT_V[0])
    ax.add_patch(Rectangle((X(ROOM_U[1]), k - 0.4), ROOM_U[1] - ROOM_U[0], 0.4, facecolor="#a5d6a7", edgecolor=GREEN, lw=1.0))
    ax.add_patch(Rectangle((X(FLIGHT_U[1]), k), FLIGHT_U[1] - FLIGHT_U[0], z_flight - k, facecolor="#a5d6a7", edgecolor=GREEN, zorder=3))
    ax.text(X(sum(FLIGHT_U) / 2), (k + z_flight) / 2, "trapp", fontsize=7, ha="center", zorder=4)
    for u in ROOM_U:
        ax.add_patch(Rectangle((X(u) - 0.1, k), 0.2, 3.2, facecolor="#424242"))
    # the platform behind the section (north of v 27.44), seen in elevation
    ax.add_patch(Rectangle((X(ROOM_U[1]), k), ROOM_U[1] - ROOM_U[0], op - k, facecolor="#e0e0e0", edgecolor="black", lw=0.6, hatch="..", zorder=1))
    ax.plot([X(ROOM_U[1]), X(ROOM_U[0])], [op, op], color=ORANGE, lw=3)
    ax.text(X(16.9), op - 0.25, "betongen under platået, bak snittet (topp +3,0)", fontsize=7, ha="left", va="top",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))
    ax.text(X(17.1), k + 0.15, "gulv +1,70 i hele bredden (foran betongen)", fontsize=8, color=GREEN, ha="left", weight="bold", zorder=4,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))
    ax.axhline(k, color=GREY, lw=0.5, ls="--")
    ax.axhline(op, color=GREY, lw=0.5, ls="--")
    ax.text(X(ROOM_U[1]) - 0.3, k, "+1,70", fontsize=7, ha="right", va="center", color=GREY)
    ax.text(X(ROOM_U[1]) - 0.3, op, "+3,0", fontsize=7, ha="right", va="center", color=GREY)
    ax.text(X(ROOM_U[1]) + 0.1, 0.9, "Fjordgata 28", fontsize=7, style="italic")
    ax.text(X(ROOM_U[0]) - 0.1, 0.9, "Fjordgata 32", fontsize=7, style="italic", ha="right")
    ax.set_xlim(X(ROOM_U[1]) - 1.5, X(ROOM_U[0]) + 1.0)
    ax.set_ylim(0.6, 5.4)
    ax.set_xticks([])
    ax.set_ylabel("kote (m)", fontsize=8)
    ax.set_title("Snitt tvers gjennom nedre trapp (v ≈ 26,7), sett fra Nidelva", fontsize=9)


def main() -> int:
    fig = plt.figure(figsize=(16.5, 11.7))
    gs = fig.add_gridspec(3, 2, width_ratios=[1.25, 1], height_ratios=[1, 1, 0.62], hspace=0.32, wspace=0.08)
    panel_plan(fig.add_subplot(gs[0:2, 0]))
    panel_long(fig.add_subplot(gs[0, 1]))
    panel_cross(fig.add_subplot(gs[1, 1]))
    ax = fig.add_subplot(gs[2, :])
    ax.axis("off")
    q = [
        "1  Fra kjellerdøra (v 24,12) til toppen av den nedre trappa (v ca. 27,44) ligger gulvet på +1,70 i hele bredden.  Kilde: E-16 – ingen kantlinje i denne delen",
        "    (et nivåsprang tegnes alltid som en strek), og den eneste trappa her går opp mot platået. Kjelleren er «−1. etasje 1,7» på E-25.",
        "2  Platået mot Nidelva (v ca. 27,44–29,40) ligger på +3,0.  Kilde: E-25, etasjekoten «Krypkjeller 3,0» (gjelder hele krypkjellernivået, som «−1. etasje 1,7»);",
        "    den nedre trappa har 7 opptrinn = 1,30 m fra +1,70.",
        "3  Inngangsrommet mot akse 1, med inngang fra brygga, ligger også på +3,0.  Kilde: E-16 – bare en dør mellom platået og inngangsrommet, ingen trapp eller kantlinje.",
        "4  Kanten mellom +1,70 og platået går tvers over rommet ved toppen av den nedre trappa (oransje strek).  Kilde: trappa selv, og streken på E-16. At streken fortsetter",
        "    gjennom krypkjelleren (+3,0 på begge sider), betyr bare at den der er noe annet (bjelke eller dekkekant over).",
        "5  Den øvre trappa går fra platået (+3,0) opp til 1. etasje (+4,9).  Kilde: E-16 og E-17 (startsirkel på platået, kommer opp i 1. etasje).",
        "6  Under platået og under den nedre trappa er det massiv betong fra karplata og opp, en del av karet. Ingen hulrom der vannet kan komme inn.  Kilde: byggherren 2026-12-15.",
        "?1 Platået (+3,0) ligger under dimensjonerende vannstand (+3,20), og inngangsrommet har dør til brygga på samme nivå. Hvor er karet tett til +3,20:",
        "    terskel eller flomdør i døra mellom platået og inngangsrommet, i døra ut mot brygga, eller noe annet? Tegningene viser det ikke.",
    ]
    ax.text(0.0, 1.0, "Prosjektets forståelse – til bekreftelse. Kommenter på arket eller i chatten hvis noe er feil.", fontsize=11, weight="bold", va="top")
    for i, line in enumerate(q):
        ax.text(0.0, 0.86 - i * 0.087, line, fontsize=8.3, va="top", color=RED if line.startswith("?") or (i and q[i - 1].startswith("?")) else "black")
    ax.text(0.0, -0.16, "Farger: GRØNT = +1,70 (kjellernivå).  ORANSJE = +3,0 (krypkjellernivå).  GRÅTT prikket = betong.  RØDT = spørsmål.  "
            "Grunnlaget har hatt hele trapperommet på +1,70 (V-04, AN54). Det rettes når dette er bekreftet.", fontsize=8.3, va="top", color="#333333")
    fig.suptitle("Trapperommet mot nordøst – slik prosjektet forstår tegningene (til bekreftelse, revidert 2026-12-15). Ikke regnet på før dette er bekreftet.",
                 fontsize=12, weight="bold")
    for p in save_figure(fig, KJ / "beregninger" / "trappegang_forstaelse"):
        print(f"wrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
