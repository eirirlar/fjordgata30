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
| Transport av masser fra kjelleren til container (transportbånd, eller dumper og rampe) | m³ løs | B 670, A 548 | G-01 |
| Stasjonær betongpumpe med rørledning 30–50 m, én pumpe (plata støpes i felt på 24–64 m³ i stedet for én støp på ca. 243 m³ med to pumper og to betongverk, G-02) | dager | 5 felt à 1–3 t (plate) + 4–6 (vegger) | Bompumpe når ikke inn under dekket. 20–25 m³/t (AN31). |
| Betong levert | billass à 7,5 m³ | B ca. 73, A ca. 57 | Plate, renseskikt, tenner, yttervegger, delevegger, trapperom, F-02 og understøping (ca. 546 m³ i B, med tennene 77 m³). Tennene og understøpingen 0,25 m dypere 2026-12-20 (før ca. 519 m³). Trapperommet ca. 16 m³ mindre 2026-12-19 (V-04: lett kasse med XPS, ca. 29 m³ betong i stedet for 45,5). F-02 økt fra 20 til 44 m³ 2026-12-10, til ca. 59 m³ 2026-12-19 (kantbjelken 1,0 m dyp og kantsonen 0,4 m), og tilbake til ca. 48 m³ 2026-12-20 (kantsonen fjernet, peler i stedet). Betongen i pelehodene (ca. 10 m³, 2026-12-20) er ikke med i tallene og gir ca. 1–2 billass til. Ti tenner og mer lokal understøping av langveggene 2026-12-19 (før ca. 535 m³). Deleveggene ca. 2 m³ mer 2026-12-19 (veggen mellom heis og trapp). |
| Lensing: pumper med fast øvre rate 15 l/s, pumpesump og fiberduk | uker | 6–10 (AN161) | Beregninger § 5, A-01 |
| Sedimentering, to containere i serie eller ett basseng, til sammen minst ca. 27 m² overflate | stk | 2 | A-01, `grunnbrudd_nabo.json` (`c_lensevann`), AN162 |
| Filtersekk eller fiberdukfilter på utløpet | uker | 6–10 | A-01 |
| Slange over muren til kanalen med utløp i vannet og erosjonssikring | RS | 1 | A-01 |
| Turbiditetsmåler på utløpet | uker | 6–10 | A-01 |
| pH-måler og CO₂-dosering på utløpet, fra første støp til ca. to uker etter siste støp | uker | ca. 6–10 | A-01 |
| Vannprøver fra prøvehullet ved flo (suspendert stoff, turbiditet, PAH, olje, tungmetaller, pH, klorid) | stk | 2 | A-01 |
| Opsjon: renseenhet (oljeutskiller og aktivt kull) hvis prøvene krever det | RS | 1 | A-01, AN163 |
| Opsjon: lamellseparator hvis turbiditeten overskrides | RS | 1 | A-01 |
| Slam fra sedimenteringen til godkjent mottak | m³ | etter mengde | A-01, G-01 |
| Vintertiltak (tildekking, varme) | RS | 1 | Hvis støp etter oktober |
| Kontroll: utførelsesklasse 3, uavhengig kontroll, tetthetskontroll av karet, med rissregistrering etter herding og ved springflo | RS | 1 | RIB |
| Setnings- og vibrasjonsmåling hos naboene | punkter | 8 | AN39 |
| Peilerør med logger i fyllet utenfor hver vegg (Fjordgata 32 ved heisgruben, Fjordgata 28, landkaret mot nord, sydveggen), med nullmåling gjennom minst én springflo–nippflo-syklus | stk | 4 | Beregninger § 5 |
| Referanserør ca. 40 m bort i bryggerekka (hvis en nabo tillater det) | stk | 1 | Beregninger § 5 |
| Fiberduk mot innsiden av murene og ca. 1 m ut langs foten | m² | ca. 81 m × (ca. 1,1 m opp + 1 m ut) ≈ 170 | Beregninger § 5, AN155 |
| Pukk som filterlag langs foten der renseskiktet ikke er støpt, minst 0,1 m | m³ | ca. 81 × 1 × 0,1 ≈ 8 | Beregninger § 5 |
| Pumpe og slange for fylling av gropa fra kanalen, ca. 30–50 l/s | RS | 1 | Beregninger § 5 |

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
| – herav gjenstår å grave | m³ fast | ca. 336 | ca. 238 | Revidert 2026-12-20 | | |
| Transport og deponi av hele graveomfanget (dungen også) | m³ løs | 670 | 548 | × 1,25 (AN17). Revidert 2026-12-20 (før 644) | 140 m³ (03.5) | – |
| | tonn | 965–1 072 | 790–880 | × 1,8–2,0 t/m³ (AN17). Revidert 2026-12-20 (før 930–1 030) | 200 (03.6) | – |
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
| Oppstempling av søylene felt for felt med bjelkepar under dragerne, jekking med lastcelle og ny fot på plata (35 søyler, felt B4, B3, B2, B1 og bermen) | stk søyler | 35 | G-02, `beregninger/oppstempling.json` |
| – stålbjelker S355, leie, levert i deler på høyst ca. 4,5 m med boltede endeplateskjøter dimensjonert for momentet der de står (bjelkelista under) | t | ca. 37 hvis hvert felt har egne, høyst ca. 22 i bruk samtidig (B3 og B2) | `bjelkeliste`, `staalvekt_t_per_felt`: B4 2,8, B3 11,0, B2 10,8, B1 4,4, bermen 8,2 |
| – stålstempler med skrujekk, minst ca. 200 kN (endestempler) og 400 kN (vippepunkter), med skråavstivere i to retninger, leie | stk | 10 per felt for B4 og B3, 5 per felt for B2, B1 og bermen, 8 for søyleåkene, ca. 4 for svillen i trappesonen og tilkomståpningen. Til sammen ca. 47 oppsett, høyst ca. 15 samtidig | G-02 |
| – innstøpte ankerstag for utkragede bjelker: gjengestang M24 8.8 med ankerplate 150 × 150 × 20 mm, skjøtehylse, plastkonus og svellering, støpt inn etter mal (20 i B4 for B2, 40 i B2 for B1 og bermen, ett reserveanker per bjelke medregnet) | stk | 60 | `forankring_og_plata`: høyst ca. 167 kN dimensjonerende per bjelkepar. Ingenting bores |
| – gjengestenger M24 8.8 over plata med mutter og tverrplate over bjelken, ca. 2,5 m, leie eller kjøp, flyttes med bjelkene | stk | ca. 12 (10 i bruk og 2 i reserve) | G-02, type K |
| – gjenstøping av konusene med svellende mørtel | stk | 60 | G-02, type K |
| – puter på urørt grunn, betong eller stål på treunderlag, 0,15 m, 0,8 × 0,8 til ca. 1,6 × 1,6 m (opptil 2,0 × 2,0 m ved lett fylling) | stk | 10 | `pute_sor`, felt B4 og B3 |
| – lastfordelingsplater 0,6 × 0,6 m på plata og toppen av tverrmuren | stk | ca. 25 | G-02 |
| – flatjekker eller hydrauliske jekker med lastcelle, én per søyle i feltet | stk | ca. 12 (det største feltet har 10 søyler) | G-02 |
| – søyleåk i utvidelsen, 2 × HEB 160, ca. 1,8 m | stk | 4 | `aak_i_utvidelsen` |
| – innfesting søyle mot drager (stålvinkler og bolter) før kapping | stk | 35 | G-02 |
| – oppsett, jekking, flytting og nedtaking av bjelkepar | stk oppsett | 25 (fem felt × fem søylerekker) | G-02 |
| – løfteutstyr: jekketårn eller løftebukker som står på plata eller puter, rulleplater | RS | 1 | G-02, «Adkomst, løft og flytting» |
| – forbauing av feltkantene, 0,75 m høy, dimensjonert for lasten fra putene | m² | ca. 40 | 3 kanter × 17,05 × 0,75, pluss hakken rundt F-8 |
| – sørkanten av B1 mot bermen: stendere HEB 160, ca. 2,1 m, presset ned til +0,05, c/c 1,4 m, blir stående i plata | stk | 14 (ca. 1,25 t) | `sorkant_B1`, `stender` |
| – sørkanten av B1: stivere CHS 88,9 × 5,0, ca. 1,75 m, på +1,15 mot kanten av B2, med lastfordelingsplate, blir stående i plata | stk | 14 (ca. 0,25 t) | `sorkant_B1`, `stiver` |
| – sørkanten av B1: planker 73 mm (C24) og stålklosser mot stenderne, tas ut når bermen graves | m² | ca. 22 | 17,05 × 1,3 (dimensjonert høyde, forventet ca. 0,75 m: ca. 13 m²) |
| – korte forbaute grøftelengder ved gamle fundamenter som fortsatt bærer (B-8 ved tann 5) | stk | ca. 4 | G-02, fase 4 punkt 5 |
| – forbauing og avstiving av grøftesiden mot plata med vippepunkter (tanna ved B3-kanten og tanna i B1, i lengder på høyst 1,5 m), og planker mot stenderne for tann 3 | m² | ca. 38 | 3 × 17,05 × 0,75. G-02, fase 4 punkt 5 og fase 5 |
| – forbauing av arbeidsgropa for understøpingen mot innsiden ved søylene i akse 9 og B- og F-rekka | m² | ca. 30 | Ca. 13 steder × ca. 1,5 × 1,5 m |
| – lastfordelingsplater med utsparing for fugeblikket der stiverne står mot B1 | stk | 17 | G-02, fase 5 |
| – høydemåling ved søyler, puter og dragere, daglig mens et felt står åpent, og avlesning av lastcellene | RS | 1 | G-02, «Overvåking og grenseverdier» |
| – arbeidstegning for rigg og rekkefølge (K-600): felt, bjelkepar, puter, vippepunkter, forankringer og lengdene i bermen | RS | 1 | G-02 |
| Utskifting av de to radene med støtter nærmest Fjordgata (lavere enn 2 m) | stk | etter oppmåling | E-post 14.11 |
| Utveksling av bjelkelaget ved tilkomståpningen (gulvåsen fjernet, nå stemplet med 2x6): stålbjelke på to stempler, dimensjoneres når åpningen er målt | stk | 1 | E-post 23.11, G-02 |
| Sikring av sydveggen mot Fjordgata: understøping i seksjoner på 1,0 m, én av fire om gangen, med forbauet jordvegg og berm til plata er støpt | m | 17 | AN83 (fot ca. +2,35). Det er tørrmuren av skifer som sikres (K139). Spunt prises ikke (`notat_natursteinsmur.md`, avsnittet «Understøpingen av sydveggen og langveggene»). Detalj K-305. |
| – understøping av sydveggen, betong | m³ | ca. 23 (21,5–24,6) | 17,05 × 0,6 × ca. 2,25, fra foten (ca. +2,35, AN83) ned til +0,10, slik at den blir den første nøkkelen mot glidning (B15, valgt 2026-12-19, til +0,10 fra 2026-12-20, før ca. 20 m³). Varig konstruksjon: uarmert B45 MF40, XS3, som karet. Ned til bunn grop alene: ca. 15 m³ (14–17). Er muren tykkere enn 0,6 m (A10, AN87), blir understøpingen like bred: ca. 46 m³ med 1,2 m. `beregninger/understoping_resultat.json` |
| – understøping av langveggene | m³ | ca. 18 (15–24), og ca. 8 (8–9) der tennene møter veggene | Ca. 15 m per vegg fra Fjordgata, opptil ca. 1,5 m høy, foten følger terrenget (AN82), 0,6 m bred. Der tennene møter veggene, understøpes én seksjon (1,0 m) ned til +0,10, på 20 steder (B15, `understoping_resultat.json`, `tenner_ved_veggene`). Er murene 1,2 m tykke (AN88), dobles volumet. `beregninger/murfot_resultat.json` |
| Understøping av langveggene, i seksjoner over vann, én av tre om gangen | m | ca. 30 (2 × ca. 15) | AN82. Det nærmeste ca. 4 m mot muren trenger ingen understøping. |
| Forbauing av jordveggen i seksjonene (planker eller stålplater, stemplet mot arbeidsgropa, blir stående) | m² | ca. 83 | Sydveggen 17,05 × 2,25 = 38, langveggene ca. 31 og ved tennene ca. 14. Inntil ca. 112 kN per seksjon under sydveggen. `beregninger/understoping_resultat.json` (`jordvegg_i_aapen_seksjon`) |
| Opsjon: én av fem i stedet for én av fire (sydveggen) og én av tre (langveggene), med seksjoner på 0,8 m når en utløsende verdi nås | RS | 1 | Observasjonsmetoden (`notat_natursteinsmur.md`, avsnittet «Seksjonene»). En runde mer under sydveggen og to under langveggene. |
| Berm langs sydveggen og langveggene, graves bort i lengder på ca. 2,1 m (sydveggen, én av fem) og ca. 1,4 m (langveggene, én av fem, først) før platestripene støpes | m³ | ca. 131 (sydveggen ca. 93 med 20 kPa i byggefasen, langveggene 2 × ca. 19 (18–29)), opptil ca. 151 | Ikke ekstra graving: massene er med i gravevolumet, men graves i korte lengder for hånd eller med liten maskin. `beregninger/understoping_resultat.json` (`berm_anbefalt`) |
| Støpeskjøt i plata langs og på tvers av stripene ved bermene | m | ca. 122 | Ført under T-01 (svelleprofil, fugeblikk og injeksjonsslange). |
| Støpeskjøter i plata mellom feltene B4/B3, B3/B2 og B2/B1 (2026-12-20) | m | ca. 51 | 3 × 17,05. G-02. Ført under T-01 (svelleprofil, fugeblikk og injeksjonsslange). |
| Stivere ved foten av understøpingen i fasen der bermen tas bort, støpes inn i platestripene | stk | sydveggen 17 (CHS 139,7 × 8, S355, ca. 5,55 m), langveggene ca. 16 (2 × ca. 8, fra Fjordgata til ca. v 8, ca. 3 m) | Én per meter vegg. Sydveggen 102–123 kN per stiver, utnyttelse ≤ 0,32. Langveggene inntil ca. 39 kN. Ca. 3,7 t stål. `beregninger/understoping_resultat.json` (`bermfase_sydvegg`, `langvegger_holdt_i_toppen`) |
| Midlertidige skråstivere fra plata til sydveggen, hvis etasjeskillet ikke kan holde toppen | stk | ca. 9 (c/c ca. 2 m) | AN87. Opptil ca. 62 kN/m horisontalt (dimensjonerende) i bermfasen, med jordtrykk i hvile. Plata tar dem med utnyttelse høyst 0,81. Står til V-01 har fått styrke. |
| Graving i seksjoner langs natursteinsmuren mot elva | m | 11,6 | Beregninger § 4 |
| Passive flomåpninger i veggene, og plugging av dem | stk | 4 | AN48 |

**Merknad:** ca. 450 kN per søyle er lasten i drift. I byggefasen er lasten høyst ca. 210 kN dimensjonerende per søyle.

**Bjelkelista** (`bjelkeliste`, bjelkepar per felt og søylerekke B–F, lengde og vekt per bjelke):

| Felt | B | C | D | E | F |
|---|---|---|---|---|---|
| B4 (to opplegg) | HEB 160, 7,8 m, 0,33 t | HEB 160, 5,0 m, 0,21 t | HEB 160, 4,9 m, 0,21 t | HEB 160, 5,0 m, 0,21 t | HEB 200, 7,2 m, 0,44 t |
| B3 (to opplegg) | HEB 300, 8,8 m, 1,03 t | HEB 340, 9,2 m, 1,24 t | HEB 340, 9,2 m, 1,23 t | HEB 320, 8,8 m, 1,12 t | HEB 280, 8,5 m, 0,88 t |
| B2 (utkraget) | HEB 340, 7,4 m, 0,99 t | HEB 400, 7,5 m, 1,16 t | HEB 450, 7,6 m, 1,30 t | HEB 360, 7,4 m, 1,05 t | HEB 320, 7,2 m, 0,91 t |
| B1 (utkraget) | HEB 200, 5,5 m, 0,34 t | HEB 260, 5,9 m, 0,55 t | HEB 260, 6,0 m, 0,56 t | HEB 260, 6,0 m, 0,56 t | HEB 160, 4,8 m, 0,21 t |
| Bermen (utkraget) | HEB 320, 7,0 m, 0,89 t | HEB 320, 6,7 m, 0,85 t | HEB 300, 6,7 m, 0,78 t | HEB 300, 6,9 m, 0,81 t | HEB 300, 6,7 m, 0,78 t |

Bjelkene fra B3 kan brukes om igjen i bermen og B1 der profilen er minst like stor og lengden passer. Det reduserer leien.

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
| Bunnplate B45 MF40 Cl 0,10 (lavvarme) | m³ | 243 | 156 | 347,4 × t | 115 (05.14) | ISY tilsvarer 255 m² med 0,45 m. Plata er 347 m², og B er 0,70 m tykk (AN45). |
| Armering bunnplate | kg | 48 600 | 31 300 | × 200 kg/m³ (AN40) | 17 250 (05.10) | Større volum og mer rissarmering |
| Kantforskaling av plata | m | 81 | 81 | Omkrets | – | – |
| XPS 500, 50 mm, under plata, uten PE-folie, skjøtene tapet | m² | 262 | 347 | B: plateareal minus tennene, 347 − 10 × 17,05 × 0,5 (AN49, `notat_xps.md`, `notat_glidning.md`, revidert 2026-12-19: den første nøkkelen er understøpingen, som ligger utenfor plata; før 253). A: plateareal. | 350 (03.10) | Tennene i B er ikke isolert |
| Radon- og fuktsperre | m² | – (reserve 388) | 388 | 347,4 + 81 × 0,5 oppbrett. I B ikke under plata, fordi den ville vært et glidesjikt. Karet er radonsperren (B14, beskrivelse/P-01_bunnplate.md, «Radon: alternativer og valg»). Prises som reserve: membran over plata, som utløses bare hvis kommunen ikke godtar karet som sperre. | 350 (05.19) | – |
| Tenner mot glidning, betong, 10 × 17,05 × 0,5 × 0,9 (fra underkant plate +1,00 til +0,10, tann A) | m³ | 77 | – | `notat_glidning.md`, avsnittet «Tennene ved veggene» (2026-12-19, 0,75 m dype fra 2026-12-20, før 55 m³): understøpingen av sydveggen er den første nøkkelen og står under G-02. Langs sydveggen fylles grøftene i tidevannsvinduet og plata støpes etterpå. Alternativ B: ca. 115 m³. Støpt rett mot jorda. | – | Bare i B |
| Armering i tennene | kg | 12 200 | – | × 200 kg/m³ (AN40) | – | – |
| Kantisolasjon XPS mot plata | m² | 19 | 12 | 26,9 × plate (sydveggen 17,05 og de frie veggene i E–G 9,7, revidert 2026-12-20). Langs muren (54,1 m) dekkes plateranden av den tapte bakforskalingen fra +0,85 i V-01, og 37,9 m² var talt to ganger. | 30 (05.27) | – |
| Overflate gulv (stålglatting og syrevask) | m² | 347 | 347 | Plateareal | 115 (05.25) | ISY-arealet passer ikke med plata |
| Heisgrube, vegger 250 mm og bunn | m³ | ca. 6 | ca. 7 | B: 10,2 × 0,5 × 0,25 + 6,5 × 0,70. A: 10,2 × 1,2 × 0,25 + 6,5 × 0,45. | – | Ikke i ISY (D11). Støpt i ett med plata (`notat_heis.md`, valg 2) |
| Forskaling av heisgruben | m² | ca. 10 | ca. 25 | | – | – |
| Pumpesump i heisgruben, 0,4 × 0,4 × 0,2 m, uten sluk | stk | 1 | 1 | AN152 | – | Ikke i ISY |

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
Revidert 2026-12-10: vangene og punktfundamentene bindes sammen med en armert plate i landkaret i stedet for å utvides (`notat_fundamenter_kanal.md`, AN86). ISY har 20 m³ AUV-betong (05.18) og 20 stk forskaling i vann 1,0 × 1,0 × 0,5 m (05.24). Revidert 2026-12-19 og 2026-12-20: kantbjelken er 1,0 m dyp, plastringen foran kantbjelken og 60 peler under plata er lagt inn (fra 2026-12-20 Ø406×12,5 til −22,5 under de siste 6,4 m, etter den globale stabiliteten, `notat_glidning.md`), og kantsonen fra 2026-12-19 er fjernet, etter stabiliteten ved kanalkanten (`notat_fundamenter_kanal.md`, «Kantbjelken og plastringen»). Graving under vann blir ca. 22 m³, mot 10 m³ i ISY 03.3.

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
| Peler under plata de siste 6,4 m mot kanalen, stålrør Ø406×12,5 S355, åpne, ca. 22,8 m til ca. −22,5, presset, i fire rader à 15 (betinget av trykksonderingen, `notat_glidning.md`) | stk | 60 | `beregninger/kantsone_resultat.json` (`peler`), overslag (AN120, AN128). Antallet styres av armeringen gjennom de dype glideflatene (`notat_glidning.md`). Revidert 2026-12-20 etter den globale stabiliteten, før 60 Ø273×10 à ca. 16,8 m | – |
| Pelemeter | m | ca. 1 370 | 60 × 22,8 (`kantsone_resultat.json`, `peler`, `pelemeter`) | – |
| Stål i pelene | t | ca. 166 | 1 368 m × 121,3 kg/m (før ca. 65 t) | – |
| Skjøter: full gjennomsveis med bakstykke, eller skrudde/boltede skjøter med dokumentert momentkapasitet, rør i lengder på 1–1,5 m | stk | ca. 840 | 60 × 14 (AN134). Sveising er varmt arbeid under vernet trebrygge (brannvakt) | – |
| Forboring gjennom fyllet til laggrensen før pressing | stk | 60 | Ca. 1–3,5 m per pel (AN192) | – |
| Utboring eller spyling av plugg i rørene, etter registrert plugghøyde | stk | ca. 30 (anslag, halvparten av pelene) | AN136 | – |
| Prøvepeler med registrert pressekraft og statisk prøvebelastning | stk | 2 | Av de 60 (AN193) | – |
| Ultralydkontroll av skjøtene | stk | ca. 170 | ca. 20 % av skjøtene, antatt | – |
| Mothold for nedpressing, minst 650 kN per pel (850 kN med fast leire): ramme forankret i plata og i nedpressede peler | rs | 1 | AN134 | – |
| Leddet pelehode: pelen 0,1 m inn i plata, toppen betongfylt 1,5 m, 4 Ø20 × ca. 1,9 m (1,5 m ned i pelen og 0,25 m opp i plata) | stk | 60 | Én per pel (AN133) | – |
| Betong i pelehodene | m³ | ca. 10 | 60 × 1,5 × π/4 × 0,381² | – |
| Armering i pelehodene, 4 Ø20 × 1,9 m | kg | ca. 1 120 | 60 × 4 × 1,9 × 2,47 kg/m | – |
| Innboret og innlimt armering i vangene, Ø12 c250 langs begge sider | stk | ca. 310 | 2 × 38,2 m / 0,25 (vangene fra muren til kanalkanten) | – |
| Forskaling, kant mot kanalen og langs langveggene | m² | ca. 29 | 17,4 × (0,3 + 1,0) + 2 × 10,6 × 0,3 (revidert 2026-12-20, før ca. 20) | 05.24: 20 stk |
| Reparasjon av eksponert armering ytterst i vangene mot elva | stk | 4 | Én per vange (K69) | – |

**Merknad:** prisgrunnlaget er etter tredje kontrollrunde 2026-12-20 kar på peler: ca. 120 peler Ø406×12,5 fra karbunnen (+0,85) til ca. −22,5 i tillegg, 105 under karet (sju rader à 15) og 15 under utvidelsen og stripen (tre rader à 5, AN147), ca. 23,35 m, ca. 2 800 pelemeter (120 × 23,35), ca. 340 t stål (× 121,3 kg/m) og ca. 1 680 skjøter (14 per pel som ved kanten, færre hvis lengre rør kan brukes i gropa, fri høyde ca. 3,2 m), med innspente hoder. Med pelene ved kanten er det ca. 180 peler, ca. 4 170 pelemeter og ca. 506 t stål, og karet ca. 6 kPa lettere (ca. 75 m³ mindre betong, usikkert fordi plata kan bli tykkere ved hodene, AN199). Mengdene føres under karet når det beskrives (`notat_glidning.md`, «Alternativer og valg», vei E).

**Peler under utvidelsen og stripen (AN147):** de 15 pelene (tre rader à 5 ved v ca. 20,6, 22,8 og 25,0, ca. 350 pelemeter og ca. 42 t stål) er med i merknaden over (regnet om 2026-12-20). De står også under V-04. Prøvingen (prøvepeler og ultralyd av skjøtene) for pelene under karet er ikke satt opp og føres når karet beskrives.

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

Løsningen er en lett kasse på pelesonen med bevegelsesfuge mot karet ved v 25,4 (revidert 2026-12-19 og 2026-12-20, etter at pelesonen ble flyttet til v 25,8 og etter kontrollen, AN54, AN95, AN96, AN99, AN140–AN146, `notat_heis.md`, avsnittet «Trappegangen mot nordøst»). Mengdene er regnet i `beregninger/trappegang_resultat.json` (alternativet «A+B lettest», terreng +0,3) for hele fotavtrykket fra v 24,12. Med fugen ved v 25,4 hører stripen v 24,12–25,4 (7,4 m², ca. 23 % av fotavtrykket) til karet: plata der er en del av utvidelsen, og XPS-en, karplata og veggene i kassen blir tilsvarende mindre. Postene under er ikke regnet om for det (avvik under 25 %).

| Post | Enhet | Mengde | Formel / kilde |
|---|---|---|---|
| Peler under utvidelsen i E–G og stripen (v 19,45–25,4), samme type som pelene under karet, tre rader à 5, til ca. −22,5 | stk / pelemeter | 15 / ca. 350 | AN147, `trappegang_resultat.json` (`peler_under_utvidelsen`). Bare når karet står på peler. I tillegg til pelene under karet |
| Stag mot oppdrift: gjengestang M16 A4-70 gjennom XPS-en og karplata, limt 250 mm inn i vangene E og F på pelesonen (injeksjonsmørtel med ETA, vannfylt hull), med tett gjennomføring: rustfri hylse med vannstoppflens, mutter i lomme med skrudd lokk og O-ring | stk | 10 | 5 per vange (AN96, AN143). Kraft og kapasitet i `notat_heis.md`, «Oppdrift og forankring». Før 2026-12-20: 12 |
| Midlertidig nedholding av XPS-blokkene (stropper til stagene, ballast) til karplata er støpt | RS | 1 | AN146 |
| Mykt sjikt over XPS-en og betongkanten mellom v 25,4 og 25,8 (myk mineralull- eller EPS-plate, ca. 50 mm) | m² | ca. 2,3 | 5,76 × 0,40 (AN140) |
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
| Bevegelsesfuge med klemt Omega-profil Sika Waterbar Omega Clamped Type OKB 41 eller tilsvarende, i vippeflens av rustfritt stål på begge sider, ved v 25,4, montert uten forhåndsforskyvning | m | ca. 10 | 5,76 i plata + 2 × 2,15 i veggene opp til +3,35. Bevegelsen og utnyttelsen står i `notat_heis.md` (OKB 41 tåler 65 mm, K170, AN95, AN107, AN109, AN142, AN144) |
| Bevegelsesfuge i veggene over +3,20, med fugemasse | m | ca. 2,6 | 2 × 1,30 |
| Støpeskjøt mellom plate og vegg og vertikale skjøter (injeksjonsslange) | m | ca. 22 | 16,3 + 2 × 2,8 |
| Flomskott eller flomdør til +3,20 i døra mellom platået og inngangsrommet | stk | 1 | S44 |
| Gulvfugeprofil med glideplate over klemflensen langs fugen ved v 25,4, festet på karets side, med skrå overgang som tar ±20 mm | m | ca. 5,8 | Hele bredden av rommet, 0,5 m foran trappa (AN95) |
| Komprimerbar, glidende fuge mellom toppen av veggene i trapperommet og dekket, minst ca. 60 mm, og glidende opplegg for den øvre trappa | m | ca. 16 | Kassen skal ikke henge i dekket, og den kan flytte seg opptil ca. 50 mm vannrett (AN144) |
| Måling av bevegelsen over fugen i tre retninger (målepunkter i plata og begge veggene), med varsel ved 45 mm og tiltak ved 55 mm resultant | RS | 1 | `notat_heis.md`, AN144 |
| Reserve hvis karet ikke kommer på peler: justerbart, oppforet gulv ved fugen (M ≥ ca. 3,5 MPa og liten åpning), eller seks justerbare opplegg med sokler og stålplatepakker, senking med flate donkrafter 2–5 ganger på 50 år, og justerbart gulv i inngangsrommet ved den nordre døra (AN141) | RS | – | Ikke med i mengdene. `notat_heis.md`, «Alternativer og valg» |
| Øvre trapp i betong eller stål fra platået (+3,0) til 1. etasje | RS | 1 | E-16 |
| Pigging av vangene E og F i utvidelsen i E–G til +0,75 (0,1 m under renseskiktet), og under stripen v 24,12–25,4 ca. 0,9 m³ i tillegg | m³ | 2,0–2,4 | `trappegang_resultat.json` (`vanger`), IFC ±0,1 m. Vange E ca. 0,9–1,1, vange F ca. 0,3–0,5 |
| Kjerneprøver av vangene E og F under trapperommet (trykkfasthet, minst C20/25) | stk | 2–4 | Før stagene settes (AN110) |
| Skanning av armeringen i vangene E og F ved v 25,8, før plata i landkaret støpes (vangene sages ikke over) | stk | 2 | `notat_heis.md`, «Utvidelsen, vangene og plata ved overgangen» (følgeendring i F-02) |

Mengdene er ikke med i platearealet (347,4 m²) eller i P-01, bortsett fra piggingen i utvidelsen. Samlet kar med trappegang er ca. 379 m² (fotavtrykket 31,9 m² med veggene).

## T-01 Fuger, svelleprofil og gjennomføringer

| Post | Enhet | Mengde | Formel / kilde | ISY |
|---|---|---|---|---|
| Skjøt mellom plate og vegg (svelleprofil, fugeblikk, injeksjonsslange) | m | 81 | Omkrets | 65 (05.6, 05.7) |
| Fylling av spalten mellom vegg og dekke (støpehull eller injeksjonsstusser, ekspanderende mørtel) | m | 81 | Omkrets (K-300) | – |
| Vertikale støpeskjøter i veggene | m | 28 | 10 × 2,8 (AN41) | – |
| Skjøter i heisgruben | m | 10 | | – |
| Injisering av gjennomgående riss i plata og veggene som er fuktige ved springflo eller bredere enn 0,1 mm (mottakskontroll, tett for gass) | m riss | etter registrering (prises som enhetspris per m) | P-01 («Tetthet mot jordluft»). Mengden finnes ved registreringen. | – |
| Støpeskjøter i plata der bermene graves bort (2026-12-19, regnet om 2026-12-20) | m | ca. 122 | Langs stripene: stripa foran sydveggen mot den midterste plata 17,05, stripene langs langveggene 2 × 11 (v ca. 6–17) og mot stripa foran sydveggen 2 × 2,75, til sammen 44,6. På tvers, mellom lengdene: sydveggen 8 lengder på 2,1 m, med hjørnene, gir 7 × 5,55 = 38,9 uansett hvor mange som tas om gangen. Langveggene 8 lengder på 1,4 m per vegg gir 2 × 7 × 2,75 = 38,5. Skjøten mellom tennene og plata langs sydveggen er en vanlig støpeskjøt med armering og er ikke med. G-02, `notat_natursteinsmur.md` (avsnittet «Fasen der bermen tas bort»). | – |
| Støpeskjøter i plata mellom feltene B4/B3, B3/B2 og B2/B1 (2026-12-20) | m | ca. 51 | 3 × 17,05. G-02. | – |
| **Sum injeksjonsslange** | m | **ca. 292** | 81 + 28 + 10 + 122 + 51. Veggene støpes i én høyde, uten skjøt ved +2,90 (review 2026-12-03). 119 m før skjøtene ved bermene, ca. 241 m før skjøtene mellom feltene i plata (2026-12-20). | – |
| Søylegjennomføringer | stk | 25 | F-01 | 25 (05.8) |
| Rørgjennomføringer i karet | stk | 4 | R-01 (4). Alle over +3,20 i sydveggen (beskrivelse/T-01_fuger_og_gjennomforinger.md, notat_foringer.md). El går ikke gjennom karet. Føres vann og sprinkler inn der de ligger i dag (ca. +1,3), blir 2 av dem trykktette med fast flens. | – |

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
| Vanntett gjennomføring for el-inntak | stk | 0 | El-notat (K41, C3). El går ikke gjennom karet (T-01) |
| Fundamentjord i bunnplata | RS | 1 | AN43 |
| Strøm og alarm til lensepumpe og sluk | RS | 1 | Statusmøte 24.11 |

## N-01 Natursteinsmur, tømmerkasse og bolverk

| Post | Enhet | Mengde | Kilde |
|---|---|---|---|
| Demontering eller senking av muren i akse E–G | m | 5,3 | E-16, notat om natursteinsmuren |
| Gjenoppbygging eller avslutning av muren | m | 5,3 | Vedlegg om natursteinsmur 01.05.2026 |
| Tømmer kappet til stolper (2,60 + 0,20 m) for ytre stolperekker | stk | etter oppmåling | E-post 07.11 og 08.11 |
