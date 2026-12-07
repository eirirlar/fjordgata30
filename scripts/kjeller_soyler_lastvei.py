# /// script
# requires-python = ">=3.10"
# ///
"""
Load path of the deep existing columns in the basement (Fjordgata 30, T197.14): can a column that goes
deeper than the bottom of the pit carry its load on its own existing footing, or must the load go into
the raft?

Column load = (dead load of the building above, per m2 of the basement zone) x tributary area, plus the
imposed load on the floors above (1st to 5th floor) x tributary area. The dead load comes from the load
count after the conversion (egenvekt_etter_resultat.json), minus the items that stand on the raft or
on their own walls (tank, partition walls, lift shaft). Design load 1.2 G + 1.5 Q.

Footing capacity = design bearing resistance for a pad footing (baereevne_resultat.json, "Punktfundament
1,7 m") x footing area, for several footing widths. The resistance for the 1.7 m footing is used also for
the smaller widths, which overestimates their capacity.

Inputs: prosjektering/kjeller/beregninger/soyler_lastvei.json.
Output: prosjektering/kjeller/beregninger/soyler_lastvei_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_soyler_lastvei.py
"""
from __future__ import annotations

import json
from pathlib import Path

DATA = Path("prosjektering/kjeller/beregninger/soyler_lastvei.json")


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    root = DATA.parent
    f = d["filer"]
    ev = json.loads((root / f["egenvekt_etter"]).read_text(encoding="utf-8"))
    lb = json.loads((root / f["laster_bygg"]).read_text(encoding="utf-8"))
    lr = json.loads((root / f["laster"]).read_text(encoding="utf-8"))
    br = json.loads((root / f["baereevne"]).read_text(encoding="utf-8"))

    kn_per_t = lr["kjeller"]["kN"]["etter_egenvekt"] / ev["etter_tonn"]["kjeller"]
    area_zone = lr["kjeller"]["kN"]["etter_egenvekt"] / lr["kjeller"]["etter_egenvekt_kPa"]
    names = {p["post"] for p in ev["poster"]}
    missing = [n for n in d["poster_ikke_via_soyler"]["v"] if n not in names]
    assert not missing, f"items not found in {f['egenvekt_etter']}: {missing}"
    excluded_t = sum(p["tonn"].get("kjeller", 0.0) for p in ev["poster"] if p["post"] in d["poster_ikke_via_soyler"]["v"])
    g_kpa = (ev["etter_tonn"]["kjeller"] - excluded_t) * kn_per_t / area_zone
    q_kpa = sum(lb["nyttelast"]["dimensjonerende_kPa"]["v"][e] for e in d["nyttelast_etasjer_over"]["v"])
    gG, gQ = d["lastfaktorer"]["v"]["G"], d["lastfaktorer"]["v"]["Q"]

    key = f"Punktfundament {str(d['fundament']['baereevne_kPa_bredde_m']['v']).replace('.', ',')} m"
    resist = {name: tab[key] for name, tab in br["tabell_kPa"].items()}

    areas = [d["lastareal_per_soyle_m2"]["v"]] + d["lastareal_per_soyle_m2"]["spenn"]
    loads = {}
    for a in sorted(set(areas)):
        G, Q = g_kpa * a, q_kpa * a
        loads[str(a)] = {"G_kN": round(G), "Q_kN": round(Q), "Ed_kN": round(gG * G + gQ * Q)}

    footings = {}
    for b in d["fundament"]["bredde_m"]["v"]:
        footings[str(b)] = {name: round(r * b * b) for name, r in resist.items()}

    a0 = str(d["lastareal_per_soyle_m2"]["v"])
    ed = loads[a0]["Ed_kN"]
    A0 = float(a0)
    # characteristic loads through the column: before (today, also during excavation before the raft is cast),
    # building emptied during the works, and in use with the actual storage load
    stages = {
        "for_ombyggingen_med_bruk": lr["kjeller"]["for_sum_kPa"] * A0,
        "byggefase_tomt_bygg": lr["kjeller"]["for_egenvekt_kPa"] * A0,
        "i_drift_faktisk": (g_kpa + lr["kjeller"]["drift_nyttelast_faktisk_kPa"]) * A0,
        "i_drift_karakteristisk_G_pluss_Q": (g_kpa + q_kpa) * A0,
    }
    stage_util = {k: {"last_kN": round(v),
                      "utnyttelse_mot_fundament": {b: {n: round(v / cap, 1) if cap else None for n, cap in caps.items()}
                                                   for b, caps in footings.items()}}
                  for k, v in stages.items()}
    util = {b: {name: round(ed / cap, 1) if cap else None for name, cap in caps.items()} for b, caps in footings.items()}
    out = {
        "egenvekt_bygg_via_soyler_kPa": round(g_kpa, 1),
        "nyttelast_etasjer_over_kPa": round(q_kpa, 1),
        "soylelast_per_lastareal": loads,
        "kapasitet_fundament_kN_per_bredde": footings,
        "utnyttelse_ved_lastareal_" + a0: util,
        "karakteristisk_last_per_fase": stage_util,
        "kontakttrykk_plata_kPa": {"_om": "Bare søylelasten fordelt av plata 0,70 m til et felt på ca. 3,4 × 3,4 m (lastarealet), mot bæreevnen for plata lokalt. Plata, veggene og nyttelasten i kjelleren kommer i tillegg.",
                                   "Ed_per_m2": round(ed / float(a0), 1),
                                   "baereevne_plata_lokalt_kPa": {n: t["Plata, lokalt, med plata rundt som last"] for n, t in br["tabell_kPa"].items()}},
    }
    out_path = DATA.with_name("soyler_lastvei_resultat.json")
    out_path.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
