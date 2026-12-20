"""Inventory counts and facade areas for reuse mapping (prosjektering/ombruk/inventar.md).

Usage:
  uv run scripts/ombruk_inventar.py count
  uv run scripts/ombruk_inventar.py areas

Inputs: count reads bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt (in git).
Drawing counts and pixel coordinates are hardcoded (read by hand from the
facade drawings E-01..E-04, E-07, E-08). No files under temp/ are needed.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def count():
    """Count window/door IDs in the condition survey and sum counts read from drawings."""

    text = Path(ROOT / "bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt").read_text(encoding="utf-8")
    ids = set(re.findall(r"\b([NS])[-.]V(\d+)\b", text))
    north = sorted(int(n) for f, n in ids if f == "N")
    south = sorted(int(n) for f, n in ids if f == "S")
    doors = sorted(set(re.findall(r"\bYD-(\d)\b", text)))
    print("north window ids", len(north), north[0], north[-1])
    print("south window ids", len(south), south[0], south[-1])
    print("exterior doors", doors)

    # Per floor counts in survey text (234.1-234.6): windows and lemmer/porter
    per_floor_windows = {"U": 2, "1": 12, "2": 7, "3": 4, "4": 4, "5": 4}
    per_floor_ports = {"U": 3, "2": 4, "3": 4, "4": 4, "5": 4}
    print("windows per floor sum", sum(per_floor_windows.values()))
    print("ports/lemmer sum", sum(per_floor_ports.values()))

    # Counted from drawings E-03/E-04 (existing) and E-07/E-08 (planned)
    north_existing = {"U": 2, "1": 8, "2": 3, "3": 2, "4": 2, "5": 2}
    south_existing = {"1": 4, "2": 4, "3": 2, "4": 2, "5": 2}
    north_planned = {"U": 1, "1": 4, "2": 2, "3": 2, "4": 2, "5": 2}
    south_planned_upper = {"2": 4, "3": 2, "4": 2, "5": 2}
    print("north existing", sum(north_existing.values()))
    print("south existing", sum(south_existing.values()))
    print("drawing total existing", sum(north_existing.values()) + sum(south_existing.values()))
    for fl in north_existing:
        s = north_existing[fl] + south_existing.get(fl, 0)
        print(" floor", fl, "drawing", s, "survey", per_floor_windows[fl])
    print("north planned", sum(north_planned.values()),
          "-> removed north", sum(north_existing.values()) - sum(north_planned.values()))
    print("south upper existing", sum(v for k, v in south_existing.items() if k != "1"),
          "planned", sum(south_planned_upper.values()))

    # Interior doors (survey 244.1-244.6)
    interior = {"U": 1, "1": 18, "2": 43, "3": 1, "4": 0, "5": 1}
    print("interior doors", sum(interior.values()), "of which minilager 2. etg", 21)

    # Floor surfaces 2. etg (survey 255.3)
    print("2. etg tregulv", 100 + 70)


def scale(level_hi, y_hi, level_lo, y_lo):
    """Metres per displayed pixel from two level markers."""
    return (level_hi - level_lo) / (y_lo - y_hi)


def areas():
    """Rough facade areas from the existing facade drawings (estimates, +-15 %)."""

    def scale(level_hi, y_hi, level_lo, y_lo):
        """Metres per displayed pixel from two level markers."""
        return (level_hi - level_lo) / (y_lo - y_hi)


    # E-02 west: 17,01 at y=250, 4,70 at y=930
    s_w = scale(17.01, 250, 4.70, 930)
    west_w = (1920 - 345) * s_w
    west_h = (1025 - 345) * s_w
    print(f"E-02 scale {s_w*1000:.1f} mm/px; west TRP {west_w:.1f} x {west_h:.1f} m = {west_w*west_h:.0f} m2")

    # E-01 east: 17,1 at y=250, 4,7 at y=925
    s_e = scale(17.1, 250, 4.7, 925)
    f1 = (843 - 650) * (945 - 578)
    f2 = (1745 - 1433) * (787 - 527) + (1745 - 1380) * (1045 - 787)
    print(f"E-01 scale {s_e*1000:.1f} mm/px; east TRP field1 {f1*s_e**2:.0f} m2, field2 {f2*s_e**2:.0f} m2, sum {(f1+f2)*s_e**2:.0f} m2")

    # E-04 north: 17,1 at y=348, 0,0 at y=1280
    s_n = scale(17.1, 348, 0.0, 1280)
    n_w = (1637 - 670) * s_n
    n_h = (1145 - 400) * s_n
    print(f"E-04 scale {s_n*1000:.1f} mm/px; north wall gross {n_w:.1f} x {n_h:.1f} m = {n_w*n_h:.0f} m2")

    # E-03 south: 17,1 at y=357, 4,3 at y=1050
    s_s = scale(17.1, 357, 4.3, 1050)
    s_w_ = (1637 - 668) * s_s
    s_h = (1035 - 415) * s_s
    print(f"E-03 scale {s_s*1000:.1f} mm/px; south wall gross {s_w_:.1f} x {s_h:.1f} m = {s_w_*s_h:.0f} m2")

    # Natural stone to be dismantled in axis E-G: 25 m2 wall face (B&S post) x thickness 0,34-0,6 m
    for t in (0.34, 0.6):
        print(f"stone volume 25 m2 x {t} m = {25*t:.1f} m3")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("count", help="count windows/doors in survey text and drawings")
    sub.add_parser("areas", help="facade areas and stone volume")
    args = parser.parse_args()
    {"count": count, "areas": areas}[args.cmd]()


if __name__ == "__main__":
    main()
