"""Classify the timber in Fjordgata 30 for reuse: bearing reuse, other reuse or not suitable.

Reads the source files and writes:

- prosjektering/ombruk/stokker.csv: one row per measured log in the cellar (sheet rows nr 2018-2090,
  one photo per log with the diameter measured with a tape on the end face).
- the generated tables in prosjektering/ombruk/stokker.md, between <!-- BEGIN:name --> and
  <!-- END:name --> markers. The text around the markers is written by hand.

Sources (read only):

- prosjektering/ombruk/stokker.json: nr, original file name (label, diameter and condition written
  in the file name by the worker who measured) and Drive id of each crop.
- prosjektering/ombruk/stokker_bilder_drive_2026-12-20.csv: the sheet as it was on Drive
  2026-12-20 (project estimates and the review columns).
- prosjektering/kjeller/beregninger/beregninger.md: count and running metres of timber in the IFC
  model per storey (table "Tømmeret i IFC").
- prosjektering/kjeller/beregninger/egenvekt_ifc_resultat.json: IFC volume per storey, zone,
  type and material.
- prosjektering/kjeller/beregninger/egenvekt_ifc.json: timber removed from the cellar (AN76) and
  the density of timber.
- bakgrunn/2023-06-22_ombrukskartlegging.md: the 2023 reuse survey (columns, beams, log walls).

Sheet rows are crops of photos, not unique logs. They are only used for the share of each class
per element type, never counted as logs.

Run from the project root: uv run scripts/stokker_klassifisering.py
"""

import argparse
import csv
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

STOKKER_JSON = Path("prosjektering/ombruk/stokker.json")
SHEET_CSV = Path("prosjektering/ombruk/stokker_bilder_drive_2026-12-20.csv")
IFC_TABLE_MD = Path("prosjektering/kjeller/beregninger/beregninger.md")
IFC_RESULT_JSON = Path("prosjektering/kjeller/beregninger/egenvekt_ifc_resultat.json")
IFC_INPUT_JSON = Path("prosjektering/kjeller/beregninger/egenvekt_ifc.json")
SURVEY_2023_MD = Path("bakgrunn/2023-06-22_ombrukskartlegging.md")
OUT_CSV = Path("prosjektering/ombruk/stokker.csv")
OUT_MD = Path("prosjektering/ombruk/stokker.md")

CELLAR_NR = range(2018, 2091)

# Criteria and assumptions. They are explained, with sources, in stokker.md.
MIN_DIAMETER_BEARING_MM = 180  # project rule for N, prosjektering/ombruk/README.md (2026-12-11)
CUT_LENGTH_M = 2.60  # e-mail 07.11.2026: transverse logs cut to 2.60 m for the outer post rows
CUT_ALLOWANCE_M = 0.20  # e-mail 08.11.2026: add 20 cm for fitting or tenon
CUT_LENGTH_LOW_M = 2.0  # assumption, judgement: damaged ends cut off can leave a log too short
THIN_END_MARGIN_MM = 195  # candidates up to this diameter may be under the limit in the other end
SHORT_LENGTH_M = 1.3  # assumption: "kort" is shorter than 2.60 m; half of it as point estimate
SHORT_LENGTH_RANGE_M = (1.0, CUT_LENGTH_M)  # assumption, judgement
LOG_WALL_THICKNESS_M = 0.20  # sheet estimates "ca. 20 cm per stokk" for the log walls
LOG_WALL_THICKNESS_RANGE_M = (0.15, 0.25)  # assumption, judgement
G = 9.81  # m/s2, kN to tonnes

CLASS_BEARING = "bærende ombruk (kandidat)"
CLASS_OTHER = "annen ombruk"
CLASS_NONE = "ikke egnet"
CLASSES = [CLASS_BEARING, CLASS_OTHER, CLASS_NONE]
CATEGORY_KEEP = "bevares i bygget (kjeller og 1.–2. etasje)"
CATEGORY_UPPER_OK = "3.–5. etasje, uskadd: står eller ombrukes (ikke avgjort)"
CATEGORY_UPPER_DAMAGED = "3.–5. etasje, skadet: skiftes"
STATUS_CELLAR = "fotografert i kjelleren 11.12.2026; om de er blant stokkene som er tatt ut, er ikke avklart"
STATUS_UPPER = "ikke avgjort: repareres på stedet, eller plukkes ned og reetableres"
CATEGORIES = [CATEGORY_KEEP, CATEGORY_UPPER_OK, CATEGORY_UPPER_DAMAGED] + CLASSES
REMOVED_LINES = ("lose_stokker", "kjellerstokker")
SHEET_CODE_TO_CLASS = {"N": CLASS_BEARING, "O": CLASS_OTHER, "K": CLASS_NONE}

TIMBER_COLUMN_MATERIALS = {"Massivtre", "Eik - vertikal"}
GLULAM_MATERIAL = "Limtre"
TIMBER_BEAM_MATERIALS = {"Tre"}
FLOOR_MATERIALS = {"Konstruksjonsvirke - Gulv", "Dekke"}  # IfcSlab of timber (egenvekt_ifc.json, 5 kN/m3)
STOREYS = ["1. etasje", "2. etasje", "3. etasje", "4. etasje", "5. etasje"]
LOWER_STOREYS = ["1. etasje", "2. etasje"]
UPPER_STOREYS = ["3. etasje", "4. etasje", "5. etasje"]
# Share of the timber in each upper storey that is damaged: the client's estimate from the survey,
# given 2026-12-20 (notes.md:37). Supported by the 2023 condition report (rot in the timber frame
# of the 4th and 5th floor, bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt:1413-1414, :1466-1467).
DAMAGED_SHARE = {"3. etasje": 0.65, "4. etasje": 0.70, "5. etasje": 0.75}
DAMAGED_SHARE_SRC = "HRPs vurdering ved prosjekteringsgruppelederen (formidlet av byggherren 2026-12-20, notes.md:37)"
IFC_TABLE_ROWS = {
    "Kjeller og krypkjeller": "-1. etasje",
    "1. etasje": "1. etasje",
    "2. etasje": "2. etasje",
    "3. etasje": "3. etasje",
    "4. etasje": "4. etasje",
    "5. etasje": "5. etasje",
    "Under brygga": "Hav",
}


# ---------------------------------------------------------------- formatting

def fmt(x, dec=0):
    """Norwegian number format: space as thousands separator, comma as decimal mark."""
    if x is None or x == "":
        return "–"
    s = f"{x:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s


def pct(x):
    if 0 < x < 0.005:
        return "<1 %"
    return f"{round(100 * x)} %"


# ---------------------------------------------------------------- sources

def drive_id(url):
    m = re.search(r"/d/([^/]+)/", url or "")
    return m.group(1) if m else None


def load_sheet():
    with SHEET_CSV.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parse_file_label(filename):
    """IMG_6771_Ø1_180mm_fukt.HEIC -> (img, label, diameter_mm, condition words)."""
    stem = filename.rsplit(".", 1)[0]
    parts = stem.split("_")
    img = "_".join(parts[:2])
    rest = parts[2:]
    label = rest[0]
    diameter = None
    words = []
    for p in rest[1:]:
        m = re.fullmatch(r"(\d+)(mm)?", p)
        if m and diameter is None:
            diameter = int(m.group(1))
        else:
            words.append(p.lower())
    # "N210" has no separator: label and diameter run together (see the sheet comment)
    if diameter is None:
        m = re.fullmatch(r"N(\d{3})", label)
        if m:
            diameter = int(m.group(1))
    return img, label, diameter, words


CONDITION_WORDS = {"fukt": "fuktig", "fuktig": "fuktig", "kort": "kort", "skadet": "skadet",
                   "behold": "beholdes", "beholde": "beholdes"}


def load_cellar_logs(sheet):
    data = json.loads(STOKKER_JSON.read_text(encoding="utf-8"))
    by_id = defaultdict(list)
    for r in sheet:
        by_id[drive_id(r["crop_drive"])].append(r)
    logs = []
    for s in data["stokker"]:
        if s["nr"] not in CELLAR_NR:
            continue
        cid = s.get("crop_drive_id") or s.get("original_drive_id")
        rows = by_id.get(cid, [])
        if len(rows) != 1:
            sys.exit(f"nr {s['nr']}: expected one sheet row for Drive id {cid}, found {len(rows)}")
        img, label, diameter, words = parse_file_label(Path(s["original"]).name)
        logs.append({"nr": s["nr"], "img": img, "label": label, "diameter_mm": diameter,
                     "condition": [CONDITION_WORDS[w] for w in words], "sheet": rows[0]})
    if len(logs) != len(CELLAR_NR):
        sys.exit(f"expected {len(CELLAR_NR)} cellar logs, found {len(logs)}")
    return logs


def parse_ifc_table():
    """Count and running metres of timber per storey from beregninger.md."""
    text = IFC_TABLE_MD.read_text(encoding="utf-8")
    start = text.index("**Tømmeret i IFC")
    table = {}
    for line in text[start:].splitlines()[1:]:
        if not line.startswith("|"):
            if table:
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells[0] not in IFC_TABLE_ROWS:
            continue

        def num(c):
            return int(re.sub(r"[^\d]", "", re.match(r"[\d\s\u00a0]+", c).group(0)))

        table[IFC_TABLE_ROWS[cells[0]]] = {"beams": num(cells[1]), "beams_m": num(cells[2]),
                                            "columns": num(cells[4]), "columns_m": num(cells[5])}
    if len(table) != len(IFC_TABLE_ROWS):
        sys.exit(f"IFC table in {IFC_TABLE_MD}: found {len(table)} of {len(IFC_TABLE_ROWS)} rows")
    return table


def ifc_volumes():
    """Timber volume (m3) and element count per (storey, zone, kind) from the IFC result."""
    data = json.loads(IFC_RESULT_JSON.read_text(encoding="utf-8"))
    vol = defaultdict(float)
    cnt = defaultdict(float)
    walls = defaultdict(float)
    sill = 0.0
    for e in data["elementer"]:
        key = None
        if e["type"] == "IfcColumn" and e["materiale"] in TIMBER_COLUMN_MATERIALS:
            key = "columns"
        elif e["type"] == "IfcColumn" and e["materiale"] == GLULAM_MATERIAL:
            key = "glulam_columns"
        elif e["type"] == "IfcBeam" and e["materiale"] in TIMBER_BEAM_MATERIALS:
            key = "beams"
        elif e["type"] == "IfcBuildingElementPart" and e["materiale"] in TIMBER_BEAM_MATERIALS | TIMBER_COLUMN_MATERIALS:
            key = "parts"
        elif e["type"] == "IfcSlab" and e["materiale"] in FLOOR_MATERIALS:
            key = "floors"
        if key:
            vol[(e["etasje"], e["sone"], key)] += e["volum_m3"]
            cnt[(e["etasje"], e["sone"], key)] += e["antall"]
        if "Wall" in e["type"] and e["materiale"] == "Yttervegg":
            walls[e["etasje"]] += e["volum_m3"]
        if e["materiale"] == "Svill":
            sill += e["volum_m3"]
    return vol, cnt, walls, sill


def ifc_inputs():
    data = json.loads(IFC_INPUT_JSON.read_text(encoding="utf-8"))
    removed = data["korreksjoner"]["tommer_kjeller_fjernet_m3"]
    return {"removed_v": removed["v"], "removed_range": tuple(removed["spenn"]),
            "density_kN_m3": data["densitet_kN_m3"]["Tre"]}


def parse_survey_2023():
    text = SURVEY_2023_MD.read_text(encoding="utf-8")
    columns = [int(x) for x in re.findall(r"(\d+) søyler\s+(?:Støpt|Tømmer|Trolig)", text)]
    beams = [(int(a), int(b)) for a, b in re.findall(r"(\d+) lm\s+(\d+) bjelker", text)]
    removed_lm = [int(x) for x in re.findall(r"(\d+) lm(?: \(dragere\))?\s+Ja\b", text)]
    girders = re.search(r"Dragere \((\d+(?:,\d+)?)", text)
    walls = [int(x) for x in re.findall(r"(\d+) BRA\s+4 fasader\s+Lafte", text)]
    need = re.search(r"Beregnet utskifting av (\d+) stk stolper", text)
    if len(columns) != 7 or len(beams) != 5 or len(removed_lm) != 3 or not girders or len(walls) != 2 or not need:
        sys.exit(f"{SURVEY_2023_MD}: the layout has changed, check the regular expressions")
    # order checked against pdftotext -raw of the original: 222.0 under the wharf, 222.1 U1,
    # 222.2-222.6 1st-5th floor
    column_labels = ["Under brygga (222.0)", "Underetasjen (222.1)", "1. etasje (222.2)",
                     "2. etasje (222.3)", "3. etasje (222.4)", "4. etasje (222.5)", "5. etasje (222.6)"]
    beam_labels = ["U1–1. etg. (223.1)", "1.–2. etg. (223.2)", "2.–3. etg. (223.3)",
                   "3.–4. etg. (223.4)", "4.–5. etg. (223.5)"]
    return {"columns": list(zip(column_labels, columns)), "beams": list(zip(beam_labels, beams)),
            "removed_lm": removed_lm, "girders_lm": float(girders.group(1).replace(",", ".")),
            "log_walls_m2": walls, "posts_to_replace": int(need.group(1))}


# ---------------------------------------------------------------- cellar logs

def classify_log(log, median_d):
    """Class from what can be decided today (measured diameter and the worker's condition words)."""
    d = log["diameter_mm"]
    cond = log["condition"]
    short = "kort" in cond
    damaged = "skadet" in cond
    reasons = []
    if short and damaged:
        cls = CLASS_NONE
        reasons.append("kort og skadet")
    elif short:
        cls = CLASS_OTHER
        reasons.append(f"kort, under {fmt(CUT_LENGTH_M, 2)} m som trengs til stolpe")
    elif d is None:
        cls = CLASS_OTHER
        reasons.append("diameter ikke målt; kan bli kandidat til bærende ombruk når den er målt")
    elif d < MIN_DIAMETER_BEARING_MM:
        cls = CLASS_OTHER
        reasons.append(f"diameter {d} mm, under {MIN_DIAMETER_BEARING_MM} mm")
    else:
        cls = CLASS_BEARING
        reasons.append(f"diameter {d} mm målt i én ende, minst {MIN_DIAMETER_BEARING_MM} mm, ikke merket kort eller skadet")
        if d <= THIN_END_MARGIN_MM:
            reasons.append(f"{d} mm er nær grensen og kan være under {MIN_DIAMETER_BEARING_MM} mm i den andre enden")
        reasons.append("lengde ikke målt per stokk")
    if cls == CLASS_BEARING:
        if "fuktig" in cond:
            reasons.append("fuktig: må tørkes og fuktmåles før innbygging")
        if "beholdes" in cond:
            reasons.append("merket «behold»: blir liggende der den ligger")
        reasons.append("kandidat til kontrollene før innbygging er gjort")
    sheet_cls = SHEET_CODE_TO_CLASS[log["sheet"]["ombruk_prosjekt"]]
    if sheet_cls == cls:
        reasons.append(f"samme som prosjektets anslag i regnearket ({log['sheet']['ombruk_prosjekt']})")
    else:
        reasons.append(f"prosjektets anslag i regnearket er {log['sheet']['ombruk_prosjekt']}")
    # length and volume estimate
    if short:
        length = SHORT_LENGTH_M
        length_range = SHORT_LENGTH_RANGE_M
    else:
        length = CUT_LENGTH_M
        length_range = (CUT_LENGTH_LOW_M, CUT_LENGTH_M + CUT_ALLOWANCE_M)
    d_used = d if d is not None else median_d
    area = math.pi / 4 * (d_used / 1000) ** 2
    return cls, "; ".join(reasons), length, length_range, area, d is None


def log_type(label, img):
    if label.startswith("Pillar"):
        return f"rundstokk ved søyle {label[len('Pillar'):]}"
    if label.startswith("Ø"):
        return "rundstokk, Ø-serien"
    if label.startswith("N"):
        return "rundstokk, N-serien"
    return "rundstokk"


def label_notes(label, img, duplicates):
    notes = []
    if label == "Ø29" and img == "IMG_6809":
        notes.append("filnavnet sier Ø29, som også er IMG_6799; trolig Ø39")
    if label == "N210":
        notes.append("filnavnet sier «N210», trolig N8 med 210 mm")
    if label.startswith("N9") or img == "IMG_6839":
        notes.append("«190» uten enhet i filnavnet, lest som mm")
    if duplicates[label] > 1 and label.startswith("Pillar"):
        notes.append(f"{duplicates[label]} stokker ved samme søyle")
    return notes


def build_cellar(logs):
    duplicates = Counter(log["label"] for log in logs)
    seen = Counter()
    measured = [log["diameter_mm"] for log in logs if log["diameter_mm"] is not None]
    median_d = statistics.median(measured)
    rows = []
    for log in logs:
        label = log["label"]
        seen[label] += 1
        lid = label if duplicates[label] == 1 else f"{label}-{'abcd'[seen[label] - 1]}"
        cls, reason, length, length_range, area, d_missing = classify_log(log, median_d)
        notes = label_notes(label, log["img"], duplicates)
        if d_missing:
            notes.append(f"volumet bruker medianen av de målte diametrene ({fmt(median_d)} mm)")
        rows.append({
            "id": lid,
            "bilde": log["img"],
            "type": log_type(label, log["img"]),
            "diameter_mm": log["diameter_mm"] if log["diameter_mm"] is not None else "",
            "lengde_m": "",
            "tilstand": ", ".join(log["condition"]),
            "klasse": cls,
            "grunnlag": reason + (". " + "; ".join(notes) if notes else ""),
            "kilde_nr": log["nr"],
            "lengde_anslag_m": length,
            "volum_anslag_m3": round(area * length, 4),
            "_v_low": area * length_range[0],
            "_v_high": area * length_range[1],
            "_short": "kort" in log["condition"],
        })
    return rows, median_d


def write_csv(rows):
    fields = ["id", "bilde", "type", "diameter_mm", "lengde_m", "tilstand", "klasse", "grunnlag",
              "kilde_nr", "lengde_anslag_m", "volum_anslag_m3"]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


# ---------------------------------------------------------------- sheet rows -> element types

CATEGORY_PATTERNS = [
    ("annet", r"\b(bord|gulvbord|planke|planker|lekter|lekt|forskaling|bordvegg|bordport|takbord|panel\w*|kledning|dør|port|trapp\w*|hjul\w*|betong\w*)\b"),
    ("laft", r"laft\w*|\bsvill\w*|\bsyll\w*"),
    ("stolpe", r"\b(stolpe\w*|søyle\w*|påle\w*|påler)\b"),
    ("drager", r"\b(drager\w*|rundås\w*|ås|åser)\b"),
    ("bjelke", r"bjelke\w*|bjelker|sperre\w*|skråstag\w*|\bstag\b"),
    ("stokk", r"stokk\w*|kubbe\w*|kubber|kavle\w*|bolverk\w*|tverrgående|biter|trestykke\w*"),
]


def row_category(comment):
    """Element type of a sheet row: the pattern that matches earliest in the first sentence."""
    if "grunnmurstokker" in comment.lower():
        return "kjellerstokk"
    first = re.split(r"(?<!nr)(?<!ca)\.\s", comment.lower())[0]
    best = None
    for name, pat in CATEGORY_PATTERNS:
        m = re.search(pat, first)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), name)
    return best[1] if best else "uklart"


def row_location(comment):
    c = comment.lower()
    if re.search(r"landkar|under brygg", c):
        return "landkar"
    if re.search(r"kjeller|prøvehull|natursteinsmur|murtopp|muren\b", c):
        return "kjeller"
    return "etasjer"


def row_line(cat, loc, dem):
    """Element line in the quantity table that a sheet row belongs to (None: not a log)."""
    if cat == "kjellerstokk":
        return "kjellerstokker"
    if cat in ("annet", "uklart"):
        return None
    if cat == "laft":
        return "laft"
    if cat == "stolpe":
        if dem == "ja":
            return "lose_stokker"
        return "soyler_etasjer" if loc == "etasjer" else "stolper_kjeller_landkar"
    if cat in ("bjelke", "drager"):
        if loc == "landkar":
            return "bjelker_landkar"
        if dem == "ja" or (loc == "kjeller" and dem == "usikker"):
            return "lose_stokker"
        return "bjelker_etasjer" if loc == "etasjer" else "bjelker_landkar"
    # stokk, kavle, bolverk
    if loc == "landkar":
        return "bjelker_landkar"
    if dem in ("ja", "usikker"):
        return "lose_stokker"
    return "bjelker_landkar" if loc == "kjeller" else "bjelker_etasjer"


REVIEW_BEARING = re.compile(r"stolpe|konstruksjon", re.IGNORECASE)


def row_class(r):
    """Class of a sheet row: the project's value, or the review comment when it names a bearing use."""
    cls = SHEET_CODE_TO_CLASS[r["ombruk_prosjekt"]]
    comment = r["kommentar_ole_morten"].strip()
    if comment and REVIEW_BEARING.search(comment) and cls != CLASS_BEARING:
        return CLASS_BEARING, True
    return cls, False


def sheet_shares(sheet):
    counts = defaultdict(Counter)
    overrides = Counter()
    categories = Counter()
    excluded = Counter()
    for r in sheet:
        cat = row_category(r["kommentar_prosjekt"])
        categories[cat] += 1
        line = row_line(cat, row_location(r["kommentar_prosjekt"]), r["demonteres_prosjekt"].strip().lower())
        if line is None:
            excluded[cat] += 1
            continue
        cls, overridden = row_class(r)
        counts[line][cls] += 1
        if overridden:
            overrides[line] += 1
    return counts, overrides, categories, excluded


# ---------------------------------------------------------------- element lines

def build_lines(ifc_table, vol, cnt, walls, sill, inputs, survey, cellar_rows):
    def v(storeys, kind, zones=None):
        return sum(x for (s, z, k), x in vol.items() if s in storeys and k == kind and (zones is None or z in zones))

    def glulam_count(storeys):
        return round(sum(x for (s, z, k), x in cnt.items() if s in storeys and k == "glulam_columns"))

    lines = []
    lines.append({
        "key": "soyler_etasjer", "name": "Søyler og stolper av tømmer, 1.–2. etasje",
        "cond_name": "Søyler og stolper av tømmer, 1.–5. etasje",
        "status": "blir stående",
        "count": sum(ifc_table[s]["columns"] for s in LOWER_STOREYS) - glulam_count(LOWER_STOREYS),
        "lm": sum(ifc_table[s]["columns_m"] for s in LOWER_STOREYS), "lm_src": "modell",
        "v": v(LOWER_STOREYS, "columns"), "src": "modell (IFC)"})
    lines.append({
        "key": "limtre", "name": "Søyler av limtre, 1.–5. etasje (nyere, ikke historisk tømmer)",
        "status": "blir stående", "count": glulam_count(STOREYS), "lm": None, "lm_src": None,
        "v": v(STOREYS, "glulam_columns"), "src": "modell (IFC)"})
    lines.append({
        "key": "stolper_kjeller_landkar", "name": "Stolper i kjelleren (eik) og under brygga",
        "status": "blir stående (noen i de ytre rekkene skiftes)",
        "count": ifc_table["-1. etasje"]["columns"] + ifc_table["Hav"]["columns"],
        "lm": ifc_table["-1. etasje"]["columns_m"] + ifc_table["Hav"]["columns_m"], "lm_src": "modell",
        "v": v(["-1. etasje", "Hav"], "columns"), "src": "modell (IFC)"})
    lines.append({
        "key": "bjelker_etasjer", "name": "Dragere og bjelker, 1.–2. etasje",
        "cond_name": "Dragere og bjelker, 1.–5. etasje",
        "status": "blir stående for det meste", "count": sum(ifc_table[s]["beams"] for s in LOWER_STOREYS),
        "lm": sum(ifc_table[s]["beams_m"] for s in LOWER_STOREYS), "lm_src": "modell",
        "v": v(LOWER_STOREYS, "beams"), "src": "modell (IFC), nedre grense"})
    # -1 storey: the cellar zone is removed (inside AN76), the landkar zone stays; "utenfor" is left out
    b_all = v(["-1. etasje"], "beams")
    b_land = v(["-1. etasje"], "beams", {"landkar"})
    lm_land = ifc_table["-1. etasje"]["beams_m"] * b_land / b_all
    count_land = round(cnt[("-1. etasje", "landkar", "beams")])
    lines.append({
        "key": "bjelker_landkar", "name": "Bjelker og stokker som blir liggende i krypkjelleren og under brygga",
        "status": "blir liggende til Riksantikvaren har vurdert dem",
        "count": count_land + ifc_table["Hav"]["beams"],
        "lm": lm_land + ifc_table["Hav"]["beams_m"], "lm_src": "modell, delt etter volum (anslag)",
        "v": b_land + v(["Hav"], "beams"), "src": "modell (IFC)"})
    # The 2023 area of the log walls (U1, and 1st-5th floor together) is split on the storeys by the
    # wall volume in the IFC model; the upper storeys are counted with their own IFC volumes below.
    walls_low = sum(walls[s] for s in LOWER_STOREYS)
    walls_all = sum(walls[s] for s in STOREYS)
    area_u1, area_15 = survey["log_walls_m2"]
    area = area_u1 + area_15 * walls_low / walls_all
    lines.append({
        "key": "laft", "name": "Laftevegger (yttervegger U1–2. etasje)",
        "cond_name": "Laftevegger (yttervegger U1–5. etasje)",
        "status": "blir stående", "count": None, "lm": None, "lm_src": None, "area": area,
        "area_15": area_15, "share_low": walls_low / walls_all,
        "v": area * LOG_WALL_THICKNESS_M,
        "v_low": area * LOG_WALL_THICKNESS_RANGE_M[0], "v_high": area * LOG_WALL_THICKNESS_RANGE_M[1],
        "src": "anslag (areal fra 2023, fordelt etter veggvolumet i IFC, × tykkelse)",
        "ifc_walls": sum(walls.values()), "ifc_sill": sill})
    for s in UPPER_STOREYS:
        cols, beams = v([s], "columns"), v([s], "beams")
        parts, floors = v([s], "parts"), v([s], "floors")
        wall_area = area_15 * walls[s] / walls_all  # same method as the log walls above
        frame = beams + cols + parts
        lines.append({
            "key": "etasje_" + s[0], "name": f"Tømmer i {s}: bjelker, dragere, søyler og yttervegger",
            "status": STATUS_UPPER, "upper": True, "storey": s,
            "count": ifc_table[s]["beams"] + ifc_table[s]["columns"] - glulam_count([s]),
            "lm": ifc_table[s]["beams_m"] + ifc_table[s]["columns_m"], "lm_src": "modell",
            "v": frame + wall_area * LOG_WALL_THICKNESS_M,
            "v_low": frame + wall_area * LOG_WALL_THICKNESS_RANGE_M[0],
            "v_high": frame + wall_area * LOG_WALL_THICKNESS_RANGE_M[1],
            "beams_v": beams + parts, "columns_v": cols,
            "columns_n": ifc_table[s]["columns"] - glulam_count([s]), "columns_lm": ifc_table[s]["columns_m"],
            "walls_v": wall_area * LOG_WALL_THICKNESS_M, "wall_area": wall_area, "floors_v": floors,
            "share": DAMAGED_SHARE[s],
            "src": "modell (IFC) for bjelker og søyler; veggene som lafteveggene (anslag)"})
    v_cellar = sum(r["volum_anslag_m3"] for r in cellar_rows)
    v_cellar_low = sum(r["_v_low"] for r in cellar_rows)
    v_cellar_high = sum(r["_v_high"] for r in cellar_rows)
    lines.append({
        "key": "lose_stokker", "name": "Løse stokker: øvrig tømmer tatt ut av kjelleren",
        "status": "tatt ut 13.–27.11.2026", "count": None, "lm": None, "lm_src": None,
        "v": inputs["removed_v"] - v_cellar,
        "v_low": inputs["removed_range"][0] - v_cellar_high, "v_high": inputs["removed_range"][1] - v_cellar_low,
        "src": "antakelse AN76 minus kjellerstokkene"})
    lines.append({
        "key": "kjellerstokker", "name": "Kjellerstokkene, målt én og én (tabellen over)",
        "status": STATUS_CELLAR, "count": len(cellar_rows),
        "lm": sum(r["lengde_anslag_m"] for r in cellar_rows), "lm_src": "anslag",
        "v": v_cellar, "v_low": v_cellar_low, "v_high": v_cellar_high,
        "src": "diameter målt, lengde anslag"})
    for ln in lines:
        ln.setdefault("v_low", ln["v"])
        ln.setdefault("v_high", ln["v"])
    return lines


# ---------------------------------------------------------------- tables

def tonnes(v, density):
    return v * density / G


def table_cellar(rows, density, median_d):
    out = ["| Klasse | Antall | Diameter, mm (min–maks) | Løpemeter (anslag) | Volum, m³ (anslag) | Spenn, m³ | Vekt, tonn (anslag) |",
           "|---|---:|---|---:|---:|---|---:|"]
    tot = {"n": 0, "lm": 0.0, "v": 0.0, "lo": 0.0, "hi": 0.0}
    for cls in CLASSES:
        sub = [r for r in rows if r["klasse"] == cls]
        ds = [r["diameter_mm"] for r in sub if r["diameter_mm"] != ""]
        lm = sum(r["lengde_anslag_m"] for r in sub)
        v = sum(r["volum_anslag_m3"] for r in sub)
        lo = sum(r["_v_low"] for r in sub)
        hi = sum(r["_v_high"] for r in sub)
        drange = "–" if not ds else (str(min(ds)) if min(ds) == max(ds) else f"{min(ds)}–{max(ds)}")
        out.append(f"| {cls} | {len(sub)} | {drange} | {fmt(lm, 1)} | {fmt(v, 2)} | {fmt(lo, 2)}–{fmt(hi, 2)} | {fmt(tonnes(v, density), 1)} |")
        for k, x in (("n", len(sub)), ("lm", lm), ("v", v), ("lo", lo), ("hi", hi)):
            tot[k] += x
    out.append(f"| **Sum** | **{tot['n']}** | | **{fmt(tot['lm'], 1)}** | **{fmt(tot['v'], 2)}** | {fmt(tot['lo'], 2)}–{fmt(tot['hi'], 2)} | **{fmt(tonnes(tot['v'], density), 1)}** |")
    return "\n".join(out)


def table_cellar_groups(rows):
    groups = [("Ø-serien", lambda r: r["type"].endswith("Ø-serien")),
              ("N-serien", lambda r: r["type"].endswith("N-serien")),
              ("Ved søylene", lambda r: "søyle" in r["type"])]
    out = ["| Gruppe | Antall | Kandidat til bærende ombruk | Annen ombruk | Ikke egnet | Tilstand (ordene i filnavnet) | Median diameter, mm |",
           "|---|---:|---:|---:|---:|---|---:|"]
    for name, pred in groups:
        sub = [r for r in rows if pred(r)]
        c = Counter(r["klasse"] for r in sub)
        cond = Counter(w for r in sub for w in r["tilstand"].split(", ") if w)
        ds = [r["diameter_mm"] for r in sub if r["diameter_mm"] != ""]
        cond_txt = ", ".join(f"{k} {n}" for k, n in cond.most_common())
        out.append(f"| {name} | {len(sub)} | {c[CLASS_BEARING]} | {c[CLASS_OTHER]} | {c[CLASS_NONE]} | {cond_txt} | {fmt(statistics.median(ds))} |")
    return "\n".join(out)


def table_elements(lines, density):
    out = ["| Elementtype | Status | Antall | Løpemeter | Volum, m³ | Spenn, m³ | Vekt, tonn | Kilde |",
           "|---|---|---:|---:|---:|---|---:|---|"]
    for ln in lines:
        count = fmt(ln["count"]) if ln["count"] is not None else "–"
        lm = fmt(ln["lm"]) if ln["lm"] is not None else "–"
        if ln.get("lm_src") and "anslag" in ln["lm_src"]:
            lm += " (anslag)"
        if ln.get("lm_src") and "limtre" in ln["lm_src"]:
            lm += " (med limtre)"
        spenn = f"{fmt(ln['v_low'])}–{fmt(ln['v_high'])}" if ln["v_low"] != ln["v_high"] else "–"
        out.append(f"| {ln['name']} | {ln['status']} | {count} | {lm} | {fmt(ln['v'], 1)} | {spenn} | {fmt(tonnes(ln['v'], density))} | {ln['src']} |")
    tv = sum(ln["v"] for ln in lines)
    tlo = sum(ln["v_low"] for ln in lines)
    thi = sum(ln["v_high"] for ln in lines)
    out.append(f"| **Sum** | | | | **{fmt(tv)}** | {fmt(tlo)}–{fmt(thi)} | **{fmt(tonnes(tv, density))}** | |")
    return "\n".join(out)


def allocate(lines, counts, cellar_rows):
    """Quantities per category for each line: standing lines are kept in the building; the removed
    timber is split on the three classes (the measured cellar logs by their own class sums, the
    other removed timber by the class shares in the sheet)."""
    alloc = {}
    for ln in lines:
        a = {cat: {"v": 0.0, "lo": 0.0, "hi": 0.0, "lm": None, "n": None} for cat in CATEGORIES}
        if ln["key"] == "kjellerstokker":
            for cls in CLASSES:
                sub = [r for r in cellar_rows if r["klasse"] == cls]
                a[cls] = {"v": sum(r["volum_anslag_m3"] for r in sub), "lo": sum(r["_v_low"] for r in sub),
                          "hi": sum(r["_v_high"] for r in sub), "lm": sum(r["lengde_anslag_m"] for r in sub),
                          "n": len(sub)}
        elif ln["key"] in REMOVED_LINES:
            c = counts[ln["key"]]
            n = sum(c.values())
            for cls in CLASSES:
                s = c[cls] / n
                a[cls] = {"v": ln["v"] * s, "lo": ln["v_low"] * s, "hi": ln["v_high"] * s,
                          "lm": None if ln["lm"] is None else ln["lm"] * s,
                          "n": None if ln["count"] is None else ln["count"] * s}
        elif ln.get("upper"):
            for cat, s in ((CATEGORY_UPPER_DAMAGED, ln["share"]), (CATEGORY_UPPER_OK, 1 - ln["share"])):
                a[cat] = {"v": ln["v"] * s, "lo": ln["v_low"] * s, "hi": ln["v_high"] * s,
                          "lm": ln["lm"] * s, "n": ln["count"] * s}
        else:
            a[CATEGORY_KEEP] = {"v": ln["v"], "lo": ln["v_low"], "hi": ln["v_high"], "lm": ln["lm"], "n": ln["count"]}
        alloc[ln["key"]] = a
    return alloc


def share_row(name, c, extra=""):
    n = sum(c.values())
    cells = " | ".join(f"{c[cls]} ({pct(c[cls] / n)})" for cls in CLASSES)
    return f"| {name} | {n} | {cells} |{extra}"


def table_shares(lines, counts, overrides):
    """Class shares in the sheet for the removed timber that is not measured one by one."""
    out = ["| Elementtype | Rader i regnearket | Bærende ombruk (N) | Annen ombruk (O) | Ikke egnet (K) | Rader der kommentaren fra gjennomgangen gir N |",
           "|---|---:|---:|---:|---:|---:|"]
    for ln in lines:
        if ln["key"] == "lose_stokker":
            out.append(share_row(ln["name"], counts[ln["key"]], f" {overrides[ln['key']]} |"))
    return "\n".join(out)


def table_condition(lines, counts):
    """Condition of what is kept, as estimated from photos (not a reuse class)."""
    out = ["| Elementtype | Rader i regnearket | N: frisk nok til bærende bruk | O: bare annen bruk | K: dårlig |",
           "|---|---:|---:|---:|---:|"]
    for ln in lines:
        if ln["key"] in REMOVED_LINES or not sum(counts[ln["key"]].values()):
            continue
        out.append(share_row(ln.get("cond_name", ln["name"]), counts[ln["key"]]))
    return "\n".join(out)


def upper_storeys(lines):
    """Timber in the 3rd-5th floor per storey, with the damaged share (the client's estimate)."""
    return [ln for ln in lines if ln.get("upper")]


def table_upper(lines, density):
    out = ["| Etasje | Bjelker og dragere, m³ | Søyler, m³ | Yttervegger, m³ | Tømmer i alt, m³ | Gulv og dekker (treverk), m³ "
           "| Skadet andel | Skadet, m³ | Uskadd, m³ |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    tot = defaultdict(float)
    for ln in upper_storeys(lines):
        all_v = ln["v"] + ln["floors_v"]
        vals = {"b": ln["beams_v"], "c": ln["columns_v"], "w": ln["walls_v"], "t": ln["v"], "f": ln["floors_v"],
                "d": all_v * ln["share"], "u": all_v * (1 - ln["share"])}
        for k, x in vals.items():
            tot[k] += x
        out.append(f"| {ln['storey']} | {fmt(vals['b'], 1)} | {fmt(vals['c'], 1)} | {fmt(vals['w'], 1)} | {fmt(vals['t'], 1)} "
                   f"| {fmt(vals['f'], 1)} | {pct(ln['share'])} | {fmt(vals['d'], 1)} | {fmt(vals['u'], 1)} |")
    share = tot["d"] / (tot["t"] + tot["f"])
    out.append(f"| **Sum** | **{fmt(tot['b'], 1)}** | **{fmt(tot['c'], 1)}** | **{fmt(tot['w'], 1)}** | **{fmt(tot['t'], 1)}** "
               f"| **{fmt(tot['f'], 1)}** | {pct(share)} | **{fmt(tot['d'], 1)}** | **{fmt(tot['u'], 1)}** |")
    out.append("")
    out.append(f"Skadet andel: {DAMAGED_SHARE_SRC}. Skadet og uskadd gjelder tømmeret og gulvene sammen. "
               f"Vekten av tømmeret i 3.–5. etasje er ca. {fmt(tonnes(tot['t'], density))} tonn.")
    return "\n".join(out)


def table_by_class(lines, alloc, density):
    out = ["| Kategori | Volum, m³ | Spenn, m³ | Vekt, tonn | Løpemeter der kildene gir dem | Antall der kildene gir dem |",
           "|---|---:|---|---:|---:|---:|"]
    tot = defaultdict(float)
    for cat in CATEGORIES:
        v = sum(alloc[ln["key"]][cat]["v"] for ln in lines)
        lo = sum(alloc[ln["key"]][cat]["lo"] for ln in lines)
        hi = sum(alloc[ln["key"]][cat]["hi"] for ln in lines)
        lm = sum(alloc[ln["key"]][cat]["lm"] or 0 for ln in lines)
        n = sum(alloc[ln["key"]][cat]["n"] or 0 for ln in lines)
        out.append(f"| {cat} | {fmt(v, 1)} | {fmt(lo, 1)}–{fmt(hi, 1)} | {fmt(tonnes(v, density), 1)} | {fmt(lm)} | {fmt(n)} |")
        for k, x in (("v", v), ("lo", lo), ("hi", hi), ("lm", lm), ("n", n)):
            tot[k] += x
    out.append(f"| **Sum** | **{fmt(tot['v'])}** | {fmt(tot['lo'])}–{fmt(tot['hi'])} | **{fmt(tonnes(tot['v'], density))}** | {fmt(tot['lm'])} | {fmt(tot['n'])} |")
    return "\n".join(out)


def table_survey_2023(survey):
    out = ["| Bygningsdel (NS 3451-post) | Antall | Løpemeter |", "|---|---:|---:|"]
    for label, n in survey["columns"]:
        out.append(f"| Søyler, {label} | {n} | – |")
    out.append(f"| **Søyler, sum** | **{sum(n for _, n in survey['columns'])}** | – |")
    for label, (lm, n) in survey["beams"]:
        out.append(f"| Bjelker, {label} | {n} | {lm} |")
    out.append(f"| **Bjelker, sum** | **{sum(n for _, (_, n) in survey['beams'])}** | **{fmt(sum(lm for _, (lm, _) in survey['beams']))}** |")
    out.append(f"| Dragere (ikke med i bjelkene) | – | {fmt(survey['girders_lm'], 1)} |")
    out.append(f"| Bjelker og dragere som fjernes, med «tenkt ombruk: Ja» (223.1, 223.3, 223.4) | – | {sum(survey['removed_lm'])} ({' + '.join(str(x) for x in survey['removed_lm'])}) |")
    w = survey["log_walls_m2"]
    out.append(f"| Laftede yttervegger, U1 (231.1) og 1.–5. etasje (posten under) | {fmt(w[0])} + {fmt(w[1])} = {fmt(sum(w))} m² («BRA») | – |")
    return "\n".join(out)


def facts(lines, ifc_table, vol, inputs, cellar_rows, median_d, sheet, categories, excluded, overrides, density, survey):
    by = {ln["key"]: ln for ln in lines}
    hav_cols_v = sum(x for (s, z, k), x in vol.items() if s == "Hav" and k == "columns")
    hav_d = 2 * math.sqrt(hav_cols_v / ifc_table["Hav"]["columns_m"] / math.pi) * 1000
    items = [
        f"- Kjellerstokker: {len(cellar_rows)} rader (nr {CELLAR_NR.start}–{CELLAR_NR.stop - 1}), median målt diameter {fmt(median_d)} mm.",
        f"- Kandidater til bærende ombruk med diameter {MIN_DIAMETER_BEARING_MM}–{THIN_END_MARGIN_MM} mm, målt i én ende: {sum(1 for r in cellar_rows if r['klasse'] == CLASS_BEARING and r['diameter_mm'] != '' and r['diameter_mm'] <= THIN_END_MARGIN_MM)} av {sum(1 for r in cellar_rows if r['klasse'] == CLASS_BEARING)}.",
        f"- Stolper som skal skiftes, beregnet i 2023 (tilstandsanalysen, gjengitt i ombrukskartleggingen post 222.0): {survey['posts_to_replace']}.",
        f"- Stolpene under brygga i IFC: {ifc_table['Hav']['columns']} stk, {ifc_table['Hav']['columns_m']} m, {fmt(hav_cols_v, 2)} m³, altså ekvivalent diameter ca. {fmt(hav_d)} mm.",
        f"- Laftevegger: IFC-elementene «Yttervegg» har til sammen {fmt(by['laft']['ifc_walls'])} m³, og «Svill» i 1. etasje {fmt(by['laft']['ifc_sill'], 1)} m³.",
        f"- Tømmer tatt ut av kjelleren (AN76): {fmt(inputs['removed_v'])} m³ (spenn {fmt(inputs['removed_range'][0])}–{fmt(inputs['removed_range'][1])}).",
        f"- Densitet: {fmt(density, 1)} kN/m³ ({fmt(density / G * 1000)} kg/m³), fra `egenvekt_ifc.json`.",
        f"- Regnearket: {fmt(len(sheet))} rader. Ikke tømmerstokker (bord, planker, dører, betong o.l.) og uklare: {sum(excluded.values())} rader ({', '.join(f'{k} {n}' for k, n in excluded.most_common())}).",
        f"- Rader der kommentaren fra gjennomgangen sier stolpe eller konstruksjon, og prosjektets anslag er O eller K: {sum(overrides.values())}. De er regnet som kandidater til bærende ombruk.",
    ]
    return "\n".join(items)


def replace_block(text, name, content):
    pat = re.compile(rf"(<!-- BEGIN:{name} -->\r?\n).*?(<!-- END:{name} -->)", re.DOTALL)
    if not pat.search(text):
        sys.exit(f"{OUT_MD}: marker {name} is missing")
    return pat.sub(lambda m: m.group(1) + content + "\n" + m.group(2), text)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-md", action="store_true", help="only write the CSV, leave stokker.md alone")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    sheet = load_sheet()
    logs = load_cellar_logs(sheet)
    cellar_rows, median_d = build_cellar(logs)
    write_csv(cellar_rows)

    ifc_table = parse_ifc_table()
    vol, cnt, walls, sill = ifc_volumes()
    inputs = ifc_inputs()
    density = inputs["density_kN_m3"]
    survey = parse_survey_2023()
    lines = build_lines(ifc_table, vol, cnt, walls, sill, inputs, survey, cellar_rows)
    counts, overrides, categories, excluded = sheet_shares(sheet)
    alloc = allocate(lines, counts, cellar_rows)

    blocks = {
        "kjeller_klasser": table_cellar(cellar_rows, density, median_d),
        "kjeller_grupper": table_cellar_groups(cellar_rows),
        "bygg_elementer": table_elements(lines, density),
        "etasjer_3_5": table_upper(lines, density),
        "bygg_andeler": table_shares(lines, counts, overrides),
        "bygg_tilstand": table_condition(lines, counts),
        "bygg_klasser": table_by_class(lines, alloc, density),
        "kartlegging_2023": table_survey_2023(survey),
        "tall": facts(lines, ifc_table, vol, inputs, cellar_rows, median_d, sheet, categories, excluded, overrides, density, survey),
    }
    if not args.no_md:
        if not OUT_MD.exists():
            sys.exit(f"{OUT_MD} is missing; run with --no-md or write the text with the markers first")
        text = OUT_MD.read_text(encoding="utf-8")
        for name, content in blocks.items():
            text = replace_block(text, name, content)
        OUT_MD.write_text(text, encoding="utf-8")
    print(f"{OUT_CSV}: {len(cellar_rows)} rows")
    for cls in CLASSES:
        print(f"  {cls}: {sum(1 for r in cellar_rows if r['klasse'] == cls)}")
    print("sheet categories:", dict(categories))
    print("rows per line:", {k: sum(c.values()) for k, c in counts.items()})
    if args.no_md:
        for name, content in blocks.items():
            print(f"\n## {name}\n{content}")


if __name__ == "__main__":
    main()
