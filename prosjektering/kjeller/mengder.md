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
| Vegg mot Fjordgata (sydvegg) | 17,05 m | AN13 |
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
| Transport av masser fra kjelleren til container (transportbånd, eller dumper og rampe) | m³ løs | B 644, A 548 | G-01 |
| Stasjonær betongpumpe med rørledning 30–50 m, to pumper ved plata | dager | 1 (plate, 10–12 t) + 4–6 (vegger) | Bompumpe når ikke inn under dekket. 20–25 m³/t (AN31). |
| Betong levert | billass à 7,5 m³ | B ca. 73, A ca. 57 | Plate, renseskikt, tenner, yttervegger, delevegger, trapperom, F-02 og understøping (ca. 546 m³ i B, med tennene 77 m³). Tennene og understøpingen 0,25 m dypere 2026-12-20 (før ca. 519 m³). Trapperommet ca. 16 m³ mindre 2026-12-19 (V-04: lett kasse med XPS, ca. 29 m³ betong i stedet for 45,5). F-02 økt fra 20 til 44 m³ 2026-12-10, til ca. 59 m³ 2026-12-19 (kantbjelken 1,0 m dyp og kantsonen 0,4 m), og tilbake til ca. 48 m³ 2026-12-20 (kantsonen fjernet, peler i stedet). Ti tenner og mer lokal understøping av langveggene 2026-12-19 (før ca. 535 m³). Deleveggene ca. 2 m³ mer 2026-12-19 (veggen mellom heis og trapp). |
| Lensing: pumper 30–50 l/s, sedimentering og påslipp | uker | etter framdrift | Beregninger § 5, G9 |
| Vintertiltak (tildekking, varme) | RS | 1 | Hvis støp etter oktober |
| Kontroll: utførelsesklasse 3, uavhengig kontroll, tetthetskontroll av karet | RS | 1 | RIB |
| Setnings- og vibrasjonsmåling hos naboene | punkter | 8 | AN39 |

## G-01 Graving og masser

| Post | Enhet | B | A | Formel / kilde | ISY | Avvik forklart |
|---|---|---|---|---|---|---|
| Graving til bunn grop (+0,85 / +1,10), fra terreng før høsten 2026 | m³ fast | 447 | 368 | `graveplan_resultat.json`, E-23 (AN2, AN5). Med E-25: B 499. | 130 (03.1) | ISY har trolig regnet fra et nivå under det gamle gulvet (`notat_gravedybde_koter.md` § 5) |
| Graving for punktfundamenter, 25 × 2,0 × 2,0 × 0,40 | m³ fast | – | 40 | AN9. Beregningen krever 2,4–3,1 m bredde, som gir 58–95 m³. | – | Bare i A |
| Graving for tenner mot glidning, 10 × 17,05 × 0,5 × 0,75 (tann A, rektangulær, bunn +0,10) | m³ fast | 64 | – | `notat_glidning.md`, tannform A (byggherren 2026-12-06). Ti tenner fra 2026-12-19, 0,75 m dype fra 2026-12-20 (før 43 m³): understøpingen av sydveggen til +0,10 er den første nøkkelen (B15, `graveplan_resultat.json`). Alternativ B (sagtann, bunn 0,3 m, 1:1): ca. 86 m³. | – | Bare i B |
| Graving for heisgrube | m³ fast | 3 | 8 | 2,7 × 2,4 × 0,5 (B, lav grube) eller × 1,2 (A) (AN10) | – | – |
| Graving under vann utenfor muren (fundamenter mot kanalen) | m³ fast | 22 | 22 | Kantbjelken 8,7 og plastringen 13,1 (F-02). Revidert 2026-12-19 (før 10 etter ISY 03.3, S20) | 10 | Kantbjelken er 1,0 m dyp, og slammet graves ut under plastringen (`notat_fundamenter_kanal.md`, «Kantbjelken og plastringen») |
| **Sum graveomfang** | m³ fast | **536** | **438** | Revidert 2026-12-19: ti tenner (før 507), og 22 m³ under vann ved kanalen (før 10). Tennene 0,75 m dype 2026-12-20 (+21 m³, før 515). | 140 | |
| – herav gravd ut høsten 2026, ligger i dunge i kjelleren (estimat) | m³ fast | ca. 200 | ca. 200 | AN22 (spenn 150–235) | – | Må flyttes på nytt og kjøres bort |
| – herav gjenstår å grave | m³ fast | ca. 315 | ca. 238 | Revidert 2026-12-19 | | |
| Transport og deponi av hele graveomfanget (dungen også) | m³ løs | 644 | 548 | × 1,25 (AN17). Revidert 2026-12-19 | 140 m³ (03.5) | – |
| | tonn | 930–1 030 | 790–880 | × 1,8–2,0 t/m³ (AN17). Revidert 2026-12-19 | 200 (03.6) | – |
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
| Sikring av sydveggen mot Fjordgata: understøping i seksjoner på 1,0 m, én av fire om gangen, med forbauet jordvegg og berm til plata er støpt | m | 17 | AN83 (fot ca. +2,35). Det er tørrmuren av skifer som sikres (K139). Spunt prises ikke (`notat_natursteinsmur.md`, avsnittet «Understøpingen av sydveggen og langveggene»). Detalj K-305. |
| – understøping av sydveggen, betong | m³ | ca. 23 (21,5–24,6) | 17,05 × 0,6 × ca. 2,25, fra foten (ca. +2,35, AN83) ned til +0,10, slik at den blir den første nøkkelen mot glidning (B15, valgt 2026-12-19, til +0,10 fra 2026-12-20, før ca. 20 m³). Varig konstruksjon: uarmert B45 M40, XS3, som karet. Ned til bunn grop alene: ca. 15 m³ (14–17). Er muren tykkere enn 0,6 m (A10, AN87), blir understøpingen like bred: ca. 46 m³ med 1,2 m. `beregninger/understoping_resultat.json` |
| – understøping av langveggene | m³ | ca. 18 (15–24), og ca. 8 (8–9) der tennene møter veggene | Ca. 15 m per vegg fra Fjordgata, opptil ca. 1,5 m høy, foten følger terrenget (AN82), 0,6 m bred. Der tennene møter veggene, understøpes én seksjon (1,0 m) ned til +0,10, på 20 steder (B15, `understoping_resultat.json`, `tenner_ved_veggene`). Er murene 1,2 m tykke (AN88), dobles volumet. `beregninger/murfot_resultat.json` |
| Understøping av langveggene, i seksjoner over vann, én av tre om gangen | m | ca. 30 (2 × ca. 15) | AN82. Det nærmeste ca. 4 m mot muren trenger ingen understøping. |
| Forbauing av jordveggen i seksjonene (planker eller stålplater, stemplet mot arbeidsgropa, blir stående) | m² | ca. 83 | Sydveggen 17,05 × 2,25 = 38, langveggene ca. 31 og ved tennene ca. 14. Inntil ca. 112 kN per seksjon under sydveggen. `beregninger/understoping_resultat.json` (`jordvegg_i_aapen_seksjon`) |
| Opsjon: én av fem i stedet for én av fire (sydveggen) og én av tre (langveggene), med seksjoner på 0,8 m når en utløsende verdi nås | RS | 1 | Observasjonsmetoden (`notat_natursteinsmur.md`, avsnittet «Seksjonene»). En runde mer under sydveggen og to under langveggene. |
| Berm langs sydveggen og langveggene, graves bort i lengder på ca. 2,1 m (sydveggen, én av fem) og ca. 1,4 m (langveggene, én av fem, først) før platestripene støpes | m³ | ca. 131 (sydveggen ca. 93 med 20 kPa i byggefasen, langveggene 2 × ca. 19 (18–29)), opptil ca. 151 | Ikke ekstra graving: massene er med i gravevolumet, men graves i korte lengder for hånd eller med liten maskin. `beregninger/understoping_resultat.json` (`berm_anbefalt`) |
| Støpeskjøt i plata langs og på tvers av stripene ved bermene | m | ca. 122 | Ført under T-01 (svelleprofil, fugeblikk og injeksjonsslange). |
| Stivere ved foten av understøpingen i fasen der bermen tas bort, støpes inn i platestripene | stk | sydveggen 17 (CHS 139,7 × 8, S355, ca. 5,55 m), langveggene ca. 16 (2 × ca. 8, fra Fjordgata til ca. v 8, ca. 3 m) | Én per meter vegg. Sydveggen 102–123 kN per stiver, utnyttelse ≤ 0,32. Langveggene inntil ca. 39 kN. Ca. 3,7 t stål. `beregninger/understoping_resultat.json` (`bermfase_sydvegg`, `langvegger_holdt_i_toppen`) |
| Midlertidige skråstivere fra plata til sydveggen, hvis etasjeskillet ikke kan holde toppen | stk | ca. 9 (c/c ca. 2 m) | AN87. Opptil ca. 62 kN/m horisontalt (dimensjonerende) i bermfasen, med jordtrykk i hvile. Plata tar dem med utnyttelse høyst 0,81. Står til V-01 har fått styrke. |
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
| XPS 500, 50 mm, under plata, uten PE-folie, skjøtene tapet | m² | 262 | 347 | B: plateareal minus tennene, 347 − 10 × 17,05 × 0,5 (AN49, `notat_xps.md`, `notat_glidning.md`, revidert 2026-12-19: den første nøkkelen er understøpingen, som ligger utenfor plata; før 253). A: plateareal. | 350 (03.10) | Tennene i B er ikke isolert |
| Radon- og fuktsperre | m² | – (reserve 388) | 388 | 347,4 + 81 × 0,5 oppbrett. I B ikke under plata, fordi den ville vært et glidesjikt. Det søkes dispensasjon (B14). Prises som reserve. | 350 (05.19) | – |
| Tenner mot glidning, betong, 10 × 17,05 × 0,5 × 0,9 (fra underkant plate +1,00 til +0,10, tann A) | m³ | 77 | – | `notat_glidning.md`, avsnittet «Tennene ved veggene» (2026-12-19, 0,75 m dype fra 2026-12-20, før 55 m³): understøpingen av sydveggen er den første nøkkelen og står under G-02. Langs sydveggen fylles grøftene i tidevannsvinduet og plata støpes etterpå. Alternativ B: ca. 115 m³. Støpt rett mot jorda. | – | Bare i B |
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
Revidert 2026-12-10: vangene og punktfundamentene bindes sammen med en armert plate i landkaret i stedet for å utvides (`notat_fundamenter_kanal.md`, AN86). ISY har 20 m³ AUV-betong (05.18) og 20 stk forskaling i vann 1,0 × 1,0 × 0,5 m (05.24). Revidert 2026-12-19 og 2026-12-20: kantbjelken er 1,0 m dyp, plastringen foran kantbjelken og 60 peler under plata de siste 4 m er lagt inn, og kantsonen fra 2026-12-19 er fjernet, etter stabiliteten ved kanalkanten (`notat_fundamenter_kanal.md`, «Kantbjelken og plastringen»). Graving under vann blir ca. 22 m³, mot 10 m³ i ISY 03.3.

| Post | Enhet | Mengde | Formel / kilde | ISY |
|---|---|---|---|---|
| Fjerning av løst slam mellom vangene før støp | m² | 132 | Plateareal, `beregninger/fundamenter_kanal_resultat.json` | – |
| Graving under vann for kantbjelken mot kanalen | m³ | 8,7 | 17,4 × 0,5 × 1,0 (revidert 2026-12-19, før 0,5 m dyp og 4,3 m³) | 03.3: 10 (sammen med plastringen) |
| Graving under vann for plastringen: slammet foran kantbjelken graves ut | m³ | 13,1 | 17,4 × 1,5 × 0,5 (lagt til 2026-12-19) | 03.3 |
| Plastring med sprengstein, 1,5 m ut og 0,5 m tykk, i flukt med dagens bunn | m³ | 13,1 | 17,4 × 1,5 × 0,5 (AN91) | – |
| Filterlag (fiberduk eller filtergrus) under plastringen | m² | ca. 27 | 17,4 × 1,5 langs skråningen (fall ca. 0,3) | – |
| Betong som tåler å settes under vann, plate 0,3 m | m³ | 39,7 | 132,3 m² × 0,3 | 05.18: 20 (alt) |
| Betong som tåler å settes under vann, kantbjelke 0,5 × 1,0 m | m³ | 8,7 | 17,4 × 0,5 × 1,0, `beregninger/fundamenter_kanal_resultat.json` (revidert 2026-12-19, før 4,3) | |
| Armering, Ø12 c250 i to lag og begge retninger | kg | ca. 1 900 | 132 m² × 16 m/m² × 0,888 kg/m (kantsonen fra 2026-12-19 fjernet 2026-12-20) | – |
| Peler under plata de siste 4 m mot kanalen, stålrør Ø273×10, ca. 16,8 m, presset | stk | 60 | `beregninger/kantsone_resultat.json` (`peler`), overslag (AN120). Ca. 1 010 pelemeter med middels leire (bløt: 60 peler à ca. 22,8 m). Lagt til 2026-12-20 | – |
| Innstøping av pelehoder i plata | stk | 60 | Én per pel | – |
| Innboret og innlimt armering i vangene, Ø12 c250 langs begge sider | stk | ca. 310 | 2 × 38,2 m / 0,25 (vangene fra muren til kanalkanten) | – |
| Forskaling, kant mot kanalen og langs langveggene | m² | ca. 29 | 17,4 × (0,3 + 1,0) + 2 × 10,6 × 0,3 (revidert 2026-12-20, før ca. 20) | 05.24: 20 stk |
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

Lengdene er lest av E-16 (vektor-PDF, 14.08.2026). Med er de svarte veggene på 0,20 m inne i kjelleren. Lagercellene er tegnet med grå lettvegger og er ikke med (AN53). Lengden er den lange siden av hver vegg i `tegninger/tegninger_grunnlag.json`, og samme tall står i `beregninger/delevegger_resultat.json`. Veggen mellom heis og trapp manglet og er lagt til 2026-12-19. Før sto det 50,5 m og 141 m², med endene målt litt annerledes.

Alle veggene er betong i grunnlaget (`notat_fundamentering.md`, avsnittet «Deleveggene: bærende, avstivende eller ballast?», 2026-12-19):
- **Veggene rundt heisen** (9,1 m, 25,5 m²) bærer heissjakta.
- **De andre veggene** (43,5 m, 121,9 m², 762 kN) bærer ikke. Vekten trengs mot glidning, og de er merket som permanent ballast på K-100.
- **Endeveggene på lagerblokkene som lettvegger** er en opsjon (−44 m², −11 m³). Det er da ca. 128 kN margin igjen (`notat_fundamentering.md`, avsnittet «Alternativer og valg»).

| Vegg | Lengde | Kilde |
|---|---|---|
| Endevegger på lagerblokkene ved v ≈ 2 (B–C, C–D, E–F) | 9,4 m | E-16 |
| Endevegger på lagerblokkene ved v ≈ 17,6 (C–D, E–F) | 6,4 m | E-16 |
| Langsgående vegg i akse C (v 4,4–19,3, med åpninger) | 13,8 m | E-16 |
| Vegg i akse B (v 5,4–12,8) | 5,8 m | E-16 |
| Tverrvegg ved gang og trapp mot Fjordgata (v ≈ 4,3, A–C) | 4,4 m | E-16 |
| Tverrvegger ved heisen (v ≈ 12,1 og 12,9) | 7,0 m | E-16 |
| Tverrvegg mellom heis og trapp (v ≈ 9,6, u 2,85–5,44), lagt til 2026-12-19 | 2,6 m | E-16 |
| Sjakt i akse E–G (v 21,6–23,9) | 3,2 m | E-16 |
| **Sum** | **52,6 m** | `delevegger_resultat.json`: 52,64 m |

| Post | Enhet | Mengde | Formel / kilde | ISY |
|---|---|---|---|---|
| Delevegger, 250 mm, tosidig forskaling | m² vegg | 147 | 52,64 × 2,80 = 147,4 (overkant plate til +4,50) | 90 (05.9) + 9 m³ (05.17, ca. 36 m²) = ca. 126 m² |
| – herav endeveggene på lagerblokkene (prisopsjon: lettvegg) | m² vegg | 44 | 15,76 × 2,80 = 44,1 | – |
| Betong (samme resept som plata, B5) | m³ | 37 | 147,4 × 0,25 = 36,8 | ca. 31 (22,5 + 9) |
| Armering delevegger | kg | ca. 7 400 | 37 × 200 kg/m³ (AN40) | 90 m² (05.12, feil enhet, B8) |
| Syrevask av vegger | m² | ca. 520 | Yttervegger 81 × 2,80 + delevegger 2 × 147,4 | 295 (05.26) |

Avviket mot ISY er ca. 17 %. Veggene er tegnet med 0,20 m i E-16 og 0,25 m i ISY. Grunnlaget bruker 0,25 m.

**Egenvekt:** lastkjeden, oppdriften og glidningen regner med 147,4 m², det vil si 921 kN. Tallet står i `egenvekt_etter.json` og ble rettet og kjørt 2026-12-19 fra `delevegger_resultat.json`. Med gjeldende glidning (10,5 kPa trafikk, γQ 1,3, tennene til +0,10, revidert 2026-12-20) er FS 1,70 og FSd 1,08 ved +3,20, og ca. 404 kN kan fjernes før kravet brytes (`notat_glidning.md`, avsnittet «Tennene ved veggene»). Endeveggene som lettvegger (44 m², 276 kN) holder, med ca. 128 kN margin (`notat_fundamentering.md`, avsnittet «Alternativer og valg»).

## V-04 Trappegang mot nordøst

Trapperommet er lest av E-16: u 12,09–17,35 og v 24,12–29,40, altså 5,26 × 5,28 = 27,8 m². E-16 oppgir «Trapp 28,2 m²». Med veggene i vest, nord og øst er fotavtrykket u 11,84–17,60 og v 24,12–29,65, altså 5,76 × 5,53 = 31,9 m². Gulvet ligger på +1,70 fra kjellerdøra til toppen av den nedre trappa (v 27,44), og platået på +3,0 (S43). Rommet mot akse 1 (v 29,4–31,9) ligger utenfor karet, og karet er tett til +3,20 med flomskott eller flomdør i døra mellom platået og inngangsrommet (AN55, S44).

Løsningen er en lett kasse med bevegelsesfuge mot karet (revidert 2026-12-19, AN54, AN95, AN96, AN99, `notat_heis.md`, avsnittet «Trappegangen mot nordøst»). Mengdene er regnet i `beregninger/trappegang_resultat.json` (alternativet «A+B lettest», terreng +0,3).

| Post | Enhet | Mengde | Formel / kilde |
|---|---|---|---|
| Stag mot oppdrift: gjengestang M16 A4-70 i glidehylse gjennom XPS-en og karplata, limt 250 mm inn i vangene E og F (injeksjonsmørtel med ETA, vannfylt hull), med plate og mutter i lomme i overkant | stk | 12 | 6 per vange. Dimensjonerende kraft 162 kN ved +3,35, kapasitet 553 kN (NS-EN 1992-4, K172, AN96) |
| XPS 500 mellom plata i landkaret (ca. +0,6) og karplata (+1,40) | m³ | ca. 22 | 31,9 × 0,80 minus kanten og fortykningen. Terreng 0 / +0,6: ca. 30 / 13 m³ (AN56) |
| Betongkant rundt XPS-en, 0,15 m | m³ | 2,7 | 22,6 × 0,15 × 0,80 |
| Karplate 0,30 m, en del av karet | m³ | 9,6 | 31,9 × 0,30 |
| Fortykning av karplata til 0,50 m langs fugen, og pilastre 0,5 × 0,5 m ved fugen i vest- og østveggen | m³ | 1,9 | 0,20 × 1,0 × 5,76 + 2 × 0,25 × 0,5 × 2,80 (fugebåndet krever 500 mm, K168) |
| Vanntette vegger, tosidig, 250 mm (vest, nord og øst) | m² vegg | 46 | (5,53 + 5,26 + 5,53) × 2,80 |
| Betong vegger | m³ | 11,4 | 46 × 0,25 |
| Platået (+3,0): dekke 0,20 m og front 0,15 m mot det nedre gulvet | m³ | 2,8 | 5,26 × 1,96 × 0,20 + 4,01 × 1,30 × 0,15 |
| XPS 500 under platået | m³ | 10,6 | 5,26 × 1,96 × 1,10 minus fronten |
| Nedre trapp i betong på XPS: trinn, løp 0,15 m og sider 0,10 m | m³ | 0,8 | 7 opptrinn, 1,25 m bred (XPS ca. 0,7 m³) |
| Betong i alt | m³ | ca. 29 | Før 2026-12-19: 45,5 (plate 0,70 m og utstøping i betong) |
| Armering | kg | ca. 5 800 | 29 × 200 kg/m³ (AN40) |
| Bevegelsesfuge med klemt Omega-profil Sika Waterbar Omega Clamped Type OKB 41 eller tilsvarende, i vippeflens av rustfritt stål på begge sider, montert med 35 mm forhåndsforskyvning | m | ca. 10 | 5,76 i plata + 2 × 2,15 i veggene opp til +3,35. Bevegelsen er 84 mm uten og 60 mm med 35 mm forhåndsforskyvning (OKB 41 tåler 65 mm, K170, AN95, AN107, AN109, AN125). FM 500 holder ikke med pelene under nordenden |
| Bevegelsesfuge i veggene over +3,20, med fugemasse | m | ca. 2,6 | 2 × 1,30 |
| Fuge mellom toppen av veggene og dekket over, komprimerbar, 30 mm | m | ca. 16 | Kassen skal kunne sette seg uten å henge i dekket |
| Støpeskjøt mellom plate og vegg og vertikale skjøter (injeksjonsslange) | m | ca. 22 | 16,3 + 2 × 2,8 |
| Flomskott eller flomdør til +3,20 i døra mellom platået og inngangsrommet | stk | 1 | S44 |
| Gulvfugeprofil med glideplate over klemflensen ved døra, festet på karets side | m | ca. 1,5 | Døråpningen, AN95 |
| Terskel med skrå overgang ved døra til kjelleren, som tar ±20 mm og oppfyller tilgjengelighetskravene | stk | 1 | AN95 |
| Justerbart, oppforet gulv i trapperommet ved døra og på platået, justerbart minst ca. 60 mm | m² | ca. 8 | `notat_heis.md` (spranget ca. 54 mm etter ett år, helningen opptil 1/55) |
| Justering av gulvet ved døra når spranget nærmer seg ca. 15 mm, hyppighet etter målt cv | RS | 1 | AN99 (driftspost) |
| Komprimerbar, glidende fuge mellom toppen av veggene i trapperommet og dekket, minst ca. 70 mm | m | ca. 20 | `notat_heis.md` (vannrett bevegelse opptil ca. 60 mm i toppen) |
| Øvre trapp i betong eller stål fra platået (+3,0) til 1. etasje | RS | 1 | E-16 |
| Pigging av vangene E og F i utvidelsen i E–G til +0,75 (0,1 m under renseskiktet) | m³ | 1,1–1,5 | `trappegang_resultat.json` (`vanger`), IFC ±0,1 m. Vange E ca. 0,9–1,1, vange F ca. 0,3–0,5 |
| Kjerneprøver av vangene E og F under trapperommet (trykkfasthet, minst C20/25) | stk | 2–4 | Før stagene settes (AN110) |

Mengdene er ikke med i platearealet (347,4 m²) eller i P-01, bortsett fra piggingen i utvidelsen. Samlet kar med trappegang er ca. 379 m² (fotavtrykket 31,9 m² med veggene).

## T-01 Fuger, svelleprofil og gjennomføringer

| Post | Enhet | Mengde | Formel / kilde | ISY |
|---|---|---|---|---|
| Skjøt mellom plate og vegg (svelleprofil, fugeblikk, injeksjonsslange) | m | 81 | Omkrets | 65 (05.6, 05.7) |
| Fylling av spalten mellom vegg og dekke (støpehull eller injeksjonsstusser, ekspanderende mørtel) | m | 81 | Omkrets (K-300) | – |
| Vertikale støpeskjøter i veggene | m | 28 | 10 × 2,8 (AN41) | – |
| Skjøter i heisgruben | m | 10 | | – |
| Støpeskjøter i plata der bermene graves bort (2026-12-19, regnet om 2026-12-20) | m | ca. 122 | Langs stripene: stripa foran sydveggen mot den midterste plata 17,05, stripene langs langveggene 2 × 11 (v ca. 6–17) og mot stripa foran sydveggen 2 × 2,75, til sammen 44,6. På tvers, mellom lengdene: sydveggen 8 lengder på 2,1 m, med hjørnene, gir 7 × 5,55 = 38,9 uansett hvor mange som tas om gangen. Langveggene 8 lengder på 1,4 m per vegg gir 2 × 7 × 2,75 = 38,5. Skjøten mellom tennene og plata langs sydveggen er en vanlig støpeskjøt med armering og er ikke med. G-02, `notat_natursteinsmur.md` (avsnittet «Fasen der bermen tas bort»). | – |
| **Sum injeksjonsslange** | m | **ca. 241** | Veggene støpes i én høyde, uten skjøt ved +2,90 (review 2026-12-03). 119 m før skjøtene ved bermene. | – |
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
