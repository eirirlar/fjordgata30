# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "pillow-heif"]
# ///
"""
Photos of timber logs (stokker) for the reuse classification (TASKS: overview of the log photos).

Three steps:
  candidates  list the photos the image pipeline tagged as logs (RAM tags in data/scores_ram.csv) from a date on,
              with the original file and its Drive id, and write contact sheets for the visual review
  crop        crop each log from the full-resolution original, per box in prosjektering/ombruk/stokker.json,
              to temp/stokker_crop/<nr>_<original name>_<n>.jpg
  csv         write prosjektering/ombruk/stokker_bilder.csv from stokker.json: Drive links to the crop and the
              original, the project's estimate, and empty columns for Kristian and Ole Morten

The originals are read from the local Drive mirror of the image pipeline (temp/bilder/extracted/), never from the
downscaled copies in temp/bilder/processed/. The Drive ids of the crops are added to stokker.json (crop_drive_id)
after the crops have been uploaded by hand.

Photos removed from Drive (see removals.py): csv leaves out the rows of a photo whose processed name the pipeline
has retired, but keeps the entry in stokker.json with a note ("fjernet"), so answers are not lost. An entry whose
original was removed while an identical copy is kept (same processed name) is linked to that copy instead.

Usage (from the project root):
    uv run scripts/stokker_bilder.py candidates [--from 2026-10-01] [--all-timber] [--newest-first] [--no-sheets]
    uv run scripts/stokker_bilder.py crop
    uv run scripts/stokker_bilder.py csv
    uv run scripts/stokker_bilder.py duplicates
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as cfg  # noqa: E402
import removals  # noqa: E402

BILDER = cfg.BILDER_DIR
PROCESSED = cfg.PROCESSED_DIR
RAM = cfg.DATA_DIR / "scores_ram.csv"
DATA = Path("prosjektering/ombruk/stokker.json")
OUT_CSV = Path("prosjektering/ombruk/stokker_bilder.csv")
WORK = Path("temp/stokker")
CROP_DIR = Path("temp/stokker_crop")
LOG_TAGS = {"log", "tree trunk", "stump", "timber", "firewood"}
TIMBER_TAGS = LOG_TAGS | {"beam", "lumber", "plank", "wood", "wooden", "board"}
PEOPLE = ("prosjekt", "kristian", "ole_morten")
MARGIN = 0.04  # extra margin around a crop box, as a fraction of the box size


def drive_url(file_id: str | None) -> str:
    return f"https://drive.google.com/file/d/{file_id}/view" if file_id else ""


def originals() -> dict[str, dict]:
    """processed name -> {path (relative to temp/bilder), drive_id}. Built from the pipeline's registers.
    Files removed from Drive are no longer in the fetch log, so the link goes to a copy that is kept."""
    hashes = json.loads((PROCESSED / ".source_hashes.json").read_text(encoding="utf-8"))
    by_hash = hashes["by_hash"]
    sync = json.loads((BILDER / ".drive_sync.json").read_text(encoding="utf-8"))
    ids = {f["path"]: fid for folder in sync["folders"].values() for fid, f in folder["files"].items()}
    out: dict[str, dict] = {}
    for path, (_size, _mtime, sha, *_rest) in hashes["by_path"].items():
        name = by_hash.get(sha)
        if name and (name not in out or (out[name]["drive_id"] is None and path in ids)):
            out[name] = {"path": path, "drive_id": ids.get(path)}
    return out


def open_original(rel: str):
    from PIL import Image, ImageOps
    from pillow_heif import register_heif_opener
    register_heif_opener()
    return ImageOps.exif_transpose(Image.open(BILDER / rel)).convert("RGB")


def cmd_candidates(args) -> int:
    from PIL import Image, ImageDraw, ImageOps
    tags = defaultdict(set)
    with RAM.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            tags[r["filnavn"]].add(r["tag"])
    start = args.from_date.replace("-", "")
    wanted = TIMBER_TAGS if args.all_timber else LOG_TAGS
    names = sorted(n for n, t in tags.items() if t & wanted and n[:8] >= start)
    dated = [n for n in names if n[:8].isdigit()]
    undated = [n for n in names if not n[:8].isdigit()]   # no date found: always last
    names = (dated[::-1] if args.newest_first else dated) + undated
    orig = originals()
    WORK.mkdir(parents=True, exist_ok=True)
    with (WORK / "kandidater.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nr", "processed", "original", "drive_id", "ruler"])
        for i, n in enumerate(names, 1):
            o = orig.get(n, {})
            w.writerow([i, n, o.get("path", ""), o.get("drive_id") or "", int("ruler" in tags[n])])
    per, cols, tw, th = 20, 5, 360, 360
    for k in range(0, 0 if args.no_sheets else len(names), per):
        batch = names[k:k + per]
        sheet = Image.new("RGB", (cols * tw, ((len(batch) + cols - 1) // cols) * (th + 20)), "white")
        d = ImageDraw.Draw(sheet)
        for i, n in enumerate(batch):
            im = ImageOps.exif_transpose(Image.open(PROCESSED / n))
            im.thumbnail((tw - 4, th - 4))
            x, y = (i % cols) * tw, (i // cols) * (th + 20)
            sheet.paste(im, (x + 2, y + 2))
            d.text((x + 4, y + th + 2), f"{k + i + 1}  {n[:-4]}", fill="red")
        sheet.save(WORK / f"kontakt_{k // per:02d}.jpg", quality=75)
    missing = sum(1 for n in names if not orig.get(n, {}).get("drive_id"))
    print(f"{len(names)} candidates from {args.from_date}; {missing} without Drive id; sheets in {WORK}")
    return 0


def open_processed(name: str):
    from PIL import Image, ImageOps
    return ImageOps.exif_transpose(Image.open(PROCESSED / name)).convert("RGB")


def load_data() -> list[dict]:
    return json.loads(DATA.read_text(encoding="utf-8"))["stokker"]


def crop_name(entry: dict) -> str:
    # the review number goes first: different photos can share a file name in different folders
    return f"{entry['nr']:04d}_{Path(entry['original'] or entry['processed']).stem}_{entry['n']}.jpg"


def cmd_crop(args) -> int:
    CROP_DIR.mkdir(parents=True, exist_ok=True)
    cache: dict[str, object] = {}
    for e in load_data():
        if (CROP_DIR / crop_name(e)).exists() and not args.force:
            continue
        key = e["original"] or e["processed"]
        if key not in cache:
            # no original in the pipeline's register: fall back to the processed (downscaled) copy
            cache = {key: open_original(e["original"]) if e["original"] else open_processed(e["processed"])}
        im = cache[key]
        x, y, w, h = e["boks"]          # fractions of the image width and height
        W, H = im.size
        mx, my = w * MARGIN, h * MARGIN
        box = (max(0, int((x - mx) * W)), max(0, int((y - my) * H)),
               min(W, int((x + w + mx) * W)), min(H, int((y + h + my) * H)))
        im.crop(box).save(CROP_DIR / crop_name(e), quality=90)
    print(f"crops in {CROP_DIR}: {len(list(CROP_DIR.glob('*.jpg')))}")
    return 0


def photo_date(processed: str) -> str:
    """Date and time from the pipeline's file name (EXIF, or Drive upload time when EXIF is missing)."""
    n = processed[:15]
    if len(n) == 15 and n[:8].isdigit() and n[9:].isdigit():
        return f"{n[:4]}-{n[4:6]}-{n[6:8]} {n[9:11]}:{n[11:13]}"
    return ""


def retired_names() -> set[str]:
    reg = PROCESSED / ".source_hashes.json"
    return set(json.loads(reg.read_text(encoding="utf-8")).get("retired", {})) if reg.exists() else set()


def mark_removed(data: dict) -> tuple[int, int]:
    """Note removed photos in stokker.json and relink entries to a kept copy. Returns (removed, relinked)."""
    retired, gone_ids = retired_names(), removals.removed_drive_ids()
    orig = originals() if gone_ids else {}
    removed = relinked = 0
    for e in data["stokker"]:
        if e.get("processed") in retired:
            if "fjernet" not in e:
                e["fjernet"] = f"{removals.today()}: bildet er fjernet fra Drive; raden er tatt ut av stokker_bilder.csv"
            removed += 1
        elif e.get("original_drive_id") in gone_ids and orig.get(e.get("processed"), {}).get("drive_id"):
            o = orig[e["processed"]]
            e["original"], e["original_drive_id"] = o["path"], o["drive_id"]
            relinked += 1
    return removed, relinked


def cmd_csv(args) -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    before = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    removed, relinked = mark_removed(data)
    after = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    if after != before:
        DATA.write_text(after, encoding="utf-8")
        print(f"{DATA}: {removed} entries noted as removed, {relinked} linked to a kept copy")
    rows = []
    for e in data["stokker"]:
        if "fjernet" in e:
            continue
        local = (CROP_DIR / crop_name(e)).resolve().as_uri()  # temporary link until the crop is on Drive
        r = {"crop_drive": drive_url(e.get("crop_drive_id")) or local, "original_drive": drive_url(e.get("original_drive_id")),
             "dato": photo_date(e.get("processed", ""))}
        for p in PEOPLE:
            src = e if p == "prosjekt" else {}
            r[f"demonteres_{p}"] = src.get("demonteres", "")
            r[f"diameter_cm_{p}"] = src.get("diameter_cm", "")
            r[f"lengde_cm_{p}"] = src.get("lengde_cm", "")
            r[f"ombruk_{p}"] = src.get("ombruk", "")
            r[f"kommentar_{p}"] = src.get("kommentar", "")
        rows.append(r)
    with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {OUT_CSV} ({len(rows)} rows)")
    return 0


def cmd_duplicates(args) -> int:
    """Duplicate photos on Drive: identical files (same md5) and photos taken at the same second (burst/HDR copies).
    Writes prosjektering/ombruk/dubletter.csv: one row per file in a group, with a suggestion of which one to keep.
    Files removed from Drive are not in the fetch log and are left out."""
    sync = json.loads((BILDER / ".drive_sync.json").read_text(encoding="utf-8"))
    files = {fid: f for folder in sync["folders"].values() for fid, f in folder["files"].items()}
    orig = originals()
    by_path = {o["path"]: n for n, o in orig.items()}
    groups = defaultdict(list)
    for fid, f in files.items():
        if f.get("md5"):
            groups[("identisk innhold (md5)", f["md5"])].append(fid)
    for fid, f in files.items():
        name = by_path.get(f["path"], "")
        if name[:8].isdigit():
            groups[("samme tidspunkt", name[:15])].append(fid)
    rows = []
    for (kind, key), fids in sorted(groups.items(), key=lambda kv: kv[0][1]):
        if len(set(fids)) < 2:
            continue
        fids = sorted(set(fids), key=lambda i: (files[i]["path"].split("/")[-1].startswith("Kopi av"), files[i].get("createdTime", "")))
        for i, fid in enumerate(fids):
            f = files[fid]
            rows.append({"gruppe": f"{kind}: {key}", "behold": "ja" if i == 0 else "slett?",
                         "drive": drive_url(fid), "fil": f["path"].split("/", 2)[-1], "lastet_opp": f.get("createdTime", "")[:16].replace("T", " "),
                         "bildebehandling": by_path.get(f["path"], "")})
    out = DATA.with_name("dubletter.csv")
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["gruppe", "behold", "drive", "fil", "lastet_opp", "bildebehandling"])
        w.writeheader(); w.writerows(rows)
    print(f"wrote {out} ({len(rows)} rows)")
    return 0


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("candidates")
    c.add_argument("--from", dest="from_date", default="0000-00-00", help="first date (YYYY-MM-DD), default all")
    c.add_argument("--all-timber", action="store_true", help="also beams, lumber, planks and wood, not only logs")
    c.add_argument("--newest-first", action="store_true", help="sort newest first")
    c.add_argument("--no-sheets", action="store_true", help="do not write contact sheets")
    cr = sub.add_parser("crop")
    cr.add_argument("--force", action="store_true", help="crop again even if the file exists (after a box is changed)")
    sub.add_parser("csv")
    sub.add_parser("duplicates")
    args = ap.parse_args(argv)
    return {"candidates": cmd_candidates, "crop": cmd_crop, "csv": cmd_csv, "duplicates": cmd_duplicates}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
