# F-01 Fundamentering av søyler

Del av felles grunnlag for kjelleren, versjon 3 (2026-12-03, revidert etter review og S28). Kilde-ID-ene (K…) står i `../kilder.md`, antakelsene (AN…) i `../antakelser.md`, beregningene i `../beregninger/beregninger.md` og mengdene i `../mengder.md`. Gulvet er +1,70 (E-25). **B** er plate 0,70 m som såle (anbefalt), og **A** er ISY-løsningen (prosjekteringslederen) med plate 0,45 m og punktfundamenter. Valget av fundamentering er ikke tatt (B1). Koter i NN2000.

## Omfang

Hvordan søylelastene føres ned i grunnen inne i kjelleren.

## Løsning og krav

- **Beregningen** (beregninger § 2, S16) gir:
  - **Punktfundamenter** etter ISY (2,0 × 2,0 × 0,40 m) er for små for minilagerlast: 190 kPa for den største søylen (758 kN). Under vann (80 kPa) må de være 3,1 m brede.
  - **Vange** under søylerekkene må være 1,3 m (130 kPa) eller 2,2 m (80 kPa) bred.
  - **Plata som stiv såle** gir 58 kPa (0,45 m) eller 66 kPa (0,70 m) og holder også under vann.
- **Anbefaling:** plata som såle, 0,70 m (AN45). Tykkelsen styres av oppdriften. Plata på 0,45 m i ISY holder mot oppdrift bare sammen med fundamenter eller vange. Sammenligningen og den samlede løsningen står i `../notat_fundamentering.md`. Gjennomlokking og bøyning er kontrollert 2026-12-06: utnyttelse 0,36–0,41, og det trengs ingen lokale fortykkelser. RIB kontrollerer.
- **Alternativer som står åpne** (B1, statusmøte 14: «Ingen beslutning»):
  - punktfundamenter eller forsterkning under hver søyle (prosjekteringslederen)
  - vange, en stripe i ett med gulvet, «slik det er gjort ytterst mot kanalen» (Kristian)

  Alternativ A er beregnet med punktfundamenter, slik prosjekteringslederen har regnet. Beregningen viser at de må være større enn i ISY.
- **Eksisterende fundamenter:** de kan ikke regnes som bærende (`../notat_soyler_dybde.md`, 2026-12-06). Søyler som går dypere enn bunnen, kappes over det gamle fundamentet og støpes inn i plata. Fundamentet rives under renseskiktet. De fire ubrukte fundamentene fra 1980 rives (G-03).
- **Byggefasen:** alle søyler stemples opp før det graves ned til bunn grop rundt dem, også de dype (G-02).
- **Søylene i akse 4** står på eller ved natursteinsmuren (AN11) og fundamenteres etter RIBs vurdering (B1, B2).
- **Søyler mot plata** (K-301): søyler som kappes eller er nye, står på fotplate med ankerbolter i plata, uten gjennomføring. Eksisterende betongsøyler som går dypere, støpes inn med dybler, svellering (ISY 05.8) og injeksjonsslange. Tresøyler skiftes. Den innerste søyleraden mot Fjordgata er av stål (statusmøte 13, post 04), og den trenger en tetning som passer for stålprofil.
- **Betong og XPS:** B45 M40 Cl 0,10, XS3. Trykkfast XPS under plata (AN49).

## Endringer mot ISY

I B faller 05.1, 05.11, 05.15 (som er betongen til de samme fundamentene) og 05.29 bort. Plata (P-01) overtar funksjonen.

## Åpne punkter

- B1 og B4.
- AN28: bæreevne under vannspeilet.
