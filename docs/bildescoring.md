# Bildescoring

Pipelinen henter bilder fra Google Drive til `temp/bilder/` (git-ignorert, satt i `config.json`), prosesserer bildene, scorer dem med flere modeller, kalibrerer mot manuelle ratings, og produserer en samlet score per bilde. Se [Dataflyt](referanse.md#dataflyt) for oversikt.

**Hent nye bilder fra Drive** (gjøres også av `score_all.py --fetch`):

```bash
uv run scripts/fetch_images.py --dry-run   # vis hva som hentes
uv run scripts/fetch_images.py             # hent
```

Drive-mappene står i `config.json` under `drive_folders`. Mappe nummer N i listen hentes, med undermapper, til `temp/bilder/extracted/bilder<N>/`. Nye mapper legges til **sist** i listen, ellers skifter etikettene. Bare bildefiler hentes. Henteloggen `temp/bilder/.drive_sync.json` husker siste hentetidspunkt per mappe, så neste kjøring bare henter det som er lastet opp eller endret på Drive siden sist. Første gang (tom logg) er startdatoen nedlastingstidspunktet i navnet på nyeste `drive-download-*.zip` i `temp/bilder/`, minus 28 dager. Flagg: `--since YYYY-MM-DD` (overstyr startdato), `--folder bilder1`, `--force`, `--full` (list alt og meld filer fjernet fra Drive som `GONE`; lokale filer slettes aldri). Innlogging: se [oppsett.md § 1.2](oppsett.md#12-bildescoring).

Zip-arkiver lagt manuelt i `temp/bilder/` behandles fortsatt som før.

Alle scriptene kjøres med `uv run scripts/<navn>.py`, likt på Windows (Git Bash) og Linux/WSL2. Ingen venv skal aktiveres: avhengighetene står i headeren øverst i hvert script (se [oppsett.md § 1.2 b](oppsett.md#12-bildescoring)).

## Kjør hele pipelinen

> **Kjør i:** Git Bash (Windows) eller bash (Linux/WSL2)

```bash
uv run scripts/score_all.py              # det som ligger lokalt
uv run scripts/score_all.py --fetch      # hent fra Drive først
```

Kjører alle steg i sekvens, hvert med `uv run`, så hvert steg får miljøet fra sin egen header. Stopper ved feil. Med `--fetch` hentes nye bilder fra Drive først (`fetch_images.py`). Feiler hentingen, for eksempel fordi innloggingen har gått ut, stopper kjøringen. `--since` og `--folder` sendes videre til hentingen. Henting fra Drive krever innlogging (se [oppsett.md § 1.2 c](oppsett.md#12-bildescoring)).

Hvert steg ser selv om det har noe å gjøre, og avslutter med en gang hvis ikke. Uten nye bilder og uten nye manuelle vurderinger tar hele kjøringen noen sekunder. Til slutt skrives én linje per steg, for eksempel:

```
  - behandling: 0 nye bilder konvertert, 2884 behandlet før
  - råscore: 0 nye bilder
  - tagging (RAM): 0 nye bilder
  - CLIP: 0 nye bilder, 0 å backfille
  - kalibrering: kjørt, 455 manuelt vurderte bilder, R² 0.680
  - totalscore: oppdatert, 2784 bilder
```

- **Bilder:** behandling, råscore, RAM og CLIP kjenner igjen bilder de har håndtert før (sjekksum av originalen, filnavn i CSV-ene), og laster ikke PyTorch eller modellene når det ikke er noe nytt.
- **Manuelle vurderinger:** kalibreringen og totalscoren lagrer sjekksummen av filene de leser i `data/scoring_state.json`. Er `scores_manual.csv` (eller en annen av filene) endret siden sist, kjøres de automatisk. Ingenting må gjøres for hånd. `--force` kjører dem uansett.

Stegene er: `process_images.py` → `score_auto.py` → `score_ram.py` → `score_clip.py` → `calibrate_combined.py` → `build_scores.py`.

## Enkeltsteg

Enkeltstegene kjøres også med `uv run scripts/<navn>.py`.

**1. Prosessere bilder**

```bash
uv run scripts/process_images.py
uv run scripts/process_images.py --dry-run  # vis hva som ville blitt konvertert
```

Pakker ut `.zip`-arkiver fra `temp/bilder/`, tar med bilder hentet fra Drive, og konverterer til prosesserte JPEG (~500 kB). Steg 3 i utskriften finner ut hvilke originaler som er nye (fremdrift per 250 bilder), og skriver antall kjente og nye før noe konverteres. Steg 4 konverterer bare de nye, med `(n/N)` per bilde. `--verbose` viser én `SKIP`-linje per kjent original. Antallet originaler kan være høyere enn antallet bilder i `processed/`, fordi samme bilde kan ligge flere steder (for eksempel både i en zip og fra Drive); utskriften sier hvor mange slike kopier det er. Utpakkede/hentede originaler: `temp/bilder/extracted/`. Prosesserte bilder: `temp/bilder/processed/`. Krever ImageMagick (`magick` på Windows, `convert` på Linux).

Navngiving er stabil: `processed/.source_hashes.json` kobler sjekksummen til hver original med filnavnet i `processed/`, så en original som er behandlet før, hoppes over. Nye bilder i samme sekund som et eksisterende får neste ledige løpenummer, og nye bilder uten dato får neste ledige `UNPARSABLE_DATE`-nummer. Dato leses fra EXIF (Pillow, deretter ImageMagick for HEIC), ellers fra zip-metadata eller Drive. Begrensning: sjekksummen kan bare sammenlignes mellom originaler. Et gammelt bilde der originalen ikke lenger ligger i `extracted/`, og som hentes på nytt (f.eks. med eldre `--since`), kan bli dobbelt hvis det har løpenummer eller mangler dato.

**2. Råscore bilder – sharpness, exposure, BRISQUE, MUSIQ**

```bash
uv run scripts/score_auto.py
uv run scripts/score_auto.py --limit 10  # test
```

Skriver råscorer til `scores_auto.csv`. Append-only og idempotent. MUSIQ tar 1–3 sek/bilde.

**3. Tag bilder med RAM**

```bash
uv run scripts/score_ram.py
uv run scripts/score_ram.py --limit 10  # test
```

Kjører RAM+ på hvert bilde og skriver tags til `scores_ram.csv`. Første kjøring laster ned modellvekter (~2 GB) til `~/.cache/ram/`. Idempotent.

**4. Score tags med CLIP**

```bash
uv run scripts/score_clip.py
uv run scripts/score_clip.py --limit 10  # test
uv run scripts/score_clip.py --force     # slett og re-score alt (sjeldent)
```

Leser alle unike tags fra `scores_ram.csv`, scorer hvert bilde mot alle tags med CLIP. Skriver til `scores_clip.csv`. Inkrementell og idempotent: nye bilder scores mot hele vokabularet, eksisterende bilder backfilles automatisk mot tags de mangler (typisk pga. nye tags som dukker opp når nye bilder tags-es av RAM). Ingen manuell inngripen kreves når vokabularet vokser – `--force` trengs bare hvis du vil scrap-e alt (f.eks. bytte CLIP-modell).

**5. Kalibrer kombinert modell (anbefalt)**

```bash
uv run scripts/calibrate_combined.py --dry-run  # se R² uten å skrive
uv run scripts/calibrate_combined.py             # skriv weights_combined.json
uv run scripts/build_scores.py                   # oppdater scores_total.csv
```

Begge hopper over kjøringen når filene de leser er uendret siden sist (se over). Bruk `--force` for å kjøre likevel.

Ridge-regresjon på alle 723 features (4 auto-metrikker + 719 CLIP-tags) mot manuelle ratings. Krever `scores_manual.csv`. Skriver `weights_combined.json`. R²≈0.68 (alpha=100).

**6. Kalibrer separate vekter (alternativ)**

```bash
# Auto-metrikker
uv run scripts/calibrate_auto.py --dry-run
uv run scripts/calibrate_auto.py

# Tags
uv run scripts/calibrate_tags.py --dry-run
uv run scripts/calibrate_tags.py

# Oppdater total
uv run scripts/build_scores.py
```

Brukes hvis `weights_combined.json` ikke finnes. `build_scores.py` faller tilbake på 50/50-snitt av `auto_score` og `tag_score`.

**7. Bygg `scores_total.csv`**

```bash
uv run scripts/build_scores.py
```

Leser alle kildefiler, normaliserer råscorer til 1–10, beregner `total`. Hvis `weights_combined.json` finnes brukes den. Ellers 50/50-snitt av auto og tag. Eneste fil som regenereres fullt – alle kildefiler røres ikke.

## Velg beste bilder for en periode

> **Kjør i:** Git Bash (Windows) eller bash (Linux/WSL2)

```bash
uv run scripts/select_images.py --from 2026-01-01 --to 2026-06-30
uv run scripts/select_images.py --from 2026-01-01 --to 2026-06-30 --count 20
uv run scripts/select_images.py --from 2026-01-01 --to 2026-06-30 --output /tmp/utvalg
```

Henter de N beste bildene innenfor en dato-periode basert på `scores_total.csv`. Manuell rating (`manual`-kolonnen) overstyrer alltid modellscoren (`total`). `--output` kopierer de valgte bildene til angitt mappe.

## Enkeltbilde-debug

> **Kjør i:** Git Bash (Windows) eller bash (Linux/WSL2)

```bash
uv run scripts/scoring/sharpness.py <bildefil>
uv run scripts/scoring/exposure.py <bildefil>
uv run scripts/scoring/brisque.py <bildefil>
uv run scripts/scoring/musiq.py <bildefil>
```

Viser råscore og normalisert score (fra `scores_total.csv`) for ett bilde.
