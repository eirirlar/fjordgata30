# Fundamentering av søylene i kjelleren – beslutningsnotat

Beslutningsnotat for hvordan søylelastene i kjelleren i Fjordgata 30 skal føres ned i grunnen (avklaringspunkt B1). Laget 2026-12-03. Byggherren har ingen forutsetning for å mene noe om valget. Notatet skal derfor gi en anbefaling som RIB og prosjekteringslederen kan kontrollere før byggherren godkjenner den.

Koter i NN2000. Gulvet er +1,70 (S28). Tallene kommer fra `beregninger/beregninger.md` § 1–2 (`scripts/kjeller_beregninger.py`) og fra tilleggsoverslag for gjennomlokking, bøyning og oppdrift med fundamenter (2026-12-03). Antakelsene står i `antakelser.md`. Alt er overslag uten kontroll mot de nasjonale tilleggene (AN27).

## 1. Alternativene

| | 1. Plate som såle | 2. Punktfundamenter (ISY) | 3. Vange |
|---|---|---|---|
| Opphav | Beregningene i felles grunnlag (anbefalt der) | ISY 05.1 og prosjekteringslederen, også «forsterkning under hver søyle» (statusmøte 14) | Kristian: en stripe i ett med gulvet, «slik det er gjort ytterst mot kanalen» (statusmøte 14) |
| Plate | 0,70 m | 0,45 m | 0,45 m |
| Fundamenter | ingen | 25 stk à b × b × 0,40 m | 5 rekker à 19 m, b × 0,40 m |
| Bunn grop | +0,85, flat | +1,10, groper til +0,70 | +1,10, grøfter til +0,70 |

## 2. Sammenligning

**Laster:** største søyle 758 kN i bruddgrense (felt 3,2 × 4,35 m), og største linjelast 173 kN/m.

**Bæreevne:** 80 kPa under vannspeilet (konservativt) og 130 kPa (RIB 13.06.2025), AN28. **Oppdatert 2026-12-04 (`notat_baereevne.md`, AN72):** plata som såle har minst ca. 150 kPa, mens punktfundamenter og vange på +0,85 bare har 18–50 kPa i fyllmasse uten attraksjon. Det styrker anbefalingen om plate som såle.

| Kriterium | 1. Plate som såle | 2. Punktfundamenter | 3. Vange |
|---|---|---|---|
| Grunntrykk og nødvendig størrelse | 66 kPa, utnyttelse 0,51–0,82 | b = 2,4 m (130 kPa) til 3,1 m (80 kPa). ISY har 2,0 m, utnyttelse 1,46–2,37. | b = 1,3 m (130 kPa) til 2,2 m (80 kPa) |
| Følsomhet for usikker bæreevne | liten (stor margin) | stor: størrelsen øker 30 % hvis bæreevnen er 80 kPa | stor: bredden øker 70 % |
| Gjennomlokking, største søyle (overslag) | utnyttelse ca. 0,3 | plata ca. 0,7, men lasten går i fundamentet | som 2 |
| Bøyning i plata (netto opptrykk ca. 45 kPa, spenn 5,2 m) | ca. 500 mm²/m, godt innenfor rissarmeringen | ca. 840 mm²/m | som 2, mindre med vange |
| Oppdrift, ferdig tilstand ved +3,20 og 5 etasjer | 0,85 | 0,74–0,81 | 0,76–0,83 |
| Oppdrift ved +3,35 (Kartverkets øvre estimat) | 0,91 | 0,79–0,87 | 0,82–0,89 |
| Oppdrift med 2 etasjer (3.–5. tatt ned), +3,20 | 0,97 | ca. 0,9 | 0,87–0,97 |
| Betong (plate + fundamenter) | 243 m³ | 156 + 58–95 = 214–251 m³ | 156 + 49–84 = 205–240 m³ |
| Graving (hovedareal + groper eller grøfter) | 447 m³ | 368 + 58–95 = 426–463 m³ | 368 + 49–84 = 417–452 m³, mer hvis grøftesidene raser (entreprenør: × 1,5) |
| Graving under middel høyvann (+0,86) | ingen (bunn +0,85) | 25 groper til +0,70, under vann 15–33 % av tiden | 95 m grøft til +0,70, samme |
| Støpeetapper | 1 (plata, 10–12 t) | 25 fundamenter + plata | 1 hvis vangen støpes med plata |
| Forskaling og lensing | ingen forskaling, flat bunn som tåler oversvømmelse | groper i vannmettet grunn, lensing per grop | grøfter i vannmettet grunn, lensing langs rekkene |
| Gjenbruk av søyler som går dypt (ca. halvparten, statusmøte 14) | støpes inn (K-301 B), og lasten fordeles uansett | fundament trengs ikke under dem, så det blir færre groper | vangen kan avbrytes ved dem |
| Konflikt med heisgruben (søyle i akse C) | ingen, plata går under | fundamentet kolliderer med gruben | vangen krysser gruben |
| Generell gravedybde (betyr noe for Riksantikvaren) | 0,25 m dypere over hele flaten | grunnere flate, men groper | grunnere flate, men grøfter |

**Oppdriften:** med riktig dimensjonerte fundamenter eller vange holder også plata på 0,45 m, fordi fundamentene gir ekstra vekt. Tidligere sto det i grunnlaget at plata på 0,45 m er for tynn. Det gjelder bare uten fundamentvekten.

## 3. Vurdering

- **Alle tre alternativene kan gjennomføres** og har like store mengder av betong og graving (±10 %).
- **Plate som såle (1) er minst følsom for det vi ikke vet**, nemlig bæreevnen under vann (G5). Den krever heller ingen graving under middel høyvann og kan støpes i én etappe i nipp. Den løser også konflikten med heisgruben. Det koster ca. 0,25 m dypere graving over hele flaten.
- **Vange (3)** er nesten like enkel hvis vangen støpes sammen med plata, og flaten graves 0,25 m grunnere. Grøftene går under middel høyvann, og bredden er svært følsom for bæreevnen (1,3–2,2 m).
- **Punktfundamenter (2)** er mest arbeidskrevende i tidevann: 25 groper og egne støper. I ISY er de for små.

## 4. Anbefaling

**Tillegg 2026-12-04 (glidning, `notat_glidning.md`):** plata som såle kan gli mot elva ved stormflo hvis den ligger på membran eller XPS med PE-folie (FS 0,6–1,3). Anbefalingen gjelder derfor med to krav: ingen glidesjikt under plata, og tverrgående tenner ca. 0,5 m dype, parallelt med Fjordgata. En vange langs søylerekkene B–F hjelper ikke mot glidning, fordi den går i glideretningen.

**Alternativ 1: plate 0,70 m som stiv såle, uten egne fundamenter.** Eksisterende søyler som går dypt, støpes inn (K-301).

**Alternativ 3 (vange med plate 0,45 m) holdes åpent** hvis RIB eller Riksantikvaren vil begrense gravedybden over flaten. Det må da regnes med bæreevne under vann.

Grunnlaget er laget etter alternativ 1 (AN45). Byggherren kan godkjenne anbefalingen når RIB og prosjekteringslederen har svart på spørsmålene under.

## 5. Spørsmål

Spørsmålene gjelder bare det som ikke kan finnes i kildene eller regnes ut (S19).

**Til RIB (Harboe og Leganger):**

1. Hvilken bæreevne gjelder under vannspeilet, på +0,85, i fyllmasser og løs sand (G5)? Er 80 kPa konservativt nok for en stiv plate? **Regnet av prosjektet 2026-12-04 (`notat_baereevne.md`). RIB kontrollerer.**
2. Godtar RIB plate som såle med de grove kontrollene for gjennomlokking og bøyning her, eller trengs lokale fortykkelser under de største søylene?
3. Skal XPS ligge under en plate som er såle, og i så fall hvilken trykkfasthet og kryp (AN49)?
4. Kan søyler som går dypere enn bunnen, bære på sine eksisterende fundamenter, eller skal lasten inn i plata (K-301)?
5. Hvilket krav til kontroll gjelder (utførelsesklasse, uavhengig kontroll), og kan prosjektets beregninger brukes som grunnlag for kontrollen (S14b)?

**Til prosjekteringslederen (Ole Morten):**

6. Hva ble resultatet av søyleoppmålingen 21.10 (statusmøte 13, post 04)? **Besvart 2026-12-04:** oppmålingen er mottatt (K135). Den gir posisjonene, men ikke materialet.
7. Hvilke søyler går dypere enn ca. +0,6 (statusmøte 14)?
8. Har prosjekteringslederen innvendinger mot å erstatte punktfundamentene i ISY (05.1, 05.11, 05.15, 05.29) med plate som såle?

## 6. Følger når anbefalingen godkjennes

- B1 føres som avklart i beslutningsloggen.
- AN45 blir en beslutning, ikke en antakelse.
- K-101 kan fjerne de stiplede alternativene.
- K-306 (heisgrube) kan tegnes.
- ISY-postene 05.1, 05.11, 05.15 og 05.29 strykes i anbudsgrunnlaget.
