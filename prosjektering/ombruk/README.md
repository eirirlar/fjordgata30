# Ombruk – grunnlaget for mulighetsstudien og bildene av tømmerstokker

Mappen er arbeidsgrunnlaget for Enova-studien «Mulighetsstudie ombruk og fleksibilitet». Studien selv ligger i `leveranser/2026-12-20_enova_mulighetsstudie_ombruk_fleksibilitet.md`. Første del av denne filen viser grunnlagsfilene. Resten beskriver oversikten over bildene av tømmerstokker, som henger sammen med studien og med SkatteFUNN-søknaden om konstruktivt ombruk av rundtømmer.

## Grunnlaget for mulighetsstudien

| Fil | Innhold | Lages med |
|---|---|---|
| `krav_og_disposisjon.md` | Hvert krav fra Enova og hvert løfte i søknaden med ordrett sitat og kilde, og disposisjonen for studien | Skrevet for hånd |
| `stokker.csv`, `stokker.md` | De 73 målte kjellerstokkene med diameter, tilstand og klasse, kriteriene for klassene, og mengdene for tømmeret i bygget | `uv run scripts/stokker_klassifisering.py` |
| `stokker_bilder_drive_2026-12-20.csv` | Regnearket med stokkene slik det sto på Drive 2026-12-20, med gjennomgangen til prosjekteringsgruppelederen fra HRP AS | Utskrift fra Drive, endres ikke |
| `inventar.md` | Bygningsdeler utenom tømmer: mengde, tilstand og planlagt bruk | Skrevet for hånd, tall fra `uv run scripts/ombruk_inventar.py count` og `areas` |
| `etasje_3_5.md` | Analysen av 3.–5. etasje: reparasjon på stedet mot nedplukking og reetablering, med konklusjon og arbeidspakker for videre prosjektering | Skrevet for hånd |
| `tegninger/` | Arkitektens tegninger med stedsnavn, akser og nordpil tegnet inn, og beskårne planer, til studien (PNG, ikke i git) | `uv run scripts/ombruk_tegninger.py` |
| `rehabilitering_mot_nytt.md` | Hvert sted prosjektet har valgt mellom å la stå, reparere, ombruke eller erstatte, med begrunnelse og kilde | Skrevet for hånd |
| `fleksibilitet.md` | Fleksibilitet og flerbruk, og arealtallene klimagassberegningen bruker | Skrevet for hånd |
| `strategi.md` | Ombruksanalyse og strategi for demontering, merking, lagring og gjenbruk | Skrevet for hånd |
| `stokker_bilder_endringer_drive.csv` | Hvem som har endret hvilke celler i regnearket, fra revisjonshistorikken på Drive | Uttrekk 2026-12-20. Lages på nytt med `uv run scripts/drive_revisions.py fetch` og `changes` (krever tillatelse til Drive) |
| `slutninger_til_bekreftelse.md` | Påstandene i studien som beskriver arbeid eller vurderinger ut over det kildene ordrett sier, så byggherren kan bekrefte eller tone ned. Internt, sendes ikke | Skrevet for hånd, følger studien |
| `ombruksregneark.csv` | Materiallista til ombruksregnearket: én rad per bygningsdel eller elementgruppe per etasje eller sted, med tresifret kode etter NS 3451, mengde, tilstand, potensial, anbefaling, bilder og kilde for hver verdi. Kilden for regnearket | Skrevet for hånd fra grunnlagsfilene. Regnearket lages med `uv run scripts/ombruk_regneark.py` |
| `ombruksregneark_framside.csv`, `ombruksregneark_kilder.csv`, `ns3451_koder.csv` | Framsiden (felt, verdi, kilde), forkortelsene for kildene med koblingen til dokumentet hver original blir til (artefakt, tittel, hvem, dato, type og hvordan stedet oversettes), og kodelista for NS 3451 slik HRP bruker den i sitt skjema | Skrevet for hånd |
| `ombruksregneark_bilder.csv` | Bildene som er vurdert til regnearket: hva bildet viser, kode, om det er godt nok, bildetekst, lenke til Drive og hvilke rader det står på | Vurdert bilde for bilde 2026-12-21, innenfor et tak på 10 kandidater per kode |
| `ombruksregneark_ns3451_kobling.csv` | Tabell fra tagg, tema og elementtype i bilderegistrene til NS 3451-kode. Koblingen treffer dårlig og brukes bare til å plukke kandidatbilder | `uv run scripts/ombruk_regneark_kandidater.py` leser den |
| `ombruksregneark_kladd.md` | Arbeidsnotatet for regnearket: ark, kolonner, regler for kobling, radlista, avvik mellom kildene, kontrollen mot Franzefoss og åpne punkter. Internt, sendes ikke | Skrevet for hånd |

Ombruksregnearket (`leveranser/2026-12-21_ombruksregneark_fjordgata_30.xlsx`) følger oppsettet HRP bruker for ombrukskartlegging og har arkene Framside, Materialliste, Kjellerstokker og Koder og forklaring. `scripts/ombruk_regneark.py` kontrollerer CSV-ene, regner miljøeffekten fra `klimagass/resultat.json` og legger inn små bilder med lenke til originalen på Drive. Bildene leses lokalt fra `temp/bilder/processed/` og `temp/stokker_crop/`, som ikke er i git. Mangler et bilde lokalt, settes bare lenken inn.

Regnearket lages i to utgaver fra de samme CSV-ene. CSV-ene har originalhenvisningene (forkortelse og linje, ID eller avsnitt). Standardkjøringen, `uv run scripts/ombruk_regneark.py`, lager den eksterne utgaven til `leveranser/`: alle henvisninger er oversatt til dokumentene en leser utenfor prosjektet kjenner, og peker dit innholdet faktisk står: studien med kapittel der innholdet står der, ellers arbeidsnotatet eller tabellen i datagrunnlaget med tittelen vedlegg A i studien bruker (for eksempel «Klassifiseringen av tømmeret» med avsnitt), ombruksrapporten fra 2023 med post, energikartleggingen med side, og så videre, og arket Koder og forklaring har en grunnlagsliste i stedet for forkortelsene. Kapitlene i studien regnes ut fra overskriftene når scriptet kjører. En henvisning som ikke kan oversettes, et kapittel i studien som ikke er ført som kobling, et dokument som brukes i en celle uten å stå i grunnlagslista, eller en celle med sti, filnavn eller forkortelse, stopper kjøringen. `uv run scripts/ombruk_regneark.py --internal` lager den interne utgaven med forkortelsene til `temp/2026-12-21_ombruksregneark_fjordgata_30_intern.xlsx`, aldri til `leveranser/`. Koblingen og reglene står i del 10 av `ombruksregneark_kladd.md`.
| `avfall/` | Leveransene til Franzefoss med transport og Franzefoss sitt klimaregnskap (`franzefoss.csv`, `franzefoss_uttrekk.md`, rådata i `portal/`), figurene (`figurer/`), bildene av avfall, sortering, avdekking og ombruk (`bilder.csv`, `bildeklassifisering/`) og redegjørelsen (`README.md`) | `uv run scripts/franzefoss_fetch.py` (innlogging fra miljøvariabler, `--offline` uten), `uv run scripts/ombruk_avfall_figurer.py` og `uv run scripts/ombruk_avfallsbilder.py` |
| `klimagass/metode.md` | Metoden for klimagassberegningen, med alternativer og valg | Skrevet for hånd |
| `klimagass/faktorer.csv` | Utslippsfaktorer fra EPD-er, én rad per modul. CSV-en er kilden og rettes direkte | Hentet 2026-12-20 |
| `klimagass/referanse.md` | Nøkkeltall for nybygg, riving, avfall, strøm og biogent karbon | Skrevet for hånd |
| `klimagass/kilder/` | Kildene til metode, faktorer og nøkkeltall som tekst med `kilde:`, `url:` og `hentet:` i forsiden | Lastet ned 2026-12-20 |
| `klimagass/mengder.csv`, `mengder_inndata.json`, `mengder.md` | Mengdene beregningen bruker | `uv run scripts/ombruk_mengder.py` (`--check`) |
| `klimagass/beregning_inndata.json`, `resultat.json`, `resultat.md` | Valg og nøkkeltall, og resultatet av beregningen | `uv run scripts/ombruk_klimagass.py` (`--check`) |

Rekkefølgen når noe endres: `stokker_klassifisering.py`, så `ombruk_mengder.py`, så `ombruk_klimagass.py`. Tallene i studien hentes fra `resultat.md` og de andre grunnlagsfilene og rettes der, ikke i studien.

**Navn.** Studien har ett navn per sted og per register (kjelleretasjen med kjelleren og krypkjelleren, tømmerregisteret, bygningsmodellen, kjellerstokkene, ombruksrapporten fra 2023, kartleggingen i studien, den pliktige ombrukskartleggingen). De står i studiens delkapittel 2.1 og i ordlisten i vedlegg F, og nye dokumenter og regneark bruker de samme. Hvem som er hvem i teamet, står i `docs/prosjektteam.md`.

## Hentet fra Drive 2026-12-20

Oppslaget på Drive gjelder fillista fra 2026-12-20 (`temp/drive_fjordgata30_ls-R_2026-12-20.txt`, ikke i git).

| Hentet | Ligger i repoet som | Innhold |
|---|---|---|
| `Minilager/Ombruk/Bilder/stokker_bilder` (Google Regneark, sist endret 2026-12-16) | `stokker_bilder_drive_2026-12-20.csv` | 2 230 rader, de samme som i `stokker_bilder.csv`. Revisjonshistorikken på Drive (hentet 2026-12-20, se under) viser hvem som har gjort hva: Kristian gikk gjennom 242 rader 11.12.2026 og rettet i prosjektets kolonner, ikke i sine egne. Ole Morten fylte ut sine kolonner for alle radene 14.–16.12.2026 |
| `Arkiv/Dokumentasjon/230622 Ombrukskartlegging.pdf` | `bakgrunn/2023-06-22_ombrukskartlegging.md` | Ombrukskartlegging fra 2023: tabell etter NS 3451 med mengder per bygningsdel og tenkt ombruk. Regner ikke klimagevinst. Forfatter står ikke i dokumentet |
| `Minilager/98 Bilder/Kristian 2026 minilager/Fjordgata30Tømmer` (2026-12-03) | `bakgrunn/2026-12-03_kristian_tommer.md` | Dokumentet er tomt, uten tekst og bilder |
| `Arkiv/Referat/2023.06.21 Syllstokken` | `bakgrunn/2023-06-21_referat_syllstokken.md` | Kort notat fra kontakt med et tømrerfirma i 2023. Sier ingenting om stokkene |

**Revisjonshistorikken til regnearket** (Drive-API-et, `revisions`, lesetoken, 2026-12-20). Arket har seks lagrede revisjoner. Endringene celle for celle står i `stokker_bilder_endringer_drive.csv` (tidspunkt, hvem, lenke til utsnittet, kolonne, før og etter). Radene er koblet på lenken til utsnittet, fordi arket ble sortert om 16.12.

- **Kristian, 11.12.2026 kl. 14–23 (UTC):** 242 rader, alle i prosjektets kolonner. Demonteres er endret i 178 rader (usikker til nei 92, usikker til ja 71, nei til ja 9, ja til nei 6), ombruk i 87 (O til K 38, O til N 35, N til O 13, N til K 1), diameter i 74 og kommentar i 188. Hans egne kolonner er tomme. Prosjektets kolonner i arket inneholder derfor hans vurdering for disse radene.
- **Ole Morten, 14.12 og 16.12.2026:** egne kolonner for alle 2 230 rader: demonteres og ombruk for alle, diameter for 1 941 og kommentar for 27. Ombruk og diameter er like prosjektets kolonner (med Kristians rettelser) i alle rader. Demonteres avviker i 2 rader (og i 35 rader bare ved stor eller liten forbokstav).
- Siste revisjon (16.12) lot seg ikke eksportere (for mange forespørsler), så tilstanden etter den er lest fra arket slik det ble hentet 20.12.

**Mangler:**

- Lengde er ikke målt for noen stokk. Kjellerstokkene har bare diameter i én ende.
- Dokumentet til Kristian fra 2026-12-03 er tomt.
- Det er ikke funnet lister eller målinger utenom regnearket og filnavnene på bildene.
- Notater fra befaringene 11.03.2026 og 11.04.2026 ligger ikke i repoet.

## Filer for bildene av tømmerstokker

| Fil | Innhold |
|---|---|
| `stokker.json` | Én post per beskåret bilde: originalen (sti i `temp/bilder/` og Drive-ID), beskjæringsboksen, prosjektets anslag (diameter, lengde, ombruk, kommentar) og Drive-ID-en til det beskårne bildet når det er lastet opp. Kilden for CSV-en og de beskårne bildene. |
| `stokker_bilder.csv` | Arket som skal lastes opp til Drive og gjøres om til Google Sheets. Lages av `stokker.json`. |
| `dubletter.csv` | Like bilder på Drive (samme innhold eller samme tidspunkt), med forslag til hvilken fil som beholdes. Lages med `duplicates`. |
| `dubletter_vurdert.csv` | Byggherrens vurdering av gruppene i `dubletter.csv`: `dublett` (fila i `slettes` legges i papirkurven) eller `ulike bilder` (alle beholdes), med Drive-ID-ene i gruppen og status for slettingen. `duplicates` hopper over grupper der alle filene er vurdert. En gruppe som får en ny fil, kommer med igjen. |
| `slettes_drive.csv` | Identiske kopier (samme md5) som skal slettes på Drive, med lenke til kopien som beholdes. Kolonnen `slettet` viser status: lagt i papirkurven, beholdt (fordi originalen allerede lå i papirkurven) eller lå allerede i papirkurven. Kopiene er fjernet fra Drive, og bildepipelinen har tatt dem ut av henteloggen (2026-12-08). |

De beskårne bildene ligger i `temp/stokker_crop/`, ikke i git. Byggherren laster dem opp til Drive.

## Kolonner i CSV-en

`crop_drive`, `original_drive`, `dato` (fra EXIF, ellers opplastingstiden på Drive; tom når datoen ikke finnes), og for hver av prosjektet, Kristian og Ole Morten: `demonteres_*`, `diameter_cm_*`, `lengde_cm_*`, `ombruk_*` og `kommentar_*`.

- **Demonteres:** ja, nei eller usikker. Det sier om elementet skal tas ned i det hele tatt. Laftveggene og bjelkelaget som skal bli stående, får «nei». Prosjektets verdi er et anslag, så Kristian og Ole Morten kan filtrere på den, og de svarer endelig.

- **Ombruk:**
  - **N:** konstruktivt ombruk
  - **O:** ombruk uten bærende funksjon
  - **K:** kastes
- **Prosjektets verdier er anslag.** Kommentaren sier hva anslaget bygger på (avlest tommestokk, eller anslått uten tommestokk ved sammenligning) og hvor sikkert det er. Tilstand og andre merknader står også der, for eksempel at samme stokk finnes i et annet bilde. Det er Kristian og Ole Morten som verifiserer.
- **Lengde** er tom der stokken ikke er hel i bildet. Ingen av bildene viser hele lengden med mål.

## Slik lages det

```bash
uv run scripts/stokker_bilder.py candidates [--from 2026-10-01]   # kandidater og kontaktark i temp/stokker/
uv run scripts/stokker_bilder.py crop                             # beskårne bilder i temp/stokker_crop/
uv run scripts/stokker_bilder.py csv                              # stokker_bilder.csv
uv run scripts/stokker_bilder.py crop --from-nr N --copy-to DIR   # ny runde: utsnittene fra nr N også i en egen mappe
uv run scripts/stokker_bilder.py csv --from-nr N --out FIL        # ny runde: bare radene fra nr N, til å lime inn i arket
uv run scripts/stokker_bilder.py duplicates                       # dubletter.csv
uv run scripts/stokker_bilder.py trash-duplicates [--dry-run]    # vurderte dubletter i papirkurven (skrivetoken)
```

- **Kandidatene:** bildene bildebehandlingen har merket som stokk (RAM-taggene `log`, `tree trunk`, `stump`, `timber`, `firewood` i `data/scores_ram.csv`), fra og med datoen. Med `--all-timber` kommer også `beam`, `lumber`, `plank`, `wood`, `wooden` og `board` med, og med `--newest-first` sorteres de nyeste først.
- **Originalene** leses fra `temp/bilder/extracted/` (lastet ned av `score_all.py`), ikke fra de nedskalerte bildene i `processed/`.
- **Drive-lenkene til originalene** kommer fra `temp/bilder/.drive_sync.json`.
- **Når de beskårne bildene er lastet opp** (mappa `stokker_crop` på Drive, utenfor bilder1 og bilder2): `uv run scripts/stokker_bilder.py crop-ids <mappelenke>` fører Drive-ID-ene inn som `crop_drive_id` etter filnavn og lager CSV-en på nytt. Den krever tillatelse til Drive.
- **En ny runde med bilder** etter at regnearket er tatt i bruk, legges til med `nr` etter det høyeste som finnes, så de gamle numrene står fast. `crop --copy-to` legger utsnittene i en egen mappe, som byggherren drar inn i `stokker_crop` på Drive. Deretter kjøres `crop-ids`, og `csv --from-nr N --out FIL` gir radene som limes inn nederst i arket. Arket importeres ikke på nytt, fordi svarene fra Kristian og Ole Morten da ville forsvinne.
- **Rader uten original på Drive** beskjæres alltid, også når utsnittet dekker nesten hele bildet, så de får et bilde å lenke til.

## Utvalget (2026-12-07, andre runde)

- **Kandidater:** alle de 1 905 bildene som bildebehandlingen har merket med tømmer (`candidates --all-timber --newest-first`): `log`, `tree trunk`, `stump`, `timber`, `firewood`, `beam`, `lumber`, `plank`, `wood`, `wooden` og `board`. Ingenting er kuttet. Rekkefølgen er nyeste først, og bilder uten dato kommer sist. Nummeret (`nr`) i `stokker.json` er plassen i `temp/stokker/kandidater.csv`.
- **Gjennomgått:** alle 1 905 bildene, ett og ett. 1 677 bilder viser stokker, bjelker, stolper eller annet tømmer og har gitt 3 120 rader. 228 bilder viser ikke tømmer (innredede rom, gips, panel, folk o.l.).
- **Demonteres (prosjektets anslag):**
  - **nei** (1 454 rader): elementer som står i bygget, som laftvegger, bjelkelag, stolper og dragere i innredede etasjer og på loftet
  - **ja** (273 rader): løse stokker og bjelker som ligger på gulvet, i stabler eller i container
  - **usikker** (1 393 rader): elementer i kjelleren og åpnede gulv der det ikke er avklart hva som tas ut
- **Ombruk (prosjektets anslag):** 2 184 N, 778 O og 158 K. Alle har lav sikkerhet.
- **Diameter:** anslått for 2 680 rader. Den er lest av tommestokken der den finnes, og ellers anslått ved sammenligning. Lengde er ikke anslått for noen rader.
- **Beskårne bilder:** filnavnet er `<nr>_<originalens navn>_<n>.jpg`. Nummeret står først fordi ulike bilder kan ha samme filnavn i ulike mapper på Drive. 86 rader mangler original i registeret og er beskåret fra den nedskalerte kopien. Det står i kommentaren.
- **Dubletter:** et bilde som er tatt i samme sekund som bildet før (serie- eller HDR-kopi), har «Dublett eller samme motiv som bildet før» i kommentaren. Fila for å rydde dubletter på Drive er `dubletter.csv`, se under.
- **Bilder fjernet fra Drive (2026-12-08):** mappa `processed` i bilder2 inneholdt 1 256 nedskalerte kopier fra en tidlig versjon av bildebehandlingen. Byggherren slettet den, og bildepipelinen har fjernet bildene. 1 132 rader fra 667 av disse bildene har fått feltet `fjernet` i `stokker.json` og er tatt ut av `stokker_bilder.csv`, som nå har 1 988 rader. De beskårne bildene deres er slettet fra `temp/stokker_crop/`. Dublettkommentarer på de gjenværende radene som pekte på et fjernet bilde, er fjernet (883 rader) eller skrevet om til «Dublett av bildet med samme tidspunkt» der et annet bilde fra samme sekund er igjen (17 rader). Forklaringen om to versjoner av bildene fra november–desember 2022 gjaldt disse kopiene. Originalene til de fleste kopiene (HRP AS, SAAHA og Rambøll i bilder2, lastet opp 2023) ble hentet samme dag og har fått nye navn med løpenummer, for eksempel `20230126_131611_001.jpg`. De kommer med som nye kandidater ved neste `candidates`-runde. Radene med `fjernet` blir stående som historikk og kobles ikke om.

## Dubletter på Drive

`uv run scripts/stokker_bilder.py duplicates` skriver `dubletter.csv`, med én rad per fil i en gruppe av like bilder:

- **identisk innhold:** samme md5
- **samme tidspunkt:** samme sekund i filnavnet fra bildebehandlingen

Kolonnene er `gruppe`, `behold` (ja for den første, ellers «slett?»), `drive`, `fil`, `lastet_opp` og `bildebehandling`. Byggherren går gjennom fila og sletter på Drive selv. Kjøringen 2026-12-07 ga 2 308 rader, hvorav 1 203 «slett?». Etter at kopiene og mappa `processed` er fjernet fra Drive, hadde den 58 rader (2026-12-08 formiddag). Etter at 211 originaler i bilder2 ble hentet samme dag, har den 74 rader i 32 grupper, alle «samme tidspunkt», hvorav 42 «slett?». Byggherren har vurdert alle 32 gruppene. 20 var dubletter: ett opptak lagret to ganger i samme mappe, med ett sekunds forskjell eller `(0)` i navnet, eller som HEIC og JPEG. Den ene fila ble lagt i papirkurven 2026-12-08. 12 var ulike bilder. Vurderingene står i `dubletter_vurdert.csv`, og `dubletter.csv` er nå tom. Bildepipelinen har fjernet de 20. Stokk-radene deres har fått `fjernet` (20 rader), 8 rader er koblet om til fila som ble beholdt, og 16 dublettkommentarer på de beholdte radene er rettet. `stokker_bilder.csv` hadde da 1 968 rader.
- **Originalene fra bilder2 (2026-12-08):**
  - **Flyttet over:** 108 av de 211 originalene som ble hentet, er samme bilde som en slettet kopi. De 184 radene til kopiene er flyttet til originalene, og feltet `overfort_fra` viser kopiens navn.
  - **Nye:** 17 andre med tømmermerke er gjennomgått og har gitt 5 rader.
  - **Resultat:** `stokker_bilder.csv` har 2 157 rader.
- **Beskjæring:** et utsnitt som dekker minst 80 % av et bilde med bare én rad, beskjæres ikke. `crop_drive` lenker da til originalen. Det gjelder 83 rader.

- **Identiske kopier (samme md5) er sikre dubletter.** De 130 kopiene er flyttet til `slettes_drive.csv`. De er fjernet fra Drive og fra bildepipelinen, så `duplicates` og koblingen til originalene ser dem ikke lenger.
  - 84 rader i `stokker.json` lenket til en slik kopi. Lenken er flyttet til kopien som beholdes, og ingen rader er fjernet.
  - Ingen bilder stod dobbelt i stokker-CSV-en.
- **Bilder fra samme tidspunkt er ikke sikre dubletter.** Det er serie- eller HDR-bilder som kan være ulike, og de må ses på før de slettes. Etter at kopiene ble tatt ut, har `dubletter.csv` 2 100 rader, hvorav 1 073 «slett?».

## Ny runde 2026-12-11: stokkene i kjelleren

- **Bildene:** Kristians 73 bilder i «Grunnmurstokker 2026 Desember» (11.12.2026). Hvert bilde viser endeflaten av én stokk med målebånd. Kristian har skrevet nummeret (Ø1–54, N1–10, og «Pillar» med søylenummer), diameteren i mm og tilstanden (fukt, kort, skadet, behold) i filnavnet.
- **Radene:** `nr` 2018–2090, én rad per bilde. Der målebåndet går over to stokker, gjelder raden den som er målt, og kommentaren sier hvilket bilde den andre har.
- **Prosjektets kolonner:**
  - **Diameter:** Kristians mål fra filnavnet, og kommentaren sier at det er hans mål. Kristians egne kolonner står tomme.
  - **Demonteres:** «nei» der han skriver «behold», ellers «usikker».
  - **Ombruk:** N, men O når stokken er kort eller under 18 cm, og K når den er kort og skadet.
  - **Uklare filnavn:** står i kommentaren (to bilder med Ø29, Ø49 uten mål, «N210», «N9_190» uten enhet).
- **Ikke med:** bildene av murfoten fra samme dag. De viser de samme stokkene der de ligger.
- **Resultat:** `stokker_bilder.csv` har 2 230 rader. Utsnittene for opplasting ligger i `temp/stokker_crop_nye_2026-12-11/` (73 filer).
