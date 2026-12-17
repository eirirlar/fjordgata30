"""
Shared state for the scoring pipeline: lets a step see whether its inputs changed.

data/scoring_state.json stores, per step, the SHA256 of each input and output
file from the last run. A step whose files all match is skipped. A missing
file is recorded as null, so a file that appears or disappears also counts as
a change. With no recorded state (first run after this was introduced) the
step runs once; calibrate_combined.py and build_scores.py are deterministic,
so that run gives the same result as before.

scores_clip.csv is not tracked. It is local (not in git), is made again by
score_clip.py on each machine, and its values can differ slightly between
machines. It follows from the photos (named in scores_auto.csv) and the tags
(scores_ram.csv), so the steps track those files instead. Before a step uses the
CLIP scores, clip_problem() checks that every photo has a score for every tag,
so an interrupted score_clip.py never gives results as if all were in place.

Steps report one line for score_all.py's summary via summary().
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import DATA_DIR  # noqa: E402
STATE_FILE = DATA_DIR / "scoring_state.json"
SCORES_AUTO = DATA_DIR / "scores_auto.csv"
SCORES_RAM = DATA_DIR / "scores_ram.csv"
SCORES_CLIP = DATA_DIR / "scores_clip.csv"
SUMMARY_PREFIX = "OPPSUMMERING:"


def _sha256(path: Path) -> str | None:
    if not path.exists():
        return None
    # Line endings do not count: the scripts write CRLF on Windows, git checks out LF
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def fingerprint(paths: list[Path], params: dict | None = None) -> dict:
    """Checksums of the given files (keyed by file name) plus any parameters that affect the result."""
    fp = {"files": {p.name: _sha256(p) for p in paths}}
    if params:
        fp["params"] = params
    return fp


def _load() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {}


def is_unchanged(step: str, fp: dict) -> bool:
    return _load().get(step) == fp


def changed_files(step: str, fp: dict) -> list[str]:
    """Names of files that differ from the recorded state (all, if the step has no state)."""
    old = _load().get(step)
    if old is None:
        return []
    old_files = old.get("files", {})
    changed = [name for name, h in fp["files"].items() if old_files.get(name) != h]
    if old.get("params") != fp.get("params"):
        changed.append("parametere")
    return changed


def save(step: str, fp: dict) -> None:
    state = _load()
    state[step] = fp
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def vocabulary() -> list[str]:
    """The tags score_clip.py scores every photo against: all tags in scores_ram.csv."""
    with SCORES_RAM.open(newline="", encoding="utf-8") as f:
        return sorted({row["tag"] for row in csv.DictReader(f)})


def photo_names() -> list[str]:
    """The photos that get a total score: all names in scores_auto.csv."""
    with SCORES_AUTO.open(newline="", encoding="utf-8") as f:
        return [row["filnavn"] for row in csv.DictReader(f)]


def clip_problem(clip: dict[str, dict[str, float]] | None) -> str | None:
    """
    Why the CLIP scores (read from scores_clip.csv, None when the file is missing)
    cannot be used, or None when every photo in scores_auto.csv has a score for every
    tag in the vocabulary.
    """
    fix = "Kjør score_clip.py (eller score_all.py) først."
    if clip is None:
        return f"{SCORES_CLIP.name} finnes ikke. Den ligger ikke i git og lages lokalt. {fix}"
    vocab = set(vocabulary())
    names = photo_names()
    missing = [n for n in names if n not in clip]
    partial = [n for n in names if n in clip and not vocab <= clip[n].keys()]
    if not missing and not partial:
        return None
    parts = []
    if missing:
        parts.append(f"{len(missing)} bilder mangler (f.eks. {missing[0]})")
    if partial:
        parts.append(f"{len(partial)} bilder mangler tagger (f.eks. {partial[0]})")
    return f"{SCORES_CLIP.name} er ufullstendig: {', '.join(parts)}. {fix}"


def summary(text: str) -> None:
    """One line for the summary at the end of score_all.py."""
    print(f"{SUMMARY_PREFIX} {text}", flush=True)
