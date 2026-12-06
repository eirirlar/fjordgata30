# /// script
# requires-python = ">=3.10"
# dependencies = ["ifcopenshell", "numpy"]
# ///
"""
Volume and dead weight of the building elements in an IFC model, per storey, zone and material
(Fjordgata 30, T197.48).

Each element's geometry is triangulated in world coordinates; the volume is taken from the IFC
quantity (NetVolume/GrossVolume) when present, otherwise from the closed mesh. The element is
placed in the grid (u from axis A, v from axis 9) using the IFC grid axes. Elements longer than 1 m
along v are split between the zones in proportion to their length in each; smaller elements go to the
zone of their centroid. Densities per material come from a JSON file.

Usage (from the project root):
    uv run scripts/ifc_egenvekt.py <model.ifc> --densities <json> [--out <json>]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as ue
import ifcopenshell.util.placement as up
import numpy as np


def grid_frame(f):
    """Return a function (x, y) -> (u, v) in metres from the IFC grid axes A and 9."""
    axes = {}
    for g in f.by_type("IfcGrid"):
        M = up.get_local_placement(g.ObjectPlacement)
        for a in list(g.UAxes) + list(g.VAxes):
            pts = [M @ np.array([p.Coordinates[0], p.Coordinates[1], 0, 1]) for p in a.AxisCurve.Points]
            axes.setdefault(a.AxisTag, (pts[0][:2], pts[1][:2]))

    def dist(p, line):
        a, b = line
        d = (b - a) / np.linalg.norm(b - a)
        w = p - a
        return w[0] * d[1] - w[1] * d[0]

    sign_u = -1.0 if dist(axes["G"][0], axes["A"]) < 0 else 1.0
    sign_v = -1.0 if dist(axes["1"][0], axes["9"]) < 0 else 1.0
    scale = 1000.0                                   # grid in mm

    def uv(x_mm, y_mm):
        p = np.array([x_mm, y_mm])
        return sign_u * dist(p, axes["A"]) / scale, sign_v * dist(p, axes["9"]) / scale
    return uv


def mesh_volume(verts, faces):
    v = verts.reshape(-1, 3)
    t = faces.reshape(-1, 3)
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    return abs(np.einsum("ij,ij->i", a, np.cross(b, c)).sum()) / 6.0


def zone_of(u, v, zones):
    for z in zones:
        if z["u"][0] <= u <= z["u"][1] and z["v"][0] <= v <= z["v"][1]:
            return z["navn"]
    return "utenfor"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ifc")
    ap.add_argument("--densities", required=True)
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    cfg = json.loads(Path(args.densities).read_text(encoding="utf-8"))
    dens, zones = cfg["densitet_kN_m3"], cfg["soner"]
    f = ifcopenshell.open(args.ifc)
    uv = grid_frame(f)
    settings = ifcopenshell.geom.settings()
    settings.set(settings.USE_WORLD_COORDS, True)
    unit = 1000.0 if f.by_type("IfcSIUnit") and any(
        u.UnitType == "LENGTHUNIT" and u.Prefix == "MILLI" for u in f.by_type("IfcSIUnit")) else 1.0
    agg = defaultdict(lambda: {"volum_m3": 0.0, "vekt_kN": 0.0, "antall": 0})
    unknown = defaultdict(float)
    skip_types = set(cfg.get("ekskluder_typer", []))
    skip_ids = set(cfg.get("ekskluder_global_id", {}))
    for el in f.by_type("IfcElement"):
        if not el.Representation or el.is_a() in skip_types or el.GlobalId in skip_ids:
            continue
        storey = ue.get_container(el)
        sname = storey.Name if storey else "?"
        mats = ue.get_materials(el)
        mname = mats[0].Name if mats else ""
        try:
            sh = ifcopenshell.geom.create_shape(settings, el)
        except Exception:
            continue
        verts = np.array(sh.geometry.verts)
        if verts.size == 0:
            continue
        xyz = verts.reshape(-1, 3)
        cx, cy = xyz[:, 0].mean(), xyz[:, 1].mean()
        # world coords come in metres from ifcopenshell; the grid helper expects model units (mm)
        u, v = uv(cx * 1000.0, cy * 1000.0)
        vs = np.array([uv(x * 1000.0, y * 1000.0)[1] for x, y in xyz[:, :2]])
        v_lo, v_hi = float(vs.min()), float(vs.max())
        qto = ue.get_psets(el, qtos_only=True)
        vol = None
        for q in qto.values():
            vol = q.get("NetVolume") or q.get("GrossVolume") or vol
        if vol is None:
            vol = mesh_volume(verts, np.array(sh.geometry.faces))
        rho = dens.get(mname)
        if rho is None:
            unknown[mname] += vol
            rho = dens.get("_ukjent", 0.0)
        # split the element between the zones in proportion to its length along v
        # (elements longer than 1 m along v); smaller elements go to the zone of the centroid
        shares = {}
        if v_hi - v_lo > 1.0 and zone_of(u, v, zones) != "utenfor":
            for zz in zones:
                ov = max(0.0, min(v_hi, zz["v"][1]) - max(v_lo, zz["v"][0]))
                if ov > 0:
                    shares[zz["navn"]] = ov / (v_hi - v_lo)
            rest = 1.0 - sum(shares.values())
            if rest > 1e-6:
                shares["utenfor"] = rest
        if not shares:
            shares = {zone_of(u, v, zones): 1.0}
        for z, fr in shares.items():
            key = (sname, z, el.is_a(), mname)
            a = agg[key]
            a["volum_m3"] += vol * fr
            a["vekt_kN"] += vol * rho * fr
            a["antall"] += fr
    rows = [{"etasje": k[0], "sone": k[1], "type": k[2], "materiale": k[3],
             "antall": round(a["antall"], 2), "volum_m3": round(a["volum_m3"], 2), "vekt_kN": round(a["vekt_kN"])}
            for k, a in sorted(agg.items())]
    res = {"elementer": rows, "materialer_uten_densitet_m3": {k: round(x, 1) for k, x in unknown.items()}}
    text = json.dumps(res, indent=1, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
