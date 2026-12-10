# /// script
# requires-python = ">=3.10"
# ///
"""
Foot of the walls around the new basement in Fjordgata 30 (T197.28): the cross wall of natural stone
towards the river, the two long walls and the south wall towards Fjordgata. How deep do they stand, and
how much must be underpinned when the pit is dug to its bottom, and where the shear keys (teeth) go deeper?

Long walls: foot = existing terrain (E-23, assumed level across the building, capped at the level plateau
because the steep rise just inside the south wall is street fill against that wall) minus a depth below terrain,
calibrated against the 1980s column footings Kristian measured (bottom 0.3-0.8 m below E-23 terrain at the
same distance from Fjordgata). Underpinning height = foot - pit bottom where positive, integrated along the
wall, times the section width.

Cross wall: the ground outside it (between the wall and the canal) is at about +0.7 today, so its foot is
at or below that. Compared with the pit bottom and with the trench of the last tooth next to the wall.

South wall: foot taken from the 1980s footings in axis 9. Underpinning from the foot to the pit bottom.

Inputs: prosjektering/kjeller/beregninger/murfot.json, prosjektering/kjeller/tegninger/graveplan_grunnlag.json
(terreng_e23). Output: prosjektering/kjeller/beregninger/murfot_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_murfot.py
"""
from __future__ import annotations

import json
from pathlib import Path

DATA = Path("prosjektering/kjeller/beregninger/murfot.json")
PLAN = Path("prosjektering/kjeller/tegninger/graveplan_grunnlag.json")
OUT = Path("prosjektering/kjeller/beregninger/murfot_resultat.json")


def terrain(points: list[list[float]], v: float) -> float:
    for (v0, z0), (v1, z1) in zip(points, points[1:]):
        if v0 <= v <= v1:
            return z0 + (z1 - z0) * (v - v0) / (v1 - v0)
    return points[0][1] if v < points[0][0] else points[-1][1]


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    pts = json.loads(PLAN.read_text(encoding="utf-8"))["terreng_e23"]["punkter"]
    pit, teeth, width = d["bunn_grop"], d["bunn_tenner"], d["understoping_bredde"]
    res: dict = {"_metode": "Se scripts/kjeller_murfot.py. Koter i NN2000."}

    lw = d["langvegger"]
    v0, v1 = lw["v"]
    n = 400
    dv = (v1 - v0) / n
    cap = lw["terreng_maks"]
    variants = {}
    for depth in lw["fot_under_terreng_m"]:
        area = 0.0
        stretch = []
        for i in range(n):
            v = v0 + (i + 0.5) * dv
            h = min(terrain(pts, v), cap) - depth - pit
            if h > 0:
                area += h * dv
                stretch.append(v)
        variants[f"{depth:.1f}"] = {
            "fot_ved_fjordgata": round(min(terrain(pts, v0), cap) - depth, 2),
            "fot_ved_muren": round(terrain(pts, v1) - depth, 2),
            "understoping_fra_v": round(min(stretch), 1) if stretch else None,
            "understoping_til_v": round(max(stretch), 1) if stretch else None,
            "understoping_lengde_per_vegg_m": round(len(stretch) * dv, 1),
            "maks_hoyde_m": round(max(min(terrain(pts, v0), cap) - depth - pit, 0), 2),
            "volum_begge_vegger_m3": round(area * width * lw["antall"], 1),
        }
    res["langvegger"] = variants

    # Teeth meet the long walls at 11 places: extra depth below the pit bottom over the tooth width.
    res["tenner_mot_langveggene"] = {
        "antall_steder": d["tenner_antall"] * lw["antall"],
        "ekstra_dybde_m": round(pit - teeth, 2),
        "volum_m3": round(d["tenner_antall"] * lw["antall"] * d["tenner_bredde"] * width * (pit - teeth), 2),
    }

    tw = d["tverrmur"]
    feet = [round(tw["terreng_utside"] - x, 2) for x in tw["fot_under_terreng_utside_m"]]
    res["tverrmur"] = {
        "terreng_innside_e23": round(terrain(pts, tw["v_innside"]), 2),
        "terreng_utside": tw["terreng_utside"],
        "fot_estimat": feet,
        "bunn_grop_under_foten_m": [round(max(0, f - pit), 2) for f in feet],
        "siste_tann_under_foten_m": [round(max(0, f - teeth), 2) for f in feet],
        "lengde_m": 17.05,
    }

    sw = d["sydvegg"]
    hs = [round(f - pit, 2) for f in sw["fot"]]
    res["sydvegg"] = {
        "fot": sw["fot"],
        "understoping_hoyde_m": hs,
        "volum_m3": [round(sw["lengde"] * width * h, 1) for h in hs],
        "med_forste_tann_til_bunn_tenner_hoyde_m": [round(f - teeth, 2) for f in sw["fot"]],
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
