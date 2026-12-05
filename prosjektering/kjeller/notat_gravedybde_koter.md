# Gravedybde, koter og gravevolum – kjelleren i Fjordgata 30

Utregning til graveplanen (K-400) og snittene (K-401, K-402). Den ble laget 2026-12-03 og revidert flere ganger samme dag: etter review av graveplanen, etter review av felles grunnlag, og etter at det ble klart at det bare er ett gulvnivå (S28). Byggherren har bestemt at tallene som finnes, skal brukes, og at utregningen skal vises slik at prosjekteringslederen kan kontrollere den (S4). Fri høyde skal leses av tegningene (S13). Ingenting er målt på stedet (S26).

Koter i NN2000. Antakelsene står med nummer i `antakelser.md`. Alle inndata står med kilde i `tegninger/graveplan_grunnlag.json`, og tallene er regnet med `uv run scripts/kjeller_graveplan.py` (resultat i `tegninger/graveplan_resultat.json`). Fundamentering og oppdrift er beregnet i `beregninger/beregninger.md`.

## 1. Gulvnivå og fri høyde

**Det er ett gulvnivå: +1,70** (E-25, E-5–E-8). Tallene fra rammesøknaden og fra prosjekteringslederen beskriver det samme gulvet, men de måler høyden til forskjellige steder (S28, AN1):

| Høyde | Fra gulv +1,70 til | Kilde |
|---|---|---|
| 2,80 m | underkant etasjeskiller (+4,50), tegnet som en tykk plate uten bjelker under | E-25 (E-26: 2 815) |
| ca. 2,40–2,45 m | underkant bjelker og dragere under 1. etasje («taket»), ca. +4,10–4,15 | IFC «eksisterende» (underkant bjelker +4,29–4,36 i modellens høydesystem, AN20). Ole Morten: 2,45 m (statusmøte 24.11). |

Ole Mortens tall i e-posten 27.11, «vi må ned på 3 m, og 3,45 m ned på søylepunkt», er målt fra taket ved ca. +4,10–4,15. De passer nøyaktig med gulv +1,70 og oppbyggingen i ISY:

- bunn grop: 1,70 − 0,45 − 0,05 − 0,10 = +1,10, dvs. ca. 3,0 m under taket
- bunn fundament: 1,25 − 0,40 − 0,05 − 0,10 = +0,70, dvs. ca. 3,4 m under taket

Andre tall i kildene:

- Kristian mente at 2,20 m kan være nok (24.11).
- «3 m høyde fra tak» (e-post 20.10) og «min. 3,0 m fra OK bunnplate til UK bjelkelag» (plan v02) ville gitt et gulv rundt +1,10–1,50. Det er ikke rammesøknadens nivå.

## 2. Oppbygging under gulvet: to løsninger

| | A: ISY-løsningen (prosjekteringslederen) | B: plate som såle (anbefalt) |
|---|---|---|
| Plate | 0,45 m (ISY 05.14) | 0,70 m (beregninger § 1 og 2, AN45) |
| XPS 500/700 | 0,05 m (ISY 03.10) | 0,05 m |
| Renseskikt av betong | 0,10 m (AN44) | 0,10 m |
| Fundamenter | punktfundamenter 0,40 m under plata (ISY 05.1) | ingen, plata er såle |
| Bunn grop | +1,10 (3,0 m under taket) | +0,85 (3,25 m under taket) |
| Bunn fundament | +0,70 (3,4 m under taket) | samme som bunn grop |
| Bunn heisgrube | −0,10 (grube 1,2 m) | +0,35 (lav grube 0,5 m, AN10) |
| Graveomfang (E-23) | 426 m³ | 460 m³ |

- **Graveplanen og snittene** er tegnet etter B. A er vist med stiplet linje i K-401.
- **B er anbefalt** fordi:
  - plate som såle er minst følsom for den usikre bæreevnen under vann, krever ingen graving under middel høyvann og kan støpes i én etappe (`notat_fundamentering.md`)
  - punktfundamentene i ISY er for små (beregninger § 2)
- **Valget av fundamentering er ikke tatt.** Det avklares i en egen oppgave (B1).

**Drenslag og sand** (ISY 03.7 og 03.8) er erstattet av renseskikt av betong. Drenslag under et vanntett kar har ingen funksjon og blir bare en vannvei. ISY hadde dem bare på 30 og 15 m² (AN44).

## 3. Vannstandene

E-25 oppgir «Normal flo 2,6» og «Normal fjære 0,7». Kartverkets nivåer for Trondheim viser at dette er middel høyvann og middel lavvann over **sjøkartnull**, som ligger 1,74 m under NN2000 (`bakgrunn/kjeller/2026-12-03_kartverket_vannstandsnivaa_trondheim.md`, K129).

| Nivå (Kartverket, Trondheim) | NN2000 | Mot bunn B (+0,85) | Mot bunn A (+1,10) |
|---|---|---|---|
| Middel lavvann | −0,99 | 1,84 under | 2,09 under |
| Middel høyvann | +0,86 | 0,01 over | 0,24 under |
| Høyeste astronomiske tidevann | +1,71 | 0,86 over | 0,61 over |
| Årlig høyvann (stormflo) | +1,87 | 1,02 over | 0,77 over |
| 200-års stormflo i dag | +2,32 | | |
| 200-års stormflo med klimafremskriving (F-04) | +2,86 | | |
| Dimensjonerende vannstand (RIB) | +3,20 | | |
| Øvre estimat (Kartverket) | +3,35 | | |

**Følger** (beregninger § 1, 3 og 5):

- **Bunnen ligger rundt middel høyvann** og står under vann 3–10 % av tiden, og 15–26 % med vær. Fundamentgropene i A står under vann 15–33 % av tiden.
- **Innstrømningen ved springflo** gjennom de permeable murene er så stor (0,1–1 m³/s) at gropa ikke kan holdes tørr. Arbeidet planlegges i nippperioder, og gropa kan fylles ved springflo.
- **Gulvet +1,70** ligger omtrent på høyeste astronomiske tidevann. Karet må være vanntett, slik konseptet forutsetter (A1).

## 4. Eksisterende terreng

Terrenget før gravingen høsten 2026 er bare kjent langs snitt A, mellom akse C og D:

- **E-23 Snitt A eksisterende** (06.02.2026, NN2000) er hovedkilden (AN2).
- **E-25** har en rød stiplet linje med samme form, men 0,1–0,2 m høyere (AN3). Den brukes som øvre grense.

| Akse (v) | 9 (0) | 8 (5,0) | 7 (8,5) | 6 (13,7) | 5 (15,7) | 4 (18,9) | murens ytterside (21,6) |
|---|---|---|---|---|---|---|---|
| Terreng E-23 | +4,50 | +2,88 | +2,48 | +1,79 | +1,37 | +0,96 | ca. +0,7 |
| Gravedybde B (til +0,85) | 3,65 | 2,03 | 1,63 | 0,94 | 0,52 | 0,11 | – |
| Gravedybde A (til +1,10) | 3,40 | 1,78 | 1,38 | 0,69 | 0,27 | 0 | – |

- Mellom akse 8 og ca. 2 m fra Fjordgata ligger terrenget opp mot undersiden av det gamle gulvet, ca. +2,9 (AN4).
- Mot Fjordgata stiger terrenget bratt til +4,5 ved fasaden.
- På tvers (A–G) finnes ingen data. Terrenget er antatt vannrett på tvers (AN5).

**Gravd høsten 2026** (AN22, estimert fra e-postene 13.11, 14.11, 23.11 og 27.11 og statusmøtet 24.11, målt fra taket +4,10):

- «2,5 m høyde» under taket gir ca. +1,60 fra v ≈ 3–4 og ut mot muren. Nærmest Fjordgata ligger nivået på ca. +2,35 (1,70–1,80 m under taket).
- Det tilsvarer ca. 200 m³ fast masse (spenn ca. 150–235 m³), eller ca. 250 m³ løs masse.
- Massene ligger i en dunge i kjelleren og må flyttes og kjøres bort.
- Fra +1,60 gjenstår ca. 0,75 m til bunnen i B, og 0,50 m til bunnen og 0,90 m til fundamentene i A. Det er denne delen som går ned i masser som ikke er undersøkt.

## 5. Gravevolum

**Avgrensning:** innsiden av langveggene (u 0,30–17,35), innsiden av sydveggen mot Fjordgata (v 0,45) og innsiden av natursteinsmuren / ny kjellervegg på E-16 (v 19,45). Arealet er 324 m². Utvidelsen i akse E–G (23,5 m²) har terreng under bunnen, så det blir ingen graving i masser der.

| Del | A, E-23 | B, E-23 | B, E-25 |
|---|---|---|---|
| Hovedareal ned til bunn grop | 368 m³ | 447 m³ | 499 m³ |
| Punktfundamenter, 25 × 2,0 × 2,0 × 0,40 m (bare A; beregningen krever større) | 40 m³ | – | – |
| Heisgrube | 8 m³ | 3 m³ | 3 m³ |
| Graving under vann utenfor muren (ISY 03.3) | 10 m³ | 10 m³ | 10 m³ |
| **Sum** | **426 m³** | **460 m³** | **512 m³** |
| – herav gravd ut høsten 2026 (AN22) | ca. 200 m³ | ca. 200 m³ | ca. 235 m³ |
| Største gravedybde (ved Fjordgata) | 3,05 m | 3,30 m | 3,51 m |

Ikke med i summen:

- arbeidsrom (opsjon, ca. 40–60 m³)
- demontering av natursteinsmuren i akse E–G (ca. 5,3 m lengde)
- trappegangen (A9)
- pumpekum og sluk (C2)

**Sammenligning:**

| Kilde | Volum |
|---|---|
| Dispensasjonssøknaden 2023 (375 m², 3 m, med spunt og skråning ut i Fjordgata) | 471 m³ |
| ISY 03.1 og 03.3 (19.10.2026) | 130 + 10 m³ |
| Masseberegningen i april 2026 | ca. 63 m³ |
| Malen for prising B&S | 65 m³ + 10 m³ stein |
| **Denne utregningen** | **ca. 430–510 m³** |

ISY er skrevet 19.10, før dugnadene. 115 m³ plate / 0,45 m tilsvarer ca. 255 m², og 130 m³ på det arealet gir ca. 0,5 m snittdybde. ISY har trolig regnet fra et antatt nivå under det gamle gulvet, ikke fra terrenget i E-23 (A6, B8). 460 m³ er ca. 830–920 tonn, mot ISY 03.6 «tonn 200».

## 6. Usikkerhet

| Forhold | Virkning | Hvordan det håndteres nå (S26: ingen mål før grunnlaget er ferdig) |
|---|---|---|
| Fundamentering (A eller B) | 426 eller 460 m³ | Egen oppgave (B1) |
| Terreng på tvers (ingen data) | ±20 % | AN5. Graveplanen fra 2023 viser at koten for bunn grop krysser terrenget mellom v 13,7 og 16,9 over bredden, altså ca. ±0,25 m i terrenghøyde, eller ca. ±80 m³. |
| E-23 eller E-25 | +50 m³ | AN2, AN3. E-25 som øvre grense. |
| Takets høyde (+4,05–4,35) | ±0,15 m på dagens gravenivå | AN1. Påvirker bare det som er gravd, ikke graveomfanget. |
| Arbeidsrom | 0 til +60 m³ | Opsjon |
| Heisgrube og pumpekum | ±5 m³ | Heistype (D11), VVS (C2) |

## 7. Risiko som må vurderes av RIB før graving

Beskrevet i G-02 og i beregningene:

1. **Midlertidig oppstempling av bygget.** Søylene mister bæringen når det graves 1–3 m under dagens fundamenter. Det trengs plan for oppstempling, utveksling og rekkefølge.
2. **Sydveggen mot Fjordgata.** Gropa går 3,2–3,6 m ned rett innenfor fasaden. Det beskrives understøping i seksjoner eller en berm (G-02).
3. **Langveggene er natursteinsmur** med ukjent fot. De må understøpes eller avstives over vann, og det trengs setningsmåling hos naboene.
4. **Natursteinsmuren mot elva:** se notatet om natursteinsmuren og beregninger § 4.
5. **Grunnbrudd og utvasking** under murene, og senking av grunnvannet mot nabobryggene (G7, G8).
6. **Oppdrift:** flomåpninger på +2,30 i byggefasen. I ferdig tilstand er plata på 0,70 m OK med 5 etasjer, men blir marginal hvis 3.–5. etasje tas ned (beregninger § 1).
7. **Heisgruben** kolliderer med søylen i akse C. En lav grube reduserer dybden og oppdriften.
