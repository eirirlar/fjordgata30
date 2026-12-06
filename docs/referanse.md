# Referanse – dataflyt, datafiler, kjente feil

Teknisk referanse for bildescoring-pipelinen og dokumentkonvertering. For prosjektets dokumenter og mapper (`bakgrunn/`, `leveranser/`, `stotte/`, osv.), se [mappestruktur.md](mappestruktur.md).

## Dataflyt

Bildescoring-pipelinen:

```mermaid
flowchart TD
    DRV["Google Drive (config.json: drive_folders)"]
    FI["fetch_images.py"]
    ZIP["temp/bilder/*.zip"]
    EXT["temp/bilder/extracted/"]
    PI["process_images.py"]
    IMGS["processed/*.jpg"]
    SA["score_auto.py"]
    SR["score_ram.py"]
    SC["score_clip.py"]
    AUTO["scores_auto.csv"]
    RAM["scores_ram.csv"]
    CLIP["scores_clip.csv"]
    MAN["scores_manual.csv"]
    CAL["calibrate_combined.py"]
    W["weights_combined.json"]
    BS["build_scores.py"]
    TOT["scores_total.csv"]

    DRV --> FI --> EXT
    ZIP --> PI
    EXT --> PI --> IMGS
    IMGS --> SA --> AUTO
    IMGS --> SR --> RAM --> SC --> CLIP
    AUTO & CLIP & MAN --> CAL --> W
    AUTO & W --> BS --> TOT

    subgraph score_all.py
        PI; SA; SR; SC; CAL; BS
    end
```

## Datafiler

Alle datafiler ligger i `data/`.

### `team.json` — autoritativt register over ressurspersoner og organisasjoner

Strukturert JSON med fire seksjoner:

- `personer` – ressurspersoner med rolle, organisasjon, kontaktinfo og hvor de er nevnt
- `organisasjoner` – samarbeidende firma og deres rolle i FG30
- `myndigheter_og_tilskuddsorgan` – tilskuddsgivere, kommunale/statlige etater
- `forhandsinteressenter` – aktører som har meldt interesse for utleieflate

Dokumenter som omtaler personer eller organisasjoner skal henvise til denne filen som autoritativ kilde for navn, roller og kontaktinfo. Eventuelle uoverensstemmelser rettes her først, deretter i kildedokumentet.

### `scores_auto.csv` — append-only, skrives av `score_auto.py`

| Kolonne | Beskrivelse |
|---|---|
| `filnavn` | Bildefilnavn, f.eks. `20260620_080001.jpg` |
| `sharpness_raw` | Laplacian-varians (0–∞, høyere = skarpere) |
| `exposure_raw` | Clipping-andel (0.0–1.0, lavere = bedre eksponering) |
| `brisque_raw` | BRISQUE-score (0–100, lavere = bedre teknisk kvalitet) |
| `musiq_raw` | MUSIQ-SPAQ-score (0–100, høyere = bedre estetisk kvalitet) |

### `scores_manual.csv` — fylles ut manuelt

| Kolonne | Beskrivelse |
|---|---|
| `filnavn` | Bildefilnavn |
| `score` | Manuell rating 1–10 (tom = ikke ratet ennå) |

### `scores_ram.csv` — long format, append-only, skrives av `score_ram.py`

| Kolonne | Beskrivelse |
|---|---|
| `filnavn` | Bildefilnavn |
| `tag` | Ord RAM+ har gjenkjent i bildet, f.eks. `beam`, `debris`, `pipe` |

Én rad per bilde per tag. Et bilde kan ha 5–20 rader.

### `scores_clip.csv` — long format, append-only, skrives av `score_clip.py`

| Kolonne | Beskrivelse |
|---|---|
| `filnavn` | Bildefilnavn |
| `tag` | Tag fra vokabularet (alle unike tags fra `scores_ram.csv`) |
| `clip_score` | Cosine-similaritet mellom bilde og tag (ca. 0.1–0.4) |

Hvert bilde har én rad per tag i hele vokabularet (719 tags × 1258 bilder = 904 502 rader).

### `scores_total.csv` — regenereres fullt av `build_scores.py`

| Kolonne | Beskrivelse |
|---|---|
| `filnavn` | Bildefilnavn |
| `sharpness` | Normalisert sharpness 1–10 (p5/p95) |
| `exposure` | Normalisert exposure 1–10 (p5/p95, invertert) |
| `brisque` | Normalisert BRISQUE 1–10 (p5/p95, invertert) |
| `musiq` | Normalisert MUSIQ 1–10 (p5/p95) |
| `tag_score` | Score fra `weights_tags.json` (referanse, brukes ikke i total hvis combined finnes) |
| `total` | Endelig score 1–10 – fra combined-modell hvis `weights_combined.json` finnes, ellers 50/50 auto+tag |
| `manual` | Manuell rating 1–10 (tom hvis ikke ratet) – for kvalitetskontroll mot modellscoren |

### `weights_auto.json` — skrives av `calibrate_auto.py`

Lineære regresjonskoeffisienter for de 4 auto-metrikk-scorene + intercept.

### `weights_tags.json` — skrives av `calibrate_tags.py`

Ridge-regresjonskoeffisienter for alle 719 CLIP-tags + intercept.

### `weights_combined.json` — skrives av `calibrate_combined.py`

Ridge-regresjonskoeffisienter for alle 723 features (4 auto + 719 tags). Inneholder scaler-parametrene (`mean`, `std`) per feature siden features StandardScales før regresjon. Format:

```json
{
  "intercept": 5.42,
  "features": {
    "sharpness": {"mean": 5.1, "std": 2.3, "coef": 0.18},
    "debris":    {"mean": 0.21, "std": 0.04, "coef": 0.12}
  }
}
```

## Mappestruktur – kode og data

```
fjordgata30/
├── CLAUDE.md                  – prosjektkontekst for AI
├── TASKS.md                   – oppgaveliste med status
├── README.md                  – oversikt + lenker til docs/
├── config.json                – konfigurasjon (bilder_dir, drive_folders)
├── scripts/
│   ├── score_all.py        – kjør hele pipelinen i sekvens
│   ├── fetch_images.py        – hent nye/endrede bilder fra Google Drive
│   ├── drive_fetch.py         – ls -R-liste og nedlasting av et utvalg fra Drive-mappa «Fjordgata 30» (til temp/)
│   ├── ifc_inspect.py         – etasjer og elementer (mål, materialer, plassering) fra en IFC-modell
│   ├── xlsx_to_md.py          – regneark til Markdown-tabeller
│   ├── kjeller_graveplan.py   – graveplan K-400, snitt K-401/K-402 og gravevolum for kjelleren
│   ├── kjeller_beregninger.py – oppdrift, fundamenter, tidevannsvindu, støpetrykk, innstrømning og glidning for kjelleren
│   ├── kjeller_skraaning.py   – snitt Fjordgata–kanalen og global stabilitet (Bishop) for kjelleren
│   ├── kjeller_laster.py      – laster fra bygget før, etter og i drift som minilager, per sone
│   ├── ifc_egenvekt.py        – volum og egenvekt fra IFC per etasje, sone og materiale
│   ├── kjeller_egenvekt_for.py – egenvekt før ombyggingen i tonn, med korreksjoner av IFC-uttrekket
│   ├── pdf_inventory.py       – oversikt over PDF-er i git: kan lages på nytt, finnes på Drive, eller må lastes opp
│   ├── pdf_drive_match.py     – PDF-er mot Drive med MD5: hvor originalen ligger, med Drive-ID (krever tillatelse til Drive)
│   ├── kjeller_tegninger.py   – tegningene K-100–K-500 for kjelleren (plan, snitt, detaljer, føringer)
│   ├── process_images.py      – bildeprosessering (originaler → JPEG)
│   ├── score_auto.py          – råscoring, skriver scores_auto.csv
│   ├── score_ram.py           – RAM-tagging, skriver scores_ram.csv
│   ├── score_clip.py          – CLIP-scoring, skriver scores_clip.csv
│   ├── calibrate_auto.py      – kalibrering auto-metrikker, skriver weights_auto.json
│   ├── calibrate_tags.py      – kalibrering tags, skriver weights_tags.json
│   ├── calibrate_combined.py  – kombinert kalibrering, skriver weights_combined.json
│   ├── build_scores.py        – beregner scores_total.csv
│   ├── select_images.py       – velg beste bilder for en tidsperiode
│   ├── transcribe_audio.py    – WhisperX-transkribering av lydfiler i referat/nye/
│   ├── analyse_konkurrentpriser.py – vektet konkurranseanalyse, skriver konkurrent_analyse.md
│   ├── arealoversikt.py            – summerer arealer fra fg30_arealoversikt.csv (autoritativ kilde)
│   ├── extract_tegninger.py        – rasteriserer PDF-tegninger til PNG i tegninger/
│   ├── build_kodeworks_pdf.py      – bygger Markdown-rapport til PDF med KodeWorks-malen (../kodeworks/docs)
│   ├── config.py              – leser config.json, eksponerer BILDER_DIR/PROCESSED_DIR/EXTRACTED_DIR/DRIVE_FOLDERS
│   └── scoring/               – moduler per metrikk (sharpness, exposure, brisque, musiq)
├── data/                      – alle datafiler (scores + weights + konkurranseanalyse)
│   ├── scores_auto.csv
│   ├── scores_manual.csv
│   ├── scores_ram.csv
│   ├── scores_clip.csv
│   ├── scores_total.csv
│   ├── weights_auto.json
│   ├── weights_tags.json
│   ├── weights_combined.json
│   ├── konkurrent_priser.csv        – prisdata per konkurrent (kilde + proveniensmetadata)
│   ├── konkurrent_analyse.md        – generert rapport (analyse_konkurrentpriser.py)
│   └── comp_weights.conf            – parametere for konkurranseanalysen (Gaussisk bredde, etc.)
├── bakgrunn/                  – søknader, lovverk, bakgrunnsdokumenter (se docs/mappestruktur.md for undermapper)
├── saker/                     – indekser for flerdomene-saker (tvangsmulkt, kjeller-ra)
├── forretningsplan/           – forretningsplan, MVA-vurderinger og markedsdata
│   ├── forretningsplan.md          – fullstendig forretningsplan (bankpresentasjon)
│   ├── mva_strategi.md          – MVA-strategi og alternativer
│   ├── fg30_selskapsstruktur_mva.md     – bygge-AS vs. drifts-AS: MVA-konsekvenser (T76)
│   ├── fg30_konkurrentanalyse_valet.md  – detaljert analyse av Vinden, Box2Box, Stash (T79)
│   ├── konkurrentanalyse_og_markedsdata.md             – konkurrentanalyse og markedsdata Trondheim
│   ├── kilde_mva_regelverk.md           – lovhenvisninger og prinsipputtalelser
│   └── lover/                           – nedlastede lovtekster og prinsipputtalelser (verbatim)
│       ├── mval_2-1_registreringsplikt.md
│       ├── mval_2-3_frivillig_registrering.md
│       ├── mval_3-11_fast_eiendom.md
│       ├── mval_8-1_fradragsrett.md
│       ├── mval_8-2_forholdsvis_fradrag.md
│       ├── mval_8-6_tilbakegaende_avgiftsoppgjor.md
│       ├── mval_9-1_kapitalvarer.md
│       ├── mval_9-4_justeringsperiode.md
│       ├── prinsipputtalelse_2014_minilager.md
│       └── skatteklagenemnda_datasenter_2020.md
├── tegninger/                 – arkitekttegninger (PDF + PNG per side)
│   ├── *.pdf                              – kilde-PDFer fra SAHAA (rammesøknadsvedlegg, IG-vedlegg osv.)
│   └── 2026-05-12_E-XX_*.png              – rasteriserte enkelttegninger (ekstrahert med extract_tegninger.py)
├── stotte/                    – tilskuddsdata og støttesøknader
│   ├── project_cards.json               – strukturerte tilskuddsdata (alle ordninger)
│   ├── fg30_skattefunn_vurdering.md     – SkatteFunn vurdering og søknadsskisse (T70)
│   └── fg30_innovasjon_norge_vurdering.md – Innovasjon Norge virkemidler og søknadsskisse (T71)
└── referat/                   – møtereferater
```

Bildemapper (i prosjektet, git-ignorert; plassering styres av `bilder_dir` i `config.json`):

```
temp/bilder/
├── *.zip                  – manuelt nedlastede arkiver fra Google Drive (valgfritt)
├── .drive_sync.json       – hentelogg fra fetch_images.py (siste henting per mappe, filer)
├── extracted/             – utpakkede originaler fra zip
│   ├── .zip_hashes.json   – sjekksum per zip, så uendrede arkiver ikke pakkes ut igjen
│   └── bilder<N>/         – originaler hentet fra Drive-mappe N i config.json
└── processed/             – prosesserte bilder (output fra process_images.py)
    └── .source_hashes.json – sjekksum av original → filnavn i processed/
```

`secrets/` (git-ignorert) holder OAuth-klienten `credentials.json` og `token.json` for Drive-innlogging.

## Drive-uttrekk (`drive_fetch.py`)

Henter metadata for hele Drive-mappa «Fjordgata 30» (delt disk) i én flat liste og bygger mappetreet fra `parents`. Innlogging som `fetch_images.py`: `secrets/credentials.json` og `secrets/token.json` (bare lesetilgang).

```bash
# ls -R-liste med størrelse og dato (standard: temp/drive_fjordgata30_ls-R.txt)
uv run scripts/drive_fetch.py --list [--out temp/<fil>.txt]

# last ned et utvalg (standard mål: temp/drive_fjordgata30/)
uv run scripts/drive_fetch.py --select prosjektering/kjeller/drive_utvalg.txt [--dest <mappe>] [--dry-run] [--force]
```

- **Utvalgsfil:** én Drive-sti per linje, relativt til «Fjordgata 30». Mapper slutter med `/` og tar med alt under. Linjer som starter med `#` ignoreres. Google Dokumenter, Regneark og Presentasjoner står med Drive-navnet uten filendelse og eksporteres til `.docx`, `.xlsx` og `.pptx` (Tegninger til `.pdf`).
- **Samme navn i samme mappe:** bare den nyeste filen tas med.
- **Filtid:** settes lik «sist endret» på Drive. Filer med samme størrelse og filtid lastes ikke ned på nytt (`--force` overstyrer).
- **Rotmappe:** to mapper på den delte disken heter «Fjordgata 30». Standard er prosjektmappa (ID i scriptet). `--root` tar navn, ID eller URL.
- **Eksporterte Google-filer:** md5 varierer mellom nedlastinger (zip-tidsstempler), selv om innholdet er likt.
- Alt havner i `temp/`, som ikke er i git.

### Kildegrunnlaget for kjelleren på en ny maskin

Konverteringene ligger i repoet: `bakgrunn/kjeller/` og andre `bakgrunn/`-filer som står i `prosjektering/kjeller/kilder.md`, tegninger i `tegninger/`, og fillista for Drive i `bakgrunn/2026-12-01_drive_filliste_fjordgata30.txt`. Originalene (PDF, docx, xlsx, IFC) ligger bare på Drive og i `temp/`, og hentes slik:

1. Legg OAuth-klienten i `secrets/credentials.json` (se `docs/bildescoring.md` om Drive-oppsett). Første kjøring åpner nettleseren og skriver `secrets/token.json`.
2. `uv run scripts/drive_fetch.py --select prosjektering/kjeller/drive_utvalg.txt` henter alt som ikke er kommentert ut i utvalget, ca. 200 MB med IFC-modellene, til `temp/drive_fjordgata30/` med samme mappestruktur som på Drive.
3. DWG, punktsky (E57), bildemapper og lydopptak står som kommentarer i utvalget og hentes ikke som standard. Fjern `# ` foran en linje for å hente den.
4. `--list` gir en ny fillist om du vil se hva som er endret siden 2026-12-01.

Bruk av Drive krever brukerens tillatelse i samtalen (se CLAUDE.md).

### Hjelpescripts for kildene

- `uv run scripts/ifc_inspect.py <modell.ifc> [--storey "-1. etasje"] [--type IfcWall] [--detail] [--csv ut.csv]`: etasjer med nivå, og elementene på en etasje med mål, materialer og plassering. Bruker ifcopenshell fra PyPI, ikke FreeCAD.
- `uv run scripts/xlsx_to_md.py <fil.xlsx> [--filter "regex"] [--out fil.md]`: regneark til Markdown-tabeller per ark, eventuelt bare rader som matcher.
- `uv run scripts/kjeller_graveplan.py [--data <json>] [--out <mappe>] [--date YYYY-MM-DD]`: tegner graveplanen (K-400) og snittene (K-401, K-402) som SVG og PNG (ingen PDF ennå, S29) og regner koter og gravevolum. Alle inndata står med kilde i `prosjektering/kjeller/tegninger/graveplan_grunnlag.json`, og resultatet skrives til `graveplan_resultat.json` i samme mappe. Endres et tall i datafila, kjøres scriptet på nytt.
- `uv run scripts/kjeller_tegninger.py [--date YYYY-MM-DD] [--no-underlay]`: tegner K-100, K-101, K-102 (søyle-ID), K-200, K-201, K-300–K-305 og K-500 som SVG og PNG. Inndata står i `prosjektering/kjeller/tegninger/graveplan_grunnlag.json` og `tegninger_grunnlag.json`. Funksjonene for tegneark og nivåer hentes fra `kjeller_graveplan.py`. Arkitektens E-16 legges inn som lys bakgrunn. Bakgrunnen lages med `pdftoppm` fra originalen i `temp/drive_fjordgata30/` og lagres i `temp/kjeller_underlag/`. Tegningslista står i `prosjektering/kjeller/tegninger/tegningsliste.md`.
- `uv run scripts/kjeller_beregninger.py [--data <json>] [--out <json>]`: beregningene i felles grunnlag for kjelleren: oppdrift, vange eller punktfundamenter, tidevannsvindu, støpetrykk mot natursteinsmuren, innstrømning og glidning av karet (§ 7). Inndata med kilder står i `prosjektering/kjeller/beregninger/inndata.json`, og resultatet skrives til `resultat.json`. Tidevannsprognosen fra Kartverket hentes til `temp/kartverket/` med curl-kommandoen i `beregninger.md`.
- `uv run scripts/kjeller_skraaning.py [--data <json>] [--no-plot]`: snittet fra Fjordgata til kanalen og et overslag over global stabilitet (Bishops forenklede metode) med antatt leire. Inndata med kilder står i `prosjektering/kjeller/beregninger/skraaning.json`. Resultatet går til `skraaning_resultat.json` og figuren til `skraaning_snitt.svg`/`.png` i samme mappe.
- PDF til tekst: `pdftotext -layout -enc UTF-8 <fil.pdf> -`. Uten `-enc UTF-8` blir æøå ødelagt på Windows. Vektor-PDF til SVG: `pdftocairo -svg -f N -l N <fil.pdf> <ut.svg>`.

## Kjente feil og fallbacks

### MUSIQ-modellvekter feiler på Windows (104 MB)

`pyiqa` sin interne nedlasting via `urllib` feiler på store filer på Windows. Last ned manuelt med `requests` første gang:

> **Kjør i:** Git Bash (Windows) – fra prosjektroten, med `.venv-win` aktivert

```bash
python -c "
import requests, pathlib
url = 'https://huggingface.co/chaofengc/IQA-PyTorch-Weights/resolve/main/musiq_spaq_ckpt-358bb6af.pth'
dest = pathlib.Path.home() / '.cache/torch/hub/pyiqa/musiq_spaq_ckpt-358bb6af.pth'
dest.parent.mkdir(parents=True, exist_ok=True)
r = requests.get(url, stream=True, timeout=120)
r.raise_for_status()
open(dest, 'wb').write(b''.join(r.iter_content(8192)))
print('OK')
"
```

### `opencv-python` vs `opencv-contrib-python` kollisjon

Ikke installer `opencv-python` eller `opencv-python-headless` i samme venv som `opencv-contrib-python` – de kolliderer og bryter `cv2`-importen. Kun `opencv-contrib-python` skal være installert.

### Chromium mangler for mermaid-filter (Node 24+)

`mermaid-filter` drar inn puppeteer 19 (utdatert), og install-hooken som skulle lastet ned Chromium hopper stille over på moderne Node. Uten Chromium feiler filteret med `spawn … chrome.exe ENOENT`. Kjør nedlastingen manuelt etter `npm install -g mermaid-filter`:

> **Kjør i:** Git Bash (Windows) – juster Node-versjonen i pathen om nødvendig

```bash
cd /c/ProgramData/nvm/v<versjon>/node_modules/mermaid-filter/node_modules/puppeteer
node install.js
```

> **Kjør i:** WSL2 Ubuntu (eller native Linux) – nvm-installert Node

```bash
cd ~/.nvm/versions/node/v<versjon>/lib/node_modules/mermaid-filter/node_modules/puppeteer
node install.js
```

Sluttresultat: Chromium (~150 MB) lastet ned til `~/.cache/puppeteer/chrome/win64-<revisjon>/` (Windows) eller `~/.cache/puppeteer/chrome/linux-<revisjon>/` (Linux). Kun én gang per maskin.

**Fallback – pek til allerede installert Chrome/Edge:** Hvis manuell nedlasting feiler, kan du peke puppeteer til en systeminstallert Chromium-basert browser. Legg linjen i `~/.bashrc` for permanent effekt.

> **Kjør i:** Git Bash (Windows)

```bash
# Chrome:
export PUPPETEER_EXECUTABLE_PATH="/c/Program Files/Google/Chrome/Application/chrome.exe"
# Edge (også Chromium):
export PUPPETEER_EXECUTABLE_PATH="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
```

> **Kjør i:** WSL2 Ubuntu (eller native Linux)

```bash
export PUPPETEER_EXECUTABLE_PATH=/usr/bin/google-chrome
```

### Puppeteer-Chromium mangler shared libraries (Ubuntu <22.04 / minimalinstallasjoner)

Puppeteer-Chromium trenger et sett shared libraries som normalt følger med desktop-installasjoner. Hvis mermaid-filter feiler med «missing library»:

> **Kjør i:** WSL2 Ubuntu (eller native Linux)

```bash
sudo apt install libnss3 libatk-bridge2.0-0 libxkbcommon0 libgbm1 libasound2
```

### Lange kodelinjer i PDF blir kuttet

Standard pandoc-oppsett bryter *ikke* lange linjer i kodeblokker automatisk – linjer som er bredere enn sidebredden kuttes visuelt (teksten er fortsatt intakt i output-en, men vises ikke). Dette er akseptert for dette prosjektet. Automatisk linjebryting via `fvextra`-pakken (`-V header-includes='\usepackage{fvextra}' -V header-includes='\fvset{breaklines=true,breakanywhere=true}'`) er testet, men ga uheldige brudd midt i identifikatorer (f.eks. filstier og kommandonavn). Ved behov: hold kodelinjer korte i kilden, eller aktivér fvextra ad hoc for det aktuelle dokumentet.
