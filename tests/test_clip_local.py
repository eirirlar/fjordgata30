"""
scores_clip.csv is local (not in git): calibration and total score follow the photos,
tags, manual scores and weights, not the CLIP file, and never write results from a
missing or incomplete CLIP file (scoring_state.py).

The scenario runs calibrate_combined.py and build_scores.py with uv run in the sandbox,
so it takes some seconds.
"""
from __future__ import annotations

import csv
import os
import random
import shutil
import subprocess

import pytest

import scoring_state
from conftest import ROOT

TAGS = ["beam", "floor", "roof", "wall"]
N = 12


def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def photo(i: int) -> str:
    return f"20261201_10{i:02d}00.jpg"


def write_auto(cfg, n: int):
    rnd = random.Random(1)
    write_csv(cfg.DATA_DIR / "scores_auto.csv", ["filnavn", "sharpness_raw", "exposure_raw", "brisque_raw", "musiq_raw"],
              [[photo(i), *(f"{rnd.uniform(1, 100):.3f}" for _ in range(4))] for i in range(n)])


def write_ram(cfg, n: int, tags=TAGS):
    write_csv(cfg.DATA_DIR / "scores_ram.csv", ["filnavn", "tag"],
              [[photo(i), t] for i in range(n) for t in tags if (i + tags.index(t)) % 2 == 0 or t == tags[-1]])


def write_clip(cfg, n: int, tags=TAGS, noise: float = 0.0):
    rnd = random.Random(2)
    rows = [[photo(i), t, f"{0.2 + 0.01 * ((i * 7 + j * 3) % 13) + noise * rnd.random():.4f}"]
            for i in range(n) for j, t in enumerate(tags)]
    write_csv(cfg.DATA_DIR / "scores_clip.csv", ["filnavn", "tag", "clip_score"], rows)


def write_manual(cfg, n: int, bump: int = 0):
    write_csv(cfg.DATA_DIR / "scores_manual.csv", ["filnavn", "score"],
              [[photo(i), 1 + (i * 5 + bump) % 9] for i in range(n)])


def outputs(cfg) -> dict[str, bytes | None]:
    files = ("weights_combined.json", "scores_total.csv", "scoring_state.json")
    return {f: (cfg.DATA_DIR / f).read_bytes() if (cfg.DATA_DIR / f).exists() else None for f in files}


def run(script: str, expect: int = 0) -> str:
    proc = subprocess.run(["uv", "run", f"scripts/{script}"], cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    out = proc.stdout + proc.stderr
    assert proc.returncode == expect, out[-2000:]
    return out


def both(expect: int = 0) -> str:
    return run("calibrate_combined.py", expect) + run("build_scores.py", expect)


def test_clip_problem(sandbox):
    write_auto(sandbox, 3)
    write_ram(sandbox, 3)
    assert scoring_state.vocabulary() == TAGS
    assert "finnes ikke" in scoring_state.clip_problem(None)
    full = {photo(i): {t: 0.2 for t in TAGS} for i in range(3)}
    assert scoring_state.clip_problem(full) is None
    assert scoring_state.clip_problem({**full, "extra.jpg": {"old tag": 0.1}}) is None
    assert "1 bilder mangler (f.eks. " + photo(2) in scoring_state.clip_problem(
        {k: v for k, v in full.items() if k != photo(2)})
    partial = {**full, photo(1): {t: 0.2 for t in TAGS[:-1]}}
    assert "1 bilder mangler tagger" in scoring_state.clip_problem(partial)


@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv")
def test_clip_is_local(sandbox):
    cfg = sandbox
    clip = cfg.DATA_DIR / "scores_clip.csv"
    write_auto(cfg, N)
    write_ram(cfg, N)
    write_clip(cfg, N)
    write_manual(cfg, N)
    out = both()
    assert "kalibrering: kjørt" in out and "totalscore: oppdatert" in out
    committed = outputs(cfg)

    # fresh checkout: no CLIP file, nothing else changed -> both skip, nothing written
    clip.unlink()
    out = both()
    assert "kalibrering: uendret" in out and "totalscore: uendret" in out
    assert outputs(cfg) == committed

    # another machine: slightly different CLIP values -> still skipped
    write_clip(cfg, N, noise=0.001)
    out = both()
    assert "kalibrering: uendret" in out and "totalscore: uendret" in out
    assert outputs(cfg) == committed

    # a new manual score without a CLIP file: both stop, nothing written
    clip.unlink()
    write_manual(cfg, N, bump=1)
    assert "finnes ikke" in run("calibrate_combined.py", expect=1)
    assert "finnes ikke" in run("build_scores.py", expect=1)
    assert outputs(cfg) == committed

    # an interrupted CLIP run (a photo missing): stops
    write_clip(cfg, N - 1)
    assert "1 bilder mangler" in run("calibrate_combined.py", expect=1)
    assert outputs(cfg) == committed

    # complete again: calibrated and built
    write_clip(cfg, N)
    out = both()
    assert "kalibrering: kjørt" in out and "totalscore: oppdatert" in out
    after_manual = outputs(cfg)
    assert after_manual["weights_combined.json"] != committed["weights_combined.json"]

    # a new tag: stops until CLIP has it for every photo, then uses it
    tags = TAGS + ["window"]
    write_ram(cfg, N, tags)
    assert "mangler tagger" in run("calibrate_combined.py", expect=1)
    assert outputs(cfg) == after_manual
    write_clip(cfg, N, tags)
    both()
    assert '"window"' in (cfg.DATA_DIR / "weights_combined.json").read_text(encoding="utf-8")

    # a new photo: stops until CLIP has scored it, then it gets a total
    write_auto(cfg, N + 1)
    write_ram(cfg, N + 1, tags)
    before = outputs(cfg)
    assert "1 bilder mangler" in run("build_scores.py", expect=1)
    assert outputs(cfg) == before
    write_clip(cfg, N + 1, tags)
    both()
    with (cfg.DATA_DIR / "scores_total.csv").open(newline="", encoding="utf-8") as f:
        assert photo(N) in {r["filnavn"] for r in csv.DictReader(f)}


def test_line_endings_do_not_count(tmp_path):
    """A file written with CRLF on Windows matches the LF version that git checks out."""
    f = tmp_path / "weights.json"
    f.write_bytes(b"{\r\n  1\r\n}\r\n")
    before = scoring_state.fingerprint([f])
    f.write_bytes(b"{\n  1\n}\n")
    assert scoring_state.fingerprint([f]) == before
    f.write_bytes(b"{\n  2\n}\n")
    assert scoring_state.fingerprint([f]) != before
