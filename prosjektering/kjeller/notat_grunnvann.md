# Grunnvann i gropa – permeabilitet, demping og forsinkelse

Notat 2026-12-07, revidert samme dag etter review. Spørsmålet er hvor permeable murene og massene er (G1), og om grunnvannet i gropa følger sjøen, og med hvor stor forsinkelse (G2). Svaret brukes til tre ting:
- om grøftene for tennene (+0,35) og bunnen av gropa (+0,85) kan graves og støpes tørt ved lavvann
- tidevannsvinduene i byggetiden (`beregninger/beregninger.md` § 3)
- grunnvannet på land ved stormflo og lavvann, som glidningen og den globale stabiliteten antar (AN73, AN74)

Koter i NN2000.

## Kildene

- **Ingen målinger** av grunnvann eller permeabilitet ved Fjordgata 30. Det skal ikke måles før grunnlaget er ferdig (S26).
- **Massene:** sandig, grusig fyll med koks, kull, tegl og fyllittskifer, løst til middels fast lagret (AN65, AN71). Fyllet går ned til ca. −1,5 (−0,5 til −3,0), og under ligger silt og leire (AN74).
- **Permeabilitet:** 10⁻³–10⁻² m/s for tørrmur med hulrom og slikt fyll (AN29). Det er et anslag ut fra massetypen. Her er også 3 · 10⁻² m/s regnet med.
- **Kommunens rapport fra bryggerekken** (R.890, 1993, K133) sier om Kjøpmannsgata: «Grunnvannet vil følge vannstanden i havna» og «må forventes å stå opp mot kote 3 ved høyvann». Høydesystemet er et eldre system (ca. 0,5–0,9 m over NN2000, ut fra terrenget). Det er en generell vurdering, ikke en måling.
- **Observasjoner:** floa står inn under brygga, og det var uvanlig høy vannstand ved stormfloa i november (e-postene 27.10, 29.10 og 05.11.2026). Vannstanden i grunnen er ikke målt.

## Modell

Regnet med `scripts/kjeller_grunnvann.py`, med inndata i `beregninger/grunnvann.json`, resultatet i `beregninger/grunnvann_resultat.json` og figuren `beregninger/grunnvann.png`.

- **Grunnvannet i fyllet** regnes som en fri vannflate som reagerer på sjøen ved en rand, og endringen sprer seg innover etter diffusjonslikningen (Ferris), med D = k · b / Sy. Numerikken er kontrollert mot den analytiske løsningen.
- **To plasseringer av randen:**
  - ved kanalkanten (v ≈ 32,2), som ved lavvann
  - ved muren (v ≈ 21,6), fordi floa står inn under brygga ved høyvann (AN36). Det er den ugunstige for gropa.
- **Variantene:** permeabilitet k 10⁻³, 3 · 10⁻³, 10⁻² og 3 · 10⁻² m/s, vannførende tykkelse b = 2 m og magasinkoeffisient Sy 0,1 og 0,25 (AN78).
- **Sjøen:** Kartverkets prognose for april–september 2027 (som § 3), med 10 døgn innkjøring som ikke telles. Stormflo opp til +3,20 med varighet (standardavvik) 6, 12, 24 og 48 timer, på middels tidevann og springtidevann.
- **Krav for tørr grøft:** grunnvannet må stå minst 0,2 m under bunnen. «Med vær» legger til 0,4 m oppstuving hele tiden, som i § 3.
- **Forenklinger:**
  - Strømningen er regnet bare i én retning. Vann fra sidene langs nabobryggene gir mindre demping, og dekkes delvis av varianten med randen ved muren.
  - Tilsig fra land, regn og elveflom er ikke med (AN18, AN78).

## Resultat: tidevannet i gropa

Hver celle viser andel av variasjonen i sjøen, forsinkelse og høyeste grunnvann i perioden.

**Randen ved kanalkanten:**

| k (m/s) | Sy | Gropa ved muren | Midt i gropa | Gropa ved Fjordgata |
|---|---|---|---|---|
| 0.001 | 0,10 | 47 % / 1,5 t / 0,70 | 28 % / 2,5 t / 0,38 | 16 % / 3,7 t / 0,19 |
| 0.001 | 0,25 | 30 % / 2,3 t / 0,42 | 14 % / 4,0 t / 0,16 | 8 % / 6,0 t / 0,03 |
| 0.003 | 0,10 | 64 % / 0,8 t / 1,00 | 47 % / 1,5 t / 0,70 | 33 % / 2,2 t / 0,46 |
| 0.003 | 0,25 | 50 % / 1,3 t / 0,75 | 31 % / 2,3 t / 0,43 | 19 % / 3,3 t / 0,23 |
| 0.01 | 0,10 | 77 % / 0,5 t / 1,24 | 66 % / 1,0 t / 1,04 | 57 % / 1,5 t / 0,88 |
| 0.01 | 0,25 | 67 % / 0,7 t / 1,06 | 51 % / 1,3 t / 0,78 | 37 % / 2,0 t / 0,54 |
| 0.03 | 0,10 | 93 % / 0,3 t / 1,50 | 90 % / 0,7 t / 1,44 | 87 % / 0,8 t / 1,40 |
| 0.03 | 0,25 | 80 % / 0,5 t / 1,28 | 70 % / 1,0 t / 1,11 | 62 % / 1,3 t / 0,97 |

**Randen ved muren** (floa inn under brygga):

| k (m/s) | Sy | Gropa ved muren | Midt i gropa | Gropa ved Fjordgata |
|---|---|---|---|---|
| 0.001 | 0,10 | 89 % / 0,2 t / 1,43 | 51 % / 1,3 t / 0,77 | 29 % / 2,5 t / 0,41 |
| 0.001 | 0,25 | 83 % / 0,3 t / 1,33 | 35 % / 2,2 t / 0,49 | 15 % / 3,8 t / 0,18 |
| 0.003 | 0,10 | 93 % / 0,2 t / 1,51 | 67 % / 0,8 t / 1,06 | 48 % / 1,3 t / 0,73 |
| 0.003 | 0,25 | 90 % / 0,2 t / 1,45 | 54 % / 1,2 t / 0,83 | 33 % / 2,2 t / 0,46 |
| 0.01 | 0,10 | 96 % / 0,0 t / 1,56 | 80 % / 0,5 t / 1,28 | 67 % / 1,0 t / 1,06 |
| 0.01 | 0,25 | 94 % / 0,2 t / 1,52 | 70 % / 0,7 t / 1,12 | 52 % / 1,2 t / 0,80 |
| 0.03 | 0,10 | 99 % / 0,0 t / 1,60 | 93 % / 0,3 t / 1,51 | 90 % / 0,5 t / 1,44 |
| 0.03 | 0,25 | 96 % / 0,0 t / 1,56 | 82 % / 0,5 t / 1,32 | 71 % / 0,8 t / 1,12 |

**Andel av tiden grøftebunnen (+0,35) er tørr med 0,2 m margin, uten / med værtillegg 0,4 m,** og andel av tiden bunnen av gropa (+0,85) er tørr ved muren:

| k (m/s) | Sy | Ved muren | Midt i gropa | Ved Fjordgata | Bunn grop ved muren |
|---|---|---|---|---|---|
| 0.001 | 0,10 | 75 % / 40 % | 92 % / 32 % | 100 % / 16 % | 100 % |
| 0.001 | 0,25 | 90 % / 33 % | 100 % / 12 % | 100 % / 0 % | 100 % |
| 0.003 | 0,10 | 68 % / 44 % | 75 % / 40 % | 87 % / 35 % | 100 % |
| 0.003 | 0,25 | 74 % / 41 % | 88 % / 34 % | 99 % / 21 % | 100 % |
| 0.01 | 0,10 | 65 % / 45 % | 67 % / 44 % | 70 % / 42 % | 98 % |
| 0.01 | 0,25 | 67 % / 44 % | 73 % / 41 % | 83 % / 37 % | 99 % |
| 0.03 | 0,10 | 62 % / 46 % | 63 % / 46 % | 63 % / 46 % | 93 % |
| 0.03 | 0,25 | 64 % / 45 % | 66 % / 44 % | 68 % / 43 % | 97 % |
| **Randen ved muren:** | | | | | |
| 0.001 | 0,10 | 63 % / 46 % | 73 % / 41 % | 90 % / 33 % | 94 % |
| 0.001 | 0,25 | 64 % / 46 % | 85 % / 36 % | 100 % / 14 % | 96 % |
| 0.003 | 0,10 | 62 % / 46 % | 67 % / 44 % | 74 % / 41 % | 93 % |
| 0.003 | 0,25 | 63 % / 46 % | 71 % / 42 % | 87 % / 35 % | 94 % |
| 0.01 | 0,10 | 62 % / 47 % | 64 % / 45 % | 67 % / 44 % | 92 % |
| 0.01 | 0,25 | 62 % / 47 % | 66 % / 44 % | 72 % / 42 % | 92 % |
| 0.03 | 0,10 | 62 % / 47 % | 62 % / 46 % | 63 % / 46 % | 91 % |
| 0.03 | 0,25 | 62 % / 47 % | 64 % / 46 % | 66 % / 44 % | 92 % |

Medianen av de tørre vinduene med margin er ca. 8–10 timer ved muren.

## Resultat: stormflo og lavvann

| Rand ved v | k (m/s) | Sy | Høyeste grunnvann ved Fjordgata | Grunnvann ved Fjordgata når sjøen faller forbi +2,2 | Største forskjell Fjordgata − muren | Største netto vannkraft mot karet (kN) |
|---|---|---|---|---|---|---|
| 32.2 | 0.001 | 0,10 | 2,10 | 0,82–2,00 | 0,88 | 63 |
| 32.2 | 0.001 | 0,25 | 1,58 | 0,28–1,37 | 0,73 | 26 |
| 32.2 | 0.003 | 0,10 | 2,50 | 1,58–2,45 | 0,87 | 76 |
| 32.2 | 0.003 | 0,25 | 2,19 | 0,95–2,11 | 0,90 | 69 |
| 32.2 | 0.01 | 0,10 | 2,79 | 2,29–2,60 | 0,67 | 70 |
| 32.2 | 0.01 | 0,25 | 2,57 | 1,75–2,50 | 0,85 | 74 |
| 32.2 | 0.03 | 0,10 | 3,08 | 2,50–2,59 | 0,39 | 64 |
| 32.2 | 0.03 | 0,25 | 2,84 | 2,38–2,61 | 0,64 | 70 |
| 21.6 | 0.001 | 0,10 | 2,30 | 1,37–2,24 | 1,53 | 101 |
| 21.6 | 0.001 | 0,25 | 1,84 | 0,76–1,76 | 1,63 | 63 |
| 21.6 | 0.003 | 0,10 | 2,66 | 1,89–2,49 | 1,21 | 99 |
| 21.6 | 0.003 | 0,25 | 2,38 | 1,48–2,31 | 1,48 | 104 |
| 21.6 | 0.01 | 0,10 | 2,88 | 2,29–2,51 | 0,82 | 79 |
| 21.6 | 0.01 | 0,25 | 2,72 | 1,99–2,50 | 1,12 | 92 |
| 21.6 | 0.03 | 0,10 | 3,10 | 2,39–2,48 | 0,76 | 72 |
| 21.6 | 0.03 | 0,25 | 2,92 | 2,34–2,51 | 0,78 | 78 |

Glidningsberegningen regner med netto vannkraft 179, 315 og 409 kN for etterslep 0,5, 1,0 og 1,5 m (land på +3,20).

**Lavvann:** ved Fjordgata står grunnvannet opptil 1,47 m over laveste sjø i prognoseperioden (−1,71).

## Vurdering

- **Grunnvannet i gropa følger sjøen, men dempet og forsinket, og hvor mye avhenger av permeabiliteten og av hvor sjøen møter fyllet.** Når sjøen står inn til muren, følger grunnvannet ved muren sjøen nesten fullt (83–99 %). Lenger inn i gropa er det dempet. R.890 («følger vannstanden i havna») stemmer med de mest permeable variantene.
- **Bunnen av gropa (+0,85)** er tørr 91–100 % av tiden ved muren. Det er omtrent som i § 3 (10 % under vann) når sjøen står inn til muren. § 3 er altså ikke vesentlig konservativ der, men inne i gropa er det tørrere.
- **Grøftene for tennene (+0,35)** er tørre med 0,2 m margin 62–90 % av tiden ved muren i vanlig vær, med median tørt vindu ca. 8–10 timer. Midt i gropa og mot Fjordgata er de oftere tørre. Med værtillegg på 0,4 m faller det til 33–47 % ved muren. **Grøftene kan trolig graves og støpes tørt ved lavvann** i rolig vær og nipp, én eller noen få om gangen. Ved pålandsvind eller lavtrykk vil grøftene nærmest muren stå i vann. Planlegg dem etter værvarselet.
- **Stormflo og glidning:** den største netto vannkraften mot karet i modellen er ca. 104 kN, mot 179–409 kN i glidningsberegningen. Med de mest permeable variantene kan grunnvannet ved Fjordgata nå ca. +3,1, men da er forskjellen mot muren liten. **Forutsetningene i glidningen (AN73) er på den sikre siden.** En stormflo på flere døgn eller elveflom gir høyere grunnvann. Derfor beholdes +3,20 under hele plata for oppdriften.
- **Lavvann og global stabilitet:** modellen gir inntil ca. 1,5 m høyere grunnvann enn sjøen ved Fjordgata. Den globale stabiliteten antok 1,0 m ved 20-års lavvann. Det er nå regnet også med 1,5 m (`notat_glidning.md`), og det endrer FS med høyst 0,01. Glideflatene går i leira, der poretrykket ikke er regnet.
- **Innstrømningen (§ 5)** er regnet med vannstanden i sjøen. Nær muren følger grunnvannet sjøen nesten fullt, så § 5 står.
- **Usikkerheten er stor.** Permeabiliteten er et anslag, og hvor sjøen møter fyllet varierer med tidevannet. **Vannloggen fra prøvehullet** (arbeidsinstruksen) eller et peilerør gjennom ett springflodøgn avgjør. Den bør tas så tidlig som mulig når arbeid er tillatt, og før grøftene planlegges i detalj.

## Følger for grunnlaget

- **AN18** endres: grunnvannet følger tidevannet, nær muren nesten fullt og lenger inn dempet og forsinket. For oppdrift og stabilitet beholdes «følger sjøen».
- **§ 3 (tidevannsvinduer):** omtrent riktig nær muren, konservativ inne i gropa.
- **AN73** (etterslep 0,5–1,5 m med land på +3,20) er bekreftet som konservativ.
- **AN74** og skråningsberegningen har fått en tilstand med 1,5 m etterslep ved lavvann.
- **Tann A:** grøftene graves i tørt ved lavvann i rolig vær, de nærmest muren i nipp.
- **Kontroll:** geotekniker eller RIB, og vannloggen fra prøvehullet.
