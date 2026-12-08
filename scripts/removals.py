"""
Shared handling of photos that are removed from the image pipeline.

A photo leaves the pipeline when its file is deleted, trashed or moved out of the
Drive folders (fetch_images.py), and then its processed copy (process_images.py)
and its score rows (score_auto/ram/clip.py) follow. Nothing is deleted outright:

- originals and processed copies are moved to <bilder_dir>/removed/<date>/
- manual scores are moved to <data_dir>/scores_manual_archive.csv
- every removal is recorded in <bilder_dir>/removed/removed.json

Safeguard: a step stops when more than MAX_REMOVALS files, or more than
MAX_SHARE of them (and more than MIN_REMOVALS), would be removed in one run,
unless it is given --confirm-removals.
"""
from __future__ import annotations

import csv
import json
import shutil
import sys
from datetime import date
from pathlib import Path

import config as cfg

MAX_REMOVALS = 50
MAX_SHARE = 0.10
MIN_REMOVALS = 5
REMOVALS_LOG = cfg.REMOVED_DIR / "removed.json"
MANUAL_ARCHIVE = cfg.DATA_DIR / "scores_manual_archive.csv"


class TooManyRemovals(SystemExit):
    pass


def today() -> str:
    return date.today().isoformat()


def check_threshold(n_removed: int, n_total: int, confirm: bool, what: str) -> None:
    """Stop the run when too much would disappear at once (see the module doc)."""
    if confirm or n_removed == 0:
        return
    share = n_removed / n_total if n_total else 1.0
    if n_removed > MAX_REMOVALS or (share > MAX_SHARE and n_removed > MIN_REMOVALS):
        print(f"STOPP: {n_removed} av {n_total} {what} ville blitt fjernet ({share:.0%}). "
              f"Sjekk listen over, og kjør med --confirm-removals hvis det er riktig.", flush=True)
        raise TooManyRemovals(3)


def quarantine(src: Path, rel: str, day: str | None = None) -> Path:
    """Move src to removed/<day>/<rel>. An existing file there is never overwritten."""
    dst = cfg.REMOVED_DIR / (day or today()) / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    n = 1
    while dst.exists():
        dst = dst.with_name(f"{dst.stem}.{n}{dst.suffix}")
        n += 1
    shutil.move(str(src), str(dst))
    return dst


def load_log() -> list[dict]:
    if REMOVALS_LOG.exists():
        return json.loads(REMOVALS_LOG.read_text(encoding="utf-8"))
    return []


def record(entries: list[dict]) -> None:
    """Append removal records ({date, kind, ...}) to removed/removed.json."""
    if not entries:
        return
    log = load_log() + entries
    REMOVALS_LOG.parent.mkdir(parents=True, exist_ok=True)
    tmp = REMOVALS_LOG.with_suffix(".tmp")
    tmp.write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding="utf-8")
    tmp.replace(REMOVALS_LOG)


def removed_drive_ids() -> set[str]:
    """Drive IDs that have been removed from the pipeline and not come back."""
    gone: dict[str, bool] = {}
    for e in load_log():
        if e.get("drive_id"):
            gone[e["drive_id"]] = e["kind"] == "drive"
        if e.get("restored_drive_id"):
            gone[e["restored_drive_id"]] = False
    return {i for i, g in gone.items() if g}


REGISTER = cfg.DATA_DIR / "image_register.json"


def register_names() -> tuple[set[str], set[str]]:
    """(all names, retired names) from the naming register in git (see process_images.py)."""
    if not REGISTER.exists():
        return set(), set()
    reg = json.loads(REGISTER.read_text(encoding="utf-8"))
    return {e["name"] for e in reg["images"].values()}, set(reg.get("retired", {}))


def _line_terminator(path: Path) -> str:
    with path.open("rb") as f:
        return "\r\n" if b"\r\n" in f.readline() else "\n"


def prune_scores(path: Path, confirm: bool, dry_run: bool, archive: Path | None = None) -> int:
    """
    Remove rows of path (a CSV with column filnavn) for photos whose name is retired in
    the naming register (data/image_register.json): their original is confirmed gone
    from Drive. A photo that is only missing locally (not fetched or converted yet, as on
    a fresh checkout) keeps its rows, so nothing is scored again.

    With archive, the removed rows are appended there with the date (manual scores).
    Returns the number of photos whose rows were removed. Stops (see check_threshold)
    when too many photos would go.
    """
    if not path.exists():
        return 0
    known, retired = register_names()
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    in_csv = {r["filnavn"] for r in rows}
    unknown = in_csv - known - retired
    if known and unknown:
        print(f"ADVARSEL: {path.name} har {len(unknown)} navn som ikke står i {REGISTER.name}, "
              f"f.eks. {sorted(unknown)[0]}. Radene beholdes.", flush=True)
    gone = sorted(in_csv & retired)
    if not gone:
        return 0
    print(f"{path.name}: {len(gone)} bilder er pensjonert (originalen er fjernet fra Drive):", flush=True)
    for n in gone[:20]:
        print(f"  - {n}")
    if len(gone) > 20:
        print(f"  … og {len(gone) - 20} til")
    check_threshold(len(gone), len(in_csv), confirm, "bilder i " + path.name)
    if dry_run:
        print(f"  (tørrkjøring: {path.name} endres ikke)")
        return len(gone)
    gone_set = set(gone)
    keep = [r for r in rows if r["filnavn"] not in gone_set]
    if archive is not None:
        dropped = [{**r, "arkivert": today()} for r in rows if r["filnavn"] in gone_set]
        new_file = not archive.exists()
        with archive.open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames + ["arkivert"], lineterminator="\r\n")
            if new_file:
                w.writeheader()
            w.writerows(dropped)
        print(f"  {len(dropped)} rader flyttet til {archive.name}")
    # keep the file's own line ending, so an unchanged row gives an unchanged line
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator=_line_terminator(path))
        w.writeheader()
        w.writerows(keep)
    tmp.replace(path)
    print(f"  {len(rows) - len(keep)} rader fjernet fra {path.name}", flush=True)
    return len(gone)


def add_cli_flags(parser) -> None:
    parser.add_argument("--confirm-removals", action="store_true",
                        help="fjern selv om mange bilder forsvinner på en gang")


def stdout_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
