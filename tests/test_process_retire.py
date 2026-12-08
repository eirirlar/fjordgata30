"""Naming and retirement in process_images.py: register in git, retirement only when gone from Drive."""
from __future__ import annotations

import hashlib
import json

from conftest import make_photo

import process_images as pi


def new_state():
    return {"by_hash": {}, "by_path": {}, "md5": {}, "retired": {}}


def run_plan(state, images):
    plan = pi.plan_filenames(images, {}, state, bootstrap=False)
    for p in images:   # stand-in for the Drive md5 the fetch log gives
        sha = state["by_path"][p.relative_to(pi.BILDER_DIR).as_posix()][2]
        state["md5"][sha] = hashlib.md5(p.read_bytes()).hexdigest()
    for _src, name, convert in plan:      # stand-in for the conversion
        if convert:
            (pi.PROCESSED_DIR / name).write_bytes(b"jpg")
            state["retired"].pop(name, None)
    return plan


def md5s(*paths):
    return {hashlib.md5(p.read_bytes()).hexdigest() for p in paths}


def test_retire_restore_and_new_photo_in_same_second(sandbox):
    ex = sandbox.EXTRACTED_DIR / "bilder1"
    a = make_photo(ex / "a.jpg", "2026:12:01 10:00:00", 1)
    b = make_photo(ex / "b.jpg", "2026:12:01 10:00:00", 2)     # same second as a
    c = make_photo(ex / "c.jpg", "2026:12:02 11:00:00", 3)
    state = new_state()
    plan = run_plan(state, [a, b, c])
    names = {p.name: n for p, n, _c in plan}
    assert sorted(names.values()) == ["20261201_100000.jpg", "20261201_100000_001.jpg", "20261202_110000.jpg"]

    # b is removed from Drive: gone from the log and from extracted/
    b_name, b_bytes = names["b.jpg"], b.read_bytes()
    log = md5s(a, c)
    b.unlink()
    run_plan(state, [a, c])
    stale, retire = pi.find_retired([a, c], state, log)
    assert stale == ["extracted/bilder1/b.jpg"] and retire == {b_name: ["extracted/bilder1/b.jpg"]}
    records = pi.retire_names(state, stale, retire, "2026-12-08")
    assert not (pi.PROCESSED_DIR / b_name).exists()
    assert (sandbox.REMOVED_DIR / "2026-12-08" / "processed" / b_name).exists()
    assert records[0]["name"] == b_name and b_name in state["retired"]
    assert pi.find_retired([a, c], state, log) == ([], {})            # second run: nothing

    # a new photo in the same second gets a new number, never the retired name
    d = make_photo(ex / "d.jpg", "2026:12:01 10:00:00", 4)
    plan = run_plan(state, [a, c, d])
    assert [n for p, n, _c in plan if p == d] == ["20261201_100000_002.jpg"]

    # b comes back: same name, converted again
    b.write_bytes(b_bytes)
    plan = run_plan(state, [a, b, c, d])
    assert [(n, conv) for p, n, conv in plan if p == b] == [(b_name, True)]
    assert b_name not in state["retired"]


def test_missing_locally_but_on_drive_is_not_retired(sandbox):
    """A fresh checkout: the original is in the fetch log but not (yet) in extracted/."""
    ex = sandbox.EXTRACTED_DIR / "bilder1"
    a = make_photo(ex / "a.jpg", "2026:12:01 10:00:00", 1)
    state = new_state()
    run_plan(state, [a])
    log = md5s(a)
    a.unlink()
    assert pi.find_retired([], state, log)[1] == {}
    assert pi.find_retired([], state, None)[1] == {}                 # incomplete log: nothing retired
    assert pi.find_retired([], state, set())[1] == {"20261201_100000.jpg": ["extracted/bilder1/a.jpg"]}


def test_unknown_md5_is_never_retired(sandbox):
    """A processed photo without any original (no Drive md5) keeps its name."""
    state = new_state()
    state["by_hash"]["x" * 64] = "20200101_000000.jpg"
    assert pi.find_retired([], state, set())[1] == {}


def test_copy_elsewhere_keeps_the_name(sandbox):
    ex = sandbox.EXTRACTED_DIR
    a = make_photo(ex / "bilder1" / "a.jpg", "2026:12:01 10:00:00", 1)
    a2 = ex / "bilder1" / "ny" / "a.jpg"
    a2.parent.mkdir()
    a2.write_bytes(a.read_bytes())
    state = new_state()
    run_plan(state, [a, a2])
    a.unlink()
    run_plan(state, [a2])
    stale, retire = pi.find_retired([a2], state, md5s(a2))
    assert stale == ["extracted/bilder1/a.jpg"] and retire == {}
    pi.retire_names(state, stale, retire, "2026-12-08")
    assert list(state["by_path"]) == ["extracted/bilder1/ny/a.jpg"]


def test_numbering_does_not_depend_on_listing_order(sandbox):
    ex = sandbox.EXTRACTED_DIR / "bilder1"
    photos = [make_photo(ex / f"p{i}.jpg", "2026:12:01 10:00:00", i) for i in range(4)]
    s1, s2 = new_state(), new_state()
    n1 = {p.name: n for p, n, _c in pi.plan_filenames(photos, {}, s1, False)}
    for p in pi.PROCESSED_DIR.glob("*.jpg"):
        p.unlink()
    n2 = {p.name: n for p, n, _c in pi.plan_filenames(list(reversed(photos)), {}, s2, False)}
    assert n1 == n2


def test_register_round_trip_and_migration(sandbox):
    ex = sandbox.EXTRACTED_DIR / "bilder1"
    a = make_photo(ex / "a.jpg", "2026:12:01 10:00:00", 1)
    state = new_state()
    run_plan(state, [a])
    (pi.PROCESSED_DIR / "20200101_000000.jpg").write_bytes(b"orphan")   # processed photo without original
    # migration: old local file with everything, no register yet
    pi.SOURCE_HASHES.write_text(json.dumps({"by_hash": state["by_hash"], "by_path": state["by_path"],
                                            "retired": {}}), encoding="utf-8")
    loaded = pi.load_state()
    assert set(loaded["by_hash"].values()) == {"20261201_100000.jpg", "20200101_000000.jpg"}
    pi.save_state(loaded)
    text = pi.REGISTER.read_text(encoding="utf-8")
    assert json.loads(pi.SOURCE_HASHES.read_text(encoding="utf-8")) == {"by_path": state["by_path"]}
    again = pi.load_state()
    pi.save_state(again)
    assert pi.REGISTER.read_text(encoding="utf-8") == text                # stable file


def test_local_copies(sandbox):
    import zipfile
    ex = sandbox.EXTRACTED_DIR
    drive = make_photo(ex / "bilder1" / "a.jpg", "2026:12:01 10:00:00", 1)
    loose = ex / "a_copy.jpg"
    loose.write_bytes(drive.read_bytes())
    only_local = make_photo(ex / "b.jpg", "2026:12:01 10:00:00", 2)
    md5 = md5s(drive)
    z_ok = sandbox.BILDER_DIR / "ok.zip"
    with zipfile.ZipFile(z_ok, "w") as z:
        z.writestr("a_copy.jpg", drive.read_bytes())
        z.writestr("film.mp4", b"not an image")
    z_bad = sandbox.BILDER_DIR / "bad.zip"
    with zipfile.ZipFile(z_bad, "w") as z:
        z.writestr("b.jpg", only_local.read_bytes())
    files, zips = pi.local_copies({"extracted/bilder1/a.jpg"}, md5)
    assert files == [loose] and zips == [z_ok]


def test_refuses_to_rename_when_register_is_missing(sandbox, monkeypatch):
    """No register but processed/ has photos: stop instead of naming everything again."""
    import pytest
    make_photo(sandbox.EXTRACTED_DIR / "bilder1" / "a.jpg", "2026:12:01 10:00:00", 1)
    (pi.PROCESSED_DIR / "20261201_100000.jpg").write_bytes(b"jpg")
    monkeypatch.setattr("sys.argv", ["process_images.py", "--dry-run"])
    with pytest.raises(SystemExit) as e:
        pi.main()
    assert e.value.code == 1
    assert not pi.REGISTER.exists()
