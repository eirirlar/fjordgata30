"""Threshold, quarantine and pruning of score CSVs (removals.py)."""
from __future__ import annotations

import csv

import pytest

import removals


def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def read_names(path):
    with path.open(newline="", encoding="utf-8") as f:
        return [r["filnavn"] for r in csv.DictReader(f)]


@pytest.mark.parametrize("n,total,stops", [
    (0, 0, False), (2, 10, False), (5, 10, False), (6, 10, True),
    (50, 3000, False), (51, 3000, True), (60, 100000, True),
])
def test_threshold(n, total, stops):
    if stops:
        with pytest.raises(removals.TooManyRemovals):
            removals.check_threshold(n, total, False, "x")
        removals.check_threshold(n, total, True, "x")     # --confirm-removals
    else:
        removals.check_threshold(n, total, False, "x")


def test_quarantine_never_overwrites(sandbox, tmp_path):
    for i in range(2):
        src = tmp_path / f"f{i}.jpg"
        src.write_bytes(bytes([i]))
        removals.quarantine(src, "extracted/a/f.jpg", "2026-12-08")
    files = sorted(p.name for p in (sandbox.REMOVED_DIR / "2026-12-08" / "extracted" / "a").iterdir())
    assert files == ["f.1.jpg", "f.jpg"]


def test_prune_scores_and_archive_manual(sandbox):
    for n in ("a.jpg", "b.jpg"):
        (sandbox.PROCESSED_DIR / n).write_bytes(b"x")
    auto = sandbox.DATA_DIR / "scores_auto.csv"
    manual = sandbox.DATA_DIR / "scores_manual.csv"
    write_csv(auto, ["filnavn", "v"], [["a.jpg", 1], ["b.jpg", 2], ["c.jpg", 3]])
    write_csv(manual, ["filnavn", "score"], [["a.jpg", 5], ["c.jpg", 7]])
    assert removals.prune_scores(auto, False, dry_run=True) == 1
    assert read_names(auto) == ["a.jpg", "b.jpg", "c.jpg"]          # dry run: unchanged
    assert removals.prune_scores(auto, False, dry_run=False) == 1
    assert read_names(auto) == ["a.jpg", "b.jpg"]
    assert removals.prune_scores(manual, False, False, archive=removals.MANUAL_ARCHIVE) == 1
    assert read_names(manual) == ["a.jpg"]
    with removals.MANUAL_ARCHIVE.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["filnavn"] == "c.jpg" and rows[0]["score"] == "7" and rows[0]["arkivert"]
    assert removals.prune_scores(auto, False, False) == 0            # second run: nothing


def test_prune_keeps_line_endings(sandbox):
    (sandbox.PROCESSED_DIR / "a.jpg").write_bytes(b"x")
    path = sandbox.DATA_DIR / "scores_manual.csv"
    path.write_bytes(b"filnavn,score\na.jpg,5\nc.jpg,7\n")
    removals.prune_scores(path, False, False)
    assert path.read_bytes() == b"filnavn,score\na.jpg,5\n"


def test_prune_refuses_when_processed_is_empty(sandbox):
    auto = sandbox.DATA_DIR / "scores_auto.csv"
    write_csv(auto, ["filnavn", "v"], [["a.jpg", 1]])
    with pytest.raises(SystemExit):
        removals.prune_scores(auto, True, False)
    assert read_names(auto) == ["a.jpg"]


def test_prune_threshold(sandbox):
    (sandbox.PROCESSED_DIR / "keep.jpg").write_bytes(b"x")
    auto = sandbox.DATA_DIR / "scores_auto.csv"
    write_csv(auto, ["filnavn", "v"], [["keep.jpg", 0]] + [[f"g{i}.jpg", i] for i in range(10)])
    with pytest.raises(removals.TooManyRemovals):
        removals.prune_scores(auto, False, False)
    assert len(read_names(auto)) == 11
    assert removals.prune_scores(auto, True, False) == 10


def test_removed_drive_ids_and_restore(sandbox):
    removals.record([{"date": "d", "kind": "drive", "drive_id": "A"}, {"date": "d", "kind": "drive", "drive_id": "B"}])
    assert removals.removed_drive_ids() == {"A", "B"}
    removals.record([{"date": "d", "kind": "restored", "restored_drive_id": "A"}])
    assert removals.removed_drive_ids() == {"B"}
