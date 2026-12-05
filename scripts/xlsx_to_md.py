# /// script
# requires-python = ">=3.10"
# dependencies = ["openpyxl"]
# ///
"""
Convert an .xlsx workbook to Markdown: one table per sheet, columns named K1, K2 ...

Formula cells show their last calculated value. Empty rows are skipped. With --filter,
only rows matching the regex (case-insensitive) are kept, plus the table headers.

Usage (from the project root):
    uv run scripts/xlsx_to_md.py <file.xlsx> [--filter "kjeller|grunn"] [--out file.md]
"""
from __future__ import annotations

import argparse
import re
import sys


def cell(c) -> str:
    if c is None:
        return ""
    if isinstance(c, float):
        c = round(c, 2)
    return str(c).replace("|", "\\|").replace("\n", " ")


def convert(path: str, pattern: str | None) -> str:
    import openpyxl

    rx = re.compile(pattern, re.I) if pattern else None
    wb = openpyxl.load_workbook(path, data_only=True)
    out = []
    for ws in wb.worksheets:
        rows = [r for r in ws.iter_rows(values_only=True) if any(c not in (None, "") for c in r)]
        if not rows:
            continue
        width = max(max((i + 1 for i, c in enumerate(r) if c not in (None, "")), default=0) for r in rows)
        lines = ["| " + " | ".join(cell(c) for c in list(r)[:width]) + " |" for r in rows]
        if rx:
            lines = [l for l in lines if rx.search(l)]
        out += [f"\n## Ark: {ws.title}\n",
                "| " + " | ".join(f"K{i + 1}" for i in range(width)) + " |",
                "|" + "---|" * width, *lines]
    return "\n".join(out).strip() + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xlsx")
    ap.add_argument("--filter", help="regex; keep only matching rows")
    ap.add_argument("--out", help="write to this file instead of stdout")
    args = ap.parse_args(argv)
    md = convert(args.xlsx, args.filter)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(md)
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
