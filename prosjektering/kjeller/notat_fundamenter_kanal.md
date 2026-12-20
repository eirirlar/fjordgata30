# Fundamentene mot kanalen – tilstand, bæreevne og forsterkning

Notat 2026-12-10, med kantbjelken og plastringen 2026-12-19. Spørsmålet er hvilken tilstand fundamentene fra 1983 under krypkjelleren og mot kanalen har, og hvilke som må forsterkes (B4). Det gjelder vangene under søylerekkene C, D, E og F og punktfundamentene i rekke B. Fundamentene inne i kjelleren brytes ut (`notat_soyler_dybde.md`), og hjørnet mot nordøst får egen fundamentering med trappegangen (`beskrivelse/V-04_trappegang.md`). Koter i NN2000.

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

Lasten fra bygget over landkaret blir ca. 11,1 kPa egenvekt (uten trappegangen, som står lokalt i hjørnet mot nordøst og regnes for seg i `notat_heis.md`, avsnittet «Trappegangen mot nordøst», rettet 2026-12-19), med nyttelast 3,2 kPa faktisk, 22,0 kPa vedvarende (ψ2) og 27,5 kPa dimensjonerende (RIB 10.02.2026).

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

Grunnlaget velger en **armert plate, 0,3 m, mellom vangene i hele landkaret**, fra muren til kanalkanten og fra langvegg til langvegg (AN86). Plata støpes mot vangene med innboret armering. Punktfundamentene i B støpes inn. Mot kanalen får plata en kantbjelke 0,5 × 1,0 m under plata mot utvasking, plastring foran og peler under plata de siste 4 m (revidert 2026-12-20, se «Kanalkanten: kantbjelke, plastring og peler»). Søylene blir stående der de står. Plata tar eksentrisiteten, så de trenger ikke flyttes.

| Kontroll | Resultat |
|---|---|
| Hele plata (B ≈ 10,6 m), alt i landkaret på plata, også laftveggene og vangene | Grunntrykk 86 kPa. Utnyttelse 0,20–0,47 for RIB og fyllsettene, 0,75 med koks. |
| Én rekke lokalt (stripe med lastbredden), med plata og egenvekten fra bygget rundt | Utnyttelse 0,21–0,49 for RIB og fyllsettene, høyst 0,53 med koks |
| Samme, bare plata rundt (strengeste tilfelle, nyttelast bare på én rekke og ingen egenvekt rundt) | 0,34–1,05 for RIB og fyllsettene (1,05 i F med «Fyll, svak»). Tilfellet er ikke realistisk, fordi nabostripene alltid har egenvekten fra bygget. |
| Bøyning mellom vangene (fritt spenn 2,4 m, q·l²/10) | M_Ed ca. 41 kNm/m, ca. 440 mm²/m. Ø12 c250 i begge lag og begge retninger. |
| Betong | ca. 40 m³ i plata og 9 m³ i kantbjelken, til sammen ca. 48 m³ (revidert 2026-12-20: kantbjelken 1,0 m dyp, kantsonen fra 2026-12-19 fjernet, før 44 m³) |

**Hvorfor plata og ikke bredere vanger:**

- Plata holder for alle fyllsettene. Bredere vanger avhenger av friksjonsvinkelen, som ikke er kjent.
- Plata har ca. halvparten så mye betong som vanger som er utvidet til settet «Fyll, svak» (ca. 83 m³). Den gir derfor også mindre tyngde på den drivende siden av glideflatene mot kanalen.
- Plata stopper utvaskingen under hele landkaret, ikke bare foran hver vange. Kantbjelken mot kanalen erstatter understøpingen i randsonen som RIB ba om.
- Den trenger lite graving. Plata legges på terrenget når løst slam er fjernet, og bare kantbjelken graves ned. Med kantbjelken 1,0 m dyp og plastringen foran blir gravingen under vann ca. 22 m³, mot ca. 10 m³ som er beskrevet (ISY 03.3, G-01). Se «Graving under vann langs kanalkanten» under (revidert 2026-12-19, før ca. 4 m³).
- Terrenget mellom vangene ligger på ca. 0,0–0,7, over middel lavvann (−0,99). Plata kan støpes tørt i seksjoner ved lavvann, som utstøpingen under trappegangen (V-04). Betongen må tåle å bli satt under vann etter noen timer.

**Alternativet** er å utvide vangene på søylesiden til søylen står midt på. Med RIBs parametre blir det 0,7–1,0 m per vange (ca. 30 m³). Det krever at grunnen ved vangene er vist å ha minst ca. 33° og noe attraksjon. Det er ikke vist, og alternativet er derfor ikke valgt. En sondering eller prøvegrop ved en av vangene kan vise det senere. Da kan plata byttes mot utvidelsen.

**Stabiliteten mot kanalen og setningene** (regnet på nytt 2026-12-10): plata veier ca. 1 100 kN (ca. 1 210 kN med den dypere kantbjelken, 2026-12-20, lastkjeden kjørt på nytt samme dag) og ligger på den drivende siden av glideflatene. Den er lagt inn i lastkjeden som en post i egenvekten etter ombyggingen (`beregninger/egenvekt_etter.json`), så stabiliteten og setningene regnes med den. Beregningen i dette notatet trekker den ut igjen og regner den for seg.

- **Global stabilitet:** FS for glideflatene under karet synker med 0,02–0,13 i drift. Med middels leire er den 1,40–1,83 med faktisk last og 1,17–1,45 med Eurokode-last. Med bløt leire er den 0,78–1,03 og 0,65–0,82, og trykksonderingen avgjør som før (`notat_glidning.md`, revidert 2026-12-20).
- **Kanalkanten:** den globale beregningen fant en liten glideflate i slammet i selve kanalkanten (FS 0,57, og 0,65 før plata). Det er et modellartefakt, og den gjelder alle dybdene på fyllet. **Regnet for seg 2026-12-19 og 2026-12-20:** kantbjelken og plastringen gjør kanten bedre enn i dag, men holder ikke kravet 1,4 alene (1,06–1,32 med Eurokode-last). Med peler under plata de siste 4 m er FS 1,64–1,95. Se «Kanalkanten: kantbjelke, plastring og peler».
- **Setninger:** midt i landkaret blir setningen ca. 29–70 mm med faktisk last, mot 22–53 mm uten plata, og ved muren 24–59 mm mot 20–49 mm (`notat_baereevne.md`, revidert 2026-12-20).

## Kanalkanten: kantbjelke, plastring og peler (2026-12-19, revidert 2026-12-20)

**Spørsmålet:** hva holder kanalkanten under plata i landkaret etter ombyggingen, for de tre dybdene på fyllet (−0,5, −1,5 og −3,0)? Trykksonderingen er ikke utført, så alle tre er regnet.

**Revidert 2026-12-20:**

- Kantsonen i plata med flyteledd (2026-12-19, FS 1,43–1,50) holder ikke kanten. Flyteleddet hadde ingen lastvei. Regnet som plate på fjærende grunn gir kantsonen bare 0,04–0,09 bedre FS enn uten plata.
- Kantsonen er fjernet. Kanten holdes nå av **peler under plata de siste 4 m mot kanalen**, sammen med kantbjelken og plastringen.
- Alternativene og valget står under, med det trykksonderingen og prøvehullene kan endre.

**Beregningene:**

- `uv run scripts/kjeller_kantsone.py --stability`, med inndata i `beregninger/kantsone.json` og resultat i `beregninger/kantsone_resultat.json`. Stabiliteten er regnet med `kjeller_skraaning.py` (Bishop, samme jord, vann og laster som den globale stabiliteten, `notat_glidning.md`).
- Tallene er laveste FS over seks vannstander for glideflater som starter foran muren. «Lokalt» betyr at glideflaten går under kantbjelken eller foran den og starter inntil 4 m bak kanten.
- Glideflatene som starter ved muren og går dypt i leira, hører til den globale stabiliteten. De står for seg.

### Plata på fjærende grunn

- Plata er en stripe fra muren til kanten (10,6 m) på fjærer som bare tar trykk. Stivheten k er 275–10 000 kN/m³ (fyll 20 MPa, leire 2–5 MPa, influensdybde 2–8 m, `setning.json`).
- Foran et kutt bærer plata en del av lasten over bruddlegemet tilbake til grunnen bak (avlastning). Avlastningen er begrenset av:
  - moment og skjær i plata (lastfaktor 1,35)
  - bæreevnen bak kuttet (162,7 kPa dimensjonerende, «Fyll, svak»)
  - oppløft
  - moment på tvers mellom vangene
  - nedbøyning ved kanten høyst 50 mm (AN106)
- **Kantsonen 8,5 m, 0,4 m, Ø20 c140** (M_Rd 298 kNm/m per meter plate, 204 kNm/m over bredden) bærer 22, 8, 3,6 og 1,8 kPa for kutt 1, 2, 3 og 4 m fra kanten. Lasten er 50,5 kPa. På bløt grunn styrer nedbøyningen. Uten grensen styrer bæreevnen bak kuttet (27 kPa ved 2 m).
- **Moment og skjær** blir da små:
  - moment høyst 52 kNm/m bredde, mot 204
  - skjær høyst 34,1 kN/m bredde, mot 138 uten bøyler. Bøyler trengs ikke.
- **Kontakttrykket bak** er høyst 57–76 kPa og lavest 46 kPa, uten oppløft.
- **Forankringen** trengs over 2,7–6,6 m.
- Plata er ikke svak. Det er grunnen bak som er for bløt til å ta imot momentet uten store nedbøyninger. Tykkere plate (0,5 m, Ø25 c150 i hele plata) gir like lite.

### Før og etter

| Tilstand | Last | Fyll −0,5 | Fyll −1,5 | Fyll −3,0 |
|---|---|---|---|---|
| I dag (vangene, ingen plate, kantbjelke, plastring eller trapperom) | faktisk (17 kPa) | 1,18 | 1,14 | 1,14 |
| I dag, med samme lagerlast som etter (ψ2) | Eurokode | 0,96 | 0,92 | 0,92 |
| Etter, kantbjelke og plastring, uten hjelp fra plata | faktisk | 1,78 | 1,33 | 1,21 |
| Etter, samme | Eurokode | 1,32 | 1,16 | 1,06 |
| Etter, med kantsonen (forkastet) | Eurokode | 1,36 | 1,24 | 1,14 |
| **Etter, valgt: peler de siste 4 m** | Eurokode | **1,95** | **1,81** | **1,64** |

Tallene er for middels leire. Fast leire gir det samme med fyll −1,5 og −3,0, der fyllet styrer.

- **Prosjektet gjør kanten bedre enn i dag, også uten pelene.** Med samme last stiger FS fra 0,92–0,96 til 1,06–1,32. Det er kantbjelken, plastringen og at lasten føres ned på plata og ikke på slammet foran kanten.
- **Med bløt leire** er kanten 1,12–1,14 i dag med faktisk last, 0,71–0,81 etter uten pelene og 1,42–1,51 med pelene.
- **Snittet gjennom trapperommet** (21,2 kPa ekstra over v 24,12–29,65): uten pelene 1,06–1,18, med pelene 1,64–1,95.
- **De dype glideflatene fra muren** er 1,36–1,43 med pelene (middels leire), regnet med lasten langs skaftet. De er en del av den globale stabiliteten (glideflatene under karet er 1,17–1,45), og trykksonderingen avgjør dem.

### Kravet

- **NVE veileder 1/2019 (K169)** gjelder områdestabilitet der det er kvikkleire eller andre jordarter med sprøbruddegenskaper.
  - «Tiltak som forverrer stabiliteten, skal alltid ha absolutt sikkerhetsfaktor»: «Fcu ≥ 1,40*fs og Fcφ ≥ 1,25». Fcu er udrenert analyse, Fcφ er drenert, og fs korrigerer for sprøbrudd.
  - For tiltak som ikke forverrer, er kravet det samme. Ved lavere sikkerhet kreves prosentvis forbedring i K3 og K4, og «ikke forverring» i K1, K2 og K3 med lav faregrad.
  - «Det forutsettes at stabiliteten aldri forverres i forhold til opprinnelig tilstand».
- **Hva den gjelder her:**
  - Bygget ligger i et aktsomhetsområde for kvikkleireskred (rammetillatelsen, K155), men kvikkleire er ikke påvist.
  - Kanten er en lokal glideflate, mest i fyll. Veilederen gjelder derfor ikke direkte, og et krav for kvikkleire er ikke strukket til å gjelde her.
  - Grunnlaget bruker likevel nivået som krav: **FS ≥ 1,4 med Eurokode-last for alle glideflater** (AN92). Det er strengere enn veilederens 1,25 for drenerte glideflater i fyll, og like strengt som 1,40 for udrenerte, med fs = 1,0 til sprøheten er målt.
  - At prosjektet ikke forverrer kanten (over), er oppfylt også uten pelene.
- **Ikke kontrollert mot kilden:** Statens vegvesens håndbok V220 og nasjonalt tillegg til Eurokode 7 (materialfaktorer for stabilitet) ble ikke lastet ned. Etter det som er alminnelig kjent, ligger materialfaktoren for udrenert stabilitet der på samme nivå, ca. 1,4.

### Alternativer og valg

FS er med Eurokode-last, lokale glideflater, for fyll −0,5 / −1,5 / −3,0. Kantbjelke 1,0 m og plastring 1,5 m er med i alle. Graving under vann er i tillegg til de ca. 22 m³ for kantbjelken og plastringen.

| Alternativ | Middels leire | Bløt leire | Mengder | Graving og arbeid under vann | Gravegrensa og Riksantikvaren |
|---|---|---|---|---|---|
| Ingen tiltak utover kantbjelke og plastring | 1,32 / 1,16 / 1,06 | 0,71 / 0,76 / 0,81 | – | – | – |
| Kantsone i plata (8,5 m, 0,4 m, Ø20 c140) | 1,36 / 1,24 / 1,14 | 0,73 / 0,78 / 0,83 | 10,5 m³ betong, 3,7 t armering | – | – |
| a1/a2 lettfylling 1 m under plata, siste 4 eller 6 m | 1,74 / 1,32 / 1,20 | 0,93 / 0,96 / 0,98 | 70–104 m³ XPS | 70–104 m³ graving, ned til ca. −1,2 ved kanten | Graving utenfor muren, under dagens terreng |
| a3 lettfylling 2 m, siste 4 m | 1,95 / 1,64 / 1,42 | 1,27 / 1,25 / 1,22 | 139 m³ XPS | 139 m³, ned til ca. −2,2 | Som a1, dypere |
| **b1 peler under plata, siste 4 m (valgt)** | **1,95 / 1,81 / 1,64** | **1,51 / 1,47 / 1,42 (med 148 peler eller spiss −22,5)** | **60 stålrør Ø273×10, ca. 16,8 m (ca. 1 010 pelemeter)** | **Ingen** | Pelene går gjennom urørte masser, men ingenting graves ut. Arbeidet skjer i krypkjelleren, med lav høyde. |
| c1 spunt langs kanten til −4 | 1,42 / 1,40 / 1,35 | 0,75 / 0,75 / 0,79 | ca. 70 m² | Ingen graving. Rammes eller vibreres ved kanten, i tidevannssonen. | Gjennom urørte masser. Vibrasjon nær naboene. |
| c2 spunt til −6 | 1,69 / 1,64 / 1,47 (trapperommet 1,55 / 1,50 / 1,37) | 0,90 / 0,87 / 0,80 | ca. 105 m² og forankring i plata | Som c1 | Som c1 |
| d1/d2 jordforbedring (jetinjeksjon) 2 m bred til −4 / −6 | 1,42 / 1,38 / 1,31 og 1,64 / 1,59 / 1,48 | – | 150–220 m³ behandlet jord | Retur av slam og masser | Gjennom og i urørte masser |
| e1 spunt til −6 og kantsonen | 1,72 / 1,67 / 1,49 | – | c2 og kantsonen | Som c1 | Som c1 |
| e2 peler siste 4 m og spunt til −4 | 1,95 / 1,81 / 1,80 | 1,43 / 1,39 / 1,34 | b1 og c1 | Som c1 | Som b1 og c1 |
| Motfylling 1,0 m på kanalbunnen til v 36 | 1,48 / 1,36 / 1,36 | 0,79 / 0,80 / 0,82 | ca. 60 m³ stein | Utfylling i kanalen | Endrer kanalprofilet |
| Fyllet har φ 35° (ikke et tiltak) | 1,34 / 1,37 / 1,28 | – | – | – | – |

**Valgt: b1, peler under plata de siste 4 m.** Begrunnelsen:

- Det er det eneste alternativet som holder kravet 1,4 med margin for alle tre dybdene på fyllet. Marginen er minst 0,24, mer enn usikkerheten i modellen og følsomheten for lasten (ca. 0,05–0,1 per 5 kPa).
- Det holder også i snittet gjennom trapperommet og med bløt leire.
- Det gir ingen graving under vann utover de ca. 22 m³ som alt er beskrevet.
- **Spunt til −6** (c2) holder med middels leire, men marginen er bare 0,07 med fyll −3,0. I snittet gjennom trapperommet er FS da 1,37. Spunten må forankres og rammes i tidevannssonen ved naboene.
- **Lettfylling** krever 70–139 m³ graving utenfor muren og holder ikke med dypt fyll, unntatt med 2 m (1,42, nesten ingen margin).
- **Jordforbedring** gir omtrent som spunt, men rører mer urørt masse.
- **Motfylling** holder ikke, og endrer kanalen.
- Spunt til −8 er regnet, men søket når ikke under spissen. Det er derfor ikke med.

**Pelene** (`kantsone_resultat.json`, `peler`, AN120, AN126):

- **Lasten:** pelene tar lasten fra plata i sonen ned forbi bruddlegemet: bruddgrense 79,7 kPa over 4 × 17,4 m, og ca. 250 kN fra trapperommet, til sammen ca. 5 800 kN.
- **Negativ friksjon:** fyllet og leira over −5 setter seg og drar pelene ned, ca. 27 kN per pel (37 kN dimensjonerende, β 0,25).
- **Bæreevnen:** stålrør Ø273×10 med friksjon i leira under −5, α 0,6 og motstandsfaktor 1,5. Antallet avhenger av leira:

| Leire | su i middel, −5 til −16,5 | R_d per pel | Antall med spiss −16,5 | Eller 60 peler med spiss | Blokkbrudd |
|---|---|---|---|---|---|
| Middels (grunnlaget) | 33,9 kPa | 134 kN | **60** (ca. 1 010 pelemeter) | −16,5 | 0,20 |
| Bløt | 19,2 kPa | 76 kN | 148 | −22,5 | 0,35 |
| Fast | 48,5 kPa | 191 kN | 38 | −16,5 | 0,14 |

- **Valgt for grunnlaget:** 60 peler med spiss på ca. −16,5 (lengde ca. 16,8 m fra underkant plate). De står i fire rader (v ca. 28,7, 29,9, 31,0 og 31,9) med ca. 1,2 m avstand langs kanten, også under endene av vangene. Med bløt leire blir pelene ca. 22,8 m lange. Blokkbrudd for gruppa er ikke styrende (0,14–0,35), så gruppa har samme kapasitet som enkeltpelene.
- **I stabiliteten** går lasten ned i pelene og ut i leira jevnt langs skaftet fra −5 til spissen. Den delen av skaftet som ligger over en glideflate, gir sin del av lasten tilbake til bruddlegemet. De lokale glideflatene ved kanten (over −5) får hele avlastningen. De dype glideflatene fra muren får en del av lasten tilbake.
- **Sideveis last:** jorda over glideflatene beveger seg lite når FS ≥ 1,4. Med grensetrykket i fyllet (Broms, ca. 3 Kp γ′ z D) blir det ca. 36 kN per pel, med et moment ved det innspente pelehodet som Ø273×10 tåler (M_Rd ca. 234 kNm). Skulle leira over −5 strømme forbi pelene (9 su D), blir momentet ca. 710 kNm. Pelene er ikke dimensjonert for det, fordi kanten da allerede har gått til brudd (AN126). **Det som gjenstår:** når su-profilen fra trykksonderingen foreligger, regnes pelene for sideveis last fra leira over glideflatene med p-y-kurver for bløt leire (Matlock), med jordforskyvningen fra stabilitetsberegningen og innspent pelehode, og grensetrykket 9 su D som øvre grense. Holder ikke Ø273×10, velges grovere rør.
- **Plata over pelene:** pelehodene støpes inn i plata. Plata er 0,3 m (Ø12 c250) også der. Spennet mellom pelene er ca. 1,2 m, og gjennomlokking ved pelehodene (ca. 130 kN per pel) er ikke styrende. Kantsonen trengs ikke.
- **Metoden:**
  - *Boring* omrører leira og gir lavere friksjon (α ca. 0,4–0,5, ca. 20–50 % flere peler).
  - *Ramming* gir vibrasjoner ved natursteinsmuren, tømmerkassen og nabobryggene.
  - *Nedpressing* av skjøtbare stålrør gir α 0,6 og ingen vibrasjoner. Den krever ca. 300–400 kN mothold per pel (2–3 ganger R_d). Plata i landkaret støpes først med utsparinger, og pelene presses mot plata, vangene og midlertidige stag i grunnen. Det er valgt.
  - Arbeidet skjer i krypkjelleren. Fri høyde fra terrenget (ca. 0,0–0,7) til undersiden av gulvet over (ca. +3,0, egenvekt_ifc.json) er ca. 2,0–2,5 m over plata, så pelene presses i korte lengder (ca. 1–1,5 m). Den frie høyden og vibrasjonsgrensene for naboene må måles før metoden låses.
- **Pelene og trapperommet:** pelene står under de nordligste 1,45 m av kassen. Kassen roterer om dem, og fugen er regnet på nytt (`notat_heis.md`, AN125): 84 mm uten og 60 mm med 35 mm forhåndsforskyvning (utnyttelse 0,92). Å flytte pelene ut av kassen (fra v 29,65) holder ikke kanten: FS 1,29 i snitt A og 1,12–1,13 gjennom trapperommet (middels leire, Eurokode-last, varianten «b3» i `kantsone_resultat.json`).
- **Overgangen i plata ved v 28,2:** plata over pelene setter seg nesten ikke, mens plata bak setter seg 19–46 mm nær kanten med faktisk last. På grunn av forskjellen flyter plata langs overgangen. Med plata som bjelke på fjærende grunn (k 275–10 000 kN/m³) blir momentet større enn M_Rd 42,5 kNm/m for alle stivhetene. Plata danner da et flyteledd. Rotasjonen er omtrent setningsforskjellen delt på overgangslengden (2–5 m), ca. 0,01–0,02 rad, og det tåler en plate med så lite armering (x/d 0,05, B500NC). Armeringen føres gjennomgående over overgangen. Vangene får en tilsvarende knekk ved overgangen. De bærer søyler, og armeringen i dem er ikke kjent. **Det som gjenstår:** armeringen i vangene E og F (og C og D) skannes, og skjær og moment i vangene ved overgangen kontrolleres med den målte armeringen.

### Kravet brukes ikke likt for kanten og for de dype glideflatene

1. **Planen når ikke 1,4 for de dype glideflatene med middels leire.** Under karet er FS 1,17–1,45 med Eurokode-last (`notat_glidning.md`), og de dype glideflatene fra muren gjennom landkaret er 1,36–1,43 med pelene. Med bløt leire er de 0,65–1,03. Ingen tiltak i planen løser det. Kanten er pelet til minst 1,64, fordi den lokale mekanismen kan løses lokalt og med kjente midler. Den globale stabiliteten avgjøres av leira, og den er ikke målt.
2. **Tiltakene som kan løse den globale stabiliteten, løser også kanten:**
   - *Lettere last:* med faktisk lagerlast er de dype glideflatene under karet 1,40–1,83. Kanten uten peler er 1,21 / 1,33 / 1,78 for fyll −3,0 / −1,5 / −0,5. Pelene trengs da fortsatt når fyllet går dypt.
   - *Motfylling* ved foten av kanalskråningen: for kanten gir 1,0 m stein til v 36 FS 1,36–1,48 (tabellen over). For de dype glideflatene må den ligge ca. 14 m ut, der de kommer opp. Den er ikke regnet, fordi kanalbunnen der er antatt (AN74).
   - *Jordforbedring* (kalk- og sementpeler i leira): ingen data i grunnlaget gir styrken eller dybden. Den er ikke regnet.
3. **Lavere nyttelast i landkaret** (alternativet som manglet): uten peler og med faktisk last er kanten 1,21–1,78. Kravet 1,4 med Eurokode-last forutsetter lagerlast etter Eurokode (22 kPa vedvarende i landkaret). Begrenses lagerlasten i bygget over landkaret til det som faktisk lagres (ca. 3 kPa), holder kanten med fyll ned til ca. −1,5 bare uten pelene hvis kravet settes for faktisk last. Det krever en vektgrense i driften for cellene i den nordlige delen av bygget, og den må følges opp. Med fyll til −3,0 holder det ikke uansett (1,21).
4. **Pelene er valgt som prisgrunnlag.** Valget låses etter trykksonderingen (tabellen under). Viser den bløt eller sprø leire, må den globale stabiliteten løses først, og pelene vurderes da sammen med det tiltaket.

**NVE-veilederen** (K169) gjelder områder med kvikkleire og jordarter med sprøbruddegenskaper. Sprøbrudd er ikke påvist her. Grunnlaget bruker likevel 1,4 som nivå for nye laster (AN92). For de dype glideflatene er nivået ikke nådd, og trykksonderingen må vise om leira er sprø.

### Hva trykksonderingen og prøvehullene kan endre

Med samme krav (1,4 med Eurokode-last) er dette det minste tiltaket som holder for hvert utfall:

| Utfall | Minste tiltak som holder |
|---|---|
| Fyllet slutter høyere enn ca. −0,5, og leira er fast (su ≥ ca. 30 kPa) | Kantbjelke og plastring (1,89). Pelene sløyfes. |
| Fyllet slutter høyere enn ca. −0,5, og leira er middels | Spunt eller jordforbedring til −4 gir 1,42, nesten uten margin. Pelene beholdes. |
| Fyllet går til −1,5 eller dypere, uansett leire | Pelene (1,64–1,81). Spunt til −6 bare hvis trapperommet ikke ligger i snittet. |
| Fyllet har høyere friksjon (φ 35°) | Endrer lite (1,28–1,37 uten tiltak). Pelene beholdes. |
| Leira er bløt eller sprø (St høy, kvikkleire) | Pelene holder kanten (1,42–1,51), men den globale stabiliteten (0,65–0,82) gjør at hele grunnlaget må vurderes på nytt, med fs etter NVE. |
| Fast grunn eller berg innenfor ca. 20 m | Spissbærende peler, færre eller kortere enn overslaget |

**Det som må måles før valget kan låses:**

- **Ved kanalkanten**, i landkaret mellom vangene C–D og E–F ved v ca. 31–32, to punkter:
  - CPTU til ca. −20 eller stopp. Den gir laggrensen fyll/leire (±0,2 m), qc i fyllet (friksjonsvinkel), su-profilen i leira (Nkt), Bq og antydning til sprøhet, og poretrykket.
  - Én prøveserie med uforstyrrede prøver fra laggrensen til ca. −10. Den gir su, sensitivitet (St, kvikkleire), vanninnhold og densitet.
  - Én totalsondering til berg eller fast grunn, for pelelengden.
- **Ved muren eller under karet**, v ca. 17–22 (der de dype glideflatene går), ett punkt: CPTU med prøveserie ned til ca. −8 eller dypere, for su og sprøhet i leira.
- **Fri høyde i krypkjelleren** over landkaret (til undersiden av gulvet over) og **vibrasjonsgrenser** for naboene og natursteinsmuren, før pelemetoden låses.
- **Foran kanten fra kanalen ved lavvann:** lodding av slammet (tykkelse) og hva skråningen ved kanten består av (stang eller lett sondering langs 2–3 profiler ut til v ca. 38). Modellen har 0,5 m slam med su 3 kPa (AN74).
- **Ved trapperommet**, u ca. 12–17, v ca. 24–30, ett punkt: CPTU til ca. −20 med dissipasjonsforsøk. Den gir su, M og cv for setningen, fugen og helningen av kassen, og laggrensen i snittet gjennom trapperommet. cv avgjør hvor ofte gulvet ved døra til trapperommet må justeres (`notat_heis.md`).
- **Leses ut:** dybden på fyllet, φ i fyllet, su og St i leira, M og cv, og dybden til fast grunn. Med disse settes de nye verdiene inn i `skraaning.json` og `kantsone.json`, og `kjeller_kantsone.py --stability` kjøres på nytt.

### Graving under vann langs kanalkanten

| | 2026-12-10 | Nå |
|---|---|---|
| Kantbjelken, 17,4 × 0,5 × dybden | 4,3 m³ (0,5 m) | 8,7 m³ (1,0 m) |
| Plastringen, slammet graves ut, 17,4 × 1,5 × 0,5 | – | 13,1 m³ |
| Pelene | – | ingen graving |
| **Til sammen** | **4,3 m³** | **ca. 22 m³** |
| ISY 03.3 og søknaden til nå | 10 m³ | 10 m³ |

- **Løsningen gir ca. 12 m³ mer graving under vann enn de ca. 10 m³ som er beskrevet.** Det må med i søknaden til Riksantikvaren, sammen med pelene (60 stk.), som går gjennom urørte masser uten at noe graves ut.
- Plastringen er sikring mot utvasking. Stabiliteten krever den ikke, og den kan gjøres mindre hvis Riksantikvaren krever det.

### Forbehold

- Grunnen er ikke målt. Leira, fyllet og slammet er antatt (AN74). Trykksonderingen avgjør hvilket alternativ som trengs (tabellen over).
- **Pelene** er et overslag (AN120). Friksjonen i leira, dybden til fast grunn og negativ friksjon fra fyllet som setter seg, er ikke målt. Pelenes bidrag som armering gjennom glideflatene er ikke regnet med, og det er en reserve.
- **Spunt og jordforbedring** er regnet som en barriere som glideflatene ikke går gjennom. Forankring og kapasitet er ikke dimensjonert.
- Det er regnet i ett snitt (snitt A), og i snittet gjennom trapperommet med trapperommet som en uendelig lang stripe.
- Søyleposisjonene er ikke brukt. Lastene er snittet over landkaret.

## Tilstanden, og hva som gjøres med den

- **Betongen i vangene** er god og brukes videre. Den eksponerte armeringen ytterst mot elva frihugges, rustbehandles og repareres med mørtel med tilstrekkelig overdekning (K69).
- **Utvaskingen** under randsonen mot elva stoppes av plata og kantbjelken.
- **Den skjeve belastningen** i C–F tas av plata. Søylene flyttes ikke.
- **Punktfundamentene i B** er for små for lasten etter ombyggingen. De støpes inn i plata.
- **Tresøylene uten betongfundament** (RIB) står på plata. De ytre rekkene får betongsøyler (beslutningsloggen 2026-10-02).
- **Fundamentene under tregulvet mot Fjordgata** (RIB: nye fundamenter 2,1 × 2,1 m) ligger i kjelleren og erstattes av plata som såle.
- **Hjørnet mot nordøst** uten fundament: trappegangen står der på plata i landkaret og vangene E og F, og er forankret til dem mot oppdrift (`notat_heis.md`, avsnittet «Trappegangen mot nordøst», 2026-12-19).

## Forbehold

- Bæreevnen er regnet som i `notat_baereevne.md` (Janbu, uten formfaktorer, kontrollert mot RIB). Punktfundamentene er regnet som striper, slik RIBs beregning gjenskapes.
- Lastene er gjennomsnitt over landkaret, fordelt med RIBs lastbredder. Laftveggene er bare med i kontrollen av hele plata.
- Søylene i E og F er antatt å stå like skjevt som i C og D (AN84). Med plata betyr det ingenting.
- Platetykkelse og armering er et overslag. Detaljene og skjøten mot vangene hører til tegningen K-303 og anbudsgrunnlaget.
- Leira under fyllet og setningene er som i `notat_baereevne.md`. Setningsberegningen regner allerede landkaret som jevnt belastet, og det svarer til en plate.

## Svar på spørsmålet

- **Tilstanden er god.** Betongen kan brukes videre. Det trengs reparasjon av eksponert armering mot elva og stans av utvaskingen.
- **Alle fundamentene mot kanalen må forsterkes,** fordi lasten etter ombyggingen er ca. 1,6 ganger den RIB regnet med, og opptil 3,7 ganger det de har båret. Det gjelder vangene C–F og punktfundamentene i B. RIBs utvidelse på 0,4 m er ikke nok.
- **Forsterkningen er en armert plate på 0,3 m i landkaret** som binder vangene og punktfundamentene sammen, med kantbjelke mot kanalen, ca. 48 m³ (revidert 2026-12-20, før 44). Den holder uansett hva fyllet er, innenfor settene i grunnlaget.
- **Kanalkanten holdes av kantbjelken (0,5 × 1,0 m under plata), plastringen (1,5 m ut) og 60 peler under plata de siste 4 m** (2026-12-20). FS er 1,64–1,95 med Eurokode-last for alle tre dybdene på fyllet, også i snittet gjennom trapperommet, mot 0,92–1,18 for kanten i dag. Kantsonen med flyteledd (2026-12-19) holdt ikke og er fjernet. Gravingen under vann blir ca. 22 m³, ca. 12 m³ mer enn de 10 m³ som er beskrevet. Trykksonderingen kan gjøre pelene unødvendige (tabellen i avsnittet om kanalkanten).
- **At vangene har stått i 40 år,** stemmer med fyllparametrene og utelukker settet med koks under vangene. Det beviser ikke bedre parametre, fordi lasten har vært ca. en tredjedel av RIBs.
