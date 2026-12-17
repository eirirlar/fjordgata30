#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""
Bildeprosessering for Fjordgata 30.

Pakker ut .zip-arkiver fra <bilder_dir>/ til <bilder_dir>/extracted/, tar med
bilder hentet fra Google Drive (extracted/bilder<N>/, se fetch_images.py),
konverterer til JPEG med ~500kB målstørrelse, og lagrer med dato-basert
filnavn (YYYYMMDD_HHMMSS.jpg) i <bilder_dir>/processed/. bilder_dir står i
config.json (standard temp/bilder).

Navngiving er stabil mellom kjøringer: processed/.source_hashes.json kobler
sjekksummen (SHA256) til hver original med filnavnet i processed/. En original
som er behandlet før, hoppes over. Et nytt bilde med samme sekund som et
eksisterende får neste ledige løpenummer (_001, _002), og et nytt bilde uten
dato får neste ledige UNPARSABLE_DATE-nummer. Eksisterende navn gis aldri til
et annet bilde. Kjente begrensninger: et gammelt bilde der originalen ikke
lenger ligger i extracted/, og som lastes ned på nytt, kan bli dobbelt hvis det
har løpenummer eller mangler dato.

Når en original er borte fra extracted/ (fetch_images.py har flyttet den til
removed/ fordi den er fjernet fra Drive), og ingen annen original har samme
sjekksum, pensjoneres navnet: bildet i processed/ flyttes til
removed/<dato>/processed/, navnet står under "retired" i registeret og gis aldri
til et annet bilde. Kommer originalen tilbake (samme sjekksum), får den samme navn
igjen. Et nytt bilde fra samme sekund får neste løpenummer, også når det er samme
motiv i en annen oppløsning: bildene sammenlignes bare på sjekksum, aldri på likhet,
fordi serie- og HDR-bilder også er tatt i samme sekund. Forsvinner
mer enn 50 bilder eller 10 % på en gang, stopper scriptet uten --confirm-removals.
--retire-local-copies flytter lokale originaler (zip-arkiv og løse filer) som også
ligger på Drive, til removed/, så Drive blir eneste kilde.

Kjøres fra prosjektmappen (uv lager eget miljø med Pillow):
    uv run scripts/process_images.py [--dry-run] [--verbose] [--rescan]
                                     [--retire-local-copies] [--confirm-removals]
--verbose viser én SKIP-linje per original som er behandlet før.
--rescan sjekker størrelse og endringstid for alle originalene, ikke bare de nye.

En original som står i sjekksum-registeret, brukes uten å se på filen. Unntak:
hentingsloggen fra Drive har ny md5 for filen, registeret mangler md5 for en fil
fra Drive, et zip-arkiv ble pakket ut på nytt, eller --rescan. Da sjekkes størrelse
og endringstid, og filen leses på nytt bare hvis de er endret. Dato leses bare for
originaler som ikke er kjent fra før.
ImageMagick må være installert (magick på Windows, convert på Linux).
"""

import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

try:
    from PIL import Image
    from PIL.ExifTags import TAGS
except ImportError:
    print("FEIL: Pillow er ikke installert. Se docs/oppsett.md.")
    sys.exit(1)

import config as _cfg
import removals
import scoring_state
BILDER_DIR    = _cfg.BILDER_DIR
EXTRACTED_DIR = _cfg.EXTRACTED_DIR
PROCESSED_DIR = _cfg.PROCESSED_DIR

IMAGE_SUFFIXES = _cfg.IMAGE_SUFFIXES
JPEG_QUALITY = 85
TARGET_BYTES = 500 * 1024
HASH_CACHE   = EXTRACTED_DIR / ".zip_hashes.json"
SOURCE_HASHES = PROCESSED_DIR / ".source_hashes.json"
UNPARSABLE   = re.compile(r"^UNPARSABLE_DATE_(\d+)\.jpg$")
# On Windows, "convert" is a system tool (FAT→NTFS); ImageMagick 7 is "magick".
IMAGEMAGICK  = ["magick"] if shutil.which("magick") else ["convert"]


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_hash_cache() -> dict[str, str]:
    if HASH_CACHE.exists():
        return json.loads(HASH_CACHE.read_text(encoding="utf-8"))
    return {}


def _save_hash_cache(cache: dict[str, str]) -> None:
    HASH_CACHE.write_text(json.dumps(cache, indent=2), encoding="utf-8")


def extract_zips() -> tuple[dict[Path, datetime], bool]:
    """
    Pakker ut alle zip-filer til EXTRACTED_DIR.
    Hopper over arkiver med uendret SHA256 (cachet i .zip_hashes.json).
    Returnerer et oppslagsverk filbane → dato fra zip-metadata (ZipInfo.date_time).
    """
    zip_dates: dict[Path, datetime] = {}
    zips = list(BILDER_DIR.glob("*.zip"))
    if not zips:
        print("  Ingen .zip-filer funnet.")
        return zip_dates, False
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    cache = _load_hash_cache()
    cache_updated = False

    for zf in zips:
        current_hash = _sha256(zf)
        with zipfile.ZipFile(zf, "r") as z:
            infos = z.infolist()
            if cache.get(zf.name) == current_hash:
                print(f"  SKIP  {zf.name}  (uendret)")
            else:
                print(f"  Pakker ut: {zf.name}")
                for info in infos:
                    z.extract(info, EXTRACTED_DIR)
                cache[zf.name] = current_hash
                cache_updated = True
            for info in infos:
                if info.date_time and info.date_time[0] > 1980:
                    zip_dates[EXTRACTED_DIR / info.filename] = datetime(*info.date_time)

    if cache_updated:
        _save_hash_cache(cache)
    print(f"  {len(zips)} arkiv(er) behandlet.")
    return zip_dates, cache_updated


def collect_images() -> list[Path]:
    images = []
    for root, _dirs, files in os.walk(EXTRACTED_DIR):
        for fname in files:
            if Path(fname).suffix.lower() in IMAGE_SUFFIXES:
                images.append(Path(root) / fname)
    return images


def get_exif_datetime(path: Path) -> datetime | None:
    try:
        img = Image.open(path)
        exif_data = img._getexif()
        if not exif_data:
            return None
        for tag_id, value in exif_data.items():
            if TAGS.get(tag_id) == "DateTimeOriginal":
                return datetime.strptime(value, "%Y:%m:%d %H:%M:%S")
        return None
    except Exception:
        return None


def get_exif_datetime_magick(path: Path) -> datetime | None:
    """EXIF DateTimeOriginal via ImageMagick, for formats Pillow cannot read (HEIC, RAW)."""
    try:
        identify = ["magick", "identify"] if IMAGEMAGICK == ["magick"] else ["identify"]
        result = subprocess.run(identify + ["-format", "%[EXIF:DateTimeOriginal]", f"{path}[0]"],
                                capture_output=True, text=True, timeout=60)
        value = result.stdout.strip()
        return datetime.strptime(value, "%Y:%m:%d %H:%M:%S") if value else None
    except Exception:
        return None


def load_drive_dates() -> dict[Path, datetime]:
    """Fallback dates for files fetched from Drive: photo time from Drive, else upload time (local time)."""
    if not _cfg.DRIVE_SYNC_FILE.exists():
        return {}
    log = json.loads(_cfg.DRIVE_SYNC_FILE.read_text(encoding="utf-8"))
    dates: dict[Path, datetime] = {}
    for folder in log.get("folders", {}).values():
        for info in folder.get("files", {}).values():
            dt = None
            if info.get("imageTime"):
                try:
                    dt = datetime.strptime(info["imageTime"], "%Y:%m:%d %H:%M:%S")
                except ValueError:
                    dt = None
            if dt is None and info.get("createdTime"):
                utc = datetime.fromisoformat(info["createdTime"].replace("Z", "+00:00"))
                dt = utc.astimezone().replace(tzinfo=None)
            if dt:
                dates[BILDER_DIR / info["path"]] = dt
    return dates


def get_image_datetime(path: Path, fallback_dates: dict[Path, datetime]) -> datetime | None:
    """Prioritet: EXIF (Pillow, så ImageMagick) → ZipInfo-dato / Drive-dato. None hvis ingen kilde finnes."""
    return get_exif_datetime(path) or get_exif_datetime_magick(path) or fallback_dates.get(path)


REGISTER = _cfg.DATA_DIR / "image_register.json"
REGISTER_ABOUT = ("Navneregisteret for bildene (scripts/process_images.py): sjekksum (SHA256) av hver original "
                  "-> navnet i processed/ og md5 fra Drive. retired = pensjonerte navn (originalen er fjernet fra "
                  "Drive, eller bildet var en kopi uten original av bildet i copy_of); de gis aldri til et annet "
                  "bilde. Ligger i git, så alle får samme navn og score-radene i data/ passer. Redigeres ikke for "
                  "hånd.")


def _load_source_hashes() -> dict | None:
    if SOURCE_HASHES.exists():
        return json.loads(SOURCE_HASHES.read_text(encoding="utf-8"))
    return None


def load_state() -> dict | None:
    """
    The naming state: by_hash (sha256 -> name), md5 (sha256 -> Drive md5) and retired
    from the register in git (data/image_register.json), and by_path (local cache of
    size, mtime and sha256 per original) from processed/.source_hashes.json.

    The first time, the register is built from the local file (which then held all of
    it) and the fetch log. Processed photos without any original get the checksum of
    the processed file itself, so they keep their name if that file is put on Drive;
    when those bytes already have a name, the key is "orphan:<name>" instead.
    Returns None when neither exists (bootstrap).
    """
    local = _load_source_hashes() or {}
    by_path = local.get("by_path", {})
    if REGISTER.exists():
        reg = json.loads(REGISTER.read_text(encoding="utf-8"))
        return {"by_hash": {h: e["name"] for h, e in reg["images"].items()},
                "md5": {h: e["md5"] for h, e in reg["images"].items() if e.get("md5")},
                "retired": reg.get("retired", {}), "by_path": by_path}
    if not local.get("by_hash"):
        return None
    print(f"  Navneregisteret {REGISTER.name} finnes ikke; bygges fra {SOURCE_HASHES.name} og hentingsloggen.")
    drive_md5 = load_drive_md5()
    md5 = {}
    for path, entry in by_path.items():
        m = drive_md5.get(path) or (entry[3] if len(entry) > 3 else None)
        if m:
            md5[entry[2]] = m
    by_hash = dict(local["by_hash"])
    known = set(by_hash.values())
    orphans = sorted(p for p in PROCESSED_DIR.glob("*.jpg") if p.name not in known) if PROCESSED_DIR.exists() else []
    for p in orphans:
        h = _sha256(p)
        # the same bytes may already have a name (an earlier processed copy that was put on
        # Drive as an original); the photo then keeps both names, this one under its own key
        by_hash[h if h not in by_hash else f"orphan:{p.name}"] = p.name
    if orphans:
        print(f"  {len(orphans)} bilder i processed/ uten original er registrert med sjekksummen av den prosesserte fila.")
    return {"by_hash": by_hash, "md5": md5, "retired": local.get("retired", {}), "by_path": by_path}


def save_state(state: dict) -> None:
    """Register (git) and local cache. Sorted, so the same state always gives the same file."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    SOURCE_HASHES.write_text(json.dumps({"by_path": state["by_path"]}, indent=1, ensure_ascii=False),
                             encoding="utf-8")
    images = {h: {"name": n, **({"md5": state["md5"][h]} if state["md5"].get(h) else {})}
              for h, n in sorted(state["by_hash"].items())}
    reg = {"_om": REGISTER_ABOUT, "images": images,
           "retired": {n: state["retired"][n] for n in sorted(state["retired"])}}
    REGISTER.parent.mkdir(parents=True, exist_ok=True)
    tmp = REGISTER.with_suffix(".tmp")
    tmp.write_text(json.dumps(reg, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(REGISTER)


def complete_log_md5() -> set[str] | None:
    """md5 of every file in the fetch log, or None unless every configured Drive folder has a successful fetch."""
    if not _cfg.DRIVE_FOLDERS or not _cfg.DRIVE_SYNC_FILE.exists():
        return None
    log = json.loads(_cfg.DRIVE_SYNC_FILE.read_text(encoding="utf-8"))
    folders = log.get("folders", {})
    if any(not folders.get(f["label"], {}).get("last_sync") for f in _cfg.DRIVE_FOLDERS):
        return None
    return {i["md5"] for f in folders.values() for i in f.get("files", {}).values() if i.get("md5")}


PROGRESS_EVERY = 250


def _progress(label: str, i: int, total: int) -> None:
    if i % PROGRESS_EVERY == 0 or i == total:
        print(f"  {label}: {i}/{total}", flush=True)


def load_drive_md5() -> dict[str, str]:
    """md5Checksum per file fetched from Drive, keyed on the path relative to bilder_dir."""
    if not _cfg.DRIVE_SYNC_FILE.exists():
        return {}
    log = json.loads(_cfg.DRIVE_SYNC_FILE.read_text(encoding="utf-8"))
    return {info["path"]: info["md5"]
            for folder in log.get("folders", {}).values()
            for info in folder.get("files", {}).values() if info.get("md5")}


def _cached_sha256(path: Path, by_path: dict, drive_md5: str | None, trust: bool) -> str:
    """
    SHA256 of an original, from the register when possible.

    by_path[key] = [size, mtime, sha256] plus, for files from Drive, the md5Checksum
    from the fetch log when the checksum was stored.
    With trust, a known original is used without looking at the file: a file from Drive
    only changes when the fetch overwrites it, and then the fetch log has a new md5.
    Otherwise (or with --rescan) size and mtime are checked, and the file is read again
    only if they changed.
    """
    key = path.relative_to(BILDER_DIR).as_posix()
    cached = by_path.get(key)
    if trust and cached and (drive_md5 is None or cached[3:4] == [drive_md5]):
        return cached[2]
    st = path.stat()
    if cached and cached[0] == st.st_size and abs(cached[1] - st.st_mtime) < 1.0:
        h = cached[2]
    else:
        h = _sha256(path)
    by_path[key] = [st.st_size, st.st_mtime, h] + ([drive_md5] if drive_md5 else [])
    return h


def legacy_filename_map(images_sorted: list[Path], dates: dict[Path, datetime | None]) -> dict[Path, str]:
    """Navngivingen fra før sjekksum-registeret: løpenummer telles per original, også for like kopier."""
    used: dict[str, int] = {}
    result: dict[Path, str] = {}
    unparsable = 0
    for path in images_sorted:
        dt = dates[path]
        if dt is None:
            unparsable += 1
            result[path] = f"UNPARSABLE_DATE_{unparsable:03d}.jpg"
        else:
            base = dt.strftime("%Y%m%d_%H%M%S")
            n = used.get(base, 0)
            used[base] = n + 1
            result[path] = f"{base}.jpg" if n == 0 else f"{base}_{n:03d}.jpg"
    return result


def plan_filenames(images: list[Path], fallback_dates: dict[Path, datetime],
                   state: dict, bootstrap: bool, trust: bool = False) -> list[tuple[Path, str, bool]]:
    """
    Tildel destinasjonsfilnavn. Returnerer (original, filnavn, skal_konverteres).

    - Original med kjent sjekksum: samme filnavn som før, konverteres ikke.
    - Med dato: YYYYMMDD_HHMMSS.jpg, ved kollisjon _001, _002 osv. Et navn som
      finnes i processed/ uten å være knyttet til en annen original, overtas
      (samme oppførsel som før sjekksum-registeret fantes).
    - Uten dato: neste ledige UNPARSABLE_DATE-nummer.
    Ved bootstrap (første kjøring uten sjekksum-registeret) brukes først den
    gamle navngivingen over originalene i extracted/ (legacy_filename_map), slik
    at eksisterende filer i processed/ kobles til riktig original.
    Sorteres nyeste først; filer uten dato havner til slutt (som før).
    """
    by_hash: dict[str, str] = state["by_hash"]
    by_path: dict = state["by_path"]
    existing = {p.name for p in PROCESSED_DIR.glob("*.jpg")} if PROCESSED_DIR.exists() else set()
    claimed = set(by_hash.values())
    unparsable_numbers = [int(m.group(1)) for n in existing | claimed if (m := UNPARSABLE.match(n))]
    next_unparsable = max(unparsable_numbers, default=0) + 1

    # Checksums first (cached on size and mtime). Originals with a known checksum
    # keep their name and need no date, so dates are read only for the rest.
    # Known originals never change the state below, so the result is the same as
    # when all originals were processed in date order.
    # With trust, known originals are not looked at (see _cached_sha256).
    drive_md5 = load_drive_md5()
    hashes: dict[Path, str] = {}
    for i, path in enumerate(images, 1):
        m = drive_md5.get(path.relative_to(BILDER_DIR).as_posix())
        hashes[path] = _cached_sha256(path, by_path, m, trust)
        if m:
            state.setdefault("md5", {})[hashes[path]] = m
        _progress("Sjekksum", i, len(images))
    # A known original whose name is missing in processed/ is converted again: it was
    # retired when the original disappeared, and has now come back (same name).
    plan: list[tuple[Path, str, bool]] = []
    returning: set[str] = set()
    for p in images:
        name = by_hash.get(hashes[p])
        if name is not None:
            convert = name not in existing and name not in returning
            if convert:
                returning.add(name)
            plan.append((p, name, convert))
    unknown = [p for p in images if hashes[p] not in by_hash]

    dates: dict[Path, datetime | None] = {}
    for i, path in enumerate(unknown, 1):
        dates[path] = get_image_datetime(path, fallback_dates)
        _progress("Dato for nye originaler", i, len(unknown))
    # Newest first; within the same second the checksum decides, so the numbering does
    # not depend on the order the file system lists the files in.
    images_sorted = sorted(unknown, key=lambda p: (dates[p] or datetime.min, hashes[p]), reverse=True)
    legacy: dict[Path, str] = {}
    if bootstrap:
        # The old naming read EXIF with Pillow only (no HEIC), then the zip date.
        old_dates = {p: get_exif_datetime(p) or fallback_dates.get(p) for p in images}
        legacy = legacy_filename_map(sorted(images, key=lambda p: old_dates[p] or datetime.min, reverse=True),
                                     old_dates)

    for path in images_sorted:
        h = hashes[path]
        if h in by_hash:  # same original seen earlier in this run
            plan.append((path, by_hash[h], False))
            continue
        dt = dates[path]
        name, convert = None, True
        old = legacy.get(path)
        if old and old in existing and old not in claimed:
            name, convert = old, False
        elif dt is None:
            name = f"UNPARSABLE_DATE_{next_unparsable:03d}.jpg"
            next_unparsable += 1
        else:
            base = dt.strftime("%Y%m%d_%H%M%S")
            n = 0
            while True:
                candidate = f"{base}.jpg" if n == 0 else f"{base}_{n:03d}.jpg"
                if candidate not in claimed:
                    name, convert = candidate, candidate not in existing
                    break
                n += 1
        by_hash[h] = name
        claimed.add(name)
        plan.append((path, name, convert))
    return plan

def find_retired(images: list[Path], state: dict, log_md5: set[str] | None) -> tuple[list[str], dict[str, list[str]]]:
    """
    Names whose original is confirmed gone from Drive (see fetch_images.py).

    Returns (stale cache paths, name -> stale paths). A name is retired only when
    - the fetch log is complete (log_md5 is not None: every Drive folder has been fetched),
    - no original with one of its checksums is in extracted/, and
    - every one of its checksums has a known Drive md5, and none of them is in the log.
    A name with a checksum of unknown md5 (a processed photo without any original, a
    local source) is never retired automatically. A name whose original is on Drive but
    not (yet) here, as on a fresh checkout, stays active. Retired names are never given
    to another photo (by_hash keeps them), so an original that comes back gets the same
    name again. Run after plan_filenames, which has registered all current originals.
    """
    by_path, by_hash, md5 = state["by_path"], state["by_hash"], state.get("md5", {})
    current = {p.relative_to(BILDER_DIR).as_posix() for p in images}
    stale = sorted(k for k in by_path if k not in current)
    if log_md5 is None:
        return stale, {}
    local = {by_path[k][2] for k in current if k in by_path}
    shas_of: dict[str, list[str]] = {}
    for h, n in by_hash.items():
        if n not in state.get("retired", {}):
            shas_of.setdefault(n, []).append(h)
    paths_of: dict[str, list[str]] = {}
    for k in stale:
        paths_of.setdefault(by_path[k][2], []).append(k)
    retire: dict[str, list[str]] = {}
    for name, shas in shas_of.items():
        if any(h in local or not md5.get(h) or md5[h] in log_md5 for h in shas):
            continue
        retire[name] = sorted(k for h in shas for k in paths_of.get(h, []))
    return stale, retire


def retire_names(state: dict, stale: list[str], retire: dict[str, list[str]], day: str) -> list[dict]:
    """Drop stale paths from the register and move retired names to quarantine. Returns removal records."""
    records = []
    retired = state.setdefault("retired", {})
    for name, paths in sorted(retire.items()):
        src = PROCESSED_DIR / name
        dst = removals.quarantine(src, f"processed/{name}", day) if src.exists() else None
        sha = min(h for h, n in state["by_hash"].items() if n == name)
        retired[name] = {"date": day, "sha256": sha, "originals": paths}
        records.append({"date": day, "kind": "processed", "name": name, "originals": paths,
                        "quarantine": dst.relative_to(BILDER_DIR).as_posix() if dst else None})
    for k in stale:
        state["by_path"].pop(k, None)
    return records


def local_copies(drive_paths: set[str], drive_md5: set[str]) -> tuple[list[Path], list[Path]]:
    """
    Originals in extracted/ that do not come from Drive but whose content is on Drive
    (same md5), and zip archives whose images are all on Drive. These are copies that
    can never be removed through Drive, so they can be retired (--retire-local-copies).
    """
    files = []
    for p in collect_images():
        rel = p.relative_to(BILDER_DIR).as_posix()
        if rel not in drive_paths and hashlib.md5(p.read_bytes()).hexdigest() in drive_md5:
            files.append(p)
    zips = []
    for zf in BILDER_DIR.glob("*.zip"):
        with zipfile.ZipFile(zf) as z:
            members = [i for i in z.infolist() if Path(i.filename).suffix.lower() in IMAGE_SUFFIXES]
            if all(hashlib.md5(z.read(i)).hexdigest() in drive_md5 for i in members):
                zips.append(zf)
    return files, zips


def retire_local_copies(dry_run: bool, day: str) -> None:
    if not _cfg.DRIVE_SYNC_FILE.exists():
        print("  Ingen hentelogg fra Drive; ingenting å sammenligne med.")
        return
    log = json.loads(_cfg.DRIVE_SYNC_FILE.read_text(encoding="utf-8"))
    entries = [f for folder in log.get("folders", {}).values() for f in folder.get("files", {}).values()]
    files, zips = local_copies({f["path"] for f in entries}, {f["md5"] for f in entries if f.get("md5")})
    print(f"  {len(files)} lokale originaler og {len(zips)} zip-arkiv har alt innholdet også på Drive.")
    others = [p for p in collect_images()
              if p.relative_to(BILDER_DIR).as_posix() not in {f["path"] for f in entries} and p not in set(files)]
    if others:
        print(f"  {len(others)} lokale originaler finnes ikke på Drive og beholdes, f.eks. "
              f"{others[0].relative_to(BILDER_DIR).as_posix()}")
    if dry_run:
        for p in files[:10]:
            print(f"    ville flyttet: {p.relative_to(BILDER_DIR).as_posix()}")
        for z in zips:
            print(f"    ville flyttet: {z.name}")
        return
    records = []
    for p in files:
        rel = p.relative_to(BILDER_DIR).as_posix()
        removals.quarantine(p, rel, day)
        records.append({"date": day, "kind": "local", "path": rel})
    cache = _load_hash_cache()
    for z in zips:
        removals.quarantine(z, z.name, day)
        cache.pop(z.name, None)
        records.append({"date": day, "kind": "zip", "path": z.name})
    if zips and HASH_CACHE.exists():
        _save_hash_cache(cache)
    removals.record(records)
    print(f"  Flyttet til {removals.cfg.REMOVED_DIR.name}/{day}/.")


def convert_to_jpeg(src: Path, dst: Path) -> bool:
    """
    Konverter til JPEG med fast kvalitet (JPEG_QUALITY).
    Hvis resulterende fil overstiger TARGET_BYTES, skaleres dimensjonene ned
    med sqrt(TARGET_BYTES / faktisk_størrelse) og konverteres på nytt.
    Bildene forstørres aldri.
    """
    def run_convert(extra_args: list[str]) -> bool:
        cmd = IMAGEMAGICK + [str(src), "-auto-orient"] + extra_args + ["-quality", str(JPEG_QUALITY), str(dst)]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"    FEIL: {result.stderr.strip()}")
            return False
        return True

    if not run_convert([]):
        return False

    actual = dst.stat().st_size
    if actual > TARGET_BYTES:
        scale_pct = math.sqrt(TARGET_BYTES / actual) * 100
        dst.unlink()
        if not run_convert(["-resize", f"{scale_pct:.1f}%"]):
            return False

    return True


def main() -> None:
    import argparse
    removals.stdout_utf8()
    parser = argparse.ArgumentParser(description="Behandle bilder fra extracted/ til processed/.")
    parser.add_argument("--dry-run", action="store_true", help="vis hva som ville skjedd, uten å endre noe")
    parser.add_argument("--verbose", action="store_true", help="én SKIP-linje per original som er behandlet før")
    parser.add_argument("--rescan", action="store_true", help="sjekk størrelse og endringstid for alle originalene")
    parser.add_argument("--retire-local-copies", action="store_true",
                        help="flytt lokale originaler og zip-arkiv som også finnes på Drive, til removed/")
    removals.add_cli_flags(parser)
    args = parser.parse_args()
    dry_run, verbose, rescan = args.dry_run, args.verbose, args.rescan
    day = removals.today()
    if not BILDER_DIR.exists():
        print(f"FEIL: Mappen finnes ikke: {BILDER_DIR}")
        print("Hent bilder med scripts/fetch_images.py, eller legg .zip-filer i bilder_dir (config.json).")
        sys.exit(1)

    print(f"Inndata:   {BILDER_DIR}")
    print(f"Utpakket:  {EXTRACTED_DIR}")
    print(f"Resultat:  {PROCESSED_DIR}")
    if dry_run:
        print("Tørrkjøring: ingenting konverteres eller lagres.")
    print()

    if args.retire_local_copies:
        print("=== Lokale kopier av bilder som ligger på Drive ===")
        retire_local_copies(dry_run, day)
        print()

    print("=== Steg 1: Pakk ut zip-arkiver ===")
    fallback_dates, zips_extracted = extract_zips()
    fallback_dates.update(load_drive_dates())
    print()

    print("=== Steg 2: Finn bildefiler ===")
    images = collect_images()
    if not images:
        print("  Ingen bildefiler funnet i extracted/.")
        sys.exit(0)
    print(f"  {len(images)} bilde(r) funnet.")
    print()

    print("=== Steg 3: Finn ut hvilke bilder som er nye ===")
    print("  Ingenting konverteres i dette steget.")
    state = load_state()
    bootstrap = state is None
    if bootstrap and PROCESSED_DIR.exists() and any(PROCESSED_DIR.glob("*.jpg")):
        # Naming from scratch would give names that do not match the score rows in data/.
        print(f"FEIL: navneregisteret {REGISTER} mangler, men processed/ har bilder. "
              f"Hent det fra git (git checkout -- data/image_register.json). "
              f"Navn deles bare ut fra bunnen av når processed/ er tom.")
        sys.exit(1)
    if bootstrap:
        print(f"  Sjekksum-registeret finnes ikke; bygges fra originalene i extracted/.")
        state = {"by_hash": {}, "by_path": {}, "md5": {}, "retired": {}}
    names_before = set(state["by_hash"].values())
    # Known originals are trusted without looking at them, unless --rescan, or a zip was
    # extracted again in this run (it may have overwritten originals).
    trust = not rescan and not zips_extracted
    if not trust:
        print(f"  Sjekker alle originalene ({'--rescan' if rescan else 'zip-arkiv pakket ut på nytt'}).")
    plan = plan_filenames(images, fallback_dates, state, bootstrap, trust)
    to_convert = [(src, dst_name) for src, dst_name, convert in plan if convert]
    skipped = len(plan) - len(to_convert)
    duplicates = len(plan) - len({dst_name for _src, dst_name, _c in plan})
    print(f"  {len(plan)} originaler: {skipped} behandlet før, {len(to_convert)} nye skal konverteres.")
    if duplicates:
        print(f"  ({duplicates} originaler er kopier av en annen original og gir ikke eget bilde.)")
    if verbose:
        for src, dst_name, convert in plan:
            if not convert:
                print(f"  SKIP  {dst_name}  ({src.relative_to(EXTRACTED_DIR).as_posix()})")
    print()

    print("=== Steg 3b: Bilder der originalen er borte ===")
    log_md5 = complete_log_md5()
    if log_md5 is None:
        print("  Hentingsloggen fra Drive er ikke komplett; ingen navn pensjoneres i denne kjøringen.")
    stale, retire = find_retired(images, state, log_md5)
    retired_now: list[dict] = []
    if not retire:
        print("  Ingen." + (f" ({len(stale)} originaler er borte, men bildet finnes fortsatt fra en annen original.)"
                            if stale else ""))
    else:
        print(f"  {len(retire)} bilder har ingen original igjen, verken her eller på Drive, og pensjoneres"
              f"{' (tørrkjøring)' if dry_run else ''}:")
        for name, paths in sorted(retire.items())[:20]:
            print(f"    {name}  ({paths[0] if paths else 'originalen er ikke hentet her'})")
        if len(retire) > 20:
            print(f"    … og {len(retire) - 20} til")
        removals.check_threshold(len(retire), len(set(state["by_hash"].values())), args.confirm_removals,
                                 "bilder")
    if not dry_run:
        retired_now = retire_names(state, stale, retire, day)
        save_state(state)
        removals.record(retired_now)
    restored = [n for _s, n, c in plan if c and n in state.get("retired", {})]
    if restored:
        print(f"  {len(restored)} pensjonerte bilder er tilbake og får samme navn: {', '.join(sorted(restored)[:5])}")
    planned = {n for _s, n, _c in plan}
    no_source = {n for h, n in state["by_hash"].items() if n not in state.get("retired", {})} - planned
    if no_source:
        print(f"  ({len(no_source)} aktive navn har ingen original her; de beholder navn og score-rader.)")
    print()

    print("=== Steg 4: Konverter nye bilder til JPEG (~500kB) ===")
    if not to_convert:
        print("  Ingen nye bilder.")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    ok = fail = 0
    for n, (src, dst_name) in enumerate(to_convert, 1):
        print(f"  ({n}/{len(to_convert)})  {src.name}  →  {dst_name}", flush=True)
        if dry_run:
            ok += 1
            continue
        if convert_to_jpeg(src, PROCESSED_DIR / dst_name):
            ok += 1
            state.get("retired", {}).pop(dst_name, None)
        else:
            fail += 1
            # a name given in this run is freed again; a known name stays reserved for its photo
            if dst_name not in names_before:
                h = state["by_path"][src.relative_to(BILDER_DIR).as_posix()][2]
                state["by_hash"].pop(h, None)
        if ok % 25 == 0:
            save_state(state)
    if not dry_run:
        save_state(state)
    print()

    print("=== Ferdig ===")
    print(f"  {'Ville blitt konvertert' if dry_run else 'Konvertert'}:   {ok}")
    if skipped:
        print(f"  Hoppet over:  {skipped}  (behandlet før)")
    if fail:
        print(f"  Feilet:       {fail}")
    print(f"\nOriginaler i extracted/ beholdes for manuell verifisering.")
    if not dry_run:
        text = f"behandling: {ok} nye bilder konvertert, {skipped} behandlet før"
        if retired_now:
            text += f", {len(retired_now)} pensjonert (originalen er borte)"
        scoring_state.summary(text + (f", {fail} feilet" if fail else ""))


if __name__ == "__main__":
    main()
