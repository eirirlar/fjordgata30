# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl>=3.1", "pillow>=10.1"]
# ///
"""The reuse spreadsheet for Fjordgata 30 (xlsx), in the layout of HRP's template for reuse mapping.

The spreadsheet is made from the CSV files in prosjektering/ombruk/ (spec: ombruksregneark_kladd.md,
parts 1-5, 7.4 and 10). Nothing is typed into the xlsx by hand: run the script again after any change.

Two editions are made from the same CSV files:
    external (default)  every reference is translated to the document a reader outside the project knows
                        (the study with its chapter, the 2023 report with its post, and so on). The coupling
                        from original to document is in ombruksregneark_kilder.csv (columns artifact-map).
                        Chapters of the study are found from the headings of the study when the script runs.
                        Written to leveranser/.
    internal (--internal)
                        the references as they stand in the CSV files (abbreviation and line, ID or section),
                        with the list of abbreviations. Written to temp/, never to leveranser/.

Sheets:
    Framside              cover facts (ombruksregneark_framside.csv)
    Materialliste         one row per building part and floor (ombruksregneark.csv), HRP's columns A-Q
                          plus R-V; the climate effect (column M) is computed here from
                          klimagass/resultat.json, post by post: (scenario S - scenario T) x share
    Kjellerstokker        the 73 measured cellar logs (stokker.csv, stokker.json, stokker_crop/)
    Koder og forklaring   list of source documents (external) or abbreviations (internal), allowed values,
                          NS 3451 code list (dropdown for column B)

Usage (from the project root):
    uv run scripts/ombruk_regneark.py
    uv run scripts/ombruk_regneark.py --internal
    uv run scripts/ombruk_regneark.py --rows temp/x/rows.csv --out temp/x/test.xlsx

The inputs are checked before anything is written: unique row ids, allowed values, codes in the code
list, image ids in the image CSV, climate posts in resultat.json, and the class sums of the logs.
In the external edition every reference must translate, and every cell is checked afterwards for paths
in the repository, file names (.md, .json, .py, .txt), abbreviations with a place, and the word «linje».
Any error is printed with file, line and column, and the script exits with status 1 without writing.

Images are shrunk with Pillow (longest side at most 220 px, JPEG) and placed in the cell; the link to
the original on Drive is the text of the cell. A missing local image file gives the link only, and the
script counts it. Drive is not used. The xlsx must stay under 5 MB (e-mail); the script reports the size.
"""
from __future__ import annotations

import argparse
import csv
import glob
import io
import json
import math
import re
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.drawing.image import Image as XlImage
from openpyxl.formatting.rule import Rule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.styles.differential import DifferentialStyle
from openpyxl.worksheet.datavalidation import DataValidation
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OM = Path("prosjektering/ombruk")

# The line under the list of source documents in the external edition
NOT_ATTACHED = "Grunnlagsdokumentene er ikke lagt ved. De framlegges på forespørsel."
OUT_EXTERNAL = "leveranser/2026-12-21_ombruksregneark_fjordgata_30.xlsx"
OUT_INTERNAL = "temp/2026-12-21_ombruksregneark_fjordgata_30_intern.xlsx"

THUMB_PX = 220          # longest side of an image in a cell
THUMB_QUALITY = 70      # JPEG quality
COVER_PX = 420          # cover images (photo, site plan)
MAX_BYTES = 5 * 1024 * 1024

SHEET_COVER, SHEET_ROWS, SHEET_LOGS, SHEET_CODES = "Framside", "Materialliste", "Kjellerstokker", "Koder og forklaring"

# ---- allowed values (spec 3.2) ----
FLOORS = ["utenfor bygget", "under brygga", "krypkjelleren", "kjelleren", "kjelleretasjen", "1. etasje",
          "2. etasje", "3. etasje", "4. etasje", "5. etasje", "tak", "flere etasjer"]
UNITS = ["stk", "m²", "lm", "m³", "tonn", "kg"]
QSTATUS = ["målt", "telt", "beregnet fra modell/tegning", "anslag", "estimat 2023", "ikke kartlagt"]
POTENTIAL = ["Høy", "Middels", "Lav", "–"]
RECOMMENDATION = ["Bevares", "Ombruk", "Gjenvinning", "Avfall", "–"]
STATUS = ["står i bygget", "tatt ned og lagret", "tatt ned og ombrukt", "tatt ned og levert",
          "delvis tatt ned", "finnes ikke", "ikke kartlagt"]
PLANNED = ["blir stående", "tas ned og settes tilbake", "ombrukes et annet sted i bygget", "tilbys andre",
           "leveres som avfall", "ikke avklart", "–"]
STRUCT = ["bærende ombruk (kandidat)", "annen ombruk", "ikke egnet", "bevares i bygget", "ikke klassifisert", ""]
FRACTIONS = ["Rent Trevirke", "Behandlet Trevirke", "Gips", "Mineralull", "Blandet EE-avfall", "Blandet avfall"]
DELIVERED = ["tatt ned og levert", "delvis tatt ned", "tatt ned og ombrukt"]
DOC_VALUES = ["Ja", "Nei", "ukjent", "ikke aktuelt"]

ROW_COLS = ["row_id", "ns3451", "product", "floor", "location", "quantity", "unit", "quantity_status",
            "dimensions", "year", "manufacturer", "documentation", "condition", "remaining_life",
            "dismantling", "climate_ids", "potential", "recommendation", "comment", "image_ids", "status",
            "planned_use", "hierarchy_step", "structural_class", "checks_before_use", "waste_fraction",
            "source_row", "source_quantity", "source_condition", "source_use", "source_other"]
SOURCE_COLS = ["abbr", "file", "refers_to", "description", "artifact", "title", "author", "date", "type",
               "place", "place_label", "map", "mentions"]
PLACES = ["heading", "map", "post", "page", "id", "row", "none"]

# Material list headers, columns A-V: (header, width)
ROW_HEADERS = [
    ("No. ", 9), ("Bygningsdel (NS 3451-kode)", 21.3), ("Produkttittel", 22), ("Plassering i bygg", 18),
    ("Mengde (stk/m2/lm)", 14), ("Dimensjoner (LxBxH/D)", 15.3), ("Produksjonsår", 9.6),
    ("Produsent/merkenavn", 13.3), ("Opprinnelig byggevaredokumentasjon (Ja/Nei)", 14),
    ("Tilstandsvurdering", 18), ("Restlevetid ca. ", 10.3), ("Demonterbarhet", 14),
    ("Miljøeffekt kg CO2e", 10), ("Potensial for ombruk (Høy / Middels / Lav)", 10.6),
    ("Anbefaling (Bevares / Ombruk / Gjenvinning / Avfall)", 14), ("Kommentarer", 32),
    ("Bilder/referanser", 32), ("Status i dag", 14), ("Planlagt bruk i bygget", 14),
    ("Klasse for bærende ombruk", 14), ("Kontroll før innbygging", 14), ("Kilder", 30)]

LOG_HEADERS = [("Nr.", 9), ("Gruppe", 14), ("Diameter, mm", 10), ("Lengde, m", 10), ("Lengde, anslag, m", 10),
               ("Volum, anslag, m³", 10), ("Tilstand ved målingen", 14), ("Klasse", 18),
               ("Grunnlag for klassen", 50), ("Planlagt bruk", 40), ("Kontroll før innbygging", 50),
               ("Rad i tømmerregisteret", 11), ("Rad i materiallista", 11), ("Bilde", 32)]

# Class sums that the log sheet must show (stokker.md lines 97-100: 55, 17 and 1, in all 73)
LOG_CLASS_SUMS = {"bærende ombruk (kandidat)": 55, "annen ombruk": 17, "ikke egnet": 1}
LOG_ROW_ID = {"bærende ombruk (kandidat)": "223-08", "annen ombruk": "223-09", "ikke egnet": "223-10"}
# Planned use of a log by class: first priority in strategi.md lines 60-62
LOG_PLANNED = {
    "bærende ombruk (kandidat)": "Trinn 2: stolper i de to ytre stolperekkene under brygga, der råteskadde "
                                 "tømmerstolper skiftes (STR:60)",
    "annen ombruk": "Trinn 3: kubbing, korte stolper og avstivning uten beregnet last, og inventar eller "
                    "formidling av bryggens historie (STR:61)",
    "ikke egnet": "Trinn 3: utsnitt med tydelige historiske spor tas vare på til dokumentasjon og "
                  "formidling (STR:62)",
}
# Logs marked "behold" stay where they lie (stokker.md line 114); they get no planned use as posts.
LOG_PLANNED_KEEP = "Blir liggende der den ligger: merket «behold» (STK:114)"
# Checks before use: lines of strategi.md (text after the bold label is used as it stands there)
LOG_CHECK_LINE = {"bærende ombruk (kandidat)": 254, "annen ombruk": 255}

HDR_FONT = Font(name="Calibri", size=11, bold=True, color="3F3F3F")
HDR_FILL = PatternFill("solid", start_color="F2F2F2", end_color="F2F2F2")
TOP_WRAP = Alignment(wrap_text=True, vertical="top")

# References in these texts are written in the abbreviation form; the external edition translates them.
MEANINGS = [  # (column, value, meaning)
    ("Potensial (N)", "Høy / Middels / Lav", "Hvor godt bygningsdelen egner seg til ombruk. Fargelagt som i HRPs skjema."),
    ("Potensial (N)", "–", "Ikke satt: bygningsdelen bevares eller finnes ikke, eller ingen kilde beskriver tilstanden."),
    ("Anbefaling (O)", "Bevares", "Bygningsdelen blir stående der den er (trinn 1 i ombrukshierarkiet). Tillegg til HRPs tre verdier."),
    ("Anbefaling (O)", "Ombruk", "Tas ned og brukes igjen, i bygget eller av andre (trinn 2-4)."),
    ("Anbefaling (O)", "Gjenvinning", "Materialgjenvinning (trinn 5), for eksempel metall og EE-avfall."),
    ("Anbefaling (O)", "Avfall", "Energigjenvinning eller deponi (trinn 6 og deponi)."),
    ("Anbefaling (O)", "–", "Ikke satt: bygningsdelen finnes ikke, eller kildene gir ikke grunnlag for en anbefaling."),
    ("Status (R)", "står i bygget", "Bygningsdelen sitter eller står der i dag."),
    ("Status (R)", "tatt ned og lagret / ombrukt / levert", "Bygningsdelen er tatt ut; lagret, brukt igjen eller levert som avfall."),
    ("Status (R)", "delvis tatt ned", "Deler er tatt ut, resten står."),
    ("Status (R)", "finnes ikke", "Kildene sier at bygningsdelen ikke finnes; raden viser at det er sjekket."),
    ("Status (R)", "ikke kartlagt", "Ingen kilde sier hvor bygningsdelen er."),
    ("Mengde (E)", "målt / telt / beregnet fra modell/tegning / anslag / estimat 2023 / ikke kartlagt",
     "Hvordan mengden er funnet. Står i parentes etter mengden."),
    ("Miljøeffekt (M)", "kg CO2e",
     "Unngått utslipp ved ombruk, middels tilfelle, 50 år: utslipp i rehabilitering uten ombruk minus utslipp i "
     "tiltaket, for postene i klimaberegningen som hører til raden, ganget med radens andel (KGR). "
     "Regnet ut, ikke skrevet inn. «ikke regnet» når raden ikke har en post med mengde og faktor. "
     "Gevinsten av å la bygget stå er regnet for bygget samlet og fordeles ikke på bygningsdeler."),
    ("Anbefaling (O)", "Hvordan den settes",
     "Utledes av den første verdien i Planlagt bruk (S): blir stående gir Bevares; tas ned og settes tilbake, "
     "ombrukes et annet sted i bygget og tilbys andre gir Ombruk; leveres som avfall gir Gjenvinning eller Avfall "
     "etter behandlingen. Står det «ikke avklart», følger anbefalingen forslaget i kilden."),
    ("Potensial og anbefaling, 3.–5. etasje", "Lav / Ombruk",
     "Mengden er hele volumet i etasjen, men anbefalingen Ombruk gjelder den uskadde delen, som står først i "
     "kommentaren. Potensialet er Lav fordi 65–75 % av treverket i etasjene er skadet."),
    ("Planlagt bruk (S)", "blir stående / tas ned og settes tilbake / ombrukes et annet sted i bygget / "
     "tilbys andre / leveres som avfall / ikke avklart",
     "Hva som er planlagt med bygningsdelen, med de fem verdiene i oversikten over bygningsdelene (INV). Høyst "
     "to verdier, den viktigste først. «ikke avklart (forslag: …)» når kildene ikke har avgjort det."),
    ("Klasse for bærende ombruk (T)", "bærende ombruk (kandidat) / annen ombruk / ikke egnet / bevares i bygget / "
     "ikke klassifisert",
     "Bare for tømmer, etter kriteriene for klassene (STK:§2). Kandidat betyr at stokken kan brukes bærende når "
     "kontrollene er gjort og RIB har godkjent bruken. 3.–5. etasje er ikke klassifisert."),
    ("Kontroll før innbygging (U)", "tekst",
     "Kontrollen strategien krever for typen (STR:§4.4): bærende tømmer, tømmer uten bærende funksjon, dører og "
     "vinduer, stein, kledning og gulvbord. «–» når bygningsdelen ikke skal bygges inn igjen, eller kilden ikke "
     "har en kontroll for typen."),
    ("Kjellerstokker", "hvor de ligger",
     "Stokkene er tatt ut av bolverket, kappet og tatt vare på, og ble nummerert, fotografert og målt i kjelleren "
     "11.12.2026 (ST:228; ST:268). Lengden er ikke målt stokk for stokk. De fire som er merket «behold», blir "
     "liggende der de ligger (ST:279)."),
    ("Kilder (V)", "Rad / Mengde / Tilstand / Bruk / Annet / Klima / Fraksjon / Bilder",
     "Kilde per verdi, med forkortelsene i tabellen over (FORK:linje eller FORK:ID)."),
]
# The last meaning in the external edition: it explains the document list instead of the abbreviations
MEANING_SOURCES_EXTERNAL = ("Kilde per verdi: dokumentet i lista over, med kapittel, avsnitt, post, side eller ID der "
                            "dokumentet har fast nummerering.")


# ------------------------------------------------------------------ input

class Errors:
    def __init__(self) -> None:
        self.items: list[str] = []

    def add(self, file: Path | str, line: int | None, msg: str) -> None:
        where = f"{file}" + (f", linje {line}" if line else "")
        self.items.append(f"{where}: {msg}")


def rel(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(p)


def read_csv(path: Path, required: list[str], err: Errors, optional: bool = False) -> list[dict]:
    """Rows as dicts with the CSV line number in '_line'. Missing columns are reported."""
    if not path.exists():
        if not optional:
            err.add(rel(path), None, "filen finnes ikke")
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in required if c not in (reader.fieldnames or [])]
        if missing:
            err.add(rel(path), 1, f"mangler kolonner: {', '.join(missing)}")
            return []
        rows = []
        for i, r in enumerate(reader, start=2):
            r = {k: (v or "").strip() for k, v in r.items() if k is not None}
            r["_line"] = i
            rows.append(r)
    return rows


NUM = r"\d+(?:\.\d+)?"


def split_semi(s: str) -> list[str]:
    return [x.strip() for x in s.split(";")] if s.strip() else []


def validate_rows(rows, codes, images, posts, path: Path, err: Errors) -> None:
    f = rel(path)
    seen: dict[str, int] = {}
    for r in rows:
        n = r["_line"]

        def bad(col: str, msg: str) -> None:
            err.add(f, n, f"{col}: {msg} («{r.get(col, '')}»)")

        rid = r["row_id"]
        if not re.fullmatch(r"\d{3}-\d{2}", rid):
            bad("row_id", "må være NNN-NN")
        elif rid in seen:
            bad("row_id", f"ikke unik, også på linje {seen[rid]}")
        else:
            seen[rid] = n
        if r["ns3451"] not in codes:
            bad("ns3451", "finnes ikke i kodelista")
        elif re.fullmatch(r"\d{3}-\d{2}", rid) and rid[:3] != r["ns3451"]:
            bad("row_id", f"starter ikke med koden {r['ns3451']}")
        if not r["product"]:
            bad("product", "mangler")
        if r["floor"] not in FLOORS:
            bad("floor", "ikke en tillatt verdi")
        q, u, qs = split_semi(r["quantity"]), split_semi(r["unit"]), split_semi(r["quantity_status"])
        for x in q:
            if not re.fullmatch(f"{NUM}(?:-{NUM})?", x):
                bad("quantity", "ikke tall eller spenn")
        for x in u:
            if x not in UNITS:
                bad("unit", f"ukjent enhet {x}")
        if q and len(q) != len(u):
            bad("unit", "antall enheter er ulikt antall mengder")
        if not q and u:
            bad("unit", "enhet uten mengde")
        if not qs or any(x not in QSTATUS for x in qs):
            bad("quantity_status", "mangler eller ikke tillatt")
        elif len(qs) not in (1, max(len(q), 1)):
            bad("quantity_status", "én verdi for alle eller én per mengde")
        if r["documentation"] and r["documentation"] not in DOC_VALUES:
            bad("documentation", "ikke tillatt")
        if r["potential"] not in POTENTIAL:
            bad("potential", "ikke tillatt")
        if r["recommendation"] not in RECOMMENDATION:
            bad("recommendation", "ikke tillatt")
        if r["status"] not in STATUS:
            bad("status", "ikke tillatt")
        pu = [x.strip() for x in r["planned_use"].split(" / ")] if r["planned_use"] else []
        if not pu or len(pu) > 2:
            bad("planned_use", "én eller to verdier skilt med ' / '")
        for x in pu:
            base = re.sub(r"\s*\(forslag: [^)]+\)$", "", x) if x.startswith("ikke avklart") else x
            if base not in PLANNED:
                bad("planned_use", f"ukjent verdi {x}")
        for x in [x.strip() for x in r["hierarchy_step"].split(",") if x.strip()]:
            if x not in list("123456"):
                bad("hierarchy_step", "må være 1-6")
        if r["structural_class"] not in STRUCT:
            bad("structural_class", "ikke tillatt")
        if r["waste_fraction"]:
            for fr in [x.strip() for x in r["waste_fraction"].split(";")]:
                if fr not in FRACTIONS:
                    bad("waste_fraction", f"{fr} finnes ikke i Franzefoss-lista")
            if r["status"] not in DELIVERED:
                bad("waste_fraction", "bare når status er «tatt ned og levert», «delvis tatt ned» eller «tatt ned og ombrukt»")
        for item in split_semi(r["climate_ids"]):
            pid, _, share = item.rpartition(":")
            try:
                ok = pid in posts and 0 < float(share) <= 1
            except ValueError:
                ok = False
            if not ok:
                bad("climate_ids", f"{item}: post finnes ikke i poster_middels, eller andel er ikke i (0, 1]")
        for iid in split_semi(r["image_ids"]):
            if iid not in images:
                bad("image_ids", f"{iid} finnes ikke i bilde-CSV-en")


# ------------------------------------------------------------------ climate

def load_climate(path: Path, err: Errors):
    """Net effect per post id: (sum of all modules in S) - (sum in T). Positive = avoided kg CO2e."""
    if not path.exists():
        err.add(rel(path), None, "filen finnes ikke")
        return {}
    pm = json.loads(path.read_text(encoding="utf-8"))["poster_middels"]
    net: dict[str, float] = {}
    for scen, sign in (("S", 1), ("T", -1)):
        for e in pm[scen]:
            net[e["id"]] = net.get(e["id"], 0.0) + sign * sum(e["moduler"].values())
    return net


def climate_effect(climate_ids: str, net: dict[str, float]) -> float | None:
    if not climate_ids.strip():
        return None
    total = 0.0
    for item in split_semi(climate_ids):
        pid, _, share = item.rpartition(":")
        total += net[pid] * float(share)
    return round(total)


# ------------------------------------------------------------------ references: original -> document

HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
HEAD_NUM_RE = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+(.*)$")
HEAD_APP_RE = re.compile(r"^Vedlegg ([A-Z]):\s*(.*)$")
LINES_RE = re.compile(r"^(\d+)(?:[–-](\d+))?$")
POST_RE = re.compile(r"(?<![\d.,])([2-7]\d\d)(?:\.(\d))?(?![\d,])")
POST_LOC_RE = re.compile(r"^([2-7]\d\d(?:\.\d)?)(?:[–-]([2-7]\d\d(?:\.\d)?))?$")
PAGE_RE = re.compile(r"^\s*Side (\d+) av \d+\s*$")
FILE_MENTION_RE = re.compile(r"`?([\w\-]+\.(?:md|csv|json))`?"
                             r"(?:,?\s+avsnitt\s+(\d+(?:\.\d+)*)(?:\s+og\s+(\d+(?:\.\d+)*))?)?")


class RefError(Exception):
    pass


def md_headings(lines: list[str]) -> list[tuple[int, int, str | None, str]]:
    """(line, level, id, title) for each Markdown heading. id: '5.2', 'Vedlegg D', or None (unnumbered)."""
    out, in_code = [], False
    for i, line in enumerate(lines, start=1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        m = None if in_code else HEAD_RE.match(line)
        if not m:
            continue
        text = m.group(2).replace("**", "").strip()
        n, a = HEAD_NUM_RE.match(text), HEAD_APP_RE.match(text)
        if n:
            out.append((i, len(m.group(1)), n.group(1), n.group(2)))
        elif a:
            out.append((i, len(m.group(1)), f"Vedlegg {a.group(1)}", a.group(2)))
        else:
            out.append((i, len(m.group(1)), None, text))
    return out


def parse_lines(loc: str) -> tuple[int, int] | None:
    m = LINES_RE.match(loc)
    if not m:
        return None
    a = int(m.group(1))
    b = int(m.group(2) or a)
    return (a, b) if b >= a else None


class Study:
    """The study: chapter of a line, chapter of a heading title, items of the data appendix."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.lines = path.read_text(encoding="utf-8").splitlines()
        self.heads = md_headings(self.lines)

    def chapter_of_line(self, n: int) -> tuple[str, str]:
        if not 1 <= n <= len(self.lines):
            raise RefError(f"linje {n} finnes ikke i studien ({len(self.lines)} linjer)")
        numbered = [h for h in self.heads if h[0] <= n and h[2]]
        return ("front", "") if not numbered else ("chap", numbered[-1][2])

    def find(self, title: str):
        if title.startswith("Vedlegg: "):
            hits = [h for h in self.heads if h[2] and h[2].startswith("Vedlegg ") and h[3] == title[9:]]
        else:
            hits = [h for h in self.heads if h[2] and not h[2].startswith("Vedlegg ") and h[3] == title]
        if len(hits) != 1:
            raise RefError(f"overskriften «{title}» finnes {len(hits)} ganger i studien")
        return hits[0]

    def target(self, spec: str) -> tuple[str, object]:
        """'Heading title' -> ('chap', '5.2'); 'Vedlegg: Title/Item' -> ('item', ('Vedlegg A', 'Item'))."""
        if "/" in spec:
            title, item = spec.split("/", 1)
            h = self.find(title)
            nxt = [x[0] for x in self.heads if x[0] > h[0] and x[1] <= h[1]]
            body = self.lines[h[0]:(nxt[0] - 1) if nxt else len(self.lines)]
            if not any(line.startswith(f"- **{item}:**") for line in body):
                raise RefError(f"punktet «{item}» finnes ikke under «{title}» i studien")
            return ("item", (h[2], item))
        return ("chap", self.find(spec)[2])


class Note:
    """A working note or other Markdown file: section keys of a line, most specific first."""

    def __init__(self, path: Path) -> None:
        self.lines = path.read_text(encoding="utf-8").splitlines()
        self.heads = md_headings(self.lines)

    def keys_of_line(self, n: int) -> list[str]:
        stack: list[tuple[int, str]] = []
        for line, level, hid, title in self.heads:
            if line > n:
                break
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, "§" + (hid or title)))
        return [k for _, k in reversed(stack)]

    def keys_of_section(self, sid: str) -> list[str]:
        for line, _level, hid, title in self.heads:
            if (hid or title) == sid:
                return self.keys_of_line(line)
        raise RefError(f"avsnitt {sid} finnes ikke")


class Translator:
    """Translates references (ABBR or ABBR:place) to the documents a reader outside the project knows."""

    def __init__(self, sources: list[dict], study: Study, err: Errors, src_path: Path, logs_json: list[dict],
                 register_path: Path) -> None:
        self.study, self.err, self.src_path = study, err, src_path
        self.src = {s["abbr"]: s for s in sources}
        self.order = [s["abbr"] for s in sources]
        alts = "|".join(sorted((re.escape(a) for a in self.src), key=len, reverse=True))
        self.alts = alts
        one = rf"(?:{alts})(?::[^\s;,()]*[^\s;,().:])?"
        self.group_re = re.compile(rf"(?<![\w:/.§])({one}(?:[;,] {one})*)(?![\w])")
        self.item_re = re.compile(rf"^({alts})(?::(.+))?$")
        self.short: dict[str, str] = {}
        self.maps: dict[str, list[tuple[str, str]]] = {}
        self.mentions: dict[str, re.Pattern | None] = {}
        self.cache: dict[str, object] = {}
        self.logs_json, self.register_path = logs_json, register_path
        self.used: list[str] = []          # artifact names in the order they were first used
        self.n_refs = 0
        for s in sources:
            a = s["abbr"]
            if s["place"] not in PLACES:
                err.add(rel(src_path), s["_line"], f"place: «{s['place']}» er ikke en av {', '.join(PLACES)}")
            if not s["artifact"]:
                err.add(rel(src_path), s["_line"], "artifact: mangler")
            try:
                self.short[a] = re.sub(r"\{kap:([^}]+)\}", lambda m: study.target(m.group(1))[1], s["artifact"])
            except RefError as e:
                err.add(rel(src_path), s["_line"], f"artifact: {e}")
                self.short[a] = s["artifact"]
            entries = []
            for part in [x.strip() for x in s["map"].split(" | ") if x.strip()]:
                key, eq, target = part.partition("=")
                if not eq:
                    err.add(rel(src_path), s["_line"], f"map: «{part}» mangler «=»")
                    continue
                key, target = key.strip(), target.strip()
                # A chapter of the study must come from a coupling written for the line or section,
                # never from a default: '*' and 'doc' may only point to the original's own document.
                if key in ("*", "doc") and target != "self":
                    err.add(rel(src_path), s["_line"], f"map: «{key}» kan bare peke på dokumentet selv (self), "
                                                       f"ikke på «{target}»")
                for t in target.split(" + "):
                    if t != "self":
                        try:
                            study.target(t)
                        except RefError as e:
                            err.add(rel(src_path), s["_line"], f"map: {e}")
                entries.append((key, target))
            self.maps[a] = entries
            self.mentions[a] = (re.compile(rf"(?<![\w])(?:{s['mentions']})(?![\w])", re.I)
                                if s.get("mentions") else None)

    # ---- loading the originals
    def _file(self, a: str) -> Path:
        return ROOT / self.src[a]["file"].split(" og ")[0]

    def _note(self, a: str) -> Note:
        key = f"note:{a}"
        if key not in self.cache:
            self.cache[key] = Note(self._file(a))
        return self.cache[key]

    def _lines(self, a: str) -> list[str]:
        key = f"lines:{a}"
        if key not in self.cache:
            self.cache[key] = self._file(a).read_text(encoding="utf-8").splitlines()
        return self.cache[key]

    def _ids(self, a: str) -> set[str]:
        key = f"ids:{a}"
        if key not in self.cache:
            p = self._file(a)
            if p.suffix == ".json":
                pm = json.loads(p.read_text(encoding="utf-8"))["poster_middels"]
                ids = {e["id"] for scen in pm.values() for e in scen}
            else:
                with p.open(encoding="utf-8-sig", newline="") as f:
                    rows = list(csv.DictReader(f))
                col = next(c for c in ("id", "fraksjon") if rows and c in rows[0])
                ids = {r[col].strip() for r in rows}
            self.cache[key] = ids
        return self.cache[key]

    def _posts(self, a: str) -> list[tuple[int, str]]:
        key = f"posts:{a}"
        if key not in self.cache:
            out = []
            for i, line in enumerate(self._lines(a), start=1):
                m = POST_RE.search(line[:30])
                if m:
                    out.append((i, m.group(1) + (f".{m.group(2)}" if m.group(2) else "")))
            self.cache[key] = out
        return self.cache[key]

    def register_row(self, nr: int, crop_id: str | None = None) -> int:
        """Row in the register artifact (sheet row, header is row 1) of the crop with this nr."""
        if "register" not in self.cache:
            with self.register_path.open(encoding="utf-8-sig", newline="") as f:
                pos = {}
                for i, r in enumerate(csv.DictReader(f), start=2):
                    m = re.search(r"/d/([^/]+)/", r.get("crop_drive", ""))
                    if m:
                        pos[m.group(1)] = i
            self.cache["register"] = pos
        pos = self.cache["register"]
        ids = [crop_id] if crop_id else [e.get("crop_drive_id") for e in self.logs_json if int(e["nr"]) == nr]
        rows = [pos[i] for i in ids if i in pos]
        if not rows:
            raise RefError(f"nr {nr} finnes ikke i tømmerregisteret ({rel(self.register_path)})")
        return rows[0]

    # ---- one reference -> [(artifact, kind, value)]
    def _map_target(self, a: str, keys: list[str]) -> str:
        entries = self.maps[a]
        for k in keys:
            for key, target in entries:
                if key == k:
                    return target
        for key, target in entries:
            if key == "*":
                return target
        raise RefError("ingen kobling til et sted i artefakten (kolonnen map)")

    def _resolve_target(self, a: str, target: str, keys: list[str] | None = None) -> list:
        """'self' -> the original's own document (with its numbered section when it has a section label);
        a heading title -> the chapter of the study. Several targets are joined with ' + '."""
        out = []
        for t in target.split(" + "):
            if t == "self":
                sec = next((k[1:] for k in (keys or []) if re.fullmatch(r"§\d+(?:\.\d+)*", k)), None)
                label = self.src[a]["place_label"]
                out.append((self.short[a], "val", sec) if sec and label else (self.short[a], "none", ""))
            else:
                kind, value = self.study.target(t)
                out.append((self.short["ST"], kind, value))
        return out

    def _line_keys(self, a: str, n: int) -> list[str]:
        """Line overrides containing n (narrowest first), then the sections of the note."""
        spans = []
        for key, _t in self.maps[a]:
            rng = parse_lines(key)
            if rng and rng[0] <= n <= rng[1]:
                spans.append((rng[1] - rng[0], key))
        return [k for _, k in sorted(spans)] + self._note(a).keys_of_line(n)

    def one(self, a: str, loc: str | None) -> list[tuple[str, str, object]]:
        s = self.src[a]
        place = s["place"]
        if loc is None:
            if place == "map":
                return self._resolve_target(a, self._map_target(a, ["doc"]))
            return [(self.short[a], "none", "")]
        if place == "map" and loc.startswith("§"):
            keys = self._note(a).keys_of_section(loc[1:])
            return self._resolve_target(a, self._map_target(a, keys), keys)
        if place == "id":
            ids = self._ids(a)
            if loc not in ids:
                raise RefError(f"ID-en finnes ikke i {s['file']}")
            return [(self.short[a], "val", loc)]
        if place == "row":
            if not loc.isdigit():
                raise RefError("ikke et nr i registeret")
            return [(self.short[a], "val", str(self.register_row(int(loc))))]
        if place == "post":
            pm = POST_LOC_RE.match(loc)
            known = {p for _, p in self._posts(a)}
            if pm and all(x in known for x in pm.groups() if x):
                return [(self.short[a], "val", loc.replace("-", "–"))]
        rng = parse_lines(loc)
        if not rng:
            raise RefError("stedet er verken linje, linjespenn, ID eller avsnitt")
        n_lines = len(self._lines(a))
        if rng[1] > n_lines:
            raise RefError(f"linje {rng[1]} finnes ikke ({n_lines} linjer i {s['file']})")
        out = []
        for n in range(rng[0], rng[1] + 1):
            if place == "heading":
                kind, value = self.study.chapter_of_line(n)
                out.append((self.short[a], kind, value))
            elif place == "map":
                keys = self._line_keys(a, n)
                out += self._resolve_target(a, self._map_target(a, keys), self._note(a).keys_of_line(n))
            elif place == "page":
                lines = self._lines(a)
                page = next((PAGE_RE.match(x).group(1) for x in lines[n - 1:] if PAGE_RE.match(x)), None)
                if page is None:
                    raise RefError(f"ingen sidetall etter linje {n}")
                out.append((self.short[a], "val", page))
            elif place == "none":
                out.append((self.short[a], "none", ""))
        if place == "post":
            posts = self._posts(a)
            inside = [p for ln, p in posts if rng[0] <= ln <= rng[1]]
            if not inside:
                above = [p for ln, p in posts if ln < rng[0]]
                if not above:
                    raise RefError("ingen post over linja")
                inside = [above[-1]]
            out = [(self.short[a], "val", p) for p in inside]
        if place in ("id", "row"):
            raise RefError("stedet skal være en ID, ikke en linje")
        return out

    # ---- rendering
    def _label(self, artifact: str) -> str:
        for a in self.order:
            if self.short[a] == artifact:
                return self.src[a]["place_label"]
        return ""

    def render(self, parts: list[tuple[str, str, object]]) -> str:
        by_art: dict[str, list] = {}
        for art, kind, value in parts:
            by_art.setdefault(art, [])
            if (kind, value) not in by_art[art]:
                by_art[art].append((kind, value))
            if art not in self.used:
                self.used.append(art)
        out = []
        for art, places in by_art.items():
            chaps = sorted({v for k, v in places if k == "chap" and not str(v).startswith("Vedlegg")},
                           key=lambda x: [int(p) for p in x.split(".")])
            apps = [v for k, v in places if k == "chap" and str(v).startswith("Vedlegg")]
            items: dict[str, list[str]] = {}
            for k, v in places:
                if k == "item":
                    items.setdefault(v[0], []).append(f"«{v[1]}»")
            extra = [v.replace("Vedlegg", "vedlegg") for v in apps if v not in items]
            extra += [f"{app.replace('Vedlegg', 'vedlegg')}, {' og '.join(labels)}" for app, labels in items.items()]
            extra += ["forsiden" for k, _v in places if k == "front"]
            vals = [v for k, v in places if k == "val"]
            bits = ([f"kap. {', '.join(chaps)}"] if chaps else []) + extra
            if bits:
                out.append(f"{art}{' ' if chaps else ', '}{' og '.join(bits)}")
            elif vals:
                label = self._label(art)
                out.append(f"{art}, {label + ' ' if label else ''}{', '.join(vals)}")
            else:
                out.append(art)
        return "; ".join(out)

    def items(self, refs: list[tuple[str, str | None]], where: tuple) -> str | None:
        parts = []
        for a, loc in refs:
            try:
                parts += self.one(a, loc)
                self.n_refs += 1
            except RefError as e:
                self.err.add(where[0], where[1], f"{where[2]}: henvisningen «{a}{':' + loc if loc else ''}» "
                                                 f"kan ikke oversettes: {e}")
                return None
        return self.render(parts)

    # ---- cells
    def source_cell(self, text: str, where: tuple) -> str:
        """A source cell: references separated by ';', each ABBR or ABBR:place."""
        refs = []
        for item in split_semi(text):
            m = self.item_re.match(item)
            if not m:
                self.err.add(where[0], where[1], f"{where[2]}: «{item}» er ikke en henvisning (FORK eller FORK:sted)")
                return text
            refs.append((m.group(1), m.group(2).strip() if m.group(2) else None))
        res = self.items(refs, where)
        return text if res is None else res

    def text(self, text: str, where: tuple) -> tuple[str, int]:
        """Free text: every group of references is translated. Returns the text and the number of groups."""
        if not isinstance(text, str) or not text:
            return text, 0
        out, pos, n = [], 0, 0
        for m in self.group_re.finditer(text):
            items = [x for x in re.split(r"[;,] ", m.group(1))]
            refs = []
            for x in items:
                a, _, loc = x.partition(":")
                refs.append((a, loc or None))
            if any(loc is None for _, loc in refs):
                enclosed = m.start() > 0 and text[m.start() - 1] == "(" and text[m.end():m.end() + 1] == ")"
                if not enclosed:
                    continue          # a bare word, not a reference
            res = self.items(refs, where)
            if res is None:
                continue
            out.append(text[pos:m.start()])
            out.append(res)
            pos = m.end()
            n += 1
        out.append(text[pos:])
        return "".join(out), n

    def file_mentions(self, text: str) -> str:
        """File names in text read from a working note -> abbreviation form (external edition only)."""
        by_name = {}
        for a in self.order:
            for f in self.src[a]["file"].split(" og "):
                by_name.setdefault(Path(f).name, a)

        def repl(m):
            a = by_name.get(m.group(1))
            if not a:
                return m.group(0)
            secs = [x for x in (m.group(2), m.group(3)) if x]
            return "; ".join(f"{a}:§{x}" for x in secs) if secs else a
        return FILE_MENTION_RE.sub(repl, text)

    def scan_mentions(self, sheets) -> None:
        """Documents named in the text of a cell ('tilstandsanalysen', 'modellen' ...) count as used."""
        self.scan_texts([c.value for ws in sheets for row in ws.iter_rows() for c in row])

    def scan_texts(self, texts) -> None:
        for t in texts:
            if not isinstance(t, str):
                continue
            for a in self.order:
                pat = self.mentions.get(a)
                if pat and pat.search(t) and self.short[a] not in self.used:
                    self.used.append(self.short[a])

    def climate(self, climate_ids: str) -> str:
        parts = []
        for item in split_semi(climate_ids):
            pid, _, share = item.rpartition(":")
            parts.append(f"{pid} × {f'{float(share):.4f}'.rstrip('0').rstrip('.').replace('.', ',')}")
        art = self.short["KGR"]
        if art not in self.used:
            self.used.append(art)
        return f"{art}, {self.src['KGR']['place_label']} {', '.join(parts)}"


class Edition:
    """What differs between the two editions, and where each cell comes from (for error messages)."""

    def __init__(self, external: bool, tr: Translator | None, err: Errors) -> None:
        self.external, self.tr, self.err = external, tr, err
        self.origin: dict[tuple[str, int, int], tuple] = {}
        self.n_source_cells = 0
        self.listed: list[str] = []
        self.n_text_fields = 0

    def src(self, text: str, where: tuple) -> str:
        if not self.external or not text:
            return text
        self.n_source_cells += 1
        return self.tr.source_cell(text, where)

    def txt(self, text, where: tuple):
        if not self.external or not isinstance(text, str):
            return text
        res, n = self.tr.text(text, where)
        if n:
            self.n_text_fields += 1
        return res

    def mark(self, ws, row: int, col: int, where: tuple) -> None:
        self.origin[(ws.title, row, col)] = where


# Checks of the external edition: (pattern, what it is)
def external_checks(alts: str) -> list[tuple[re.Pattern, str]]:
    return [
        (re.compile(r"(?<![\w.])(?:prosjektering|bakgrunn|leveranser|scripts|temp|docs|stotte|referat|"
                    r"forretningsplan|secrets|saker)/"), "sti i repoet"),
        (re.compile(r"\b[\w\-]+\.(?:md|json|py|txt)\b", re.I), "filnavn"),
        (re.compile(rf"(?<![\w])(?:{alts}):"), "uoversatt forkortelse med sted"),
        (re.compile(rf"\((?:{alts})(?=[);,])"), "uoversatt forkortelse"),
        (re.compile(r"(?<![\w])[A-ZÆØÅ]{2,5}\d{0,2}:\s?[\d§]"), "henvisning med forkortelse og sted"),
        (re.compile(r"\blinj(?:e|en|er|ene)\b", re.I), "ordet «linje»"),
    ]


def check_external(wb, ed: Edition, alts: str, err: Errors) -> None:
    checks = external_checks(alts)
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                v = cell.value
                if not isinstance(v, str):
                    continue
                for pat, what in checks:
                    m = pat.search(v)
                    if m:
                        f, line, col = ed.origin.get((ws.title, cell.row, cell.column), ("(scriptet)", None, ""))
                        err.add(f, line, f"{col} ({ws.title}!{cell.coordinate}): {what}: «{m.group(0)}» i «{v[:80]}»")
                        break


# ------------------------------------------------------------------ images

class ImageStore:
    def __init__(self, dirs: list[Path]) -> None:
        self.dirs = dirs
        self.cache: dict[str, tuple[bytes, int, int] | None] = {}
        self.placed = 0
        self.missing: list[str] = []

    def find(self, name: str) -> Path | None:
        p = Path(name)
        for cand in ([p] if p.is_absolute() else []) + [ROOT / p] + [d / p.name for d in self.dirs]:
            if cand.is_file():
                return cand
        return None

    def thumb(self, path: Path | None, label: str, px: int = THUMB_PX):
        """JPEG bytes and size, or None when the file is missing or unreadable (counted)."""
        key = f"{path}|{px}"
        if path is None:
            self.missing.append(label)
            return None
        if key not in self.cache:
            try:
                im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
                im.thumbnail((px, px), Image.LANCZOS)
                buf = io.BytesIO()
                im.save(buf, "JPEG", quality=THUMB_QUALITY, optimize=True)
                self.cache[key] = (buf.getvalue(), im.width, im.height)
            except OSError:
                self.cache[key] = None
        res = self.cache[key]
        if res is None:
            self.missing.append(label)
        else:
            self.placed += 1
        return res


def put_image(ws, cell: str, data) -> None:
    img = XlImage(io.BytesIO(data[0]))
    img.width, img.height = data[1], data[2]
    ws.add_image(img, cell)


def px_to_pt(px: int) -> float:
    return px * 0.75


# ------------------------------------------------------------------ formatting helpers

def no_num(x: float) -> str:
    """Norwegian number text: decimal comma, space as thousands separator."""
    s = f"{x:,.2f}".rstrip("0").rstrip(".") if x != int(x) else f"{int(x):,}"
    return s.replace(",", "\u00a0").replace(".", ",").replace("\u00a0", " ")


def format_quantity(r: dict) -> str:
    q, u, qs = split_semi(r["quantity"]), split_semi(r["unit"]), split_semi(r["quantity_status"])
    if not q:
        return "ikke kartlagt"
    parts = []
    for i, x in enumerate(q):
        txt = "–".join(no_num(float(v)) for v in x.split("-"))
        parts.append(f"{txt} {u[i]}" + (f" ({qs[i]})" if len(qs) > 1 else ""))
    s = ", ".join(parts)
    return s + (f" ({qs[0]})" if len(qs) == 1 else "")


def est_lines(text: str, width: float, size: float = 11) -> int:
    chars = max(1.0, width * 11 / size)
    return sum(max(1, math.ceil(len(p) / chars)) for p in str(text).split("\n"))


def header_row(ws, headers) -> None:
    for c, (h, w) in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=c, value=h)
        cell.font, cell.fill = HDR_FONT, HDR_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center" if c == 1 else "left")
        ws.column_dimensions[cell.column_letter].width = w
    ws.row_dimensions[1].height = 72
    ws.freeze_panes = "A2"


def page_setup(ws, a3: bool = True) -> None:
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A3 if a3 else ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "1:1"


def fill_rule(text: str, col: str, first: int, color: str) -> Rule:
    dxf = DifferentialStyle(fill=PatternFill(start_color=color, end_color=color, fill_type="solid"))
    return Rule(type="containsText", operator="containsText", text=text, dxf=dxf,
                formula=[f'NOT(ISERROR(SEARCH("{text}",{col}{first})))'])


def clean_md(s: str) -> str:
    return s.replace("**", "").replace("`", "")


# ------------------------------------------------------------------ sheets

def build_cover(wb, cover, images: dict, store: ImageStore, ed: Edition, path: Path) -> None:
    ws = wb.active
    ws.title = SHEET_COVER
    f = rel(path)
    for c, (h, w) in enumerate([("Felt", 30), ("Verdi", 82.7), ("Kilde", 30)], start=1):
        cell = ws.cell(row=1, column=c, value=h)
        cell.font, cell.fill = HDR_FONT, HDR_FILL
        ws.column_dimensions[cell.column_letter].width = w
    r_i = 2
    for r in cover:
        field, value, source = r["field"], clean_md(r["value"]), clean_md(r["source"])
        source = ed.src(source, (f, r["_line"], "source"))
        if field == "Rapportdato/Rev. dato" and (not value or value.startswith("Åpent")):
            value = f"Utkast, {date.today().isoformat()}"
        ws.cell(row=r_i, column=1, value=field).font = Font(name="Calibri", size=11)
        ws.cell(row=r_i, column=3, value=source).font = Font(name="Calibri", size=9)
        for c, col in ((1, "field"), (2, "value"), (3, "source")):
            ed.mark(ws, r_i, c, (f, r["_line"], col))
        height = None
        img_path = None
        if field in ("Bilde", "Situasjonskart"):
            m = re.search(r"[\w/.\-]+\.(?:png|jpe?g)", value, re.I)
            if value in images:
                img_path = store.find(images[value]["file"])
            elif m:
                img_path = store.find(m.group(0))
        data = store.thumb(img_path, f"Framside: {field}", COVER_PX) if (img_path or value in images) else None
        if data:
            ws.cell(row=r_i, column=2, value=f"({field.lower()} lagt inn)").font = Font(name="Calibri", size=9)
            put_image(ws, f"B{r_i}", data)
            height = px_to_pt(data[2]) + 16
            ws.cell(row=r_i, column=2).alignment = Alignment(vertical="bottom")
        else:
            value = ed.txt(value, (f, r["_line"], "value"))
            cell = ws.cell(row=r_i, column=2, value=value)
            cell.font = Font(name="Calibri", size=14 if field == "Navn" else 12)
            if field in ("Gårdsnummer", "Bruksnummer", "Byggeår"):
                cell.alignment = Alignment(horizontal="left", wrap_text=True, vertical="top")
                if value.isdigit():
                    cell.value = int(value)
            else:
                cell.alignment = TOP_WRAP
            height = max(est_lines(value, 82.7, 12), est_lines(source, 30, 9)) * 16
        ws.cell(row=r_i, column=1).alignment = TOP_WRAP
        ws.cell(row=r_i, column=3).alignment = TOP_WRAP
        ws.row_dimensions[r_i].height = min(409, max(18, height))
        r_i += 1
    ws.freeze_panes = "A2"
    page_setup(ws, a3=False)
    ws.page_setup.orientation = "portrait"


def sort_key(r: dict):
    return (r["ns3451"], FLOORS.index(r["floor"]), r["row_id"])


def build_rows(wb, rows, codes, images, net, store: ImageStore, ed: Edition, path: Path) -> int:
    ws = wb.create_sheet(SHEET_ROWS)
    header_row(ws, ROW_HEADERS)
    f = rel(path)
    data_rows = sorted(rows, key=sort_key)
    # CSV column behind each xlsx column (for error messages)
    col_src = ["row_id", "ns3451", "product", "location", "quantity", "dimensions", "year", "manufacturer",
               "documentation", "condition", "remaining_life", "dismantling", "climate_ids", "potential",
               "recommendation", "comment", "image_ids", "status", "planned_use", "structural_class",
               "checks_before_use", "source_*"]
    for i, r in enumerate(data_rows, start=2):
        ln = r["_line"]
        loc = r["location"] if r["floor"] == "flere etasjer" else ", ".join(x for x in (r["floor"], r["location"]) if x)
        eff = climate_effect(r["climate_ids"], net)
        refs = [("Rad", ed.src(r["source_row"], (f, ln, "source_row"))),
                ("Mengde", ed.src(r["source_quantity"], (f, ln, "source_quantity"))),
                ("Tilstand", ed.src(r["source_condition"], (f, ln, "source_condition"))),
                ("Bruk", ed.src(r["source_use"], (f, ln, "source_use"))),
                ("Annet", ed.src(r["source_other"], (f, ln, "source_other"))),
                ("Klima", (ed.tr.climate(r["climate_ids"]) if ed.external and r["climate_ids"] else r["climate_ids"])),
                ("Fraksjon", r["waste_fraction"])]
        ids = split_semi(r["image_ids"])
        if len(ids) > 1:
            refs.append(("Bilder", "; ".join(ids[1:])))
        values = [r["row_id"], f"{r['ns3451']} {codes[r['ns3451']]}", r["product"], loc, format_quantity(r),
                  r["dimensions"], r["year"], r["manufacturer"], r["documentation"], r["condition"],
                  r["remaining_life"], r["dismantling"], eff if eff is not None else "ikke regnet", r["potential"],
                  r["recommendation"], r["comment"], None, r["status"], r["planned_use"], r["structural_class"],
                  r["checks_before_use"], None]
        values = [ed.txt(v, (f, ln, col_src[c])) if c not in (12, 16, 21) else v for c, v in enumerate(values)]
        values[21] = " · ".join(f"{k}: {v}" for k, v in refs if v)
        lines = 1
        for c, v in enumerate(values, start=1):
            cell = ws.cell(row=i, column=c, value=v)
            ed.mark(ws, i, c, (f, ln, col_src[c - 1]))
            cell.alignment = TOP_WRAP
            cell.font = Font(name="Calibri", size=9 if c == 22 else 11)
            if v:
                lines = max(lines, est_lines(v, ROW_HEADERS[c - 1][1], 9 if c == 22 else 11))
        if isinstance(eff, (int, float)):
            ws.cell(row=i, column=13).number_format = "#,##0"
        qcell = ws.cell(row=i, column=17)
        height = lines * 14.5 + 2
        if ids:
            img = images[ids[0]]
            data = store.thumb(store.find(img["file"]) if img["file"] else None, f"{r['row_id']}: {ids[0]}")
            caption = ed.txt(img["caption"], (f"{OM.as_posix()}/ombruksregneark_bilder.csv", img["_line"], "caption"))
            qcell.value = "Original på Drive" if img["drive_url"] else (caption or ids[0])
            if img["drive_url"]:
                qcell.hyperlink = img["drive_url"]
                qcell.font = Font(name="Calibri", size=9, underline="single", color="0563C1")
            qcell.alignment = Alignment(vertical="bottom", wrap_text=True)
            if data:
                put_image(ws, f"Q{i}", data)
                height = max(height, 115, px_to_pt(data[2]) + 18)
            elif caption:
                qcell.value = f"{qcell.value}: {caption}" if img["drive_url"] else qcell.value
        else:
            qcell.value = "ingen bilde"
            qcell.alignment = TOP_WRAP
        ws.row_dimensions[i].height = min(409, max(30, height))
    last = len(data_rows) + 1
    ws.auto_filter.ref = f"A1:V{last}"
    for t, col in (("Lav", "FFFF00"), ("Middels", "FFC000"), ("Høy", "00B050")):
        ws.conditional_formatting.add(f"N2:N{last}", fill_rule(t, "N", 2, col))
    for t, col in (("Avfall", "F8CBAD"), ("Gjenvinning", "DDEBF7"), ("Ombruk", "92D050"), ("Bevares", "E2EFDA")):
        ws.conditional_formatting.add(f"O2:O{last}", fill_rule(t, "O", 2, col))
    dv = DataValidation(type="list", formula1=f"='{SHEET_CODES}'!$F$2:$F${len(codes) + 1}", allow_blank=True)
    dv.error, dv.errorTitle, dv.showErrorMessage = "Velg en kode fra lista.", "Ukjent kode", True
    ws.add_data_validation(dv)
    dv.add(f"B2:B{last}")
    page_setup(ws)
    return len(data_rows)


def load_log_json(path: Path, err: Errors) -> list[dict]:
    if not path.exists():
        err.add(rel(path), None, "filen finnes ikke")
        return []
    return json.loads(path.read_text(encoding="utf-8"))["stokker"]


def read_str_line(path: Path, line: int) -> str:
    """Text of a bullet in strategi.md without the bold label: '- **Label:** text'."""
    txt = path.read_text(encoding="utf-8").splitlines()[line - 1]
    txt = re.sub(r"^- \*\*[^*]+\*\*\s*", "", txt)
    return txt.replace("`", "").strip()


def build_logs(wb, logs, jsn, crop_dir: Path, strategy: Path, store: ImageStore, path: Path, err: Errors,
               ed: Edition) -> int:
    ws = wb.create_sheet(SHEET_LOGS)
    header_row(ws, LOG_HEADERS)
    script = f"scripts/{Path(__file__).name}"
    checks = {}
    for cls, ln in LOG_CHECK_LINE.items():
        try:
            raw = path_text = read_str_line(strategy, ln)
            if ed.external:
                path_text = ed.tr.file_mentions(raw)
            checks[cls] = ed.txt(f"{path_text} (STR:{ln})", (rel(strategy), ln, "kontrolltekst"))
        except (OSError, IndexError):
            err.add(rel(strategy), ln, "kontrolltekst kan ikke leses")
            checks[cls] = ""
    checks["ikke egnet"] = "–"
    planned = {k: ed.txt(v, (script, None, "LOG_PLANNED")) for k, v in LOG_PLANNED.items()}
    planned_keep = ed.txt(LOG_PLANNED_KEEP, (script, None, "LOG_PLANNED_KEEP"))
    by_nr: dict[int, list[dict]] = {}
    for e in jsn:
        by_nr.setdefault(int(e["nr"]), []).append(e)

    def key(r):
        g = r["type"]
        order = 0 if "Ø-serien" in g else 1 if "N-serien" in g else 2
        m = re.search(r"\d+", r["id"])
        return (order, int(m.group()) if m else 0, r["id"])

    f = rel(path)
    ordered = sorted(logs, key=key)
    for i, r in enumerate(ordered, start=2):
        cls = r["klasse"]
        group = re.sub(r"^rundstokk,?\s*", "", r["type"])
        try:
            nr = int(r["kilde_nr"])
        except ValueError:
            err.add(f, r["_line"], f"kilde_nr: ikke et tall («{r['kilde_nr']}»)")
            continue

        def num(col):
            v = r[col]
            if not v:
                return None
            try:
                return float(v)
            except ValueError:
                err.add(f, r["_line"], f"{col}: ikke et tall («{v}»)")
                return None

        # crop file and Drive link: first file <nr>_<image>_*.jpg; its last _<n> picks the entry in stokker.json
        files = sorted(glob.glob(str(crop_dir / f"{glob.escape(str(nr))}_{glob.escape(r['bilde'])}_*.jpg")))
        n_part = re.search(r"_(\d+)\.jpg$", files[0]) if files else None
        entries = by_nr.get(nr, [])
        entry = next((e for e in entries if n_part and str(e.get("n")) == n_part.group(1)), entries[0] if entries else None)
        url = f"https://drive.google.com/file/d/{entry['crop_drive_id']}/view" if entry and entry.get("crop_drive_id") else ""
        reg = nr
        if ed.external:
            # the register artifact has no nr column: the reader finds the crop by its row in the register
            try:
                reg = ed.tr.register_row(nr, entry.get("crop_drive_id") if entry else None)
            except RefError as e:
                err.add(f, r["_line"], f"kilde_nr: «{nr}» kan ikke oversettes: {e}")

        dia, ln, lna, vol = num("diameter_mm"), num("lengde_m"), num("lengde_anslag_m"), num("volum_anslag_m3")
        vals = [r["id"], group, int(dia) if dia is not None else "ikke målt",
                ln if ln is not None else "ikke målt", lna, vol, r["tilstand"], cls,
                ed.txt(r["grunnlag"], (f, r["_line"], "grunnlag")),
                planned_keep if "behold" in r["tilstand"] else planned.get(cls, ""),
                checks.get(cls, ""), reg, LOG_ROW_ID.get(cls, ""), None]
        cols = ["id", "type", "diameter_mm", "lengde_m", "lengde_anslag_m", "volum_anslag_m3", "tilstand", "klasse",
                "grunnlag", "planlagt bruk", "kontroll", "kilde_nr", "klasse", "bilde"]
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(row=i, column=c, value=v)
            ed.mark(ws, i, c, (f, r["_line"], cols[c - 1]))
            cell.alignment = TOP_WRAP
            cell.font = Font(name="Calibri", size=11)
        ws.cell(row=i, column=5).number_format = "0.0"
        ws.cell(row=i, column=6).number_format = "0.00"
        cell = ws.cell(row=i, column=14)
        cell.alignment = Alignment(vertical="bottom")
        if url:
            cell.value = "Utsnitt på Drive"
            cell.hyperlink = url
            cell.font = Font(name="Calibri", size=9, underline="single", color="0563C1")
        else:
            cell.value = "ingen lenke"
        data = store.thumb(Path(files[0]) if files else None, f"{r['id']} (utsnitt {nr}_{r['bilde']})")
        lines = max(est_lines(r["grunnlag"], 50), est_lines(vals[9], 40), est_lines(vals[10], 50))
        height = lines * 14.5 + 2
        if data:
            put_image(ws, f"N{i}", data)
            height = max(height, px_to_pt(data[2]) + 18)
        ws.row_dimensions[i].height = min(409, max(30, height))
    last = len(ordered) + 1
    ws.auto_filter.ref = f"A1:N{last}"
    for t, col in (("kandidat", "92D050"), ("annen ombruk", "FFC000"), ("ikke egnet", "F8CBAD")):
        ws.conditional_formatting.add(f"H2:H{last}", fill_rule(t, "H", 2, col))
    page_setup(ws)
    return len(ordered)


def build_codes(wb, sources, codes: dict, class_counts: dict, ed: Edition) -> int:
    ws = wb.create_sheet(SHEET_CODES)
    script = f"scripts/{Path(__file__).name}"
    widths = (22, 44, 36, 70, 3, 52) if not ed.external else (24, 50, 30, 12, 24, 52)
    for col, w in zip("ABCDEF", widths):
        ws.column_dimensions[col].width = w
    last_col = 4 if not ed.external else 5
    meaning_width = 106 if not ed.external else 66

    def hdr(row, labels):
        for c, h in enumerate(labels, start=1):
            cell = ws.cell(row=row, column=c, value=h)
            cell.font, cell.fill = HDR_FONT, HDR_FILL

    # the explanations are translated first, so documents they name are in the list above them
    meanings = []
    for k, (col, val, mean) in enumerate(MEANINGS):
        if ed.external and k == len(MEANINGS) - 1:
            mean = MEANING_SOURCES_EXTERNAL
        where = (script, None, f"MEANINGS[{k}]")
        meanings.append((ed.txt(col, where), ed.txt(val, where), ed.txt(mean, where), where))
    if ed.external:
        ed.tr.scan_texts([x for m in meanings for x in m[:3]])

    r = 2
    n_listed = 0
    if not ed.external:
        hdr(1, ["Forkortelse", "Fil", "Viser til", "Beskrivelse"])
        for s in sources:
            for c, k in enumerate(("abbr", "file", "refers_to", "description"), start=1):
                ws.cell(row=r, column=c, value=s[k]).alignment = TOP_WRAP
            r += 1
            n_listed += 1
    else:
        # the documents the references were translated to, in the order of the source list
        hdr(1, ["Kalt i regnearket", "Dokument", "Laget av", "Dato", "Type"])
        seen = set()
        for s in sources:
            art = ed.tr.short[s["abbr"]]
            if art in seen or art not in ed.tr.used:
                continue
            seen.add(art)
            ed.listed.append(art)
            for c, v in enumerate((art, s["title"], s["author"], s["date"], s["type"]), start=1):
                ws.cell(row=r, column=c, value=v).alignment = TOP_WRAP
                ed.mark(ws, r, c, (rel(ed.tr.src_path), s["_line"], SOURCE_COLS[[4, 5, 6, 7, 8][c - 1]]))
            r += 1
            n_listed += 1
        ws.cell(row=r, column=1, value=NOT_ATTACHED).font = Font(name="Calibri", size=11, italic=True)
        r += 1
    r += 1
    hdr(r, ["Kolonne", "Verdi", "Betydning", ""])
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=last_col)
    r += 1
    for col, val, mean, where in meanings:
        ws.cell(row=r, column=1, value=col).alignment = TOP_WRAP
        ws.cell(row=r, column=2, value=val).alignment = TOP_WRAP
        ws.cell(row=r, column=3, value=mean).alignment = TOP_WRAP
        for c in (1, 2, 3):
            ed.mark(ws, r, c, where)
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=last_col)
        ws.row_dimensions[r].height = max(15, est_lines(mean, meaning_width) * 14.5)
        r += 1
    r += 1
    hdr(r, ["Kjellerstokker", "Klasse", "Antall", ""])
    r += 1
    for cls, n in class_counts.items():
        ws.cell(row=r, column=2, value=cls)
        ws.cell(row=r, column=3, value=n)
        r += 1
    ws.cell(row=r, column=2, value="Sum")
    ws.cell(row=r, column=3, value=sum(class_counts.values()))
    # NS 3451 list in column F: the source of the dropdown in Materialliste column B
    c = ws.cell(row=1, column=6, value="Bygningsdel")
    c.font, c.fill = HDR_FONT, HDR_FILL
    for i, (code, name) in enumerate(codes.items(), start=2):
        ws.cell(row=i, column=6, value=f"{code} {name}")
    page_setup(ws, a3=False)
    return n_listed


# ------------------------------------------------------------------ main

def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Make the reuse spreadsheet for Fjordgata 30 (xlsx).")
    ap.add_argument("--internal", action="store_true",
                    help="the internal edition: references as in the CSV files, written to temp/")
    ap.add_argument("--rows", default=str(OM / "ombruksregneark.csv"))
    ap.add_argument("--cover", default=str(OM / "ombruksregneark_framside.csv"))
    ap.add_argument("--sources", default=str(OM / "ombruksregneark_kilder.csv"))
    ap.add_argument("--codes", default=str(OM / "ns3451_koder.csv"))
    ap.add_argument("--images", default=str(OM / "ombruksregneark_bilder.csv"))
    ap.add_argument("--logs", default=str(OM / "stokker.csv"), help="the cellar logs CSV")
    ap.add_argument("--logs-json", default=str(OM / "stokker.json"), help="register with Drive ids of the crops")
    ap.add_argument("--register", default=str(OM / "stokker_bilder.csv"),
                    help="the timber register as it is handed out (row numbers in the external edition)")
    ap.add_argument("--climate", default=str(OM / "klimagass" / "resultat.json"))
    ap.add_argument("--strategy", default=str(OM / "strategi.md"))
    ap.add_argument("--study", default="leveranser/2026-12-20_enova_mulighetsstudie_ombruk_fleksibilitet.md")
    ap.add_argument("--image-dir", default="temp/bilder/processed")
    ap.add_argument("--crop-dir", default="temp/stokker_crop")
    ap.add_argument("--out", default=None, help=f"default {OUT_EXTERNAL}, or {OUT_INTERNAL} with --internal")
    a = ap.parse_args()

    def p(s: str) -> Path:
        q = Path(s)
        return q if q.is_absolute() else ROOT / q

    out = p(a.out or (OUT_INTERNAL if a.internal else OUT_EXTERNAL))
    if a.internal and (ROOT / "leveranser") in out.resolve().parents:
        print(f"FEIL: den interne utgaven skrives aldri til leveranser/ ({rel(out)}).")
        return 1

    err = Errors()
    rows_p, cover_p, src_p, codes_p, img_p, logs_p = (p(a.rows), p(a.cover), p(a.sources), p(a.codes),
                                                      p(a.images), p(a.logs))
    codes_rows = read_csv(codes_p, ["code", "name"], err)
    codes = {}
    for r in codes_rows:
        if not re.fullmatch(r"\d{3}", r["code"]) or r["code"] in codes:
            err.add(rel(codes_p), r["_line"], f"kode ikke tresifret eller ikke unik («{r['code']}»)")
        codes[r["code"]] = r["name"]
    if codes and len(codes) != 235:
        print(f"Merk: kodelista har {len(codes)} koder, HRPs har 235.")
    img_rows = read_csv(img_p, ["image_id", "file", "drive_url", "caption"], err, optional=True)
    images: dict[str, dict] = {}
    for r in img_rows:
        if r["image_id"] in images:
            err.add(rel(img_p), r["_line"], f"image_id ikke unik («{r['image_id']}»)")
        images[r["image_id"]] = r
    rows = read_csv(rows_p, ROW_COLS, err)
    cover = read_csv(cover_p, ["field", "value", "source"], err)
    sources = read_csv(src_p, SOURCE_COLS, err)
    logs = read_csv(logs_p, ["id", "bilde", "type", "diameter_mm", "lengde_m", "tilstand", "klasse", "grunnlag",
                             "kilde_nr", "lengde_anslag_m", "volum_anslag_m3"], err)
    jsn = load_log_json(p(a.logs_json), err)
    net = load_climate(p(a.climate), err)
    if rows and codes:
        validate_rows(rows, codes, images, net, rows_p, err)
    class_counts = {c: 0 for c in LOG_CLASS_SUMS}
    for r in logs:
        if r["klasse"] not in LOG_CLASS_SUMS:
            err.add(rel(logs_p), r["_line"], f"klasse ikke tillatt («{r['klasse']}»)")
        else:
            class_counts[r["klasse"]] += 1
    if logs and class_counts != LOG_CLASS_SUMS:
        err.add(rel(logs_p), None, f"klassesummene {class_counts} avviker fra STK:97-100 {LOG_CLASS_SUMS}")
    tr = None
    if not a.internal and sources:
        study_p = p(a.study)
        if not study_p.exists():
            err.add(rel(study_p), None, "studien finnes ikke")
        else:
            tr = Translator(sources, Study(study_p), err, src_p, jsn, p(a.register))
    if err.items:
        print(f"FEIL: {len(err.items)} feil i inndataene, ingen fil skrevet:")
        for m in err.items[:200]:
            print("  " + m)
        return 1

    ed = Edition(not a.internal, tr, err)
    store = ImageStore([p(a.image_dir), p(a.crop_dir)])
    wb = Workbook()
    build_cover(wb, cover, images, store, ed, cover_p)
    n_rows = build_rows(wb, rows, codes, images, net, store, ed, rows_p)
    n_logs = build_logs(wb, logs, jsn, p(a.crop_dir), p(a.strategy), store, logs_p, err, ed)
    if ed.external:
        tr.scan_mentions(wb.worksheets)
    n_listed = build_codes(wb, sources, codes, class_counts, ed)
    if ed.external:
        # every document a cell refers to or names must be in the list of source documents
        for art in tr.used:
            if art not in ed.listed:
                err.add(rel(src_p), None, f"«{art}» brukes i en celle, men står ikke i grunnlagslista")
    if ed.external and not err.items:
        check_external(wb, ed, tr.alts, err)
    if err.items:
        print(f"FEIL: {len(err.items)} feil, ingen fil skrevet:")
        for m in err.items[:200]:
            print("  " + m)
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    size = out.stat().st_size
    print(f"Skrev {rel(out)} ({'intern' if a.internal else 'ekstern'} utgave)")
    listed = "forkortelser" if a.internal else "grunnlagsdokumenter"
    print(f"  {SHEET_COVER}: {len(cover)} felt; {SHEET_ROWS}: {n_rows} rader; {SHEET_LOGS}: {n_logs} rader; "
          f"{SHEET_CODES}: {n_listed} {listed} og {len(codes)} koder")
    if ed.external:
        print(f"  Henvisninger oversatt: {tr.n_refs} i {ed.n_source_cells} kildeceller og "
              f"{ed.n_text_fields} fritekstfelt")
    print(f"  Bilder lagt inn: {store.placed}; bilder som manglet lokalt (bare lenke): {len(store.missing)}")
    for m in store.missing[:20]:
        print(f"    mangler: {m}")
    if len(store.missing) > 20:
        print(f"    ... og {len(store.missing) - 20} til")
    print(f"  Filstørrelse: {size / 1024 / 1024:.2f} MB")
    if size >= MAX_BYTES:
        print("FEIL: fila er 5 MB eller mer, for stor til e-post.")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
