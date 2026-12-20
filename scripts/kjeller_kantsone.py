# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""
Edge zone of the plate in the landkar towards the canal (Fjordgata 30, T197.81).

The plate is a strip on Winkler springs from the stone wall (v 21.6) to the canal edge (v 32.2). A slip
surface under the canal edge takes away the ground under the plate in front of the cut (distance a from
the cut to the edge). The plate then carries part of the load over the sliding mass back to the ground
behind the cut ("relief", q_r in kPa over the whole width). The relief is limited by the design moment and
shear capacity of the plate at the cut; the strips (vanger) are not counted.

For each cut distance a the script gives
- q_r(a): the relief the plate can carry (used by kjeller_skraaning.py --edge),
- moment and shear at the cut, the stirrups that keep the failure ductile,
- with the springs (soft and stiff ground): the moment along the plate behind the cut and the length of
  the edge zone needed until the moment is below the capacity of the normal plate, the contact pressure
  behind (bearing and uplift), and the moment across (span between the strips) from the higher contact
  pressure, against the reinforcement across.

Everything is per metre of the whole width of the landkar: plate values per metre of plate times the share
of the width that is plate (the strips cross the cut and are not counted).

Inputs: prosjektering/kjeller/beregninger/kantsone.json (and the files it points to).
Output: prosjektering/kjeller/beregninger/kantsone_resultat.json

Usage (from the project root):
    uv run scripts/kjeller_kantsone.py
"""
from __future__ import annotations

import json
import os
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")          # small dense solves: one thread is fastest
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np  # noqa: E402

BASE = Path("prosjektering/kjeller/beregninger")


def load(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"))


def capacities(pl, kz, conc, stir):
    """Design moment along v, shear without and with stirrups, per metre of plate, edge zone and normal plate."""
    fyd = conc["fyk_MPa"] / conc["gamma_s"]
    fcd = conc["alpha_cc"] * conc["fck_MPa"] / conc["gamma_c"]
    out = {}
    for name, t, As, c in (("plate", pl["tykkelse_m"], pl["armering_langs_v_mm2_per_m"], pl["armering_senter_fra_kant_m"]),
                           ("kantsone", kz["tykkelse_m"], kz["armering_langs_v_mm2_per_m"], kz["armering_senter_fra_kant_m"])):
        d = (t - c) * 1000.0
        x = As * fyd / (0.8 * fcd * 1000.0)
        m_rd = As * fyd * (d - 0.4 * x) / 1e6
        k = min(1.0 + (200.0 / d) ** 0.5, 2.0)
        rho = min(As / (1000.0 * d), 0.02)
        v_rdc = max(0.18 / conc["gamma_c"] * k * (100 * rho * conc["fck_MPa"]) ** (1 / 3),
                    0.035 * k ** 1.5 * conc["fck_MPa"] ** 0.5) * d
        asw = np.pi * stir["diameter_mm"] ** 2 / 4 / stir["senteravstand_paa_tvers_m"] / (stir["senteravstand_langs_m"] * 1000.0)
        v_rds = asw * 0.9 * d * fyd * stir["cot_theta"] / 1000.0             # kN/m
        nu = 0.6 * (1 - conc["fck_MPa"] / 250)
        v_rdmax = 0.9 * d * nu * fcd / (stir["cot_theta"] + 1 / stir["cot_theta"])  # kN/m
        # across (u): the bars across lie inside the bars along v
        d_u = d - 0.5 * 12 - 0.5 * (20 if name == "kantsone" else 12)
        m_rd_u = pl["armering_mm2_per_m_tvers"] * fyd * 0.9 * d_u / 1e6
        out[name] = {"tykkelse_m": t, "d_mm": round(d), "x_over_d": round(x / d, 2), "M_Rd_kNm_per_m": round(m_rd, 1),
                     "V_Rd_c_kN_per_m": round(v_rdc, 1), "V_Rd_s_kN_per_m": round(v_rds, 1),
                     "V_Rd_max_kN_per_m": round(v_rdmax, 1), "M_Rd_tvers_kNm_per_m": round(m_rd_u, 1)}
    return out


def spring_k(st, sk, depth):
    """Winkler stiffness (kN/m3) for fill bottom fb, clay modulus M (MPa) and influence depth below the plate."""
    z_plate = 0.3                                             # underside of the plate mid landkar (terrain)
    out = []
    v = lambda o: o["v"] if isinstance(o, dict) and "v" in o else o
    m_fill = v(st["fyll"]["M_MPa"])
    for fb in sk["lag"]["fyll_bunn"]["verdier"]:
        for M in v(st["leire"]["M_MPa"]):
            h_fill = max(0.0, min(depth, z_plate - fb))
            h_clay = max(0.0, depth - h_fill)
            out.append({"fyll_bunn": fb, "M_leire_MPa": M, "influensdybde_m": depth,
                        "k_kN_m3": 1.0 / (h_fill / (m_fill * 1000) + h_clay / (M * 1000))})
    return out


def winkler(x, ei, k, cut, q_r, q_base, n_iter=30):
    """Strip on tension-free springs, free at both ends. Springs for x < cut, relief q_r (kPa) on x >= cut.
    q_base is the existing contact pressure (the springs only take the change, and release when the total
    pressure would be negative). Returns w (m, down positive), moment M (kNm/m, sagging positive), shear V,
    and the total contact pressure p."""
    n = len(x)
    dx = x[1] - x[0]
    ndof = 2 * n
    K = np.zeros((ndof, ndof))
    ke = ei / dx ** 3 * np.array([[12, 6 * dx, -12, 6 * dx], [6 * dx, 4 * dx ** 2, -6 * dx, 2 * dx ** 2],
                                  [-12, -6 * dx, 12, -6 * dx], [6 * dx, 2 * dx ** 2, -6 * dx, 4 * dx ** 2]])
    for e in range(n - 1):
        idx = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        K[np.ix_(idx, idx)] += ke
    trib = np.full(n, dx)
    trib[0] = trib[-1] = dx / 2
    F = np.zeros(ndof)
    F[0::2] = np.where(x >= cut, q_r * trib, 0.0)
    active = x < cut
    for _ in range(n_iter):
        Kt = K.copy()
        Kt[0::2, 0::2] += np.diag(np.where(active, k * trib, 0.0))
        Kt[1::2, 1::2] += np.eye(n) * 1e-9
        w = np.linalg.solve(Kt, F)[0::2]
        p = q_base + np.where(active, k * w, 0.0)
        new = (x < cut) & (p > -1e-9)
        if np.array_equal(new, active):
            break
        active = new
    react = np.where(active, k * w * trib, 0.0)
    load = F[0::2]
    # equilibrium from the free canal end towards the wall: shear and moment at each node
    V = np.zeros(n)
    M = np.zeros(n)
    for i in range(n - 2, -1, -1):
        V[i] = V[i + 1] + (load[i + 1] - react[i + 1])
        M[i] = M[i + 1] - V[i] * dx                    # lumped loads: the shear is constant in each element
    p = q_base + np.where(active, k * w, 0.0)
    return w, M, V, np.where(x < cut, p, np.nan)


def relief_table(x, L, ei, share, ks, avals, q_char, gam, caps, zone, wlim):
    """Largest relief q_r(a) (kPa over the whole width) that keeps every check: moment in the edge zone and in
    the normal plate, shear (with stirrups), bearing and uplift behind the cut, the moment across (span between
    the strips) from the higher contact pressure, and the tip deflection. The responses are linear in q_r as
    long as nothing lifts, so one solve with q_r = 1 per cut and spring stiffness is enough."""
    out = []
    for a in avals:
        best, why = q_char, "lasten"
        for k in ks:
            w, M, V, p = winkler(x, ei, k, L - a, 1.0, 1e6)
            dp = p - 1e6
            inz = x >= L - zone
            cand = [(caps["M_zone"] / (gam * np.abs(M[inz]).max()), "moment i kantsonen"),
                    (caps["M_plate"] / (gam * np.abs(M[~inz]).max()) if (~inz).any() else 1e9, "moment i plata bak kantsonen"),
                    (caps["V"] / (gam * np.abs(V).max()), "skjær"),
                    ((caps["bearing"] / gam - q_char) / np.nanmax(dp), "bæreevne bak kuttet"),
                    (((caps["M_cross"] / (0.1 * caps["span"] ** 2) + 1.35 * caps["g_zone"]) / gam - q_char) / np.nanmax(dp), "moment på tvers"),
                    (q_char / -np.nanmin(dp) if np.nanmin(dp) < 0 else 1e9, "oppløft"),
                    (wlim / (w[-1] * 1000.0) if w[-1] > 0 else 1e9, "nedbøyning ved kanten")]
            c = min(cand)
            if c[0] < best:
                best, why = c[0], f"{c[1]} (k {k:.0f} kN/m³)"
        out.append({"a_m": round(float(a), 2), "q_r_kPa": round(float(max(best, 0.0)), 1), "styrer": why})
    return out


def piles(cfg, lr):
    """Overslag over pelene under plata i den ytterste sonen mot kanalen, for hver leirvariant: lasten i sonen
    (bruddgrense), negativ friksjon fra fyllet og den øvre leira, friksjon i leira under glideflatene, antall med
    spiss på den gitte koten og lengden som trengs med samme antall som med middels leire, blokkbrudd for gruppa,
    og sideveis last fra jord som beveger seg mot kanalen (overslag)."""
    pc = cfg["peler"]
    area = pc["sone_m"] * pc["bredde_m"]
    q_uls = pc["G"] * lr["etter_egenvekt_kPa"] + pc["Q"] * lr["drift_nyttelast_dimensjonerende_kPa"]
    n_ed = q_uls * area + pc["tillegg_trapperom_kN"]
    z_top, z_bot, fb, D = pc["friksjon_fra_kote"], pc["spiss_kote"], pc["fyll_bunn"], pc["diameter_m"]
    per = np.pi * D
    # negative friction from the underside of the plate (about +0.3) down to the friction zone, buoyant soil
    h_nf = 0.3 - z_top
    nf_k = pc["negativ_friksjon"]["beta"] * 9.0 * h_nf / 2 * per * h_nf
    nf_d = pc["G"] * nf_k

    def shaft(su0, k, zt, zb):
        su_mid = su0 + k * ((fb - zt) + (fb - zb)) / 2
        return pc["alfa"] * su_mid * per * (zt - zb), su_mid

    out = {"sone_m": pc["sone_m"], "lastareal_m2": round(area, 1), "q_bruddgrense_kPa": round(q_uls, 1), "N_Ed_kN": round(n_ed),
           "negativ_friksjon_k_kN_per_pel": round(nf_k, 1), "negativ_friksjon_d_kN_per_pel": round(nf_d, 1), "leire": {}}
    n_mid = None
    for name in ("middels", "bløt", "fast"):
        su0, k = pc["leire"][name]
        r_k, su_mid = shaft(su0, k, z_top, z_bot)
        r_d = r_k / pc["motstandsfaktor"]
        n = int(np.ceil(n_ed / (r_d - nf_d)))
        if name == "middels":
            n_mid = n
        # the tip that gives the same number of piles as with medium clay
        need = n_ed / n_mid + nf_d
        zb = z_bot
        while shaft(su0, k, z_top, zb)[0] / pc["motstandsfaktor"] < need and zb > -40:
            zb -= 0.25
        # block failure of the group: shaft on the perimeter of the group and the base, undrained
        su_tip = su0 + k * (fb - z_bot)
        block = 2 * (pc["sone_m"] + pc["bredde_m"]) * (z_top - z_bot) * su_mid + area * 9 * su_tip
        out["leire"][name] = {"su_middel_kPa": round(su_mid, 1), "R_k_per_pel_kN": round(r_k), "R_d_per_pel_kN": round(r_d),
                              "antall_med_spiss_paa": {"kote": z_bot, "antall": n, "pelemeter": round(n * (0.3 - z_bot))},
                              "spiss_for_samme_antall_som_middels": {"antall": n_mid, "kote": zb, "lengde_m": round(0.3 - zb, 1)},
                              "blokkbrudd_utnyttelse": round(n_ed / (block / pc["motstandsfaktor"]), 2)}
    # sideways load: ultimate pressure in the fill (about 3 Kp gamma' z D) and in the upper clay (9 su D) down to z_top
    kp = np.tan(np.radians(45 + 15)) ** 2
    h_fill = 0.3 - fb
    f_fill = 3 * kp * 9.0 * D * h_fill ** 2 / 2
    su0, k = pc["leire"]["middels"]
    f_clay = 9 * (su0 + k * (fb - z_top) / 2) * D * max(fb - z_top, 0)
    t = pc["vegg_mm"] / 1000
    m_rd = (D ** 2 * t - (D - 2 * t) ** 2 * t) * 0 + (D ** 3 - (D - 2 * t) ** 3) / 6 * pc["fy_MPa"] * 1000 / 1.05
    out["sideveis"] = {"F_fyll_bruddgrense_kN_per_pel": round(f_fill, 1), "F_leire_over_friksjonssonen_kN_per_pel": round(f_clay, 1),
                       "M_innspent_hode_kNm": round(f_fill * h_fill / 3 + f_clay * (h_fill + max(fb - z_top, 0) / 2), 1),
                       "M_Rd_pel_kNm": round(m_rd, 1), "vegg_mm": pc["vegg_mm"]}
    out["antall"] = n_mid
    out["lengde_m"] = round(0.3 - z_bot, 1)
    out["pelemeter"] = round(n_mid * (0.3 - z_bot))
    return out


def relief_table(x, L, ei, share, ks, avals, q_char, gam, caps, zone, wlim):
    """Largest relief q_r(a) (kPa over the whole width) that keeps every check: moment in the edge zone and in
    the normal plate, shear (with stirrups), bearing and uplift behind the cut, the moment across (span between
    the strips) from the higher contact pressure, and the tip deflection. The responses are linear in q_r as
    long as nothing lifts, so one solve with q_r = 1 per cut and spring stiffness is enough."""
    out = []
    for a in avals:
        best, why = q_char, "lasten"
        for k in ks:
            w, M, V, p = winkler(x, ei, k, L - a, 1.0, 1e6)
            dp = p - 1e6
            inz = x >= L - zone
            cand = [(caps["M_zone"] / (gam * np.abs(M[inz]).max()), "moment i kantsonen"),
                    (caps["M_plate"] / (gam * np.abs(M[~inz]).max()) if (~inz).any() else 1e9, "moment i plata bak kantsonen"),
                    (caps["V"] / (gam * np.abs(V).max()), "skjær"),
                    ((caps["bearing"] / gam - q_char) / np.nanmax(dp), "bæreevne bak kuttet"),
                    (((caps["M_cross"] / (0.1 * caps["span"] ** 2) + 1.35 * caps["g_zone"]) / gam - q_char) / np.nanmax(dp), "moment på tvers"),
                    (q_char / -np.nanmin(dp) if np.nanmin(dp) < 0 else 1e9, "oppløft"),
                    (wlim / (w[-1] * 1000.0) if w[-1] > 0 else 1e9, "nedbøyning ved kanten")]
            c = min(cand)
            if c[0] < best:
                best, why = c[0], f"{c[1]} (k {k:.0f} kN/m³)"
        out.append({"a_m": round(float(a), 2), "q_r_kPa": round(float(max(best, 0.0)), 1), "styrer": why})
    return out


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stability", action="store_true", help="also run the stability at the canal edge for the alternatives")
    ap.add_argument("--workers", type=int, default=12)
    args = ap.parse_args()
    cfg = load("kantsone.json")
    f = cfg["filer"]
    fk = load(f["plate"])["plate_landkar"]["v"]
    fr = load(f["plate_resultat"])["plate_landkar"]
    lr = load(f["laster"])["landkar"]
    st = load(f["setning"])
    sk = load(f["skraaning"])
    vg = load(f["vanger"])["vanger"]
    conc, stir = cfg["betong"], cfg["skjaerarmering"]
    gam = cfg["lastfaktor_plata"]["v"]
    share = 1.0 - sum(s["bredde_snitt_m"] for s in vg) / fk["bredde_m"]
    q_char = lr["drift_sum_psi2_kPa"]
    bear = min(r["grunntrykk_kPa"] / r["utnyttelse_plata_og_egenvekt_rundt"][cfg["baereevne_sett"]["v"]]
               for r in fr["lokalt_per_rekke"].values())
    ks = sorted({round(k["k_kN_m3"]) for depth in cfg["fjaerstivhet"]["influensdybde_m"] for k in spring_k(st, sk, depth)})
    L = fk["v_kanalkant"] - 21.6
    x = np.arange(0.0, L + 1e-9, cfg["modell"]["elementlengde_m"])
    a0, a1, da = cfg["modell"]["cut_avstand_m"]
    avals = np.arange(a0, a1 + 1e-9, da)
    E = conc["E_cm_MPa"] * 1000 * conc["stivhet_risset_andel"]
    wlim = cfg["nedboyning_ved_kanten_mm"]["v"]
    variants = {}
    for var in cfg["varianter_plate"]:
        kz = {"tykkelse_m": var["tykkelse_m"], "armering_langs_v_mm2_per_m": var["armering_langs_v_mm2_per_m"],
              "armering_senter_fra_kant_m": var["armering_senter_fra_kant_m"]}
        cap = capacities(fk, kz, conc, stir)
        z, pl = cap["kantsone"], cap["plate"]
        t_x = np.where(x >= L - var["bredde_m"], var["tykkelse_m"], pl["tykkelse_m"])
        ei = float(np.mean(E * t_x ** 3 / 12)) * share
        caps = {"M_zone": z["M_Rd_kNm_per_m"] * share, "M_plate": pl["M_Rd_kNm_per_m"] * share,
                "V": min(max(z["V_Rd_c_kN_per_m"], z["V_Rd_s_kN_per_m"]), z["V_Rd_max_kN_per_m"]) * share,
                "bearing": bear, "M_cross": z["M_Rd_tvers_kNm_per_m"], "span": fr["boyning"]["spenn_m"], "g_zone": 25.0 * var["tykkelse_m"]}
        rows = {}
        for kname, kset, wl in (("alle stivheter, nedbøyning begrenset", ks, wlim), ("bare bæreevne og armering (øvre)", [max(ks)], 1e9)):
            rows[kname] = relief_table(x, L, ei, share, kset, avals, q_char, gam, caps if kname.startswith("alle") else {**caps, "M_cross": 1e9}, var["bredde_m"], wl)
        # moment and shear at the cut for the relief, against the capacity without stirrups (ductility)
        rel = rows["alle stivheter, nedbøyning begrenset"]
        v_ed = max(gam * r["q_r_kPa"] * r["a_m"] for r in rel)
        # the plate with the relief that holds every check, for a few cuts and the softest and stiffest ground
        detail = []
        for r in rel:
            if r["a_m"] not in (1.0, 2.0, 3.0, 4.0):
                continue
            for k in (min(ks), max(ks)):
                w, M, V, pp = winkler(x, ei, k, L - r["a_m"], r["q_r_kPa"], q_char)
                over = np.where(gam * np.abs(M) > caps["M_plate"])[0]
                detail.append({"a_m": r["a_m"], "k_kN_m3": k, "q_r_kPa": r["q_r_kPa"],
                               "M_Ed_maks_kNm_per_m_bredde": round(float(gam * np.abs(M).max()), 1),
                               "V_Ed_maks_kN_per_m_bredde": round(float(gam * np.abs(V).max()), 1),
                               "kantsone_trengs_m": round(float(L - x[over.min()]), 2) if len(over) else 0.0,
                               "p_maks_kPa": round(float(np.nanmax(pp)), 1), "p_min_kPa": round(float(np.nanmin(pp)), 1),
                               "nedboyning_kanten_mm": round(float(w[-1] * 1000), 1)})
        variants[var["navn"]] = {"detaljer": detail, "kapasitet_per_m_plate": cap, "kapasitet_per_m_bredde": {k: round(v, 1) for k, v in caps.items() if k not in ("span", "g_zone")},
                                 "avlastning": rows, "V_Ed_maks_kN_per_m_bredde": round(v_ed, 1),
                                 "boyler_trengs": bool(v_ed > z["V_Rd_c_kN_per_m"] * share)}
    out = {"_om": "Laget av scripts/kjeller_kantsone.py fra kantsone.json. Avlastningen q_r (kPa over hele bredden) er lasten plata kan bære tilbake fra bruddlegemet, som funksjon av avstanden a fra kuttet til kanten.",
           "plate_andel_av_bredden": round(share, 3), "last_over_legemet_kPa": q_char, "lastfaktor": gam,
           "baereevne_dim_kPa": round(bear, 1), "fjaerstivhet_kN_m3": ks, "nedboyning_grense_mm": wlim,
           "varianter": variants}
    out["peler"] = piles(cfg, lr)
    if args.stability:
        out["stabilitet"] = stability(cfg, variants, args.workers)
    elif (BASE / "kantsone_resultat.json").exists():          # keep the last stability run
        old = json.loads((BASE / "kantsone_resultat.json").read_text(encoding="utf-8"))
        if "stabilitet" in old:
            out["stabilitet"] = old["stabilitet"]
    (BASE / "kantsone_resultat.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", BASE / "kantsone_resultat.json")
    return 0


# --- stability at the canal edge for the alternatives (worker at module level) -------------------------------

def _stab_job(args):
    import sys
    sys.path.insert(0, str(Path(__file__).parent))
    import kjeller_skraaning as ksr
    alt, relief, fb, ci, clay, su, phase = args
    d = ksr.load_inputs(ksr.DATA)
    if alt.get("fyll_phi"):                                   # sensitivity to the friction angle of the fill
        d["lag"]["fyll"]["phi"] = alt["fyll_phi"]
    var = next(v for v in ksr.strip_variants(d) if v["navn"] == d["vanger"]["plot_variant"])
    e = d["kanalkant"]
    case = d["vann"]["tilstander"][ci]
    before = phase.startswith("for")
    if phase == "for_psi2":                                   # today's building with the same use load as after
        lr = json.loads((ksr.DATA.parent / d["laster"]["fil_laster"]).read_text(encoding="utf-8"))
        r = d["_resolved"]
        r["faser"]["for_psi2"] = {"kjeller": lr["kjeller"]["for_egenvekt_kPa"] + lr["kjeller"]["drift_nyttelast_vedvarende_psi2_kPa"],
                                  "landkar_uten_vanger": lr["landkar"]["for_egenvekt_kPa"] + lr["landkar"]["drift_nyttelast_vedvarende_psi2_kPa"]
                                  - r["vanger_kPa_i_landkaret"]}
    t0 = np.array(d["terreng"]["punkter"], dtype=float)
    vv = np.arange(32.2, 50.0, 0.1)
    old = np.interp(vv, t0[:, 0], t0[:, 1])
    stone = None if before else {"length": alt.get("plastring_m", 1.5), "thickness": 0.5, "phi": e["stein"]["phi"], "gamma": e["stein"]["gamma"]}
    bm = alt.get("motfylling")
    if bm:
        top = np.where(vv <= bm["til_v"], -0.18, -0.18 - (vv - bm["til_v"]) / bm["helning"])
        new = np.maximum(old, np.minimum(top, old + bm["hoyde_m"]))
        d["terreng"]["punkter"] = [p for p in t0.tolist() if p[0] < 32.2] + [[float(a), float(b)] for a, b in zip(vv, new)] \
            + [p for p in t0.tolist() if p[0] >= 50.0]
        length = float(vv[new > old + 0.01].max() - 32.2)
        dug = 32.2 + (length if bm["slam_graves_ut"] else alt["plastring_m"])
        stone = {**stone, "length": length, "thickness": 0.0, "bottom": (vv, np.where(vv <= dug, old - 0.5, old))}
    sec = ksr.Section(d, case, fb, *su, phase=phase, strips=var["strips"])
    sec.with_tank = not before
    boxes = [tuple(b) for b in alt.get("laster", [])]
    if alt.get("trapperom"):
        boxes.append(tuple(alt["trapperom"]))
    if before or alt.get("uten_kantbjelke"):
        bottom = None
    else:
        bottom = alt.get("barriere_bunn", -0.18 - alt.get("kantbjelke_m", 1.0))
    edge = {"v_front": 32.2, "beam_width": alt.get("barriere_bredde_m", 0.5), "beam_bottom": bottom, "plate_v0": 21.6,
            "plate_breaks": True, "load_to_front": True, "box": boxes or None, "stone": stone,
            "piles": [tuple(x) for x in alt["peler"]] if alt.get("peler") else None,
            "plate_relief": {"a": np.array([r["a_m"] for r in relief]), "q": np.array([r["q_r_kPa"] for r in relief])} if relief else None}
    b = ksr.edge_search(ksr.EdgeModel(sec, edge), ksr.edge_circles(e["sok"]), 21.6, 31.7, 32.2 - e["lokalt_bak_kanten_m"]["v"])
    return alt["navn"], phase, fb, clay, b


def stability(cfg, variants, workers):
    from concurrent.futures import ProcessPoolExecutor
    sk = load(cfg["filer"]["skraaning"])
    L = sk["lag"]["leire"]
    clays = {n: (L["su_topp_kPa"][i], L["su_okning_kPa_per_m"][i]) for i, n in enumerate(("bløt", "middels", "fast"))}
    jobs = []
    for alt in cfg["stabilitet"]["alternativer"]:
        relief = None
        if alt.get("plata"):
            relief = variants[alt["plata"]]["avlastning"][alt.get("avlastning", "alle stivheter, nedbøyning begrenset")]
        for fb in sk["lag"]["fyll_bunn"]["verdier"]:
            for clay in alt.get("leire", ["middels"]):
                for phase in alt.get("faser", ["drift_psi2"]):
                    for ci in range(len(sk["vann"]["tilstander"])):
                        jobs.append((alt, relief, fb, ci, clay, clays[clay], phase))
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_stab_job, jobs, chunksize=2))
    out = {}
    for name, phase, fb, clay, b in res:
        cell = out.setdefault(name, {}).setdefault(f"{phase}, {clay}, fyll {fb}", {})
        for key in ("foran", "under_lokalt", "under"):
            if b[key] and (key not in cell or b[key]["FS"] < cell[key]["FS"]):
                cell[key] = b[key]
    return out


if __name__ == "__main__":
    raise SystemExit(main())
