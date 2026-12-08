"""Retiring processed names whose original is gone (process_images.py), without ImageMagick."""
from __future__ import annotations

from conftest import make_photo

import process_images as pi


def run_plan(state, images):
    plan = pi.plan_filenames(images, {}, state, bootstrap=False)
    for _src, name, convert in plan:      # stand-in for the conversion
        if convert:
            (pi.PROCESSED_DIR / name).write_bytes(b"jpg")
            state.get("retired", {}).pop(name, None)
    return plan


def test_retire_restore_and_new_photo_in_same_second(sandbox):
    ex = sandbox.EXTRACTED_DIR / "bilder1"
    a = make_photo(ex / "a.jpg", "2026:12:01 10:00:00", 1)
    b = make_photo(ex / "b.jpg", "2026:12:01 10:00:00", 2)     # same second as a
    c = make_photo(ex / "c.jpg", "2026:12:02 11:00:00", 3)
    state = {"by_hash": {}, "by_path": {}}
    plan = run_plan(state, [a, b, c])
    names = {p.name: n for p, n, _c in plan}
    assert sorted(names.values()) == ["20261201_100000.jpg", "20261201_100000_001.jpg", "20261202_110000.jpg"]

    # b disappears (moved to quarantine by the fetch): its name is retired
    b_name = names["b.jpg"]
    b_bytes = b.read_bytes()
    b.unlink()
    plan = run_plan(state, [a, c])
    assert not any(conv for *_x, conv in plan)
    stale, retire = pi.find_retired([a, c], state)
    assert stale == ["extracted/bilder1/b.jpg"] and list(retire) == [b_name]
    records = pi.retire_names(state, stale, retire, "2026-12-08")
    assert not (pi.PROCESSED_DIR / b_name).exists()
    assert (sandbox.REMOVED_DIR / "2026-12-08" / "processed" / b_name).exists()
    assert records[0]["name"] == b_name and b_name in state["retired"]
    assert pi.find_retired([a, c], state) == ([], {})            # second run: nothing

    # a new photo in the same second gets a new number, never the retired name
    d = make_photo(ex / "d.jpg", "2026:12:01 10:00:00", 4)
    plan = run_plan(state, [a, c, d])
    d_name = [n for p, n, conv in plan if p == d][0]
    assert d_name == "20261201_100000_002.jpg"

    # b comes back: same name, converted again
    b.write_bytes(b_bytes)
    plan = run_plan(state, [a, b, c, d])
    assert [(n, conv) for p, n, conv in plan if p == b] == [(b_name, True)]
    assert b_name not in state["retired"]


def test_copy_elsewhere_keeps_the_name(sandbox):
    """An original that is gone while an identical copy remains (moved or duplicate) retires nothing."""
    ex = sandbox.EXTRACTED_DIR
    a = make_photo(ex / "bilder1" / "a.jpg", "2026:12:01 10:00:00", 1)
    a2 = ex / "bilder1" / "ny" / "a.jpg"
    a2.parent.mkdir()
    a2.write_bytes(a.read_bytes())
    state = {"by_hash": {}, "by_path": {}}
    run_plan(state, [a, a2])
    a.unlink()
    run_plan(state, [a2])
    stale, retire = pi.find_retired([a2], state)
    assert stale == ["extracted/bilder1/a.jpg"] and retire == {}
    pi.retire_names(state, stale, retire, "2026-12-08")
    assert list(state["by_path"]) == ["extracted/bilder1/ny/a.jpg"]
    assert (pi.PROCESSED_DIR / "20261201_100000.jpg").exists()


def test_local_copies(sandbox):
    import hashlib
    import zipfile
    ex = sandbox.EXTRACTED_DIR
    drive = make_photo(ex / "bilder1" / "a.jpg", "2026:12:01 10:00:00", 1)
    loose = ex / "a_copy.jpg"
    loose.write_bytes(drive.read_bytes())
    only_local = make_photo(ex / "b.jpg", "2026:12:01 10:00:00", 2)
    md5 = {hashlib.md5(drive.read_bytes()).hexdigest()}
    z_ok = sandbox.BILDER_DIR / "ok.zip"
    with zipfile.ZipFile(z_ok, "w") as z:
        z.writestr("a_copy.jpg", drive.read_bytes())
        z.writestr("film.mp4", b"not an image")
    z_bad = sandbox.BILDER_DIR / "bad.zip"
    with zipfile.ZipFile(z_bad, "w") as z:
        z.writestr("b.jpg", only_local.read_bytes())
    files, zips = pi.local_copies({"extracted/bilder1/a.jpg"}, md5)
    assert files == [loose] and zips == [z_ok]
