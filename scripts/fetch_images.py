# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client", "google-auth-oauthlib"]
# ///
"""
Fetch new and changed work photos from the Google Drive folders listed in config.json.

Each folder N in config.json "drive_folders" is fetched, subfolders included, to
<bilder_dir>/extracted/bilder<N>/..., where process_images.py picks the files up.
Only image files are fetched. Each file's mtime is set to its Drive modifiedTime.

The fetch log <bilder_dir>/.drive_sync.json stores, per folder, the time of the last
successful fetch and, per file, Drive ID, local path, modifiedTime, createdTime,
md5Checksum and photo time. A run only lists files created or modified on Drive after
the last fetch, and fetches a file only if it is new or its md5Checksum changed.

First run (no last fetch for a folder): the start date is the download time in the name
of the newest drive-download-<YYYYMMDDTHHMMSSZ>-*.zip in bilder_dir, minus 28 days.
--since overrides the start date. Files removed from Drive are never deleted locally;
--full lists every file and reports those as GONE.

Read-only OAuth: secrets/credentials.json (OAuth client, "Desktop app") and
secrets/token.json (written on first sign-in, which opens the browser).

Usage (from the project root):
    uv run scripts/fetch_images.py [--dry-run] [--since YYYY-MM-DD] [--folder bilder1]
                                   [--force] [--full]
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as cfg  # noqa: E402
import scoring_state  # noqa: E402

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
FOLDER_MIME = "application/vnd.google-apps.folder"
FIELDS = "id,name,mimeType,modifiedTime,createdTime,md5Checksum,imageMediaMetadata(time)"
FIRST_RUN_MARGIN = timedelta(days=28)
ZIP_NAME = re.compile(r"drive-download-(\d{8}T\d{6}Z)")
_INVALID_FILENAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
CREDENTIALS = cfg.PROJECT_ROOT / "secrets" / "credentials.json"
TOKEN = cfg.PROJECT_ROOT / "secrets" / "token.json"


def safe_filename(name: str) -> str:
    """Make a Drive name safe as a file or folder name on Windows and Linux."""
    cleaned = _INVALID_FILENAME_CHARS.sub("_", name).strip().rstrip(".")
    return re.sub(r"\s+", " ", cleaned) or "unnamed"


def rfc3339(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def drive_timestamp(value: str) -> float:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()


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


def walk(drive, folder_id: str, since: datetime | None, subdir: str = ""):
    """Yield (subdir, file) for image files under a folder, recursively.

    With since, only files created or modified after it are listed (folders always are)."""
    q = f"'{folder_id}' in parents and trashed = false"
    if since:
        s = rfc3339(since)
        q += f" and (mimeType = '{FOLDER_MIME}' or modifiedTime > '{s}' or createdTime > '{s}')"
    token = None
    while True:
        res = drive.files().list(q=q, fields=f"nextPageToken, files({FIELDS})", pageToken=token,
                                 pageSize=1000, supportsAllDrives=True,
                                 includeItemsFromAllDrives=True).execute()
        for f in res.get("files", []):
            if f["mimeType"] == FOLDER_MIME:
                yield from walk(drive, f["id"], since, f"{subdir}/{safe_filename(f['name'])}".lstrip("/"))
            elif Path(f["name"]).suffix.lower() in cfg.IMAGE_SUFFIXES:
                yield subdir, f
        token = res.get("nextPageToken")
        if not token:
            return


def download(drive, file_id: str) -> bytes:
    from googleapiclient.http import MediaIoBaseDownload

    buf = io.BytesIO()
    downloader = MediaIoBaseDownload(buf, drive.files().get_media(fileId=file_id, supportsAllDrives=True))
    done = False
    while not done:
        _, done = downloader.next_chunk()
    return buf.getvalue()


def target_path(label: str, subdir: str, f: dict, files: dict) -> str:
    """Local path relative to bilder_dir. A name taken by another Drive file gets the ID appended."""
    rel = Path("extracted", label, subdir, safe_filename(f["name"])).as_posix()
    taken = {v["path"]: k for k, v in files.items()}
    if taken.get(rel, f["id"]) != f["id"]:
        p = Path(rel)
        rel = p.with_name(f"{p.stem}_{f['id'][:8]}{p.suffix}").as_posix()
    return rel


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Fetch new and changed photos from the Drive folders in config.json.")
    p.add_argument("--dry-run", action="store_true", help="show what would be fetched, without fetching")
    p.add_argument("--since", type=lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc),
                   help="start date YYYY-MM-DD (overrides the last fetch time and the first-run start date)")
    p.add_argument("--folder", help="fetch only this folder, e.g. bilder1")
    p.add_argument("--force", action="store_true", help="fetch even if the file is unchanged since the last fetch")
    p.add_argument("--full", action="store_true", help="list every file (no date filter) and report GONE files")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args(argv)

    folders = [f for f in cfg.DRIVE_FOLDERS if not args.folder or f["label"] == args.folder]
    if not folders:
        sys.exit(f"No Drive folder {args.folder!r} in config.json" if args.folder else "No drive_folders in config.json")

    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError

    drive = build("drive", "v3", credentials=load_credentials(), cache_discovery=False)
    log = load_log()
    total_failed = 0
    summary = []
    short = []

    for folder in folders:
        label = folder["label"]
        entry = log["folders"].setdefault(label, {"id": folder["id"], "last_sync": None, "files": {}})
        if entry["id"] != folder["id"]:
            print(f"FAIL  {label}: config.json points at another folder than the fetch log. "
                  f"Append new folders at the end of drive_folders.")
            total_failed += 1
            continue
        files = entry["files"]
        run_started = datetime.now(timezone.utc)

        if args.full:
            since = None
        elif args.since:
            since = args.since
        elif entry["last_sync"]:
            since = datetime.fromisoformat(entry["last_sync"].replace("Z", "+00:00"))
        else:
            since = first_run_start()
            if since is None:
                print(f"FAIL  {label}: no earlier fetch and no drive-download-*.zip in {cfg.BILDER_DIR}; use --since")
                total_failed += 1
                continue
        print(f"=== {label} ({folder['id']}) – files changed since "
              f"{rfc3339(since) if since else 'the beginning (--full)'} ===")

        fetched = skipped = failed = 0
        seen: set[str] = set()
        try:
            listed = list(walk(drive, folder["id"], since))
        except HttpError as e:
            print(f"FAIL  {label}: HTTP {e.resp.status} {e.reason}")
            total_failed += 1
            continue

        for subdir, f in listed:
            seen.add(f["id"])
            known = files.get(f["id"])
            rel = known["path"] if known else target_path(label, subdir, f, files)
            local = cfg.BILDER_DIR / rel
            md5 = f.get("md5Checksum")
            if (not args.force and known and known.get("md5") == md5 and local.exists()):
                print(f"SKIP  {rel}")
                skipped += 1
                continue
            if args.dry_run:
                print(f"would fetch: {rel}  (uploaded {f['createdTime'][:10]}, changed {f['modifiedTime'][:10]})")
                fetched += 1
                continue
            try:
                content = download(drive, f["id"])
                local.parent.mkdir(parents=True, exist_ok=True)
                local.write_bytes(content)
                ts = drive_timestamp(f["modifiedTime"])
                os.utime(local, (ts, ts))
                files[f["id"]] = {
                    "path": rel,
                    "modifiedTime": f["modifiedTime"],
                    "createdTime": f["createdTime"],
                    "md5": md5,
                    "imageTime": (f.get("imageMediaMetadata") or {}).get("time"),
                }
                print(f"OK    {rel} ({len(content) // 1024} KB)")
                fetched += 1
                if fetched % 25 == 0:
                    save_log(log)
            except HttpError as e:
                print(f"FAIL  {rel}: HTTP {e.resp.status} {e.reason}")
                failed += 1

        if args.full:
            for fid, info in files.items():
                if fid not in seen:
                    print(f"GONE  {info['path']} (removed from Drive, kept locally)")

        if not args.dry_run:
            if failed == 0:
                entry["last_sync"] = rfc3339(run_started)
            save_log(log)
        total_failed += failed
        verb = "would be fetched" if args.dry_run else "fetched"
        summary.append(f"{label}: {fetched} {verb}, {skipped} skipped, {failed} failed; "
                       f"last fetch {entry['last_sync'] or 'never'}")
        short.append(f"{label} {fetched} nye" + (f" ({failed} feilet)" if failed else ""))

    print()
    for line in summary:
        print(line)
    if not args.dry_run:
        scoring_state.summary("henting fra Drive: " + ", ".join(short))
    return 1 if total_failed else 0


if __name__ == "__main__":
    sys.exit(main())
