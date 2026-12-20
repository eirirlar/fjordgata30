# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""
Calculations for the basement in Fjordgata 30 (shared design basis):

1. Uplift and water pressure on the watertight tank (final state and construction phase)
2. Column loads, point footings versus continuous strip footings ("vange")
3. Tide windows for casting, from Kartverket's tide prediction for Trondheim (NN2000)
4. Fresh-concrete pressure against the dry-stone wall (one-sided formwork)
5. Rough inflow estimate into the excavation (Darcy)
7. Sliding of the tank towards the river (friction under the slab, keys)

Inputs with sources: prosjektering/kjeller/beregninger/inndata.json. The tide prediction XML is
read from the path in the inputs (fetch it with the curl command in beregninger.md).
Results: prosjektering/kjeller/beregninger/resultat.json, also printed.

Usage (from the project root):
    uv run scripts/kjeller_beregninger.py [--data <json>] [--out <json>]
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
from datetime import datetime
from pathlib import Path

import numpy as np

DEFAULT_DATA = Path("prosjektering/kjeller/beregninger/inndata.json")


def val(d, *keys):
    x = d
    for k in keys:
        x = x[k]
    return x["v"] if isinstance(x, dict) and "v" in x else x


# ---------------------------------------------------------------------------------------
# 1. Uplift
# ---------------------------------------------------------------------------------------

def uplift(d, alt):
    a = d["alternativer"][alt]
    g = lambda *k: val(d, "geometri", *k)
    L = lambda *k: val(d, "laster", *k)
    gc, gw = L("gamma_betong"), L("gamma_vann")
    area, per = g("areal_plate_m2"), g("omkrets_m")
    slab = a["plate_t"] * gc * area
    # walls: one-sided part up to the top of the stone wall, two-sided part above, up to the deck
    h1 = max(0.0, g("mur_topp") - a["gulv"])
    h2 = max(0.0, g("uk_dekke") - g("mur_topp"))
    walls_low = per * g("vegg_ensidig_t") * h1 * gc
    walls = walls_low + per * g("vegg_tosidig_t") * h2 * gc
    G_build = L("etasjeskillere_over_kjeller") * L("egenvekt_etasjeskiller") + L("egenvekt_tak")
    G_build_2 = 2 * L("egenvekt_etasjeskiller") + L("egenvekt_tak")  # only plan 1-2 + roof (3.-5. may be removed)
    trib = g("soylefelt_kjeller_m2")
    building, building_2 = G_build * trib, G_build_2 * trib
    f_stb, f_dst = val(d, "partialfaktorer", "upl_G_stb"), val(d, "partialfaktorer", "upl_G_dst")
    out = {"egenvekt_plate_kN": round(slab), "egenvekt_vegger_kN": round(walls),
           "egenvekt_bygg_over_kN": round(building), "egenvekt_bygg_2_etasjer_kN": round(building_2),
           "vannstander": {}}
    for key in ("hoyeste_astronomiske", "aarlig_hoyvann", "overlop_byggefase", "stormflo_200_i_dag",
                "stormflo_200_klima", "dim_vannstand", "hoyt_estimat"):
        z = val(d, "vannstander", key)
        p = max(0.0, (z - a["uk_plate"]) * gw)
        dst = f_dst * p * area
        out["vannstander"][key] = {
            "z": z, "vanntrykk_uk_plate_kPa": round(p, 1),
            "byggefase_plate_vegg_til_murtopp": round(dst / (f_stb * (slab + walls_low)), 2),
            "ferdig_5_etasjer": round(dst / (f_stb * (slab + walls + building)), 2),
            "ferdig_2_etasjer": round(dst / (f_stb * (slab + walls + building_2)), 2),
        }
    out["loftes_plate_og_vegg_til_murtopp_ved_kote"] = round(a["uk_plate"] + (slab + walls_low) / (gw * area), 2)
    out["loftes_ferdig_kar_uten_bygg_ved_kote"] = round(a["uk_plate"] + (slab + walls) / (gw * area), 2)
    return out


# ---------------------------------------------------------------------------------------
# 2. Footings
# ---------------------------------------------------------------------------------------

def footings(d):
    L = lambda *k: val(d, "laster", *k)
    P = lambda *k: val(d, "partialfaktorer", *k)
    g = lambda *k: val(d, "geometri", *k)
    G = L("etasjeskillere_over_kjeller") * L("egenvekt_etasjeskiller") + L("egenvekt_tak")
    Q = L("nyttelast_plan_1") + (L("etasjeskillere_over_kjeller") - 1) * L("nyttelast_plan_2_5")
    uls = P("uls_G") * G + P("uls_Q") * Q + P("uls_Q") * P("psi0_sno") * L("sno")
    sls = G + Q + L("sno")
    N_mean = uls * 11.5
    N_max = uls * g("soylefelt_maks_m2")
    du_max = max(g("akseavstand_u_m"))
    line = uls * du_max
    area = g("areal_plate_m2")
    out = {"last_pr_m2_bruddgrense_kPa": round(uls, 1), "last_pr_m2_bruks_kPa": round(sls, 1),
           "soylelast_middel_kN": round(N_mean), "soylelast_storste_kN": round(N_max),
           "vange_linjelast_storste_kN_m": round(line), "baereevne": {}}
    for q in val(d, "grunn", "baereevne_kPa"):
        b_p = (N_max / q) ** 0.5
        b_v = line / q
        res = {"punkt_isy_2x2_grunntrykk_kPa": round(N_max / 4.0),
               "punkt_isy_2x2_utnyttelse": round(N_max / 4.0 / q, 2),
               "punkt_bredde_nodvendig_m": round(b_p, 2),
               "punkt_betong_m3": round(25 * b_p ** 2 * 0.40, 1),
               "vange_bredde_nodvendig_m": round(b_v, 2),
               "vange_betong_m3": round(5 * 19 * b_v * 0.40, 1)}
        for t in (0.45, 0.70):
            sigma = (uls * g("soylefelt_kjeller_m2") + P("uls_G") * t * L("gamma_betong") * area) / area
            res[f"plate_{t:.2f}_som_saale_kPa"] = round(sigma)
            res[f"plate_{t:.2f}_utnyttelse"] = round(sigma / q, 2)
        out["baereevne"][str(q)] = res
    out["_merknad"] = ("Plate som såle: lasten fra søylene i kjelleren (25 × 11,5 m²) og plata over hele platearealet. "
                       "Lokale topper under søylene tas av platas stivhet (gjennomlokking og bøyning kontrolleres av RIB).")
    return out


# ---------------------------------------------------------------------------------------
# 3. Tide windows
# ---------------------------------------------------------------------------------------

def read_tide(path: Path):
    txt = path.read_text(encoding="utf-8")
    vals = re.findall(r'<waterlevel value="(-?[\d.]+)" time="([^"]+)"', txt)
    t = np.array([datetime.fromisoformat(s[:19]).timestamp() for _, s in vals]) / 3600.0
    z = np.array([float(v) for v, _ in vals]) / 100.0
    return t, z


def windows(t, z, level):
    below = z < level
    edges = np.diff(below.astype(int))
    starts = list(np.where(edges == 1)[0] + 1)
    ends = list(np.where(edges == -1)[0] + 1)
    if below[0]:
        starts = [0] + starts
    if below[-1]:
        ends = ends + [len(z) - 1]
    dur = np.array([t[e] - t[s] for s, e in zip(starts, ends)])
    return dur


def tide(d, path: Path):
    t, z = read_tide(path)
    out = {"periode": "2027-04-01 – 2027-10-01", "antall_punkter": int(len(z)),
           "min": round(float(z.min()), 2), "maks": round(float(z.max()), 2), "nivaaer": {}}
    levels = {}
    for alt in ("A", "B"):
        a = d["alternativer"][alt]
        for k in ("bunn_heisgrube", "bunn_fundament", "bunn_grop", "uk_plate", "gulv"):
            levels[f"{alt}_{k}"] = a[k]
    margin = val(d, "vannstander", "vaertillegg_m")
    for name, lv in sorted(levels.items(), key=lambda x: x[1]):
        dur = windows(t, z, lv)
        out["nivaaer"][name] = {
            "kote": lv,
            "andel_tid_under_kote": round(float((z < lv).mean()), 3),
            "vinduer": int(len(dur)),
            "median_vindu_t": round(float(np.median(dur)), 1) if len(dur) else None,
            "korteste_vindu_t": round(float(dur.min()), 1) if len(dur) else None,
            "vinduer_over_12t": int((dur >= 12).sum()),
            "vinduer_over_48t": int((dur >= 48).sum()),
            "andel_tid_under_kote_med_vaertillegg": round(float((z + margin < lv).mean()), 3),
        }
    return out


# ---------------------------------------------------------------------------------------
# 4. Fresh concrete pressure on the dry-stone wall
# ---------------------------------------------------------------------------------------

def wall_pressure(d):
    L = lambda *k: val(d, "laster", *k)
    out = {}
    for alt in ("A", "B"):
        a = d["alternativer"][alt]
        h = val(d, "geometri", "mur_topp") - a["gulv"]  # one-sided pour from slab top to top of stone wall
        H_wall = val(d, "geometri", "mur_topp") - a["bunn_grop"]  # free height of the stone wall inside
        p = L("gamma_fersk_betong") * h
        F = 0.5 * p * h
        M = F * (h / 3 + (a["gulv"] - a["bunn_grop"]))  # about the wall foot at the excavation bottom
        res = {"hoyde_ensidig_m": round(h, 2), "trykk_bunn_kPa": round(p, 1), "kraft_kN_m": round(F, 1),
               "moment_om_fot_kNm_m": round(M, 1), "fri_murhoyde_m": round(H_wall, 2), "bredder": {}}
        for b in val(d, "geometri", "mur_bredde_m"):
            W = L("gamma_tormur") * b * H_wall
            Mr = W * b / 2
            res["bredder"][str(b)] = {
                "egenvekt_kN_m": round(W, 1),
                "sikkerhet_velting": round(Mr / M, 2),
                "sikkerhet_glidning": round(val(d, "grunn", "friksjon_mur_grunn") * W / F, 2),
            }
        res["minste_bredde_velting_1_5_m"] = round((1.5 * M * 2 / (L("gamma_tormur") * H_wall)) ** 0.5, 2)
        # pour in lifts of 0.5 m: pressure limited to the lift height
        hl = 0.5
        res["etappe_0_5m_kraft_kN_m"] = round(0.5 * L("gamma_fersk_betong") * hl * hl, 1)
        out[alt] = res
    return out


# ---------------------------------------------------------------------------------------
# 5. Inflow
# ---------------------------------------------------------------------------------------

def inflow(d):
    out = {}
    per = val(d, "geometri", "omkrets_m")
    for alt in ("A", "B"):
        a = d["alternativer"][alt]
        res = {}
        for key in ("middel_hoyvann", "hoyeste_astronomiske", "aarlig_hoyvann"):
            h = val(d, "vannstander", key) - a["bunn_grop"]
            if h <= 0:
                res[key] = {"hode_m": round(h, 2), "Q_l_s": [0, 0]}
                continue
            A_side, i_side = per * h, h / 3.1       # through and under the stone walls, all round
            A_bot, i_bot = per * 5.0, h / 5.0       # up through the bottom in a 5 m band along the walls
            Q = [k * (A_side * i_side + A_bot * i_bot) * 1000 for k in val(d, "grunn", "k_m_per_s")]
            res[key] = {"hode_m": round(h, 2), "Q_l_s": [round(x) for x in Q]}
        out[alt] = res
    out["_metode"] = ("Darcy Q = k·i·A for to strømningsveier langs hele omkretsen (81 m): gjennom og under murene "
                      "(strømningslengde 3,1 m) og opp gjennom bunnen i en 5 m bred sone langs murene (5 m). "
                      "Hode = vannstand − bunn grop. Grovt anslag (AN29, AN33).")
    return out


# ---------------------------------------------------------------------------------------
# 7. Sliding of the tank towards the river (T197.46)
# ---------------------------------------------------------------------------------------

def _earth_force(K, H, zw_depth, gam, gam_sub, q):
    """Horizontal effective earth force per metre on a wall of height H.
    zw_depth = depth from the top to the groundwater table (>= H means dry)."""
    h1 = min(max(zw_depth, 0.0), H)            # dry part
    h2 = H - h1                                # submerged part
    s1 = gam * h1                              # effective vertical stress at the water table
    force = 0.5 * gam * h1 ** 2 + s1 * h2 + 0.5 * gam_sub * h2 ** 2 + q * H
    return K * force


def sliding(d, alt="B", weight_change_kN=0.0):
    """weight_change_kN: characteristic change of the counted dead load (e.g. partition walls as light walls,
    kjeller_delevegger.py). It is added to the counted weight before the factor 0.9. Default 0 = the basis."""
    a = d["alternativer"][alt]
    s = lambda *k: val(d, "glidning", *k)
    gw = val(d, "laster", "gamma_vann")
    up = uplift(d, alt)
    W = up["egenvekt_plate_kN"] + up["egenvekt_vegger_kN"] + up["egenvekt_bygg_over_kN"]
    area = val(d, "geometri", "areal_plate_m2")
    base, uk = a["bunn_grop"], a["uk_plate"]
    top, B = s("terreng_fjordgata"), s("bredde_sydvegg_m")
    H = top - base
    phi = np.radians(s("phi_grader"))
    Ka = (1 - np.sin(phi)) / (1 + np.sin(phi))
    K0 = 1 - np.sin(phi)
    gM = s("gamma_M_friksjon")
    mus = s("friksjon")
    wsrc = s("vekt_opptalt")
    counted = json.loads(Path(wsrc["fil"]).read_text(encoding="utf-8"))
    for k in wsrc["sti"]:
        counted = counted[k]
    # variant without the items that can be removed during the service life (cell walls, installations)
    ex = wsrc["uten_poster"]
    ev = json.loads(Path(ex["fil"]).read_text(encoding="utf-8"))
    kn_per_t = float(counted) / ev["etter_tonn"]["kjeller"]
    removable = sum(pst["tonn"].get("kjeller", 0.0) for pst in ev["poster"] if pst["post"] in ex["poster"]) * kn_per_t
    # the counted weight was made with the slab thickness in "plate_t_opptalt"; adjust for another slab thickness
    counted = float(counted) + (a["plate_t"] - wsrc["plate_t_opptalt"]) * val(d, "laster", "gamma_betong") * area
    counted += weight_change_kN
    gstb = wsrc["faktor_stabiliserende"]
    # only the share of the building above that goes through the columns into the slab (AN46); the rest goes
    # down into the old long walls, which do not stand on the tank
    names = {pst["post"] for pst in ev["poster"]}
    assert all(n in names for n in wsrc["poster_ikke_bygg"]), "unknown item in poster_ikke_bygg"
    bygg_full = (ev["etter_tonn"]["kjeller"] - sum(pst["tonn"].get("kjeller", 0.0) for pst in ev["poster"]
                                                    if pst["post"] in wsrc["poster_ikke_bygg"])) * kn_per_t
    out_share = 1.0 - wsrc["andel_via_soyler"]
    outside_full = out_share * bygg_full
    outside_fixed = out_share * (bygg_full - removable)
    weights = {"RIB (§ 1)": W,
               f"opptalt uten cellevegger og installasjoner × {gstb:g}": gstb * (float(counted) - removable - outside_fixed),
               "opptalt uten cellevegger og installasjoner": float(counted) - removable - outside_fixed,
               "opptalt (§ 10–11)": float(counted) - outside_full}
    out = {"vekt_W_kN": round(W), "vekt_opptalt_kN": round(float(counted)), "vekt_uten_flyttbare_kN": round(float(counted) - removable - outside_fixed), "H_m": round(H, 2), "Ka": round(Ka, 3),
           "K0": round(K0, 3), "tilstander": []}
    for st in s("tilstander"):
        sea, land = st["sjo"], st["land"]
        head = max(0.0, (sea + land) / 2 - uk)           # linear pore pressure under the slab, mean head
        U = head * gw * area
        N = max(0.0, W - U)
        hl, hs = max(0.0, land - base), max(0.0, sea - base)
        F_water = 0.5 * gw * (hl ** 2 - hs ** 2) * B      # net water force towards the river
        row = {"tilstand": st["navn"], "sjo": sea, "land": land, "oppdrift_kN": round(U), "N_kN": round(N),
               "vann_netto_kN": round(F_water), "per_trafikklast": {}}
        for q in s("trafikklast_kPa"):
            E = {k: _earth_force(K, H, top - land, s("gamma_jord"), s("gamma_jord_neddykket"), q) * B
                 for k, K in (("aktivt", Ka), ("hvile", K0))}
            res = {}
            for name, mu in mus.items():
                R_k = mu * N
                R_d = (mu / gM) * N
                res[name] = {
                    "R_k_kN": round(R_k),
                    "FS_aktivt": round(R_k / (E["aktivt"] + F_water), 2) if E["aktivt"] + F_water > 0 else None,
                    "FS_hvile": round(R_k / (E["hvile"] + F_water), 2) if E["hvile"] + F_water > 0 else None,
                    "FSd_aktivt": round(R_d / (E["aktivt"] + F_water), 2) if E["aktivt"] + F_water > 0 else None,
                }
            # Keys or ribs ("vange") to depth dk below the slab: the slip plane is forced into the soil at the
            # depth of the keys, and the soil between the keys moves with the tank (tan phi on N + gamma' * A * dk).
            # The driving height grows by dk at the Fjordgata end.
            keys = {}
            for dk in (0.0, 0.5, 1.0):
                Nk = N + s("gamma_jord_neddykket") * area * dk
                Rk = np.tan(phi) * Nk
                Ek = {k: _earth_force(K, H + dk, top - land, s("gamma_jord"), s("gamma_jord_neddykket"), q) * B
                      for k, K in (("aktivt", Ka), ("hvile", K0))}
                Fw = 0.5 * gw * (max(0.0, land - (base - dk)) ** 2 - max(0.0, sea - (base - dk)) ** 2) * B
                keys[f"dk={dk:g}"] = {"FS_aktivt": round(Rk / (Ek["aktivt"] + Fw), 2),
                                      "FS_hvile": round(Rk / (Ek["hvile"] + Fw), 2),
                                      "FSd_aktivt": round(Rk / gM / (Ek["aktivt"] + Fw), 2)}
            # Shear keys (T197.55): two mechanisms, the lower governs.
            #  (a) block: the soil between the keys moves with the tank, slip plane in the soil at key depth
            #      (tan phi on N + gamma' * A * dk). Valid only when the key spacing is below ca. 3-4 x dk.
            #  (b) the slab slides on the layer under it (mu * N) and each key pushes a passive wedge in the soil
            #      in front of it, with the contact stress under the slab (N / A) as surcharge. The passive
            #      resistance is reduced by a mobilisation factor, since it needs more displacement than friction.
            tk = s("tenner")
            Kp = (1 + np.sin(phi)) / (1 - np.sin(phi))
            phid = np.arctan(np.tan(phi) / gM)                 # design friction angle (gamma_M on tan phi)
            Kpd = (1 + np.sin(phid)) / (1 - np.sin(phid))
            K0d = 1 - np.sin(phid)
            mech = []
            for (wname, Wv), n_keys, dk, mu_b, mob in itertools.product(weights.items(), tk["antall"], tk["dybde_m"],
                                                                      tk["friksjon_under_plata"], tk["mobilisering_passiv"]):
                Nw = max(0.0, Wv - U)
                q_contact = Nw / area
                Ek = {k: _earth_force(K, H + dk, top - land, s("gamma_jord"), s("gamma_jord_neddykket"), q) * B
                      for k, K in (("aktivt", Ka), ("hvile", K0))}
                Fw = 0.5 * gw * (max(0.0, land - (base - dk)) ** 2 - max(0.0, sea - (base - dk)) ** 2) * B
                R_a = np.tan(phi) * (Nw + s("gamma_jord_neddykket") * area * dk)
                Ep = Kp * (q_contact * dk + 0.5 * s("gamma_jord_neddykket") * dk ** 2) * tk["lengde_m"]
                R_b = mu_b * Nw + mob * n_keys * Ep
                spacing = tk["plate_lengde_m"] / (n_keys - 1)    # centre distance with keys at both ends
                R = min(R_a, R_b)
                # design check: gamma_M on tan phi, on the base friction and in Kp and K0 (earth pressure at rest)
                Ed = _earth_force(K0d, H + dk, top - land, s("gamma_jord"), s("gamma_jord_neddykket"), q) * B
                R_ad = np.tan(phid) * (Nw + s("gamma_jord_neddykket") * area * dk)
                Epd = Kpd * (q_contact * dk + 0.5 * s("gamma_jord_neddykket") * dk ** 2) * tk["lengde_m"]
                R_bd = (mu_b / gM) * Nw + mob * n_keys * Epd
                FSd = min(R_ad, R_bd) / (Ed + Fw)
                mech.append({"vekt": wname, "N_kN": round(Nw), "antall": n_keys, "avstand_m": round(spacing, 2), "dybde_m": dk, "friksjon_plate": mu_b,
                             "mobilisering": mob, "avstand_over_dybde": round(spacing / dk, 1),
                             "passiv_per_tann_kN": round(Ep), "R_blokk_kN": round(R_a), "R_friksjon_passiv_kN": round(R_b),
                             "styrende": "blokk" if R_a <= R_b else "friksjon og passiv",
                             "FS_aktivt": round(R / (Ek["aktivt"] + Fw), 2), "FS_hvile": round(R / (Ek["hvile"] + Fw), 2),
                             "FSd_hvile": round(FSd, 2), "skyvende_hvile_kN": round(Ek["hvile"] + Fw, 1),
                             "skyvende_hvile_d_kN": round(Ed + Fw, 1)})
            # Placed keys (T197.65, revised after review 2026-12-19). The block only reaches from the first key to
            # the north face of the last key; the plate outside it (beyond the last key and the extension in E-G)
            # slides on its base (mu * N share). When the first key is the underpinning of the south wall, its own
            # weight (dry-stone wall and underpinning, x 0.9, minus the water pressure under its base) adds friction on
            # the same slip plane. The basis has no passive resistance in front of the last key; it is reported as an
            # addition only, reduced in proportion when the passive wedge does not fit inside the clear distance.
            placed = []
            uf = tk.get("understoping_fil")
            if uf:
                ud = json.loads(Path(uf).read_text(encoding="utf-8"))
                md = json.loads(Path(tk["murfot_fil"]).read_text(encoding="utf-8"))
                u_B = ud["bredde_understoping_m"]["v"][0]
                u_t = ud["sydvegg"]["tykkelse_m"][0]
                u_top = ud["sydvegg"]["topp_stotte_z"]
                u_foot = md["sydvegg"]["fot"][1]
                u_gc, u_gs = ud["tyngde_betong"]["v"], ud["tyngde_torrmur"]["v"]
            for lay, (wname, Wv), mu_b, mob in itertools.product(tk.get("plasseringer", []), weights.items(),
                                                               tk["friksjon_under_plata"], tk["mobilisering_passiv"]):
                if wname != tk["plassering_vekt"]:
                    continue
                dk = lay["dybde_m"]
                Nw = max(0.0, Wv - U)
                q_contact = Nw / area
                A_b = (lay["blokk_til_v"] - lay["blokk_fra_v"]) * tk["lengde_m"]
                share = A_b / area
                Ek0 = _earth_force(K0, H + dk, top - land, s("gamma_jord"), s("gamma_jord_neddykket"), q) * B
                Ed = _earth_force(K0d, H + dk, top - land, s("gamma_jord"), s("gamma_jord_neddykket"), s("gamma_Q") * q) * B  # gamma_Q on traffic (N200 205.6)
                Fw = 0.5 * gw * (max(0.0, land - (base - dk)) ** 2 - max(0.0, sea - (base - dk)) ** 2) * B
                # underpinning as the first key: its weight on the slip plane
                V_u = 0.0
                if lay.get("forste_nokkel_understoping") and uf:
                    base_u = base - dk
                    V_u = max(0.0, gstb * (u_B * (u_foot - base_u) * u_gc + u_t * (u_top - u_foot) * u_gs)
                              - gw * u_B * max(0.0, land - base_u)) * tk["lengde_m"]
                R_u, R_ud = np.tan(phi) * V_u, np.tan(phid) * V_u
                # passive resistance in front of the last key, in proportion to the part of the wedge that fits
                wedge_k = dk * np.tan(np.radians(45) + phi / 2)
                wedge_d = dk * np.tan(np.radians(45) + phid / 2)
                f_k = min(1.0, max(0.0, lay["fri_avstand_foran_siste_m"] / wedge_k))
                f_d = min(1.0, max(0.0, lay["fri_avstand_foran_siste_m"] / wedge_d))
                Ep_front = f_k * Kp * (q_contact * dk + 0.5 * s("gamma_jord_neddykket") * dk ** 2) * tk["lengde_m"]
                Epd_front = f_d * Kpd * (q_contact * dk + 0.5 * s("gamma_jord_neddykket") * dk ** 2) * tk["lengde_m"]
                c_k = np.tan(phi) * share + mu_b * (1 - share)            # resistance per kN of normal force
                c_d = np.tan(phid) * share + mu_b / gM * (1 - share)
                R_a = c_k * Nw + np.tan(phi) * s("gamma_jord_neddykket") * A_b * dk + R_u
                R_ad = c_d * Nw + np.tan(phid) * s("gamma_jord_neddykket") * A_b * dk + R_ud
                Ep = Kp * (q_contact * dk + 0.5 * s("gamma_jord_neddykket") * dk ** 2) * tk["lengde_m"]
                Epd = Kpd * (q_contact * dk + 0.5 * s("gamma_jord_neddykket") * dk ** 2) * tk["lengde_m"]
                R_b = mu_b * Nw + mob * lay["antall"] * Ep + R_u
                R_bd = (mu_b / gM) * Nw + mob * lay["antall"] * Epd + R_ud
                Rk, Rd = min(R_a, R_b), min(R_ad, R_bd)
                Dk, Dd = Ek0 + Fw, Ed + Fw
                # characteristic weight that can be taken off the tank before FS < 1.5 or FSd < 1.0 (basis, x 0.9)
                dW = min((Rk - 1.5 * Dk) / (gstb * c_k), (Rd - Dd) / (gstb * c_d))
                spacing = (lay["siste_senter_v"] - lay["forste_senter_v"]) / (lay["antall"] - 1)
                placed.append({"plassering": lay["navn"], "vekt": wname, "N_kN": round(Nw), "antall": lay["antall"],
                               "dybde_m": dk, "friksjon_plate": mu_b, "mobilisering": mob, "avstand_m": round(spacing, 2),
                               "avstand_over_dybde": round(spacing / dk, 1), "blokk_areal_m2": round(A_b, 1),
                               "blokk_andel": round(share, 3), "understoping_vekt_kN": round(V_u),
                               "R_understoping_kN": round(R_u), "passiv_foran_siste_kN": round(Ep_front),
                               "passiv_andel_av_kilen": round(f_k, 2),
                               "R_blokk_kN": round(R_a), "R_blokk_d_kN": round(R_ad), "R_friksjon_passiv_kN": round(R_b),
                               "styrende": "blokk" if R_a <= R_b else "friksjon og passiv",
                               "skyvende_hvile_kN": round(Dk, 1), "skyvende_hvile_d_kN": round(Dd, 1),
                               "FS_hvile": round(Rk / Dk, 2), "FSd_hvile": round(Rd / Dd, 2),
                               "FS_hvile_med_passiv": round(min(R_a + mob * Ep_front, R_b) / Dk, 2),
                               "FSd_hvile_med_passiv": round(min(R_ad + mob * Epd_front, R_bd) / Dd, 2),
                               "vekt_som_kan_fjernes_kN": round(dW)})
            row["per_trafikklast"][f"q={q:g}"] = {"jordtrykk_aktivt_kN": round(E["aktivt"]),
                                                 "jordtrykk_hvile_kN": round(E["hvile"]), "friksjon": res,
                                                 "nokler_glideplan_i_jord": keys, "tenner_to_mekanismer": mech,
                                                 "tenner_plassert": placed}
        out["tilstander"].append(row)
    # construction phase: slab and walls up to the wall top, no building, flood openings at +2.30
    Wb = up["egenvekt_plate_kN"] + val(d, "geometri", "omkrets_m") * val(d, "geometri", "vegg_ensidig_t") * \
        max(0.0, val(d, "geometri", "mur_topp") - a["gulv"]) * val(d, "laster", "gamma_betong")
    zb = val(d, "vannstander", "overlop_byggefase")
    Nb = Wb - max(0.0, zb - uk) * gw * area
    Eb = _earth_force(Ka, H, top - zb, s("gamma_jord"), s("gamma_jord_neddykket"), 10.0) * B
    out["byggefase_flomaapninger"] = {"W_kN": round(Wb), "N_kN": round(Nb), "jordtrykk_aktivt_kN": round(Eb),
                                      "FS_aktivt": {name: round(mu * Nb / Eb, 2) for name, mu in mus.items()}}
    out["_metode"] = ("Skyvende: jordtrykk (aktivt Ka og i hvile K0) med trafikklast mot sydveggen fra terreng i Fjordgata til bunn "
                      "grop, med grunnvannet på landsiden, pluss netto vanntrykk når landsiden står høyere enn sjøen. Holdende: "
                      "friksjon μ·N, der N er egenvekten av plate, vegger og bygg minus oppdriften (middel av hodet på land- og "
                      "sjøsiden mot underkant plate). FS = holdende/skyvende, karakteristisk. FSd: tan δ delt på γM. Natursteinsmuren, "
                      "sidefriksjon og mottrykk er ikke regnet med. Bygget som last er bare egenvekt.")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=str(DEFAULT_DATA))
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    p = Path(args.data)
    d = json.loads(p.read_text(encoding="utf-8"))
    tide_path = Path(val(d, "vannstander", "prognose_fil"))
    res = {
        "1_oppdrift": {alt: uplift(d, alt) for alt in ("A", "B")},
        "2_fundamenter": footings(d),
        "3_tidevann": tide(d, tide_path) if tide_path.exists() else f"mangler {tide_path}",
        "4_stopetrykk_mot_mur": wall_pressure(d),
        "5_innstromning": inflow(d),
        "7_glidning": sliding(d, "B"),
    }
    out = Path(args.out) if args.out else p.with_name("resultat.json")
    out.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=True))
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
