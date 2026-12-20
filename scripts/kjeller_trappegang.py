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
  2. uplift (NS-EN 1997-1 UPL) of the stairwell alone at the water level of the tank (+3.35, oppdrift_vannstand), and the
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
  6. (only with --stability, the old model without the piles, kept for history) global stability towards
     the canal in a section through the stairwell, with the stairwell as a local load on top of the smeared
     outer-zone load (kjeller_skraaning.Section and search). The section through the stairwell with the piles
     is run by kjeller_skraaning.py --global-measures ("trapperommet som stripe, G-D") and kjeller_kantsone.py.
  7. (T197.85, 2026-12-20) the alternatives with the pile zone from v 25.8 ("pelesonen" in trappegang.json):
     (a) the box free of the piles, (d) the box on the piles with the joint taking the whole step, (e) the box
     on the piles on adjustable bearings that are lowered as the tank settles (chosen), (f) the box hinged on
     the tank and turning about the piles, (c) the tank and the box on piles; and a check of the strips E and F
     at the transition v 25.8 as far as their reinforcement is known.

Inputs: prosjektering/kjeller/beregninger/trappegang.json (and the files it names).
Output: prosjektering/kjeller/beregninger/trappegang_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_trappegang.py [--stability]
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


def pile_zone_start(path: Path) -> float:
    """Start (v) of the pile zone under the outer-zone slab, from the chosen alternative in kantsone.json."""
    k = load(path)
    found = []

    def walk(x):
        if isinstance(x, dict):
            if str(x.get("navn", "")).startswith("valgt") and x.get("peler"):
                found.append(float(x["peler"][0][0]))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(k)
    if not found:
        raise SystemExit(f"no chosen pile zone in {path}")
    return found[0]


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
    ap.add_argument("--stability", action="store_true", help="also run the old global stability without the piles (slow, history)")
    args = ap.parse_args(argv)

    d = load(DATA)
    pile_v0 = pile_zone_start(Path(d["leses_fra"]["v"]["kantsone"]))      # read, not hard-coded (T197.85)
    first_row = load(d["leses_fra"]["v"]["kantsone"])["peler"]["rader_v"][0]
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
        for name, q, inv in (("box_fill", q_box, inv_f), ("box_clay", q_box, inv_c), ("zone", q_zone, inv_m[combo]),
                             ("zone_fill", q_zone, inv_f), ("zone_clay", q_zone, inv_c)):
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
        pile_a = pile_v0 - geo.fp_v[0]
        if L_box / 2 < pile_a < L_box:
            pile_ratio = 3 * L_box * (pile_a - L_box / 2) / pile_a ** 2
            pile_share = 1 - 3 * (pile_a - L_box / 2) / (2 * pile_a)
        elif 0 < pile_a <= L_box / 2:
            # the resultant of the box lies over the pile zone (pile zone from v 25.8, 2026-12-20): the rigid box
            # rests on the piled slab and leaves the settling ground south of it, so it does not settle (T197.85)
            pile_ratio, pile_share = 0.0, 1.0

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
                    if pile_ratio == 0.0:
                        # box on the piles: neither its own load nor the zone loads move it
                        box, tilt_box = 0.0, 0.0
                    elif pile_ratio is not None and name.startswith("box"):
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
                vy_eff = max(abs(preset), abs(vy - preset))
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
    no_seq_pre = after(0.0, cvs[0], ph, extras=True, preset=(-pre if pile_ratio == 0.0 else pre))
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
            "v_fra": pile_v0, "lengde_paa_grunnen_m": round(pile_a, 2), "setning_ved_fugen_ganger": round(pile_ratio, 2),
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
            if pile_ratio == 0.0:
                continue                                      # box on the piles: it does not tilt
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

    # ---- the alternatives with the pile zone from v 25.8 (T197.85, 2026-12-20) -------------------------------
    # Every value is the worst over fill bottom and the three lines u, per clay modulus, with the load phase of
    # the joint (psi2) and with actual load. Signs: vy > 0 when the tank settles more than the box.
    pz = d["pelesonen"]
    arm = pz["armering_forskyvning_mm"]                       # soil displacement that mobilises the dowel force
    h_open = w_up - uk_ch
    height_top = jd["helning"]["topp_vegg"] - uk_ch
    v_north = geo.fp_v[1]
    lever_f = pz["hengslet"]["v_dreiepunkt"] - v_joint
    trig = pz["senkbar"]["senkes_ved_mm"]
    dpile = pz["kar_paa_peler"]["setningsforskjell_mm"]

    def comps(combo, u, phase):
        pt = splits[phase][combo]
        def plane(name, v):
            coef = pt[name][0]
            return coef[0] + coef[1] * (u - uc) + coef[2] * (v - vc)
        ext_all = sum(pt[n][1][u] for n in ("box_fill", "box_clay", "zone"))
        mur_all = sum(pt[n][2][u] for n in ("box_fill", "box_clay", "zone"))
        dv = sp["v_utvidelsen"] - sp["v_muren"]
        return {
            "free_joint": sum(plane(n, v_joint) for n in ("box_fill", "box_clay", "zone")),
            "free_north": sum(plane(n, v_north) for n in ("box_fill", "box_clay", "zone")),
            "free_tilt": sum(pt[n][0][2] for n in ("box_fill", "box_clay", "zone")),
            "ext_all": ext_all, "tilt_ext_all": (ext_all - mur_all) / dv,
            "ext_zone": pt["zone"][1][u], "tilt_ext_zone": (pt["zone"][1][u] - pt["zone"][2][u]) / dv,
            "zone_fill": pt["zone_fill"][1][u], "zone_clay": pt["zone_clay"][1][u],
        }

    def alt_rows(phase):
        rows = []
        for c in combos:
            for u in sp["u"]:
                k = comps(c, u, phase)
                ex = vx_extra + arm
                # (a) free of the piles: rigid box on the ground (soft layer or cut slab over the piles)
                vy_a = k["ext_all"] - k["free_joint"] - creep
                vx_a = abs(k["free_tilt"] - k["tilt_ext_all"]) * h_open + ex
                # (d) on the piles, the joint takes the whole step (preset half of it, the other way)
                vy_d = k["ext_zone"]
                vx_d = abs(k["tilt_ext_zone"]) * h_open + ex
                # (f) hinged on the tank at the joint, pivot on the piles near the north wall
                tilt_f = k["ext_zone"] / lever_f
                vx_f = abs(tilt_f - k["tilt_ext_zone"]) * h_open + ex
                rows.append({"M": c[1], "a_vy": vy_a, "a_vx": vx_a, "a_tilt": abs(k["free_tilt"]),
                             "a_north": k["free_north"],
                             "d_vy": vy_d, "d_vx": vx_d, "f_tilt": tilt_f, "f_vx": vx_f,
                             "zone_fill": k["zone_fill"], "zone_clay": k["zone_clay"]})
        return rows

    def lowerings(fill, clay, cv, years):
        """Number of lowerings of the box (each when the step has grown by trig) within `years`, and the first."""
        total = fill + clay * consolidation(cv, years, h_dr)
        n = int(total // trig)
        first = None
        if n >= 1:
            lo, hi = 0.0, years
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                if fill + clay * consolidation(cv, mid, h_dr) >= trig:
                    hi = mid
                else:
                    lo = mid
            first = round(hi, 1)
        return n, first

    alt_out = {}
    for phase in ("faktisk", jd["lastfase"]):
        rows = alt_rows(phase)
        res = {}
        for mc in sorted({r["M"] for r in rows}):
            rr = [r for r in rows if r["M"] == mc]
            a_vy = max(abs(r["a_vy"]) for r in rr)
            a_pre = a_vy / 2
            a_tot = max(math.hypot(abs(r["a_vy"]) / 2, r["a_vx"]) for r in rr)
            d_vy = max(r["d_vy"] for r in rr)
            d_tot = max(math.hypot(r["d_vy"] / 2, r["d_vx"]) for r in rr)
            f_tilt = max(r["f_tilt"] for r in rr)
            e_tot = max(math.hypot(trig / 2, r["d_vx"]) for r in rr)
            c_vy = dpile + creep                              # pile groups differ; XPS creep under the box
            c_tot = math.hypot(c_vy / 2, vx_extra + arm)      # preset half of the step
            vy_limit = 2 * math.sqrt(max(cap ** 2 - (vx_extra + arm) ** 2, 0.0))
            low = {}
            for cv in cvs:
                worst_r = max(rr, key=lambda r: r["zone_fill"] + r["zone_clay"])
                n50, first = lowerings(worst_r["zone_fill"], worst_r["zone_clay"], cv, pz["senkbar"]["levetid_aar"])
                low[str(cv)] = {"antall_senkinger": n50, "forste_etter_aar": first}
            res[f"M {mc} MPa"] = {
                "a_fri_fra_pelene": {"sprang_mm": round(a_vy), "forhandsforskyvning_mm": round(a_pre),
                                     "samlet_med_forhandsforskyvning_mm": round(a_tot),
                                     "utnyttelse_OKB41": round(a_tot / cap, 2),
                                     "helning_1_til": round(1000 / max(r["a_tilt"] for r in rr)),
                                     "vannrett_i_toppen_mm": round(max(r["a_tilt"] for r in rr) * height_top),
                                     "sprang_ved_nordre_dor_mm": round(max(r["a_north"] for r in rr))},
                "d_paa_pelene_fugen_tar_alt": {"sprang_mm": round(d_vy), "forhandsforskyvning_mm": round(d_vy / 2),
                                               "samlet_med_forhandsforskyvning_mm": round(d_tot),
                                               "utnyttelse_OKB41": round(d_tot / cap, 2),
                                               "sprang_ved_sondre_dor_mm": round(d_vy), "helning": 0},
                "e_paa_pelene_senkbar": {"spenn_i_fugen_vy_mm": round(trig / 2), "vx_mm": round(max(r["d_vx"] for r in rr)),
                                         "samlet_mm": round(e_tot), "utnyttelse_OKB41": round(e_tot / cap, 2),
                                         "sprang_ved_sondre_dor_mm": f"±{trig / 2:.0f}",
                                         "samlet_senking_mm": round(d_vy),
                                         "senkinger_paa_levetiden_per_cv": low},
                "f_hengslet_i_karet": {"helning_1_til": round(1000 / f_tilt) if f_tilt > 0 else None,
                                       "vannrett_i_toppen_mm": round(f_tilt * height_top),
                                       "vx_mm": round(max(r["f_vx"] for r in rr)),
                                       "utnyttelse_OKB41": round(max(r["f_vx"] for r in rr) / cap, 2)},
                "c_kar_og_kasse_paa_peler": {"vy_mm": round(c_vy), "vx_mm": round(vx_extra + arm), "samlet_mm": round(c_tot),
                                             "storste_vy_som_holder_mm": round(vy_limit),
                                             "utnyttelse_OKB41": round(c_tot / cap, 2)},
            }
        alt_out[phase] = res

    # the box on bearings over the pile zone, with a void under it instead of XPS (chosen alternative e)
    th = d["forankring"]["fortykning_ved_fugen"]
    w_void = weights(ch["t_slab"], {"fylling": ch["fylling"], "forankret": False}, t_sel)
    thick = (max(th["tykkelse_m"] - ch["t_slab"], 0.0) * th["bredde_m"] * (geo.fp_u[1] - geo.fp_u[0])
             + 2 * (th["tykkelse_m"] - d["vegger"]["tykkelse_m"]) * th["pilaster_lengde_m"] * geo.wall_h)
    g_e = w_void["G_kar_kN"] + thick * gc
    u_e = gw * (w_up - uk_ch) * geo.fp_area
    f_ed_e = f_dst * u_e - f_stb * g_e
    nb = pz["senkbar"]["opplegg_antall"]
    bearings_e = {
        "vekt_kN": round(g_e), "oppdrift_U_kN": round(u_e), "oppdrift_forhold_uten_stag": round(f_stb * g_e / (f_dst * u_e), 2),
        "forankringskraft_dimensjonerende_kN": round(max(f_ed_e, 0.0)),
        "kassen_loftes_over_kote": round(uk_ch + g_e / (gw * geo.fp_area), 2),
        "opplegg_antall": nb, "last_per_opplegg_kN": round(g_e / nb),
        "last_paa_pelene_kN": round(g_e), "last_paa_pelene_i_pelenotatet_kN": pz["last_i_pelenotatet_kN"],
        "hulrom_hoyde_m": round(uk_ch - (t_sel + t_outer), 2),
    }

    # (3) the strips E and F at the transition v 25.8: demand if the strip south of it loses the ground under it
    vt = pz["vangene"]
    strips_check = {}
    q_l = uls(g_after + g_walls, ll["nyttelast_dimensjonerende_kPa"], ll["snø_kPa"])
    for name, idx in d["vanger_under"]["v"].items():
        st = vi["vanger"][idx]
        b_s, t_s = st["u"][1] - st["u"][0], st["tykkelse_m"]
        dd = t_s - vt["overdekning_m"]
        w_ed = vt["gamma_G"] * (gc - gw) * b_s * t_s + q_l * vt["lastbredde_m"]
        ln = vt["v_overgang"] - vt["v_muren"]
        k_v = min(1 + math.sqrt(0.2 / dd), 2.0)
        v_min = 0.035 * k_v ** 1.5 * math.sqrt(vt["fck_MPa"]) * 1000 * b_s * dd     # kN, no stirrups, no rho
        strips_check[name] = {"bredde_m": round(b_s, 2), "tykkelse_m": t_s, "last_kN_per_m": round(w_ed),
                              "lengde_paa_grunnen_m": round(ln, 2),
                              "V_Ed_fritt_opplagt_kN": round(w_ed * ln / 2), "M_Ed_innspent_kNm": round(w_ed * ln ** 2 / 8),
                              "V_Ed_utkrager_kN": round(w_ed * ln), "M_Ed_utkrager_kNm": round(w_ed * ln ** 2 / 2),
                              "V_Rd_c_min_kN": round(v_min)}
    # ---- after the control 2026-12-20 (T197.85): where the joint lies, the box on the pile zone checked fully ---
    # For each joint position v_j: the box from v_j to the north wall rests on the pile zone (and cantilevers over
    # a soft layer south of it). Weight and its centre, uplift and the stays by moment equilibrium, the stays and
    # the uplift in the construction phase, eccentric XPS creep, and the movement in the joint with a FIXED preset.
    fp = d["fugeplassering"]
    stc = d["forankring"]["stag"]
    g_mc_s = stc["gamma_c"] * stc["gamma_inst"]
    n_rd_s = min(stc["NRk_s_kN"] / stc["gamma_Ms"],
                 stc["psi_sus"] * stc["tau_Rk_cr_MPa"] * math.pi * stc["diameter_mm"] * stc["hef_mm"] / 1000 / g_mc_s,
                 stc["k_cr_N"] * math.sqrt(stc["fck_MPa"]) * stc["hef_mm"] ** 1.5 / 1000 / g_mc_s)
    v_n = geo.fp_v[1]
    z_out = t_sel + t_outer                                    # top of the outer-zone slab under the XPS
    mv = fp["bevegelse"]

    def box_at(vj: float) -> dict:
        nonlocal geo
        dj = json.loads(json.dumps(d))
        dj["rom"]["v"][0] = vj
        g_j = Geometry(dj)
        saved, geo = geo, g_j
        w = weights(ch["t_slab"], ch, t_sel)
        geo = saved
        vol = w["vol"]
        area = g_j.fp_area
        bw = g_j.fp_u[1] - g_j.fp_u[0]
        th_j = d["forankring"]["fortykning_ved_fugen"]
        thick_slab = max(th_j["tykkelse_m"] - ch["t_slab"], 0.0) * th_j["bredde_m"] * bw
        thick_pil = 2 * (th_j["tykkelse_m"] - d["vegger"]["tykkelse_m"]) * th_j["pilaster_lengde_m"] * g_j.wall_h
        edge = vol.get("kant_og_fortykning_m3", 0.0) - thick_slab - thick_pil
        side = 2 * (v_n - vj) / g_j.wall_len
        mid = 0.5 * (vj + v_n)
        plat_c = 0.5 * (g_j.edge_v + g_j.room_v[1])
        fl = d["nedre_trapp"]["v"]
        parts_w = [                                               # (kN, centre v)
            ((vol["karplate_m3"] + edge) * gc + vol["utstoping_m3"] * g_xps, mid),
            (thick_slab * gc, vj + th_j["bredde_m"] / 2), (thick_pil * gc, vj + th_j["pilaster_lengde_m"] / 2),
            (vol["vegger_m3"] * side * gc, mid), (vol["vegger_m3"] * (1 - side) * gc, v_n - d["vegger"]["tykkelse_m"] / 2),
            (vol["plataa_betong_m3"] * gc + vol["plataa_xps_m3"] * g_xps + w_upper, plat_c),
            (vol["trapp_betong_m3"] * gc + vol["trapp_xps_m3"] * g_xps, 0.5 * (fl[0] + fl[1])),
        ]
        G = sum(p[0] for p in parts_w)
        xg = sum(p[0] * p[1] for p in parts_w) / G
        U = gw * (w_up - z_out) * area
        # support on the pile zone (v_p0 .. north end); the resultant must lie inside it
        v_p0 = max(vj, pile_v0)
        ls = v_n - v_p0
        e = xg - 0.5 * (v_p0 + v_n)
        p_mean = G / (bw * ls)
        p_south = p_mean * (1 - 6 * e / ls)
        p_north = p_mean * (1 + 6 * e / ls)
        h_x = max(uk_ch - z_out, 0.0)
        cr = lambda p: h_x * 1000 * xk["cc_deformasjon"] * max(p, 0.0) / xk["cc_kPa"]
        c_s, c_n = cr(p_south), cr(p_north)
        creep_j = max(c_s + (c_s - c_n) / ls * (v_p0 - vj), xk["minst_mm"])   # rigid rotation to the joint
        # stays: 5 per strip, evenly between the pile-zone start (or the joint) and the strip end, 0.15 m margin
        pos = []
        for idx in d["vanger_under"]["v"].values():
            sv = vi["vanger"][idx]
            a0 = max(v_p0, sv["v"][0]) + fp["stag_kantmargin_m"]
            a1 = min(v_n, sv["v"][1]) - fp["stag_kantmargin_m"]
            n = fp["stag_per_vange"]
            pos += [a0 + (a1 - a0) * i / (n - 1) for i in range(n)]
        pos = np.array(pos)
        xbar = pos.mean()
        F = f_dst * U - f_stb * G
        x_F = (f_dst * U * (0.5 * (vj + v_n)) - f_stb * G * xg) / F if F > 0 else xbar
        Nst = F / len(pos) + F * (x_F - xbar) * (pos - xbar) / np.sum((pos - xbar) ** 2) if F > 0 else np.zeros_like(pos)
        pivot = False
        if F > 0 and Nst.min() < 0:
            # stays cannot take compression: the box turns about its north end, which bears on the XPS, and every
            # stay takes tension in proportion to its distance from it (moment about the north end)
            arm_i = v_n - pos
            kk = F * (v_n - x_F) / np.sum(arm_i ** 2)
            Nst = kk * arm_i
            pivot = True
        # water level where the whole box (no stays) starts to lift
        lift = z_out + f_stb * G / (gw * area * f_dst)
        # construction phase: tank slab cast on the XPS, no walls yet; buoyancy of everything below the water
        g_c = (vol["karplate_m3"] + edge + thick_slab) * gc + vol["utstoping_m3"] * g_xps
        top_c = uk_ch + ch["t_slab"]
        phase = {}
        for nm in fp["byggefase_vannstander"]:
            h = inn["vannstander"][nm]["v"]
            sub_v = area * max(min(h, top_c) - z_out, 0.0)
            f_net = f_dst * gw * sub_v - f_stb * g_c
            phase[nm] = {"kote": h, "netto_oppdrift_dimensjonerende_kN": round(max(f_net, 0.0)),
                         "utnyttelse_stag": round(max(f_net, 0.0) / (len(pos) * n_rd_s), 2)}
        float_lvl = z_out + f_stb * g_c / (f_dst * gw * area)
        # the joint, with the tank on piles (preset 0, both signs) and without (reserve d, preset after the CPTU)
        d_lo, d_hi = mv["setningsforskjell_pelegrupper_mm"]
        tide = mv["tidevann_mm"]
        vy_pos = d_hi + creep_j + tide
        vy_neg = -(abs(d_lo) + tide)
        vy_eff = max(abs(vy_pos), abs(vy_neg))
        shrink_tank = mv["svinn_karet_promille"] * 1e-3 * (vj - mv["karets_faste_punkt_v"]) * 1000
        piled = {}
        for a_mm in mv["armering_mm"]:
            v_open = mv["svinn_kassen_mm"] + shrink_tank + a_mm
            v_close = mv["karet_mot_kanalen_mm"]
            vx_eff = max(v_open, v_close)
            tot = math.hypot(vy_eff, vx_eff)
            piled[f"vx {a_mm:.0f} mm"] = {"vy_mm": [round(vy_neg), round(vy_pos)], "vx_apning_mm": round(v_open),
                                         "vx_lukking_mm": round(v_close), "samlet_mm": round(tot),
                                         "utnyttelse_OKB41": round(tot / cap, 2),
                                         "storste_vy_ved_denne_vx_mm": round(math.sqrt(max(cap ** 2 - vx_eff ** 2, 0.0))),
                                         "storste_vx_ved_denne_vy_mm": round(math.sqrt(max(cap ** 2 - vy_eff ** 2, 0.0)))}
        # the tank on piles, but the extension and the strip (v 19.45 .. v_j) without: the tank side of the joint
        # then settles with the ground under the outer-zone load (upper bound, the stiff tank holds some of it)
        u_mid = 0.5 * (g_j.fp_u[0] + g_j.fp_u[1])
        q_zl = sr["netto_kPa"][jd["lastfase"]]["landkar"] - w_post / area_l
        rect_zl = (zl["u"][0], zl["u"][1], zl["v"][0], min(zl["v"][1], pile_v0))
        unpiled_ext = {}
        for mc in sj["leire"]["M_MPa"]["v"]:
            worst = 0.0
            for fbv in sn["lag"]["fyll_bunn"]["verdier"]:
                inv = np.where(zc > fbv, 1.0 / m_fill, 1.0 / (mc * 1000))
                s_t = float(np.sum(q_zl * np.array([rect_factor(u_mid, vj, *rect_zl, bottom - z) for z in zc]) * dz * inv)) * 1000
                worst = max(worst, s_t)
            vy_u = worst + abs(d_lo) + tide                       # tank side lower; the box may also lift a little
            row_u = {"setning_karets_side_mm": round(worst), "vy_mm": round(vy_u)}
            for a_mm in mv["armering_mm"]:
                vx_u = max(mv["svinn_kassen_mm"] + shrink_tank + a_mm, mv["karet_mot_kanalen_mm"])
                row_u[f"utnyttelse_vx_{a_mm:.0f}"] = round(math.hypot(vy_u, vx_u) / cap, 2)
            unpiled_ext[f"M {mc} MPa"] = row_u
        reserve = {}
        for phase_name in ("faktisk", jd["lastfase"]):
            rr = {}
            for c in combos:
                for u in sp["u"]:
                    pt = splits[phase_name][c]
                    dv = sp["v_utvidelsen"] - sp["v_muren"]
                    tz = (pt["zone"][1][u] - pt["zone"][2][u]) / dv
                    s_t = pt["zone"][1][u] + tz * (vj - sp["v_utvidelsen"])
                    key = c[1]
                    rr.setdefault(key, []).append((s_t - creep_j, abs(tz) * h_open))
            res_m = {}
            for mc, vals in sorted(rr.items()):
                vy_d = max(v[0] for v in vals)
                out_m = {"sprang_mm": round(vy_d), "forhandsforskyvning_mm": round(vy_d / 2)}
                for a_mm in mv["armering_mm"]:
                    vx_d = max(v[1] for v in vals) + mv["svinn_kassen_mm"] + shrink_tank + a_mm
                    out_m[f"utnyttelse_d_vx_{a_mm:.0f}"] = round(math.hypot(vy_d / 2, vx_d) / cap, 2)
                    out_m[f"utnyttelse_e_vx_{a_mm:.0f}"] = round(math.hypot(trig / 2, vx_d) / cap, 2)
                res_m[f"M {mc} MPa"] = out_m
            reserve[phase_name] = res_m
        return {
            "fuge_v": vj, "kassen_v": [vj, round(v_n, 2)], "fotavtrykk_m2": round(area, 1),
            "pigging_av_vangene_under_stripen_m3": round(sum(above(vi["vanger"][ix], geo.fp_u, (geo.fp_v[0], vj), d["bunn_renseskikt_utvidelsen"]["v"] - d["pigging_under_renseskiktet_m"]["v"])["volum_m3"] for ix in d["vanger_under"]["v"].values()), 2),
            "utkraging_fra_pelesonen_m": round(max(pile_v0 - vj, 0.0), 2),
            "utkraging_fra_forste_pelerad_m": round(first_row - vj, 2),
            "vekt_kN": round(G), "tyngdepunkt_v": round(xg, 2), "oppdrift_U_kN": round(U),
            "bareflate_paa_pelesonen_v": [round(v_p0, 2), round(v_n, 2)],
            "resultant_eksentrisitet_m": round(e, 2), "kjernegrense_m": round(ls / 6, 2),
            "resultant_i_kjernen": bool(abs(e) <= ls / 6),
            "trykk_paa_xps_kPa": {"sor": round(p_south, 1), "nord": round(p_north, 1)},
            "kryp_ved_fugen_mm": round(creep_j, 1),
            "last_paa_pelene": {"karakteristisk_kN": round(G), "bruddgrense_1_35_kN": round(1.35 * G),
                                "i_pelenotatet_bruddgrense_kN": pz["last_i_pelenotatet_kN"],
                                "samme_basis_som_pelenotatet_kN": round(1.35 * (G - wch["G_alt_kN"] / area_l * area)),
                                "_basis": "bruddgrense 1,35 av lasten over det som er smurt ut i landkaret (som tillegg_trapperom_kN i kantsone.json)"},
            "stag": {"antall": len(pos), "v": [round(x, 2) for x in pos], "F_dimensjonerende_kN": round(F, 1),
                     "angrepspunkt_v": round(x_F, 2), "dreier_om_nordenden": pivot, "N_maks_kN": round(float(Nst.max()), 1),
                     "N_min_kN": round(float(Nst.min()), 1), "NRd_kN": round(n_rd_s, 1),
                     "utnyttelse_maks": round(float(Nst.max()) / n_rd_s, 2)},
            "kassen_lofter_uten_stag_over_kote": round(lift, 2),
            "byggefase_karplata_uten_vegger": {"vekt_kN": round(g_c), "flyter_uten_stag_over_kote": round(float_lvl, 2), **phase},
            "fugen_karet_paa_peler": piled,
            "fugen_karet_paa_peler_men_ikke_utvidelsen": unpiled_ext,
            "fugen_karet_uten_peler": reserve,
        }

    placements = {name: box_at(v) for name, v in fp["v"].items()}

    # ---- the strips E and F and the 0.3 m slab at the transition: beam on springs with the settlement profile ---
    vb = d["pelesonen"]["vangene"]

    def beam_on_springs(EI, kb, L, sg, q0, clamped, n=85):
        """Beam 0..L (free at 0, held at L), springs kb whose base settles sg(x); returns the support shear and
        moment from the settlement (springs that would pull are capped by the original contact q0)."""
        x = np.linspace(0.0, L, n)
        h = x[1] - x[0]
        ndof = 2 * n
        K0 = np.zeros((ndof, ndof))
        ke = EI / h ** 3 * np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h],
                                     [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]])
        for i in range(n - 1):
            ix = [2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 3]
            K0[np.ix_(ix, ix)] += ke
        trib = np.full(n, h)
        trib[[0, -1]] = h / 2
        s = np.array([sg(xx) for xx in x])
        active = np.ones(n, bool)
        for _ in range(30):
            K = K0.copy()
            f = np.zeros(ndof)
            for i in range(n):
                if active[i]:
                    K[2 * i, 2 * i] += kb * trib[i]
                    f[2 * i] += kb * trib[i] * s[i]
                else:
                    f[2 * i] += q0 * trib[i]                      # contact lost: the original load hangs on the beam
            fixed = [2 * (n - 1)] + ([2 * (n - 1) + 1] if clamped else [])
            free = [k for k in range(ndof) if k not in fixed]
            wv = np.zeros(ndof)
            wv[free] = np.linalg.solve(K[np.ix_(free, free)], f[free])
            w = wv[0::2]
            spring = np.where(active, kb * trib * (s - w), q0 * trib)  # load handed to the beam (down)
            new = kb * (s - w) < q0                                  # stays in contact
            if np.array_equal(new, active):
                break
            active = new
        V = float(np.sum(spring))
        M = float(np.sum(spring * (L - x)))
        return {"V_kN": round(V), "M_kNm": round(M) if clamped else 0, "mistet_kontakt_m": round(float(np.sum(~active) * h), 2)}

    q_zone_l = sr["netto_kPa"][jd["lastfase"]]["landkar"] - w_post / area_l
    rect_l = (zl["u"][0], zl["u"][1], zl["v"][0], min(zl["v"][1], pile_v0))
    strips_fe = {}
    for name, idx in d["vanger_under"]["v"].items():
        stv = vi["vanger"][idx]
        b_s, t_s = stv["u"][1] - stv["u"][0], stv["tykkelse_m"]
        u_s = 0.5 * (stv["u"][0] + stv["u"][1])
        L = pile_v0 - vb["v_muren"]
        out_s = {}
        for mc in sj["leire"]["M_MPa"]["v"]:
            inv = np.where(zc > vb["fyll_bunn"], 1.0 / m_fill, 1.0 / (mc * 1000))
            def sg(xx, inv=inv):
                vv = vb["v_muren"] + xx
                return float(np.sum(q_zone_l * np.array([rect_factor(u_s, vv, *rect_l, bottom - z) for z in zc]) * dz * inv))
            s_mid = sg(L / 2)
            kb = q_zone_l / max(s_mid, 1e-4) * b_s               # secant subgrade, kN/m per m of beam
            q0 = (gc - gw) * b_s * t_s + vb["kontakt_kPa"] * b_s
            row = {"setning_i_midten_mm": round(s_mid * 1000)}
            for E in vb["E_GPa"]:
                EI = E * 1e6 * b_s * t_s ** 3 / 12
                for bc in ("innspent", "leddet"):
                    r = beam_on_springs(EI, kb, L, sg, q0, bc == "innspent")
                    row[f"E {E} GPa, {bc}"] = r
            out_s[f"M {mc} MPa"] = row
        dd = t_s - vb["overdekning_m"]
        k_v = min(1 + math.sqrt(0.2 / dd), 2.0)
        strips_fe[name] = {"bredde_m": round(b_s, 2), "tykkelse_m": t_s, "lengde_m": round(L, 2),
                           "V_Rd_c_min_kN": round(0.035 * k_v ** 1.5 * math.sqrt(vb["fck_MPa"]) * 1000 * b_s * dd),
                           "per_leire": out_s}
    # the 0.3 m slab between the strips, per metre width
    t_p = t_outer
    out_p = {}
    for mc in sj["leire"]["M_MPa"]["v"]:
        inv = np.where(zc > vb["fyll_bunn"], 1.0 / m_fill, 1.0 / (mc * 1000))
        u_p = 0.5 * (vi["vanger"][d["vanger_under"]["v"]["E"]]["u"][1] + vi["vanger"][d["vanger_under"]["v"]["F"]]["u"][0])
        L = pile_v0 - vb["v_muren"]
        def sgp(xx, inv=inv):
            vv = vb["v_muren"] + xx
            return float(np.sum(q_zone_l * np.array([rect_factor(u_p, vv, *rect_l, bottom - z) for z in zc]) * dz * inv))
        kb = q_zone_l / max(sgp(L / 2), 1e-4)
        q0 = (gc - gw) * t_p + vb["kontakt_kPa"]
        row = {}
        for E in vb["E_GPa"]:
            EI = E * 1e6 * 1.0 * t_p ** 3 / 12
            row[f"E {E} GPa, innspent"] = beam_on_springs(EI, kb, L, sgp, q0, True)
        out_p[f"M {mc} MPa"] = row
    dd = t_p - 0.05
    k_v = min(1 + math.sqrt(0.2 / dd), 2.0)
    strips_fe["plata_per_m"] = {"tykkelse_m": t_p, "V_Rd_c_min_kN_per_m": round(0.035 * k_v ** 1.5 * math.sqrt(vb["fck_MPa"]) * 1000 * dd),
                                "per_leire": out_p}

    joint["etter_kontrollen"] = {
        "_om": "Kontrollen 2026-12-20: fugens plassering (c ved v 24,12, g ved v 25,4 og ved pelesonen), kassen på pelesonen med "
               "momentlikevekt for stagene, byggefasen, eksentrisk kryp og fast forhåndsforskyvning (0) med begge fortegn. "
               "Vangene og plata ved overgangen regnet som bjelke på fjærer med setningsprofilen. Feltene over fra før kontrollen "
               "(uten_byggefolge, kassen_forst, utnyttelse i omega, beslutningsregel, alternativer_med_pelesonen) har ikke disse rettingene.",
        "pelesonen_fra_v": pile_v0,
        "plasseringer": placements,
        "vangene_paa_fjaerende_grunn": strips_fe,
        "peler_under_utvidelsen": {**{k: v for k, v in fp["peler_under_utvidelsen"].items() if k != "kilde"},
                                   "antall": len(fp["peler_under_utvidelsen"]["rader_v"]) * fp["peler_under_utvidelsen"]["per_rad"],
                                   "pelemeter": round(len(fp["peler_under_utvidelsen"]["rader_v"]) * fp["peler_under_utvidelsen"]["per_rad"]
                                                      * (fp["peler_under_utvidelsen"]["topp"] - fp["peler_under_utvidelsen"]["spiss"]))},
    }

    joint["alternativer_med_pelesonen"] = {
        "pelesonen_fra_v": pile_v0, "kassen_paa_pelene": pile_ratio == 0.0,
        "armering_forskyvning_vx_mm": arm, "vx_tillegg_mm": vx_extra, "senkes_ved_mm": trig,
        "dreiepunkt_hengslet_v": pz["hengslet"]["v_dreiepunkt"],
        **alt_out, "senkbar_kasse": bearings_e, "vangene_ved_overgangen": strips_check,
    }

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
        # the stays only where the box stands over the pile zone (T197.85): the holding mass is the slab and the
        # strips north of v_fra, and what it lacks is taken by the piles under it (tied to the slab)
        v_a = max(pile_v0, geo.fp_v[0])
        frac_n = (geo.fp_v[1] - v_a) / (geo.fp_v[1] - geo.fp_v[0])
        v_under_n = v_under * frac_n
        r_hold = f_stb * (gc - gw) * v_under_n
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
            ln = max(0.0, min(sv["v"][1], geo.fp_v[1]) - max(sv["v"][0], v_a))
            w = max(0.0, min(sv["u"][1], geo.fp_u[1]) - max(sv["u"][0], geo.fp_u[0]))
            spacing.append({"lengde_m": round(ln, 2), "avstand_m": round(ln / (st["antall"] / 2), 2),
                            "kantavstand_m": round(w / 2, 2), "tykkelse_m": sv["tykkelse_m"]})
        anchoring = {
            "_merknad": "Forankringen slik den var før kontrollen 2026-12-20: hele fotavtrykket fra v 24,12, stagene regnet med lik fordeling. Gjelder ikke lenger. Se fuge.etter_kontrollen.plasseringer (momentlikevekt).",
            "krav": f"NS-EN 1997-1 UPL: {f_dst} · U ≤ {f_stb} · G (inndata.json, partialfaktorer, AN27), vannstand +{w_up:.2f}",
            "U_kN": round(wch["U_kN"]), "G_kassen_kN": round(g_box),
            "forankringskraft_dimensjonerende_kN": round(f_ed),
            "holdes_av": f"plata i landkaret og vangene E og F under fotavtrykket nord for v {v_a}, neddykket, og pelene under",
            "stag_fra_v": v_a,
            "neddykket_betong_m3": round(v_under_n, 1),
            "neddykket_betong_hele_fotavtrykket_m3": round(v_under, 1),
            "motstand_dimensjonerende_kN": round(r_hold),
            "utnyttelse_vekt": round(f_ed / r_hold, 2),
            "resten_til_pelene_kN": round(max(f_ed - r_hold, 0.0)),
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
    if args.stability:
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
