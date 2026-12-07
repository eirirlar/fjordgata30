"""
Kjør hele bildescoring-pipelinen i sekvens.

Stegene kjøres med samme Python-executable som dette scriptet selv,
slik at riktig venv alltid brukes. Hvert steg ser selv om det har noe å
gjøre og avslutter raskt hvis ikke. Til slutt skrives én linje per steg om
hva som ble gjort.

Bruk:
    python scripts/score_all.py
"""

import os
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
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


def run_step(script: Path) -> tuple[int, list[str]]:
    """Run one step, echo its output live, and collect its summary lines."""
    env = {**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8"}
    summaries: list[str] = []
    with subprocess.Popen([sys.executable, str(script)], stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                          errors="replace", env=env) as proc:
        for line in proc.stdout:
            if line.startswith(SUMMARY_PREFIX):
                summaries.append(line[len(SUMMARY_PREFIX):].strip())
            else:
                print(line, end="", flush=True)
    return proc.returncode, summaries


def main() -> None:
    summary: list[str] = []
    for step in STEPS:
        script = SCRIPTS_DIR / step
        print(f"\n{'='*55}")
        print(f"  {step}")
        print(f"{'='*55}", flush=True)
        returncode, lines = run_step(script)
        summary.extend(lines or [f"{step}: ingen oppsummering"])
        if returncode != 0:
            print(f"\nFEIL: {step} avsluttet med kode {returncode}. Stopper.")
            sys.exit(returncode)

    print(f"\n{'='*55}")
    print("  Pipeline ferdig. Oppsummering:")
    print(f"{'='*55}")
    for line in summary:
        print(f"  - {line}")


if __name__ == "__main__":
    main()
