# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "pymupdf",
# ]
# ///
"""Extract per-page PNG images from the architect's drawing PDFs (SAAHA) into tegninger/.

The PNGs are committed (they are extracted from PDFs, like the images of a PDF transcription), and only the
newest version of each sheet is kept. The PDFs are not in git: they are read from the Drive mirror in
temp/drive_fjordgata30/ (fetch with scripts/drive_fetch.py --select prosjektering/kjeller/drive_utvalg.txt,
which needs permission to use Drive).

Each PDF has a cover page (omslag) followed by E-numbered drawings, except single sheets (has_cover False).
Sheets without an E-number (D-01, D-02) give their number and description in SOURCES (sheet, desc).
Output files are named <prefix>_<E-number>_<slugified title>.png, where the prefix is the date the set was
submitted with the building application.

Run from project root:
    uv run --with pymupdf python scripts/extract_tegninger.py              # all sets whose PDF is present
    uv run --with pymupdf python scripts/extract_tegninger.py --only E-05-E-08 E-27
    uv run --with pymupdf python scripts/extract_tegninger.py --list
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import fitz  # PyMuPDF

TEGNINGER_DIR = Path("tegninger")
DRIVE = Path("temp/drive_fjordgata30/Minilager/Rammesøknad")
DPI = 200

# One row per drawing set: the newest version only (decision 2026-12-07). Cover (page 1) naming uses the
# E-range and category, because page 1's title text is inconsistent.
SOURCES: list[dict] = [
    {"pdf": DRIVE / "Vedlegg E (tegninger)/E-1 - E-4_ Fasade eksisterende.pdf",
     "prefix": "2026-05-12", "e_range": "E-01-E-04", "category": "fasade_eksisterende", "has_cover": True},
    {"pdf": DRIVE / "Tilleggsdokumentasjon (24.09.2026)/E-5 - E-8_ Fasade planlagt.pdf",
     "prefix": "2026-09-24", "e_range": "E-05-E-08", "category": "fasade_planlagt", "has_cover": True},
    {"pdf": DRIVE / "Tilleggsdokumentasjon (24.09.2026)/E-9 - E-15_ Planer eksisterende.pdf",
     "prefix": "2026-09-24", "e_range": "E-09-E-15", "category": "planer_eksisterende", "has_cover": True},
    {"pdf": DRIVE / "Tilleggsdokumentasjon (24.09.2026)/E-16 - E-22_ Planer planlagt.pdf",
     "prefix": "2026-09-24", "e_range": "E-16-E-22", "category": "planer_planlagt", "has_cover": True},
    {"pdf": DRIVE / "Vedlegg E (tegninger)/E-23 - E-24_ Snitt eksisterende.pdf",
     "prefix": "2026-05-12", "e_range": "E-23-E-24", "category": "snitt_eksisterende", "has_cover": True},
    {"pdf": DRIVE / "Tilleggsdokumentasjon (24.09.2026)/E-25 - E-26_ Snitt planlagt.pdf",
     "prefix": "2026-09-24", "e_range": "E-25-E-26", "category": "snitt_planlagt", "has_cover": True},
    {"pdf": DRIVE / "Tilleggsdokumentasjon (24.09.2026)/E-27 Prinsipp løftet drager.pdf",
     "prefix": "2026-09-24", "e_range": "E-27", "category": "prinsipp_loftet_drager", "has_cover": False},
    # Single sheets without an E-number: sheet number and description are given here.
    {"pdf": DRIVE / "Tilleggsdokumentasjon (24.09.2026)/D-01 Situasjonskart.pdf",
     "prefix": "2026-09-24", "e_range": "D-01", "category": "situasjonskart", "has_cover": False,
     "sheet": "D-01", "desc": "situasjonskart"},
    {"pdf": DRIVE / "Tilleggsdokumentasjon (24.09.2026)/D-02 Situasjonsplan.pdf",
     "prefix": "2026-09-24", "e_range": "D-02", "category": "situasjonsplan", "has_cover": False,
     "sheet": "D-02", "desc": "situasjonsplan"},
]


def slugify(text: str) -> str:
    text = text.lower()
    text = (
        text.replace("ø", "oe")
        .replace("æ", "ae")
        .replace("å", "aa")
        .replace("ö", "oe")
        .replace("ä", "ae")
    )
    # Preserve negative-number prefix (e.g. "-1. etasje" = kjeller) before
    # stripping punctuation — otherwise "Plan -1" collapses to "Plan 1".
    text = re.sub(r"-(\d)", r"minus_\1", text)
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text)
    return text.strip("_")


def find_e_number(text: str) -> str | None:
    m = re.search(r"\bE-(\d+)\b", text)
    return f"E-{int(m.group(1)):02d}" if m else None


def first_nonempty_line(text: str) -> str:
    for line in text.splitlines():
        line = line.strip()
        if line:
            return line
    return ""


def render_page(page: fitz.Page, out_path: Path) -> None:
    matrix = fitz.Matrix(DPI / 72, DPI / 72)
    pix = page.get_pixmap(matrix=matrix)
    pix.save(out_path)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", metavar="E_RANGE", help="extract only these sets (e_range, see --list)")
    ap.add_argument("--list", action="store_true", help="list the sets and whether the PDF is present")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    if not TEGNINGER_DIR.exists():
        print(f"ERROR: {TEGNINGER_DIR} not found (run from project root)")
        return 1
    sources = SOURCES
    if args.only:
        known = [x["e_range"] for x in SOURCES]
        unknown = [o for o in args.only if o not in known]
        if unknown:
            ap.error(f"unknown set(s) {unknown}; choose from {known}")
        sources = [x for x in SOURCES if x["e_range"] in args.only]
    if args.list:
        for x in sources:
            print(f"{x['e_range']:10} {x['prefix']}  {'ok     ' if x['pdf'].exists() else 'MISSING'}  {x['pdf']}")
        return 0

    written: list[Path] = []
    warnings: list[str] = []
    missing = [x for x in sources if not x["pdf"].exists()]
    for x in missing:
        print(f"MISSING {x['pdf']} (fetch with scripts/drive_fetch.py, see the docstring)")

    for src in sources:
        if src in missing:
            continue
        pdf_path, prefix = src["pdf"], src["prefix"]
        print(f"\n=== {pdf_path.name} ({prefix}) ===")
        doc = fitz.open(pdf_path)
        for page_idx, page in enumerate(doc):
            text = page.get_text("text")
            title = first_nonempty_line(text)
            if page_idx == 0 and src["has_cover"]:
                filename = f"{prefix}_{src['e_range']}_omslag_{src['category']}.png"
            else:
                e_num = src.get("sheet") or find_e_number(text)
                if e_num is None:
                    warnings.append(f"{pdf_path.name} side {page_idx + 1}: no E-number found")
                    e_num = f"E-unknown-{page_idx + 1}"
                desc = src.get("desc") or (slugify(title) if title else src["category"])
                filename = f"{prefix}_{e_num}_{desc}.png"
            out_path = TEGNINGER_DIR / filename
            render_page(page, out_path)
            written.append(out_path)
            print(f"  side {page_idx + 1}: {filename}")
        doc.close()

    print(f"\nWrote {len(written)} files to {TEGNINGER_DIR}/")
    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  - {w}")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
