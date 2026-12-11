# Mengder – kjelleren i Fjordgata 30

Mengder per bygningsdel, regnet fra tegningsmål med formel og kilde. Versjon 3 er fra 2026-12-03. Den er revidert etter review og etter at det ble klart at det bare er ett gulvnivå, +1,70 (S28). ID-ene er de samme som i `beskrivelse/`. Mengdene er teoretiske, uten svinn. Der ISY 19.10.2026 (K01) har en annen mengde, står den i egen kolonne, og avviket er forklart.

Gulvet er +1,70. **B** er plate 0,70 m som såle (anbefalt). **A** er ISY-løsningen (prosjekteringslederen): plate 0,45 m med punktfundamenter. Se `beregninger/beregninger.md`. Valget av fundamentering er ikke tatt (B1). Er bare én mengde oppgitt, er den lik for begge.

**Grunnmål:**

| Størrelse | Verdi | Kilde |
|---|---|---|
| Hovedareal (innsiden av vegger og mur) | 17,05 × 19,00 = 324,0 m² | AN11, AN13, K-400 |
| Akse E–G forbi murlinja (E-16) | 5,26 × 4,47 = 23,5 m² | graveplan_grunnlag.json |
| **Plateareal** | **347,4 m²** | |
| Omkrets | 72,1 + 2 × 4,47 = 81,0 m | |
| Vegg mot natursteinsmur mot elva (A–E) | 11,6 m | u 0,30–11,89 |
| Langvegger mot natursteinsmur (A og G, med G-siden av utvidelsen) | 2 × 19,0 + 4,47 = 42,5 m | AN12, AN13 |
| Vegg mot Fjordgata (sydvegg) | 17,05 m | AN14 |
| Frie vegger rundt utvidelsen i E–G (mot krypkjelleren) | 5,26 + 4,47 = 9,7 m | E-16 |
| Veggens høyde mot mur (fra overkant plate til +2,90) | 1,20 m | AN12, AN35 |
| Veggens høyde over muren (+2,90 til +4,50) | 1,60 m | E-25 |
| Full vegghøyde (overkant plate til +4,50) | 2,80 m | |

## A-01 Rigg og drift

ISY har ikke kapittel 01 (B8). Postene er grunnlag for kapittelet. Mengden følger framdriften.

| Post | Enhet | Mengde | Merknad |
|---|---|---|---|
| Arbeidsvarsling og leie av gategrunn i Fjordgata | uker | etter framdrift | Container, pumpe og betongbil |
| Åpning i dekke eller fasade for maskiner, masser og betong, og lukking etterpå | stk | 1–2 | Ny nedgang der kjøkkenet i 1. etasje var (e-post 05.10, 07.11) |
| Transport av masser fra kjelleren til container (transportbånd, eller dumper og rampe) | m³ løs | B 634, A 535 | G-01 |
| Stasjonær betongpumpe med rørledning 30–50 m, to pumper ved plata | dager | 1 (plate, 10–12 t) + 4–6 (vegger) | Bompumpe når ikke inn under dekket. 20–25 m³/t (AN31). |
| Betong levert | billass à 7,5 m³ | B ca. 72, A ca. 58 | Plate, renseskikt, tenner, yttervegger, delevegger, trapperom, F-02 og understøping (ca. 535 m³ i B, med tennene 61 m³). F-02 økt fra 20 til 44 m³ 2026-12-10. |
| Lensing: pumper 30–50 l/s, sedimentering og påslipp | uker | etter framdrift | Beregninger § 5, G9 |
| Vintertiltak (tildekking, varme) | RS | 1 | Hvis støp etter oktober |
| Kontroll: utførelsesklasse 3, uavhengig kontroll, tetthetskontroll av karet | RS | 1 | RIB |
| Setnings- og vibrasjonsmåling hos naboene | punkter | 8 | AN39 |

## G-01 Graving og masser

| Post | Enhet | B | A | Formel / kilde | ISY | Avvik forklart |
|---|---|---|---|---|---|---|
| Graving til bunn grop (+0,85 / +1,10), fra terreng før høsten 2026 | m³ fast | 447 | 368 | `graveplan_resultat.json`, E-23 (AN2, AN5). Med E-25: B 499. | 130 (03.1) | ISY har trolig regnet fra et nivå under det gamle gulvet (`notat_gravedybde_koter.md` § 5) |
| Graving for punktfundamenter, 25 × 2,0 × 2,0 × 0,40 | m³ fast | – | 40 | AN9. Beregningen krever 2,4–3,1 m bredde, som gir 58–95 m³. | – | Bare i A |
| Graving for tenner mot glidning, 11 × 17,05 × 0,5 × 0,5 (tann A, rektangulær) | m³ fast | 47 | – | `notat_glidning.md`, AN73, tannform A (byggherren 2026-12-06). Alternativ B (sagtann, bunn 0,3 m, 1:1): 52 m³. | – | Bare i B |
| Graving for heisgrube | m³ fast | 3 | 8 | 2,7 × 2,4 × 0,5 (B, lav grube) eller × 1,2 (A) (AN10) | – | – |
| Graving under vann utenfor muren (fundamenter mot kanalen) | m³ fast | 10 | 10 | ISY 03.3 (S20) | 10 | – |
| **Sum graveomfang** | m³ fast | **507** | **426** | | 140 | |
| – herav gravd ut høsten 2026, ligger i dunge i kjelleren (estimat) | m³ fast | ca. 200 | ca. 200 | AN22 (spenn 150–235) | – | Må flyttes på nytt og kjøres bort |
| – herav gjenstår å grave | m³ fast | ca. 307 | ca. 225 | | | |
| Transport og deponi av hele graveomfanget (dungen også) | m³ løs | 634 | 535 | × 1,25 (AN17) | 140 m³ (03.5) | – |
| | tonn | 910–1 010 | 770–850 | × 1,8–2,0 t/m³ (AN17) | 200 (03.6) | – |
| Opsjon: arbeidsrom 0,5 m langs veggene | m³ fast | ca. 60 | ca. 40 | 81 m × 0,5 m × snittdybde | – | Opsjon |
| Renseskikt av betong, 0,10 m | m³ | 35 | 35 | 347,4 × 0,10 (AN44) | – | Erstatter drenslag og sand i ISY 03.7 og 03.8 |
| Utstøping under plata i E–G, der terrenget ligger under bunn grop | m³ | ca. 5 | 0 | 23,5 × ca. 0,2 | – | – |
| Tilbakefylling mot konstruksjon | m³ | 10 | 10 | ISY 03.9 | 10 | – |
| Miljøprøver av masser (S22) | stk | 6 | 6 | AN38 | – | Ikke i ISY |
| Prøvesjakt (F5, statusmøte 14) | stk | 1 | 1 | ca. 0,5 × 0,5 m | – | Forarbeid |

Steinene som ble lagt langs foten av muren i høst (AN23, 5–15 m³), er ikke med. Om de skal flyttes, avgjøres med RIB.

## G-02 Midlertidig sikring og oppstempling

| Post | Enhet | Mengde | Formel / kilde |
|---|---|---|---|
| Oppstempling av søyler, inkludert fundament for stempel på bunnen av gropa og gjennomføring i plata | stk | ca. 30–35 | ISY 25. Ole Mortens oppmåling (K135): 20 søyler mellom murlinja og Fjordgata, pluss ca. 10 langs murlinja og 4 i E–G (K-102). Ca. 450 kN per søyle i bruksgrense (beregninger § 2). Alle søylene, også de dype, fordi de gamle fundamentene ikke kan regnes som bærende når det er gravd ned til bunn grop rundt dem (`notat_soyler_dybde.md`, lastveien 2026-12-06). |
| Utskifting av de to radene med støtter nærmest Fjordgata (lavere enn 2 m) | stk | etter oppmåling | E-post 14.11 |
| Kontroll og avstivning av gulvåsen som er fjernet ved åpningen (2x6-stempling) | stk | 1 | E-post 23.11 |
| Sikring av sydveggen mot Fjordgata (berm, understøping i seksjoner på 1,0–1,2 m, eller spunt) | m | 17 | AN14. Begge metodene prises (review RIB og entreprenør). Detalj K-305. |
| – understøping av sydveggen, betong | m³ | ca. 20 | 17 × 0,6 × ca. 2,0, fra foten (ca. +2,35, AN83) ned til +0,35, slik at den blir den første tanna (B15). Ned til bunn grop alene: ca. 15 m³. `beregninger/murfot_resultat.json` |
| – understøping av langveggene | m³ | ca. 18 (15–24), og ca. 3 til der tennene møter veggene | Ca. 15 m per vegg fra Fjordgata, opptil ca. 1,5 m høy, foten følger terrenget (AN82). 22 steder der tennene møter veggene, 0,5 × 0,6 × 0,5 m (B15). `beregninger/murfot_resultat.json` |
| Understøping av langveggene, i seksjoner over vann | m | ca. 30 (2 × ca. 15) | AN82. Det nærmeste ca. 4 m mot muren trenger ingen understøping. |
| Graving i seksjoner langs natursteinsmuren mot elva | m | 11,6 | Beregninger § 4 |
| Passive flomåpninger i veggene, og plugging av dem | stk | 4 | AN48 |

## G-03 Riving

| Post | Enhet | Mengde | Kilde |
|---|---|---|---|
| Eksisterende søylefundamenter som brytes ut, målt (akse 9–6) | stk / m³ betong | 20 stk., ca. 11,3 m³. Hele fundamentet ligger over bunn grop. | Kristians mål (K137), `beregninger/soyler_maal_resultat.json` (`volum_maalte_m3`) |
| Eksisterende søylefundamenter som brytes ned til under renseskiktet, ikke målt (langs murlinja og i E–G, og B-5) | stk / m³ betong | 15 stk., ca. 16 m³ (grovt anslag, plan og topp som akse 6) | AN79, `beregninger/soyler_maal_resultat.json` (`ikke_maalt_volum_over_bunn_grop_estimat_m3`) |
| Ubrukte søylefundamenter fra 1980 | stk | 0. De fire ligger under bunn grop og under tennene, og blir liggende (AN80). Ligger et av dem i en tann eller heisgruben, brytes det ned lokalt. | Kristians mål (K137), AN80 |
| Betongrester | m³ | ca. 2 | E-post 23.11 (betonghaug fjernet). Rest antatt. |
| Oppmurt sirkulær brønn eller kum (dokumenteres først) | stk | 1 | E-post 27.10 og 29.10 |

## P-01 Bunnplate med XPS og tenner

| Post | Enhet | B (0,70 m) | A (0,45 m) | Formel / kilde | ISY | Avvik |
|---|---|---|---|---|---|---|
| Bunnplate B45 M40 Cl 0,10 (lavvarme) | m³ | 243 | 156 | 347,4 × t | 115 (05.14) | ISY tilsvarer 255 m² med 0,45 m. Plata er 347 m², og B er 0,70 m tykk (AN45). |
| Armering bunnplate | kg | 48 600 | 31 300 | × 200 kg/m³ (AN40) | 17 250 (05.10) | Større volum og mer rissarmering |
| Kantforskaling av plata | m | 81 | 81 | Omkrets | – | – |
| XPS 500, 50 mm, under plata, uten PE-folie, skjøtene tapet | m² | 253 | 347 | B: plateareal minus tennene, 347 − 11 × 17,05 × 0,5 (AN49, `notat_xps.md`, `notat_glidning.md`, 2026-12-06). A: plateareal. | 350 (03.10) | Tennene i B er ikke isolert |
| Radon- og fuktsperre | m² | – (reserve 388) | 388 | 347,4 + 81 × 0,5 oppbrett. I B ikke under plata, fordi den ville vært et glidesjikt. Det søkes dispensasjon (B14). Prises som reserve. | 350 (05.19) | – |
| Tenner mot glidning, betong, 11 × 17,05 × 0,5 × 0,65 (fra underkant plate +1,00 til +0,35, tann A) | m³ | 61 | – | `notat_glidning.md`, AN73. Alternativ B: 76 m³. Støpt rett mot jorda. | – | Bare i B |
| Armering i tennene | kg | 12 200 | – | × 200 kg/m³ (AN40) | – | – |
| Kantisolasjon XPS mot plata | m² | 57 | 36 | 81 × plate | 30 (05.27) | – |
| Overflate gulv (stålglatting og syrevask) | m² | 347 | 347 | Plateareal | 115 (05.25) | ISY-arealet passer ikke med plata |
| Heisgrube, vegger 250 mm og bunn | m³ | ca. 6 | ca. 7 | B: 10,2 × 0,5 × 0,25 + 6,5 × 0,70. A: 10,2 × 1,2 × 0,25 + 6,5 × 0,45. | – | Ikke i ISY (D11) |
| Forskaling av heisgruben | m² | ca. 10 | ca. 25 | | – | – |

## F-01 Søylefundamenter (bare alternativ A) og søylegjennomføringer

| Post | Enhet | B | A | Formel / kilde | ISY |
|---|---|---|---|---|---|
| Punktfundamenter B45, 0,40 m | m³ | – | 40 (ISY), nødvendig 58–95 | 25 × b² × 0,40 (beregninger § 2) | 40 (05.1 og 05.15) |
| Armering fundamenter | kg | – | 8 000–19 000 | × 200 kg/m³ | 6 000 (05.11) |
| XPS under fundamenter | m² | – | 100–240 | 25 × b² | 3 000 × 3 000 mm (05.29) |
| Søylegjennomføringer med svellering (innerste rad er stål) | stk | 25 | 25 | ISY 05.8, statusmøte 13 post 04 | 25 |

ISY 05.15 «AUV-fundamenter, søndre del av kjeller, innenfor den eksisterende natursteinsmuren» (40 m³) er betongen til de samme punktfundamentene. Den er derfor tatt med her og ikke i F-02. I B faller 05.1, 05.11, 05.15 og 05.29 bort.

## F-02 Fundamenter mot kanalen

| Post | Enhet | Mengde | Kilde |
|---|---|---|---|
Revidert 2026-12-10: vangene og punktfundamentene bindes sammen med en armert plate i landkaret i stedet for å utvides (`notat_fundamenter_kanal.md`, AN86). ISY har 20 m³ AUV-betong (05.18) og 20 stk forskaling i vann 1,0 × 1,0 × 0,5 m (05.24).

| Post | Enhet | Mengde | Formel / kilde | ISY |
|---|---|---|---|---|
| Fjerning av løst slam mellom vangene før støp | m² | 132 | Plateareal, `beregninger/fundamenter_kanal_resultat.json` | – |
| Graving under vann for kantbjelken mot kanalen | m³ | 4,3 | 17,4 × 0,5 × 0,5. Innenfor de 10 m³ i G-01 | 03.3: 10 |
| Betong som tåler å settes under vann, plate 0,3 m | m³ | 39,7 | 132,3 m² × 0,3 | 05.18: 20 (alt) |
| Betong som tåler å settes under vann, kantbjelke 0,5 × 0,5 m | m³ | 4,3 | 17,4 × 0,5 × 0,5 | |
| Armering, Ø12 c250 i to lag og begge retninger | kg | ca. 1 900 | 132 m² × 16 m/m² × 0,888 kg/m | – |
| Innboret og innlimt armering i vangene, Ø12 c250 langs begge sider | stk | ca. 310 | 2 × 38,2 m / 0,25 (vangene fra muren til kanalkanten) | – |
| Forskaling, kant mot kanalen og langs langveggene | m² | ca. 20 | 17,4 × (0,3 + 0,5) + 2 × 10,6 × 0,3 | 05.24: 20 stk |
| Reparasjon av eksponert armering ytterst i vangene mot elva | stk | 4 | Én per vange (K69) | – |

## V-01 Yttervegg mot natursteinsmur og mot Fjordgata (ensidig)

| Post | Enhet | B | A | Formel / kilde | ISY |
|---|---|---|---|---|---|
| Ensidig forskaling mot mur (elv + langvegger) | m² | 65 | 65 | (11,6 + 42,5) × 1,20 | – |
| Ensidig forskaling mot jord eller avstivning, sydveggen | m² | 48 | 48 | 17,05 × 2,80 | – |
| **Sum ensidig forskaling** | m² | **113** | **113** | | 110 (05.2) |
| Tapt bakforskaling med XPS-glidesjikt mot muren, fra renseskiktet (+0,85) til murtoppen | m² | 111 | 111 | 54,1 × 2,05 (K-300) | 110 (05.27) |
| Tetting av hulrom i tørrmuren før støp | m² | 65 | 65 | Som over | – |
| Betong B45, 300 mm | m³ | 34 | 34 | areal × 0,30 | (del av 52 i 05.16) |
| Steng mot toppen av muren | m | 54 | 54 | 11,6 + 42,5 | 65 (05.4) |

ISY 05.2 oppgir «ca. 1,7m». Det er regnet fra underkant plate (+1,25) til murtoppen. Her er forskalingen regnet fra overkant plate, fordi plata har egen kantforskaling.

## V-02 Yttervegg over muren og frie vegger (tosidig)

| Post | Enhet | B | A | Formel / kilde | ISY |
|---|---|---|---|---|---|
| Vegg over muren, +2,90 til +4,50 | m² vegg | 87 | 87 | 54,1 × 1,60 | 95 (05.3) |
| Frie vegger rundt utvidelsen i E–G | m² vegg | 27 | 27 | 9,7 × 2,80 | – |
| **Sum tosidig** (forskaling på begge sider) | m² vegg | **114** | **114** | | 95 |
| Vanntette forskalingsstag | m² vegg | 114 | 114 | | – |
| Betong B45, 250 mm | m³ | 29 | 29 | areal × 0,25 | (del av 52 i 05.16) |
| **Armering yttervegger** (V-01 + V-02) | kg | 12 600 | 12 600 | (34 + 29) × 200 kg/m³ (AN40) | 205 m² (05.13, feil enhet, B8) |

V-01 og V-02 gir 63 m³ i B, mot 52 m³ i ISY 05.16.

## V-03 Delevegger

Lengdene er lest av E-16 (vektor-PDF, 14.08.2026). Med er de svarte veggene på 0,20 m inne i kjelleren. Lagercellene er tegnet med grå lettvegger og er ikke med (AN53).

| Vegg | Lengde | Kilde |
|---|---|---|
| Endevegger på lagerblokkene ved v ≈ 2 (B–C, C–D, E–F) | 9,4 m | E-16 |
| Endevegger på lagerblokkene ved v ≈ 17,6 (C–D, E–F) | 6,4 m | E-16 |
| Langsgående vegg i akse C (v 4,4–19,3, med åpninger) | 13,8 m | E-16 |
| Vegg i akse B (v 5,4–12,8) | 5,8 m | E-16 |
| Tverrvegg ved gang og trapp mot Fjordgata (v ≈ 4,3, A–C) | 4,7 m | E-16 |
| Tverrvegger ved heisen (v ≈ 12,1 og 12,9) | 7,0 m | E-16 |
| Sjakt i akse E–G (v 21,6–23,9) | 3,4 m | E-16 |
| **Sum** | **50,5 m** | |

| Post | Enhet | Mengde | Formel / kilde | ISY |
|---|---|---|---|---|
| Delevegger, 250 mm, tosidig forskaling | m² vegg | 141 | 50,5 × 2,80 (overkant plate til +4,50) | 90 (05.9) + 9 m³ (05.17, ca. 36 m²) = ca. 126 m² |
| Betong (samme resept som plata, B5) | m³ | 35 | 141 × 0,25 | ca. 31 (22,5 + 9) |
| Armering delevegger | kg | ca. 7 000 | 35 × 200 kg/m³ (AN40) | 90 m² (05.12, feil enhet, B8) |
| Syrevask av vegger | m² | ca. 510 | Yttervegger 81 × 2,80 + delevegger 2 × 141 | 295 (05.26) |

Avviket mot ISY er lite (ca. 12 %). Veggene er tegnet med 0,20 m i E-16 og 0,25 m i ISY. Grunnlaget bruker 0,25 m.

## V-04 Trappegang mot nordøst

Trapperommet er lest av E-16: u 12,09–17,35 og v 24,12–29,40, altså 5,26 × 5,28 = 27,8 m². E-16 oppgir «Trapp 28,2 m²». Rommet ligger utenfor natursteinsmuren og har dør inn til kjelleren i veggen ved v ≈ 24 (u 13,7–14,6). Rommet mot akse 1 (v 29,4–31,9) ligger utenfor karet (AN55).

| Post | Enhet | Mengde | Formel / kilde |
|---|---|---|---|
| Plate 0,70 m, en del av karet (AN54) | m³ | 19,5 | 27,8 × 0,70 |
| Utstøping og fylling under plata (terreng ca. +0,3, bunn +0,85) | m³ | ca. 15 | 27,8 × 0,55 (AN56) |
| Vanntette vegger, tosidig, 250 mm (vest, nord og øst) | m² vegg | 44 | (5,28 + 5,26 + 5,28) × 2,80 |
| Betong vegger | m³ | 11 | 44 × 0,25 |
| Armering plate og vegger | kg | ca. 6 100 | 30,5 × 200 kg/m³ |
| Skjøt mellom plate og vegg og vertikale skjøter (injeksjonsslange) | m | ca. 24 | 15,8 + 3 × 2,8 |
| Trapp i betong eller stål fra +1,70 til 1. etasje | RS | 1 | E-16, A9 |

Mengdene er ikke med i platearealet (347,4 m²) eller i P-01. Samlet kar med trappegang er 375 m².

## T-01 Fuger, svelleprofil og gjennomføringer

| Post | Enhet | Mengde | Formel / kilde | ISY |
|---|---|---|---|---|
| Skjøt mellom plate og vegg (svelleprofil, fugeblikk, injeksjonsslange) | m | 81 | Omkrets | 65 (05.6, 05.7) |
| Fylling av spalten mellom vegg og dekke (støpehull eller injeksjonsstusser, ekspanderende mørtel) | m | 81 | Omkrets (K-300) | – |
| Vertikale støpeskjøter i veggene | m | 28 | 10 × 2,8 (AN41) | – |
| Skjøter i heisgruben | m | 10 | | – |
| **Sum injeksjonsslange** | m | **119** | Veggene støpes i én høyde, uten skjøt ved +2,90 (review 2026-12-03) | – |
| Søylegjennomføringer | stk | 25 | F-01 | 25 (05.8) |
| Rørgjennomføringer i karet | stk | 5 | R-01 (4) og E-01 (1). Over +3,20 der det går, ellers trykktette mansjetter. | – |

## K-01 Katodisk beskyttelse

| Post | Enhet | Mengde | Kilde |
|---|---|---|---|
| Offeranoder, gulv og vegger | RS | 1 | ISY 40.2 |

## R-01 Rør, sluk, tilbakeslag, lensepumpe og fjernvarme

| Post | Enhet | Mengde | Kilde |
|---|---|---|---|
| Sluk med tilbakeslagsventil | stk | 3 | AN42 |
| Pumpekum med lensepumpe | stk | 1 | Statusmøte 24.11 |
| Gjennomføring for avløp 125 mm | stk | 1 | VA-notat (K40) |
| Gjennomføring for vann og sprinkler | stk | 2 | VA-notat og kart 1994 (K40, K44) |
| Gjennomføring for fjernvarme | stk | 1 | Statusmøte 24.11 |
| Påvisning og eventuell omlegging av sprinklerledningen (UK +1,28) | RS | 1 | K44, C1 |

## E-01 El

| Post | Enhet | Mengde | Kilde |
|---|---|---|---|
| Vanntett gjennomføring for el-inntak | stk | 1 | El-notat (K41, C3) |
| Fundamentjord i bunnplata | RS | 1 | AN43 |
| Strøm og alarm til lensepumpe og sluk | RS | 1 | Statusmøte 24.11 |

## N-01 Natursteinsmur, tømmerkasse og bolverk

| Post | Enhet | Mengde | Kilde |
|---|---|---|---|
| Demontering eller senking av muren i akse E–G | m | 5,3 | E-16, notat om natursteinsmuren |
| Gjenoppbygging eller avslutning av muren | m | 5,3 | Vedlegg om natursteinsmur 01.05.2026 |
| Tømmer kappet til stolper (2,60 + 0,20 m) for ytre stolperekker | stk | etter oppmåling | E-post 07.11 og 08.11 |
