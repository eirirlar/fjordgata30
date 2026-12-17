# Bildescoring

Pipelinen henter bilder fra Google Drive til `temp/bilder/` (git-ignorert, satt i `config.json`), prosesserer bildene, scorer dem med flere modeller, kalibrerer mot manuelle ratings, og produserer en samlet score per bilde. Se [Dataflyt](referanse.md#dataflyt) for oversikt.

**Hent nye bilder fra Drive** (gjøres også av `score_all.py --fetch`):

```bash
uv run scripts/fetch_images.py --dry-run   # vis hva som hentes
uv run scripts/fetch_images.py             # hent
```

Drive-mappene står i `config.json` under `drive_folders`. Mappe nummer N i listen speiles, med undermapper, til `temp/bilder/extracted/bilder<N>/`. Nye mapper legges til **sist** i listen, ellers skifter etikettene. Bare bildefiler hentes. Hver kjøring lister alle filene i mappene (noen få kall mot Drive) og sammenligner med henteloggen `temp/bilder/.drive_sync.json`. Nye og endrede filer (ny `md5`) hentes. En fil som er flyttet eller omdøpt på Drive, flyttes lokalt og hentes ikke på nytt. En fil som er borte fra Drive, fjernes, se [Bilder som fjernes fra Drive](#bilder-som-fjernes-fra-drive). Det finnes ingen startdato: alle filer i mappene som ikke står i loggen, hentes, uansett hvor gamle de er. Flagg: `--since YYYY-MM-DD` (frivillig filter for én kjøring: nye filer lastet opp og endret før datoen hentes ikke nå, men av neste kjøring uten flagget), `--folder bilder1` (bare én mappe, uten fjerning), `--force`, `--confirm-removals`. Innlogging: se [oppsett.md § 1.2](oppsett.md#12-bildescoring).

Zip-arkiver lagt manuelt i `temp/bilder/` behandles fortsatt, men et bilde som bare ligger i en zip eller som løs fil i `extracted/`, kan ikke fjernes via Drive. `process_images.py --retire-local-copies` flytter slike lokale kopier til `removed/` når innholdet også ligger på Drive.

## Bilder som fjernes fra Drive

Et bilde som slettes, legges i papirkurven eller flyttes ut av mappene på Drive, fjernes fra hele kjeden ved neste `score_all.py --fetch`. Ingenting slettes. Alt flyttes til karantene:

1. **Henting:** originalen tas ut av henteloggen og flyttes til `temp/bilder/removed/<dato>/extracted/...`.
2. **Behandling:** et navn pensjoneres når ingen original med samme sjekksum finnes lokalt, og originalens md5 heller ikke står i henteloggen. Det skjer bare når alle Drive-mappene har en vellykket henting. Bildet flyttes til `removed/<dato>/processed/`. Navnet står under `retired` i `data/image_register.json` og gis aldri til et annet bilde. Kommer bildet tilbake på Drive (samme sjekksum), får det samme navn igjen. Et nytt bilde fra samme sekund får neste løpenummer, også når det er samme motiv i en annen oppløsning, for eksempel originalen til en slettet nedskalert kopi. Pipelinen sammenligner ikke bilder på likhet, fordi serie- og HDR-bilder også er tatt i samme sekund. Navnet er en stabil ID (tidspunkt og løpenummer), ikke en påstand om at bildene er ulike. Et bilde som bare mangler lokalt (ikke hentet eller konvertert ennå), beholder navnet.
3. **Scoring:** `score_auto.py`, `score_ram.py` og `score_clip.py` fjerner først radene for pensjonerte navn i `data/image_register.json`. Et bilde som bare mangler lokalt, beholder radene sine. Manuelle scorer flyttes til `data/scores_manual_archive.csv`. Kalibreringen og totalscoren kjøres deretter på nytt automatisk, fordi CSV-ene er endret.
4. **Referanser:** til slutt lister `check_image_refs.py` filer i repoet (`.md`, `.json`, `.csv`) som nevner et fjernet bilde ved navn eller Drive-ID. `--verbose` viser hver linje.

Alt som fjernes, logges i `temp/bilder/removed/removed.json`.

**Sikringer:**

- Feiler listingen av en mappe, avslutter hentingen med feil uten å endre noe, og `score_all.py` stopper.
- Med `--folder` fjernes ingenting, fordi en fil kan være flyttet til en annen mappe.
- Forsvinner mer enn 50 bilder, eller mer enn 10 % (og flere enn 5), i ett steg, stopper steget med kode 3. Se på lista, og kjør `score_all.py --fetch --confirm-removals` hvis det er riktig.
- `score_all.py --fetch --dry-run` viser hva som ville skjedd, uten å endre noe. Hvert steg ser da bare det som ligger lokalt, så behandlingen og scoringen viser ikke virkningen av fjerningene i hentingen.

`stokker_bilder.py csv` utelater rader for bilder med pensjonert navn i `stokker_bilder.csv`, men beholder dem i `stokker.json` med feltet `fjernet`. En stokk der originalen ble fjernet mens en identisk kopi ble beholdt, lenkes til kopien.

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
  - kalibrering: kjørt, 384 manuelt vurderte bilder, R² 0.691
  - totalscore: oppdatert, 2784 bilder
```

- **Bilder:** behandling, råscore, RAM og CLIP kjenner igjen bilder de har håndtert før (sjekksum av originalen, filnavn i CSV-ene), og laster ikke PyTorch eller modellene når det ikke er noe nytt.
- **Manuelle vurderinger:** kalibreringen og totalscoren lagrer sjekksummen av filene de leser i `data/scoring_state.json`. Er `scores_manual.csv` (eller en annen av filene) endret siden sist, kjøres de automatisk. Ingenting må gjøres for hånd. `--force` kjører dem uansett.
- **CLIP-scorene er lokale:** `data/scores_clip.csv` ligger ikke i git (fila er over 60 MB) og lages av `score_clip.py` på hver maskin. Verdiene kan avvike litt fra maskin til maskin, så kalibreringen og totalscoren følger ikke fila. De følger i stedet bildene (`scores_auto.csv`), taggene (`scores_ram.csv`), vurderingene, vektene og parameterne, som ligger i git. Må de kjøres, krever de at CLIP-fila finnes og har en score for hvert bilde og hver tagg. Ellers stopper de med feil uten å skrive noe, for eksempel når `score_clip.py` ble avbrutt.

Stegene er: (`fetch_images.py` →) `process_images.py` → `score_auto.py` → `score_ram.py` → `score_clip.py` → `calibrate_combined.py` → `build_scores.py` → `check_image_refs.py`. `--dry-run` og `--confirm-removals` sendes videre til stegene som kan fjerne noe, se [Bilder som fjernes fra Drive](#bilder-som-fjernes-fra-drive).

## Enkeltsteg

Enkeltstegene kjøres også med `uv run scripts/<navn>.py`.

**1. Prosessere bilder**

```bash
uv run scripts/process_images.py
uv run scripts/process_images.py --dry-run  # vis hva som ville blitt konvertert
```

Pakker ut `.zip`-arkiver fra `temp/bilder/`, tar med bilder hentet fra Drive, og konverterer til prosesserte JPEG (~500 kB). Steg 3 i utskriften finner ut hvilke originaler som er nye (fremdrift per 250 bilder), og skriver antall kjente og nye før noe konverteres. Steg 4 konverterer bare de nye, med `(n/N)` per bilde. `--verbose` viser én `SKIP`-linje per kjent original. En original som står i sjekksum-registeret, brukes uten å se på filen, så sjekken går raskt også i WSL mot `/mnt/c`. Unntak: hentingsloggen fra Drive har ny `md5` for filen (bildet er endret på Drive), eller et zip-arkiv ble pakket ut på nytt. `--rescan` sjekker størrelse og endringstid for alle originalene, for eksempel etter at noe er endret for hånd i `extracted/`. Antallet originaler kan være høyere enn antallet bilder i `processed/`, fordi samme bilde kan ligge flere steder (for eksempel både i en zip og fra Drive); utskriften sier hvor mange slike kopier det er. Utpakkede/hentede originaler: `temp/bilder/extracted/`. Prosesserte bilder: `temp/bilder/processed/`. Krever ImageMagick (`magick` på Windows, `convert` på Linux).

Navngiving er stabil og lik for alle: navneregisteret `data/image_register.json` ligger i git og kobler sjekksummen (SHA256) til hver original med filnavnet i `processed/` og md5-en på Drive, og har listen over pensjonerte navn. Score-CSV-ene i `data/` bruker filnavnet som nøkkel, så registeret og CSV-ene må committes sammen. `processed/.source_hashes.json` er bare en lokal hurtigbuffer (størrelse, endringstid og sjekksum per original). En original som er behandlet før, hoppes over. Nye bilder i samme sekund som et eksisterende får neste ledige løpenummer, i rekkefølge etter sjekksum (ikke filsystemets rekkefølge), og nye bilder uten dato får neste ledige `UNPARSABLE_DATE`-nummer. Dato leses fra EXIF (Pillow, deretter ImageMagick for HEIC), ellers fra zip-metadata eller Drive. Mangler registeret mens `processed/` har bilder, stopper scriptet i stedet for å dele ut navn på nytt. Hent det da fra git. Prosesserte bilder uten original står i registeret med sjekksummen til den prosesserte fila. Når den sjekksummen alt har et navn, er nøkkelen `orphan:<navn>`. De pensjoneres aldri automatisk og beholder score-radene. De 107 slike bildene fra 2026-12-08 (fra eldre zip-filer og fra den slettede Drive-mappa `processed`) viste seg å være kopier av bilder som har original på Drive. De ble pensjonert 2026-12-17 og flyttet til `removed/2026-12-17/processed/`. I `retired` viser feltet `copy_of` hvilket bilde kopien hørte til. De manuelle vurderingene av kopiene står nå på dette bildet.

**Frisk checkout:** `score_all.py --fetch` henter originalene og konverterer dem til de samme navnene (konverteringen er byte-identisk). Råscore og RAM scorer ingenting på nytt, fordi radene finnes i `data/`. `score_clip.py` lager `scores_clip.csv` fra bunnen av (ca. 4 minutter for 2 000 bilder på CPU). Kalibrering og totalscore hoppes over, fordi filene de følger er uendret, så vektene og totalscorene er de samme som i git.

**2. Råscore bilder – sharpness, exposure, BRISQUE, MUSIQ**

```bash
uv run scripts/score_auto.py
uv run scripts/score_auto.py --limit 10  # test
```

Skriver råscorer til `scores_auto.csv`. Idempotent. Fjerner først rader for bilder som ikke finnes i `processed/` lenger, og flytter manuelle scorer for dem til `scores_manual_archive.csv`. MUSIQ tar 1–3 sek/bilde.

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

Leser alle unike tags fra `scores_ram.csv`, scorer hvert bilde mot alle tags med CLIP. Skriver til `scores_clip.csv`, som er lokal og ikke ligger i git (se over). Inkrementell og idempotent: nye bilder scores mot hele vokabularet, eksisterende bilder backfilles automatisk mot tags de mangler (typisk pga. nye tags som dukker opp når nye bilder tags-es av RAM). Ingen manuell inngripen kreves når vokabularet vokser – `--force` trengs bare hvis du vil scrap-e alt (f.eks. bytte CLIP-modell).

**5. Kalibrer kombinert modell (anbefalt)**

```bash
uv run scripts/calibrate_combined.py --dry-run  # se R² uten å skrive
uv run scripts/calibrate_combined.py             # skriv weights_combined.json
uv run scripts/build_scores.py                   # oppdater scores_total.csv
```

Begge hopper over kjøringen når filene de leser er uendret siden sist (se over). Bruk `--force` for å kjøre likevel.

Ridge-regresjon på 4 auto-metrikker og CLIP-scoren for hver tagg i `scores_ram.csv` (830 features per 2026-12-17) mot manuelle ratings. Taggene hentes fra `scores_ram.csv`, ikke fra CLIP-fila: en lokal CLIP-fil kan ha tagger som ikke lenger er i vokabularet, og de ville gitt andre features på hver maskin. Krever `scores_manual.csv` og en fullstendig `scores_clip.csv`. Skriver `weights_combined.json`. R²≈0.69 (alpha=100).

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

## Tester

```bash
uv run --with pytest --with pillow pytest tests                       # enhetstester, ca. 20 sekunder
FG30_CHAIN=1 uv run --with pytest --with pillow pytest tests/test_chain.py -s   # hele kjeden, flere minutter
```

Testene bruker aldri `temp/bilder`, `data/` eller Drive. `FG30_CONFIG` peker på en `config.json` i en midlertidig mappe (`bilder_dir`, `data_dir`), og `FG30_FAKE_DRIVE` gir hentingen en falsk listing. Enhetstestene dekker avstemmingen mot henteloggen, pensjonering av navn, opprydding i score-CSV-ene og terskelen. `test_clip_local.py` kjører kalibreringen og totalscoren: frisk checkout uten CLIP-fil, CLIP-verdier fra en annen maskin, ny vurdering, avbrutt CLIP-kjøring, ny tagg og nytt bilde. Kjedetesten kjører `score_all.py` med de ekte modellene på 30 testbilder: sletting, flytting, gjenoppretting, nytt bilde i samme sekund, listing som feiler, `--dry-run`, zip-fil, terskel og to like kjøringer på rad, og frisk checkout uten CLIP-fila. Den krever ImageMagick.

Samme oppsett kan kjøre pipelinen mot en kopi av ekte data: lag en `config.json` med `bilder_dir` og `data_dir` til kopien, og kjør med `FG30_CONFIG=<sti> uv run scripts/score_all.py --fetch --dry-run`.
