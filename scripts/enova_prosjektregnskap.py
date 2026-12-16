# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl==3.1.5"]
# ///
"""Fill in Enova's template for project accounts and hour costs for one Enova grant.

Reads (never writes) the allocation in ../stotte: data/kodeworks_eiendom/allocs.json (the
invoices and hour claims per grant), out/kodeworks_eiendom/vouchers.csv and hour_alloc.csv,
the Tripletex export (invoice numbers) and the Werkz export (hours per day). Writes a filled
copy of Enova's template (unchanged except for the rows added and the formula ranges that
follow them) and prints the totals.

Usage (from the project root):
    uv run scripts/enova_prosjektregnskap.py --project ENOVA-KL-FG30 \
        --out leveranser/2026-12-16_enova_kl_prosjektregnskap.xlsx
"""
import argparse
import csv
import datetime as dt
import json
import re
from collections import defaultdict
from copy import copy
from pathlib import Path

import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation

STOTTE = Path("../stotte")
TEMPLATE = STOTTE / "background/laws/funders/enova/mal_prosjektregnskap_og_timekostnader_2026-02-05.xlsx"
ALLOCS = STOTTE / "data/kodeworks_eiendom/allocs.json"
VOUCHERS = STOTTE / "out/kodeworks_eiendom/vouchers.csv"
HOUR_ALLOC = STOTTE / "out/kodeworks_eiendom/hour_alloc.csv"
TRIPLETEX = STOTTE / "exports/export_kodeworks_eiendom_20240401-20261231.csv"
WERKZ = STOTTE / "exports/export_werkz_kodeworks_20240101-20261127.csv"

PROJECTS = {
    "ENOVA-KL-FG30": {"case": "26/2548", "title": "Energikartlegging Fjordgata 30"},
    "ENOVA-OM-FG30": {"case": "26/2555", "title": "Mulighetsstudie ombruk Fjordgata 30"},
}
RECIPIENT = "KodeWorks Eiendom AS (org.nr. 920 478 506)"
PERIOD = "Denne perioden"  # nothing has been reported to Enova before
COST_ITEM = {"tjen": "Innkjøp av tjenester", "pers": "Egne timer"}
JOB_TITLE = "Bygg- og anleggsarbeider"  # employment contracts, section 4

# What each supplier's cost is, for the column "Hva gjelder denne kostnaden?"
SUPPLIER_TEXT = {
    "HRP AS": "Rådgiver: energikartlegging med befaringer og prosjektledelse. Del av en samlet rådgiverleveranse fordelt på flere fakturaer.",
    "SIVILINGENIØRENE HARBOE OG LEGANGER AS": "Rådgivende ingeniør bygg: konstruksjonsteknisk vurdering av bæresystemet (forprosjekt).",
    "Ruta Entreprenør AS": "Midlertidig tilgang til kjelleren for undersøkelser på stedet.",
    "Franzefoss Gjenvinning AS": "Containere og bortkjøring av sortert avfall fra åpning og demontering i bygget.",
    "TrøndelagKraft AS": "Strøm i kartleggingsperioden: varme og lys for arbeidet i bygget.",
    "Tensio Ts AS": "Nettleie for strømmen i kartleggingsperioden.",
    "Trondheim kommune": "Vann og avløp i kartleggingsperioden.",
    "Retura TRV AS": "Renovasjon: bortkjøring av avfall fra arbeidet i bygget.",
    "AddSecure AS": "Alarmoverføring fra brannalarmen, nødvendig for arbeid i bygget.",
}


def tripletex_invoices():
    """Voucher key -> (supplier, invoice number) from the supplier-debt line of each voucher."""
    rows = csv.DictReader(TRIPLETEX.read_bytes().decode("cp1252").splitlines(), delimiter=";")
    out = {}
    for r in rows:
        if r["Kontonummer"] == "2400" and r["Fakturanummer"]:
            out[f"{r['Bilagsnummer']}-{r['Bilagsår']}"] = (r["Leverandørnavn"], r["Fakturanummer"])
    return out


def voucher_info():
    """Voucher key -> (date, supplier) from the first cost line in stotte's voucher table."""
    out = {}
    for r in csv.DictReader(VOUCHERS.open(encoding="utf-8")):
        if r["FirstCostLineOfVoucher"] == "True":
            out[r["VoucherKey"]] = (r["Date"], r["Supplier"])
    return out


def clean_comment(c):
    c = re.sub(r"\s*\[[^\]]*\]?\s*$", "", c or "")  # internal source notes in brackets
    c = re.sub(r"\s*\((paid via|[0-9.]+ h in the email)[^)]*\)", "", c)
    return c.replace("Riving/rydding Fjordgata 30", "Riving og rydding i bygget").strip()


def hour_rows(project, claims):
    """One row per person and day, from stotte's hour claims and the Werkz export."""
    werkz = list(csv.DictReader(WERKZ.open(encoding="utf-8")))
    alloc = [r for r in csv.DictReader(HOUR_ALLOC.open(encoding="utf-8")) if r["ProjectID"] == project]
    rows = []
    for claim in claims:
        name = claim["description"].split(" (")[0]
        a, b = claim["work_period"].split("/")
        days = set()
        for r in alloc:
            if r["DateFrom"] == a and r["DateTo"] == b and name in r["WerkzRefs"]:
                days |= {d.split("|")[0] for d in r["WerkzRefs"].split(";") if f"|{name}|" in d}
        sel = sorted((r for r in werkz if r["worker"] == name and r["date"] in days), key=lambda r: r["date"])
        hours = sum(float(r["hours"]) for r in sel)
        if abs(hours - claim["hours"]) > 1e-6:
            raise SystemExit(f"{name}: Werkz has {hours} h on the claimed days, the claim is {claim['hours']} h")
        for r in sel:
            rows.append({"name": name, "date": dt.date.fromisoformat(r["date"]), "activity": clean_comment(r["comment"]),
                         "rate": claim["rate_nok"], "hours": float(r["hours"])})
    return rows


def copy_row_style(ws, src, dst, ncols):
    for col in range(1, ncols + 1):
        s, d = ws.cell(src, col), ws.cell(dst, col)
        if s.has_style:
            d._style = copy(s._style)


def grow(ws, first, last, needed, ncols):
    """Insert rows before `last` so the input block first..last holds `needed` rows. Returns the new last row."""
    extra = max(0, needed - (last - first + 1))
    if extra:
        ws.insert_rows(last, extra)
        for r in range(last, last + extra):
            copy_row_style(ws, last + extra, r, ncols)
    return last + extra


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--project", required=True, choices=sorted(PROJECTS))
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    meta = PROJECTS[args.project]

    lines = json.loads(ALLOCS.read_text(encoding="utf-8"))[args.project]
    inv_no, info = tripletex_invoices(), voucher_info()

    invoices, claims = [], []
    for line in lines:
        item = COST_ITEM[line["category"]]
        for v in line.get("vouchers") or []:
            date, supplier = info[v["id"]]
            supplier_tx, number = inv_no.get(v["id"], (supplier, ""))
            supplier = supplier or supplier_tx
            invoices.append({"item": item, "key": v["id"], "number": number, "date": dt.date.fromisoformat(date),
                             "supplier": supplier, "amount": v["amount"], "text": SUPPLIER_TEXT.get(supplier, "")})
        claims += line.get("sub_lines") or []
    invoices.sort(key=lambda r: (r["date"], r["key"]))
    hours = hour_rows(args.project, claims)

    wb = openpyxl.load_workbook(TEMPLATE)
    fo, tl, ov = wb["Fakturaoversikt"], wb["Timeliste for egeninnsats"], wb["Oversikt for rapportering"]

    # Hour sheet first: the invoice sheet's total refers to the hour sheet's sum row.
    t_last = grow(tl, 12, 32, len(hours), 9)
    for i, h in enumerate(hours):
        r = 12 + i
        tl.cell(r, 1, PERIOD); tl.cell(r, 2, h["name"]); tl.cell(r, 3, JOB_TITLE)
        tl.cell(r, 4, h["date"]); tl.cell(r, 5, COST_ITEM["pers"]); tl.cell(r, 6, h["activity"])
        tl.cell(r, 7, h["rate"]); tl.cell(r, 8, h["hours"]); tl.cell(r, 9, f"=G{r}*H{r}")
    for r in range(12 + len(hours), t_last + 1):
        tl.cell(r, 5, None)  # the template's hint text in E12, when not overwritten
    t_sum = t_last + 1
    tl.cell(t_sum, 8, f"=SUM(H12:H{t_last})"); tl.cell(t_sum, 9, f"=SUM(I12:I{t_last})")
    for r in range(12, t_last + 1):
        tl.cell(r, 4).number_format = "dd.mm.yyyy"

    f_last = grow(fo, 10, 30, len(invoices), 8)
    for i, v in enumerate(invoices):
        r = 10 + i
        fo.cell(r, 1, PERIOD); fo.cell(r, 2, v["item"])
        fo.cell(r, 3, int(v["number"]) if v["number"].isdigit() else v["number"])
        fo.cell(r, 4, v["date"]); fo.cell(r, 5, v["supplier"]); fo.cell(r, 6, round(v["amount"], 2)); fo.cell(r, 7, v["text"])
    for r in range(10, f_last + 1):
        fo.cell(r, 4).number_format = "dd.mm.yyyy"
        fo.cell(r, 3).number_format = "0"
        fo.cell(r, 6).number_format = '#,##0.00'
    fo.cell(f_last + 1, 6, f"=SUM(F10:F{f_last})")
    fo.cell(f_last + 2, 6, f"='Timeliste for egeninnsats'!I{t_sum}")
    fo.cell(f_last + 3, 6, f"=F{f_last + 1}+F{f_last + 2}")
    fo["B4"], fo["B5"], fo["B6"] = meta["case"], meta["title"], RECIPIENT
    fo.cell(9, 8, "Bilag")
    for i, v in enumerate(invoices):
        fo.cell(10 + i, 8, v["key"])

    # Overview: the cost items as values (the template's dynamic-array formula in B6 cannot be
    # written by openpyxl), and the SUMIFS ranges extended to the rows added.
    items = sorted({COST_ITEM["tjen"]} | ({COST_ITEM["pers"]} if hours else set()))
    for r in range(6, 21):
        ov.cell(r, 2, items[r - 6] if r - 6 < len(items) else None)
        for col in (3, 4):
            f = ov.cell(r, col).value
            if isinstance(f, str):
                f = f.replace("$F$30", f"$F${f_last}").replace("$A$30", f"$A${f_last}").replace("$B$30", f"$B${f_last}")
                f = f.replace("$I$32", f"$I${t_last}").replace("$A$32", f"$A${t_last}").replace("$E$32", f"$E${t_last}")
                ov.cell(r, col).value = f

    # The template's drop-down for the period column (an extension openpyxl drops), as a plain list.
    for ws, first, last in ((fo, 10, f_last), (tl, 12, t_last)):
        dv = DataValidation(type="list", formula1="'liste og versjon'!$A$1:$A$2", allow_blank=True)
        dv.add(f"A{first}:A{last}")
        ws.add_data_validation(dv)
    wb.calculation.fullCalcOnLoad = True

    args.out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(args.out)

    tj = sum(v["amount"] for v in invoices)
    pe = sum(h["rate"] * h["hours"] for h in hours)
    print(f"{args.out}: {len(invoices)} invoices {tj:,.2f}, {len(hours)} hour rows "
          f"{sum(h['hours'] for h in hours):.1f} h {pe:,.2f}, total {tj + pe:,.2f}")
    by_person = defaultdict(lambda: [0.0, 0.0])
    for h in hours:
        by_person[(h["name"], h["rate"])][0] += h["hours"]
        by_person[(h["name"], h["rate"])][1] += h["rate"] * h["hours"]
    for (n, rate), (hh, kr) in by_person.items():
        print(f"  {n}: {hh:.1f} h x {rate} = {kr:,.2f}")


if __name__ == "__main__":
    main()
