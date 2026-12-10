# Søyler som går dypt – kjelleren i Fjordgata 30

Notat 2026-12-03. Spørsmålet er hvilke eksisterende søyler som går dypere enn ca. +0,6. Statusmøte 14 (24.11.2026) refererer at Kristian opplyste at «halvparten av de eksisterende søylene går dypere enn 3,5 m og kan brukes som fundament». 3,5 m under taket (underkant bjelker ca. +4,10, AN1) er ca. +0,6, altså under bunn grop (+0,85).

Koter i NN2000. Koordinater i aksesystemet: u fra akse A, v fra akse 9 mot elva. Den første versjonen (2026-12-03) bygde på modellerte underkanter i IFC. Kristians mål (K137) kom 07.12 og er ført inn 2026-12-09.

## Kristians mål (revidert 2026-12-09)

**Svar først:** ingen av de 20 målte søylene i akse 9–6 går under bunn grop (+0,85). Alle fundamentene deres ligger inne i gravevolumet og må brytes ut, og søylene stemples opp. Bare søylene langs murlinja og i utvidelsen i E–G går trolig dypt (estimat, AN79). Det er de 14 som passer med «halvparten» fra statusmøte 14. Klassene i avsnittene under fra 2026-12-03 er erstattet der de strider mot dette.

**Kilde:** Kristian målte 06.12.2026 fundamentene under 20 stolper og 4 ubrukte fundamenter (K137). Bildene er koblet til stolpene (K138). Kristians rekke 1–4 er akse 9–6, og stolpe 1–5 er rekke F–B (søyle-ID i K-102). Målene er regnet om til koter med taket på +4,10 (±0,15, AN1) av `scripts/kjeller_soyler_maal.py`. Inndata står i `beregninger/soyler_maal.json` og resultatet per fundament i `beregninger/soyler_maal_resultat.json`.

| Kristians rekke | v (snitt, m) | Bunn betong (NN2000) | Snitt |
|---|---|---|---|
| 1 (akse 9) | 3,5 | +2,20 til +2,30 | +2,28 |
| 2 (akse 8) | 6,6 | +1,80 til +2,20 | +1,98 |
| 3 (akse 7) | 10,5 | +1,40 til +2,30 | +1,90 |
| 4 (akse 6) | 14,2 | +0,90 til +1,30 | +1,04 |

- **Alle 20 ligger over bunn grop.** Det nærmeste er 0,05 m over (akse 6). Med usikkerheten i taket kan noen av fundamentene i akse 6 gå ned til bunn grop, men ikke merkbart under.
- **Volumet som må brytes ut** for de 20 er ca. 11.3 m³ betong. Fundamentene er 0,7–1,2 m i plan, bortsett fra 1-3 (D-9: 0,25 × 0,55 m) og 3-3 (D-7: 0,40 m på tvers). Tykkelsen øker fra 0,2–0,5 m i akse 9 til 1,4–1,75 m i akse 6.
- **Søylene som ikke er målt** (AN79): langs murlinja (B-4a til F-4b, 10 stk.) gir trenden bunn ca. +0,6–0,7, og i E–G ca. +0,2–0,5. Det er under bunn grop. B-5 gir ca. +1,0, over bunn grop. Delen over bunn grop som må brytes ut, er anslått til ca. 16 m³ (plan 0.58 m2 og topp +2.66 som snittet i rekke 4). Det er et grovt anslag.
- **De fire ubrukte fundamentene** (AN80) har toppen på ca. +0,1 og bunnen på ca. −0,2. De ligger under bunn grop og under grøftene for tennene (+0,35), og blir liggende. Plasseringen er antatt i akse 5.
- **Lastveien endres ikke.** Beslutningen fra 2026-12-06 om at all søylelast føres inn i plata, står. For de målte søylene gjelder K-301 A eller en forlengelse ned til ny fot i plata, ikke innstøping over et gammelt fundament (K-301 B). K-301 B gjelder søylene langs murlinja og i E–G, hvis AN79 holder.

## Kildene

**Søyle-ID (K-102):** IFC har 23 søyler innenfor den nye kjelleren: de 19 som er klassifisert her, og 4 i utvidelsen i akse E–G (E-3a/b og F-3a/b). Kryssjekk mot arkitekten: de runde søylene i E-16 (planlagt) er B-4b, B-4c, B-5, B-6, E-4a/b, F-4a og F-6, altså de sannsynlig dype. E-9 (eksisterende) har B-5, B-6 og F-6. Ingen av tegningene har de grunne søylene i rekke C og E eller den innerste raden mot Fjordgata. Begge bygger trolig på samme laserskanning som IFC.

| Kilde | Hva den sier |
|---|---|
| IFC «eksisterende» (SAAHA 2023, K91) | 44 søyler i −1. etasje, med materiale, tverrsnitt og modellert underkant. Underkantene er modellerte, ikke målte: de samme verdiene går igjen (+0,70, +1,73, +2,95). Søylene innerst mot Fjordgata mangler (S8), og rekkene i akse D og F er ufullstendige i den indre delen. Høydereferansen er bare omtrent NN2000 (AN20). |
| Statusmøte 14 | «Halvparten» går dypere enn 3,5 m. Hvilke står ikke. |
| Statusmøte 13 | Den innerste raden mot Fjordgata er stål. |
| 1980-tallets rehabilitering (`bakgrunn/2026-06-27_1980tall_rehabilitering.md`) | Langsgående betongmur mot Fjordgata, «sentrale bæringspunkter» og stålsøyler. Tilstandsanalysen: «Søyler og fundament i betong. Antatt byggeår er 1994.» |
| E-post 14.11.2026 | «4 søylefundamenter som ble etablert i 1980 og ikke brukt.» |
| RIB 13.06.2025 (K14) | Gjelder bare nordre halvdel mot elva: fundamentene ligger «med underkant på terrengnivå». Om kjelleren: «Fundamenter i bakre del er skjult og følgelig ikke vurdert.» |

## Søylene i kjelleren (IFC, v < 20)

| u | v | Nærmeste akser | Materiale, tverrsnitt (mm) | Modellert underkant | Klasse |
|---|---|---|---|---|---|
| 2,27 | 13,96 | B / 6 | betong 250 × 250 | +0,70 | sannsynlig dyp |
| 2,27 | 16,05 | B / 5 | betong 250 × 250 | +0,70 | sannsynlig dyp |
| 15,19 | 14,63 | F / 6 | betong 250 × 250 | +0,70 | sannsynlig dyp |
| 2,58 | 19,19 | B / 4 | betong 250 × 250 | +0,70 | sannsynlig dyp |
| 3,03 | 19,79 | B / 4 | betong 270 × 270 | +0,70 | sannsynlig dyp |
| 12,72 | 18,89 | E / 4 | betong 300 × 300 | +0,70 | sannsynlig dyp |
| 12,72 | 19,30 | E / 4 | betong 300 × 300 | +0,70 | sannsynlig dyp |
| 15,06 | 18,94 | F / 4 | betong 270 × 270 | +0,70 | sannsynlig dyp |
| 15,00 | 19,43 | F / 4 | betong 300 × 300 | +0,70 | sannsynlig dyp |
| 5,57 | 6,40 | C / 8–7 | betong 132 × 176 | +2,95 | sannsynlig grunn |
| 12,32 | 6,27 | E / 8–7 | betong 132 × 176 | +1,73 | sannsynlig grunn |
| 5,57 | 10,39 | C / 7–6 | betong 132 × 240 | +2,95 | sannsynlig grunn |
| 12,28 | 10,50 | E / 7–6 | betong 132 × 176 | +1,73 | sannsynlig grunn |
| 5,56 | 13,98 | C / 6 | betong 132 × 240 | +2,95 | sannsynlig grunn |
| 12,25 | 14,16 | E / 6 | betong 132 × 176 | +1,52 | sannsynlig grunn |
| 5,55 | 18,95 | C / 4 | betong 149 × 240 | +2,95 | sannsynlig grunn |
| 2,21 | 19,00 | B / 4 | eik 281 × 400 på betong | +1,73 (eik), +2,95 (betong) | grunn, på murlinja |
| 5,38 | 19,20 | C / 4 | eik 265 × 266 på betong | +1,95 (eik), +2,95 (betong) | grunn, på murlinja |
| 9,10 | 19,28 | D / 4 | eik 265 × 266 på betong | +1,73 (eik), +2,95 (betong) | grunn, på murlinja |
| – | ca. 0–3 | innerste rad | stål (statusmøte 13) | ikke i modellen | grunn (bilder, `notat_bilder_graving.md`) |
| – | – | akse D og F i den indre delen | ikke i modellen | – | ukjent |

Søylene nord for muren (v > 21,6) står utenfor kjelleren og er ikke tatt med. Der ligger fundamentene på terrengnivå (RIB).

## Ole Mortens oppmåling (mottatt 2026-12-04)

Ole Mortens håndskrevne oppmåling på E-16 (K135, trolig 21.10.2026) gir posisjonene, men ikke materialet eller dybden. Tolkningen står i AN67.

- **4 søyler i hver rekke B–F** mellom murlinja og Fjordgata, ved v ≈ 14, 10,5, 6,5 og 3,4. Det er 20 søyler. Søylene langs murlinja og i E–G er ikke målt.
- **12 av dem mangler i IFC:** hele rekke D (D-6 til D-9), den innerste raden (B-9 til F-9) og B-7, B-8, F-7 og F-8. De er lagt inn i K-102 rev. A med blå farge.
- **De 8 som finnes i begge,** stemmer innenfor ca. 0,2 m.
- **B-5** (IFC, v 16,05, også i E-9 og E-16) er ikke med i oppmålingen. Fotorunden må vise om den står der.
- **Rekke F** ligger på u ≈ 14,4 i oppmålingen og u ≈ 15,1 i IFC. Avviket på ca. 0,7 m bør kontrolleres på stedet.
- **Søyleklassene for de nye søylene er ukjente.** De behandles som grunne. Den innerste raden (B-9 til F-9) er stålsøylene, og bildene viser at de står grunt.
- **Antall søyler i den nye kjelleren:** 35 i K-102 rev. A (20 målt, ca. 10 langs murlinja, 4 i E–G, B-5). Noen av søylene langs murlinja kan være samme søyle modellert to ganger i IFC.

## Vurdering (2026-12-03, erstattet for de målte søylene av avsnittet «Kristians mål»)

- **Mønsteret stemmer med Kristians «halvparten».** 9 av 19 søyler i modellen har underkant +0,70, ca. 3,4–3,6 m under taket. De står i de ytre rekkene (u ≈ 2,3 og u ≈ 15,1) og langs murlinja (v ≈ 19). De 10 andre har underkant +1,52 til +2,95 og står i de midtre rekkene (u ≈ 5,5 og u ≈ 12,3) eller er eikestolper på murlinja.
- **Klassene bygger på modellerte underkanter.** At modellen og Kristian gir samme andel, tyder på at modelløren kan ha hatt opplysninger om fundamentene. Det er likevel ikke bekreftet. Klassene er derfor «sannsynlig».
- **De grunne søylene blir undergravd.** Står de på fundamenter som modellert, ligger underkanten over bunn grop (+0,85), og flere over dagens gravenivå (ca. +1,60). De står i dag, så de virkelige fundamentene ligger trolig lavere enn modellert, eller på masser som er latt stå igjen. Uansett må de stemples opp før det graves under dem, og lasten må føres ned i plata.
- **De dype søylene** støpes inn i plata (K-301 B), og lasten føres inn i plata. De kan ikke bære på egne fundamenter (avsnittet «Lastveien for de dype søylene» under, 2026-12-06).
- **Innerste rad av stål:** grunn. Bildene viser stålsøyler på steinheller, blokker og tømmerrost ved gravenivået (`notat_bilder_graving.md`, 2026-12-04).
- **Ukjent:** søylene i akse D og F som mangler i modellen. Søyleoppmålingen (K135, AN67) foreligger nå og er brukt i K-102 rev. A. Søyler som ikke er bekreftet dype, behandles som grunne. Det gir mest oppstempling og er derfor på den sikre siden.
- **Betongsoklene** under trestolpene går under dagens gravenivå (ca. +1,60) på bildene. Dybden er ikke sett.

## Følger for grunnlaget (2026-12-03, se avsnittet «Kristians mål» for de målte søylene)

- **K-301:** detalj B (eksisterende søyle støpt inn) for de 9 sannsynlig dype søylene. For de grunne og ukjente søylene trengs oppstempling og ny bæring ned i plata. Detalj A (søyle på fotplate) passer for stålsøylene i den innerste raden. For betong- og eikesøylene trengs en forlengelse ned til plata, eller at de erstattes. Lastveien er avklart 2026-12-06: alle søyler fører lasten inn i plata.
- **Oppstempling (mengder, G-02):** minst de 10 grunne søylene og den innerste raden. `mengder.md` har ca. 30–35 etter søyleoppmålingen (K135, AN67).
- **Riving (G-03):** de grunne søylenes fundamenter og de 4 ubrukte fundamentene fra 1980 kolliderer trolig med plata.
- **Kontroll:** Kristian og Ole Morten bekrefter eller retter klassen for hver søyle. Bildene fra gravingen kan også vise det. De vurderes som egen deloppgave.

## Lastveien for de dype søylene (2026-12-06)

**Spørsmålet:** kan søylene som går dypere enn bunn grop (+0,85), bære på sine eksisterende fundamenter, eller skal lasten føres inn i plata?

**Regnet med** `scripts/kjeller_soyler_lastvei.py`, med inndata i `beregninger/soyler_lastvei.json` og resultatet i `beregninger/soyler_lastvei_resultat.json`. Lastene er hentet fra lastkjeden (`beregninger.md` § 10–11) og bæreevnen fra `notat_baereevne.md`.

- **Søylelasten:** lastarealet er ca. 11,5 m² per søyle (AN46), med spenn 8–15 m².
  - Egenvekten av bygget over gjennom søylene er ca. 10,7 kPa. Det er egenvekten etter ombyggingen, uten karet og heissjakten.
  - Nyttelasten i 1.–5. etasje er 27,5 kPa (RIB).
  - Med 1,2 G + 1,5 Q blir den dimensjonerende søylelasten ca. **620 kN** (430–810 kN etter lastarealet).
- **Kapasiteten til et eksisterende fundament:** fundamentene er ikke sett. Modellen har underkant +0,70, bare 0,15 m under bunn grop. Bæreevnen for et punktfundament på dette nivået er 18–117 kPa dimensjonerende (`notat_baereevne.md`, fire sett jordparametre). Når gropa er gravd ut, er det nesten ingen overlagring igjen rundt fundamentet.

  | Fundamentbredde | Kapasitet | Utnyttelse ved 620 kN |
  |---|---|---|
  | 0,5 m (som de løse blokkene på bildene) | 4–29 kN | 22–156 |
  | 1,0 m | 18–117 kN | 5–35 |
  | 1,7 m (øvre grense) | 52–338 kN | 1,8–12 |

  Bæreevnen for 1,7 m er brukt også for de smalere fundamentene. Det overvurderer kapasiteten deres.
- **Plata:** fordelt over lastarealet gir søylelasten alene ca. 54 kPa under plata. Plata, veggene og nyttelasten i kjelleren kommer i tillegg. Summen er grunntrykket for hele plata, som er kontrollert i `notat_baereevne.md` (beregninger § 2) og ligger godt under 246–586 kPa dimensjonerende bæreevne for plata lokalt.

**Svar:** de dype søylene kan ikke bære på egne fundamenter, selv om fundamentene skulle være store. Utnyttelsen er minst ca. 1,8 med RIBs jordparametre og et fundament på 1,7 m, og langt over 1 med alt som er mer realistisk. Også karakteristisk G + Q (ca. 440 kN) er over kapasiteten til et fundament på 1,7 m med RIBs parametre (338 kN).

**Lasten gjennom søylene før og etter** (karakteristisk, per søyle, `soyler_lastvei_resultat.json`, `karakteristisk_last_per_fase`):

| Fase | Last per søyle |
|---|---|
| Før ombyggingen, med bruk | ca. 102 kN |
| Byggefasen, bygget tømt | ca. 66 kN |
| I drift, faktisk last | ca. 166 kN |
| I drift, G + Q etter Eurokode | ca. 440 kN |

**At søylene har stått, er et avvik fra modellen.** De har båret ca. 100 kN i mange år. Det passer ikke med et fundament på 0,5 m i fyll, som modellen gir 4–29 kN for. Enten er fundamentene større eller dypere (en brygge kan stå på stein eller peler), eller så er jordparametrene konservative. Det endrer ikke svaret for driften, der lasten blir 1,6–4 ganger større. Men det betyr at fundamentene ikke er kjent, og at byggefasen må vurderes.

**Byggefasen:** når det er gravd ned til +0,85 rundt en dyp søyle og plata ikke er støpt, står søylen på det gamle fundamentet uten overlagring. Med bygget tømt (ca. 66 kN) er utnyttelsen 0,6–3,6 for et fundament på 1,0 m og 2,3–16 for 0,5 m. Bare et fundament på ca. 1,7 m eller mer holder sikkert. **De dype søylene må derfor også stemples opp, eller graves i etapper, før det graves ned til bunn grop rundt dem.** Det må med i oppstemplingen (G-02, oppgaven om midlertidig oppstempling).

**Følger:**
- **Alle søyler fører lasten inn i plata.** De dype søylene støpes inn (K-301 B) med dybler og svellering. Lasten regnes inn i plata, ikke ned i det gamle fundamentet. Forventningen fra 2026-12-03 er bekreftet.
- **Oppdriften:** beregningen av oppdrift forutsetter at vekten av bygget går gjennom søylene og inn i plata (AN46). Det er nå bekreftet. Hadde søylene båret selv, ville motvekten mot oppdrift blitt mindre.
- **Det gamle fundamentet under plata:** med underkant ca. +0,70 stikker det trolig opp i renseskiktet eller plata. Lasten fordeles etter stivhet, ikke etter hva som er tenkt. En søyle som fortsetter ned i et stivt fundament, tar mer last så lenge den er stivere enn plata på grunnen. **Anbefaling:** søylen kappes over fundamentet, og fundamentet rives ned til minst underkant renseskikt (G-03). Alternativt legges et mykt lag over fundamentet. RIB tegner det i K-301.
- **Gjennomlokking og bøyning** i plata regnes med hele søylelasten inn i plata (oppgaven om gjennomlokking og bøyning).
- **Ukjent, men uten betydning for svaret:** hvor dypt de dype søylene går, og hvor store fundamentene er. Svaret holder for alle realistiske størrelser, så fotorunden og bildene av søylene trengs ikke for dette spørsmålet. De trengs fortsatt for søyleklassene og oppstemplingen.

