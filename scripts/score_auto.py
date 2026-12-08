# /// script
# requires-python = "==3.11.*"
# dependencies = [
#     "opencv-contrib-python==5.0.0.93",
#     "opencv-python==5.0.0.93",
#     "opencv-python-headless==5.0.0.93",
#     "pyiqa==0.1.16",
#     "torch==2.14.1",
#     "torchvision==0.29.1",
#     "timm==1.0.30",
#     "numpy==2.4.6",
#     "pillow==12.3.0",
# ]
# ///
"""
T42 – Råscore alle bilder og skriv data/scores_auto.csv.

Én rad per bilde. Først fjernes rader for bilder som ikke finnes i processed/ lenger
(se removals.py); manuelle scorer for dem flyttes til scores_manual_archive.csv.
Normalisering og total beregnes av build_scores.py (T48).

Bruk:
    python scripts/score_images.py             # score nye bilder
    python scripts/score_images.py --limit 10  # test med 10 bilder
"""

from __future__ import annotations

import warnings
warnings.filterwarnings("ignore", category=FutureWarning, module="transformers")

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import DATA_DIR, PROCESSED_DIR
import removals
import scoring_state
SCORES_AUTO = DATA_DIR / "scores_auto.csv"
SCORES_MANUAL = DATA_DIR / "scores_manual.csv"

COLUMNS = ["filnavn", "sharpness_raw", "exposure_raw", "brisque_raw", "musiq_raw"]


def _read_existing() -> set[str]:
    if not SCORES_AUTO.exists():
        return set()
    with SCORES_AUTO.open(newline="", encoding="utf-8") as f:
        return {row["filnavn"] for row in csv.DictReader(f)}


def _append_row(row: dict) -> None:
    SCORES_AUTO.parent.mkdir(parents=True, exist_ok=True)
    write_header = not SCORES_AUTO.exists()
    with SCORES_AUTO.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        if write_header:
            writer.writeheader()
        writer.writerow(row)


def main() -> None:
    parser = argparse.ArgumentParser(description="Råscore alle bilder (T42)")
    parser.add_argument("--limit", type=int, default=None,
                        help="Antall bilder å score (test-modus)")
    parser.add_argument("--dry-run", action="store_true", help="vis hva som ville skjedd, uten å endre noe")
    removals.add_cli_flags(parser)
    args = parser.parse_args()

    if not PROCESSED_DIR.exists():
        print(f"FEIL: Bildemapp finnes ikke: {PROCESSED_DIR}")
        sys.exit(1)

    pruned = removals.prune_scores(SCORES_AUTO, args.confirm_removals, args.dry_run)
    pruned_manual = removals.prune_scores(SCORES_MANUAL, args.confirm_removals, args.dry_run,
                                          archive=removals.MANUAL_ARCHIVE)
    gone = (f", {pruned} fjernet" if pruned else "") + \
           (f", {pruned_manual} manuelle arkivert" if pruned_manual else "")

    existing = _read_existing()
    images = sorted(PROCESSED_DIR.glob("*.jpg"), reverse=True)
    if args.limit:
        images = images[:args.limit]

    new_images = [img for img in images if img.name not in existing]
    print(f"{len(images)} bilder funnet, {len(existing)} allerede scoret, {len(new_images)} nye.")

    if args.dry_run:
        print("Tørrkjøring: ingenting scores.")
        return
    if not new_images:
        print("Ingenting å gjøre. Kjør build_scores.py for å oppdatere scores_total.csv.")
        scoring_state.summary("råscore: 0 nye bilder" + gone)
        return

    # Heavy imports only when there is work to do (MUSIQ loads PyTorch).
    print("Laster scoringsmodellene …", flush=True)
    from scoring.sharpness import sharpness_score
    from scoring.exposure import exposure_score
    from scoring.brisque import _raw_brisque
    from scoring.musiq import _raw_musiq

    for i, img in enumerate(new_images, 1):
        sharp = sharpness_score(img)
        exp   = exposure_score(img)
        brisq = _raw_brisque(img)
        musiq = _raw_musiq(img)

        row = {
            "filnavn":      img.name,
            "sharpness_raw": "" if sharp is None else f"{sharp:.4f}",
            "exposure_raw":  "" if exp   is None else f"{exp:.6f}",
            "brisque_raw":   "" if brisq is None else f"{brisq:.4f}",
            "musiq_raw":     "" if musiq is None else f"{musiq:.4f}",
        }
        _append_row(row)
        print(f"  [{i}/{len(new_images)}] {img.name}: "
              f"sharp={row['sharpness_raw']}  exp={row['exposure_raw']}  "
              f"brisque={row['brisque_raw']}  musiq={row['musiq_raw']}", flush=True)

    print(f"\nFerdig. Kjør build_scores.py for å regenerere scores_total.csv.")
    scoring_state.summary(f"råscore: {len(new_images)} nye bilder scoret" + gone)


if __name__ == "__main__":
    main()
