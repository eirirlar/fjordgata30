# Ombruk – bilder av tømmerstokker

Oversikt over bildene av tømmerstokker, som grunnlag for å klassifisere stokkene for ombruk. Den henger sammen med ombrukskartleggingen (Enova) og SkatteFUNN-søknaden om konstruktivt ombruk av rundtømmer.

## Filer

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
