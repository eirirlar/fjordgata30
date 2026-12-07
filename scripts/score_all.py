# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""
Kjør hele bildescoring-pipelinen i sekvens.

Hvert steg kjøres med `uv run scripts/<steg>.py`, så hvert script får miljøet fra
sin egen header (PEP 723). Ingen venv trenger å være aktivert. Hvert steg ser selv
om det har noe å gjøre og avslutter raskt hvis ikke. Stopper ved første feil. Til
slutt skrives én linje per steg om hva som ble gjort.

Bruk:
    uv run scripts/score_all.py                      # behandle og score det som ligger lokalt
    uv run scripts/score_all.py --fetch              # hent nye bilder fra Drive først
    uv run scripts/score_all.py --fetch --since 2026-12-01 --folder bilder1
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))
from scoring_state import SUMMARY_PREFIX

STEPS = [
    "process_images.py",
    "score_auto.py",
    "score_ram.py",
    "score_clip.py",
    "calibrate_combined.py",
    "build_scores.py",
]


def run_step(script: Path, args: list[str]) -> tuple[int, list[str]]:
    """Run one step with uv run, echo its output live, and collect its summary lines."""
    env = {**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8"}
    summaries: list[str] = []
    with subprocess.Popen(["uv", "run", str(script.relative_to(PROJECT_ROOT)), *args],
                          cwd=PROJECT_ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf-8", errors="replace", env=env) as proc:
        for line in proc.stdout:
            if line.startswith(SUMMARY_PREFIX):
                summaries.append(line[len(SUMMARY_PREFIX):].strip())
            else:
                print(line, end="", flush=True)
    return proc.returncode, summaries


def main() -> None:
    parser = argparse.ArgumentParser(description="Kjør hele bildescoring-pipelinen.")
    parser.add_argument("--fetch", action="store_true",
                        help="hent nye og endrede bilder fra Drive (fetch_images.py) før behandlingen")
    parser.add_argument("--since", help="sendes videre til fetch_images.py (YYYY-MM-DD)")
    parser.add_argument("--folder", help="sendes videre til fetch_images.py (f.eks. bilder1)")
    args = parser.parse_args()
    if (args.since or args.folder) and not args.fetch:
        parser.error("--since og --folder gjelder hentingen og krever --fetch")
    if shutil.which("uv") is None:
        sys.exit("FEIL: uv finnes ikke i PATH. Se docs/oppsett.md.")

    steps: list[tuple[str, list[str]]] = [(s, []) for s in STEPS]
    if args.fetch:
        fetch_args = [*(["--since", args.since] if args.since else []),
                      *(["--folder", args.folder] if args.folder else [])]
        steps.insert(0, ("fetch_images.py", fetch_args))

    summary: list[str] = []
    for step, step_args in steps:
        print(f"\n{'='*55}")
        print(f"  {step} {' '.join(step_args)}".rstrip())
        print(f"{'='*55}", flush=True)
        returncode, lines = run_step(SCRIPTS_DIR / step, step_args)
        summary.extend(lines or [f"{step}: ingen oppsummering"])
        if returncode != 0:
            print(f"\nFEIL: {step} avsluttet med kode {returncode}. Stopper.")
            for line in summary:
                print(f"  - {line}")
            sys.exit(returncode)

    print(f"\n{'='*55}")
    print("  Pipeline ferdig. Oppsummering:")
    print(f"{'='*55}")
    for line in summary:
        print(f"  - {line}")


if __name__ == "__main__":
    main()
