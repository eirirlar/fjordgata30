# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Pick candidate images per NS 3451 code for the reuse spreadsheet (T220.23).

Reads the three image registers (timber register, avfall/bilder.csv,
data/scores_ram.csv), the quality scores (data/scores_total.csv) and the
mapping table prosjektering/ombruk/ombruksregneark_ns3451_kobling.csv.
Writes one row per candidate image. Uses local files only (no Drive access).

Usage:
    uv run scripts/ombruk_regneark_kandidater.py [--out FILE] [--limit N]
        [--counts-out FILE] [--code CODE ...]
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIMBER_CSV = "prosjektering/ombruk/stokker_bilder_drive_2026-12-20.csv"
TIMBER_JSON = "prosjektering/ombruk/stokker.json"
WASTE_CSV = "prosjektering/ombruk/avfall/bilder.csv"
RAM_CSV = "data/scores_ram.csv"
SCORES_CSV = "data/scores_total.csv"
MAPPING_CSV = "prosjektering/ombruk/ombruksregneark_ns3451_kobling.csv"
IMAGE_REGISTER = "data/image_register.json"
DRIVE_SYNC = "temp/bilder/.drive_sync.json"
PROCESSED_DIR = "temp/bilder/processed"
CROP_DIR = "temp/stokker_crop"
DRIVE_FILE_URL = "https://drive.google.com/file/d/{}/view"

# Element type rules for the timber register. The register has no element type
# column, so the type is derived from the first sentence of kommentar_prosjekt.
# Order matters: the first rule that matches wins.
TIMBER_RULES = [
    ("bordport", r"bordport|\bport\b"),
    ("laftvegg", r"laft"),
    ("bindingsverk", r"bindingsverk"),
    ("takbjelke/ås", r"takbjelke|rundås|\bås\b|åser|taksperre|sperre"),
    ("gulvbjelke", r"gulvbjelke"),
    ("drager", r"drager"),
    ("skråstag", r"skråstag|\bstag\b"),
    ("bjelkeende", r"bjelkeend"),
    ("bjelke", r"bjelke"),
    ("stolpe", r"stolpe|søyle"),
    ("påle", r"påle|pæl"),
    ("bord/planke", r"gulvbord|planke|plank|\bbord\b"),
    ("haug/stabel", r"\bhaug\b|stabel|rad med"),
    ("stokk", r"stokk|tømmer"),
]
FLOOR_RULES = [
    ("kjeller", r"kjeller"),
    ("loft", r"\bloft"),
    ("underetasje", r"underetasje|\bu1\b"),
]


def timber_element_type(comment):
    """Element type from the first sentence of the project comment."""
    first = comment.split(".")[0].lower()
    for name, pattern in TIMBER_RULES:
        if re.search(pattern, first):
            return name
    return "annet"


def timber_floor(comment):
    """Floor or place from the first mention in the whole comment."""
    low = comment.lower()
    best = None
    for name, pattern in FLOOR_RULES:
        m = re.search(pattern, low)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), name)
    m = re.search(r"(\d)\.\s?(etasje|etg)", low)
    if m and (best is None or m.start() < best[0]):
        best = (m.start(), f"{m.group(1)}. etasje")
    return best[1] if best else "ikke oppgitt"


SOURCE_PREFIX = {"inventar.md": "INV", "stokker.md": "STK", "etasje_3_5.md": "E35", "strategi.md": "ST"}
EXTRA_NAMES = {  # HRP code list names for codes without a mapping row
    "251": "Frittbærende dekker", "264": "Takoppbygg", "265": "Gesimser, takrenner og nedløp",
    "332": "Installasjon for brannslokking med sprinkler", "799": "Andre utendørs anlegg",
}
ROWS_MD = "prosjektering/ombruk/ombruksregneark_kladd.md"


def load_rows(path):
    """Row list from the draft: row id -> (code, {(prefix, line)})."""
    rows = {}
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        return rows
    with open(full, encoding="utf-8") as f:
        for line in f:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 5 and re.fullmatch(r"\d{3}-\d{2}", cells[0]):
                refs = {(m.group(1), m.group(2)) for m in re.finditer(r"([A-Z0-9]+):(\d+)", cells[4])}
                rows[cells[0]] = (cells[1].split()[0], refs)
    return rows


def read_csv(path):
    with open(os.path.join(ROOT, path), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def read_json(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)


def local_path(rel):
    return rel if os.path.exists(os.path.join(ROOT, rel)) else ""


def load_drive_ids():
    """processed name -> Drive ID of the original, via md5 (register + sync log)."""
    ids = {}
    try:
        reg = read_json(IMAGE_REGISTER)["images"]
        sync = read_json(DRIVE_SYNC)["folders"]
    except OSError:
        return ids
    by_md5 = {}
    for folder in sync.values():
        for fid, meta in folder["files"].items():
            by_md5.setdefault(meta["md5"], fid)
    for meta in reg.values():
        if meta.get("md5") in by_md5:
            ids[meta["name"]] = by_md5[meta["md5"]]
    return ids


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="temp/t220_23/kandidater.csv")
    ap.add_argument("--limit", type=int, default=10, help="max candidates per code")
    ap.add_argument("--counts-out", default="", help="also write the count table (markdown) here")
    ap.add_argument("--codes", default="", help="comma separated NS 3451 codes; default: all codes in the mapping")
    ap.add_argument("--rows-file", default=ROWS_MD, help="markdown with the row list (part 6); empty to skip row hints")
    ap.add_argument("--row-images", default="temp/t220_23/rader_raa.csv",
                    help="CSV with image_refs per source row; skipped when the file is missing")
    ap.add_argument("--row-max", type=int, default=4, help="max images per row before filling from tags")
    args = ap.parse_args()

    mapping = [r for r in read_csv(MAPPING_CSV) if r["ns3451_code"]]
    if args.codes:
        mapping = [r for r in mapping if r["ns3451_code"] in args.codes.split(",")]
    by_source = defaultdict(lambda: defaultdict(list))  # source -> value -> [mapping rows]
    for r in mapping:
        by_source[r["source"]][r["value"]].append(r)

    scores = {r["filnavn"]: float(r["total"]) for r in read_csv(SCORES_CSV) if r["total"]}
    drive_ids = load_drive_ids()

    # Quality tier: 0 = marked good (avfall) or has an assessment (timber register).
    waste = read_csv(WASTE_CSV)
    good = {r["fil"] for r in waste if r["egnet_illustrasjon"] in ("ja", "valgt")}
    chosen = {r["fil"] for r in waste if r["egnet_illustrasjon"] == "valgt"}

    timber = read_csv(TIMBER_CSV)
    stokker = read_json(TIMBER_JSON)["stokker"]
    crop_info = {}
    for e in stokker:
        if e.get("crop_drive_id"):
            stem = os.path.splitext(os.path.basename(e["original"]))[0]
            crop_info[e["crop_drive_id"]] = (
                f"{CROP_DIR}/{e['nr']:04d}_{stem}_{e['n']}.jpg",
                e.get("processed", ""),
            )
    timber_parents = set()

    cands = defaultdict(dict)  # code -> dedup key -> candidate dict

    def add(code, name, key, cand):
        cand.update(ns3451_code=code, ns3451_name=name)
        old = cands[code].get(key)
        if old is None:
            cands[code][key] = cand
        else:  # same image under same code: keep the best, list all matches
            old["matched_on"] = ";".join(dict.fromkeys(old["matched_on"].split(";") + cand["matched_on"].split(";")))
            if cand["_sort"] < old["_sort"]:
                keep = old["matched_on"]
                old.update(cand)
                old["matched_on"] = keep

    # 1. timber register
    for row in timber:
        et = timber_element_type(row["kommentar_prosjekt"])
        crop_id = row["crop_drive"].rstrip("/").split("/d/")[-1].split("/")[0]
        path, parent = crop_info.get(crop_id, ("", ""))
        if parent:
            timber_parents.add(parent)
        has_assessment = bool(row["demonteres_ole_morten"] or row["demonteres_prosjekt"])
        score = scores.get(parent, 0.0)
        for m in by_source["tommerregister"].get(et, []):
            add(m["ns3451_code"], m["ns3451_name"], ("crop", crop_id), {
                "register": "tommerregister",
                "image_id": os.path.basename(path) if path else crop_id,
                "local_path": local_path(path) if path else "",
                "drive": row["crop_drive"],
                "drive_original": row["original_drive"],
                "matched_on": f"tommerregister:{et}",
                "tier": 0 if has_assessment else 1,
                "quality": score,
                "_sort": (0 if has_assessment else 1, -score, path),
            })

    # 2. avfall/bilder.csv (theme)
    for row in waste:
        for theme in [t for t in row["tema"].split(";") if t]:
            for m in by_source["avfall_tema"].get(theme, []):
                tier = 0 if row["fil"] in good else 1
                score = scores.get(row["fil"], 0.0)
                add(m["ns3451_code"], m["ns3451_name"], ("img", row["fil"]), {
                    "register": "avfall",
                    "image_id": row["fil"],
                    "local_path": local_path(f"{PROCESSED_DIR}/{row['fil']}"),
                    "drive": row["drive_lenke"],
                    "drive_original": "",
                    "matched_on": f"avfall_tema:{theme}",
                    "tier": tier,
                    "quality": score,
                    "_sort": (tier, -score, row["fil"]),
                })

    # 3. scores_ram.csv (tags)
    for row in read_csv(RAM_CSV):
        for m in by_source["ram_tag"].get(row["tag"], []):
            name = row["filnavn"]
            tier = 0 if name in good or name in timber_parents else 1
            score = scores.get(name, 0.0)
            fid = drive_ids.get(name, "")
            add(m["ns3451_code"], m["ns3451_name"], ("img", name), {
                "register": "ram",
                "image_id": name,
                "local_path": local_path(f"{PROCESSED_DIR}/{name}"),
                "drive": DRIVE_FILE_URL.format(fid) if fid else "",
                "drive_original": "",
                "matched_on": f"ram_tag:{row['tag']}",
                "tier": tier,
                "quality": score,
                "_sort": (tier, -score, name),
            })

    # Images the source files tie to a row of the row list (optional).
    row_cands = defaultdict(lambda: defaultdict(list))  # code -> row id -> [cand]
    row_info = load_rows(args.rows_file) if args.rows_file else {}
    if row_info and args.row_images and os.path.exists(os.path.join(ROOT, args.row_images)):
        stems = defaultdict(list)  # original stem -> crop paths
        for e in stokker:
            if e.get("crop_drive_id") and e["crop_drive_id"] in crop_info:
                m = re.match(r"IMG_\d+|[^_.]+", os.path.basename(e["original"]))
                if not m:
                    continue
                stem = m.group(0)
                stems[stem].append(e["crop_drive_id"])
        crop_row = {c: r for r, c in zip(timber, [r["crop_drive"].rstrip("/").split("/d/")[-1].split("/")[0] for r in timber])}
        for raw in read_csv(args.row_images):
            prefix = SOURCE_PREFIX.get(os.path.basename(raw["source_file"]))
            key = (prefix, raw["source_line"])
            row_ids = [rid for rid, (code, refs) in row_info.items() if key in refs]
            for ref in [x.strip() for x in raw["image_refs"].split(";") if x.strip()]:
                found = []  # (key, register, image_id, path, drive, drive_original, score)
                if re.fullmatch(r"\d{8}_\d{6}(_\d+)?", ref):
                    name = ref + ".jpg"
                    fid = drive_ids.get(name, "")
                    found.append((("img", name), "ram", name, f"{PROCESSED_DIR}/{name}",
                                  DRIVE_FILE_URL.format(fid) if fid else "", "", scores.get(name, 0.0)))
                elif ref in stems:
                    for cid in stems[ref]:
                        path, parent = crop_info[cid]
                        trow = crop_row.get(cid, {})
                        found.append((("crop", cid), "tommerregister", os.path.basename(path), path,
                                      trow.get("crop_drive", ""), trow.get("original_drive", ""), scores.get(parent, 0.0)))
                for k, reg, iid, path, drive, orig, score in found:
                    if not local_path(path):
                        continue
                    for rid in row_ids:
                        code = row_info[rid][0]
                        row_cands[code][rid].append({
                            "_key": k, "register": reg, "image_id": iid, "local_path": path, "drive": drive,
                            "drive_original": orig, "matched_on": f"rad:{rid}", "row_hint": rid,
                            "tier": 0, "quality": score, "ns3451_code": code})

    wanted = sorted(set(args.codes.split(",")) if args.codes else set(cands) | set(row_cands))
    names = dict(EXTRA_NAMES)
    names.update({r["ns3451_code"]: r["ns3451_name"] for r in read_csv(MAPPING_CSV) if r["ns3451_code"]})
    fields = ["ns3451_code", "ns3451_name", "register", "image_id", "local_path",
              "drive", "drive_original", "matched_on", "row_hint", "rank", "tier", "quality"]
    out_path = os.path.join(ROOT, args.out)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    counts = {}
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fields, extrasaction="ignore")
        w.writeheader()
        for code in wanted:
            # local images only; chosen avfall images first within tier 0
            ranked = sorted((c for c in cands.get(code, {}).values() if c["local_path"]),
                            key=lambda c: (c["_sort"][0], 0 if c["image_id"] in chosen else 1) + c["_sort"][1:])
            for c in ranked:
                c["_key"] = next(k for k, v in cands[code].items() if v is c)
            # 1. row images, round robin over the rows, best ranked first, max row_max per row
            lists = {rid: sorted(lst, key=lambda c: -c["quality"]) for rid, lst in sorted(row_cands.get(code, {}).items())}
            top, seen, taken = [], set(), Counter()
            progress = True
            while progress and len(top) < args.limit:
                progress = False
                for rid, lst in lists.items():
                    if len(top) >= args.limit:
                        break
                    if taken[rid] >= args.row_max:
                        continue
                    while lst and lst[0]["_key"] in seen:
                        lst.pop(0)
                    if lst:
                        c = lst.pop(0)
                        seen.add(c["_key"]); taken[rid] += 1; top.append(c); progress = True
            from_rows = len(top)
            row_total = len({c["_key"] for lst in row_cands.get(code, {}).values() for c in lst})
            # 2. fill up from tags, themes and element types
            for c in ranked:
                if len(top) >= args.limit:
                    break
                if c["_key"] not in seen:
                    seen.add(c["_key"]); c.setdefault("row_hint", ""); top.append(c)
            for i, c in enumerate(top, 1):
                c["rank"] = i
                c["ns3451_name"] = names.get(code, "")
                c["quality"] = f"{c['quality']:.2f}" if c["quality"] else ""
                w.writerow(c)
            all_keys = {c["_key"] for c in ranked} | {c["_key"] for lst in row_cands.get(code, {}).values() for c in lst}
            counts[code] = (names.get(code, ""), len(all_keys), len(top), from_rows, row_total)

    lines = ["| Kode | Navn | I alt (lokale) | Etter tak | Fra rad (etter tak) | Rad-bilder i alt |",
             "|---|---|---|---|---|---|"]
    for code, (name, tot, cap, fr, rt) in sorted(counts.items()):
        lines.append(f"| {code} | {name} | {tot} | {cap} | {fr} | {rt} |")
    lines.append("| Sum | | " + " | ".join(str(sum(c[i] for c in counts.values())) for i in range(1, 5)) + " |")
    table = "\n".join(lines)
    print(table)
    print(f"\nWrote {args.out} ({sum(c[2] for c in counts.values())} rows, limit {args.limit} per code)", file=sys.stderr)
    if args.counts_out:
        with open(os.path.join(ROOT, args.counts_out), "w", encoding="utf-8") as f:
            f.write(table + "\n")


if __name__ == "__main__":
    main()
