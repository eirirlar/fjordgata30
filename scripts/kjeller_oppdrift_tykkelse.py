# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""
Uplift of the basement tank for several slab thicknesses with the counted dead load (Fjordgata 30, T197.57).

Same method as section 1 of beregninger.md (uplift() in kjeller_beregninger.py): water pressure on the
underside of the slab = (water level - underside) x 10 kN/m3, factor 1.0 on the destabilising and 0.9 on
the stabilising load. The floor stays at +1.70, so a thinner slab raises its underside and the pit bottom.

Stabilising load:
- slab and walls from the geometry in inndata.json (one-sided wall to the top of the stone wall in the
  construction stage, also the two-sided part when finished)
- shear keys: net weight below the underside of the slab (concrete minus water)
- permanent concrete standing on the slab (partition walls, lift pit and shaft), finished state only
- the building above, from the counted dead load after the conversion without cell walls and installations,
  the share that goes through the columns into the slab, for 5 storeys and for 2 storeys

For each thickness the script also runs the sliding check with shear keys (sliding() in
kjeller_beregninger.py, alternative B with the new thickness), the punching check at the largest internal
column (same method as kjeller_plate_kontroll.py), and the excavation volume, interpolated linearly
between the volumes for pit bottom +0.85 (B) and +1.10 (A) in graveplan_resultat.json.

Inputs: prosjektering/kjeller/beregninger/oppdrift_tykkelse.json (and the files it names).
Output: prosjektering/kjeller/beregninger/oppdrift_tykkelse_resultat.json.

Usage (from the project root):
    uv run scripts/kjeller_oppdrift_tykkelse.py
"""
from __future__ import annotations

import copy
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kjeller_beregninger as kb  # noqa: E402

DATA = Path("prosjektering/kjeller/beregninger/oppdrift_tykkelse.json")


def v(d, *keys):
    x = d
    for k in keys:
        x = x[k]
    return x["v"] if isinstance(x, dict) and "v" in x else x


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = json.loads(DATA.read_text(encoding="utf-8"))
    root = DATA.parent
    inn = json.loads((root / d["filer"]["inndata"]).read_text(encoding="utf-8"))
    ev = json.loads((root / d["filer"]["egenvekt_etter"]).read_text(encoding="utf-8"))
    lr = json.loads((root / d["filer"]["laster"]).read_text(encoding="utf-8"))

    kn_per_t = lr["kjeller"]["kN"]["etter_egenvekt"] / ev["etter_tonn"]["kjeller"]
    posts = {p["post"]: p["tonn"].get("kjeller", 0.0) for p in ev["poster"]}
    for name in v(d, "poster_paa_plata") + v(d, "poster_bygg_over")["fjernet"] + v(d, "poster_bygg_over")["lagt_til"]:
        assert name in posts, f"item not found: {name}"
    on_slab = sum(posts[n] for n in v(d, "poster_paa_plata")) * kn_per_t
    shaft = posts[v(d, "heissjakt_post")] * kn_per_t                     # included in on_slab, scaled for 2 storeys
    bo = v(d, "poster_bygg_over")
    building_t = (ev[bo["for"]]["kjeller"] + sum(posts[n] for n in bo["fjernet"]) + sum(posts[n] for n in bo["lagt_til"]))
    building5 = building_t * kn_per_t * v(d, "andel_via_soyler")
    building2 = building5 * v(d, "andel_2_etasjer")

    gc, gw = v(inn, "laster", "gamma_betong"), v(inn, "laster", "gamma_vann")
    area, per = v(inn, "geometri", "areal_plate_m2"), v(inn, "geometri", "omkrets_m")
    floor = inn["alternativer"]["B"]["gulv"]
    h1 = max(0.0, v(inn, "geometri", "mur_topp") - floor)
    h2 = max(0.0, v(inn, "geometri", "uk_dekke") - v(inn, "geometri", "mur_topp"))
    walls_low = per * v(inn, "geometri", "vegg_ensidig_t") * h1 * gc
    walls = walls_low + per * v(inn, "geometri", "vegg_tosidig_t") * h2 * gc
    f_stb, f_dst = v(inn, "partialfaktorer", "upl_G_stb"), v(inn, "partialfaktorer", "upl_G_dst")
    tk = v(d, "tenner")
    key_area = tk["antall"] * tk["lengde_m"] * tk["bredde_m"]
    key_h = v(d, "lag_under_plata_m") + tk["under_bunn_grop_m"]          # from underside of slab to key bottom
    if tk.get("form") == "sagtann_45":                                    # right triangle, vertical face and 45 degrees
        key_vol = tk["antall"] * tk["lengde_m"] * key_h ** 2 / 2
    else:
        key_vol = key_area * key_h
    keys_w = key_vol * gc                                                 # concrete below the underside (stabilising)
    keys_up = key_vol * gw                                                # buoyancy of the keys (destabilising)

    gp = json.loads((root / d["filer"]["graveplan"]).read_text(encoding="utf-8"))
    pk_all = json.loads((root / d["filer"]["plate_kontroll"]).read_text(encoding="utf-8"))
    lv = json.loads((root / pk_all["soylelaster"]["v"]["fil"]).read_text(encoding="utf-8"))
    q_ed = max(f["G"] * lv["egenvekt_bygg_via_soyler_kPa"] + f["Q"] * lv["nyttelast_etasjer_over_kPa"]
               for f in pk_all["soylelaster"]["v"]["lastfaktorer"].values())
    rows = []
    for t in v(d, "tykkelser_m"):
        uk = floor - t
        slab = t * gc * area
        row = {"tykkelse_m": t, "uk_plate": round(uk, 2), "bunn_grop": round(uk - v(d, "lag_under_plata_m"), 2),
               "plate_kN": round(slab), "utnyttelse": {}}
        for label, key in v(d, "vannstander").items():
            z = v(inn, "vannstander", key)
            dst = f_dst * (max(0.0, z - uk) * gw * area + (keys_up if z > uk else 0.0))
            if label == "byggefase":
                row["utnyttelse"][f"{label} (+{z:.2f}), plate, vegg til murtopp og tenner"] = round(dst / (f_stb * (slab + walls_low + keys_w)), 2)
            else:
                base = slab + walls + keys_w + on_slab
                base2 = base - shaft * (1 - v(d, "andel_2_etasjer"))
                row["utnyttelse"][f"{label} (+{z:.2f}), 5 etasjer"] = round(dst / (f_stb * (base + building5)), 2)
                row["utnyttelse"][f"{label} (+{z:.2f}), 2 etasjer"] = round(dst / (f_stb * (base2 + building2)), 2)
        # sliding with shear keys at +3.20 for this thickness
        gt = v(d, "glidning_tenner")
        di = copy.deepcopy(inn)
        B = di["alternativer"]["B"]
        B["plate_t"], B["uk_plate"] = t, round(uk, 3)
        B["bunn_grop"] = B["bunn_fundament"] = round(uk - v(d, "lag_under_plata_m"), 3)
        sl = kb.sliding(di, "B")
        st = next(x for x in sl["tilstander"] if x["tilstand"] == gt["vannstand"])
        row["glidning_3_20"] = {}
        for q in ("q=10", "q=20"):
            for name in gt["plasseringer"]:
                # placed keys (tenner_plassert, T197.65): basis without passive resistance in front of the last key
                m = next(x for x in st["per_trafikklast"][q]["tenner_plassert"] if x["plassering"] == name
                         and x["friksjon_plate"] == gt["friksjon"] and x["mobilisering"] == gt["mobilisering"])
                row["glidning_3_20"][f"{q}, {name}"] = {"FS_hvile": m["FS_hvile"], "FSd_hvile": m["FSd_hvile"],
                                                       "FS_hvile_med_passiv": m["FS_hvile_med_passiv"],
                                                       "vekt_som_kan_fjernes_kN": m["vekt_som_kan_fjernes_kN"],
                                                       "N_kN": m["N_kN"]}
        # punching at the largest internal column (as kjeller_plate_kontroll.py)
        pk = {k: x["v"] for k, x in pk_all.items() if isinstance(x, dict) and "v" in x}
        dm = t - 0.08
        k = min(2.0, 1 + math.sqrt(200 / (dm * 1e3)))
        v_rd = max(0.18 / 1.5 * k * (100 * pk["armeringsforhold"] * pk["fck_MPa"]) ** (1 / 3), 0.035 * k ** 1.5 * pk["fck_MPa"] ** 0.5)
        fld = next(f for f in pk["soylelaster"]["felt"].values() if f["type"] == "innvendig")
        V = q_ed * fld["areal_m2"]
        u1 = 4 * pk["soyle_side_m"] + 2 * math.pi * 2 * dm
        row["gjennomlokking_innvendig"] = round(fld["beta"] * V * 1e3 / (u1 * 1e3 * dm * 1e3) / v_rd, 2)
        # excavation of the main area, linear between bottom +0.85 (B) and +1.10 (A)
        b0, v0 = gp["nivaaer"]["bunn_generelt"], gp["volum_E23"]["hovedareal_m3"]
        b1, v1 = gp["nivaaer_A"]["bunn_generelt"], gp["volum_A_E23"]["hovedareal_m3"]
        bottom = uk - v(d, "lag_under_plata_m")
        row["graving_hovedareal_m3"] = round(v0 + (v1 - v0) * (bottom - b0) / (b1 - b0))
        row["betong_plate_m3"] = round(t * area)
        rows.append(row)
    out = {"vegger_til_murtopp_kN": round(walls_low), "vegger_kN": round(walls), "tenner_betong_kN": round(keys_w), "tenner_oppdrift_kN": round(keys_up),
           "betong_paa_plata_kN": round(on_slab), "bygg_via_soyler_5_etasjer_kN": round(building5),
           "bygg_via_soyler_2_etasjer_kN": round(building2), "rader": rows}
    p = DATA.with_name("oppdrift_tykkelse_resultat.json")
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: x for k, x in out.items() if k != "rader"}, ensure_ascii=False))
    for r in rows:
        print(r["tykkelse_m"], r["bunn_grop"], r["utnyttelse"], r["glidning_3_20"], r["gjennomlokking_innvendig"],
              r["graving_hovedareal_m3"])
    print(f"wrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
