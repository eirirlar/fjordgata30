# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "matplotlib"]
# ///
"""
Compare shapes of the shear keys under the basement slab (Fjordgata 30, T197.61): sliding resistance at storm surge,
resistance against the tank being lifted, volumes (concrete, excavation below the pit bottom) and the width where the
XPS lies.

Sliding: the result of sliding() in kjeller_beregninger.py for 11 keys of 0.5 m (rectangular) gives the normal force N
and the driving force for each state. For each shape the two mechanisms are recomputed:
  (a) block through the key tips: the same for all shapes (the tips are at the same depth)
  (b) base friction + passive resistance on the face towards the canal. Coulomb passive pressure for an inclined face
      without wall friction; the force is normal to the face, so an inclined face (V) also lifts the slab (reduces N),
      and an overhang (dovetail) presses it down.
Uplift: when the slab is lifted, the soil around a key has only its own submerged weight. Vertical faces give friction,
an overhang carries a soil prism; faces with soil below them separate.

Inputs: prosjektering/kjeller/beregninger/tannformer.json (and inndata.json).
Outputs: tannformer_resultat.json and tannformer.png/.svg in the same folder.

Usage (from the project root):
    uv run scripts/kjeller_tannformer.py
"""
from __future__ import annotations

import json
import math
import textwrap
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import kjeller_beregninger as kb  # noqa: E402

DATA = Path("prosjektering/kjeller/beregninger/tannformer.json")


def v(d, k):
    return d[k]["v"]


def poly_area(p):
    p = np.asarray(p, float)
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))


def clip_below(p, zc):
    """Part of the polygon below z = zc (Sutherland-Hodgman against one horizontal line)."""
    out = []
    n = len(p)
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]
        ina, inb = a[1] <= zc, b[1] <= zc
        if ina:
            out.append(a)
        if ina != inb:
            t = (zc - a[1]) / (b[1] - a[1])
            out.append((a[0] + t * (b[0] - a[0]), zc))
    return out


def width_at(p, z):
    xs = []
    n = len(p)
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]
        if (a[1] - z) * (b[1] - z) <= 0 and a[1] != b[1]:
            t = (z - a[1]) / (b[1] - a[1])
            xs.append(a[0] + t * (b[0] - a[0]))
    return max(xs) - min(xs) if len(xs) >= 2 else 0.0


def kp_coulomb(phi, theta, delta=0.0):
    """Coulomb passive coefficient for a face inclined theta from vertical (positive: soil above the face), level ground."""
    num = math.cos(phi + theta) ** 2
    den = math.cos(theta) ** 2 * math.cos(delta - theta) * (
        1 - math.sqrt(math.sin(phi + delta) * math.sin(phi) / (math.cos(delta - theta) * math.cos(theta)))) ** 2
    return num / den


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = json.loads(DATA.read_text(encoding="utf-8"))
    inn = json.loads(DATA.with_name("inndata.json").read_text(encoding="utf-8"))
    sl = kb.sliding(inn, "B")
    g = inn["glidning"]
    phi = math.radians(g["phi_grader"]["v"])
    gs = g["gamma_jord_neddykket"]["v"]
    gw = inn["laster"]["gamma_vann"]["v"]
    gc = inn["laster"]["gamma_betong"]["v"]
    area = inn["geometri"]["areal_plate_m2"]["v"]
    n, L, dk = v(d, "antall"), v(d, "lengde_m"), v(d, "dybde_under_bunn_m")
    lag, tx = v(d, "lag_under_plata_m"), v(d, "xps_t_m")
    G = v(d, "glidning")
    lo = v(d, "loft")
    gM = g["gamma_M_friksjon"]["v"]
    phid = math.atan(math.tan(phi) / gM)
    delta = math.radians(G["veggfriksjon_grader"])

    shapes = {}
    for name, sh in v(d, "former").items():
        p = [tuple(x) for x in sh["polygon"]]
        # canal-side face: from the last vertex to the first (top, canal side). Positive angle: the bottom lies towards
        # Fjordgata (soil below the face, as in a V); negative: the bottom lies towards the canal (soil above, dovetail).
        xb, zb_ = p[-1]
        th = math.atan2(xb - p[0][0], p[0][1] - zb_)
        th_c = -th                                       # Coulomb sign used in kp_coulomb (positive: soil above the face)
        shapes[name] = {
            "utforelse": sh.get("utforelse", ""),
            "betong_m3": round(n * L * poly_area(p), 1),
            "graving_under_bunn_m3": round(n * L * poly_area(clip_below(p, -lag)), 1),
            "bredde_ved_xps_m": round(width_at(p, -tx / 2), 2),
            "bredde_under_plata_m": round(width_at(p, -1e-6), 2),
            "vinkel_mot_kanalen_grader": round(math.degrees(th), 1),
            "Kp": round(kp_coulomb(phi, th_c, delta), 2),
            "glidning": {},
        }
        # sliding, per state and traffic load, with the weight variant and assumptions of the recommendation
        for stn in G["tilstander"]:
            st = next(x for x in sl["tilstander"] if x["tilstand"] == stn)
            for q in ("q=10", "q=20"):
                # placed keys (tenner_plassert, T197.65): block between the keys, the underpinning of the south wall
                # as the first key, no passive resistance in front of the last key (basis)
                m = next(x for x in st["per_trafikklast"][q]["tenner_plassert"] if x["plassering"] == G["plassering"]
                         and x["friksjon_plate"] == G["friksjon"] and x["mobilisering"] == G["mobilisering"])
                N = m["N_kN"]
                mob = G["mobilisering"]
                nk = m["antall"]                                  # keys pushing a passive wedge, the underpinning included
                Ru = m["R_understoping_kN"]
                res = {}
                for tag, ph_, mu_, R_a, D, Ru_ in (("", phi, G["friksjon"], m["R_blokk_kN"], m["skyvende_hvile_kN"], Ru),
                                                   ("d", phid, G["friksjon"] / gM, m["R_blokk_d_kN"],
                                                    m["skyvende_hvile_d_kN"], Ru / math.tan(phi) * math.tan(phid))):
                    qc = N / area
                    Pn = kp_coulomb(ph_, th_c, delta) * (qc * dk + 0.5 * gs * dk ** 2) * L        # normal to the face, per key
                    Ph, Pv = Pn * math.cos(th), Pn * math.sin(th)                                # Pv > 0 lifts the slab
                    if Pv > 0 and mob * nk * Pv > N:                                             # the slab climbs: cap at N
                        scale = N / (mob * nk * Pv)
                        Ph, Pv = Ph * scale, Pv * scale
                    N_eff = max(0.0, N - mob * nk * Pv)
                    R_b = mu_ * N_eff + mob * nk * Ph + Ru_
                    res["FS_hvile" if not tag else "FSd_hvile"] = round(min(R_a, R_b) / D, 2)
                    if not tag:
                        res.update({"styrende": "blokk" if R_a <= R_b else "friksjon og passiv",
                                    "passiv_horisontal_per_tann_kN": round(Ph), "loft_per_tann_kN": round(Pv),
                                    # at working load, if the canal faces take all of the driving force
                                    "loft_ved_arbeidslast_andel_av_N": round(max(0.0, D * math.tan(th)) / N, 2)})
                shapes[name]["glidning"][f"{stn}, {q}"] = res
        # uplift: soil around the key with its own submerged weight only (slab lifted).
        # Outward normal of each face (polygon made counter-clockwise): pointing up = soil above the face (overhang,
        # the soil prism above must be lifted); horizontal = vertical face (friction); pointing down = face separates.
        K0, dl = lo["K0"], math.radians(lo["delta_grader"])
        q_ = p if sum(p[k][0] * p[(k + 1) % len(p)][1] - p[(k + 1) % len(p)][0] * p[k][1] for k in range(len(p))) > 0 else p[::-1]
        R_up = 0.0
        for k in range(len(q_)):
            a, b = q_[k], q_[(k + 1) % len(q_)]
            za, zb = max(-(a[1] + lag), 0.0), max(-(b[1] + lag), 0.0)   # depth below the pit bottom (soil surface)
            if za == 0 and zb == 0:
                continue
            nx, nz = (b[1] - a[1]), -(b[0] - a[0])                       # outward normal for a counter-clockwise polygon
            if abs(nz) < 1e-9:                                           # vertical face: friction
                R_up += K0 * gs * abs(zb ** 2 - za ** 2) / 2 * math.tan(dl)
            elif nz > 0:                                                 # overhang: soil prism above + shear above its edge
                R_up += gs * abs(b[0] - a[0]) * (za + zb) / 2
                R_up += K0 * gs * max(za, zb) ** 2 / 2 * math.tan(phi)
        shapes[name]["loft_motstand_per_tann_kN"] = round(R_up * L, 1)
        shapes[name]["loft_motstand_alle_tenner_kN"] = round(R_up * L * n)
    z = inn["vannstander"][lo["vannstand"]]["v"]
    uplift = (z - lo["uk_plate"]) * gw * area
    out = {"vanntrykk_mot_plata_kN": round(uplift), "former": shapes}
    for s in shapes.values():
        s["loft_motstand_andel_av_vanntrykk"] = round(s["loft_motstand_alle_tenner_kN"] / uplift, 3)
    DATA.with_name("tannformer_resultat.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, s in shapes.items():
        g1 = s["glidning"]["Dimensjonerende vannstand, q=10"]
        print(f"{k[:40]:40s} betong {s['betong_m3']:5.1f} grav {s['graving_under_bunn_m3']:5.1f} xps-b {s['bredde_ved_xps_m']:.2f} "
              f"FS {g1['FS_hvile']} FSd {g1['FSd_hvile']} ({g1['styrende'][:6]}) Kp {s['Kp']} Ph {g1['passiv_horisontal_per_tann_kN']} Pv {g1['loft_per_tann_kN']} "
              f"loft {s['loft_motstand_alle_tenner_kN']} kN ({s['loft_motstand_andel_av_vanntrykk']:.1%})")
    plot(d, shapes)
    return 0


def plot(d, shapes):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Rectangle
    lag = v(d, "lag_under_plata_m")
    ncol = 3
    nrow = (len(shapes) + ncol - 1) // ncol
    fig, axs = plt.subplots(nrow, ncol, figsize=(18, 6.2 * nrow))
    axs = axs.ravel()
    for ax in axs[len(shapes):]:
        ax.axis("off")
    for ax, (name, sh) in zip(axs, v(d, "former").items()):
        r = shapes[name]
        ax.add_patch(Rectangle((-0.6, -0.95), 2.4, 0.95 - lag, fc="#efe3c8", ec="none"))
        ax.add_patch(Rectangle((-0.6, -lag), 2.4, lag - 0.05, fc="#d9cbb0", ec="black", lw=0.3))
        ax.add_patch(Rectangle((-0.6, -0.05), 2.4, 0.05, fc="#f2c84b", ec="black", lw=0.3))
        ax.add_patch(Rectangle((-0.6, 0), 2.4, 0.35, fc="#b9b9b9", ec="black", lw=0.6))
        ax.add_patch(Polygon(sh["polygon"], closed=True, fc="#7a7a7a", ec="black", lw=0.8))
        ax.annotate("", xy=(-0.5, 0.2), xytext=(0.6, 0.2), arrowprops=dict(arrowstyle="-|>", color="#b71c1c", lw=1.5))
        ax.text(-0.55, 0.38, "kanalen", fontsize=7, weight="bold")
        ax.text(1.75, 0.38, "Fjordgata", fontsize=7, weight="bold", ha="right")
        g1 = r["glidning"]["Dimensjonerende vannstand, q=10"]
        lift = f"Løft fra skrå side ved arbeidslast: {g1['loft_ved_arbeidslast_andel_av_N']:.0%} av N"
        txt = (f"Glidning +3,20: FS {g1['FS_hvile']:.2f}, FSd {g1['FSd_hvile']:.2f}".replace(".", ",")
               + f"\n({g1['styrende']})\n"
               + lift + "\n"
               f"Holder mot løft: {r['loft_motstand_alle_tenner_kN']} kN i alt\n"
               f"Betong {r['betong_m3']:.0f} m³, graving {r['graving_under_bunn_m3']:.0f} m³\n"
               f"Bredde ved XPS {r['bredde_ved_xps_m']:.2f} m".replace(".", ",") + "\n\n" + textwrap.fill(r["utforelse"], 52))
        ax.text(-0.55, -1.0, txt, fontsize=9.5, va="top")
        ax.set_title(name.replace(", ", ",\n", 1), fontsize=10.5)
        ax.set_xlim(-0.65, 1.85)
        ax.set_ylim(-2.45, 0.5)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.suptitle("Tannformer som kan lages på stedet, sett fra siden (Nidelva til venstre): glidning ved +3,20, løft, volumer for 10 tenner og understøpingen som første nøkkel (T197.61, T197.65)", fontsize=12)
    fig.tight_layout()
    stem = DATA.with_name("tannformer")
    from figure_io import save_figure
    save_figure(fig, stem)
    print(f"wrote {stem}.png/.svg")


if __name__ == "__main__":
    raise SystemExit(main())
