# /// script
# requires-python = ">=3.10"
# ///
"""
Dead weight of Fjordgata 30 before the conversion (T197.48), from the IFC extraction
(scripts/ifc_egenvekt.py -> egenvekt_ifc_resultat.json) with documented corrections:

- floors modelled as solid slabs (1st and 2nd storey, crawl-space floor) are replaced by an
  equivalent floor (joists + boards per m2) taken from the 3rd and 4th storey, where the joists
  are modelled one by one, plus asphalt boards on the 1st storey floor (HRP condition report 2023)
- the timber in the basement that was removed in autumn 2026 is set from the e-mails when the IFC
  model has less (the laser scan did not cover the inside of the stone wall well)
- interior walls, ceilings, finishes and contents that IFC does not model are added per m2 and storey
- small slabs on the "Hav" storey at the abutments are reported separately (unclear: possibly
  duplicates of the concrete abutments)

Weights are reported in tonnes per storey, part and zone. Only the last step converts to pressure
on the ground (kPa), for the zones, without the log walls (they stand on the long walls).

Usage (from the project root):
    uv run scripts/kjeller_egenvekt_for.py
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

BASE = Path("prosjektering/kjeller/beregninger")
G = 9.81


def part_of(row):
    t, m = row["type"], row["materiale"]
    if t in ("IfcWall", "IfcWallStandardCase"):
        return "vegger (laft og svill)"
    if t in ("IfcWindow", "IfcDoor"):
        return "vinduer og dører"
    if m in ("Betong",):
        return "betong (pilarer, labanker, sokler)"
    if m.startswith("Stål"):
        return "stål"
    if t == "IfcBeam":
        return "bjelker og dragere"
    if t == "IfcColumn":
        return "stolper og søyler"
    if t == "IfcSlab":
        return "gulv og dekker"
    return "annet"


def main() -> int:
    cfg = json.loads((BASE / "egenvekt_ifc.json").read_text(encoding="utf-8"))
    corr = cfg["korreksjoner"]
    rows = json.loads((BASE / "egenvekt_ifc_resultat.json").read_text(encoding="utf-8"))["elementer"]
    rows = [r for r in rows if r["sone"] != "utenfor"]
    wood = cfg["densitet_kN_m3"]["Tre"]
    # equivalent floor from storeys where joists are modelled one by one
    ref = corr["referanse_etasjer"]
    ref_vol = sum(r["volum_m3"] for r in rows if r["etasje"] in ref and
                  (r["type"] == "IfcBeam" or (r["type"] == "IfcSlab" and r["materiale"] in corr["massive_gulv_materialer"])))
    m3_per_m2 = ref_vol / (len(ref) * corr["grunnflate_m2"])
    out = defaultdict(float)         # (storey, part, zone) -> kN
    notes = []
    for r in rows:
        solid = (r["etasje"] in corr["massive_gulv_etasjer"] and r["type"] == "IfcSlab"
                 and r["materiale"] in corr["massive_gulv_materialer"])
        hav_small = r["etasje"] == "Hav" and r["type"] == "IfcSlab" and r["materiale"] == "Dekke"
        if solid:
            continue
        if hav_small:
            out[("Hav", "uavklart: små skiver ved labankene", r["sone"])] += r["vekt_kN"]
            continue
        out[(r["etasje"], part_of(r), r["sone"])] += r["vekt_kN"]
    for fl in corr["ekvivalente_gulv"]:
        kN = fl["areal_m2"] * m3_per_m2 * wood + fl["areal_m2"] * fl.get("tillegg_kPa", 0.0)
        out[(fl["etasje"], "gulv og dekker (ekvivalent bjelkelag)", fl["sone"])] += kN
    area = corr["sone_areal_m2"]
    for st, kpa in corr["ikke_modellert_kPa"]["v"].items():
        for zone, a in area.items():
            out[(st, "ikke modellert (innervegger, himling, installasjoner)", zone)] += kpa * a
    ifc_base_wood = sum(r["volum_m3"] for r in rows if r["etasje"] == "-1. etasje" and r["type"] == "IfcBeam"
                        and not r["materiale"].startswith("Stål"))
    removed = corr["tommer_kjeller_fjernet_m3"]
    if removed["v"] > ifc_base_wood:
        out[("-1. etasje", "bjelker og dragere", "kjeller")] += (removed["v"] - ifc_base_wood) * wood
        notes.append(f"Tømmer i kjelleren satt til {removed['v']} m³ (IFC har {ifc_base_wood:.1f} m³).")
    table = defaultdict(dict)
    for (st, part, zone), kN in out.items():
        table[st].setdefault(part, {})[zone] = round(kN / G, 1)
    tot_zone = defaultdict(float)
    for (st, part, zone), kN in out.items():
        if part.startswith("vegger") or part.startswith("uavklart"):
            continue
        tot_zone[zone] += kN
    res = {
        "ekvivalent_gulv_m3_per_m2": round(m3_per_m2, 4),
        "tonn_per_etasje_del_sone": table,
        "sum_tonn": {
            "alt": round(sum(out.values()) / G, 1),
            "uten_vegger_og_uavklart": round(sum(tot_zone.values()) / G, 1),
            "vegger": round(sum(k for (s, p, z), k in out.items() if p.startswith("vegger")) / G, 1),
            "uavklart_hav": round(sum(k for (s, p, z), k in out.items() if p.startswith("uavklart")) / G, 1),
        },
        "trykk_mot_grunnen_kPa_uten_vegger": {z: round(tot_zone[z] / area[z], 1) for z in tot_zone if z in area},
        "merknader": notes,
    }
    (BASE / "egenvekt_for_resultat.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=1, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
