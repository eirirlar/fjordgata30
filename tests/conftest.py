"""
Test setup: every test runs against a sandbox config (FG30_CONFIG), never the real
temp/bilder or data/. The config module reads FG30_CONFIG once at import, so the
sandbox has fixed paths for the whole session, and the `sandbox` fixture empties it
before each test.

Run from the project root:
    uv run --with pytest --with pillow pytest tests
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SANDBOX = Path(tempfile.mkdtemp(prefix="fg30_test_"))
CONFIG = SANDBOX / "config.json"
CONFIG.write_text(json.dumps({
    "bilder_dir": str(SANDBOX / "bilder"),
    "data_dir": str(SANDBOX / "data"),
    "drive_folders": ["folderAAAAAAAAAA", "folderBBBBBBBBBB"],
}), encoding="utf-8")
os.environ["FG30_CONFIG"] = str(CONFIG)
sys.path.insert(0, str(ROOT / "scripts"))

import config as cfg  # noqa: E402

assert cfg.BILDER_DIR == SANDBOX / "bilder", "config was imported before the sandbox was set up"


@pytest.fixture
def sandbox():
    for d in (cfg.BILDER_DIR, cfg.DATA_DIR):
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
    cfg.PROCESSED_DIR.mkdir()
    cfg.EXTRACTED_DIR.mkdir()
    yield cfg


def pytest_sessionfinish(session, exitstatus):
    shutil.rmtree(SANDBOX, ignore_errors=True)


def make_photo(path: Path, when: str | None, seed: int) -> Path:
    """A small JPEG with EXIF DateTimeOriginal ("YYYY:MM:DD HH:MM:SS"); seed makes the content unique."""
    from PIL import Image
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (64, 48), ((seed * 37) % 256, (seed * 91) % 256, (seed * 53) % 256))
    exif = Image.Exif()
    if when:
        exif.get_ifd(0x8769)[0x9003] = when
    img.save(path, "JPEG", exif=exif.tobytes(), quality=90)
    return path
