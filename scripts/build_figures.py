# /// script
# requires-python = ">=3.10"
# ///
"""
Build all figures and drawings that the scripts make (PNG and SVG). They are derived files and are not
committed: build them here after a fresh clone, and before a report that links to them is converted to
PDF or DOCX.

Each job runs one figure script with `uv run`. Before running, the inputs that are not in git (files from
Drive and the tide prognosis from Kartverket, all in temp/) are checked; a job whose inputs are missing is
skipped with a message that says how to get them. The paths of those inputs are read from the scripts'
own JSON input files, so they stand in one place.

Usage (from the project root):
    uv run scripts/build_figures.py                 # all jobs
    uv run scripts/build_figures.py --list          # jobs, outputs and inputs outside git, with status
    uv run scripts/build_figures.py --only K-400 grunnvann
    uv run scripts/build_figures.py --no-underlay   # K-100/K-101/K-500 without the architect's plan E-16
    uv run scripts/build_figures.py --check-links   # Markdown links to the figures that do not resolve

Exit code 1 if a job failed or was skipped because of missing inputs.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

KJ = Path("prosjektering/kjeller")
TEG = KJ / "tegninger"
BER = KJ / "beregninger"

FETCH_DRIVE = ("uv run scripts/drive_fetch.py --select prosjektering/kjeller/drive_utvalg.txt "
               "(Drive needs permission; see docs/referanse.md, 'Kildegrunnlaget for kjelleren på en ny maskin')")
FETCH_E57 = FETCH_DRIVE + ". The point cloud line is commented out in drive_utvalg.txt: remove '# ' in front of it first."
FETCH_TIDE = "the curl command at the top of prosjektering/kjeller/beregninger/beregninger.md (Kartverket, no login)"


def jv(path: Path, *keys):
    d = json.loads(path.read_text(encoding="utf-8"))
    for k in keys:
        d = d[k]
    return d


def underlay_inputs():
    u = jv(TEG / "tegninger_grunnlag.json", "underlag")
    # the rendered PNG is enough; the PDF is needed only to render it
    return [((Path(u["png"]), Path(u["pdf"])), "E-16, plan -1 planlagt (SAAHA), as underlay", FETCH_DRIVE)]


def jobs(no_underlay: bool):
    k_teg = ["K-100_plan_oversikt", "K-101_plan_bunnplate", "K-102_plan_soyle_id", "K-200_snitt_tvers",
             "K-201_snitt_langs", "K-300_detalj_vegg_mot_mur", "K-301_detalj_soyler_mot_plate",
             "K-302_detalj_stopeskjot", "K-303_detalj_fundament_kanal", "K-304_detalj_topp_vegg_langvegg",
             "K-305_detalj_sydvegg", "K-500_foringer"]
    return [
        {"name": "K-400", "script": "scripts/kjeller_graveplan.py", "args": [],
         "outputs": [TEG / s for s in ("K-400_graveplan", "K-401_snitt_langs", "K-402_snitt_tvers")], "external": []},
        {"name": "K-403", "script": "scripts/kjeller_snitt_riksantikvaren.py", "args": [], "outputs": [TEG / s for s in ("K-403_plan_forslag_graving", "K-404_snitt_langs_forslag", "K-405_snitt_forslag")], "external": []},
        {"name": "K-100", "script": "scripts/kjeller_tegninger.py", "args": ["--no-underlay"] if no_underlay else [],
         "outputs": [TEG / s for s in k_teg], "external": [] if no_underlay else underlay_inputs()},
        {"name": "K-103", "script": "scripts/kjeller_tenner_figur.py", "args": [],
         "outputs": [TEG / "K-103_plan_snitt_tenner"], "external": []},
        {"name": "skraaning", "script": "scripts/kjeller_skraaning.py", "args": [],
         "outputs": [BER / "skraaning_snitt"], "external": []},
        {"name": "tannformer", "script": "scripts/kjeller_tannformer.py", "args": [],
         "outputs": [BER / "tannformer"], "external": []},
        {"name": "trappegang_forstaelse", "script": "scripts/kjeller_trappegang_forstaelse.py", "args": [],
         "outputs": [BER / "trappegang_forstaelse"], "external": []},
        {"name": "grunnvann", "script": "scripts/kjeller_grunnvann.py", "args": [],
         "outputs": [BER / "grunnvann"],
         "external": [(Path(jv(BER / "grunnvann.json", "prognose", "v")), "tide prognosis, Trondheim 2027", FETCH_TIDE)]},
        {"name": "vanger_punktsky", "script": "scripts/kjeller_vanger_punktsky.py", "args": [],
         "outputs": [BER / "vanger_punktsky"],
         "external": [(Path(jv(BER / "vanger_punktsky.json", k, "v")), what, how) for k, what, how in (
             ("punktsky", "point cloud E57 (laser scan 2023)", FETCH_E57),
             ("ifc", "IFC model 'eksisterende' (2023)", FETCH_DRIVE))]},
        {"name": "avfall", "script": "scripts/ombruk_avfall_figurer.py", "args": [],
         "outputs": [Path("prosjektering/ombruk/avfall/figurer") / s for s in (
             "avfall_per_maaned", "avfall_behandling_sortering", "avfall_klimaregnskap")], "external": []},
        {"name": "ombruk_tegninger", "script": "scripts/ombruk_tegninger.py", "args": [],
         "outputs": [Path("prosjektering/ombruk/tegninger") / s for s in (
             "kjeller_stedsnavn", "snitt_stedsnavn", "situasjonsplan", "plan_1_etasje", "plan_2_etasje",
             "plan_3_etasje", "plan_4_etasje", "plan_5_etasje", "plan_2_etasje_planlagt")],
         "external": [], "formats": (".png",)},
    ]


def present(p) -> bool:
    return any(x.exists() for x in p) if isinstance(p, tuple) else p.exists()


def show(p) -> str:
    return " or ".join(str(x) for x in p) if isinstance(p, tuple) else str(p)


SKIP_DIRS = {".git", "temp", "tmp", "node_modules", ".venv", ".venv-win", ".venv-linux", "whisper-env", ".claude"}
LINK = re.compile(r"\]\(([^)\s]+\.(?:png|svg))\)")


def check_links(all_jobs) -> int:
    """Markdown image/file links that point at a figure from these jobs and do not resolve."""
    outputs = {o.with_name(o.name + ext).resolve() for j in all_jobs for o in j["outputs"] for ext in (".svg", ".png")}
    bad = 0
    for root, dirs, files in os.walk("."):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if not f.endswith(".md"):
                continue
            md = Path(root) / f
            for m in LINK.finditer(md.read_text(encoding="utf-8", errors="replace")):
                target = (md.parent / m.group(1)).resolve()
                if target in outputs and not target.exists():
                    print(f"missing: {md} -> {m.group(1)}")
                    bad += 1
    print(f"{bad} link(s) to figures that do not exist" + (" (run without --check-links to build them)" if bad else ""))
    return 1 if bad else 0


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="list jobs, outputs and inputs outside git, then exit")
    ap.add_argument("--only", nargs="+", metavar="NAME", help="run only these jobs (names from --list)")
    ap.add_argument("--no-underlay", action="store_true", help="draw K-100/K-101/K-500 without the E-16 underlay")
    ap.add_argument("--check-links", action="store_true", help="report Markdown links to the figures that do not resolve")
    args = ap.parse_args(argv)
    all_jobs = jobs(args.no_underlay)
    names = [j["name"] for j in all_jobs]
    if args.only:
        unknown = [n for n in args.only if n not in names]
        if unknown:
            ap.error(f"unknown job(s) {unknown}; choose from {names}")
        all_jobs = [j for j in all_jobs if j["name"] in args.only]

    if args.check_links:
        return check_links(all_jobs)

    if args.list:
        for j in all_jobs:
            print(f"{j['name']}: {j['script']} {' '.join(j['args'])}".rstrip())
            for o in j["outputs"]:
                print(f"    -> {o}{' / '.join(j.get('formats', ('.svg', '.png')))}")
            for p, what, how in j["external"]:
                print(f"    needs {what}: {show(p)} [{'ok' if present(p) else 'MISSING'}]")
                if not present(p):
                    print(f"        get it with: {how}")
        return 0

    failed = []
    for j in all_jobs:
        missing = [(p, what, how) for p, what, how in j["external"] if not present(p)]
        if missing:
            print(f"SKIP {j['name']}: missing input outside git")
            for p, what, how in missing:
                print(f"    {what}: {show(p)}\n    get it with: {how}")
            failed.append(j["name"])
            continue
        print(f"RUN  {j['name']}: uv run {j['script']} {' '.join(j['args'])}".rstrip(), flush=True)
        r = subprocess.run(["uv", "run", j["script"], *j["args"]])
        if r.returncode != 0:
            print(f"FAIL {j['name']} (exit {r.returncode})")
            failed.append(j["name"])
            continue
        lost = [o for o in j["outputs"] if not all(o.with_name(o.name + ext).exists()
                                                   for ext in j.get("formats", (".svg", ".png")))]
        if lost:
            print(f"FAIL {j['name']}: expected output not written: {[str(o) for o in lost]}")
            failed.append(j["name"])
    print(f"done: {len(all_jobs) - len(failed)} of {len(all_jobs)} job(s) ok" + (f", not ok: {failed}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
