# /// script
# requires-python = ">=3.10"
# ///
"""
Foundations towards the canal in Fjordgata 30 (T197.26): the 1983 concrete strips (vanger) under
column lines C-F and the pad foundations in line B.

Three questions:
  1. Back-analysis: which line load have the strips carried for ~40 years, which ground pressure
     does that give (centric, and eccentric as RIB found the columns), and which friction angle must
     the fill at least have for the strips to have stood (unfactored, gamma_M = 1)?
  2. Check: do the strips and pads carry the load after the conversion (ULS, design capacity with
     gamma_M = 1.3), unchanged and with RIB's widening of 0.4 m?
  3. Design: which centric width is needed, per soil set and embedment?

Bearing capacity as in kjeller_baereevne.py (Janbu, effective stress, no shape factors,
calibrated against RIB 13.06.2025):
    sigma = Nq (p' + a) + 1/2 Ngamma gamma' B - a,  tan rho = tan phi / gamma_M
Eccentric load: effective width B' = B - 2e (Meyerhof).

Loads are read from the load chain (egenvekt_for/etter_resultat.json, laster_resultat.json), strip
geometry from vanger_ifc.json and soil sets from baereevne.json, so a number stands in one place.

Inputs with sources: prosjektering/kjeller/beregninger/fundamenter_kanal.json.
Results: prosjektering/kjeller/beregninger/fundamenter_kanal_resultat.json, and tables printed.

Usage (from the project root):
    uv run scripts/kjeller_fundamenter_kanal.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

DATA = Path("prosjektering/kjeller/beregninger/fundamenter_kanal.json")
G_ACC = 9.81


def load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def factors(phi: float, gm: float) -> tuple[float, float]:
    rho = math.atan(math.tan(math.radians(phi)) / gm)
    nq = (1 + math.sin(rho)) / (1 - math.sin(rho)) * math.exp(math.pi * math.tan(rho))
    ng = 1.5 * (nq - 1) * math.tan(rho)
    return nq, ng


def bearing(phi: float, a: float, gam: float, b: float, p: float, gm: float) -> float:
    """Bearing capacity (kPa). Attraction not divided by gamma_M, as in kjeller_baereevne.py."""
    nq, ng = factors(phi, gm)
    return nq * (p + a) + 0.5 * ng * gam * b - a


def phi_needed(q: float, gam: float, b: float, p: float) -> float:
    """Smallest friction angle (c = 0, gamma_M = 1) whose capacity reaches q. Bisection."""
    lo, hi = 10.0, 50.0
    if bearing(hi, 0, gam, b, p, 1.0) < q:
        return float("nan")
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if bearing(mid, 0, gam, b, p, 1.0) >= q:
            hi = mid
        else:
            lo = mid
    return hi


def eccentric(n_col: float, e_col: float, w: float, b: float) -> tuple[float, float, float]:
    """Column load n_col at eccentricity e_col plus centric self-weight w on width b.
    Returns (eccentricity of the resultant, effective width, pressure on effective width)."""
    e = n_col * e_col / (n_col + w)
    b_eff = b - 2 * e
    return e, b_eff, (n_col + w) / b_eff if b_eff > 0 else float("inf")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = load(str(DATA))
    src = d["leses_fra"]["v"]
    ef, ee, lr, lb, br, vi = (load(src[k]) for k in
                              ("egenvekt_for", "egenvekt_etter", "laster", "laster_bygg", "baereevne", "vanger_ifc"))

    area = lb["soner"]["landkar"]["areal_m2"]
    # Own concrete of the foundations in the landkar zone (strips, pillars, plinths), counted separately
    own = sum(ef["tonn_per_etasje_del_sone"][fl][part].get("landkar", 0.0)
              for fl, part in d["fundamentenes_egen_betong"]["v"].items())
    before_t = ee["for_tonn"]["landkar"]
    walls_t = sum(parts.get("vegger (laft og svill)", {}).get("landkar", 0.0)
                  for parts in ef["tonn_per_etasje_del_sone"].values())
    separate = sum(p["tonn"].get("landkar", 0.0) for p in ee["poster"] if p["post"] in d["egen_fundamentering_etter"]["v"])
    after_t = ee["etter_tonn"]["landkar"]
    g_before = (before_t - own) * G_ACC / area
    g_after = (after_t - own - separate) * G_ACC / area
    zone = lr["landkar"]
    q_use_before = zone["for_bruk_kPa"]
    q_actual, q_psi2, q_dim = (zone["drift_nyttelast_faktisk_kPa"], zone["drift_nyttelast_vedvarende_psi2_kPa"],
                               zone["drift_nyttelast_dimensjonerende_kPa"])
    snow = lb["snø"]["v"]
    loads = {
        "betong_i_fundamentene_tonn": round(own, 1),
        "fra_bygget_for_egenvekt_kPa": round(g_before, 2),
        "fra_bygget_for_bruk_kPa": q_use_before,
        "fra_bygget_etter_egenvekt_kPa": round(g_after, 2),
        "egen_fundamentering_etter_tonn": round(separate, 1),
        "nyttelast_faktisk_kPa": q_actual,
        "nyttelast_psi2_kPa": q_psi2,
        "nyttelast_dimensjonerende_kPa": q_dim,
        "snø_kPa": snow,
    }

    gc, gw = d["betong_kN_m3"]["v"], d["vann_kN_m3"]["v"]
    gam = d["gamma_jord_tilbakeregning_kN_m3"]["v"]
    p_old = d["overdekning_eksisterende_m"]["v"] * gam
    e_edge = d["soyle_fra_kanten_m"]["v"]
    gm = br["materialkoeffisient"]["v"]
    sets = br["sett"]["v"]
    lf = d["lastfaktorer"]["v"]
    covers = d["overdekning_ny_m"]["v"]
    set_dim = d["dimensjonerende_sett"]["v"]
    cover_dim = d["dimensjonerende_overdekning_m"]["v"]

    def uls(g: float, q: float, s: float) -> float:
        return max(f["G"] * g + f["Q"] * f["psi0_Q"] * q + f["S"] * f["psi0_S"] * s for f in lf.values())

    def width_needed(n_ed_sup: float, thick: float, s: dict, p: float, unit_area: bool) -> float:
        """Smallest centric width with design pressure <= design capacity. Self-weight of the new
        section (in air, low tide) is included with the G factor of the governing combination."""
        gfac = max(f["G"] for f in lf.values())
        for i in range(1, 1201):
            b = i * 0.01
            w = gc * thick * (b * b if unit_area else b)
            q_ed = (n_ed_sup + gfac * w) / (b * b if unit_area else b)
            if q_ed <= bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"], b, p, gm):
                return round(b, 2)
        return float("nan")

    res: dict = {"laster_landkar": loads, "vanger": {}, "punktfundament_B": {}}

    # ---- strips C-F
    for name, v in d["vanger"]["v"].items():
        ifc = vi["vanger"][v["ifc_indeks"]]
        b, t, lbw = ifc["bredde_snitt_m"], ifc["tykkelse_m"], v["lastbredde_m"]
        e_col = b / 2 - e_edge
        w_air, w_sub = gc * b * t, (gc - gw) * b * t
        r: dict = {"bredde_m": b, "tykkelse_m": t, "lastbredde_m": lbw, "soyle_eksentrisitet_m": round(e_col, 2)}

        # 1. Back-analysis: past load (lower estimate: submerged self-weight)
        n_past = (g_before + q_use_before) * lbw
        q_c = (n_past + w_sub) / b
        e_r, b_eff, q_e = eccentric(n_past, e_col, w_sub, b)
        r["for"] = {
            "last_fra_bygget_kN_m": round(n_past, 1),
            "egenvekt_vange_neddykket_kN_m": round(w_sub, 1),
            "grunntrykk_sentrisk_kPa": round(q_c, 1),
            "effektiv_bredde_m": round(b_eff, 2),
            "grunntrykk_eksentrisk_kPa": round(q_e, 1),
            "phi_minst_sentrisk_grader": round(phi_needed(q_c, gam, b, p_old), 1),
            "phi_minst_eksentrisk_grader": round(phi_needed(q_e, gam, b_eff, p_old), 1),
            "utnyttelse_uten_materialfaktor": {
                sn: {"sentrisk": round(q_c / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"], b, p_old, 1.0), 2),
                     "eksentrisk": round(q_e / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"], b_eff, p_old, 1.0), 2)}
                for sn, s in sets.items()},
        }

        # Actual and quasi-permanent pressure after (centric, as a widened strip will be), vs before
        n_act = (g_after + q_actual) * lbw
        n_psi2 = (g_after + q_psi2) * lbw
        r["etter_bruk"] = {
            "last_fra_bygget_faktisk_kN_m": round(n_act, 1),
            "last_fra_bygget_psi2_kN_m": round(n_psi2, 1),
            "okning_faktisk_mot_for": round(n_act / n_past, 2),
            "okning_psi2_mot_for": round(n_psi2 / n_past, 2),
        }

        # 2. ULS check of the existing strip and of RIB's widening
        n_ed = uls(g_after * lbw, q_dim * lbw, snow * lbw)
        gfac = max(f["G"] for f in lf.values())
        r["bruddgrense"] = {"last_fra_bygget_kN_m": round(n_ed, 1), "rib_2025_kontorlast_kN_m": v["rib_bruddlast_kN_m"],
                            "mot_rib": round(n_ed / v["rib_bruddlast_kN_m"], 2)}
        checks = {}
        for label, bb, ec in (("uendret", b, e_col), ("rib_0_4_m", b + 0.4, (b + 0.4) / 2 - (e_edge + 0.4))):
            w = gfac * gc * bb * t
            e_r, b_eff, q = eccentric(n_ed, ec, w, bb)
            checks[label] = {"bredde_m": round(bb, 2), "effektiv_bredde_m": round(b_eff, 2), "grunntrykk_kPa": round(q, 1),
                             "utnyttelse": {sn: round(q / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"],
                                                                  b_eff, 0.0, gm), 2) for sn, s in sets.items()}}
        r["bruddgrense"]["kontroll"] = checks

        # 3. Required centric width per set and embedment
        r["nodvendig_bredde_sentrisk_m"] = {
            sn: {f"{c:.1f} m overdekning": width_needed(n_ed, t, s, c * 8.0, False) for c in covers} for sn, s in sets.items()}
        bd = width_needed(n_ed, t, sets[set_dim], cover_dim * 8.0, False)
        r["dimensjonerende"] = {"sett": set_dim, "overdekning_m": cover_dim, "bredde_m": bd,
                                "utvidelse_m": round(bd - b, 2)}
        # Alternative if the ground proves as good as RIB's set: widen on the column side until the
        # column stands in the middle (width 2 * (edge distance + widening)), or more if bearing needs it
        b_rib = width_needed(n_ed, t, sets["RIB"], cover_dim * 8.0, False)
        b_centre = round(2 * b - 2 * e_edge, 2)
        r["alternativ_rib_sett"] = {"bredde_for_baereevne_m": b_rib, "bredde_for_sentrert_soyle_m": b_centre,
                                    "utvidelse_m": round(max(b_rib, b_centre) - b, 2)}
        res["vanger"][name] = r

    # ---- pads in line B (square, centric)
    pb = d["punktfundament_B"]["v"]
    a_trib, side, h = pb["lastareal_m2"], pb["side_m"], pb["hoyde_m"]
    n_past = (g_before + q_use_before) * a_trib
    w_sub = (gc - gw) * side * side * h
    q_past = (n_past + w_sub) / side ** 2
    n_ed = uls(g_after * a_trib, q_dim * a_trib, snow * a_trib)
    gfac = max(f["G"] for f in lf.values())
    q_ed = (n_ed + gfac * gc * side * side * h) / side ** 2
    res["punktfundament_B"] = {
        "side_m": side,
        "for": {"last_fra_bygget_kN": round(n_past, 1), "grunntrykk_kPa": round(q_past, 1),
                "phi_minst_grader": round(phi_needed(q_past, gam, side, p_old), 1)},
        "etter_bruk": {"okning_faktisk_mot_for": round((g_after + q_actual) * a_trib / n_past, 2),
                       "okning_psi2_mot_for": round((g_after + q_psi2) * a_trib / n_past, 2)},
        "bruddgrense": {"last_fra_bygget_kN": round(n_ed, 1), "grunntrykk_uendret_kPa": round(q_ed, 1),
                        "utnyttelse_uendret": {sn: round(q_ed / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"],
                                                                         s["gamma_eff_kN_m3"], side, 0.0, gm), 2)
                                               for sn, s in sets.items()}},
        "nodvendig_side_m": {sn: {f"{c:.1f} m overdekning": width_needed(n_ed, h, s, c * 8.0, True) for c in covers}
                             for sn, s in sets.items()},
    }
    sd = width_needed(n_ed, h, sets[set_dim], cover_dim * 8.0, True)
    res["punktfundament_B"]["dimensjonerende"] = {"sett": set_dim, "overdekning_m": cover_dim, "side_m": sd,
                                                  "utvidelse_per_side_m": round((sd - side) / 2, 2)}

    # ---- plate in the landkar binding strips and pads together
    pl = d["plate_landkar"]["v"]
    t_pl, w_pl = pl["tykkelse_m"], pl["bredde_m"]
    v_wall = min(x["v"][0] for x in vi["vanger"])
    length = pl["v_kanalkant"] - v_wall
    strips_area = sum(x["bredde_snitt_m"] * (min(x["v"][1], pl["v_kanalkant"]) - x["v"][0]) for x in vi["vanger"])
    plate_area = length * w_pl - strips_area
    kb = pl["kantbjelke_mot_kanalen"]
    vol_plate = plate_area * t_pl
    vol_edge = w_pl * kb["bredde_m"] * kb["dybde_under_plata_m"]
    # edge zone: the last part towards the canal is thicker and has more reinforcement along v (yield hinge
    # that holds the canal edge, notat_fundamenter_kanal.md); the plate between the strips only
    kz = pl.get("kantsone")
    vol_zone = 0.0
    if kz:
        z0 = pl["v_kanalkant"] - kz["bredde_m"]
        strips_zone = sum(x["bredde_snitt_m"] * max(0.0, min(x["v"][1], pl["v_kanalkant"]) - max(x["v"][0], z0)) for x in vi["vanger"])
        zone_area = kz["bredde_m"] * w_pl - strips_zone
        vol_zone = zone_area * (kz["tykkelse_m"] - t_pl)
    vol_plate += vol_zone
    gfac = max(f["G"] for f in lf.values())
    # (a) whole plate: everything in the landkar on the plate, incl. laft walls and the existing strips
    g_walls = walls_t * G_ACC / area
    g_strips = own * G_ACC / area
    g_plate = gc * t_pl
    q_ed_whole = uls(g_after + g_walls + g_strips + g_plate, q_dim, snow)
    whole = {sn: round(q_ed_whole / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"], length, 0.0, gm), 2)
             for sn, s in sets.items()}
    # (b) one line locally (strip of the load width). Surcharge beside it: (1) only the plate around
    # (submerged), the strictest case; (2) the plate and the permanent load from the building on the
    # neighbouring strips (unfactored, favourable), which they always carry (nyttelast as pattern load).
    p_plate_only = (gc - gw) * t_pl
    p_with_g = p_plate_only + g_after
    bw_b = d["lastbredde_B_m"]["v"]
    lines = {"B": {"lastbredde_m": bw_b, "vange_kN_m": gc * pb["hoyde_m"] * side * side / (pb["lastareal_m2"] / bw_b)}}
    for name, v in d["vanger"]["v"].items():
        ifc = vi["vanger"][v["ifc_indeks"]]
        lines[name] = {"lastbredde_m": v["lastbredde_m"], "vange_kN_m": gc * ifc["bredde_snitt_m"] * ifc["tykkelse_m"]}
    local = {}
    for name, x in lines.items():
        bw = x["lastbredde_m"]
        n_line = uls(g_after * bw, q_dim * bw, snow * bw) + gfac * (x["vange_kN_m"] + g_plate * bw)
        q_line = n_line / bw
        local[name] = {"grunntrykk_kPa": round(q_line, 1)}
        for key, ps in (("utnyttelse_bare_plata_rundt", p_plate_only), ("utnyttelse_plata_og_egenvekt_rundt", p_with_g)):
            local[name][key] = {sn: round(q_line / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"],
                                                           bw, ps, gm), 2) for sn, s in sets.items()}
    # (c) bending of the plate between the strips (span = load width minus strip width, largest)
    spans = [d["vanger"]["v"][n]["lastbredde_m"] - vi["vanger"][d["vanger"]["v"][n]["ifc_indeks"]]["bredde_snitt_m"]
             for n in d["vanger"]["v"]]
    span = max(spans)
    q_net = max(lc["grunntrykk_kPa"] for lc in local.values()) - gfac * g_plate
    m_ed = pl["momentkoeffisient"] * q_net * span ** 2
    dd = t_pl - pl["armering_senter_fra_kant_m"]
    as_mm2 = m_ed * 1e6 / (0.9 * dd * 1e3 * pl["armering_fyd_MPa"])
    res["plate_landkar"] = {
        "lengde_m": round(length, 2), "areal_m2": round(plate_area, 1), "tykkelse_m": t_pl,
        "betong_plate_m3": round(vol_plate, 1), "betong_kantbjelke_m3": round(vol_edge, 1),
        "betong_i_alt_m3": round(vol_plate + vol_edge, 1),
        "vekt_kN": round((vol_plate + vol_edge) * gc),
        "hele_plata": {"grunntrykk_kPa": round(q_ed_whole, 1), "utnyttelse": whole},
        "lokalt_per_rekke": local,
        "boyning": {"spenn_m": round(span, 2), "netto_grunntrykk_kPa": round(q_net, 1), "M_Ed_kNm_per_m": round(m_ed, 1),
                    "armering_mm2_per_m": round(as_mm2)},
        "flyteledd_langs_v": {
            "plate_andel_av_bredden": round(plate_area / (length * w_pl), 3),
            "M_Rd_plate_kNm_per_m": round(pl["armering_langs_v_mm2_per_m"] * pl["armering_fyd_MPa"] * 0.9 * (t_pl - pl["armering_senter_fra_kant_m"]) / 1000, 1),
            **({"kantsone_areal_m2": round(zone_area, 1), "kantsone_ekstra_betong_m3": round(vol_zone, 1),
                "M_Rd_kantsone_kNm_per_m": round(kz["armering_langs_v_mm2_per_m"] * pl["armering_fyd_MPa"] * 0.9 * (kz["tykkelse_m"] - kz["armering_senter_fra_kant_m"]) / 1000, 1),
                "trykksone_x_over_d_kantsone": round(kz["armering_langs_v_mm2_per_m"] * pl["armering_fyd_MPa"] / (0.8 * 0.85 * 35 / 1.5 * 1000) / ((kz["tykkelse_m"] - kz["armering_senter_fra_kant_m"]) * 1000), 2),
                "flyteledd_inntil_m": kz["flyteledd_inntil_m"]} if kz else {})},
        "tverrsnitt_i_stabilitetsmodellen_m2": {
            "plata": round((vol_plate + vol_edge) / length, 1),
            "med_vangene_fra_ifc": round((vol_plate + vol_edge) / length
                                         + sum(x["bredde_snitt_m"] * x["tykkelse_m"] for x in vi["vanger"]), 1)},
    }
    # Concrete for widening each strip instead (design set and cover), for comparison
    res["utvidelse_av_vangene_betong_m3"] = round(sum(
        (r["dimensjonerende"]["bredde_m"] - r["bredde_m"]) * r["tykkelse_m"]
        * (min(vi["vanger"][d["vanger"]["v"][n]["ifc_indeks"]]["v"][1], pl["v_kanalkant"])
           - vi["vanger"][d["vanger"]["v"][n]["ifc_indeks"]]["v"][0])
        for n, r in res["vanger"].items()), 1)
    res["alternativ_rib_sett_betong_m3"] = round(sum(
        r["alternativ_rib_sett"]["utvidelse_m"] * r["tykkelse_m"]
        * (min(vi["vanger"][d["vanger"]["v"][n]["ifc_indeks"]]["v"][1], pl["v_kanalkant"])
           - vi["vanger"][d["vanger"]["v"][n]["ifc_indeks"]]["v"][0])
        for n, r in res["vanger"].items()), 1)

    # ---- print
    print("Laster i landkaret (kPa grunnflate, uten fundamentenes egen betong):")
    for k, v in loads.items():
        print(f"  {k}: {v}")
    print("\n1. Tilbakeregning (vangene har stått i ca. 40 år):")
    print("| Vange | B | last før kN/m | q sentrisk | B' | q eksentrisk | φ min sentrisk | φ min eksentrisk |")
    for n, r in res["vanger"].items():
        f = r["for"]
        print(f"| {n} | {r['bredde_m']} | {f['last_fra_bygget_kN_m']} | {f['grunntrykk_sentrisk_kPa']} | {f['effektiv_bredde_m']} | "
              f"{f['grunntrykk_eksentrisk_kPa']} | {f['phi_minst_sentrisk_grader']} | {f['phi_minst_eksentrisk_grader']} |")
    p = res["punktfundament_B"]
    print(f"| B (punkt) | {side} | {p['for']['last_fra_bygget_kN']} kN | {p['for']['grunntrykk_kPa']} | – | – | {p['for']['phi_minst_grader']} | – |")
    print("\n   Økning i last fra bygget, etter mot før (faktisk / ψ2):")
    for n, r in res["vanger"].items():
        print(f"   {n}: {r['etter_bruk']['okning_faktisk_mot_for']} / {r['etter_bruk']['okning_psi2_mot_for']}")
    print(f"   B: {p['etter_bruk']['okning_faktisk_mot_for']} / {p['etter_bruk']['okning_psi2_mot_for']}")
    print("\n2. Bruddgrense etter ombyggingen, utnyttelse (dimensjonerende bæreevne, γM 1,3, uten overdekning):")
    for n, r in res["vanger"].items():
        for lab, c in r["bruddgrense"]["kontroll"].items():
            print(f"   {n} {lab}: N_Ed {r['bruddgrense']['last_fra_bygget_kN_m']} kN/m, B {c['bredde_m']}, B' {c['effektiv_bredde_m']}, "
                  f"q {c['grunntrykk_kPa']} kPa, utnyttelse {c['utnyttelse']}")
    print(f"   B uendret: N_Ed {p['bruddgrense']['last_fra_bygget_kN']} kN, q {p['bruddgrense']['grunntrykk_uendret_kPa']} kPa, "
          f"utnyttelse {p['bruddgrense']['utnyttelse_uendret']}")
    print("\n3. Nødvendig sentrisk bredde (m) per sett og overdekning:")
    for n, r in res["vanger"].items():
        print(f"   {n}: {r['nodvendig_bredde_sentrisk_m']}")
        print(f"      dimensjonerende: {r['dimensjonerende']}")
    print(f"   B (side): {p['nodvendig_side_m']}")
    print(f"      dimensjonerende: {p['dimensjonerende']}")
    print(f"   Betong for å utvide vangene C–F (dimensjonerende sett): {res['utvidelse_av_vangene_betong_m3']} m³")
    print(f"   Alternativ med RIBs sett, søylen sentrert ({res['alternativ_rib_sett_betong_m3']} m³):")
    for n, r in res["vanger"].items():
        print(f"   {n}: {r['alternativ_rib_sett']}")
    print("\n4. Plate i landkaret:")
    for k, v in res["plate_landkar"].items():
        print(f"   {k}: {v}")

    out = DATA.with_name("fundamenter_kanal_resultat.json")
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\nwrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
