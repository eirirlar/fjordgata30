# /// script
# requires-python = ">=3.10"
# ///
"""
Inventory of PDF files tracked by git, to decide which can be removed from the repository.

For each tracked PDF the script reports:
- whether a source in the repo can reproduce it: a Markdown file with the same stem next to it
  (pandoc), or an SVG/PNG drawing with the same stem (drawing script)
- whether a text conversion of the original exists in the repo: a .md/.txt file whose front matter
  `kilde:` or first line `Original PDF:` names the PDF file
- whether a file with the same name and roughly the same size is listed in the Drive listing
  (bakgrunn/2026-12-01_drive_filliste_fjordgata30.txt)
and proposes an action.

Read-only: runs `git ls-files` and reads files; it changes nothing.

Usage (from the project root):
    uv run scripts/pdf_inventory.py [--drive-list <txt>] [--out <md>]
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

DEFAULT_DRIVE = Path("bakgrunn/2026-12-01_drive_filliste_fjordgata30.txt")
SIZE_RE = re.compile(r"^\s*([\d.]+)\s*(B|kB|MB|GB)\s+(\d{4}-\d{2}-\d{2})\s+(.*)$")
UNIT = {"B": 1, "kB": 1e3, "MB": 1e6, "GB": 1e9}


def tracked_pdfs():
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout.decode("utf-8")
    return [Path(p) for p in out.split("\0") if p.lower().endswith(".pdf")]


def drive_index(path: Path):
    """name -> list of (size_bytes, folder, resolution_bytes)."""
    idx: dict[str, list[tuple[float, str]]] = {}
    folder = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("'./") or line.startswith("./"):
            folder = line.strip("':")
            continue
        m = SIZE_RE.match(line)
        if m and not m.group(4).endswith("/"):
            size = float(m.group(1)) * UNIT[m.group(2)]
            res = 0.1 * UNIT[m.group(2)]           # the listing has one decimal
            idx.setdefault(m.group(4).strip().lower(), []).append((size, folder, res))
    return idx


def conversions():
    """PDF file name (lower case) -> list of converted text files that name it as their source."""
    found: dict[str, list[str]] = {}
    pat_kilde = re.compile(r'^(?:kilde|original_pdf|fil):\s*"?(.+?\.pdf)"?\s*$', re.I | re.M)
    pat_orig = re.compile(r"^Original PDF:\s*(.+?\.pdf)", re.I | re.M)
    for f in list(Path(".").rglob("*.md")) + list(Path(".").rglob("*.txt")):
        if any(part in {".git", "temp", ".venv", ".venv-win", ".venv-linux", "node_modules"} for part in f.parts):
            continue
        try:
            head = f.read_text(encoding="utf-8", errors="replace")[:3000]
        except OSError:
            continue
        for m in list(pat_kilde.finditer(head)) + list(pat_orig.finditer(head)):
            name = Path(m.group(1).strip().strip('"')).name.lower()
            found.setdefault(name, []).append(str(f).replace("\\", "/"))
    return found


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--drive-list", default=str(DEFAULT_DRIVE))
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    drive = drive_index(Path(args.drive_list))
    by_size = [(sz, name, folder, res) for name, lst in drive.items() for sz, folder, res in lst if name.endswith(".pdf")]
    conv = conversions()
    pdfs = tracked_pdfs()
    # identical content among tracked PDFs (git blob hash)
    hashes = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(str(p) for p in pdfs).encode("utf-8"),
                            capture_output=True, check=True).stdout.decode().split()
    first: dict[str, str] = {}
    for p, h in zip(pdfs, hashes):
        first.setdefault(h, str(p).replace("\\", "/"))
    rows = []
    for p, h in zip(pdfs, hashes):
        size = p.stat().st_size if p.exists() else 0
        stem = p.with_suffix("")
        src = [str(stem.with_suffix(e)).replace("\\", "/") for e in (".md", ".svg") if stem.with_suffix(e).exists()]
        # letters in an attachment package: 00_brev_*.pdf is made from the .md next to the package folder
        if not src and p.name.startswith("00_brev"):
            cand = sorted(p.parent.parent.glob(p.parent.name + "*.md"))
            src = [str(c).replace("\\", "/") for c in cand]
        conv_files = conv.get(p.name.lower(), [])
        hits = drive.get(p.name.lower(), [])
        same = [f for s, f, r in hits if size and abs(s - size) <= max(r, 0.02 * size)]
        size_only = [f"{n} ({f})" for sz, n, f, r in by_size if size > 20_000 and r < 1e6 and abs(sz - size) <= r]
        dup = first[h] if first[h] != str(p).replace("\\", "/") else None
        if src:
            action = "fjernes – kan lages på nytt fra kilden"
        elif same:
            action = "fjernes – original på Drive" + (" (konvertering i repo)" if conv_files else " (ingen konvertering i repo)")
        elif dup:
            action = "fjernes – identisk kopi av annen fil i repo (som også må vurderes)"
        elif hits:
            action = "sjekk – samme navn på Drive, annen størrelse"
        elif size_only:
            action = "sjekk – trolig på Drive under annet navn (samme størrelse)"
        elif conv_files:
            action = "last opp til Drive først – bare konvertering i repo"
        else:
            action = "last opp til Drive først – ingen kopi funnet"
        drive_col = same or [f for _, f, _r in hits] or size_only[:1] or ([f"kopi av `{dup}`"] if dup else [])
        rows.append((str(p).replace("\\", "/"), size, src, conv_files, drive_col, action))
    rows.sort(key=lambda r: (r[5], r[0]))
    lines = ["| Fil | Størrelse | Kilde i repo | Konvertering i repo | Drive / kopi | Forslag |", "|---|---|---|---|---|---|"]
    for path, size, src, cv, dr, act in rows:
        lines.append(f"| `{path}` | {size/1e6:.2f} MB | {', '.join(f'`{s}`' for s in src) or '–'} | "
                     f"{', '.join(f'`{c}`' for c in cv[:2]) or '–'} | {', '.join(dr[:1]) or '–'} | {act} |")
    summary = {}
    for r in rows:
        summary.setdefault(r[5], [0, 0])
        summary[r[5]][0] += 1
        summary[r[5]][1] += r[1]
    head = ["| Forslag | Antall | Størrelse |", "|---|---|---|"] + \
        [f"| {k} | {v[0]} | {v[1]/1e6:.1f} MB |" for k, v in sorted(summary.items())]
    text = "\n".join(head) + "\n\n" + "\n".join(lines) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
