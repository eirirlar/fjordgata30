# /// script
# requires-python = ">=3.11"
# dependencies = ["google-api-python-client", "google-auth", "google-auth-oauthlib"]
# ///
"""Revision history of a Google Sheet on Drive: who changed which cells (read-only).

    uv run scripts/drive_revisions.py fetch --name stokker_bilder --out temp/revisjoner
    uv run scripts/drive_revisions.py changes --revisions temp/revisjoner \
        --current prosjektering/ombruk/stokker_bilder_drive_2026-12-20.csv \
        --key crop_drive --out prosjektering/ombruk/stokker_bilder_endringer_drive.csv

`fetch` lists the revisions Drive keeps for the sheet and saves each one as CSV, with a
summary (time and user per revision). `changes` compares consecutive revisions, and the
current sheet as the last state, and writes one row per changed cell. Rows are matched on
a key column, because a sheet can be re-sorted between revisions.

Uses the read-only token of drive_fetch.py (secrets/token.json). Using Drive needs the
user's permission in the conversation (CLAUDE.md). Export of a revision can fail with 429
(too many requests); the revision is then listed without a file, and the current sheet
stands in for the latest state.

Built 2026-12-21 from the one-off scripts used on 2026-12-20. Not run against Drive after
it was rewritten into this form.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

SHEET_MIME = "application/vnd.google-apps.spreadsheet"


def fetch(name: str, out: Path) -> int:
    """Save every exportable revision of the sheet as CSV, plus summary.json."""
    import drive_fetch
    from google.auth.transport.requests import AuthorizedSession
    from googleapiclient.discovery import build

    creds = drive_fetch.load_credentials()
    drive = build("drive", "v3", credentials=creds, cache_discovery=False)
    escaped = name.replace("\\", "\\\\").replace("'", "\\'")
    res = drive.files().list(
        q=f"name = '{escaped}' and mimeType = '{SHEET_MIME}' and trashed = false",
        fields="files(id,name,modifiedTime)", corpora="allDrives",
        supportsAllDrives=True, includeItemsFromAllDrives=True, pageSize=20,
    ).execute()
    files = res.get("files", [])
    if not files:
        print(f"no sheet named {name!r}")
        return 1
    sheet = max(files, key=lambda f: f["modifiedTime"])
    print(f"sheet {sheet['name']} modified {sheet['modifiedTime']} ({len(files)} with this name)")

    revisions, token = [], None
    while True:
        page = drive.revisions().list(
            fileId=sheet["id"], pageToken=token, pageSize=1000,
            fields="nextPageToken, revisions(id,modifiedTime,lastModifyingUser(displayName),exportLinks)",
        ).execute()
        revisions.extend(page.get("revisions", []))
        token = page.get("nextPageToken")
        if not token:
            break

    out.mkdir(parents=True, exist_ok=True)
    session = AuthorizedSession(creds)
    summary = []
    for n, rev in enumerate(revisions):
        entry = {"n": n, "id": rev["id"], "time": rev["modifiedTime"],
                 "user": (rev.get("lastModifyingUser") or {}).get("displayName", "?")}
        url = rev.get("exportLinks", {}).get("text/csv")
        if not url:
            entry["file"] = None
        else:
            resp = session.get(url)
            if resp.status_code != 200:
                entry["file"] = None
                entry["error"] = resp.status_code
            else:
                path = out / f"{n:03d}_{rev['modifiedTime'][:19].replace(':', '')}.csv"
                path.write_text(resp.content.decode("utf-8", errors="replace"), encoding="utf-8")
                entry["file"] = path.name
                entry["rows"] = sum(1 for _ in csv.reader(io.StringIO(path.read_text(encoding="utf-8")))) - 1
        summary.append(entry)
        print(entry)
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


def load(path: Path) -> tuple[list[str], list[list[str]]]:
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh))
    return rows[0], rows[1:]


def keyed(header: list[str], body: list[list[str]], key: str) -> dict[tuple[str, int], list[str]]:
    """Rows by key value; a repeated key value gets a running number."""
    k = header.index(key)
    seen: Counter = Counter()
    out = {}
    for row in body:
        if len(row) <= k or not row[k]:
            continue
        seen[row[k]] += 1
        out[(row[k], seen[row[k]])] = row
    return out


def changes(revisions: Path, current: Path | None, key: str, out: Path) -> int:
    """One row per changed cell between consecutive states."""
    summary = json.loads((revisions / "summary.json").read_text(encoding="utf-8"))
    states = []
    for entry in summary:
        if entry.get("file"):
            header, body = load(revisions / entry["file"])
            states.append((entry["time"][:16], entry["user"], header, body))
    if current:
        last = summary[-1]
        header, body = load(current)
        states.append((f"{last['time'][:16]} (sheet as downloaded)", last["user"], header, body))

    rows = []
    for (t0, _, h0, b0), (t1, u1, h1, b1) in zip(states, states[1:]):
        columns = [c for c in h1 if c and c in h0 and c != key]
        i0 = {c: h0.index(c) for c in columns}
        i1 = {c: h1.index(c) for c in columns}
        k0, k1 = keyed(h0, b0, key), keyed(h1, b1, key)
        unmatched = len(set(k0) ^ set(k1))
        if unmatched:
            print(f"unmatched rows between {t0} and {t1}: {unmatched}")
        for row_key, row1 in k1.items():
            row0 = k0.get(row_key)
            if row0 is None:
                continue
            for c in columns:
                a = row0[i0[c]] if i0[c] < len(row0) else ""
                b = row1[i1[c]] if i1[c] < len(row1) else ""
                if a != b:
                    rows.append([t1, u1, row_key[0], c, a, b])

    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["tidspunkt_utc", "endret_av", key, "kolonne", "foer", "etter"])
        writer.writerows(rows)
    print(f"changed cells: {len(rows)} -> {out}")
    for (user, day, column), count in sorted(Counter((r[1], r[0][:10], r[3]) for r in rows).items()):
        print(f"  {user} {day} {column}: {count}")
    for user in sorted({r[1] for r in rows}):
        print(f"  {user}: {len({r[2] for r in rows if r[1] == user})} rows touched")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_fetch = sub.add_parser("fetch", help="save the revisions of a sheet as CSV")
    p_fetch.add_argument("--name", required=True, help="name of the Google Sheet on Drive")
    p_fetch.add_argument("--out", type=Path, required=True, help="folder for the revision files")
    p_changes = sub.add_parser("changes", help="list changed cells between the saved revisions")
    p_changes.add_argument("--revisions", type=Path, required=True, help="folder written by fetch")
    p_changes.add_argument("--current", type=Path, help="CSV of the sheet as it is now, used as the last state")
    p_changes.add_argument("--key", required=True, help="column that identifies a row")
    p_changes.add_argument("--out", type=Path, required=True, help="CSV with one row per changed cell")
    args = parser.parse_args(argv)
    if args.command == "fetch":
        return fetch(args.name, args.out)
    return changes(args.revisions, args.current, args.key, args.out)


if __name__ == "__main__":
    sys.exit(main())
