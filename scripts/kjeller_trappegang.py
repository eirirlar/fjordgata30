# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""
Foundation of the stairwell towards the north-east (Fjordgata 30, T197.70), recomputed 2026-12-19 with the
geometry the owner confirmed (trappegang_forstaelse.svg).

The stairwell stands in the outer zone between the stone wall and the canal, on the reinforced slab of
the outer zone (0.3 m on the terrain, notat_fundamenter_kanal.md) and on two of the 1983 concrete strips
(rows E and F). It is part of the watertight tank up to +3.20 (flood door towards the entrance room):
infill concrete from the outer-zone slab to the underside of the tank slab, tank slab (floor +1.70),
walls west, north and east, the lower flight from +1.70 to the platform at +3.0 (v 27.44-29.40), and
no voids below +3.0: the platform and the flight are either solid concrete or XPS cast into concrete.

For each alternative (trappegang.json, "alternativer": 0, B, B thin, A, A+B):
  1. weights and quantities
  2. uplift (NS-EN 1997-1 UPL) of the stairwell alone at the dimensioning water level (+3.20), and the
     thinnest tank slab that holds
  3. ground pressure under the stairwell (ULS) against the bearing capacity of the fill sets, same
     method as kjeller_fundamenter_kanal.py
  4. settlement (Boussinesq, oedometer modulus, same method and zones as kjeller_setning.py) with the
     stairwell as a rigid box (best-fit plane), and the criteria in "krav":
       - cast together with the tank: angular distortion at the transition <= 1/500
       - movement joint: step plus opening at the joint <= 20 mm, and the step at the door <= 20 mm,
         and the tank itself (extension in E-G) still within 1/500
Then, for the chosen alternative:
  5. the strips under the stairwell and the E-G extension: what must be chipped
  6. global stability towards the canal in a section through the stairwell, with the stairwell as a
     local load on top of the smeared outer-zone load (kjeller_skraaning.Section and search)

Inputs: prosjektering/kjeller/beregninger/trappegang.json (and the files it names).
Output: prosjektering/kjeller/beregninger/trappegang_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_trappegang.py [--no-stability]
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kjeller_fundamenter_kanal import bearing  # noqa: E402
from kjeller_setning import rect_factor  # noqa: E402
import kjeller_skraaning as sk  # noqa: E402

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
        return {"bredde_m": 0.0, "maks_over_m": 0.0, "volum_m3": 0.0}
    vs = np.linspace(va, vb, n)
    h = np.maximum(np.array([strip_top(st, x) for x in vs]) - level, 0.0)
    return {"bredde_m": round(w, 2), "v": [round(va, 2), round(vb, 2)],
            "topp_m": [round(strip_top(st, va), 2), round(strip_top(st, vb), 2)],
            "maks_over_m": round(float(h.max()), 2), "volum_m3": round(float(np.trapezoid(h, vs) * w), 2)}


class Geometry:
    """Stairwell geometry and the volumes of each part for a given tank slab and filling."""

    def __init__(self, d: dict):
        self.d = d
        w = d["vegger"]
        t = w["tykkelse_m"]
        self.room_u, self.room_v = d["rom"]["u"], d["rom"]["v"]
        self.fp_u = (self.room_u[0] - t, self.room_u[1] + t)
        self.fp_v = (self.room_v[0], self.room_v[1] + t)
        self.fp_area = (self.fp_u[1] - self.fp_u[0]) * (self.fp_v[1] - self.fp_v[0])
        self.room_w = self.room_u[1] - self.room_u[0]
        self.room_area = self.room_w * (self.room_v[1] - self.room_v[0])
        lv = d["nivaer"]
        self.floor, self.plat, self.edge_v = lv["gulv_nedre"], lv["plataa"], lv["kant_v"]
        self.wall_len = 2 * (self.fp_v[1] - self.fp_v[0]) + self.room_w
        self.wall_h = w["topp"] - self.floor
        fl = d["nedre_trapp"]
        self.fl_w = fl["u"][1] - fl["u"][0]
        self.fl_run = fl["v"][1] - fl["v"][0]
        self.fl_n = fl["opptrinn"]

    def volumes(self, t_slab: float, filling: str, terrain: float, t_outer: float) -> dict:
        x = self.d["xps_fylling"]
        h = self.plat - self.floor
        uk = self.floor - t_slab
        plat_area = self.room_w * (self.room_v[1] - self.edge_v)
        rise, tread = h / self.fl_n, self.fl_run / (self.fl_n - 1)
        fl_solid = self.fl_w * (self.fl_run * h / 2 + self.fl_n * rise * tread / 2)
        if filling == "betong":
            plat_c, plat_x = plat_area * h, 0.0
            fl_c, fl_x = fl_solid, 0.0
        else:
            front = (self.room_w - self.fl_w) * h * x["front_plataa_m"]
            plat_c = plat_area * x["dekke_plataa_m"] + front
            plat_x = plat_area * (h - x["dekke_plataa_m"]) - front    # the front closes the block towards the floor
            waist = self.fl_w * math.hypot(self.fl_run, h) * x["trapp_lop_m"]
            steps = self.fl_w * self.fl_n * rise * tread / 2
            sides = 2 * (self.fl_run * h / 2) * x["trapp_sider_m"]
            fl_c = waist + steps + sides
            fl_x = max(fl_solid - fl_c, 0.0)
        return {
            "underkant_karplate": round(uk, 2),
            "utstoping_tykkelse_m": round(max(0.0, uk - (terrain + t_outer)), 2),
            "utstoping_m3": self.fp_area * max(0.0, uk - (terrain + t_outer)),
            "karplate_m3": self.fp_area * t_slab,
            "vegger_m2": self.wall_len * self.wall_h,
            "vegger_m3": self.wall_len * self.wall_h * self.d["vegger"]["tykkelse_m"],
            "plataa_betong_m3": plat_c, "plataa_xps_m3": plat_x,
            "trapp_betong_m3": fl_c, "trapp_xps_m3": fl_x,
        }


def round_dict(x: dict, nd: int = 1) -> dict:
    return {k: (round(v, nd) if isinstance(v, float) else v) for k, v in x.items()}


# --- global stability in a section through the stairwell (worker must be at module level) -------------

class BoxSection(sk.Section):
    """Section of kjeller_skraaning.py with the stairwell as an extra local surface load."""

    def __init__(self, *args, box=None, **kw):
        super().__init__(*args, **kw)
        self.box = box

    def surcharge(self, v):
        q = super().surcharge(v)
        if self.box is not None and self.box[0] <= v <= self.box[1]:
            q += self.box[2]
        return q


def run_stability(job):
    sd, case, fb, (cname, su0, sui), phase, var, box = job
    sec = BoxSection(sd, case, fb, su0, sui, phase=phase, strips=var["strips"], local=var["lokalt"], box=box)
    best, best_tank = sk.search(sec)
    return {"fase": phase, "tilfelle": case["navn"], "leire": cname, "med_trapperommet": box is not None,
            "min": sk.as_dict(best), "tank": sk.as_dict(best_tank)}


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-stability", action="store_true", help="skip the global stability (slow part)")
    args = ap.parse_args(argv)

    d = load(DATA)
    src = d["leses_fra"]["v"]
    vi, fk, fkr, ef, ee, lb, br, inn, sj, sr, gp = (load(src[k]) for k in (
        "vanger_ifc", "fundamenter_kanal", "fundamenter_kanal_resultat", "egenvekt_for", "egenvekt_etter",
        "laster_bygg", "baereevne", "inndata", "setning", "setning_resultat", "graveplan"))
    gc, gw = fk["betong_kN_m3"]["v"], fk["vann_kN_m3"]["v"]
    geo = Geometry(d)
    t_outer = fk["plate_landkar"]["v"]["tykkelse_m"]
    terr, t_sel = d["terreng_under_rommet"]["v"], d["terreng_under_rommet"]["valgt"]
    w_dim = inn["vannstander"]["dim_vannstand"]["v"]
    w_up = inn["vannstander"][d["oppdrift_vannstand"]["v"]]["v"]          # same level as the tank (+3.35)
    f_stb, f_dst = inn["partialfaktorer"]["upl_G_stb"]["v"], inn["partialfaktorer"]["upl_G_dst"]["v"]
    g_xps = d["xps_fylling"]["tyngde_xps_kN_m3"]
    w_upper = d["ovre_trapp_kN"]["v"]
    ks = d["karplate"]

    # concrete of the outer-zone slab and the strips inside the footprint (anchored variant: tied to the box)
    def under_footprint() -> float:
        vol_strips, w_strips = 0.0, 0.0
        for idx in d["vanger_under"]["v"].values():
            st = vi["vanger"][idx]
            w = max(0.0, min(st["u"][1], geo.fp_u[1]) - max(st["u"][0], geo.fp_u[0]))
            ln = max(0.0, min(st["v"][1], geo.fp_v[1]) - max(st["v"][0], geo.fp_v[0]))
            vol_strips += w * ln * st["tykkelse_m"]
            w_strips += w * ln
        return vol_strips + (geo.fp_area - w_strips) * t_outer

    v_under = under_footprint()

    def weights(t_slab: float, a: dict, terrain: float) -> dict:
        vol = geo.volumes(t_slab, a["fylling"], terrain, t_outer)
        conc_tank = vol["karplate_m3"] + vol["vegger_m3"] + vol["plataa_betong_m3"] + vol["trapp_betong_m3"]
        g_tank = conc_tank * gc + (vol["plataa_xps_m3"] + vol["trapp_xps_m3"]) * g_xps + w_upper
        if a.get("forankret"):
            # XPS between the outer-zone slab and the tank slab; the box is tied to the slab and the strips,
            # so the water presses on the underside of the XPS and their submerged weight holds it down.
            # Concrete edge around the XPS, and the slab and wall ends thickened at the joint (waterstop width)
            fa = d["forankring"]
            h_x = vol["underkant_karplate"] - (terrain + t_outer)
            perim = 2 * ((geo.fp_u[1] - geo.fp_u[0]) + (geo.fp_v[1] - geo.fp_v[0]))
            edge = perim * fa["kant_m"] * max(h_x, 0.0)
            th = fa["fortykning_ved_fugen"]
            thick = (max(th["tykkelse_m"] - t_slab, 0.0) * th["bredde_m"] * (geo.fp_u[1] - geo.fp_u[0])
                     + 2 * (th["tykkelse_m"] - d["vegger"]["tykkelse_m"]) * th["pilaster_lengde_m"] * geo.wall_h)
            vol["kant_og_fortykning_m3"] = edge + thick
            vol["utstoping_m3"] = max(vol["utstoping_m3"] - edge - max(th["tykkelse_m"] - t_slab, 0.0) * th["bredde_m"]
                                      * (geo.fp_u[1] - geo.fp_u[0]), 0.0)
            g_tank += (edge + thick) * gc
            g_all = g_tank + vol["utstoping_m3"] * g_xps
            u_up = gw * (w_up - (terrain + t_outer)) * geo.fp_area
            g_stb = g_all + (gc - gw) * v_under
        else:
            g_all = g_tank + vol["utstoping_m3"] * gc
            u_up = gw * (w_up - vol["underkant_karplate"]) * geo.fp_area
            g_stb = g_tank
        return {"vol": vol, "G_kar_kN": g_stb, "G_alt_kN": g_all, "U_kN": u_up,
                "oppdrift_forhold": f_stb * g_stb / (f_dst * u_up)}

    def thinnest(a: dict) -> float:
        t = ks["min_tykkelse_m"]
        while weights(t, a, t_sel)["oppdrift_forhold"] < 1.0 and t < 1.5:
            t = round(t + ks["trinn_m"], 2)
        return t

    alts = {}
    for name, a in d["alternativer"]["v"].items():
        t_slab = ks["tykkelse_m"] if a["karplate"] == "standard" else thinnest(a)
        alts[name] = dict(a, t_slab=t_slab, w={str(t): weights(t_slab, a, t) for t in terr})

    # ---- 3. ground pressure under the stairwell (ULS), as kjeller_fundamenter_kanal.py -------------------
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
    b = min(geo.fp_u[1] - geo.fp_u[0], geo.fp_v[1] - geo.fp_v[0])
    p_plate = (gc - gw) * t_outer

    def pressure(w: dict) -> dict:
        g_own = w["G_alt_kN"] / geo.fp_area
        g_tot = g_after + g_walls + g_own + gc * t_outer
        q_ed = uls(g_tot, ll["nyttelast_dimensjonerende_kPa"], ll["snø_kPa"])
        return {
            "egenvekt_trapperommet_kPa": round(g_own, 1),
            "grunntrykk_faktisk_kPa": round(g_tot + ll["nyttelast_faktisk_kPa"], 1),
            "grunntrykk_bruddgrense_kPa": round(q_ed, 1),
            "utnyttelse_bare_plata_rundt": {n: round(q_ed / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"],
                                                                     s["gamma_eff_kN_m3"], b, p_plate, gm), 2)
                                            for n, s in sets.items()},
            "utnyttelse_plata_og_egenvekt_rundt": {n: round(q_ed / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"],
                                                                            s["gamma_eff_kN_m3"], b, p_plate + g_after, gm), 2)
                                                   for n, s in sets.items()},
        }

    # ---- 4. settlement ------------------------------------------------------------------------------------
    post_name = d["post_i_lastkjeden"]["v"]
    post = next(p for p in ee["poster"] if p["post"] in (post_name, d["post_i_lastkjeden"]["tidligere_navn"]))
    w_post = post["kN"]["landkar"]
    root = Path(src["setning"]).parent
    zones = {z["navn"]: z for z in load(root / sj["filer"]["soner"])["soner"]}
    sn = load(root / sj["filer"]["snitt"])
    kar = sn["kar"]
    zk, zl = zones["kjeller"], zones["landkar"]
    rects = {"kjeller": (zk["u"][0], zk["u"][1], max(zk["v"][0], kar["v"][0]), zk["v"][1]),
             "landkar": (zl["u"][0], zl["u"][1], zl["v"][0], zl["v"][1]),
             "trapperommet": (geo.fp_u[0], geo.fp_u[1], geo.fp_v[0], geo.fp_v[1])}
    bottom = sj["bunn_grop"]["v"]
    m_fill = sj["fyll"]["M_MPa"]["v"] * 1000
    dz = sj["lagtykkelse_integrasjon_m"]["v"]
    cb = sj["leire"]["bunn"]["valgt"]
    zc = np.arange(bottom - dz / 2, cb, -dz)
    combos = [(fb, mc) for fb in sn["lag"]["fyll_bunn"]["verdier"] for mc in sj["leire"]["M_MPa"]["v"]]
    inv_m = {c: np.where(zc > c[0], 1.0 / m_fill, 1.0 / (c[1] * 1000)) for c in combos}
    sp = d["setningsprofil"]
    n_grid = sp["rutenett_trapperommet"]
    gu = np.linspace(geo.fp_u[0], geo.fp_u[1], n_grid + 1)
    gv = np.linspace(geo.fp_v[0], geo.fp_v[1], n_grid + 1)
    grid = [(0.5 * (gu[i] + gu[i + 1]), 0.5 * (gv[j] + gv[j + 1])) for i in range(n_grid) for j in range(n_grid)]
    line_pts = [(u, v) for u in sp["u"] for v in (sp["v_karet"], sp["v_muren"], sp["v_utvidelsen"])]
    infl = {}
    for p in grid + line_pts:
        infl[p] = {k: np.array([rect_factor(p[0], p[1], *r, bottom - z) for z in zc]) for k, r in rects.items()}
    uc, vc = np.mean([g[0] for g in grid]), np.mean([g[1] for g in grid])
    A = np.array([[1.0, g[0] - uc, g[1] - vc] for g in grid])
    v_joint = geo.fp_v[0]

    def settle_mm(p, q: dict, combo) -> float:
        ds = sum(q[k] * infl[p][k] for k in q)
        return float(np.sum(ds * dz * inv_m[combo]) * 1000)

    def settlement_case(w_box: float, joint: bool, uk: float, phase: str) -> dict:
        q_l = sr["netto_kPa"][phase]["landkar"] - w_post / area_l
        q = {"kjeller": sr["netto_kPa"][phase]["kjeller"], "landkar": q_l, "trapperommet": w_box / geo.fp_area}
        q0 = dict(q, trapperommet=0.0)
        rows = []
        for combo in combos:
            sg = np.array([settle_mm(p, q, combo) for p in grid])
            coef, *_ = np.linalg.lstsq(A, sg, rcond=None)
            for u in sp["u"]:
                s_k, s_m, s_e = (settle_mm((u, v), q, combo) for v in (sp["v_karet"], sp["v_muren"], sp["v_utvidelsen"]))
                s_k0, s_m0, s_e0 = (settle_mm((u, v), q0, combo) for v in (sp["v_karet"], sp["v_muren"], sp["v_utvidelsen"]))
                s_box = coef[0] + coef[1] * (u - uc) + coef[2] * (v_joint - vc)
                tilt_tank = (s_m - s_k) / (sp["v_muren"] - sp["v_karet"])
                tilt_ext = (s_e - s_m) / (sp["v_utvidelsen"] - sp["v_muren"])
                row = {"fyll_bunn": combo[0], "M_leire": combo[1], "u": u,
                       "karet": round(s_k), "muren": round(s_m), "utvidelsen": round(s_e),
                       "trapperommet_ved_fugen": round(s_box), "trapperommet_middel": round(coef[0]),
                       "helning_trapperommet": coef[2] / 1000,
                       "beta_utvidelsen": (tilt_ext - tilt_tank) / 1000,
                       "beta_utvidelsen_uten": ((s_e0 - s_m0) / (sp["v_utvidelsen"] - sp["v_muren"])
                                                - (s_m0 - s_k0) / (sp["v_muren"] - sp["v_karet"])) / 1000}
                if joint:
                    step_dragged = s_box - s_e
                    step_free = s_box - s_e0
                    opening = (coef[2] - tilt_ext) * (w_dim - uk)          # mm (slope in mm/m times m)
                    row.update(sprang_mm=step_dragged, sprang_ovre_mm=step_free, apning_mm=opening,
                               samlet_mm=math.hypot(max(step_dragged, step_free), opening))
                else:
                    row["beta_overgangen"] = ((s_box - s_m) / (v_joint - sp["v_muren"]) - tilt_tank) / 1000
                rows.append(row)
        return {"rader": rows}

    fbd = d["fugebaand"]
    th_j = d["forankring"]["fortykning_ved_fugen"]
    z_band = geo.floor - th_j["tykkelse_m"] / 2
    head = w_dim - z_band
    cap_fm = float(np.interp(head, fbd["kapasitet_vanntrykk_m"], fbd["kapasitet_bevegelse_mm"]))
    jd = d["fuge"]
    cap = float(jd["omega"]["kapasitet_mm"])               # clamped Omega profile, the joint chosen

    def summarize(case: dict, joint: bool) -> dict:
        rows = case["rader"]
        out = {
            "karet_mm": [min(r["karet"] for r in rows), max(r["karet"] for r in rows)],
            "muren_mm": [min(r["muren"] for r in rows), max(r["muren"] for r in rows)],
            "utvidelsen_mm": [min(r["utvidelsen"] for r in rows), max(r["utvidelsen"] for r in rows)],
            "trapperommet_middel_mm": [min(r["trapperommet_middel"] for r in rows), max(r["trapperommet_middel"] for r in rows)],
            "trapperommet_helning_mot_kanalen": f"1/{round(1 / max(abs(r['helning_trapperommet']) for r in rows))}",
            "utvidelsen_vinkelendring_maks": f"1/{round(1 / max(abs(r['beta_utvidelsen']) for r in rows))}",
            "utvidelsen_vinkelendring_uten_trapperommet": f"1/{round(1 / max(abs(r['beta_utvidelsen_uten']) for r in rows))}",
            "utvidelsen_innenfor_krav": bool(max(abs(r["beta_utvidelsen"]) for r in rows) <= 1 / d["krav"]["stopeskjot_vinkelendring"]["v"]),
        }
        if joint:
            out.update(
                sprang_ved_fugen_mm=[round(min(r["sprang_mm"] for r in rows)), round(max(r["sprang_ovre_mm"] for r in rows))],
                apning_mm=round(max(abs(r["apning_mm"]) for r in rows)),
                samlet_bevegelse_maks_mm=round(max(r["samlet_mm"] for r in rows)),
            )
            # the joint: total movement against the waterstop capacity (the door is handled by the floor level)
            out["innenfor_krav"] = bool(out["samlet_bevegelse_maks_mm"] <= cap)
        else:
            bmax = max(abs(r["beta_overgangen"]) for r in rows)
            out.update(vinkelendring_overgangen_maks=f"1/{round(1 / bmax)}",
                       innenfor_krav=bool(bmax <= 1 / d["krav"]["stopeskjot_vinkelendring"]["v"]))
        # worst value per clay modulus and fill bottom (shows what the CPTU sounding must show)
        per = {}
        for r in rows:
            key = f"M {r['M_leire']} MPa, fyll til {r['fyll_bunn']}"
            ku = key + ", utvidelsen 1/x"
            per[ku] = min(per.get(ku, 1e9), round(1 / max(abs(r["beta_utvidelsen"]), 1e-9)))
            if joint:
                val = max(r["sprang_mm"], r["sprang_ovre_mm"])
                per[key] = max(per.get(key, 0), round(val))
                key2 = key + ", samlet"
                per[key2] = max(per.get(key2, 0), round(r["samlet_mm"]))
            else:
                per[key] = max(per.get(key, 0.0), abs(r["beta_overgangen"]))
        if not joint:
            per = {k: (v if k.endswith("1/x") else f"1/{round(1 / v)}") for k, v in per.items()}
        out["per_leire_og_fyll"] = per
        return out

    results = {}
    for name, a in alts.items():
        w = a["w"][str(t_sel)]
        vol = w["vol"]
        res = {
            "navn": a["navn"], "karplate_m": a["t_slab"], "underkant_karplate": vol["underkant_karplate"],
            "fuge": a["fuge"],
            "volumer_m3": round_dict({k: v for k, v in vol.items() if k.endswith("m3")}),
            "vekt_kN": {"over_plata_i_landkaret": round(w["G_alt_kN"]), "mot_oppdrift": round(w["G_kar_kN"])},
            "oppdrift_ved_dim_vannstand": {"G_kN": round(w["G_kar_kN"]), "U_kN": round(w["U_kN"]),
                                           "forhold": round(w["oppdrift_forhold"], 2)},
            "grunntrykk": {t: pressure(a["w"][t]) for t in a["w"]},
            "setning": {},
        }
        for phase in ("faktisk", "eurokode_psi2"):
            case = settlement_case(w["G_alt_kN"], a["fuge"], vol["underkant_karplate"], phase)
            res["setning"][phase] = summarize(case, a["fuge"])
        res["innenfor_krav"] = res["setning"][jd["lastfase"]]["innenfor_krav"]
        results[name] = res

    # ---- C, D and E (only needed when A and B do not hold) -------------------------------------------------
    c = d["alternativ_C"]
    vol_c = geo.volumes(c["plate_m"], "betong", t_sel, t_outer)
    fill_c = geo.fp_area * max(0.0, geo.floor - c["plate_m"] - (t_sel + t_outer)) * c["fylling_kN_m3"]
    plat_area = geo.room_w * (geo.room_v[1] - geo.edge_v)
    w_c = (vol_c["karplate_m3"] + vol_c["vegger_m3"] + plat_area * c["plataa_dekke_m"]) * gc + fill_c + c["trapp_kN"] + w_upper
    case_c = settlement_case(w_c, True, geo.floor - c["plate_m"], jd["lastfase"])
    sum_c = summarize(case_c, True)
    results["C"] = {"navn": "Trapperommet utenfor karet, flomdør mot kjelleren (fylles ved høyvann)",
                    "vekt_kN": {"over_plata_i_landkaret": round(w_c)},
                    "setning": {jd["lastfase"]: {k: sum_c[k] for k in ("trapperommet_middel_mm", "sprang_ved_fugen_mm",
                                                                  "utvidelsen_vinkelendring_maks", "per_leire_og_fyll")}},
                    "innenfor_krav": bool(sum_c["samlet_bevegelse_maks_mm"] <= cap)}
    # E: the stairwell on piles to depth (taken as not settling); the tank settles as without the stairwell
    case_e = settlement_case(0.0, True, geo.floor - ks["tykkelse_m"], jd["lastfase"])
    e_rows = case_e["rader"]
    per_e = {}
    for r in e_rows:
        key = f"M {r['M_leire']} MPa, fyll til {r['fyll_bunn']}"
        per_e[key] = max(per_e.get(key, 0), r["utvidelsen"])
    results["E"] = {"navn": "Trapperommet på peler (setter seg ikke), karet setter seg som uten trapperommet",
                    "sprang_ved_fugen_mm": [min(r["utvidelsen"] for r in e_rows), max(r["utvidelsen"] for r in e_rows)],
                    "per_leire_og_fyll": per_e,
                    "innenfor_krav": bool(max(r["utvidelsen"] for r in e_rows) <= cap)}
    # D: consolidation time of the clay layer (double drained), for the assumed range of cv
    fb_sel = load(Path(src["skraaning"]))["lag"]["fyll_bunn"]["valgt"]
    h_dr = (fb_sel - cb) / 2
    results["D"] = {"navn": "Forbelastning før fugen eller skjøten lukkes",
                    "leire_tykkelse_m": round(fb_sel - cb, 1), "dreneringslengde_m": round(h_dr, 2),
                    "tid_90_prosent_aar": {str(cv): round(0.848 * h_dr ** 2 / cv, 1) for cv in d["alternativ_D"]["cv_m2_per_aar"]},
                    "innenfor_krav": None}

    chosen = d["valgt_alternativ"]["v"]
    ch = alts[chosen]
    wch = ch["w"][str(t_sel)]

    # ---- time: how much of the step comes before the joint is closed and the door is mounted ---------------
    def consolidation(cv: float, t: float, h_dr: float) -> float:
        tv = cv * t / h_dr ** 2
        return math.sqrt(4 * tv / math.pi) if tv < 0.2827 else 1 - 8 / math.pi ** 2 * math.exp(-math.pi ** 2 * tv / 4)

    tf = d["tidsforlop"]
    fb_sel = load(Path(src["skraaning"]))["lag"]["fyll_bunn"]["valgt"]
    h_dr = (fb_sel - cb) / 2
    q_box = {"trapperommet": wch["G_alt_kN"] / geo.fp_area}
    uk_ch = wch["vol"]["underkant_karplate"]

    def parts(combo, phase):
        """Box plane coefficients and extension settlement, split in box load (fill, clay) and zone loads."""
        q_zone = {"kjeller": sr["netto_kPa"][phase]["kjeller"], "landkar": sr["netto_kPa"][phase]["landkar"] - w_post / area_l}
        inv_f = np.where(zc > combo[0], 1.0 / m_fill, 0.0)
        inv_c = inv_m[combo] - inv_f
        def s(p, q, inv):
            return float(np.sum(sum(q[k] * infl[p][k] for k in q) * dz * inv) * 1000)
        out = {}
        for name, q, inv in (("box_fill", q_box, inv_f), ("box_clay", q_box, inv_c), ("zone", q_zone, inv_m[combo])):
            coef, *_ = np.linalg.lstsq(A, np.array([s(p, q, inv) for p in grid]), rcond=None)
            ext = {u: s((u, sp["v_utvidelsen"]), q, inv) for u in sp["u"]}
            mur = {u: s((u, sp["v_muren"]), q, inv) for u in sp["u"]}
            out[name] = (coef, ext, mur)
        return out

    splits = {ph: {c: parts(c, ph) for c in combos} for ph in ("faktisk", jd["lastfase"])}
    split = splits["faktisk"]

    # creep of the XPS under the box: CC(2/1.5/50) linear in the pressure, at least the given minimum
    xk = jd["xps_kryp"]
    p_xps = (wch["G_alt_kN"] - wch["vol"].get("kant_og_fortykning_m3", 0.0) * gc) / geo.fp_area
    h_xps = max(uk_ch - (t_sel + t_outer), 0.0)
    creep_calc = h_xps * 1000 * xk["cc_deformasjon"] * p_xps / xk["cc_kPa"]
    creep = max(creep_calc, xk["minst_mm"])
    vx_extra = jd["krymp_mm"] + jd["glidning_karet_mm"]

    pile_cfg = jd.get("peler_under_nordenden")
    pile_ratio = pile_a = None
    if pile_cfg:
        L_box = geo.fp_v[1] - geo.fp_v[0]
        pile_a = pile_cfg["v_fra"] - geo.fp_v[0]
        if 0 < pile_a < L_box:
            pile_ratio = 3 * L_box * (pile_a - L_box / 2) / pile_a ** 2
            pile_share = 1 - 3 * (pile_a - L_box / 2) / (2 * pile_a)

    def after(t: float, cv: float, phase: str = "faktisk", extras: bool = False, preset: float = 0.0) -> dict:
        """Largest step and resulting movement at the joint that come after time t (box loaded at 0, zone
        loads after t). Upper bound: the tank does not follow the trough of the box. With extras: XPS creep in
        vy, shrinkage and sliding of the tank in vx, and a preset offset of the profile in vy."""
        uc_ = consolidation(cv, t, h_dr)
        worst, worst_tot, per = 0.0, 0.0, {}
        for c, pt in splits[phase].items():
            for u in sp["u"]:
                def at(name, frac):
                    coef, ext, mur = pt[name]
                    box = coef[0] + coef[1] * (u - uc) + coef[2] * (v_joint - vc)
                    tilt_box = coef[2]
                    if pile_ratio is not None and name.startswith("box"):
                        # the box is held by the piles at its north end and turns about them (rigid body)
                        box = pile_ratio * (coef[0] + coef[1] * (u - uc))
                        tilt_box = -box / pile_a
                    tilt_ext = (ext[u] - mur[u]) / (sp["v_utvidelsen"] - sp["v_muren"])
                    return frac * box, frac * tilt_box, frac * tilt_ext, frac * ext[u]
                b1, tb1, te1, _ = at("box_clay", 1 - uc_)
                if t == 0.0:
                    bf, tbf, tef, _ = at("box_fill", 1.0)
                    b1, tb1, te1 = b1 + bf, tb1 + tbf, te1 + tef
                b2, tb2, te2, e2 = at("zone", 1.0)
                step = b1 + b2 - e2
                opening = abs((tb1 + tb2) - (te1 + te2)) * (w_up - uk_ch)
                vy, vx = step, opening
                if extras:
                    vy = step + creep
                    vx = opening + vx_extra
                vy_eff = max(preset, abs(vy - preset))
                tot = math.hypot(vy_eff, vx)
                worst, worst_tot = max(worst, vy), max(worst_tot, tot)
                key = f"M {c[1]} MPa, fyll til {c[0]}"
                per[key] = max(per.get(key, 0), round(tot))
        return {"U_leire": round(uc_, 2), "sprang_mm": round(worst), "samlet_mm": round(worst_tot), "per_leire_og_fyll": per}

    cvs = d["alternativ_D"]["cv_m2_per_aar"]
    t_close = tf["trapperommet_ferdig_for_hovedplata_aar"]
    timing = {
        "dreneringslengde_m": round(h_dr, 2),
        "lastfase_fugen": jd["lastfase"],
        "totalt": after(0.0, cvs[0]),
        "etter_at_fugen_lukkes": {str(cv): after(t_close, cv) for cv in cvs},
        "etter_at_doren_monteres": {str(cv): after(tf["dor_montert_etter_aar"], cv) for cv in cvs},
        "etter_avretting": {str(cv): after(tf["avretting_etter_aar"], cv) for cv in cvs},
        "psi2_etter_at_doren_monteres": {str(cv): after(tf["dor_montert_etter_aar"], cv, jd["lastfase"]) for cv in cvs},
        "psi2_etter_avretting": {str(cv): after(tf["avretting_etter_aar"], cv, jd["lastfase"]) for cv in cvs},
    }

    # ---- the joint: movement with psi2 and all clays, with and without the box-first sequence ---------------
    ph = jd["lastfase"]
    pre = jd["forhandsforskyvning_mm"]
    no_seq = after(0.0, cvs[0], ph, extras=True)
    seq = after(t_close, cvs[0], ph, extras=True)
    no_seq_pre = after(0.0, cvs[0], ph, extras=True, preset=pre)
    head_omega = w_up - z_band
    joint = {
        "lastfase": ph,
        "xps_kryp_mm": {"regnet": round(creep_calc, 1), "brukt": round(creep, 1), "trykk_kPa": round(p_xps, 1), "xps_m": round(h_xps, 2)},
        "vx_tillegg_mm": {"svinn": jd["krymp_mm"], "glidning_av_karet": jd["glidning_karet_mm"]},
        "uten_byggefolge": no_seq,
        "kassen_forst": seq,
        "uten_byggefolge_med_forhandsforskyvning": no_seq_pre,
        "forhandsforskyvning_mm": pre,
        "omega": {"produkt": jd["omega"]["produkt"], "kapasitet_mm": cap, "kapasitet_ved_bar": jd["omega"]["vanntrykk_bar"],
                  "vanntrykk_her_bar": round(head_omega / 10, 2),
                  "utnyttelse_uten_byggefolge": round(no_seq["samlet_mm"] / cap, 2),
                  "utnyttelse_kassen_forst": round(seq["samlet_mm"] / cap, 2),
                  "utnyttelse_dimensjonerende": round(no_seq_pre["samlet_mm"] / cap, 2)},
        "peler_under_nordenden": None if pile_ratio is None else {
            "v_fra": pile_cfg["v_fra"], "lengde_paa_grunnen_m": round(pile_a, 2), "setning_ved_fugen_ganger": round(pile_ratio, 2),
            "andel_av_kassens_last_paa_pelene": round(pile_share, 2), "last_paa_pelene_kN": round(pile_share * wch["G_alt_kN"])},
        "fm500_innstopt": {"kapasitet_mm": round(cap_fm, 1), "vanntrykk_m": round(head, 2),
                           "faktisk_last_kassen_forst_mm": timing["etter_at_fugen_lukkes"][str(cvs[0])]["samlet_mm"]},
    }
    # tilt of the box from the same rigid rotation as the opening, and the horizontal movement at the top of the walls
    def tilt_of(combo, u, phase):
        pt = splits[phase][combo]
        tilt = 0.0
        for name in ("box_fill", "box_clay", "zone"):
            coef, ext, mur = pt[name]
            if pile_ratio is not None and name.startswith("box"):
                tilt += -pile_ratio * (coef[0] + coef[1] * (u - uc)) / pile_a
            else:
                tilt += coef[2]
        return tilt / 1000.0                                  # rad (mm per m / 1000)

    hcfg = jd["helning"]
    height = hcfg["topp_vegg"] - uk_ch
    tilt_res = {}
    for ph in ("faktisk", jd["lastfase"]):
        for mc in sorted({c[1] for c in combos}):
            t_max = max(abs(tilt_of(c, u, ph)) for c in combos if c[1] == mc for u in sp["u"])
            tilt_res.setdefault(ph, {})[f"M {mc} MPa"] = {"helning_rad": round(t_max, 4),
                                                           "helning_1_til": round(1 / t_max) if t_max > 0 else None,
                                                           "vannrett_i_toppen_mm": round(t_max * height * 1000)}
    joint["helning_av_kassen"] = {"hoyde_m": round(height, 2), **tilt_res}

    # decision rule: what a measured clay stiffness changes (psi2, with extras, no sequence, no preset)
    rule = {}
    for mc in sj["leire"]["M_MPa"]["v"]:
        vals = [v for k, v in no_seq["per_leire_og_fyll"].items() if k.startswith(f"M {mc} MPa")]
        rule[f"M {mc} MPa"] = {"samlet_mm": [min(vals), max(vals)], "fm500_holder": bool(max(vals) <= 0.8 * cap_fm)}
    joint["beslutningsregel"] = rule

    # ---- the extension (part of the tank) next to the box: does it bend with the trough? ---------------------
    ex = d["utvidelsen_stivhet"]
    worst = None
    for c, pt in split.items():
        for u in sp["u"]:
            tot = {}
            for name in ("box_fill", "box_clay", "zone"):
                coef, ext, mur = pt[name]
                tot[name] = (ext[u], mur[u])
            s_e = sum(v[0] for v in tot.values())
            s_m = sum(v[1] for v in tot.values())
            s_e0, s_m0 = tot["zone"]
            dev = (s_e - s_m) - (s_e0 - s_m0)                      # mm extra at the end of the extension
            k = (sr["netto_kPa"]["faktisk"]["landkar"] - w_post / area_l) / max(s_e0 / 1000, 1e-6)   # kN/m3, secant
            if worst is None or dev * k > worst[0] * worst[1]:
                worst = (dev, k, c, u)
    dev, k, c, u = worst
    length = sp["v_utvidelsen"] - sp["v_muren"]
    dp = k * dev / 1000
    m_ed = dp * length ** 2 / 6
    m_cr = ex["fctm_MPa"] * 1000 * ex["plate_m"] ** 2 / 6
    extension = {"avvik_fra_rett_linje_mm": round(dev), "jordstivhet_kN_m3": round(k), "ekstra_kontakttrykk_kPa": round(dp, 1),
                 "moment_kNm_per_m": round(m_ed, 1), "rissmoment_kNm_per_m": round(m_cr), "utnyttelse": round(m_ed / m_cr, 2),
                 "leire_og_fyll": f"M {c[1]} MPa, fyll til {c[0]}"}

    # ---- anchoring against uplift (chosen variant) ---------------------------------------------------------
    anchoring = None
    if ch.get("forankret"):
        st = d["forankring"]["stag"]
        g_box = wch["G_alt_kN"]
        f_ed = f_dst * wch["U_kN"] - f_stb * g_box
        r_hold = f_stb * (gc - gw) * v_under
        hef = st["hef_mm"]
        g_mc = st["gamma_c"] * st["gamma_inst"]
        n_s = st["NRk_s_kN"] / st["gamma_Ms"]
        n_p = st["psi_sus"] * st["tau_Rk_cr_MPa"] * math.pi * st["diameter_mm"] * hef / 1000 / g_mc
        n_c = st["k_cr_N"] * math.sqrt(st["fck_MPa"]) * hef ** 1.5 / 1000 / g_mc
        n_rd = min(n_s, n_p, n_c)
        r_anchor = st["antall"] * n_rd
        spacing = []
        for idx in d["vanger_under"]["v"].values():
            sv = vi["vanger"][idx]
            ln = max(0.0, min(sv["v"][1], geo.fp_v[1]) - max(sv["v"][0], geo.fp_v[0]))
            w = max(0.0, min(sv["u"][1], geo.fp_u[1]) - max(sv["u"][0], geo.fp_u[0]))
            spacing.append({"lengde_m": round(ln, 2), "avstand_m": round(ln / (st["antall"] / 2), 2),
                            "kantavstand_m": round(w / 2, 2), "tykkelse_m": sv["tykkelse_m"]})
        anchoring = {
            "krav": f"NS-EN 1997-1 UPL: {f_dst} · U ≤ {f_stb} · G (inndata.json, partialfaktorer, AN27), vannstand +{w_up:.2f}",
            "U_kN": round(wch["U_kN"]), "G_kassen_kN": round(g_box),
            "forankringskraft_dimensjonerende_kN": round(f_ed),
            "holdes_av": "plata i landkaret og vangene E og F under fotavtrykket, neddykket",
            "neddykket_betong_m3": round(v_under, 1),
            "motstand_dimensjonerende_kN": round(r_hold),
            "utnyttelse_vekt": round(f_ed / r_hold, 2),
            "stag": {"type": st["type"], "antall": st["antall"], "hef_mm": hef,
                     "NRd_s_kN": round(n_s, 1), "NRd_p_kN": round(n_p, 1), "NRd_c_kN": round(n_c, 1),
                     "NRd_kN": round(n_rd, 1), "kapasitet_kN": round(r_anchor), "utnyttelse": round(f_ed / r_anchor, 2),
                     "per_stag_NEd_kN": round(f_ed / st["antall"], 1),
                     "krav_avstand_m": round(3 * hef / 1000, 2), "krav_kantavstand_m": round(1.5 * hef / 1000, 2),
                     "vanger": spacing,
                     "vedvarende_strekk": f"ingen: kassen løftes først når vannet står over ca. +{(t_sel + t_outer) + g_box / (gw * geo.fp_area):.2f}, så stagene har strekk bare ved stormflo"},
        }

    # ---- sensitivity: floor of the basement at +1.76 instead of +1.70 (more XPS under the tank slab) ---------
    floor_alt = d["gulv_folsomhet"]["v"]
    geo_alt = Geometry(d)
    geo_alt.floor = floor_alt
    geo_alt.wall_h = d["vegger"]["topp"] - floor_alt
    geo_saved = geo
    geo = geo_alt
    w_alt = weights(ch["t_slab"], ch, t_sel)
    geo = geo_saved
    fl = d["nedre_trapp"]
    floor_sens = {
        "gulv": floor_alt, "vekt_kN": round(w_alt["G_alt_kN"]), "vekt_endring_kN": round(w_alt["G_alt_kN"] - wch["G_alt_kN"], 1),
        "xps_under_karplata_m3": round(w_alt["vol"]["utstoping_m3"], 1),
        "oppdrift_forhold": round(w_alt["oppdrift_forhold"], 2),
        "opptrinn_mm": {"gulv +1,70": round((geo.plat - geo.floor) / fl["opptrinn"] * 1000), f"gulv +{floor_alt}": round((geo.plat - floor_alt) / fl["opptrinn"] * 1000)},
        "vanntrykk_ved_baandet_endring_m": round(-(floor_alt - geo.floor), 2),
    }

    # ---- 5. strips ----------------------------------------------------------------------------------------
    ext = gp["murer"]["eg_utvidelse"]
    tol = d["hoydesystem_usikkerhet_m"]["v"]
    chip = d["bunn_renseskikt_utvidelsen"]["v"] - d["pigging_under_renseskiktet_m"]["v"]
    uk = wch["vol"]["underkant_karplate"]
    strips = {}
    for name, idx in d["vanger_under"]["v"].items():
        st = vi["vanger"][idx]
        strips[name] = {
            "utvidelsen_over_pigging": above(st, ext["u"], ext["v"], chip),
            "utvidelsen_over_pigging_hoyde_minus": above(st, ext["u"], ext["v"], chip + tol),
            "utvidelsen_over_bunn_renseskikt": above(st, ext["u"], ext["v"], d["bunn_renseskikt_utvidelsen"]["v"]),
            "trapperommet_over_uk_karplate": above(st, geo.fp_u, geo.fp_v, uk),
            "trapperommet_over_uk_karplate_hoyde_minus": above(st, geo.fp_u, geo.fp_v, uk + tol),
        }
    chip_total = [round(sum(s["utvidelsen_over_pigging_hoyde_minus"]["volum_m3"] + s["trapperommet_over_uk_karplate_hoyde_minus"]["volum_m3"]
                            for s in strips.values()), 2),
                  round(sum(s["utvidelsen_over_pigging"]["volum_m3"] + s["trapperommet_over_uk_karplate"]["volum_m3"]
                            for s in strips.values()), 2)]

    # ---- load on the outer-zone slab, for the edge zone and the load chain ----------------------------------
    load_on_plate = {
        "fotavtrykk": {"u": [round(x, 2) for x in geo.fp_u], "v": [round(x, 2) for x in geo.fp_v],
                       "areal_m2": round(geo.fp_area, 1)},
        "vekt_kN": round(wch["G_alt_kN"]),
        "egenvekt_kPa": round(wch["G_alt_kN"] / geo.fp_area, 1),
        "smurt_ut_i_landkaret_kPa": round(wch["G_alt_kN"] / area_l, 2),
        "lokal_tilleggslast_kPa": round(wch["G_alt_kN"] / geo.fp_area - wch["G_alt_kN"] / area_l, 1),
        "posten_i_lastkjeden_kN": w_post,
        "terreng": t_sel,
    }

    # ---- 6. global stability through the stairwell ----------------------------------------------------------
    stability = None
    if not args.no_stability:
        sd = sk.load_inputs(Path(src["skraaning"]))
        st_cfg = d["stabilitet"]
        L = sd["lag"]
        clays = [(n, L["leire"]["su_topp_kPa"][i], L["leire"]["su_okning_kPa_per_m"][i])
                 for i, n in enumerate(("bløt", "middels", "fast"))]
        var = next(v for v in sk.strip_variants(sd) if v["navn"] == st_cfg["variant_vanger"])
        fb = L["fyll_bunn"]["valgt"]
        extra = wch["G_alt_kN"] / geo.fp_area - w_post / area_l
        box = (geo.fp_v[0], geo.fp_v[1], extra)
        jobs = [(sd, case, fb, clay, phase, var, bx) for phase in st_cfg["faser"]
                for case in sd["vann"]["tilstander"] for clay in clays for bx in (None, box)]
        with ProcessPoolExecutor() as ex:
            runs = list(ex.map(run_stability, jobs, chunksize=2))
        lowest = {}
        for r in runs:
            key = (r["fase"], r["leire"])
            k2 = "med" if r["med_trapperommet"] else "uten"
            for kind in ("min", "tank"):
                if r[kind] is None:
                    continue
                cur = lowest.setdefault(key, {}).setdefault(f"{kind}_{k2}", None)
                if cur is None or r[kind]["FS"] < cur["FS"]:
                    lowest[key][f"{kind}_{k2}"] = dict(r[kind], tilfelle=r["tilfelle"])
        stability = {"lokal_tilleggslast_kPa": round(extra, 1), "v": [round(x, 2) for x in geo.fp_v[:2]],
                     "laveste": {f"{ph}, {cl}": x for (ph, cl), x in lowest.items()}}

    out = {
        "_om": "Laget av scripts/kjeller_trappegang.py fra trappegang.json (2026-12-19, bekreftet geometri).",
        "rom_areal_m2": round(geo.room_area, 1),
        "fotavtrykk_areal_m2": round(geo.fp_area, 1),
        "krav": {"stopeskjot_vinkelendring": f"1/{d['krav']['stopeskjot_vinkelendring']['v']}",
                 "fuge_bevegelse_mm": d["krav"]["fuge_bevegelse_mm"]["v"], "dor_sprang_mm": d["krav"]["dor_sprang_mm"]["v"]},
        "alternativer": results,
        "valgt": chosen,
        "last_paa_plata_i_landkaret": load_on_plate,
        "vanger": {"pigging_til": round(chip, 2), "per_vange": strips, "pigging_m3": chip_total},
        "utstoping_valgt": {str(t): {"tykkelse_m": ch["w"][str(t)]["vol"]["utstoping_tykkelse_m"],
                                     "volum_m3": round(ch["w"][str(t)]["vol"]["utstoping_m3"], 1)} for t in terr},
        "tidsforlop": timing,
        "fuge": joint,
        "gulv_folsomhet": floor_sens,
        "utvidelsen_holdes_rett": extension,
        "forankring": anchoring,
        "stabilitet_gjennom_trapperommet": stability,
    }
    dst = DATA.with_name("trappegang_resultat.json")
    dst.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: out[k] for k in ("krav", "valgt", "last_paa_plata_i_landkaret")}, indent=1, ensure_ascii=False))
    for n, r in results.items():
        if "karplate_m" not in r:
            continue
        f = r["setning"]["faktisk"]
        print(n, r["karplate_m"], r["vekt_kN"], r["oppdrift_ved_dim_vannstand"]["forhold"], f, sep=" | ")
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
