# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""
Check that packages pinned in several scripts have the same version everywhere.

Reads the PEP 723 header of every script in scripts/ (and scripts/scoring/) and the
lock files next to them (<script>.py.lock, made with `uv lock --script`). Reports:

- a package pinned with == to different versions in different headers
- a package pinned in some header but resolved to different versions in different lock
  files (other transitive packages may differ: each script has its own environment)
- a lock file whose resolved version does not match the == pin in its own header
  (the lock is out of date: run `uv lock --script <script>`)

Scripts that need another version on purpose (for example transformers: pyiqa needs
>=5.0, recognize-anything needs <4.41) are listed in ALLOWED_DIFFERENCES.
Exit code 1 if anything else differs.

Usage (from the project root):
    uv run scripts/check_script_deps.py
"""
from __future__ import annotations

import re
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
HEADER = re.compile(r"(?m)^# /// script\s*$\n(?P<body>(?:^#(?: .*)?$\n)+?)^# ///\s*$")
PIN = re.compile(r"^\s*([A-Za-z0-9_.\-]+)\s*==\s*([^\s;,]+)")
# Packages that differ between scripts on purpose, with the reason.
ALLOWED_DIFFERENCES = {
    "transformers": "pyiqa 0.1.16 requires transformers>=5.0, recognize-anything (RAM) requires <4.41",
}
# Scripts with an unrelated stack of their own, left out of the comparison.
EXCLUDED_SCRIPTS = {
    "transcribe_audio.py": "WhisperX 3.8.6 on Python 3.12 pins its own torch, numpy and pillow",
}


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def header_pins(path: Path) -> dict[str, str] | None:
    m = HEADER.search(path.read_text(encoding="utf-8"))
    if not m:
        return None
    toml = "\n".join(line[2:] if line.startswith("# ") else line[1:] for line in m.group("body").splitlines())
    deps = tomllib.loads(toml).get("dependencies", [])
    pins = {}
    for dep in deps:
        pm = PIN.match(dep)
        if pm:
            pins[normalize(pm.group(1))] = pm.group(2)
    return pins


def lock_versions(lock: Path) -> dict[str, str]:
    data = tomllib.loads(lock.read_text(encoding="utf-8"))
    return {normalize(p["name"]): p["version"] for p in data.get("package", []) if "version" in p}


def main() -> int:
    scripts = sorted([*SCRIPTS_DIR.glob("*.py"), *SCRIPTS_DIR.glob("scoring/*.py")])
    pinned: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    locked: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    problems: list[str] = []

    for script in scripts:
        pins = header_pins(script)
        if pins is None:
            continue
        name = script.relative_to(SCRIPTS_DIR).as_posix()
        if name in EXCLUDED_SCRIPTS:
            print(f"SKIP  {name} – {EXCLUDED_SCRIPTS[name]}")
            continue
        for pkg, ver in pins.items():
            pinned[pkg][ver].append(name)
        lock = script.with_name(script.name + ".lock")
        if lock.exists():
            versions = lock_versions(lock)
            for pkg, ver in versions.items():
                locked[pkg][ver].append(name)
            for pkg, ver in pins.items():
                if pkg in versions and versions[pkg] != ver:
                    problems.append(f"{name}: header pins {pkg}=={ver}, lock has {versions[pkg]} "
                                    f"(run: uv lock --script scripts/{name})")

    for kind, table in (("pinned", pinned), ("locked", locked)):
        for pkg, by_version in sorted(table.items()):
            # Locks are only compared for packages pinned in some header: transitive
            # packages may differ between scripts, since each script has its own environment.
            if len(by_version) < 2 or (kind == "locked" and pkg not in pinned):
                continue
            detail = "; ".join(f"{v}: {', '.join(s)}" for v, s in sorted(by_version.items()))
            if pkg in ALLOWED_DIFFERENCES:
                print(f"OK (allowed)  {pkg} {kind} differently – {ALLOWED_DIFFERENCES[pkg]}")
            else:
                problems.append(f"{pkg} {kind} to different versions: {detail}")

    for p in problems:
        print(f"DIFF  {p}")
    print(f"{'No differences' if not problems else f'{len(problems)} difference(s)'} "
          f"({len(pinned)} pinned packages, {len(locked)} locked packages checked).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
