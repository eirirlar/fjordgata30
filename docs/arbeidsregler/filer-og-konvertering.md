# Filnavn, PDF, figurer, docx og bildegrid

Utdyping av regler i `CLAUDE.md`. Teksten under hver overskrift er flyttet uendret fra `CLAUDE.md` 2026-12-18. Kortversjonen står igjen der.

## Bevar originalt filnavn ved PDF-konvertering

**Bevar originalt filnavn ved PDF-konvertering:** Når en PDF konverteres til `.md` eller `.txt`, skal originalt PDF-filnavn lagres i den konverterte filen. Foretrukket format er YAML-frontmatter med feltet `kilde:` — eks. `kilde: "Pålegg om brannsikring - Fjordgata 30 - 5001401149.pdf"`. Hvis frontmatter ikke er aktuelt (ren `.txt` uten metadata-blokk), legg originalnavnet som første linje i filen med prefikset `Original PDF: ...`. Grunn: konverterte filer renames nesten alltid ved innsjekk (dato-prefiks, normalisering, forkorting), og uten lagret originalnavn er det ikke mulig å finne tilbake til kilde-PDF-en. Særlig kritisk når leveranser skal ha original-PDF-en som vedlegg i stedet for den konverterte avskriften.

## Dato-prefix på filer i `bakgrunn/`

**Dato-prefix på filer i `bakgrunn/`:** Alle nye filer som legges i `bakgrunn/` skal ha dato-prefix på formen `YYYY-MM-DD_beskrivelse.ext` (f.eks. `2026-06-23_notat_byantikvaren.md`). Eksisterende filer uten dato-prefix skal omdøpes ved neste berøring, og referanser i `historikk.md` og `TASKS.md` oppdateres tilsvarende. Unntak: filer i `bakgrunn/stotte/` (følger prosjektmappestruktur) og `bakgrunn/lovverk/` (keyes på lov og paragraf, ikke dato — hentedato står i filens metadata-header).

## PDF committes ikke

**PDF committes ikke.** PDF lages fra kilden (`.md`, `.csv`, `.svg`, bilder) og ignoreres i git (`*.pdf` i `.gitignore`). Bare svært unntaksvis, når ingen annen løsning finnes, committes en PDF, og da med en `!`-linje og begrunnelse i `.gitignore`. Mottatte originaler (brev, tegninger, notater) ligger på Drive. Konverteringen i repoet har `kilde:` (originalt filnavn) og `drive:`/`drive_url:` i forsiden, så originalen kan hentes. `scripts/pdf_drive_match.py` finner Drive-kopien og ID-en (krever tillatelse til Drive).

## Figurer og tegninger fra script committes ikke

**Figurer og tegninger fra script committes ikke.** PNG og SVG som et script i `scripts/` lager, er avledet fra kilden (JSON, `.md`, script) og ignoreres i git per mappe (`.gitignore`). `uv run scripts/build_figures.py` lager alle, `--list` viser hva som lages og hvilke inndata utenfor git (Drive, `temp/`) som trengs, og `--check-links` finner lenker i `.md` til figurer som ikke finnes. Et nytt figurscript lagrer med `save_figure()` i `scripts/figure_io.py`, så samme inndata gir byte-identiske filer, og legges inn i `build_figures.py`. Verdier som står på figuren (som datoen i tittelfeltet), står i inndatafila, ikke som argument. **Unntak:** bilder som er trukket ut av en PDF og tatt med i `.md`-avskriften av den (f.eks. i `bakgrunn/`), skal ligge i git. Det samme gjelder arkitektens tegninger i `tegninger/` (PNG fra `extract_tegninger.py`, bare nyeste versjon av hvert ark, se `docs/analyseverktoy.md`) og originaler som foto og skannede ark.

**SVG kan committes, i hele repoet (bestemt av prosjektleder 2026-12-18).** Dette går foran avsnittet over for SVG. Avsnittet over gjelder fortsatt PNG. Hvordan en SVG endres, følger av hvordan den er lagt opp:

- **Lages den fra andre filer** (script og inndata), er det kildefilene som brukes og endres. SVG-en lages på nytt og redigeres ikke for hånd.
- **Er den lagt opp til å lagres rått** (tegnet for hånd eller mottatt), er SVG-filen selv kilden.

Regelen er ikke avgrenset til bestemte mapper. Eksempel på det første: arbeidsskissene i `prosjektering/kjeller/skisser/`, som lages med `scripts/kjeller_provehull_skisse.py`.

Per 2026-12-18 ignorerer `.gitignore` fortsatt SVG i `prosjektering/kjeller/tegninger/` og `prosjektering/kjeller/beregninger/`. Der ligger 25 SVG-filer på til sammen ca. 28 MB, og én av dem (`vanger_punktsky.svg`) er på 18 MB. Om de to linjene skal fjernes, er ikke bestemt.

## Ikke konverter til docx automatisk

**Ikke konverter til docx automatisk:** Generer aldri `.docx` av en leveranse (verken via Pandoc, `format_docx.py` eller annet) som del av en task – heller ikke når et eksisterende docx-vedlegg endres og «burde regenereres for konsistens». Markdown-kilden er leveransen; konvertering til docx skjer **kun når brukeren eksplisitt bestiller det**. Ved tvil: nevn at docx ikke er regenerert i sluttoppsummeringen, så brukeren selv kan bestille det.

## Pandoc er valgt konverteringsverktøy

**Pandoc er valgt konverteringsverktøy** for `.docx`, `.pptx` og `.pdf`. Bruk pandoc-kommandoer direkte (`pandoc input.md -o output.docx` osv.) når brukeren bestiller konvertering. Ikke foreslå alternative pipelines (LibreOffice, Word-COM, weasyprint, etc.) uten at pandoc-veien er testet og avvist først. PDF-konvertering krever en separat engine (pdflatex/xelatex/wkhtmltopdf) – hvis ingen er tilgjengelig, lever docx og overlat PDF-konvertering til bruker i Word/Office.

## Bildegrid i rapporter (universelt format)

**Bildegrid i rapporter (universelt format):** Bilder i rapporter (leveranser til KMF, BYA, UNI, bank m.fl.) skal presenteres i **Markdown pipe-tabeller** — ikke raw LaTeX (`\begin{minipage}`) og ikke raw HTML (`<div style="grid">`). Grunn: pipe-tabeller rendrer likt i **alle tre** relevante formater — pandoc → PDF (via xelatex), pandoc → DOCX og VS Code Markdown preview. Standard-oppsett per grid-rad: header-rad med bilder (`![](../bilder/xxx.jpg)`), separator med `:---:` for sentrering, body-rad med *italic caption*. To bilder per rad gir grid-lignende layout og passer 4–6 bilder per side.
