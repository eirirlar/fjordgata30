# Analyseverktøy

Alle scriptene i denne seksjonen kjøres via `uv run` og trenger **ingen aktivert venv** – uv styrer avhengighetene ad hoc.

## Arealoversikt

> **Kjør i:** Vilkårlig skall (Windows PowerShell/Git Bash eller Linux/WSL2 bash)

```bash
uv run python scripts/arealoversikt.py
```

Leser `forretningsplan/fg30_arealoversikt.csv` og beregner sum kvm per etasje, antall lager-enheter, krypkjeller- og kontorareal, totalt utleibart areal, samt fordeling per størrelseskategori (Micro <2,0 / Standard 2,0–2,4 / Medium+ ≥2,5). Brukes som autoritativ kilde for areal-tall i forretningsplan, finansieringsplan og bankhenvendelse – sørger for at samme tall brukes konsekvent på tvers av dokumenter.

CSV-formatet: Hver etasje starter med en label-rad ("Kjeller", "1. etg" osv.). Numeriske rader lister kvm per lager-enhet. Spesialarealer (krypkjeller, kontor) er ett enkelt tall med tekst-annotasjon i nabocellen.

## Konkurranseanalyse

> **Kjør i:** Vilkårlig skall (Windows PowerShell/Git Bash eller Linux/WSL2 bash)

```bash
uv run python scripts/analyse_konkurrentpriser.py
```

Leser prisdata fra `data/konkurrent_priser.csv` og beregner vektet gjennomsnittspris (kr/kvm/mnd) per konkurrent, normert til FG30s typiske bodstørrelse (2,1 m²). Vektingen er Gaussisk – enheter nær 2,1 m² teller mest. Volumkorreksjoner anvendes for skrå tak og høy takhøyde. Skriver rapport til `data/konkurrent_analyse.md`.

Parametere (Gaussisk bredde, volum-korreksjonsfaktorer) justeres i `data/comp_weights.conf`.

## Ekstrahere bilder fra tegnings-PDFer

> **Kjør i:** Vilkårlig skall (Windows PowerShell/Git Bash eller Linux/WSL2 bash)

```bash
uv run --with pymupdf python scripts/extract_tegninger.py --list     # settene, og om PDF-en finnes
uv run --with pymupdf python scripts/extract_tegninger.py            # alle sett der PDF-en finnes
uv run --with pymupdf python scripts/extract_tegninger.py --only E-16-E-22
```

Gjør hver side i arkitektens PDF-er om til PNG (200 DPI) i `tegninger/`. Filnavnet følger mønsteret `<prefiks>_E-XX_<beskrivelse>.png`. E-nummeret og tittelteksten leses fra PDF-en. Side 1 i hvert sett er omslaget og navngis med E-området (`E-01-E-04_omslag_<kategori>`). E-27, D-01 og D-02 er enkeltark uten omslag. D-01 og D-02 har ikke E-nummer, så arknummer og beskrivelse står i tabellen i scriptet (`sheet`, `desc`).

- **PNG-ene ligger i git** og er grunnlaget i repoet. De er trukket ut av PDF-ene på samme måte som bildene i en PDF-avskrift, og det er tungvint å hente PDF-ene og trekke dem ut på nytt (byggherren 2026-12-07).
- **Bare nyeste versjon av hvert ark ligger i git.** Tabellen `SOURCES` i scriptet sier hvilken PDF hvert sett kommer fra, og hvilket prefiks det får:

  | Sett | Kilde (Drive, «Minilager/Rammesøknad/») | Prefiks |
  |---|---|---|
  | E-1–E-4 fasader eksisterende | Vedlegg E (tegninger) | 2026-05-12 |
  | E-5–E-8 fasader planlagt | Tilleggsdokumentasjon (24.09.2026) | 2026-09-24 |
  | E-9–E-15 planer eksisterende | Tilleggsdokumentasjon (24.09.2026) | 2026-09-24 |
  | E-16–E-22 planer planlagt | Tilleggsdokumentasjon (24.09.2026) | 2026-09-24 |
  | E-23–E-24 snitt eksisterende | Vedlegg E (tegninger) | 2026-05-12 |
  | E-25–E-26 snitt planlagt | Tilleggsdokumentasjon (24.09.2026) | 2026-09-24 |
  | E-27 prinsipp løftet drager | Tilleggsdokumentasjon (24.09.2026) | 2026-09-24 |
  | D-01 situasjonskart | Tilleggsdokumentasjon (24.09.2026) | 2026-09-24 |
  | D-02 situasjonsplan | Tilleggsdokumentasjon (24.09.2026) | 2026-09-24 |

  Prefikset er datoen settet ble sendt inn med rammesøknaden. Datoen i tittelfeltet kan være eldre (14.08.2026 for E-16).
- **Kilde-PDF-ene** leses fra Drive-speilet i `temp/drive_fjordgata30/` og hentes med `drive_fetch.py --select prosjektering/kjeller/drive_utvalg.txt`, som krever tillatelse til Drive. Det ligger ingen PDF-er i `tegninger/` (slettet 2026-12-07, alle med kopi på Drive).
- **Kommer det en ny versjon av et sett:** endre kilden og prefikset i `SOURCES`, kjør med `--only`, og bytt ut de gamle PNG-ene i git, så det bare ligger én versjon av hvert ark.

PyMuPDF hentes som engangs-avhengighet av `uv run --with pymupdf` – ingen installasjon nødvendig på forhånd. Skriptet er idempotent: re-kjøring overskriver eksisterende PNG-er.
