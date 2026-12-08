# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""
List references in the repo to photos that have left the image pipeline.

A photo leaves the pipeline when it is removed from Drive (see fetch_images.py and
removals.py). Its processed name (e.g. 20230112_101228_001.jpg) and its Drive ID may
still be written in notes, stokker.json or CSV files. This script searches every
.md, .json and .csv file in the repo (not temp/, secrets/ or the score CSVs, which
the pipeline cleans itself) and lists the files with such references. It only
reports; it changes nothing. score_all.py runs it at the end.

Usage (from the project root):
    uv run scripts/check_image_refs.py [--verbose]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as cfg  # noqa: E402
import removals  # noqa: E402
import scoring_state  # noqa: E402

NAME = re.compile(r"(?:\d{8}_\d{6}(?:_\d{3})?|UNPARSABLE_DATE_\d{3,})\.jpg")
DRIVE_ID = re.compile(r"[A-Za-z0-9_-]{25,}")
SUFFIXES = {".md", ".json", ".csv"}
SKIP_DIRS = {".git", "temp", "secrets", ".venv", "node_modules", ".claude"}
SKIP_FILES = {"scores_auto.csv", "scores_ram.csv", "scores_clip.csv", "scores_total.csv",
              "scores_manual.csv", "scores_manual_archive.csv", "weights_combined.json"}


def retired_names() -> set[str]:
    reg = cfg.PROCESSED_DIR / ".source_hashes.json"
    if not reg.exists():
        return set()
    return set(json.loads(reg.read_text(encoding="utf-8")).get("retired", {}))


def repo_files(root: Path):
    skip = {cfg.BILDER_DIR.resolve(), cfg.DATA_DIR.resolve()}
    for dirpath, dirnames, filenames in os.walk(root):
        d = Path(dirpath)
        dirnames[:] = [n for n in dirnames if n not in SKIP_DIRS and (d / n).resolve() not in skip]
        for n in filenames:
            if Path(n).suffix.lower() in SUFFIXES and n not in SKIP_FILES:
                yield d / n


def find_refs(root: Path, names: set[str], ids: set[str]) -> dict[Path, list[tuple[int, str]]]:
    hits: dict[Path, list[tuple[int, str]]] = {}
    for p in repo_files(root):
        try:
            text = p.read_text(encoding="utf-8-sig")
        except (UnicodeDecodeError, OSError):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            found = [m for m in NAME.findall(line) if m in names] + \
                    [m for m in DRIVE_ID.findall(line) if m in ids]
            for f in found:
                hits.setdefault(p, []).append((n, f))
    return hits


def main(argv: list[str] | None = None) -> int:
    removals.stdout_utf8()
    ap = argparse.ArgumentParser(description="List references to photos that have left the pipeline.")
    ap.add_argument("--verbose", action="store_true", help="list every reference, not only the count per file")
    args = ap.parse_args(argv)
    names, ids = retired_names(), removals.removed_drive_ids()
    if not names and not ids:
        print("Ingen bilder er fjernet fra pipelinen.")
        scoring_state.summary("referanser: ingen fjernede bilder")
        return 0
    hits = find_refs(cfg.PROJECT_ROOT, names, ids)
    total = sum(len(v) for v in hits.values())
    print(f"{len(names)} pensjonerte navn og {len(ids)} fjernede Drive-ID-er; "
          f"{total} referanser i {len(hits)} filer:")
    for p, refs in sorted(hits.items()):
        print(f"  {p.relative_to(cfg.PROJECT_ROOT).as_posix()}: {len(refs)}")
        for n, ref in refs if args.verbose else refs[:3]:
            print(f"      linje {n}: {ref}")
    scoring_state.summary(f"referanser: {total} til fjernede bilder i {len(hits)} filer"
                          + (" (se check_image_refs.py --verbose)" if hits else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
