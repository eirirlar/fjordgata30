# Fundamentene mot kanalen – tilstand, bæreevne og forsterkning

Notat 2026-12-10. Spørsmålet er hvilken tilstand fundamentene fra 1983 under krypkjelleren og mot kanalen har, og hvilke som må forsterkes (B4). Det gjelder vangene under søylerekkene C, D, E og F og punktfundamentene i rekke B. Fundamentene inne i kjelleren brytes ut (`notat_soyler_dybde.md`), og hjørnet mot nordøst får egen fundamentering med trappegangen (`beskrivelse/V-04_trappegang.md`). Koter i NN2000.

Tallene er regnet med `uv run scripts/kjeller_fundamenter_kanal.py`, med inndata i `beregninger/fundamenter_kanal.json` og resultatet i `beregninger/fundamenter_kanal_resultat.json`. Lastene leses fra lastkjeden (`beregninger.md` § 9–11), vangene fra IFC (`vanger_ifc.json`, AN59) og jordparametrene fra `baereevne.json`.

## Kildene svarer på ulike spørsmål

| Kilde | Hva den sier | Hva den gjelder |
|---|---|---|
| Tilstandsanalysen 2023 (K30) | «Det er ingen avvik eller feil i fundamenter og labanker» | Synlig tilstand. Ingen beregning. |
| Hovedrapporten 2025 (K69) | «Tilstanden er overraskende god». Eksponert armering ytterst mot elva må frihugges og repareres. Nytt fundament i hjørnet mot nordøst. | Synlig tilstand. «Dimensjonert til å tåle mer last» er ikke regnet. |
| RIB 13.06.2025 (K14) | Underkant på terrenget, utvasket i randsonen. Søylene i C og D står helt på kanten, med 258 kPa mot 101 kPa. B er for liten. Tresøyler uten betongfundament. | Beregning med kontorlast (3 kPa i fem etasjer og snø) og bæreevne med materialfaktor |
| Prosjekteringslederen 31.03.2026 (K26) | Vangene er støpt inntil den eldre muren, ikke gjennom den. Noen nyere fundamenter er støpt oppå eldre. | Synlig tilstand |
| Kristian 16.04.2026 og 04.12.2026 (K27, K136) | Refundamenteringen fra 1980-tallet er «meget bra». Vangene har stått i 40 år uten å bevege seg. | Synlig tilstand og at de har stått |

Kildene er ikke i strid. **Betongen er i god stand**, og ingen kilde har sett setninger eller sprekker i vangene. RIBs «ikke OK» gjelder noe annet: **bæreevnen med en last vangene aldri har hatt**, regnet med materialfaktor. De to kan ikke sammenlignes direkte.

## Tilbakeregning: hva 40 år uten bevegelse beviser

Lasten fra bygget over landkaret er telt opp i lastkjeden. Vangene, pilarene og soklene (175 t betong) er trukket ut og regnes for seg, og laftveggene står på langveggene. Lasten fra bygget før ombyggingen er da ca. **6,1 kPa egenvekt og 2,9 kPa bruk** (AN75), til sammen ca. 9 kPa. RIB regnet ca. 26 kPa karakteristisk (8,3 kPa egenvekt og 17,8 kPa nyttelast og snø). Vangene har altså båret ca. en tredjedel av RIBs last.

Med lastbredden fra RIB, vangene fra IFC (S33), neddykket egenvekt og søylen 0,25 m fra kanten (AN84):

| Rekke | Bredde (m) | Last før (kN/m) | Grunntrykk sentrisk (kPa) | Grunntrykk eksentrisk (kPa) | Minste φ, sentrisk | Minste φ, eksentrisk |
|---|---|---|---|---|---|---|
| C | 1,54 | 31,5 | 36 | 58 | 24,0° | 30,2° |
| D | 1,34 | 33,3 | 40 | 66 | 25,6° | 31,8° |
| E | 1,20 | 27,0 | 38 | 58 | 25,9° | 31,3° |
| F | 1,43 | 20,7 | 22 | 39 | 21,6° | 28,5° |
| B (punkt 1,4 m) | – | 78 kN | 46 | – | 26,2° | – |

«Minste φ» er friksjonsvinkelen fyllet minst må ha (uten attraksjon, uten materialfaktor, γ′ 8 kN/m³, ingen overdekning) for at fundamentet skal ha stått med denne lasten.

**Hva det beviser:**

- **Sentrisk last:** settene for fyll i grunnlaget (28° og 30°, `notat_baereevne.md`) har utnyttelse 0,26–0,71 uten materialfaktor. At vangene har stått, er altså i samsvar med fyllparametrene, men beviser ikke at grunnen er bedre. Motsetningen fra 2025 (258 mot 101 kPa) var mellom en dimensjonerende last på kontorlast og en bæreevne med materialfaktor, ikke mellom grunnen og det som er sett.
- **Settet med mye koks** (28°, γ′ 5) gir utnyttelse over 1 under D og E selv med sentrisk last. Det gjelder ikke under vangene. Koksen er funnet i gravingen inne i kjelleren (K29), ikke ved kanalen, der Kristian beskriver grus (K136).
- **RIBs eksentriske modell** (vangen roterer fritt) krever minst ca. 29–32°. Med fyllsettene gir den utnyttelse 1,03–1,83 uten materialfaktor, altså brudd. Enten er grunnen bedre enn 30°, eller momentet fra den skjeve søylen tas av søylen og dekket over, som holder toppen. Begge deler kan være sant. Tilbakeregningen kan ikke skille dem.
- **Nedre grense:** det som sikkert er bevist, er bare den sentriske grensen, ca. 22–26°. Det er svakere enn fyllsettene. Grunnlaget kan derfor ikke bruke bedre parametre enn fyllsettene på grunnlag av at vangene har stått.

## Lasten etter ombyggingen

Lasten fra bygget over landkaret blir ca. 11,1 kPa egenvekt (uten trappegangen, som har egen plate), med nyttelast 3,2 kPa faktisk, 22,0 kPa vedvarende (ψ2) og 27,5 kPa dimensjonerende (RIB 10.02.2026).

- **I bruk** øker lasten fra bygget med en faktor 1,6 med faktisk last og 3,7 med vedvarende last etter Eurokode, sammenlignet med det vangene har båret.
- **I bruddgrense** (6.10a, ψ0 = 1,0 for lager) blir linjelasten 207, 219, 177 og 136 kN/m i C–F, og 511 kN per punktfundament i B. Det er ca. **1,6 ganger RIBs bruddlast med kontorlast**.

**Kontroll av de eksisterende fundamentene** (dimensjonerende bæreevne, γM 1,3, uten overdekning):

- **Uendret:** utnyttelse 3,1–5,1 med RIBs parametre og 17–37 med fyllsettene. Punktfundamentene i B har 2,6 og 8,6–11,4.
- **Med RIBs utvidelse på 0,4 m:** utnyttelse 1,1–1,9 med RIBs parametre og 3,8–8,3 med fyllsettene. **Utvidelsen på 0,4 m er ikke nok med lastene etter ombyggingen**, selv med RIBs parametre.

**Nødvendig bredde med søylen midt på** (0,3 m overdekning, AN85):

| Rekke | RIBs sett | Fyll, middels | Fyll, svak |
|---|---|---|---|
| C | 1,79 | 3,27 | 3,92 |
| D | 1,85 | 3,35 | 4,01 |
| E | 1,62 | 3,04 | 3,66 |
| F | 1,21 | 2,32 | 2,75 |
| B (side) | 1,91 | 2,69 | 2,99 |

Med fyllsettene må vangene C–E bli 3,0–4,0 m brede. Avstanden mellom dem er 3,5–3,7 m. **Hver vange for seg kan ikke utvides nok uten at de vokser sammen.** Det trengs i praksis en sammenhengende plate.

## Valg: plate i landkaret som binder vangene sammen

Grunnlaget velger en **armert plate, 0,3 m, mellom vangene i hele landkaret**, fra muren til kanalkanten og fra langvegg til langvegg (AN86). Plata støpes mot vangene med innboret armering. Punktfundamentene i B støpes inn. Mot kanalen får plata en kantbjelke ca. 0,5 × 0,5 m under plata mot utvasking. Søylene blir stående der de står. Plata tar eksentrisiteten, så de trenger ikke flyttes.

| Kontroll | Resultat |
|---|---|
| Hele plata (B ≈ 10,6 m), alt i landkaret på plata, også laftveggene og vangene | Grunntrykk 86 kPa. Utnyttelse 0,20–0,47 for RIB og fyllsettene, 0,75 med koks. |
| Én rekke lokalt (stripe med lastbredden), med plata og egenvekten fra bygget rundt | Utnyttelse 0,21–0,49 for RIB og fyllsettene, høyst 0,53 med koks |
| Samme, bare plata rundt (strengeste tilfelle, nyttelast bare på én rekke og ingen egenvekt rundt) | 0,34–1,05 for RIB og fyllsettene (1,05 i F med «Fyll, svak»). Tilfellet er ikke realistisk, fordi nabostripene alltid har egenvekten fra bygget. |
| Bøyning mellom vangene (fritt spenn 2,4 m, q·l²/10) | M_Ed ca. 41 kNm/m, ca. 440 mm²/m. Ø12 c250 i begge lag og begge retninger. |
| Betong | ca. 40 m³ i plata og 4 m³ i kantbjelken, til sammen ca. 44 m³ |

**Hvorfor plata og ikke bredere vanger:**

- Plata holder for alle fyllsettene. Bredere vanger avhenger av friksjonsvinkelen, som ikke er kjent.
- Plata har ca. halvparten så mye betong som vanger som er utvidet til settet «Fyll, svak» (ca. 83 m³). Den gir derfor også mindre tyngde på den drivende siden av glideflatene mot kanalen.
- Plata stopper utvaskingen under hele landkaret, ikke bare foran hver vange. Kantbjelken mot kanalen erstatter understøpingen i randsonen som RIB ba om.
- Den trenger lite graving. Plata legges på terrenget når løst slam er fjernet, og bare kantbjelken graves ned (ca. 4 m³). Det er innenfor de ca. 10 m³ graving under vann utenfor muren som allerede er beskrevet (ISY 03.3, G-01).
- Terrenget mellom vangene ligger på ca. 0,0–0,7, over middel lavvann (−0,99). Plata kan støpes tørt i seksjoner ved lavvann, som utstøpingen under trappegangen (V-04). Betongen må tåle å bli satt under vann etter noen timer.

**Alternativet** er å utvide vangene på søylesiden til søylen står midt på. Med RIBs parametre blir det 0,7–1,0 m per vange (ca. 30 m³). Det krever at grunnen ved vangene er vist å ha minst ca. 33° og noe attraksjon. Det er ikke vist, og alternativet er derfor ikke valgt. En sondering eller prøvegrop ved en av vangene kan vise det senere. Da kan plata byttes mot utvidelsen.

**Stabiliteten mot kanalen og setningene** (regnet på nytt 2026-12-10): plata veier ca. 1 100 kN og ligger på den drivende siden av glideflatene. Den er lagt inn i lastkjeden som en post i egenvekten etter ombyggingen (`beregninger/egenvekt_etter.json`), så stabiliteten og setningene regnes med den. Beregningen i dette notatet trekker den ut igjen og regner den for seg.

- **Global stabilitet:** FS for glideflatene under karet synker med 0,02–0,13 i drift. Med middels leire er den 1,38–1,80 med faktisk last og 1,16–1,43 med Eurokode-last. Med bløt leire er den 0,77–1,01 og 0,64–0,81, og trykksonderingen avgjør som før (`notat_glidning.md`).
- **Kanalkanten:** med fyll ned til −3,0 gir en liten glideflate i selve kanalkanten FS 0,57 (0,65 før plata). Den kutter enden av vangene og kantbjelken, som modellen ikke gir styrke. Dybden på kantbjelken bør kontrolleres mot den når fyllet er kjent.
- **Setninger:** midt i landkaret blir setningen ca. 31–75 mm med faktisk last, mot 22–53 mm uten plata, og ved muren 25–61 mm mot 20–49 mm (`notat_baereevne.md`).

## Tilstanden, og hva som gjøres med den

- **Betongen i vangene** er god og brukes videre. Den eksponerte armeringen ytterst mot elva frihugges, rustbehandles og repareres med mørtel med tilstrekkelig overdekning (K69).
- **Utvaskingen** under randsonen mot elva stoppes av plata og kantbjelken.
- **Den skjeve belastningen** i C–F tas av plata. Søylene flyttes ikke.
- **Punktfundamentene i B** er for små for lasten etter ombyggingen. De støpes inn i plata.
- **Tresøylene uten betongfundament** (RIB) står på plata. De ytre rekkene får betongsøyler (beslutningsloggen 2026-10-02).
- **Fundamentene under tregulvet mot Fjordgata** (RIB: nye fundamenter 2,1 × 2,1 m) ligger i kjelleren og erstattes av plata som såle.
- **Hjørnet mot nordøst** uten fundament får egen fundamentering med trappegangen (oppgaven om heistype og trappegang).

## Forbehold

- Bæreevnen er regnet som i `notat_baereevne.md` (Janbu, uten formfaktorer, kontrollert mot RIB). Punktfundamentene er regnet som striper, slik RIBs beregning gjenskapes.
- Lastene er gjennomsnitt over landkaret, fordelt med RIBs lastbredder. Laftveggene er bare med i kontrollen av hele plata.
- Søylene i E og F er antatt å stå like skjevt som i C og D (AN84). Med plata betyr det ingenting.
- Platetykkelse og armering er et overslag. Detaljene og skjøten mot vangene hører til tegningen K-303 og anbudsgrunnlaget.
- Leira under fyllet og setningene er som i `notat_baereevne.md`. Setningsberegningen regner allerede landkaret som jevnt belastet, og det svarer til en plate.

## Svar på spørsmålet

- **Tilstanden er god.** Betongen kan brukes videre. Det trengs reparasjon av eksponert armering mot elva og stans av utvaskingen.
- **Alle fundamentene mot kanalen må forsterkes,** fordi lasten etter ombyggingen er ca. 1,6 ganger den RIB regnet med, og opptil 3,7 ganger det de har båret. Det gjelder vangene C–F og punktfundamentene i B. RIBs utvidelse på 0,4 m er ikke nok.
- **Forsterkningen er en armert plate på 0,3 m i landkaret** som binder vangene og punktfundamentene sammen, med kantbjelke mot kanalen, ca. 44 m³. Den holder uansett hva fyllet er, innenfor settene i grunnlaget.
- **At vangene har stått i 40 år,** stemmer med fyllparametrene og utelukker settet med koks under vangene. Det beviser ikke bedre parametre, fordi lasten har vært ca. en tredjedel av RIBs.
