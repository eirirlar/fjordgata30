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

Canal edge (--edge, T197.68): the slip surfaces at the canal edge with the plate in the landkar, the edge
beam and the stone protection in front, for the three fill depths. The beam is concrete that slip surfaces
cannot cut; the plate is either without strength (lower bound) or forms a yield hinge where a circle cuts it
(M_Rd along v, higher in the edge zone); the canal mud in front of the
beam is replaced by stone over a given length. Evaluated with a vectorised Bishop on a fine grid
(EdgeModel), checked against bishop() to about 1 %. Inputs: "kanalkant" in skraaning.json and the plate in
fundamenter_kanal.json. Outputs: kanalkant_resultat.json and kanalkant_snitt.(svg|png).

Usage (from the project root):
    uv run scripts/kjeller_skraaning.py [--data <json>] [--no-plot]
    uv run scripts/kjeller_skraaning.py --edge [--workers <n>] [--no-plot | --plot-only]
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
    d["_dir"] = str(root)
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


# ---------------------------------------------------------------------------------------------------
# Canal edge with the plate in the landkar, the edge beam and the stone protection (T197.68)
# ---------------------------------------------------------------------------------------------------

class EdgeModel:
    """The section near the canal edge on a fine grid, for a vectorised Bishop over many circles.

    Built from a Section, so the soil, water and load model is the same, with these additions (edge=None
    gives the plain Section, used to check the grid against bishop()):
    - "load_to_front": the load in the landkar is carried by the plate and the beam. The part of the load
      zone that lies beyond the canal edge (the strip ends) is moved onto the plate, keeping the total.
    - the edge beam is concrete: a circle that cuts it is not valid, so slip surfaces near the edge must
      pass under its bottom or stay in front of it. The beam is heavier than the soil it replaces.
    - "plate_breaks": True gives the plate and the strips no strength (circles may cut them, conservative),
      False makes the plate unbreakable (circles may not enter the ground under it).
    - "plate_moment": a yield hinge in the plate where a circle cuts it behind the beam (M_Rd / R added).
    - stone protection: in front of the beam, over a length along the slope, the top layer (the canal mud)
      is dug out and replaced by stone, which is drained with its own friction angle.
    """
    DV = 0.025
    DZ = 0.025

    def __init__(self, sec: Section, edge: dict | None = None, v_range=(-2.0, 60.0), z_range=(-10.0, 6.0)):
        self.sec = sec
        self.edge = edge
        self.vg = np.arange(v_range[0], v_range[1] + self.DV / 2, self.DV)
        self.zg = np.arange(z_range[0], z_range[1] + self.DZ / 2, self.DZ)
        vg, zg = self.vg, self.zg
        self.ground = np.interp(vg, sec.tv, sec.tz)
        self.top = np.array([sec.soil_top(v) for v in vg])
        self.piezo = np.array([sec.piezo(v) for v in vg])
        self.clay_top = np.array([sec.clay_top(v) for v in vg])
        canal = sec.case["kanal"]
        self.mud_bot = np.where(vg > 32.2, self.ground - sec.mud["tykkelse"], np.inf)
        self.stone_bot = np.full_like(vg, np.inf)
        self.beam = None
        if edge:
            st = edge.get("stone")
            if st and st["length"] > 0 and st["thickness"] > 0:
                ins = (vg >= edge["v_front"]) & (vg <= edge["v_front"] + st["length"])
                self.stone_bot = np.where(ins, self.ground - st["thickness"], np.inf)
                if st.get("bottom") is not None:                # stone on top of a given line (a berm on the old bed)
                    self.stone_bot = np.where(ins, np.interp(vg, *st["bottom"]), np.inf)
            if edge.get("beam_bottom") is not None:
                self.beam = (edge["v_front"] - edge["beam_width"], edge["v_front"], edge["beam_bottom"])
        # unit weight per cell (cell k between zg[k] and zg[k+1], value at the midpoint)
        zm = 0.5 * (zg[:-1] + zg[1:])[None, :]
        F, C, M = sec.fill, sec.clay, sec.mud
        g = np.where(zm > self.clay_top[:, None],
                     np.where(zm < self.piezo[:, None], F["gamma_mettet"], F["gamma"]), C["gamma"])
        g = np.where(zm > self.mud_bot[:, None], M["gamma"], g)
        if edge and edge.get("stone"):
            g = np.where(zm > self.stone_bot[:, None], edge["stone"]["gamma"], g)
        g = g - GW * (zm < canal)
        g = np.where(zm < self.top[:, None], g, 0.0)
        soil = g.copy()
        if self.beam:
            b0, b1, zb = self.beam
            inb = ((vg >= b0) & (vg <= b1))[:, None] & (zm >= zb) & (zm < self.ground[:, None])
            g = np.where(inb, GAMMA_CONCRETE - GW * (zm < canal), g)
        # strips: concrete minus the soil they displace, smeared with their factor (as Section.strip_weight)
        for v0, v1, zb0, zb1, t, f in sec.strips:
            ins = (vg >= v0) & (vg <= v1)
            zb = np.where(ins, zb0 + (zb1 - zb0) * (vg - v0) / (v1 - v0), np.nan)[:, None]
            inside = ins[:, None] & (zm >= zb) & (zm < zb + t)
            gc = GAMMA_CONCRETE - GW * (zm < canal)
            gs = np.where(zm < self.ground[:, None], soil, 0.0)
            g = g + np.where(inside, f * (gc - gs), 0.0)
        # weight of the column above each node, from the top of the grid down
        cum = np.cumsum((g * self.DZ)[:, ::-1], axis=1)[:, ::-1]
        self.wcum = np.concatenate([cum, np.zeros((len(vg), 1))], axis=1)

    def surcharge(self, v):
        """Surface load at v (exact in v, as Section.surcharge), with the landkar load moved onto the plate."""
        sec = self.sec
        q = np.zeros_like(v)
        k0, k1 = sec.kar["v"]
        if sec.with_tank:
            q += sec.q_basement * ((v >= k0) & (v <= k1))
        else:
            q += sec.q_basement * ((v >= max(0.0, sec.zone_basement[0])) & (v < sec.zone_basement[1]))
        z0, z1 = sec.zone_outer
        if self.edge and self.edge.get("load_to_front"):
            vf = self.edge["v_front"]
            q += sec.q_outer * (z1 - z0) / (vf - z0) * ((v >= z0) & (v <= vf))
        else:
            q += sec.q_outer * ((v >= z0) & (v <= z1))
        m0, m1 = sec.mur["v"]
        g = np.interp(v, sec.tv, sec.tz)
        q += sec.mur["tyngde"] * np.maximum(0.0, sec.mur["topp"] - g) * ((v >= m0) & (v <= m1))
        box = self.edge.get("box") if self.edge else None
        if box:                                                  # local extra (or relieved, negative) loads
            for b0, b1, dq in ([box] if np.isscalar(box[0]) else box):
                q += dq * ((v >= b0) & (v <= b1))
            q = np.maximum(q, 0.0)
        return q

    def clay_top_at(self, v):
        sec = self.sec
        g = np.interp(v, sec.tv, sec.tz)
        return np.where(v > 32.2, np.minimum(sec.fill_bottom, g - sec.mud["tykkelse"]), sec.fill_bottom)

    def _iv(self, v):
        return np.clip(np.rint((v - self.vg[0]) / self.DV).astype(int), 0, len(self.vg) - 1)

    def column_weight(self, v, zb):
        iv = self._iv(v)
        fz = np.clip((zb - self.zg[0]) / self.DZ, 0, len(self.zg) - 1.000001)
        k = fz.astype(int)
        a = fz - k
        w = (1 - a) * self.wcum[iv, k] + a * self.wcum[iv, k + 1]
        return np.where(zb < np.interp(v, self.vg, self.top), w + self.surcharge(v), 0.0)

    def fs(self, vc, zc, R, n=30, min_va=None):
        """Bishop for many circles at once (as bishop()). Returns FS (nan if not valid), v_in, v_out, cuts strip.
        Circles that start before min_va are skipped (nan), so the slices are only computed for the rest."""
        sec = self.sec
        N = len(vc)
        t = np.linspace(0.0, 1.0, 160)[None, :]
        vs = (vc - R + 1e-6)[:, None] + t * (2 * R - 2e-6)[:, None]
        zs = zc[:, None] - np.sqrt(np.maximum(R[:, None] ** 2 - (vs - vc[:, None]) ** 2, 0.0))
        inside = zs < np.interp(vs, self.vg, self.top)
        cnt = inside.sum(axis=1)
        first = inside.argmax(axis=1)
        last = 159 - inside[:, ::-1].argmax(axis=1)
        ok = (cnt >= 5) & (last - first + 1 == cnt)
        rows = np.arange(N)
        va, vb = vs[rows, first], vs[rows, last]
        ok &= (va >= sec.tv[0] + 1) & (vb <= sec.tv[-1] - 1)
        if min_va is not None:
            ok &= va >= min_va
        idx = np.where(ok)[0]
        F_all, cuts_all = np.full(N, np.nan), np.zeros(N, dtype=bool)
        if len(idx) == 0:
            return F_all, va, vb, cuts_all
        va_all, vb_all = va, vb
        vc, zc, R, va, vb, ok = vc[idx], zc[idx], R[idx], va[idx], vb[idx], ok[idx]
        N = len(idx)
        s = (np.arange(n) + 0.5)[None, :] / n
        v = va[:, None] + s * (vb - va)[:, None]
        width = ((vb - va) / n)[:, None]
        zbase = zc[:, None] - np.sqrt(np.maximum(R[:, None] ** 2 - (v - vc[:, None]) ** 2, 0.0))
        if sec.with_tank:
            k0, k1 = sec.kar["v"]
            ok &= ~np.any((v >= k0) & (v <= k1) & (zbase > sec.kar["bunn"] - 0.05), axis=1)
        if self.beam:
            b0, b1, zbb = self.beam
            vb_s = np.linspace(b0, b1, 26)[None, :]
            dz2 = R[:, None] ** 2 - (vb_s - vc[:, None]) ** 2
            zarc = zc[:, None] - np.sqrt(np.maximum(dz2, 0.0))
            g_b = np.interp(vb_s, self.vg, self.ground)
            ok &= ~np.any((dz2 > 0) & (zarc > zbb) & (zarc < g_b), axis=1)
            # a circle whose end lies below the ground has a vertical crack from the end up to the ground
            # (Bishop takes the lower half circle only); it may not pass through the beam either
            for ve in (va, vb):
                ze = zc - np.sqrt(np.maximum(R ** 2 - (ve - vc) ** 2, 0.0))
                ok &= ~((ve >= b0) & (ve <= b1) & (ze < np.interp(ve, self.vg, self.ground)))
        if self.edge and not self.edge.get("plate_breaks", True):
            p0, vf = self.edge["plate_v0"], self.edge["v_front"]
            ok &= ~(((va > p0) & (va < vf)) | ((vb > p0) & (vb < vf)))
        cuts = np.zeros(N, dtype=bool)
        for v0s, v1s, zb0, zb1, ts, _ in sec.strips:
            zst = zb0 + (zb1 - zb0) * (np.clip(v, v0s, v1s) - v0s) / (v1s - v0s)
            cuts |= np.any((v >= v0s) & (v <= v1s) & (zbase > zst) & (zbase < zst + ts), axis=1)
        W = self.column_weight(v, zbase) * width
        sin_a = (vc[:, None] - v) / R[:, None]
        cos_a = np.sqrt(np.maximum(1 - sin_a ** 2, 1e-6))
        g_v = np.interp(v, sec.tv, sec.tz)
        ct = self.clay_top_at(v)
        in_mud = (v > 32.2) & (zbase > g_v - sec.mud["tykkelse"])
        in_stone = np.zeros_like(in_mud)
        st = self.edge.get("stone") if self.edge else None
        if st and st["length"] > 0 and st["thickness"] > 0:
            vf = self.edge["v_front"]
            sb = np.interp(v, *st["bottom"]) if st.get("bottom") is not None else g_v - st["thickness"]
            in_stone = (v >= vf) & (v <= vf + st["length"]) & (zbase > sb)
        drained = in_stone | ((zbase > ct) & ~in_mud)
        tphi = np.where(in_stone, np.tan(np.radians(st["phi"])) if st else 0.0, np.tan(np.radians(sec.fill["phi"])))
        c_dr = np.where(in_stone, 0.0, sec.fill["c"])
        canal = sec.case["kanal"]
        h = np.interp(v, self.vg, self.piezo)
        u = np.maximum(0.0, GW * np.maximum(0.0, h - zbase) - GW * np.maximum(0.0, canal - zbase))
        su = np.where(in_mud, sec.mud["su_kPa"], sec.su_top + sec.su_inc * np.maximum(0.0, ct - zbase))
        drive = np.sum(W * sin_a, axis=1)
        ok &= drive > 1.0
        und = np.where(drained, 0.0, su * width / cos_a).sum(axis=1)
        num_d = np.where(drained, c_dr * width + np.maximum(W - u * width, 0.0) * tphi, 0.0)
        # strength of the plate where a circle cuts it behind the beam: a yield hinge. The plate in front of the
        # cut and the beam turn with the sliding mass by the same angle as the mass about the centre, so the
        # hinge adds its moment capacity M_Rd to the resisting moment (M_Rd / R in force units). Shear and
        # tension in the plate at the cut are not counted (they need a load path into the plate behind).
        # relief from the plate (kjeller_kantsone.py): where a circle cuts the plate behind the beam, the plate
        # carries q_r(a) of the load over the sliding mass back to the ground behind the cut (a = v_front - v_in)
        pr = self.edge.get("plate_relief") if self.edge else None
        if pr:
            p0, vf, bw = self.edge["plate_v0"], self.edge["v_front"], self.edge["beam_width"]
            cut = (va > p0) & (va < vf - bw)
            q_r = np.where(cut, np.interp(vf - va, pr["a"], pr["q"], right=pr["q"][-1]), 0.0)
            on = v <= vf
            W = W - np.where(on, np.minimum(q_r[:, None], self.surcharge(v)), 0.0) * width
            num_d = np.where(drained, c_dr * width + np.maximum(W - u * width, 0.0) * tphi, 0.0)
            drive = np.sum(W * sin_a, axis=1)
            ok &= drive > 1.0
        # piles under the plate (kjeller_kantsone.py): the load on the plate in the pile zone goes down the piles and
        # into the clay by shaft friction, evenly from z_top to the tip. The part of the shaft that lies inside the
        # sliding mass (above the slip surface) gives its share of the load back to the mass.
        piles = self.edge.get("piles") if self.edge else None
        if piles:
            for v0b, v1b, zt, ztip in piles:
                inb = (v >= v0b) & (v <= v1b)
                back = np.clip((zt - np.maximum(zbase, ztip)) / (zt - ztip), 0.0, 1.0)
                W = W - np.where(inb, self.surcharge(v) * (1.0 - back), 0.0) * width
            num_d = np.where(drained, c_dr * width + np.maximum(W - u * width, 0.0) * tphi, 0.0)
            drive = np.sum(W * sin_a, axis=1)
            ok &= drive > 1.0
        pm = self.edge.get("plate_moment") if self.edge else None
        if pm:
            p0, vf, bw = self.edge["plate_v0"], self.edge["v_front"], self.edge["beam_width"]
            cut = (va > p0) & (va < vf - bw)
            m_rd = np.where(va >= vf - pm["edge_zone_m"], pm["M_edge"], pm["M_plate"])
            und = und + np.where(cut, m_rd / R, 0.0)
        F = np.full(N, 1.5)
        dsafe = np.where(drive > 1.0, drive, 1.0)
        for _ in range(60):
            m = np.maximum(cos_a + sin_a * tphi / F[:, None], 0.2)
            Fn = np.maximum((und + np.where(drained, num_d / m, 0.0).sum(axis=1)) / dsafe, 1e-3)
            if np.max(np.abs(Fn - F)) < 1e-5:
                F = Fn
                break
            F = Fn
        F_all[idx] = np.where(ok, F, np.nan)
        cuts_all[idx] = cuts
        return F_all, va_all, vb_all, cuts_all


def edge_circles(grid: dict):
    """All circles of the edge search: centres (vc, zc) and lowest point zlow."""
    vc, zc, zl = (np.arange(a, b + 1e-9, s) for a, b, s in (grid["vc"], grid["zc"], grid["zlow"]))
    VC, ZC, ZL = (x.ravel() for x in np.meshgrid(vc, zc, zl, indexing="ij"))
    R = ZC - ZL
    keep = R > 0.3
    return VC[keep], ZC[keep], R[keep]


def edge_search(model: EdgeModel, circles, v_wall: float, v_beam: float, v_local: float, chunk: int = 10000):
    """Lowest FS of circles that start in front of the wall (v_in >= v_wall), split into circles that start
    in front of the beam ("foran") and circles that pass under it ("under"). "under_lokalt": the circles under
    the beam that start close behind it (v_in >= v_local); the others reach back towards the wall and belong
    to the global stability."""
    VC, ZC, R = circles
    best = {"foran": None, "under": None, "under_lokalt": None}
    for i in range(0, len(VC), chunk):
        sl = slice(i, i + chunk)
        F, va, vb, cuts = model.fs(VC[sl], ZC[sl], R[sl], min_va=v_wall)
        valid = np.isfinite(F) & (va >= v_wall)
        for key, mask in (("foran", valid & (va >= v_beam)), ("under", valid & (va < v_beam)),
                          ("under_lokalt", valid & (va < v_beam) & (va >= v_local))):
            if not mask.any():
                continue
            j = np.nanargmin(np.where(mask, F, np.nan))
            if best[key] is None or F[j] < best[key]["FS"]:
                best[key] = {"FS": round(float(F[j]), 3), "vc": round(float(VC[sl][j]), 2), "zc": round(float(ZC[sl][j]), 2),
                             "R": round(float(R[sl][j]), 2), "v_inn": round(float(va[j]), 2), "v_ut": round(float(vb[j]), 2),
                             "bunn": round(float(ZC[sl][j] - R[sl][j]), 2), "kutter_vange": bool(cuts[j])}
    return best


def edge_inputs(d) -> dict:
    """The edge study inputs from skraaning.json ("kanalkant") and the plate from fundamenter_kanal.json."""
    e = d["kanalkant"]
    fk = json.loads((Path(d["_dir"]) / e["fil_plate"]).read_text(encoding="utf-8"))["plate_landkar"]["v"]
    # yield hinge in the plate along a line parallel to the canal: M_Rd per m of plate (from the canal
    # foundation result), times the share of the width that is plate (the strips cross the hinge line and
    # are not counted, their reinforcement is not known)
    fr = json.loads((Path(d["_dir"]) / e["fil_plate_resultat"]).read_text(encoding="utf-8"))["plate_landkar"]["flyteledd_langs_v"]
    vg = json.loads((Path(d["_dir"]) / d["vanger"]["fil"]).read_text(encoding="utf-8"))["vanger"]
    share = 1.0 - sum(x["bredde_snitt_m"] for x in vg) / fk["bredde_m"]
    kz = fk.get("kantsone") or {}
    return {"v_front": fk["v_kanalkant"], "beam_width": fk["kantbjelke_mot_kanalen"]["bredde_m"],
            "beam_depth_chosen": fk["kantbjelke_mot_kanalen"]["dybde_under_plata_m"],
            "plate_thickness": fk["tykkelse_m"], "plate_v0": d["mur"]["v"][1],
            "zone_thickness": kz.get("tykkelse_m", fk["tykkelse_m"]), "zone_width": kz.get("bredde_m", 0.0),
            "plate_share_of_width": round(share, 3),
            "M_plate_kNm_m": round(fr["M_Rd_plate_kNm_per_m"] * share, 1),
            "M_zone_kNm_m": round(fr.get("M_Rd_kantsone_kNm_per_m", fr["M_Rd_plate_kNm_per_m"]) * share, 1),
            "hinge_zone_m": kz.get("flyteledd_inntil_m", 0.0)}


def run_edge(job):
    d, case, fb, (cname, su0, sui), phase, strips, beam_depth, concrete, stone = job
    ei = edge_inputs(d)
    e = d["kanalkant"]
    sec = Section(d, case, fb, su0, sui, phase=phase, strips=strips)
    if beam_depth is None:                    # the model as before: no beam, load zone as counted
        edge = None
    else:
        gr = float(np.interp(ei["v_front"], sec.tv, sec.tz))
        edge = {"v_front": ei["v_front"], "beam_width": ei["beam_width"], "beam_bottom": gr - beam_depth,
                "plate_v0": ei["plate_v0"], "plate_breaks": concrete["plate_brytes"], "load_to_front": e["last_til_kanalkanten"]["v"],
                "plate_moment": {"M_plate": ei["M_plate_kNm_m"], "M_edge": ei["M_zone_kNm_m"], "edge_zone_m": ei["hinge_zone_m"]}
                if concrete.get("flyteledd") else None,
                "stone": {"length": stone["lengde_m"], "thickness": stone["tykkelse_m"],
                          "phi": e["stein"]["phi"], "gamma": e["stein"]["gamma"]}}
    model = EdgeModel(sec, edge)
    best = edge_search(model, edge_circles(e["sok"]), ei["plate_v0"], ei["v_front"] - ei["beam_width"],
                       ei["v_front"] - e["lokalt_bak_kanten_m"]["v"])
    return {"tilfelle": case["navn"], "fyll_bunn": fb, "leire": cname, "fase": phase,
            "kantbjelke_dybde_m": beam_depth, "betong": None if beam_depth is None else concrete["navn"],
            "plastring": None if beam_depth is None else stone["navn"], **best}


def edge_jobs(d, clays, strips):
    e = d["kanalkant"]
    fbs = d["lag"]["fyll_bunn"]["verdier"]
    cases = d["vann"]["tilstander"]
    jobs = []
    # the model as before (no beam), all phases, as a reference and calibration ("for" has stood for 40 years)
    for phase in d["laster"]["faser"]:
        for case, fb, clay in itertools.product(cases, fbs, clays):
            jobs.append((d, case, fb, clay, phase, strips, None, None, None))
    for phase in e["faser"]["v"]:
        for case, fb, clay, depth, conc, stone in itertools.product(
                cases, fbs, clays, e["kantbjelke_dybde_under_plata_m"]["verdier"], e["betong"]["varianter"],
                e["plastring"]["varianter"]):
            jobs.append((d, case, fb, clay, phase, strips, depth, conc, stone))
    return jobs


def edge_main(d, clays, variants, workers: int | None):
    strips = next(v for v in variants if v["navn"] == d["vanger"]["plot_variant"])["strips"]
    jobs = edge_jobs(d, clays, strips)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(run_edge, jobs, chunksize=2))
    ei = edge_inputs(d)
    out = Path(d["_dir"]) / "kanalkant_resultat.json"
    meta = {"_om": "Glideflater ved kanalkanten med plata i landkaret, kantbjelken og plastringen (T197.68). Laveste FS "
                   "per fase, vannstand, dybde på fyllet, leire, dybde på kantbjelken, betongmodell og plastring, for "
                   "glideflater som starter foran muren. «foran»: starter foran kantbjelken. «under»: går under "
                   "kantbjelken. «under_lokalt»: går under kantbjelken og starter nær kanten (lokalt_bak_kanten_m). Rader med kantbjelke_dybde_m null er modellen uten kantbjelke, som i skraaning_resultat.json. "
                   "Laget av scripts/kjeller_skraaning.py --edge.",
            "inndata": {**{k: v for k, v in ei.items() if k != "beam_depth_chosen"},
                        "sok": d["kanalkant"]["sok"], "stein": d["kanalkant"]["stein"]},
            "resultater": results}
    out.write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out} ({len(results)} runs)")
    return results


def plot_edge(d, results, out_stem: Path):
    """Section at the canal edge: plate, edge beam, stone protection and the critical circles (medium clay)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Rectangle
    e = d["kanalkant"]
    ei = edge_inputs(d)
    depth = ei["beam_depth_chosen"]
    stone = next(s for s in e["plastring"]["varianter"] if s["navn"] == e["plastring"]["valgt"])
    t = np.array(d["terreng"]["punkter"])
    vf, bw = ei["v_front"], ei["beam_width"]
    gr = lambda v: np.interp(v, t[:, 0], t[:, 1])
    zf = float(gr(vf))
    fig, ax = plt.subplots(figsize=(13, 7.2))
    vv = np.linspace(24.0, 42.0, 400)
    ax.fill_between(vv, gr(vv), -6.5, color="#e8dcc0")
    mud_v = vv[vv > 32.2]
    ax.fill_between(mud_v, gr(mud_v), gr(mud_v) - d["lag"]["slam_kanal"]["tykkelse"], color="#a1887f", alpha=0.5,
                    label=f"Slam i kanalen, {gp_num(d['lag']['slam_kanal']['tykkelse'])} m, su {gp_num(d['lag']['slam_kanal']['su_kPa'])} kPa (antatt)")
    for fb, ls in zip(d["lag"]["fyll_bunn"]["verdier"], (":", "--", "-.")):
        ax.plot([24, 42], [fb, fb], ls=ls, color="#33475f", lw=0.8)
        ax.text(24.2, fb + 0.05, f"Overgang fyll/leire? {gp_num(fb)}", fontsize=7, color="#33475f", ha="right")
    if stone["lengde_m"] > 0:
        sv = np.linspace(vf, vf + stone["lengde_m"], 50)
        ax.fill_between(sv, gr(sv), gr(sv) - stone["tykkelse_m"], color="#78909c", hatch="oo", alpha=0.8,
                        label=f"Plastring med stein, {stone['navn']} (slammet graves ut)")
    tp = ei["plate_thickness"]
    pv = np.linspace(24.0, vf, 200)
    tz = np.where(pv >= vf - ei["zone_width"], ei["zone_thickness"], tp)
    ax.fill_between(pv, gr(pv), gr(pv) + tz, color="#bdbdbd", ec="black", lw=0.6,
                    label=f"Plate i landkaret {gp_num(tp)} m, {gp_num(ei['zone_thickness'])} m i kantsonen "
                          f"(de siste {gp_num(ei['zone_width'])} m)")
    ax.add_patch(Rectangle((vf - bw, zf - depth), bw, depth + float(gr(vf - bw)) - zf + 0.0, color="#757575", ec="black", lw=0.6,
                           label=f"Kantbjelke {gp_num(bw)} × {gp_num(depth)} m under plata, uk {gp_num(round(zf - depth, 2))}"))
    for lvl, lab in [(0.86, "Middel høyvann +0,86"), (-0.99, "Middel lavvann −0,99"), (-1.31, "Middel spring lavvann −1,31")]:
        ax.plot([vf, 42], [lvl, lvl], ls="--", lw=0.7, color="#1565c0")
        ax.text(41.9, lvl + 0.05, lab, ha="left", fontsize=7, color="#1565c0")

    def circle(row, color, label, ls="-"):
        a = np.linspace(np.pi, 2 * np.pi, 600)                  # lower half, as in bishop()
        cv, cz = row["vc"] + row["R"] * np.cos(a), row["zc"] + row["R"] * np.sin(a)
        m = (cv >= row["v_inn"] - 0.02) & (cv <= row["v_ut"] + 0.02)
        ax.plot(np.where(m, cv, np.nan), np.where(m, cz, np.nan), color=color, lw=1.4, ls=ls, label=label)

    def worst(rows, key):
        rows = [r for r in rows if r.get(key)]
        return min(rows, key=lambda r: r[key]["FS"]) if rows else None

    base = worst([r for r in results if r["kantbjelke_dybde_m"] is None and r["fase"] == "drift_psi2" and r["leire"] == "middels"], "foran")
    if base:
        circle(base["foran"], "#c62828", f"Uten kantbjelke, last på slammet: FS {gp_num(round(base['foran']['FS'], 2))} "
                                           f"(fyll {gp_num(base['fyll_bunn'])}, Eurokode-last)")
    def chosen(conc):
        return [r for r in results if r["kantbjelke_dybde_m"] == depth and r["betong"] == conc and r["plastring"] == stone["navn"]
                and r["fase"] == "drift_psi2" and r["leire"] == "middels"]
    names = [c["navn"] for c in e["betong"]["varianter"]]
    for conc, key, col, ls, txt in ((names[-1], "under_lokalt", "#2e7d32", "-", "under kantbjelken, flyteledd i plata"),
                                    (names[0], "under_lokalt", "#2e7d32", "--", "under kantbjelken, plata uten styrke (nedre grense)"),
                                    (names[-1], "foran", "#ef6c00", "-", "foran kantbjelken")):
        w = worst(chosen(conc), key)
        if w:
            circle(w[key], col, f"Valgt løsning, laveste {txt}: FS {gp_num(round(w[key]['FS'], 2))} "
                                f"(fyll {gp_num(w['fyll_bunn'])}, Eurokode-last)", ls=ls)
    ax.axvline(31.7, color="#2e7d32", lw=0.4, ls="-.")
    ax.text(31.6, 1.2, "akse 1", ha="right", fontsize=7, color="#2e7d32")
    ax.set_xlim(42, 24)                        # the canal to the left, as the section in skraaning_snitt
    ax.set_ylim(-6.5, 1.5)
    ax.set_aspect("equal")
    ax.set_xlabel("v (m) fra akse 9 (Fjordgata) mot kanalen")
    ax.set_ylabel("Kote (NN2000)")
    ax.set_title("Kanalkanten i snitt A: plate, kantbjelke, plastring og de kritiske glideflatene, middels leire "
                 "(lag og slam antatt, se skraaning.json)", fontsize=9)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2, fontsize=7)
    fig.subplots_adjust(left=0.05, right=0.98, top=0.94, bottom=0.2)
    from figure_io import save_figure
    save_figure(fig, out_stem)
    print(f"wrote {out_stem}.svg/.png")


def gp_num(x) -> str:
    """Number with a decimal comma and a proper minus sign, for figure text."""
    s = f"{x:g}".replace(".", ",")
    return s.replace("-", "−")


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
    ap.add_argument("--edge", action="store_true",
                    help="run only the canal edge study with the edge beam (kanalkant in the data file)")
    ap.add_argument("--workers", type=int, default=None, help="number of processes (default: all cores)")
    ap.add_argument("--plot-only", action="store_true",
                    help="with --edge: only draw the figure from kanalkant_resultat.json, without computing")
    args = ap.parse_args(argv)
    p = Path(args.data)
    d = load_inputs(p)
    L = d["lag"]
    clays = [("bløt", L["leire"]["su_topp_kPa"][0], L["leire"]["su_okning_kPa_per_m"][0]),
             ("middels", L["leire"]["su_topp_kPa"][1], L["leire"]["su_okning_kPa_per_m"][1]),
             ("fast", L["leire"]["su_topp_kPa"][2], L["leire"]["su_okning_kPa_per_m"][2])]
    fb = L["fyll_bunn"]["valgt"]
    variants = strip_variants(d)
    if args.edge:
        if args.plot_only:
            results = json.loads(p.with_name("kanalkant_resultat.json").read_text(encoding="utf-8"))["resultater"]
        else:
            results = edge_main(d, clays, variants, args.workers)
        if not args.no_plot:
            plot_edge(d, results, p.with_name("kanalkant_snitt"))
        return 0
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
