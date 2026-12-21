# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib"]
# ///
"""Figures of the waste delivered to Franzefoss, for the reuse study (Enova).

Inputs (read only, from scripts/franzefoss_fetch.py):
    prosjektering/ombruk/avfall/franzefoss.csv            one row per weighing (kg, kg CO2e)
    prosjektering/ombruk/avfall/franzefoss_transport.csv  container trips with transport CO2e

Outputs (SVG and PNG, saved with save_figure()):
    prosjektering/ombruk/avfall/figurer/avfall_per_maaned            (a) waste per month and fraction, grant period
    prosjektering/ombruk/avfall/figurer/avfall_behandling_sortering  (b) treatment and sorting rate, all deliveries
    prosjektering/ombruk/avfall/figurer/avfall_klimaregnskap         (c) Franzefoss climate account per fraction

The figures are drawn from the data, not copied from the portal. Grey tones and
hatching keep them readable in black and white. Text in the figures is Norwegian.

Usage (from project root):
    uv run scripts/ombruk_avfall_figurer.py
"""

from __future__ import annotations

import csv
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_io import save_figure  # noqa: E402
from ombruk_avfallsbilder import GRANT_END, GRANT_START  # noqa: E402  (grant period stands in one place)

AVFALL = Path("prosjektering/ombruk/avfall")
DELIVERIES = AVFALL / "franzefoss.csv"
TRANSPORT = AVFALL / "franzefoss_transport.csv"
OUT = AVFALL / "figurer"

MONTHS = ["jan.", "feb.", "mars", "apr.", "mai", "juni", "juli", "aug.", "sep.", "okt.", "nov.", "des."]

# Fraction order (largest first) and style: (face colour, hatch). Greys only.
STYLE = {
    "Rent Trevirke": ("#4d4d4d", ""),
    "Behandlet Trevirke": ("#7a7a7a", "xx"),
    "Gips": ("#bdbdbd", ""),
    "Blandet avfall": ("#ffffff", "///"),
    "Mineralull": ("#e6e6e6", ".."),
    "Blandet EE-avfall": ("#9e9e9e", "\\\\\\"),
}
TREATMENT_STYLE = {
    "Forbrenning med energiutnyttelse": ("#5a5a5a", ""),
    "Deponering": ("#bdbdbd", "//"),
    "Materialgjenvinning": ("#ffffff", "xx"),
}
LABEL = {
    "Rent Trevirke": "Rent trevirke",
    "Behandlet Trevirke": "Behandlet trevirke",
    "Blandet EE-avfall": "EE-avfall",
}

plt.rcParams.update({
    "font.size": 9,
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.6,
    "hatch.linewidth": 0.6,
    "hatch.color": "#222222",
})


def read_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def num_no(v: float, decimals: int = 1) -> str:
    """Norwegian number format: space as thousands separator, decimal comma."""
    s = f"{v:,.{decimals}f}".replace(",", " ").replace(".", ",")
    return s


def date_no(d: dt.date) -> str:
    return f"{d:%d.%m.%Y}"


def label(name: str) -> str:
    return LABEL.get(name, name)


def tonnes_axis(ax, axis: str = "y") -> None:
    fmt = FuncFormatter(lambda v, _: num_no(v, 0))
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(fmt)


def tidy(ax) -> None:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def source_note(fig, text: str) -> None:
    fig.text(0.01, 0.01, text, fontsize=7, color="#444444", ha="left", va="bottom", wrap=True)


# ---------------------------------------------------------------- (a)

def fig_per_month(rows: list[dict]) -> None:
    in_period = [r for r in rows if GRANT_START <= dt.date.fromisoformat(r["dato"]) <= GRANT_END]
    months = [(GRANT_START.year, m) for m in range(GRANT_START.month, GRANT_END.month + 1)]
    data: dict[str, dict] = defaultdict(lambda: defaultdict(float))
    for r in in_period:
        d = dt.date.fromisoformat(r["dato"])
        data[r["fraksjon"]][(d.year, d.month)] += float(r["mengde_kg"]) / 1000
    fractions = [f for f in STYLE if f in data] + sorted(f for f in data if f not in STYLE)
    total = sum(sum(v.values()) for v in data.values())

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    x = range(len(months))
    bottom = [0.0] * len(months)
    for f in fractions:
        vals = [data[f].get(m, 0.0) for m in months]
        face, hatch = STYLE.get(f, ("#d0d0d0", "++"))
        ax.bar(x, vals, bottom=bottom, width=0.7, color=face, hatch=hatch, edgecolor="#222222", linewidth=0.5,
               label=label(f))
        bottom = [b + v for b, v in zip(bottom, vals)]
    for i, b in enumerate(bottom):
        if b > 0:
            ax.text(i, b + 0.3, num_no(b), ha="center", va="bottom", fontsize=10)
    ax.set_xticks(list(x), [MONTHS[m - 1] for _, m in months])
    ax.set_ylabel("Tonn", fontsize=11)
    ax.tick_params(labelsize=11)
    ax.set_ylim(0, max(bottom) * 1.15 + 0.5)
    tonnes_axis(ax)
    ax.grid(axis="y", color="#dddddd", linewidth=0.5)
    ax.set_axisbelow(True)
    tidy(ax)
    ax.legend(frameon=False, fontsize=10, loc="upper left")
    ax.set_title(f"Avfall levert til Franzefoss per måned i tilskuddsperioden, {GRANT_START.year}\n"
                 f"(i alt {num_no(total)} tonn)", fontsize=11.5, loc="left")
    source_note(fig, f"Kilde: veide leveranser i Franzefoss sin kundeportal (franzefoss.csv). "
                     "Prosjektperioden er 25.02.2026 til 25.12.2026.")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save_figure(fig, OUT / "avfall_per_maaned")
    plt.close(fig)


# ---------------------------------------------------------------- (b)

def fig_treatment_sorting(rows: list[dict]) -> None:
    total = sum(float(r["mengde_kg"]) for r in rows) / 1000
    by_treat: dict[str, float] = defaultdict(float)
    for r in rows:
        by_treat[r["behandling"]] += float(r["mengde_kg"]) / 1000
    mixed = sum(float(r["mengde_kg"]) for r in rows if r["avfallskode"].startswith("99")) / 1000
    first = min(r["dato"] for r in rows)
    last = max(r["dato"] for r in rows)

    bars = [
        ("Behandling", [(t, by_treat[t], *TREATMENT_STYLE.get(t, ("#d0d0d0", "++")))
                        for t in sorted(by_treat, key=lambda k: -by_treat[k])]),
        ("Sortering", [("Sortert på byggeplassen", total - mixed, "#8c8c8c", ""),
                       ("Blandet avfall", mixed, "#ffffff", "///")]),
    ]
    fig, ax = plt.subplots(figsize=(7.2, 3.1))
    for yi, (_, parts) in enumerate(bars):
        left = 0.0
        small = []
        for name, t, face, hatch in parts:
            share = 100 * t / total
            ax.barh(yi, share, left=left, height=0.55, color=face, hatch=hatch, edgecolor="#222222", linewidth=0.5)
            if share >= 15:
                text = f"{name}\n{num_no(share)} % ({num_no(t)} t)"
                dark = face in ("#5a5a5a", "#8c8c8c")
                box = None if dark else {"boxstyle": "square,pad=0.2", "facecolor": "white", "edgecolor": "none"}
                ax.text(left + share / 2, yi, text, ha="center", va="center", fontsize=8,
                        color="white" if dark else "black", bbox=box)
            else:
                small.append((left + share / 2, f"{name}: {num_no(share)} % ({num_no(t)} t)"))
            left += share
        # narrow segments are labelled below the bar, right-aligned, with a leader line
        for k, (xmid, text) in enumerate(small):
            ax.annotate(text, xy=(xmid, yi + 0.275), xytext=(99, yi + 0.45 + 0.17 * k), ha="right", va="center",
                        fontsize=8, arrowprops={"arrowstyle": "-", "color": "#444444", "linewidth": 0.5})
    ax.set_yticks(range(len(bars)), [b[0] for b in bars])
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.45, len(bars) - 0.3)
    ax.invert_yaxis()
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f} %"))
    tidy(ax)
    ax.set_title(f"Behandling og sorteringsgrad, alle leveranser {date_no(dt.date.fromisoformat(first))}–"
                 f"{date_no(dt.date.fromisoformat(last))} ({num_no(total)} tonn)", fontsize=10, loc="left")
    source_note(fig, "Kilde: Franzefoss sin kundeportal (franzefoss.csv). Behandling slik Franzefoss oppgir den. "
                     "Sorteringsgrad = andelen som ikke er blandet avfall, samme definisjon som i portalen.")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    save_figure(fig, OUT / "avfall_behandling_sortering")
    plt.close(fig)


# ---------------------------------------------------------------- (c)

def fig_climate(rows: list[dict], transport: list[dict]) -> bool:
    if not rows or not rows[0].get("co2_utslipp_kg"):
        print("no CO2 columns in franzefoss.csv; climate figure skipped")
        return False
    em: dict[str, float] = defaultdict(float)
    gain: dict[str, float] = defaultdict(float)
    for r in rows:
        em[r["fraksjon"]] += float(r["co2_utslipp_kg"] or 0) / 1000
        gain[r["fraksjon"]] += float(r["co2_gevinst_kg"] or 0) / 1000
    fractions = sorted(em, key=lambda k: -em[k])
    names = [label(f) for f in fractions]
    em_vals = [em[f] for f in fractions]
    gain_vals = [gain[f] for f in fractions]
    tr = sum(float(t["co2_utslipp_kg"]) for t in transport) / 1000
    trips = sum(float(t["antall"]) for t in transport)
    if transport:
        names.append(f"Transport ({trips:.0f} containerturer)")
        em_vals.append(tr)
        gain_vals.append(0.0)
    first = min(r["dato"] for r in rows)
    last = max(r["dato"] for r in rows)

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    y = list(range(len(names)))
    h = 0.38
    ax.barh([i - h / 2 for i in y], em_vals, height=h, color="#4d4d4d", edgecolor="#222222", linewidth=0.5,
            label="Utslipp (t CO₂-ekv.)")
    ax.barh([i + h / 2 for i in y], gain_vals, height=h, color="#ffffff", hatch="///", edgecolor="#222222",
            linewidth=0.5, label="Klimagevinst (t CO₂-ekv.)")
    xmax = max(em_vals + gain_vals)
    for i, (e, g) in enumerate(zip(em_vals, gain_vals)):
        ax.text(e + xmax * 0.01, i - h / 2, num_no(e, 1 if e >= 0.1 else 2), va="center", fontsize=8)
        if g:
            ax.text(g + xmax * 0.01, i + h / 2, num_no(g, 1 if g >= 0.1 else 2), va="center", fontsize=8)
    ax.set_yticks(y, names)
    ax.invert_yaxis()
    ax.set_xlim(0, xmax * 1.12)
    ax.set_xlabel("Tonn CO₂-ekvivalenter")
    tonnes_axis(ax, "x")
    ax.grid(axis="x", color="#dddddd", linewidth=0.5)
    ax.set_axisbelow(True)
    tidy(ax)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    total_em = sum(em_vals)
    ax.set_title(f"Franzefoss sitt klimaregnskap per fraksjon, {date_no(dt.date.fromisoformat(first))}–"
                 f"{date_no(dt.date.fromisoformat(last))}\nUtslipp i alt {num_no(total_em)} t, "
                 f"gevinst {num_no(sum(gain_vals))} t CO₂-ekv.", fontsize=10, loc="left")
    source_note(fig, "Kilde: Franzefoss sin kundeportal, klimaregnskapet (franzefoss.csv og franzefoss_transport.csv). "
                     "Utslippet følger avfallet fra det oppstår til det er sluttbehandlet, med Franzefoss sine faktorer "
                     "per avfallstype. Transport er regnet med standard kjørelengde og utslippsfaktor per biltype.")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    save_figure(fig, OUT / "avfall_klimaregnskap")
    plt.close(fig)
    return True


def main() -> None:
    rows = read_csv(DELIVERIES)
    transport = read_csv(TRANSPORT) if TRANSPORT.exists() else []
    fig_per_month(rows)
    fig_treatment_sorting(rows)
    fig_climate(rows, transport)
    print(f"figures written to {OUT}")


if __name__ == "__main__":
    main()
