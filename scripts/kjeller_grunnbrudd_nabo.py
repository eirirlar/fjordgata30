# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""
Hydraulic failure in the basement pit and groundwater lowering towards the neighbouring buildings
(Fjordgata 30, cellar basis, beregninger.md section 5), and the dewatering volumes and settling for the discharge.

(a) Safety against hydraulic heave and internal erosion (wash-out of fines) in the governing phases:
    a1  the main pit (+0.85) pumped after flood tide: the pump capacity limits the head difference;
    a1b the open pit filling and emptying through the walls with the tide (no pumping), with k down to 1e-4,
        the outside levels taken from the groundwater model (kjeller_grunnvann.simulate);
    a2  the trenches and underpinning sections (+0.10) along the walls;
    a3  the lift pit (excavation bottom -0.35) in a sheet-pile box tight into the clay: uplift of the plug,
        undrained base heave, required toe level as a function of the clay top, and an estimate of the
        sheet-pile stability (propped at the top, toe in fill or soft clay) with and without the columns B-7/C-7;
    a4  the box not tight (toe in the fill): exit gradient and inflow;
    a5  the lift pit cast but the main slab not yet cast: uplift of the pit alone.
(b) Lowering towards Fjordgata 28 and 32 and the settlement this gives.
(c) Dewatering volumes, settling area and the leakage test of the box.

Inputs are the INPUTS dict below (each with its source), plus grunnvann.json / grunnvann_resultat.json, setning.json
and the Kartverket prognosis for April-September 2027 in temp/kartverket/ (fetched with curl, see the introduction of
beregninger.md). Output: prosjektering/kjeller/beregninger/grunnbrudd_nabo.json.

Usage (from the project root):
    uv run scripts/kjeller_grunnbrudd_nabo.py
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.special import erfc

sys.path.insert(0, str(Path(__file__).parent))
from kjeller_beregninger import read_tide  # noqa: E402
from kjeller_grunnvann import simulate  # noqa: E402

BER = Path("prosjektering/kjeller/beregninger")
OUT = BER / "grunnbrudd_nabo.json"
TIDE = Path("temp/kartverket/tide_TRD_2027-04_2027-09_nn2000.xml")

INPUTS = {
    "gamma_w": {"v": 10.0, "kilde": "kN/m³"},
    "gamma_fyll_mettet": {"v": 17.0, "spenn": [16.0, 17.0, 19.0],
                          "kilde": "Sandig, grusig fyll med koks, kull og tegl (AN65, AN71). Koks og kull er lette, så 16–19 kN/m³ er regnet som følsomhet, og 17 brukes i stabiliteten (AN155)."},
    "gamma_fyll_umettet": {"v": 16.0, "kilde": "Over den senkede vannflaten. Antatt."},
    "gamma_leire_mettet": {"v": 17.0, "kilde": "Bløt til middels fast silt og leire (AN74). Lav verdi er på den sikre siden for løft. Antatt."},
    "gamma_betong": {"v": 25.0, "kilde": "kN/m³"},
    "gamma_filter_neddykket": {"v": 11.0, "kilde": "Filterlag av pukk eller grus under vann. Antatt."},
    "su_leire": {"v": [10.0, 1.0], "kilde": "AN74: su = 10 + 1 kPa/m under overkant leire (bløt). Den faste varianten (30 + 2) er ikke brukt."},
    "phi_fyll_grader": {"v": 30.0, "kilde": "AN73, den svakere varianten."},
    "faktorer": {"v": {"UPL_stb": 0.9, "UPL_dst": 1.0, "HYD_stb": 0.9, "HYD_dst": 1.35, "FS_spunt": 1.5},
                 "kilde": "Vanlige verdier i Eurokode 7 for løft (UPL) og hydraulisk grunnbrudd (HYD). UPL som i § 1 (AN27). Ikke kontrollert mot det nasjonale tillegget (AN27). For spunten: sikkerhet 1,5 på styrken (tan φ og su) for momentlikevekt om stiveren, vanlig krav i et overslag."},
    "i_kritisk_utvasking": {"v": 0.2, "kilde": "Lokal gradient der finstoff kan begynne å vaskes ut av et indre ustabilt, sprangsortert fyll uten filter (vanlig nedre verdi i litteraturen, 0,2–0,3). Antatt (AN155)."},
    "faktor_lokal_gradient": {"v": 2.0, "kilde": "Lokal gradient ved foten av en mur eller i hjørnet av en grøft mot gjennomsnittet over strømningsveien. Antatt (AN155)."},
    "prisme_dybde_m": {"v": 1.0, "kilde": "Dybden av jordprismet foran foten som løftes ved grunnbrudd, lik den korteste strømningsveien (AN155)."},
    "gropa": {"v": {"bunn": 0.85, "omkrets_m": 81.0, "areal_m2": 347.0, "L_mur_m": 3.1, "L_bunn_m": 5.0, "bredde_bunnsone_m": 5.0,
                    "pumpe_l_s": [15.0, 50.0], "pumpe_valgt_l_s": 15.0},
              "kilde": "Beregninger § 5 (strømningsveiene, AN33) og innledningen (areal, omkrets). Pumperaten er satt fast til 15 l/s etter kontrollen 2026-12-20 (sedimenteringen, c). 50 l/s er den gamle øvre verdien, vist til sammenligning."},
    "vegglengder_m": {"v": {"muren (nord)": 26.0, "langveggene": 38.0, "sydveggen": 17.0},
                      "kilde": "Langveggene 2 × 19,0 m (v 0,45–19,45) og sydveggen 17,05 m (graveplan_grunnlag.json). Resten av omkretsen (81 m) mot nord, med utvidelsen i E–G."},
    "utenfor_punkt": {"v": {"muren (nord)": "sjøen", "langveggene": "midt i gropa", "sydveggen": "gropa ved Fjordgata"},
                      "kilde": "Utenfor muren mot nord står sjøen rett mot muren når floa står inn under brygga (AN36), den ugunstige for gropa. Utenfor langveggene og sydveggen tas grunnvannet fra modellen for grunnvannet i punktet på samme v (randen ved muren). Modellen regner fyllet uten gropa, så den overvurderer etterslepet utenfor og er på den sikre siden for gradienten innover."},
    "k_fylling_m_s": {"v": [0.0001, 0.001, 0.01, 0.03], "kilde": "Som AN29, med 10⁻⁴ lagt til etter kontrollen 2026-12-20: lav permeabilitet gir størst etterslep og størst gradient når gropa fylles og tømmes."},
    "lav_grube": {"v": {"bunn_utgraving": 0.35, "L_min_m": 1.0, "areal_m2": 8.4},
                  "kilde": "Grunnlaget (notat_heis.md, valg 1 og 2, revidert 2026-12-20): lav grube 0,5 m, bunn av utgravingen +0,35, gravd og støpt tørt i tidevannsvinduet og i ett med plata, uten spunt. Areal med vegger 4,2 m³ / 0,5 m (heisgrube.json). Korteste strømningsvei som for grøftene (AN155)."},
    "groefter": {"v": {"bunn": 0.10, "L_min_m": 1.0},
                 "kilde": "Bunnen av grøftene for tennene og understøpingen (notat_glidning.md, grunnvann.json). L_min: korteste strømningsvei under murfoten og opp i en smal grøft. Antatt (AN155)."},
    "heisgrube": {"v": {"bunn_utgraving": -0.35, "innvendig_bunn": 0.50, "topp_vegger": 1.00, "kasse_bredde_m": 3.5, "kasse_lengde_m": 3.4,
                        "kasse_topp": 1.0, "spunt_fot": [-2.0, -3.5], "senter_u": 4.05, "senter_v": 10.8,
                        "grube_utvendig_m": [2.95, 2.9], "grube_innvendig_m": [2.45, 2.38], "betong_bunn_m": 0.80, "avstivning_kote": 0.85, "nedre_ramme_kote": -0.2},
                  "kilde": "notat_heis.md (vanlig grube: innvendig bunn +0,50, bunn av utgravingen −0,35; kasse ca. 3,5 × 3,4 m, nåler 3–4,5 m fra ca. +1,0; utgravingen ca. 2,95 × 2,9 m med vegger 250 mm; heisrommet ca. 2,45 × 2,38 m). Bunnplata i gruben: 0,85 m minus XPS 0,05 m = 0,80 m betong med renseskiktet. Veggene til underkant plate +1,00 (beregninger, innledningen). Senter fra graveplan_grunnlag.json. Avstivningsramme på bunnen av gropa (+0,85), og en nedre ramme på ca. −0,2 som settes når det er gravd ned dit. Antatt (AN156)."},
    "soyler_ved_kassen": {"v": {"last_kN": [300.0, 620.0], "fundament_m": 1.5, "avstand_senter_til_kasse_m": 0.85, "kote_fundament": 0.85},
                          "kilde": "B-7 og C-7 står ved kanten av kassen (akse 7 v 8,5, kassen fra ca. v 9,35). Last i byggefasen: egenvekt, 300 kN, opp til dimensjonerende søylelast ca. 620 kN (notat_heis.md, «Laster fra heisen i gruben»). Fundament 1,5 × 1,5 m på ca. +0,85. Antatt (AN156)."},
    "margin_m": {"v": 0.2, "kilde": "Vannet holdes minst 0,2 m under bunnen ved lensing (grunnvann.json)."},
    "leire_topp": {"v": [-0.5, -1.0, -1.5, -2.0, -2.5, -3.0], "kilde": "AN74: fyll og friksjonsmasser ned til ca. −1,5 (−0,5 til −3,0)."},
    "leire_topp_setning": {"v": -1.5, "kilde": "Overkant leire brukt i setningen hos naboene (midt i spennet i AN74)."},
    "spunt_min_i_leire_m": {"v": 1.0, "kilde": "Foten minst ca. 1 m inn i leira for å stenge vannet (kontrollen 2026-12-20). Antatt (AN156)."},
    "vann_utenfor": {"v": {"kassens topp": 1.0, "høyeste astronomiske tidevann": 1.71},
                     "kilde": "Over toppen av kassen (+1,0) fylles kassen over kanten. +1,71 gjelder hvis kassen føres høyere. Beregninger § 1."},
    "vann_grube_alene": {"v": {"middel høyvann": 0.86, "toppen av veggene": 1.0, "høyeste astronomiske tidevann": 1.71,
                               "med værtillegg": 2.11, "dimensjonerende": 3.20},
                         "kilde": "Beregninger § 1 og § 3 (værtillegg 0,4 m)."},
    "lekkasje_tett_kasse_l_s": {"v": [0.1, 0.5, 2.0],
                                "kilde": "Lekkasje gjennom låsene i en upakket spunt og under foten i leira, hele kassen. Ingen kilde. Antatt spenn (AN157)."},
    "faktor_3d_smal_kasse": {"v": 1.3, "kilde": "Smal, kvadratisk kasse: gradienten ved bunnen 30 % over den todimensjonale. Antatt (AN156)."},
    "naboer": {"v": {"Fjordgata 32, ytterside mur": -0.3, "Fjordgata 32, 3 m inn under bygget": -3.6,
                     "Fjordgata 28, ytterside mur": 17.95, "Fjordgata 28, 3 m inn under bygget": 20.95},
               "kilde": "u-koordinater. Vest: setning.json. Øst: innsiden av langveggen u 17,35 pluss mur 0,6 m, og 3 m til."},
    "rand_v": {"v": [21.6, 32.2], "kilde": "Der sjøen møter fyllet: ved muren eller ved kanalkanten (grunnvann.json)."},
    "lensetid_kasse_doegn": {"v": [14.0, 28.0], "kilde": "2–4 uker. Antatt (AN158)."},
    "lensetid_gropa_t": {"v": 6.0, "kilde": "Én lenseperiode ved lavvann (grunnvann.json, 3–6 t)."},
    "avstand_stasjonaer_m": {"v": 17.0, "kilde": "Lengste avstand fra kassen til et nabopunkt, for tiden til nær stasjonær tilstand (10 · r²·Sy / 4T)."},
    "cv_leire_m2_aar": {"v": [1.0, 10.0], "kilde": "Lærebokspenn, ingen målinger. Antatt (AN159)."},
    "bunnfase_uker": {"v": [6.0, 10.0], "kilde": "Tiden bunnen av gropa står åpen. Antatt (AN161)."},
    "vann_viskositet_tetthet": {"v": [1.3e-3, 1020.0], "kilde": "Brakkvann ved ca. 10 °C: dynamisk viskositet (Pa·s) og tetthet (kg/m³)."},
    "sedimentering_partikler": {"v": {"fin sand 0,06 mm": [0.06, 2650.0], "grov silt 0,02 mm": [0.02, 2650.0],
                                      "kull og koks 0,06 mm": [0.06, 1400.0]},
                                "kilde": "Kornstørrelse (mm) og korndensitet (kg/m³). Kull og koks ca. 1 300–1 500 (porøse). Antatt (AN162)."},
    "sedimentering_dimensjonerende": {"v": "kull og koks 0,06 mm", "kilde": "PAH sitter på kull- og kokspartiklene (AN163), så sedimenteringen dimensjoneres for dem (kontrollen 2026-12-20)."},
    "sedimentering_rater_l_s": {"v": [10.0, 15.0, 30.0, 50.0], "kilde": "Ratene arealet vises for."},
}


def v(d, k):
    return d[k]["v"]


def wall_flow(k, Lw, e_out, e_pit, zb, L_wall, L_bot):
    """Darcy through a wall (wetted height, path L_wall) and up through a band under it (width L_bot, path L_bot), as in § 5.
    e_* are levels clipped to the pit bottom. Positive = into the pit."""
    d = e_out - e_pit
    wet = 0.5 * (e_out + e_pit) - zb
    return k * Lw * (wet * d / L_wall + d)


def head_for_pump(k, Qp, per, L_wall, L_bot, band):
    a, b = k * per / L_wall, k * per * band / L_bot
    return (-b + math.sqrt(b * b + 4 * a * Qp)) / (2 * a)


def strip_lateral(q, a, B, depth):
    """Lateral pressure on a rigid wall from a strip load q (width B, at distance a from the wall), Boussinesq doubled."""
    if depth <= 0:
        return 0.0
    b1 = math.atan(a / depth)
    b2 = math.atan((a + B) / depth)
    beta = b2 - b1
    alpha = b1 + beta / 2
    return 2 * q / math.pi * (beta - math.sin(beta) * math.cos(2 * alpha))


def sheet_pile(I, zc, toe, q_col=0.0, prop=None):
    """Propped sheet pile, per metre: effective stresses plus water in the fill, total stresses (undrained) in the clay.
    Returns the safety factor on the strength (tan phi and su divided by F) that gives moment equilibrium about the prop,
    and the prop force at that state (kN/m)."""
    gw = v(I, "gamma_w")
    gs, gc = v(I, "gamma_fyll_mettet"), v(I, "gamma_leire_mettet")
    gp, hg = v(I, "gropa"), v(I, "heisgrube")
    su0, su1 = v(I, "su_leire")
    tphi = math.tan(math.radians(v(I, "phi_fyll_grader")))
    h_out, h_in = hg["kasse_topp"], hg["bunn_utgraving"] - v(I, "margin_m")
    ground, bot = gp["bunn"], hg["bunn_utgraving"]
    prop = hg["avstivning_kote"] if prop is None else prop
    col = v(I, "soyler_ved_kassen")
    Bf = col["fundament_m"]
    a = max(col["avstand_senter_til_kasse_m"] - Bf / 2, 0.0)
    dz = 0.01
    zs = np.arange(max(h_out, ground) - dz / 2, toe, -dz)

    def moments(F):
        phi = math.atan(tphi / F)
        Ka, Kp = (1 - math.sin(phi)) / (1 + math.sin(phi)), (1 + math.sin(phi)) / (1 - math.sin(phi))
        Md = Mr = Fd = Fr = 0.0
        for zm in zs:
            su = (su0 + su1 * (zc - zm)) / F
            u_o = gw * max(h_out - zm, 0.0)
            if zm > ground:
                ea = u_o
            elif zm > zc:
                ea = Ka * (gs - gw) * (ground - zm) + u_o
            else:
                sv = gw * max(h_out - ground, 0) + gs * (ground - zc) + gc * (zc - zm)
                ea = max(sv - 2 * su, 0.0)
            if q_col and zm < col["kote_fundament"]:
                ea += strip_lateral(q_col, a, Bf, col["kote_fundament"] - zm)
            ep = 0.0
            if zm < bot:
                if zm > zc:
                    ep = Kp * (gs - gw) * (bot - zm) + gw * max(h_in - zm, 0.0)
                else:
                    ep = gs * max(bot - zc, 0.0) + gc * (min(zc, bot) - zm) + 2 * su
            arm = prop - zm
            Md += ea * dz * arm
            Fd += ea * dz
            Mr += ep * dz * arm
            Fr += ep * dz
        return Md, Mr, Fd, Fr

    lo, hi = 0.2, 10.0
    Md, Mr, _, _ = moments(hi)
    if Mr >= Md:
        F = hi
    else:
        for _ in range(30):
            mid = 0.5 * (lo + hi)
            Md, Mr, _, _ = moments(mid)
            if Mr >= Md:
                lo = mid
            else:
                hi = mid
        F = lo
    _, _, Fd, Fr = moments(F)
    return round(F, 2), round(Fd - Fr, 1)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not TIDE.exists():
        raise SystemExit(f"Mangler Kartverkets prognose: {TIDE}. Hent den med curl-kommandoen i innledningen av beregninger.md.")
    gwin = json.loads((BER / "grunnvann.json").read_text(encoding="utf-8"))
    gwres = json.loads((BER / "grunnvann_resultat.json").read_text(encoding="utf-8"))
    setn = json.loads((BER / "setning.json").read_text(encoding="utf-8"))
    I = INPUTS
    gw = v(I, "gamma_w")
    gs, gu, gc = v(I, "gamma_fyll_mettet"), v(I, "gamma_fyll_umettet"), v(I, "gamma_leire_mettet")
    f = v(I, "faktorer")
    ks = gwin["permeabilitet_m_s"]["v"]
    sys_ = gwin["magasinkoeffisient"]["v"]
    b_aq = gwin["vannfoerende_tykkelse_m"]["v"]
    mg = v(I, "margin_m")
    t_all, sea_all = read_tide(TIDE)
    dt_s = (t_all[1] - t_all[0]) * 3600
    weeks_prog = (t_all[-1] - t_all[0]) / (24 * 7)
    msl = float(np.mean(sea_all))
    res: dict = {"_om": "Resultat av scripts/kjeller_grunnbrudd_nabo.py (beregninger.md § 5). Revidert etter kontrollen 2026-12-20.",
                 "inndata": I}

    nat = {}
    for row in gwres["varianter"]:
        for name, p in row["punkter"].items():
            nat.setdefault(name, []).append(p["min"])
    res["naturlig"] = {"middelvann_prognose": round(msl, 2),
                       "laveste_grunnvann_i_gropa_spenn": {n: [min(x), max(x)] for n, x in nat.items()},
                       "_om": "Laveste grunnvann april–september 2027 i modellen for grunnvannet, over alle varianter."}
    nat_min_highest = max(max(x) for x in nat.values())

    gam_range = I["gamma_fyll_mettet"]["spenn"]
    i_c = {f"{g:g}": round((g - gw) / gw, 2) for g in gam_range}
    i_hyd_r = {f"{g:g}": round(f["HYD_stb"] * (g - gw) / (f["HYD_dst"] * gw), 2) for g in gam_range}
    i_hyd = f["HYD_stb"] * (gs - gw) / (f["HYD_dst"] * gw)
    i_hyd_min = min(i_hyd_r.values())
    i_suff = v(I, "i_kritisk_utvasking")
    floc = v(I, "faktor_lokal_gradient")
    d_pr = v(I, "prisme_dybde_m")
    g_f = v(I, "gamma_filter_neddykket")
    res["gradienter"] = {"i_kritisk": i_c, "i_tillatt_HYD": i_hyd_r, "i_utvasking": i_suff,
                         "_om": "Kritisk gradient γ′/γw og tillatt gradient med faktorene, for romvekt 16, 17 og 19 kN/m³."}

    def ballast(i_loc, gam):
        """Filter layer thickness (m) so that the HYD check holds with prism depth d_pr."""
        need = f["HYD_dst"] * gw * i_loc * d_pr / f["HYD_stb"] - (gam - gw) * d_pr
        return max(need / g_f, 0.0)

    # (a1) main pit pumped: pump-limited head
    gp = v(I, "gropa")
    a1 = []
    for k in v(I, "k_fylling_m_s"):
        for Qp in gp["pumpe_l_s"]:
            h = head_for_pump(k, Qp / 1000, gp["omkrets_m"], gp["L_mur_m"], gp["L_bunn_m"], gp["bredde_bunnsone_m"])
            il = floc * h / gp["L_mur_m"]
            a1.append({"k_m_s": k, "pumpe_l_s": Qp, "hode_maks_m": round(h, 2), "i_lokal": round(il, 2),
                       "utnyttelse_HYD_lokal_romvekt_16": round(il / i_hyd_min, 2),
                       "utnyttelse_utvasking_lokal": round(il / i_suff, 2)})
    dh_pit = i_suff * gp["L_mur_m"] / floc
    res["a1_gropa_lenset"] = {"tillatt_hode_utvasking_uten_filter_m": round(dh_pit, 2),
                              "start_lensing_uten_filter": round(gp["bunn"] - mg + dh_pit, 2),
                              "tillatt_hode_HYD_med_filter_m": round(i_hyd_min * gp["L_mur_m"] / floc, 2),
                              "varianter": a1,
                              "_om": "Største hode pumpa kan holde mot innstrømningen i § 5. Med filter mot murene er grensen grunnbrudd (romvekt 16), ikke utvasking."}

    # (a1b) the open pit filling and emptying through the walls with the tide
    walls, pts = v(I, "vegglengder_m"), v(I, "utenfor_punkt")
    pv = gwin["punkter_v"]["v"]
    edge = v(I, "rand_v")[0]
    L, n = gwin["domene_m"]["v"], gwin["noder"]["v"]
    dx = L / (n - 1)
    spin = int(gwin["innkjoring_doegn"]["v"] * 24 * 3600 / dt_s)
    zb, A = gp["bunn"], gp["areal_m2"]
    a1b = []
    for k, sy in itertools.product(v(I, "k_fylling_m_s"), sys_):
        H = simulate(sea_all, dt_s, k * b_aq / sy, L, n, h0=float(sea_all.mean()))[spin:]
        for shift in (0.0, gwin["vaertillegg_m"]["v"]):
          sea_w = sea_all[spin:] + shift
          out = {w: (sea_w if pts[w] == "sjøen" else H[:, int(round(max(edge - pv[pts[w]], 0.0) / dx))] + shift) for w in walls}
          hp = zb
          m = len(sea_all) - spin
          Cmax = k * sum(walls.values()) * (1 + 2.0 / gp["L_mur_m"])
          nsub = max(1, int(math.ceil(dt_s * Cmax / A / 0.3)))
          hd = dt_s / nsub
          pit = np.empty(m)
          dmax = {w: 0.0 for w in walls}
          qin_max = 0.0
          for j in range(m):
              for _ in range(nsub):
                  ep = max(hp, zb)
                  q = 0.0
                  for w, Lw in walls.items():
                      eo = max(out[w][j], zb)
                      q += wall_flow(k, Lw, eo, ep, zb, gp["L_mur_m"], gp["L_bunn_m"])
                  hp = max(hp + q * hd / A, zb)
              pit[j] = hp
              qin_max = max(qin_max, q)
              for w in walls:
                  dmax[w] = max(dmax[w], max(out[w][j], zb) - max(hp, zb))
          dworst = max(dmax.values())
          il = floc * dworst / gp["L_mur_m"]
          lag = float(np.max(H[:, int(round(max(edge - pv["gropa ved muren"], 0.0) / dx))] + shift - pit))
          i_tr = floc * dworst / v(I, "groefter")["L_min_m"]
          a1b.append({"k_m_s": k, "Sy": sy, "vaertillegg_m": shift, "hode_innover_maks_m": {w: round(x, 2) for w, x in dmax.items()},
                      "i_lokal_maks": round(il, 2), "innstromning_maks_l_s": round(qin_max * 1000),
                      "gropa_henger_etter_muren_maks_m": round(lag, 2),
                      "utnyttelse_utvasking_uten_filter": round(il / i_suff, 2),
                      "utnyttelse_HYD": {g: round(il / x, 2) for g, x in i_hyd_r.items()},
                      "filterlag_for_HYD_romvekt_16_m": round(ballast(il, min(gam_range)), 2),
                      "aapen_groeft_ved_muren": {"i_lokal": round(i_tr, 2), "utnyttelse_HYD": {g: round(i_tr / x, 2) for g, x in i_hyd_r.items()},
                                                 "utnyttelse_utvasking": round(i_tr / i_suff, 2),
                                                 "fylling_kreves_for_HYD_romvekt_16_m": round(ballast(i_tr, min(gam_range)), 2)}})
          print("a1b", k, sy, a1b[-1]["hode_innover_maks_m"], a1b[-1]["i_lokal_maks"])
    res["a1b_gropa_fylles_og_tommes"] = {
        "varianter": a1b,
        "lagring_mot_for_gravingen": round(1.0 / min(sys_), 0),
        "_om": "Gropa uten lensing, som åpent vann (347 m²) koblet til grunnvannet utenfor hver vegg gjennom murene og bunnsonen som i § 5. Grunnvannet utenfor er modellen for grunnvannet med randen ved muren. Hodet innover er grunnvannet utenfor minus vannet i gropa (begge klippet til bunnen). Åpent vann lagrer 1/Sy = 4–10 ganger mer vann per meter enn fyllet gjorde."}

    # (a2) trenches
    gr = v(I, "groefter")
    res["a2_groefter"] = {"bunn": gr["bunn"], "L_min_m": gr["L_min_m"],
                          "tillatt_hode_HYD_m": {g: round(x * gr["L_min_m"] / floc, 2) for g, x in i_hyd_r.items()},
                          "tillatt_hode_utvasking_uten_filter_m": round(i_suff * gr["L_min_m"] / floc, 2),
                          "lensenivaa": round(gr["bunn"] - mg, 2),
                          "start_lensing_uten_filter": round(gr["bunn"] - mg + i_suff * gr["L_min_m"] / floc, 2),
                          "start_lensing_med_filter_romvekt_16": round(gr["bunn"] - mg + i_hyd_min * gr["L_min_m"] / floc, 2)}

    # (a2b) low lift pit (the basis): dug dry like the trenches
    lg = v(I, "lav_grube")
    lg_lev = lg["bunn_utgraving"] - mg
    res["a2b_lav_grube_grunnlaget"] = {
        "bunn": lg["bunn_utgraving"], "lensenivaa": round(lg_lev, 2),
        "tillatt_hode_HYD_m": {g: round(x * lg["L_min_m"] / floc, 2) for g, x in i_hyd_r.items()},
        "tillatt_hode_utvasking_m": round(i_suff * lg["L_min_m"] / floc, 2),
        "start_lensing_under": round(lg_lev + i_suff * lg["L_min_m"] / floc, 2),
        "lensenivaa_over_naturlig_minimum_m": round(lg_lev - nat_min_highest, 2),
        "per_lensing_m3": [round(lg["areal_m2"] * (i_suff * lg["L_min_m"] / floc + mg * sy)) for sy in sys_],
        "_om": "Grunnlaget: lav grube, gravd i tørt ved lavvann. Grensene som for grøftene, men gruben ligger ca. 2,4 m fra langveggen og ikke ved en mur. Bunnen +0,35 er 0,25 m over grøftene for tennene (+0,10), så grøftene er den dypeste gravingen."}

    # (a3) RESERVE: lift pit, tight box
    hg = v(I, "heisgrube")
    zbox = hg["bunn_utgraving"]

    def t_req(h_out, zc):
        fill_unsat = min(mg, zbox - zc)
        G0 = gu * fill_unsat + gs * ((zbox - zc) - fill_unsat)
        num = f["UPL_dst"] * gw * (h_out - zc) - f["UPL_stb"] * G0
        den = f["UPL_stb"] * gc - f["UPL_dst"] * gw
        return max(num / den, 0.0)

    a3 = []
    for name, h_out in v(I, "vann_utenfor").items():
        for zc in v(I, "leire_topp"):
            t = t_req(h_out, zc)
            a3.append({"vann_utenfor": name, "leire_topp": zc, "leire_tykkelse_kreves_m": round(t, 2),
                       "tett_til_kote": round(zc - t, 2)})
    col = v(I, "soyler_ved_kassen")
    toe_rows = []
    for zc in v(I, "leire_topp"):
        t = t_req(hg["kasse_topp"], zc)
        toe = zc - max(v(I, "spunt_min_i_leire_m"), t)
        row = {"leire_topp": zc, "fot_kreves": round(toe, 2), "nalelengde_fra_topp_m": round(hg["kasse_topp"] - toe, 2),
               "FS_styrke_og_stiverkraft_kN_m": {"uten søyler": sheet_pile(I, zc, toe), "uten søyler, nedre ramme": sheet_pile(I, zc, toe, 0.0, hg["nedre_ramme_kote"])}}
        for Q in col["last_kN"]:
            row["FS_styrke_og_stiverkraft_kN_m"][f"søyle {Q:g} kN"] = sheet_pile(I, zc, toe, Q / col["fundament_m"] ** 2)
        toe_fs = toe
        while sheet_pile(I, zc, toe_fs, 0.0, hg["nedre_ramme_kote"])[0] < f["FS_spunt"] and toe_fs > -8.0:
            toe_fs -= 0.1
        row["fot_for_FS_1_5_avlastet_to_rammer"] = round(toe_fs, 1)
        row["nalelengde_for_FS_1_5_m"] = round(hg["kasse_topp"] - toe_fs, 1)
        toe_rows.append(row)
    B, Lb = hg["kasse_bredde_m"], hg["kasse_lengde_m"]
    H_cut = gp["bunn"] - zbox
    Nc = 5.14 * (1 + 0.2 * B / Lb) * (1 + 0.2 * min(H_cut / B, 1.0))
    fs_heave = Nc * v(I, "su_leire")[0] / (gs * H_cut)
    a_col = col["avstand_senter_til_kasse_m"] - col["fundament_m"] / 2
    res["a3_heisgrube_tett"] = {
        "reserve": "Gjelder bare reserven, vanlig grube 1,2 m i spuntkasse (notat_heis.md, valg 1).",
        "loeft_av_proppen": a3, "spuntfot": toe_rows,
        "bunnoppressing_udrenert": {"Nc": round(Nc, 2), "FS": round(fs_heave, 1)},
        "soylefundament_i_paavirkningssonen": {"avstand_kant_fundament_til_spunt_m": round(a_col, 2),
                                               "hoyde_over_bunn_kasse_m": round(col["kote_fundament"] - zbox, 2),
                                               "innenfor_45_grader": bool(a_col < col["kote_fundament"] - zbox)},
        "_om": "Løft: hvor tykk leira må være over et eventuelt vannførende lag. Fot: spunten føres minst 1 m inn i leira og ned til koten løftet krever med vann til toppen av kassen, så et vannførende lag over den koten er stengt ute av spunten. Spunten: avstivet på bunnen av gropa (og med nedre ramme på −0,2), sikkerhet på styrken for momentlikevekt om stiveren, fullt passivt trykk i fyllet og 2su i leira inne, aktivt trykk og vanntrykk ute, med søylelasten som stripelast (Boussinesq, doblet for stiv vegg, per meter, på den sikre siden)."}

    # (a4) box not tight
    a4 = []
    A_box = B * Lb
    for name, h_out in v(I, "vann_utenfor").items():
        dh = h_out - (zbox - mg)
        for toe in hg["spunt_fot"]:
            d_in = zbox - toe
            entry = max(min(h_out, gp["bunn"]), toe)
            L_path = (entry - toe) + d_in
            i_ex = v(I, "faktor_3d_smal_kasse") * dh / L_path
            a4.append({"vann_utenfor": name, "spunt_fot": toe, "hode_m": round(dh, 2), "i_utgang": round(i_ex, 2),
                       "utnyttelse_HYD_romvekt_17": round(i_ex / i_hyd, 2), "utnyttelse_utvasking": round(i_ex / i_suff, 2),
                       "Q_l_s": {f"{k:g}": round(k * i_ex / v(I, "faktor_3d_smal_kasse") * A_box * 1000, 1) for k in ks}})
    res["a4_heisgrube_ikke_tett"] = {"reserve": "Gjelder bare reserven.", "varianter": a4}

    # (a5) the lift pit cast, the main slab not: uplift of the pit alone
    Ao = hg["grube_utvendig_m"][0] * hg["grube_utvendig_m"][1]
    Ai = hg["grube_innvendig_m"][0] * hg["grube_innvendig_m"][1]
    gcon = v(I, "gamma_betong")
    G = gcon * (Ao * hg["betong_bunn_m"] + (Ao - Ai) * (hg["topp_vegger"] - hg["innvendig_bunn"]))
    a5 = []
    for name, h in v(I, "vann_grube_alene").items():
        U = gw * (h - zbox) * Ao
        W_in = gw * Ai * max(h - hg["innvendig_bunn"], 0.0) if h > hg["topp_vegger"] else 0.0
        a5.append({"vann": name, "kote": h, "oppdrift_kN": round(U), "utnyttelse_tom_grube": round(f["UPL_dst"] * U / (f["UPL_stb"] * G), 2),
                   "utnyttelse_fylt_over_toppen": round(f["UPL_dst"] * U / (f["UPL_stb"] * (G + W_in)), 2) if W_in else None})
    h_lim = f["UPL_stb"] * G / (gw * Ao) + zbox
    res["a5_grube_alene"] = {"reserve": "Gjelder bare reserven. Lav grube støpes i ett med plata, så fasen finnes ikke i grunnlaget.", "egenvekt_kN": round(G), "areal_utvendig_m2": round(Ao, 2), "varianter": a5,
                             "tom_grube_holder_til_kote": round(h_lim, 2),
                             "_om": "Gruben støpt, plata ikke. Oppdrift på underkant −0,35 mot egenvekten av bunnen og veggene til +1,00 (faktor 0,9). Står vannet over toppen av veggene, fylles gruben, og vannet inne regnes med. Spunten og friksjon er ikke regnet med."}

    # (b) lowering towards the neighbours
    nb = v(I, "naboer")
    uc, vc = hg["senter_u"], hg["senter_v"]
    r_w = math.sqrt(A_box / math.pi)
    rows_b = []
    dists = {nm: abs(u - uc) for nm, u in nb.items()}
    for edge_b in v(I, "rand_v"):
        d_b = edge_b - vc

        def r_img(r):
            return math.sqrt(r * r + (2 * d_b) ** 2)
        for tag, dh_eff in (("ikke tett, hode mot kassens topp", hg["kasse_topp"] - (zbox - mg)),
                            ("ikke tett, hode mot middelvann", msl - (zbox - mg))):
            frac = {nm: math.log(r_img(r) / r) / math.log(r_img(r_w) / r_w) for nm, r in dists.items()}
            rows_b.append({"tilfelle": tag, "rand_v": edge_b, "hode_i_kassen_m": round(dh_eff, 2),
                           "senking_m": {nm: round(dh_eff * x, 2) for nm, x in frac.items()}})
        for Q in v(I, "lekkasje_tett_kasse_l_s"):
            for k in (ks[0], ks[2]):
                T = k * b_aq
                rows_b.append({"tilfelle": "tett", "rand_v": edge_b, "lekkasje_l_s": Q, "k_m_s": k,
                               "senking_m": {nm: round(Q / 1000 / (2 * math.pi * T) * math.log(r_img(r) / r), 3) for nm, r in dists.items()}})
    rs = v(I, "avstand_stasjonaer_m")
    t_ss = {f"k {k:g}, Sy {sy:g}": round(10 * rs ** 2 * sy / (4 * k * b_aq) / 3600, 1) for k in (ks[0], ks[-1]) for sy in sys_}
    res["b1_heisgrube"] = {"reserve": "Gjelder bare reserven (lensing av spuntkassen i 2–4 uker).", "avstand_fra_senter_kassen_m": {nm: round(r, 1) for nm, r in dists.items()},
                           "avstand_fra_spuntveggen_m": {nm: round(r - B / 2, 1) for nm, r in dists.items()},
                           "varianter": rows_b, "tid_til_stasjonaer_t": t_ss}

    tp = v(I, "lensetid_gropa_t") * 3600
    res["b2_gropa_og_groefter"] = {
        "varianter": [{"k_m_s": k, "Sy": sy, "andel_av_senkingen": {f"{x:g} m": round(float(erfc(x / (2 * math.sqrt(k * b_aq / sy * tp)))), 2)
                                                                     for x in (1.0, 3.0, 10.0, 20.0)}} for k in ks for sy in sys_],
        "laveste_nivaa_ved_lensing": {"gropa": round(gp["bunn"] - mg, 2), "groefter": round(gr["bunn"] - mg, 2)},
        "naturlig_minimum_minst_dypt": round(nat_min_highest, 2)}

    # (b3) settlement at Fjordgata 32 for all cases
    M_fill = setn["fyll"]["M_MPa"]["v"] * 1000
    Ms = sorted(set(setn["leire"]["M_MPa"]["v"] + [setn["leire"]["M_folsomhet_MPa"]["v"]]))
    clay_bottom = setn["leire"]["bunn"]["valgt"]
    key = "Fjordgata 32, ytterside mur"
    b3 = {}
    for row in rows_b:
        tag = "tett" if row["tilfelle"] == "tett" else row["tilfelle"]
        s_gw = max(row["senking_m"][key], 0.0)
        for days, cv, M in itertools.product(v(I, "lensetid_kasse_doegn"), v(I, "cv_leire_m2_aar"), Ms):
            L_eff = min(2 * math.sqrt(cv * days / 365.25 / math.pi), v(I, "leire_topp_setning") - clay_bottom)
            s = gw * s_gw * (L_eff / (M * 1000) + b_aq / M_fill) * 1000
            b3.setdefault(tag, []).append(s)
    lekk = max(v(I, "lekkasje_tett_kasse_l_s"))
    tett_05 = [r for r in rows_b if r["tilfelle"] == "tett" and r["lekkasje_l_s"] <= 0.5]
    s05 = max(r["senking_m"][key] for r in tett_05)
    s05_mm = max(gw * s05 * (min(2 * math.sqrt(cv * d / 365.25 / math.pi), v(I, "leire_topp_setning") - clay_bottom) / (M * 1000) + b_aq / M_fill) * 1000
                 for d, cv, M in itertools.product(v(I, "lensetid_kasse_doegn"), v(I, "cv_leire_m2_aar"), Ms))
    res["b3_setning_naboer"] = {"setning_mm": {t: [round(min(x), 1), round(max(x), 1)] for t, x in b3.items()},
                                "tett_lekkasje_under_0_5_l_s": {"senking_m": s05, "setning_maks_mm": round(s05_mm, 1)},
                                "reserve": "Gjelder bare reserven. I grunnlaget lenses det aldri under det naturlige minimumet, og det blir ingen setning av betydning.", "_om": f"Ved muren mot Fjordgata 32, over begge randene, alle hodetilfellene og lekkasjene opp til {lekk:g} l/s, 2–4 uker, cv 1–10, M 1–5 MPa."}

    # (c) dewatering volumes and settling
    q_sel = gp["pumpe_valgt_l_s"]
    vt = gwin["vaertillegg_m"]["v"]
    start_pit = res["a1_gropa_lenset"]["start_lensing_uten_filter"]
    peaks = (sea_all[1:-1] > sea_all[:-2]) & (sea_all[1:-1] >= sea_all[2:])
    hw = sea_all[1:-1][peaks]
    n_ev, n_ev_w = int(np.sum(hw > start_pit)), int(np.sum(hw + vt > start_pit))
    n_box, n_box_w = int(np.sum(hw > hg["kasse_topp"])), int(np.sum(hw + vt > hg["kasse_topp"]))
    stand = A * (start_pit - zb)
    pore = [A * mg * sy for sy in sys_]
    per_event = [round(stand + pore[0]), round(stand + pore[1] + q_sel / 1000 * 3600)]
    wk = v(I, "bunnfase_uker")
    mu, rho_w = v(I, "vann_viskositet_tetthet")
    sed = {}
    for name, (d_mm, rho_s) in v(I, "sedimentering_partikler").items():
        ws = 9.81 * (rho_s - rho_w) * (d_mm / 1000) ** 2 / (18 * mu)
        sed[name] = {"synkehastighet_m_t": round(ws * 3600, 2),
                     "areal_m2": {f"{q:g} l/s": round(q / 1000 / ws, 1) for q in v(I, "sedimentering_rater_l_s")}}
    dim = v(I, "sedimentering_dimensjonerende")
    ratio = sed["fin sand 0,06 mm"]["synkehastighet_m_t"] / sed["kull og koks 0,06 mm"]["synkehastighet_m_t"]
    box_fill = A_box * (hg["kasse_topp"] - (zbox - mg))
    leak = v(I, "lekkasje_tett_kasse_l_s")
    days = v(I, "lensetid_kasse_doegn")
    res["c_lensevann"] = {
        "fast_ovre_rate_l_s": q_sel,
        "sedimentering": {"partikler": sed, "dimensjonerende": dim, "areal_kreves_m2": sed[dim]["areal_m2"][f"{q_sel:g} l/s"],
                          "kull_synker_langsommere_faktor": round(ratio, 1)},
        "gropa": {"start_lensing_under": start_pit, "per_tomming_m3": per_event,
                  "porevann_under_bunnen_m3": [round(x) for x in pore],
                  "per_uke_snitt": [round(n_ev / weeks_prog, 1), round(n_ev_w / weeks_prog, 1)],
                  "sum_bunnfasen_m3": [round(n_ev / weeks_prog * wk[0] * per_event[0], -2), round(n_ev_w / weeks_prog * wk[1] * per_event[1], -2)],
                  "_om": "Per tømming: vannet under startnivået, porevannet i fyllet over lensenivået (Sy), og høyst én time med den faste raten."},
        "lav_grube": {"per_lensing_m3": res["a2b_lav_grube_grunnlaget"]["per_lensing_m3"]},
        "heisgrube_kasse_reserve": {"forste_tomming_m3": round(box_fill), "fyllinger_over_toppen_per_uke": [round(n_box / weeks_prog, 1), round(n_box_w / weeks_prog, 1)],
                            "lekkasje_sum_m3": [round(leak[0] / 1000 * 86400 * days[0]), round(leak[-1] / 1000 * 86400 * days[-1])],
                            "lekkasjetest_stigning_m_t": {f"{q:g} l/s": round(q / 1000 * 3600 / A_box, 2) for q in leak},
                            "kasse_areal_m2": round(A_box, 1), "_om": "Lekkasjetesten: pumpa stanses, og stigningen i kassen (åpent vann over hele kassens areal) gir lekkasjen. Ny tømming etter hver fylling over toppen gir ca. 18 m³, og regnes ikke som lekkasje."},
    }

    res["sammendrag"] = {
        "lav_grube_start_lensing_under": res["a2b_lav_grube_grunnlaget"]["start_lensing_under"],
        "groefter_start_lensing_under": res["a2_groefter"]["start_lensing_uten_filter"],
        "gropa_fylles_hode_maks_m": [min(max(r["hode_innover_maks_m"].values()) for r in a1b), max(max(r["hode_innover_maks_m"].values()) for r in a1b)],
        "gropa_fylles_utvasking_uten_filter": [min(r["utnyttelse_utvasking_uten_filter"] for r in a1b), max(r["utnyttelse_utvasking_uten_filter"] for r in a1b)],
        "gropa_fylles_HYD_romvekt_16_maks": max(r["utnyttelse_HYD"]["16"] for r in a1b),
        "filterlag_maks_m": {f"vær {sh:g}": max(r["filterlag_for_HYD_romvekt_16_m"] for r in a1b if r["vaertillegg_m"] == sh) for sh in (0.0, gwin["vaertillegg_m"]["v"])},
        "hode_maks_m": {f"vær {sh:g}": max(max(r["hode_innover_maks_m"].values()) for r in a1b if r["vaertillegg_m"] == sh) for sh in (0.0, gwin["vaertillegg_m"]["v"])},
        "aapen_groeft_i_lokal_maks": {f"vær {sh:g}": max(r["aapen_groeft_ved_muren"]["i_lokal"] for r in a1b if r["vaertillegg_m"] == sh) for sh in (0.0, gwin["vaertillegg_m"]["v"])},
        "aapen_groeft_fylling_kreves_m": {f"vær {sh:g}": max(r["aapen_groeft_ved_muren"]["fylling_kreves_for_HYD_romvekt_16_m"] for r in a1b if r["vaertillegg_m"] == sh) for sh in (0.0, gwin["vaertillegg_m"]["v"])},
        "spuntfot": {f"{r['leire_topp']:g}": [r["fot_kreves"], r["nalelengde_fra_topp_m"], r["FS_styrke_og_stiverkraft_kN_m"]] for r in toe_rows},
        "grube_alene": res["a5_grube_alene"]["tom_grube_holder_til_kote"],
        "setning_mm": res["b3_setning_naboer"]["setning_mm"],
        "sedimentering_m2": res["c_lensevann"]["sedimentering"]["areal_kreves_m2"],
    }
    OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res["sammendrag"], ensure_ascii=False, indent=1))
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
