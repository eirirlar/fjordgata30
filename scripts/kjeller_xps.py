# /// script
# requires-python = ">=3.10"
# ///
"""
Overslag for XPS under bunnplata i kjelleren (Fjordgata 30, T197.13): U-verdi for gulv på grunn
etter NS-EN ISO 13370, årlig varmetap, investering (XPS og ekstra graving) og nåverdi over 30 og 100 år,
for flere tykkelser og for kantisolasjon alene.

Inputs with sources: prosjektering/kjeller/beregninger/xps.json.
Results: prosjektering/kjeller/beregninger/xps_resultat.json, and a Markdown table printed.

Usage (from the project root):
    uv run scripts/kjeller_xps.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path

DATA = Path("prosjektering/kjeller/beregninger/xps.json")


def v(d, k):
    return d[k]["v"]


def u_slab(d, r_ins):
    """U-value of a slab on ground (ISO 13370, uninsulated edge), total floor insulation r_ins m2K/W."""
    A, P, lam = v(d, "plateareal_m2"), v(d, "omkrets_m"), v(d, "lambda_grunn_W_mK")
    B = 2 * A / P
    dt = v(d, "veggtykkelse_m") + lam * (v(d, "Rsi_m2K_W") + r_ins + v(d, "Rse_m2K_W"))
    if dt < B:
        return 2 * lam / (math.pi * B + dt) * math.log(math.pi * B / dt + 1), B, dt
    return lam / (0.457 * B + dt), B, dt


def npv(annual, years, rate):
    return annual * (1 - (1 + rate) ** -years) / rate


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    A, P, lam = v(d, "plateareal_m2"), v(d, "omkrets_m"), v(d, "lambda_grunn_W_mK")
    hours = 8760
    dT = v(d, "temperatur_inne_C") - v(d, "temperatur_ute_aarsmiddel_C")
    price, rate = v(d, "energipris_kr_kWh"), v(d, "realrente")
    lx = v(d, "lambda_xps_W_mK")
    u0, B, dt0 = u_slab(d, 0.0)
    q0 = u0 * A * dT * hours / 1000
    rows = []
    for t in v(d, "tykkelser_mm"):
        u, _, _ = u_slab(d, t / 1000 / lx)
        q = u * A * dT * hours / 1000
        if t == 0:
            inv = 0.0
        else:
            xps = A * (v(d, "xps_kr_m2_forste_50mm") + (t - 50) / 50 * v(d, "xps_kr_m2_per_ekstra_50mm"))
            dig = A * t / 1000 * v(d, "graving_kr_m3")
            inv = xps + dig
        saved = q0 - q
        rows.append({"tykkelse_mm": t, "U": round(u, 3), "varmetap_kWh": round(q, -1), "spart_kWh": round(saved, -1),
                     "investering_kr": round(inv, -3),
                     "naaverdi_30_kr": round(npv(saved * price, 30, rate) - inv, -3) if t else None,
                     "naaverdi_100_kr": round(npv(saved * price, 100, rate) - inv, -3) if t else None,
                     "naaverdi_30_udiskontert_kr": round(saved * price * 30 - inv, -3) if t else None,
                     "bunn_grop": round(0.90 - t / 1000, 3)})
    # edge insulation alone (ISO 13370 annex, horizontal edge insulation)
    e = v(d, "kantisolasjon")
    R_e = e["tykkelse_mm"] / 1000 / lx
    d_e = R_e * lam - e["tykkelse_mm"] / 1000  # additional equivalent thickness d' = R' * lambda
    D = e["bredde_m"]
    dpsi = -lam / math.pi * (math.log(D / dt0 + 1) - math.log(D / (dt0 + d_e) + 1))
    ue = u0 + 2 * dpsi / B
    qe = ue * A * dT * hours / 1000
    inv_e = P * e["kr_m"]
    rows.append({"tykkelse_mm": "kant", "U": round(ue, 3), "varmetap_kWh": round(qe, -1), "spart_kWh": round(q0 - qe, -1),
                 "investering_kr": round(inv_e, -3), "naaverdi_30_kr": round(npv((q0 - qe) * price, 30, rate) - inv_e, -3),
                 "naaverdi_100_kr": round(npv((q0 - qe) * price, 100, rate) - inv_e, -3),
                 "naaverdi_30_udiskontert_kr": round((q0 - qe) * price * 30 - inv_e, -3), "bunn_grop": 0.90})
    # 50 mm placed so that it does not create a sliding layer (notat_glidning.md):
    # A) under the plate without PE foil, cast directly on taped XPS, with the shear keys through the XPS
    #    (key area uninsulated, parallel-path U), B) on top of the plate under a reinforced topping.
    gl = v(d, "glidning")
    r50 = next(r for r in rows if r["tykkelse_mm"] == 50)
    u50, inv50 = r50["U"], A * v(d, "xps_kr_m2_forste_50mm") + A * 0.05 * v(d, "graving_kr_m3")
    teeth = gl["tenner"]
    a_keys = teeth["antall"] * teeth["lengde_m"] * teeth["bredde_m"]
    f = a_keys / A
    u_a = (1 - f) * u50 + f * u0
    inv_a = (A - a_keys) * (v(d, "xps_kr_m2_forste_50mm") + gl["skjoeter_tape_kr_m2"]) + A * 0.05 * v(d, "graving_kr_m3")
    inv_b = inv50 + A * gl["paastoep_kr_m2"] + A * gl["paastoep_tykkelse_m"] * v(d, "graving_kr_m3")
    for name, u, inv, bottom in [("50 mm under plata uten PE, tenner gjennom", u_a, inv_a, 0.85),
                                 ("50 mm over plata med påstøp", u50, inv_b, round(0.85 - gl["paastoep_tykkelse_m"], 3))]:
        q = u * A * dT * hours / 1000
        rows.append({"tykkelse_mm": name, "U": round(u, 3), "varmetap_kWh": round(q, -1), "spart_kWh": round(q0 - q, -1),
                     "investering_kr": round(inv, -3), "naaverdi_30_kr": round(npv((q0 - q) * price, 30, rate) - inv, -3),
                     "naaverdi_100_kr": round(npv((q0 - q) * price, 100, rate) - inv, -3),
                     "naaverdi_30_udiskontert_kr": round((q0 - q) * price * 30 - inv, -3), "bunn_grop": bottom,
                     "uisolert_andel_tenner": round(f, 3) if "tenner" in name else None,
                     # groundwater flow: 30 % larger heat loss both with and without insulation
                     "naaverdi_100_grunnvann_30pst_kr": round(npv(1.3 * (q0 - q) * price, 100, rate) - inv, -3)})
    # moisture: wet XPS conductivity for the chosen solution (keys through, under the plate)
    u50w, _, _ = u_slab(d, 0.05 / v(d, "lambda_xps_fuktig_W_mK"))
    u_aw = (1 - f) * u50w + f * u0
    qw = u_aw * A * dT * hours / 1000
    rows[-2]["fuktig_xps"] = {"U": round(u_aw, 3), "spart_kWh": round(q0 - qw, -1),
                              "naaverdi_100_kr": round(npv((q0 - qw) * price, 100, rate) - inv_a, -3)}
    # extra energy use against the reference building in the energy survey (floor at U = 0.18)
    u_ref = 0.18
    extra = {str(r["tykkelse_mm"]): round((r["U"] - u_ref) * A * dT * hours / 1000, -1) for r in rows
             if r["tykkelse_mm"] in (0, 50) or "tenner" in str(r["tykkelse_mm"])}
    print(f"Merforbruk mot referansebygget (U {u_ref}): {extra} kWh/år")
    out = DATA.with_name("xps_resultat.json")
    out.write_text(json.dumps({"B_m": round(B, 2), "merforbruk_mot_U018_kWh": extra, "rader": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
    print("| Under plata | U | Varmetap kWh/år | Spart kWh/år | Investering | NV 30 år | NV 100 år | Udiskontert 30 år | Bunn grop |")
    for r in rows:
        print("|", r["tykkelse_mm"], "|", r["U"], "|", r["varmetap_kWh"], "|", r["spart_kWh"], "|", r["investering_kr"], "|",
              r["naaverdi_30_kr"], "|", r["naaverdi_100_kr"], "|", r["naaverdi_30_udiskontert_kr"], "|", r["bunn_grop"], "|")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
