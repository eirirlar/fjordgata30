# /// script
# requires-python = ">=3.10"
# ///
"""
Temporary shoring of the columns during the basement works in Fjordgata 30 (T197.22,
prosjektering/kjeller/beskrivelse/G-02_midlertidig_sikring.md). Revised twice 2026-12-20 after review.

What it computes:
1. Tributary area per column (nearest support on a 0.05 m grid, the walls take what is nearer to them)
   and the column loads in the construction phase (building emptied, construction load, snow).
2. Why separate pads on the bottom of the pit are not used: the pad width the design method needs at
   +0.85 under water without overburden, for the four soil sets in baereevne.json.
3. Needle beams (twin steel beams along each column row) for bands B4, B3 and B2: span, reactions,
   moment, deflection from variable load (construction load and snow, which jacking does not take out)
   and the HEB size needed. The south pad stands on undisturbed ground, computed submerged.
4. Cantilever beams anchored down into a cast slab for axis 8 (band B1, from the slab in B2) and for
   axis 9 (the berm in front of the south wall, from the slab in B1).
5. The props: force, length and buckling capacity of CHS props.
6. Old foundations that still carry while the neighbouring band is dug: within a 1:1 line from the
   bottom of the nearest shear-key trench or cut by the band edge.
7. (Review round 2) The tie-down of the cantilevers: cast-in anchors (steel and concrete cone), the slabs
   between fulcrum and anchor as a rigid strip on soil without tension (uplift under water, bearing,
   with and without the construction joints acting, and what the joints must transfer), the slab edge
   over an open trench, the end-plate splice moment, and why B3 cannot be cantilevered from B4.
8. (Review round 2) The south edge of B1 while B1 is open: soldiers with planks, propped by struts to the
   slab edge of B2 and embedded below the bottom (earth and water pressure, surcharge and the old
   foundations of axis 9 behind).

Inputs with sources are in the INPUT dictionary below and in the files it points to. They are repeated
in the result. Results: prosjektering/kjeller/beregninger/oppstempling.json

Run from the project root: uv run scripts/kjeller_oppstempling.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kjeller_baereevne import bearing  # noqa: E402

ROOT = Path("prosjektering/kjeller")
OUT = ROOT / "beregninger/oppstempling.json"

INPUT = {
    "files": {
        "columns": "prosjektering/kjeller/tegninger/tegninger_grunnlag.json (soyle_id, tenner)",
        "loads": "prosjektering/kjeller/beregninger/laster_resultat.json (kjeller.for_egenvekt_kPa)",
        "soil": "prosjektering/kjeller/beregninger/baereevne.json (sett, materialkoeffisient)",
        "foundations": "prosjektering/kjeller/beregninger/soyler_maal_resultat.json (maalte: plan_m, bunn)",
    },
    "loads": {
        "construction_load_kPa": {"v": 2.0, "kilde": "AN164 og kontraktskravet i G-02: høyst 1,0 kPa i høyst to etasjer samtidig, ingen lagring. Bygget er tømt (soyler_lastvei_resultat.json, byggefase_tomt_bygg)."},
        "snow_kPa": {"v": 2.8, "kilde": "Beregninger § 2 (RIB 10.02.2026). Tatt med fordi arbeidet kan gli inn i vinteren."},
        "psi0": {"v": {"construction": 1.0, "snow": 0.7}, "kilde": "NS-EN 1990 tabell NA.A1(1) (snø) og byggeplasslast med ψ0 = 1,0 (K195, AN164)"},
        "factors": {"v": {"G_610a": 1.35, "G_610b": 1.2, "Q": 1.5}, "kilde": "NS-EN 1990 NA, likning 6.10a og 6.10b (K195)"},
        "jack_window": {"v": 1.15, "kilde": "G-02: jekkraften per søyle stanses ved 1,15 × beregnet egenvekt, og beregnet egenvekt settes til minst min_jack_kN"},
        "min_jack_kN": {"v": 20.0, "kilde": "G-02: minstelast for søyler med lite eller intet beregnet lastareal (langs murlinja og i veggene)"},
    },
    "geometry": {
        "walls": {"v": {"south_v": 0.45, "west_u": 0.30, "east_u": 17.35, "quay_wall_inner_v": 19.45},
                  "kilde": "G-01 (graveavgrensning), notat_natursteinsmur.md (tverrmuren v 19,45–21,6)"},
        "extension": {"v": {"u": [12.09, 17.35], "v": [19.45, 23.92]}, "kilde": "tegninger_grunnlag.json, utvidelse_vegger (innsiden av veggene i E–G)"},
        "levels": {"v": {"underside_beams": 4.10, "slab_top": 1.70, "pit_bottom": 0.85, "ground_today": 1.60,
                         "teeth_bottom": 0.10, "quay_wall_top": 2.90},
                   "kilde": "AN1 (underkant bjelker), E-25 (gulv), G-01 (bunn grop), notat_gravedybde_koter.md (dagens nivå +1,60 fra v ca. 3–4), K-103 (tennene til +0,10), beregninger § 4 (murtopp)"},
        "band_rule": {"v": "Sørkanten av et felt ligger 1,0–1,535 m sør for senteret av den sørligste tanna i feltet (valgt 1,30 m). Da står grøfta minst ca. 1,75 m fra putene, og neste tann ligger helt i neste felt.",
                      "kilde": "G-02, revidert etter kontrollen 2026-12-20"},
        "bands": {"v": [
            {"id": "B4", "v": [16.70, 19.45], "north_support": "quay_wall_top", "north_v": 20.05},
            {"id": "B3", "v": [13.13, 16.70], "north_support": "slab_B4", "north_v": 17.20},
        ], "kilde": "G-02: B4 og B3 bæres av bjelker på to opplegg med pute i sør. B4 har bare toppen av tverrmuren i nord. B3 kan ikke krage ut fra B4, fordi B4 er for smal og lett til å ta strekkforankringene (ca. 1 200 kN mot ca. 820 kN egenvekt). Grensene etter band_rule (tann 18,00 og 14,43)."},
        "cantilevers": {"v": [
            {"id": "B2", "v": [7.775, 13.13], "slab": "B3", "fulcrum_v": 13.53, "anchor_v": 17.30, "anchor_slab": "B4",
             "trench_north_edge_v": 12.895, "chain": ["B3", "B4"], "slab_cols": ["B3", "B4"]},
            {"id": "B1", "v": [5.76, 7.775], "slab": "B2", "fulcrum_v": 8.175, "anchor_v": 11.675, "anchor_slab": "B2",
             "trench_north_edge_v": 7.54, "chain": ["B2"], "slab_cols": ["B2"]},
            {"id": "Bermen (akse 9)", "v": [0.45, 5.76], "slab": "B1", "fulcrum_v": 6.16, "anchor_v": 9.66, "anchor_slab": "B2",
             "trench_north_edge_v": 5.755, "chain": ["B1", "B2"], "slab_cols": ["B1", "B2"]},
        ], "kilde": "G-02: grensene etter band_rule (tann 14,43 og 9,075, og nordkanten av tann 3). Vippepunktet 0,4 m inn på plata i forrige felt. "
                    "Forankringen i B2 er flyttet fra v 17,03 til 17,30, 0,6 m inn i B4 fra skjøten mot B3 (kontrollen, runde 2). B1 og bermen: 3,5 m bak vippepunktet, "
                    "minst 1,4 m fra en skjøt. trench_north_edge_v er nordkanten av den nærmeste tanngrøfta sør for plata med vippepunktene (tann 12,645, 7,29 og 5,505)."},
        "band_slabs": {"v": {"B1": [5.76, 7.775], "B2": [7.775, 13.13], "B3": [13.13, 16.70], "B4": [16.70, 19.45]},
                       "kilde": "G-02, «Feltene». Søylene med ny fot på plata i feltet regnes med (v inntil 19,45)."},
        "pad_edge_clearance_m": {"v": 0.75, "kilde": "G-02: puta står utenfor linja 1:1 fra bunnen av den forbaute feltkanten (0,75 m høy)"},
        "foundation_clearance_m": {"v": 0.5, "kilde": "G-02: en pute står minst 0,5 m fra kanten av et gammelt fundament som fortsatt bærer"},
        "min_pad_window_m": {"v": 0.8, "kilde": "Skjønn: smaleste pute på tvers av bjelken"},
        "max_pad_length_m": {"v": 3.0, "kilde": "Skjønn: lengste pute langs søylerekka (på tvers av bjelken)"},
        "unmeasured_foundation": {"v": {"plan_m": 0.76, "bunn": 0.70}, "kilde": "soyler_maal_resultat.json, ikke_maalt_estimat (plan 0,58 m², bunn ca. +0,6–1,0)"},
        "crosshead_jack_shims_m": {"v": 0.20, "kilde": "G-02: tverrstykke, flatjekk eller lastcelle og kiler mellom bjelken og drageren"},
        "pad_thickness_m": {"v": 0.15, "kilde": "Skjønn: puta av betong eller stålplate med treunderlag"},
        "tooth_half_width_m": {"v": 0.25, "kilde": "K-103, tennene 0,5 m brede"},
    },
    "steel": {
        "fy_MPa": {"v": 355, "kilde": "S355"},
        "gamma_M0": {"v": 1.05, "kilde": "NS-EN 1993-1-1 NA (K196)"},
        "gamma_M1": {"v": 1.05, "kilde": "NS-EN 1993-1-1 NA (K196)"},
        "E_MPa": {"v": 210000, "kilde": "NS-EN 1993-1-1 (K196)"},
        "chi_LT": {"v": 0.8, "kilde": "Skjønn: overflensen ligger an mot tverrstykkene og drageren, men er ikke holdt sammenhengende"},
        "variable_deflection_limit_mm": {"v": 7.0, "kilde": "G-02: nedbøyning fra byggeplasslast og snø høyst 1/500 av avstanden mellom søylene langs drageren (ca. 3,5 m, 7 mm). Egenvekten tas ut ved jekking. Overvåkingen måles mot forventet nedbøyning for lasten som står på."},
        "uneven_share": {"v": 0.6, "kilde": "Skjønn: hver av de to bjelkene i et par regnes for 60 % av lasten"},
        "prop_buckling_alpha": {"v": 0.49, "kilde": "NS-EN 1993-1-1 kurve c, valgt for stempel med skrujekk og løse ender"},
        "max_piece_m": {"v": 4.5, "kilde": "G-02: bjelkene leveres i deler på høyst ca. 4,5 m (tilkomståpningen)"},
    },
    "slab": {
        "t_m": {"v": 0.70, "kilde": "P-01 (B: plate 0,70 m)"},
        "d_m": {"v": 0.62, "kilde": "Skjønn: 0,70 m minus dekning og halve armeringen (AN188)"},
        "width_m": {"v": 17.05, "kilde": "G-01: u 0,30–17,35"},
        "gamma_c": {"v": 25.0, "kilde": "Armert betong"},
        "gamma_w": {"v": 10.0, "kilde": "Sjøvann avrundet"},
        "xps_m": {"v": 0.05, "kilde": "P-01: XPS 500, 50 mm, gir oppdrift når gropa er fylt"},
        "factors": {"v": {"stb": 0.9, "geo": 1.35}, "kilde": "NS-EN 1990 NA, EQU (gunstig egenvekt 0,9) og STR/GEO (1,35) (K195)"},
        "soil_lost_below_slab": {"v": "Jorda under plata regnes ikke som bærende innenfor linja 1:1 fra bunnen av en åpen tanngrøft (0,75 m dyp, +0,85 til +0,10)",
                                 "kilde": "G-02, regelen om 1:1 (AN189)"},
    },
    "concrete": {
        "fck_MPa": {"v": 30.0, "kilde": "AN168: plata brukes først ved 30 MPa målt med modenhet eller terninger. Regnet som fck (AN188)."},
        "fyk_MPa": {"v": 500.0, "kilde": "B500NC"},
        "gamma_c": {"v": 1.5, "kilde": "NS-EN 1992-1-1 NA (AN188)"},
        "gamma_s": {"v": 1.15, "kilde": "NS-EN 1992-1-1 NA (AN188)"},
        "plate_load_width_m": {"v": 0.6, "kilde": "G-02: lastfordelingsplate ca. 0,6 × 0,6 m under vippepunktet"},
    },
    "anchor": {
        "type": {"v": "Innstøpt ankerstag: gjengestang 8.8 med ankerplate 150 × 150 × 20 mm på underkantarmeringen, skjøtehylse i plastkonus ca. 0,1 m under overflaten, svellering på stagets midte. "
                      "Stanga over plata skrus i hylsa når bjelken settes, og skrus ut etterpå. Konusen støpes igjen med svellende mørtel. Ingenting bores.",
                 "kilde": "Valgt 2026-12-20 etter kontrollen, runde 2 (AN186). Limte stag er forkastet: godkjenningene krever ofte eldre betong enn de 5–7 døgnene 30 MPa tar, og hullene går inn i den vanntette plata."},
        "h_ef_m": {"v": 0.55, "kilde": "Skjønn: ankerplata på underkantarmeringen i plate 0,70 m (AN186)"},
        "pair_spacing_m": {"v": 0.5, "kilde": "Skjønn: senteravstand mellom de to bjelkene i et par (én på hver side av søylen)"},
        "min_edge_m": {"v": 0.6, "kilde": "Kontrollen, runde 2: minst ca. 0,6 m fra en skjøt"},
        "k_cr": {"v": 8.9, "kilde": "NS-EN 1992-4, betongkjegle for innstøpt anker i opprisset betong (AN188)"},
        "gamma_Mc": {"v": 1.5, "kilde": "NS-EN 1992-4 (AN188)"},
        "bolts": {"v": [["M24", 353], ["M27", 459], ["M30", 561], ["M36", 817]], "kilde": "Spenningsareal mm², standard tabell"},
        "fub_MPa": {"v": 800, "kilde": "Fasthetsklasse 8.8"},
        "gamma_M2": {"v": 1.25, "kilde": "NS-EN 1993-1-8 NA (K196)"},
    },
    "edge_shoring": {
        "face_v": {"v": 5.76, "kilde": "G-02: sørkanten av B1"},
        "z_top_design": {"v": 2.15, "kilde": "Skjønn, øvre grense: bermtoppen (notat_natursteinsmur.md). Forventet terreng ved kanten er ca. +1,60 (notat_gravedybde_koter.md: +1,60 fra v ca. 3–4), som gir 0,75 m (AN187)."},
        "z_top_expected": {"v": 1.60, "kilde": "notat_gravedybde_koter.md"},
        "z_bottom": {"v": 0.85, "kilde": "G-01 (bunn grop)"},
        "z_prop": {"v": 1.15, "kilde": "Valgt: stiveren står i nedre del av plata i B1, over underkantarmeringen og 0,2 m under fugeblikket (+1,35) i skjøten mot B2, så den ikke trenger utsparing for blikket"},
        "z_water_behind": {"v": 1.35, "kilde": "Skjønn: lensing starter ved ca. +0,96 (beregninger § 5), med ca. 0,4 m etterslep i fyllet bak kanten (AN187). Gropa lenset til +0,85."},
        "surcharge_kPa": {"v": 20.0, "kilde": "AN112: 20 kPa på bermen i byggefasen"},
        "gamma_moist": {"v": 18.0, "kilde": "Skjønn: fyll over grunnvannet (AN187)"},
        "soldier_spacing_m": {"v": 1.4, "kilde": "Skjønn: stendere c/c 1,4 m"},
        "soldier_width_m": {"v": 0.16, "kilde": "HEB 160, flensbredde"},
        "passive_width_factor": {"v": 3.0, "kilde": "Skjønn: passivt trykk under bunnen virker på ca. 3 × flensbredden (vanlig for stendere), høyst c/c"},
        "embedment_factor": {"v": 1.2, "kilde": "Skjønn: innbindingen økes 20 % over likevektsdybden (fri jordstøtte)"},
        "z_toe_max": {"v": 0.05, "kilde": "Valgt: stenderne går ned under bunnen av grøfta for tann 3 (+0,10), så de kan holde planker på grøftesiden mot B1 i fase 5"},
        "strut_length_m": {"v": 1.75, "kilde": "B1 2,015 m minus stender og lastfordelingsplate"},
        "timber_fmd_MPa": {"v": 13.4, "kilde": "C24, kmod 0,7 (kortvarig, klimaklasse 3), γM 1,25 (AN187)"},
        "foundation_load_level": {"v": "bunnen av de gamle fundamentene i akse 9 (+2,2–2,3, soyler_maal_resultat.json)", "kilde": "soyler_maal_resultat.json"},
        "point_load_method": {"v": "Terzaghi (Boussinesq for stiv vegg): σh = 1,77 Q/H² · m²n²/(m²+n²)³ for m > 0,4, fordelt langs veggen med cos²(1,1θ)",
                              "kilde": "Standard metode for punktlast bak avstivet vegg (AN187)"},
    },
}

HEB = [  # name, Wpl_y cm3, I_y cm4, kg/m, h mm (standard tables)
    ("HEB 160", 354, 2492, 42.6, 160), ("HEB 180", 481, 3831, 51.2, 180), ("HEB 200", 643, 5696, 61.3, 200),
    ("HEB 220", 827, 8091, 71.5, 220), ("HEB 240", 1053, 11260, 83.2, 240), ("HEB 260", 1283, 14920, 93.0, 260),
    ("HEB 280", 1534, 19270, 103.0, 280), ("HEB 300", 1869, 25170, 117.0, 300), ("HEB 320", 2149, 30820, 127.0, 320),
    ("HEB 340", 2408, 36660, 134.0, 340), ("HEB 360", 2683, 43190, 142.0, 360), ("HEB 400", 3232, 57680, 155.0, 400),
    ("HEB 450", 3982, 79890, 171.0, 450), ("HEB 500", 4815, 107200, 187.0, 500),
]
CHS = [(88.9, 5.0), (114.3, 6.3), (139.7, 8.0), (168.3, 8.0)]
ROWS = {"B": 2.29, "C": 5.58, "D": 9.07, "E": 12.2, "F": 14.6}


def v(x):
    return x["v"] if isinstance(x, dict) and "v" in x else x


def load_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def tributary(cols, geo):
    """Nearest-support areas on a 0.05 m grid: kjeller rectangle plus the extension, walls as sinks."""
    w, ext, h = v(geo["walls"]), v(geo["extension"]), 0.05
    area = {c["id"]: 0.0 for c in cols}
    wall_area = 0.0
    nu = int((w["east_u"] - w["west_u"]) / h)
    nv = int((ext["v"][1] - w["south_v"]) / h)
    for i in range(nu):
        uu = w["west_u"] + (i + 0.5) * h
        for j in range(nv):
            vv = w["south_v"] + (j + 0.5) * h
            in_main = vv < w["quay_wall_inner_v"]
            in_ext = ext["u"][0] <= uu <= ext["u"][1] and vv <= ext["v"][1]
            if not (in_main or in_ext):
                continue
            dw = [uu - w["west_u"], w["east_u"] - uu]
            if in_main:
                dw += [vv - w["south_v"]]
                if not (ext["u"][0] <= uu <= ext["u"][1]):
                    dw += [w["quay_wall_inner_v"] - vv]
            else:
                dw += [uu - ext["u"][0], ext["v"][1] - vv]
            best, bid = min((math.hypot(c["u"] - uu, c["v"] - vv), c["id"]) for c in cols)
            if best <= min(dw):
                area[bid] += h * h
            else:
                wall_area += h * h
    return area, wall_area


def column_loads(area, g, q, s):
    f, psi = v(INPUT["loads"]["factors"]), v(INPUT["loads"]["psi0"])
    G, Q, S = g * area, q * area, s * area
    combos = {
        "6.10a": f["G_610a"] * G + f["Q"] * psi["construction"] * Q + f["Q"] * psi["snow"] * S,
        "6.10b_Q": f["G_610b"] * G + f["Q"] * Q + f["Q"] * psi["snow"] * S,
        "6.10b_S": f["G_610b"] * G + f["Q"] * S + f["Q"] * psi["construction"] * Q,
    }
    gj = max(G, v(INPUT["loads"]["min_jack_kN"]))
    return {"G_k": G, "Q_k": Q, "S_k": S, "char": G + Q + S, "var": Q + S, "Ed": max(combos.values()),
            "Ed_combo": max(combos, key=combos.get), "jekk_maal_kN": gj,
            "jekk_stopp_kN": gj * v(INPUT["loads"]["jack_window"])}


def pad_size(force_kN, soil, gm, a_div, window, max_len):
    """Rectangle: width across the beam limited by the window, bearing from the short side (strip, conservative)."""
    sq = square_pad(force_kN, soil, gm, a_div) or max_len
    b = min(window, max_len, max(sq, 0.8))
    L = b
    while L <= max_len + 1e-9:
        bs = min(b, L)
        cap = bearing(soil["friksjonsvinkel"], soil["attraksjon_kPa"], soil["gamma_eff_kN_m3"], bs, 0.0, gm, a_div) * b * L
        if cap >= force_kN:
            return [round(b, 2), round(L, 2)], round(force_kN / (b * L), 1), round(cap, 1)
        L += 0.05
    return None, None, None


def square_pad(force_kN, soil, gm, a_div):
    B = 0.2
    while B < 6.0:
        if bearing(soil["friksjonsvinkel"], soil["attraksjon_kPa"], soil["gamma_eff_kN_m3"], B, 0.0, gm, a_div) * B * B >= force_kN:
            return round(B, 2)
        B += 0.01
    return None


def design_simple(L, pts, steel):
    """Simply supported twin beam. pts: (x, Ed, var) per column. Returns per-beam results for the first HEB that holds."""
    share, fy, gM0, E = v(steel["uneven_share"]), v(steel["fy_MPa"]), v(steel["gamma_M0"]), v(steel["E_MPa"])
    chi, dlim = v(steel["chi_LT"]), v(steel["variable_deflection_limit_mm"]) / 1000
    for name, wpl, iy, kg, hmm in HEB:
        sw = kg * 9.81 / 1000
        P = [(x, Ed * share, var * share) for x, Ed, var in pts]
        Rb = sum(p * x for x, p, _ in P) / L + 1.35 * sw * L / 2
        Ra = sum(p for _, p, _ in P) + 1.35 * sw * L - Rb
        n = 400
        M = max(Ra * (L * k / n) - 1.35 * sw * (L * k / n) ** 2 / 2 - sum(p * (L * k / n - x) for x, p, _ in P if x < L * k / n)
                for k in range(n + 1))
        MRd = chi * wpl * 1e-6 * fy * 1e3 / gM0
        EI = E * 1e3 * iy * 1e-8
        dvar = 0.0
        for k in range(1, n):
            x = L * k / n
            d = 0.0
            for xp, _, pv in P:
                a, b = xp, L - xp
                if x <= a:
                    d += pv * b * x * (L * L - b * b - x * x) / (6 * L)
                else:
                    d += pv * a * (L - x) * (L * L - a * a - (L - x) ** 2) / (6 * L)
            dvar = max(dvar, d / EI)
        dsw = 5 * sw * L ** 4 / (384 * EI)
        if M <= MRd and dvar <= dlim:
            return {"profil": f"2 × {name}", "h_mm": hmm, "MEd_kNm_per_bjelke": round(M, 1), "MRd_kNm": round(MRd, 1),
                    "utnyttelse": round(M / MRd, 2), "nedboyning_variabel_mm": round(dvar * 1000, 1),
                    "nedboyning_egenvekt_bjelke_mm": round(dsw * 1000, 1), "vekt_kg_per_bjelke": round(kg * L),
                    "R_sor_Ed_kN_par": round(Ra / share, 1), "R_nord_Ed_kN_par": round(Rb / share, 1)}
    return None


def design_cantilever(b, pts, steel):
    """Twin beam over a fulcrum on a cast slab, tied down at distance b behind it. pts: (a beyond fulcrum, Ed, var)."""
    share, fy, gM0, E = v(steel["uneven_share"]), v(steel["fy_MPa"]), v(steel["gamma_M0"]), v(steel["E_MPa"])
    chi, dlim = v(steel["chi_LT"]), v(steel["variable_deflection_limit_mm"]) / 1000
    amax = max(a for a, _, _ in pts) + 0.3
    for name, wpl, iy, kg, hmm in HEB:
        sw = kg * 9.81 / 1000
        P = [(a, Ed * share, var * share) for a, Ed, var in pts]
        M = sum(p * a for a, p, _ in P) + 1.35 * sw * amax ** 2 / 2
        MRd = chi * wpl * 1e-6 * fy * 1e3 / gM0
        EI = E * 1e3 * iy * 1e-8
        dvar = max(sum(pv * min(a, ai) ** 2 * (3 * max(a, ai) - min(a, ai)) / 6 / EI + pv * a * b * ai / (3 * EI)
                       for a, _, pv in P) for ai, _, _ in P)
        if M <= MRd and dvar <= dlim:
            tie = (sum(p * a for a, p, _ in P) + 1.35 * sw * amax ** 2 / 2) / b / share
            return {"profil": f"2 × {name}", "h_mm": hmm, "MEd_kNm_per_bjelke": round(M, 1), "MRd_kNm": round(MRd, 1),
                    "utnyttelse": round(M / MRd, 2), "nedboyning_variabel_mm": round(dvar * 1000, 1),
                    "lengde_m": round(amax + b + 0.3, 2), "vekt_kg_per_bjelke": round(kg * (amax + b + 0.3)),
                    "vippepunkt_Ed_kN_par": round(sum(p for _, p, _ in P) / share + tie, 1),
                    "strekkforankring_Ed_kN_par": round(tie, 1)}
    return None


def prop_check(force, length, steel):
    fy, g1, E, alpha = v(steel["fy_MPa"]), v(steel["gamma_M1"]), v(steel["E_MPa"]), v(steel["prop_buckling_alpha"])
    out = []
    for D, t in CHS:
        A = math.pi * (D * D - (D - 2 * t) ** 2) / 4
        I = math.pi * (D ** 4 - (D - 2 * t) ** 4) / 64
        lam = length * 1000 / math.sqrt(I / A) / (math.pi * math.sqrt(E / fy))
        phi = 0.5 * (1 + alpha * (lam - 0.2) + lam * lam)
        chi = min(1.0, 1 / (phi + math.sqrt(phi * phi - lam * lam)))
        N = chi * A * fy / g1 / 1000
        out.append({"profil": f"CHS {D}×{t}", "NbRd_kN": round(N), "utnyttelse": round(force / N, 2)})
    return out


def concrete_props():
    """Minimum reinforcement and the resistances it gives per metre (top and bottom), NS-EN 1992-1-1 standard formulas (AN188)."""
    c, s = INPUT["concrete"], INPUT["slab"]
    fck, fyk, gc, gs, d = v(c["fck_MPa"]), v(c["fyk_MPa"]), v(c["gamma_c"]), v(c["gamma_s"]), v(s["d_m"]) * 1000
    fctm = 0.30 * fck ** (2 / 3)
    as_min = max(0.26 * fctm / fyk, 0.0013) * 1000 * d  # mm2/m
    k = min(2.0, 1 + math.sqrt(200 / d))
    v_min = 0.035 * k ** 1.5 * math.sqrt(fck)
    rho = as_min / (1000 * d)
    v_rdc = max(0.18 / gc * k * (100 * rho * fck) ** (1 / 3), v_min)
    m_rd = as_min * fyk / gs * 0.9 * d / 1e6  # kNm/m
    return {"fck_MPa": fck, "fctm_MPa": round(fctm, 2), "As_min_mm2_per_m": round(as_min), "MRd_As_min_kNm_per_m": round(m_rd),
            "vRdc_MPa": round(v_rdc, 3), "VRdc_kN_per_m": round(v_rdc * d), "d_mm": d, "fyd": fyk / gs}


def slab_chain(x0, x1, xs, w, loads, joints, width, dx=0.005):
    """Rigid slab strip along v (whole width) on soil without tension from xs to x1.
    w: self weight kN/m along v, loads: (x, F) with F > 0 downwards. Linear soil pressure.
    Returns the resultant, whether it lies on the support, contact, average pressure on B' and the
    shear and moment per metre width at the joints and the largest moment per metre."""
    L = x1 - x0
    R = sum(F for _, F in loads) + w * L
    out = {"R_kN": round(R, 1)}
    if R <= 0:
        return {**out, "holder": False, "grunn": "løfter (resultanten oppover)"}
    xr = (sum(F * x for x, F in loads) + w * L * (x0 + x1) / 2) / R
    out["x_R"] = round(xr, 2)
    Ls = x1 - xs
    if not (xs < xr < x1):
        return {**out, "holder": False, "grunn": "velter (resultanten utenfor jorda som bærer)"}
    mid = (xs + x1) / 2
    e = xr - mid
    if abs(e) <= Ls / 6:
        contact = Ls

        def p(x):
            return R / Ls + 12 * R * e * (x - mid) / Ls ** 3 if xs <= x <= x1 else 0.0
    elif e < 0:
        contact = 3 * (xr - xs)
        pm = 2 * R / contact

        def p(x):
            return pm * (1 - (x - xs) / contact) if xs <= x <= xs + contact else 0.0
    else:
        contact = 3 * (x1 - xr)
        pm = 2 * R / contact

        def p(x):
            return pm * (1 - (x1 - x) / contact) if x1 - contact <= x <= x1 else 0.0
    n = int(round(L / dx))
    Vx, Mx, V, M = [], [], 0.0, 0.0
    pl = sorted(loads)
    i = 0
    for k in range(n):
        x = x0 + (k + 0.5) * dx
        while i < len(pl) and pl[i][0] <= x:
            V += pl[i][1]
            i += 1
        V += (w - p(x)) * dx
        M += V * dx
        Vx.append(V)
        Mx.append(M)
    jt = {}
    for xj in joints:
        kk = min(n - 1, max(0, int((xj - x0) / dx)))
        jt[f"{xj:.3f}"] = {"V_kN_per_m": round(abs(Vx[kk]) / width, 1), "M_kNm_per_m": round(abs(Mx[kk]) / width, 1)}
    Bp = Ls - 2 * abs(e)
    return {**out, "holder": True, "kontakt_m": round(contact, 2), "stottelengde_m": round(Ls, 2),
            "B_eff_m": round(Bp, 2), "q_eff_kPa": round(R / (Bp * width), 1),
            "M_maks_kNm_per_m": round(max(abs(m) for m in Mx) / width, 1), "skjot": jt,
            "kontroll_likevekt_kNm": round(Mx[-1], 1)}


def anchor_check(T_pair, edge_m):
    """Cast-in headed anchors, two per beam pair: steel and concrete cone (NS-EN 1992-4 standard formulas, AN188)."""
    a, fck = INPUT["anchor"], v(INPUT["concrete"]["fck_MPa"])
    share = v(INPUT["steel"]["uneven_share"])
    hef, s, kcr, gMc = v(a["h_ef_m"]) * 1000, v(a["pair_spacing_m"]) * 1000, v(a["k_cr"]), v(a["gamma_Mc"])
    n_bar = share * T_pair
    bolt = None
    for name, As in v(a["bolts"]):
        nrd = 0.9 * v(a["fub_MPa"]) * As / v(a["gamma_M2"]) / 1000
        if n_bar <= 0.8 * nrd:
            bolt = {"stag": f"{name} 8.8", "NRd_kN": round(nrd), "N_Ed_kN": round(n_bar, 1), "utnyttelse": round(n_bar / nrd, 2)}
            break
    scr = 3 * hef
    c = edge_m * 1000
    A0 = scr ** 2
    A = (min(c, 1.5 * hef) + 1.5 * hef) * (scr + min(s, scr))
    psi_s = min(1.0, 0.7 + 0.3 * c / (1.5 * hef))
    n0 = kcr * math.sqrt(fck) * hef ** 1.5 / 1000
    nrd_c = n0 * A / A0 * psi_s / gMc
    return {"stag_per_bjelke": bolt, "T_Ed_kN_par": round(T_pair, 1), "kantavstand_m": edge_m,
            "betongkjegle_NRd_kN_par": round(nrd_c), "utnyttelse_kjegle": round(T_pair / nrd_c, 2),
            "fck_som_trengs_MPa": round(fck * (T_pair / nrd_c) ** 2, 1)}


def edge_over_trench(F, e, cp):
    """Slab edge with the fulcrum inside the 1:1 zone of an open trench: cantilever from the 1:1 line."""
    s, b0 = INPUT["slab"], v(INPUT["concrete"]["plate_load_width_m"])
    d = cp["d_mm"] / 1000
    if e <= 0:
        return {"utkraging_til_vippepunkt_m": round(e, 2), "merknad": "vippepunktet står utenfor sonen"}
    beff = b0 + 2 * e
    w = v(s["gamma_c"]) * v(s["t_m"]) * v(s["factors"])["geo"]
    M = F * e + w * beff * e ** 2 / 2
    m = M / beff
    as_req = m * 1e6 / (0.9 * cp["d_mm"] * cp["fyd"])
    av = max(e, 0.5 * d)
    beta = min(1.0, av / (2 * d))
    v_ed = beta * F / (beff * d) / 1000
    return {"utkraging_til_vippepunkt_m": round(e, 2), "b_eff_m": round(beff, 2), "M_kNm_per_m": round(m, 1),
            "As_trengs_mm2_per_m": round(as_req), "As_min_mm2_per_m": cp["As_min_mm2_per_m"],
            "skjaer_MPa": round(v_ed, 3), "vRdc_MPa": cp["vRdc_MPa"], "holder": bool(as_req <= cp["As_min_mm2_per_m"] and v_ed <= cp["vRdc_MPa"])}


def terzaghi_point(Q, x, H, z, y):
    """Horizontal pressure on a rigid wall from a point load Q at distance x behind it, depth z below the load, offset y along the wall."""
    m, n = x / H, z / H
    if m > 0.4:
        s0 = 1.77 * Q / H ** 2 * m * m * n * n / (m * m + n * n) ** 3
    else:
        s0 = 0.28 * Q / H ** 2 * n * n / (0.16 + n * n) ** 3
    th = math.atan2(abs(y), x)
    return s0 * math.cos(1.1 * th) ** 2 if 1.1 * th < math.pi / 2 else 0.0


def edge_shoring(z_top, found, steel, soil, gm):
    """Soldier piles with planks at the south edge of B1, propped at z_prop by a strut to the slab edge of B2,
    toe embedded below the bottom (free earth support). found: (u, x behind face, z_load, Q_Ed)."""
    sh = INPUT["edge_shoring"]
    phik = soil["friksjonsvinkel"]
    phid = math.atan(math.tan(math.radians(phik)) / gm)
    K0 = 1 - math.sin(math.radians(phik))
    Kp = (1 + math.sin(phid)) / (1 - math.sin(phid))
    g1, g2, gw = v(sh["gamma_moist"]), soil["gamma_eff_kN_m3"], 10.0
    zb, zp, zw, q = v(sh["z_bottom"]), v(sh["z_prop"]), v(sh["z_water_behind"]), v(sh["surcharge_kPa"])
    s, b = v(sh["soldier_spacing_m"]), v(sh["soldier_width_m"])
    bp = min(v(sh["passive_width_factor"]) * b, s)

    def sv(z):
        return g1 * (z_top - max(z, zw)) + (g2 * (zw - z) if z < zw else 0.0) if z_top > zw else g2 * (z_top - z)

    def u_net(z):
        return gw * (zw - max(z, zb)) if z < zw else 0.0

    def found_p(z, u_s):
        tot = 0.0
        for uf, xf, zl, Q in found:
            H = max(0.5, zl - zb)
            if z > zl:
                continue
            # average over the soldier's tributary width (above the bottom) or its flange (below)
            wdt = s if z >= zb else b
            ny = 7
            tot += sum(terzaghi_point(Q, xf, H, zl - z, (u_s - uf) - wdt / 2 + wdt * (j + 0.5) / ny) for j in range(ny)) / ny
        return tot

    def active(z, u_s):  # design pressure on the retained side, kPa
        return 1.35 * (K0 * sv(z) + u_net(z)) + 1.5 * K0 * q + found_p(z, u_s)

    def toe_p(z, sign):
        """Resistance below the bottom per m of depth on the toe. sign > 0: toe pushed toward the pit, passive in front.
        sign < 0: toe pushed back into the retained soil, passive behind minus the active already counted."""
        if sign > 0:
            return -Kp * g2 * (zb - z) * bp
        return (Kp - K0) * (sv(z) + q) * bp

    def solve(u_s):
        dz = 0.01
        Ma0 = 0.0
        z = z_top - dz / 2
        while z > zb:
            Ma0 += active(z, u_s) * s * dz * (zp - z)
            z -= dz
        sign = 1 if Ma0 >= 0 else -1
        best = None
        for iD in range(0, 301):
            D = iD * dz
            zt = zb - D
            Ma = Mr = Fa = Fr = 0.0
            z = z_top - dz / 2
            while z > zt:
                wdt = s if z >= zb else b
                pa = active(z, u_s) * wdt
                Fa += pa * dz
                Ma += pa * dz * (zp - z)
                if z < zb:
                    pr = toe_p(z, sign)
                    Fr += pr * dz
                    Mr += pr * dz * (zp - z)
                z -= dz
            if (sign > 0 and -Mr >= Ma) or (sign < 0 and Mr >= -Ma):
                best = (D, Fa + Fr)
                break
        if best is None:
            return None
        D, P = best
        # moment diagram along the soldier with the prop force P and the toe resistance at D
        z, V, M, Mmax, propped = z_top - dz / 2, 0.0, 0.0, 0.0, False
        while z > zb - D:
            wdt = s if z >= zb else b
            V += active(z, u_s) * wdt * dz
            if z < zb:
                V += toe_p(z, sign) * dz
            if not propped and z < zp:
                V -= P
                propped = True
            M += V * dz
            Mmax = max(Mmax, abs(M))
            z -= dz
        return {"tann_skyves": "mot gropa" if sign > 0 else "inn i bermen", "D_likevekt_m": round(D, 2),
                "P_stiver_kN": round(P, 1), "M_maks_kNm": round(Mmax, 1)}

    res = {u: solve(u) for u in sorted({f[0] for f in found})}
    worst_u = max(res, key=lambda u: res[u]["P_stiver_kN"])
    w = res[worst_u]
    D_des = math.ceil(w["D_likevekt_m"] * v(sh["embedment_factor"]) * 20) / 20
    D_des = round(max(D_des, 0.3, zb - v(sh["z_toe_max"])), 2)
    soldier = None
    for name, wpl, iy, kg, hmm in HEB:
        if w["M_maks_kNm"] <= wpl * 1e-6 * v(steel["fy_MPa"]) * 1e3 / v(steel["gamma_M0"]):
            soldier = {"profil": name, "utnyttelse": round(w["M_maks_kNm"] / (wpl * 1e-6 * v(steel["fy_MPa"]) * 1e3 / v(steel["gamma_M0"])), 2),
                       "lengde_m": round(z_top - zb + D_des, 2), "kg": round(kg * (z_top - zb + D_des))}
            break
    e_max = max(active(zb + 0.005, u) for u in res)
    clear = s - b
    t_mm = math.sqrt(6 * e_max * clear ** 2 / 8 / (v(sh["timber_fmd_MPa"]) * 1000)) * 1000
    plank = next(t for t in (48, 73, 98, 123) if t >= t_mm)
    strut = prop_check(w["P_stiver_kN"], v(sh["strut_length_m"]), steel)
    strut_ok = next(x for x in strut if x["utnyttelse"] <= 0.8)
    wedge = D_des * math.tan(math.pi / 4 + phid / 2)
    n_sold = math.ceil(v(INPUT["slab"]["width_m"]) / s) + 1
    line = sum(r["P_stiver_kN"] for r in res.values()) / len(res) / s
    return {"z_topp": z_top, "hoyde_m": round(z_top - zb, 2), "K0": round(K0, 3), "Kp_d": round(Kp, 2), "phi_d_grader": round(math.degrees(phid), 1),
            "per_stender_ved_fundament": {f"u {u:.2f}": r for u, r in res.items()},
            "dimensjonerende": {"u": worst_u, **w, "D_valgt_m": D_des}, "stender": soldier,
            "trykk_maks_over_bunn_kPa": round(e_max, 1), "planke_trengs_mm": round(t_mm), "planke_valgt_mm": plank,
            "stiver": {"lengde_m": v(sh["strut_length_m"]), "valgt": strut_ok},
            "passiv_kile_foran_m": round(wedge, 2), "antall_stendere": n_sold,
            "stiverkraft_sum_kN": round(line * v(INPUT["slab"]["width_m"]))}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    tg = load_json(ROOT / "tegninger/tegninger_grunnlag.json")
    lr = load_json(ROOT / "beregninger/laster_resultat.json")
    bj = load_json(ROOT / "beregninger/baereevne.json")
    sm = load_json(ROOT / "beregninger/soyler_maal_resultat.json")
    geo, steel = INPUT["geometry"], INPUT["steel"]
    lev = v(geo["levels"])
    gm, a_div, sets = bj["materialkoeffisient"]["v"], bj["attraksjon_deles_paa_materialkoeffisient"]["v"], bj["sett"]["v"]
    soil_design = sets["Fyll, middels"]

    cols = [{"id": c["id"], "u": c["u"], "v": c["v"]} for c in tg["soyle_id"]["liste"]]
    t = tg["tenner"]
    teeth = [t["v_forste"] + i * (t["v_siste"] - t["v_forste"]) / (t["antall"] - 1) for i in range(t["antall"])]
    g, q, s = lr["kjeller"]["for_egenvekt_kPa"], v(INPUT["loads"]["construction_load_kPa"]), v(INPUT["loads"]["snow_kPa"])

    area, wall_area = tributary(cols, geo)
    per_col = {}
    for c in cols:
        ld = column_loads(area[c["id"]], g, q, s)
        per_col[c["id"]] = {"u": c["u"], "v": c["v"], "lastareal_m2": round(area[c["id"]], 2),
                            **{k: (round(x, 1) if isinstance(x, float) else x) for k, x in ld.items()}}

    # foundations (measured, else the estimate)
    unm = v(geo["unmeasured_foundation"])
    fnd = {c["id"]: {"plan": unm["plan_m"], "bunn": unm["bunn"]} for c in cols}
    for f in sm["maalte"].values():
        fnd[f["soyle_id"]] = {"plan": max(f["plan_m"]), "bunn": f["bunn"]}

    # 2. Pads on the bottom of the pit (+0.85, submerged, no overburden): rejected alternative
    eds = sorted(x["Ed"] for x in per_col.values())
    ed_med, ed_max = eds[len(eds) // 2], eds[-1]
    bottom_pads = {n: {"B_m_median_soyle": square_pad(ed_med / 2, so, gm, a_div), "B_m_storste_soyle": square_pad(ed_max / 2, so, gm, a_div)}
                   for n, so in sets.items()}
    for n, b in bottom_pads.items():
        b["andel_av_bunnen_med_to_puter_per_soyle"] = round(2 * len(cols) * (b["B_m_median_soyle"] or 0) ** 2 / 347.0, 2)

    def row_of(c):
        return min(ROWS, key=lambda r: abs(ROWS[r] - c["u"]))

    th = v(geo["tooth_half_width_m"])
    bands_out, beam_list = [], []
    for band in v(geo["bands"]):
        v0, v1 = band["v"]
        band_teeth = [c for c in teeth if v0 < c - th and c + th < v1]
        c_last = min(band_teeth)
        # old foundations south of the band that still carry: cut by the edge, or inside 1:1 from the last trench
        affected, carried = [], []
        for c in cols:
            if c["v"] >= v0:
                continue
            f = fnd[c["id"]]
            f_n = c["v"] + f["plan"] / 2
            if f_n > v0 and f["bunn"] > lev["pit_bottom"]:
                carried.append(c["id"])
            elif f_n > (c_last - th) - max(0.0, f["bunn"] - lev["teeth_bottom"]):
                affected.append(c["id"])
        in_band = [c for c in cols if (v0 <= c["v"] < v1) or (band["id"] == "B4" and v1 <= c["v"] < 20.0)]
        rows = {}
        for c in in_band:
            rows.setdefault(row_of(c), []).append(c)
        rows_out = {}
        for r, cs in sorted(rows.items()):
            v_south = min(c["v"] for c in cs)
            vn = band["north_v"]
            others = sorted([c for c in cols if row_of(c) == r and c["v"] < v_south and c not in cs], key=lambda c: -c["v"])
            obstacles = [(c["v"] - fnd[c["id"]]["plan"] / 2 - v(geo["foundation_clearance_m"]),
                          c["v"] + fnd[c["id"]]["plan"] / 2 + v(geo["foundation_clearance_m"])) for c in others]
            hi_edge = min(v0, v_south - fnd[min(cs, key=lambda c: c['v'])["id"]]["plan"] / 2) - v(geo["pad_edge_clearance_m"])
            vs = pad = None
            Fs_guess = 150.0
            for lo, hi in obstacles + [(-99.0, -99.0)]:
                window = hi_edge - hi
                if window >= v(geo["min_pad_window_m"]):
                    w = min(window, v(geo["max_pad_length_m"]))
                    vs = hi_edge - w / 2
                    L = vn - vs
                    pts = [(c["v"] - vs, per_col[c["id"]]["Ed"], per_col[c["id"]]["var"]) for c in cs]
                    res = design_simple(L, pts, steel)
                    Fs = res["R_sor_Ed_kN_par"] if res else Fs_guess
                    dims, qd, cap = pad_size(Fs, soil_design, gm, a_div, w, v(geo["max_pad_length_m"]))
                    if dims:
                        pad = {"kraft_Ed_kN": Fs, "maal_m_langs_x_tvers": dims, "trykk_Ed_kPa": qd, "kapasitet_Ed_kN": cap,
                               "B_m_kvadrat_per_sett_under_vann": {n: square_pad(Fs, so, gm, a_div) for n, so in sets.items()}}
                        vs = hi_edge - dims[0] / 2
                        break
                hi_edge = min(hi_edge, lo)
            L = vn - vs
            pts = [(c["v"] - vs, per_col[c["id"]]["Ed"], per_col[c["id"]]["var"]) for c in cs]
            res = design_simple(L, pts, steel)
            if res is None:
                print("NO BEAM", band["id"], r, [c["id"] for c in cs], round(L, 2), round(vs, 2), pts)
                continue
            top = lev["underside_beams"] - v(geo["crosshead_jack_shims_m"]) - res["h_mm"] / 1000
            z_n = lev["quay_wall_top"] if band["north_support"] == "quay_wall_top" else lev["slab_top"]
            L_s, L_n = top - lev["ground_today"] - v(geo["pad_thickness_m"]), top - z_n - 0.03
            rows_out[r] = {"soyler": [c["id"] for c in cs], "nord_v": vn, "nord_stotte": band["north_support"],
                           "sor_v": round(vs, 2), "spenn_m": round(L, 2), "bjelke": res, "pute_sor": pad,
                           "stempel_sor": {"lengde_m": round(L_s, 2), "kontroll": prop_check(res["R_sor_Ed_kN_par"], L_s, steel)},
                           "stempel_nord": {"lengde_m": round(L_n, 2), "kontroll": prop_check(res["R_nord_Ed_kN_par"], L_n, steel)}}
            beam_list.append({"felt": band["id"], "rad": r, "profil": res["profil"], "lengde_m": round(L + 0.4, 2),
                              "vekt_kg_per_bjelke": round(res["vekt_kg_per_bjelke"] * (L + 0.4) / L)})
        area_band = (v1 - v0) * (v(geo["walls"])["east_u"] - v(geo["walls"])["west_u"])
        bands_out.append({"id": band["id"], "v": band["v"], "tenner_i_feltet": [round(x, 3) for x in band_teeth],
                          "avstand_sorligste_grøft_til_pute_m": round((c_last - th) - (v0 - v(geo["pad_edge_clearance_m"])), 2),
                          "plateareal_m2": round(area_band, 1), "platevolum_m3": round(area_band * 0.70, 1),
                          "fundamenter_over_kanten_kanten_stiples_rundt": carried,
                          "fundamenter_innenfor_1_1_fra_grofta_kort_forbaut_grøft": affected, "rader": rows_out})

    # Cantilevers anchored in a cast slab: axis 8 (B1) and axis 9 (berm)
    cant_out = []
    for cdef in v(geo["cantilevers"]):
        v0, v1 = cdef["v"]
        sel = [c for c in cols if v0 <= c["v"] < v1]
        band_teeth = [x for x in teeth if v0 < x - th and x + th < v1]
        notch, affected = [], []
        if band_teeth and cdef["id"] != "Bermen (akse 9)":
            c_last = min(band_teeth)
            for c in cols:
                if c["v"] >= v0:
                    continue
                f = fnd[c["id"]]
                f_n = c["v"] + f["plan"] / 2
                if f_n > v0 and f["bunn"] > lev["pit_bottom"]:
                    notch.append(c["id"])
                elif f_n > (c_last - th) - max(0.0, f["bunn"] - lev["teeth_bottom"]):
                    affected.append(c["id"])
        rows = {}
        for c in sel:
            rows.setdefault(row_of(c), []).append(c)
        rows_out = {}
        backspan = cdef["anchor_v"] - cdef["fulcrum_v"]
        for r, cs in sorted(rows.items()):
            pts = [(cdef["fulcrum_v"] - c["v"], per_col[c["id"]]["Ed"], per_col[c["id"]]["var"]) for c in cs]
            res = design_cantilever(backspan, pts, steel)
            top = lev["underside_beams"] - v(geo["crosshead_jack_shims_m"]) - res["h_mm"] / 1000
            L_f = top - lev["slab_top"] - 0.03
            # end-plate splice: front piece at most max_piece_m from the tip, moment falls linearly to zero at the anchor
            tip = max(p[0] for p in pts) + 0.3
            x_s = max(0.0, v(steel["max_piece_m"]) - tip)
            m_s = res["MEd_kNm_per_bjelke"] * max(0.0, 1 - x_s / backspan)
            rows_out[r] = {"soyler": [c["id"] for c in cs], "utkraging_m": round(max(p[0] for p in pts), 2), "bjelke": res,
                           "skjot": {"bak_vippepunktet_m": round(x_s, 2), "MEd_kNm_per_bjelke": round(m_s, 1),
                                     "andel_av_MRd": round(m_s / res["MRd_kNm"], 2)},
                           "stempel_vippepunkt": {"lengde_m": round(L_f, 2), "kontroll": prop_check(res["vippepunkt_Ed_kN_par"], L_f, steel)}}
            beam_list.append({"felt": cdef["id"], "rad": r, "profil": res["profil"], "lengde_m": res["lengde_m"],
                              "vekt_kg_per_bjelke": res["vekt_kg_per_bjelke"]})
        area_band = (v1 - v0) * (v(geo["walls"])["east_u"] - v(geo["walls"])["west_u"])
        cant_out.append({"id": cdef["id"], "v": cdef["v"], "plate": cdef["slab"], "vippepunkt_v": cdef["fulcrum_v"],
                         "tenner_i_feltet": [round(x, 3) for x in band_teeth], "plateareal_m2": round(area_band, 1),
                         "platevolum_m3": round(area_band * 0.70, 1), "fundamenter_over_kanten_kanten_stiples_rundt": notch,
                         "fundamenter_innenfor_1_1_fra_grofta_kort_forbaut_grøft": affected,
                         "forankring_v": cdef["anchor_v"], "forankring_i": cdef["anchor_slab"], "bakre_arm_m": round(backspan, 2),
                         "rader": rows_out})

    # Anchorage, uplift and joints for the cantilevers (review round 2)
    cp = concrete_props()
    sl = INPUT["slab"]
    t, gc_, gw_, xps, width = v(sl["t_m"]), v(sl["gamma_c"]), v(sl["gamma_w"]), v(sl["xps_m"]), v(sl["width_m"])
    fac = v(sl["factors"])
    bands_v = v(geo["band_slabs"])
    w_dry = gc_ * t * width
    w_sub = ((gc_ - gw_) * t - gw_ * xps) * width
    trench_depth = lev["pit_bottom"] - lev["teeth_bottom"]

    def cols_on(names):
        return [(per_col[c["id"]]["v"], per_col[c["id"]]) for c in cols
                if any(bands_v[n][0] <= c["v"] < bands_v[n][1] for n in names)]

    anchorage = []
    for cdef, cnt in zip(v(geo["cantilevers"]), cant_out):
        F = sum(x["bjelke"]["vippepunkt_Ed_kN_par"] for x in cnt["rader"].values())
        T = sum(x["bjelke"]["strekkforankring_Ed_kN_par"] for x in cnt["rader"].values())
        T_max = max(x["bjelke"]["strekkforankring_Ed_kN_par"] for x in cnt["rader"].values())
        F_max = max(x["bjelke"]["vippepunkt_Ed_kN_par"] for x in cnt["rader"].values())
        peak = T_max / (T / len(cnt["rader"]))
        x0, x1 = bands_v[cdef["chain"][0]][0], bands_v[cdef["chain"][-1]][1]
        line_11 = cdef["trench_north_edge_v"] + trench_depth
        xs = max(x0, line_11)
        joints = [bands_v[n][1] for n in cdef["chain"][:-1]]
        a_sl = bands_v[cdef["anchor_slab"]]
        edge = round(min(cdef["anchor_v"] - a_sl[0], a_sl[1] - cdef["anchor_v"]), 2)
        cases = {}

        def q_util(res):
            if not res.get("holder"):
                return None
            return round(res["q_eff_kPa"] / bearing(soil_design["friksjonsvinkel"], soil_design["attraksjon_kPa"],
                                                     soil_design["gamma_eff_kN_m3"], res["B_eff_m"], 0.0, gm, a_div), 2)

        for comb, w, gf, use_ed in (("EQU, gropa fylt", fac["stb"] * w_sub, fac["stb"], False),
                                    ("GEO, gropa fylt", w_sub, None, True),
                                    ("GEO, tørr grop", fac["geo"] * w_dry, None, True)):
            cl = [(x, (pc["Ed"] if use_ed else gf * pc["G_k"])) for x, pc in cols_on(cdef["slab_cols"])]
            loads = [(cdef["fulcrum_v"], F), (cdef["anchor_v"], -T)] + cl
            res = {}
            for soil_case, xs_c in (("grøfta forbaut", x0), ("uten jord innenfor 1:1", xs)):
                with_joint = slab_chain(x0, x1, xs_c, w, loads, joints, width)
                with_joint["baereevne_utnyttelse"] = q_util(with_joint) if comb.startswith("GEO") else None
                if comb.startswith("GEO") and with_joint.get("holder"):
                    with_joint["baereevne_utnyttelse_per_sett"] = {
                        n: round(with_joint["q_eff_kPa"] / bearing(so["friksjonsvinkel"], so["attraksjon_kPa"], so["gamma_eff_kN_m3"],
                                                                    with_joint["B_eff_m"], 0.0, gm, a_div), 2) for n, so in sets.items()}
                alone = {}
                for n in cdef["chain"]:
                    b0, b1 = bands_v[n]
                    ld = [(x, f) for x, f in loads if b0 <= x < b1]
                    alone[n] = slab_chain(b0, b1, max(b0, xs_c), w, ld, [], width)
                    alone[n]["baereevne_utnyttelse"] = q_util(alone[n]) if comb.startswith("GEO") else None
                res[soil_case] = {"med_samvirke": with_joint, "hvert_felt_alene": alone}
            cases[comb] = res
        joint_need = {}
        for comb in (c["grøfta forbaut"] for c in cases.values()):
            for xj, jf in comb["med_samvirke"].get("skjot", {}).items():
                cur = joint_need.setdefault(xj, {"V_kN_per_m": 0.0, "M_kNm_per_m": 0.0})
                cur["V_kN_per_m"] = round(max(cur["V_kN_per_m"], jf["V_kN_per_m"] * peak), 1)
                cur["M_kNm_per_m"] = round(max(cur["M_kNm_per_m"], jf["M_kNm_per_m"] * peak), 1)
        m_slab = max(c["grøfta forbaut"]["med_samvirke"].get("M_maks_kNm_per_m", 0) for c in cases.values()) * peak
        e_edge = line_11 - cdef["fulcrum_v"]
        anchorage.append({
            "id": cdef["id"], "vippepunkt_v": cdef["fulcrum_v"], "vippepunkt_i": cdef["slab"], "forankring_v": cdef["anchor_v"],
            "forankring_i": cdef["anchor_slab"], "sum_vippepunkt_Ed_kN": round(F), "sum_forankring_Ed_kN": round(T),
            "toppfaktor_rad": round(peak, 2), "anker": anchor_check(T_max, edge),
            "linje_1_1_fra_grofta_v": round(line_11, 3), "plater_som_samvirker": cdef["chain"], "tilfeller": cases,
            "skjot_maa_overfore_per_m": joint_need, "plata_M_maks_kNm_per_m": round(m_slab, 1),
            "As_trengs_plata_mm2_per_m": round(m_slab * 1e6 / (0.9 * cp["d_mm"] * cp["fyd"])),
            "kant_ved_grøft": edge_over_trench(F_max, e_edge, cp)})

    # B3 cantilevered from B4 (rejected): the longest back span B4 allows
    b4 = bands_v["B4"]
    b3_fulcrum = b4[0] + 0.4
    b3_anchor = b4[1] - v(INPUT["anchor"]["min_edge_m"])
    b3_rows = {}
    for c in cols:
        if bands_v["B3"][0] <= c["v"] < bands_v["B3"][1]:
            b3_rows.setdefault(row_of(c), []).append(c)
    T_b3 = 0.0
    for r, cs in b3_rows.items():
        pts = [(b3_fulcrum - c["v"], per_col[c["id"]]["Ed"], per_col[c["id"]]["var"]) for c in cs]
        rr = design_cantilever(b3_anchor - b3_fulcrum, pts, steel)
        T_b3 += rr["strekkforankring_Ed_kN_par"] if rr else float("nan")
    gk_b4 = sum(pc["G_k"] for _, pc in cols_on(["B4"]))
    b3_from_b4 = {"vippepunkt_v": b3_fulcrum, "forankring_v": b3_anchor, "bakre_arm_m": round(b3_anchor - b3_fulcrum, 2),
                  "sum_forankring_Ed_kN": round(T_b3),
                  "B4_egenvekt_torr_kN": round(w_dry * (b4[1] - b4[0])), "B4_egenvekt_under_vann_kN": round(w_sub * (b4[1] - b4[0])),
                  "B4_stabiliserende_EQU_kN": round(fac["stb"] * (w_sub * (b4[1] - b4[0]) + gk_b4)),
                  "merknad": "Forankringen er større enn det B4 og søylene på B4 holder nede, og B4 har ingen plate nord for seg (tverrmuren)."}

    # South edge of B1 while B1 is open (soldiers, planks, strut to B2)
    found = []
    for c in cols:
        if row_of(c) and c["v"] < 5.76 and c["id"].endswith("9"):
            f = fnd[c["id"]]
            x_face = v(INPUT["edge_shoring"]["face_v"]) - (c["v"] + f["plan"] / 2)
            found.append((c["u"], x_face, f["bunn"], per_col[c["id"]]["Ed"]))
    shoring = {"design": edge_shoring(v(INPUT["edge_shoring"]["z_top_design"]), found, steel, soil_design, gm),
               "forventet": edge_shoring(v(INPUT["edge_shoring"]["z_top_expected"]), found, steel, soil_design, gm),
               "fundamenter_bak": [{"u": u, "avstand_m": round(x, 2), "bunn": z, "Q_Ed_kN": q} for u, x, z, q in found]}
    sd = shoring["design"]
    tan_d = math.tan(math.radians(soil_design["friksjonsvinkel"])) / gm
    phid_s = math.atan(tan_d)
    kp_s = (1 + math.sin(phid_s)) / (1 - math.sin(phid_s))
    fr_b2 = fac["stb"] * w_dry * (bands_v["B2"][1] - bands_v["B2"][0]) * tan_d
    fr_b2_b4 = fac["stb"] * w_dry * (bands_v["B4"][1] - bands_v["B2"][0]) * tan_d
    n_teeth_b2 = len([x for x in teeth if bands_v["B2"][0] < x < bands_v["B2"][1]])
    teeth_res = n_teeth_b2 * kp_s * soil_design["gamma_eff_kN_m3"] * trench_depth ** 2 / 2 * width
    shoring["glidning_B2"] = {"sum_stiverkraft_kN": sd["stiverkraft_sum_kN"], "friksjon_under_B2_kN": round(fr_b2),
                              "passivt_mot_tennene_i_B2_kN": round(teeth_res), "friksjon_under_B2_til_B4_kN": round(fr_b2_b4),
                              "utnyttelse_B2_med_tenner": round(sd["stiverkraft_sum_kN"] / (fr_b2 + teeth_res), 2),
                              "utnyttelse_B2_til_B4_med_tenner": round(sd["stiverkraft_sum_kN"] / (fr_b2_b4 + teeth_res), 2),
                              "merknad": "Tørr egenvekt × 0,9 og tan φd (gropa er lenset når stiverne tar last). B2 alene med tennene holder ikke helt. "
                                         "Med skjøtene mot B3 og B4, som kreves uansett, holder det."}

    # Column yoke in the extension (E-3a/b, F-3a/b) on the slab in the quay apron, while vanger are chipped down
    ext = [per_col[c["id"]] for c in cols if c["v"] > 20.0]
    worst = max(ext, key=lambda x: x["Ed"])
    yoke = design_simple(1.8, [(0.9, worst["Ed"], worst["var"])], steel)
    weights = {}
    for b in beam_list:
        weights[b["felt"]] = weights.get(b["felt"], 0) + 2 * b["vekt_kg_per_bjelke"]
    out = {
        "_om": "Midlertidig oppstempling av søylene i kjelleren (G-02, 2026-12-20, revidert etter kontrollen). Laget av scripts/kjeller_oppstempling.py. Inndata med kilde gjentas under «inndata».",
        "inndata": INPUT,
        "laster": {"G_kPa": g, "Q_byggeplass_kPa": q, "snø_kPa": s, "sum_lastareal_soyler_m2": round(sum(area.values()), 1),
                   "lastareal_veggene_m2": round(wall_area, 1), "sum_G_soyler_kN": round(sum(x["G_k"] for x in per_col.values())),
                   "antall_soyler": len(cols), "Ed_median_kN": round(ed_med, 1), "Ed_storste_kN": round(ed_max, 1)},
        "tenner_v": [round(x, 3) for x in teeth],
        "per_soyle": per_col,
        "puter_paa_bunnen_forkastet": {"_om": "Pute per stempel (to per søyle) på +0,85 under vann uten overlagring, dimensjonerende bæreevne som baereevne.json.", **bottom_pads},
        "utvekslingsbjelker_per_felt": bands_out,
        "utkragede_bjelker": cant_out,
        "betong_minimumsarmering": cp,
        "forankring_og_plata": anchorage,
        "B3_utkraget_fra_B4_forkastet": b3_from_b4,
        "sorkant_B1": shoring,
        "aak_i_utvidelsen": {"spenn_m": 1.8, "bjelke": yoke},
        "bjelkeliste": beam_list,
        "staalvekt_t_per_felt": {k: round(w / 1000, 1) for k, w in weights.items()},
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"Columns {len(cols)}, tributary {sum(area.values()):.1f} m2, walls {wall_area:.1f} m2; Ed median {ed_med:.0f}, max {ed_max:.0f} kN")
    for n, b in bottom_pads.items():
        print(f"  bottom pads {n}: B {b['B_m_median_soyle']}–{b['B_m_storste_soyle']} m, share {b['andel_av_bunnen_med_to_puter_per_soyle']}")
    for b in bands_out:
        print(f"{b['id']} {b['v']} teeth {b['tenner_i_feltet']} trench-pad {b['avstand_sorligste_grøft_til_pute_m']} m, notch {b['fundamenter_over_kanten_kanten_stiples_rundt']}, shored trench at {b['fundamenter_innenfor_1_1_fra_grofta_kort_forbaut_grøft']}")
        for r, x in b["rader"].items():
            bm, p = x["bjelke"], x["pute_sor"]
            print(f"  {r}: {','.join(x['soyler'])} L {x['spenn_m']} {bm['profil']} u {bm['utnyttelse']} dvar {bm['nedboyning_variabel_mm']} "
                  f"RS {bm['R_sor_Ed_kN_par']} RN {bm['R_nord_Ed_kN_par']} pad {p['maal_m_langs_x_tvers'] if p else None} q {p['trykk_Ed_kPa'] if p else None} "
                  f"light {p['B_m_kvadrat_per_sett_under_vann']['Fyll, svak og lett (mye koks)'] if p else None} props {x['stempel_sor']['lengde_m']}/{x['stempel_nord']['lengde_m']} "
                  f"{max(k['utnyttelse'] for k in x['stempel_sor']['kontroll'][1:2] + x['stempel_nord']['kontroll'][1:2])}")
    for cnt in cant_out:
        print(cnt["id"], cnt["v"], "teeth", cnt["tenner_i_feltet"], "notch", cnt["fundamenter_over_kanten_kanten_stiples_rundt"], "shored", cnt["fundamenter_innenfor_1_1_fra_grofta_kort_forbaut_grøft"], "vol", cnt["platevolum_m3"])
        for r, x in cnt["rader"].items():
            bm = x["bjelke"]
            print(f"{cnt['id']} {r}: {','.join(x['soyler'])} a {x['utkraging_m']} {bm['profil']} L {bm['lengde_m']} u {bm['utnyttelse']} dvar {bm['nedboyning_variabel_mm']} "
                  f"fulcrum {bm['vippepunkt_Ed_kN_par']} tie {bm['strekkforankring_Ed_kN_par']} prop {x['stempel_vippepunkt']['kontroll'][1]['utnyttelse']}")
    print("concrete:", cp)
    for a in anchorage:
        print(f"ANCHOR {a['id']}: F {a['sum_vippepunkt_Ed_kN']} T {a['sum_forankring_Ed_kN']} peak {a['toppfaktor_rad']} anchor {a['anker']}")
        for comb, c2 in a["tilfeller"].items():
            for sc, cc in c2.items():
                wj = cc["med_samvirke"]
                print(f"   {comb} / {sc}: joint {wj.get('holder')} R {wj.get('R_kN')} xR {wj.get('x_R')} contact {wj.get('kontakt_m')}/{wj.get('stottelengde_m')} "
                      f"q' {wj.get('q_eff_kPa')} B' {wj.get('B_eff_m')} util {wj.get('baereevne_utnyttelse')} Mmax {wj.get('M_maks_kNm_per_m')} joints {wj.get('skjot')} chk {wj.get('kontroll_likevekt_kNm')}")
                for n, al in cc["hvert_felt_alene"].items():
                    print(f"      alone {n}: {al.get('holder')} {al.get('grunn', '')} R {al.get('R_kN')} xR {al.get('x_R')} q' {al.get('q_eff_kPa')} B' {al.get('B_eff_m')} util {al.get('baereevne_utnyttelse')}")
        print(f"   joint need {a['skjot_maa_overfore_per_m']} slab M {a['plata_M_maks_kNm_per_m']} As {a['As_trengs_plata_mm2_per_m']} edge {a['kant_ved_grøft']}")
    print("B3 from B4:", b3_from_b4)
    for k in ("design", "forventet"):
        sd = shoring[k]
        print(f"EDGE {k}: H {sd['hoyde_m']} dim {sd['dimensjonerende']} soldier {sd['stender']} plank {sd['planke_trengs_mm']}->{sd['planke_valgt_mm']} "
              f"strut {sd['stiver']} wedge {sd['passiv_kile_foran_m']} n {sd['antall_stendere']} sum {sd['stiverkraft_sum_kN']} pmax {sd['trykk_maks_over_bunn_kPa']}")
    print("slide:", shoring["glidning_B2"], "found:", shoring["fundamenter_bak"])
    for cnt in cant_out:
        print(cnt["id"], "splices", {r: x["skjot"] for r, x in cnt["rader"].items()})
    print("steel t:", out["staalvekt_t_per_felt"])
    print(f"Wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
