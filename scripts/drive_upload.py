# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client", "google-auth-oauthlib"]
# ///
"""
Upload local files to a Google Drive folder (shared drives supported).

Uses the write token secrets/token_write.json (scope drive). The target folder is given
as an ID or a folder URL. A file is not uploaded if a file with the same name already
exists in the folder (not trashed); use --allow-duplicate to upload anyway.

Usage (from the project root):
    uv run scripts/drive_upload.py --folder <ID or URL> FILE [FILE ...] [--dry-run]
    uv run scripts/drive_upload.py --folder <ID or URL> --subfolder "Name" FILE ...

--subfolder uploads to the existing subfolder with that exact name in --folder.
"""
from __future__ import annotations

import argparse
import mimetypes
import re
import sys
from pathlib import Path

WRITE_TOKEN = Path("secrets/token_write.json")


def drive_service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build

    if not WRITE_TOKEN.exists():
        sys.exit(f"Missing {WRITE_TOKEN} (token with write access to Drive)")
    creds = Credentials.from_authorized_user_file(str(WRITE_TOKEN))
    if not creds.valid and creds.expired and creds.refresh_token:
        creds.refresh(Request())
        WRITE_TOKEN.write_text(creds.to_json(), encoding="utf-8")
    return build("drive", "v3", credentials=creds)


def folder_id(value: str) -> str:
    m = re.search(r"folders/([A-Za-z0-9_-]+)", value)
    return m.group(1) if m else value


def escape(name: str) -> str:
    return name.replace("\\", "\\\\").replace("'", "\\'")


def find_children(drive, parent: str, name: str, folder: bool | None = None) -> list[dict]:
    q = f"'{parent}' in parents and name = '{escape(name)}' and trashed = false"
    if folder is True:
        q += " and mimeType = 'application/vnd.google-apps.folder'"
    res = drive.files().list(q=q, fields="files(id,name,mimeType)", supportsAllDrives=True,
                             includeItemsFromAllDrives=True, corpora="allDrives").execute()
    return res.get("files", [])


def main() -> int:
    from googleapiclient.http import MediaFileUpload

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--folder", required=True, help="target folder: ID or URL")
    ap.add_argument("--subfolder", help="existing subfolder (exact name) inside --folder")
    ap.add_argument("--dry-run", action="store_true", help="show what would be uploaded")
    ap.add_argument("--allow-duplicate", action="store_true", help="upload even if the name exists")
    ap.add_argument("files", nargs="+", type=Path)
    args = ap.parse_args()

    drive = drive_service()
    target = folder_id(args.folder)
    meta = drive.files().get(fileId=target, fields="id,name,mimeType", supportsAllDrives=True).execute()
    print(f"Folder: {meta['name']} ({target})")
    if args.subfolder:
        subs = find_children(drive, target, args.subfolder, folder=True)
        if len(subs) != 1:
            sys.exit(f"Expected one subfolder named {args.subfolder!r}, found {len(subs)}")
        target = subs[0]["id"]
        print(f"Subfolder: {args.subfolder} ({target})")

    for f in args.files:
        if not f.is_file():
            sys.exit(f"Not a file: {f}")
        existing = find_children(drive, target, f.name)
        if existing and not args.allow_duplicate:
            print(f"SKIP (exists, id {existing[0]['id']}): {f.name}")
            continue
        if args.dry_run:
            print(f"DRY RUN would upload: {f.name} ({f.stat().st_size} bytes)")
            continue
        mime = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
        media = MediaFileUpload(str(f), mimetype=mime, resumable=False)
        created = drive.files().create(body={"name": f.name, "parents": [target]}, media_body=media,
                                       fields="id,name,webViewLink", supportsAllDrives=True).execute()
        print(f"UPLOADED: {created['name']} -> {created['webViewLink']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
