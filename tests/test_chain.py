"""
The whole pipeline (score_all.py) in a sandbox with a fake Drive listing (FG30_FAKE_DRIVE).

Runs the real steps, models included, on 30 small test photos, so it takes several
minutes and needs ImageMagick. Skipped unless FG30_CHAIN=1:
    FG30_CHAIN=1 uv run --with pytest --with pillow pytest tests/test_chain.py -s
The scenarios build on each other and run in one test, in the order of the test plan;
k simulates a fresh checkout (no temp/bilder, data/ as committed, so without
scores_clip.csv, which is not in git).
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from conftest import ROOT, make_photo

pytestmark = pytest.mark.skipif(os.environ.get("FG30_CHAIN") != "1", reason="set FG30_CHAIN=1 (slow, runs the models)")

FOLDER_A, FOLDER_B = "folderAAAAAAAAAA", "folderBBBBBBBBBB"
N = 30


def make_noise_photo(path: Path, when: str, seed: int) -> Path:
    """A 320x240 photo with random blocks, so the quality metrics have something to measure."""
    from PIL import Image, ImageDraw
    make_photo(path, when, seed)
    rnd = random.Random(seed)
    img = Image.new("RGB", (320, 240), tuple(rnd.randrange(256) for _ in range(3)))
    d = ImageDraw.Draw(img)
    for _ in range(40):
        x, y = rnd.randrange(320), rnd.randrange(240)
        d.rectangle([x, y, x + rnd.randrange(80), y + rnd.randrange(60)], fill=tuple(rnd.randrange(256) for _ in range(3)))
    exif = Image.open(path).getexif()
    img.save(path, "JPEG", exif=exif.tobytes(), quality=90)
    return path


class FakeDrive:
    def __init__(self, root: Path, listing: Path):
        self.root, self.listing = root, listing
        self.files: dict[str, dict] = {}     # id -> file (with folder)
        self.fail: list[str] = []

    def add(self, fid: str, folder: str, when: str, seed: int, subdir: str = "", src: Path | None = None):
        if src is None:
            src = make_noise_photo(self.root / f"{fid}.jpg", when, seed)
        self.files[fid] = {"id": fid, "name": f"{fid}.jpg", "subdir": subdir, "folder": folder,
                           "md5Checksum": hashlib.md5(src.read_bytes()).hexdigest(),
                           "createdTime": "2026-12-01T10:00:00Z", "modifiedTime": "2026-12-01T10:00:00Z",
                           "src": str(src)}

    def write(self):
        folders: dict[str, list] = {FOLDER_A: [], FOLDER_B: []}
        for f in self.files.values():
            folders[f["folder"]].append({k: v for k, v in f.items() if k != "folder"})
        self.listing.write_text(json.dumps({"folders": folders, "fail": self.fail}), encoding="utf-8")


def run(*args: str, expect: int = 0) -> str:
    proc = subprocess.run(["uv", "run", "scripts/score_all.py", *args], cwd=ROOT, capture_output=True,
                          text=True, encoding="utf-8", errors="replace",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    out = proc.stdout + proc.stderr
    enc = getattr(sys.stdout, "encoding", None) or "utf-8"
    print(out[-3000:].encode(enc, "replace").decode(enc))
    assert proc.returncode == expect, out[-3000:]
    return out


def snapshot(cfg) -> dict[str, str]:
    """Checksums of everything the pipeline writes, except fetch times."""
    snap = {}
    for base in (cfg.BILDER_DIR, cfg.DATA_DIR):
        for p in sorted(base.rglob("*")):
            if p.is_file() and p.name != ".drive_sync.json":
                snap[p.relative_to(base.parent).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    if cfg.DRIVE_SYNC_FILE.exists():
        log = json.loads(cfg.DRIVE_SYNC_FILE.read_text(encoding="utf-8"))
        snap["sync"] = json.dumps({k: v["files"] for k, v in log["folders"].items()}, sort_keys=True)
    return snap


def names_in(path: Path) -> set[str]:
    with path.open(newline="", encoding="utf-8") as f:
        return {r["filnavn"] for r in csv.DictReader(f)}


def lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def register(cfg) -> dict:
    """The naming register in data/ (by_hash, retired) plus the local by_path cache."""
    reg = json.loads((cfg.DATA_DIR / "image_register.json").read_text(encoding="utf-8"))
    local = json.loads((cfg.PROCESSED_DIR / ".source_hashes.json").read_text(encoding="utf-8"))
    return {"by_hash": {h: e["name"] for h, e in reg["images"].items()}, "retired": reg["retired"],
            "by_path": local["by_path"]}


def name_of(cfg, fid: str) -> str:
    reg = register(cfg)
    for path, (_s, _m, sha, *_r) in reg["by_path"].items():
        if Path(path).stem == fid:
            return reg["by_hash"][sha]
    raise KeyError(fid)


def test_chain(sandbox, tmp_path):
    cfg = sandbox
    drive = FakeDrive(tmp_path, tmp_path / "listing.json")
    os.environ["FG30_FAKE_DRIVE"] = str(drive.listing)
    for i in range(N):
        when = "2026:12:01 10:00:00" if i < 2 else f"2026:12:01 10:{i:02d}:30"   # p00 and p01 in the same second
        drive.add(f"p{i:02d}", FOLDER_A, when, i, subdir="sub" if i % 3 == 0 else "")
    drive.write()
    with (cfg.DATA_DIR / "scores_manual.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["filnavn", "score"])
        w.writerows([["20261201_100000.jpg", 5], ["20261201_100000_001.jpg", 6]] +
                    [[f"20261201_10{i:02d}30.jpg", 1 + i % 9] for i in range(2, N)])
    auto, ram, clip = (cfg.DATA_DIR / f"scores_{k}.csv" for k in ("auto", "ram", "clip"))
    day = __import__("removals").today()

    # a. starting point
    run("--fetch")
    assert len(list(cfg.PROCESSED_DIR.glob("*.jpg"))) == N
    assert len(names_in(auto)) == N and len(names_in(clip)) == N
    p01, p05 = name_of(cfg, "p01"), name_of(cfg, "p05")
    assert {name_of(cfg, "p00"), p01} == {"20261201_100000.jpg", "20261201_100000_001.jpg"}

    # b. two removed: quarantine, gone from processed/ and the scores, the rest unchanged
    before = {p: lines(p) for p in (auto, ram, clip)}
    for fid in ("p01", "p05"):
        del drive.files[fid]
    drive.write()
    run("--fetch")
    assert (cfg.REMOVED_DIR / day / "extracted" / "bilder1" / "p01.jpg").exists()
    assert (cfg.REMOVED_DIR / day / "processed" / p05).exists()
    assert not (cfg.PROCESSED_DIR / p01).exists() and not (cfg.PROCESSED_DIR / p05).exists()
    for p, old in before.items():
        assert lines(p) == [ln for ln in old if not ln.startswith((p01 + ",", p05 + ","))]
    assert names_in(cfg.DATA_DIR / "scores_manual_archive.csv") == {p01, p05}
    assert set(register(cfg)["retired"]) == {p01, p05}

    # c. one moved to another folder: same name, no new scoring
    before_auto = lines(auto)
    p07 = name_of(cfg, "p07")
    drive.files["p07"].update(folder=FOLDER_B, subdir="ny")
    drive.write()
    run("--fetch")
    assert (cfg.EXTRACTED_DIR / "bilder2" / "ny" / "p07.jpg").exists()
    assert name_of(cfg, "p07") == p07 and lines(auto) == before_auto

    # d. a removed photo restored: same name, scored again
    drive.add("p05", FOLDER_A, "", 0, src=tmp_path / "p05.jpg")
    drive.write()
    run("--fetch")
    assert (cfg.PROCESSED_DIR / p05).exists() and p05 in names_in(auto) and p05 not in register(cfg)["retired"]

    # e. a new photo in the same second as a retired name: a new number
    drive.add("p30", FOLDER_A, "2026:12:01 10:00:00", 30)
    drive.write()
    run("--fetch")
    assert name_of(cfg, "p30") == "20261201_100000_002.jpg"

    # f. the listing fails: nothing changes, and the run fails
    snap = snapshot(cfg)
    del drive.files["p02"]
    drive.fail = [FOLDER_A]
    drive.write()
    run("--fetch", expect=1)
    assert snapshot(cfg) == snap
    drive.fail = []

    # i. --dry-run with a pending removal: nothing changes
    drive.write()
    run("--fetch", "--dry-run")
    assert snapshot(cfg) == snap
    run("--fetch")                                  # carry out the p02 removal

    # j. a photo that is also in a zip file: no new name; the zip is retired as a local copy
    zpath = cfg.BILDER_DIR / "drive-download-20261201T000000Z-1-001.zip"
    with zipfile.ZipFile(zpath, "w") as z:
        z.write(tmp_path / "p03.jpg", "p03_zip.jpg")
    names_before = {p.name for p in cfg.PROCESSED_DIR.glob("*.jpg")}
    run("--fetch")
    assert {p.name for p in cfg.PROCESSED_DIR.glob("*.jpg")} == names_before
    subprocess.run(["uv", "run", "scripts/process_images.py", "--retire-local-copies"], cwd=ROOT, check=True,
                   env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    assert not zpath.exists() and not (cfg.EXTRACTED_DIR / "p03_zip.jpg").exists()
    assert (cfg.REMOVED_DIR / day / zpath.name).exists()
    assert {p.name for p in cfg.PROCESSED_DIR.glob("*.jpg")} == names_before

    # g. 60 % gone: stops; goes through with --confirm-removals
    snap = snapshot(cfg)
    ids = sorted(drive.files)
    for fid in ids[: int(len(ids) * 0.6)]:
        del drive.files[fid]
    drive.write()
    run("--fetch", expect=3)
    assert snapshot(cfg) == snap
    run("--fetch", "--confirm-removals")
    assert len(list(cfg.PROCESSED_DIR.glob("*.jpg"))) == len(drive.files)
    assert names_in(auto) == {p.name for p in cfg.PROCESSED_DIR.glob("*.jpg")}

    # h. two identical runs: the second changes nothing
    run("--fetch")
    snap = snapshot(cfg)
    out = run("--fetch")
    assert snapshot(cfg) == snap
    assert "0 nye, 0 endret, 0 flyttet, 0 fjernet" in out

    # k. fresh checkout: temp/bilder is gone, data/ (register, scores) is as in git, and
    # scores_clip.csv (not in git) is gone. Same names, the CLIP scores are made again,
    # nothing else is scored again, and weights and total scores are unchanged.
    def committed():
        return {p.name: p.read_bytes() for p in cfg.DATA_DIR.iterdir() if p.is_file() and p != clip}
    data_before = committed()
    names_before = {p.name for p in cfg.PROCESSED_DIR.glob("*.jpg")}
    shutil.rmtree(cfg.BILDER_DIR)
    clip.unlink()
    out = run("--fetch")
    assert {p.name for p in cfg.PROCESSED_DIR.glob("*.jpg")} == names_before
    assert committed() == data_before
    assert names_in(clip) == names_before
    for line in ("råscore: 0 nye bilder", "tagging (RAM): 0 nye bilder",
                 f"CLIP: {len(names_before)} nye bilder scoret, 0 backfillet",
                 "kalibrering: uendret grunnlag", "totalscore: uendret"):
        assert line in out, line
