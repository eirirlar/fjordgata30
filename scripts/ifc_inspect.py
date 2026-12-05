# /// script
# requires-python = ">=3.10"
# dependencies = ["ifcopenshell"]
# ///
"""
Inspect an IFC model: storeys with elevations, and the building elements on one storey.

Prints the storeys, then for --storey a summary per element type and, with --detail,
one line per element with name, type, materials and quantities (length, width, height,
area, volume) and the element's placement (x, y, z in model units) when available.

Usage (from the project root):
    uv run scripts/ifc_inspect.py <model.ifc>
    uv run scripts/ifc_inspect.py <model.ifc> --storey "-1. etasje" [--detail] [--type IfcWall]
    uv run scripts/ifc_inspect.py <model.ifc> --storey "-1. etasje" --detail --csv out.csv
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter

QTY_KEYS = ("Length", "Width", "Height", "Depth", "Thickness", "NetSideArea", "NetArea",
            "GrossArea", "NetVolume", "GrossVolume")


def placement(element):
    """World coordinates of the element's local placement origin, or None."""
    try:
        import ifcopenshell.util.placement as up
        m = up.get_local_placement(element.ObjectPlacement)
        return tuple(round(float(v), 1) for v in m[:3, 3])
    except Exception:
        return None


def describe(element) -> dict:
    import ifcopenshell.util.element as ue
    mats = ue.get_materials(element) or []
    qtos = ue.get_psets(element, qtos_only=True)
    qty = {k: round(v, 3) for d in qtos.values() for k, v in d.items()
           if k in QTY_KEYS and isinstance(v, (int, float))}
    xyz = placement(element)
    return {
        "type": element.is_a(),
        "name": element.Name or "",
        "object_type": getattr(element, "ObjectType", "") or "",
        "materials": "; ".join(m.Name for m in mats if getattr(m, "Name", None)),
        **qty,
        "x": xyz[0] if xyz else "", "y": xyz[1] if xyz else "", "z": xyz[2] if xyz else "",
        "global_id": element.GlobalId,
    }


def main(argv: list[str] | None = None) -> int:
    import ifcopenshell
    import ifcopenshell.util.element as ue

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model")
    ap.add_argument("--storey", help="storey name, e.g. '-1. etasje'")
    ap.add_argument("--type", help="only this IFC class (subclasses included), e.g. IfcWall")
    ap.add_argument("--detail", action="store_true", help="one line per element")
    ap.add_argument("--csv", help="write the detail lines to this CSV file")
    args = ap.parse_args(argv)

    f = ifcopenshell.open(args.model)
    print(f"schema {f.schema}")
    storeys = sorted(f.by_type("IfcBuildingStorey"), key=lambda s: s.Elevation or 0)
    for s in storeys:
        print(f"storey {s.Name!r:20} elevation {s.Elevation}")
    if not args.storey:
        return 0
    match = [s for s in storeys if s.Name == args.storey]
    if not match:
        sys.exit(f"No storey named {args.storey!r}")
    elements = [e for e in ue.get_decomposition(match[0])
                if e.is_a("IfcElement") and (not args.type or e.is_a(args.type))]
    print(f"\n{args.storey}: {len(elements)} elements")
    for (t, ot), n in Counter((e.is_a(), getattr(e, "ObjectType", "") or "") for e in elements).most_common():
        print(f"  {n:4} {t} {ot}")
    if args.detail or args.csv:
        rows = [describe(e) for e in elements]
        if args.detail:
            for r in rows:
                print("  " + " | ".join(f"{k}={v}" for k, v in r.items() if v != ""))
        if args.csv:
            keys = sorted({k for r in rows for k in r}, key=lambda k: (k not in ("type", "name"), k))
            with open(args.csv, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=keys)
                w.writeheader()
                w.writerows(rows)
            print(f"\nwrote {args.csv} ({len(rows)} rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
