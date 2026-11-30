"""Build a Markdown report into a PDF with the KodeWorks document template.

The template lives in the kodeworks/docs repo and is compiled with its pinned Typst binary. Typst can
only read files under its root (kodeworks/docs), so during the build this script creates a temporary
directory link `kodeworks/docs/tmp/fjordgata30` -> this project root (tmp/ is git-ignored there), and
removes it again when the build ends, also when it fails. Only the link is removed, never the files it
points to. The Markdown source and its images stay where they are; image paths are resolved relative to
the Markdown file.

The Typst arguments mirror `pnpm build` in kodeworks/docs (src/typst.ts and src/targets/document.ts),
and any warning from Typst fails the build, as it does there.

Usage (from the project root):
    uv run python scripts/build_kodeworks_pdf.py stotte/2026-11-30_bya_sluttrapport.md
    uv run python scripts/build_kodeworks_pdf.py <source.md> [--output <file.pdf>] [--kodeworks <path>]
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LINK_NAME = "fjordgata30"


def find_typst(kodeworks: Path) -> Path:
    exe = "typst.exe" if os.name == "nt" else "typst"
    candidates = sorted((kodeworks / ".tools").glob(f"typst-*/{exe}"))
    if not candidates:
        sys.exit(f"No Typst binary in {kodeworks / '.tools'}; run `pnpm install` in {kodeworks}.")
    return candidates[-1]


def is_link(path: Path) -> bool:
    """True for a symlink or a Windows junction (Path.is_junction needs Python 3.12)."""
    return path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())


def create_link(kodeworks: Path) -> Path:
    link = kodeworks / "tmp" / LINK_NAME
    if link.exists() or is_link(link):
        if not is_link(link) or link.resolve() != PROJECT_ROOT:
            sys.exit(f"{link} exists and is not a link to {PROJECT_ROOT}; remove it by hand.")
        return link  # left over from an interrupted build; reused and removed below
    link.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        # A junction needs no admin rights or developer mode, unlike a symlink.
        subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(PROJECT_ROOT)], check=True, capture_output=True)
    else:
        link.symlink_to(PROJECT_ROOT, target_is_directory=True)
    return link


def remove_link(link: Path) -> None:
    """Remove the link itself. Never recurse: that would follow the link and delete project files."""
    if os.name == "nt":
        os.rmdir(link)  # removes a junction without touching its target
    else:
        link.unlink()


def build(source: Path, output: Path, kodeworks: Path) -> None:
    link = create_link(kodeworks)
    try:
        compile_pdf(source, output, kodeworks)
    finally:
        remove_link(link)


def compile_pdf(source: Path, output: Path, kodeworks: Path) -> None:
    typst = find_typst(kodeworks)
    rel = source.resolve().relative_to(PROJECT_ROOT).as_posix()
    output.parent.mkdir(parents=True, exist_ok=True)
    args = [
        str(typst), "compile",
        "--root", str(kodeworks),
        "--ignore-system-fonts", "--ignore-embedded-fonts",
        "--diagnostic-format", "short",
        "--font-path", "templates/fonts",
        "--input", f"source=/tmp/{LINK_NAME}/{rel}",
        str(kodeworks / "templates" / "document.typ"),
        str(output.resolve()),
    ]
    result = subprocess.run(args, cwd=kodeworks, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        sys.exit(f"Typst failed:\n{result.stderr.strip()}")
    if result.stderr.strip():
        output.unlink(missing_ok=True)
        sys.exit(f"Typst gave warnings (warnings fail the build):\n{result.stderr.strip()}")
    print(f"Built {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("source", type=Path, help="Markdown file inside this project")
    parser.add_argument("--output", type=Path, help="PDF path (default: leveranser/<source name>.pdf)")
    parser.add_argument("--kodeworks", type=Path, default=PROJECT_ROOT.parent / "kodeworks" / "docs",
                        help="path to the kodeworks/docs repo (default: ../kodeworks/docs)")
    args = parser.parse_args()

    source = args.source.resolve()
    if not source.is_file():
        sys.exit(f"No such file: {args.source}")
    try:
        source.relative_to(PROJECT_ROOT)
    except ValueError:
        sys.exit(f"The source must be inside {PROJECT_ROOT}.")
    kodeworks = args.kodeworks.resolve()
    if not (kodeworks / "templates" / "document.typ").is_file():
        sys.exit(f"No KodeWorks template at {kodeworks / 'templates' / 'document.typ'}; use --kodeworks.")
    output = args.output or PROJECT_ROOT / "leveranser" / f"{source.stem}.pdf"
    build(source, output, kodeworks)


if __name__ == "__main__":
    main()
