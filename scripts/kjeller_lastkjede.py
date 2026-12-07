# /// script
# requires-python = ">=3.10"
# ///
"""
Run the load chain for the basement of Fjordgata 30 in the right order:

1. scripts/ifc_egenvekt.py        IFC "eksisterende" -> egenvekt_ifc_resultat.json (slow, ~4 min;
                                   skipped with --skip-ifc when the IFC extraction is unchanged)
2. scripts/kjeller_egenvekt_for.py   -> egenvekt_for_resultat.json   (dead weight before)
3. scripts/kjeller_egenvekt_etter.py -> egenvekt_etter_resultat.json (dead weight after)
4. scripts/kjeller_laster.py         -> laster_resultat.json         (loads before, after, in operation)

Run it whenever an input changes: egenvekt_ifc.json, egenvekt_etter.json or laster_bygg.json.

Usage (from the project root):
    uv run scripts/kjeller_lastkjede.py [--skip-ifc] [--ifc <path>]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

IFC = Path("temp/drive_fjordgata30/Arkiv/Forprosjekt_2025/Datarom FG30 2025/Entrepriseunderlag 2025/"
           "Vedlegg5_ifc-filer/IFC_20230929-Fjordgata eksisterende.ifc")
BASE = Path("prosjektering/kjeller/beregninger")


def run(args):
    print(">", " ".join(str(a) for a in args), flush=True)
    r = subprocess.run(["uv", "run", *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-2000:], sep="\n")
        raise SystemExit(f"failed: {args[0]}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skip-ifc", action="store_true", help="reuse egenvekt_ifc_resultat.json")
    ap.add_argument("--ifc", default=str(IFC))
    args = ap.parse_args(argv)
    if not args.skip_ifc:
        if not Path(args.ifc).exists():
            raise SystemExit(f"IFC not found: {args.ifc} (download from Drive, or use --skip-ifc)")
        run(["scripts/ifc_egenvekt.py", args.ifc, "--densities", BASE / "egenvekt_ifc.json",
             "--out", BASE / "egenvekt_ifc_resultat.json"])
    run(["scripts/kjeller_egenvekt_for.py"])
    run(["scripts/kjeller_egenvekt_etter.py"])
    run(["scripts/kjeller_laster.py"])
    print("ok: egenvekt_for_resultat.json, egenvekt_etter_resultat.json, laster_resultat.json", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
