# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "matplotlib"]
# ///
"""
Lift pit (Fjordgata 30, notat_heis.md): levels, excavation volume and extra uplift for pit depths
0.45 / 0.5 / 1.0 / 1.1 / 1.2 m (alternative B, slab as raft), and the share of time the pit bottom is dry
(0.2 m margin) at the middle of the pit, using the groundwater model of scripts/kjeller_grunnvann.py
(same data, same 16 variants).

Inputs: prosjektering/kjeller/beregninger/inndata.json (unit weights), beregninger/grunnvann.json (model).
Output: prosjektering/kjeller/beregninger/heisgrube.json

Run from the project root: uv run scripts/kjeller_heisgrube.py
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from kjeller_grunnvann import DATA as GW_DATA, simulate, v  # noqa: E402
from kjeller_beregninger import read_tide, val, windows  # noqa: E402

INPUT = Path("prosjektering/kjeller/beregninger/inndata.json")
OUT = Path("prosjektering/kjeller/beregninger/heisgrube.json")

# geometry, alternative B (notat_heis.md, graveplan_grunnlag.json)
FLOOR = 1.70                 # floor level (S28)
BELOW = 0.70 + 0.15          # slab 0.70 m (AN45), blinding + XPS 0.15 m
PIT_BOTTOM_GENERAL = 0.85    # bottom of the general excavation
PLAN = (2.7, 2.4)            # pit in the excavation plan (inner dimensions)
E16 = (2.45, 2.38)           # lift room inner dimensions read from E-16
T_WALL = 0.25                # pit walls
TEETH_BOTTOM = 0.10          # shear keys to +0.10 (notat_glidning.md, 2026-12-20)
MHW = 0.86                   # mean high water
BASE_DEPTH = 0.5             # pit depth in the basis before 2026-12-20 (AN10)
DEPTHS = (0.45, 0.5, 1.0, 1.1, 1.2)
X_PIT = 10.8                 # centre of the pit, v 9.6-12.0


def area(dims, t=0.0):
    return (dims[0] + 2 * t) * (dims[1] + 2 * t)


def geometry(gc, gw):
    a_plan, a_e16 = area(PLAN), area(E16)
    o_plan, o_e16 = area(PLAN, T_WALL), area(E16, T_WALL)
    out = {}
    for h in DEPTHS:
        inside = FLOOR - h
        exc = inside - BELOW
        row = {"innvendig_bunn": round(inside, 2), "bunn_utgraving": round(exc, 2),
               "graving_m3_graveplan": round(a_plan * (PIT_BOTTOM_GENERAL - exc), 1),
               "graving_m3_med_vegger_e16": round(o_e16 * (PIT_BOTTOM_GENERAL - exc), 1),
               "bunn_under_tennene_m": round(TEETH_BOTTOM - exc, 2),
               "bunn_under_middel_hoyvann_m": round(MHW - exc, 2)}
        dh = h - BASE_DEPTH
        if dh > 0:
            row["mer_oppdrift_enn_0_5_m"] = {
                "brutto_kN_graveplan": round(gw * a_plan * dh),
                "netto_kN_e16_og_graveplan": [round(dh * (gw * o_e16 - gc * (o_e16 - a_e16))),
                                              round(dh * (gw * o_plan - gc * (o_plan - a_plan)))],
                "mer_betong_vegger_m3": [round((o_e16 - a_e16) * dh, 1), round((o_plan - a_plan) * dh, 1)]}
        out[f"{h:g}"] = row
    return out


def dry_share():
    d = json.loads(GW_DATA.read_text(encoding="utf-8"))
    t_all, sea_all = read_tide(Path(v(d, "prognose")))
    dt_s = (t_all[1] - t_all[0]) * 3600
    L, n = v(d, "domene_m"), v(d, "noder")
    dx = L / (n - 1)
    b, mg, vt = v(d, "vannfoerende_tykkelse_m"), v(d, "margin_m"), v(d, "vaertillegg_m")
    spin = int(v(d, "innkjoring_doegn") * 24 * 3600 / dt_s)
    levels = {f"{FLOOR - h - BELOW:+.2f}": FLOOR - h - BELOW for h in DEPTHS}
    levels[f"{TEETH_BOTTOM:+.2f} (tennene)"] = TEETH_BOTTOM
    rows = {k: [] for k in levels}
    for edge, k, sy in itertools.product(v(d, "kanalkant_v"), v(d, "permeabilitet_m_s"), v(d, "magasinkoeffisient")):
        H = simulate(sea_all, dt_s, k * b / sy, L, n, h0=float(sea_all.mean()))[spin:]
        t_h = t_all[spin:]
        g = H[:, int(round(max(edge - X_PIT, 0.0) / dx))]
        for name, lv in levels.items():
            dur = windows(t_h, g, lv - mg)
            rows[name].append({"kanalkant_v": edge, "k_m_s": k, "Sy": sy,
                               "andel_tort_med_margin": round(float((g < lv - mg).mean()), 2),
                               "andel_tort_med_margin_og_vaer": round(float((g + vt < lv - mg).mean()), 2),
                               "median_tort_vindu_t": round(float(np.median(dur)), 1) if len(dur) > 5 else None})
    summary = {}
    for name, rr in rows.items():
        m = [r["andel_tort_med_margin"] for r in rr]
        w = [r["andel_tort_med_margin_og_vaer"] for r in rr]
        med = [r["median_tort_vindu_t"] for r in rr if r["median_tort_vindu_t"] is not None]
        summary[name] = {"andel_tort_med_margin": [min(m), max(m)], "andel_tort_med_margin_og_vaer": [min(w), max(w)],
                         "median_tort_vindu_t": [min(med), max(med)] if med else None, "varianter": rr}
    return {"punkt_v": X_PIT, "margin_m": mg, "vaertillegg_m": vt, "nivaaer": summary}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = json.loads(INPUT.read_text(encoding="utf-8"))
    gc, gw = val(d, "laster", "gamma_betong"), val(d, "laster", "gamma_vann")
    res = {"_om": "Heisgruben i B: koter, graving, oppdrift og tørr tid i bunnen (notat_heis.md). "
                  "Laget av scripts/kjeller_heisgrube.py.",
           "tyngdetetthet_kN_m3": {"betong": gc, "vann": gw, "kilde": "inndata.json, laster"},
           "grubedybde_m": geometry(gc, gw), "tort_midt_i_gruben": dry_share()}
    OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, s in res["tort_midt_i_gruben"]["nivaaer"].items():
        print(k, s["andel_tort_med_margin"], s["andel_tort_med_margin_og_vaer"], s["median_tort_vindu_t"])
    print(json.dumps(res["grubedybde_m"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
