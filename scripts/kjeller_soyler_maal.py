# /// script
# requires-python = ">=3.10"
# ///
"""
Kristian's measurements of the column footings in the basement (Fjordgata 30, 06.12.2026), converted to
levels (NN2000), thickness and volume per footing, and compared with the bottom of the pit.

Footing top = ceiling level - (height from ceiling to concrete). Footing bottom = ceiling level - (concrete
bottom from ceiling). Volume = length x width x thickness. A footing whose bottom is above the bottom of
the pit lies entirely inside the excavation and must be broken out. A footing whose top is below the
bottom of the pit stays under the raft.

The unmeasured columns (along the wall line, B-5 and the E-G extension) are estimated by a straight line
through the mean footing bottom per measured row against the row's distance from Fjordgata (v, from
tegninger_grunnlag.json), extrapolated to their v. Their plan area and top level are taken as the mean of row 4, which gives
an estimate of the concrete above the bottom of the pit. These are estimates, not measurements.

Inputs: prosjektering/kjeller/beregninger/soyler_maal.json, prosjektering/kjeller/tegninger/tegninger_grunnlag.json.
Output: prosjektering/kjeller/beregninger/soyler_maal_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_soyler_maal.py
"""
from __future__ import annotations

import json
from pathlib import Path
from statistics import mean

DATA = Path("prosjektering/kjeller/beregninger/soyler_maal.json")
DRAWINGS = Path("prosjektering/kjeller/tegninger/tegninger_grunnlag.json")
OUT = Path("prosjektering/kjeller/beregninger/soyler_maal_resultat.json")


def footing(vals: list[int], ceiling: float) -> dict:
    h, bottom_cm, length, width = vals
    top = ceiling - h / 100
    bottom = ceiling - bottom_cm / 100
    thick = top - bottom
    return {
        "topp": round(top, 2),
        "bunn": round(bottom, 2),
        "tykkelse_m": round(thick, 2),
        "plan_m": [length / 100, width / 100],
        "volum_m3": round(length / 100 * width / 100 * thick, 3),
    }


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    cols = {c["id"]: c for c in json.loads(DRAWINGS.read_text(encoding="utf-8"))["soyle_id"]["liste"]}
    ceiling, pit, teeth = d["tak_kote"], d["bunn_grop"], d["bunn_tenner"]

    measured = {}
    for key, vals in d["maal"].items():
        row, post = key.split("-")
        cid = f"{d['stolpe_til_rekke'][post]}-{d['rekke_til_akse'][row]}"
        f = footing(vals, ceiling)
        f["soyle_id"] = cid
        f["v"] = cols[cid]["v"] if cid in cols else None
        f["over_bunn_grop_m"] = round(f["bunn"] - pit, 2)
        f["i_gravevolumet"] = f["bunn"] > pit
        measured[key] = f

    unused = {k: footing(v, ceiling) for k, v in d["ubrukte"].items() if not k.startswith("_")}
    for f in unused.values():
        f["under_bunn_grop"] = f["topp"] < pit
        f["under_tennene"] = f["topp"] < teeth

    # Mean footing bottom per row against mean v of the row, straight-line fit.
    rows = {}
    for key, f in measured.items():
        rows.setdefault(key.split("-")[0], []).append(f)
    pts = [(mean(f["v"] for f in fs), mean(f["bunn"] for f in fs)) for fs in rows.values()]
    xm, ym = mean(p[0] for p in pts), mean(p[1] for p in pts)
    slope = sum((x - xm) * (y - ym) for x, y in pts) / sum((x - xm) ** 2 for x, _ in pts)
    icpt = ym - slope * xm
    # Unmeasured footings: plan area and top level as the mean of row 4 (nearest measured row).
    r4 = rows[max(rows)]
    area4 = mean(f["plan_m"][0] * f["plan_m"][1] for f in r4)
    top4 = mean(f["topp"] for f in r4)
    estimated = {}
    for group, ids in d["ikke_maalt"].items():
        if group.startswith("_"):
            continue
        for cid in ids:
            v = cols[cid]["v"]
            b = icpt + slope * v
            above_pit = max(0.0, top4 - max(b, pit))
            estimated[cid] = {"gruppe": group, "v": v, "bunn_estimat": round(b, 2), "under_bunn_grop": b < pit,
                              "volum_over_bunn_grop_estimat_m3": round(area4 * above_pit, 2)}

    in_pit = [f for f in measured.values() if f["i_gravevolumet"]]
    res = {
        "_metode": "Se scripts/kjeller_soyler_maal.py. Koter i NN2000, taket +4,10 (±0,15, AN1).",
        "maalte": measured,
        "ubrukte": unused,
        "per_rekke": {r: {"v_snitt": round(mean(f["v"] for f in fs), 2),
                          "bunn_min": min(f["bunn"] for f in fs), "bunn_maks": max(f["bunn"] for f in fs),
                          "bunn_snitt": round(mean(f["bunn"] for f in fs), 2)} for r, fs in sorted(rows.items())},
        "trend_bunn_mot_v": {"stigning_per_m": round(slope, 3), "konstant": round(icpt, 2)},
        "ikke_maalt_estimat": estimated,
        "oppsummering": {
            "maalte_antall": len(measured),
            "maalte_i_gravevolumet": len(in_pit),
            "maalte_dypere_enn_bunn_grop": len(measured) - len(in_pit),
            "minste_avstand_over_bunn_grop_m": min(f["over_bunn_grop_m"] for f in measured.values()),
            "volum_maalte_m3": round(sum(f["volum_m3"] for f in measured.values()), 2),
            "volum_ubrukte_m3": round(sum(f["volum_m3"] for f in unused.values()), 2),
            "ikke_maalt_antall": len(estimated),
            "ikke_maalt_estimert_under_bunn_grop": sum(1 for e in estimated.values() if e["under_bunn_grop"]),
            "ikke_maalt_volum_over_bunn_grop_estimat_m3": round(sum(e["volum_over_bunn_grop_estimat_m3"] for e in estimated.values()), 1),
            "ikke_maalt_forutsetning": f"plan {area4:.2f} m2 og topp +{top4:.2f} som snittet i rekke 4",
        },
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = res["oppsummering"]
    print(json.dumps(s, ensure_ascii=False))
    print(json.dumps(res["per_rekke"], ensure_ascii=False))
    print(json.dumps(res["trend_bunn_mot_v"]))
    print(json.dumps({k: v["bunn_estimat"] for k, v in estimated.items()}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
