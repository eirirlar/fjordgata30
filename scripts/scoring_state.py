"""
Shared state for the scoring pipeline: lets a step see whether its inputs changed.

data/scoring_state.json stores, per step, the SHA256 of each input and output
file from the last run. A step whose files all match is skipped. A missing
file is recorded as null, so a file that appears or disappears also counts as
a change. With no recorded state (first run after this was introduced) the
step runs once; calibrate_combined.py and build_scores.py are deterministic,
so that run gives the same result as before.

Steps report one line for score_all.py's summary via summary().
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import DATA_DIR  # noqa: E402
STATE_FILE = DATA_DIR / "scoring_state.json"
SUMMARY_PREFIX = "OPPSUMMERING:"


def _sha256(path: Path) -> str | None:
    if not path.exists():
        return None
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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


def summary(text: str) -> None:
    """One line for the summary at the end of score_all.py."""
    print(f"{SUMMARY_PREFIX} {text}", flush=True)
