# /// script
# requires-python = ">=3.10"
# ///
"""
Design bearing capacity under the water table for the basement of Fjordgata 30 (T197.11):
effective stress analysis after Janbu, as in RIB's calculation 13.06.2025, for four soil sets and
five cases (pad, strip, slab locally, slab locally with surcharge, whole slab).

    sigma = Nq (p' + a) + 1/2 Ngamma gamma' B - a
    tan rho = tan phi / gamma_M
    Nq = (1 + sin rho) / (1 - sin rho) * exp(pi tan rho),  Ngamma = 1.5 (Nq - 1) tan rho
No shape factors.

Inputs with sources: prosjektering/kjeller/beregninger/baereevne.json.
Results: prosjektering/kjeller/beregninger/baereevne_resultat.json, and a table printed.

Usage (from the project root):
    uv run scripts/kjeller_baereevne.py
"""
from __future__ import annotations

import json
import sys
import math
from pathlib import Path

DATA = Path("prosjektering/kjeller/beregninger/baereevne.json")


def bearing(phi, a, gam, B, p, gm, a_div):
    rho = math.atan(math.tan(math.radians(phi)) / gm)
    a = a / gm if a_div else a
    nq = (1 + math.sin(rho)) / (1 - math.sin(rho)) * math.exp(math.pi * math.tan(rho))
    ng = 1.5 * (nq - 1) * math.tan(rho)
    return nq * (p + a) + 0.5 * ng * gam * B - a


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = json.loads(DATA.read_text(encoding="utf-8"))
    gm, a_div = d["materialkoeffisient"]["v"], d["attraksjon_deles_paa_materialkoeffisient"]["v"]
    k = d["kontroll_rib"]["v"]
    check = bearing(k["friksjonsvinkel"], k["attraksjon_kPa"], k["gamma_eff_kN_m3"], k["B_m"], k["p_eff_kPa"], gm, a_div)
    res = {"kontroll_rib_kPa": round(check), "rib_kPa": k["rib_kPa"], "tabell_kPa": {}}
    cases = d["tilfeller"]["v"]
    print(f"Kontroll mot RIB: {check:.0f} kPa (RIB {k['rib_kPa']} kPa)")
    print("| Sett | " + " | ".join(cases) + " |")
    for name, s in d["sett"]["v"].items():
        row = {c: round(bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"], x["B_m"], x["p_eff_kPa"], gm, a_div))
               for c, x in cases.items()}
        res["tabell_kPa"][name] = row
        print(f"| {name} | " + " | ".join(str(x) for x in row.values()) + " |")
    out = DATA.with_name("baereevne_resultat.json")
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
