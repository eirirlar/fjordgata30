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

    REF["check_image_refs.py"]
    BS -.-> REF

    subgraph score_all.py
        PI; SA; SR; SC; CAL; BS; REF
    end
```

Bilder som fjernes fra Drive, følger hele kjeden: `fetch_images.py` flytter originalen til `temp/bilder/removed/<dato>/`, `process_images.py` pensjonerer navnet i `processed/`, og `score_auto/ram/clip.py` fjerner radene (manuelle scorer arkiveres). Felles kode og sikringer står i `scripts/removals.py`, se [bildescoring.md § Bilder som fjernes fra Drive](bildescoring.md#bilder-som-fjernes-fra-drive).

## Datafiler

Alle datafiler ligger i `data/`.

### `team.json` — autoritativt register over ressurspersoner og organisasjoner

Strukturert JSON med fire seksjoner:

- `personer` – ressurspersoner med rolle, organisasjon, kontaktinfo og hvor de er nevnt
- `organisasjoner` – samarbeidende firma og deres rolle i FG30
- `myndigheter_og_tilskuddsorgan` – tilskuddsgivere, kommunale/statlige etater
- `forhandsinteressenter` – aktører som har meldt interesse for utleieflate

Dokumenter som omtaler personer eller organisasjoner skal henvise til denne filen som autoritativ kilde for navn, roller og kontaktinfo. Eventuelle uoverensstemmelser rettes her først, deretter i kildedokumentet.

### `scores_auto.csv` — nye rader legges til, rader for fjernede bilder tas ut, skrives av `score_auto.py`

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

Rader for bilder som er fjernet fra pipelinen (pensjonerte navn), flyttes av `score_auto.py` til `scores_manual_archive.csv` (samme kolonner pluss `arkivert`, datoen de ble flyttet). De slettes ikke.

### `image_register.json` — navneregisteret, skrives av `process_images.py`

Sjekksum (SHA256) av hver original → navnet i `processed/` og md5 fra Drive (`images`), og pensjonerte navn (`retired`). Ligger i git sammen med score-CSV-ene, fordi navnet er nøkkelen i dem. Redigeres ikke for hånd.

### `scores_ram.csv` — long format, nye rader legges til, rader for fjernede bilder tas ut, skrives av `score_ram.py`

| Kolonne | Beskrivelse |
|---|---|
| `filnavn` | Bildefilnavn |
| `tag` | Ord RAM+ har gjenkjent i bildet, f.eks. `beam`, `debris`, `pipe` |

Én rad per bilde per tag. Et bilde kan ha 5–20 rader.

### `scores_clip.csv` — long format, nye rader legges til, rader for fjernede bilder tas ut, skrives av `score_clip.py`, lokal (ikke i git)

| Kolonne | Beskrivelse |
|---|---|
| `filnavn` | Bildefilnavn |
| `tag` | Tag fra vokabularet (alle unike tags fra `scores_ram.csv`) |
| `clip_score` | Cosine-similaritet mellom bilde og tag (ca. 0.1–0.4) |

Hvert bilde har én rad per tag i hele vokabularet (826 tags × 1 998 bilder = 1 650 348 rader 2026-12-17, ca. 60 MB). Fila ligger ikke i git og lages av `score_clip.py` på hver maskin. Kalibreringen og totalscoren følger den ikke, men krever at den er fullstendig når de kjøres (se [bildescoring.md](bildescoring.md#kjør-hele-pipelinen)).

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

### `scoring_state.json` — skrives av `calibrate_combined.py` og `build_scores.py`

Sjekksum (SHA256) av hver fil steget leser og skriver, per steg, fra siste kjøring (`null` når filen mangler), og for kalibreringen også `alpha`. Er alt likt, hoppes steget over. Ligger i git, så sjekksummene følger dataene mellom maskinene. `scores_clip.csv` er ikke med, fordi den er lokal og kan avvike litt mellom maskiner. `scores_ram.csv` (taggene) og `scores_auto.csv` (bildene) står for den.

### `weights_combined.json` — skrives av `calibrate_combined.py`

Ridge-regresjonskoeffisienter for alle features (4 auto + hver tagg i `scores_ram.csv`, 830 i alt 2026-12-17). Inneholder scaler-parametrene (`mean`, `std`) per feature siden features StandardScales før regresjon. Format:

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
├── config.json                – konfigurasjon (bilder_dir, data_dir, drive_folders); FG30_CONFIG peker på en annen fil
├── tests/                     – tester av bildepipelinen (uv run --with pytest --with pillow pytest tests)
├── scripts/
│   ├── score_all.py        – kjør hele pipelinen i sekvens
│   ├── fetch_images.py        – speil Drive-mappene: hent nye/endrede, flytt flyttede, fjern borte bilder
│   ├── removals.py            – felles fjerning av bilder (karantene, terskel, opprydding i score-CSV-ene)
│   ├── check_image_refs.py    – lister referanser i repoet til bilder som er fjernet fra pipelinen
│   ├── drive_fetch.py         – ls -R-liste og nedlasting av et utvalg fra Drive-mappa «Fjordgata 30» (til temp/)
│   ├── drive_upload.py        – laster opp filer til en mappe på Drive (skrivetoken secrets/token_write.json, hopper over navn som finnes, --dry-run)
│   ├── ifc_inspect.py         – etasjer og elementer (mål, materialer, plassering) fra en IFC-modell
│   ├── xlsx_to_md.py          – regneark til Markdown-tabeller
│   ├── download_lovkapittel.py – hele kapitler fra Lovdata ordrett til bakgrunn/lovverk/ (curl, kontroll tegn for tegn)
│   ├── build_figures.py       – lager alle figurer og tegninger fra scriptene (PNG/SVG, ikke i git), sjekker inndata og lenker
│   ├── figure_io.py           – felles lagring av figurer, byte-identisk for samme inndata
│   ├── stokker_bilder.py      – bilder av tømmerstokker til ombruk: kandidater, beskjæring, CSV, dublettliste, sletting av vurderte dubletter, Drive-ID-er for opplastede utsnitt og nye runder (`--from-nr`) (prosjektering/ombruk/)
│   ├── drive_revisions.py     – revisjonshistorikken til et Google-regneark på Drive: lagrer revisjonene som CSV (fetch) og lister hvem som har endret hvilke celler (changes); lesetoken, krever tillatelse til Drive
│   ├── stokker_klassifisering.py – klassifiserer de målte kjellerstokkene til ombruk og regner mengder for tømmeret i bygget (prosjektering/ombruk/stokker.csv og stokker.md)
│   ├── franzefoss_fetch.py    – henter avfallsleveranser, transportoppdrag og Franzefoss sitt klimaregnskap fra kundeportalen (bare lesing, FRANZEFOSS_USER/FRANZEFOSS_PASS fra miljøet, --offline lager CSV-ene på nytt uten innlogging, --temp-dir for kladd)
│   ├── ombruk_avfall_figurer.py – figurene over levert avfall per måned, behandling og sorteringsgrad, og klimaregnskapet fra Franzefoss (prosjektering/ombruk/avfall/figurer/)
│   ├── ombruk_tegninger.py    – arkitektens tegninger med stedsnavn tegnet inn (snitt og kjellerplan) og beskårne planer til mulighetsstudien (prosjektering/ombruk/tegninger/); etikettene står i en tabell øverst i scriptet
│   ├── ombruk_regneark.py     – lager ombruksregnearket (xlsx i leveranser/) fra CSV-ene i prosjektering/ombruk/: framside, materialliste etter NS 3451 med bilder, kjellerstokkene og kodeliste; kontrollerer inndataene og regner miljøeffekten fra klimagass/resultat.json. Standard er den eksterne utgaven, der henvisningene er oversatt til dokumenter etter ombruksregneark_kilder.csv; --internal lager utgaven med forkortelser og linjenumre til temp/
│   ├── ombruk_regneark_kandidater.py – plukker kandidatbilder per NS 3451-kode fra bilderegistrene (--codes, --limit, standard 10 per kode) til vurdering før de føres i ombruksregneark_bilder.csv
│   ├── ombruk_avfallsbilder.py – slår sammen klassifiseringen av avfallsbilder til prosjektering/ombruk/avfall/bilder.csv og lager tabellene i avfall/README.md (--check)
│   ├── ombruk_inventar.py     – teller vinduer og dører (count) og regner fasadearealer og steinvolum (areas) til prosjektering/ombruk/inventar.md
│   ├── ombruk_mengder.py      – mengdene til klimagassberegningen (prosjektering/ombruk/klimagass/mengder.csv) fra stokker, avfall, kjellergrunnlaget og mengder_inndata.json (--check)
│   ├── ombruk_klimagass.py    – klimagassberegningen for mulighetsstudien: resultat.md og resultat.json fra mengder.csv, faktorer.csv og beregning_inndata.json (--check)
│   ├── aktivitet.py           – aktivitetsoversikt per støtteordning: timer og fakturaer per måned til annotering (stotte/aktivitet/), leser Werkz-eksporten og fordelingen i ../stotte
│   ├── enova_prosjektregnskap.py – fyller ut Enovas mal for prosjektregnskap og timekostnader (XLSX) for én Enova-ordning, fra fordelingen, Tripletex- og Werkz-eksporten i ../stotte (bare lesing). Ikke i bruk: fra 16.12.2026 lager ../stotte prosjektregnskapet til Enova (.md og .xlsx i Enovas mal), og her lages bare PDF av .md-fila
│   ├── tasks_index.py         – innholdsfortegnelsen i TASKS.md og ARCHIVE.md fra oppgaveoverskriftene (--check melder avvik)
│   ├── kjeller_graveplan.py   – graveplan K-400, snitt K-401/K-402 og gravevolum for kjelleren
│   ├── kjeller_snitt_riksantikvaren.py – plan K-403 og snitt K-404/K-405 til forslaget til Riksantikvaren om videre graving
│   ├── kjeller_provehull_skisse.py – arbeidsskisser av prøvehullene (plan og snitt) i prosjektering/kjeller/skisser/ (SVG i git)
│   ├── kjeller_beregninger.py – oppdrift, fundamenter, tidevannsvindu, støpetrykk, innstrømning og glidning for kjelleren
│   ├── kjeller_skraaning.py   – snitt Fjordgata–kanalen og global stabilitet (Bishop) for kjelleren, og kanalkanten med kantbjelken (--edge)
│   ├── kjeller_vanger_ifc.py  – betongvangene mot kanalen lest av IFC «eksisterende»
│   ├── kjeller_vanger_punktsky.py – betongvangene mot kanalen talt i punktskyen fra laserskanningen
│   ├── kjeller_setning.py     – setning under karet og landkaret (Boussinesq og ødometermodul)
│   ├── kjeller_soyler_lastvei.py – lastveien for de dype søylene i kjelleren (søylelast mot fundamentkapasitet)
│   ├── kjeller_soyler_maal.py – Kristians mål av søylefundamentene regnet om til koter, tykkelse og volum, med estimat for søylene som ikke er målt
│   ├── kjeller_murfot.py      – fot på murene rundt kjelleren og understøpingen som trengs
│   ├── kjeller_understoping.py – dimensjonering av understøpingen av sydveggen og langveggene (bredde, seksjoner, berm, toppstøtte) og tennene der de møter veggene
│   ├── kjeller_trappegang.py  – trappegangen mot nordøst: vekt, oppdrift med forankring, grunntrykk, setning og bevegelse i fugen mot karet over tid, og stabiliteten i et snitt gjennom trapperommet
│   ├── kjeller_fundamenter_kanal.py – fundamentene mot kanalen: tilbakeregning av lasten vangene har båret, kontroll med lastene etter ombyggingen og plate i landkaret
│   ├── kjeller_oppdrift_tykkelse.py – oppdrift, glidning og gjennomlokking for flere platetykkelser
│   ├── kjeller_tenner_figur.py – skisse K-103: bunnplate med tenner mot glidning (plan, snitt, detalj)
│   ├── kjeller_tannformer.py  – sammenligning av tannformer (glidning, løft, volumer)
│   ├── kjeller_grunnvann.py   – grunnvann i gropa: tidevannet inn i fyllet (diffusjon), tørre vinduer, etterslep
│   ├── kjeller_heisgrube.py   – koter, graving, oppdrift og tørr tid i heisgruben (lav og vanlig grube)
│   ├── kjeller_oppstempling.py – oppstempling i byggefasen: søylelaster, utvekslingsbjelker, stempler og puter
│   ├── kjeller_grunnbrudd_nabo.py – grunnbrudd og utvasking ved lensing i gropa og de dype gruvene, og senking av grunnvannet mot Fjordgata 28 og 32
│   ├── kjeller_laster.py      – laster fra bygget før, etter og i drift som minilager, per sone
│   ├── ifc_egenvekt.py        – volum og egenvekt fra IFC per etasje, sone og materiale
│   ├── kjeller_egenvekt_for.py – egenvekt før ombyggingen i tonn, med korreksjoner av IFC-uttrekket
│   ├── kjeller_egenvekt_etter.py – egenvekt etter ombyggingen: før, minus det som rives, pluss det som bygges
│   ├── kjeller_baereevne.py   – bæreevne under vannspeilet (Janbu), fire jordsett og fem tilfeller
│   ├── kjeller_plate_kontroll.py – gjennomlokking, bøyning og oppdrift med fundamenter for bunnplata
│   ├── kjeller_delevegger.py  – deleveggene i kjelleren: bæring rundt heisen, avstivning av ytterveggene og vekten mot glidning og oppdrift
│   ├── kjeller_xps.py         – XPS under bunnplata: U-verdi (NS-EN ISO 13370), varmetap, investering og nåverdi
│   ├── kjeller_lastkjede.py   – kjører lastkjeden for kjelleren i rekkefølge (IFC → egenvekt før → etter → laster)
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
│   ├── scoring_state.py       – sjekksummer som lar kalibrering og totalscore hoppe over uendret grunnlag
│   ├── check_script_deps.py   – sjekker at låste pakker har samme versjon i alle script-headere og låsefiler
│   ├── *.py.lock              – låsefiler for scriptene med torch og WhisperX (uv lock --script)
│   ├── select_images.py       – velg beste bilder for en tidsperiode
│   ├── transcribe_audio.py    – WhisperX-transkribering av lydfiler i referat/nye/
│   ├── analyse_konkurrentpriser.py – vektet konkurranseanalyse, skriver konkurrent_analyse.md
│   ├── arealoversikt.py            – summerer arealer fra fg30_arealoversikt.csv (autoritativ kilde)
│   ├── extract_tegninger.py        – arkitektens tegnings-PDF-er til PNG i tegninger/ (nyeste versjon av hvert ark, i git)
│   ├── build_kodeworks_pdf.py      – bygger Markdown-rapport til PDF med KodeWorks-malen (../kodeworks/docs)
│   ├── config.py              – leser config.json, eksponerer BILDER_DIR/PROCESSED_DIR/EXTRACTED_DIR/DRIVE_FOLDERS
│   └── scoring/               – moduler per metrikk (sharpness, exposure, brisque, musiq)
├── data/                      – alle datafiler (scores + weights + konkurranseanalyse)
│   ├── scores_auto.csv
│   ├── scores_manual.csv
│   ├── scores_ram.csv
│   ├── scores_clip.csv          – lokal, ikke i git (score_clip.py)
│   ├── scores_total.csv
│   ├── weights_auto.json
│   ├── weights_tags.json
│   ├── weights_combined.json
│   ├── scoring_state.json       – sjekksummer av filene kalibreringen og totalscoren sist brukte (scoring_state.py)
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
├── tegninger/                 – arkitekttegninger, PNG per side i git (PDF-ene ligger på Drive og i temp/)
│   ├── 2026-09-24_E-XX_*.png              – E-5–E-22, E-25–E-27 fra tilleggsdokumentasjonen 24.09.2026 (extract_tegninger.py)
│   ├── 2026-09-24_D-0X_*.png              – D-01 situasjonskart og D-02 situasjonsplan, samme tilleggsdokumentasjon
│   └── 2026-05-12_E-XX_*.png              – E-1–E-4 og E-23–E-24 fra Vedlegg E i rammesøknaden (ingen nyere versjon)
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
├── removed/               – karantene: originaler og prosesserte bilder som er fjernet, per dato
│   └── removed.json       – logg over alt som er fjernet (Drive-ID, sti, navn) og hentet tilbake
├── extracted/             – utpakkede originaler fra zip
│   ├── .zip_hashes.json   – sjekksum per zip, så uendrede arkiver ikke pakkes ut igjen
│   └── bilder<N>/         – originaler hentet fra Drive-mappe N i config.json
└── processed/             – prosesserte bilder (output fra process_images.py)
    └── .source_hashes.json – lokal hurtigbuffer: størrelse, endringstid og sjekksum per original (navnene står i data/image_register.json)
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
- `uv run scripts/kjeller_graveplan.py [--data <json>] [--out <mappe>] [--date YYYY-MM-DD]`: tegner graveplanen (K-400) og snittene (K-401, K-402) som SVG og PNG (ingen PDF ennå, S29) og regner koter og gravevolum. Datoen i tittelfeltet står i `tegningsdato` i datafila. `--date` overstyrer den. Alle inndata står med kilde i `prosjektering/kjeller/tegninger/graveplan_grunnlag.json`, og resultatet skrives til `graveplan_resultat.json` i samme mappe. Endres et tall i datafila, kjøres scriptet på nytt.
- `uv run scripts/kjeller_snitt_riksantikvaren.py [--out <mappe>] [--date YYYY-MM-DD]` tegner planen K-403 og snittene K-404 og K-405 til forslaget til Riksantikvaren om videre graving. Tegningene lages som SVG og PNG, ikke PDF (S29). Scriptet skriver også ut arealet og mengdene som står på tegningene. Koter og murer hentes fra graveplanen, foten av veggene fra `murfot.json` og prøvehullene fra `kjeller_provehull_skisse.py`.
- `uv run scripts/kjeller_tegninger.py [--date YYYY-MM-DD] [--no-underlay]`: tegner K-100, K-101, K-102 (søyle-ID), K-200, K-201, K-300–K-305 og K-500 som SVG og PNG. Datoen i tittelfeltet per tegning står i `tegningsdato` i `tegninger_grunnlag.json`. Mangler E-16 i `temp/`, stopper scriptet med en melding. `--no-underlay` tegner planene uten. Inndata står i `prosjektering/kjeller/tegninger/graveplan_grunnlag.json` og `tegninger_grunnlag.json`. Funksjonene for tegneark og nivåer hentes fra `kjeller_graveplan.py`. Arkitektens E-16 legges inn som lys bakgrunn. Bakgrunnen lages med `pdftoppm` fra originalen i `temp/drive_fjordgata30/` og lagres i `temp/kjeller_underlag/`. Tegningslista står i `prosjektering/kjeller/tegninger/tegningsliste.md`.
- `uv run scripts/kjeller_provehull_skisse.py`: lager arbeidsskissene `provehull_plan.svg` og `provehull_snitt.svg` i `prosjektering/kjeller/skisser/`. De viser de tre håndgravde prøvehullene, hullet med rigg og massene som er tatt ut, slik forslaget til Riksantikvaren 18.12.2026 ble forstått. Planen er stolpeplanen fra naboprosjektet 3dscan (`skisser/grunnlag/stolpeplan_3dscan.svg`, kopiert 18.12.2026) med hullene tegnet oppå. Kotene i snittet hentes fra `tegninger/graveplan_grunnlag.json`. Hullenes plassering og mål står øverst i scriptet. SVG-filene ligger i git og lages ikke av `build_figures.py`, så scriptet må kjøres på nytt når det, stolpeplanen eller kotene endres.
- `uv run scripts/kjeller_beregninger.py [--data <json>] [--out <json>]`: beregningene i felles grunnlag for kjelleren: oppdrift, vange eller punktfundamenter, tidevannsvindu, støpetrykk mot natursteinsmuren, innstrømning og glidning av karet (§ 7). Inndata med kilder står i `prosjektering/kjeller/beregninger/inndata.json`, og resultatet skrives til `resultat.json`. Tidevannsprognosen fra Kartverket hentes til `temp/kartverket/` med curl-kommandoen i `beregninger.md`.
- `uv run scripts/kjeller_kantsone.py [--stability] [--workers <n>]`: kantsonen i plata mot kanalen som stripe på fjærende grunn (Winkler, fjærer bare på trykk). Gir lasten plata kan bære tilbake fra et bruddlegeme under kanalkanten, begrenset av moment, skjær, bæreevne, oppløft, moment på tvers og nedbøyning, og kontrollene bak kuttet. Med `--stability` regnes stabiliteten ved kanalkanten for alternativene i `kantsone.json` med `kjeller_skraaning.py` (ca. 2 minutter med 14 prosesser). Inndata i `prosjektering/kjeller/beregninger/kantsone.json`, resultat i `kantsone_resultat.json`.
- `uv run scripts/kjeller_skraaning.py [--data <json>] [--no-plot]`: snittet fra Fjordgata til kanalen og et overslag over global stabilitet (Bishops forenklede metode) med antatt leire. Inndata med kilder står i `prosjektering/kjeller/beregninger/skraaning.json`. Lastene leses fra `laster_resultat.json` og `egenvekt_ifc.json` (sonene), og vangene fra `vanger_ifc.json`, så lastkjeden og vangeuttrekket må kjøres først. Varianter av vangene og faser (før, i drift, i drift med Eurokode-last) står i `skraaning.json`. Resultatet går til `skraaning_resultat.json` og figuren til `skraaning_snitt.svg`/`.png` i samme mappe. Ca. 40 sekunder (parallelt). Med `--edge` regnes kanalkanten slik den sto 2026-12-19 (med flyteledd i en kantsone, forkastet). Den er erstattet av `kjeller_kantsone.py`, og resultatfila fra `--edge` er fjernet.
- `uv run scripts/kjeller_grunnvann.py`: 1D-modell for hvordan tidevannet i kanalen forplanter seg inn i fyllet under bygget (diffusjon, Crank–Nicolson), drevet av Kartverkets prognose (`temp/kartverket/`) og en syntetisk stormflo. Gir demping, forsinkelse, tørre vinduer for bunnen av gropa og grøftene, og etterslepet ved fallende stormflo. Inndata i `prosjektering/kjeller/beregninger/grunnvann.json`, resultat i `grunnvann_resultat.json` og figuren `grunnvann.png`/`.svg`.
- `uv run scripts/kjeller_heisgrube.py`: koter, graving, oppdrift og andel tid med tørr bunn i heisgruben for lav grube (0,5 m) og vanlig grube (1,2 m), med grunnvannsmodellen fra `kjeller_grunnvann.py`. Tar ca. 1 min og skriver `prosjektering/kjeller/beregninger/heisgrube.json`.
- `uv run scripts/kjeller_oppstempling.py`: lastareal og last per søyle i byggefasen, bjelkene per felt og søylerekke (to opplegg og utkraget), stemplene, putene, bjelkelista, ankerstagene, platene og skjøtene, og sørkanten av B1 (G-02). Skriver `prosjektering/kjeller/beregninger/oppstempling.json`. Tar ca. 10 sekunder.
- `uv run scripts/kjeller_grunnbrudd_nabo.py`: sikkerhet mot grunnbrudd og utvasking i gropa, heisgruben og grøftene, senking av grunnvannet mot Fjordgata 28 og 32 med setningen den gir, og lensevolumer. Skriver `prosjektering/kjeller/beregninger/grunnbrudd_nabo.json`.
- `uv run scripts/kjeller_tannformer.py`: sammenligner fem tannformer under bunnplata: glidning ved stormflo (bruker `sliding()` i `kjeller_beregninger.py` og regner passiv motstand med Coulomb for skrå sider), motstand mot løft, betong, graving og bredde ved XPS. Inndata i `prosjektering/kjeller/beregninger/tannformer.json`, resultat i `tannformer_resultat.json` og figuren `tannformer.png`/`.svg`.
- `uv run scripts/kjeller_tenner_figur.py`: skissen K-103 av bunnplata med tennene mot glidning: plan med tenner, søyler og heisgrube, snitt A med lagene og vannstandene, og detalj av én tann. Inndata i `prosjektering/kjeller/tegninger/graveplan_grunnlag.json` og `tegninger_grunnlag.json` (`tenner`), resultat i `prosjektering/kjeller/tegninger/K-103_plan_snitt_tenner.svg`/`.png`.
- `uv run scripts/kjeller_oppdrift_tykkelse.py`: oppdrift med opptalt egenvekt for flere tykkelser av bunnplata, med glidning med tenner (bruker `sliding()` i `kjeller_beregninger.py`), gjennomlokking og gravevolum per tykkelse. Inndata i `prosjektering/kjeller/beregninger/oppdrift_tykkelse.json`, resultat i `oppdrift_tykkelse_resultat.json`.
- `uv run scripts/kjeller_soyler_lastvei.py`: søylelasten for en søyle i kjelleren (egenvekt etter ombyggingen og nyttelast i etasjene over, fra lastkjeden) mot kapasiteten til et eksisterende punktfundament (fra `baereevne_resultat.json`) og kontakttrykket under plata. Inndata i `prosjektering/kjeller/beregninger/soyler_lastvei.json`, resultat i `soyler_lastvei_resultat.json`.
- `uv run scripts/kjeller_understoping.py`: dimensjonerer understøpingen av sydveggen og langveggene i fem faser (i dag, seksjonene, åpen grop, berm og plata støpt): jordtrykk etter Rankine, glidning, velting og bæreevne (samme formel som `kjeller_baereevne.py`), med jordtrykk i hvile der sydveggen holdes i toppen, bermen som trengs, lasten på resten av foten for mønsteret «én av n», jordveggen i den åpne seksjonen (3D-kile med silovirkning) og den lokale understøpingen der tennene mot glidning møter veggene. Inndata med kilde i `prosjektering/kjeller/beregninger/understoping.json`, i tillegg til `murfot.json`, `murfot_resultat.json`, `baereevne.json`, `egenvekt_for_resultat.json` og `tegninger_grunnlag.json` (`tenner`). Resultatet står i `understoping_resultat.json`, og tallene i `notat_natursteinsmur.md`.
- `uv run scripts/kjeller_setning.py`: overslag over setning i fyllet og leira under karet og landkaret. Nettolasten er last i drift minus last før minus massene som graves ut (fra `laster_resultat.json` og terrenget i `skraaning.json`), og spenningene regnes etter Boussinesq. Inndata i `prosjektering/kjeller/beregninger/setning.json`, resultat i `setning_resultat.json`.
- `uv run scripts/kjeller_vanger_punktsky.py`: leser punktskyen «UB» (E57, 10 mm, UTM32/NN2000) med pye57, finner søylene i skyen og knytter skyen til aksesystemet ved å pare dem med søylene i IFC «eksisterende», og lager høydekart og tverrsnitt av området mellom natursteinsmuren og kanalen. Stripene som står over terrenget, telles automatisk. Inndata i `prosjektering/kjeller/beregninger/vanger_punktsky.json`, resultat i `vanger_punktsky_resultat.json` og figuren `vanger_punktsky.png`/`.svg`. Punktskyen og IFC-fila ligger i `temp/` (lastes ned fra Drive). Ca. 15 sekunder.
- `uv run scripts/kjeller_vanger_ifc.py <IFC «eksisterende»> [--out <json>]`: leser betongvangene fra 1983 mellom natursteinsmuren og kanalen (IfcSlab med betong under +2,0) og gir plassering, bredde, tykkelse, fall og vekt per vange i `prosjektering/kjeller/beregninger/vanger_ifc.json`. Skivene med materialet «Dekke» under vangene listes som uavklart. Ca. 1–2 min.
- `uv run scripts/kjeller_baereevne.py`: dimensjonerende bæreevne under vannspeilet etter Janbu (som RIB 13.06.2025) for fire jordsett og fem fundamenttilfeller. Inndata med kilde i `prosjektering/kjeller/beregninger/baereevne.json`, resultat i `baereevne_resultat.json`. Tabellen står i `notat_baereevne.md`.
- `uv run scripts/kjeller_plate_kontroll.py`: grove kontroller av bunnplata: gjennomlokking ved største innvendige søyle og ved en kantsøyle (Eurokode 2), bøyningsarmering fra netto opptrykk (søylelastene fra `soyler_lastvei_resultat.json`, så `kjeller_soyler_lastvei.py` kjøres først), og oppdrift for plata på 0,45 m med fundamenter. Inndata i `plate_kontroll.json` (noen forutsetninger rekonstruert), resultat i `plate_kontroll_resultat.json`. Krever at `kjeller_beregninger.py` er kjørt.
- `uv run scripts/kjeller_delevegger.py`: deleveggene i kjelleren (V-03): lengde og vekt per gruppe fra veggene i `tegninger_grunnlag.json`, lasten fra heissjakta på veggene rundt heisen, hvilke delevegger som møter ytterveggene, ytterveggene kontrollert som utkraget og som avstivet i toppen (vann og jordtrykk i hvile, mot rissarmeringen), og glidning ved +3,20 (bruker `sliding()` i `kjeller_beregninger.py` med parameteren `weight_change_kN`) og oppdrift per variant (endeveggene som lettvegger, bare veggene rundt heisen i betong), med hvor mye vekt som kan fjernes før kravet brytes, og alternativene til ballastveggene (plata tykkere oppover eller nedover, påstøp, dypere eller flere tenner, dypere understøping, vekt et annet sted, reserveplasseringen av tennene, og full trafikk med ψ0 = 1,0) med mengder og oppdrift. Inndata i `prosjektering/kjeller/beregninger/delevegger.json`, resultat i `delevegger_resultat.json`. Krever at `kjeller_oppdrift_tykkelse.py` er kjørt.
- `uv run scripts/kjeller_xps.py`: overslaget for XPS under bunnplata i kjelleren (gulv på grunn etter NS-EN ISO 13370) for 0–200 mm og kantisolasjon, med varmetap, investering og nåverdi over 30 og 100 år. Inndata med kilde i `prosjektering/kjeller/beregninger/xps.json`, resultat i `xps_resultat.json`. Tabellen står i `notat_xps.md`.
- `uv run scripts/kjeller_lastkjede.py [--skip-ifc] [--ifc <sti>]`: kjører lastkjeden for kjelleren i rekkefølge: `ifc_egenvekt.py` (IFC «eksisterende» til volum og vekt per etasje, sone og materiale, ca. 4 min), `kjeller_egenvekt_for.py` (egenvekt før ombyggingen), `kjeller_egenvekt_etter.py` (egenvekt etter) og `kjeller_laster.py` (laster før, etter og i drift). Inndata: `egenvekt_ifc.json`, `egenvekt_etter.json` og `laster_bygg.json` i `prosjektering/kjeller/beregninger/`. Kjøres når et av dem endres. `--skip-ifc` gjenbruker IFC-uttrekket. Inngangen til hele kjellergrunnlaget er `prosjektering/kjeller/README.md`.
- PDF til tekst: `pdftotext -layout -enc UTF-8 <fil.pdf> -`. Uten `-enc UTF-8` blir æøå ødelagt på Windows. Vektor-PDF til SVG: `pdftocairo -svg -f N -l N <fil.pdf> <ut.svg>`.

## Figurer og tegninger (`build_figures.py`)

Figurene og tegningene som scriptene lager (PNG og SVG), ligger ikke i git (CLAUDE.md, `.gitignore`). Etter en ny klone, og før en leveranse eller et notat som lenker til dem gjøres om til PDF eller DOCX, lages de slik:

```bash
uv run scripts/build_figures.py --list          # hva som lages, og om inndata utenfor git finnes
uv run scripts/build_figures.py                 # alle (ca. 3 minutter, mest punktskyen og skråningen)
uv run scripts/build_figures.py --only K-400 grunnvann
uv run scripts/build_figures.py --check-links   # lenker i .md til figurer som ikke finnes
```

| Jobb | Script | Lager | Inndata utenfor git |
|---|---|---|---|
| `K-400` | `kjeller_graveplan.py` | K-400, K-401, K-402 | – |
| `K-403` | `kjeller_snitt_riksantikvaren.py` | K-403, K-404, K-405 | – |
| `K-100` | `kjeller_tegninger.py` | K-100, K-101, K-102, K-200, K-201, K-300–K-305, K-500 | E-16 fra Drive, som underlag i K-100, K-101 og K-500 (`--no-underlay` tegner uten) |
| `K-103` | `kjeller_tenner_figur.py` | K-103 | – |
| `skraaning` | `kjeller_skraaning.py` | `beregninger/skraaning_snitt` | – |
| `tannformer` | `kjeller_tannformer.py` | `beregninger/tannformer` | – |
| `grunnvann` | `kjeller_grunnvann.py` | `beregninger/grunnvann` | Kartverkets tidevannsprognose (curl-kommandoen øverst i `prosjektering/kjeller/beregninger/beregninger.md`) |
| `vanger_punktsky` | `kjeller_vanger_punktsky.py` | `beregninger/vanger_punktsky` | Punktskyen (E57) og IFC «eksisterende» fra Drive |
| `ombruk_tegninger` | `ombruk_tegninger.py` | `prosjektering/ombruk/tegninger/`: snitt og kjellerplan med stedsnavn tegnet inn, og beskårne kopier av situasjonsplanen og planene for 1.–5. etasje (bare PNG, ikke i git) | Arkitektens tegninger i `tegninger/` (i git) |
| `avfall` | `ombruk_avfall_figurer.py` | `prosjektering/ombruk/avfall/figurer/`: `avfall_per_maaned`, `avfall_behandling_sortering`, `avfall_klimaregnskap` (SVG i git, PNG ikke) | – |

Filene fra Drive hentes som i [Kildegrunnlaget for kjelleren på en ny maskin](#kildegrunnlaget-for-kjelleren-på-en-ny-maskin). Punktskyen står kommentert ut i utvalget. Stiene står i scriptenes inndatafiler, og `--list` skriver dem ut.

- **Samme fil hver gang:** alle figurscriptene lagrer med `save_figure()` i `scripts/figure_io.py`. Den fjerner tidsstempelet og versjonsstrengene og bruker fast salt for ID-ene i SVG-en. To kjøringer med samme inndata gir byte-identiske filer (kontrollert 2026-12-07).
- **Resultat-JSON:** figurscriptene for skråningen, tannformene, grunnvannet og punktskyen skriver også resultatfila si (`*_resultat.json`, i git). Den blir lik så lenge inndataene er like.
- **Datoen i tittelfeltet** står i inndatafilene (`tegningsdato` i `graveplan_grunnlag.json` og `tegninger_grunnlag.json`). Revideres en tegning, endres datoen der.
- **Nytt figurscript:** lagre med `save_figure()`, legg til en jobb i `build_figures.py` med utdata og inndata utenfor git, og legg mappa i `.gitignore` hvis den ikke står der.

## Kjente feil og fallbacks

### MUSIQ-modellvekter feiler på Windows (104 MB)

`pyiqa` sin interne nedlasting via `urllib` feiler på store filer på Windows. Last ned manuelt med `requests` første gang:

> **Kjør i:** Git Bash (Windows) – fra prosjektroten

```bash
uv run --with requests python -c "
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

`opencv-python`, `opencv-python-headless` og `opencv-contrib-python` skriver alle til samme `cv2`-mappe. Med ulike versjoner kan `cv2`-importen bryte. `pyiqa` og `facexlib` trekker inn de to første, så alle tre er låst til samme versjon i headeren i `score_auto.py` og `scripts/scoring/`.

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
