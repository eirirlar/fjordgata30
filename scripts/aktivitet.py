"""Activity overview per grant: hours and invoices per month, ready for annotation.

Reads (never writes) the Werkz export and the split report in ../stotte, and writes
annotation sheets to stotte/aktivitet/:

    <grant>_timer.csv       one row per person and month
    <grant>_fakturaer.csv   one row per supplier and month

Suggested activities per month come from stotte/aktivitet/forslag.json
({"YYYY-MM": "text", "YYYY-MM|<person or supplier>": "text"}). Sources per month
(history entries and meeting notes) are listed automatically.

Usage:
    uv run python scripts/aktivitet.py --grant KMF            # write the sheets
    uv run python scripts/aktivitet.py --grant KMF --digest   # print sources per month
"""

import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

GRANTS = {  # key: (grant id in the split report, column in appendix A)
    "KMF": ("KMF-FG30", 0),
    "BYA": ("BYA-FG30", 1),
    "UNI": ("UNI-FG30", 2),
    "ENOVA-KL": ("ENOVA-KL-FG30", 3),
    "ENOVA-OM": ("ENOVA-OM-FG30", 4),
    "SF": ("SF-FG30", 5),
}
SHORT = {"KMF-FG30": "KMF", "BYA-FG30": "BYA", "UNI-FG30": "UNI",
         "ENOVA-KL-FG30": "Enova KL", "ENOVA-OM-FG30": "Enova OM", "SF-FG30": "SkatteFUNN"}
WERKZ = Path("../stotte/exports/export_werkz_kodeworks_20240101-20261127.csv")
SPLIT = Path("../stotte/docs/kodeworks_eiendom_split_2026-12.md")
OUT = Path("stotte/aktivitet")


def num(s):
    s = s.strip().replace(",", "")
    return float(s) if s else 0.0


def read_split(path):
    text = path.read_text(encoding="utf-8")
    a = text.split("## Appendix A")[1].split("## Appendix B")[0]
    b = text.split("## Appendix B")[1].split("\n## ")[0]
    vouchers = []
    for line in a.splitlines():
        if not re.match(r"\| \d+-20\d\d \|", line):
            continue
        c = [x.strip() for x in line.strip("|").split("|")]
        vouchers.append({"voucher": c[0], "date": c[1], "supplier": c[2],
                         "ex_vat": num(c[4]), "alloc": [num(x) for x in c[5:11]]})
    claims = []
    for line in b.splitlines():
        m = re.match(r"\| ([A-Z-]+FG30)(?: \(wages\))? \| (.+?) \((.+?)\) \| (\S+) to (\S+) \(exclusive\) \| ([\d.]+) \| ([\d.,]+) \|", line)
        if m:
            claims.append({"grant": m.group(1), "person": m.group(2), "kind": m.group(3),
                           "start": m.group(4), "end": m.group(5),
                           "hours": float(m.group(6)), "rate": num(m.group(7))})
    return vouchers, claims


def claim_rows(claim, werkz):
    """Werkz rows behind a claim, in date order, capped at the claimed hours."""
    imputed = "imputed" in claim["kind"]
    project = "FG30 Imputed" if imputed else "FG30 Fase 1"
    rows = sorted((r for r in werkz if r["worker"] == claim["person"] and r["project"] == project
                   and claim["start"] <= r["date"] < claim["end"]), key=lambda r: r["date"])
    left, out = claim["hours"], []
    for r in rows:
        h = min(float(r["hours"]), left)
        if h <= 0:
            break
        out.append((r, h))
        left -= h
    return out


def clean_comment(c):
    c = re.sub(r"\s*\[[^\]]*\]", "", c or "").strip(" |;")
    return c


def month_sources():
    src = defaultdict(list)
    for line in Path("historikk.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\*\*(\d\d)\.(\d\d)\.(\d{4})\*\* – \*\*(.+?)\*\*", line)
        if m:
            if "CLAUDE.md" in m.group(4):
                continue
            src[f"{m.group(3)}-{m.group(2)}"].append(f"historikk {m.group(1)}.{m.group(2)}: {m.group(4).rstrip('.')}")
    for p in sorted(Path("referat").glob("20*.md")):
        src[p.name[:7]].append(f"referat/{p.name}")
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grant", required=True, choices=GRANTS)
    ap.add_argument("--digest", action="store_true", help="print sources per month and exit")
    args = ap.parse_args()
    gid, col = GRANTS[args.grant]

    werkz = list(csv.DictReader(WERKZ.open(encoding="utf-8")))
    vouchers, claims = read_split(SPLIT)
    sources = month_sources()

    # hours per (month, person) for this grant, and which other grants cover the same rows
    covered = defaultdict(set)  # (date, person) -> grants
    for cl in claims:
        for r, _ in claim_rows(cl, werkz):
            covered[(r["date"], cl["person"])].add(SHORT[cl["grant"]])
    hours = defaultdict(lambda: {"hours": 0.0, "amount": 0.0, "comments": [], "rates": set(), "other": set(), "type": ""})
    for cl in (c for c in claims if c["grant"] == gid):
        for r, h in claim_rows(cl, werkz):
            k = (r["date"][:7], cl["person"])
            e = hours[k]
            e["hours"] += h
            e["amount"] += h * cl["rate"]
            e["rates"].add(cl["rate"])
            e["type"] = "dugnad" if "imputed" in cl["kind"] else "lønn"
            e["other"] |= covered[(r["date"], cl["person"])] - {SHORT[gid]}
            c = clean_comment(r["comment"])
            if c and c not in e["comments"]:
                e["comments"].append(c)

    inv = defaultdict(lambda: {"amount": 0.0, "vouchers": [], "other": set()})
    for v in vouchers:
        a = v["alloc"][col]
        if a <= 0:
            continue
        k = (v["date"][:7], v["supplier"])
        inv[k]["amount"] += a
        inv[k]["vouchers"].append(v["voucher"])
        inv[k]["other"] |= {list(SHORT.values())[i] for i, x in enumerate(v["alloc"]) if x > 0 and i != col}

    months = sorted({k[0] for k in hours} | {k[0] for k in inv})
    if args.digest:
        for m in months:
            h = sum(e["hours"] for k, e in hours.items() if k[0] == m)
            i = sum(e["amount"] for k, e in inv.items() if k[0] == m)
            print(f"== {m}  timer {h:g}  fakturaer {i:,.0f}")
            for k, e in sorted(hours.items()):
                if k[0] == m and e["comments"]:
                    print(f"   {k[1]}: {'; '.join(e['comments'])[:300]}")
            for s in sources.get(m, []):
                print(f"   - {s[:160]}")
        return

    fpath = OUT / "forslag.json"
    forslag = json.loads(fpath.read_text(encoding="utf-8")) if fpath.exists() else {}

    def suggestion(month, who):
        """Month-and-name text if given, else the month text; plus the name's default."""
        parts = [forslag.get(f"{month}|{who}") or forslag.get(month, ""), forslag.get(f"*|{who}", "")]
        return " ".join(x for x in parts if x)

    def invoice_suggestion(month, supplier):
        """Month-and-supplier text if given, else the supplier's default."""
        return forslag.get(f"{month}|{supplier}") or forslag.get(f"*|{supplier}", "")

    OUT.mkdir(parents=True, exist_ok=True)
    key = args.grant.lower()
    with (OUT / f"{key}_timer.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["maaned", "person", "type", "timer", "sats", "belop", "ogsaa_paa",
                    "werkz_kommentarer", "forslag_aktivitet", "kilder_i_maaneden", "annotering"])
        for (m, p), e in sorted(hours.items()):
            w.writerow([m, p, e["type"], f"{e['hours']:g}", "/".join(f"{r:g}" for r in sorted(e["rates"])),
                        f"{e['amount']:.2f}", ", ".join(sorted(e["other"])), "; ".join(e["comments"]),
                        suggestion(m, p), " | ".join(sources.get(m, [])), ""])
    with (OUT / f"{key}_fakturaer.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["maaned", "leverandor", "bilag", "belop_eks_mva", "ogsaa_paa",
                    "forslag_aktivitet", "kilder_i_maaneden", "annotering"])
        for (m, s), e in sorted(inv.items()):
            w.writerow([m, s, ", ".join(e["vouchers"]), f"{e['amount']:.2f}", ", ".join(sorted(e["other"])),
                        invoice_suggestion(m, s), " | ".join(sources.get(m, [])), ""])
    th = sum(e["hours"] for e in hours.values())
    ta = sum(e["amount"] for e in hours.values())
    ti = sum(e["amount"] for e in inv.values())
    print(f"{args.grant}: {len(hours)} timerader ({th:g} t, {ta:,.2f} kr), {len(inv)} fakturarader ({ti:,.2f} kr)")


if __name__ == "__main__":
    main()
