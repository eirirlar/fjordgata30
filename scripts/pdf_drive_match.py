# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client", "google-auth-oauthlib"]
# ///
"""
Match the PDF files tracked by git against the Drive folder "Fjordgata 30" by MD5 checksum.

Lists the whole Drive tree in one flat query (same as drive_fetch.py --list), computes the MD5 of
every tracked PDF and reports where an identical copy lies on Drive. Read-only on Drive and in git
(`git ls-files`). Uses the same OAuth token as drive_fetch.py; only run it with permission to use Drive.

Usage (from the project root):
    uv run scripts/pdf_drive_match.py [--root <folder ID or URL>] [--out <md>] [--json <json>]
"""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import drive_fetch as df  # noqa: E402


def tracked_pdfs() -> list[Path]:
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout.decode("utf-8")
    return [Path(p) for p in out.split("\0") if p.lower().endswith(".pdf")]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=df.DEFAULT_ROOT)
    ap.add_argument("--out", default=None)
    ap.add_argument("--json", default=None, help="write PDF path -> Drive copies (path, ID, URL) as JSON")
    args = ap.parse_args(argv)
    from googleapiclient.discovery import build
    t0 = time.time()
    drive = build("drive", "v3", credentials=df.load_credentials(), cache_discovery=False)
    root = df.find_root(drive, args.root)
    items = df.list_all(drive, root)
    tree = df.Tree(root, items)
    by_md5: dict[str, list[str]] = {}
    ids: dict[str, str] = {}
    n_files = 0
    for path, f in tree.walk():
        if f.get("md5Checksum"):
            n_files += 1
            by_md5.setdefault(f["md5Checksum"], []).append(path)
            ids[path] = f["id"]
    t_list = time.time() - t0
    rows = []
    for p in tracked_pdfs():
        md5 = hashlib.md5(p.read_bytes()).hexdigest() if p.exists() else ""
        hits = by_md5.get(md5, [])
        rows.append((str(p).replace("\\", "/"), p.stat().st_size if p.exists() else 0, hits))
    found = [r for r in rows if r[2]]
    lines = [f"Drive-mappa «{root['name']}»: {n_files} filer med sjekksum, listet på {t_list:.0f} s.",
             f"PDF-er i git: {len(rows)}. Identisk kopi på Drive: {len(found)} ({sum(r[1] for r in found)/1e6:.1f} MB). "
             f"Ikke på Drive: {len(rows) - len(found)} ({sum(r[1] for r in rows if not r[2])/1e6:.1f} MB).", "",
             "| Fil i git | Størrelse | Identisk kopi på Drive |", "|---|---|---|"]
    for path, size, hits in sorted(rows, key=lambda r: (not r[2], r[0])):
        lines.append(f"| `{path}` | {size/1e6:.2f} MB | {'<br>'.join(f'`{h}`' for h in hits[:3]) or '–'} |")
    text = "\n".join(lines) + "\n"
    if args.json:
        import json
        Path(args.json).write_text(json.dumps(
            {path: [{"sti": h, "id": ids[h], "url": f"https://drive.google.com/file/d/{ids[h]}/view"} for h in hits]
             for path, _, hits in rows if hits}, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"wrote {args.json}")
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"wrote {args.out}")
    print("\n".join(lines[:2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
