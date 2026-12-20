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
| Bøyning i plata (søylestripen, ca. 56 kPa, spenn 5,2 m, revidert 2026-12-06) | ca. 940 mm²/m, mot ca. 4 460 mm²/m rissarmering per retning og side | ca. 1 570 mm²/m | som 2, mindre med vange |
| Oppdrift, ferdig tilstand ved +3,20 og 5 etasjer | 0,85 | 0,74–0,81 | 0,76–0,83 |
| Oppdrift ved +3,35 (Kartverkets øvre estimat) | 0,91 | 0,79–0,87 | 0,82–0,89 |
| Oppdrift med 2 etasjer (3.–5. tatt ned), +3,20 | 0,97 | ca. 0,9 | 0,87–0,97 |
| Betong (plate + fundamenter) | 243 m³, med tennene 243 + 61 = 304 m³ (revidert 2026-12-06) | 156 + 58–95 = 214–251 m³ | 156 + 49–84 = 205–240 m³ |
| Graving (hovedareal + groper eller grøfter) | 447 m³, med tennene 447 + 47 = 494 m³ | 368 + 58–95 = 426–463 m³ | 368 + 49–84 = 417–452 m³, mer hvis grøftesidene raser (entreprenør: × 1,5) |
| Graving under middel høyvann (+0,86) | flaten ingen (bunn +0,85). Tennene: 10 grøfter à 17 m til +0,10 og understøpingen av sydveggen til +0,10 (fra 2026-12-20, eller 7 grøfter og understøpingen til −0,15), under vann ca. 30–50 % av tiden | 25 groper til +0,70, under vann 15–33 % av tiden | 95 m grøft til +0,70, samme |
| Støpeetapper | 1 (plata, 10–12 t) | 25 fundamenter + plata | 1 hvis vangen støpes med plata |
| Forskaling og lensing | ingen forskaling, flat bunn som tåler oversvømmelse. Grøftene for tennene graves og støpes i nipp, og sidene kan rase. | groper i vannmettet grunn, lensing per grop | grøfter i vannmettet grunn, lensing langs rekkene |
| Gjenbruk av søyler som går dypt (ca. halvparten, statusmøte 14) | støpes inn (K-301 B), og lasten fordeles uansett | fundament trengs ikke under dem, så det blir færre groper | vangen kan avbrytes ved dem |
| Konflikt med heisgruben (søyle i akse C) | ingen, plata går under | fundamentet kolliderer med gruben | vangen krysser gruben |
| Generell gravedybde (betyr noe for Riksantikvaren) | 0,25 m dypere over hele flaten | grunnere flate, men groper | grunnere flate, men grøfter |

**Oppdriften:** med riktig dimensjonerte fundamenter eller vange holder også plata på 0,45 m, fordi fundamentene gir ekstra vekt. Tidligere sto det i grunnlaget at plata på 0,45 m er for tynn. Det gjelder bare uten fundamentvekten.

## 3. Vurdering

- **Alle tre alternativene kan gjennomføres.** Graving og betong var like store (±10 %) før tennene kom til. Med tennene har plata som såle ca. 494 m³ graving og 304 m³ betong, mot 426–463 m³ og 214–251 m³ for punktfundamentene (revidert 2026-12-06). Glidningen er ikke regnet for alternativ 2 og 3.
- **Plate som såle (1) er minst følsom for det vi ikke vet**, nemlig bæreevnen under vann (G5). Flaten krever ingen graving under middel høyvann, og plata kan støpes i én etappe i nipp. Tennene mot glidning (2026-12-06) går derimot under middel høyvann, i ti grøfter (elleve før 2026-12-19). Den løser også konflikten med heisgruben. Det koster ca. 0,25 m dypere graving over hele flaten.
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
| Tenner mot glidning | ti tverrgående tenner, rektangulære 0,5 m (tann A), bunn 0,75 m under bunn grop (+0,10, fra 2026-12-20), ca. 1,79 m senteravstand, gjennom XPS-en, støpt rett mot jorda, med understøpingen av sydveggen som første nøkkel (2026-12-19, `notat_glidning.md`, avsnittet «Tennene ved veggene»). Betong ca. 77 m³, graving ca. 64 m³. Alternativ B: sagtann med bunn 0,3 m og 1:1 mot Fjordgata. Sju tenner på 1,0 m hvis ψ0 for trafikk i NS-EN 1990 NA er 1,0 (`notat_glidning.md`, «Alternativer og valg»). Heisgruben (+0,35) kan erstatte tanna den krysser. | `notat_glidning.md`, AN73 |
| Søylene | all søylelast inn i plata. **Revidert 2026-12-09 med Kristians mål:** de 20 målte søylene i akse 9–6 står på fundamenter som ligger over bunn grop. Fundamentene brytes ut, søylene stemples opp og får ny fot i plata (K-301 A eller forlengelse). Bare søylene langs murlinja og i E–G går trolig dypt (AN79). De støpes inn (K-301 B), og kappes over det gamle fundamentet, som rives under renseskiktet. | `notat_soyler_dybde.md` (avsnittet «Kristians mål»), AN66, AN79, AN80 |
| Byggefasen | alle søyler stemples opp, også de dype, før det graves ned til bunn grop rundt dem. Sikringen mot Fjordgata (understøping og stempling) står til karet er koblet til bygget, fordi glidningen med flomåpninger på +2,30 uten bygget er kritisk. Den er ikke regnet med tenner. | `notat_soyler_dybde.md`, `notat_glidning.md`, G-02 |
| Bæreevne og setning | minst 150 kPa dimensjonerende, setning ca. 2–5 cm midt i karet med faktisk last | `notat_baereevne.md`, AN72 |
| Global stabilitet | avhenger av leira. Trykksonderingen avgjør. | `notat_glidning.md` |

**Ikke kontrollert ennå:** tennene er stivere enn plata på XPS og kan få mer av den vertikale lasten. XPS 500 er likevel stiv sammenlignet med grunnen, så lasten fordeler seg trolig jevnt. RIB kontrollerer det når plata regnes på elastisk underlag. Kantisolasjonen (57 m²) og den tapte bakforskalingen med XPS mot muren (111 m²) kan overlappe langs muren. Det avklares når tegningene rettes.

**Prosjekteringslederens forventede innvendinger, og svar:**
- **«Gropa blir 0,25 m dypere over hele flaten.»** Det stemmer. Men prosjekteringslederen regnet selv med «3,45 m ned på søylepunkt», altså ca. +0,65 under taket på ca. +4,10 (AN1). Plata som såle går til +0,85 over flaten. Gropene for punktfundamentene ville gått til +0,70, og etter beregningen må de være 2,4–3,1 m brede, nesten en fjerdedel av arealet. Med tennene er graveomfanget ca. 507 m³ i alt (G-01), mot 444–481 m³ for punktfundamenter i nødvendig størrelse. Det er ca. 5–15 % mer. Tennene graves til +0,10 (fra 2026-12-20, før +0,35), under middel høyvann, mens gropene for punktfundamentene går til +0,70. Riksantikvaren får se omfanget med tennene 14.12 (deloppgaven om graveomfanget).
- **«Punktfundamentene i ISY er enklere.»** De er for små (utnyttelse 1,46–2,37), og under vann har de bare 18–50 kPa bæreevne i fyllet. De krever 25 groper under middel høyvann. Glidningen må løses også for dem. Gropene kan virke som tenner, men det er ikke regnet.
- **«Vange, slik det er gjort ytterst mot kanalen.»** En vange langs søylerekkene går i glideretningen og hjelper ikke mot glidning. Bredden er følsom for bæreevnen (1,3–2,2 m), og grøftene går til +0,70. Vangen holdes åpen som alternativ 3, men da må glidningen løses for seg (tverrgående tenner).
- **«De dype søylene kan bære selv.»** Nei. Søylelasten i drift er ca. 620 kN dimensjonerende, mot høyst ca. 340 kN for et gammelt fundament (`notat_soyler_dybde.md`).
- **«Oppdriften krever 0,70 m.»** Med de opptalte lastene styrer ikke oppdriften lenger, men glidningen gjør det. Med tenner på 0,5 m trengs 0,70 m. En tynnere plate krever dypere tenner, og gevinsten er ca. 25 m³ graving (avsnittet «Platetykkelsen med de opptalte lastene»).

## Gjennomlokking og bøyning med de opptalte lastene (2026-12-06)

Regnet med `scripts/kjeller_plate_kontroll.py`, med inndata i `beregninger/plate_kontroll.json` og resultatet i `beregninger/plate_kontroll_resultat.json`. Søylelastene hentes fra lastveien for søylene (`soyler_lastvei_resultat.json`): egenvekten av bygget gjennom søylene er 10,7 kPa, og nyttelasten i 1.–5. etasje er 27,5 kPa. Den største av 6.10a og 6.10b gir ca. 55,7 kPa per m² (1,35 G + 1,5 Q, med ψ0 = 1,0 for lager).

| Kontroll | Plate som såle, 0,70 m | ISY-plata, 0,45 m |
|---|---|---|
| Gjennomlokking, innvendig søyle, største felt ca. 3,5 × 4,7 m (V ca. 921 kN, β 1,15) | 0,36 | 0,83 |
| Gjennomlokking, søyle ved muren eller veggen, halvt felt (V ca. 461 kN, β 1,4) | 0,41 | 0,92 |
| Gjennomlokking, hjørnesøyle, kvart felt (V ca. 231 kN, β 1,5) | 0,41 | 0,90 |
| Bøyning i søylestripen, spenn 5,2 m (1,5 × qL²/10 ≈ 226 kNm/m) | ca. 940 mm²/m | ca. 1 570 mm²/m |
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
- **Bøyningsarmeringen** (ca. 940 mm²/m i søylestripen, 930 før deleveggene ble rettet 2026-12-19) dekkes av rissarmeringen (ca. 4 460 mm²/m per retning og side). Stormflo gir mye mindre bøyning.
- **Det trengs ingen lokale fortykkelser under søylene,** og plata trenger derfor ingen ekstra graving under bunn grop. Forventningen fra 2026-12-03 er bekreftet.
- **Det som styrer armeringen,** er rissvidden i bruksgrensen for den vanntette plata, med last og tvang (temperatur og svinn) samtidig, ikke styrken. Det er ikke regnet her. RIB dimensjonerer det, og kontrollerer at rissarmeringen ikke allerede er brukt opp av tvangen.
- **Tennene mot glidning** (ti tenner på 0,5 m) stiver av plata, men gir også lokale momenter ved overgangen. RIB tar dem med når plata regnes på elastisk underlag.
- **ISY-plata på 0,45 m** ville klart gjennomlokkingen (0,83–0,92), men med liten margin. Uten fundamenter er den marginal mot oppdrift (utnyttelse 0,96 ved +3,20 og 1,03 ved +3,35, `beregninger.md` § 1).

## Platetykkelsen med de opptalte lastene (2026-12-06)

**Spørsmålet:** kan plata bli tynnere enn 0,70 m når bygget regnes med den opptalte egenvekten, og tennene gir vekt?

**Regnet med** `scripts/kjeller_oppdrift_tykkelse.py`, med inndata i `beregninger/oppdrift_tykkelse.json` og resultatet i `beregninger/oppdrift_tykkelse_resultat.json`. Gulvet ligger fast på +1,70, så en tynnere plate hever underkanten og bunn grop.

- **Oppdriften** regnes som i § 1, med faktor 0,9 på stabiliserende og 1,0 på destabiliserende last. Stabiliserende er:
  - plata og veggene
  - tennene (betongen × 0,9; oppdriften på tennene regnes som destabiliserende)
  - betong som står på plata: deleveggene, heisgruben og heissjakta (1 613 kN; heissjakta skaleres når 3.–5. etasje tas ned)
  - bygget over gjennom søylene, opptalt uten cellevegger og installasjoner (1 888 kN med 5 etasjer, 865 kN med 2)
- **Glidningen** ved +3,20 regnes med tennene, som i `notat_glidning.md`: vekt × 0,9, bare bygget gjennom søylene, friksjon 0,46, blokken mellom nøklene og understøpingen av sydveggen som første nøkkel. Den passive motstanden foran den siste tanna er ikke med (revidert 2026-12-19).
- **Gjennomlokkingen** regnes for den største innvendige søylen, og **gravingen** interpoleres mellom bunn +0,85 og +1,10 (`graveplan_resultat.json`).

| Plate | Bunn grop | Oppdrift, verste (+3,35, 2 etasjer) | Glidning +3,20, understøpingen og 10 tenner à 0,75 m, FS (FSd), 10 / 20 kPa | Glidning +3,20, understøpingen og 7 tenner à 1,0 m, FS (FSd), 10 / 20 kPa | Gjennomlokking | Graving hovedareal |
|---|---|---|---|---|---|---|
| 0,50 m | +1,05 | 0,92 | 1,49 (0,95) / 1,18 (0,73) | 1,60 (1,03) / 1,28 (0,79) | 0,68 | 384 m³ |
| 0,55 m | +1,00 | 0,90 | 1,55 (0,99) / 1,23 (0,76) | 1,66 (1,06) / 1,33 (0,82) | 0,57 | 400 m³ |
| 0,60 m | +0,95 | 0,88 | 1,61 (1,03) / 1,28 (0,79) | 1,71 (1,10) / 1,37 (0,84) | 0,48 | 415 m³ |
| 0,65 m | +0,90 | 0,86 | 1,66 (1,07) / 1,33 (0,82) | 1,76 (1,13) / 1,41 (0,87) | 0,41 | 431 m³ |
| **0,70 m** | **+0,85** | 0,85 | **1,72 (1,10)** / 1,37 (0,84) | 1,81 (1,16) / 1,45 (0,89) | 0,36 | 446 m³ |

Glidningen er regnet med plasseringen i `notat_glidning.md` (avsnittet «Tennene ved veggene»), uten passiv motstand foran den siste tanna og med γQ 1,3 på trafikken i FSd (fra 2026-12-20). Den gjeldende kombinasjonen, +3,20 med 10,5 kPa, gir 1,70 (1,08) for 0,70 m. Før 2026-12-20 sto det tenner à 0,5 m uten γQ i tabellen (FS 1,61 (1,11) for 0,70 m), og før det elleve tenner (FS 1,54 (1,06) med den gamle metoden).

Byggefasen med flomåpninger på +2,30 gir utnyttelse 0,67–0,73 mot oppdrift for alle tykkelsene (0,69–0,75 med tenner på 0,5 m).

**Vurdering:**
- **Oppdriften styrer ikke lenger tykkelsen.** Med de opptalte lastene er utnyttelsen høyst 0,85 for 0,70 m og 0,92 for 0,50 m (revidert 2026-12-20 med ti tenner à 0,75 m og understøpingen til +0,10, før 0,87 og 0,95), også når 3.–5. etasje tas ned. Det er bedre enn i § 1 (0,97–1,04 for 0,70 m), fordi deleveggene, heissjakta og tennene nå er med. Bygget gjennom søylene er derimot lettere enn RIBs 8,3 kPa når cellevegger og installasjoner trekkes fra.
- **Glidningen styrer.** En tynnere plate er lettere, og ved +3,20 tar oppdriften det meste av vekten.
  - Med understøpingen og ti tenner på 0,75 m holder 0,70 m kravet med margin (FS 1,70, FSd 1,08 med trafikklasten 10,5 kPa og γQ, `notat_glidning.md`), og 0,65 m så vidt med 10 kPa (FS 1,66, FSd 1,07). Med 0,70 m kan ca. 404 kN tas bort fra karet før kravet brytes (`notat_glidning.md`, avsnittet «Tennene ved veggene»).
  - Med tenner på 1,0 m (understøpingen ned til −0,15 og sju tenner) holder også 0,50–0,55 m med 10 kPa trafikk (FS 1,60–1,66, FSd 1,03–1,06), men ikke med 20 kPa.
- **Gevinsten er liten:** 0,55 m med tenner på 1,0 m sparer ca. 46 m³ graving over flaten. Men tennene graves da 1,0 m under bunn grop, til ca. 0,00, i alt ca. 60 m³ mot ca. 64 m³ for ti tenner på 0,75 m, og understøpingen av sydveggen må ned til ca. −0,15, under vann. Netto er det ca. 50 m³ mindre graving, og grøftene og understøpingen går dypere under vann.
- **Ikke kontrollert for en tynnere plate:** bøyning og rissvidde i den vanntette plata under vanntrykk og tvang. Byggefasen med flomåpninger før karet er koblet til bygget er heller ikke regnet med tenner. Begge blir verre med en tynnere plate. Oppdriften og glidningen er derfor ikke hele svaret om tykkelsen.

**Anbefaling:** grunnlaget beholder 0,70 m med tenner på 0,75 m: fra 2026-12-19 ti tenner med understøpingen av sydveggen som første nøkkel (`notat_glidning.md`, avsnittet «Tennene ved veggene»). 0,65 m holder så vidt, men uten margin for vekt som tas bort. Hvis gravedybden over flaten blir avgjørende for Riksantikvaren, kan 0,55 m med tenner på 1,0 m legges fram for RIB: flaten blir 0,15 m grunnere, men grøftene går til ca. 0,00, understøpingen av sydveggen til ca. −0,15, og den samlede gravingen blir ca. 50 m³ mindre.

## Deleveggene: bærende, avstivende eller ballast? (2026-12-19, revidert 2026-12-20)

**Spørsmålet:** må deleveggene (V-03, de svarte veggene i E-16) være bærende og avstive karet, eller kan noen av dem være lettvegger når søylene bærer dekket?

**Regnet med** `uv run scripts/kjeller_delevegger.py`. Inndata står i `beregninger/delevegger.json` og resultatet i `beregninger/delevegger_resultat.json`. Veggene leses fra `tegninger/tegninger_grunnlag.json`. Glidningen regnes med `sliding()` i `kjeller_beregninger.py`, med tennene som valgt (`notat_glidning.md`, avsnittet «Tennene ved veggene»): med friksjonen under understøpingen av sydveggen, uten passiv motstand foran den siste tanna, og med 10,5 kPa trafikk samtidig med +3,20 (15 kPa etter N200 × ψ0 0,7, AN113). Oppdriften regnes som i `kjeller_oppdrift_tykkelse.py`. Scriptet kontrollerer tre ting: at summen av veggene gir vekten i lastkjeden (921 kN), at det gjenskaper oppdriften for plata på 0,70 m, og at vekten som kan fjernes, stemmer med et eget søk på FS og FSd.

**Veggene:** E-16 har også en vegg mellom heisen og trappa (v ≈ 9,6, u 2,85–5,44, 2,6 m). Den manglet i mengdene og på K-100 og er lagt til. Deleveggene er da 52,6 m, 147,4 m², 36,8 m³ og 921 kN (`mengder.md` V-03). Lastkjeden regner med samme tall (`egenvekt_etter.json`).

| Funksjon | Resultat | Konklusjon |
|---|---|---|
| **Bærer dekket eller søylelaster** | All søylelast går inn i plata. Gjennomlokkingen har utnyttelse 0,36–0,41 (avsnittet over). Unntaket er heissjakta i betong fra 1. etasje (byggherren 2026-12-06, AN77). Den står på veggene rundt heisen i kjelleren: 9,1 m, ca. 675 kN fra sjakta over og ca. 159 kN egenvekt. Det gir ca. 92 kN/m mot plata og ca. 0,37 MPa i veggen. | Veggene rundt heisen er bærende. De andre bærer ikke. |
| **Avstiver ytterveggene** | Bare tre korte veggstumper (0,5–0,6 m, med dør ved siden av) møter en yttervegg. Sydveggen og langveggen i øst har ingen tverrvegger. Største frie lengde er 2,3–6,8 ganger vegghøyden, så ytterveggene bærer i høyden uansett. Sydveggen holder som utkraget fra plata. Momentet ved foten er ca. 59 kNm/m (79 med 20 kPa), som gir utnyttelse 0,43 (0,57) av rissarmeringen og 0,42 (0,52) i skjær. Langveggene får bare vanntrykket, med utnyttelse 0,04–0,05 (AN94). | Ingen av deleveggene trengs som avstivning. |
| **Vekt mot oppdrift** | Utnyttelsen er høyst 0,85 med alle veggene og 0,91 med bare veggene rundt heisen (+3,35, 2 etasjer). | Styrer ikke. |
| **Vekt mot glidning** | Se tabellen under. | En del av vekten trengs. |
| **Brann og innbrudd** | Brannkonseptet krever EI 60 A2-s1,d0 for skillende bygningsdeler, men ikke betong (`bakgrunn/brann/2026-02-16_brannkonsept_bkl3_tek17.txt`). Kjelleren er ikke endelig avklart der. Ingen kilde krever tunge vegger av hensyn til innbrudd. | Betong oppfyller brannkravet. Brann og innbrudd styrer ikke valget. |

**Glidning ved +3,20 per variant** (revidert 2026-12-20 med γQ 1,3 på trafikken og tennene til +0,10). Tabellen viser FS og FSd med 10,5 kPa trafikk og uten passivt ledd. Tallene i parentes er med passivt ledd.

| Variant | Delevegger i betong | FS | FSd | Vekt som kan fjernes før kravet brytes | Uten friksjonen under understøpingen, FS (FSd) | Oppdrift, verste |
|---|---|---|---|---|---|---|
| Alle veggene i betong (valgt) | 921 kN | 1,70 (1,78) | 1,08 (1,15) | 404 kN, ca. 65 m² vegg | 1,56 (1,00) | 0,85 |
| Endeveggene som lettvegger (44 m², 276 kN), opsjon | 645 kN | 1,61 (1,69) | 1,03 (1,08) | 128 kN, ca. 20 m² vegg | 1,47 (0,94) | 0,87 |
| Bare veggene rundt heisen i betong | 159 kN | 1,45 (1,52) | 0,93 (0,97) | −358 kN: kravet brytes | 1,31 (0,84) | 0,91 |

Med full trafikk samtidig med +3,20 (15 kPa, ψ0 = 1,0) er FS 1,53 og FSd 0,96 med alle veggene og tennene som valgt. Det tilfellet er omtalt under.

**Svar:**
- **(a) Betong av konstruktive grunner:** veggene rundt heisen, 9,1 m, 25,5 m² og 159 kN. Det er deler av veggene i akse B og C og tverrveggene på v ≈ 9,6 og 12,1. De bærer heissjakta og må være betong uansett.
- **(b) Vegger som bare gir vekt:** de andre veggene, 43,5 m, 121,9 m² og 762 kN. De bærer ikke og avstiver ikke. Glidningen har en margin på ca. 404 kN (ca. 65 m² vegg), så ca. 358 kN av de 762 kN må stå.
- **Endeveggene som lettvegger (276 kN) holder** med valgt glidning. Det er ca. 128 kN margin igjen. Det er en opsjon i planen, forutsatt at de andre vektveggene står som ballast.
- **(c) Vekten regnes bare med fordi den er varig.** Glidningen regner ikke med vekt som kan fjernes i levetiden (cellevegger og installasjoner, `notat_glidning.md`). Vektveggene er derfor permanent ballast:
  - De er skravert på K-100.
  - De føres i FDV med teksten «Permanent ballast mot glidning av karet. Skal ikke rives, åpnes vesentlig eller byttes til lettere vegg uten ny beregning av glidningen.»
- **Toppen av veggene** trenger ikke kiles mot dekket for bæring, unntatt heissjakta, som går videre opp. Om fugen mot dekket må være tett av hensyn til brann, avgjør brannrådgiveren.

### Alternativer og valg (2026-12-20)

**Valget:** alle deleveggene i betong, 250 mm, med vektveggene som permanent ballast. Endeveggene på lagerblokkene kan bli lettvegger som opsjon, med ca. 128 kN margin. Valget er tatt av prosjektet (S45).

**Begrunnelse:**
- Ballastveggene krever ingen endring i resten av planen. Gulvet blir på +1,70 som i arkitektens tegninger og rammetillatelsen. Heisen, trappa, dørene og fugen mot trapperommet blir som tegnet, og det graves ikke mer under vann.
- Ulempen er at veggene ikke kan fjernes eller byttes til lette vegger ved senere ombygging uten ny beregning.
- Betong oppfyller brannkravet (EI 60). Ingen kilde krever annen veggtype.
- Prosjektet har ingen enhetspriser. Derfor er valget tatt på mengder og konsekvenser, ikke på pris.

**Alternativene** er regnet med samme script, under `alternativer_uten_ballast` i resultatet. Vekten av vektveggene (762 kN) er trukket fra. Da er FS 1,45 og FSd 0,93. Det er søkt hvor mye av hvert tiltak som trengs for at FS ≥ 1,5 og FSd ≥ 1,0. Søket bruker vekten som kan fjernes fra `sliding()`, uten avrunding. Mengdene kommer i tillegg til grunnlaget, og vektveggene kan da bli lettvegger.

| Tiltak | Hvor mye | Betong | Armering | Graving under middel høyvann | Oppdrift, verste | Konsekvens |
|---|---|---|---|---|---|---|
| **Valgt: vektveggene i betong, merket som ballast** | 121,9 m² vegg | 30,5 m³ | ca. 6 100 kg | 0 | 0,85 | Tosidig forskaling på 122 m² vegg. Låser senere ombygging av lagerplanen. |
| Opsjon: endeveggene som lettvegger | −44 m² vegg | −11 m³ | −2 200 kg | 0 | 0,87 | 128 kN margin igjen. Resten av vektveggene er fortsatt ballast. |
| (a) **Hovedalternativ:** plata 5 cm tykkere oppover, støpt i ett med plata | 0,05 m (0,041 trengs), plate 0,75 m, gulv +1,75 | 17,4 m³ (434 kN, 358 kN trengs) | ca. 3 500 kg (AN40) | 0 | 0,87 | Se konsekvensene under. Varig, og fri veggtype. Margin ca. 76 kN. |
| (a') Samme vekt som påstøp | 0,05 m | 17,4 m³ | ca. 700 kg (AN105) | 0 | 0,87 | En påstøp kan fjernes. Den må merkes i FDV og blir like låst som veggene. |
| (a2) Plata tykkere nedover, gulvet fast på +1,70 | +0,11 m (0,81 m) | 37 m³ | ca. 7 300 kg | 37 m³ | 0,87 | Bunn grop og tennene senkes ca. 0,11 m over hele flaten. Mer graving i urørte masser. |
| (b) Dypere tenner (ti) | +0,27 m (1,02 m, bunn ca. −0,17) | 23 m³ | ca. 4 600 kg | 23 m³ | 0,88 | Grøftene står under middelvann og støpes under vann. Flere tenner hjelper ikke, fordi blokken mellom nøklene styrer (FS 1,45 med 12 og 14 tenner). |
| (c) Dypere understøping av sydveggen | ca. 2,3 m dypere, til ca. −2,2 | 24 m³ | – | 24 m³ | – | Ikke gjennomførbart under muren mot Fjordgata. Overslag der bare vekten er regnet. Forkastet. |
| (d) Vekt et annet sted i karet | ca. 360 kN | 14 m³ | – | 0 | – | Sokler, benker eller fortykket gulv lokalt. Like låst som ballastveggene. Ingen gevinst. |
| (e) Reserveplasseringen i `notat_glidning.md`: understøpingen og sju tenner à 1,0 m til −0,15 | sju tenner i stedet for ti | – | – | ca. 2 m³ mindre | – | Uten vektveggene er FS 1,55 og FSd 0,99, så kravet brytes (27 kN). Gir ikke fri veggtype. |

Oppdrift er utnyttelsen ved +3,35 med 2 etasjer. Uten vektveggene og uten tiltak er den 0,91. Alle alternativene holder oppdriften.

**Konsekvensene av hovedalternativet (a), gulv på +1,75:**
- **Takhøyden:** høyden under bjelkene (+4,10, AN1) går fra ca. 2,40 til ca. 2,35 m. Rammetillatelsen sier «funksjonell takhøyde» uten tall. TEK17 § 12-7 krever romhøyde tilpasset funksjonen, og 2,4 m gjelder boenheter (`bakgrunn/lovverk/tek17_12-7_rom_oppholdsareal.md`).
- **Dørene:** dørhøyden mot dragerne blir 5 cm mindre.
- **Trapperommet:** ved døra blir det et fast sprang på ca. 5 cm, i tillegg til setningsforskjellen der (`notat_heis.md`). Trappegangen regnes slik at gulvet kan ligge på +1,70 eller et høyere gulv uten at kassen blir tyngre.
- **Heisgruben:** innvendig bunn og topphøyden flyttes 5 cm, eller plata under gruben gjøres tynnere.
- **Arkitektens tegninger:** kotene på E-25 og E-16, som rammetillatelsen bygger på, må endres.
- **Gevinsten:** veggtypen kan velges fritt, og lagerplanen kan endres senere. Det sparer 30,5 m³ veggbetong og 122 m² tosidig forskaling mot 17,4 m³ i plata.

**Hvis ψ0 i det nasjonale tillegget er 1,0** (full trafikk samtidig med +3,20, ikke kontrollert mot kilden, AN113):
- Med tennene som valgt holder glidningen da ikke, heller ikke med alle veggene (FS 1,53, FSd 0,96).
- Løsningen er reserveplasseringen med understøping og tenner à 1,0 m til −0,15 (`notat_glidning.md`, «Alternativer og valg»). Med den og 15 kPa er tallene:
  - med alle veggene: FS 1,61 og FSd 1,01, med bare 55 kN margin
  - med endeveggene som lettvegger: kravet brytes med 220 kN
  - uten vektveggene: kravet brytes med 707 kN
- **Valget står da fortsatt,** men nesten alle vektveggene må stå (ca. 707 kN av 762 kN), og opsjonen med lettvegger i endeveggene faller bort.

**Forbehold:**
- **Søyleposisjonene er ikke målt nøyaktig** (de måles i naboprosjektet). Etter IFC og oppmålingen står søylene C-4a, C-6, C-7 og C-8 i veggen i akse C (0,01–0,03 m fra senterlinja), og C-4b står 0,16 m fra den. De støpes inn i veggen, eller veggen brytes rundt dem. Konklusjonen endres ikke, fordi plata bærer søylene. Står en søyle i heisrommet, må heisen og veggene rundt vurderes på nytt.
- **Trapperommet mot nordøst** (V-04) er ikke med i V-03 og er ikke regnet her. Det er en lett kasse med bevegelsesfuge mot karet, og den står på plata i landkaret med 792 kN (hele trapperommet fra v 24,12. Tallet beholdes bevisst: kassen er 682 kN og stripen ca. 110 kN som en del av karet, så summen er den samme, og det skal ikke rettes til 682; `notat_heis.md`, avsnittet «Trappegangen mot nordøst»). Vekten står i landkaret (`beregninger.md` § 10) og er ikke med i glidningen av karet. Det er på den sikre siden.
- **Marginene** gjelder glidningen og vektene i `notat_glidning.md` slik de er nå. Endres noe av det, regnes variantene på nytt med `kjeller_delevegger.py`.
- Ytterveggene er kontrollert grovt, uten rissvidde. Stålspenningen i sydveggen er ca. 140–180 MPa i bruk. RIB kontrollerer rissvidden i den vanntette veggen.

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
