# Ombruksregnearket for Fjordgata 30: kladd

Arbeidsnotat. Sendes ikke. Notatet bestemmer oppsettet for ombruksregnearket (xlsx) etter HRPs skjema for ombrukskartlegging: arkene, feltene på framsiden, kolonnene i materiallista og i arket for kjellerstokkene, reglene for kobling mot NS 3451, radlista og det som er åpent. Del 2 (tilstand, potensial, anbefaling og bilder per rad) føres inn senere i samme fil.

Dato: 2026-12-21\
Mal: HRPs skjema fra et annet prosjekt (`Ombrukskartlegging_TEK17_Aukraheimen.xlsx`, 82 MB, ikke i git). Under arbeidet ble det skrevet ut som tekst til en arbeidsfil som ikke er tatt vare på. Henvisningene «HRP:linje» viste til den fila. Det som trengs fra skjemaet, står i del 2, 3.3 og vedlegg A, og kodelista i `ns3451_koder.csv`.\
Kilder: studien (`leveranser/2026-12-20_enova_mulighetsstudie_ombruk_fleksibilitet.md`) for hva som er med, hva ting heter og hva som er konkludert. Tall, mål og bildelenker fra grunnlagsfilene i denne mappen.

## Forkortelser for kilder

Samme forkortelser brukes i CSV-ene og i den interne utgaven av regnearket. De skrives `FORK:linje`, `FORK:linje–linje`, `FORK:ID`, `FORK:§avsnitt` (et avsnitt i et arbeidsnotat, for eksempel `STK:§2.1`) eller `FORK` alene i parentes (hele dokumentet, for eksempel «(INV)» når setningen gjelder hva arbeidsnotatet sier). Henvisninger i fritekst skrives i parentes, flere skilt med `; ` eller `, `. Filnavn brukes ikke som henvisning i CSV-ene. Den eksterne utgaven oversetter alle henvisningene til dokumenter en leser utenfor prosjektet kjenner (del 10).

| Forkortelse | Fil | Viser til |
|---|---|---|
| ST | `leveranser/2026-12-20_enova_mulighetsstudie_ombruk_fleksibilitet.md` | linje |
| INV | `prosjektering/ombruk/inventar.md` | linje |
| STK | `prosjektering/ombruk/stokker.md` | linje |
| STKC | `prosjektering/ombruk/stokker.csv` | stokk-ID (Ø1, N3 …) |
| STR | `prosjektering/ombruk/strategi.md` | linje |
| E35 | `prosjektering/ombruk/etasje_3_5.md` | linje |
| KG | `prosjektering/ombruk/klimagass/mengder.csv` | mengde-ID (M4.02 …) |
| KGR | `prosjektering/ombruk/klimagass/resultat.json` | post i `poster_middels` |
| FF | `prosjektering/ombruk/avfall/franzefoss.csv` | fraksjon |
| BER | `prosjektering/kjeller/beregninger/beregninger.md` | linje |
| REG | tømmerregisteret: `prosjektering/ombruk/stokker.json` og `stokker_bilder_drive_2026-12-20.csv` | `nr` i registeret |
| OR23 | `bakgrunn/2023-06-22_ombrukskartlegging.md` (ombruksrapporten fra 2023) | post (222.4 …) eller linje |
| TA | `bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt` | linje |
| EK | `bakgrunn/enova/energikartlegging_v2/energikartlegging_v2.md` | linje |
| RT | `bakgrunn/2026-12-17_rammetillatelse_minilager.md` | linje |
| MAT | `bakgrunn/eiendom/2013-10-30_eiendomsinformasjon_matrikkelen.md` | linje |

NB: `inventar.md` bruker «OK23» om tekstuttrekket i rammesøknaden fra 2023 (`bakgrunn/2023-07-06_rammesoknad_kontor_beskrivelse.txt`), ikke om PDF-avskriften av ombruksrapporten. Regnearket bruker derfor OR23 om ombruksrapporten, så de to ikke blandes.

Regelen for kilde: en verdi får kilden der den står i grunnlagsfila (for eksempel `INV:56`), ikke originalkilden grunnlagsfila viser til. Grunnlagsfila sier selv hvor tallet kommer fra.

## 1. Arkene

| Ark | Navn i xlsx | Hva det er til | Lages fra |
|---|---|---|---|
| 1 | `Framside` | Fakta om bygget, hvem som har kartlagt, bilde og situasjonskart, som HRPs framside (HRP:11–69), med en kolonne for kilde i tillegg | `prosjektering/ombruk/ombruksregneark_framside.csv` (ny) |
| 2 | `Materialliste` | Én rad per bygningsdel eller elementgruppe per etasje eller sted, med NS 3451-kode. HRPs 17 kolonner i samme rekkefølge (A–Q), og fem kolonner lagt til etter dem (R–V). Ett bilde per rad. | `prosjektering/ombruk/ombruksregneark.csv` (ny), bildevurderingene, kodelista, `klimagass/resultat.json` |
| 3 | `Kjellerstokker` | De 73 stokkene som er målt én og én, én rad per stokk, med bilde av endeflaten | `stokker.csv`, `stokker.json`, utsnittene i `temp/stokker_crop/` |
| 4 | `Koder og forklaring` | Grunnlagslista (ekstern utgave) eller forkortelsene for kilder (intern utgave), de tillatte verdiene i kolonnene med fast sett og hva de betyr, og hele kodelista for NS 3451 slik HRP har den (HRP:292–533) | `prosjektering/ombruk/ombruksregneark_kilder.csv` (ny), `prosjektering/ombruk/ns3451_koder.csv` (ny) |

Kodelista hører med. HRP har den som eget ark (`Ark1`), og en leser fra HRP eller en ombruksaktør trenger forklaringen på forkortelsene og verdiene for å lese materiallista. Den samles derfor i ett ark med forklaringene.

Nye datafiler som scriptet leser, i tillegg til `ombruksregneark.csv`:

- `ombruksregneark_framside.csv`: kolonnene `field`, `value`, `source`. Én rad per felt i del 2 under, i samme rekkefølge.
- `ombruksregneark_kilder.csv`: kolonnene `abbr`, `file`, `refers_to`, `description` (tabellen over), og koblingen til artefakten: `artifact`, `title`, `author`, `date`, `type`, `place`, `place_label`, `map` (del 10).
- `ns3451_koder.csv`: kolonnene `code`, `name`. De 235 kodene fra HRP:299–533, ordrett (også «Oppfôret»).
- CSV-en med bildevurderingene (navnet bestemmes av den som lager den, forslag `ombruksregneark_bilder.csv`). Scriptet trenger minst `image_id`, `file`, `drive_url` og `caption`.

## 2. Framsiden

Feltene i HRPs rekkefølge og med HRPs ledetekst (HRP:19–54). Kolonne C, «Kilde», er lagt til. Kildene står med forkortelser i CSV-en og i den interne utgaven. Den eksterne utgaven oversetter dem (for eksempel `ST:66; ST:90` til «studien kap. 2.1», `RT:26; MAT:11` til «rammetillatelsen; matrikkelen»).

| Felt (ledetekst som HRP) | Verdi for Fjordgata 30 | Kilde |
|---|---|---|
| Navn | Fjordgata 30 – ombrukskartlegging | ST:15; ST:19 |
| Tidligere bruk | Kjøpmannsbrygge. Før ombyggingen var kjelleren delvis lager for en båtforening, 1. og 2. etasje hadde kontorer, butikklokaler, selskapslokaler og boder, og 3.–5. etasje sto tomme. | ST:31; ST:69; EK:259–261 |
| Kommune | Trondheim | ST:19; MAT:5 |
| Gårdsnummer | 401 | RT:26; MAT:11 |
| Bruksnummer | 149 | RT:26; MAT:11 |
| Kartlegging utført av (firma) | KodeWorks Eiendom AS (org.nr. 920 478 506) | ST:18 |
| Ombrukskartlegger | Prosjektledelsen (KodeWorks Eiendom AS), med prosjekteringsgruppelederen (HRP AS) og koordinatoren (KMTE AS), som kartla de ombrukbare bygningsdelene i bygget på befaringer med en rådgiver for ombrukskartlegging | ST:141; ST:197–199; ST:203 |
| Kvalitetssikrer | Prosjekteringsgruppelederen fra HRP AS, med kompetansen fra CV-en og rollene byggherren opplyste (del 10.3). Teksten står i `ombruksregneark_framside.csv`. Bekreftet av byggherren igjen 21.12.2026 (del 11). | BH; ST:135; ST:198; ST:199; CV |
| Kulturminnemyndighetens medvirkning | Byantikvaren har fulgt arbeidet gjennom møter og befaringer, ga skriftlige føringer for tømmeret, sa at stokkene kunne kappes i rette lengder og bekreftet på befaringen 01.10.2026 at alt som til da var kappet bort, var i tråd med føringene. Teksten står i `ombruksregneark_framside.csv` (del 10.3). | ST:163; ST:756; BYA; BH |
| Rapportdato/Rev. dato | 21.12.2026, dagens dato etter byggherrens svar 21.12.2026. Oppdateres hvis regnearket endres de neste dagene. | – |
| Bilde | `20230116_110004_001.jpg`: hele nordgavlen sett fra kanalen, med stolpene, betongsøylene og skråstagene under, 16.01.2023. Valgt fordi det viser hele bygget utenfra og ingen personer. Studien har ikke noe foto av bygget utenfra. | – |
| Situasjonskart | `prosjektering/ombruk/tegninger/situasjonsplan.png` (situasjonsplanen fra SAAHA, rammesøknaden 2026, med stedsnavnene fra studien) | ST:75 |
| Byggeår | 1857, påbygd med to etasjer i 1904 | ST:31; ST:69 |
| Byggets areal, m2 | Ca. 3 456 m² bruttoareal: seks plan med samme grunnflate, ca. 576 m², målt ut til ytterveggene. Bruksareal ca. 2 655 m² uten krypkjelleren. | ST:77; ST:97; ST:698 |
| Antall etasjer | 5 etasjer og kjelleretasje (seks plan) | ST:69; ST:77 |
| Tidligere rehabiliteringer, år | 1904: påbygd med to etasjer i bindingsverk. 1980-tallet: betongfundamenter, stål og limtre i kjelleretasjen og 1. etasje, og betongvanger under krypkjelleren fra 1983. 1994: støpte pilarer under brygga (antatt). 1989: takduk. Vinduer skiftet til ulike tider (1977, 1988, 2010, 2016 på noen). Store partier av tømmerveggene er tatt ut og erstattet med reisverk etter lekkasjer, årstall ukjent. | ST:69; ST:91; ST:149; OR23:23–27; INV:56–57; INV:87 |
| Bæresystem | Laftet tømmer fra kjelleretasjen til og med 3. etasje, bindingsverk i 4. og 5. etasje. Søyler og dragere av tømmer, bjelkelag av rundtømmer. I kjelleretasjen og 1. etasje også stål og limtre fra 1980-tallet. Kjelleretasjen er delt av en tørrmur av skifer (landkaret). Under krypkjelleren står bygget på betongsøyler og tømmerstolper på betongvanger fra 1983. | ST:69; ST:77; ST:83; ST:89; ST:91 |
| Oppvarmingskilde(r) | Elektrisk, med panelovner. Bygget får vannbåren varme etter ombyggingen. | EK:35–36; INV:109; ST:404 |
| Beskrivelse | Tekst under | ST:69; ST:73; ST:77; ST:83; ST:89; ST:101; ST:57 |

Kildene i tabellen er de samme som i `ombruksregneark_framside.csv` og viser til studien slik den er nå (949 linjer). **Tidligere bruk** sa før «Fiskehandel og saltlager … 1. etasje var leid ut til butikker og kontor fram til 2025». Studien har ikke det lenger, og det står bare i `fleksibilitet.md` og forretningsplanen, som ikke er i grunnlagslista. Feltet sier nå bare det studien (kjøpmannsbrygge, kap. 1; bryggebygning, kap. 2.1) og energikartleggingen (s. 8, bruken før ombyggingen) bærer.

**Beskrivelse (forslag):** Fjordgata 30 er en kjøpmannsbrygge av laftet tømmer fra 1857, påbygd med to etasjer i bindingsverk i 1904. Bygget står på tvers av Fjordgata, med sørgavlen mot gata og nordgavlen mot kanalen, og langveggene inntil Fjordgata 32 i vest og Fjordgata 28 i øst. Det har seks plan med samme grunnflate, ca. 576 m²: kjelleretasjen og 1.–5. etasje. Kjelleretasjen er delt av en tørrmur av skifer. Innenfor muren ligger kjelleren, og mot kanalen en krypkjeller over stolper og betongsøyler. Bygget har antikvarisk verdi klasse B, er bevaringsregulert og står på automatisk fredet bygrunn. Det rehabiliteres til minilager med kontor og næring i 1. etasje (rammetillatelse 17.12.2026). Konstruksjonen er avdekket i kjelleretasjen og 1.–2. etasje i 2026. Studien anbefaler at 3.–5. etasje plukkes ned og settes opp igjen med det uskadde tømmeret og gulvbordene.

Kilder for beskrivelsen: ST:69 (byggeår, vern, bruk), ST:73 (naboene), ST:77 (planene), ST:83 og ST:89 (muren og krypkjelleren), ST:101 (rammetillatelsen og avdekkingen), ST:57 (anbefalingen for 3.–5. etasje).

Byggherren bør vite: HRP fører personnavn på framsiden (HRP:32–34). Prosjektet omtaler fagpersonene med rolle og firma i leveranser (`docs/prosjektteam.md`, «Slik omtales de i leveranser til eksterne»), og framsiden følger det.

## 3. Kolonnene i materiallista

### 3.1 Valgene

- **HRPs 17 kolonner står i samme rekkefølge, A–Q,** med HRPs overskrifter. Det gjør at HRP og andre som kjenner skjemaet, kan lese arket uten forklaring. De fem kolonnene som er lagt til, står etter Q (R–V).
- **Produsent og byggevaredokumentasjon (H og I) beholdes.** Noen få rader har en kjent produsent (takduken, to av ytterdørene, en bereder), og kolonnene viser for resten at tømmer, mur, kledning og lemmer er håndverk der dokumentasjon ikke er aktuelt. Det er tydeligere enn å slå dem sammen.
- **Anbefaling (O) får verdien «Bevares» i tillegg til HRPs tre.** HRPs skjema gjelder det som tas ut. I Fjordgata 30 er det å la bygningsdelen stå det første trinnet i ombrukshierarkiet (STR:36), og det gjelder det meste av tømmeret. Uten «Bevares» måtte det stå «Ombruk» på det som ikke flyttes.
- **«Gjenvinning» betyr materialgjenvinning (trinn 5), og «Avfall» betyr energigjenvinning eller deponi (trinn 6 og deponi).** Trevirket som er levert, er brent med energiutnyttelse (FF), og står derfor som «Avfall».
- **Miljøeffekt (M) fylles bare der klimaberegningen har en post med mengde og faktor** (regel 5.4). De fleste radene blir tomme, og tallene er små, fordi gevinsten av å la bygget stå ligger i sammenligningen med riving og nybygg, ikke i den enkelte bygningsdelen.
- **Restlevetid (K) fylles bare fra kildene.** For de fleste radene blir det «ikke vurdert».
- **Kilde per verdi** står i CSV-en i fem kolonner (`source_*`). I regnearket samles de i én smal kolonne til høyre (V), skrevet kort som `Rad: INV:56 · Mengde: INV:56 · Tilstand: INV:56 · Bruk: ST:415` i den interne utgaven. Den eksterne utgaven viser dokumentet og stedet i det: `Rad: studien kap. 6 · Mengde: studien kap. 6 · Tilstand: studien kap. 6 · Bruk: studien kap. 6`. Forkortelsene (intern) eller dokumentene (ekstern) forklares i ark 4. Slik blir hver verdi sporbar uten at de andre kolonnene fylles med henvisninger.
- **Bilder:** kolonnen `image_ids` i materiallista bestemmer hvilke bilder raden har, og i hvilken rekkefølge. Den peker på `image_id` i CSV-en med bildevurderingene. Det første bildet settes inn som et lite bilde i kolonne Q, med lenke til originalen på Drive. De andre ID-ene står i Kilder-kolonnen (`Bilder: …`).
- **CSV-kolonnene har engelske navn,** som bestillingen sier. De andre CSV-ene i mappen (`stokker.csv`, `klimagass/mengder.csv`) har norske kolonnenavn. Stilen er ellers den samme: små bokstaver, understrek, enhet som suffiks.

### 3.2 Spesifikasjon: `prosjektering/ombruk/ombruksregneark.csv`

UTF-8 med BOM, komma som skilletegn, desimalpunktum. Én rad per rad i materiallista. «Fra HRP» viser til HRPs kolonne. Kolonnene i xlsx står i tabell 3.3.

| CSV-kolonne | Innhold | Tillatte verdier | Fra HRP |
|---|---|---|---|
| `row_id` | Fast rad-ID: NS 3451-koden, bindestrek og løpenummer med to sifre innen koden | `^\d{3}-\d{2}$`, unik. Endres ikke når rader legges til. | A No. |
| `ns3451` | Bygningsdel, tresifret kode | En kode i `ns3451_koder.csv` | B |
| `product` | Navnet på bygningsdelen slik studien og grunnlagsfila kaller den | Fritekst, norsk, kort (maks ca. 80 tegn) | C Produkttittel |
| `floor` | Etasje eller sted, brukt til sortering | `utenfor bygget`, `under brygga`, `krypkjelleren`, `kjelleren`, `kjelleretasjen`, `1. etasje`, `2. etasje`, `3. etasje`, `4. etasje`, `5. etasje`, `tak`, `flere etasjer` (sorteringsrekkefølge som listet) | D (delvis) |
| `location` | Hvor på etasjen eller i bygget: gavl, fasade, akse, rom. Ved `flere etasjer` står etasjene her. | Fritekst, kort | D (delvis) |
| `quantity` | Mengden. Ett tall, et spenn `lav-høy`, eller flere mengder skilt med `;` i samme rekkefølge som `unit`. Tom når mengden ikke er kartlagt. | Tall med desimalpunktum | E (delvis) |
| `unit` | Enhet for hver mengde | `stk`, `m²`, `lm`, `m³`, `tonn`, `kg`, skilt med `;` som `quantity` | E (delvis) |
| `quantity_status` | Hvordan mengden er funnet (som `status` i `klimagass/mengder.csv`) | `målt`, `telt`, `beregnet fra modell/tegning`, `anslag`, `estimat 2023`, `ikke kartlagt`; én verdi for alle, eller én per mengde skilt med `;` | lagt til (vises i E) |
| `dimensions` | Mål | Fritekst, for eksempel `210 × 200 cm`, `Ø 180–290 mm`, `ca. 140 × 140 mm` | F |
| `year` | Produksjonsår eller periode | Fritekst: `1857`, `1904`, `ca. 1900`, `1980-tallet`, `1989`, flere skilt med komma, eller `ukjent` | G |
| `manufacturer` | Produsent eller merkenavn | Navn fra kilden, `ukjent`, eller `ikke aktuelt` (håndverk på stedet: tømmer, laft, mur, kledning, gulvbord, lemmer) | H |
| `documentation` | Opprinnelig byggevaredokumentasjon | `Ja`, `Nei`, `ukjent`, `ikke aktuelt` (som for `manufacturer`). `Ja` og `Nei` bare når kilden sier det. | I |
| `condition` | Tilstand. Tilstandsgrad først der kilden har den: `TG 2. Løse bord, lokal råte.` | Fritekst, kort | J Tilstandsvurdering |
| `remaining_life` | Restlevetid | `<n> år`, `<n>–<m> år`, `nær slutten av levetiden`, `ikke vurdert`. Bare fra kilden. | K |
| `dismantling` | Demonterbarhet | Kort fritekst. Foretrukne uttrykk: `blir stående`, `allerede demontert`, `spikret`, `skrudd`, `laftet, tas ned omfar for omfar`, `tørrmur, tas ned stein for stein`, `innstøpt`, `frittstående`, `ikke vurdert`, med et tillegg om det som gjør demonteringen vanskelig (for eksempel `not og fjær skades lett`) | L |
| `climate_ids` | Poster i klimaberegningen som gir miljøeffekten, med andelen av posten som hører til raden | `ID:andel` skilt med `;`, for eksempel `M10.01:1;M11.01:0.40`. Tom når raden ikke har en post (regel 5.4). | M (grunnlag) |
| `potential` | Potensial for ombruk | `Høy`, `Middels`, `Lav`, `–` (for `Bevares` og `finnes ikke`) | N |
| `recommendation` | Anbefaling | `Bevares`, `Ombruk`, `Gjenvinning`, `Avfall`, `–` (for `finnes ikke`) | O |
| `comment` | Kommentar til ombruksaktøren: det viktigste fra tilstanden, forbehold, hva som må måles | Fritekst, norsk | P |
| `image_ids` | Bildene raden har, det beste først | `image_id` fra bildevurderingene, skilt med `;`. Tom når det ikke finnes et godt nok bilde. | Q |
| `status` | Hvor bygningsdelen er i dag | `står i bygget`, `tatt ned og lagret`, `tatt ned og ombrukt`, `tatt ned og levert`, `delvis tatt ned`, `finnes ikke`, `ikke kartlagt` | lagt til (R) |
| `planned_use` | Planlagt bruk i bygget, med de fem verdiene i `inventar.md` (INV:10) | `blir stående`, `tas ned og settes tilbake`, `ombrukes et annet sted i bygget`, `tilbys andre`, `leveres som avfall`, `ikke avklart`, `–`. Høyst to verdier skilt med ` / `, den viktigste først. `ikke avklart` kan følges av `(forslag: <verdi>)`. | lagt til (S) |
| `hierarchy_step` | Trinnet i ombrukshierarkiet (STR:36–43) | `1`–`6` eller flere skilt med `, ` slik STR 3.4 har dem. Bare i CSV-en. | lagt til (bare CSV) |
| `structural_class` | Klasse for bærende ombruk, bare for tømmer | `bærende ombruk (kandidat)`, `annen ombruk`, `ikke egnet`, `bevares i bygget`, `ikke klassifisert` (3.–5. etasje, se STK:83), tom for annet enn tømmer | lagt til (T) |
| `checks_before_use` | Kontroll før innbygging | Teksten fra STR 4.4 for typen: tømmer, bærende (STR:254); tømmer uten bærende funksjon (STR:255); dører og vinduer (STR:256); stein (STR:257); kledning og gulvbord (STR:258). `–` når raden ikke skal bygges inn igjen eller kilden ikke har en kontroll for typen. | lagt til (U) |
| `waste_fraction` | Franzefoss-fraksjonen raden er levert i | Navnet ordrett fra `fraksjon` i FF (`Rent Trevirke`, `Behandlet Trevirke`, `Gips`, `Mineralull`, `Blandet EE-avfall`, `Blandet avfall`). Bare når `status` er `tatt ned og levert` eller `delvis tatt ned`. | lagt til (vises i V) |
| `source_row` | Hvor raden kommer fra: grunnlagsfil og linje, og posten i OR23 der den finnes | Kilde-referanser skilt med `; ` | lagt til (V) |
| `source_quantity` | Kilde for mengden, én per mengde | som over | lagt til (V) |
| `source_condition` | Kilde for tilstand, år, restlevetid og demonterbarhet | som over | lagt til (V) |
| `source_use` | Kilde for status, planlagt bruk, potensial og anbefaling | som over | lagt til (V) |
| `source_other` | Kilde for mål, produsent og dokumentasjon, der den er en annen | som over | lagt til (V) |

Kolonner fra HRP som er slått sammen eller delt: HRPs «Mengde (stk/m2/lm)» er delt i `quantity`, `unit` og `quantity_status` i CSV-en og satt sammen igjen i regnearket. HRPs «Plassering i bygg» er delt i `floor` (til sortering) og `location`. Ingen av HRPs kolonner er fjernet.

### 3.3 Kolonnene i xlsx (ark 2)

| Kol | Overskrift (norsk) | Bygges fra | Format |
|---|---|---|---|
| A | No. | `row_id` | tekst |
| B | Bygningsdel (NS 3451-kode) | `ns3451` + mellomrom + navnet fra `ns3451_koder.csv`, for eksempel `234 Vinduer, dører, porter` | tekst |
| C | Produkttittel | `product` | tekst |
| D | Plassering i bygg | `floor`, `location` (komma mellom; bare `location` når `floor` er `flere etasjer`) | tekst |
| E | Mengde (stk/m2/lm) | Mengdene med norsk tallformat (desimalkomma, mellomrom som tusenskille) og enhet, skilt med komma, og `quantity_status` i parentes: `19 stk (telt)`, `243 m² (anslag)`. Tom `quantity`: `ikke kartlagt`. | tekst |
| F | Dimensjoner (LxBxH/D) | `dimensions` | tekst |
| G | Produksjonsår | `year` | tekst |
| H | Produsent/merkenavn | `manufacturer` | tekst |
| I | Opprinnelig byggevaredokumentasjon (Ja/Nei) | `documentation` | tekst |
| J | Tilstandsvurdering | `condition` | tekst |
| K | Restlevetid ca. | `remaining_life` | tekst |
| L | Demonterbarhet | `dismantling` | tekst |
| M | Miljøeffekt kg CO2e | Regel 5.4. Heltall med mellomrom som tusenskille. Tom `climate_ids`: `ikke regnet`. | tall |
| N | Potensial for ombruk (Høy / Middels / Lav) | `potential` | tekst |
| O | Anbefaling (Bevares / Ombruk / Gjenvinning / Avfall) | `recommendation` | tekst |
| P | Kommentarer | `comment` | tekst |
| Q | Bilder/referanser | Det første bildet i `image_ids` som lite bilde, og lenke til originalen på Drive (`drive_url`). Uten bilde: `ingen bilde`. | bilde og lenke |
| R | Status i dag | `status` | tekst |
| S | Planlagt bruk i bygget | `planned_use` | tekst |
| T | Klasse for bærende ombruk | `structural_class` | tekst |
| U | Kontroll før innbygging | `checks_before_use` | tekst |
| V | Kilder | `Rad: … · Mengde: … · Tilstand: … · Bruk: … · Annet: … · Klima: <climate_ids> · Fraksjon: <waste_fraction> · Bilder: <image_ids fra nr. 2>`. Tomme deler utelates. Intern utgave: henvisningene som i CSV-en. Ekstern utgave: hver del oversatt etter del 10, med ett dokument per henvisning og stedene slått sammen («studien kap. 5.4, 5.5; ombruksrapporten fra 2023, post 222.4»). `Klima:` blir «resultatnotatet til klimagassberegningen, post M10.01 × 1, M11.01 × 0,394»: post-ID-ene står i resultatnotatet, ikke i studien. `Fraksjon:` og `Bilder:` er like i begge. | tekst, 9 pt |

**Oppsett, som HRP der HRP har det (HRP:73–111):** overskriftsrad med Calibri 11 fet, skriftfarge `3F3F3F`, fyll `F2F2F2`, tekstbryting, radhøyde 72. Frosset overskriftsrad og autofilter over A–V. Kolonnebreddene A–Q som HRP:79–95 (M settes til 10). R–U 14, V 30. Rader med bilde får radhøyde 115 pt.

**Betinget formatering:** N som HRP (Lav `FFFF00`, Middels `FFC000`, Høy `00B050`). O: Ombruk `92D050` (som HRP), Bevares `E2EFDA`, Gjenvinning `DDEBF7`, Avfall `F8CBAD`. HRPs farger for Avfall og «Gjennvinning» kunne ikke leses (HRP:109–110).

**Sortering:** `ns3451`, så `floor` i rekkefølgen i 3.2, så `row_id`.

**Bilder:** miniatyr med lengste side 240 px, JPEG kvalitet 70, laget med pillow fra `temp/bilder/processed/<file>`. Finnes ikke fila lokalt, står bare lenken, og scriptet skriver en liste over manglende filer. Målet er at hele xlsx-fila er under 10 MB.

**Over tabellen:** ingen tekst. Arket begynner i A1 som hos HRP, så filtrering og sortering virker.

## 4. Arket for kjellerstokkene

Én rad per rad i `stokker.csv` (73). Ingen verdier settes for hånd.

| Kol | Overskrift | Fra `stokker.csv` | Merknad |
|---|---|---|---|
| A | Nr. | `id` | |
| B | Gruppe | `type`: `Ø-serien`, `N-serien` eller `ved søyle <n>` | teksten etter «rundstokk, » eller «rundstokk » |
| C | Diameter, mm | `diameter_mm` | tom: `ikke målt` |
| D | Lengde, m | `lengde_m` | tom: `ikke målt` |
| E | Lengde, anslag, m | `lengde_anslag_m` | norsk desimalkomma |
| F | Volum, anslag, m³ | `volum_anslag_m3` | to desimaler |
| G | Tilstand ved målingen | `tilstand` | ordene fra filnavnet |
| H | Klasse | `klasse` | betinget fyll: kandidat `92D050`, annen ombruk `FFC000`, ikke egnet `F8CBAD` |
| I | Grunnlag for klassen | `grunnlag` | tekstbryting |
| J | Planlagt bruk | etter klassen: kandidat → STR:60, annen ombruk → STR:61, ikke egnet → STR:62, forkortet til første prioritet | samme tekst for alle i klassen |
| K | Kontroll før innbygging | kandidat → STR:254 (kontrollene i STK:41–52), annen ombruk → STR:255, ikke egnet → `–` | |
| L | Rad i tømmerregisteret | intern: `kilde_nr`; ekstern: raden i tømmerregisteret slik det deles (`stokker_bilder.csv`, overskriften er rad 1), funnet fra utsnittets Drive-ID i `stokker.json` | registeret har ingen kolonne for `nr` |
| M | Rad i materiallista | `223-08`, `223-09` eller `223-10` etter klassen | |
| N | Bilde | miniatyr fra `temp/stokker_crop/<kilde_nr>_<bilde>_*.jpg` (første treff), med lenke til utsnittet på Drive fra `stokker.json` (`nr` = `kilde_nr`) | |

**Sortering:** Ø-serien, N-serien, ved søylene; innen gruppen etter tallet i ID-en.

**Kobling til Drive:** `nr` i tømmerregisteret er ikke linjenummeret i `stokker_bilder_drive_2026-12-20.csv` (Ø1 har `nr` 2018, men står på linje 2159). Lenken hentes derfor fra `stokker.json`, der `nr` står i hver post.

**Over tabellen:** ingen tekst. Summen per klasse står i ark 4 og kontrolleres av scriptet mot STK:97–100 (55, 17 og 1, i alt 73). Avviker den, stopper scriptet.

## 5. Regler for kobling

### 5.1 NS 3451-nivå

- **Tresifret kode (nivå 3, bygningsdel),** som HRP bruker i hver rad (HRP:117–192) og i kodelista (HRP:299–533). Navnet på koden hentes fra HRPs kodeliste.
- **Etasjen står i egen kolonne,** ikke som fjerde siffer. Ombruksrapporten fra 2023 skrev etasjen som desimal etter koden (222.4 for søyler i 3. etasje, OR23:39). Det er ikke en del av NS 3451, men posten tas med som kilde (`OR23:222.4`), så raden kan følges tilbake.
- **Koder fra 2023 som ikke finnes i HRPs liste, byttes:** «330 Brannslukke-anlegg» (OR23:221–222) blir 331 (brannslangeskap) og 332 (sprinkler).
- **Kodene i radlista er foreløpige** der koblingen ikke er opplagt. De er merket i del 6, og kontrolleres mot tabellen fra tagg til kode (`ombruksregneark_ns3451_kobling.csv`) når den er ferdig.

### 5.2 Hva som er én rad

1. **Én rad er én bygningsdel eller elementgruppe på én etasje eller ett sted,** når kildene gir mengde, tilstand eller planlagt bruk for etasjen eller stedet. Gir kildene bare én mengde for flere etasjer, blir det én rad, og `location` sier hvilke etasjer.
2. **En bygningsdel deles i flere rader når anbefalingen eller den planlagte bruken er ulik for delene, og kildene gir mengden for hver del.** Eksempler: vinduene på nordgavlen som blir stående og de ca. 6 som faller bort (INV:56); bod-dørene, labankdøren og de andre innerdørene (INV:61); kjellerstokkene og de løse stokkene per klasse (STK:97–99, STK:165).
3. **Rader slås ikke sammen på tvers av NS 3451-koder.** Elementer med felles mengde i kilden føres på den koden som beskriver mest av mengden, og `product` sier hva som er med (betongvangene og pilarene under krypkjelleren, stål i søyler og bjelker).
4. **3.–5. etasje:** én rad per etasje for hver av søyler (222), bjelker og dragere (223), yttervegger (231) og gulv (255), med mengden fra modellen (E35:32–34, STK:150–152). Skadeandelen gjelder treverket i etasjen samlet (STK:155), ikke hver elementgruppe, så den står i kommentaren («anslagsvis 65 % av treverket i etasjen er skadet»), og raden deles ikke i skadet og uskadd. Anbefalingen gjelder den uskadde delen. Planlagt bruk følger studiens anbefaling (ST:58, E35:9): `tas ned og settes tilbake`, med kommentaren at byggherren ikke har tatt beslutningen (E35:195).
5. **Det som er tatt ut, står i lista** med `status` `tatt ned og ombrukt` eller `tatt ned og levert`. Det viser hva som har skjedd, og det trengs til kontrollen mot Franzefoss.
6. **Det kildene sier ikke finnes** (murte piper, takstein: INV:48, INV:88), får en rad med `status` `finnes ikke`, så lista viser at det er sjekket.
7. **Tømmer som står i sin opprinnelige funksjon** (kjelleretasjen og 1.–2. etasje), får `recommendation` `Bevares` og `structural_class` `bevares i bygget`. Tilstandsfordelingen fra registeret (STK:175–179) kan stå i kommentaren, med forbeholdet i STK:170.
8. **Mengder fra modellen og fra 2023 blandes ikke i samme tall.** Mengden fra grunnlagsfila brukes. Tellingen fra 2023 kan stå i kommentaren som kontroll.

### 5.3 Fra planlagt bruk til anbefaling

| Planlagt bruk (første verdi) | Trinn (STR:36–43) | Anbefaling |
|---|---|---|
| blir stående | 1 | Bevares |
| tas ned og settes tilbake | 2 | Ombruk |
| ombrukes et annet sted i bygget | 2 eller 3 | Ombruk |
| tilbys andre | 4 | Ombruk |
| leveres som avfall, til materialgjenvinning (metall, EE-avfall) | 5 | Gjenvinning |
| leveres som avfall, til energigjenvinning eller deponi | 6 eller deponi | Avfall |
| ikke avklart | etter forslaget i kilden | etter forslaget, og kommentaren sier at det er et forslag |
| ikke avklart, der kildene er uenige om delen blir stående (limtreet 222-03, stålplatene 235-03 og 235-04) | – | etter tilstanden og det kildene sier om materialet; kommentaren sier at det avgjøres i prosjekteringen. Regnearket kartlegger tilstand og ombrukspotensial, ikke om delen blir stående (byggherren 21.12.2026, del 11). Stålplatene: Ombruk, fordi studien bare har ombruk som valg (ST:400). |
| ikke avklart uten forslag, og ingen kilde beskriver tilstanden (222-03, 362-01) | – | «–». Potensialet er også «–» (del 9). |

### 5.4 Miljøeffekt

- **Kilden er klimaberegningen,** `klimagass/resultat.json`, `poster_middels` (middels tilfelle, 50 år). Scriptet regner verdien når regnearket lages. Den lagres ikke i CSV-en.
- **Verdien er S − T for postene i `climate_ids`:** summen over alle moduler for postens oppføringer i scenario S (rehabilitering uten ombruk) minus summen i T (tiltaket, med ombruk), ganget med andelen i `climate_ids`. Positiv verdi er unngått utslipp, i kg CO2e.
- **En rad får `climate_ids` bare når posten har mengde og faktor og står i `poster_middels`.** Postene som oppfyller det for rader i lista, er M10.01 (stokker brukt som stolper), M11.01 (bærende ombruk ut over stolpene), M11.02 (annen ombruk), M11.04 (vinduer som faller bort og butikkvinduene) og `M16 (uskadd)` (det uskadde i 3.–5. etasje). Poster uten faktor (M10.02–M10.06, M11.05, se `klimagass/resultat.md`) gir ingen verdi.
- **En post som dekker flere rader, fordeles** etter volum (tømmer, gulv) eller antall (vinduer), og andelen skrives i `climate_ids`. `M16 (uskadd)` fordeles først på etasjene etter `uskadd` i `tilleggsopplysninger.etasjer.rader`, deretter på radene i etasjen etter volumet i STK:150–152. Kilder-kolonnen viser «fordelt».
- **Rader for det som bevares, får ikke miljøeffekt.** Gevinsten av å la bygget stå (751 t CO2e, ST:49) er regnet for bygget samlet mot riving og nybygg og fordeles ikke på bygningsdeler. Kommentaren i ark 4 sier det.
- Andelene for M11.01 og M10.01 settes i del 2, når radene for kjellerstokkene og de løse stokkene har volum.

### 5.5 Kontroll mot Franzefoss

Franzefoss-tallene viser hva som har forlatt bygget per fraksjon, ikke hvilken bygningsdel det kom fra. De brukes slik:

1. **Ingen mengde per rad fra Franzefoss.** Rader som er levert, får `waste_fraction` og kommentaren «inngår i <kg> kg <fraksjon> levert (FF)». Mengden i E kommer fra grunnlagsfila, eller står som `ikke kartlagt`.
2. **Hver fraksjon som er levert, skal ha minst én rad.** Fraksjoner uten rad føres som åpent punkt. Ut fra radlista ventes `Blandet avfall` og `Behandlet Trevirke` (2 140 kg, levert juni 2025, før prosjektperioden) å stå uten rad.
3. **Hver rad som er levert, skal ha en fraksjon som finnes i FF,** og anbefalingen skal passe med behandlingen: `Forbrenning med energiutnyttelse` og `Deponering` gir `Avfall`, `Materialgjenvinning` gir `Gjenvinning`.
4. **Rader med planlagt avfall som ikke er levert ennå** (takduk, renner, puss, betongfundamenter, skadet treverk i 3.–5. etasje) kontrolleres ikke mot FF. Kommentaren sier «ikke levert ennå».
5. **Periode:** FF har leveranser fra 2025 og prosjektperioden. Kontrollen bruker alle radene i `franzefoss.csv` og sier hvilken periode hver fraksjon gjelder. Studien har bare prosjektperioden (ST:449–458).

## 6. Radlista (skjelett)

95 rader (90 i første utgave og fem lagt til etter byggherrens svar 21.12.2026: 224-03, 287-01, 312-01, 362-01 og 411-01, se del 11). Kildene gir et tall innenfor anslaget på 60–100. Fordeling på kode står under tabellen. Kolonnen «Fra» er grunnlagsfila og linja raden kommer fra. «Kode?» betyr at koden er foreløpig.

| Rad-ID | NS 3451 | Bygningsdel | Etasje eller sted | Fra |
|---|---|---|---|---|
| 216-01 | 216 | Natursteinsmur, tverrmuren | kjelleren | INV:40 |
| 216-02 | 216 | Natursteinsmur, langveggene | kjelleren | INV:41 |
| 216-03 | 216 | Natursteinsmur, sydveggen mot Fjordgata | kjelleren | INV:42 |
| 216-04 | 216 | Natursteinsmur som demonteres ved den nye trappa, akse E–G | kjelleren | INV:43, ST:413 |
| 216-05 | 216 (kode?) | Løs stein lagt som fundament langs foten av tverrmuren | kjelleren | INV:44 |
| 216-06 | 216 | Heller og annen naturstein (ikke kartlagt) | kjelleretasjen | INV:45 |
| 216-07 | 216 | Betongvanger fra 1983 og betongsøyler og pilarer under krypkjelleren | under brygga | ST:587, KG:M4.02, BER:418 |
| 216-08 | 216 | Søylefundamenter i betong som brytes ut | kjelleren | KG:M8.03, KG:M8.04 |
| 219-01 | 219 (kode?) | Tegl i fyllmassene | kjelleren | INV:46 |
| 222-01 | 222 | Søyler og stolper av tømmer | 1. etasje | STK:127, BER:396, OR23:222.2 |
| 222-02 | 222 | Søyler og stolper av tømmer | 2. etasje | STK:127, BER:397, OR23:222.3 |
| 222-03 | 222 | Søyler og dragere av limtre | kjelleretasjen og 1. etasje | STK:128, KG:M5.35, KG:M8.12 |
| 222-04 | 222 | Stolper av eik | kjelleren | STK:129, BER:395 |
| 222-05 | 222 | Stolper av tømmer | under brygga | STK:129, BER:401, OR23:222.0 |
| 222-06 | 222 | Søyler | 3. etasje | STK:150, E35:32, OR23:222.4 |
| 222-07 | 222 | Søyler | 4. etasje | STK:151, E35:33, OR23:222.5 |
| 222-08 | 222 | Søyler | 5. etasje | STK:152, E35:34, OR23:222.6 |
| 223-01 | 223 | Dragere og bjelker av tømmer | 1. etasje | STK:130, BER:396, OR23:223.1 |
| 223-02 | 223 | Dragere og bjelker av tømmer | 2. etasje | STK:130, BER:397, OR23:223.2–223.3 |
| 223-03 | 223 | Bjelker og stokker som blir liggende til Riksantikvaren har vurdert dem | krypkjelleren og under brygga | STK:131 |
| 223-04 | 223 | Bjelker og dragere | 3. etasje | STK:150, E35:32, OR23:223.4 |
| 223-05 | 223 | Bjelker og dragere | 4. etasje | STK:151, E35:33, OR23:223.5 |
| 223-06 | 223 | Bjelker og dragere (bjelkelaget over er takkonstruksjonen, rad 261-01) | 5. etasje | STK:152, E35:34 |
| 223-07 | 223 | Søyler og bjelker av stål fra 1980-tallet (HEA og HUP) | kjelleretasjen og 1. etasje | KG:M4.03, ST:587 |
| 223-08 | 223 (kode?) | Kjellerstokkene: bærende ombruk (kandidat), 55 stk, se ark 3 | kjelleren | STK:97, STK:137 |
| 223-09 | 223 (kode?) | Kjellerstokkene: annen ombruk, 17 stk, se ark 3 | kjelleren | STK:98 |
| 223-10 | 223 (kode?) | Kjellerstokkene: ikke egnet, 1 stk, se ark 3 | kjelleren | STK:99 |
| 223-11 | 223 (kode?) | Løse stokker tatt ut av kjelleren: bærende ombruk (kandidat) | kjelleren og 1. etasje (lager) | STK:136, STK:165 |
| 223-12 | 223 (kode?) | Løse stokker tatt ut av kjelleren: annen ombruk | kjelleren og 1. etasje (lager) | STK:136, STK:165 |
| 223-13 | 223 (kode?) | Løse stokker tatt ut av kjelleren: ikke egnet | kjelleren og 1. etasje (lager) | STK:136, STK:165 |
| 224-01 | 224 (kode?) | Strekkstag på tvers mellom langveggene | kjelleretasjen | ST:150, ST:587 |
| 224-02 | 224 | Kryssavstivere i stål | under brygga | INV:101 |
| 224-03 | 224 | Skråstag av rundtømmer mellom stolpene | under brygga | REG:584, REG:554 (tømmerregisteret) |
| 231-01 | 231 | Laftevegger (yttervegger) | flere etasjer: kjelleretasjen–2. etasje | STK:132, OR23:231.1 |
| 231-02 | 231 | Yttervegger, laftet | 3. etasje | STK:150, E35:18 |
| 231-03 | 231 | Yttervegger, bindingsverk | 4. etasje | STK:151, E35:18 |
| 231-04 | 231 | Yttervegger, bindingsverk | 5. etasje | STK:152, E35:18 |
| 234-01 | 234 | Vinduer, nordgavl, som blir stående | flere etasjer: nordgavl, kjelleretasjen–5. etasje | INV:56 |
| 234-02 | 234 | Vinduer, nordgavl, som faller bort (ca. 6) | flere etasjer: nordgavl | INV:56 |
| 234-03 | 234 | Vinduer, sørgavl | flere etasjer: sørgavl, 2.–5. etasje | INV:57 |
| 234-04 | 234 | Butikkvinduer, sørgavl | 1. etasje | INV:58 |
| 234-05 | 234 | Ytterdører, sørgavl | 1. etasje | INV:59 |
| 234-06 | 234 | Lemmer og porter | flere etasjer: begge gavler | INV:60 |
| 234-07 | 234 | Smijernshengsler på lemmer og porter | flere etasjer: begge gavler | INV:99 |
| 234-08 | 234 (kode?) | Skåter, kroker og løkker av smijern | flere etasjer: ved lemmene | INV:100 |
| 235-01 | 235 | Trekledning, nordgavl | flere etasjer: nordgavl | INV:82 |
| 235-02 | 235 | Trekledning, sørgavl | flere etasjer: sørgavl | INV:83 |
| 235-03 | 235 | Lakkerte stålplater (TRP), vestre langvegg | flere etasjer: vestre langvegg | INV:84 |
| 235-04 | 235 | Lakkerte stålplater (TRP), østre langvegg | flere etasjer: østre langvegg | INV:85 |
| 235-05 | 235 | Puss, østre langvegg | flere etasjer: østre langvegg | INV:86 |
| 236-01 | 236 | Innvendig panel | flere etasjer: kjelleretasjen, 1. etasje og flere | INV:73 |
| 242-01 | 242 | Minilagerboder (lettvegger, OSB-plater, stendere, isolasjon) | 2. etasje | INV:121 |
| 242-02 | 242 | Utleide boder og bod i butikklokalet | flere etasjer: kjelleretasjen og 1. etasje | INV:122 |
| 242-03 | 242 | Lettvegger og veggplater fra senere ombygginger | 1. etasje | INV:123 |
| 242-04 | 242 | Toalett, varmebod og oppholdsrom bygget av ombrukte materialer | 1. etasje | INV:124 |
| 244-01 | 244 | Bod-dører (21) | 2. etasje | INV:61 |
| 244-02 | 244 | Labankdør, tofløyet | 3. etasje | INV:61 |
| 244-03 | 244 | Øvrige innerdører (42) | flere etasjer: kjelleretasjen, 1., 2. og 5. etasje | INV:61 |
| 251-01 | 251 (kode?) | Bolverk og kavlegulv: skadet tømmer og gulvlag tatt ut og levert | kjelleren | ST:156, ST:160, STR:290 |
| 255-01 | 255 | Grove gulvbord (levert) | kjelleren | INV:68, OR23:255.1 |
| 255-02 | 255 | Laminat og gulvbelegg | flere etasjer: 1. og 2. etasje | INV:69, OR23:255.2 |
| 255-03 | 255 | Tregulv, lakkert og grovt, og opprinnelige gulvbord | 2. etasje | INV:70, ST:422, OR23:255.3 |
| 255-04 | 255 | Tregulv av høvlede bord med not og fjær | 3. etasje | INV:71, STK:150, OR23:255.4 |
| 255-05 | 255 | Tregulv av høvlede bord med not og fjær | 4. etasje | INV:71, STK:151, OR23:255.5 |
| 255-06 | 255 | Tregulv av høvlede bord med not og fjær | 5. etasje | INV:71, STK:152, OR23:255.6 |
| 255-07 | 255 (kode?) | OSB-plater på gulv, vegger og himling | 2. etasje | INV:72 |
| 256-01 | 256 | Panelte himlinger og himling i trebord | flere etasjer: 2. etasje og flere | INV:73, OR23:256.1–3 |
| 256-02 | 256 | Asfaltplater i himlingen | kjelleretasjen | INV:74 |
| 256-03 | 256 | Himlinger av branngips (levert) | 2. etasje | ST:166 |
| 261-01 | 261 | Takkonstruksjonen: takåser, sperrer og søylene som bærer dem | tak | STR:77, KG:M8.01, ST:595, OR23:261 |
| 261-02 | 261 | Taktro av bord med not og fjær | tak | INV:89 |
| 262-01 | 262 | Taktekking, PVC-duk fra 1989 | tak | INV:87, OR23:262 |
| 262-02 | 262 | Takstein (finnes ikke) | tak | INV:88 |
| 263-01 | 263 | Overlys | tak | INV:62, OR23:263 |
| 264-01 | 264 | Takoppbygg over lemmeaksene | tak | INV:98 |
| 265-01 | 265 | Takrenner og nedløp | tak | INV:90 |
| 271-01 | 271 | Murte piper (finnes ikke) | – | INV:48 |
| 273-01 | 273 | Kjøkkeninnredning | flere etasjer: 1. og 2. etasje | INV:108, OR23:273.1–273.2 |
| 281-01 | 281 | Innvendige tretrapper fra 1. etasje (2) | 1. etasje | INV:107, OR23:281.1 |
| 281-02 | 281 | Innvendige tretrapper fra 2. etasje (2) | 2. etasje | INV:107, OR23:281.2 |
| 281-03 | 281 | Innvendige tretrapper fra 3. etasje (2) | 3. etasje | INV:107, OR23:281.3 |
| 281-04 | 281 | Innvendig tretrapp fra 4. etasje (1) | 4. etasje | INV:107, OR23:281.4 |
| 287-01 | 287 | Rekkverk, håndlister og fendere av tre | flere etasjer: 1.–4. etasje | OR23:211–213 (der ført som 235.1–4) |
| 312-01 | 312 | Ledningsnett for sanitærinstallasjoner (kobberrør) | flere etasjer: hele bygget | OR23:312 |
| 331-01 | 331 | Brannslangeskap | flere etasjer: alle | INV:113 |
| 332-01 | 332 | Sprinkleranlegg | flere etasjer: alle | INV:113, OR23:330 |
| 362-01 | 362 | Kanalnett for luftbehandling (stålkanaler) | flere etasjer: 1. og 2. etasje og kjøkkenavtrekket | OR23:362 |
| 411-01 | 411 | Kabelføringer | flere etasjer: alle | OR23:441 (koden heter 411 i HRPs liste) |
| 442-01 | 442 | Lysarmaturer i tak (levert) | 2. etasje | INV:111 |
| 452-01 | 452 | Panelovner | flere etasjer: utleide lokaler | INV:109 |
| 454-01 | 454 | Varmtvannsberedere | flere etasjer: kjøkken og toaletter | INV:110 |
| 499-01 | 499 | Annet elektrisk utstyr | flere etasjer: hele bygget | INV:112 |
| 627-01 | 627 (kode?) | Heisehjul av tre med kjetting | 5. etasje (trolig) | INV:96 |
| 627-02 | 627 (kode?) | Elektrisk vinsj med trinser | 5. etasje (trolig) | INV:97 |
| 799-01 | 799 (kode?) | Teglkonstruksjon utenfor kjelleren (trolig brønn eller kum) | utenfor bygget | INV:47 |

**Fordeling på kode (95 rader):** 216: 8 · 219: 1 · 222: 8 · 223: 13 · 224: 3 · 231: 4 · 234: 8 · 235: 5 · 236: 1 · 242: 4 · 244: 3 · 251: 1 · 255: 7 · 256: 3 · 261: 2 · 262: 2 · 263: 1 · 264: 1 · 265: 1 · 271: 1 · 273: 1 · 281: 4 · 287: 1 · 312: 1 · 331: 1 · 332: 1 · 362: 1 · 411: 1 · 442: 1 · 452: 1 · 454: 1 · 499: 1 · 627: 2 · 799: 1. Etter hovedgruppe: 21 grunn og fundamenter 9, 22 bæresystemer 24, 23 yttervegger 18, 24 innervegger 7, 25 dekker 11, 26 yttertak 7, 27 fast inventar 2, 28 trapper og rekkverk 5, 3 VVS 4, 4 elkraft 5, 6 andre installasjoner 2, 7 utendørs 1 (talt med script).

**Dekning:** alle 49 radene i tabellene i `inventar.md` (INV:40–48, 56–62, 68–74, 82–90, 96–101, 107–113, 121–124) og alle 11 elementgruppene i STK 5.1 (STK:127–137) har minst én rad. Gruppene for 3., 4. og 5. etasje (STK:133–135) er delt på elementgruppene med volumene i STK:150–152. Tregulvet i 3.–5. etasje (INV:71) og gulv og dekker i STK:150–152 er de samme radene (255-04 til 255-06).

**Rader som ikke står i `inventar.md` eller STK 5.1** (8), tatt med fra studien og klimaberegningen fordi de er bygningsdeler som blir stående, tas ut eller er levert: 216-07, 216-08, 222-03 (står i STK 5.1, men med annen planlagt bruk i KG), 223-07, 224-01, 251-01, 256-03, 261-01.

**Fra ombruksrapporten fra 2023 (avgjort 21.12.2026, del 11):** 287 rekkverk og håndlister (OR23:211–213, der ført som 235.1–4), 312 ledningsnett for sanitær, 362 kanalnett for ventilasjon og 441 kabelføring (koden 411 i HRPs liste) har fått hver sin rad, fordi rapporten dokumenterer dem som bygningsdeler. Mengden står som «ikke kartlagt», fordi rapporten har «ikke-beregnet», og status som «ikke kartlagt», fordi ingen kilde sier hva som står igjen etter at innredningen i 1. og 2. etasje er tatt ned. 410 el-anlegget (eldre sikringsskap, blanding av nytt og gammelt) er det samme som 499-01, som har fått OR23:410 som kilde. 241 bærende innervegger (innkledde søylerekker, OR23:115–119) dekkes av søylene og får ikke egen rad.

## 7. Åpne punkter og usikkerhet

### 7.1 Valg byggherren bør ta stilling til (lukket 21.12.2026)

Byggherren svarte 21.12.2026 og vil ikke ha flere spørsmål: der noe er åpent, tas beslutningen etter kildene og begrunnes. Hva som er gjort med hvert punkt, står i del 11.

1. **Kvalitetssikrer, rapportdato og bilde på framsiden** (del 2). Lukket.
2. **«Bevares» som fjerde verdi i anbefalingen,** og at energigjenvinning står som «Avfall» (3.1). Lukket: beholdes.
3. **3.–5. etasje som én rad per elementgruppe og etasje,** med skadeandelen i kommentaren, ikke delt i skadet og uskadd (5.2 punkt 4). Lukket: beholdes.
4. **Rader for det som er tatt ut og levert, og for det som ikke finnes** (piper, takstein). De gjør lista lengre, men viser hva som er sjekket og hva som har skjedd. Lukket: beholdes, fordi regnearket kartlegger hver bygningsdel.
5. **De åtte radene fra studien og klimaberegningen** som ikke står i `inventar.md` (del 6). Lukket: beholdes, samme grunn.
6. **Om installasjonene fra 2023-rapporten skal med** (sanitær, ventilasjon, el-føringer, rekkverk). Lukket: fire nye rader (del 6 og 11).
7. **Miljøeffekten blir tom for de fleste radene** og liten der den finnes (5.4). HRP har et tall på nesten hver rad (HRP:117–192), regnet som utslippet et nytt produkt ville gitt. Klimaberegningen her regner unngått utslipp mot rehabilitering uten ombruk, og har ikke tall per produkt for dører, stein og kledning. Står som før; regelen i 5.4 følger klimaberegningen i studien.

### 7.2 Avvik mellom kildene (meldt, ikke rettet)

1. **Naboene på langveggene:** INV:84 sier at vestfasaden står mot Fjordgata 28 og østfasaden (INV:85) mot Fjordgata 32. Studien sier det motsatte: østre langvegg mot Fjordgata 28 og vestre mot Fjordgata 32 (ST:70, ST:72). Regnearket bruker øst og vest uten husnummer for TRP-platene og følger studien i beskrivelsen.
2. **Limtre i kjelleretasjen og 1. etasje:** STK:128 fører limtresøylene som «blir stående». Klimaberegningen har «Limtre i plan 0 og 1 som skiftes ut» (KG:M5.35, KG:M8.12), og studien regner limtre som nytt (ST:559, ST:594). Etter byggherrens svar 21.12.2026 sier regnearket ikke om limtreet blir stående eller skiftes: rad 222-03 har `planned_use` `ikke avklart`, og kommentaren sier at det avgjøres i prosjekteringen. Ingen kilde beskriver tilstanden, så tilstanden står som «Ikke kartlagt», og potensial og anbefaling er «–» (del 9, rettet etter kontrollen samme dag). Før sto det `ikke avklart (forslag: leveres som avfall)`, Middels og Avfall, etter klimaberegningen.
3. **Når stål og limtre kom inn:** studien sier ombyggingen på 1980-tallet (ST:88), ombruksrapporten fra 2023 sier «trolig tilkommet ved utbedringer i 1994» (OR23:30–33). Framsiden følger studien og nevner 1994 bare for pilarene.
4. **3.–5. etasje:** `inventar.md` og `strategi.md` sier «ikke avklart» (INV:71, STR:81). Studien anbefaler nedplukking og reetablering (ST:58, E35:9). Regnearket følger studien, og kommentaren sier at beslutningen ikke er tatt.
5. **Takkonstruksjonen:** STR:77 sier at det gamle tømmeret går til ombruk (trinn 2, 3 eller 4). Klimaberegningen fører det som avfall (KG:M8.01). Rad 261-01 får `ikke avklart (forslag: …)` etter STR:77.
6. **Taktroen:** INV:89 sier at taktroen blir stående og skiftes der det trengs. STR:153 sier at den følger takkonstruksjonen, som bygges ny (ST:595). Rad 261-02 får `ikke avklart (forslag: tas ned og settes tilbake)`, og kommentaren nevner begge.
7. **Tregulvet i 2. etasje:** INV:70 har «ikke avklart». Studien sier at de opprinnelige bordene blir liggende og at de andre tas opp og brukes igjen (ST:422). Rad 255-03 følger studien, og kommentaren sier det.
8. **Heisehjulet og vinsjen:** INV:96–97 har «ikke avklart (forslag: blir stående)». Studien sier at de blir stående (ST:427). Radene 627-01 og 627-02 følger studien.
9. **Trappene:** INV:107 har «ikke avklart». Studien sier at de erstattes, og at trinn og vanger i god stand brukes til benker, hyller eller kledning (ST:428). Radene 281-01 til 281-04 følger studien.

**De elleve avvikene i oversikten over grunnlaget** (en arbeidsfil Sonnet-agenten laget av grunnlagsfilene, ikke tatt vare på; avvikene står her i sin helhet), og hva regnearket gjør med dem:

| Nr. | Avvik | Betyr det noe for regnearket | Slik er det løst |
|---|---|---|---|
| 1 | 5. etasje: 387 elementer i STK:135, 242 + 146 = 388 i E35:34 | Ja, litt | Radene 222-08 og 223-06 bruker tallene per elementgruppe i E35:34. Summen over gruppene blir 388. |
| 2 | Gulvarealet i 3. etasje er 174 eller 389 m² | Ja | Rad 255-04 har volumet fra modellen (59,2 m³) og nevner begge arealene i kommentaren. |
| 3 | Vinduer: 33 i skjemaet, 34 i teksten | Ja | Radene 234-01 til 234-04 summerer til 33 (13 + 6 + 10 + 4), som skjemaet. |
| 4 | Søyler: 81/75/99 synlige i 2023 mot 87/128/146 i modellen | Nei | Modellen brukes. Tallene fra 2023 står i E35:40 og vises ikke. |
| 5 | Linjehenvisningene i `mengder.csv` til `inventar.md` er forskjøvet én linje | Nei | Regnearket viser direkte til linjene i `inventar.md`, ikke via `mengder.csv`. |
| 6 | Grove gulvbord: 515, 568 og 75 m² i samme rad | Ja | Rad 255-01 har 515 m² (tilstandsanalysen) og de to andre tallene i kommentaren. |
| 7 | 3.–5. etasje: anbefalt i studien, ikke avgjort i grunnlagsfilene | Ja | Studien gjelder (punkt 4 over). |
| 8 | N-serien har 9 stokker, ikke 10 | Nei | Arket for kjellerstokkene viser radene i `stokker.csv` som de er, 73 i alt. |
| 9 | Tregulvet i 2. etasje | Ja | Studien gjelder (punkt 7 over). |
| 10 | Stålplater: ca. 430 m² i studien, 351 + 83 = 434 m² i `inventar.md` | Ja, litt | Radene 235-03 og 235-04 har tallene fra `inventar.md`. |
| 11 | M10.01 (0,45 m³) gjelder 5 stolper, ikke alle 73 stokkene | Ja | M10.01 er knyttet bare til rad 223-08 (kandidatene blant kjellerstokkene). |

### 7.3 Usikkerhet i radlista

- **Foreløpige koder:** 216-05 (løs stein: 216 eller 214), 219-01 (tegl i masser), 223-08 til 223-13 (stokkene fra bolverket: 223 bjelker eller 251 dekker), 224-01 (strekkstag), 234-08 (kroker i bjelkelaget kan høre til 229), 251-01 (bolverk og kavlegulv), 255-07 (OSB på gulv, vegger og himling), 627-01 og 627-02 (heisehjul og vinsj: 627 taljer eller 625 lastheiser), 799-01 (brønn eller kum: funksjonen er ukjent).
- **Modellen fører stolpene i kjelleren i 1. etasje** (STK:141). Radene 222-01 og 222-04 kan derfor ha samme stolper. Det kontrolleres når mengdene settes inn.
- **5. etasje:** bjelkene i modellen (E35:34) kan overlappe takkonstruksjonen (KG:M8.01).
- **Gulvet i 3. etasje:** arealet er ikke entydig (174 eller 389 m², INV:71). Raden bruker volumet fra modellen (STK:150).
- **Vinduene:** skjemaet har 33 vinduer, teksten i tilstandsanalysen 34 (INV:52).
- **Fraksjoner uten rad:** `Blandet avfall` (4 400 kg) og `Behandlet Trevirke` (2 140 kg fra juni 2025). Hvilken bygningsdel det behandlede trevirket kom fra, står ikke i kildene. Lukket 21.12.2026 uten nytt spørsmål: fraksjonen står uten rad, som del 8 sier.
- **Stokkene fra bolverket (223-08 til 223-13):** koden 223 beholdes. Stokkene skal brukes som stolper og bjelker, og 251-01 gjelder bolverket som dekke, det som er levert. Lukket 21.12.2026.
- **Gipsen** (12 720 kg) er knyttet til 242-03 og 256-03. Det er en vurdering ut fra ST:166 og INV:123, ikke registrert per bygningsdel.

### 7.4 Bilder

- Bildene til materiallista finnes lokalt i `temp/bilder/processed/` (1 998 filer, ikke i git). Utsnittene av kjellerstokkene ligger i `temp/stokker_crop/` med `nr` først i filnavnet. Begge mappene må finnes på maskinen der scriptet kjøres.
- Bildet av hver kjellerstokk er endeflaten med målebånd. Lenken til Drive går til utsnittet.

**Bildene i materiallista (lagt inn 2026-12-21).** To Sonnet-agenter vurderte 192 kandidatbilder (232 vurderinger, fordi samme bilde kunne være plukket under flere koder). 106 ble vurdert som gode nok. Etter kontrollen er 5 av dem satt til ikke gode nok, fordi de viser private eiendeler eller firmanavn og telefonnummer, så 101 er gode nok. `ombruksregneark_bilder.csv` har alle 192 med vurderingen, kandidatkodene, lenken regnearket bruker (`drive_url`, originalen), utsnittets lenke (`drive_crop`) og radene bildet står på (`rows`). Delfilene med vurderingene og scriptet som slo dem sammen og tildelte bildene, var arbeidsfiler og er ikke tatt vare på. Tildelingen står i `image_ids` i materiallista og i kolonnen `rows` i bilde-CSV-en.

- **Regler:** bare bilder med `good_enough` = `ja`, og bare der bildet viser bygningsdelen på raden og ikke et annet sted enn raden sier. Kandidatkoden fra taggene er ikke brukt, fordi bildet i 165 av 232 vurderinger viste noe annet. Koden og elementet agenten så, er brukt. Høyst to bilder per rad.
- **36 rader har bilde, 54 har ikke** (første utgave). Etter tillegget 21.12.2026 har 38 av 95 rader bilde: 224-03 (skråstagene) og 312-01 (kobberrørene, `20230112_101259`, vurdert som godt nok fra før) har fått bilde. Koder uten bilde på noen rad nå: 219, 264, 265, 271, 281, 287, 362, 411 og 442. Det åpne punktet om flere bilder er lukket uten nytt spørsmål: radene står med «ingen bilde». Ellers mangler bilder av vinduer, innerdører (unntatt bod-dørene), tregulv, de fleste søylene og bjelkene i 1.–5. etasje, laft og bindingsverk i 3.–5. etasje, kledning på gavlene og trapper.
- **Bilder som ikke er brukt, selv om de er gode nok:** bilder av søyler, bjelker, gulv og trapper der etasjen ikke går fram (for eksempel `20230112_151800`, `20230126_142354`, `20261203_134544`, `20230113_135018`). De ville gitt inntrykk av en bestemt etasje. Utsnittene fra registeret av bjelkelag (`0106`, `0600`, `0602`) er holdt utenfor av samme grunn.
- **Ett bilde på tre rader:** `20261023_154134` (tørrmur i kjelleren) står på de tre radene for natursteinsmuren (216-01 til 216-03), fordi det ikke går fram hvilken del av muren det viser. Bildeteksten sier det. Det samme gjelder `20230126_125823_001` på begge radene for stålplatene (235-03 og 235-04). `20221111_100730_001` står på takduken (262-01) og overlyset (263-01), som begge vises i bildet.
- **Kjellerstokkene:** bildeagenten la utsnittene av stokkene ved søyle 31 og 51 på kandidatene (223-08). Etter `stokker.csv` er begge i klassen annen ombruk, så de står på 223-09. Utsnittet av N1 (kandidat) står på 223-08.
- **Bildetekster som er snevret inn:** åtte bildetekster er skrevet om så de ikke sier mer enn bildet viser (kolonnen `caption`; listen står i scriptet).

**Avvik bildeagentene meldte, og hva som er gjort.** Fakta er ikke rettet ut fra bildene.

1. **Teglkonstruksjonen (`20261124_135735`):** `inventar.md` viser selv til dette bildet for teglkonstruksjonen «utenfor kjelleren» (INV:47), men bildet ser ut til å være tatt inne i kjelleren, under nye trebjelker. «Utenfor» kan bety utenfor gravevolumet for den nye kjelleren. Bildet står på 799-01 som kilden sier, og bildeteksten nevner ikke stedet. Hvor konstruksjonen står, må avklares (`prosjektering/kjeller/notat_bilder_graving.md` linje 26). Byggherren visste 21.12.2026 ikke hvilken konstruksjon det gjaldt. Raden følger `inventar.md`, og opplysningene er sendt hovedsesjonen så byggherren kan se bildene (del 11). Det andre bildet notatet viser til, `20261123_143713`, viser samme konstruksjon fra en annen vinkel, med en person bakfra, og er ikke brukt. Bildet er ikke brukt på 219-01 (tegl i fyllmassene), fordi det viser en oppmurt konstruksjon, ikke tegl i massene.
2. **Skråstag av tre under brygga** (`0542`, `0554`, `0582`, `0584`, `0586`, `20250321_141142`): de har ingen rad. Radlista har bare kryssavstivere i stål (224-02, INV:101). Skråstagene er ikke kartlagt i grunnlagsfilene. Avgjort 21.12.2026: egen rad 224-03, med tilstand og diameter fra tømmerregisteret (prosjektets kommentarer til utsnittene, «sterkt værbitt», «mulig råte»), ikke fra bildene. Bilde `0584` (helbilde) og `0554` (foten).
3. **Kryssavstivere av stål (`20260727_140344`)** står i en innvendig veggåpning, mens 224-02 gjelder avstivere under brygga. Bildet er ikke brukt.
4. **Brannslangeskap (`20261206_105514`)** er det eneste bildet av 331 og står på 331-01.
5. **Utsnittene `0610`, `0612`, `0614` og `0139`** viser bjelkelag og en skråstiver, ikke takbjelker eller åser slik tømmerregisteret beskriver dem. Registeret rettes ikke her. Utsnittene er ikke brukt.
6. **`20230112_130040`:** teglveggen bak panelovnen er fototapet. Bildeteksten sier det, og bildet står på 452-01.
7. **`20230113_140520`** (koblingsboks og motorstarter) er ikke brukt, fordi koblingen til vinsjen ikke er bekreftet.
8. **Etasjen på bodbildene** (`20250109_122201`, `20230112_141644`) er utledet av dørnumrene (2xx) og ikke bekreftet av registeret. Bildene står på radene for minilagerbodene og bod-dørene, som `inventar.md` plasserer i 2. etasje (INV:121, INV:61), og bildetekstene nevner ikke etasjen. Dørskiltene med kallenavn på bodene er ikke hemmelige (byggherren 21.12.2026), så bildene beholdes.
9. **Taklysene på `20221111_100730_001`** (sju på rekke) står på nabotaket bak takrenna, ikke på Fjordgata 30. Kontrollert ved å se på bildet. Det stemmer med ett overlys i INV:62.

## 8. Kontroll mot Franzefoss

Kontrollert med et engangsscript (arbeidsfil, ikke tatt vare på) mot `avfall/franzefoss.csv`, etter regelen i 5.5. Franzefoss viser hva som har forlatt bygget per fraksjon, ikke hvilken bygningsdel det kom fra. Ingen rad har fått mengde fra Franzefoss.

| Fraksjon | Levert, kg | Behandling | År | Rader med fraksjonen | Vurdering |
|---|---:|---|---|---|---|
| Rent Trevirke | 52 720 | Forbrenning med energiutnyttelse | 2026 | 251-01, 255-01 (Avfall); 242-01, 242-03 (ombrukt, resten levert) | Stemmer med studien: trevirket er bord, plater og innredning fra lettveggene og bodene, og tømmer og gulvbord fra kjelleren (ST:458). Noe av tømmeret i 223-13 kan også ha gått i container (STK:254). |
| Gips | 12 720 | Deponering | 2026 | 256-03 (Avfall); 242-03 (ombrukt, resten levert) | Stemmer med ST:166 (branngips i himlingen) og INV:123 (veggplater). Fordelingen mellom dem er ikke registrert. |
| Blandet avfall | 4 400 | Forbrenning med energiutnyttelse | 2026 | ingen | Ventet. Blandet avfall er ikke knyttet til en bygningsdel. |
| Behandlet Trevirke | 2 140 | Forbrenning med energiutnyttelse | 2025 (17.06) | ingen | Levert før prosjektperioden, trolig ved ryddingen sommeren 2025 (STR:283). Kildene sier ikke hvilken bygningsdel det kom fra. Åpent punkt. |
| Mineralull | 1 700 | Deponering | 2026 | 242-01, 242-03 (ombrukt, resten levert) | Isolasjonen fra bodene og lettveggene. Stemmer. |
| Blandet EE-avfall | 760 | Materialgjenvinning | 2026 | 442-01 (Gjenvinning) | Lysarmaturene i 2. etasje. Annet elektrisk utstyr (499-01) kan også inngå, men det er ikke registrert. |

**Radene med anbefaling Avfall eller Gjenvinning (18 etter tillegget og kontrollen 21.12.2026, 17 før).** Lista under ble skrevet før kontrollen: 287-01 har siden fått Ombruk, som trappene, og 362-01 har fått «–», så de to hører ikke lenger hit.

- **Levert (4):** 251-01, 255-01 (delvis), 256-03 og 442-01. Alle har en fraksjon som finnes i Franzefoss, og anbefalingen passer med behandlingen: forbrenning og deponi gir Avfall, materialgjenvinning gir Gjenvinning.
- **Ikke levert ennå, eller ukjent om noe er levert (16):** 216-08 (betongfundamenter), 219-01 (tegl i massene), 223-10 og 223-13 (tømmer som ikke er egnet), 235-05 (puss), 255-02 (laminat, ukjent om noe er levert), 256-02 (asfaltplater), 262-01 (takduk), 263-01 (overlys), 265-01 (renner), 331-01 og 332-01 (sprinkler og brannslangeskap, ikke avklart), og de nye radene fra ombruksrapporten fra 2023: 287-01 (rekkverk), 312-01 (kobberrør), 362-01 (ventilasjonskanaler) og 411-01 (kabelføringer). Kildene sier ikke om noe av dem er tatt ned med innredningen i 1. og 2. etasje; kabler kan inngå i EE-avfallet. De kontrolleres ikke mot Franzefoss. 222-03 (limtre) har ikke lenger Avfall (del 7.2 punkt 2).

**Resultat:** alle fraksjoner med mer enn 1 000 kg i prosjektperioden har minst én rad. To fraksjoner står uten rad: blandet avfall, som ventet, og behandlet trevirke fra 2025, som ikke kan knyttes til en bygningsdel ut fra kildene.

## 9. Slik er verdiene satt

**Kilder for verdiene:** mengder, mål og årstall fra grunnlagsfilene (`inventar.md`, `stokker.md`, `etasje_3_5.md`, `klimagass/mengder.csv`, kjellerberegningene). Tilstand fra tilstandsanalysen fra HRP slik `inventar.md` og `etasje_3_5.md` gjengir den, og fra tømmerregisteret slik koordinatoren og prosjekteringsgruppelederen har gått gjennom det (STK:175–179). Planlagt bruk fra studien der den har konkludert, ellers fra `inventar.md` og strategien (STR 3.2–3.4). Et uttrekk av radene fra grunnlagsfilene med kildelinje for hver verdi (arbeidsfil, ikke tatt vare på) er brukt som sjekkliste.

**Potensial for ombruk:**

- **Høy:** kilden sier god eller funksjonell tilstand, mengden er telt, målt eller beregnet (ikke bare anslått), og det finnes en konkret bruk i bygget eller hos andre. Eksempler: ytterdørene, butikkvinduene, bod-dørene, kjellerstokkene i klassen bærende ombruk.
- **Middels:** brukbar, men med forbehold: tilstanden varierer eller må kontrolleres, demonteringen kan skade (spikret kledning, not og fjær), eller mengden er ikke kartlagt.
- **Lav:** TG 3, råte, nær slutten av levetiden, kilden sier at mer enn halvparten er skadet, eller bygningsdelen er levert, innstøpt eller blandet i masser, så den ikke kan brukes som den er. Alle radene for 3.–5. etasje er Lav, fordi 65–75 % av treverket i etasjene er skadet. Anbefalingen der er likevel Ombruk, fordi den gjelder det uskadde.
- **–:** rader med anbefaling Bevares eller som gjelder noe som ikke finnes, og (fra 21.12.2026, etter kontrollen) rader der ingen kilde beskriver tilstanden: 222-03 (limtre), 312-01, 362-01 og 411-01 (tilstanden ikke vurdert i 2023). Regelen går foran «mengden er ikke kartlagt» under Middels. Den går ikke foran Lav for det som er levert, innstøpt eller blandet i masser: der følger Lav av hva som har skjedd med bygningsdelen, ikke av tilstanden (216-08 betongfundamenter som brytes ut, 256-03 branngips og 442-01 lysarmaturer som er levert, som 251-01 og 255-01). 242-02 og 242-03 har tilstand fra studien kap. 6 («Permanente installasjoner, hele», ST:394) og beholder Middels. Arket Koder og forklaring forklarer «–» for potensial og anbefaling.

**Anbefaling:** etter tabellen i 5.3, fra den første verdien i planlagt bruk.

**Restlevetid:** bare takduken har en restlevetid i kildene («nær forventet levetid på 40 år», INV:87). Alle andre rader har «ikke vurdert».

**Miljøeffekt:** 18 rader har `climate_ids`. Med regelen i 5.4 gir de til sammen ca. 5,2 t CO2e, samme tall som studien har for ombruk av materialer (ST:50). Det meste (5,0 t) er det uskadde treverket i 3.–5. etasje, fordelt på de tolv radene der. Andelene:

- `M16 (uskadd)`: først på etasjene etter `uskadd` i `resultat.json`, så på radene etter volumet i STK:150–152.
- `M10.01`: hele på 223-08.
- `M11.01`: 0,394 på 223-08 (4,94 − 0,45 m³) og 0,606 på 223-11 (6,9 m³).
- `M11.02`: 0,071 på 223-09 (1,15 m³) og 0,929 på 223-12 (15,0 m³).
- `M11.04`: 0,6 på 234-02 (6 vinduer) og 0,4 på 234-04 (4 butikkvinduer).

**De løse stokkene per klasse:** 23,8 m³ (STK:136) ganget med andelen i registeret (STK:165): 6,9, 15,0 og 1,9 m³. STK:192–194 gir 11,9, 16,1 og 2,0 m³ for kjellerstokkene og de løse stokkene samlet. Forskjellen er avrunding.

**Tall i lista (etter kontrollen):** 90 rader. Anbefaling: Ombruk 44, Bevares 26, Avfall 11, Gjenvinning 6, – 3. Potensial: Middels 28, Lav 28, Høy 5, – 29. 64 rader har mengde, 26 har «ikke kartlagt». 36 rader har bilde.

**Tall i lista etter tillegget og kontrollen 21.12.2026 (talt med script):** 95 rader. Anbefaling: Ombruk 45, Bevares 27, Avfall 10, Gjenvinning 8, – 5. Potensial: Middels 29, Lav 28, Høy 5, – 33. 64 rader har mengde, 31 har «ikke kartlagt». 38 rader har bilde. 18 rader har miljøeffekt, som før. Det uskadde i de tolv radene for 3.–5. etasje er til sammen 67,1 m³ (STK:153), fordelt per rad med andelen uskadd i etasjen og volumet i STK:150–152, og står først i kommentaren.

## 10. To utgaver og koblingen til artefakter

Byggherren har bestemt at CSV-ene har originalene, og at regnearket viser til dokumentene originalene blir til (PDF, bilde, regneark, modell), ikke til filnavn i repoet. Regnearket lages derfor i to utgaver fra de samme CSV-ene:

- **Ekstern utgave** (standard): `uv run scripts/ombruk_regneark.py` skriver `leveranser/2026-12-21_ombruksregneark_fjordgata_30.xlsx`. Alle henvisninger er oversatt: i kildekolonnene (Framside C, Materialliste V), i fritekst (kommentarer, kontroll før innbygging), i arket Kjellerstokker og i forklaringene i ark 4, også tekstene som ligger i scriptet. Ark 4 har grunnlagslista (kalt i regnearket, dokument, laget av, dato, type) og linja «Grunnlagsdokumentene er ikke lagt ved. De framlegges på forespørsel.» (konstanten `NOT_ATTACHED` øverst i scriptet).
- **Intern utgave:** `uv run scripts/ombruk_regneark.py --internal` skriver `temp/2026-12-21_ombruksregneark_fjordgata_30_intern.xlsx`, med henvisningene som i CSV-ene og forkortelseslista i ark 4. Scriptet nekter å skrive den til `leveranser/`.

### 10.1 Hovedregelen

**En henvisning peker dit innholdet faktisk står.** Står det i studien, vises det til kapittelet. Står det bare i et arbeidsnotat eller en tabell i datagrunnlaget, vises det til det dokumentet, med tittelen vedlegg A i studien bruker («Bygningsdelene utenom tømmer», «Klassifiseringen av tømmeret», «Strategien», «3.–5. etasje», mengdetabellen og resultatnotatet til klimagassberegningen), og med avsnittet i dokumentet der det er nummerert. Dokumentet står i grunnlagslista som eget dokument som framlegges på forespørsel. Vedlegg A i studien er bare en liste og brukes ikke som sted.

For hver linje i et arbeidsnotat som CSV-ene viser til, er det kontrollert mot studien om innholdet står der: bygningsdelen eller temaet må være omtalt i kapittelet, og tallene linja gir til mengden på en rad, må stå i kapittelet (ordrett, for eksempel står ikke 38 lm når studien har «2 × 19,0 m»). Kontrollen ble gjort med et engangsscript og lest gjennom. Bare linjene som besto, er koblet til et kapittel i studien. Alle andre viser til arbeidsnotatet. En linje kan ha flere kapitler (STR:111: kap. 6 og 8.4).

**Kontrollene i scriptet:** `*` og `doc` i `map` kan bare peke på dokumentet selv (`self`). Et kapittel i studien kommer dermed alltid fra en kobling som er ført for linja eller avsnittet. Hvert dokument som brukes i en celle, enten som henvisning eller nevnt ved navn i teksten (kolonnen `mentions`, for eksempel «tilstandsanalysen» og «modellen»), må stå i grunnlagslista, ellers stopper kjøringen. En henvisning som ikke kan oversettes (linja, avsnittet eller ID-en finnes ikke, eller ingen kobling), stopper den eksterne utgaven med fil, linje og kolonne. Etterpå leses hver celle, og scriptet stopper på en sti i repoet, et filnavn på `.md`, `.json`, `.py` eller `.txt`, en forkortelse med sted eller i parentes, og ordet «linje». Tekst som leses fra et arbeidsnotat (kontrollen fra STR:254), får filnavnene gjort om til forkortelser før oversettingen.

### 10.2 Koblingen

Koblingen står i `ombruksregneark_kilder.csv`:

| Kolonne | Innhold |
|---|---|
| `artifact` | Navnet i regnearket, for eksempel «studien» eller «Klassifiseringen av tømmeret». `{kap:<overskrift>}` byttes med kapittelnummeret i studien når scriptet kjører. |
| `title`, `author`, `date`, `type` | Grunnlagslista i ark 4 |
| `place` | Hvordan stedet oversettes: `heading` (linje i studien til kapittelet over linja), `map` (arbeidsnotat: linjer og avsnitt etter `map`), `post` (post i rapporten, eller posten på eller over linja), `page` (sidetallet etter linja), `id` (ID-en, kontrollert mot fila), `row` (nr i tømmerregisteret til raden i registeret), `none` (bare dokumentet) |
| `place_label` | Ordet foran stedet: «kap.», «avsnitt», «post», «s.», «fraksjon», «rad» |
| `map` | Koblinger skilt med ` \| `: `doc=` (hele dokumentet), `*=` (standard), `§<avsnitt>=`, `<linje>=` eller `<linje>–<linje>=` (linja går foran avsnittet). Målet er en overskrift i studien (uten nummer), flere skilt med ` + `, eller `self` (dokumentet selv, med avsnittsnummeret). |
| `mentions` | Navn på dokumentet slik det kan stå i teksten i en celle |

| Original | Artefakt | Stedet |
|---|---|---|
| ST | studien | kapittelet over linja (forsiden før første overskrift) |
| INV | studien der linja er kontrollert (kap. 6, 7.3, 8.2, 8.4), ellers «Bygningsdelene utenom tømmer» | kapittel eller avsnitt |
| STK | studien der linja er kontrollert (kap. 5.2–5.5, 8.3), ellers «Klassifiseringen av tømmeret» | kapittel eller avsnitt |
| STR | studien der linja er kontrollert (kap. 5.2, 5.5, 6, 7.2, 7.3, 8.2–8.4, 8.7, 9.2, 9.3), ellers «Strategien» | kapittel eller avsnitt |
| E35 | studien kap. 5.5 der linja er kontrollert, ellers «3.–5. etasje» | kapittel eller avsnitt |
| KG | mengdetabellen til klimagassberegningen | post-ID |
| KGR | resultatnotatet til klimagassberegningen | post-ID (`M16 (uskadd)` står bare der) |
| FF | avfallsrapportene fra Franzefoss, studien kap. 7.2 | fraksjon |
| BER (avsnitt 9) | bygningsmodellen fra SAAHA AS | ingen |
| REG | tømmerregisteret, studien kap. 5.1 | rad i registeret |
| STKC | arket Kjellerstokker | stokk-ID |
| OR23 / TA | ombruksrapporten / tilstandsanalysen fra 2023 | post |
| EK | energikartleggingen | side |
| RT / MAT | rammetillatelsen / matrikkelen | ingen |
| BYA | referatet fra befaringen med Byantikvaren 01.10.2026 | ingen |
| BH | opplyst av byggherren | ingen |

**Linjer i arbeidsnotatene som ikke står i studien** (viser til notatet): INV 41 (38 lm), 45–48, 61 (labankdøren og tellingen av innerdørene), 62, 68, 69, 74, 84–86, 88, 98, 101, 111, 113 og avsnittene uten nummer; STK 3.1 (69), 127–132 (volum per elementtype), 141, 5.3, 5.7, 6; STR 62, 113–116, 127, 135, 140, 150, 152, 161–162, 165, 175–176, 178, 255, 257, 258, 4.4 og 5.2; E35 17 (alderen på bjelkelaget) og 195 (byggherren tar beslutningen).

**Kjellerberegningene (BER)** er ikke et grunnlag for studien og står ikke i datagrunnlaget. Tallene i avsnitt 9 er telt fra bygningsmodellen, så den eksterne utgaven viser til modellen. Linjer utenfor avsnitt 9 kan ikke oversettes.

### 10.3 Byantikvaren

Byggherren har bestilt (21.12.2026) at Byantikvarens medvirkning gjøres synlig. Ordet «kvalitetssikret» brukes ikke om dem. Framsiden har feltet «Kulturminnemyndighetens medvirkning» etter kvalitetssikrer, og kommentarene har en setning som begynner med «Byantikvaren:» der en kilde dekker bygningsdelen.

**Kildene:**

- Studien (linjenumrene gjelder studien slik den er nå, 949 linjer; rettet 21.12.2026 etter `temp/t220_review/regneark/stref_ny.md`): linje 756 (kap. 12.4: møter, befaringer og skriftlige føringer, stokkene sett på sammen med teamet, kapping i rette lengder), 163 (kap. 3.2: befaringen 1. oktober, alt som var kappet bort, i tråd med føringene, de største stokkene spart), 360 (kap. 5.5: krav om fullstendig istandsetting av konstruksjoner og fasader), 324 (kap. 5.5: «særdeles omfattende», skrevet i 2024 om skadene i tømmerkonstruksjonene bak platene og pussen på langveggene), 328 (kap. 5.5: Byantikvaren ønsker at partiene med reisverk laftes inn), 563–564 (kap. 9.2: natursteinsmuren og bolverket). At brukbart tømmer fra hovedkonstruksjonen skal brukes igjen, står i `etasje_3_5.md` linje 135 (E35:135) og i studien linje 163.
- Referatet fra befaringen 01.10.2026 (BYA): alt som er kappet vekk, er i henhold til føringene, og de største stokkene er spart til gjenbruk (post 01.01); innlafting i alle partier der reisverk har erstattet tømmer (02.02); rundtømmer på granittfot i stedet for betongsøylene i de ytterste rekkene (03.01).
- **Opplyst av byggherren 21.12.2026 (BH):** «Vi har hatt mange møter med dem og vi har sett på og diskutert stokker og muligheter for gjenbruk, hva som skal tas vare på og ikke generelt i bygget, hva som er viktig antikvarisk og hva som er praktisk brukandes. Det var de som f.eks. sa at vi kunne kappe stokkene i rette lengder slik at de faktisk ble ombrukt.» Byggherren sier også at Byantikvaren har gjort mer enn det som vises i sitater.

**Framsiden:** utkastet byggherren har sett, med én endring: «rådet til å kappe stokkene i lengder» er blitt «sa at stokkene kunne kappes i rette lengder», fordi byggherrens opplysning sier «sa at vi kunne». Datoen 01.10.2026 og de skriftlige føringene er kontrollert mot referatet og studien. Kilde: ST:756; BYA; BH.

**Radene med en setning om Byantikvaren (23 rader etter kontrollen):** 223-08 til 223-13 (føringene, befaringen 01.10.2026, de største stokkene spart, og kapping i rette lengder på radene utenom «ikke egnet», 223-10 og 223-13), 251-01 (befaringen 01.10.2026: alt som var kappet vekk, var i tråd med føringene), 216-01 til 216-03 (en mur utenfor ville gi visuell forringelse), 231-01 og 231-02 (innlafting), 222-06 til 222-08, 223-04 til 223-06 og 231-02 til 231-04 («særdeles omfattende», istandsetting, gjenbruk av tømmer; etter kontrollen 21.12.2026 står sitatet bare i 231-02 til 231-04, som studien har det: «skrev i 2024 at skadene i tømmerkonstruksjonene bak platene og pussen på langveggene er «særdeles omfattende»» (brevet fra Byantikvaren 06.03.2024, ST:324). I søyle- og bjelkeradene 222-06 til 222-08 og 223-04 til 223-06 er det tatt ut, fordi sitatet gjelder langveggene), 235-01, 235-02 og 234-06 (istandsetting av fasadene). Setningene som fantes fra før (216-01, 234-06, 251-01), har fått samme form. Strøket etter kontrollen: setningen på 222-05 om rundtømmer på granittfot i de ytterste rekkene (studien beholder betongsøylene), leddet om lemmene på 234-06, «avslo» på 216-01 og «godtok» på 251-01, fordi de sa mer enn kildene.

- **Opplyst av byggherren 21.12.2026 om rollene (BH):** «Vi bruker da [prosjekteringsgruppelederen] som kvalitetssikrer. Det har i hovedsak vært hans rolle også. [Koordinatoren]/KMTE har grovsortert, [prosjekteringsgruppelederen] har kvalitetssikret og også bidratt til sortering.» Navnene er byttet med rollene. Feltet «Kvalitetssikrer» på framsiden bygger på dette og på studien linje 195. Kompetansen i feltet (stilling, utdannelse, år som restaureringshåndverker og kjernekompetanse) er hentet fra CV-en i tilbudsbrevet fra HRP AS 21.12.2022 (CV), som er fra 2022 og ikke dekker arbeidet i bygget siden. Byggherren bestilte setningen 21.12.2026, og det åpne punktet om kvalitetssikrer i del 7.1 er dermed avgjort. Rollen er ikke lovbestemt: byggesaksforskriften krever at rapporten fra ombrukskartleggingen finnes (§ 12-2 bokstav e), men sier ikke hvem som skal kontrollere den, og sentral godkjenning har ikke ombrukskartlegging som eget område (§ 13-5).

### 10.4 Rettet etter kontrollen av den eksterne utgaven (2026-12-21)

1. Post-ID-ene i klimaberegningen står ikke i studien: KG viser til mengdetabellen og KGR til resultatnotatet, som egne dokumenter.
2. «Byggherren har ikke tatt beslutningen» viser til «3.–5. etasje» (E35:195). Studiens anbefaling viser til kap. 5.5 (ST:58 er byttet med ST:383 i kommentarene og i `source_use`).
3. Limtresøylen og stolpene i kjelleren i modellen (STK:128, STK:141) viser til «Klassifiseringen av tømmeret». Setningen i 222-03 er skrevet om til «Mengdene for tømmeret fører den som stående (STK:128)».
4. Forklaringen av miljøeffekten sier «Regnet ut, ikke skrevet inn».
5. Mengder viser dit tallet står (10.1).
6. Tilstandsanalysen og de andre dokumentene som nevnes i teksten, står i grunnlagslista.
7. 244-02 viser til «Bygningsdelene utenom tømmer» og «Strategien». 216-04 viser til kap. 6 og 8.4: gjenbruken av steinene står i kap. 6 (studien linje 413), dispensasjonen i kap. 8.4.

**Nevnt i en celle, men ikke i grunnlagslista (ikke rettet):** vilkårene fra Kulturminnefondet (236-01 og to andre rader), kalkylene og prisen fra entreprenøren (255-01), og HRPs skjema (forklaringene i ark 4). De har ingen forkortelse i kildetabellen.

**Avvik funnet under koblingen (meldt, ikke rettet):**

1. **Hvor kjellerstokkene ligger:** STK:69 sier at det ikke er avklart om de 73 stokkene er blant tømmeret som er tatt ut. Studien sier at de er tatt ut og tatt vare på, og at de ble kappet til 2,60 m (kap. 5.1 linje 228, kap. 5.3 linje 268 og 277, kap. 8.2 linje 471). Rettet 21.12.2026: regnearket følger studien (223-08 til 223-13 og forklaringen i arket Koder og forklaring). `stokker.md` er ikke rettet. Punktet står til byggherrens bekreftelse i `slutninger_til_bekreftelse.md` (punkt 44).
2. **Ombruksrapporten fra 2023:** `inventar.md` sier at SAAHA laget den. README i denne mappen sier at forfatteren ikke står i dokumentet. Grunnlagslista sier «ikke oppgitt i dokumentet».
3. **Tømmerregisteret:** `nr` i `stokker.json` er ikke raden i registeret (Ø1 har nr 2018 og står på rad 2159). Den eksterne utgaven viser raden.
4. **Stolpene under krypkjelleren:** Byantikvaren ønsket på befaringen 01.10.2026 rundtømmer på granittfot i stedet for betongsøylene i de ytterste rekkene. Studien kap. 9.2 har valgt bort å skifte betongsøylene med tømmerstolper. Referatet kaller ønsket en vesentlig endring som må avklares.

## Rettet etter kontrollen (2026-12-21)

Tre kontrollører leste regnearket. Hovedsesjonen sjekket de vesentlige funnene mot kildene. De andre er kontrollert mot kilden før retting.

| Nr. | Funn | Rettet eller avvist |
|---|---|---|
| 1 | Kjellerstokkene (223-08 til 223-10 og arket) sa «tatt ned», «allerede demontert og kappet» og «kappet til 2,60 m» | Rettet. Status er `ikke kartlagt`, plasseringen er «fotografert i kjelleren 11.12.2026», lengden er «ikke målt; volumet er regnet med 2,60 m», demonterbarheten er «ikke vurdert», og kommentaren sier at det ikke er avklart om stokkene er tatt ut eller ligger på muren (STK:69, STK:137). De fire stokkene merket «behold» blir liggende (STK:114, ST:289). De er tatt ut av planlagt bruk i 223-08 og i arket for kjellerstokkene (endret i scriptet). |
| 2 | Løse stokker (223-11 til 223-13): mangler totalvolum, spenn og forbehold | Rettet. Kommentaren sier 23,8 m³ i alt (spenn 13–40), at fordelingen er et anslag fra andelen utsnitt og ikke en sortering, at ingen stokk er klassifisert enkeltvis, og at en del gikk rett i container uten kjent mengde (STK:84, STK:136, STK:254). |
| 3 | 3.–5. etasje: mengden er hele volumet, anbefalingen gjelder det uskadde | Rettet. Uskadd volum står først i kommentaren på hver av de tolv radene. Summen er 67,1 m³, kontrollert med script. |
| 4 | 223-04: årstallet 1857 | Rettet til «trolig 1904» etter E35:17. |
| 5 | Bilder med private eiendeler, firmanavn og telefonnummer (499-01, 442-01, 273-01) | Rettet. Fem bilder er satt til ikke gode nok med begrunnelse. 499-01 har fått målerskapet (`20230112_105713_001`) og 273-01 kjøkkenet (`20221111_095441_001`), begge sett på. 442-01 står uten bilde, fordi det eneste andre bildet viser en eldre fatning, ikke armaturene i 2. etasje. |
| 6 | Omtale av arbeidsmåten i bilde-CSV-en | Rettet. |
| 7 | Årstall 1904 uten kilde (223-05, 223-06, 261-01) | Rettet. E35:17 er ført som kilde for 4. og 5. etasje. 261-01 har «ukjent». Søylene i 3. etasje har «1857 (trolig opprinnelig tømmer)» (E35:19), og gulvet i 3. etasje har «ukjent». |
| 8 | 262-01 (takduk): Avfall mot materialgjenvinning i ST:426 | Rettet til Gjenvinning, med «ellers energigjenvinning» i kommentaren (regel 5.3). |
| 9 | 454-01 og 244-03 med status `telt` | Rettet til `anslag` («minst 3» og «regnet: 64 − 21 − 1»). |
| 10 | 256-01: «OR23:256.1–3» | Rettet til OR23:154–158 (posten 256 for U1–2. etasje). |
| 11 | 223-04 til 223-06: kommentaren motsa seg selv | Rettet. Det uskadde settes tilbake der RIB godkjenner det for minilagerlasten, og hovedbjelkene forsterkes eller skiftes (E35:112). |
| 12 | 222-03 (limtre) og 216-06 (heller) med «Bevares» | Rettet. 222-03 har `ikke avklart (forslag: leveres som avfall)` og Avfall. 216-06 har anbefaling «–», fordi ingen kilde sier at det finnes heller (endring 4 i spesifikasjonen). |
| 13 | 216-08 (betong): Avfall | Avvist. Ingen kilde sier hva som skjer med betongen. `rehabilitering_mot_nytt.md` linje 90 sier bare at fundamentene brytes ut, og klimaberegningen fører dem som avfall (KG:M8.03–M8.04). |
| 14 | Potensial mot reglene i del 9 | Rettet. Middels: 216-05, 235-03, 235-04, 242-01, 454-01 (anslått mengde), 281-02, 281-04 (TG 2), 331-01, 332-01, 256-02 (funksjonelle, men ikke kartlagt) og 222-03. Lav: 255-03 (TG 3). Høy: 234-04 (god stand, telt). Reglene i del 9 har fått med at levert, innstøpt og blandet i masser gir Lav. |
| 15 | Tekst: 223-03 to ganger «krypkjelleren», branndører i kontrollen for vinduer, 255-07 overlapper 242-01 | Rettet. Vinduene har «Mål mot åpningen og funksjon» (STR:256). 242-01 gjelder lettvegger av stendere og isolasjon; OSB-platene står i 255-07. |
| 16 | Arket «Koder og forklaring» forklarer ikke S, T og U | Rettet i scriptet: forklaringer av planlagt bruk, klasse, kontroll, hvordan anbefalingen utledes, Lav med Ombruk i 3.–5. etasje og hvor kjellerstokkene ligger. |

**Tas ikke inn, og går til byggherren som spørsmål:** miljøkartlegging og helse- og miljøfarlige stoffer; nye rader for skråstag av tre, stolper og bjelker som skiftes, og installasjonene; om stokkene fra bolverket skal ha samme kode som 251-01; hvor teglkonstruksjonen i 799-01 står; dørskiltene med bod-kallenavn på bildene til 244-01 og 242-01. Alle er avgjort 21.12.2026, se del 11.

Funn 1 i tabellen over er erstattet 21.12.2026: kjellerstokkene følger nå studien (tatt ut, kappet og lagret), se del 10.4 og 11.

## Vedlegg A: HRPs skjema

Fra HRPs skjema (`Ombrukskartlegging_TEK17_Aukraheimen.xlsx`), lest 2026-12-20:

- **Ark:** `Framside`, `Material lista` (A1:Q77, ca. 75 rader med bilde i cellen), `Ark1` (kodelista, 235 tresifrede koder, nå i `ns3451_koder.csv`).
- **Framsiden:** ledetekstene i del 2. HRP fører personnavn for kartlegger og kvalitetssikrer.
- **Materiallista, de 17 kolonnene:** No.; Bygningsdel (NS 3451-kode); Produkttittel; Plassering i bygg; Mengde (stk/m2/lm); Dimensjoner (LxBxH/D); Produksjonsår; Produsent/merkenavn; Opprinnelig byggevaredokumentasjon (Ja/Nei); Tilstandsvurdering; Restlevetid ca.; Demonterbarhet; Miljøeffekt kg Co2- total; Potensial for ombruk (Høy / Middels/ Lav); Anbefaling (Ombruk / Gjenvinning / Avfall); Kommentarer; Bilder/referanser.
- **Oppsett:** overskrift Calibri 11 fet, skrift `3F3F3F`, fyll `F2F2F2`, radhøyde 72, autofilter, ingen nedtrekkslister. Betinget fyll på potensial (Lav `FFFF00`, Middels `FFC000`, Høy `00B050`) og på anbefalingen Ombruk (`92D050`).
- **Radene:** én rad per produkt og sted, med kode som «234 Vinduer, dører, porter». Miljøeffekten er fylt på nesten alle radene.

## Endringer i spesifikasjonen etter første utgave

Ingen kolonnenavn, filnavn eller ark er endret. Tre presiseringer av verdiene, som scriptet for xlsx tåler uten endring:

1. **`waste_fraction`** kan også fylles når `status` er `tatt ned og ombrukt`, og kilden sier at det som ikke kunne brukes, er levert (242-01, 242-03). Den kan ha flere fraksjoner, skilt med `; `. Kontrollen av anbefaling mot behandling (5.5 punkt 3) gjelder bare rader med anbefaling Avfall eller Gjenvinning.
2. **`hierarchy_step`** er tom der trinnet ikke finnes i hierarkiet: deponi (235-05, 256-03) og det som ikke finnes (262-02, 271-01).
3. **`climate_ids`:** ID-en kan ha mellomrom og parentes (`M16 (uskadd)`). Del på det siste kolon i hver del, ikke det første.
4. **`recommendation` og `potential`** kan være «–» også når `status` er `ikke kartlagt` og kildene ikke vet om bygningsdelen finnes (216-06).
5. **Scriptet for xlsx** er endret etter kontrollen: stokker med «behold» i `tilstand` får planlagt bruk «Blir liggende der den ligger» i arket Kjellerstokker, og arket Koder og forklaring har nye forklaringer (kolonnene S, T og U, hvordan anbefalingen utledes, Lav med Ombruk i 3.–5. etasje, og hvor kjellerstokkene ligger).
6. **To utgaver** (del 10): `ombruksregneark_kilder.csv` har fått kolonnene for artefakten, og henvisningene i fritekst står i forkortelsesform, ikke med filnavn (222-03, 255-03, 261-02 og kontrollen for bærende tømmer i tolv rader). Innholdet i radene er ikke endret.
7. **Byantikvaren og hovedregelen for henvisninger** (del 10.1 og 10.3): framsiden har feltet «Kulturminnemyndighetens medvirkning», `ombruksregneark_kilder.csv` har kolonnen `mentions` og forkortelsene BYA og BH, og kommentarene på radene i 10.3 har en setning om Byantikvaren.
8. **Byggherrens svar 21.12.2026** (del 11): fem nye rader (224-03, 287-01, 312-01, 362-01, 411-01), rapportdato og foto på framsiden, og `planned_use` `ikke avklart` uten forslag der kildene er uenige om delen blir stående (tabellen i 5.3). Scriptet er endret på ett sted: forklaringen «Kjellerstokker, hvor de ligger» i arket Koder og forklaring følger studien. Ingen kolonner, filnavn eller ark er endret.

## 11. Byggherrens svar 21.12.2026 og beslutningene

Byggherren svarte 21.12.2026 på de åpne punktene og vil ikke ha flere spørsmål. Der noe var åpent, er beslutningen tatt etter kildene. Byggherren leser det ferdige regnearket og kommenterer etterpå.

| Punkt | Svar eller beslutning | Gjort |
|---|---|---|
| Kvalitetssikrer | Prosjekteringsgruppelederen fra HRP AS, som avgjort tidligere samme dag (del 10.3) | Ingen endring |
| Rapportdato | Dagens dato. Oppdateres hvis regnearket endres de neste dagene. | «21.12.2026» på framsiden |
| Foto på framsiden | Valgt: `20230116_110004_001.jpg`, hele nordgavlen fra kanalen med stolpene, betongsøylene og skråstagene, uten personer. Studien har ikke noe foto av bygget utenfra. Alternativene var `bilder/20221111_103214.jpg` (nordgavlen på skrå, mindre av bygget) og bildet fra Fjordgata (med en person som kan kjennes igjen). | Bildet lagt inn |
| «Bevares» og radene for 3.–5. etasje | Beholdes. «Bevares» svarer til temaet om å la bygget stå i Enovas program og til trinn 1 i ombrukshierarkiet (STR:36). `etasje_3_5.md` og studien kap. 5.5 har mengde per elementgruppe og etasje (E35:32–34) og skadeandel per etasje, ikke per elementgruppe. Én rad per elementgruppe og etasje med skadeandelen i kommentaren er derfor det kildene bærer; å dele i skadet og uskadd ville gitt tall kildene ikke har. | Ingen endring |
| Miljøkartlegging | Utlysningen og søknaden (`bakgrunn/stotte/enova_om/`, `krav_og_disposisjon.md` K1–K35 og L1–L26) har ikke kartlegging av helse- og miljøfarlige stoffer. Arbeidspakke 4 «miljøanalyse» gjelder klimagassbesparelser, miljøgevinster og ressursutnyttelse (L12, SOK:74). Søknaden lover det ikke. | Regnearket sier ingenting om det, som før |
| Installasjonene fra 2023 og skråstagene | Bygningsdeler som kildene dokumenterer, får rad. | Nye rader 224-03 (skråstag, fra tømmerregisteret), 287-01 (rekkverk), 312-01 (sanitær), 362-01 (ventilasjon), 411-01 (kabelføring). OR23:410 lagt til som kilde på 499-01. Mengdene «ikke kartlagt». Etter kontrollen: 287-01 følger trappene (Ombruk), 312-01 og 362-01 har potensial «–». |
| Teglkonstruksjonen (799-01) | Byggherren visste ikke hvilken. Raden følger `inventar.md` (INV:47, «utenfor kjelleren»). | Ingen endring i raden. Bildene og hva de viser er meldt til hovedsesjonen. |
| Limtreet (222-03) og stålplatene (235-03, 235-04) | Regnearket sier tilstand og ombrukspotensial, ikke om delen blir stående. | `planned_use` `ikke avklart` uten forslag; kommentaren sier at det avgjøres i prosjekteringen (detaljprosjekteringen av langveggene for platene, ST:400). 222-03 hadde først anbefaling Ombruk i stedet for Avfall; etter kontrollen er tilstanden «Ikke kartlagt» og potensial og anbefaling «–». |
| Dørskiltene | Ikke hemmelige. | Bildene beholdes |
| Behandlet trevirke fra 2025 | Ikke besvart, ikke spurt igjen | Står uten rad (del 8) |
| Innerdører og bod-dører som står igjen | Ikke besvart, ikke spurt igjen | 244-03 står med 42 (anslag: 64 − 21 − 1), som før |
| Rader uten bilde | Ikke besvart, ikke spurt igjen | «ingen bilde», som før. 57 rader. |
| Kode for stokkene fra bolverket | Ikke besvart | 223 beholdes (7.3) |

**Fire avvik mot studien, rettet samme dag** (kontrollen av studien, `temp/t220_review/r1_regneark.md` og `temp/t220_review/regneark/tvil.md`):

1. **Kjellerstokkene (223-08 til 223-13):** status «tatt ned og lagret», demonterbarhet «allerede demontert (tatt ut av bolverket og kappet)», kappet til 2,60 m, og kommentaren sier at stokkene er tatt ut av bolverket, kappet og tatt vare på (ST:228, ST:268, ST:277). 223-11 til 223-13 sier at kjellerstokkene er trukket fra, så de ikke telles to ganger (ST:299). `stokker.md` er ikke rettet; punktet står til byggherrens bekreftelse i `slutninger_til_bekreftelse.md` punkt 44.
2. **Framsiden, «Tidligere bruk»:** se del 2.
3. **231-01:** «og partiene er avdekket og vist dem» er byttet med «Partiene er avdekket i kjelleren og 1.–3. etasje», som referatet sier (BYA post 02.01).
4. **«Særdeles omfattende» (9 rader for 3.–5. etasje):** først «skrev i 2024 at skadene i tømmerkonstruksjonene i bygget er «særdeles omfattende»». Rettet etter kontrollen, se under.

**Rettet etter kontrollen samme dag** (`temp/t220_review/regneark2/kontroll.md`, hvert funn kontrollert mot kilden):

1. **«Særdeles omfattende» (F1):** brevet fra Byantikvaren 06.03.2024 (`bakgrunn/stotte/bya/anbefaling.md` linje 18) og ST:324 gjelder skadene bak platene og pussen på langveggene. 231-02 til 231-04 (yttervegger) sier det slik. I søyle- og bjelkeradene (222-06 til 222-08, 223-04 til 223-06) er sitatet tatt ut.
2. **Bekreftelsen 01.10.2026 (F2):** ST:163 sier «alt som til da var kappet bort». 223-08 til 223-10, 251-01 og framsiden har «til da» og ST:163. På 223-11 til 223-13 er bekreftelsen tatt ut, fordi de løse stokkene ble tatt ut i november, etter befaringen. Framsiden sa «bekreftet … at føringene for det skadde tømmeret var fulgt» og sier nå det studien sier.
3. **Datoen for de løse stokkene (F3):** `stokker.md` (STK:136, 144) har 13.–27.11.2026, studien «i november» (ST:299). 223-11 til 223-13 sier «tatt ut av bolverket i november 2026».
4. **Limtreet (F4):** se 7.2 punkt 2. Tilstand «Ikke kartlagt», potensial og anbefaling «–».
5. **Rekkverket (F5):** ombruksrapporten fra 2023 behandler rekkverk, håndlister og fendere «på lik linje som trapper» og skiller dem ikke fra trappene. 287-01 følger derfor trappene (281-01 til 281-04, ST:403): `ikke avklart (forslag: ombrukes et annet sted i bygget) / leveres som avfall`, Middels (TG 2) og Ombruk.
6. **Skråstagene (F6):** plasseringen er «ved landkaret, mot kanalen», som registeret («under landkaret mot elva»). REG:542 (registerets rad 1005, «mange gamle påler og stolper») er tatt ut av kildene; fire utsnitt gjelder skråstag.
7. **Kvalitetssikrer (F7):** kilden har fått ST:135 (grovsorteringen og kvalitetssikringen) og ST:199 (koordinatoren grovsorterte).
8. **Kobberrørene og kanalene (F8):** «lagt synlig» er tatt ut; rapporten sier «åpent anlegg». 312-01 og 362-01 har potensial «–», fordi tilstanden ikke er vurdert (del 9). 362-01 har også anbefaling «–», fordi ingen kilde foreslår hva som skjer med kanalene.
9. **`stokker.md` (F9):** ikke rettet. `stokker.md` linje 69, 137 og 144 sier fortsatt at det ikke er avklart om kjellerstokkene er blant tømmeret som er tatt ut, mens radene 223-08 til 223-13 og forklaringen i arket Koder og forklaring følger studien (tatt ut, kappet og lagret). `stokker.md` og regnearket må samkjøres når byggherren har bekreftet punkt 44 i `slutninger_til_bekreftelse.md`. Kjøres `stokker_klassifisering.py` før det, endres ikke regnearket, men `stokker.md` vil fortsatt si «ikke avklart».
10. **Scriptet:** arket Koder og forklaring forklarer nå «–» for potensial («Ikke satt: bygningsdelen bevares eller finnes ikke, eller ingen kilde beskriver tilstanden») og for anbefaling (ny linje).

Endringene i regnearket celle for celle: `temp/t220_review/regneark2/endringer.md` (arbeidsfil).

**Etter kontrollrunde 2, ikke kontrollert** (`temp/t220_review/regneark2/kontroll2.md`):

1. **Regelen om «–» (F1):** de seks radene kontrolløren nevnte, er gått gjennom mot kildene. 411-01 har samme kilde som 312-01 (ombruksrapporten fra 2023: «ikke vurdert») og har fått potensial «–», som 312-01. Anbefalingen Gjenvinning står, fordi rapporten sier at el-anlegget skal skiftes. 242-02 og 242-03 har tilstand i studien kap. 6 («Permanente installasjoner, hele»), og cellen som sa «Ikke registrert», sier nå det. Middels og Ombruk beholdes. 216-08, 256-03 og 442-01 har ingen kilde for tilstanden, men beholder Lav, fordi Lav der følger av at bygningsdelen er levert eller innstøpt og brytes ut (del 9), som for 251-01 og 255-01.
2. **224-03 (F2):** «ved foten» er tatt ut av tilstanden. Det sto bare i registerets rad 1005, som ikke lenger er kilde. Cellen sier det rad 1021 og 1051 sier: sterkt værbitt, delvis oppsprukket, grønnalger og mulig råte.

**Teglkonstruksjonen (799-01), lukket 21.12.2026.** Byggherren så bildet (`20261124_135735`) og opplyste 21.12.2026 (BH), ordrett: «dette er en slags varmeovn som ikke er spesielt interessant ifølge BYA sine tilbakemeldinger på div befaringer. Teglet er brukandes som fyllmasse på bakken.» (BYA er Byantikvaren.) `inventar.md` linje 47 og rad 799-01 er rettet etter det:

- **Produkttittel:** «Varmeovn av tegl (rund, oppmurt, eldre)». «Trolig brønn eller kum» er tatt ut.
- **Anbefaling Ombruk og planlagt bruk `ikke avklart (forslag: ombrukes et annet sted i bygget)`, trinn 3:** teglet brukes i bygget i en annen funksjon (fyllmasse på bakken), uten å bli råvare. Det er trinn 3 i ombrukshierarkiet (STR:36–43), ikke materialgjenvinning (trinn 5, Gjenvinning), som betyr at materialet blir råvare. Bevares er tatt ut, fordi ingen kilde lenger sier at konstruksjonen blir stående. `strategi.md` linje 115 («blir stående hvis den ikke berøres») er ikke rettet.
- **Potensial Middels:** tilstanden har nå en kilde (byggherren: teglet er brukbart som fyllmasse). Forbeholdet er at størrelsen og mengden ikke er kartlagt (del 9).
- **Plassering:** uendret. Kjellernotatet (`prosjektering/kjeller/notat_bilder_graving.md` linje 26) har konstruksjonen under overskriften «Utenfor kjelleren:» og sier i tillegg at den «hører ikke til denne gjennomgangen». Notatet sier altså begge deler. Bildene viser den inne under bygget, ved en natursteinsmur, og «utenfor kjelleren» kan bety krypkjelleren (utenfor muren, som studien bruker ordet). Koden 799 (utendørs) og etasjen «utenfor bygget» kommer av «utenfor kjelleren». Koden 271 «Murte piper og ildsteder» ville passet for en varmeovn, men rad-ID og kode er ikke endret. Rad 271-01 sier at murte piper ikke finnes.
- **Studien** omtaler ikke konstruksjonen (søkt etter tegl, brønn, kum og varmeovn: ingen treff).
