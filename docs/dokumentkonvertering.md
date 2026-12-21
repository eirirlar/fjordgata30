# Dokumentkonvertering

Kjøremiljø: **Git Bash på Windows** (MINGW64) er standard. På Linux/macOS erstatt `mermaid-filter.cmd` med `mermaid-filter` – se [Plattform-note – filternavnet](#plattform-note--filternavnet) under.

## DOCX

> **Kjør i:** Git Bash (Windows) – bruker `mermaid-filter.cmd`

```bash
pandoc input.md -o output.docx -F mermaid-filter.cmd
```

## PDF (brukes for bankpakka og andre eksterne leveranser)

> **Kjør i:** Git Bash (Windows) – bruker `mermaid-filter.cmd` og Windows-fonter

```bash
pandoc input.md -o output.pdf \
  -F mermaid-filter.cmd \
  --pdf-engine=xelatex \
  -V documentclass=scrartcl \
  -V geometry:margin=1in \
  -V mainfont="Times New Roman" \
  -V monofont="Consolas"
```

Forklaring av flaggene:

| Flagg | Effekt |
|---|---|
| `-F mermaid-filter.cmd` | Pandoc-filter som pre-prosesserer AST og erstatter mermaid-blokker med rendrede PNG-bilder. Fungerer både på inline mermaid i .md-en og på blokker som er importert via `include`. Ingen effekt hvis .md-en ikke har mermaid – trygt å ha som standardflagg. |
| `--pdf-engine=xelatex` | Bruker xelatex fra TeX Live (nødvendig for unicode-tegn – «≥», «–», «€» – og for TrueType-fonter). |
| `-V documentclass=scrartcl` | KOMA-Script artikkel-klasse – renere typografi og bedre marg-håndtering enn standard `article`. |
| `-V geometry:margin=1in` | 1 tomme marg på alle sider. |
| `-V mainfont="Times New Roman"` | Hovedfont for brødtekst. Systemfont på Windows. På Linux: enten installer Microsoft core fonts (`sudo apt install ttf-mscorefonts-installer` — krever EULA-godkjenning), eller bytt til metric-kompatibel `Liberation Serif` (samme tegnbredder, identisk sideoppsett; kommer med `fonts-liberation` og er standard på Ubuntu/Debian). |
| `-V monofont="Consolas"` | Mono-font for kodeblokker. Standard-fonten (Latin Modern Mono) mangler Unicode box-drawing-tegn (├, ─, └, │) og gir «Missing character»-warnings på ASCII-tre-strukturer. Consolas følger *ikke* med `ttf-mscorefonts-installer` på Linux — bruk `DejaVu Sans Mono` som Linux-alternativ (kommer med `fonts-dejavu` og er standard på Ubuntu/Debian). |

**Autonummerering av overskrifter:** Pandoc autonummererer *ikke* overskrifter som standard, så vi trenger ingen flagg for å slå det av. Kildene i dette prosjektet har egen nummerering («01.01», «Post 03» osv.) som beholdes uendret. Hvis autonummerering skulle ønskes for et enkeltdokument, legg til `--number-sections` (eller `-N`).

**Plattform-note – filternavnet:** På Windows lager npm tre filer per bin (`mermaid-filter`, `mermaid-filter.cmd`, `mermaid-filter.ps1`). Pandoc slår opp *eksakt filnavn* og respekterer ikke Windows' `PATHEXT`-mekanisme, så fra **Git Bash / MINGW64** må endelsen `.cmd` med. Fra **PowerShell/CMD** virker `-F mermaid-filter` også. Fra **Linux/macOS** finnes bare `mermaid-filter` (ingen `.cmd`) – bruk det.

**Plattform-note – fonter på Linux:** Kommandoen over er skrevet for Windows/Git Bash. På Linux, bruk metric-/funksjonsalternativer:

> **Kjør i:** WSL2 Ubuntu (eller native Linux) – bruker `mermaid-filter` (uten `.cmd`) og Linux-native fonter

```bash
pandoc input.md -o output.pdf \
  -F mermaid-filter \
  --pdf-engine=xelatex \
  -V documentclass=scrartcl \
  -V geometry:margin=1in \
  -V mainfont="Liberation Serif" \
  -V monofont="DejaVu Sans Mono"
```

`Liberation Serif` er metric-kompatibel med Times New Roman, så sideoppsett og linjebrudd blir identiske. `DejaVu Sans Mono` støtter samme Unicode-omfang som Consolas (inkludert box-drawing).

## Generere forretningsplan som docx

> **Kjør i:** Git Bash (Windows) – bruker `mermaid-filter.cmd`

```bash
cd forretningsplan
pandoc forretningsplan.md -o fg30_forretningsplan.docx -F mermaid-filter.cmd
uv run ../scripts/format_docx.py fg30_forretningsplan.docx
```

`format_docx.py` legger til tynn grå ramme (0,5pt, #BFBFBF) på alle tabellceller og setter faste kolonnebredder per tabell.

## Bankpakke

Bankpakka (9 dokumenter) ligger i `bank/`. Markdown → docx-mappingen og regenereringskommandoer er dokumentert i [`bank/MANIFEST.md`](../bank/MANIFEST.md). Standard-flaggene for DOCX og PDF er de samme som over – både `-F mermaid-filter` og xelatex-flaggene brukes i bankpakke-regenereringen.

## PDF med KodeWorks-malen (rapporter til tilskuddsgivere)

Rapporter som skal ha KodeWorks' visuelle profil (grønt tittelbånd, bunntekst med avsender og org.nr., kontaktrad) bygges med dokumentmalen i naborepoet `../kodeworks/docs`, ikke med pandoc:

```bash
uv run python scripts/build_kodeworks_pdf.py stotte/2026-11-30_bya_sluttrapport.md
# valgfritt: --output <fil.pdf>  --kodeworks <sti til kodeworks/docs>
```

- PDF-en skrives som standard til `leveranser/<kildenavn>.pdf`.
- Scriptet kaller den låste Typst-binæren i `kodeworks/docs/.tools/` med de samme argumentene som `pnpm build` der, og feiler på advarsler. Mangler binæren, kjør `pnpm install` i `kodeworks/docs`.
- Typst kan bare lese filer under `kodeworks/docs`. Scriptet lager derfor en **midlertidig** mappelenke `kodeworks/docs/tmp/fjordgata30` → prosjektroten (junction på Windows, symlink ellers) mens det bygger, og fjerner den igjen når byggingen er ferdig, også hvis den feiler. Bare selve lenken fjernes, aldri filene den peker til. `tmp/` er git-ignorert der. Markdown-kilden og bildene blir liggende i dette repoet.
- Finnes lenken etter en avbrutt bygging, fjernes den neste gang scriptet kjøres. Fjern den aldri for hånd med en rekursiv kommando (`rm -rf`, `rmdir /s`). Den følger lenken og sletter prosjektfilene. Bruk `rmdir tmp\fjordgata30` i cmd (uten `/s`) eller `unlink` på Linux.
- Kilden skrives etter malveiledningen `kodeworks/docs/deliverable/visualprofile/document/README.md`: frontmatter med `title`, `subtitle`, `date` (`YYYY-MM-DD`), `company: KodeWorks Eiendom AS`, `contact` og `lang: nb`. Ukjente felt stopper byggingen. Kapitler er `##`, underkapitler `###`. Faktalinjer står i `::: {.facts}`. Bilder i pipe-tabeller med `../bilder/...`. Malen har ikke kursiv (`*tekst*` blir halvfet), og rå HTML/LaTeX støttes ikke.
- Mangler i malen løses ikke lokalt, men meldes som forslag til den felles malen i kodeworks-repoet.
- **Begrensninger funnet ved prøving 2026-12-20** (mulighetsstudien for ombruk, 71 sider):
  - **Smal tekstkolonne.** Tabeller med mange kolonner får like brede kolonner, høye rader og orddeling. Hold tabeller på fire–fem kolonner, slå sammen kolonner, eller bruk punktliste.
  - **Lange ord uten mellomrom brytes ikke.** En egen kolonne med EPD-numre gikk inn i nabokolonnen og ble uleselig. Sett slike koder i samme celle som teksten de hører til.
  - **Bildehøyden har et tak på ca. 8,6 cm.** Stående tegninger krympes til de ikke kan leses. Legg planer og snitt liggende, og beskjær til tegningsfeltet. Etiketter som skal leses i PDF-en, må være store i bildet (se `scripts/ombruk_tegninger.py`).
  - **Et avsnitt som starter med tall og punktum,** som «3. etasje er …», blir en nummerert liste. Skriv «Tredje etasje».
  - **Sideskift styres ikke fra kilden.** Overskrifter kan bli stående alene nederst på en side, og en bilderad som ikke får plass, gir en halvtom side. Flytt bildet eller teksten i kilden.
  - **Kontroller layouten i bilder av sidene,** ikke i PDF-en direkte: `pdftoppm -r 60 -png <pdf> <mappe>/s`, og `-r 110 -f N -l N` for nærbilde. `pdftotext` trenger `-enc UTF-8` på Windows, ellers blir æ, ø og å ødelagt.
