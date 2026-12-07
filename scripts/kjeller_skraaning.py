# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "matplotlib"]
# ///
"""
Cross-section from Fjordgata to the canal, and a rough global stability check of the basement tank
(Fjordgata 30, T197.46/T197.47, loads and strip foundations T197.53).

Geometry, soil and water levels with sources: prosjektering/kjeller/beregninger/skraaning.json.
Loads per zone are read from the load counts (laster_resultat.json, egenvekt_ifc.json zones) and the
concrete strip foundations from 1983 ("vanger") from vanger_ifc.json, so the numbers stand in one place.

Method: Bishop's simplified method with circular slip surfaces, grid search over centres and depths.
Fill/sand is drained (phi', effective stress), the clay and the canal mud are undrained (su). Water:
buoyant unit weights below the canal level and only the excess pore pressure above the hydrostatic
pressure from the canal (piezometric line on land falling linearly towards the canal).

Loads (per m2 of ground, smeared over the width of the building):
- "for" (before the conversion): the building and its use on the original terrain in the basement zone.
- "drift" (in use, actual storage load) and "drift_psi2" (in use, quasi-permanent load per Eurocode):
  the tank is a surface load on the bottom of the pit (+0.85), and circles that cut through it are skipped.
- The outer zone between the stone wall and the canal ("landkar") carries its own load in all phases. Its
  load count includes the strips; their weight is taken out and put back as the strip variant under study.
- The stone wall is a surface load.

Strips: each strip is a concrete beam on a sloping bottom line between the wall and the canal. In the
2D section its weight (concrete minus the soil it displaces, buoyant below the canal level) is smeared
over the effective width of the outer zone (zone area / zone length) with the factor width/effective width. The variant "lokalt" is a section
through one strip (factor 1), an indication of its local effect (the column loads it carries are
still smeared, and the strip is taken as unbreakable); circles that cut a strip are skipped
there. In the smeared variants a circle may cut a strip, without any strength from the concrete
(conservative), and the result says whether the critical circle cuts one.

This is a screening calculation with assumed clay strength, not a design. A geotechnician checks it,
and the CPTU sounding gives su.

Outputs: prosjektering/kjeller/beregninger/skraaning_resultat.json and
prosjektering/kjeller/beregninger/skraaning_snitt.(svg|png).

Usage (from the project root):
    uv run scripts/kjeller_skraaning.py [--data <json>] [--no-plot]
"""
from __future__ import annotations

import argparse
import itertools
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

DATA = Path("prosjektering/kjeller/beregninger/skraaning.json")
GW = 10.0
GAMMA_CONCRETE = 25.0


def load_inputs(p: Path) -> dict:
    """Read skraaning.json and resolve the loads and strips from their source files."""
    d = json.loads(p.read_text(encoding="utf-8"))
    L = d["laster"]
    root = p.parent
    res = json.loads((root / L["fil_laster"]).read_text(encoding="utf-8"))
    ev = json.loads((root / L["fil_soner"]).read_text(encoding="utf-8"))
    vg = json.loads((root / d["vanger"]["fil"]).read_text(encoding="utf-8"))
    zones = {z["navn"]: z for z in ev["soner"]}
    area = ev["korreksjoner"]["sone_areal_m2"]
    # Effective width of the outer zone: zone area / zone length along v. The same width is used to take
    # the strips out of the counted load and to put them back as a variant, so the IFC variant reproduces
    # the counted load (apart from the soil the strips displace).
    zl = zones["landkar"]["v"]
    width = area["landkar"] / (zl[1] - zl[0])
    strips_kPa = vg["sum_vekt_kN"] / area["landkar"]
    phases = {}
    for ph, key in L["faser"].items():
        phases[ph] = {
            "kjeller": res["kjeller"][key],
            "landkar_uten_vanger": res["landkar"][key] - strips_kPa,
            "kilde": f"laster_resultat.json: {key}",
        }
    d["_resolved"] = {
        "faser": phases,
        "sone_kjeller_v": zones["kjeller"]["v"],
        "sone_landkar_v": zones["landkar"]["v"],
        "bredde_bygg": width,
        "vanger_kPa_i_landkaret": round(strips_kPa, 2),
        "vanger_ifc": vg["vanger"],
    }
    return d


def strip_variants(d) -> list[dict]:
    """Strip variants: list of dicts with name and list of strips (v0, v1, zb0, zb1, t, factor)."""
    r = d["_resolved"]
    B = r["bredde_bygg"]
    ifc = r["vanger_ifc"]
    # mean bottom line of the IFC strips (wall end and canal end), used for the parametric variants
    v0 = float(np.mean([s["v"][0] for s in ifc]))
    v1 = float(np.mean([s["v"][1] for s in ifc]))
    zb0 = float(np.mean([s["z_mur"][0] for s in ifc]))
    zb1 = float(np.mean([s["z_kanal"][0] for s in ifc]))
    out = []
    for var in d["vanger"]["varianter"]:
        if var.get("ifc"):
            strips = [(s["v"][0], s["v"][1], s["z_mur"][0], s["z_kanal"][0], s["tykkelse_m"],
                       s["bredde_snitt_m"] / B) for s in ifc]
        elif var.get("lokalt"):
            s = ifc[var["lokalt"] - 1]
            strips = [(s["v"][0], s["v"][1], s["z_mur"][0], s["z_kanal"][0], s["tykkelse_m"], 1.0)]
        else:
            n, b, t = var["antall"], var["bredde"], var["tykkelse"]
            strips = [(v0, v1, zb0, zb1, t, n * b / B)] if n * b * t > 0 else []
        area = sum(f * B * t for (_, _, _, _, t, f) in strips) if not var.get("lokalt") else None
        out.append({"navn": var["navn"], "strips": strips, "lokalt": bool(var.get("lokalt")),
                    "tverrsnitt_sum_m2": None if area is None else round(area, 2)})
    return out


class Section:
    def __init__(self, d, case, fill_bottom, su_top, su_inc, phase="drift", strips=(), local=False):
        self.d = d
        t = np.array(d["terreng"]["punkter"])
        self.tv, self.tz = t[:, 0], t[:, 1]
        self.kar = d["kar"]
        self.mur = d["mur"]
        self.fill_bottom = fill_bottom
        self.su_top, self.su_inc = su_top, su_inc
        self.case = case
        r = d["_resolved"]
        self.with_tank = phase != "for"
        self.q_basement = r["faser"][phase]["kjeller"]
        self.q_outer = r["faser"][phase]["landkar_uten_vanger"]
        self.zone_basement = r["sone_kjeller_v"]
        self.zone_outer = r["sone_landkar_v"]
        self.strips = list(strips)
        self.local = local
        L = d["lag"]
        self.fill, self.clay, self.mud = L["fyll"], L["leire"], L["slam_kanal"]

    def ground(self, v):
        return np.interp(v, self.tv, self.tz)

    def soil_top(self, v):
        v0, v1 = self.kar["v"]
        if self.with_tank and v0 <= v <= v1:
            return self.kar["bunn"]
        return self.ground(v)

    def surcharge(self, v):
        q = 0.0
        v0, v1 = self.kar["v"]
        if self.with_tank and v0 <= v <= v1:
            q += self.q_basement
        elif not self.with_tank and max(0.0, self.zone_basement[0]) <= v < self.zone_basement[1]:
            q += self.q_basement
        if self.zone_outer[0] <= v <= self.zone_outer[1]:
            q += self.q_outer
        m0, m1 = self.mur["v"]
        if m0 <= v <= m1:
            q += self.mur["tyngde"] * max(0.0, self.mur["topp"] - self.ground(v))
        return q

    def piezo(self, v):
        land, canal = self.case["land"], self.case["kanal"]
        if v <= 19.5:
            h = land
        elif v >= 32.2:
            h = canal
        else:
            h = land + (canal - land) * (v - 19.5) / (32.2 - 19.5)
        # Groundwater cannot stand above the ground surface, except under the watertight tank
        # (the plate holds the pressure) and under the street/wall at the Fjordgata end.
        v0, v1 = self.kar["v"]
        under_tank = self.with_tank and v0 <= v <= v1
        if not under_tank and v > 0.0:
            h = min(h, max(self.ground(v), canal))
        return h

    def clay_top(self, v):
        if v > 32.2:
            return min(self.fill_bottom, self.ground(v) - self.mud["tykkelse"])
        return self.fill_bottom

    def su(self, v, z):
        return self.su_top + self.su_inc * max(0.0, self.clay_top(v) - z)

    def soil_gamma(self, v, zm):
        """Unit weight of the soil at (v, zm), buoyant below the canal level."""
        if v > 32.2 and zm > self.ground(v) - self.mud["tykkelse"]:
            g = self.mud["gamma"]
        elif zm > self.clay_top(v):
            g = self.fill["gamma_mettet"] if zm < self.piezo(v) else self.fill["gamma"]
        else:
            g = self.clay["gamma"]
        if zm < self.case["kanal"]:
            g -= GW                                    # buoyant weight below the canal level (static water)
        return g

    def strip_at(self, v):
        """List of (bottom, top, factor) of the strips at v."""
        out = []
        for v0, v1, zb0, zb1, t, f in self.strips:
            if v0 <= v <= v1:
                zb = zb0 + (zb1 - zb0) * (v - v0) / (v1 - v0)
                out.append((zb, zb + t, f))
        return out

    def strip_weight(self, v, zbase):
        """Net weight per m2 of the strips at v above zbase: concrete minus the soil it displaces."""
        w = 0.0
        g_top = self.ground(v)
        for zb, zt, f in self.strip_at(v):
            lo = max(zb, zbase)
            if lo >= zt:
                continue
            zs = np.linspace(lo, zt, 6)
            for za, zc in zip(zs[:-1], zs[1:]):
                zm = 0.5 * (za + zc)
                gc = GAMMA_CONCRETE - (GW if zm < self.case["kanal"] else 0.0)
                gs = self.soil_gamma(v, zm) if zm < g_top else 0.0
                w += f * (gc - gs) * (zc - za)
        return w

    def column_weight(self, v, zb):
        """Weight per metre width of the soil column from zb up to the soil top, plus strips and surcharge."""
        top = self.soil_top(v)
        if zb >= top:
            return 0.0
        w = 0.0
        zs = np.linspace(zb, top, 12)
        for za, zc in zip(zs[:-1], zs[1:]):
            w += self.soil_gamma(v, 0.5 * (za + zc)) * (zc - za)
        return w + self.strip_weight(v, zb) + self.surcharge(v)

    def excess_u(self, v, z):
        """Pore pressure above the hydrostatic pressure from the canal level."""
        return GW * max(0.0, self.piezo(v) - z) - GW * max(0.0, self.case["kanal"] - z)


def bishop(sec: Section, vc, zc, R, n=30):
    """Factor of safety for a circle, motion towards +v (the canal). None if the circle is not valid.
    Returns (F, v_in, v_out, cuts_strip)."""
    vs = np.linspace(vc - R + 1e-6, vc + R - 1e-6, 160)
    zb = zc - np.sqrt(np.maximum(R ** 2 - (vs - vc) ** 2, 0.0))
    inside = np.array([z < sec.soil_top(v) for v, z in zip(vs, zb)])
    if inside.sum() < 5:
        return None
    idx = np.where(inside)[0]
    if np.any(np.diff(idx) > 1):
        return None                                    # arc leaves and re-enters the ground
    va, vb = vs[idx[0]], vs[idx[-1]]
    if va < sec.tv[0] + 1 or vb > sec.tv[-1] - 1:
        return None
    k0, k1 = sec.kar["v"]
    edges = np.linspace(va, vb, n + 1)
    sl = []
    cuts = False
    for a, b in zip(edges[:-1], edges[1:]):
        v = 0.5 * (a + b)
        width = b - a
        zbase = zc - np.sqrt(max(R ** 2 - (v - vc) ** 2, 0.0))
        if sec.with_tank and k0 <= v <= k1 and zbase > sec.kar["bunn"] - 0.05:
            return None                                # cuts through the tank
        if any(zb_ < zbase < zt_ for zb_, zt_, _ in sec.strip_at(v)):
            if sec.local:
                return None                            # cuts through the strip (section through a strip)
            cuts = True
        W = sec.column_weight(v, zbase) * width
        sin_a = (vc - v) / R
        cos_a = np.sqrt(max(1 - sin_a ** 2, 1e-6))
        if zbase > sec.clay_top(v) and not (v > 32.2 and zbase > sec.ground(v) - sec.mud["tykkelse"]):
            u = max(0.0, sec.excess_u(v, zbase))
            sl.append(("d", W, sin_a, cos_a, width, u, np.tan(np.radians(sec.fill["phi"])), sec.fill["c"]))
        else:
            su = sec.mud["su_kPa"] if (v > 32.2 and zbase > sec.ground(v) - sec.mud["tykkelse"]) else sec.su(v, zbase)
            sl.append(("u", W, sin_a, cos_a, width, 0.0, 0.0, su))
    drive = sum(s[1] * s[2] for s in sl)
    if drive <= 1.0:
        return None
    F = 1.5
    for _ in range(50):
        resist = 0.0
        for kind, W, sa, ca, b, u, tphi, c in sl:
            if kind == "u":
                resist += c * b / ca
            else:
                m = ca + sa * tphi / F
                resist += (c * b + max(W - u * b, 0.0) * tphi) / max(m, 0.2)
        Fn = resist / drive
        if abs(Fn - F) < 1e-4:
            break
        F = Fn
    return F, va, vb, cuts


def search(sec: Section):
    """Lowest FS overall, and lowest FS for circles that start under the tank zone (v_in < wall).
    Coarse grid (3 m centres, 1.5 m depth), then a fine grid (0.5 m) around both minima."""
    best, best_tank = None, None

    def scan(grid):
        nonlocal best, best_tank
        for vc, zc, zlow in grid:
            R = zc - zlow
            if R <= 1:
                continue
            r = bishop(sec, vc, zc, R)
            if r is None:
                continue
            F, va, vb, cuts = r
            row = (F, vc, zc, R, va, vb, cuts)
            if best is None or F < best[0]:
                best = row
            if va < sec.kar["v"][1] and (best_tank is None or F < best_tank[0]):
                best_tank = row

    scan(itertools.product(np.arange(8, 56, 3.0), np.arange(2, 32, 3.0), np.arange(-14, 0.5, 1.5)))
    for row in [r for r in (best, best_tank) if r is not None]:
        vc0, zc0, zlow0 = row[1], row[2], row[2] - row[3]
        scan(itertools.product(np.arange(vc0 - 3, vc0 + 3.01, 0.5), np.arange(zc0 - 3, zc0 + 3.01, 0.5),
                               np.arange(zlow0 - 1.5, zlow0 + 1.51, 0.5)))
    return best, best_tank


def as_dict(row):
    if row is None:
        return None
    out = dict(zip(("FS", "vc", "zc", "R", "v_inn", "v_ut"), [round(float(x), 2) for x in row[:6]]))
    out["kutter_vange"] = bool(row[6])
    return out


def run_one(job):
    d, case, fb, (vname, su0, sui), phase, var = job
    sec = Section(d, case, fb, su0, sui, phase=phase, strips=var["strips"], local=var["lokalt"])
    best, best_tank = search(sec)
    return {"tilfelle": case["navn"], "fyll_bunn": fb, "leire": vname, "fase": phase, "vanger": var["navn"],
            "min": as_dict(best), "tank": as_dict(best_tank)}


def plot(d, results, out_stem: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    variants = {v["navn"]: v for v in strip_variants(d)}
    ifc = next(v for v in variants.values() if v["navn"] == d["vanger"]["plot_variant"])
    sec = Section(d, d["vann"]["tilstander"][0], d["lag"]["fyll_bunn"]["valgt"], 20.0, 1.5, strips=ifc["strips"])
    fig, ax = plt.subplots(figsize=(16.5, 7.5))
    vv = np.linspace(sec.tv[0], sec.tv[-1], 600)
    ax.fill_between(vv, [sec.ground(v) for v in vv], -16, color="#e8dcc0", label="Grunn")
    ax.fill_between(vv, [sec.clay_top(v) for v in vv], -16, color="#b9c7d6", label="Silt og leire (antatt)")
    fbs = d["lag"]["fyll_bunn"]["verdier"]
    lo, hi = min(fbs), max(fbs)
    vb = np.linspace(sec.tv[0], 32.2, 200)
    ax.fill_between(vb, lo, hi, facecolor="none", edgecolor="#5a6f8a", hatch="///", lw=0.0,
                    label=f"Overgang grus/leire, antatt (ukjent, {str(hi).replace('.', ',')} til {str(lo).replace('.', ',')})")
    ax.plot(vb, [sec.fill_bottom] * len(vb), ls="--", lw=0.8, color="#33475f")
    ax.text(-11.5, sec.fill_bottom + 0.15, f"Laggrense? Antatt {str(sec.fill_bottom).replace('.', ',')}", fontsize=8,
            color="#33475f", ha="right")
    k0, k1 = d["kar"]["v"]
    ax.add_patch(plt.Rectangle((k0, d["kar"]["bunn"]), k1 - k0, 4.5 - d["kar"]["bunn"], fill=False, lw=1.5, ec="black"))
    ax.fill_between([k0, k1], d["kar"]["bunn"], [sec.ground(k0), sec.ground(k1)], color="white")
    ax.text((k0 + k1) / 2, 3.0, "Nytt kar (plate som såle)", ha="center")
    m0, m1 = d["mur"]["v"]
    ax.add_patch(plt.Rectangle((m0, d["mur"]["fot"]), m1 - m0, d["mur"]["topp"] - d["mur"]["fot"], color="#c9a7a0"))
    ax.text((m0 + m1) / 2, 3.2, "Natursteinsmur", ha="center", fontsize=8)
    for i, (v0, v1, zb0, zb1, t, _) in enumerate(ifc["strips"]):
        ax.fill([v0, v1, v1, v0], [zb0, zb1, zb1 + t, zb0 + t], color="#7f7f7f", alpha=0.35, lw=0.5, ec="#555",
                label="Betongvangene fra 1983 (IFC, fire stk., overlagt)" if i == 0 else None)
    for lvl, lab in [(3.2, "Dim. vannstand +3,20"), (0.86, "Middel høyvann +0,86"), (-0.99, "Middel lavvann −0,99")]:
        ax.plot([32.2, sec.tv[-1]], [lvl, lvl], ls="--", lw=0.8, color="#1565c0")
        ax.text(sec.tv[-1] - 0.3, lvl + 0.1, lab, ha="left", fontsize=7, color="#1565c0")
    ax.plot(vv, [sec.ground(v) for v in vv], color="black", lw=1)
    for name, ax_v in [("9", 0.0), ("8", 5.0), ("7", 8.5), ("6", 13.7), ("5", 15.7), ("4", 18.9), ("3", 23.7), ("2", 27.2), ("1", 31.7)]:
        ax.axvline(ax_v, color="#2e7d32", lw=0.4, ls="-.")
        ax.text(ax_v, 5.3, name, ha="center", fontsize=8, color="#2e7d32")
    worst = min((r for r in results if r.get("tank")), key=lambda r: r["tank"]["FS"], default=None)
    if worst:
        t = worst["tank"]
        a = np.linspace(0, 2 * np.pi, 400)
        cv, cz = t["vc"] + t["R"] * np.cos(a), t["zc"] + t["R"] * np.sin(a)
        mask = (cz < [sec.soil_top(v) for v in cv])
        ax.plot(np.where(mask, cv, np.nan), np.where(mask, cz, np.nan), color="red", lw=1.2,
                label=f"Kritisk sirkel under karet, middels leire, i drift, FS {t['FS']:.2f} ({worst['tilfelle']})")
    ax.set_xlim(sec.tv[-1], sec.tv[0])          # Nidelva (north) to the left, seen from Fjordgata 32, as the architect's sections
    ax.text(sec.tv[-1] - 0.5, 5.6, "Nidelva / kanalen (nord)", fontsize=9, weight="bold", va="top")
    ax.text(sec.tv[0] + 0.5, 5.6, "Fjordgata (sør)", fontsize=9, weight="bold", va="top", ha="right")
    ax.set_ylim(-16, 6)
    ax.set_xlabel("v (m) fra akse 9 (Fjordgata) mot kanalen")
    ax.set_ylabel("Kote (NN2000)")
    ax.set_title("Snitt A sett fra Fjordgata 32, kanalen–Fjordgata: grunn, kar, vanger og skråning (lag og kanalbunn delvis antatt, se skraaning.json)")
    ax.legend(loc="lower right", fontsize=8)
    ax.set_aspect("equal")
    fig.tight_layout()
    from figure_io import save_figure
    save_figure(fig, out_stem)
    print(f"wrote {out_stem}.svg/.png")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=str(DATA))
    ap.add_argument("--no-plot", action="store_true")
    args = ap.parse_args(argv)
    p = Path(args.data)
    d = load_inputs(p)
    L = d["lag"]
    clays = [("bløt", L["leire"]["su_topp_kPa"][0], L["leire"]["su_okning_kPa_per_m"][0]),
             ("middels", L["leire"]["su_topp_kPa"][1], L["leire"]["su_okning_kPa_per_m"][1]),
             ("fast", L["leire"]["su_topp_kPa"][2], L["leire"]["su_okning_kPa_per_m"][2])]
    fb = L["fyll_bunn"]["valgt"]
    variants = strip_variants(d)
    jobs = [(d, case, fb, clay, phase, var)
            for phase in d["laster"]["faser"] for case in d["vann"]["tilstander"] for clay in clays for var in variants]
    # sensitivity to the depth of the fill: medium clay, IFC strips, all phases and water states
    plot_var = next(v for v in variants if v["navn"] == d["vanger"]["plot_variant"])
    jobs += [(d, case, fb_alt, clays[1], phase, plot_var)
             for phase in d["laster"]["faser"] for case in d["vann"]["tilstander"]
             for fb_alt in L["fyll_bunn"]["verdier"] if fb_alt != fb]
    with ProcessPoolExecutor() as ex:
        results = list(ex.map(run_one, jobs, chunksize=4))
    out = p.with_name("skraaning_resultat.json")
    meta = {"_om": "Laveste FS per fase, vannstand, leire og variant av vangene. «min»: alle glideflater. «tank»: glideflater som starter innenfor muren (under karet). Laget av scripts/kjeller_skraaning.py.",
            "laster_kPa": {ph: {k: round(v, 2) for k, v in x.items() if k != "kilde"} for ph, x in d["_resolved"]["faser"].items()},
            "vanger_kPa_i_landkaret": d["_resolved"]["vanger_kPa_i_landkaret"],
            "varianter": [{"navn": v["navn"], "tverrsnitt_sum_m2": v["tverrsnitt_sum_m2"], "lokalt": v["lokalt"]} for v in variants],
            "resultater": results}
    out.write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out} ({len(results)} runs)")
    if not args.no_plot:
        plot(d, [r for r in results if r["fase"] == "drift" and r["leire"] == "middels" and r["fyll_bunn"] == fb
                 and r["vanger"] == d["vanger"]["plot_variant"]],
             p.with_name("skraaning_snitt"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
