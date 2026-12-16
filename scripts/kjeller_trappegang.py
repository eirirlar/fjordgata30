# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""
Foundation of the stairwell towards the north-east (Fjordgata 30, T197.70).

The stairwell (27.8 m2) stands in the outer zone between the stone wall and the canal, on the
reinforced slab of the outer zone (0.3 m on the terrain, notat_fundamenter_kanal.md) and on two of the
1983 concrete strips (rows E and F). It is part of the watertight tank up to +3.20, with a 0.70 m tank
slab (underside +1.00) on an infill between the outer-zone slab and the tank slab.

Checks:
  1. levels: infill thickness and volume, and how far the strips reach into the tank slab (stairwell)
     and into the blinding of the E-G extension (part of the main slab, bottom +0.85)
  2. uplift (NS-EN 1997-1 UPL) at the dimensioning water level, watertight at the tank slab or at the
     underside of the outer-zone slab
  3. ground pressure under the stairwell (ULS) against the bearing capacity of the fill sets, same
     method as kjeller_fundamenter_kanal.py
  4. settlement of the stairwell next to the tank: the extra local load on top of the zone loads that
     kjeller_setning.py uses, same method (Boussinesq, oedometer modulus)

Inputs: prosjektering/kjeller/beregninger/trappegang.json (and the files it names).
Output: prosjektering/kjeller/beregninger/trappegang_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_trappegang.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kjeller_fundamenter_kanal import bearing  # noqa: E402
from kjeller_setning import rect_factor  # noqa: E402

DATA = Path("prosjektering/kjeller/beregninger/trappegang.json")
G_ACC = 9.81


def load(path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def strip_top(st: dict, v: float) -> float:
    """Top of a concrete strip at v, linear between the wall end and the canal end (IFC)."""
    (v0, v1), t0, t1 = st["v"], st["z_mur"][1], st["z_kanal"][1]
    return t0 + (t1 - t0) * (v - v0) / (v1 - v0)


def above(st: dict, u: tuple, v: tuple, level: float, n: int = 400) -> dict:
    """How far the strip reaches above `level` inside the rectangle u x v: max height and volume."""
    w = max(0.0, min(st["u"][1], u[1]) - max(st["u"][0], u[0]))
    va, vb = max(st["v"][0], v[0]), min(st["v"][1], v[1])
    if w <= 0 or vb <= va:
        return {"bredde_i_rommet_m": 0.0, "maks_over_m": 0.0, "volum_m3": 0.0}
    vs = np.linspace(va, vb, n)
    h = np.maximum(np.array([strip_top(st, x) for x in vs]) - level, 0.0)
    return {"bredde_i_rommet_m": round(w, 2), "v": [round(va, 2), round(vb, 2)],
            "topp_m": [round(strip_top(st, va), 2), round(strip_top(st, vb), 2)],
            "maks_over_m": round(float(h.max()), 2), "volum_m3": round(float(np.trapezoid(h, vs) * w), 2)}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = load(DATA)
    src = d["leses_fra"]["v"]
    vi, fk, fkr, ef, ee, lb, br, inn, sj, sr, gp = (load(src[k]) for k in (
        "vanger_ifc", "fundamenter_kanal", "fundamenter_kanal_resultat", "egenvekt_for", "egenvekt_etter",
        "laster_bygg", "baereevne", "inndata", "setning", "setning_resultat", "graveplan"))

    gc, gw = fk["betong_kN_m3"]["v"], fk["vann_kN_m3"]["v"]
    u, v = d["rom"]["u"], d["rom"]["v"]
    area = (u[1] - u[0]) * (v[1] - v[0])
    uk, t_kar = d["karplate"]["uk"], d["karplate"]["tykkelse_m"]
    t_pl = fk["plate_landkar"]["v"]["tykkelse_m"]
    terr = d["terreng_under_rommet"]["v"]
    t_sel = d["terreng_under_rommet"]["valgt"]
    infill = {t: max(0.0, uk - (t + t_pl)) for t in terr}
    vol_walls, w_stair = d["vegger_m3"]["v"], d["trapp_kN"]["v"]

    # 1. levels and strips
    ext = gp["murer"]["eg_utvidelse"]
    tol = d["hoydesystem_usikkerhet_m"]["v"]
    strips = {}
    for name, idx in d["vanger_under"]["v"].items():
        st = vi["vanger"][idx]
        strips[name] = {
            "trapperommet_over_uk_karplate": above(st, u, v, uk),
            "utvidelsen_over_bunn_renseskikt": above(st, ext["u"], ext["v"], d["bunn_renseskikt_utvidelsen"]["v"]),
            "utvidelsen_over_bunn_renseskikt_hoydesystem_minus": above(
                st, ext["u"], ext["v"], d["bunn_renseskikt_utvidelsen"]["v"] + tol),
        }

    # 2. uplift (UPL), per terrain level
    w_dim = inn["vannstander"]["dim_vannstand"]["v"]
    f_stb, f_dst = inn["partialfaktorer"]["upl_G_stb"]["v"], inn["partialfaktorer"]["upl_G_dst"]["v"]
    g_tank = (area * t_kar + vol_walls) * gc + w_stair
    uplift = {}
    for t in terr:
        u1 = gw * (w_dim - uk) * area
        g2 = g_tank + area * (infill[t] + t_pl) * gc
        u2 = gw * (w_dim - t) * area
        uplift[str(t)] = {
            "tett_ved_karplata": {"G_kN": round(g_tank), "U_kN": round(u1), "forhold": round(f_stb * g_tank / (f_dst * u1), 2)},
            "tett_under_plata_i_landkaret": {"G_kN": round(g2), "U_kN": round(u2), "forhold": round(f_stb * g2 / (f_dst * u2), 2)},
        }

    # 3. ground pressure under the stairwell (ULS), same loads and method as kjeller_fundamenter_kanal.py
    ll = fkr["laster_landkar"]
    area_l = lb["soner"]["landkar"]["areal_m2"]
    walls_t = sum(parts.get("vegger (laft og svill)", {}).get("landkar", 0.0)
                  for parts in ef["tonn_per_etasje_del_sone"].values())
    g_walls = walls_t * G_ACC / area_l
    g_after = ll["fra_bygget_etter_egenvekt_kPa"]
    lf = fk["lastfaktorer"]["v"]

    def uls(g, q, s):
        return max(f["G"] * g + f["Q"] * f["psi0_Q"] * q + f["S"] * f["psi0_S"] * s for f in lf.values())

    gm, sets = br["materialkoeffisient"]["v"], br["sett"]["v"]
    b = min(u[1] - u[0], v[1] - v[0])
    p_plate = (gc - gw) * t_pl
    pressure = {}
    for t in terr:
        g_own = (g_tank + area * infill[t] * gc) / area
        g_tot = g_after + g_walls + g_own + gc * t_pl
        q_ed = uls(g_tot, ll["nyttelast_dimensjonerende_kPa"], ll["snø_kPa"])
        pressure[str(t)] = {
            "egen_vekt_trapperommet_kPa": round(g_own, 1),
            "grunntrykk_faktisk_kPa": round(g_tot + ll["nyttelast_faktisk_kPa"], 1),
            "grunntrykk_bruddgrense_kPa": round(q_ed, 1),
            "utnyttelse_bare_plata_rundt": {n: round(q_ed / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"],
                                                                     s["gamma_eff_kN_m3"], b, p_plate, gm), 2)
                                            for n, s in sets.items()},
            "utnyttelse_plata_og_egenvekt_rundt": {n: round(q_ed / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"],
                                                                            s["gamma_eff_kN_m3"], b, p_plate + g_after, gm), 2)
                                                   for n, s in sets.items()},
        }

    # 4. settlement: extra local load of the stairwell on top of the zone loads in kjeller_setning.py
    post = next(p for p in ee["poster"] if p["post"] == d["post_i_lastkjeden"]["v"])
    w_post = post["kN"]["landkar"]
    w_new = g_tank + area * infill[t_sel] * gc
    q_extra = w_new / area - w_post / area_l
    root = Path(src["setning"]).parent
    zones = {z["navn"]: z for z in load(root / sj["filer"]["soner"])["soner"]}
    sn = load(root / sj["filer"]["snitt"])
    kar = sn["kar"]
    zk, zl = zones["kjeller"], zones["landkar"]
    rects = {"kjeller": (zk["u"][0], zk["u"][1], max(zk["v"][0], kar["v"][0]), zk["v"][1]),
             "landkar": (zl["u"][0], zl["u"][1], zl["v"][0], zl["v"][1]),
             "trapperommet": (u[0], u[1], v[0], v[1])}
    bottom = sj["bunn_grop"]["v"]
    m_fill = sj["fyll"]["M_MPa"]["v"] * 1000
    dz = sj["lagtykkelse_integrasjon_m"]["v"]
    cb = sj["leire"]["bunn"]["valgt"]
    pts = d["setningspunkter"]["v"]

    def settlements(extra: float) -> dict:
        res = {}
        for phase in ("faktisk", "eurokode_psi2"):
            q = dict(sr["netto_kPa"][phase], trapperommet=extra)
            for pname, (pu, pv) in pts.items():
                vals = []
                for fb in sn["lag"]["fyll_bunn"]["verdier"]:
                    for m_clay in sj["leire"]["M_MPa"]["v"]:
                        s = 0.0
                        for zc in np.arange(bottom - dz / 2, cb, -dz):
                            ds = sum(q[k] * rect_factor(pu, pv, *rects[k], bottom - zc) for k in rects)
                            s += ds * dz / (m_fill if zc > fb else m_clay * 1000)
                        vals.append(round(s * 1000))
                res.setdefault(phase, {})[pname] = {"min_mm": min(vals), "maks_mm": max(vals)}
        return res

    def differences(st: dict) -> dict:
        out = {}
        for a, c in (("karet ved muren (innenfor)", "utvidelsen ved veggen mot trapperommet"),
                     ("karet ved muren (innenfor)", "trapperommet ved døra"),
                     ("utvidelsen ved veggen mot trapperommet", "trapperommet ved døra"),
                     ("karet ved muren (innenfor)", "midt i trapperommet")):
            dist = abs(pts[c][1] - pts[a][1])
            for phase in st:
                lo = st[phase][c]["min_mm"] - st[phase][a]["min_mm"]
                hi = st[phase][c]["maks_mm"] - st[phase][a]["maks_mm"]
                out.setdefault(f"{a} → {c}", {})[phase] = {
                    "avstand_m": round(dist, 2), "forskjell_mm": [lo, hi],
                    "helning": f"1/{round(dist * 1000 / max(abs(lo), abs(hi), 1))}"}
        return out

    settle = settlements(q_extra)
    settle_without = settlements(0.0)
    diffs = differences(settle)
    diffs_without = differences(settle_without)

    out = {
        "_om": "Laget av scripts/kjeller_trappegang.py fra trappegang.json.",
        "areal_m2": round(area, 1),
        "utstøping": {str(t): {"tykkelse_m": round(infill[t], 2), "volum_m3": round(area * infill[t], 1)} for t in terr},
        "vanger": strips,
        "oppdrift": uplift,
        "grunntrykk": pressure,
        "grunntrykk_hele_plata_i_landkaret_uten_trappegangen_kPa": fkr["plate_landkar"]["hele_plata"]["grunntrykk_kPa"],
        "setning": {"ekstra_lokal_last_kPa": round(q_extra, 1), "vekt_trapperommet_kN": round(w_new),
                    "posten_i_lastkjeden_kN": w_post, "punkter": settle, "forskjeller": diffs,
                    "uten_trapperommet": {"punkter": settle_without, "forskjeller": diffs_without}},
    }
    dst = DATA.with_name("trappegang_resultat.json")
    dst.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
