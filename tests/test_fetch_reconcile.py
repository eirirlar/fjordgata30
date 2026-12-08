"""Reconciliation of a Drive listing with the fetch log (fetch_images.reconcile), without Drive."""
from __future__ import annotations

from datetime import datetime, timezone

import fetch_images as fi


def drive_file(fid, name, md5="m", created="2026-11-01T10:00:00Z", modified=None):
    return {"id": fid, "name": name, "md5Checksum": md5, "createdTime": created,
            "modifiedTime": modified or created, "mimeType": "image/jpeg"}


def log_with(*entries):
    """entries: (label, fid, path, md5)"""
    folders = {}
    for label, fid, path, md5 in entries:
        folders.setdefault(label, {"id": label, "files": {}})["files"][fid] = {"path": path, "md5": md5}
    return folders


def test_new_changed_unchanged():
    log = log_with(("bilder1", "a", "extracted/bilder1/a.jpg", "m"),
                   ("bilder1", "b", "extracted/bilder1/b.jpg", "old"))
    listing = {"bilder1": [("", drive_file("a", "a.jpg")), ("", drive_file("b", "b.jpg", md5="new")),
                           ("sub", drive_file("c", "c.jpg"))]}
    plan = fi.reconcile(log, listing, None)
    assert [f["id"] for _l, f, _r in plan.new] == ["c"]
    assert plan.new[0][2] == "extracted/bilder1/sub/c.jpg"
    assert [f["id"] for _l, f, _r in plan.changed] == ["b"]
    assert plan.unchanged == 1 and not plan.gone and not plan.moved


def test_gone_and_moved():
    log = log_with(("bilder1", "a", "extracted/bilder1/a.jpg", "m"),
                   ("bilder1", "b", "extracted/bilder1/b.jpg", "m"),
                   ("bilder1", "c", "extracted/bilder1/c.jpg", "m"))
    listing = {"bilder1": [("", drive_file("a", "a.jpg")), ("ny", drive_file("b", "b.jpg"))]}
    plan = fi.reconcile(log, listing, None)
    assert [fid for _l, fid, _i in plan.gone] == ["c"]
    assert [(o, n) for _ol, _nl, o, n, _f in plan.moved] == [("extracted/bilder1/b.jpg", "extracted/bilder1/ny/b.jpg")]
    assert not plan.new and not plan.changed and plan.unchanged == 2


def test_renamed_on_drive_is_moved():
    log = log_with(("bilder1", "a", "extracted/bilder1/a.jpg", "m"))
    plan = fi.reconcile(log, {"bilder1": [("", drive_file("a", "b.jpg"))]}, None)
    assert [n for *_x, n, _f in plan.moved] == ["extracted/bilder1/b.jpg"]


def test_name_collision_suffix_is_not_a_move():
    """A file stored with the ID appended (name taken by another file) stays where it is."""
    log = log_with(("bilder1", "a", "extracted/bilder1/x.jpg", "m"),
                   ("bilder1", "bbbbbbbbbb", "extracted/bilder1/x_bbbbbbbb.jpg", "m"))
    listing = {"bilder1": [("", drive_file("a", "x.jpg")), ("", drive_file("bbbbbbbbbb", "x.jpg"))]}
    plan = fi.reconcile(log, listing, None)
    assert not plan.moved and plan.unchanged == 2


def test_moved_between_folders():
    log = log_with(("bilder1", "a", "extracted/bilder1/a.jpg", "m"))
    listing = {"bilder1": [], "bilder2": [("", drive_file("a", "a.jpg"))]}
    plan = fi.reconcile(log, listing, None)
    assert not plan.gone and not plan.new
    assert plan.moved[0][:4] == ("bilder1", "bilder2", "extracted/bilder1/a.jpg", "extracted/bilder2/a.jpg")


def test_unlisted_folder_and_no_removals():
    log = log_with(("bilder1", "a", "extracted/bilder1/a.jpg", "m"),
                   ("bilder2", "b", "extracted/bilder2/b.jpg", "m"))
    plan = fi.reconcile(log, {"bilder1": []}, None)
    assert [fid for _l, fid, _i in plan.gone] == ["a"]      # bilder2 was not listed: left alone
    assert plan.known_total == 1
    plan = fi.reconcile(log, {"bilder1": []}, None, allow_removals=False)
    assert not plan.gone


def test_since_skips_older_new_files():
    start = datetime(2026, 10, 1, tzinfo=timezone.utc)
    listing = {"bilder1": [("", drive_file("old", "old.jpg", created="2026-09-01T00:00:00Z")),
                           ("", drive_file("new", "new.jpg", created="2026-10-02T00:00:00Z"))]}
    plan = fi.reconcile({}, listing, start)
    assert plan.too_old == 1 and [f["id"] for _l, f, _r in plan.new] == ["new"]


def test_force_fetches_unchanged():
    log = log_with(("bilder1", "a", "extracted/bilder1/a.jpg", "m"))
    plan = fi.reconcile(log, {"bilder1": [("", drive_file("a", "a.jpg"))]}, None, force=True)
    assert len(plan.changed) == 1


def test_no_default_start_date():
    """Without --since, every new file is fetched, however old."""
    listing = {"bilder1": [("", drive_file("old", "old.jpg", created="2023-12-11T09:54:37Z"))]}
    plan = fi.reconcile({}, listing)
    assert plan.too_old == 0 and len(plan.new) == 1
