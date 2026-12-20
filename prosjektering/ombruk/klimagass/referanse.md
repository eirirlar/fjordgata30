# Klimagass: referansescenario – nøkkeltall

Dato for oppslag: 2026-12-20. Alle tall er lest fra nedlastet tekst, lagret i `kilder/ref_*.md` (sidetall = PDF-side i originalen). Kolonnen «Kilde» viser filnavnet uten `.md`. Tall merket *(avledet)* er regnet ut av oss fra kildetall, og regnestykket står i teksten.

Forkortelser: BTA = bruttoareal, BYA = bebygd areal, BRA = bruksareal. Moduler etter NS-EN 15978 / NS 3720: A1–A3 produkt, A4 transport, A5 bygging, B2 vedlikehold, B4 utskifting, B6 driftsenergi, C1 riving, C2 transport av avfall, C3 avfallsbehandling, C4 deponi, D utenfor systemgrensen.

---

## 1. Utslipp fra nybygg per m²

### 1.1 Lager/logistikk/industri

| # | Verdi | Enhet | Moduler | Forutsetninger | Gyldighet | Kilde, side |
|---|---|---|---|---|---|---|
| 1a | **291** (median), **330** (75-persentil) | kg CO2e/m² BTA | A1–A5 (klimadeklarasjonens systemgrense: klimaskjerm, bæresystem, innervegger; pluss 20–40 kg/m² som schablon for installasjoner, fast inredning og innvendige overflater; A5 energi er i de fleste tilfeller schablon og trolig overestimert) | 28 hallbygg for lager, ikke klimaoptimerte, fra minst sju aktører, generiske data fra Boverkets klimatdatabas, nivå for bygging i 2020. Hyllesystemer er ikke med. Biogent karbon er ikke omtalt i det lagrede utdraget. | Hallbygg for logistikk og handel over 1 000 m² BTA, oppvarmet til minst 10 °C, Sverige. Mindre lager er holdt utenfor fordi de ofte har annen oppbygging. | `ref_boverket_2026_del2_bilaga3_hallbyggnader`, s. 27 (tabell 291) og 31–32 (grunnlag, median og P75) |
| 1b | **306** (4 m) / **318** (5 m) / **331** (6 m) / **343** (7 m) / **357** (8 m takhøyde) | kg CO2e/m² **BYA** | A1–A3 + A4 + A5a (kapp og svinn) + B2/B4, 50 års beregningsperiode | Anbefalt kravnivå i utredningen for DiBK (ikke gjennomsnitt av bygde bygg). Modellbygget er en **isolert** produksjonshall med stål bæresystem. Arealenheten er usikker: tabell 0-1 har overskriften BTA, tabell 1-23 og kapittel 1.1.3 sier BYA. Takhøyde er målt fra overkant gulv til underkant takkonstruksjon. Delsummer 4 m: A1–A3 240, A4 15, A5a 8, B2/B4 43. 5 m: 249 / 17 / 8 / 45. | Industribygg 4–20 m, Norge. For en etasje er BYA ≈ BTA. | `ref_asplan_2025_klimakrav_tek17`, s. 7 (tabell 0-1), 12 (modellbygg og BYA), 39 (tabell 1-23), 101 (tabell 4-11), 6 (50 år) |
| 1c | **7,5** (grenseverdi) og **6,1** (lavemissionsklasse) | kg CO2e/m² etasjeareal per år, dvs. 375 og 305 kg/m² over 50 år *(avledet: × 50)* | A1–A3, B4, B6, C3–C4 (grenseverdi, § 298). Lavemissionsklasse (§ 297): A1–A5, B4, B6, C3–C4 i tillegg til at A4–A5 høyst er 1,1 | 50 års periode. For **uoppvarmet** byggeri kan driftsenergi (B6) settes til 0. Kategorien er «etageboliger samt kontor, handel, lager o.lign.». | Danmark, nybygg, BR18 etter endring 11. mars 2025 | `ref_br18_endring_2025_271`, s. 2–3 |

Merknad: ingen norsk kilde med eget lagertall for BTA ble funnet (se «Ikke funnet»). Boverket-tallet (1a) er det eneste som er målt på ferdig prosjekterte lagerhaller. Asplan-tallene (1b) er modellert på en isolert produksjonshall og er målt per m² BYA, ikke BTA.

### 1.2 Kontor og næringsbygg generelt (sammenligning)

| # | Verdi | Enhet | Moduler | Forutsetninger | Gyldighet | Kilde, side |
|---|---|---|---|---|---|---|
| 1d | **396** kontor; **326** forretning; **354** boligblokk; **465** hotell | kg CO2e/m² BTA | A1–A3, A4, A5a, B2/B4, 50 år | Anbefalt kravnivå for TEK17 (Asplan Viak for DiBK, 2025). Kontor: A1–A3 212, A4 27, A5a 8, B2/B4 148. Forretning: 196 / 30 / 7 / 93. Kort levetid på materialer er brukt for kontor. | Norsk nybygg, ny TEK-grense i forslag | `ref_asplan_2025_klimakrav_tek17`, s. 7 |
| 1e | **358** kontor (50 og 60 år) | kg CO2e/m² BTA; 471 per m² BRA | A1–A3, A4, A5, B4, C1–C4 | DiBKs referansebygg kontor, beregnet i One Click LCA. Forskjellen mellom 50 og 60 år er under 1 %. Uteblir B6. | Norsk kontorreferansebygg 2022 | `ref_multiconsult_2023_byggematerialer`, s. 18 (tabell 3-4) |
| 1f | **7,92** kontor; **6,52** forretningsbygg | kg CO2e/m² BTA per år (≈ 396 og 326 per m² over 50 år) | A1–A3, A4, A5 (bare kapp og svinn), B2, B4 | DFØs klimagassverktøy, referanseverdi 2026. I 2022-versjonen: kontor 6,76 og forretning 5,96 fordelt på 60 år. | Norge, innkjøp | `ref_anskaffelser_2026_referansenivaer`, s. 7 (tabell 5) |

Livsløp over 60 år for lager: ikke funnet som egen verdi. Nærmeste er 1e (kontor, 358 med C1–C4) og 1c (Danmark).

---

## 2. Utslipp fra riving (C1, C2)

| # | Verdi | Enhet | Modul | Forutsetninger | Gyldighet | Kilde, side |
|---|---|---|---|---|---|---|
| 2a | **ca. 3,5** *(avledet: (1 + 10) kWh diesel/m² × 0,32 kg CO2e/kWh)* | kg CO2e/m² BTA | C1 | IVL-metoden (energi per m² BTA: forarbeid 0,1 kWh el eller 1 kWh diesel; riving 8 kWh el eller 10 kWh diesel) pluss tillegg per tonn materiale (10 kWh/t betong, 5 kWh/t tegl, 1,1 kWh/t stål, 1,1 kWh/t tre og andre materialer) og tillegg for kran over seks meter. Utslippsfaktor diesel 0,32 kg CO2e/kWh, strøm 0,059. | Svenske rivingsprosjekter 2023, bygg i 3–5 etasjer | `ref_chalmers_2026_rivning_modul_c`, s. 31 (tabell 5), 33 (tabell 6) |
| 2b | **9,6–12,8** *(avledet: 30–40 kWh/m² × 0,32)* | kg CO2e/m² BTA | C1 | Maskintimer-metoden (en rivemaskin tar 9 t betong per time). Energibruk 30–40 kWh/m². Vanlig antakelse i svenske studier er 10 kWh/m². | Samme | `ref_chalmers_2026_rivning_modul_c`, s. 41–42, 50 |
| 2c | **10** (standardverdi), spenn **2,6–29** | kg CO2e/m² BTA | C1 | CO2data.fi (Finland): standardverdi 10. Øvrige verdier fra studier og rivingsentreprenører 2,62–29. | Finland, referert i Chalmers | `ref_chalmers_2026_rivning_modul_c`, s. 50, 63 (tabell 21) |
| 2d | **0,59** tre; **4,37** betong | kg CO2e/m² BTA | C2 | Pettersson og Talback (2026), referert i Chalmers. Chalmers egne prosjekter: 4,58 (prosjekt B). | Sverige | `ref_chalmers_2026_rivning_modul_c`, s. 63 (tabell 21), 50 |
| 2e | **8,6** tre; **21,9** betong | kg CO2e/m² BTA | C1–C4 samlet | Larsson m.fl. (2016) og Liljenström m.fl. (2015), IVL-metoden. 8,6 og 21,9 er Chalmers-oppgavens omregning (8,55 og 21,85 per m² GFA, faktor 0,95) av 9 og 23 per m² Atemp. Chalmers egne prosjekter (betong, 3–5 etasjer): 25–29 og 20–25. | Sverige | `ref_chalmers_2026_rivning_modul_c`, s. 6 (sammendrag); sidetall for kapitlet om tidligere forskning (omregningen) er ikke bekreftet |

Merknad om enhet per tonn: ingen kilde ga C1 per tonn som egen verdi utover tillegget per tonn i 2a (1,1–10 kWh/t).

---

## 3. Rehabilitering sammenlignet med nybygg

Ingen kilde i det nedlastede materialet oppgir kg CO2e/m² for rehabilitering av lager eller lignende bygg. SINTEF Fag 68 i full versjon (brage.unit.no) var ikke tilgjengelig (nedlasting feilet, DNS-feil), så bare Riksantikvarens publikumsversjon er brukt.

| # | Verdi | Enhet | Moduler | Forutsetninger | Gyldighet | Kilde, side |
|---|---|---|---|---|---|---|
| 3a | Utslipp over livsløpet er «ofte bare halvparten» av tilsvarende nybygg | andel | livsløp, 60 år i eksemplene | Kvalitativ oppsummering av litteraturgjennomgang (12 norske og 11 internasjonale eksempler). Største kutt kommer fra redusert materialbruk. | Gjennomsnittlig påstand, store forskjeller mellom eksempler | `ref_riksantikvaren_sintef_publikumsrapport`, s. 15 |
| 3b | **4–46 %** lavere enn riving og nybygg | % | livsløp | Amerikansk studie. En kanadisk studie: positivt klimaregnskap med moderate tiltak. Levetid som regnes for byggene er avgjørende. | USA/Canada | samme, s. 15 |
| 3c | Brussel, kontorbygg: rehabilitering «nesten halvert» både energibruk og klimagassutslipp | andel | inkl. riving av gammelt og framtidig riving av nytt, byggefase og bundne utslipp | Én studie | Belgia | samme, s. 17 |
| 3d | Rehabilitert bygg vs. nullutslippsbygg (ZEB): ZEB tar igjen det rehabiliterte først etter nesten 40 år | år | 60 år | Samlede utslipp over 60 år er lavest for ambisiøst nybygg, men forskjellen til rehabilitert er ikke stor | Norske eksempler, SINTEF | samme, s. 22–23 |
| 3e | For enkle, dårlig isolerte bygg kan rehabilitering ikke lønne seg når driftsutslipp dominerer. Svært omfattende rehabilitering kan gi bundne utslipp som ikke oppveies av redusert energibruk | kvalitativt | | Gjelder driftsfasen. Omfattende oppgradering er ikke nødvendigvis bedre enn en enkel. | | samme, s. 17 |

Til følsomhetsvurdering: se «Vurdering» under.

---

## 4. Avfallshåndtering per fraksjon

Enhet: kg CO2e per tonn avfall. Biogent CO2 fra forbrenning av tre er skilt ut, fordi TEK17-regnskapet (DiBK-veilederen, kap. 5.3) ikke regner biogent karbon med.

### 4.1 C3/C4 (generiske faktorer, CO2data.fi via Chalmers 2026)

| Fraksjon | C3 | C4 | Merknad |
|---|---|---|---|
| Betong | 6 | – | Avfallsbehandling, betongmaterialer |
| Metall | 2 | – | Gjenvinning ikke krediteret (D er utenfor) |
| Tre (rent og annet) | 20 | – | «Annet materiale» bruker samme faktor |
| Tegl, gips- og kalksandstein | 5 | – | |
| Glass | 20 | – | |
| Gipsplate | 4,6 | 1,7 (100 % deponi) | |
| Isolasjon (glass- og steinull) | – | 57 | Deponi |
| Annet deponert | – | 57 | Generell deponifaktor |

Kilde: `ref_chalmers_2026_rivning_modul_c`, s. 35 (tabell 9). Kolonnene i tabellen er uten layoutproblemer. Gyldighet: Finland/Sverige, generiske data, 2026.

### 4.2 Tre til energigjenvinning (EPD-sluttmoduler, Norge)

| Verdi | Enhet | Modul | Forutsetninger | Kilde, side |
|---|---|---|---|---|
| fossilt C3 **5,0–5,3** kg CO2e per m³, dvs. ca. **11** kg/t *(avledet: 5,27 / 0,491 t/m³)* | kg CO2e/m³ | C3 | Konstruksjonsvirke gran/furu, forbrenning med energigjenvinning. Moelven: 491 kg/m³, C3 fossil 5,27. NEPD-5140: C3 fossil 5,02, 467 kg/m³. | `ref_moelven_epd_2026_sagad_travara`, s. 6; `ref_nepd_5140_konstruksjonsvirke_gran`, s. 7 |
| biogent C3 **+732 til +768** kg CO2/m³ | kg CO2/m³ | C3 | Frigjøring av CO2 som ble tatt opp i A1. Nuller ut opptaket i livsløpsregnskap. | samme |
| D **−37 til −39** kg CO2e/m³ *(Moelven −37,2 totalt; NEPD-5140 −39,0)* | kg CO2e/m³ | D | Erstatning av annen energi, utenfor systemgrensen. | samme |
| Aalborg-studien (alle EPD-er): tre C3–C4 **1 410** kg CO2e/t gjennomsnitt; «combustibles» i Nordens 820 kg/t | kg CO2e/t | C3–C4 | Inkluderer biogent karbon etter «−1/+1»-metoden, derfor høye tall. Ikke egnet uten å skille ut biogent. | `ref_aau_2025_cdw_epd_eol`, s. 6–7 |

Behandlet/impregnert trevirke: ikke funnet som egen faktor (se «Ikke funnet»).

### 4.3 Andre fraksjoner fra EPD-analysen (Aalborg 2025, 4 696 EPD-datasett, nordisk/europeisk marked)

| Fraksjon | Verdi | Enhet | Modul | Kilde, side |
|---|---|---|---|---|
| Betong | 1,2 (C3–C4 gjennomsnitt); høyeste 7,2 (globalt) | kg CO2e/t | C3–C4 | `ref_aau_2025_cdw_epd_eol`, s. 6–7 |
| Asfalt | 5,8 (Norden) | kg CO2e/t | endelig behandling | samme, s. 7 |
| Skumisolasjon | 40,0 (Norden); 244,2 (Europa); 7,5 (resten av verden) | kg CO2e/t | endelig behandling | samme, s. 7 |

Verdier for gips, glass, metall, mineralull, plast og papp finnes bare som figur i kilden og ble ikke lest ut.

### 4.4 Gjenvinningsgevinst (modul D-type, eldre)

Klimakur 2020 (2010): klimanytte per tonn materiale ved gjenvinning, tonn CO2e per tonn: papir 1,5; metall 1,15 (jern og stål) til 10 (aluminium); plast 1,75–2; glass 0,6. Dette er nasjonale gjennomsnitt fra 2007–2009 og skal ikke brukes i modul A–C. Kilde: `ref_klimakur2020_avfall`, s. 31–32 (kolonnen «Klimanytte per tonn materiale»; tallene er lest fra brutt tabell).

---

## 5. Utslippsfaktorer for strøm og fjernvarme (bare ved driftsfase)

Driftsfasen er trolig uten betydning for et uoppvarmet eller lett oppvarmet lager. Dansk BR18 lar uoppvarmet byggeri sette B6 til 0 (`ref_br18_endring_2025_271`, s. 2).

| Verdi | Enhet | Forutsetninger | Gyldighet | Kilde, side |
|---|---|---|---|---|
| **18** (norsk forbruksmiks) og **136** (europeisk forbruksmiks EU28+NO) | g CO2e/kWh | NS 3720 krever to scenarier; faktorene bygger på snitt av siste tre års forbruksmiks og forventet utvikling mot 2075 | Norge, hentet fra rapport 2020 som siterer NS 3720:2018. Gjeldende NS 3720 er under revisjon. | `ref_norsk_fjernvarme_2020_klimaregnskap`, s. 3–4 |
| **15** (norsk strøm, ca. 95 % fornybar); EU ca. 200; verden nær 500 | g CO2e/kWh | Regjeringens veileder om strømbruk og opprinnelsesgarantier | Norge | `ref_regjeringen_veileder_strombruk`, s. 1 |
| **72** (med norsk forbruksmiks) / **84** (med europeisk) | g CO2e/kWh levert fjernvarme | Eksempelberegning for et typisk anlegg med avfallsforbrenning (avfall 286 g/kWh tilført), 10 % nettap. «Typiske verdier, bare et anslag». | Eksempel, **ikke** Trondheim | `ref_norsk_fjernvarme_2020_klimaregnskap`, s. 19–20 |

**Trondheim-spesifikk fjernvarmefaktor: ikke funnet i nedlastbar kilde.** Søketreff på Trondheim kommunes klimaveileder (2022) antydet 5 og 25 g CO2e/kWh fjernvarme (to scenarier) og en reguleringsplan 36,3 g CO2e/kWh, men PDF-ene ga HTTP 404 ved nedlasting, så tallene er ikke verifisert og er ikke brukt.

---

## 6. Biogent karbonlager i tre

| Verdi | Enhet | Forutsetninger | Gyldighet | Kilde, side |
|---|---|---|---|---|
| **1,83** | kg CO2 per kg tørrmasse | Karbon er 50 % av tørrvekt; CO2/C = 44/12 = 3,67; 0,50 × 3,67 = 1,83 (EN 16449, slik DiBK-veilederen forklarer det) | Tre generelt | `ref_dibk_veileder_klimagassregnskap_2022`, s. 22 (faktaboks) |
| **732** (EPD-verdi gran; spenn 730–790) | kg CO2/m³ | NEPD-5140: GWP-biogenic A1–A3 = −732 kg CO2/m³ produkt, tørrmasse 399,5 kg/m³ (467 kg/m³ ved 17 % fukt). Øvre verdi 790: 430 kg/m³ tørrdensitet («ofte brukt gjennomsnittsdensitet for gran i Nordiske land») × 1,83 = 787 *(avledet)*. | Nytt konstruksjonsvirke gran | `ref_nepd_5140_konstruksjonsvirke_gran`, s. 3 (densitet), 7 (GWP-biogenic) |
| **ca. 770** (gran/furu blandet) | kg CO2/m³ | Moelven EPD 2026: GWP-biogenic A1–A3 = −772 kg CO2/m³ ved 491 kg/m³ (17–18 % fukt; gran 470, furu 530). | Nytt sagd trelast | `ref_moelven_epd_2026_sagad_travara`, s. 3, 6 |
| **ca. 825** (furu) | kg CO2/m³ | 530 kg/m³ ved 17–18 % fukt, tørr ca. 451 kg/m³ (÷ 1,175) × 1,83 *(avledet)* | Furu | samme |

Merknad: gammelt laftet tømmer kan ha annen densitet og fuktighet enn ny kvalitetssortert trelast; målt densitet bør brukes når den finnes. Biogent karbon regnes ikke med i TEK17-regnskap (DiBK-veilederen kap. 5.3, `ref_dibk_veileder_klimagassregnskap_2022`, s. 20), og lagret karbon i en rehabilitert bygning er verken opptak eller utslipp i dette scenarioet så lenge treet blir stående. Ved riving og forbrenning frigjøres det (4.2).

---

## Ikke funnet

- **Eget norsk lagertall i kg CO2e/m² BTA** for A1–A3, A4–A5 eller 60 år: ikke i Asplan Viak 2025, Multiconsult 2023 eller DFØ 2026 (som bare har bolig, kontor, skole, forretning, sykehjem, hotell, småhus, kjeller, industri). Byggalliansens «Dokumentasjon referansebygg industri» (referanse 7,46–14,52 kg CO2e/m² BYA per år etter takhøyde, ifølge søketreff) ga HTTP 403 og er ikke brukt. FutureBuilt ZERO referansebane for lager: ikke funnet. ZEN-rapport 49 og SINTEF Fag 68 (brage.unit.no) var ikke tilgjengelige.
- **BUILD 2023:21** (dansk bakgrunnsrapport) ble lastet ned, men tabellene for lager er uleselige i tekstuttrekket og er ikke brukt. BR18-grenseverdiene (1c) er hentet fra selve forskriftsendringen.
- **Rehabilitering i kg CO2e/m²** for lagerbygg eller for tømmerbygg: ikke funnet. Bare andeler (3a–3e).
- **C1 per tonn** som egen enhet og **norske** målte rivingsutslipp: ikke funnet. Trondheims schablonverdi 12,7 kg/m² for C1 (søketreff) kunne ikke lastes ned.
- **Avfallsfaktorer**: blandet bygg- og rivningsavfall, behandlet/impregnert trevirke (farlig avfall), papp, plast, glass, metall og mineralull for C3/C4 i Norge. Miljødirektoratets faktor for fossilt CO2 ved avfallsforbrenning 2025 (Mepex) er bare funnet som landingsside uten tall; standardfaktorsiden ga 404. Avfall Norge og NORSUS-rapporter ga ingen treff på tall per fraksjon.
- **Trondheim fjernvarmefaktor**: se kap. 5.

---

## Vurdering: hva passer for et enkelt, uisolert eller lett isolert lager på 1 000–2 000 m²

**Nybygg, A1–A5.** Boverkets lagerhaller (1a) er nærmeste målte sammenligningsgrunnlag. Verdien 291 inneholder trolig 20–40 kg/m² som er schablon for installasjoner og innvendig inredning, som et uisolert lager har lite av, og A5-schablonen er overestimert. Asplan Viak (1b) gir 263 (4 m) til 274 (5 m) for A1–A5 *(avledet: 240+15+8 og 249+17+8)* for en isolert hall. Følsomhetsspenn nybygg A1–A5 per m² BTA, én etasje:

| | Lav | Middels | Høy | Begrunnelse |
|---|---|---|---|---|
| A1–A5 | 250 | 290 | 330 | Lav: Asplan 4 m, avrundet ned for uisolert hall. Middels: Boverket median. Høy: Boverket P75. Lavverdien er vår vurdering, ikke en kildeverdi. |
| Med B2/B4 over 50 år | 290 | 330 | 370 | Asplan legger til 43–45 per m² BYA; vår vurdering for lav/høy. |
| Fullt livsløp C1–C4 | + 9 | + 20 | + 30 | Fra kap. 2 (tre 8,6; betong 22–29), for et nybygg som rives om 50–60 år. Vår vurdering av lav/middels/høy. |

For 1 000–2 000 m² ligger bygget i nedre kant av det Boverket dekker (over 1 000 m²). Små lager kan ha annen oppbygging, så usikkerheten er størst i nedre del av arealet.

**Riving (C1 + C2 + C3–C4) av eksisterende tømmerbygg.** Bruk C1 lav 3,5 (2a), middels 10 (2c), høy 13 (øvre ende av 2b: 30–40 kWh/m² × 0,32 = 9,6–12,8) kg/m² BTA. C2 for tre er 0,6 kg/m² (2d). C3 for tre er 20 kg/t (4.1; CO2data-faktoren for avfallsbehandling av trematerialer). Biogent karbon (730–790 kg CO2/m³ gran, kap. 6) frigjøres ved forbrenning og må vises separat. Hvis det regnes med, øker rivingsscenarioet kraftig; hvis det utelates (TEK17-praksis), blir det lavt.

**Rehabilitering.** Det finnes ingen kg/m²-verdi. Kildespennet for reduksjon i livsløpsutslipp mot riving og nybygg er 4 % (nedre ende av den amerikanske studien) til ca. 46–50 % (øvre ende av samme studie, «ofte halvparten», Brussel) (3a–3c). Følsomhetsspenn for reduksjon mot nybygg: lav 4 %, middels 25 %, høy 50 %. Endepunktene er kildeverdier, mellomverdien 25 % er vår vurdering. Mye nytt materiale (isolasjon, nytt tak og fasade) flytter rehabiliteringen mot den lave reduksjonen (3e).

**Strøm/fjernvarme.** Hvis lageret er uoppvarmet eller bare frostsikret, kan driftsfasen utelates (BR18-praksis). Ved elektrisk oppvarming: 18 g CO2e/kWh som nedre og 136 g CO2e/kWh som øvre scenario (NS 3720).

**Biogent karbon.** Bruk 1,83 kg CO2/kg tørr masse og målt densitet; ellers 732 kg CO2/m³ for gran (EPD, spenn 730–790), ca. 770 for gran/furu (Moelven) og ca. 825 for furu (avledet). Vis det som egen linje, ikke i summen.
