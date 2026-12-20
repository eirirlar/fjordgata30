# /// script
# requires-python = ">=3.10"
# ///
"""
Underpinning of the south wall (dry-stone slate wall towards Fjordgata) and the long walls towards the
neighbours in Fjordgata 30 (T197.23): width, height, section length, sequence, and whether the underpinning
needs a berm, the plate or sheet piling to stand while the pit is dug to its bottom.

Model (per metre of wall, design values, Eurocode 7 approach 3: factor 1.25 on tan(phi), 1.3 on variable
loads, 1.0 on self weight and earth pressure):
- Lateral load on the back of the wall: earth pressure at rest (K0 = 1 - sin phi_d) where the south wall is held at
  the top (today, open pit with the floor holding it, berm and plate states), Rankine active pressure where the wall
  stands free (free-standing checks and the long walls), from the terrain outside (street fill or
  the neighbour's ground) down to the base of the underpinning, with a surcharge (traffic or neighbour) and
  an optional difference in groundwater level behind the wall. Integrated in thin slices.
- The underpinning is flush with the inner face of the wall and extends outwards under it (K-305), so it
  does not clash with the plate and V-01. Width B >= wall thickness.
- States checked:
  S0 today: the wall stands on its foot with the ground inside at today's level.
  S1 bays: one bay in n is dug under the wall at a time; the rest of the foot carries n/(n-1) times today's load.
  S2 open pit, no berm: (a) free-standing gravity block (required width), (b) the south wall propped at the
     top by the floor structure: base reaction against base friction, and bearing at the base without any
     overburden in front.
  S3 berm left in front until the plate is cast: required berm height and crest width (Rankine passive
     resistance), bearing at the base with the berm as overburden.
  S4 plate cast against the underpinning, V-01 not yet cast: the plate holds the base; top-prop force or
     overturning about the plate edge.
- Bearing capacity: same formula and material factor as scripts/kjeller_baereevne.py (Janbu, effective stress).

Teeth meeting the walls (T197.65): where the shear keys meet the long walls, the wall is underpinned locally
down to the bottom of the key; at the cross wall, the trench of the last key must stay outside a 1:1.5 line from
the edge of the foot, and the passive wedge in front of the last key must fit inside the wall.

Inputs: prosjektering/kjeller/beregninger/understoping.json, murfot.json, murfot_resultat.json,
baereevne.json, egenvekt_for_resultat.json, prosjektering/kjeller/tegninger/graveplan_grunnlag.json and
tegninger_grunnlag.json (tenner).
Output: prosjektering/kjeller/beregninger/understoping_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_understoping.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

DIR = Path("prosjektering/kjeller/beregninger")
DATA = DIR / "understoping.json"
MURFOT = DIR / "murfot.json"
MURFOT_RES = DIR / "murfot_resultat.json"
BEARING = DIR / "baereevne.json"
SELFWEIGHT = DIR / "egenvekt_for_resultat.json"
PLAN = Path("prosjektering/kjeller/tegninger/graveplan_grunnlag.json")
DRAW = Path("prosjektering/kjeller/tegninger/tegninger_grunnlag.json")
OUT = DIR / "understoping_resultat.json"
G = 9.81
N_SLICES = 400


def load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def val(x):
    return x["v"] if isinstance(x, dict) and "v" in x else x


def phi_design(phi: float, gm: float) -> float:
    return math.degrees(math.atan(math.tan(math.radians(phi)) / gm))


def k_active(phi: float) -> float:
    return math.tan(math.radians(45 - phi / 2)) ** 2


def k_passive(phi: float) -> float:
    return math.tan(math.radians(45 + phi / 2)) ** 2


def bearing(phi, a, gam, B, p, gm):
    """Same as scripts/kjeller_baereevne.py (attraction not divided by the material factor)."""
    rho = math.atan(math.tan(math.radians(phi)) / gm)
    nq = (1 + math.sin(rho)) / (1 - math.sin(rho)) * math.exp(math.pi * math.tan(rho))
    ng = 1.5 * (nq - 1) * math.tan(rho)
    return nq * (p + a) + 0.5 * ng * gam * B - a


def terrain(points, v):
    for (v0, z0), (v1, z1) in zip(points, points[1:]):
        if v0 <= v <= v1:
            return z0 + (z1 - z0) * (v - v0) / (v1 - v0)
    return points[0][1] if v < points[0][0] else points[-1][1]


def active_slices(z_top, z_bot, q, ka, soil, z_w, z_pit):
    """Active earth pressure plus net water pressure on the back of the wall, as (z, force) slices."""
    out = []
    dz = (z_top - z_bot) / N_SLICES
    for i in range(N_SLICES):
        z = z_top - (i + 0.5) * dz
        if z >= z_w:
            sv, u = q + soil["gamma"] * (z_top - z), 0.0
        else:
            sv = q + soil["gamma"] * (z_top - z_w) + soil["gamma_eff"] * (z_w - z)
            u = soil["gamma_w"] * (z_w - max(z, z_pit))
        out.append((z, (ka * sv + u) * dz))
    return out


def passive(z_top, z_bot, kp, soil, z_water):
    """Rankine passive resistance in front of the wall from z_top down to z_bot: force and height of its
    resultant above z_bot. Soil above z_water has full weight, below it the submerged weight."""
    if z_top <= z_bot:
        return 0.0, 0.0
    dz = (z_top - z_bot) / N_SLICES
    f = m = 0.0
    for i in range(N_SLICES):
        z = z_top - (i + 0.5) * dz
        if z >= z_water:
            sv = soil["gamma"] * (z_top - z)
        else:
            sv = soil["gamma"] * max(z_top - z_water, 0) + soil["gamma_eff"] * (min(z_water, z_top) - z)
        df = kp * sv * dz
        f += df
        m += df * (z - z_bot)
    return f, (m / f if f else 0.0)


def open_bay_face(h, L, H_over, q, phi_d, gam, k):
    """Soil face behind an open bay (1.0 m wide slot dug under the wall), cohesionless soil.
    3D wedge (as for trench stability, Walz-Prager / Piaskowski-Kowalewski): a wedge of height h and width L slides
    on a plane at angle theta; the soil column above it (height H_over, surcharge q) loads it with a silo pressure
    (Janssen) reduced by arching, and the two triangular sides carry friction K * sigma * tan(phi). Returns the support
    force needed (kN per bay, max over theta). Positive: the face does not stand by itself."""
    t = math.tan(math.radians(phi_d))
    best = (0.0, None)
    for i in range(5, 86):
        th = math.radians(i)
        b = h / math.tan(th)
        r = b * L / (2 * (b + L))
        sv = gam * r / (k * t) * (1 - math.exp(-k * t * H_over / r)) + q * math.exp(-k * t * H_over / r)
        G = 0.5 * h * b * L * gam
        P = sv * b * L
        T = 2 * k * t * (sv * 0.5 * h * b + gam * h * h * b / 6)
        S = ((G + P) * (math.sin(th) - math.cos(th) * t) - T) / (math.cos(th) + math.sin(th) * t)
        if S > best[0]:
            best = (S, i)
    return best


def two_supports(sl, z_t, z_s):
    """Reactions of a wall spanning between a top prop at z_t and a bottom support at z_s."""
    rt = sum(f * (z - z_s) for z, f in sl if z > z_s) / (z_t - z_s)
    tot = sum(f for _, f in sl)
    return rt, tot - rt, tot


def r2(x):
    return round(x, 2)


def weights(wall, B, foot, base, z_terrain, top_wall, nb, mats, soil):
    """Vertical loads and their lever arm from the toe (inner face, x = 0) for wall + underpinning."""
    t = wall
    w = [
        (t * (top_wall - foot) * mats["stone"], t / 2),           # dry-stone wall
        (nb, t / 2),                                               # load from the building
        (B * (foot - base) * mats["concrete"], B / 2),             # underpinning
    ]
    if B > t:
        w.append(((B - t) * (z_terrain - foot) * soil["gamma"], t + (B - t) / 2))  # soil on the heel
    return w


def free_standing(sl, w, base, phi_d, pp, pp_arm):
    """Design factors against sliding and overturning about the toe for a free-standing gravity block."""
    hor = sum(f for _, f in sl)
    m_drive = sum(f * (z - base) for z, f in sl)
    v = sum(x for x, _ in w)
    m_res = sum(x * a for x, a in w) + pp * pp_arm
    return (v * math.tan(math.radians(phi_d)) + pp) / hor, m_res / m_drive


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = load(DATA)
    mf = load(MURFOT)
    mfr = load(MURFOT_RES)
    br = load(BEARING)
    sw_res = load(SELFWEIGHT)
    pts = load(PLAN)["terreng_e23"]["punkter"]

    soil = {k: d["jord"][k] for k in ("gamma", "gamma_eff", "gamma_w")}
    gm = val(d["gamma_M_tanphi"])
    gq = val(d["gamma_Q"])
    mats = {"stone": val(d["tyngde_torrmur"]), "concrete": val(d["tyngde_betong"])}
    pit, teeth = mf["bunn_grop"], mf["bunn_tenner"]
    bases = [pit, teeth]
    gm_b = val(br["materialkoeffisient"])
    sets = val(br["sett"])
    widths = val(d["bredde_understoping_m"])
    dhs = val(d["vann_bak_over_bunn_m"])
    mu_d = val(d["friksjon_torrpakning"]) / gm
    patterns = d["seksjon"]["monster_n"]
    bay = d["seksjon"]["lengde_m"]
    slope = d["berm"]["skraaning"]
    crest_min = d["berm"]["toppbredde_min_m"]
    plate_p = d["plate"]["overlast_kPa"]
    plate_z = d["plate"]["stotte_z"]
    b_max = val(d["fritt_staende_B_maks_m"])

    # Load from the building per metre of wall.
    bl = d["byggelast"]
    tonnes = sum(sw_res["tonn_per_etasje_del_sone"][e]["vegger (laft og svill)"]["kjeller"] for e in bl["etasjer"])
    nb_mid = tonnes * G / bl["omkrets_m"]
    nb_low, nb_high = nb_mid * bl["faktor"][0], nb_mid * bl["faktor"][1]

    res: dict = {"_metode": "Se scripts/kjeller_understoping.py. Koter i NN2000. Krefter i kN per meter vegg, dimensjonerende verdier (faktor 1,25 på tan φ, 1,3 på trafikk og naboens last)."}
    res["byggelast_kN_per_m"] = {"vegger_tonn": r2(tonnes), "middel": r2(nb_mid), "lav": r2(nb_low), "hoy": r2(nb_high)}
    res["monster"] = {f"1 av {n}": {"last_paa_resten_av_foten_faktor": r2(n / (n - 1)), "andel_undergravd": r2(1 / n)} for n in patterns}

    def bearing_utils(v_high, B, p_front):
        return {name: r2((v_high / B) / bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], s["gamma_eff_kN_m3"], B, p_front, gm_b))
                for name, s in sets.items()}

    def foot_today_utils(v_high, B, p_front):
        # Foot above water today: full unit weight under the foot.
        out = {}
        for name, s in sets.items():
            cap = bearing(s["friksjonsvinkel"], s["attraksjon_kPa"], soil["gamma"], B, p_front, gm_b)
            out[name] = {"i_dag": r2((v_high / B) / cap), **{f"1 av {n}": r2(n / (n - 1) * (v_high / B) / cap) for n in patterns}}
        return out

    # ---------------- South wall ----------------
    s = d["sydvegg"]
    z_ter, z_t, ground_in = s["terreng_ute"], s["topp_stotte_z"], s["terreng_inne_i_dag"]
    feet = mf["sydvegg"]["fot"]
    foot = feet[1]
    length = mf["sydvegg"]["lengde"]
    south: dict = {"lengde_m": length, "fot": feet}
    south["hoyde_m"] = {f"til {b:+.2f}": [r2(f - b) for f in feet] for b in bases}
    south["volum_m3"] = {f"B {B} m": {f"til {b:+.2f}": [round(length * B * (f - b), 1) for f in feet] for b in bases} for B in sorted(set(widths + [1.2]))}
    n_bays = round(length / bay)
    south["seksjoner"] = {"antall": n_bays, "lengde_m": r2(length / n_bays), **{f"runder 1 av {n}": n for n in patterns}}

    cases = []
    for phi in d["jord"]["phi"]:
        phd = phi_design(phi, gm)
        ka, kp = k_active(phd), k_passive(phd)
        k0 = 1 - math.sin(math.radians(phd))     # at rest, design value: the wall is held at the top
        for qk in s["trafikk_kPa"]:
            for dh in dhs:
                for tw in s["tykkelse_m"] + [1.2]:
                    case = {"phi": phi, "trafikk_kPa": qk, "vann_bak_m": dh, "veggtykkelse_m": tw}
                    # S0 today: the stone wall on its foot, ground inside above the foot (passive), friction under the foot.
                    sl0 = active_slices(z_ter, foot, gq * qk, k0, soil, pit + dh, pit)
                    sl0a = active_slices(z_ter, foot, gq * qk, ka, soil, pit + dh, pit)
                    pp0, arm0 = passive(ground_in, foot, kp, soil, pit)
                    rt0, rb0, _ = two_supports(sl0, z_t, foot + arm0)
                    w_stone = [(tw * (z_t - foot) * mats["stone"], tw / 2), (nb_low, tw / 2)]
                    fr0 = sum(x for x, _ in w_stone) * math.tan(math.radians(phd))
                    fs0 = free_standing(sl0a, w_stone, foot, phd, pp0, arm0)
                    case["S0_i_dag"] = {"toppstotte_kN": r2(rt0), "reaksjon_ved_foten_kN": r2(rb0),
                                        "passivt_og_friksjon_kN": r2(pp0 + fr0), "utnyttelse_ved_foten": r2(rb0 / (pp0 + fr0)),
                                        "uten_toppstotte_FS_glidning": r2(fs0[0]), "uten_toppstotte_FS_velting": r2(fs0[1])}
                    if dh == 0 and qk == s["trafikk_kPa"][0] and phi == d["jord"]["phi"][0]:
                        vh = tw * (z_t - foot) * mats["stone"] + nb_high
                        case["S1_fot_i_dag_utnyttelse"] = foot_today_utils(vh, tw, soil["gamma"] * (ground_in - foot))
                    for base in bases:
                        key = f"bunn {base:+.2f}"
                        emb = pit - base
                        sl = active_slices(z_ter, base, gq * qk, k0, soil, pit + dh, pit)    # held at the top
                        sla = active_slices(z_ter, base, gq * qk, ka, soil, pit + dh, pit)   # free-standing
                        pp_e, arm_e = passive(pit, base, kp, soil, pit)
                        B0 = max(widths[0], tw)
                        # S2a free-standing: required width
                        b_req = None
                        B = B0
                        while B <= b_max + 1e-9:
                            fs_s, fs_o = free_standing(sla, weights(tw, B, foot, base, z_ter, z_t, nb_low, mats, soil), base, phd, pp_e, arm_e)
                            if fs_s >= 1 and fs_o >= 1:
                                b_req = r2(B)
                                break
                            B += 0.05
                        w0 = weights(tw, B0, foot, base, z_ter, z_t, nb_low, mats, soil)
                        fs_s0, fs_o0 = free_standing(sla, w0, base, phd, pp_e, arm_e)
                        # S2b propped at the top, open pit
                        rt, rb, tot = two_supports(sl, z_t, base)
                        v_low = sum(x for x, _ in w0)
                        fric = v_low * math.tan(math.radians(phd)) + pp_e
                        v_high = sum(x for x, _ in weights(tw, B0, foot, base, z_ter, z_t, nb_high, mats, soil))
                        # S3 berm, propped at the top: passive resistance of the berm plus base friction
                        # must take the bottom reaction, and the berm must give enough overburden for bearing.
                        berm = None
                        hb = 0.0
                        fric_b = v_low * math.tan(math.radians(phd))
                        while hb <= foot - pit + 1e-9:
                            pp_b, arm_b = passive(pit + hb, base, kp, soil, pit)
                            rt_b, rb_b, _ = two_supports(sl, z_t, base + arm_b if pp_b else base)
                            ok_bear = max(bearing_utils(v_high, B0, soil["gamma"] * hb + soil["gamma_eff"] * emb).values()) <= 1
                            if pp_b + fric_b >= rb_b and ok_bear:
                                crest = max(crest_min, (hb + emb) * math.tan(math.radians(45 + phd / 2)))
                                area = hb * crest + 0.5 * slope * hb * hb
                                berm = {"hoyde_over_bunn_m": r2(hb), "topp_z": r2(pit + hb), "toppbredde_m": r2(crest),
                                        "bunnbredde_m": r2(crest + slope * hb), "areal_m2_per_m": r2(area),
                                        "volum_m3": round(area * length, 0), "toppstotte_kN": r2(rt_b),
                                        "toppstotte_mot_i_dag": r2(rt_b / rt0),
                                        "glidning_utnyttelse": r2(rb_b / (pp_b + fric_b)),
                                        "baereevne_utnyttelse_bunn": bearing_utils(v_high, B0, soil["gamma"] * hb + soil["gamma_eff"] * emb),
                                        "skjaer_i_fuga_mot_foten_utnyttelse": r2(abs(sum(f for z, f in sl if z > foot) - rt_b) / (mu_d * (tw * (z_t - foot) * mats["stone"] + nb_low)))}
                                break
                            hb += 0.05
                        # S3' berm, no top prop (free-standing with the berm in front)
                        berm_free = None
                        hb = 0.0
                        while hb <= z_ter - pit:
                            pp_b, arm_b = passive(pit + hb, base, kp, soil, pit)
                            fs_s, fs_o = free_standing(sla, w0, base, phd, pp_b, arm_b)
                            if fs_s >= 1 and fs_o >= 1:
                                berm_free = r2(hb)
                                break
                            hb += 0.05
                        # S4 plate cast, V-01 not cast
                        rt4, rb4, _ = two_supports(sl, z_t, plate_z)
                        m_drive4 = sum(f * (z - 1.70) for z, f in sla if z > 1.70)
                        m_res4 = sum(x * a for x, a in w0)
                        case[key] = {
                            "underst_bredde_m": B0,
                            "S2_fritt_staende_FS_glidning": r2(fs_s0), "S2_fritt_staende_FS_velting": r2(fs_o0),
                            "S2_fritt_staende_bredde_som_trengs_m": b_req if b_req is not None else f"> {b_max}",
                            "S2_avstivet_toppstotte_kN": r2(rt), "S2_avstivet_reaksjon_bunn_kN": r2(rb),
                            "S2_avstivet_friksjon_bunn_kN": r2(fric), "S2_avstivet_glidning_utnyttelse": r2(rb / fric),
                            "S2_baereevne_utnyttelse_uten_overlast": bearing_utils(v_high, B0, soil["gamma_eff"] * emb),
                            "S3_berm_avstivet_topp": berm,
                            "S3_berm_uten_toppstotte_hoyde_m": berm_free if berm_free is not None else "ikke mulig",
                            "S2_avstivet_toppstotte_mot_i_dag": r2(rt / rt0),
                            "S4_plate_toppstotte_kN": r2(rt4),
                            "S4_plate_toppstotte_mot_i_dag": r2(rt4 / rt0),
                            "S4_plate_uten_toppstotte_FS_velting_om_platekanten": r2(m_res4 / m_drive4),
                            "S4_baereevne_utnyttelse_med_plata": bearing_utils(v_high, B0, plate_p + soil["gamma_eff"] * emb),
                            "horisontal_last_kN": r2(tot),
                        }
                    cases.append(case)
    south["tilfeller"] = cases

    # Arching over an open bay: a dry-stone wall can only bridge the bay with a corbelled zone of height
    # L/2 * tan(60 deg) above the opening. It must stay well inside the wall height below the floor beams.
    h_wall = z_t - foot
    south["bue_over_aapen_seksjon"] = {"vegghoyde_over_foten_m": r2(h_wall),
                                      **{f"L {L} m": {"buehoyde_m": r2(L / 2 * math.tan(math.radians(60))),
                                                      "andel_av_vegghoyden": r2(L / 2 * math.tan(math.radians(60)) / h_wall)}
                                         for L in (1.0, 1.2, 1.5, 2.0)}}

    # Envelope of the basis variants (phi 30, traffic 10-20, water 0-0.5, wall 0.34-0.6): the berm to describe.
    env = {}
    for base in bases:
        key = f"bunn {base:+.2f}"
        sel = [c[key]["S3_berm_avstivet_topp"] for c in cases
               if c["phi"] == 30 and c["veggtykkelse_m"] in s["tykkelse_m"] and c[key]["S3_berm_avstivet_topp"]]
        hb = max(x["hoyde_over_bunn_m"] for x in sel)
        crest = max(x["toppbredde_m"] for x in sel)
        area = hb * crest + 0.5 * slope * hb * hb
        env[key] = {"hoyde_over_bunn_m": r2(hb), "topp_z": r2(pit + hb), "toppbredde_m": r2(crest),
                    "bunnbredde_m": r2(crest + slope * hb), "volum_m3": round(area * length, 0),
                    "toppstotte_kN_maks": r2(max(x["toppstotte_kN"] for x in sel)),
                    "toppstotte_mot_i_dag": [min(x["toppstotte_mot_i_dag"] for x in sel), max(x["toppstotte_mot_i_dag"] for x in sel)]}
    south["berm_anbefalt"] = env

    # ---------------- Long walls ----------------
    lw = d["langvegger"]
    lwd = mf["langvegger"]
    cap = lwd["terreng_maks"]
    long_res: dict = {"understoping_fra_murfot": mfr["langvegger"]}
    lcases = []
    phi = d["jord"]["phi"][0]
    phd = phi_design(phi, gm)
    ka, kp = k_active(phd), k_passive(phd)
    for depth in lwd["fot_under_terreng_m"]:
        for qn in lw["last_nabo_kPa"]:
            for tw in lw["tykkelse_m"]:
                B0 = max(widths[0], tw)
                case = {"phi": phi, "fot_under_terreng_m": depth, "last_nabo_kPa": qn, "veggtykkelse_m": tw, "underst_bredde_m": B0}
                # Profile along the wall: berm height needed without a top prop (base at the pit bottom).
                prof = []
                v = lwd["v"][0] + 0.5
                while v < lwd["v"][1]:
                    zt = min(terrain(pts, v), cap)
                    ft = zt - depth
                    if zt - pit > 0.05:
                        sl = active_slices(zt, pit, gq * qn, ka, soil, pit, pit)
                        fb = max(ft, pit)
                        w = weights(tw, B0, fb, pit, zt, max(lw["murtopp"], fb), nb_low, mats, soil)
                        fs_s, fs_o = free_standing(sl, w, pit, phd, 0.0, 0.0)
                        vh = sum(x for x, _ in weights(tw, B0, fb, pit, zt, max(lw["murtopp"], fb), nb_high, mats, soil))
                        hb = 0.0
                        hb_stab = None
                        while True:
                            pp_b, arm_b = passive(pit + hb, pit, kp, soil, pit)
                            a, b = free_standing(sl, w, pit, phd, pp_b, arm_b)
                            if hb_stab is None and a >= 1 and b >= 1:
                                hb_stab = hb
                            ok_bear = ft <= pit or max(bearing_utils(vh, B0, soil["gamma"] * hb).values()) <= 1
                            if (hb_stab is not None and ok_bear) or hb > zt - pit:
                                break
                            hb += 0.05
                        crest = max(crest_min, hb * math.tan(math.radians(45 + phd / 2))) if hb > 0 else 0.0
                        prof.append({"v": r2(v), "terreng": r2(zt), "fot": r2(ft), "underst_hoyde_m": r2(max(ft - pit, 0)),
                                     "berm_toppbredde_m": r2(crest), "berm_areal_m2_per_m": r2(hb * crest + 0.5 * slope * hb * hb),
                                     "FS_glidning": r2(fs_s), "FS_velting": r2(fs_o),
                                     "berm_hoyde_stabilitet_m": r2(hb_stab if hb_stab is not None else hb), "berm_hoyde_m": r2(hb)})
                    v += 1.0
                case["profil"] = prof
                need = [p for p in prof if p["berm_hoyde_m"] > 0]
                case["berm_trengs_fra_v_til_v"] = [need[0]["v"], need[-1]["v"]] if need else None
                case["berm_maks_hoyde_m"] = max((p["berm_hoyde_m"] for p in prof), default=0)
                case["berm_volum_per_vegg_m3"] = round(sum(p["berm_areal_m2_per_m"] for p in prof) * 1.0, 1)
                # Critical section: bearing and plate state.
                vc = lw["kritisk_v"]
                zt = min(terrain(pts, vc), cap)
                ft = zt - depth
                sl = active_slices(zt, pit, gq * qn, ka, soil, pit, pit)
                w_low = weights(tw, B0, ft, pit, zt, lw["murtopp"], nb_low, mats, soil)
                v_high = sum(x for x, _ in weights(tw, B0, ft, pit, zt, lw["murtopp"], nb_high, mats, soil))
                hbc = next((p["berm_hoyde_m"] for p in prof if abs(p["v"] - vc) < 0.6), 0.0)
                m_drive4 = sum(f * (z - 1.70) for z, f in sl if z > 1.70)
                case["kritisk_snitt"] = {
                    "v": vc, "terreng": r2(zt), "fot": r2(ft), "underst_hoyde_m": r2(ft - pit),
                    "S1_fot_i_dag_utnyttelse": foot_today_utils(tw * (lw["murtopp"] - ft) * mats["stone"] + nb_high, tw, soil["gamma"] * depth),
                    "S2_baereevne_utnyttelse_uten_overlast": bearing_utils(v_high, B0, 0.0),
                    "S3_baereevne_utnyttelse_med_berm": bearing_utils(v_high, B0, soil["gamma"] * hbc),
                    "S4_plate_uten_toppstotte_FS_velting_om_platekanten": r2(sum(x * a for x, a in w_low) / m_drive4) if m_drive4 > 0 else None,
                    "S4_baereevne_utnyttelse_med_plata": bearing_utils(v_high, B0, plate_p),
                }
                lcases.append(case)
    long_res["tilfeller"] = lcases
    # Envelope for the berm along the long walls (wall 0.6 m, the narrower and less favourable assumption).
    sel = [c for c in lcases if c["veggtykkelse_m"] == min(lw["tykkelse_m"])]
    long_res["berm_anbefalt"] = {
        "hoyde_maks_m": max(c["berm_maks_hoyde_m"] for c in sel),
        "fra_v_til_v": [min(c["berm_trengs_fra_v_til_v"][0] for c in sel), max(c["berm_trengs_fra_v_til_v"][1] for c in sel)],
        "volum_per_vegg_m3": [min(c["berm_volum_per_vegg_m3"] for c in sel), max(c["berm_volum_per_vegg_m3"] for c in sel)],
        "volum_basis_per_vegg_m3": next(c["berm_volum_per_vegg_m3"] for c in sel if c["fot_under_terreng_m"] == 0.6 and c["last_nabo_kPa"] == min(lw["last_nabo_kPa"])),
    }
    n_long = round(mfr["langvegger"]["0.6"]["understoping_lengde_per_vegg_m"] / bay)
    long_res["seksjoner_per_vegg"] = {"antall": n_long, **{f"runder 1 av {n}": n for n in patterns}}
    res["sydvegg"] = south
    res["langvegger"] = long_res

    # ---------------- Phase where the berm is taken away (T197.80) ----------------
    # The berm is dug away in lengths while the plate strip and the first teeth are cast. In an open length the
    # foot of the underpinning has neither berm nor plate in front of it. Checked per measure:
    #  - horizontal: base reaction (wall held at the top, at rest) against base friction and the 0.5 m embedment,
    #    or taken by struts at plate level from the plate already cast;
    #  - vertical: bearing under the base with only the embedment as overburden, or, for short lengths, the load
    #    arching in the underpinning to the neighbours (which then carry n/(n-1) times their load, AN89);
    #  - the arch must fit inside the concrete of the underpinning: L <= 2 h / tan(60 deg).
    bf = d["bermfase"]
    st_ = bf["stiver"]
    phd30 = phi_design(d["jord"]["phi"][0], gm)
    k0d = 1 - math.sin(math.radians(phd30))
    lam1 = 93.9 * math.sqrt(235 / st_["fy_MPa"])
    lam = st_["lengde_m"] * 1000 / st_["i_mm"] / lam1
    Phi = 0.5 * (1 + st_["alfa"] * (lam - 0.2) + lam ** 2)
    chi = min(1.0, 1 / (Phi + math.sqrt(Phi ** 2 - lam ** 2)))
    Nb = chi * st_["A_mm2"] * st_["fy_MPa"] / st_["gamma_M1"] / 1000
    tan60 = math.tan(math.radians(bf["bue_vinkel_grader"]))
    h_south = foot - teeth
    sel_s = [c for c in cases if c["phi"] == d["jord"]["phi"][0] and c["veggtykkelse_m"] in s["tykkelse_m"]]
    key = f"bunn {teeth:+.2f}"
    phase_cases = []
    for c in sel_s:
        x = c[key]
        qk = c["trafikk_kPa"]
        sl = active_slices(z_ter, teeth, gq * qk, k0d, soil, pit + c["vann_bak_m"], pit)
        rt_s, rs, tot = two_supports(sl, z_t, bf["stotte_z"])
        berm_b = x["S3_berm_avstivet_topp"]["baereevne_utnyttelse_bunn"] if x["S3_berm_avstivet_topp"] else None
        nb_ = {f"1 av {n}": {"naboer_med_berm": r2(max(berm_b.values()) * n / (n - 1)) if berm_b else None,
                             "naboer_med_plate": r2(max(x["S4_baereevne_utnyttelse_med_plata"].values()) * n / (n - 1))}
               for n in bf["monster_n"]}
        phase_cases.append({
            "trafikk_kPa": qk, "vann_bak_m": c["vann_bak_m"], "veggtykkelse_m": c["veggtykkelse_m"],
            "aapen_uten_tiltak_glidning_utnyttelse": x["S2_avstivet_glidning_utnyttelse"],
            "aapen_uten_tiltak_baereevne_utnyttelse": max(x["S2_baereevne_utnyttelse_uten_overlast"].values()),
            "aapen_horisontalt_underskudd_kN_per_m": r2(x["S2_avstivet_reaksjon_bunn_kN"] - x["S2_avstivet_friksjon_bunn_kN"]),
            "stiver_kraft_kN_per_m": r2(rs), "stiver_kraft_kN": r2(rs * st_["senteravstand_m"]),
            "stiver_utnyttelse": r2(rs * st_["senteravstand_m"] / Nb), "toppstotte_kN": r2(rt_s),
            "naboer_baereevne_utnyttelse": nb_,
        })
    res["bermfase_sydvegg"] = {
        "_metode": "Fasen der bermen foran sydveggen graves bort i lengder. Bunn understøping " + f"{teeth:+.2f}".replace(".", ",") + ", jordtrykk i hvile, toppen holdt av etasjeskillet. Stiverne står i platas nivå og tar hele reaksjonen ved foten (friksjonen under foten er ikke regnet med). Bæreevnen i en åpen lengde: lasten hvelver seg i understøpingen til nabolengdene, som bærer n/(n−1) ganger lasten.",
        "stiver": {"profil": st_["profil"], "lengde_m": st_["lengde_m"], "slankhet": r2(lam), "chi": r2(chi), "Nb_Rd_kN": r2(Nb),
                   "senteravstand_m": st_["senteravstand_m"]},
        "bue": {"understoping_hoyde_m": r2(h_south), "lengde_maks_m": r2(2 * h_south / tan60),
                **{f"L {L} m": r2(L / 2 * tan60) for L in (1.0, 1.5, 2.1, 3.0)}},
        "lengde_valgt_m": bf["lengde_sydvegg_m"],
        "antall_lengder": round(length / bf["lengde_sydvegg_m"]),
        "tilfeller": phase_cases,
        "maks": {
            "stiver_kraft_kN": max(p["stiver_kraft_kN"] for p in phase_cases),
            "stiver_utnyttelse": max(p["stiver_utnyttelse"] for p in phase_cases),
            "toppstotte_kN": max(p["toppstotte_kN"] for p in phase_cases),
            **{f"naboer 1 av {n}": max(max(v for v in (p["naboer_baereevne_utnyttelse"][f"1 av {n}"]["naboer_med_berm"],
                                                         p["naboer_baereevne_utnyttelse"][f"1 av {n}"]["naboer_med_plate"]) if v is not None)
                                       for p in phase_cases) for n in bf["monster_n"]},
        },
    }

    # The central plate in the phase (review 2026-12-20): it takes the struts of the open lengths and, if they are used,
    # the raking shores to the top of the south wall. It must not slide on the XPS, with only its own weight (no
    # building load), the teeth cast with it, and water under it at the highest astronomical tide.
    mp = bf["midterste_plate"]
    tk_ = load(DRAW)["tenner"]
    kv_ = [tk_["v_forste"] + i * (tk_["v_siste"] - tk_["v_forste"]) / (tk_["antall"] - 1) for i in range(tk_["antall"])]
    inside = [x for x in kv_ if mp["v"][0] + tk_["bredde_m"] / 2 <= x <= mp["v"][1]]
    H_struts = bf["aapne_lengder_samtidig"] * bf["lengde_sydvegg_m"] * res["bermfase_sydvegg"]["maks"]["stiver_kraft_kN"]
    H_shores = res["bermfase_sydvegg"]["maks"]["toppstotte_kN"] * length
    phid_ = math.radians(phd30)
    t_h = mp["uk_plate"] - teeth
    variants = {}
    for vname, width in mp["bredder_m"].items():
        A_p = (mp["v"][1] - mp["v"][0]) * width
        A_blk = ((max(inside) + tk_["bredde_m"] / 2) - (min(inside) - tk_["bredde_m"] / 2)) * width
        V_teeth = len(inside) * width * tk_["bredde_m"] * t_h
        W_p = A_p * mp["tykkelse_m"] * mp["tyngde"] + V_teeth * mp["tyngde"]
        cp = {}
        for zw in mp["vannstand_under_plata"]:
            U = soil["gamma_w"] * (max(0.0, zw - mp["uk_plate"]) * A_p + (V_teeth if zw >= mp["uk_plate"] else 0.0))
            for f_w, tag in ((1.0, "karakteristisk"), (bf["faktor_stabiliserende"], "dimensjonerende")):
                N = max(0.0, f_w * W_p - U)
                share = A_blk / A_p
                t_ = math.tan(math.radians(d["jord"]["phi"][0])) if tag == "karakteristisk" else math.tan(phid_)
                mu_ = mp["friksjon_xps"] / (1.0 if tag == "karakteristisk" else gm)
                R = t_ * (share * N + soil["gamma_eff"] * A_blk * tk_["under_bunn_grop_m"]) + mu_ * (1 - share) * N
                cp[f"vann +{zw:.2f}, {tag}"] = {"N_kN": r2(N), "R_kN": r2(R),
                                                "utnyttelse_stivere": r2(H_struts / R),
                                                "utnyttelse_stivere_og_skraastivere": r2((H_struts + H_shores) / R)}
        variants[vname] = {"bredde_m": width, "areal_m2": r2(A_p), "blokk_areal_m2": r2(A_blk), "vekt_kN": r2(W_p), "glidning": cp}
    F1 = res["bermfase_sydvegg"]["maks"]["stiver_kraft_kN"] * st_["senteravstand_m"]
    b_ep = mp["endeplate_mm"] / 1000
    fcd = 0.85 * mp["fck_MPa"] / 1.5
    res["bermfase_sydvegg"]["midterste_plate"] = {
        "tenner": len(inside), "H_stivere_kN": r2(H_struts), "H_skraastivere_kN": r2(H_shores), "varianter": variants,
        "kant": {"stiverkraft_kN": r2(F1), "trykk_under_endeplate_MPa": r2(F1 / 1000 / b_ep ** 2), "fcd_MPa": r2(fcd),
                 "trykk_spredt_over_platetykkelsen_MPa": r2(F1 / 1000 / (mp["tykkelse_m"] * (b_ep + mp["tykkelse_m"])))},
    }

    # Long walls held at the top by the tie rods (sensitivity, T197.80): at rest, two supports (top at the wall top),
    # berm needed for the base reaction (passive and friction) and for bearing. Also the open length when the berm
    # is taken away: arching length from the underpinning and a share of the dry-stone wall above it.
    lres = []
    for depth in lwd["fot_under_terreng_m"]:
        for qn in lw["last_nabo_kPa"]:
            tw = min(lw["tykkelse_m"])
            B0 = max(widths[0], tw)
            prof = []
            v = lwd["v"][0] + 0.5
            while v < lwd["v"][1]:
                zt = min(terrain(pts, v), cap)
                ft = zt - depth
                if zt - pit > 0.05:
                    sl = active_slices(zt, pit, gq * qn, k0d, soil, pit, pit)
                    fb = max(ft, pit)
                    w = weights(tw, B0, fb, pit, zt, max(lw["murtopp"], fb), nb_low, mats, soil)
                    vl = sum(x for x, _ in w)
                    vh = sum(x for x, _ in weights(tw, B0, fb, pit, zt, max(lw["murtopp"], fb), nb_high, mats, soil))
                    ztop = max(bf["langvegg_topp_z"], zt)
                    hb = 0.0
                    while True:
                        pp_b, arm_b = passive(pit + hb, pit, kp, soil, pit)
                        _, rb_b, _ = two_supports(sl, ztop, pit + arm_b if pp_b else pit)
                        ok_h = pp_b + vl * math.tan(math.radians(phd)) >= rb_b
                        ok_bear = ft <= pit or max(bearing_utils(vh, B0, soil["gamma"] * hb).values()) <= 1
                        if (ok_h and ok_bear) or hb > zt - pit:
                            break
                        hb += 0.05
                    crest = max(crest_min, hb * math.tan(math.radians(45 + phd / 2))) if hb > 0 else 0.0
                    h_arch = max(ft - pit, 0) + bf["andel_torrmur_i_bue"] * max(lw["murtopp"] - fb, 0)
                    prof.append({"v": r2(v), "berm_hoyde_m": r2(hb), "berm_toppbredde_m": r2(crest),
                                 "berm_areal_m2_per_m": r2(hb * crest + 0.5 * slope * hb * hb),
                                 "bue_hoyde_m": r2(h_arch), "lengde_maks_m": r2(2 * h_arch / tan60) if ft > pit else None})
                v += 1.0
            lres.append({"fot_under_terreng_m": depth, "last_nabo_kPa": qn, "veggtykkelse_m": tw, "profil": prof,
                         "berm_maks_hoyde_m": max(p["berm_hoyde_m"] for p in prof),
                         "berm_volum_per_vegg_m3": round(sum(p["berm_areal_m2_per_m"] for p in prof), 1),
                         "lengde_maks_min_m": min(p["lengde_maks_m"] for p in prof if p["lengde_maks_m"])})
    res["langvegger_holdt_i_toppen"] = {
        "_metode": "Følsomhet: langveggene holdt i toppen (murtopp +2,90) av jernstagene, jordtrykk i hvile, mur 0,6 m. Bermen må ta reaksjonen ved foten (passivt trykk og friksjon) og gi bæreevne. Buen over en åpen lengde: understøpingen pluss en andel av tørrmuren over den.",
        "tilfeller": lres,
        "berm_maks_hoyde_m": max(x["berm_maks_hoyde_m"] for x in lres),
        "berm_volum_per_vegg_m3": [min(x["berm_volum_per_vegg_m3"] for x in lres), max(x["berm_volum_per_vegg_m3"] for x in lres)],
        "lengde_maks_min_m": min(x["lengde_maks_min_m"] for x in lres),
        # neighbours of an open length along the long walls carry n/(n-1) times their load (berm or plate in front)
        "naboer_baereevne_utnyttelse": {f"1 av {n}": {
            "naboer_med_berm": r2(max(max(c["kritisk_snitt"]["S3_baereevne_utnyttelse_med_berm"].values()) for c in lcases if c["veggtykkelse_m"] == min(lw["tykkelse_m"])) * n / (n - 1)),
            "naboer_med_plate": r2(max(max(c["kritisk_snitt"]["S4_baereevne_utnyttelse_med_plata"].values()) for c in lcases if c["veggtykkelse_m"] == min(lw["tykkelse_m"])) * n / (n - 1))}
            for n in bf["monster_n"]},
        # strut force at the critical section (all of the horizontal load, conservative), free-standing (Ka) and at rest
        "stiver_kraft_kN_per_m": {f"{name}, {qn:g} kPa": r2(sum(f for _, f in active_slices(cap, pit, gq * qn, k, soil, pit, pit)))
                                  for name, k in (("aktivt", ka), ("hvile", k0d)) for qn in lw["last_nabo_kPa"]},
    }

    # Soil face behind an open bay (review 2026-12-19): 3D wedge with arching, and the 2D load on lagging.
    phd30 = phi_design(d["jord"]["phi"][0], gm)
    k0d = 1 - math.sin(math.radians(phd30))
    fb = d["seksjon_jordvegg"]
    faces = {}
    for name, (z_top_, z_face_top, z_base, qk) in {
        "sydvegg": (z_ter, foot, teeth, s["trafikk_kPa"][0]),
        "sydvegg, 20 kPa": (z_ter, foot, teeth, s["trafikk_kPa"][1]),
        "langvegg ved Fjordgata": (lwd["terreng_maks"], lwd["terreng_maks"] - 0.6, pit, lw["last_nabo_kPa"][0]),
        "langvegg ved tann (til " + f"{teeth:+.2f}".replace(".", ",") + ")": (lwd["terreng_maks"], lwd["terreng_maks"] - 0.6, teeth, lw["last_nabo_kPa"][1]),
    }.items():
        h = z_face_top - z_base
        S, th = open_bay_face(h, bay, z_top_ - z_face_top, gq * qk, phd30, soil["gamma"], k0d)
        sl_face = active_slices(z_top_, z_base, gq * qk, k0d, soil, pit, pit)
        f2d = sum(f for z, f in sl_face if z < z_face_top) * bay
        pmax = max(f for _, f in sl_face) / ((z_top_ - z_base) / N_SLICES)
        faces[name] = {"hoyde_m": r2(h), "jord_over_m": r2(z_top_ - z_face_top),
                       "stotte_som_trengs_3D_kN": r2(S), "glidevinkel_grader": th,
                       "last_paa_forbauing_2D_kN_per_seksjon": r2(f2d), "trykk_maks_kPa": r2(pmax)}
    res["jordvegg_i_aapen_seksjon"] = {
        "_metode": "Kohesjonsløs fylling (φ 30°, dimensjonerende), seksjon 1,0 m. 3D-kile med silovirkning over (Janssen) og friksjon på sidene, med jordtrykk i hvile. Står kilen ikke av seg selv (støtte > 0), må jordveggen forbaues. Lasten på forbauingen er regnet 2D med jordtrykk i hvile, som er på den sikre siden.",
        **faces,
        "forbauing_areal_m2": {
            "sydvegg": r2(length * (foot - teeth)),
            "langvegger": r2(mfr["langvegger"]["0.6"]["volum_begge_vegger_m3"] / widths[0]),
            "langvegger_ved_tennene": None,
        },
        "kilde": fb["kilde"],
    }

    # Teeth meeting the walls (T197.65). Positions from tegninger_grunnlag.json (tenner).
    tk = load(DRAW)["tenner"]
    kv = [tk["v_forste"] + i * (tk["v_siste"] - tk["v_forste"]) / (tk["antall"] - 1) for i in range(tk["antall"])]
    kbot = pit - tk["under_bunn_grop_m"]
    tm = d["tenner_ved_veggene"]
    local = {}
    for depth in lwd["fot_under_terreng_m"]:
        places, vol = [], 0.0
        for v in kv:
            ft = terrain(pts, v) - depth
            if ft > kbot:
                h = min(ft, pit) - kbot           # below the regular underpinning (to the pit bottom) or below the foot
                places.append({"v": r2(v), "fot": r2(ft), "ekstra_hoyde_m": r2(h)})
                vol += tm["seksjon_lengde_m"] * widths[0] * h
        if f"{depth:.1f}" == "0.6":
            res["jordvegg_i_aapen_seksjon"]["forbauing_areal_m2"]["langvegger_ved_tennene"] = r2(2 * vol / widths[0])
        local[f"{depth:.1f}"] = {"steder_per_vegg": len(places), "steder_begge_vegger": 2 * len(places),
                                 "volum_begge_vegger_m3": round(2 * vol, 1), "tenner": places}
    tw = mf["tverrmur"]
    feet_cw = [round(tw["terreng_utside"] - x, 2) for x in tw["fot_under_terreng_utside_m"]]
    clear = tw["v_innside"] - (tk["v_siste"] + tk["bredde_m"] / 2) - tm["fot_fremspring_m"]
    phd = phi_design(d["jord"]["phi"][0], gm)
    res["tenner_ved_veggene"] = {
        "_metode": "Tennene fra tegninger_grunnlag.json. Langveggene: der foten (AN82) ligger over bunnen av tanna, understøpes én seksjon ned til bunnen av tanna. Tverrmuren: grøfta skal ligge utenfor en linje 1:1,5 fra kanten av foten, og den passive bruddkilen foran den siste tanna skal få plass innenfor muren.",
        "tenner_v": [r2(x) for x in kv],
        "senteravstand_m": r2((tk["v_siste"] - tk["v_forste"]) / (tk["antall"] - 1)),
        "forste_nokkel": tk.get("forste_nokkel"),
        "langvegger_lokal_understoping": local,
        "tverrmur": {
            "fot": feet_cw,
            "fri_avstand_fra_grofta_m": r2(clear),
            "avstand_som_trengs_m": [r2(max(f - kbot, 0) * tm["graveskraaning"]) for f in feet_cw],
            "bruddkile_foran_siste_tann_m": {"karakteristisk": r2(tk["under_bunn_grop_m"] * math.tan(math.radians(45 + d["jord"]["phi"][0] / 2))),
                                            "dimensjonerende": r2(tk["under_bunn_grop_m"] * math.tan(math.radians(45 + phd / 2)))},
        },
        "graving_tenner_m3": round(tk["antall"] * 17.05 * tk["bredde_m"] * tk["under_bunn_grop_m"], 1),
        "betong_tenner_m3": round(tk["antall"] * 17.05 * tk["bredde_m"] * (tk["under_bunn_grop_m"] + tm["tann_over_bunn_grop_m"]), 1),
    }

    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # Short summary on stdout.
    base_case = next(c for c in cases if c["phi"] == 30 and c["trafikk_kPa"] == 10 and c["vann_bak_m"] == 0 and c["veggtykkelse_m"] == 0.34)
    print("byggelast", res["byggelast_kN_per_m"])
    print("south basis S0/S1:", json.dumps(base_case["S0_i_dag"], ensure_ascii=False), json.dumps(base_case.get("S1_fot_i_dag_utnyttelse"), ensure_ascii=False))
    for b in bases:
        print(f"south basis base {b}:", json.dumps(base_case[f"bunn {b:+.2f}"], ensure_ascii=False))
    lc = next(c for c in lcases if c["fot_under_terreng_m"] == 0.6 and c["last_nabo_kPa"] == 5 and c["veggtykkelse_m"] == 0.6)
    print("long basis:", lc["berm_trengs_fra_v_til_v"], lc["berm_maks_hoyde_m"], json.dumps(lc["kritisk_snitt"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
