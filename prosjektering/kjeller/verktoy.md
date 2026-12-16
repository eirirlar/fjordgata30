# Verktøy for tegninger og modeller av kjelleren

Vurdering av hvordan DWG, IFC og punktsky (E57) fra Drive kan brukes til tegningene av kjelleren. Ingenting er installert. Det som står som «testet», er kjørt på maskinen 2026-12-01 mot filene i `temp/drive_fjordgata30/`.

## 1. Hva som finnes i kildegrunnlaget

| Format | Filer (Drive-sti under «Fjordgata 30») | Dato | Merknad |
|---|---|---|---|
| DWG | `Arkiv/Dokumentasjon/2023.04.27 SAHAA/-1. etasje plan.dwg`, `Snitt A.dwg`, `Snitt B.dwg`, `Snitt C.dwg` | 2023-04-29 | Format AC1032 (AutoCAD 2018). Eksisterende bygg, SAHAA. |
| DWG | `Arkiv/Forprosjekt_2025/Datarom FG30 2025/Entrepriseunderlag 2025/Vedlegg5_dwg-filer/Vedlegg5_A20-11 Plan -1. etasje fase 2.dwg`, `Vedlegg5_A30-12 Snitt A.dwg`, `Vedlegg5_A30-13 Snitt B.dwg` | 2025-07-04 | Format AC1032. Forprosjektet 2025 (kontorkonseptet). |
| IFC | `.../Vedlegg5_ifc-filer/IFC_20230929-Fjordgata eksisterende.ifc`, `IFC_250812_IFC fase 1.ifc`, `IFC_250812_IFC fase 2 .ifc` | 2025-08-11/15 | IFC2X3, eksportert fra Archicad. 14, 37 og 46 MB. |
| IFC | `Arkiv/Fjordgata_30.ifc` (2022-02-12), `Arkiv/v2 modell.ifc` (2022-09-21) | 2022 | Eldre konseptmodeller. Ikke undersøkt nærmere. |
| E57 | `Arkiv/Modell/Punktsky_Segmentert/`: `Fjordgata30_10mm_UB.e57` (282 MB), `_Uetg.e57` (515 MB), `_1etg.e57` (610 MB), `_2etg.e57` (493 MB), `_3etg.e57` (458 MB), `_4etg.e57` (427 MB), `_5etg.e57` (345 MB) | 2023-03-06 | Laserskanning med 10 mm punktavstand, segmentert per etasje med overlapp. «UB» er antakelig «under brygga» eller «under bygg». Alle sju ligger i `temp/drive_fjordgata30/` (UB og Uetg hentet 2026-12-01, 1.–5. etasje 2026-12-16). Den samlede skyen i 3, 10 og 30 mm, enkeltoppstillingene, registreringsrapporten og vedleggene om fastmerker og situasjonskart, som kvalitetsrapporten nevner, finnes ikke i mappa «Fjordgata 30» (fillista fra 11.12.2026). Kvalitetsrapporten fra skanningen ligger i `Arkiv/Dokumentasjon/`. |
| PDF (vektor) | Arkitekttegninger fra Archicad og InDesign: SAHAA-planer og -snitt (2023), tegningssettet 23.01.2026, rammesøknadstegningene E-9 til E-27 (2026), forslag til plassering av kjellervegg (BYA, 2026) | 2023–2026 | A3, målestokk 1:100 der det er oppgitt. Inneholder ikke rasterbilder, bare vektorgrafikk. |
| PDF (raster) | `Kjellernivå FG30-øst.pdf`, `Kjellernivå FG-vest.pdf`, `Snitt vegg_gulv_FG30.pdf`, `Kjeller. Løsning mot yttervegg*.pdf` | 2026 | Laget i Word, med ett innlimt bilde hver (håndskisse eller skjermbilde). |

DWG, IFC og E57 lastes ikke ned som standard. Se de kommenterte linjene i `drive_utvalg.txt`.

## 2. Hva som finnes på maskinen

| Verktøy | Status | Hva det kan brukes til her |
|---|---|---|
| FreeCAD 1.1 (`C:\Program Files\FreeCAD 1.1`, 2,2 GB) | Installert | BIM-arbeidsbenken leser og skriver IFC. Med innebygd **ifcopenshell** og **numpy** (Python 3.11 i `bin/python.exe`). E57Format-biblioteket følger med (punktsky-import i Points-arbeidsbenken). DWG-import krever en ekstern konverter (se under). |
| Inkscape | Installert | Redigering av SVG (tegninger med lag og mål). Kan åpne PDF direkte. |
| poppler (`pdftocairo`, `pdftoppm`, `pdftotext`, `pdfimages`) | Installert | PDF til SVG (vektor) eller PNG, og uttrekk av tekst og bilder. |
| ImageMagick 7 | Installert | Forhåndsvisning av SVG/PDF som PNG. |
| LibreOffice | Installert | Draw åpner ikke DWG i formatet AC1032. Ikke relevant. |
| pandoc | Installert | Beskrivelser til docx og pdf (allerede i bruk i prosjektet). |
| DWG-konverter (ODA File Converter, LibreDWG eller QCAD Pro) | **Mangler** | Trengs for å lese DWG-filene i FreeCAD. |
| CloudCompare | **Mangler** | Trengs for å måle i punktskyen på en effektiv måte. |

## 3. Testet

1. **IFC:** `IFC_250812_IFC fase 2 .ifc` leses med FreeCADs `python.exe` og ifcopenshell på ca. 20 sekunder.
   - Etasjer, med nivå relativt til «Hav» (0,0): -1. etasje +3 100 mm, 1. etasje +4 960 mm, 2. etasje +7 760 mm.
   - -1. etasje har 315 elementer: blant annet 48 søyler, 65 bjelker, 58 vegger, 2 dekker og 10 dører.
   - Den eksisterende modellen (`IFC_20230929-Fjordgata eksisterende.ifc`) har samme etasjenivåer og 48 søyler i -1. etasje.
   - Det er **ikke avklart** om «Hav» = 0 betyr kote 0 i høydesystemet NN2000. Det må avklares før modellen brukes som fasit for koter. RIB har satt dimensjonerende vannstand til kote +3,20, og modellens -1. etasje ligger på +3 100.
2. **Vektor-PDF til SVG:** side 1 av `Fjordgata 30 - Planer PDF.pdf` (SAHAA, «Plan -1. etasje», 1:100, A3, 27.04.2023) ble omgjort med `pdftocairo -svg` på ca. 1 sekund. Resultatet er en SVG på 2 MB med ca. 7 000 vektorstier. Mål og romnavn følger med som geometri og tekst.
3. **DWG:** filene har formatet AC1032. FreeCAD har importfunksjon (`Mod/Draft/importDWG.py`), men den trenger en konverter som ikke er installert. Ikke testet videre.
4. **E57:** ikke åpnet. Filene er 282 og 515 MB.

## 4. Hva som må installeres for å bruke DWG og E57 direkte

Størrelsene er omtrentlige og ikke kontrollert mot leverandørene.

| Verktøy | Lisens | Omtrentlig størrelse | Gir |
|---|---|---|---|
| ODA File Converter | Gratis, proprietær (krever registrering hos Open Design Alliance) | ca. 100 MB | DWG ↔ DXF, som FreeCAD bruker automatisk ved DWG-import |
| LibreDWG (`dwg2dxf`) | GPL-3 (fri) | ca. 20 MB | DWG → DXF. Støtten for AC1032 er delvis, og tekst og mål kan falle bort. |
| QCAD Professional | Kommersiell (prøveversjon finnes). Community-utgaven leser ikke DWG. | ca. 150 MB | 2D-tegning direkte i DWG |
| CloudCompare | GPL (fri) | ca. 100 MB | Visning, snitt og måling i E57, f.eks. søyleposisjoner og høyder |

Alle krever brukerens godkjenning før installasjon.

## 5. Vurdering

**PDF-versjonene er nok til de første tegningene.**

- De sentrale planene og snittene finnes som vektor-PDF i målestokk 1:100: SAHAA 2023, forprosjektet 2025, tegningssettet 23.01.2026 og rammesøknadstegningene 2026.
- `pdftocairo -svg` gir en nøyaktig underlagstegning. Tegninger av kjelleren kan lages som SVG med eget lag for nye bygningsdeler (bunnplate, vegger, fundamenter, fuger, gjennomføringer) over et låst underlag.
- Det krever ingen installasjon.
- En SVG i målestokk 1:100 (1 mm på arket = 100 mm i virkeligheten) kan senere legges inn som underlag i CAD eller i FreeCAD uten at beskrivelsene må skrives om. Det forutsetter at hver bygningsdel i tegningene har samme ID som i beskrivelsen (f.eks. «V-01 yttervegg mot kanal»).

**IFC brukes til kontroll av mengder og nivåer, ikke som tegningsgrunnlag.**

- Modellen kan leses nå med FreeCAD sin Python, og nivået for -1. etasje og søyleantallet kan sammenlignes med beskrivelsene.
- Modellen er laget for kontorkonseptet (forprosjektet 2025). Den viser ikke den nye betongkjelleren.

**DWG og E57 utsettes** til det er behov for det:

- **DWG:** når en rådgiver eller entreprenør skal ha tegningsfiler, eller når SVG-underlaget ikke er nøyaktig nok.
- **E57:** når søyleposisjoner og høyder skal måles inn digitalt. Oversikten over kjellerdokumentene sier at skanningen mangler søylene innerst mot Fjordgata, og at Ole Morten måler dem opp manuelt.

Anbefalt rekkefølge: ODA File Converter først, CloudCompare bare hvis punktskyen faktisk skal brukes.

## 6. Avklart med byggherren 2026-12-03

- **Punktskyen:** brukes ikke. SAAHA har analysert punktskyen og laget IFC-modeller før («eksisterende») og etter ombygging («standard»), begge eksportert fra Archicad 26 den 29.08.2023. Datoen 20230929 i filnavnene er feil. **Oppdatert 2026-12-06:** punktskyen «UB» er brukt til å telle betongvangene, med `scripts/kjeller_vanger_punktsky.py` (pye57 via `uv run`, uten installasjon). Skyen knyttes til aksesystemet ved å pare søylene i skyen med søylene i IFC (50 søyler, 7 cm rms).
- **Skanningen:** ble trolig gjort fra utsiden. Innsiden av natursteinsmuren og området bak den var utilgjengelig, så geometrien der i IFC er ikke målt.
- **CloudCompare:** installeres ikke.

## 7. Formater (byggherren 2026-12-03)

- **På sikt:** CAD er det beste formatet, sannsynligvis først et verktøyspesifikt CAD-format, med mulighet for eksport til STEP, STL og lignende.
- **SVG:** et praktisk første steg for å få en plan det går an å resonnere rundt, ikke et sluttformat.
- **Rapporter:** Markdown som lenker til tegninger. Om tegningene er SVG eller PNG spiller liten rolle, for alt rendres til PDF til slutt.
- **Videre:** formatene avklares etter hvert som deloppgavene løses.

## 8. IFC uten FreeCAD

IFC-modellene leses med `uv run scripts/ifc_inspect.py`. Scriptet bruker ifcopenshell fra PyPI via uv, så FreeCAD trengs ikke for å lese modellene. Testet 2026-12-03 på «eksisterende»-modellen: veggene i -1. etasje med lengde, bredde, høyde, volum og plassering.

## 9. Forbehold

- Hva rasterbildene i Word-PDF-ene (snitt og kjellernivåer) viser, står i kildelista (`kilder.md`). Målestokk mangler, så de kan bare brukes som prinsippskisser.
- Høydereferansen i IFC og i tegningene (kote eller relativ ±0) er ført i avklaringslista (`avklaringer.md`).
