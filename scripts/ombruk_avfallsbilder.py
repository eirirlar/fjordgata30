# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Merge the waste photo classification and summarise the Franzefoss deliveries.

Inputs (read only):
    prosjektering/ombruk/avfall/bildeklassifisering/kandidater.csv   candidate photos (image tags)
    prosjektering/ombruk/avfall/bildeklassifisering/utvalg.csv       classified sample (incl. weak tags)
    prosjektering/ombruk/avfall/bildeklassifisering/klass_*.csv      classified photos: klass_del*.csv (strong
                                                                     tags) and later rounds such as
                                                                     klass_runde2_del*.csv (optional)
    prosjektering/ombruk/avfall/franzefoss.csv                       weighed deliveries (scripts/franzefoss_fetch.py)
    prosjektering/ombruk/avfall/franzefoss_transport.csv             container trips with transport CO2 (optional)

Outputs:
    prosjektering/ombruk/avfall/bilder.csv   one row per candidate photo
    prosjektering/ombruk/avfall/README.md    the generated blocks between
                                             <!-- BEGIN name --> and <!-- END name --> are replaced

Usage (from project root):
    uv run scripts/ombruk_avfallsbilder.py           # write bilder.csv and update README blocks
    uv run scripts/ombruk_avfallsbilder.py --check   # exit 1 if the outputs are not up to date
"""

from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import io
import re
import sys
from pathlib import Path

AVFALL = Path("prosjektering/ombruk/avfall")
CLASS_DIR = AVFALL / "bildeklassifisering"
FRANZEFOSS_CSV = AVFALL / "franzefoss.csv"
TRANSPORT_CSV = AVFALL / "franzefoss_transport.csv"
OUT_CSV = AVFALL / "bilder.csv"
README = AVFALL / "README.md"

# Enova grant: costs accepted from the application date to the agreed end date
# (bakgrunn/stotte/enova_om/tilskuddsbrev.md).
GRANT_START = dt.date(2026, 1, 21)
GRANT_END = dt.date(2026, 12, 25)

# Photo fraction -> Franzefoss waste codes. Wood cannot be split into clean and
# treated from a photo, so both codes are given. Fractions not listed here
# (several fractions, concrete/brick/stone, plastic/cardboard, hazardous waste,
# not waste) were not delivered to Franzefoss as a fraction of their own.
FRACTION_CODES = {
    "trevirke": ["1141", "1142"],
    "gips": ["1615"],
    "isolasjon": ["1617"],
    "EE-avfall": ["1599"],
    "blandet avfall": ["9912"],
}

# Corrections after looking at the photos (T220.13).
CORRECTIONS = {
    "20261008_111801.jpg": {
        "ombruk_lagt_til_side": "nei",
        "note": "Rettet: stokkene ligger i en avfallscontainer på gata, ikke lagt til side.",
    },
    "20261122_130237.jpg": {
        "viser": "haug inne",
        "ombruk_lagt_til_side": "usikker",
        "note": "Rettet: bildet viser ikke om stokkene er lagt til side eller venter på container.",
    },
}

# Photos chosen to illustrate sorting and what is kept, in README order.
ILLUSTRATIONS = [
    ("20260727_063738.jpg", "Container med mineralull, i sekker og som plater"),
    ("20261011_202616.jpg", "Sortering inne: gips, mineralull, sekker og kappede stokker i hver sin haug"),
    ("20261014_114302.jpg", "To containere på gata, én med gipsplater og én med mineralull i sekker"),
    ("20261023_141423.jpg", "EE-avfall (lysarmaturer og kabler) i bur, ved siden av gipscontaineren"),
    ("20261123_143722.jpg", "Container med råtne bord, kapp og sagflis (trevirke)"),
    ("20261127_110412.jpg", "Dører, rekkverk, plater, lekter og isolasjon samlet i en bod"),
    ("20261112_062153.jpg", "Kappede tømmerstokker stablet ved en søyle i kjelleren"),
    ("20261203_134726.jpg", "Kjelleren: stokker lagt langs muren og stein samlet ved murfoten"),
    ("20261211_080601.jpg", "Stokker i kjelleren nummerert og målt med tommestokk til ombrukskartleggingen"),
]

COLUMNS = ["fil", "dato", "drive_lenke", "tagger", "klassifisert", "fraksjon", "fraksjon_franzefoss",
           "viser", "ombruk_lagt_til_side", "egnet_illustrasjon", "kommentar", "tema"]

# Columns of the classification files; anything else (from later rounds) goes to 'tema'
CLASS_COLUMNS = {"fil", "dato", "drive_lenke", "fraksjon", "viser", "ombruk_lagt_til_side",
                 "egnet_illustrasjon", "kommentar"}


def read_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def kg(v: float) -> str:
    """Norwegian number format with space as thousands separator."""
    return f"{v:,.0f}".replace(",", " ")


def pct(part: float, whole: float) -> str:
    return f"{100 * part / whole:.1f}".replace(".", ",") + " %"


def date_no(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{d}.{m}.{y}"


# ---------------------------------------------------------------- photos

def load_classification() -> dict[str, dict]:
    cls: dict[str, dict] = {}
    for path in [CLASS_DIR / "utvalg.csv", *sorted(CLASS_DIR.glob("klass_*.csv"))]:
        for r in read_csv(path):
            if r["fil"] in cls:
                sys.exit(f"duplicate classification: {r['fil']} in {path}")
            r.setdefault("egnet_illustrasjon", "")
            r["tema"] = theme_of(r)
            if path.name == "utvalg.csv":
                r["egnet_illustrasjon"] = "ikke vurdert"
            cls[r["fil"]] = r
    return cls


def theme_of(r: dict) -> str:
    """'tema' as given; other unknown columns are kept as 'column: value'."""
    parts = [(r.get("tema") or "").strip()]
    parts += [f"{k}: {v.strip()}" for k, v in r.items()
              if k not in CLASS_COLUMNS and k != "tema" and k is not None and (v or "").strip()]
    return "; ".join(p for p in parts if p)


def build_photo_rows(code_names: dict[str, str]) -> list[dict]:
    candidates = read_csv(CLASS_DIR / "kandidater.csv")
    cls = load_classification()
    names = {c["fil"] for c in candidates}
    missing = sorted(set(cls) - names)
    if missing:
        sys.exit(f"classified photos missing from kandidater.csv: {missing}")
    for f in list(CORRECTIONS) + [f for f, _ in ILLUSTRATIONS]:
        if f not in cls:
            sys.exit(f"{f} is not classified")
    rows = []
    for c in sorted(candidates, key=lambda r: r["fil"]):
        row = {k: "" for k in COLUMNS}
        row.update(fil=c["fil"], dato=c["dato"], drive_lenke=c["drive_lenke"], tagger=c["tagger"])
        r = cls.get(c["fil"])
        if r is None:
            row["klassifisert"] = "nei"
        else:
            row["klassifisert"] = "ja"
            for k in ("fraksjon", "viser", "ombruk_lagt_til_side", "egnet_illustrasjon", "kommentar", "tema"):
                row[k] = r[k]
            fix = CORRECTIONS.get(c["fil"], {})
            for k, v in fix.items():
                if k == "note":
                    row["kommentar"] = f"{row['kommentar']}. {v}" if row["kommentar"] else v
                else:
                    row[k] = v
            codes = FRACTION_CODES.get(row["fraksjon"], [])
            row["fraksjon_franzefoss"] = " eller ".join(f"{code_names[k]} ({k})" for k in codes)
        rows.append(row)
    chosen = {f for f, _ in ILLUSTRATIONS}
    for row in rows:
        if row["fil"] in chosen:
            row["egnet_illustrasjon"] = "valgt"
        if row["klassifisert"] == "ja" and not row["fraksjon"]:
            sys.exit(f"classified photo without fraction: {row['fil']}")
    return rows


def csv_text(rows: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


# ---------------------------------------------------------------- deliveries

def period_label(d: dt.date) -> str:
    if d < GRANT_START:
        return "før tilskuddsperioden"
    if d > GRANT_END:
        return "etter tilskuddsperioden"
    return "i tilskuddsperioden"


def block_amounts(deliveries: list[dict]) -> str:
    total = sum(float(r["mengde_kg"]) for r in deliveries)
    by_code: dict[str, dict] = {}
    for r in deliveries:
        e = by_code.setdefault(r["avfallskode"], {"name": r["fraksjon"], "treat": r["behandling"], "n": 0, "kg": 0.0,
                                                  "periods": collections.Counter()})
        if e["treat"] != r["behandling"]:
            sys.exit(f"fraction {r['avfallskode']} has more than one treatment")
        e["n"] += 1
        e["kg"] += float(r["mengde_kg"])
        e["periods"][period_label(dt.date.fromisoformat(r["dato"]))] += float(r["mengde_kg"])
    groups = collections.defaultdict(lambda: {"n": 0, "kg": 0.0, "codes": collections.Counter(), "dates": []})
    for r in deliveries:
        d = dt.date.fromisoformat(r["dato"])
        g = groups[(d.year, period_label(d))]
        g["n"] += 1
        g["kg"] += float(r["mengde_kg"])
        g["codes"][r["avfallskode"]] += float(r["mengde_kg"])
        g["dates"].append(r["dato"])
    periods = sorted({p for e in by_code.values() for p in e["periods"]},
                     key=["før tilskuddsperioden", "i tilskuddsperioden", "etter tilskuddsperioden"].index)
    first, last = min(r["dato"] for r in deliveries), max(r["dato"] for r in deliveries)

    out = []
    out.append(f"Franzefoss har veid {len(deliveries)} leveranser fra {date_no(first)} til {date_no(last)}, "
               f"til sammen {kg(total)} kg.")
    out.append("")
    out.append("**Per fraksjon og behandling.** Avfallskode etter NS 9431 og behandling slik Franzefoss oppgir dem.")
    out.append("")
    head = "| Avfallskode | Fraksjon | Behandling | Leveranser | " + " | ".join(f"kg {p}" for p in periods) + " | kg i alt | Andel |"
    out.append(head)
    out.append("|---|---|---|---:|" + "---:|" * len(periods) + "---:|---:|")
    for code in sorted(by_code):
        e = by_code[code]
        cells = " | ".join(kg(e["periods"].get(p, 0)) for p in periods)
        out.append(f"| {code} | {e['name']} | {e['treat']} | {e['n']} | {cells} | {kg(e['kg'])} | {pct(e['kg'], total)} |")
    sums = " | ".join(f"**{kg(sum(e['periods'].get(p, 0) for e in by_code.values()))}**" for p in periods)
    out.append(f"| | **Sum** | | **{len(deliveries)}** | {sums} | **{kg(total)}** | **100,0 %** |")
    out.append("")
    out.append(f"**Per år og tilskuddsperiode.** Tilskuddsperioden er regnet fra {GRANT_START:%d.%m.%Y} til "
               f"{GRANT_END:%d.%m.%Y}.")
    out.append("")
    out.append("| År | Periode | Leveranser | Første og siste leveranse | kg | Fraksjoner (kg) |")
    out.append("|---|---|---:|---|---:|---|")
    for (year, p), g in sorted(groups.items()):
        fr = ", ".join(f"{by_code[c]['name']} {kg(v)}" for c, v in g["codes"].most_common())
        span = f"{date_no(min(g['dates']))}–{date_no(max(g['dates']))}"
        out.append(f"| {year} | {p} | {g['n']} | {span} | {kg(g['kg'])} | {fr} |")
    out.append("")
    treat = collections.Counter()
    for r in deliveries:
        treat[r["behandling"]] += float(r["mengde_kg"])
    out.append("**Per behandling.**")
    out.append("")
    out.append("| Behandling | kg | Andel |")
    out.append("|---|---:|---:|")
    for t, v in treat.most_common():
        out.append(f"| {t} | {kg(v)} | {pct(v, total)} |")
    out.append("")
    mixed = sum(float(r["mengde_kg"]) for r in deliveries if r["avfallskode"].startswith("99"))
    out.append(f"**Sorteringsgrad:** {pct(total - mixed, total)}, regnet som andelen som ikke er blandet avfall: "
               f"({kg(total)} − {kg(mixed)}) / {kg(total)}. Det er samme definisjon som i Franzefoss sin rapport.")
    return "\n".join(out)


def tonnes(v_kg: float) -> str:
    return f"{v_kg / 1000:,.1f}".replace(",", " ").replace(".", ",")


def block_climate(deliveries: list[dict], transport: list[dict]) -> str:
    """Franzefoss' own climate account (portal 'Klimaregnskap') for the same deliveries."""
    if not deliveries or not deliveries[0].get("co2_utslipp_kg"):
        return "Klimatallene fra Franzefoss er ikke hentet (kolonnene `co2_*` i `franzefoss.csv` er tomme)."
    by_code: dict[str, dict] = {}
    for r in deliveries:
        e = by_code.setdefault(r["avfallskode"], {"name": r["fraksjon"], "treat": r["behandling"],
                                                  "kg": 0.0, "em": 0.0, "gain": 0.0})
        e["kg"] += float(r["mengde_kg"])
        e["em"] += float(r["co2_utslipp_kg"] or 0)
        e["gain"] += float(r["co2_gevinst_kg"] or 0)
    waste_em = sum(e["em"] for e in by_code.values())
    waste_gain = sum(e["gain"] for e in by_code.values())
    total_kg = sum(e["kg"] for e in by_code.values())
    tr_em = sum(float(t["co2_utslipp_kg"]) for t in transport)
    trips = sum(float(t["antall"]) for t in transport)

    def in_grant(iso: str) -> bool:
        return GRANT_START <= dt.date.fromisoformat(iso) <= GRANT_END

    g_em = sum(float(r["co2_utslipp_kg"] or 0) for r in deliveries if in_grant(r["dato"]))
    g_gain = sum(float(r["co2_gevinst_kg"] or 0) for r in deliveries if in_grant(r["dato"]))
    g_tr = sum(float(t["co2_utslipp_kg"]) for t in transport if in_grant(t["dato"]))

    per_tonne = f"{waste_em / total_kg:.2f}".replace(".", ",")
    out = []
    out.append(f"Franzefoss regner utslipp av {tonnes(waste_em)} t CO₂-ekvivalenter fra avfallet og "
               f"{tonnes(tr_em)} t fra transporten ({trips:.0f} containerturer), til sammen "
               f"{tonnes(waste_em + tr_em)} t. Klimagevinsten er {tonnes(waste_gain)} t. "
               f"Utslippet fra avfallet er {per_tonne} t CO₂-ekvivalenter per tonn avfall.")
    out.append("")
    out.append("| Avfallskode | Fraksjon | Behandling | kg | Utslipp, t CO₂-ekv. | Klimagevinst, t CO₂-ekv. |")
    out.append("|---|---|---|---:|---:|---:|")
    for code in sorted(by_code, key=lambda c: -by_code[c]["em"]):
        e = by_code[code]
        out.append(f"| {code} | {e['name']} | {e['treat']} | {kg(e['kg'])} | {tonnes(e['em'])} | {tonnes(e['gain'])} |")
    out.append(f"| | Transport, {trips:.0f} containerturer | | | {tonnes(tr_em)} | |")
    out.append(f"| | **Sum** | | **{kg(total_kg)}** | **{tonnes(waste_em + tr_em)}** | **{tonnes(waste_gain)}** |")
    out.append("")
    out.append(f"I tilskuddsperioden er utslippet {tonnes(g_em)} t fra avfallet og {tonnes(g_tr)} t fra transporten, "
               f"til sammen {tonnes(g_em + g_tr)} t, og klimagevinsten er {tonnes(g_gain)} t.")
    return "\n".join(out)


def block_photos(rows: list[dict]) -> str:
    n = len(rows)
    done = [r for r in rows if r["klassifisert"] == "ja"]
    strong_names = {c["fil"] for c in read_csv(CLASS_DIR / "kandidater.csv") if c["sterke_tagger"]}
    if not strong_names <= {r["fil"] for r in done}:
        sys.exit("some photos with strong tags are not classified")
    strong = len(strong_names)
    by_fraction = collections.Counter(r["fraksjon"] for r in done)
    kept = sum(1 for r in done if r["ombruk_lagt_til_side"] == "ja")
    out = []
    out.append(f"Bildebasen har {n} kandidater med avfallsmerker. {len(done)} er klassifisert: alle {strong} med "
               f"sterke merker og {len(done) - strong} av dem som bare har «debris» eller «rubble». "
               + (f"De andre {n - len(done)} er ikke sett på (`klassifisert` = nei)." if n > len(done)
                  else "Alle kandidatene er sett på."))
    out.append("")
    out.append("| Fraksjon i bildet | Bilder |")
    out.append("|---|---:|")
    for f, c in by_fraction.most_common():
        out.append(f"| {f} | {c} |")
    out.append(f"| **Klassifisert** | **{len(done)}** |")
    out.append("")
    out.append(f"{kept} av de klassifiserte bildene viser materialer som er lagt til side for ombruk "
               f"(`ombruk_lagt_til_side` = ja).")
    themed = [r for r in done if r["tema"]]
    if themed:
        tags = collections.Counter(t.strip() for r in themed for t in r["tema"].split(";") if t.strip())
        none = tags.pop("ingen", 0)
        out.append("")
        out.append(f"{len(themed)} av de klassifiserte bildene har kolonnen `tema` (fra de senere rundene), og "
                   f"{none} av dem har tema «ingen». Et bilde kan ha flere temaer.")
        out.append("")
        out.append("| Tema | Bilder |")
        out.append("|---|---:|")
        for t, c in sorted(tags.items(), key=lambda x: (-x[1], x[0])):
            out.append(f"| {t} | {c} |")
    return "\n".join(out)


def block_illustrations(rows: list[dict]) -> str:
    by_name = {r["fil"]: r for r in rows}
    out = ["| Nr. | Fil | Dato | Viser | Drive |", "|---:|---|---|---|---|"]
    for i, (f, text) in enumerate(ILLUSTRATIONS, 1):
        r = by_name[f]
        out.append(f"| {i} | `{f}` | {date_no(r['dato'])} | {text} | [bilde]({r['drive_lenke']}) |")
    return "\n".join(out)


def replace_block(text: str, name: str, body: str) -> str:
    pat = re.compile(rf"(<!-- BEGIN {name} -->\n)(?:.*?\n)?(<!-- END {name} -->)", re.S)
    if not pat.search(text):
        sys.exit(f"README.md is missing the block markers for '{name}'")
    return pat.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="exit 1 if bilder.csv or README blocks are out of date")
    args = ap.parse_args()

    deliveries = read_csv(FRANZEFOSS_CSV)
    code_names: dict[str, str] = {}
    for r in deliveries:
        if code_names.setdefault(r["avfallskode"], r["fraksjon"]) != r["fraksjon"]:
            sys.exit(f"code {r['avfallskode']} has more than one name")
    for codes in FRACTION_CODES.values():
        for c in codes:
            if c not in code_names:
                sys.exit(f"waste code {c} not found in franzefoss.csv")

    rows = build_photo_rows(code_names)
    new_csv = csv_text(rows)
    readme = README.read_text(encoding="utf-8")
    new_readme = readme
    transport = read_csv(TRANSPORT_CSV) if TRANSPORT_CSV.exists() else []
    for name, body in (("mengder", block_amounts(deliveries)), ("klima", block_climate(deliveries, transport)),
                       ("bildetall", block_photos(rows)),
                       ("illustrasjoner", block_illustrations(rows))):
        new_readme = replace_block(new_readme, name, body)

    old_csv = OUT_CSV.read_text(encoding="utf-8") if OUT_CSV.exists() else ""
    if args.check:
        stale = [p for p, a, b in ((OUT_CSV, old_csv, new_csv), (README, readme, new_readme)) if a != b]
        print("ok" if not stale else "out of date: " + ", ".join(str(p) for p in stale))
        sys.exit(1 if stale else 0)
    OUT_CSV.write_text(new_csv, encoding="utf-8", newline="")
    README.write_text(new_readme, encoding="utf-8", newline="")
    print(f"{OUT_CSV}: {len(rows)} rows, {sum(r['klassifisert'] == 'ja' for r in rows)} classified")
    print(f"{README}: blocks updated")


if __name__ == "__main__":
    main()
