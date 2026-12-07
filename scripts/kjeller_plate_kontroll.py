# /// script
# requires-python = ">=3.10"
# ///
"""
Rough checks of the basement slab (Fjordgata 30, T197.10, revised T197.12): punching shear at the largest
internal column and at an edge column by the wall (Eurocode 2, 6.4, without shear reinforcement), and
bending reinforcement from the net upward pressure between column rows, with the column loads from the
counted loads (soyler_lastvei_resultat.json, run kjeller_soyler_lastvei.py first), for the 0.70 m slab used as footing and the 0.45 m ISY slab; and uplift utilisation of the
0.45 m slab with the weight of pad or strip foundations added (from resultat.json, run
kjeller_beregninger.py first).

Inputs with sources (some reconstructed): prosjektering/kjeller/beregninger/plate_kontroll.json.
Results: plate_kontroll_resultat.json in the same folder, also printed.

Usage (from the project root):
    uv run scripts/kjeller_plate_kontroll.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

DATA = Path("prosjektering/kjeller/beregninger/plate_kontroll.json")


def lv_kn_per_t(ev, data_path):
    """kN per tonne as used in the load count (laster_resultat.json / egenvekt_etter_resultat.json)."""
    lr = json.loads(data_path.with_name("laster_resultat.json").read_text(encoding="utf-8"))
    return lr["kjeller"]["kN"]["etter_egenvekt"] / ev["etter_tonn"]["kjeller"]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = {k: x["v"] for k, x in json.loads(DATA.read_text(encoding="utf-8")).items() if isinstance(x, dict) and "v" in x}
    c, fck, rho = d["soyle_side_m"], d["fck_MPa"], d["armeringsforhold"]
    # column loads and net upward pressure from the counted loads (T197.12)
    sl = d["soylelaster"]
    lv = json.loads(DATA.with_name(sl["fil"]).read_text(encoding="utf-8"))
    g, q = lv["egenvekt_bygg_via_soyler_kPa"], lv["nyttelast_etasjer_over_kPa"]
    q_ed = max(f["G"] * g + f["Q"] * q for f in sl["lastfaktorer"].values())     # kPa, design load from the building
    M_avg = q_ed * d["spenn_m"] ** 2 / d["momentfaktor"]                             # kNm/m, average over the panel
    M = M_avg * d["bøyning_soylestripe_faktor"]                                      # kNm/m, column strip
    # storm surge: net upward pressure on the slab between the columns (the building hangs in the columns)
    st = d["stormflo"]
    res = {"last_per_m2_kPa": round(q_ed, 1), "moment_snitt_kNm_per_m": round(M_avg, 1),
           "moment_soylestripe_kNm_per_m": round(M, 1), "plater": {}}
    ev = json.loads(DATA.with_name(d["heissjakt"]["fil"]).read_text(encoding="utf-8"))
    kn_per_t = lv_kn_per_t(ev, DATA)
    W_shaft = next(p["tonn"]["kjeller"] for p in ev["poster"] if p["post"] == d["heissjakt"]["post"]) * kn_per_t
    res["heissjakt"] = {"vekt_kN": round(W_shaft), "kontakttrykk_kPa": round(W_shaft / d["heissjakt"]["fotavtrykk_m2"], 1),
                        "dimensjonerende_kPa": round(1.35 * W_shaft / d["heissjakt"]["fotavtrykk_m2"], 1)}
    for name, p in d["plater"].items():
        dm = p["d_m"]
        k = min(2.0, 1 + math.sqrt(200 / (dm * 1e3)))
        v_rd = max(0.18 / 1.5 * k * (100 * rho * fck) ** (1 / 3), 0.035 * k ** 1.5 * fck ** 0.5)
        As = M * 1e6 / (0.9 * dm * 1e3 * d["fyd_MPa"])                              # mm2/m
        # crack control reinforcement per direction and face (AN40), for comparison
        As_crack = d["rissarmering_kg_m3"] * p["tykkelse_m"] / 7850 * 1e6 / 4          # mm2/m
        q_up = st["gamma_vann"] * (st["vannstand"] - st["uk_plate"]) - st["faktor_egenvekt"] * st["gamma_betong"] * p["tykkelse_m"]
        As_up = max(q_up, 0.0) * d["spenn_m"] ** 2 / d["momentfaktor"] * d["bøyning_soylestripe_faktor"] * 1e6 / (0.9 * dm * 1e3 * d["fyd_MPa"])
        v_line = d["linjelast_kN_m"] * 1e3 / (1e3 * dm * 1e3)                       # MPa, all of the line load to one side
        row = {"armering_mm2_per_m": round(As, -1), "rissarmering_per_retning_og_side_mm2_per_m": round(As_crack, -1),
               "stormflo_netto_opptrykk_kPa": round(q_up, 1), "stormflo_armering_mm2_per_m": round(As_up, -1),
               "linjelast_skjaer_utnyttelse": round(v_line / v_rd, 2), "gjennomlokking": {}}
        for fname, fld in sl["felt"].items():
            V = q_ed * fld["areal_m2"]
            if fld["type"] == "kant":
                u1 = 3 * c + math.pi * 2 * dm                                       # edge column, control perimeter at 2d
            elif fld["type"] == "hjorne":
                u1 = 2 * c + math.pi * dm                                           # corner column
            else:
                u1 = 4 * c + 2 * math.pi * 2 * dm                                   # internal column
            v_ed = fld["beta"] * V * 1e3 / (u1 * 1e3 * dm * 1e3)                    # MPa
            row["gjennomlokking"][fname] = {"V_Ed_kN": round(V), "vEd_MPa": round(v_ed, 3), "vRdc_MPa": round(v_rd, 3),
                                            "utnyttelse": round(v_ed / v_rd, 2)}
            print(f"{name}, {fname}: V {V:.0f} kN, {v_ed:.3f}/{v_rd:.3f} MPa = {v_ed / v_rd:.2f}")
        res["plater"][name] = row
        print(f"{name}: moment {M:.0f} kNm/m, armering {As:.0f} mm²/m (rissarmering ca. {As_crack:.0f} per retning og side)")
    # uplift with foundations: alternative A (0.45 m slab) from resultat.json, foundation concrete added
    r = json.loads(DATA.with_name("resultat.json").read_text(encoding="utf-8"))["1_oppdrift"]["A"]
    wl = r["vannstander"]
    res["oppdrift_med_fundamenter"] = {}
    for label, key, storeys in [("+3,20, 5 etasjer", "dim_vannstand", 5), ("+3,35, 5 etasjer", "hoyt_estimat", 5),
                                ("+3,20, 2 etasjer", "dim_vannstand", 2)]:
        stab = r["egenvekt_plate_kN"] + r["egenvekt_vegger_kN"] + (r["egenvekt_bygg_over_kN"] if storeys == 5
                                                                   else r["egenvekt_bygg_2_etasjer_kN"])
        util = wl[key]["ferdig_5_etasjer" if storeys == 5 else "ferdig_2_etasjer"]
        destab = util * stab
        for f, (lo, hi) in d["fundamentbetong_m3"].items():
            u = [destab / (stab + m3 * d["betong_kN_m3"]) for m3 in (hi, lo)]
            res["oppdrift_med_fundamenter"][f"{f}, {label}"] = [round(u[0], 2), round(u[1], 2)]
            print(f"Oppdrift {f}, {label}: {u[0]:.2f}-{u[1]:.2f} (plate alene {util})")
    out = DATA.with_name("plate_kontroll_resultat.json")
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
