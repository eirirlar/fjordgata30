# /// script
# requires-python = ">=3.10"
# ///
"""
Dead weight of Fjordgata 30 after the conversion (T197.49): the before-state count
(egenvekt_for_resultat.json, from scripts/kjeller_egenvekt_for.py) minus what is removed, plus
what is built, per post and zone. The posts and their sources are in egenvekt_etter.json.

Weights in tonnes. The last step converts to pressure on the ground (kPa) per zone, without the log
walls (they stand on the long walls), in the same way as for the before state.

Usage (from the project root):
    uv run scripts/kjeller_egenvekt_etter.py
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

BASE = Path("prosjektering/kjeller/beregninger")
G = 9.81


def main() -> int:
    before = json.loads((BASE / "egenvekt_for_resultat.json").read_text(encoding="utf-8"))
    cfg = json.loads((BASE / "egenvekt_etter.json").read_text(encoding="utf-8"))
    area = cfg["sone_areal_m2"]
    table = before["tonn_per_etasje_del_sone"]
    # before, without log walls and the unresolved slabs (as in the before-state pressure)
    t_before = defaultdict(float)
    for st, parts in table.items():
        for part, zones in parts.items():
            if part.startswith("vegger") or part.startswith("uavklart"):
                continue
            for z, t in zones.items():
                t_before[z] += t
    posts = []
    t_after = defaultdict(float, t_before)
    for p in cfg["poster"]:
        dz = defaultdict(float)
        if "fra_for" in p:
            sel = p["fra_for"]
            for st, parts in table.items():
                if sel["etasje"] not in ("*", st):
                    continue
                for part in sel["deler"]:
                    for z in sel["soner"]:
                        dz[z] -= parts.get(part, {}).get(z, 0.0)
        if "kN" in p:
            for z, kn in p["kN"].items():
                dz[z] += kn / G
        if "kPa" in p:
            for z, levels in p["etasjer"].items():
                dz[z] += p["kPa"] * area[z] * len(levels) / G
        if p["handling"] == "fjern":
            assert all(x <= 0 for x in dz.values())
        for z, t in dz.items():
            t_after[z] += t
        posts.append({"post": p["post"], "tonn": {z: round(t, 1) for z, t in dz.items()}})
    res = {
        "for_tonn": {z: round(t, 1) for z, t in t_before.items()},
        "poster": posts,
        "etter_tonn": {z: round(t, 1) for z, t in t_after.items()},
        "endring_tonn": {z: round(t_after[z] - t_before[z], 1) for z in t_before},
        "for_kPa": {z: round(t_before[z] * G / area[z], 1) for z in area},
        "etter_kPa": {z: round(t_after[z] * G / area[z], 1) for z in area},
        "endring_kPa": {z: round((t_after[z] - t_before[z]) * G / area[z], 1) for z in area},
        "_merknad": "Uten laftveggene (de står på langveggene, uendret) og uten de uavklarte skivene ved labankene. "
                    "Massene som graves ut, er ikke med; de ligger i terrenget i stabilitetsmodellen.",
    }
    (BASE / "egenvekt_etter_resultat.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=1, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
