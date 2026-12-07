# /// script
# requires-python = ">=3.10"
# dependencies = ["ifcopenshell", "numpy"]
# ///
"""
Geometry of the concrete strip foundations from 1983 ("vanger", "labanker") between the stone wall and
the canal, read from the IFC model "eksisterende" (Fjordgata 30, T197.53).

The strips are modelled in the IFC as IfcSlab with material "Betong" below +2.0 in the zone between the
stone wall (v 19.45) and the canal (v 32.6). For each strip the script gives the u range, width, v range,
top and bottom at the wall end and the canal end, vertical thickness, volume and weight. The slabs with
material "Dekke" directly below the strips (unclear what they are) are listed separately.

Coordinates: u from axis A, v from axis 9 (grid from the IFC, see ifc_egenvekt.grid_frame), z as in the
model (close to NN2000, AN20/AN59).

Usage (from the project root):
    uv run scripts/kjeller_vanger_ifc.py <model.ifc> [--out <json>]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as ue
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from ifc_egenvekt import grid_frame, mesh_volume  # noqa: E402

OUT = Path("prosjektering/kjeller/beregninger/vanger_ifc.json")
GAMMA_CONCRETE = 25.0      # kN/m3, Eurocode 1-1, as in egenvekt_ifc.json
V_ZONE = (19.45, 33.5)     # stone wall to beyond the canal end of the building
U_ZONE = (-1.0, 18.5)


def strip(e, s, uv):
    sh = ifcopenshell.geom.create_shape(s, e)
    verts = np.array(sh.geometry.verts)
    xyz = verts.reshape(-1, 3)
    UV = np.array([uv(x * 1000, y * 1000) for x, y in xyz[:, :2]])
    u, v, z = UV[:, 0], UV[:, 1], xyz[:, 2]
    vol = mesh_volume(verts, np.array(sh.geometry.faces))
    v0, v1 = v.min(), v.max()
    near0, near1 = v < v0 + 0.6, v > v1 - 0.6
    length = v1 - v0
    return {
        "global_id": e.GlobalId,
        "navn": e.Name,
        "materiale": [m.Name for m in (ue.get_materials(e) or [])],
        "u": [round(float(u.min()), 2), round(float(u.max()), 2)],
        "v": [round(float(v0), 2), round(float(v1), 2)],
        "z_mur": [round(float(z[near0].min()), 2), round(float(z[near0].max()), 2)],
        "z_kanal": [round(float(z[near1].min()), 2), round(float(z[near1].max()), 2)],
        "volum_m3": round(float(vol), 2),
        "bredde_snitt_m": round(float(vol / length / ((z[near0].max() - z[near0].min() + z[near1].max() - z[near1].min()) / 2)), 2),
        "tykkelse_m": round(float(((z[near0].max() - z[near0].min()) + (z[near1].max() - z[near1].min())) / 2), 2),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ifc")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args(argv)
    f = ifcopenshell.open(args.ifc)
    uv = grid_frame(f)
    s = ifcopenshell.geom.settings()
    s.set(s.USE_WORLD_COORDS, True)
    strips, below = [], []
    for e in f.by_type("IfcSlab"):
        try:
            sh = ifcopenshell.geom.create_shape(s, e)
        except Exception:
            continue
        xyz = np.array(sh.geometry.verts).reshape(-1, 3)
        if xyz[:, 2].max() > 2.0:
            continue
        UV = np.array([uv(x * 1000, y * 1000) for x, y in xyz[:, :2]])
        if UV[:, 1].min() < V_ZONE[0] or UV[:, 1].max() > V_ZONE[1] or UV[:, 0].min() < U_ZONE[0] or UV[:, 0].max() > U_ZONE[1]:
            continue
        mats = [m.Name for m in (ue.get_materials(e) or [])]
        rec = strip(e, s, uv)
        if any("Betong" in m for m in mats):
            strips.append(rec)
        else:
            below.append(rec)
    strips.sort(key=lambda r: r["u"][0])
    below.sort(key=lambda r: r["u"][0])
    vol = sum(r["volum_m3"] for r in strips)
    out = {
        "_om": "Betongvangene fra 1983 mellom natursteinsmuren og kanalen, lest av IFC «eksisterende» med scripts/kjeller_vanger_ifc.py (T197.53). u fra akse A, v fra akse 9, z i modellens høydesystem (nær NN2000, AN20, AN59). Bredde_snitt er volum delt på lengde og middeltykkelse.",
        "kilde_ifc": Path(args.ifc).name,
        "vanger": strips,
        "antall": len(strips),
        "sum_volum_m3": round(vol, 2),
        "sum_vekt_kN": round(vol * GAMMA_CONCRETE),
        "skiver_under_vangene_uavklart": below,
    }
    Path(args.out).write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    for r in strips:
        print(r["u"], r["v"], r["z_mur"], r["z_kanal"], r["volum_m3"], r["bredde_snitt_m"], r["tykkelse_m"])
    print("below:")
    for r in below:
        print(r["navn"], r["materiale"], r["u"], r["v"], r["z_mur"], r["z_kanal"], r["volum_m3"])
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
