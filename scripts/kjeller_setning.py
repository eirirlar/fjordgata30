# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""
Rough consolidation settlement under the basement tank and the outer zone towards the canal
(Fjordgata 30, T197.52).

Net load on the ground per zone = load in use - load before the conversion - excavated soil (tank only).
Loads come from laster_resultat.json, zones from egenvekt_ifc.json, the terrain and the assumed
fill/clay boundary from skraaning.json, so the numbers stand in one place.

Method: vertical stress increase under uniformly loaded rectangles (Boussinesq, Newmark's corner
formula, superposition), and one-dimensional settlement s = sum(d_sigma * dz / M) with a constant
oedometer modulus per layer (fill above the clay boundary, clay below, down to an assumed clay bottom).
The load acts at the bottom of the pit (+0.85). Primary settlement only, no creep, no preconsolidation
from historical loads (conservative). A geotechnician checks it, the CPTU sounding gives the clay.

Inputs: prosjektering/kjeller/beregninger/setning.json.
Output: prosjektering/kjeller/beregninger/setning_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_setning.py
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

DATA = Path("prosjektering/kjeller/beregninger/setning.json")


def corner(a, b, z):
    """Vertical stress factor under the corner of a uniformly loaded a x b rectangle at depth z."""
    if a <= 0 or b <= 0:
        return 0.0
    m, n = a / z, b / z
    s = m * m + n * n + 1
    t1 = 2 * m * n * np.sqrt(s) / (m * m + n * n + m * m * n * n + 1) * (m * m + n * n + 2) / s
    t2 = np.arctan2(2 * m * n * np.sqrt(s), s - m * m * n * n)
    return (t1 + t2) / (4 * np.pi)


def rect_factor(x, y, x1, x2, y1, y2, z):
    """Stress factor at (x, y, depth z) for the rectangle [x1, x2] x [y1, y2], by superposition."""
    def f(a, b):
        return np.sign(a) * np.sign(b) * corner(abs(a), abs(b), z)
    return f(x2 - x, y2 - y) - f(x1 - x, y2 - y) - f(x2 - x, y1 - y) + f(x1 - x, y1 - y)


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    root = DATA.parent
    res = json.loads((root / d["filer"]["laster"]).read_text(encoding="utf-8"))
    ev = json.loads((root / d["filer"]["soner"]).read_text(encoding="utf-8"))
    sn = json.loads((root / d["filer"]["snitt"]).read_text(encoding="utf-8"))
    zones = {z["navn"]: z for z in ev["soner"]}
    kar = sn["kar"]
    bottom = d["bunn_grop"]["v"]
    t = np.array(sn["terreng"]["punkter"])
    vv = np.linspace(kar["v"][0], kar["v"][1], 400)
    depth = float(np.mean(np.maximum(np.interp(vv, t[:, 0], t[:, 1]) - bottom, 0.0)))
    excav = {g: depth * g for g in [d["tyngde_utgravd_kN_m3"]["v"]] + d["tyngde_utgravd_kN_m3"]["spenn"]}
    g0 = d["tyngde_utgravd_kN_m3"]["v"]

    phases = d["lastfaser"]["v"]
    before = d["lastfaser"]["for"]
    heavy = d["tungt_gods_tillegg_kPa"]["v"]
    net = {}
    for name, key in phases.items():
        net[name] = {"kjeller": res["kjeller"][key] - res["kjeller"][before] - excav[g0],
                     "landkar": res["landkar"][key] - res["landkar"][before]}
    net["faktisk, tungt gods"] = {"kjeller": net["faktisk"]["kjeller"] + heavy, "landkar": net["faktisk"]["landkar"] + heavy}

    zk, zl = zones["kjeller"], zones["landkar"]
    rects = {"kjeller": (zk["u"][0], zk["u"][1], max(zk["v"][0], kar["v"][0]), zk["v"][1]),
             "landkar": (zl["u"][0], zl["u"][1], zl["v"][0], zl["v"][1])}
    M_fill = d["fyll"]["M_MPa"]["v"] * 1000
    dz = d["lagtykkelse_integrasjon_m"]["v"]
    fills = sn["lag"]["fyll_bunn"]["verdier"]
    clay_bottoms = d["leire"]["bunn"]["v"]
    Ms = d["leire"]["M_MPa"]["v"] + [d["leire"]["M_folsomhet_MPa"]["v"]]

    rows = []
    for phase, (pname, (u, v)), fb, cb, M in itertools.product(
            net, d["punkter"]["v"].items(), fills, clay_bottoms, Ms):
        q = net[phase]
        s_fill = s_clay = 0.0
        z_top = bottom
        for zc in np.arange(z_top - dz / 2, cb, -dz):
            depth_below = z_top - zc
            ds = sum(q[k] * rect_factor(u, v, *rects[k], depth_below) for k in rects)
            if zc > fb:
                s_fill += ds * dz / M_fill
            else:
                s_clay += ds * dz / (M * 1000)
        rows.append({"last": phase, "punkt": pname, "fyll_bunn": fb, "leire_bunn": cb, "M_leire_MPa": M,
                     "setning_mm": round((s_fill + s_clay) * 1000), "herav_fyll_mm": round(s_fill * 1000)})

    out = DATA.with_name("setning_resultat.json")
    summary = {
        "utgravd_dybde_snitt_m": round(depth, 2),
        "utgravd_kPa": {str(k): round(x, 1) for k, x in excav.items()},
        "netto_kPa": {k: {z: round(x, 1) for z, x in val.items()} for k, val in net.items()},
        "rader": rows,
    }
    out.write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    print("net kPa:", summary["netto_kPa"], "excavated:", summary["utgravd_kPa"])
    main_M = d["leire"]["M_MPa"]["v"]
    sel = [r for r in rows if r["fyll_bunn"] == sn["lag"]["fyll_bunn"]["valgt"] and r["leire_bunn"] == d["leire"]["bunn"]["valgt"]
           and r["M_leire_MPa"] in main_M]
    soft = [r["setning_mm"] for r in rows if r["M_leire_MPa"] == d["leire"]["M_folsomhet_MPa"]["v"] and r["last"] == "faktisk"
            and r["punkt"] == "midt i karet" and r["fyll_bunn"] == sn["lag"]["fyll_bunn"]["valgt"]]
    print(f"sensitivity, M {d['leire']['M_folsomhet_MPa']['v']} MPa, actual load, middle of tank: {min(soft)}-{max(soft)} mm")
    rows_main = [r for r in rows if r["M_leire_MPa"] in main_M]
    for phase in net:
        for pname in d["punkter"]["v"]:
            s = [r["setning_mm"] for r in sel if r["last"] == phase and r["punkt"] == pname]
            allr = [r["setning_mm"] for r in rows_main if r["last"] == phase and r["punkt"] == pname]
            print(f"{phase:22s} {pname:22s} {min(s):4d}-{max(s):4d} mm (all variants {min(allr)}-{max(allr)})")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
