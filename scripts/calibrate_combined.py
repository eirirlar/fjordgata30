# /// script
# requires-python = "==3.11.*"
# dependencies = [
#     "numpy==2.4.6",
#     "scikit-learn==1.9.1",
# ]
# ///
"""
T50 – Kombinert Ridge-regresjon på auto-metrikker + CLIP-tags → weights_combined.json.

Auto-metrikker normaliseres til 1–10 med p5/p95 (samme som build_scores.py).
Alle features (4 auto + hver tagg i scores_ram.csv) skaleres deretter med
StandardScaler før Ridge, siden auto-metrikker (1–10) og CLIP-scores (~0.1–0.4)
er på ulike skalaer.

Hoppes over når scores_auto.csv, scores_ram.csv, scores_manual.csv,
weights_combined.json og alpha er uendret siden forrige kjøring (sjekksummer i
data/scoring_state.json). Nye manuelle vurderinger, nye bilder og nye tagger
fanges dermed opp automatisk. scores_clip.csv ligger ikke i git og følges ikke
(se scoring_state.py). Når kalibreringen kjøres, må den finnes lokalt og ha en
score for hvert bilde og hver tagg; ellers stopper scriptet uten å skrive noe.

Bruk:
    python scripts/calibrate_combined.py --dry-run
    python scripts/calibrate_combined.py
    python scripts/calibrate_combined.py --alpha 0.5
    python scripts/calibrate_combined.py --force   # kjør selv om grunnlaget er uendret
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scoring_state

from config import DATA_DIR  # noqa: E402
SCORES_AUTO      = DATA_DIR / "scores_auto.csv"
SCORES_CLIP      = DATA_DIR / "scores_clip.csv"
SCORES_RAM       = DATA_DIR / "scores_ram.csv"
SCORES_MANUAL    = DATA_DIR / "scores_manual.csv"
WEIGHTS_COMBINED = DATA_DIR / "weights_combined.json"

STEP = "calibrate_combined"

P_LOW, P_HIGH = 5, 95

AUTO_METRICS = {
    "sharpness": ("sharpness_raw", False),
    "exposure":  ("exposure_raw",  True),
    "brisque":   ("brisque_raw",   True),
    "musiq":     ("musiq_raw",     False),
}


def _normalize(raw: float, p5: float, p95: float, invert: bool) -> float:
    if p95 == p5:
        return 5.0
    score = (10.0 - 9.0 * (raw - p5) / (p95 - p5)) if invert \
        else (1.0 + 9.0 * (raw - p5) / (p95 - p5))
    return max(1.0, min(10.0, score))


def _read_auto_normalized() -> dict[str, dict[str, float]]:
    rows: dict[str, dict] = {}
    with SCORES_AUTO.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows[row["filnavn"]] = row

    percentiles: dict[str, tuple[float, float]] = {}
    for col, (raw_col, _) in AUTO_METRICS.items():
        vals = [float(r[raw_col]) for r in rows.values() if r.get(raw_col)]
        percentiles[col] = (float(np.percentile(vals, P_LOW)),
                            float(np.percentile(vals, P_HIGH)))

    result: dict[str, dict[str, float]] = {}
    for fn, row in rows.items():
        norm = {}
        for col, (raw_col, invert) in AUTO_METRICS.items():
            v = row.get(raw_col)
            if v:
                p5, p95 = percentiles[col]
                norm[col] = _normalize(float(v), p5, p95, invert)
        if len(norm) == len(AUTO_METRICS):
            result[fn] = norm
    return result


def _read_clip() -> dict[str, dict[str, float]] | None:
    if not SCORES_CLIP.exists():
        return None
    clip: dict[str, dict[str, float]] = {}
    with SCORES_CLIP.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            clip.setdefault(row["filnavn"], {})[row["tag"]] = float(row["clip_score"])
    return clip


def _read_manual() -> dict[str, float]:
    manual: dict[str, float] = {}
    with SCORES_MANUAL.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                if row["score"].strip():
                    manual[row["filnavn"]] = float(row["score"])
            except (ValueError, KeyError):
                pass
    return manual


def main() -> None:
    parser = argparse.ArgumentParser(description="Kombinert Ridge-regresjon (T50)")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--alpha", type=float, default=100.0)
    parser.add_argument("--force", action="store_true",
                        help="Kalibrer selv om grunnlaget er uendret")
    args = parser.parse_args()

    for f in (SCORES_AUTO, SCORES_RAM, SCORES_MANUAL):
        if not f.exists():
            print(f"FEIL: {f.name} finnes ikke.")
            sys.exit(1)

    # scores_clip.csv is local and not tracked; scores_ram.csv (the tags) stands in for it
    tracked = [SCORES_AUTO, SCORES_RAM, SCORES_MANUAL, WEIGHTS_COMBINED]
    params = {"alpha": args.alpha}
    print("Sjekker om grunnlaget er endret siden forrige kalibrering …", flush=True)
    fp = scoring_state.fingerprint(tracked, params)
    if not args.force and not args.dry_run:
        if scoring_state.is_unchanged(STEP, fp):
            print("Uendret grunnlag – beholder vektene i weights_combined.json.")
            scoring_state.summary("kalibrering: uendret grunnlag, hoppet over")
            return
        changed = scoring_state.changed_files(STEP, fp)
        if changed:
            print(f"Endret siden forrige kalibrering: {', '.join(changed)}")
        else:
            print("Ingen lagret sjekksum fra før – kalibrerer og lagrer sjekksummen.")

    from sklearn.linear_model import Ridge
    from sklearn.preprocessing import StandardScaler

    clip = _read_clip()
    problem = scoring_state.clip_problem(clip)
    if problem:
        print(f"FEIL: {problem} Vektene er ikke endret.")
        sys.exit(1)
    auto   = _read_auto_normalized()
    manual = _read_manual()

    # The tags in scores_ram.csv, not those in scores_clip.csv: a local CLIP file can
    # hold tags that have since left the vocabulary, and would then give other features.
    all_tags = scoring_state.vocabulary()

    joined = [fn for fn in manual if fn in auto and fn in clip]
    if len(joined) < 10:
        print(f"FEIL: Bare {len(joined)} bilder i join – for få til regresjon.")
        sys.exit(1)

    auto_cols  = list(AUTO_METRICS.keys())
    feat_names = auto_cols + all_tags
    tag_index  = {tag: i for i, tag in enumerate(all_tags)}

    X = np.zeros((len(joined), len(feat_names)))
    y = np.array([manual[fn] for fn in joined])

    for i, fn in enumerate(joined):
        for j, col in enumerate(auto_cols):
            X[i, j] = auto[fn][col]
        for tag, score in clip[fn].items():
            if tag in tag_index:
                X[i, len(auto_cols) + tag_index[tag]] = score

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = Ridge(alpha=args.alpha, fit_intercept=True)
    model.fit(X_scaled, y)
    r2 = model.score(X_scaled, y)
    residuals = y - model.predict(X_scaled)

    coefs = sorted(zip(feat_names, model.coef_), key=lambda x: x[1], reverse=True)

    print(f"\n{'='*55}")
    print(f"Treningssett: {len(joined)} bilder, {len(feat_names)} features")
    print(f"  herav: {len(auto_cols)} auto-metrikker + {len(all_tags)} CLIP-tags")
    print(f"R²:           {r2:.4f}  (alpha={args.alpha})")
    print(f"\nAuto-metrikker:")
    for col in auto_cols:
        coef = model.coef_[feat_names.index(col)]
        print(f"  {col:12s}  {coef:+.4f}")
    print(f"\nTopp 15 positive tags:")
    for tag, coef in coefs[:15]:
        if tag not in auto_cols:
            print(f"  {tag:35s}  {coef:+.4f}")
    print(f"\nTopp 15 negative tags:")
    for tag, coef in reversed(coefs[-15:]):
        if tag not in auto_cols:
            print(f"  {tag:35s}  {coef:+.4f}")
    print(f"\nResiduals – std: {residuals.std():.3f}  max|e|: {np.abs(residuals).max():.3f}")
    print(f"{'='*55}\n")

    if not args.dry_run:
        weights = {
            "intercept": float(model.intercept_),
            "features": {
                name: {
                    "mean": float(scaler.mean_[i]),
                    "std":  float(scaler.scale_[i]),
                    "coef": float(model.coef_[i]),
                }
                for i, name in enumerate(feat_names)
            },
        }
        WEIGHTS_COMBINED.write_text(
            json.dumps(weights, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        scoring_state.save(STEP, scoring_state.fingerprint(tracked, params))
        print(f"Kombinerte vekter lagret: {WEIGHTS_COMBINED}")
        print(f"Kjør nå: python scripts/build_scores.py")
        scoring_state.summary(f"kalibrering: kjørt, {len(joined)} manuelt vurderte bilder, R² {r2:.3f}")
    else:
        print("Dry-run – ingen filer skrevet.")


if __name__ == "__main__":
    main()
