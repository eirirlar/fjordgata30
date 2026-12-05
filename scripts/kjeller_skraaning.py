# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "matplotlib"]
# ///
"""
Cross-section from Fjordgata to the canal, and a rough global stability check of the basement tank
(Fjordgata 30, T197.46/T197.47).

Geometry, soil and water levels with sources: prosjektering/kjeller/beregninger/skraaning.json.
Method: Bishop's simplified method with circular slip surfaces, grid search over centres and depths.
Fill/sand is drained (phi', effective stress), the clay and the canal mud are undrained (su). Water:
buoyant unit weights below the canal level and only the excess pore pressure above the hydrostatic
pressure from the canal (piezometric line on land falling linearly towards the canal). The tank is a surface load on the bottom of the pit (+0.85) and
circles that cut through the tank are skipped. The stone wall is a surface load.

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
from pathlib import Path

import numpy as np

DATA = Path("prosjektering/kjeller/beregninger/skraaning.json")
GW = 10.0


class Section:
    def __init__(self, d, case, fill_bottom, su_top, su_inc, with_tank=True, with_live=True):
        self.d = d
        t = np.array(d["terreng"]["punkter"])
        self.tv, self.tz = t[:, 0], t[:, 1]
        self.kar = d["kar"]
        self.mur = d["mur"]
        self.fill_bottom = fill_bottom
        self.su_top, self.su_inc = su_top, su_inc
        self.case = case
        self.with_tank = with_tank
        self.q_tank = d["kar"]["last_kPa"]["egenvekt"] + (d["kar"]["last_kPa"]["nyttelast_vedvarende"] if with_live else 0.0)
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
        v0, v1 = self.kar["v"]
        if self.with_tank and v0 <= v <= v1:
            return self.q_tank
        m0, m1 = self.mur["v"]
        if m0 <= v <= m1:
            return self.mur["tyngde"] * max(0.0, self.mur["topp"] - self.ground(v))
        return 0.0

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

    def column_weight(self, v, zb):
        """Weight per metre width of the soil column from zb up to the soil top, plus water and surcharge."""
        top = self.soil_top(v)
        if zb >= top:
            return 0.0
        pz = self.piezo(v)
        ct = self.clay_top(v)
        w = 0.0
        # integrate in thin layers
        zs = np.linspace(zb, top, 12)
        for za, zc in zip(zs[:-1], zs[1:]):
            zm = 0.5 * (za + zc)
            if v > 32.2 and zm > self.ground(v) - self.mud["tykkelse"]:
                g = self.mud["gamma"]
            elif zm > ct:
                g = self.fill["gamma_mettet"] if zm < pz else self.fill["gamma"]
            else:
                g = self.clay["gamma"]
            if zm < self.case["kanal"]:
                g -= GW                                # buoyant weight below the canal level (static water)
            w += g * (zc - za)
        return w + self.surcharge(v)

    def excess_u(self, v, z):
        """Pore pressure above the hydrostatic pressure from the canal level."""
        return GW * max(0.0, self.piezo(v) - z) - GW * max(0.0, self.case["kanal"] - z)


def bishop(sec: Section, vc, zc, R, n=30):
    """Factor of safety for a circle, motion towards +v (the canal). None if the circle is not valid."""
    # slip arc below the soil top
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
    for a, b in zip(edges[:-1], edges[1:]):
        v = 0.5 * (a + b)
        width = b - a
        zbase = zc - np.sqrt(max(R ** 2 - (v - vc) ** 2, 0.0))
        if sec.with_tank and k0 <= v <= k1 and zbase > sec.kar["bunn"] - 0.05:
            return None                                # cuts through the tank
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
    return F, va, vb


def search(sec: Section):
    best, best_tank = None, None
    for vc, zc, zlow in itertools.product(np.arange(8, 56, 3.0), np.arange(2, 32, 3.0), np.arange(-14, 0.5, 1.5)):
        R = zc - zlow
        if R <= 1:
            continue
        r = bishop(sec, vc, zc, R)
        if r is None:
            continue
        F, va, vb = r
        if best is None or F < best[0]:
            best = (F, vc, zc, R, va, vb)
        if va < sec.kar["v"][1] and (best_tank is None or F < best_tank[0]):
            best_tank = (F, vc, zc, R, va, vb)
    return best, best_tank


def plot(d, results, out_stem: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sec = Section(d, d["vann"]["tilstander"][0], d["lag"]["fyll_bunn"]["valgt"], 20.0, 1.5)
    fig, ax = plt.subplots(figsize=(16.5, 7.5))
    vv = np.linspace(sec.tv[0], sec.tv[-1], 600)
    ax.fill_between(vv, [sec.ground(v) for v in vv], -16, color="#e8dcc0", label="Grunn")
    ax.fill_between(vv, [sec.clay_top(v) for v in vv], -16, color="#b9c7d6", label="Silt og leire (antatt)")
    k0, k1 = d["kar"]["v"]
    ax.add_patch(plt.Rectangle((k0, d["kar"]["bunn"]), k1 - k0, 4.5 - d["kar"]["bunn"], fill=False, lw=1.5, ec="black"))
    ax.fill_between([k0, k1], d["kar"]["bunn"], [sec.ground(k0), sec.ground(k1)], color="white")
    ax.text((k0 + k1) / 2, 3.0, "Nytt kar (plate som såle)", ha="center")
    m0, m1 = d["mur"]["v"]
    ax.add_patch(plt.Rectangle((m0, d["mur"]["fot"]), m1 - m0, d["mur"]["topp"] - d["mur"]["fot"], color="#c9a7a0"))
    ax.text((m0 + m1) / 2, 3.2, "Natursteinsmur", ha="center", fontsize=8)
    for lvl, lab in [(3.2, "Dim. vannstand +3,20"), (0.86, "Middel høyvann +0,86"), (-0.99, "Middel lavvann −0,99")]:
        ax.plot([32.2, sec.tv[-1]], [lvl, lvl], ls="--", lw=0.8, color="#1565c0")
        ax.text(sec.tv[-1] - 0.3, lvl + 0.1, lab, ha="right", fontsize=7, color="#1565c0")
    ax.plot(vv, [sec.ground(v) for v in vv], color="black", lw=1)
    for name, ax_v in [("9", 0.0), ("8", 5.0), ("7", 8.5), ("6", 13.7), ("5", 15.7), ("4", 18.9), ("3", 23.7), ("2", 27.2), ("1", 31.7)]:
        ax.axvline(ax_v, color="#2e7d32", lw=0.4, ls="-.")
        ax.text(ax_v, 5.3, name, ha="center", fontsize=8, color="#2e7d32")
    worst = min((r for r in results if r.get("tank")), key=lambda r: r["tank"]["FS"], default=None)
    if worst:
        t = worst["tank"]
        a = np.linspace(0, 2 * np.pi, 400)
        cv, cz = t["vc"] + t["R"] * np.cos(a), t["zc"] + t["R"] * np.sin(a)
        mask = (cz < [Section(d, d["vann"]["tilstander"][0], -1.5, 20, 1.5).soil_top(v) for v in cv])
        ax.plot(np.where(mask, cv, np.nan), np.where(mask, cz, np.nan), color="red", lw=1.2,
                label=f"Kritisk sirkel under karet, FS {t['FS']:.2f} ({worst['tilfelle']})")
    ax.set_xlim(sec.tv[0], sec.tv[-1])
    ax.set_ylim(-16, 6)
    ax.set_xlabel("v (m) fra akse 9 (Fjordgata) mot kanalen")
    ax.set_ylabel("Kote (NN2000)")
    ax.set_title("Snitt A, Fjordgata–kanalen: grunn, kar og skråning (lag og kanalbunn delvis antatt, se skraaning.json)")
    ax.legend(loc="lower left", fontsize=8)
    ax.set_aspect("equal")
    fig.tight_layout()
    for ext in ("svg", "png"):
        fig.savefig(f"{out_stem}.{ext}", dpi=130)
    print(f"wrote {out_stem}.svg/.png")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=str(DATA))
    ap.add_argument("--no-plot", action="store_true")
    args = ap.parse_args(argv)
    p = Path(args.data)
    d = json.loads(p.read_text(encoding="utf-8"))
    L = d["lag"]
    results = []
    variants = [("bløt", L["leire"]["su_topp_kPa"][0], L["leire"]["su_okning_kPa_per_m"][0]),
                ("middels", L["leire"]["su_topp_kPa"][1], L["leire"]["su_okning_kPa_per_m"][1]),
                ("fast", L["leire"]["su_topp_kPa"][2], L["leire"]["su_okning_kPa_per_m"][2])]
    fb_main = L["fyll_bunn"]["valgt"]
    runs = [(case, fb_main, v) for case in d["vann"]["tilstander"] for v in variants]
    # sensitivity to the depth of the fill for medium clay in all water states
    runs += [(case, fb, variants[1]) for case in d["vann"]["tilstander"] for fb in L["fyll_bunn"]["verdier"] if fb != fb_main]
    for case, fb, (vname, su0, sui) in runs:
            if True:
                for tank in (False, True):
                    sec = Section(d, case, fb, su0, sui, with_tank=tank)
                    if not tank:
                        # before excavation: original terrain inside the building, no tank
                        pass
                    best, best_tank = search(sec)
                    row = {"tilfelle": case["navn"], "fyll_bunn": fb, "leire": vname, "kar": "etter" if tank else "før"}
                    if best:
                        row["min"] = dict(zip(("FS", "vc", "zc", "R", "v_inn", "v_ut"), [round(float(x), 2) for x in best]))
                    if best_tank:
                        row["tank"] = dict(zip(("FS", "vc", "zc", "R", "v_inn", "v_ut"), [round(float(x), 2) for x in best_tank]))
                    results.append(row)
                    print(row["tilfelle"][:40], fb, vname, row["kar"], row.get("min", {}).get("FS"), row.get("tank", {}).get("FS"))
    out = p.with_name("skraaning_resultat.json")
    out.write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out}")
    if not args.no_plot:
        plot(d, [r for r in results if r["kar"] == "etter" and r["fyll_bunn"] == L["fyll_bunn"]["valgt"] and r["leire"] == "middels"],
             p.with_name("skraaning_snitt"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
