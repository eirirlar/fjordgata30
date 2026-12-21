# Fjordgata 30

Prosjektrepo for rehabilitering av Fjordgata 30 til minilager. Se `CLAUDE.md` for prosjektkontekst og `TASKS.md` for oppgaveliste.

Denne README-en er en lenkeindeks til dokumentasjonen under `docs/` + en rask oppstart. Detaljer per verktøy ligger i egne tematiske filer.

## Dokumentasjon

| Dokument | Innhold |
|---|---|
| [`docs/oppsett.md`](docs/oppsett.md) | Førstegangsoppsett per maskin: `uv`, systemverktøy (ImageMagick m.fl.), Pandoc, WhisperX |
| [`docs/aktivering.md`](docs/aktivering.md) | Det som må gjøres per terminalvindu (Python-scriptene trenger ingen aktivering) |
| [`docs/bildescoring.md`](docs/bildescoring.md) | Bruk av bildescoring-pipelinen, inkl. henting fra Google Drive (`fetch_images.py`) |
| [`docs/referanse.md § Drive-uttrekk`](docs/referanse.md#drive-uttrekk-drive_fetchpy) | Liste og nedlasting av utvalgte Drive-filer (`drive_fetch.py`), f.eks. kildegrunnlaget for kjelleren |
| [`docs/referanse.md § Figurer og tegninger`](docs/referanse.md#figurer-og-tegninger-build_figurespy) | Lage figurene og tegningene som ikke ligger i git (`build_figures.py`), og hvilke inndata fra Drive og `temp/` de trenger |
| [`docs/transkribering.md`](docs/transkribering.md) | Transkribering av lydopptak med WhisperX |
| [`docs/dokumentkonvertering.md`](docs/dokumentkonvertering.md) | Pandoc → docx/pdf med mermaid-diagrammer, og PDF med KodeWorks-malen (`build_kodeworks_pdf.py`) |
| [`docs/analyseverktoy.md`](docs/analyseverktoy.md) | Arealoversikt, konkurranseanalyse, PDF-tegninger |
| [`docs/referanse.md`](docs/referanse.md) | Dataflyt, datafiler, kode-mappestruktur, kjente feil |
| [`docs/mappestruktur.md`](docs/mappestruktur.md) | Prosjektets dokument-/leveransemapper |
| [`docs/interessenter.md`](docs/interessenter.md) | Stakeholder-oversikt |
| [`docs/prosjektteam.md`](docs/prosjektteam.md) | Prosjektteamet: hvem som gjør hva (byggherre, egne ansatte, koordinator, rådgivere), og hvordan de omtales i leveranser |
| [`docs/tokenforbruk.md`](docs/tokenforbruk.md) | Tokenforbruk i Claude Code: måling, årsaker, tiltak og innstillinger utenfor repoet. Ny måling med `scripts/token_usage.py` |
| [`docs/arbeidsregler/`](docs/arbeidsregler/) | Utdyping av arbeidsreglene i `CLAUDE.md` |

## Rask oppstart

Prosjektet dekker fire arbeidsverktøy:

| Verktøy | Formål | Miljø |
|---|---|---|
| Bildescoring | Henting av arbeidsbilder fra Google Drive og automatisk kvalitetsscoring | Windows (Git Bash / PowerShell) eller Linux |
| Dokumentkonvertering | Markdown → docx/pdf med mermaid-diagrammer, og PDF i KodeWorks-profil via `../kodeworks/docs` | Windows (Git Bash anbefalt) eller Linux |
| Transkribering | Lydopptak → tidsstemplet undertekst med taler-ID | **WSL2/Linux** (ikke Windows direkte) |
| Analyseverktøy | Arealoversikt, konkurransepriser, PDF-tegninger | Windows eller Linux (`uv run`) |

**Python uten venv:** Alle Python-scripts kjøres med `uv run scripts/<navn>.py`. Avhengighetene står i en header øverst i hvert script (PEP 723), og uv lager miljøene i sin egen cache i hjemmemappa, så Windows og WSL2 får hvert sitt uten aktivering. Hele bildeflyten kjøres med `uv run scripts/score_all.py --fetch`. Bilder som fjernes fra Drive, fjernes også fra kjeden (karantene i `temp/bilder/removed/`). Navneregisteret `data/image_register.json` ligger i git sammen med score-CSV-ene, så en frisk checkout gir samme navn og ikke scorer noe på nytt. Tester: `uv run --with pytest --with pillow pytest tests`, se [`docs/bildescoring.md`](docs/bildescoring.md#tester). Se [`docs/oppsett.md § 1.2`](docs/oppsett.md#12-bildescoring).

## Miljøer og valg av skall

Prosjektet må fungere på tvers av flere miljøer. Standardvalg per verktøy:

| Verktøy | Anbefalt skall | Alternativ | Begrensning |
|---|---|---|---|
| Bildescoring | Git Bash på Windows | PowerShell, Linux bash | – |
| Pandoc + mermaid-filter | **Git Bash på Windows** (må ha `.cmd`-endelse på filter) | PowerShell/CMD (uten `.cmd`), Linux bash | – |
| WhisperX | WSL2 med Ubuntu | Native Linux | **Fungerer ikke i Windows-native shell** (Git Bash/PowerShell/CMD) |
| Analyseverktøy | Vilkårlig – kjøres via `uv run scripts/<navn>.py` | – | – |

Cygwin frarådes – stier som `/cygdrive/c/...` er inkompatible med resten av oppsettet. Bruk Git Bash for Windows-arbeid.

### Skall-markører brukt i dokumentasjonen

Kodeblokker i `docs/`-filene er merket med **hvilket skall de skal kjøres i** på linjen rett over. Betydningen:

| Markør | Skall |
|---|---|
| `Kjør i: PowerShell (Windows, som administrator)` | PowerShell startet med «Kjør som administrator» |
| `Kjør i: PowerShell / CMD (Windows)` | Vanlig PowerShell- eller CMD-vindu på Windows |
| `Kjør i: Git Bash (Windows)` | MINGW64-terminal fra Git for Windows |
| `Kjør i: WSL2 Ubuntu (eller native Linux)` | Linux-shell – enten WSL2 på Windows eller native Linux |
| `Kjør i: Git Bash (Windows) eller bash (Linux/WSL2)` | Cross-platform bash-kommando – begge fungerer |
| `Kjør i: Vilkårlig skall` | Kjører uendret i alle skall på begge plattformer (typisk `uv run …`) |
