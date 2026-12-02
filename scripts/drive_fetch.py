# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client", "google-auth-oauthlib"]
# ///
"""
List or download files from a Google Drive folder tree (default: the "Fjordgata 30" folder).

Metadata for the whole tree is fetched as one flat listing (corpora=drive on a shared
drive, otherwise all files the user can see) and the folder tree is rebuilt from the
parents of each file, instead of listing folder by folder.

--list writes an `ls -R`-style listing with size and modified date per file and folder.
--select downloads the paths listed in a selection file: one path per line, relative to
the root folder, folders ending in "/" (everything below them). Blank lines and lines
starting with "#" are ignored.

Rules when downloading:
- Google Docs, Sheets and Slides are exported to .docx, .xlsx and .pptx (Drawings to .pdf).
- When several files have the same name in the same folder, only the newest is used.
- Each file's mtime is set to its Drive modifiedTime.
- Existing files with the same size and mtime are skipped (--force fetches again).

Read-only OAuth, shared with fetch_images.py: secrets/credentials.json (OAuth client)
and secrets/token.json (written on first sign-in, which opens the browser).

Usage (from the project root):
    uv run scripts/drive_fetch.py --list [--out temp/drive_fjordgata30_ls-R.txt]
    uv run scripts/drive_fetch.py --select prosjektering/kjeller/drive_utvalg.txt
                                  [--dest temp/drive_fjordgata30] [--dry-run] [--force]
    Common: [--root <folder ID, URL or unique name>]  (default: the "Fjordgata 30" project folder)
"""
from __future__ import annotations

import argparse
import io
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
CREDENTIALS = PROJECT_ROOT / "secrets" / "credentials.json"
TOKEN = PROJECT_ROOT / "secrets" / "token.json"
FOLDER_MIME = "application/vnd.google-apps.folder"
FIELDS = "id,name,mimeType,parents,size,modifiedTime,md5Checksum,trashed"
EXPORTS = {
    "application/vnd.google-apps.document":
        (".docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
    "application/vnd.google-apps.spreadsheet":
        (".xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"),
    "application/vnd.google-apps.presentation":
        (".pptx", "application/vnd.openxmlformats-officedocument.presentationml.presentation"),
    "application/vnd.google-apps.drawing": (".pdf", "application/pdf"),
}
# Two folders on the shared drive are named "Fjordgata 30"; this is the project folder
# (the other one only holds "Links").
DEFAULT_ROOT = "13ei4LpAZWNu7TTTUfvaQEBnaPqDWsidw"
DEFAULT_DEST = "temp/drive_fjordgata30"
DEFAULT_LIST = "temp/drive_fjordgata30_ls-R.txt"
_INVALID_FILENAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_FOLDER_ID = re.compile(r"folders/([A-Za-z0-9_-]+)")


def safe_filename(name: str) -> str:
    """Make a Drive name safe as a file or folder name on Windows and Linux."""
    cleaned = _INVALID_FILENAME_CHARS.sub("_", name).strip().rstrip(".")
    return re.sub(r"\s+", " ", cleaned) or "unnamed"


def drive_timestamp(value: str) -> float:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()


def human_size(n: int) -> str:
    for unit in ("B", "kB", "MB", "GB"):
        if n < 1000 or unit == "GB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1000
    return f"{n:.1f} GB"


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


def find_root(drive, root: str) -> dict:
    """Resolve --root (folder ID, folder URL or folder name) to a folder resource."""
    m = _FOLDER_ID.search(root)
    folder_id = m.group(1) if m else (root if re.fullmatch(r"[A-Za-z0-9_-]{25,}", root) else None)
    fields = "id,name,driveId,mimeType"
    if folder_id:
        return drive.files().get(fileId=folder_id, fields=fields, supportsAllDrives=True).execute()
    name = root.replace("\\", "\\\\").replace("'", "\\'")
    res = drive.files().list(q=f"name = '{name}' and mimeType = '{FOLDER_MIME}' and trashed = false",
                             fields=f"files({fields})", corpora="allDrives", pageSize=50,
                             supportsAllDrives=True, includeItemsFromAllDrives=True).execute()
    hits = res.get("files", [])
    if len(hits) != 1:
        found = ", ".join(f"{h['name']} ({h['id']})" for h in hits) or "none"
        sys.exit(f"Root folder {root!r} must match exactly one folder; found: {found}. Use --root <ID>.")
    return hits[0]


def list_all(drive, root: dict) -> list[dict]:
    """All non-trashed files and folders the root can contain, in one flat listing."""
    kwargs = dict(q="trashed = false", fields=f"nextPageToken, files({FIELDS})", pageSize=1000,
                  supportsAllDrives=True, includeItemsFromAllDrives=True)
    if root.get("driveId"):
        kwargs.update(corpora="drive", driveId=root["driveId"])
    else:
        kwargs.update(corpora="user")
    items, token = [], None
    while True:
        res = drive.files().list(pageToken=token, **kwargs).execute()
        items.extend(res.get("files", []))
        token = res.get("nextPageToken")
        if not token:
            return items


class Tree:
    """Folder tree below the root, rebuilt from parents. Paths use the Drive names."""

    def __init__(self, root: dict, items: list[dict]):
        self.root_id = root["id"]
        self.children: dict[str, list[dict]] = {}
        for f in items:
            for p in f.get("parents", []):
                self.children.setdefault(p, []).append(f)

    def walk(self, folder_id: str | None = None, prefix: str = ""):
        """Yield (path, item) for every item below a folder, depth first, sorted by name."""
        for f in sorted(self.children.get(folder_id or self.root_id, []), key=lambda x: x["name"].lower()):
            path = f"{prefix}{f['name']}"
            yield path, f
            if f["mimeType"] == FOLDER_MIME:
                yield from self.walk(f["id"], path + "/")

    def newest_per_name(self) -> dict[str, dict]:
        """Map path -> item, keeping only the newest file when names collide in a folder."""
        out: dict[str, dict] = {}
        for path, f in self.walk():
            if f["mimeType"] == FOLDER_MIME:
                continue
            old = out.get(path)
            if old is None or f["modifiedTime"] > old["modifiedTime"]:
                out[path] = f
        return out

    def folder_size(self, folder_id: str) -> tuple[int, str]:
        size, newest = 0, ""
        for _, f in self.walk(folder_id):
            if f["mimeType"] != FOLDER_MIME:
                size += int(f.get("size", 0))
                newest = max(newest, f["modifiedTime"])
        return size, newest


def write_listing(tree: Tree, root: dict, out: Path) -> None:
    files = [f for _, f in tree.walk() if f["mimeType"] != FOLDER_MIME]
    total = sum(int(f.get("size", 0)) for f in files)
    lines = [f"{root['name']} (Drive), {len(files)} filer, {human_size(total)}", ""]
    folders = [("", tree.root_id)] + [(p, f["id"]) for p, f in tree.walk() if f["mimeType"] == FOLDER_MIME]
    for path, fid in folders:
        lines.append(f"'./{path}':" if path else ".:")
        for f in sorted(tree.children.get(fid, []), key=lambda x: x["name"].lower()):
            if f["mimeType"] == FOLDER_MIME:
                size, newest = tree.folder_size(f["id"])
                name = f"{f['name']}/"
            else:
                size, newest, name = int(f.get("size", 0)), f["modifiedTime"], f["name"]
            date = (newest or f["modifiedTime"])[:10]
            lines.append(f"{human_size(size):>10}  {date}  {name}")
        lines.append("")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"ls -R written: {out} ({len(lines)} lines, {len(files)} files, {human_size(total)})")


def read_selection(path: Path) -> list[str]:
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            entries.append(line.replace("\\", "/"))
    return entries


def select(files: dict[str, dict], entries: list[str]) -> tuple[dict[str, dict], list[str]]:
    chosen, missing = {}, []
    for e in entries:
        if e.endswith("/"):
            hits = {p: f for p, f in files.items() if p.startswith(e)}
        else:
            hits = {e: files[e]} if e in files else {}
        if not hits:
            missing.append(e)
        chosen.update(hits)
    return chosen, missing


def local_path(dest: Path, drive_path: str, f: dict) -> Path:
    parts = [safe_filename(p) for p in drive_path.split("/")]
    export = EXPORTS.get(f["mimeType"])
    if export and not parts[-1].lower().endswith(export[0]):
        parts[-1] += export[0]
    return dest.joinpath(*parts)


def fetch(drive, f: dict) -> bytes:
    from googleapiclient.http import MediaIoBaseDownload

    export = EXPORTS.get(f["mimeType"])
    if export:
        request = drive.files().export_media(fileId=f["id"], mimeType=export[1])
    else:
        request = drive.files().get_media(fileId=f["id"], supportsAllDrives=True)
    buf = io.BytesIO()
    downloader = MediaIoBaseDownload(buf, request, chunksize=32 * 1024 * 1024)
    done = False
    while not done:
        _, done = downloader.next_chunk()
    return buf.getvalue()


def download(drive, chosen: dict[str, dict], dest: Path, dry_run: bool, force: bool) -> int:
    total = sum(int(f.get("size", 0)) for f in chosen.values())
    print(f"{len(chosen)} files, {human_size(total)} -> {dest}")
    start, done_bytes, errors = time.time(), 0, 0
    for i, (path, f) in enumerate(sorted(chosen.items()), start=1):
        target = local_path(dest, path, f)
        mtime = drive_timestamp(f["modifiedTime"])
        size = int(f.get("size", 0))
        done_bytes += size
        if f["mimeType"].startswith("application/vnd.google-apps.") and f["mimeType"] not in EXPORTS:
            print(f"[{i}/{len(chosen)}] SKIP (cannot export {f['mimeType']}) {path}")
            continue
        if not force and target.exists() and int(target.stat().st_mtime) == int(mtime) \
                and (f["mimeType"] in EXPORTS or not size or target.stat().st_size == size):
            # Drive's size for Google Docs/Sheets is not the size of the exported file.
            print(f"[{i}/{len(chosen)}] unchanged {path}")
            continue
        if dry_run:
            print(f"[{i}/{len(chosen)}] would fetch {path} ({human_size(size)})")
            continue
        try:
            data = fetch(drive, f)
        except Exception as exc:  # keep going; report at the end
            errors += 1
            print(f"[{i}/{len(chosen)}] ERROR {path}: {exc}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        os.utime(target, (mtime, mtime))
        secs = time.time() - start
        print(f"[{i}/{len(chosen)}] {done_bytes / 1e6:.0f}/{total / 1e6:.0f} MB, {secs:.0f} s  {path}")
    return errors


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--list", action="store_true", help="write an ls -R listing of the root folder")
    mode.add_argument("--select", type=Path, help="selection file with Drive paths to download")
    ap.add_argument("--root", default=DEFAULT_ROOT, help="root folder: name, ID or URL (default: %(default)s)")
    ap.add_argument("--out", type=Path, default=Path(DEFAULT_LIST), help="listing file for --list")
    ap.add_argument("--dest", type=Path, default=Path(DEFAULT_DEST), help="download folder for --select")
    ap.add_argument("--dry-run", action="store_true", help="show what would be fetched")
    ap.add_argument("--force", action="store_true", help="fetch even if the local file looks unchanged")
    return ap.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    from googleapiclient.discovery import build

    args = parse_args(argv)
    drive = build("drive", "v3", credentials=load_credentials(), cache_discovery=False)
    root = find_root(drive, args.root)
    items = list_all(drive, root)
    tree = Tree(root, items)
    if args.list:
        out = args.out if args.out.is_absolute() else PROJECT_ROOT / args.out
        write_listing(tree, root, out)
        return 0
    sel = args.select if args.select.is_absolute() else PROJECT_ROOT / args.select
    chosen, missing = select(tree.newest_per_name(), read_selection(sel))
    for m in missing:
        print(f"NOT FOUND: {m}")
    dest = args.dest if args.dest.is_absolute() else PROJECT_ROOT / args.dest
    errors = download(drive, chosen, dest, args.dry_run, args.force)
    return 1 if errors or missing else 0


if __name__ == "__main__":
    sys.exit(main())
