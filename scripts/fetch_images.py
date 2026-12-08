# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client", "google-auth-oauthlib"]
# ///
"""
Mirror the photos in the Google Drive folders listed in config.json.

Each folder N in config.json "drive_folders" is mirrored, subfolders included, to
<bilder_dir>/extracted/bilder<N>/..., where process_images.py picks the files up.
Only image files are fetched. Each file's mtime is set to its Drive modifiedTime.

Every run lists all files in the folders (a few API calls) and compares the listing
with the fetch log <bilder_dir>/.drive_sync.json (per file: Drive ID, local path,
modifiedTime, createdTime, md5Checksum and photo time):

- new:     not in the log; fetched. A file created and modified before the folder's
           start date is not fetched (see below).
- changed: md5Checksum differs from the log; fetched again.
- moved:   same ID, new folder or name on Drive; the local file is moved, not fetched.
- gone:    in the log but not on Drive any more (deleted, trashed, or moved out of the
           folders); removed from the log, and the local file is moved to
           <bilder_dir>/removed/<date>/ (see removals.py). process_images.py and the
           scoring steps then drop the photo.

Removals are made only when every folder was listed without error, and not with
--folder (a file may have moved to another folder). More than 50 files or 10 % gone
in one run stops the run unless --confirm-removals is given.

Start date per folder: the first run starts at the download time in the name of the
newest drive-download-<YYYYMMDDTHHMMSSZ>-*.zip in bilder_dir, minus 28 days, and the
date is kept in the log ("start"). --since overrides it.

Read-only OAuth: secrets/credentials.json (OAuth client, "Desktop app") and
secrets/token.json (written on first sign-in, which opens the browser).
For tests, the environment variable FG30_FAKE_DRIVE points at a JSON file with a fake
listing instead of Drive (see tests/fake_drive.py).

Usage (from the project root):
    uv run scripts/fetch_images.py [--dry-run] [--since YYYY-MM-DD] [--folder bilder1]
                                   [--force] [--confirm-removals]
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as cfg  # noqa: E402
import removals  # noqa: E402
import scoring_state  # noqa: E402

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
FOLDER_MIME = "application/vnd.google-apps.folder"
FIELDS = "id,name,mimeType,modifiedTime,createdTime,md5Checksum,imageMediaMetadata(time)"
FIRST_RUN_MARGIN = timedelta(days=28)
ZIP_NAME = re.compile(r"drive-download-(\d{8}T\d{6}Z)")
_INVALID_FILENAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
CREDENTIALS = cfg.PROJECT_ROOT / "secrets" / "credentials.json"
TOKEN = cfg.PROJECT_ROOT / "secrets" / "token.json"


class ListingError(Exception):
    pass


def safe_filename(name: str) -> str:
    """Make a Drive name safe as a file or folder name on Windows and Linux."""
    cleaned = _INVALID_FILENAME_CHARS.sub("_", name).strip().rstrip(".")
    return re.sub(r"\s+", " ", cleaned) or "unnamed"


def rfc3339(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def drive_timestamp(value: str) -> float:
    return parse_time(value).timestamp()


def first_run_start() -> datetime | None:
    """Download time of the newest drive-download-*.zip in bilder_dir, minus the safety margin."""
    times = []
    for z in cfg.BILDER_DIR.glob("drive-download-*.zip"):
        m = ZIP_NAME.search(z.name)
        if m:
            times.append(datetime.strptime(m.group(1), "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc))
    return max(times) - FIRST_RUN_MARGIN if times else None


def load_log() -> dict:
    if cfg.DRIVE_SYNC_FILE.exists():
        return json.loads(cfg.DRIVE_SYNC_FILE.read_text(encoding="utf-8"))
    return {"folders": {}}


def save_log(log: dict) -> None:
    cfg.DRIVE_SYNC_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = cfg.DRIVE_SYNC_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(cfg.DRIVE_SYNC_FILE)


# ---------------------------------------------------------------- Drive access

def load_credentials():
    """Load OAuth user credentials; opens a browser for consent on first run."""
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    creds = Credentials.from_authorized_user_file(str(TOKEN)) if TOKEN.exists() else None
    if creds and creds.valid:
        return creds
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        if not CREDENTIALS.exists():
            sys.exit(f"Missing OAuth client file: {CREDENTIALS}")
        creds = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS), SCOPES).run_local_server(port=0)
    TOKEN.parent.mkdir(parents=True, exist_ok=True)
    TOKEN.write_text(creds.to_json(), encoding="utf-8")
    return creds


class DriveSource:
    """The real Drive (read-only)."""

    def __init__(self):
        from googleapiclient.discovery import build
        self.drive = build("drive", "v3", credentials=load_credentials(), cache_discovery=False)

    def list_folder(self, folder_id: str) -> list[tuple[str, dict]]:
        """(subdir, file) for every image file under a folder, recursively. Raises ListingError."""
        from googleapiclient.errors import HttpError
        try:
            return list(self._walk(folder_id, ""))
        except HttpError as e:
            raise ListingError(f"HTTP {e.resp.status} {e.reason}") from e

    def _walk(self, folder_id: str, subdir: str):
        q = f"'{folder_id}' in parents and trashed = false"
        token = None
        while True:
            res = self.drive.files().list(q=q, fields=f"nextPageToken, files({FIELDS})", pageToken=token,
                                          pageSize=1000, supportsAllDrives=True,
                                          includeItemsFromAllDrives=True).execute()
            for f in res.get("files", []):
                if f["mimeType"] == FOLDER_MIME:
                    yield from self._walk(f["id"], f"{subdir}/{safe_filename(f['name'])}".lstrip("/"))
                elif Path(f["name"]).suffix.lower() in cfg.IMAGE_SUFFIXES:
                    yield subdir, f
            token = res.get("nextPageToken")
            if not token:
                return

    def download(self, file_id: str) -> bytes:
        from googleapiclient.http import MediaIoBaseDownload
        buf = io.BytesIO()
        downloader = MediaIoBaseDownload(buf, self.drive.files().get_media(fileId=file_id, supportsAllDrives=True))
        done = False
        while not done:
            _, done = downloader.next_chunk()
        return buf.getvalue()


class FakeSource:
    """A listing from a JSON file, for tests: {"folders": {folder_id: [file, ...]}, "fail": [folder_id]}.
    A file has id, name, subdir, md5Checksum, modifiedTime, createdTime and src (local file to "download")."""

    def __init__(self, path: str):
        self.data = json.loads(Path(path).read_text(encoding="utf-8"))
        self.by_id = {f["id"]: f for files in self.data["folders"].values() for f in files}

    def list_folder(self, folder_id: str) -> list[tuple[str, dict]]:
        if folder_id in self.data.get("fail", []):
            raise ListingError("fake listing error")
        return [(f.get("subdir", ""), f) for f in self.data["folders"].get(folder_id, [])]

    def download(self, file_id: str) -> bytes:
        return Path(self.by_id[file_id]["src"]).read_bytes()


def make_source():
    fake = os.environ.get("FG30_FAKE_DRIVE")
    return FakeSource(fake) if fake else DriveSource()


# ---------------------------------------------------------------- reconciliation

def plain_path(label: str, subdir: str, name: str) -> str:
    return Path("extracted", label, subdir, safe_filename(name)).as_posix()


def with_id(rel: str, file_id: str) -> str:
    p = Path(rel)
    return p.with_name(f"{p.stem}_{file_id[:8]}{p.suffix}").as_posix()


def target_path(label: str, subdir: str, f: dict, taken: dict[str, str]) -> str:
    """Local path relative to bilder_dir. A name taken by another Drive file gets the ID appended."""
    rel = plain_path(label, subdir, f["name"])
    if taken.get(rel, f["id"]) != f["id"]:
        rel = with_id(rel, f["id"])
    return rel


@dataclass
class Plan:
    """What a run will do. Each entry is (label, file_id, ...)."""
    new: list[tuple[str, dict, str]] = field(default_factory=list)          # label, drive file, local path
    changed: list[tuple[str, dict, str]] = field(default_factory=list)      # label, drive file, local path
    moved: list[tuple[str, str, str, str, dict]] = field(default_factory=list)  # old label, new label, old path, new path, file
    gone: list[tuple[str, str, dict]] = field(default_factory=list)         # label, file_id, log entry
    unchanged: int = 0
    too_old: int = 0
    known_total: int = 0


def reconcile(log_folders: dict[str, dict], listings: dict[str, list[tuple[str, dict]]],
              since: dict[str, datetime | None], force: bool = False, allow_removals: bool = True) -> Plan:
    """
    Compare the Drive listing of each folder (label -> [(subdir, file)]) with the fetch log.

    Pure function: changes nothing. A file that moved between two listed folders counts
    as moved. A file in the log of a folder that was not listed is left alone.
    """
    plan = Plan()
    known: dict[str, tuple[str, dict]] = {}     # file_id -> (label, log entry)
    for label, entry in log_folders.items():
        for fid, info in entry.get("files", {}).items():
            known[fid] = (label, info)
    plan.known_total = sum(1 for _fid, (label, _i) in known.items() if label in listings)
    taken = {info["path"]: fid for fid, (_l, info) in known.items()}
    listed_ids: set[str] = set()

    for label, listed in listings.items():
        for subdir, f in listed:
            fid = f["id"]
            listed_ids.add(fid)
            old = known.get(fid)
            if old is None:
                start = since.get(label)
                if start and parse_time(f["createdTime"]) <= start and parse_time(f["modifiedTime"]) <= start:
                    plan.too_old += 1
                    continue
                rel = target_path(label, subdir, f, taken)
                taken[rel] = fid
                plan.new.append((label, f, rel))
                continue
            old_label, info = old
            plain = plain_path(label, subdir, f["name"])
            rel = info["path"]
            if old_label != label or rel not in (plain, with_id(plain, fid)):
                new_rel = target_path(label, subdir, f, {k: v for k, v in taken.items() if v != fid})
                taken.pop(rel, None)
                taken[new_rel] = fid
                plan.moved.append((old_label, label, rel, new_rel, f))
                rel = new_rel
            if force or info.get("md5") != f.get("md5Checksum"):
                plan.changed.append((label, f, rel))
            else:
                plan.unchanged += 1

    if allow_removals:
        for fid, (label, info) in known.items():
            if label in listings and fid not in listed_ids:
                plan.gone.append((label, fid, info))
    return plan


def log_entry(f: dict, rel: str) -> dict:
    return {
        "path": rel,
        "modifiedTime": f["modifiedTime"],
        "createdTime": f["createdTime"],
        "md5": f.get("md5Checksum"),
        "imageTime": (f.get("imageMediaMetadata") or {}).get("time"),
    }


def apply_plan(plan: Plan, log: dict, source, day: str) -> tuple[int, list[str]]:
    """Carry out a plan: quarantine gone files, move moved files, fetch new and changed. Returns (failed, lines)."""
    folders = log["folders"]
    failed = 0
    out: list[str] = []
    records: list[dict] = []

    for label, fid, info in plan.gone:
        local = cfg.BILDER_DIR / info["path"]
        dst = removals.quarantine(local, info["path"], day) if local.exists() else None
        folders[label]["files"].pop(fid, None)
        records.append({"date": day, "kind": "drive", "drive_id": fid, "path": info["path"],
                        "md5": info.get("md5"), "quarantine": dst.relative_to(cfg.BILDER_DIR).as_posix() if dst else None})
        out.append(f"GONE  {info['path']}  → removed/{day}/")

    for old_label, label, old_rel, new_rel, f in plan.moved:
        info = folders[old_label]["files"].pop(f["id"])
        src, dst = cfg.BILDER_DIR / old_rel, cfg.BILDER_DIR / new_rel
        if src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            os.replace(src, dst)
        info["path"] = new_rel
        folders[label]["files"][f["id"]] = info
        out.append(f"MOVED {old_rel}  →  {new_rel}")

    returning = removals.removed_drive_ids()
    for kind, items in (("NEW", plan.new), ("CHANGED", plan.changed)):
        for n, (label, f, rel) in enumerate(items, 1):
            local = cfg.BILDER_DIR / rel
            try:
                content = source.download(f["id"])
            except Exception as e:  # noqa: BLE001 – one failed file must not stop the others
                out.append(f"FAIL  {rel}: {e}")
                failed += 1
                continue
            local.parent.mkdir(parents=True, exist_ok=True)
            local.write_bytes(content)
            ts = drive_timestamp(f["modifiedTime"])
            os.utime(local, (ts, ts))
            folders[label]["files"][f["id"]] = log_entry(f, rel)
            if f["id"] in returning:
                records.append({"date": day, "kind": "restored", "restored_drive_id": f["id"], "path": rel})
            out.append(f"OK    {rel} ({len(content) // 1024} KB){' (tilbake på Drive)' if f['id'] in returning else ''}")
            if n % 25 == 0:
                save_log(log)
    removals.record(records)
    return failed, out


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Mirror the photos in the Drive folders in config.json.")
    p.add_argument("--dry-run", action="store_true", help="show what would change, without changing anything")
    p.add_argument("--since", type=lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc),
                   help="start date YYYY-MM-DD for new files (overrides the folder's start date)")
    p.add_argument("--folder", help="fetch only this folder, e.g. bilder1 (no removals)")
    p.add_argument("--force", action="store_true", help="fetch even if the file is unchanged since the last fetch")
    p.add_argument("--full", action="store_true", help=argparse.SUPPRESS)  # every run lists everything now
    removals.add_cli_flags(p)
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    removals.stdout_utf8()
    args = parse_args(argv)

    folders = [f for f in cfg.DRIVE_FOLDERS if not args.folder or f["label"] == args.folder]
    if not folders:
        sys.exit(f"No Drive folder {args.folder!r} in config.json" if args.folder else "No drive_folders in config.json")

    source = make_source()
    log = load_log()
    run_started = datetime.now(timezone.utc)
    listings: dict[str, list] = {}
    since: dict[str, datetime | None] = {}
    errors = 0

    for folder in folders:
        label = folder["label"]
        entry = log["folders"].setdefault(label, {"id": folder["id"], "last_sync": None, "files": {}})
        if entry["id"] != folder["id"]:
            print(f"FAIL  {label}: config.json points at another folder than the fetch log. "
                  f"Append new folders at the end of drive_folders.")
            errors += 1
            continue
        if not entry.get("start"):
            first = first_run_start()
            if first is None and not args.since and not entry["files"] and not entry.get("last_sync"):
                print(f"FAIL  {label}: no earlier fetch and no drive-download-*.zip in {cfg.BILDER_DIR}; use --since")
                errors += 1
                continue
            if first:
                entry["start"] = rfc3339(first)
        since[label] = args.since or (parse_time(entry["start"]) if entry.get("start") else None)
        print(f"=== {label} ({folder['id']}): lister alle filer på Drive ===", flush=True)
        try:
            listings[label] = source.list_folder(folder["id"])
        except ListingError as e:
            print(f"FAIL  {label}: listing failed: {e}")
            errors += 1
            continue
        print(f"  {len(listings[label])} bildefiler på Drive")

    if errors:
        print("\nListingen feilet. Ingenting er hentet, flyttet eller fjernet.")
        if not args.dry_run:
            scoring_state.summary(f"henting fra Drive: feilet ({errors} mapper), ingenting endret")
        return 1

    plan = reconcile(log["folders"], listings, since, args.force, allow_removals=not args.folder)

    for _old, _new, old_rel, new_rel, _f in plan.moved:
        print(f"{'would move' if args.dry_run else 'flyttes'}: {old_rel}  →  {new_rel}")
    for label, fid, info in sorted(plan.gone, key=lambda g: g[2]["path"]):
        print(f"{'would remove' if args.dry_run else 'fjernes'}: {info['path']}  ({fid})")
    if args.dry_run:
        for label, f, rel in plan.new + plan.changed:
            print(f"would fetch: {rel}  (uploaded {f['createdTime'][:10]}, changed {f['modifiedTime'][:10]})")

    print(f"\n{len(plan.new)} nye, {len(plan.changed)} endret, {len(plan.moved)} flyttet, "
          f"{len(plan.gone)} borte fra Drive, {plan.unchanged} uendret"
          + (f", {plan.too_old} eldre enn startdatoen (hentes ikke)" if plan.too_old else ""))
    if args.folder:
        print("(--folder: filer som er borte fra mappen, fjernes ikke)")

    try:
        removals.check_threshold(len(plan.gone), plan.known_total, args.confirm_removals, "filer fra Drive")
    except removals.TooManyRemovals:
        if not args.dry_run:
            scoring_state.summary(f"henting fra Drive: stoppet, {len(plan.gone)} filer borte (krever --confirm-removals)")
        raise

    if args.dry_run:
        print("Tørrkjøring: ingenting er endret.")
        return 0

    failed, lines = apply_plan(plan, log, source, removals.today())
    for line in lines:
        print(line)
    if failed == 0:
        for label in listings:
            log["folders"][label]["last_sync"] = rfc3339(run_started)
    save_log(log)
    scoring_state.summary(f"henting fra Drive: {len(plan.new)} nye, {len(plan.changed)} endret, "
                          f"{len(plan.moved)} flyttet, {len(plan.gone)} fjernet"
                          + (f" ({failed} feilet)" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
