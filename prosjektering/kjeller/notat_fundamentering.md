# Fundamentering av søylene i kjelleren – beslutningsnotat

Beslutningsnotat for hvordan søylelastene i kjelleren i Fjordgata 30 skal føres ned i grunnen (avklaringspunkt B1). Laget 2026-12-03. Byggherren har ingen forutsetning for å mene noe om valget. Notatet skal derfor gi en anbefaling som RIB og prosjekteringslederen kan kontrollere før byggherren godkjenner den.

Koter i NN2000. Gulvet er +1,70 (S28). Tallene kommer fra `beregninger/beregninger.md` § 1–2 (`scripts/kjeller_beregninger.py`) og fra tilleggsoverslag for gjennomlokking, bøyning og oppdrift med fundamenter (2026-12-03). Tilleggsoverslagene ble regnet i samtalen og er gjenskapt 2026-12-06 som `uv run scripts/kjeller_plate_kontroll.py`, med inndata i `beregninger/plate_kontroll.json`. Noen forutsetninger er rekonstruert (søyle 0,3 m, 0,5 % armering, M = qL²/10), og de gir de samme tallene. Antakelsene står i `antakelser.md`. Alt er overslag uten kontroll mot de nasjonale tilleggene (AN27).

## 1. Alternativene

| | 1. Plate som såle | 2. Punktfundamenter (ISY) | 3. Vange |
|---|---|---|---|
| Opphav | Beregningene i felles grunnlag (anbefalt der) | ISY 05.1 og prosjekteringslederen, også «forsterkning under hver søyle» (statusmøte 14) | Kristian: en stripe i ett med gulvet, «slik det er gjort ytterst mot kanalen» (statusmøte 14) |
| Plate | 0,70 m | 0,45 m | 0,45 m |
| Fundamenter | ingen | 25 stk à b × b × 0,40 m | 5 rekker à 19 m, b × 0,40 m |
| Bunn grop | +0,85, flat | +1,10, groper til +0,70 | +1,10, grøfter til +0,70 |

## 2. Sammenligning

**Laster:** største søyle 758 kN i bruddgrense (felt 3,2 × 4,35 m), og største linjelast 173 kN/m. **Revidert 2026-12-06:** med de opptalte lastene og et større felt (ca. 16,5 m²) er største søyle ca. 919 kN (`beregninger/plate_kontroll_resultat.json`).

**Bæreevne:** 80 kPa under vannspeilet (konservativt) og 130 kPa (RIB 13.06.2025), AN28. **Oppdatert 2026-12-04 (`notat_baereevne.md`, AN72):** plata som såle har minst ca. 150 kPa, mens punktfundamenter og vange på +0,85 bare har 18–50 kPa i fyllmasse uten attraksjon. Det styrker anbefalingen om plate som såle.

| Kriterium | 1. Plate som såle | 2. Punktfundamenter | 3. Vange |
|---|---|---|---|
| Grunntrykk og nødvendig størrelse | 66 kPa, utnyttelse 0,51–0,82 | b = 2,4 m (130 kPa) til 3,1 m (80 kPa). ISY har 2,0 m, utnyttelse 1,46–2,37. | b = 1,3 m (130 kPa) til 2,2 m (80 kPa) |
| Følsomhet for usikker bæreevne | liten (stor margin) | stor: størrelsen øker 30 % hvis bæreevnen er 80 kPa | stor: bredden øker 70 % |
| Gjennomlokking, største søyle (overslag, revidert 2026-12-06) | utnyttelse 0,36 innvendig, 0,41 ved muren og i hjørnene | plata 0,83–0,92, men lasten går i fundamentet | som 2 |
| Bøyning i plata (søylestripen, ca. 56 kPa, spenn 5,2 m, revidert 2026-12-06) | ca. 930 mm²/m, mot ca. 4 460 mm²/m rissarmering per retning og side | ca. 1 560 mm²/m | som 2, mindre med vange |
| Oppdrift, ferdig tilstand ved +3,20 og 5 etasjer | 0,85 | 0,74–0,81 | 0,76–0,83 |
| Oppdrift ved +3,35 (Kartverkets øvre estimat) | 0,91 | 0,79–0,87 | 0,82–0,89 |
| Oppdrift med 2 etasjer (3.–5. tatt ned), +3,20 | 0,97 | ca. 0,9 | 0,87–0,97 |
| Betong (plate + fundamenter) | 243 m³, med tennene 243 + 61 = 304 m³ (revidert 2026-12-06) | 156 + 58–95 = 214–251 m³ | 156 + 49–84 = 205–240 m³ |
| Graving (hovedareal + groper eller grøfter) | 447 m³, med tennene 447 + 47 = 494 m³ | 368 + 58–95 = 426–463 m³ | 368 + 49–84 = 417–452 m³, mer hvis grøftesidene raser (entreprenør: × 1,5) |
| Graving under middel høyvann (+0,86) | flaten ingen (bunn +0,85). Tennene: 11 grøfter à 17 m til +0,35 (eller 8 til −0,15), under vann en stor del av tiden | 25 groper til +0,70, under vann 15–33 % av tiden | 95 m grøft til +0,70, samme |
| Støpeetapper | 1 (plata, 10–12 t) | 25 fundamenter + plata | 1 hvis vangen støpes med plata |
| Forskaling og lensing | ingen forskaling, flat bunn som tåler oversvømmelse. Grøftene for tennene graves og støpes i nipp, og sidene kan rase. | groper i vannmettet grunn, lensing per grop | grøfter i vannmettet grunn, lensing langs rekkene |
| Gjenbruk av søyler som går dypt (ca. halvparten, statusmøte 14) | støpes inn (K-301 B), og lasten fordeles uansett | fundament trengs ikke under dem, så det blir færre groper | vangen kan avbrytes ved dem |
| Konflikt med heisgruben (søyle i akse C) | ingen, plata går under | fundamentet kolliderer med gruben | vangen krysser gruben |
| Generell gravedybde (betyr noe for Riksantikvaren) | 0,25 m dypere over hele flaten | grunnere flate, men groper | grunnere flate, men grøfter |

**Oppdriften:** med riktig dimensjonerte fundamenter eller vange holder også plata på 0,45 m, fordi fundamentene gir ekstra vekt. Tidligere sto det i grunnlaget at plata på 0,45 m er for tynn. Det gjelder bare uten fundamentvekten.

## 3. Vurdering

- **Alle tre alternativene kan gjennomføres.** Graving og betong var like store (±10 %) før tennene kom til. Med tennene har plata som såle ca. 494 m³ graving og 304 m³ betong, mot 426–463 m³ og 214–251 m³ for punktfundamentene (revidert 2026-12-06). Glidningen er ikke regnet for alternativ 2 og 3.
- **Plate som såle (1) er minst følsom for det vi ikke vet**, nemlig bæreevnen under vann (G5). Flaten krever ingen graving under middel høyvann, og plata kan støpes i én etappe i nipp. Tennene mot glidning (2026-12-06) går derimot under middel høyvann, i elleve grøfter. Den løser også konflikten med heisgruben. Det koster ca. 0,25 m dypere graving over hele flaten.
- **Vange (3)** er nesten like enkel hvis vangen støpes sammen med plata, og flaten graves 0,25 m grunnere. Grøftene går under middel høyvann, og bredden er svært følsom for bæreevnen (1,3–2,2 m).
- **Punktfundamenter (2)** er mest arbeidskrevende i tidevann: 25 groper og egne støper. I ISY er de for små.

## 4. Anbefaling

**Tillegg 2026-12-04 (glidning, `notat_glidning.md`):** plata som såle kan gli mot elva ved stormflo hvis den ligger på membran eller XPS med PE-folie (FS 0,6–1,3). Anbefalingen gjelder derfor med to krav: ingen glidesjikt under plata, og tverrgående tenner ca. 0,5 m dype, parallelt med Fjordgata. En vange langs søylerekkene B–F hjelper ikke mot glidning, fordi den går i glideretningen.

**Alternativ 1: plate 0,70 m som stiv såle, uten egne fundamenter.** Eksisterende søyler som går dypt, støpes inn (K-301).

**Alternativ 3 (vange med plate 0,45 m) holdes åpent** hvis RIB eller Riksantikvaren vil begrense gravedybden over flaten. Det må da regnes med bæreevne under vann.

Grunnlaget er laget etter alternativ 1 (AN45). Byggherren kan godkjenne anbefalingen når RIB og prosjekteringslederen har svart på spørsmålene under.

**Samlet fundamentløsning (2026-12-06):** etter beregningene 04.–06.12 er alternativ 1 bestemt i alle detaljer prosjektet kan regne ut selv.

| Del | Løsning | Kilde |
|---|---|---|
| Plata | 0,70 m, B45, såle for alle søyler, ingen lokale fortykkelser (gjennomlokking 0,36–0,41) | avsnittet om gjennomlokking under, AN45 |
| Under plata, fra toppen | plata rett på 50 mm XPS 500 uten PE-folie, tapede eller falsede skjøter, renseskikt 0,10 m, bunn grop +0,85 | `notat_xps.md`, AN49 |
| Radon- og fuktsperre | ikke under plata, fordi den ville vært et glidesjikt. Det søkes dispensasjon (B14). | `notat_glidning.md` |
| Tenner mot glidning | elleve tverrgående tenner, rektangulære 0,5 m (tann A), bunn 0,5 m under bunn grop (+0,35), ca. 1,9 m senteravstand, gjennom XPS-en, støpt rett mot jorda. Betong ca. 61 m³, graving ca. 47 m³. Alternativ B: sagtann med bunn 0,3 m og 1:1 mot Fjordgata. Åtte tenner på 1,0 m hvis RIB krever 20 kPa trafikk samtidig med +3,20. Heisgruben (+0,35) kan erstatte tanna den krysser. | `notat_glidning.md`, AN73 |
| Søylene | all søylelast inn i plata. **Revidert 2026-12-09 med Kristians mål:** de 20 målte søylene i akse 9–6 står på fundamenter som ligger over bunn grop. Fundamentene brytes ut, søylene stemples opp og får ny fot i plata (K-301 A eller forlengelse). Bare søylene langs murlinja og i E–G går trolig dypt (AN79). De støpes inn (K-301 B), og kappes over det gamle fundamentet, som rives under renseskiktet. | `notat_soyler_dybde.md` (avsnittet «Kristians mål»), AN66, AN79, AN80 |
| Byggefasen | alle søyler stemples opp, også de dype, før det graves ned til bunn grop rundt dem. Sikringen mot Fjordgata (understøping og stempling) står til karet er koblet til bygget, fordi glidningen med flomåpninger på +2,30 uten bygget er kritisk. Den er ikke regnet med tenner. | `notat_soyler_dybde.md`, `notat_glidning.md`, G-02 |
| Bæreevne og setning | minst 150 kPa dimensjonerende, setning ca. 2–5 cm midt i karet med faktisk last | `notat_baereevne.md`, AN72 |
| Global stabilitet | avhenger av leira. Trykksonderingen avgjør. | `notat_glidning.md` |

**Ikke kontrollert ennå:** tennene er stivere enn plata på XPS og kan få mer av den vertikale lasten. XPS 500 er likevel stiv sammenlignet med grunnen, så lasten fordeler seg trolig jevnt. RIB kontrollerer det når plata regnes på elastisk underlag. Kantisolasjonen (57 m²) og den tapte bakforskalingen med XPS mot muren (111 m²) kan overlappe langs muren. Det avklares når tegningene rettes.

**Prosjekteringslederens forventede innvendinger, og svar:**
- **«Gropa blir 0,25 m dypere over hele flaten.»** Det stemmer. Men prosjekteringslederen regnet selv med «3,45 m ned på søylepunkt», altså ca. +0,65 under taket på ca. +4,10 (AN1). Plata som såle går til +0,85 over flaten. Gropene for punktfundamentene ville gått til +0,70, og etter beregningen må de være 2,4–3,1 m brede, nesten en fjerdedel av arealet. Med tennene er graveomfanget ca. 507 m³ i alt (G-01), mot 444–481 m³ for punktfundamenter i nødvendig størrelse. Det er ca. 5–15 % mer. Tennene graves til +0,35, under middel høyvann, mens gropene for punktfundamentene går til +0,70. Riksantikvaren får se omfanget med tennene 14.12 (deloppgaven om graveomfanget).
- **«Punktfundamentene i ISY er enklere.»** De er for små (utnyttelse 1,46–2,37), og under vann har de bare 18–50 kPa bæreevne i fyllet. De krever 25 groper under middel høyvann. Glidningen må løses også for dem. Gropene kan virke som tenner, men det er ikke regnet.
- **«Vange, slik det er gjort ytterst mot kanalen.»** En vange langs søylerekkene går i glideretningen og hjelper ikke mot glidning. Bredden er følsom for bæreevnen (1,3–2,2 m), og grøftene går til +0,70. Vangen holdes åpen som alternativ 3, men da må glidningen løses for seg (tverrgående tenner).
- **«De dype søylene kan bære selv.»** Nei. Søylelasten i drift er ca. 620 kN dimensjonerende, mot høyst ca. 340 kN for et gammelt fundament (`notat_soyler_dybde.md`).
- **«Oppdriften krever 0,70 m.»** Med de opptalte lastene styrer ikke oppdriften lenger, men glidningen gjør det. Med tenner på 0,5 m trengs 0,70 m. En tynnere plate krever dypere tenner, og gevinsten er ca. 25 m³ graving (avsnittet «Platetykkelsen med de opptalte lastene»).

## Gjennomlokking og bøyning med de opptalte lastene (2026-12-06)

Regnet med `scripts/kjeller_plate_kontroll.py`, med inndata i `beregninger/plate_kontroll.json` og resultatet i `beregninger/plate_kontroll_resultat.json`. Søylelastene hentes fra lastveien for søylene (`soyler_lastvei_resultat.json`): egenvekten av bygget gjennom søylene er 10,7 kPa, og nyttelasten i 1.–5. etasje er 27,5 kPa. Den største av 6.10a og 6.10b gir ca. 55,7 kPa per m² (1,35 G + 1,5 Q, med ψ0 = 1,0 for lager).

| Kontroll | Plate som såle, 0,70 m | ISY-plata, 0,45 m |
|---|---|---|
| Gjennomlokking, innvendig søyle, største felt ca. 3,5 × 4,7 m (V ca. 919 kN, β 1,15) | 0,36 | 0,83 |
| Gjennomlokking, søyle ved muren eller veggen, halvt felt (V ca. 459 kN, β 1,4) | 0,41 | 0,92 |
| Gjennomlokking, hjørnesøyle, kvart felt (V ca. 230 kN, β 1,5) | 0,41 | 0,90 |
| Bøyning i søylestripen, spenn 5,2 m (1,5 × qL²/10 ≈ 226 kNm/m) | ca. 930 mm²/m | ca. 1 560 mm²/m |
| Bøyning ved stormflo +3,20, netto opptrykk mellom søylene (vann − 0,9 × plata) | 6,3 kPa, ca. 100 mm²/m | 11,9 kPa, ca. 330 mm²/m |
| Skjær fra største linjelast 173 kN/m (alt til én side) | 0,53 | 0,80 |
| Rissarmering etter AN40 (200 kg/m³), per retning og side | ca. 4 460 mm²/m | ca. 2 870 mm²/m |

**Heissjakta:** ca. 673 kN på et fotavtrykk på ca. 3 × 3 m. Det gir ca. 75 kPa, eller 101 kPa dimensjonerende, lokalt på plata. Bæreevnen for plata lokalt er 246–586 kPa, og plata har samme tykkelse i gruben (P-01). Kanten av gruben er et sprang i plata. Den må armeres for momentet og skjæret der. Det er en detalj for RIB (K-306).

**Forutsetninger:**
- Kontrollene er uten skjærarmering, og med søyle 0,3 × 0,3 m.
- Armeringsforholdet er 0,5 %. Rissarmeringen gir et høyere forhold, og da øker kapasiteten.
- Kontakttrykket under søylen er ikke trukket fra lasten. Det er på den sikre siden.
- Søylene i akse 4 står 0,1–0,6 m fra den nye veggen, altså nærmere enn d. Derfor er kantomkretsen brukt.
- Bøyningen er regnet for en punktstøttet plate (omvendt flatdekke), der søylestripen tar ca. 1,5 ganger gjennomsnittsmomentet. Lokale topper ved søylene kan være større, men ligger fortsatt under rissarmeringen.
- Plata og nyttelasten i kjelleren gir like stort opptrykk som last og bøyer ikke plata.

**Svar:**
- **Plata på 0,70 m tåler gjennomlokking med god margin** (utnyttelse 0,36–0,41), også ved muren og i hjørnene.
- **Bøyningsarmeringen** (ca. 930 mm²/m i søylestripen) dekkes av rissarmeringen (ca. 4 460 mm²/m per retning og side). Stormflo gir mye mindre bøyning.
- **Det trengs ingen lokale fortykkelser under søylene,** og plata trenger derfor ingen ekstra graving under bunn grop. Forventningen fra 2026-12-03 er bekreftet.
- **Det som styrer armeringen,** er rissvidden i bruksgrensen for den vanntette plata, med last og tvang (temperatur og svinn) samtidig, ikke styrken. Det er ikke regnet her. RIB dimensjonerer det, og kontrollerer at rissarmeringen ikke allerede er brukt opp av tvangen.
- **Tennene mot glidning** (elleve tenner på 0,5 m) stiver av plata, men gir også lokale momenter ved overgangen. RIB tar dem med når plata regnes på elastisk underlag.
- **ISY-plata på 0,45 m** ville klart gjennomlokkingen (0,83–0,92), men med liten margin. Uten fundamenter er den marginal mot oppdrift (utnyttelse 0,96 ved +3,20 og 1,03 ved +3,35, `beregninger.md` § 1).

## Platetykkelsen med de opptalte lastene (2026-12-06)

**Spørsmålet:** kan plata bli tynnere enn 0,70 m når bygget regnes med den opptalte egenvekten, og tennene gir vekt?

**Regnet med** `scripts/kjeller_oppdrift_tykkelse.py`, med inndata i `beregninger/oppdrift_tykkelse.json` og resultatet i `beregninger/oppdrift_tykkelse_resultat.json`. Gulvet ligger fast på +1,70, så en tynnere plate hever underkanten og bunn grop.

- **Oppdriften** regnes som i § 1, med faktor 0,9 på stabiliserende og 1,0 på destabiliserende last. Stabiliserende er:
  - plata og veggene
  - tennene (betongen × 0,9; oppdriften på tennene regnes som destabiliserende)
  - betong som står på plata: deleveggene, heisgruben og heissjakta (1 613 kN; heissjakta skaleres når 3.–5. etasje tas ned)
  - bygget over gjennom søylene, opptalt uten cellevegger og installasjoner (1 888 kN med 5 etasjer, 865 kN med 2)
- **Glidningen** ved +3,20 regnes med tennene, som i `notat_glidning.md`: vekt × 0,9, bare bygget gjennom søylene, friksjon 0,46 og halv mobilisering av den passive motstanden.
- **Gjennomlokkingen** regnes for den største innvendige søylen, og **gravingen** interpoleres mellom bunn +0,85 og +1,10 (`graveplan_resultat.json`).

| Plate | Bunn grop | Oppdrift, verste (+3,35, 2 etasjer) | Glidning +3,20, 11 tenner à 0,5 m, FS (FSd), 10 / 20 kPa | Glidning +3,20, 8 tenner à 1,0 m, FS (FSd), 10 / 20 kPa | Gjennomlokking | Graving hovedareal |
|---|---|---|---|---|---|---|
| 0,50 m | +1,05 | 0,94 | 1,20 (0,84) / 0,95 (0,66) | 1,53 (1,07) / 1,23 (0,86) | 0,68 | 384 m³ |
| 0,55 m | +1,00 | 0,92 | 1,32 (0,92) / 1,05 (0,73) | 1,64 (1,13) / 1,31 (0,90) | 0,57 | 400 m³ |
| 0,60 m | +0,95 | 0,90 | 1,41 (0,97) / 1,12 (0,77) | 1,69 (1,17) / 1,36 (0,93) | 0,48 | 415 m³ |
| 0,65 m | +0,90 | 0,88 | 1,48 (1,02) / 1,17 (0,81) | 1,74 (1,20) / 1,40 (0,96) | 0,41 | 431 m³ |
| **0,70 m** | **+0,85** | 0,87 | 1,54 (1,06) / 1,23 (0,84) | 1,79 (1,23) / 1,44 (0,99) | 0,36 | 446 m³ |

Byggefasen med flomåpninger på +2,30 gir utnyttelse 0,68–0,75 mot oppdrift for alle tykkelsene.

**Vurdering:**
- **Oppdriften styrer ikke lenger tykkelsen.** Med de opptalte lastene er utnyttelsen høyst 0,87 for 0,70 m og 0,94 for 0,50 m, også når 3.–5. etasje tas ned. Det er bedre enn i § 1 (0,97–1,04 for 0,70 m), fordi deleveggene, heissjakta og tennene nå er med. Bygget gjennom søylene er derimot lettere enn RIBs 8,3 kPa når cellevegger og installasjoner trekkes fra.
- **Glidningen styrer.** En tynnere plate er lettere, og ved +3,20 tar oppdriften det meste av vekten.
  - Med elleve tenner på 0,5 m holder bare 0,70 m kravet (FS 1,54, FSd 1,06). 0,65 m gir FS 1,48.
  - Med åtte tenner på 1,0 m holder også 0,50–0,55 m med 10 kPa trafikk (FS 1,53–1,64, FSd 1,07–1,13), men ikke med 20 kPa.
- **Gevinsten er liten:** 0,55 m med åtte tenner på 1,0 m sparer ca. 46 m³ graving over flaten. Men tennene graves da 1,0 m under bunn grop, til ca. 0,00, i alt ca. 68 m³ mot ca. 47 m³ for elleve tenner på 0,5 m. Netto er det ca. 25 m³ mindre graving, og grøftene går dypere under vann.
- **Ikke kontrollert for en tynnere plate:** bøyning og rissvidde i den vanntette plata under vanntrykk og tvang. Byggefasen med flomåpninger før karet er koblet til bygget er heller ikke regnet med tenner. Begge blir verre med en tynnere plate. Oppdriften og glidningen er derfor ikke hele svaret om tykkelsen.

**Anbefaling:** grunnlaget beholder 0,70 m med elleve tenner på 0,5 m. Det er den eneste kombinasjonen med tenner på 0,5 m som holder glidningen. Hvis gravedybden over flaten blir avgjørende for Riksantikvaren, kan 0,55 m med åtte tenner på 1,0 m legges fram for RIB: flaten blir 0,15 m grunnere, men grøftene går til ca. 0,00, og den samlede gravingen blir ca. 25 m³ mindre.

## 5. Spørsmål

Spørsmålene gjelder bare det som ikke kan finnes i kildene eller regnes ut (S19).

**Til RIB (Harboe og Leganger):**

1. Hvilken bæreevne gjelder under vannspeilet, på +0,85, i fyllmasser og løs sand (G5)? Er 80 kPa konservativt nok for en stiv plate? **Regnet av prosjektet 2026-12-04 (`notat_baereevne.md`). RIB kontrollerer.**
2. Godtar RIB plate som såle med de grove kontrollene for gjennomlokking og bøyning her, eller trengs lokale fortykkelser under de største søylene? **Regnet av prosjektet 2026-12-06** (avsnittet «Gjennomlokking og bøyning med de opptalte lastene» under): det trengs ingen fortykkelser. RIB kontrollerer, og vil trolig regne plata på elastisk underlag.
3. Skal XPS ligge under en plate som er såle, og i så fall hvilken trykkfasthet og kryp (AN49)? **Regnet av prosjektet** (`notat_xps.md`, 2026-12-06): 50 mm XPS 500 uten PE-folie, med tennene gjennom. RIB kontrollerer.
4. Kan søyler som går dypere enn bunnen, bære på sine eksisterende fundamenter, eller skal lasten inn i plata (K-301)? **Regnet av prosjektet 2026-12-06** (`notat_soyler_dybde.md`): lasten skal inn i plata. RIB kontrollerer.
5. Hvilket krav til kontroll gjelder (utførelsesklasse, uavhengig kontroll), og kan prosjektets beregninger brukes som grunnlag for kontrollen (S14b)?

**Til prosjekteringslederen (Ole Morten):**

6. Hva ble resultatet av søyleoppmålingen 21.10 (statusmøte 13, post 04)? **Besvart 2026-12-04:** oppmålingen er mottatt (K135). Den gir posisjonene, men ikke materialet.
7. Hvilke søyler går dypere enn ca. +0,6 (statusmøte 14)?
8. Har prosjekteringslederen innvendinger mot å erstatte punktfundamentene i ISY (05.1, 05.11, 05.15, 05.29) med plate som såle? **Forberedt av prosjektet 2026-12-06:** den samlede løsningen og svarene på de forventede innvendingene står i avsnitt 4. Prosjekteringslederen svarer, og byggherren godkjenner deretter.

## 6. Følger når anbefalingen godkjennes

- B1 føres som avklart i beslutningsloggen.
- AN45 blir en beslutning, ikke en antakelse.
- K-101 kan fjerne de stiplede alternativene.
- K-306 (heisgrube) kan tegnes.
- ISY-postene 05.1, 05.11, 05.15 og 05.29 strykes i anbudsgrunnlaget.
