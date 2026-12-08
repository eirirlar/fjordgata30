"""
Read project config from config.json at project root.

Scripts import paths from here instead of hardcoding them:

    from config import PROCESSED_DIR, BILDER_DIR, EXTRACTED_DIR, DRIVE_FOLDERS, DATA_DIR

The environment variable FG30_CONFIG points at another config file (tests run the
whole pipeline in a sandbox this way). Relative paths in it are read from the
project root. Fields:
    bilder_dir     photos: originals, processed copies and the fetch log (default temp/bilder)
    data_dir       score CSVs, weights and scoring state (default data)
    drive_folders  Drive folder links or IDs, see fetch_images.py
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_CONFIG_FILE  = Path(os.environ.get("FG30_CONFIG") or _PROJECT_ROOT / "config.json")
_DEFAULTS     = {"bilder_dir": "temp/bilder", "data_dir": "data", "drive_folders": []}

_FOLDER_ID = re.compile(r"/folders/([^/?#]+)")
_BARE_ID   = re.compile(r"^[A-Za-z0-9_-]{10,}$")


def _load() -> dict:
    if _CONFIG_FILE.exists():
        return {**_DEFAULTS, **json.loads(_CONFIG_FILE.read_text(encoding="utf-8"))}
    if os.environ.get("FG30_CONFIG"):
        raise FileNotFoundError(f"FG30_CONFIG points at a missing file: {_CONFIG_FILE}")
    return _DEFAULTS


def _resolve(rel: str) -> Path:
    p = Path(rel)
    return p if p.is_absolute() else (_PROJECT_ROOT / p).resolve()


def _folder_id(ref: str) -> str:
    """Drive folder ID from a folder link or a bare ID."""
    ref = ref.strip()
    if _BARE_ID.match(ref):
        return ref
    m = _FOLDER_ID.search(ref)
    if not m:
        raise ValueError(f"config.json: no Drive folder ID in {ref!r}")
    return m.group(1)


_cfg = _load()

PROJECT_ROOT  = _PROJECT_ROOT
CONFIG_FILE   = _CONFIG_FILE
BILDER_DIR    = _resolve(_cfg["bilder_dir"])
DATA_DIR      = _resolve(_cfg["data_dir"])
PROCESSED_DIR = BILDER_DIR / "processed"
EXTRACTED_DIR = BILDER_DIR / "extracted"
REMOVED_DIR   = BILDER_DIR / "removed"
DRIVE_SYNC_FILE = BILDER_DIR / ".drive_sync.json"

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".heic", ".tiff", ".tif", ".bmp", ".webp", ".raw", ".cr2", ".nef", ".arw"}

# Label is bilder<N>, N = 1-based position in the list. Append new folders at the end.
DRIVE_FOLDERS: list[dict[str, str]] = [
    {"label": f"bilder{i}", "id": _folder_id(ref)}
    for i, ref in enumerate(_cfg["drive_folders"], start=1)
]
