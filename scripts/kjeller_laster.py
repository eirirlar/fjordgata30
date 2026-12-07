# /// script
# requires-python = ">=3.10"
# ///
"""
Loads from the building in Fjordgata 30 before the conversion, after the conversion (dead load)
and in operation as a self-storage (T197.48-T197.50), per m2 of footprint in two zones:
the basement (the new tank) and the crawl space/abutment towards the canal.

Inputs with sources: prosjektering/kjeller/beregninger/laster_bygg.json. Dead loads before and
after the conversion are read from egenvekt_for_resultat.json and egenvekt_etter_resultat.json
(scripts/kjeller_egenvekt_for.py and scripts/kjeller_egenvekt_etter.py); run those first.
Results: prosjektering/kjeller/beregninger/laster_resultat.json, also printed.
The weight of the soil removed is not included here; it is in the terrain of the stability model.

Usage (from the project root):
    uv run scripts/kjeller_laster.py [--data <json>]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DATA = Path("prosjektering/kjeller/beregninger/laster_bygg.json")


def v(d, *keys):
    x = d
    for k in keys:
        x = x[k]
    return x["v"] if isinstance(x, dict) and "v" in x else x


def storage_loads(d):
    """Actual self-storage load per level, bottom-up, for each scenario.
    Returns (kPa per level for the 'typisk' scenario, details per scenario).
    The basement level is spread over the basement zone; the floors above over the whole footprint."""
    m = d["minilager"]
    area = v(d, "minilager", "celleareal_m2")
    h = v(d, "minilager", "hoyde_m")
    g_house, g_heavy = v(d, "minilager", "densitet_husholdning_kN_m3"), v(d, "minilager", "densitet_tungt_kN_m3")
    foot = v(d, "minilager", "grunnflate_m2")
    shop = v(d, "minilager", "butikk_1_etasje")
    A_base = v(d, "soner", "kjeller", "areal_m2")
    details = {}
    for name, sc in v(d, "minilager", "scenarier").items():
        g_mix = (1 - sc["andel_tungt"]) * g_house + sc["andel_tungt"] * g_heavy
        per_level, kN = {}, {}
        for lvl, a in area.items():
            load = a * sc["utleiegrad"] * h[lvl] * sc["fylling"] * g_mix
            if lvl == "1. etasje":
                load += shop["areal_m2"] * shop["faktisk_kPa"]
            kN[lvl] = round(load)
            per_level[lvl] = round(load / (A_base if lvl == "kjeller" else foot), 2)
        details[name] = {"densitet_blanding_kN_m3": round(g_mix, 2),
                         "last_i_cellen_kPa": {lvl: round(h[lvl] * sc["fylling"] * g_mix, 2) for lvl in area},
                         "kN_per_etasje": kN, "kPa_fordelt_per_etasje": per_level,
                         "sum_kjellersonen_kPa": round(sum(per_level.values()), 1),
                         "sum_landkar_kPa": round(sum(x for l, x in per_level.items() if l != "kjeller"), 1)}
    worst_cell = max(h.values()) * 0.8 * g_heavy
    details["_lokalt_en_celle_full_av_arkiv_kPa"] = round(worst_cell, 1)
    return details["typisk"]["kPa_fordelt_per_etasje"], details


def compute(d, before=None, after=None):
    """Zone loads per m2. Dead loads before and after come from the counts in
    egenvekt_for_resultat.json and egenvekt_etter_resultat.json (T197.48/T197.49)."""
    floors = v(d, "etasjer_over")                       # 1.-5. etasje
    A = {z: v(d, "soner", z, "areal_m2") for z in ("kjeller", "landkar")}
    dim = v(d, "nyttelast", "dimensjonerende_kPa")
    act, storage = storage_loads(d)                       # bottom-up, scenario "typisk"
    use_before = v(d, "nyttelast", "bruk_for_ombygging_kPa")
    psi2 = v(d, "nyttelast", "psi2_lager")
    out = {}
    for zone in ("kjeller", "landkar"):
        levels = (["kjeller"] if zone == "kjeller" else []) + floors     # storage levels above the zone
        before_dead = before["trykk_mot_grunnen_kPa_uten_vegger"][zone]
        after_dead = after["etter_kPa"][zone]
        q_dim = sum(dim[l] for l in levels)
        q_act = sum(act[l] for l in levels)
        q_before = sum(use_before[l] for l in (["kjeller"] if zone == "kjeller" else []) + floors)
        res = {
            "for_egenvekt_kPa": round(before_dead, 1),
            "for_bruk_kPa": round(q_before, 1),
            "for_sum_kPa": round(before_dead + q_before, 1),
            "etter_egenvekt_kPa": round(after_dead, 1),
            "drift_nyttelast_dimensjonerende_kPa": round(q_dim, 1),
            "drift_nyttelast_vedvarende_psi2_kPa": round(psi2 * q_dim, 1),
            "drift_nyttelast_faktisk_kPa": round(q_act, 1),
            "drift_sum_faktisk_kPa": round(after_dead + q_act, 1),
            "drift_sum_psi2_kPa": round(after_dead + psi2 * q_dim, 1),
            "okning_faktisk_kPa": round(after_dead + q_act - before_dead - q_before, 1),
            "okning_psi2_kPa": round(after_dead + psi2 * q_dim - before_dead - q_before, 1),
        }
        res["kN"] = {k.replace("_kPa", ""): round(val * A[zone]) for k, val in res.items() if k.endswith("_kPa")}
        out[zone] = res
    out["minilager_nedenfra"] = storage
    out["_merknad"] = ("Per m² grunnflate. Egenvekt før og etter er telt opp (egenvekt_for_resultat.json og "
                       "egenvekt_etter_resultat.json). Kjellersonen: karet (plate, vegger, delevegger) er fordelt på 347 m². "
                       "Massene som er gravd ut (ca. 1,3 m fyll i snitt, ca. 21–24 kPa), er ikke med; de ligger i terrenget "
                       "i stabilitetsmodellen. Egenvekten av ytterveggene (laft) går ned i langveggene og er ikke med.")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=str(DATA))
    args = ap.parse_args(argv)
    p = Path(args.data)
    before = json.loads(p.with_name("egenvekt_for_resultat.json").read_text(encoding="utf-8"))
    after = json.loads(p.with_name("egenvekt_etter_resultat.json").read_text(encoding="utf-8"))
    res = compute(json.loads(p.read_text(encoding="utf-8")), before, after)
    out = p.with_name("laster_resultat.json")
    out.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=True))
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
