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

Kjøres fra prosjektmappen (uv lager eget miljø med Pillow):
    uv run scripts/process_images.py [--dry-run] [--verbose]
--verbose viser én SKIP-linje per original som er behandlet før.

Sjekksummen til hver original caches på størrelse og endringstid, og dato
leses bare for originaler som ikke er kjent fra før.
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


def extract_zips() -> dict[Path, datetime]:
    """
    Pakker ut alle zip-filer til EXTRACTED_DIR.
    Hopper over arkiver med uendret SHA256 (cachet i .zip_hashes.json).
    Returnerer et oppslagsverk filbane → dato fra zip-metadata (ZipInfo.date_time).
    """
    zip_dates: dict[Path, datetime] = {}
    zips = list(BILDER_DIR.glob("*.zip"))
    if not zips:
        print("  Ingen .zip-filer funnet.")
        return zip_dates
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
    return zip_dates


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


def _load_source_hashes() -> dict | None:
    if SOURCE_HASHES.exists():
        return json.loads(SOURCE_HASHES.read_text(encoding="utf-8"))
    return None


def _save_source_hashes(data: dict) -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    SOURCE_HASHES.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")


PROGRESS_EVERY = 250


def _progress(label: str, i: int, total: int) -> None:
    if i % PROGRESS_EVERY == 0 or i == total:
        print(f"  {label}: {i}/{total}", flush=True)


def _cached_sha256(path: Path, by_path: dict) -> str:
    """SHA256 of a file, cached on (size, mtime) so unchanged originals are not read again."""
    st = path.stat()
    key = path.relative_to(BILDER_DIR).as_posix()
    cached = by_path.get(key)
    if cached and cached[0] == st.st_size and abs(cached[1] - st.st_mtime) < 1.0:
        return cached[2]
    h = _sha256(path)
    by_path[key] = [st.st_size, st.st_mtime, h]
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
                   state: dict, bootstrap: bool) -> list[tuple[Path, str, bool]]:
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
    hashes: dict[Path, str] = {}
    for i, path in enumerate(images, 1):
        hashes[path] = _cached_sha256(path, by_path)
        _progress("Sjekksum", i, len(images))
    plan: list[tuple[Path, str, bool]] = [(p, by_hash[hashes[p]], False) for p in images if hashes[p] in by_hash]
    unknown = [p for p in images if hashes[p] not in by_hash]

    dates: dict[Path, datetime | None] = {}
    for i, path in enumerate(unknown, 1):
        dates[path] = get_image_datetime(path, fallback_dates)
        _progress("Dato for nye originaler", i, len(unknown))
    images_sorted = sorted(unknown, key=lambda p: dates[p] or datetime.min, reverse=True)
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
    dry_run = "--dry-run" in sys.argv[1:]
    verbose = "--verbose" in sys.argv[1:]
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

    print("=== Steg 1: Pakk ut zip-arkiver ===")
    fallback_dates = extract_zips()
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
    state = _load_source_hashes()
    bootstrap = state is None
    if bootstrap:
        print(f"  Sjekksum-registeret finnes ikke; bygges fra originalene i extracted/.")
        state = {"by_hash": {}, "by_path": {}}
    plan = plan_filenames(images, fallback_dates, state, bootstrap)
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
        else:
            fail += 1
            h = state["by_path"][src.relative_to(BILDER_DIR).as_posix()][2]
            state["by_hash"].pop(h, None)
        if ok % 25 == 0:
            _save_source_hashes(state)
    if not dry_run:
        _save_source_hashes(state)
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
        scoring_state.summary(text + (f", {fail} feilet" if fail else ""))


if __name__ == "__main__":
    main()
