# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""
Build the table of contents (`## Innhold`) at the top of TASKS.md and ARCHIVE.md from the task headings.

Every `### T<n>` heading gives one line, with the same status and title as the heading, in the order of the
headings (the tasks are sorted on T number, see CLAUDE.md). In TASKS.md a subtask is indented under its main
task and the status is shown; in ARCHIVE.md the list is flat and has no status, since every task there is done.
The text between `## Innhold` and the first list line (the intro sentence) is kept; the list ends at the next
`## ` heading or a `---` line. Line endings (CRLF or LF) are kept.

Usage (from the project root):
    uv run scripts/tasks_index.py            # rewrite the table of contents in both files where it differs
    uv run scripts/tasks_index.py --check    # report differences only, exit 1 if any
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {"TASKS.md": True, "ARCHIVE.md": False}   # file -> show status and indent subtasks
HEADING = re.compile(r"^### (T\d+(?:\.\d+)*)(?: `(\[.\])`)? (.+?)\s*$", re.M)


def build_lines(text: str, with_status: bool) -> list[str]:
    tasks = HEADING.findall(text)
    if with_status:
        out = []
        for tid, status, title in tasks:
            depth = tid.count(".")
            label = f"{tid:<4} {status}" if depth == 0 else f"{tid} {status}"
            out.append(f"{'  ' * depth}- `{label}` {title}")
        return out
    width = max((len(tid) for tid, _s, _t in tasks), default=0) + 3   # backticks and one space
    return [f"- {('`' + tid + '`').ljust(width)}{title}" for tid, _s, title in tasks]


def rebuild(text: str, with_status: bool) -> str:
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    try:
        start = lines.index("## Innhold")
    except ValueError:
        raise SystemExit("no '## Innhold' heading")
    first = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("- `"))
    end = first
    while end < len(lines) and not lines[end].startswith("## ") and lines[end].strip() != "---":
        end += 1
    while end > first and lines[end - 1].strip() == "":   # keep the blank line(s) before the next section
        end -= 1
    return nl.join(lines[:first] + build_lines(text, with_status) + lines[end:])


def run(check: bool) -> list[str]:
    changed = []
    for name, with_status in FILES.items():
        path = ROOT / name
        with path.open(encoding="utf-8", newline="") as f:
            text = f.read()
        new = rebuild(text, with_status)
        if new != text:
            changed.append(name)
            if not check:
                with path.open("w", encoding="utf-8", newline="") as f:
                    f.write(new)
    return changed


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="report differences, do not write; exit 1 if any")
    args = ap.parse_args(argv)

    changed = run(check=args.check)
    if args.check:
        print("ok" if not changed else f"differs: {', '.join(changed)}")
        return 1 if changed else 0
    print(f"rewrote: {', '.join(changed)}" if changed else "already up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
