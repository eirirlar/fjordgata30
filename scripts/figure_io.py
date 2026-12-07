"""
Save matplotlib figures so that the same input gives byte-identical files on every run.

Matplotlib's SVG output carries a timestamp and random ids by default, so a rerun without any change in the
input gave a diff in every SVG. This module removes the timestamp and the version strings, and fixes the
salt for the ids. All figure scripts in scripts/ save through save_figure().

The figures are derived files and are not committed (CLAUDE.md). Build them with scripts/build_figures.py.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.rcParams["svg.hashsalt"] = "fjordgata30"

SVG_METADATA = {"Date": None, "Creator": None}
PNG_METADATA = {"Software": None}


def save_figure(fig, stem, dpi: int = 130, formats=("svg", "png")) -> list[Path]:
    """Write fig as <stem>.svg and <stem>.png (or the given formats) and return the paths."""
    matplotlib.rcParams["svg.hashsalt"] = "fjordgata30"
    stem = Path(stem)
    if stem.suffix in (".svg", ".png"):
        stem = stem.with_suffix("")
    stem.parent.mkdir(parents=True, exist_ok=True)
    out = []
    for ext in formats:
        path = stem.parent / f"{stem.name}.{ext}"
        meta = SVG_METADATA if ext == "svg" else PNG_METADATA
        fig.savefig(path, dpi=dpi, metadata=meta)
        out.append(path)
    return out
