# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""
Partition walls in the basement (V-03, Fjordgata 30, T197.24): must they carry load, brace the tank,
or give weight?

1. Walls: length, area and weight per group, from the wall rectangles in tegninger_grunnlag.json
   (delevegger.uv). The part of the walls inside the lift-shaft box carries the concrete lift shaft above.
2. Bracing of the outer walls: which partition walls meet an outer wall at right angles, and the largest
   clear span along each outer wall. Each outer wall is checked as a vertical cantilever from the slab
   (no support at the top and no cross walls) and as fixed at the slab and propped at the floor above,
   for water to +3.20 and earth at rest. Required reinforcement and shear against the crack
   reinforcement already in the quantities (200 kg/m3, AN40).
3. Weight: sliding at +3.20 with the shear keys as chosen (sliding() in kjeller_beregninger.py, the
   counted weight changed by the variant) and uplift for the 0.70 m slab (same method as
   kjeller_oppdrift_tykkelse.py), for: all walls in concrete (the basis, 921 kN, checked against
   basis_kN), the end walls of the storage blocks as light walls (price option), and only the walls
   around the lift in concrete. Also the weight that can be removed from the tank before the sliding
   requirement (FS >= 1.5, FSd >= 1.0 at 10 kPa traffic) is no longer met (from sliding(), checked by
   bisection), split into (a) walls that must be concrete for structural reasons, (b) walls that only
   give weight, and (c) the extra permanent weight needed for a free choice of wall type.
4. Columns standing in or right next to a partition wall (positions from IFC and the survey).

Inputs: prosjektering/kjeller/beregninger/delevegger.json (and the files it names).
Output: prosjektering/kjeller/beregninger/delevegger_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_delevegger.py
"""
from __future__ import annotations

import copy
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import kjeller_beregninger as kb  # noqa: E402

DATA = Path("prosjektering/kjeller/beregninger/delevegger.json")


def v(d, *keys):
    x = d
    for k in keys:
        x = x[k]
    return x["v"] if isinstance(x, dict) and "v" in x else x


def seg_length(seg):
    (u0, u1), (v0, v1) = seg
    return max(u1 - u0, v1 - v0)


def clipped_length(seg, box):
    """Length of the wall rectangle inside the box, along its long side."""
    (u0, u1), (v0, v1) = seg
    bu, bv = box["u"], box["v"]
    cu = max(0.0, min(u1, bu[1]) - max(u0, bu[0]))
    cv = max(0.0, min(v1, bv[1]) - max(v0, bv[0]))
    if cu == 0.0 or cv == 0.0:
        return 0.0
    return cu if (u1 - u0) >= (v1 - v0) else cv


def lateral_pressure(z, w, wall, q):
    """Horizontal pressure (kPa) at level z: water from the design level, earth at rest from the soil top."""
    gw = 10.0
    p = gw * max(0.0, w["vannstand"] - z)
    top = wall["jord_topp"]
    if top is not None and z < top:
        s = w["_soil"]
        wl = w["vannstand"]
        dry = max(0.0, top - max(z, wl))
        sub = max(0.0, min(top, wl) - z)
        sig = s["gamma"] * dry + s["gamma_sub"] * sub
        p += s["K0"] * (sig + q)
    return p


def wall_moments(w, wall, q, n=561):
    """Base moment and shear for a cantilever (free top) and a propped cantilever (pinned at the top)."""
    H = w["topp"] - w["gulv"]
    x = np.linspace(0.0, H, n)                      # height above the slab
    p = np.array([lateral_pressure(w["gulv"] + xi, w, wall, q) for xi in x])
    dx = x[1] - x[0]
    # cantilever moment M0(x) = integral from x to H of p(s) (s - x) ds, shear V0(x) = integral p ds
    M0 = np.array([np.trapezoid(p[i:] * (x[i:] - x[i]), x[i:]) if i < n - 1 else 0.0 for i in range(n)])
    V0 = np.array([np.trapezoid(p[i:], x[i:]) if i < n - 1 else 0.0 for i in range(n)])
    # propped: top reaction R from zero deflection at the top (unit load method, constant EI)
    R = np.trapezoid(M0 * (H - x), x) / np.trapezoid((H - x) ** 2, x)
    Mp = M0 - R * (H - x)
    return {"H_m": round(H, 2), "trykk_ved_gulv_kPa": round(float(p[0]), 1),
            "utkraget": {"M_fot_kNm_m": round(float(M0[0]), 1), "V_fot_kN_m": round(float(V0[0]), 1)},
            # same sign as M0: positive = tension on the side of the pressure (soil side) at the base
            "avstivet_i_toppen": {"M_fot_kNm_m": round(float(Mp[0]), 1), "M_felt_kNm_m": round(float(-min(Mp.min(), 0.0)), 1),
                                   "V_fot_kN_m": round(float(V0[0] - R), 1), "reaksjon_topp_kN_m": round(float(R), 1)},
            "_dx": dx}


def section_check(w, t, M_k, V_k):
    d = t - w["dekning_m"]
    As_total = w["armering_kg_m3"] * t / w["staal_kg_m3"] * 1e6       # mm2 per m2 of wall, all bars
    As_side = As_total / 4                                              # per direction and side
    Med = w["lastfaktor"] * M_k
    Ved = w["lastfaktor"] * V_k
    As_req = Med * 1e6 / (0.9 * d * 1e3 * w["fyd_MPa"])
    k = min(2.0, 1 + math.sqrt(200 / (d * 1e3)))
    rho = min(0.02, As_side / (d * 1e6))
    vrd = max(0.18 / 1.5 * k * (100 * rho * w["fck_MPa"]) ** (1 / 3), 0.035 * k ** 1.5 * w["fck_MPa"] ** 0.5)
    VRd = vrd * d * 1e3
    sigma_s = M_k * 1e6 / (0.9 * d * 1e3 * As_side)                   # steel stress in service, characteristic
    return {"M_Ed_kNm_m": round(Med, 1), "As_nodvendig_mm2_m": round(As_req), "As_rissarmering_per_retning_og_side_mm2_m": round(As_side),
            "utnyttelse_boyning": round(As_req / As_side, 2), "V_Ed_kN_m": round(Ved, 1), "V_Rd_c_kN_m": round(VRd),
            "utnyttelse_skjaer": round(Ved / VRd, 2), "staalspenning_karakteristisk_MPa": round(sigma_s)}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = json.loads(DATA.read_text(encoding="utf-8"))
    root = DATA.parent
    f = d["filer"]
    tg = json.loads((root / f["tegninger"]).read_text(encoding="utf-8"))
    inn = json.loads((root / f["inndata"]).read_text(encoding="utf-8"))
    ev = json.loads((root / f["egenvekt_etter"]).read_text(encoding="utf-8"))
    lr = json.loads((root / f["laster"]).read_text(encoding="utf-8"))
    ot = json.loads((root / f["oppdrift_tykkelse"]).read_text(encoding="utf-8"))
    otr = json.loads((root / f["oppdrift_tykkelse_resultat"]).read_text(encoding="utf-8"))

    segs = tg["delevegger"]["uv"]
    wall = v(d, "vegg")
    w_m2 = wall["tykkelse_m"] * wall["gamma_kN_m3"]                    # kN per m2 of wall
    groups = v(d, "grupper")
    used = sorted(i for g in groups for i in g["segmenter"])
    assert used == list(range(len(segs))), f"segments not covered exactly once: {used} vs {len(segs)}"

    # 1. walls per group, and the lift shaft
    box = v(d, "heissjakt")
    out_groups = []
    for g in groups:
        L = sum(seg_length(segs[i]) for i in g["segmenter"])
        Ls = sum(clipped_length(segs[i], box) for i in g["segmenter"])
        out_groups.append({"navn": g["navn"], "rolle": g["rolle"], "lengde_m": round(L, 2),
                           "areal_m2": round(L * wall["hoyde_m"], 1), "vekt_kN": round(L * wall["hoyde_m"] * w_m2),
                           "herav_heissjakt_m": round(Ls, 2)})
    L_all = sum(g["lengde_m"] for g in out_groups)
    L_shaft = sum(g["herav_heissjakt_m"] for g in out_groups)
    end_name = v(d, "endevegger_gruppe")
    L_end = next(g["lengde_m"] for g in out_groups if g["navn"] == end_name)

    kn_per_t = lr["kjeller"]["kN"]["etter_egenvekt"] / ev["etter_tonn"]["kjeller"]
    posts = {p["post"]: p["tonn"].get("kjeller", 0.0) for p in ev["poster"]}
    shaft_above = posts[box["post"]] * kn_per_t
    shaft_walls_w = L_shaft * wall["hoyde_m"] * w_m2
    bearing = {"heissjakt_over_kN": round(shaft_above), "veggene_rundt_heisen_i_kjelleren_m": round(L_shaft, 2),
               "egenvekt_veggene_rundt_heisen_kN": round(shaft_walls_w),
               "linjelast_ved_plata_kN_m": round((shaft_above + shaft_walls_w) / L_shaft, 1),
               "trykkspenning_MPa": round((shaft_above + shaft_walls_w) / L_shaft / (wall["tykkelse_m"] * 1e3), 2)}

    # 2. bracing of the outer walls, and the outer walls without any bracing
    yw = v(d, "yttervegger")
    phi = math.radians(v(inn, "glidning", "phi_grader"))
    yw["_soil"] = {"gamma": v(inn, "glidning", "gamma_jord"), "gamma_sub": v(inn, "glidning", "gamma_jord_neddykket"),
                   "K0": 1 - math.sin(phi)}
    H = yw["topp"] - yw["gulv"]
    bracing = []
    for ln in yw["linjer"]:
        pos = []
        for i, ((u0, u1), (v0, v1)) in enumerate(segs):
            long_u = (u1 - u0) >= (v1 - v0)
            if ln["akse"] == "u" and long_u and min(abs(u0 - ln["verdi"]), abs(u1 - ln["verdi"])) <= yw["toleranse_m"] \
                    and ln["fra"] <= (v0 + v1) / 2 <= ln["til"]:
                pos.append(((v0 + v1) / 2, i))
            if ln["akse"] == "v" and not long_u and min(abs(v0 - ln["verdi"]), abs(v1 - ln["verdi"])) <= yw["toleranse_m"] \
                    and ln["fra"] <= (u0 + u1) / 2 <= ln["til"]:
                pos.append(((u0 + u1) / 2, i))
        supports = sorted([ln["fra"], ln["til"]] + [p for p, _ in pos])
        spans = [b - a for a, b in zip(supports, supports[1:])]
        bracing.append({"vegg": ln["navn"], "lengde_m": round(ln["til"] - ln["fra"], 2),
                        "delevegger_vinkelrett_mot_veggen": [{"segment": i, "ved_m": round(p, 2),
                                                               "lengde_m": round(seg_length(segs[i]), 2)} for p, i in pos],
                        "storste_fri_lengde_m": round(max(spans), 2), "fri_lengde_over_hoyde": round(max(spans) / H, 1)})
    outer = []
    for wl in yw["vegger"]:
        for q in wl["trafikk_kPa"]:
            m = wall_moments(yw, wl, q)
            m.pop("_dx")
            row = {"vegg": wl["navn"], "t_m": wl["t_m"], "trafikk_kPa": q, **m}
            row["kontroll_utkraget"] = section_check(yw, wl["t_m"], m["utkraget"]["M_fot_kNm_m"], m["utkraget"]["V_fot_kN_m"])
            mp = max(abs(m["avstivet_i_toppen"]["M_fot_kNm_m"]), m["avstivet_i_toppen"]["M_felt_kNm_m"])
            row["kontroll_avstivet"] = section_check(yw, wl["t_m"], mp, m["avstivet_i_toppen"]["V_fot_kN_m"])
            outer.append(row)

    # 3. weight: sliding and uplift per variant
    basis = v(d, "basis_kN")
    w_all = L_all * wall["hoyde_m"] * w_m2
    assert abs(w_all - basis) < 1.0, f"sum of the wall segments ({w_all:.0f} kN) differs from basis_kN ({basis} kN)"
    light = v(d, "lettvegg_kPa") * wall["hoyde_m"]                     # kN per m of light wall
    w_end = L_end * (wall["hoyde_m"] * w_m2 - light)
    w_ballast = w_all - shaft_walls_w                                  # walls that only give weight
    variants = {
        "alle veggene i betong (grunnlaget)": 0.0,
        "endeveggene på lagerblokkene som lettvegger (prisopsjon)": -w_end,
        "bare veggene rundt heisen i betong": -(w_ballast - (L_all - L_shaft) * light),
    }
    gl = v(d, "glidning")

    def pick(st, q, lay):
        return next(x for x in st["per_trafikklast"][q]["tenner_plassert"] if x["plassering"] == lay
                    and x["vekt"] == gl["vekt"] and x["friksjon_plate"] == gl["friksjon"] and x["mobilisering"] == gl["mobilisering"])

    def slide(delta):
        sl = kb.sliding(inn, "B", delta)
        st = next(x for x in sl["tilstander"] if x["tilstand"] == gl["tilstand"])
        res = {}
        for q in gl["trafikklast"]:
            p = pick(st, q, gl["plassering"])
            res[q] = {"N_kN": p["N_kN"], "FS_hvile": p["FS_hvile"], "FSd_hvile": p["FSd_hvile"],
                      "FS_med_passiv": p["FS_hvile_med_passiv"], "FSd_med_passiv": p["FSd_hvile_med_passiv"],
                      "vekt_som_kan_fjernes_kN": p["vekt_som_kan_fjernes_kN"]}
        s = pick(st, gl["dim_trafikk"], gl["folsomhet_plassering"])
        res[gl["dim_trafikk"] + ", uten understøpingens vekt"] = {"FS_hvile": s["FS_hvile"], "FSd_hvile": s["FSd_hvile"]}
        return res

    # uplift for the 0.70 m slab: components from oppdrift_tykkelse_resultat.json, same formula as that script
    row07 = next(r for r in otr["rader"] if abs(r["tykkelse_m"] - 0.7) < 1e-9)
    gw = v(inn, "laster", "gamma_vann")
    area = v(inn, "geometri", "areal_plate_m2")
    f_stb, f_dst = v(inn, "partialfaktorer", "upl_G_stb"), v(inn, "partialfaktorer", "upl_G_dst")
    uk = row07["uk_plate"]
    shaft_post = posts[v(ot, "heissjakt_post")] * kn_per_t
    a2 = v(ot, "andel_2_etasjer")

    def uplift(delta, d_t=0.0, d_keyvol=0.0):
        """delta: change of permanent weight on the tank (kN); d_t: slab made thicker downwards (m, floor fixed);
        d_keyvol: extra key concrete below the slab (m3), weight and buoyancy."""
        res = {}
        gc = v(inn, "laster", "gamma_betong")
        ukx = uk - d_t
        for label, key in v(ot, "vannstander").items():
            if label == "byggefase":
                continue
            z = v(inn, "vannstander", key)
            dst = f_dst * (max(0.0, z - ukx) * gw * area + (otr["tenner_oppdrift_kN"] + gw * d_keyvol if z > ukx else 0.0))
            base = (row07["plate_kN"] + gc * area * d_t + otr["vegger_kN"] + otr["tenner_betong_kN"] + gc * d_keyvol
                    + otr["betong_paa_plata_kN"] + delta)
            base2 = base - shaft_post * (1 - a2)
            res[f"{label} (+{z:.2f}), 5 etasjer"] = round(dst / (f_stb * (base + otr["bygg_via_soyler_5_etasjer_kN"])), 2)
            res[f"{label} (+{z:.2f}), 2 etasjer"] = round(dst / (f_stb * (base2 + otr["bygg_via_soyler_2_etasjer_kN"])), 2)
        return res

    # the reproduction of the basis must match the existing results
    u0 = uplift(0.0)
    for k, x in u0.items():
        assert abs(x - row07["utnyttelse"][k]) < 0.011, f"uplift not reproduced: {k} {x} vs {row07['utnyttelse'][k]}"

    weight = {}
    for name, delta in variants.items():
        weight[name] = {"endring_kN": round(delta), "delevegger_i_betong_kN": round(basis + delta),
                        "glidning_3_20": slide(delta), "oppdrift_plate_0_70": uplift(delta)}

    # largest removable weight before the sliding requirement at 10 kPa fails (bisection on delta <= 0)
    def margin(delta):
        r = slide(delta)[gl["dim_trafikk"]]
        return min(r["FS_hvile"] - gl["krav_FS"], r["FSd_hvile"] - gl["krav_FSd"])

    removable = max(0.0, float(weight["alle veggene i betong (grunnlaget)"]["glidning_3_20"][gl["dim_trafikk"]]["vekt_som_kan_fjernes_kN"]))
    # check of the value from sliding() by bisection on the rounded FS and FSd (within ca. 2 % of the margin)
    lo, hi = -basis - 2000.0, 0.0
    if margin(hi) >= 0:
        for _ in range(30):
            mid = (lo + hi) / 2
            if margin(mid) >= 0:
                hi = mid
            else:
                lo = mid
        assert abs(-hi - removable) < 0.05 * removable + 15, f"removable weight: bisection {-hi:.0f} vs sliding() {removable:.0f}"
    removable_m2 = removable / w_m2
    concrete_kN_m3 = wall["gamma_kN_m3"]
    summary = {
        "a_konstruktivt_betong": {"lengde_m": round(L_shaft, 2), "areal_m2": round(L_shaft * wall["hoyde_m"], 1),
                                   "vekt_kN": round(shaft_walls_w), "grunn": "bærer heissjakta i betong over"},
        "b_bare_vekt": {"lengde_m": round(L_all - L_shaft, 2), "areal_m2": round((L_all - L_shaft) * wall["hoyde_m"], 1),
                        "vekt_kN": round(w_ballast)},
        "margin_i_glidningen_kN": round(removable), "margin_tilsvarer_vegg_m2": round(removable_m2, 1),
        "margin_igjen_med_endeveggene_som_lettvegger_kN": round(removable - w_end),
        "c_fritt_valg_av_veggtype_krever_ekstra_vekt_kN": round(max(0.0, w_ballast - removable)),
        "c_tilsvarer_betong_m3": round(max(0.0, w_ballast - removable) / concrete_kN_m3, 1),
    }

    # 4. columns in or next to a partition wall
    near = []
    lim = v(d, "soyler_naer_vegg_m")
    seg_group = {i: g["navn"] for g in groups for i in g["segmenter"]}
    for c in tg["soyle_id"]["liste"]:
        for i, ((su0, su1), (sv0, sv1)) in enumerate(segs):
            cu, cv = (su0 + su1) / 2, (sv0 + sv1) / 2
            if (su1 - su0) >= (sv1 - sv0):       # long in u: centre line v = cv
                du = max(0.0, su0 - c["u"], c["u"] - su1)
                dist = math.hypot(du, c["v"] - cv)
            else:
                dv = max(0.0, sv0 - c["v"], c["v"] - sv1)
                dist = math.hypot(c["u"] - cu, dv)
            if dist <= lim:
                near.append({"soyle": c["id"], "segment": i, "gruppe": seg_group[i], "avstand_m": round(dist, 2),
                             "kilde": c["kilde"]})

    # 5. alternatives to permanent ballast (T197.82): the walls in (b) are removed (weight -w_ballast), and the
    # amount of another measure needed for the sliding requirement is searched for
    alt = v(d, "alternativer_uten_ballast")
    gc = v(inn, "laster", "gamma_betong")
    lay_name = gl["plassering"]

    def placed_q10(di, delta):
        sl = kb.sliding(di, "B", delta)
        st = next(x for x in sl["tilstander"] if x["tilstand"] == gl["tilstand"])
        return pick(st, gl["dim_trafikk"], lay_name)

    def ok(p):
        # exact (unrounded) check from sliding(): the weight that can still be removed is not negative
        return p["vekt_som_kan_fjernes_kN"] >= 0

    def bisect(fun, lo, hi, n=30):
        """smallest x in [lo, hi] with fun(x) ok (fun increasing); None if hi is not enough"""
        if not ok(fun(hi)):
            return None
        for _ in range(n):
            mid = (lo + hi) / 2
            if ok(fun(mid)):
                hi = mid
            else:
                lo = mid
        return hi

    def with_slab(dt):
        di = copy.deepcopy(inn)
        B = di["alternativer"]["B"]
        B["plate_t"] = B["plate_t"] + dt
        B["uk_plate"] = round(B["uk_plate"] - dt, 4)
        B["bunn_grop"] = round(B["bunn_grop"] - dt, 4)
        B["bunn_fundament"] = round(B.get("bunn_fundament", B["bunn_grop"] + dt) - dt, 4)
        return di

    def with_keys(depth=None, count=None):
        di = copy.deepcopy(inn)
        for lay in di["glidning"]["tenner"]["v"]["plasseringer"]:
            if lay["navn"] == lay_name:
                if depth is not None:
                    lay["dybde_m"] = depth
                if count is not None:
                    lay["antall"] = count
        return di

    no_b = -w_ballast
    base_p = placed_q10(inn, no_b)
    alts = {}
    # (a) slab cast thicker upwards in one pour (or a topping marked in the O&M documents), floor raised.
    # The required thickness is rounded up to whole centimetres.
    t_req = bisect(lambda t: placed_q10(inn, no_b + gc * area * t), *alt["sok_paastop_m"])
    t_top = math.ceil(t_req * 100 - 1e-9) / 100
    vol = area * t_top
    p = placed_q10(inn, no_b + gc * area * t_top)
    floor = inn["alternativer"]["B"]["gulv"]
    alts["a_tykkere_plate_oppover"] = {"nodvendig_m": round(t_req, 3), "valgt_m": t_top,
                                       "plate_m": round(inn["alternativer"]["B"]["plate_t"] + t_top, 2),
                                       "gulv": round(floor + t_top, 2), "vekt_kN": round(gc * area * t_top),
                                       "nodvendig_vekt_kN": round(gc * area * t_req),
                                       "betong_m3": round(vol, 1),
                                       "armering_kg_monolittisk": round(vol * alt["armering_konstruksjon_kg_m3"]),
                                       "armering_kg_som_paastop": round(vol * alt["armering_paastop_kg_m3"]),
                                       "graving_m3": 0, "graving_under_vann_m3": 0, "gulv_heves_m": t_top,
                                       "FS": p["FS_hvile"], "FSd": p["FSd_hvile"], "margin_kN": p["vekt_som_kan_fjernes_kN"],
                                       "oppdrift": uplift(no_b + gc * area * t_top)}
    # (a2) slab thicker downwards, floor fixed
    dt = bisect(lambda x: placed_q10(with_slab(x), no_b), *alt["sok_plate_m"])
    if dt is not None:
        vol = area * dt
        p = placed_q10(with_slab(dt), no_b)
        bottom = inn["alternativer"]["B"]["bunn_grop"]
        alts["a2_tykkere_plate"] = {"okning_m": round(dt, 3), "plate_m": round(inn["alternativer"]["B"]["plate_t"] + dt, 3),
                                    "betong_m3": round(vol, 1), "armering_kg": round(vol * alt["armering_konstruksjon_kg_m3"]),
                                    "graving_m3": round(vol, 1),
                                    "graving_under_vann_m3": round(area * max(0.0, min(alt["middel_hoyvann"], bottom) - (bottom - dt)), 1),
                                    "bunn_grop": round(bottom - dt, 3), "FS": p["FS_hvile"], "FSd": p["FSd_hvile"],
                                    "oppdrift": uplift(no_b, d_t=dt)}
    else:
        alts["a2_tykkere_plate"] = {"merknad": f"holder ikke innen {alt['sok_plate_m'][1]} m"}
    # (b) deeper keys (all), and more keys
    d0 = next(l["dybde_m"] for l in inn["glidning"]["tenner"]["v"]["plasseringer"] if l["navn"] == lay_name)
    dk = bisect(lambda x: placed_q10(with_keys(depth=x), no_b), *alt["sok_tann_dybde_m"])
    if dk is not None:
        kvol = alt["tenner_antall_betong"] * alt["tenner_lengde_m"] * alt["tenner_bredde_m"] * (dk - d0)
        p = placed_q10(with_keys(depth=dk), no_b)
        bottom = inn["alternativer"]["B"]["bunn_grop"]
        alts["b_dypere_tenner"] = {"dybde_m": round(dk, 3), "okning_m": round(dk - d0, 3), "tannbunn": round(bottom - dk, 3),
                                   "betong_m3": round(kvol, 1), "armering_kg": round(kvol * alt["armering_konstruksjon_kg_m3"]),
                                   "graving_m3": round(kvol, 1), "graving_under_vann_m3": round(kvol, 1),
                                   "FS": p["FS_hvile"], "FSd": p["FSd_hvile"], "oppdrift": uplift(no_b, d_keyvol=kvol)}
    else:
        alts["b_dypere_tenner"] = {"merknad": f"holder ikke innen {alt['sok_tann_dybde_m'][1]} m"}
    alts["b_flere_tenner"] = {str(n): {k: placed_q10(with_keys(count=n), no_b)[k] for k in ("FS_hvile", "FSd_hvile", "styrende")}
                              for n in alt["flere_tenner"]}
    # (c) deeper underpinning of the south wall: sliding() counts only its weight on the slip plane (tan phi x V_u);
    # extra depth below the key bottom adds 0.9 x concrete minus the water pressure under the foot, per metre
    phi = math.radians(v(inn, "glidning", "phi_grader"))
    gM = v(inn, "glidning", "gamma_M_friksjon")
    gstb = v(inn, "glidning", "vekt_opptalt")["faktor_stabiliserende"]
    dV = (gstb * alt["understoping_bredde_m"] * gc - gw * alt["understoping_bredde_m"]) * alt["understoping_lengde_m"]   # kN per m
    need_k = gl["krav_FS"] * base_p["skyvende_hvile_kN"] - base_p["FS_hvile"] * base_p["skyvende_hvile_kN"]
    need_d = gl["krav_FSd"] * base_p["skyvende_hvile_d_kN"] - base_p["FSd_hvile"] * base_p["skyvende_hvile_d_kN"]
    dz = max(need_k / (math.tan(phi) * dV), need_d / (math.tan(phi) / gM * dV))
    uvol = alt["understoping_bredde_m"] * alt["understoping_lengde_m"] * dz
    alts["c_dypere_understoping"] = {"ekstra_dybde_m": round(dz, 2), "bunn": round(inn["alternativer"]["B"]["bunn_grop"] - d0 - dz, 2),
                                     "betong_m3": round(uvol, 1), "graving_m3": round(uvol, 1), "graving_under_vann_m3": round(uvol, 1),
                                     "merknad": "Bare vekten av understøpingen regnes (som i sliding()). Glideplanet for blokken flyttes ikke. Overslag."}
    # (d) weight elsewhere in the tank: same weight as needed in (a)
    alts["d_vekt_et_annet_sted"] = {"vekt_kN": round(gc * area * t_req), "betong_m3": round(area * t_req, 1),
                                    "merknad": "Samme vekt som (a), f.eks. benker, sokler eller fortykket gulv lokalt. Må være varig og merkes, som ballastveggene."}
    # (e) the reserve layout in notat_glidning.md: underpinning and fewer, deeper keys (also the solution if psi0 = 1.0)
    lays = {l["navn"]: l for l in inn["glidning"]["tenner"]["v"]["plasseringer"]}
    sel, res_l = lays[lay_name], lays[alt["reserve_plassering"]]
    layers = inn["alternativer"]["B"]["uk_plate"] - inn["alternativer"]["B"]["bunn_grop"]

    def key_volumes(l):
        n = l["antall"] - (1 if l.get("forste_nokkel_understoping") else 0)
        L, b = alt["tenner_lengde_m"], alt["tenner_bredde_m"]
        return n * L * b * l["dybde_m"], n * L * b * (l["dybde_m"] + layers)    # excavation, concrete

    ex_s, co_s = key_volumes(sel)
    ex_r, co_r = key_volumes(res_l)
    u_extra = alt["understoping_bredde_m"] * alt["understoping_lengde_m"] * (res_l["dybde_m"] - sel["dybde_m"])

    def at(q, delta, name):
        sl = kb.sliding(inn, "B", delta)
        st = next(x for x in sl["tilstander"] if x["tilstand"] == gl["tilstand"])
        return pick(st, q, name)

    rs = at(gl["dim_trafikk"], no_b, res_l["navn"])
    alts["e_reserveplasseringen"] = {"plassering": res_l["navn"], "graving_tenner_ekstra_m3": round(ex_r - ex_s, 1),
                                     "betong_tenner_ekstra_m3": round(co_r - co_s, 1), "understoping_ekstra_m3": round(u_extra, 1),
                                     "graving_under_vann_m3": round(ex_r - ex_s + u_extra, 1),
                                     "FS": rs["FS_hvile"], "FSd": rs["FSd_hvile"], "margin_kN": rs["vekt_som_kan_fjernes_kN"]}
    # full traffic together with +3.20 (psi0 = 1.0): the reserve layout is then the sliding solution
    psi1 = {}
    for name, delta in (("alle veggene i betong", 0.0), ("endeveggene som lettvegger", -w_end), ("uten vektveggene", no_b)):
        pp = at(alt["full_trafikk"], delta, res_l["navn"])
        psi1[name] = {"FS": pp["FS_hvile"], "FSd": pp["FSd_hvile"], "margin_kN": pp["vekt_som_kan_fjernes_kN"]}
    alternatives = {"_om": "Vekten av deleveggene utenom veggene rundt heisen er tatt bort. Mengdene er det som kommer i tillegg til grunnlaget.",
                    "uten_ballastveggene": {"FS": base_p["FS_hvile"], "FSd": base_p["FSd_hvile"],
                                            "oppdrift": uplift(no_b)},
                    "ballastveggene_i_dag": {"areal_m2": round((L_all - L_shaft) * wall["hoyde_m"], 1),
                                             "betong_m3": round(w_ballast / gc, 1),
                                             "armering_kg": round(w_ballast / gc * alt["armering_konstruksjon_kg_m3"]),
                                             "forskaling_m2_vegg_tosidig": round((L_all - L_shaft) * wall["hoyde_m"], 1)},
                    "alternativer": alts,
                    "psi0_1_reserveplasseringen_15_kPa": psi1}

    out = {
        "vegger": {"grupper": out_groups, "sum_lengde_m": round(L_all, 2), "sum_areal_m2": round(L_all * wall["hoyde_m"], 1),
                   "sum_vekt_kN": round(L_all * wall["hoyde_m"] * w_m2),
                   "sum_betong_m3": round(L_all * wall["hoyde_m"] * wall["tykkelse_m"], 1),
                   "_merknad": "Lengden er den lange siden av hvert rektangel. mengder.md V-03 bruker disse lengdene (rettet 2026-12-19)."},
        "baering_heissjakt": bearing,
        "avstivning": {"_om": "Delevegger som står vinkelrett på en yttervegg og ender ved den, og største frie lengde mellom hjørner og slike vegger. "
                              "Med fri lengde over høyde over ca. 2 bærer veggen i høyden, og tverrveggene endrer momentet lite.",
                       "hoyde_m": round(H, 2), "yttervegger": bracing},
        "yttervegger_uten_avstivning": outer,
        "vekt": {"_om": "Glidning ved +3,20 med tennene som valgt (vekt × 0,9, friksjon 0,46, mobilisering 0,5, med friksjonen under "
                        "understøpingen, uten passiv motstand foran den siste tanna i basis) og oppdrift for plata 0,70 m, med vekten av "
                        "deleveggene endret per variant. Lettvegger regnes uten vekt. «vekt_som_kan_fjernes_kN» er fra sliding() og "
                        "gjelder hele karet før FS < 1,5 eller FSd < 1,0.",
                 "varianter": weight,
                 "storste_vekt_som_kan_fjernes_kN": round(removable),
                 "tilsvarer_betongvegg_m2": round(removable_m2, 1),
                 "oppsummering": summary,
                 "krav": {"FS": gl["krav_FS"], "FSd": gl["krav_FSd"], "trafikk": gl["dim_trafikk"]}},
        "soyler_i_eller_ved_delevegg": near,
        "alternativer_uten_ballast": alternatives,
    }
    p = DATA.with_name("delevegger_resultat.json")
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"wrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
