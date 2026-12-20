# Glidning og horisontal stabilitet av karet

> **Kjellerkonseptet er betinget av trykksonderingen (2026-12-20, revidert etter tredje kontrollrunde).** Svaret avhenger av hvordan leiras styrke tolkes. Er middels leire (20 + 1,5 kPa/m) midlere skjærstyrke, holder bare **kar på peler** 1,4 med karakteristisk nyttelast og γQ 1,3, og marginen er liten (1,46–1,51, med pelene under utvidelsen og stripen som armering). Det krever innspente pelehoder i plata. Er den aktiv skjærstyrke, slik trykksonderingen gir den, **holder ingen vei med middels leire**. Kar på peler trenger da aktiv su ca. 1,35 × middels (ca. 27 + 2,0 kPa/m ved laggrensen fyll/leire). Pelene ved kanten alene trenger ca. 1,8 × middels (ca. 36 + 2,7 kPa/m). Grensene hviler på anslåtte faktorer for anisotropi, som må måles i prøveserien. Kar på peler er fortsatt prisgrunnlaget. Trykksonderingen bør gjøres før mer detaljprosjektering. Se «Tiltak for de dype glideflatene».

**Revidert 2026-12-04:** første versjon regnet bare glidning på et vannrett plan under plata. Geometrien mot kanalen og global stabilitet med glideflater gjennom leira er lagt til (avsnittene «Geometri» og «Global stabilitet» nederst). Vinklene 1,4° og 19,6° i E-25 er helningen på en landgang ned til en flytebrygge ved normal flo og fjære, ikke helningen på grunnen.

Notat 2026-12-04. Spørsmålet er om karet, altså plata som såle med veggene, kan forskyve seg horisontalt mot elva, særlig ved stormflo og fallende tidevann, og hva som trengs for å hindre det. Byggherren har bedt om en grundig undersøkelse. Beregningen står i `beregninger/beregninger.md` § 7 og `scripts/kjeller_beregninger.py` (funksjonen `sliding`), med inndata i `beregninger/inndata.json` (`glidning`) og resultatene i `beregninger/resultat.json` (`7_glidning`). Koter i NN2000. Plata er 0,70 m som såle (alternativ B).

## Hvorfor karet kan gli

- **Karet holder igjen Fjordgata.** Gata ligger på ca. +4,6 og bunn grop på +0,85. Veggen mot Fjordgata (V-01 mot understøpingen) tar jord- og trafikktrykk over ca. 3,75 m.
- **Elvesiden holder lite igjen.** Utenfor natursteinsmuren ligger terrenget på ca. +0,7, under bunnen av karet. Det er ingen jordmasse foran karet som kan gi mottrykk, bare natursteinsmuren, som grunnlaget forutsetter at ikke belastes.
- **Friksjonen under plata er det som holder igjen.** Den er vekten minus oppdriften ganget med friksjonstallet. Ved stormflo tar oppdriften det meste av vekten.
- **Glideflaten under plata bestemmer friksjonen.** Grunnlaget har membran (radon- og fuktsperre) og XPS under plata, og begge gir lav friksjon.

## Kilder for friksjonen

| Glideflate | Friksjon | Kilde |
|---|---|---|
| XPS mot membranark (HI-ark) | ca. 0,3 | Koren, Kilar og Azinović 2016, forsøk ved 50 kPa |
| XPS-sett på avrettingsbetong med PE-folie | 0,41–0,52 (statisk), 0,37–0,41 (glidende) | samme, tabell 3 |
| XPS-sett på avrettingsbetong uten PE-folie | 0,49–0,60 (statisk), 0,46–0,57 (glidende) | samme, tabell 3 |
| To lag PE-folie på sand | ca. 0,8 (østerriksk retningslinje ÖVBB), målt 0,5–0,9 | Holschemacher og Löber 2019, bare sammendrag og tabellfragmenter lest |
| Membran mot betong | regn med «svært liten» friksjon, eller 0 | praksis fra fagforum |
| Betong støpt på jord eller ru renseskikt | tan φ ≈ 0,58 (φ = 30°) | Eurokode 7, prinsippet om at friksjonsvinkelen mot jord støpt på stedet er lik jordas friksjonsvinkel |

Spennet er stort, og forsøkene er få. Beregningen bruker fire verdier: 0,30 (membran, konservativt), 0,41 (XPS med PE), 0,60 (XPS rett på renseskikt) og 0,577 (glideplan i jorda). Materialfaktoren 1,25 på friksjonen (FSd) er tatt med som i norsk praksis. RIB kontrollerer faktorene etter Eurokode 7 og det nasjonale tillegget.

## Forutsetninger

- **Vekt:**
  - plata 6 080 kN
  - veggene 1 539 kN
  - egenvekten av bygget over 2 390 kN (§ 1)
  - til sammen W = 10 009 kN
  - nyttelast er ikke regnet med, siden den kan være borte
- **Oppdrift:** vanntrykket mot underkant plate (+1,00) er middelet av hodet på landsiden og sjøsiden.
- **Jordtrykk mot veggen mot Fjordgata,** 17,05 m bred:
  - fyll med φ = 30°, tyngde 18 kN/m³ over grunnvannet og γ′ = 8 kN/m³ under
  - aktivt (Ka = 0,33) og i hvile (K0 = 0,50)
  - trafikklast 10 og 20 kPa
  - grunnvannet på landsiden gir vanntrykk
- **Netto vanntrykk** mot elva oppstår når grunnvannet på landsiden henger etter sjøen ved fallende tidevann. Etterslepet er ukjent fordi permeabiliteten ikke er avklart, så det er regnet med 0,5, 1,0 og 1,5 m. **Regnet 2026-12-07** (`notat_grunnvann.md`): den største netto vannkraften mot karet ved stormflo er ca. 104 kN i modellen for grunnvannet, mot 179–409 kN med forutsetningene her (land på +3,20, etterslep 0,5–1,5 m). Forutsetningene er derfor på den sikre siden.
- **Ikke regnet med:** natursteinsmuren, friksjon mot veggene langs nabobyggene, mottrykk, og lastene fra bygget over horisontalt. Det er reserver eller usikkerheter, ikke noe det kan bygges på.

## Resultat: sikkerhetsfaktor mot glidning

FS er karakteristisk, holdende delt på skyvende, med aktivt jordtrykk. Tallet i parentes er jordtrykk i hvile. Trafikklasten er 10 kPa.

| Tilstand | N (kN) | Membran 0,30 | XPS med PE 0,41 | XPS på renseskikt 0,60 | Ru renseskikt, glideplan i jorda |
|---|---|---|---|---|---|
| Normal vannstand og middel høyvann | 10 009 | 3,2 (2,2) | 4,4 (2,9) | 6,4 (4,3) | 6,2 (4,1) |
| +2,30 | 5 493 | 1,9 (1,3) | 2,6 (1,7) | 3,8 (2,5) | 3,6 (2,4) |
| +2,80 (200-års stormflo 2100) | 3 756 | 1,4 (0,9) | 1,9 (1,3) | 2,7 (1,8) | 2,6 (1,8) |
| **+3,20 (dimensjonerende)** | **2 366** | **0,9 (0,6)** | **1,3 (0,8)** | **1,8 (1,2)** | **1,8 (1,2)** |
| Fallende tidevann fra +3,20, etterslep 0,5 m | 3 235 | 1,0 (0,7) | 1,4 (1,0) | 2,0 (1,5) | 2,0 (1,4) |
| Fallende tidevann, etterslep 1,0 m | 4 103 | 1,1 (0,8) | 1,5 (1,1) | 2,3 (1,7) | 2,2 (1,6) |
| **Byggefase, flomåpninger +2,30, uten bygget** | 2 293 | **0,8** | **1,1** | 1,6 | 1,5 |

Med trafikklast 20 kPa blir FS ca. 20 % lavere. På +3,20 med glideplan i jorda blir den 1,4 (0,9).

**Tann eller vange som fører glideplanet ned i jorda:** når tenner går gjennom glidesjiktet og ned i grunnen, følger jorda mellom tennene med karet. Glideplanet går da i jorda, på tennenes dybde, og jordas egen vekt øker normalkraften (N + γ′ · A · dybde). Trafikklast 10 kPa:

| Tilstand | Ingen tann | Tann 0,5 m | Tann 1,0 m |
|---|---|---|---|
| +3,20 | 1,8 (1,2) | 2,3 (1,6) | 2,7 (1,8) |
| Fallende tidevann, etterslep 0,5 m | 2,0 (1,4) | 2,3 (1,6) | 2,5 (1,8) |
| +3,20 med trafikklast 20 kPa | 1,4 (0,9) | 1,8 (1,2) | 2,2 (1,4) |

Forutsetningen er at tennene står tett nok til at jorda mellom dem følger med, grovt med avstand under 3–4 ganger dybden. **Tennene må gå på tvers av glideretningen**, det vil si parallelt med Fjordgata (langs aksene 9–4). En vange under søylerekkene B–F går langs glideretningen og hjelper ikke mot glidning.

## Avstanden mellom tennene (2026-12-06)

**Spørsmålet:** tabellen over forutsetter at jorda mellom tennene følger med karet. Det krever grovt en avstand under 3–4 ganger dybden, altså 1,5–2 m for tenner på 0,5 m. Den første anbefalingen hadde 3–4 m. Står tennene for langt fra hverandre, glir plata over jorda mellom dem, og motstanden blir friksjonen under plata pluss den passive motstanden foran hver tann.

**Metode** (`sliding` i `scripts/kjeller_beregninger.py`, inndata `tenner` og `vekt_opptalt` i `inndata.json`, resultatet under `tenner_to_mekanismer` i `resultat.json`). Den laveste av to mekanismer gjelder:
- **(a) blokk:** glideplanet går i jorda på tennenes dybde, med tan φ · (N + γ′ · A · dybde).
- **(b) friksjon og passiv motstand:** μ · N under plata (0,46, glidende friksjon mot XPS uten PE-folie), pluss passiv motstand foran hver tann. Den passive motstanden er Kp · (N/A · d + ½ γ′ d²) · 17,05 m, og bare halvparten regnes med, fordi den trenger mer forskyvning enn friksjonen før den virker. Det er antatt og ikke begrunnet med forsøk.
- **Det skyvende** er det samme som over, med jordtrykk i hvile, økt til tennenes dybde.
- **FS** er karakteristisk. **FSd** har γM 1,25 på tan φ, både i friksjonen, i Kp og i jordtrykket i hvile.
- **Avstanden** er senteravstanden med tenner i begge ender av plata (19 m / (antall − 1)).
- **Vekten** regnes i fire varianter. I de opptalte er bare den delen av bygget over som går gjennom søylene inn i plata, med (ca. 83 %, AN46):
  - RIBs generelle egenvekter fra § 1 (10 009 kN), som tabellene over bruker
  - opptalt egenvekt etter ombyggingen uten cellevegger og installasjoner, som kan fjernes i levetiden (11 112 kN), med faktor 0,9 og uten
  - hele den opptalte egenvekten (`beregninger.md` § 10–11), med samme fradrag for langveggene

  Ved +3,20 tar oppdriften ca. 7 640 kN. Derfor gir 10 % feil i vekten 25–30 % feil i N. Faktoren 0,9 (gunstig permanent last, som for løft og velting) dekker usikkerheten i vekten og i lastveien, altså hvor mye av vekten som faktisk går gjennom karet og ikke til murene.

**Rettet etter review (2026-12-06):** den første versjonen regnet hele bygget over kjelleren inn i normalkraften. Ca. 17 % av bygget går ned i langveggene, som ikke står på karet (AN46). Det er nå trukket fra i alle de opptalte vektvariantene. Det senket FS med ca. 10–15 %. Åtte tenner på 0,5 m holder ikke lenger kravet, og anbefalingen er endret til elleve tenner.

**Resultat ved +3,20, FS (FSd) i hvile,** med trafikklast 10 / 20 kPa. Tallene er fra `resultat.json`. \* betyr at mekanisme (b) styrer. N er normalkraften med vektvarianten:

| Tenner | Senteravstand | RIBs vekt (N 2 366 kN) | Opptalt uten flyttbare × 0,9 (N 2 358 kN) | Opptalt uten flyttbare (N 3 469 kN) | Hele den opptalte vekten (N 4 677 kN) |
|---|---|---|---|---|---|
| 5 × 0,5 m | 4,8 m | 1,18\* (0,82) / 0,94\* (0,65) | 1,17\* (0,81) / 0,93\* (0,65) | 1,68\* (1,17) / 1,34\* (0,93) | 2,24\* (1,55) / 1,78\* (1,23) |
| 8 × 0,5 m | 2,7 m | 1,42\* (0,99) / 1,13\* (0,78) | 1,41\* (0,98) / 1,12\* (0,78) | 2,00 (1,38) / 1,59 (1,10) | 2,50 (1,72) / 1,99 (1,37) |
| **11 × 0,5 m** | **1,9 m** | 1,55 (1,07) / 1,23 (0,85) | **1,54 (1,06)** / 1,23 (0,84) | 2,00 (1,38) / 1,59 (1,10) | 2,50 (1,72) / 1,99 (1,37) |
| 5 × 1,0 m | 4,8 m | 1,49\* (1,04) / 1,20\* (0,83) | 1,49\* (1,03) / 1,19\* (0,83) | 2,04\* (1,42) / 1,64\* (1,14) | 2,60 (1,79) / 2,09 (1,44) |
| 8 × 1,0 m | 2,7 m | 1,79 (1,23) / 1,44 (0,99) | 1,79 (1,23) / 1,44 (0,99) | 2,18 (1,50) / 1,75 (1,20) | 2,60 (1,79) / 2,09 (1,44) |

Ved fallende tidevann med 0,5 m etterslep gir 11 × 0,5 m FS 1,64 (1,15) / 1,34 (0,94) med vekt × 0,9. Den passive motstanden per tann er bare ca. 225–440 kN ved +3,20, fordi plata gir lite overlagring når oppdriften tar det meste av vekten.

**Krav som er brukt:** FS ≥ 1,5 karakteristisk og FSd ≥ 1,0. Vekten regnes med faktor 0,9. +3,20 er allerede over 200-årsflommen med klimapåslag (+2,80). Trafikken var 10 kPa samtidig med +3,20, med 20 kPa som følsomhet. **Fastsatt 2026-12-20:** 10,5 kPa samtidig med +3,20 og 15 kPa samtidig med +2,76 (avsnittet «Trafikklasten fra Fjordgata»).

**Vurdering:**
- **Fem eller åtte tenner på 0,5 m holder ikke.** Med vekt × 0,9 er FSd 0,81–0,98, og mekanisme (b) styrer, altså at plata glir over jorda mellom tennene.
- **Elleve tenner på 0,5 m med ca. 1,9 m avstand** oppfyller kravet: FS 1,54 og FSd 1,06 ved +3,20, og 1,64 og 1,15 ved fallende tidevann. Blokken styrer, så den antatte mobiliseringen betyr ikke noe. Avstanden er under 3–4 ganger dybden. Marginen er liten. **Revidert 2026-12-19:** blokken regnes nå bare mellom tennene, og tallene ligger ca. 3 % for høyt. Gjeldende plassering og tall står i avsnittet «Tennene ved veggene».
- **Åtte tenner på 1,0 m** gir mer margin: FS 1,79 og FSd 1,23, og FSd 0,99 med 20 kPa trafikk samtidig med +3,20. De graves ned til ca. −0,15, under middelvann, og gravingen for tennene blir ca. 68 m³ mot ca. 47 m³. **Revidert 2026-12-19:** med den nye plasseringen er reserven understøpingen til −0,15 og sju tenner à 1,0 m: FS 1,81 (1,24), og FSd 1,00 med 20 kPa (avsnittet «Tennene ved veggene»).
- **Flere tenner hjelper ikke** når blokken styrer. Da må tennene gå dypere.
- **Anbefaling:** grunnlaget får elleve tenner på 0,5 m med ca. 1,9 m avstand, ned til ca. +0,35 (endret 2026-12-19 til ti tenner og understøpingen som første nøkkel, og 2026-12-20 til 0,75 m, bunn +0,10, avsnittet «Tennene ved veggene»). **Tannform A, rektangulær 0,5 m,** er valgt (byggherren, 2026-12-06, avsnittet «Tannform»). Alternativ B, sagtann med bunn 0,3 m og 1:1 mot Fjordgata, brukes hvis grøfta ikke står. Trafikklasten er fastsatt 2026-12-20 (avsnittet «Trafikklasten fra Fjordgata»). Blir bygget vesentlig lettere enn opptalt, for eksempel uten 3.–5. etasje, må glidningen regnes på nytt.

## Tannform (2026-12-06)

**Spørsmålet:** hvilken form bør tennene ha, både for å hindre glidning og for å hindre at karet løsner fra bakken ved flo? Bare former som kan lages på stedet, er vurdert (byggherren, 2026-12-06). Sammenligningen er regnet med `scripts/kjeller_tannformer.py` (inndata `beregninger/tannformer.json`, resultat `beregninger/tannformer_resultat.json` og figuren `beregninger/tannformer.png`).

**Krav for at en tann kan lages** (antatt, RIB og entreprenør kontrollerer):
- **Grøft gravd med skuff** i bunnen av gropa (+0,85), og støpt rett mot jorda, uten forskaling og uten overheng.
- **Bunnen er minst 0,3 m.** 75 mm overdekning mot jord på begge sider gir plass til armering, og 0,3 m er den smaleste vanlige grøfteskuffa.
- **Sidene:** loddrett eller 1:1 når grøfta graves og støpes ved lavvann i tørr masse. 1:1,5 når den må stå under vann, fordi friksjonsvinkelen i fyllet er ca. 30°.
- **Tatt ut fordi de ikke kan lages:** spiss tann (kan ikke armeres), symmetrisk V med spiss, og svalehale (overhenget raser). Den første versjonen av sammenligningen hadde dem med.

**Metode:**
- Glidningen bruker samme forutsetninger som anbefalingen for tennene (vekt × 0,9, friksjon 0,46, halv mobilisering).
- Den passive motstanden mot siden som vender mot kanalen, regnes med Coulomb, og vinkelen regnes ut fra formen. En skrå side mot kanalen gir også en kraft som løfter plata. Den kan ikke bli større enn normalkraften.
- **Løft:** når plata løftes, har jorda rundt tannen bare sin egen neddykkede tyngde. Loddrette sider gir friksjon. Skrå sider slipper.

Alle har bunnen 0,75 m under bunn grop (+0,10, fra 2026-12-20, før +0,35). Tabellen gjelder plasseringen i avsnittet «Tennene ved veggene», med ti tenner og understøpingen av sydveggen som første nøkkel, uten passiv motstand foran den siste tanna, og med γQ 1,3 på trafikken i FSd. Den gjeldende kombinasjonen (10,5 kPa) gir 1,70 (1,08). Før 2026-12-20 sto det her FS 1,61 (1,11), betong 55 m³ og graving 43 m³ for A, med 0,5 m og uten γQ.

| Form | Glidning +3,20, FS (FSd), 10 / 20 kPa | Løft fra skrå side ved arbeidslast | Holder mot løft | Betong | Graving under bunn grop | Bredde ved XPS | Utførelse |
|---|---|---|---|---|---|---|---|
| **A. Rektangulær 0,5 m, loddrette sider** | **1,72 (1,10) / 1,37 (0,84)** | 0 | 140 kN | **77 m³** | 64 m³ | **0,50 m** | to loddrette sider, står bare kort tid i tørr masse |
| B. Sagtann, bunn 0,3 m, loddrett mot kanalen, 1:1 mot Fjordgata | 1,72 (1,10) / 1,37 (0,84) | 0 | 70 kN | 115 m³ | 86 m³ | 1,18 m | én loddrett side, den skrå står i tørr masse |
| C. Sagtann, bunn 0,3 m, loddrett mot kanalen, 60° mot Fjordgata | 1,72 (1,10) / 1,37 (0,84) | 0 | 70 kN | 86 m³ | 66 m³ | 0,81 m | den skrå siden står omtrent som en loddrett |
| D. Trapes, bunn 0,3 m, 1:1 på begge sider | 1,72 (1,10) / 1,37 (0,84) | **63 % av N** | 0 | 184 m³ | 134 m³ | 2,05 m | ingen loddrette sider, står best |
| E. Sagtann, bunn 0,3 m, loddrett mot kanalen, 1:1,5 mot Fjordgata | 1,72 (1,10) / 1,37 (0,84) | 0 | 70 kN | 150 m³ | 110 m³ | 1,61 m | den skrå siden står under vann, den loddrette ikke |

Ved fallende tidevann (0,5 m etterslep) er FS 1,76 (1,16) for alle formene. Vanntrykket mot plata ved +3,35 er 8 160 kN. Tennene holder høyst 1,7 % av det mot løft.

**Vurdering:**
- **Glidningen er lik for alle formene.** Blokken gjennom bunnen av tennene styrer, og den avhenger bare av dybden. Formen kan velges etter utførelse og volum.
- **Løft:** ingen form holder karet nede (under 1 % av vanntrykket). Det er vekten som gjør det (utnyttelse høyst 0,87, `notat_fundamentering.md`). Men en skrå side mot kanalen (D) overfører glidekraften som løft. Ved arbeidslast ved +3,20 tar den ca. 59 % av normalkraften bort fra kontakten under plata. Den bør derfor ikke brukes, selv om den står best i grøfta.
- **Den loddrette siden mot kanalen** må graves i tørr masse i alle de anbefalte formene. Det krever at grunnvannet i gropa ved lavvann ligger under bunnen av grøfta (+0,10 fra 2026-12-20). Modellen for grunnvannet gir 52–72 % av tiden med 0,2 m margin i vanlig vær (`grunnvann_resultat.json`). Gjør det ikke det, må grøfta støttes, for eksempel med en stålplate mot kanalsiden som blir stående.
- **A, rektangulær 0,5 m,** er den enkleste: vanlig skuff, minst betong og minst XPS som faller bort. Den har to loddrette sider, som raser lettere.
- **B, sagtann med 1:1 mot Fjordgata,** har bare én loddrett side, og grøfta står bedre. Den har ca. 15 m³ mer betong enn A og tar ca. 0,4 m mer av XPS-en per tann.
- **C** sparer litt graving, men den skrå siden står omtrent som en loddrett. Den gir ingen fordel i utførelsen.
- **E** trengs bare hvis den skrå siden må stå under vann. Den loddrette siden må likevel graves i tørr masse.

**Anbefaling:** A, rektangulær 0,5 m, med B, sagtann med bunn 0,3 m og 1:1 mot Fjordgata, som alternativ hvis entreprenøren mener grøfta ikke står. De gir samme sikkerhet. I B må den loddrette siden vende mot kanalen, og det må stå tydelig på tegningene. **Byggherren valgte A 2026-12-06.** Grunnlaget er rettet.

## Tennene ved veggene (2026-12-19, revidert 2026-12-20)

**Revidert 2026-12-20:** lastfaktoren γQ 1,3 på trafikken er lagt inn i den dimensjonerende kontrollen (N200 205.6, kontrollen 2026-12-20). Med tenner på 0,5 m ga det FSd 1,01 ved +3,20 og bare ca. 61 kN vekt som kan tas bort. Tennene og understøpingen av sydveggen er derfor ført 0,25 m dypere, til **+0,10** (avsnittet «Trafikklasten fra Fjordgata», «Alternativer og valg»).

**Spørsmålet:** foten av murene er estimert (`notat_natursteinsmur.md`, AN81–AN83). Den første tanna lå rett innenfor sydveggen, under understøpingen. Den siste lå rett innenfor tverrmuren og kunne gå under foten. Tennene møter langveggene under bunnen av gropa. Skal tennene flyttes eller endres der (B15, forslag 1–3)?

**Svar først:**
- **Forslag 2 er valgt:** understøpingen av sydveggen føres ned til bunnen av tennene (+0,10) og blir den første nøkkelen. Den egne tanna rett innenfor sydveggen faller bort. Understøpingen tar jordtrykket fra Fjordgata ned til +0,10 og skyver på plata. Trykk er det eneste den må overføre.
- **Forslag 1 er valgt, med litt større avstand:** den siste tanna flyttes fra v 19,20 til **v 18,00**, ca. 1,2 m fra tverrmuren. Grøfta ligger 0,9 m fra foten, og linja 1:1,5 fra foten krever 0,44–0,73 m.
- **Forslag 3 er valgt:** der tennene møter langveggene, understøpes én seksjon (1,0 m) ned til +0,10 før grøfta graves. Det gjelder 20 steder, ca. 8 m³ (`notat_natursteinsmur.md`, G-02).
- **Ti tenner à 0,75 m** (bunn +0,10) fra v 1,935 til v 18,00, med ca. 1,79 m senteravstand. Det er 2,4 ganger dybden, innenfor 3–4.
- **Glidningen holder med margin**, uten passiv motstand foran den siste tanna og med γQ på trafikken: **FS 1,70 og FSd 1,08** ved +3,20 med 10,5 kPa. Ved +2,76 med 15 kPa er FS 1,92 og FSd 1,21.
- **Vekt som kan fjernes:** ca. **404 kN** (41 t) karakteristisk egenvekt kan tas bort fra karet før kravet brytes.

**Metoden** (`sliding` i `scripts/kjeller_beregninger.py`, inndata `tenner.plasseringer` i `beregninger/inndata.json`, resultatet under `tenner_plassert` i `beregninger/resultat.json`):
- **Blokken** går bare fra den første nøkkelen til nordsiden av den siste tanna. Plata utenfor, altså stripa mot tverrmuren og utvidelsen i E–G (23,5 m²), glir på friksjonen under plata (0,46).
- **Understøpingen som første nøkkel** står med foten på samme glideplan som blokken. Vekten av den og tørrmuren over den (bredde 0,6 m, mur 0,34 m, `understoping.json`, AN87) gir friksjon tan φ. Vekten regnes med faktor 0,9, og vanntrykket under foten trekkes fra. Byggelasten på muren er ikke med. Ved +3,20 gir den ca. 215 kN.
- **Passiv motstand foran den siste tanna** regnes ikke i basis. Den er oppgitt som tillegg, med halv mobilisering, og redusert i forhold til hvor stor del av bruddkilen som får plass foran muren (AN90).
- **Dimensjonerende kontroll:** γM 1,25 på tan φ, i jordtrykket i hvile og i friksjonen, og γQ 1,3 på trafikken (fra 2026-12-20). Krav FS ≥ 1,5 og FSd ≥ 1,0.
- **Vekt som kan fjernes:** den karakteristiske vekten som kan tas bort før FS < 1,5 eller FSd < 1,0, med faktor 0,9.

**Resultat, FS (FSd) i hvile,** vekt opptalt uten flyttbare × 0,9. Basis er uten passiv motstand foran den siste tanna:

| Plassering | +3,20 med 10,5 kPa | Fallende tidevann, 10,5 kPa | +2,76 med 15 kPa | +3,20 med 15 kPa (ψ0 = 1,0) | Vekt som kan fjernes |
|---|---|---|---|---|---|
| Før: 11 tenner à 0,5 m, v 0,70–19,20 | 1,50 (0,95) | 1,60 (1,05) | 1,78 (1,12) | 1,34 (0,84) | under kravet |
| Understøpingen og 10 tenner à 0,5 m (valgt til 2026-12-20) | 1,59 (1,01) | 1,67 (1,10) | 1,87 (1,17) | 1,43 (0,89) | 61 kN |
| Understøpingen og 10 tenner à 0,6 m (bunn +0,25) | 1,64 (1,04) | 1,70 (1,12) | 1,89 (1,19) | 1,47 (0,92) | 199 kN |
| **Understøpingen og 10 tenner à 0,75 m (bunn +0,10), valgt** | **1,70 (1,08)** | 1,74 (1,14) | **1,92 (1,21)** | 1,53 (0,96) | **404 kN** |
| Valgt plassering uten understøpingens vekt | 1,56 (1,00) | 1,62 (1,06) | 1,79 (1,13) | 1,40 (0,88) | under kravet |
| Understøpingen og 7 tenner à 1,0 m (bunn −0,15) | 1,78 (1,14) | 1,79 (1,18) | 1,96 (1,24) | 1,61 (1,01) | 735 kN |

- *Faktum:* den valgte plasseringen har FSd 1,15 ved +3,20 med det passive tillegget. Basis regner ikke med det.
- *Vurdering:* margin kommer fra dybden og understøpingen. Uten vekten av understøpingen er FSd 1,00. Den hviler på at understøpingen går til +0,10 og er minst 0,6 m bred (G-02, K-305), og på at muren er minst 0,34 m tykk. **Forbehold:** uten vekten av understøpingen er FSd 1,00, uten margin. Understøpingen må derfor faktisk nå +0,10 i hver seksjon. Kontrollplanen for geoteknikk (`bakgrunn/2026-12-09_kontrollplan_geoteknikk.md`) må få et punkt om det (bunnkote og kontakt i hver seksjon), og om at hver lengde i bermfasen graves og støpes i ett tørt vindu (`notat_natursteinsmur.md`). Planen er ikke endret her.
- *Vurdering:* v 18,00 og v 18,20 gir det samme i basis. v 18,00 er valgt fordi grøfta ligger lenger fra foten av tverrmuren.
- *Reserve som ikke er regnet med:* byggelasten på sydveggen, natursteinsmuren og sidefriksjonen mot langveggene.

**Tverrmuren** (`beregninger/understoping_resultat.json`, `tenner_ved_veggene`): grøfta til +0,10 ligger 0,9 m fra foten når foten stikker 0,3 m inn. Med en linje 1:1,5 fra kanten av foten trengs 0,44–0,73 m (foten +0,39–0,59). Grøfta går altså ikke under foten.

**Langveggene:** der foten ligger over +0,10, understøpes én seksjon på 1,0 m ned til +0,10, sentrert på tanna. Det gjøres sammen med understøpingen av veggen, før grøfta graves. Det gjelder alle 20 steder, til sammen ca. 8 m³ (7,9–8,9).

**Endret i grunnlaget:** `tegninger_grunnlag.json` (`tenner`), K-103, K-305 og K-400–K-402, P-01, G-02, T-01, mengdene, `oppdrift_tykkelse.json`, `tannformer.json`, `xps.json` og `murfot.json`.

## Trafikklasten fra Fjordgata (2026-12-20)

**Spørsmålet:** grunnlaget regnet 10 kPa trafikk samtidig med +3,20, og 20 kPa som følsomhet, uten kilde (AN73). Hvilken last gjelder, og hvordan kombineres den med den dimensjonerende vannstanden?

**Svar først:**
- **Lasten:** 15 kPa jevnt fordelt, karakteristisk, med γQ 1,3 (N200 205.6, K175). Gang- og sykkelveger har 10 kPa. N200 gjelder geoteknisk prosjektering av veg. Her er den brukt som analogi for jordtrykket mot hele karet fra gata (AN112). Lokale hjullaster inntil fasaden er dekket av 20 kPa i understøpingen og V-01.
- **Kombinasjonen:**
  - +3,20 er den dominerende lasten, og trafikken er følgelast med ψ0 = 0,7, altså **10,5 kPa**, med γQ 1,3 i FSd (AN113).
  - Med trafikken som dominerende last (15 kPa × 1,3) regnes vannstanden med 50 års returperiode i 2100, **+2,76**.
- **Løsningen er endret:** med γQ ga tenner på 0,5 m FSd 1,01 og nesten ingen margin for vekt. Tennene og understøpingen av sydveggen går nå til +0,10 (0,75 m under bunn grop). Det gir FSd 1,08 og 1,21 i de to kombinasjonene.
- **Byggefasen:** understøpingen, bermen, toppkraften, forbauingen og stiverne er regnet med 20 kPa (AN112).

**Kildene:**
- *N200 Vegbygging (2018), 205.6:* «en jevnt fordelt karakteristisk last på 15 kPa over hele vegbredden», «10 kPa for gang- og sykkelveger» og «γQ = 1,3». Den gjelder all vegtrafikk, også tunge kjøretøy, busser og varelevering.
- *N400 Bruprosjektering (2015):*
  - Jordtrykket bestemmes etter NS-EN 1997-1 og V220 (5.2.4).
  - Anleggstrafikk får 20 % dynamisk tillegg på kjøretøyets totallast (5.3.2).
  - Karakteristisk naturlast har 50 års returperiode, og unormale naturlaster regnes som ulykkeslaster (5.4.1).
  - I ulykkessituasjon er ψ2 = 0,5 for trafikk bare hvis lasten avhenger av trafikken, ellers 0 (6.3.6).
  - For trafikk i ofte forekommende kombinasjon er ψ1 = 0,7 (7.7.1).
- *Prosjektets slutning, ikke kontrollert mot kilden:* ψ0 = 0,7. Avskriften av N400 oppgir bare ψ1 = 0,7. At ψ0 ikke er mindre enn ψ1, er prosjektets slutning fra hvordan kombinasjonsfaktorene er ordnet, og står ikke i avskriften. Verdien må leses i tabell NA.A2.1 i NS-EN 1990 med nasjonalt tillegg. Den er betalt og ikke lest. For trafikkarealer i bygg (tabell NA.A1.1) er ψ0 trolig også 0,7, men det er heller ikke kontrollert. V220 og nyere utgaver av N200 og N400 ligger bak innlogging og er ikke lest.

**Fjordgata ved sydveggen** (AN112):
- *Kjent:* fasadetegningen har «Nivå fortau / inngang» mot Fjordgata, og branndokumentasjonen har rømning til fortauet. Terrenget er +4,5–4,6.
- *Ikke kjent:* bredden på fortauet og kjørebanen, om gata er enveiskjørt, og om busser går der.
- *Følge:* N200-lasten gjelder all vegtrafikk, så det ukjente endrer ikke lasten. Regnet helt inntil veggen er den konservativ når fortauet ligger nærmest.

**Glidningen med lasten**, se tabellen i avsnittet «Tennene ved veggene». De viktigste tallene:
- +3,20 med 10,5 kPa: FS 1,70, FSd 1,08, og 404 kN kan fjernes.
- Fallende tidevann: FS 1,74, FSd 1,14.
- +2,76 med 15 kPa: FS 1,92, FSd 1,21.

### Alternativer og valg

| Alternativ | Hva det krever | Glidning ved +3,20 med 10,5 kPa, og vekt som kan fjernes | Graving under vann og forholdet til Riksantikvaren |
|---|---|---|---|
| A. Ti tenner og understøping til +0,35 (0,5 m) | som grunnlaget hadde | FS 1,59, FSd 1,01, 61 kN | grøfter ca. 43 m³. +0,35 er tørt 63–100 % av tiden ved Fjordgata. |
| A2. Ti tenner og understøping til +0,25 (0,6 m) | 0,1 m dypere | FS 1,64, FSd 1,04, 199 kN | grøfter ca. 51 m³ |
| **A3. Ti tenner og understøping til +0,10 (0,75 m), valgt** | 0,25 m dypere | **FS 1,70, FSd 1,08, 404 kN** | grøfter ca. 64 m³ (+21 m³). Understøpingen av sydveggen og ved tennene blir ca. 2,6 m³ og 3 m³ større. +0,10 er over middelvann (0,00). Med 0,2 m margin er det tørt 52–72 % av tiden i vanlig vær og 0–35 % med værtillegg, med tørre vinduer på 6,5–8,6 timer (`grunnvann_resultat.json`). Hver lengde graves og støpes i ett vindu. |
| B. Sju tenner og understøping til −0,15 (1,0 m) | 0,5 m dypere | FS 1,78, FSd 1,14, 735 kN, og FSd 1,01 med ψ0 = 1,0 | grøfter ca. 60 m³, under middelvann, så de står i vann det meste av tiden og må støpes under vann. Det graves dypere i masser som kan være urørte, og det må forklares for Riksantikvaren. |
| C. +3,20 som ulykkessituasjon (ψ2 = 0) | som A | høyere, uten trafikk | som A |

- *Begrunnelse for A3:*
  - Den gir FSd 1,08 og ca. 400 kN margin for vekt, med samme antall tenner og samme plassering.
  - Grøftene og understøpingen holder seg over middelvann. De kan graves og støpes tørt i ett tidevannsvindu.
  - A har nesten ingen margin. A2 har lite.
  - B gir mest, men krever graving og støp under vann og går dypere i grunnen.
  - C lar trafikken falle helt bort og er mindre forsiktig.
- *Følgen hvis ψ0 i det nasjonale tillegget er 1,0:* da er FSd 0,96 med A3, og B gjelder (FSd 1,01). Det avklares når tabell NA.A2.1 er lest.

## Vurdering

- **Ved normal vannstand** er glidning ikke et problem, uansett glideflate.
- **Ved dimensjonerende vannstand +3,20 glir karet hvis plata ligger på membran eller XPS med PE** (FS 0,6–1,3). Det samme gjelder i byggefasen med flomåpninger på +2,30 (FS 0,8–1,1). Grunnlaget med membran og XPS under plata er derfor ikke trygt mot glidning.
- **Plata direkte på et ru renseskikt,** eller XPS uten PE-folie, gir FS ca. 1,8 med aktivt jordtrykk ved +3,20, men bare ca. 1,2 i hvile, og ca. 1,4 med trafikklast 20 kPa. Det er i underkant av det vanlige kravet på ca. 1,5.
- **Med tverrgående tenner på 0,5–1,0 m** blir FS 2,2–2,7 med aktivt jordtrykk, og 1,6–1,8 i hvile, forutsatt at tennene står tett nok til at jorda mellom dem følger med. Med ti tenner (ca. 1,79 m avstand), understøpingen av sydveggen som første nøkkel og den opptalte egenvekten er FS 1,70 og FSd 1,08 ved +3,20 med 10,5 kPa trafikk (γQ 1,3 i FSd, tenner 0,75 m), uten passiv motstand foran den siste tanna (avsnittet «Tennene ved veggene»).
- **Vekten i tabellene over** er RIBs generelle egenvekter (§ 1, 10 009 kN). Den opptalte egenvekten etter ombyggingen er 13 028 kN (`beregninger.md` § 10, med deleveggene rettet 2026-12-19). Ved stormflo tar oppdriften det meste, så den opptalte vekten gir vesentlig høyere FS. Tabellene er derfor konservative.
- **Byggefasen er kritisk** før bygget er koblet til. Den krever plate uten glidesjikt, og at understøpingen og stemplingen mot Fjordgata står til karet er ferdig og koblet til bygget. Alternativt må terskelen for flomåpningene senkes.
- **Det som er usikkert, er skyvekraften:**
  - jordtrykket fra fyllet under Fjordgata, der verken friksjonsvinkel eller terreng er kontrollert
  - trafikklasten (fastsatt 2026-12-20 etter N200: 15 kPa, og 10,5 kPa samtidig med +3,20)
  - hvor stivt karet er, altså om jordtrykket er aktivt eller i hvile
  - etterslepet for grunnvannet
- **Global stabilitet mot kanalen** (glideflate gjennom leira under) er ikke regnet. Det er et geoteknisk spørsmål som henger på trykksonderingen. Den er regnet senere i dette notatet (avsnittet «Global stabilitet»), med de opptalte lastene og med betongvangene mot kanalen (revidert 2026-12-06).

## Anbefaling

1. **Ingen glidesjikt under plata.** Plata støpes direkte på et ru renseskikt, uten membran og uten PE-folie.
   - **Radon og fukt:** karet er vanntett betong, og radonsperre søkes det dispensasjon fra. Det henger sammen med dispensasjonen fra kravet om radonsperre.
   - **Isolasjon:** XPS flyttes over plata, eller legges uten PE-folie (friksjon ca. 0,5–0,6 målt) og med tenner gjennom. Det henger sammen med XPS-vurderingen.
2. **Tverrgående tenner under plata,** ca. 0,5 m dype, parallelt med Fjordgata, **elleve stk. med ca. 1,9 m avstand** (revidert 2026-12-06, avsnittet «Avstanden mellom tennene»). **Revidert 2026-12-19 og 2026-12-20:** understøpingen av sydveggen er den første nøkkelen, og ti tenner à 0,75 m (bunn +0,10) går fra v 1,935 til v 18,00 med ca. 1,79 m avstand (avsnittet «Tennene ved veggene»). FS 1,70 og FSd 1,08 ved +3,20 med trafikklasten fastsatt 2026-12-20 og γQ 1,3.
   - **Ulempe:** tennene graves ned til ca. +0,10, under middel høyvann men over middelvann, og øker gravingen med ca. 64 m³ (10 × 17,05 × 0,5 × 0,75, tann A, fra 2026-12-20; 43 m³ med 0,5 m og 47 m³ med elleve tenner), eller ca. 60 m³ med sju tenner på 1,0 m og understøpingen til −0,15.
   - **Fordel:** tennene stiver også av plata og kan kombineres med lokale fortykkelser under søylene.
3. **Byggefasen:** plata støpes uten glidesjikt, og sikringen mot Fjordgata (understøping og stempling) beholdes til karet er koblet til bygget.
4. **Avklares før detaljprosjekteringen:**
   - fyllet under Fjordgata (trafikklasten er fastsatt 2026-12-20)
   - etterslepet for grunnvannet (permeabiliteten)
   - om natursteinsmuren kan regnes med
   - global stabilitet ved trykksondering
5. **Kontroll:** RIB kontrollerer etter Eurokode 7 med nasjonalt tillegg. Jordtrykk, glideplan og global stabilitet regner prosjektet på nytt med målte data (S48, `notat_sporsmal_geoteknikk.md`), og den uavhengige kontrollen kommer i tillegg.

## Følger for grunnlaget

- **Fundamentløsningen:** «plate som såle» står, men med krav om ingen glidesjikt under og med tverrgående tenner.
- **Graveplanen:** tennene gir ti grøfter (elleve før 2026-12-19), 0,5 m brede, til ca. +0,10 på tvers av gropa (fra 2026-12-20, før +0,35), med ca. 1,8 m avstand (alternativ B: sju grøfter til ca. −0,15, avsnittet «Trafikklasten fra Fjordgata»).
- **XPS under plata:** må vurderes på nytt. Enten XPS over plata, eller XPS uten PE-folie og med tenner gjennom.
- **Membran:** radon- og fuktsperren under plata strykes. Det forutsetter dispensasjon fra kravet om radonsperre.
- **Tegningene som skal rettes:** K-101 (plan bunnplate), K-200 og K-201 (snitt) og K-300 (detalj ved muren).
- **Mengdene som skal rettes:** P-01 (plata) og G-01 (graving).

## Kilder

- Koren, D., Kilar, V. og Azinović, B. (2016): *Seismic Aspects of the Application of Thermal Insulation Boards Beneath the Foundations of Buildings*. IntechOpen. <https://www.intechopen.com/chapters/50174>
- Holschemacher, K. og Löber, P. (2019): *Experimental investigation on friction between foundation slabs and substructure*. <http://webu3.vgtu.lt/uni/stf/mbmst/344-351_MBMST_143.pdf> (bare sammendrag og tabellfragmenter lest)
- Eng-Tips: *Sliding friction on waterproofing membrane*, <https://www.eng-tips.com/threads/sliding-friction-on-waterproofing-emebrane.33956/>, og *Waterproofing membrane under portal frame foundations and sliding*, <https://eng-tips.com/threads/waterproofing-membrane-under-portal-frame-foundations-and-sliding.381322>
- Glidningskontrollen etter Eurokode 7, beskrevet i Autodesk Robot-dokumentasjonen: <https://help.autodesk.com/cloudhelp/2015/ENU/Robot/files/GUID-8B3FDEFA-81E1-4615-A96F-DE1749472898.htm>

## Geometri fra Fjordgata til kanalen

Data og kilde per punkt står i `beregninger/skraaning.json`. Snittet er tegnet i `beregninger/skraaning_snitt.png` og `.svg`, laget med `scripts/kjeller_skraaning.py`.

- **Fjordgata:** +4,6 (E-25, E-23 har 4,5).
- **Under bygget** (E-23, NN2000): terrenget faller fra ca. +2,9 innerst til ca. +1,0 ved akse 4. Under krypkjelleren er det ca. +0,7 ved muren og ca. 0,0 ved akse 1, altså ca. 2–3° fall.
- **Skråningen mot kanalen** (lest av E-23): fra 0,0 ved akse 1 til −1,1 ca. 3,7 m utenfor og −1,5 ca. 6 m utenfor. Det er ca. 16° de første metrene. Lenger ut er kanalbunnen antatt å nå ca. −3 ca. 13 m ut og ca. −4 ca. 28 m ut (AN74). Kommunens rapport fra 1993 har sjøbunnen ned mot −5 i Østre kanalhavn, med 50 cm slam over siltige masser.
- **Karet:** bunn +0,85 fra v 0,45 til 19,45. Natursteinsmuren står ved v 19,45–21,6, fra +0,3 til +2,9.
- **Lagene (AN74):** fyll og friksjonsmasser ned til ca. −1,5 (variert −0,5 til −3,0), og silt og leire under, ned forbi −15. Det er ingen kjente lag med fall. Glideplan langs skrå lag er derfor ikke regnet, men vurderes når trykksonderingen kommer.
- **Ikke brukt:** punktskyen under brygga (krever Drive). IFC-modellen har bare en grov plate rundt kote 0.

## Global stabilitet

**Revidert 2026-12-20:** kantsonen fra 2026-12-19 er fjernet, og kanten holdes av peler (`notat_fundamenter_kanal.md`). Plata i landkaret er ca. 1 210 kN, og trappegangen 792 kN (hele trapperommet fra v 24,12. Tallet beholdes bevisst: kassen er 682 kN og stripen ca. 110 kN som en del av karet, så summen er den samme, og det skal ikke rettes til 682). Lasten i landkaret i drift er 31,7 kPa (50,5 kPa med Eurokode-last), og lastkjeden er kjørt på nytt. Tabellene er rettet. FS for glideflatene under karet er 0,01–0,04 høyere enn med kantsonen (1 470 kN, 2026-12-19).

**Revidert 2026-12-10:** regnet på nytt med plata i landkaret (ca. 1 100 kN), som forsterker fundamentene mot kanalen (`notat_fundamenter_kanal.md`, AN86). Plata ligger i lastkjeden som en post i egenvekten etter ombyggingen, så lasten i landkaret i drift er ca. 5 kPa høyere. Tabellene under er rettet. Plata senker FS for glideflatene under karet med 0,02–0,13 i drift. Før ombyggingen er tallene uendret.

**Revidert 2026-12-06:** regnet på nytt med de opptalte lastene og med betongvangene mot kanalen. Den første beregningen (2026-12-04) brukte RIBs generelle egenvekter, hadde ingen last fra bygget før ombyggingen og ingen nyttelast i kjelleren. Den står som historikk i `beregninger/beregninger.md`, vedlegg A. Figuren viser laggrensen grus/leire som antatt, med spenn fra −0,5 til −3,0, fordi den ikke er kjent (Kristian, e-post 04.12.2026). Setningene står i `notat_baereevne.md`.

**Metode:** Bishops forenklede metode med sirkulære glideflater og et søk over sentrum og dybde. Inndata står i `beregninger/skraaning.json`, og resultatet i `beregninger/skraaning_resultat.json`.
- Fyllet regnes drenert (φ 30°), leira og slammet udrenert.
- Under kanalnivået brukes oppdrift (neddykket tyngde), og bare vanntrykket over kanalnivået regnes med.
- **Lastene** er de opptalte per m² grunnflate i kjellersonen og landkaret (`beregninger/beregninger.md` § 9–11). Scriptet leser dem fra `laster_resultat.json`, så tallene står bare der. Tre faser:
  - **før** ombyggingen: bygget med bruk, på det opprinnelige terrenget
  - **i drift** med faktisk lagerlast
  - **i drift med Eurokode-last** (vedvarende nyttelast, ψ2). Den er strengere og er den som brukes i bruddkontrollen.
- **Karet** er en last på +0,85. Glideflater som skjærer gjennom karet, er utelatt.
- **Landkaret** mellom muren og kanalen har sin opptalte last i alle fasene. Natursteinsmuren er en egen last.
- **Betongvangene** er regnet som egne bjelker på en skrå bunnlinje fra muren til kanalen (se avsnittet om vangene under).
- Leira regnes i tre varianter: bløt (su 10 kPa + 1 kPa/m), middels (20 + 1,5) og fast (30 + 2).

**Resultat, laveste FS for glideflater som går under karet,** med vangene fra IFC og fyll ned til −1,5. Hver celle viser før / i drift / i drift med Eurokode-last. Søket har et grovt rutenett (3 m) og et finsøk (0,5 m) rundt minimum:

| Vannstand | Bløt leire | Middels leire | Fast leire |
|---|---|---|---|
| Middel lavvann −0,99, grunnvann ved middelvann | 1,03 / 0,85 / 0,69 | 1,78 / 1,51 / 1,24 | 2,51 / 2,16 / 1,77 |
| 20-års lavvann −2,05, grunnvann 1 m høyere | 0,92 / **0,78** / **0,65** | 1,67 / 1,40 / 1,17 | 2,36 / 1,99 / 1,66 |
| Middel høyvann +0,86 | 1,24 / 1,03 / 0,82 | 2,13 / 1,83 / 1,45 | 3,01 / 2,62 / 2,06 |
| Fallende fra +3,20 til middel høyvann, grunnvann igjen på +3,20 | 1,17 / 0,97 / 0,78 | 2,04 / 1,76 / 1,40 | 2,59 / 2,54 / 2,01 |
| Fallende fra +3,20 til middel lavvann, grunnvann igjen på +2,0 | 0,99 / 0,80 / 0,67 | 1,73 / 1,45 / 1,20 | 2,45 / 2,09 / 1,72 |

- **Den kritiske glideflaten under karet i drift** går fra inne under karet (v ≈ 17, ved akse 5), under muren og landkaret, ned til ca. −7 til −8 (ca. 6 m ned i leira), og ut i kanalbunnen ca. 14 m utenfor akse 1. Sentrum ligger ca. 2 m utenfor akse 1. Før ombyggingen er den kritiske glideflaten dypere og lengre, fra under Fjordgata.
- **Dybden på fyllet** (−0,5 til −3,0) endrer FS med opptil ca. ±0,1 for middels leire (`skraaning_resultat.json`, `fyll_bunn`).
- **Grunnvannet ved lavvann:** modellen for grunnvannet (`notat_grunnvann.md`) gir inntil ca. 1,5 m høyere grunnvann enn sjøen ved Fjordgata. Tilstanden «20-års lavvann, grunnvann 1,5 m høyere» er lagt til (2026-12-07). Den endrer FS med høyst 0,01 mot 1,0 m, fordi glideflatene går i leira.
- **Karet og plata i landkaret senker FS** med ca. 15–20 % med faktisk last, og med ca. 25–35 % med Eurokode-last, sammenlignet med før. Unntaket er fast leire ved fallende vannstand, der glideflaten under karet skifter form og FS endres lite (ca. −2 %).
- **Glideflater nær overflaten ved kanalkanten** er regnet for seg (`notat_fundamenter_kanal.md`, avsnittet «Kanalkanten: kantbjelke, plastring og peler», `beregninger/kantsone_resultat.json`). Den lille glideflaten i selve kanalkanten, som dette søket fant med fyll −3,0 (FS 0,65 i drift før plata og 0,57 med plata), ligger i slammet og er et modellartefakt: lastkjeden legger lasten fra landkaret ut til v 32,6, på slammet. Det som tester kanten, er glideflatene som går under kantbjelken. Kanten i dag har 1,14–1,18 med faktisk last og 0,92–0,96 med samme lagerlast som etter. Etter ombyggingen, med kantbjelken og plastringen, er den 1,06–1,32 med Eurokode-last, altså bedre enn i dag, men under kravet 1,4. Kantsonen i plata med flyteledd (2026-12-19) holdt ikke (1,14–1,36). Med pelene som er valgt (60 Ø406×12,5 under de siste 6,4 m, revidert 2026-12-20) er FS ved kanten 1,69–1,95 for alle tre dybdene, også i snittet gjennom trapperommet, og 1,58–1,61 med bløt leire. De dype glideflatene står i «Tiltak for de dype glideflatene».

### Betongvangene mot kanalen

**Spørsmålet:** hvor mye betongvangene fra 1983, mellom natursteinsmuren og kanalen, betyr for stabiliteten, og hvilke dimensjoner de minst bør ha. Kristian har pekt på at vangene er tunge og har stått i 40 år uten å bevege seg (e-post 04.12.2026).

**Vangene i IFC «eksisterende»** (lest med `scripts/kjeller_vanger_ifc.py`, tallene står i `beregninger/vanger_ifc.json`):
- Det er **fire** vanger, på tvers av muren og ut mot kanalen. De ligger under søylerekkene ved u ≈ 4,1–5,8, 8,0–9,6, 11,6–13,0 og 14,6–16,1.
- De tre første går fra muren (v ≈ 21,6) til ca. 1 m utenfor akse 1 (v ≈ 32,4–32,6). Den fjerde er kortere (v 22,8–29,4).
- De er ca. 1,2–1,5 m brede og ca. 1,0 m tykke. Den fjerde er 0,5 m tykk. Vangene faller ca. 1 m mot kanalen. Underkanten (i modellens høydesystem, nær NN2000) går fra ca. +0,35 til +0,6 ved muren og til ca. −0,5 til +0,1 ved kanalen. Toppen ligger ca. 0,5–0,8 m over terrenglinja i snittet. «Høyden 1,6 m» i den tidligere antakelsen var hele høydespennet langs den skrå vangen, ikke tykkelsen.
- Til sammen ca. 49 m³, eller ca. 1 230 kN. Det tilsvarer ca. 5,8 kPa over landkaret og er med i den opptalte egenvekten («labanker»).
- **Kontrollert mot punktskyen (2026-12-06, `beregninger/vanger_punktsky_resultat.json`):** det er fire vanger, der IFC har dem. Vangen under rekke F går helt ut mot kanalen, slik de andre gjør, og ikke bare til v ≈ 29,4 som i IFC. Under rekke B og langs akse A står det punktfundamenter under søylene, ikke vanger. Den lengre vangen under rekke F endrer ikke konklusjonen, fordi vangene ikke er avgjørende for stabiliteten.
- Under vangene har IFC flate skiver med materialet «Dekke» (5–14 m³ hver, ca. −0,2 til +0,5–0,8). Det er uavklart hva de er. De er ikke med i egenvekten og ikke regnet som betong her. Er de betong, gir de mer vekt på samme sted, og virkningen går i samme retning som vangene.

**Slik er de regnet:**
- Vangene er betong (25 kN/m³) minus jorda de erstatter, med oppdrift under kanalnivået.
- I snittet er vekten fordelt over den effektive bredden av landkaret, som er arealet delt på lengden (213,2 m² / 13,15 m ≈ 16,2 m). Den samme bredden brukes når vangene trekkes ut av den opptalte lasten, så IFC-varianten gjenskaper den opptalte lasten.
- «Snitt gjennom én vange» er bare en indikasjon på den lokale virkningen. Der er vangen like bred som snittet, søylelasten den bærer er fortsatt fordelt, og vangen regnes som ubrytelig.
- Skjærstyrken i betongen er ikke regnet med i de fordelte variantene, noe som er på den sikre siden. Glideflatene under karet går under vangene, så skjærstyrken betyr ikke noe for dem.

**Resultat, laveste FS under karet ved 20-års lavvann** (den vannstanden som gir lavest FS), fyll ned til −1,5:

| Vanger | Tverrsnitt i alt (m²) | Bløt, i drift | Middels, før | Middels, i drift | Middels, Eurokode | Fast, i drift |
|---|---|---|---|---|---|---|
| Ingen vanger | 0 | 0,81 | 1,67 | 1,45 | 1,21 | 2,06 |
| Lite tverrsnitt, 4 × 1,0 × 0,6 m (anslaget fra stedet) | 2,4 | 0,79 | 1,67 | 1,42 | 1,20 | 2,03 |
| **IFC (fire vanger)** | **4,8** | **0,78** | **1,67** | **1,40** | **1,17** | **1,99** |
| Stort, 4 × 1,4 × 2,0 m (ca. 2,3 × IFC) | 11,2 | 0,73 | 1,58 | 1,34 | 1,12 | 1,92 |
| Svært stort, 4 × 2,8 × 2,0 m (ca. 4,7 × IFC) | 22,4 | 0,67 | 1,42 | 1,22 | 1,04 | 1,77 |
| Snitt gjennom én vange (IFC, vange 1), indikasjon | – | 0,70 | 1,51 | 1,28 | 1,08 | 1,86 |

**For alle faser, vannstander og leirvarianter** (FS under 2,0) endrer FS seg slik:
- fra ingen vanger til IFC: −0,07 til +0,01
- fra det lille tverrsnittet til IFC: −0,05 til +0,01
- fra IFC til snittet gjennom én vange: −0,01 til −0,16

**Hvorfor vangenes tyngde ikke stabiliserer de dype glideflatene:**
- Sentrum i den kritiske glideflaten ligger ca. 2 m utenfor akse 1. Vangene ligger mellom muren og akse 1, altså på den siden der tyngden driver glidningen, ikke der den holder igjen.
- Glideflaten går nesten bare gjennom leire, som regnes udrenert. Der gir mer vekt ikke mer friksjon. Ekstra vekt på den drivende siden senker derfor FS.
- Vangene var tenkt som motvekt «ved foten av skråningen». Foten av den kritiske glideflaten ligger ute i kanalen, ca. 14 m utenfor akse 1.
- At vangene har stått stille i 40 år, viser at grunnen har tålt lasten fra vangene og den ytre delen av brygga. Det sier lite om glideflatene som går under karet, som får ny last.

**Forbehold:**
- **Su er den samme med og uten vanger.** Leira under vangene har vært belastet i 40 år og har trolig fått noe høyere su. «Ingen vanger» er derfor et regnetilfelle, ikke en tilstand som har vært. Forskjellen mellom variantene er likevel det spørsmålet gjelder.
- **Langtidstilfellet** (drenert, effektivspenning i leira) er ikke regnet. Der gir vekt mer friksjon, og vangene kan virke litt mer gunstig. Udrenert er normalt dimensjonerende for leire som belastes.
- **Tredimensjonale effekter:** bruddlegemet er ca. 16–19 m bredt og ca. 6–8 m dypt. Skjær i sidene kan gi vesentlig høyere FS. Naboene i bryggerekka er samtidig belastet, så det er ikke regnet med.
- **Trafikklast på Fjordgata** er ikke med. Den påvirker særlig glideflatene før ombyggingen, som starter under gata.

**Vurdering:**
- **Vangene er ikke avgjørende for stabiliteten.** Fra ingen vanger til IFC-målene endres FS med under 0,1. Forskjellen mellom anslaget fra stedet og IFC er under 0,05. Dette er mindre enn usikkerheten i søket og i leirparametrene.
- **Det finnes ingen minstedimensjon for stabiliteten.** Tyngden av vangene øker ikke sikkerheten mot glidning gjennom leira. Tyngre vanger senker den litt.
- **IFC-målene gjelder** (S33). Usikkerheten i IFC, også underkanten under vann, betyr ikke noe for stabiliteten, og **det trengs ingen måling av vangenes dimensjoner for stabiliteten.**
- **Det som bør sjekkes, er endene av vangene mot kanalen.** Glideflatene nær overflaten går gjennom kanalkanten der, og vangene virker som fot og erosjonssikring for kanten. Ved befaring eller ved prøvehullet bør endene inspiseres for undergraving og utvasking, og det bør sjekkes hva de står på. Det er en kontroll av tilstanden, ikke en oppmåling.
- **Vangene betyr noe for andre ting:** de bærer søylene i den ytre delen av brygga. Det er regnet i `notat_fundamenter_kanal.md` (2026-12-10): vangene forsterkes med en plate i landkaret, ca. 1 100 kN. Plata ligger i lasten i landkaret i alle variantene i tabellen over (regnet på nytt 2026-12-10).
- **Vekten sammenlignet med karet:** vangene veier ca. 1 230 kN etter IFC, og ca. 600 kN med anslaget fra stedet. Betongen i karet (plate, yttervegger og delevegger) veier brutto ca. 8 500 kN (`beregninger.md` § 10). Netto, etter at massene som graves ut er trukket fra, er økningen i kjellersonen mindre (`beregninger.md` § 11). Uansett veier vangene ikke i nærheten av like mye som det som skal støpes.
- **Tiltak hvis leira er bløt:** en motvekt må ligge ute i kanalen, på den holdende siden av sentrum (motfylling eller erosjonssikring ved foten av skråningen). Å gjøre vangene større hjelper ikke.

**Vurdering av den globale stabiliteten:**

- **Med middels leire** er FS 1,40–1,83 i drift med faktisk last, og 1,17–1,45 med Eurokode-last (med plata i landkaret, revidert 2026-12-20 med kantsonen fjernet, før 1,37–1,81 og 1,15–1,43). Med fast leire er den 1,99–2,62 med faktisk last og 1,66–2,06 med Eurokode-last for glideflatene under karet. I et snitt gjennom trapperommet mot nordøst er FS med middels leire i drift 1,30 i stedet for 1,39 (`notat_heis.md`, avsnittet «Trappegangen mot nordøst»). Kanalkanten er regnet for seg (se over). Karet senker FS fordi det legger mer last på enn massene som graves ut.
- **Med bløt leire** ligger FS allerede før ombyggingen bare rundt 0,9–1,25, og karet tar den under 1,0 (0,78–1,03 med faktisk last, 0,65–0,82 med Eurokode-last). At bygget og kanalskråningen har stått i over 150 år, tyder på at leira ikke er så bløt, men det er ikke bevis. Leira kan være sprø eller kvikk, og da gjelder strengere krav.
- **Trykksonderingen avgjør.** Den gir su og om leira er sprø. Til den foreligger, kan ikke global stabilitet godkjennes.
- **De dype glideflatene (regnet om i tre kontrollrunder 2026-12-20):** med skyvet fra Fjordgata, den sammensatte flaten og karakteristisk nyttelast med γQ 1,3 holder pelene ved kanten alene ikke med middels leire (1,16–1,21, og 1,30–1,36 med ψ2). Kar på peler holder knapt hvis su er midlere skjærstyrke (1,46–1,51), og ikke hvis su er aktiv (1,10–1,11). Se «Tiltak for de dype glideflatene» under. NVE-veilederen (K169) gjelder sprøbruddmateriale, som ikke er påvist her. 1,4 er brukt som nivå for nye laster (AN92).
- **Hvis leira er bløt,** holder ingen av tiltakene som er regnet. Da må kjellerkonseptet vurderes på nytt.
- **Kravet:** global stabilitet ved kanaler og i områder med marin leire skal dokumenteres geoteknisk etter NVEs veiledning og byggteknisk forskrift. Prosjektet gjør dokumentasjonen selv (S48). Hvem som har ansvarsretten, er byggherrens spørsmål (`notat_sporsmal_geoteknikk.md`). Kravene er ikke lastet ned og ikke sitert her.
- **Beregningen er et overslag:** ett snitt, ingen tredimensjonale effekter, antatt leire og antatt kanalbunn. Den viser hvor følsomt resultatet er, men er ingen dokumentasjon.

### Tiltak for de dype glideflatene (2026-12-20, regnet om i tre kontrollrunder samme dag)

**Svar først (revidert etter tredje kontrollrunde 2026-12-20).** Middels leire er 20 + 1,5 kPa/m under laggrensen fyll/leire. Tallene er laveste FS med γQ 1,3, med ψ2 i parentes:

| Vei | su er midlere skjærstyrke | su er aktiv skjærstyrke (CPTU), anisotropi 0,65 og 0,4 |
|---|---|---|
| A. Pelene ved kanten | 1,16–1,21 (1,30–1,36): holder ikke | 0,83–0,88 (0,92–0,99): holder ikke |
| C. A, strekkpeler med sideveis motstand og lettere kar | 1,29–1,34 (1,46–1,53): holder bare med ψ2 | 0,94–0,99 (1,06–1,13): holder ikke |
| E. Kar på peler og A | **1,46–1,51 (1,62–1,67): holder knapt** | 1,10–1,11 (1,22–1,25): holder ikke |

- **Er su midlere skjærstyrke, holder bare E med γQ 1,3, og marginen er liten.** Med 20 % lavere kraft for pelene side om side blir FS 1,42. Med leddet pelehode blir den 1,27. E krever derfor pelehoder som er innspent i plata. C holder med ψ2, men ikke med γQ 1,3. A, A2, B og D holder ikke.
- **Er su aktiv skjærstyrke, slik trykksonderingen gir den, holder ingen vei med middels leire.** Leira må da være fastere. E trenger ca. 1,35 × middels, C ca. 1,55 ×, B ca. 1,7 ×, D ca. 1,75 × og A og A2 ca. 1,8 × (tabellen under, med hvordan hver grense er funnet).
- **Grensene hviler på anslåtte faktorer for anisotropi** (direkte skjær 0,65 og passiv 0,4 av aktiv su, AN196). De må måles i prøveserien. Med 0,7 og 0,5 blir grensene lavere, og med 0,6 og 0,35 blir de høyere.
- Med bløt leire holder ingen løsning. G-D gir 0,68–0,71, og 0,75–0,77 med den laveste troverdige profilen. Den profilen er tilbakeregnet med isotrop su. Er su aktiv, er både profilen og FS for den for gunstige. Uten armeringsvirkning ved kanten er G-D 1,03–1,08 med γQ 1,3.
- **Trykksonderingen avgjør derfor om kjellerkonseptet kan brukes, og hvilken løsning som trengs.** Den bør gjøres før mer detaljprosjektering.

**Samkjøring etter trapperommet (2026-12-20), ikke kontrollert av reviewer:** de 15 pelene under utvidelsen i E–G og stripen (tre rader à 5 ved v 20,6, 22,8 og 25,0, AN147) er lagt inn i alternativene for E som armering (η 0,15, 5 peler per rad over bredden 17,4 m, `skraaning.json`, «peler_utvidelsen»). De gir ikke sideveis motstand, fordi de står forbi vt (18,25), og lasten over dem er ikke ført ned i dem (den ligger i muren og landkaret i snittet). Begge deler er på den sikre siden. FS for E øker med 0,02–0,05: med γQ 1,3 og midlere su fra 1,43–1,49 til 1,46–1,51, med aktiv su fra 1,05–1,08 til 1,10–1,11, og grensen for aktiv su går fra ca. 1,4 til ca. 1,35 × middels. Tallene for E under er regnet med dem. Uten dem gjelder de gamle tallene, som er på den sikre siden. A–D er ikke endret.

**Tredje kontrollrunde (2026-12-20), det som er rettet** (AN137–AN139, AN199):

- **Ingen dobbelttelling av pelene under karet på den sammensatte flaten.** Karet glir på +0,10 fram til vt, og flaten går over i en dyp bue. Bak vt står jorda under +0,10 i ro, og radene der gir sideveis motstand når karet skyver på hodene. Forbi vt følger jorda med karet ned til buen, og radene der virker bare som armering der buen krysser dem. Før fikk alle 105 pelene sideveis motstand (540 kN/m), og radene forbi vt fikk i tillegg armeringskraft. vt søkes nå også like foran og bak hver rad.
- **Sideveis motstand per pel er regnet med p-y** som for pelene ved kanten (AN131). Hodet sitter i karbunnen (+0,85) og forskyves 10 mm mot kanalen, mens jorda under +0,10 står. Med middels leire og innspent hode gir det 67–81 kN per pel, avhengig av hvor dypt fyllet går (AN137). Momentet i hodet blir 137–156 kNm per pel. Det er et krav til plata (AN138). Med leddet hode er kraften 28–29 kN.
- **Gruppevirkning rad for rad** som for pelene ved kanten (AN130). Radene står 2,8 m fra hverandre (6,9 D), og det gir p-multiplikatorene 1,0, 1,0 og 0,91. Pelene side om side (2,9 D) regnes uten reduksjon, som ved kanten. 20 % lavere er regnet som følsomhet. Med seks rader bak vt gir pelene 334–404 kN/m mot skyvet på 115–158 kN/m.
- **Aktiv su også i pelene:** armeringskraften (p_u = 9 su D) bruker nå samme reduksjon for anisotropi som flaten der den krysser raden. Den sideveis motstanden under karet bruker direkte skjær (0,65), som den flate delen av flaten. Det senker FS for G-D med aktiv su med ca. 0,01–0,02, og grensen går fra ca. 1,75 til ca. 1,8 × middels.
- **C er regnet med strekkpelenes sideveis motstand og armering,** og det er søkt etter minste antall og lengde (AN139).
- **Grensene for aktiv su er regnet på nytt.** B, C og D er nå regnet med 1,75 og 2,0 × middels, så ingen grense er ekstrapolert.
- Pelene under karet er ca. 23,35 m fra karbunnen (+0,85) til −22,5, ikke 22,8 m.

**Andre kontrollrunde (2026-12-20), det som ble lagt til** (tallene for kar på peler og strekkpeler er erstattet av tredje runde):

- **Anisotropi** (AN196): su-profilene i grunnlaget tolkes nå også som aktiv skjærstyrke fra CPTU. Langs flaten reduseres den mot direkte skjær (0,65) der flaten er flat, og mot passiv skjær (0,4) der den stiger. Faktorene er anslag (vanlige forhold er 0,6–0,7 og 0,35–0,5). Tabellene merket «isotrop» gjelder en profil som er midlere skjærstyrke.
- **Kar på peler** er regnet ferdig (AN197):
  - ca. 105 peler Ø406×12,5 til −22,5 under karet (sju rader à 15), og 6 kPa lettere kar fordi pelene tar oppdriften. Fra samkjøringen etter trapperommet kommer 15 under utvidelsen og stripen (AN147), til sammen ca. 120
  - pelenes vertikale last går ned under glideflatene, og pelene gir armering der sirklene krysser dem (η 0,15)
  - når hele karet glir, gir pelene sideveis motstand. Tallet fra andre runde (ca. 540 kN/m fra alle pelene) var regnet for gunstig og er rettet i tredje runde (334–404 kN/m fra radene bak vt).
- **Bæreevnebrudd under plata («under_plata») for kar på peler** gir 0,00–0,97 i resultatfila. Det er et modellartefakt: pelene tar karets last, så friksjonen under karet faller bort, mens pelene ikke er med som motstand i de små flatene. De er ikke vurdert.
- **Strekkpeler og lettere kar** (7,5 kPa lettere, ingen trykklast i pelene) og **kortere kjeller** (karet slutter ved v 15,45, 4 m kortere) er regnet. Strekkpelene er regnet om i tredje runde med sideveis motstand og armering.
- **Grensen for aktiv su:** for hver løsning er FS regnet med su-profilen 1,0, 1,25, 1,5, 1,75 og 2,0 × middels, tolket som aktiv su (`skraaning_tiltak_resultat.json`, alternativene «aktiv su (ADP)»).

**su-grensene etter tredje runde** (aktiv su, anisotropi 0,65 og 0,4):

| Løsning | Midlere su, middels: γQ 1,3 / ψ2 | Aktiv su, middels: γQ 1,3 / ψ2 | Aktiv su for 1,4 med γQ 1,3 | Aktiv su for 1,4 med ψ2 |
|---|---|---|---|---|
| A. G-D (pelene ved kanten) | 1,16–1,21 / 1,30–1,36 | 0,83–0,88 / 0,92–0,99 | ca. 1,8 × middels, interpolert (1,75: 1,38–1,50; 2,0: 1,56–1,70) | ca. 1,55 ×, interpolert (1,5: 1,35–1,48; 1,75: 1,56–1,71) |
| A2. G-D med spiss −28 | 1,17–1,22 / 1,31–1,39 | 0,85–0,90 / – | ca. 1,8 ×, interpolert (1,75: 1,38–1,50; 2,0: 1,56–1,70) | ikke regnet |
| B. G-D og motfylling 1,5 m | 1,21–1,26 / 1,36–1,43 | 0,86–0,91 / 0,96–1,03 | ca. 1,7 ×, interpolert (1,5: 1,26–1,36; 1,75: 1,45–1,58) | ca. 1,5 ×, interpolert like under kjørt faktor (1,41–1,54) |
| C. Strekkpeler med sideveis motstand, lettere kar og G-D (7 rader à 15 til −22,5) | 1,29–1,34 / 1,46–1,53 | 0,94–0,99 / 1,06–1,13 | ca. 1,55 ×, interpolert (1,5: 1,36–1,47; 1,75: 1,55–1,70) | ca. 1,35 ×, interpolert (1,25: 1,30–1,40; 1,5: 1,53–1,67) |
| D. Kortere kjeller (til v 15,45) og G-D | 1,18–1,22 / 1,32–1,39 | 0,84–0,89 / 0,94–1,01 | ca. 1,75 ×, interpolert like under kjørt faktor (1,41–1,54) | ca. 1,55 ×, interpolert (1,5: 1,37–1,50; 1,75: 1,59–1,75) |
| **E. Kar på peler og G-D** (med pelene under utvidelsen og stripen) | **1,46–1,51 / 1,62–1,67** | 1,10–1,11 / 1,22–1,25 | **ca. 1,35 ×, interpolert** (1,25: 1,32–1,35; 1,5: 1,54–1,60). Uten dem ca. 1,4 × | ca. 1,15 ×, interpolert (1,0: 1,22–1,25; 1,25: 1,49–1,55). Uten dem ca. 1,2 × |

- Tallene er laveste FS av sirklene under karet, fra gata, fra muren og den sammensatte flaten, for de tre dybdene på fyllet og vannstandene 20-års lavvann og fallende vannstand.
- «Regnet» betyr at FS er minst 1,4 ved den faktoren som er oppgitt. «Interpolert» betyr rett linje mellom de to regnede faktorene i parentes. Ingen grense er ekstrapolert.
- I profil: 1,35 × middels er ca. 27 + 2,0 kPa/m, 1,4 × ca. 28 + 2,1, 1,55 × ca. 31 + 2,3, 1,7 × ca. 34 + 2,5, 1,75 × ca. 35 + 2,6 og 1,8 × ca. 36 + 2,7 kPa/m under laggrensen fyll/leire.
- **Med aktiv su styres E av sirklene under karet** (1,10–1,11), ikke av den sammensatte flaten. Pelenes sideveis motstand avgjør derfor E når su er midlere, men ikke grensen for aktiv su.

**Kar på peler, rettet i tredje runde** (middels leire, midlere su, γQ 1,3, fyll −0,5 / −1,5 / −3,0, regnet om i samkjøringen etter trapperommet med de 15 pelene under utvidelsen og stripen som armering):

| Alternativ | Kar | Gata | Mur | Sammensatt |
|---|---|---|---|---|
| E, innspent hode (prisgrunnlaget) | 1,51 / 1,51 / 1,50 | 1,69 / 1,66 / 1,59 | 1,53–1,57 | **1,59 / 1,50 / 1,46** |
| E, ψ2 | 1,67 / 1,66 / 1,64 | 1,85 / 1,80 / 1,72 | 1,66–1,69 | 1,77 / 1,66 / 1,62 |
| E, pelene side om side 20 % lavere | 1,51 / 1,51 / 1,50 | 1,69 / 1,66 / 1,59 | 1,53–1,57 | 1,55 / 1,46 / 1,42 |
| E, leddet hode | 1,51 / 1,51 / 1,50 | 1,69 / 1,66 / 1,59 | 1,53–1,57 | 1,41 / 1,32 / 1,27 |

- Den sammensatte flaten som styrer, glir til like foran den nordligste raden under karet (vt 18,25) og har bunn ca. −10 til −12. Seks rader står bak vt og gir 334–404 kN/m.
- Sirklene under karet styres av pelenes vertikale last og armeringen, og endres ikke av rettelsen.

**Strekkpeler (C), søk etter minste antall og lengde** (middels leire, midlere su, laveste FS):

| Strekkpeler under karet | γQ 1,3 | ψ2 | Pelemeter / stål (grovt) |
|---|---|---|---|
| 4 rader à 15 til −15 | 1,22–1,26 | 1,37–1,44 | ca. 950 m / 115 t |
| 7 rader à 15 til −15 | 1,24–1,28 | 1,39–1,46 | ca. 1 660 m / 202 t |
| **4 rader à 15 til −22,5 (minste som når 1,4 med ψ2)** | 1,25–1,30 | **1,41–1,48** | **ca. 1 400 m / 170 t** |
| 7 rader à 15 til −22,5 | 1,29–1,34 | 1,46–1,53 | ca. 2 450 m / 297 t |
| 13 rader à 15 til −22,5 | 1,35–1,40 | 1,50–1,57 | ca. 4 550 m / 552 t |

- **Med γQ 1,3 når ingen C 1,4 med middels leire og midlere su.** Sirklene som starter under den nordre delen av karet (v ca. 15–17) og går ut i kanalen, stopper på 1,35–1,40 uansett antall. De bærer karets last, fordi strekkpelene ikke tar trykk. Den sammensatte flaten styres av en bue fra v ca. 1,5 med bunn ca. −22, der ingen rad står bak vt.
- Med ψ2 holder C fra 4 rader à 15 til −22,5 (60 strekkpeler). Med 15 m peler holder den ikke. Mengdene er i tillegg til de 60 pelene ved kanten.
- Mengdene er regnet med pelene fra karbunnen (+0,85) og 121 kg/m (Ø406×12,5).

**Lengre peler endrer ikke konklusjonen:** G-D med spiss −28 er regnet. Spissen står da minst 3 m under den dypeste styrende flaten etter et nytt søk. Den sammensatte flaten har bunn −15 til −18 med γQ 1,3. Det gir 1,17–1,22 med γQ 1,3 og 1,31–1,39 med ψ2 (isotrop su), mot 1,16–1,21 og 1,30–1,36 med spiss −22,5. Med aktiv su trengs fortsatt ca. 1,8 × middels. Den sammensatte flaten styres av skyvet og karets last, ikke av pelelengden.

**Den laveste troverdige profilen:** FS 1,0 i dag nås ved ca. 1,1–1,12 × bløt (AN194). Med 1,1 × bløt (11 + 1,1 kPa/m) gir G-D 0,75–0,77 med γQ 1,3. De andre løsningene er ikke regnet med denne profilen. Profilen er tilbakeregnet med isotrop su. Er su aktiv skjærstyrke, gir samme profil lavere FS langs flaten, så tallene er for gunstige.

**Krav til trykksonderingen og tolkningen** (AN198):

- su-grensene er **aktiv** skjærstyrke. Nkt kalibreres mot de uforstyrrede prøvene (treaksforsøk, aktiv), og direkte og passiv skjær måles eller anslås fra prøveserien.
- Den karakteristiske profilen er en forsiktig verdi: under middelet av målingene, og ikke over den laveste av de to CPTU-ene ved kanten i noen dybde.
- Profilen sammenlignes med grensen i hele dybden fra laggrensen til ca. −20.

**Første kontrollrunde (resultatene under gjelder isotrop su, altså en profil som er midlere skjærstyrke):**

**Hva kontrollen endret (2026-12-20):**

- **Skyvet fra Fjordgata er lagt inn** (AN190). Karet holder igjen Fjordgata: jordtrykk i hvile mot sydveggen fra +4,6 til tennene på +0,10, med trafikk og overskytende vanntrykk, er 115–158 kN/m (158 med grunnvann på +2,0 og γQ 1,3). Det virker på bruddlegemet med den andelen av karets bunn som ligger i legemet. Skyvet regnes helt med for den sammensatte flaten.
- **Glideflater som starter under Fjordgata** («gata», med trafikk på gata) og en **sammensatt flate** er tatt med. I den sammensatte flaten glir hele karet på +0,10 og går over i en sirkel gjennom leira (Janbu, uten korreksjonsfaktor). Den er dimensjonerende i nesten alle tilfellene.
- **To lastnivåer:** vedvarende nyttelast (ψ2) som før, og karakteristisk nyttelast med γQ 1,3. Udrenert brudd skjer på kort tid, og da er den karakteristiske lasten riktigere (AN191). Grunnlaget bruker det strengeste. Hvilket lastnivå som gjelder, låses når NS-EN 1997-1 og NS-EN 1990 med nasjonalt tillegg er skaffet.
- **Søket er utvidet:** sentrum fra v 0, laveste punkt ned til −30, og finsøk rundt minimum. Kanalbunnen er forlenget flat på −4 til v 80 (AN127) og regnet 0,5 m dypere som følsomhet.
- **Armeringsvirkningen er vist med og uten:** FS er regnet med full armering (η per rad ved 20 mm, leddet hode), halv armering og ingen armering.
- Tallene er laveste FS over 20-års lavvann og fallende vannstand (vannstandene som styrte før).

**Beregningen:** `uv run scripts/kjeller_skraaning.py --global-measures`. Inndata står i `beregninger/skraaning.json` («globale_tiltak»), og resultatet i `beregninger/skraaning_tiltak_resultat.json`. Modellen ved kanten er den samme (kantbjelke 1,0 m, plastring 1,5 m). Pelenes armeringskraft er η · √(2 p_u M_pl) per pel der en glideflate krysser en rad (AN128–AN130).

**Resultat, middels leire** (FS for fyll −0,5 / −1,5 / −3,0. «Kar» er sirkler som starter under karet, «mur» sirkler fra muren, «sammensatt» karet som glir og en dyp sirkel):

| Alternativ | γQ 1,3: kar | γQ 1,3: mur | γQ 1,3: sammensatt | ψ2: kar | ψ2: sammensatt |
|---|---|---|---|---|---|
| G-D, full armering (valgt som prisgrunnlag) | 1,32 / 1,29 / 1,26 | 1,50–1,54 | **1,21 / 1,17 / 1,16** | 1,50 / 1,46 / 1,42 | **1,36 / 1,32 / 1,30** |
| G-D, halv armering | 1,21 / 1,19 / 1,17 | 1,35–1,37 | 1,16 / 1,14 / 1,11 | 1,37 / 1,35 / 1,31 | 1,32 / 1,29 / 1,25 |
| G-D, uten armering (bare vertikal last i pelene) | 1,08 / 1,07 / 1,03 | 1,18–1,20 | 1,10 / 1,09 / 1,05 | 1,22 / 1,21 / 1,16 | 1,25 / 1,24 / 1,18 |
| G-D, armeringen 20 % lavere (pelene side om side) | 1,28 / 1,25 / 1,23 | 1,44–1,47 | 1,20 / 1,16 / 1,14 | – | – |
| G-D, hele skyvet på sirklene under karet | 1,17 / 1,13 / 1,21 | 1,50–1,54 | 1,21 / 1,17 / 1,16 | – | – |
| G-D, kanalbunnen 0,5 m dypere | 1,27 / 1,24 / 1,22 | 1,34–1,43 | 1,17 / 1,13 / 1,12 | – | – |
| G-D, snitt gjennom trapperommet (stripe) | 1,30 / 1,28 / 1,25 | 1,44–1,47 | 1,20 / 1,16 / 1,16 | 1,48 / 1,44 / 1,40 | 1,35 / 1,31 / 1,29 |
| G-D og motfylling 1,0 m (v 37–46) | 1,38 / 1,36 / 1,32 | 1,55–1,61 | 1,23 / 1,19 / 1,18 | – | – |
| G-D og motfylling 1,5 m (v 35–48), reserve | 1,43 / 1,41 / 1,36 | 1,69–1,72 | 1,26 / 1,23 / 1,21 | 1,63 / 1,58 / 1,53 | 1,43 / 1,39 / 1,36 |
| G-D uten armering og motfylling 1,5 m | 1,26 / 1,24 / 1,21 | 1,42–1,49 | 1,19 / 1,18 / 1,13 | – | – |
| Kar på peler (ca. 100 peler til −22,5, 6 kPa lettere kar) og G-D | 1,49 / 1,49 / 1,46 | 1,50–1,54 | (1,37 / 1,11 / 1,16) | 1,65 / 1,63 / 1,60 | (1,53 / 1,27 / 1,29) |
| Kar på peler og G-D uten armering | 1,17 / 1,17 / 1,16 | 1,17–1,19 | (1,10 / 0,96 / 0,90) | – | – |
| Kar på peler, G-D og motfylling 1,5 m | 1,64 / 1,64 / 1,57 | 1,69–1,72 | (1,46 / 1,24 / 1,34) | – | – |

- Tallene i parentes er for lave: når karet står på peler, bærer pelene lasten, og friksjonen under karet faller bort i modellen, men pelenes motstand mot at karet glir er ikke regnet med i disse radene. Med motstanden, rettet i tredje runde, står kar på peler i tabellen «Kar på peler, rettet i tredje runde» over.
- **Fast leire** (G-D, γQ 1,3): kar 1,73–1,86, mur 1,66–2,15, sammensatt 1,61–1,71. Løsningen holder, og armeringen trengs ikke for kar og mur (se tabellen «Hva trykksonderingen låser»).
- **Bløt leire** (G-D): 0,68–0,71 sammensatt og 0,74 under karet med γQ 1,3, og 0,77–0,80 sammensatt med ψ2.
- **Den sammensatte flaten er regnet forsiktig:** jordtrykk i hvile (K0 0,5) selv om karet beveger seg bort fra gata, og ingen korreksjonsfaktor i Janbu (vanligvis ca. 1,05 for slike flater). Det er ikke brukt til å heve tallene.

**Bløt leire og dagens tilstand (tilbakeregning):**

| su-profil under fyllet | FS i dag (gata/kar, laveste) | G-D, γQ 1,3, sammensatt |
|---|---|---|
| Bløt, 10 + 1,0 kPa/m | 0,90–0,95 | 0,68–0,71 |
| 1,1 × bløt, 11 + 1,1 kPa/m | 0,98–1,04 | – |
| 1,2 × bløt, 12 + 1,2 kPa/m | 1,07–1,13 | 0,81–0,84 |
| 1,3 × bløt, 13 + 1,3 kPa/m | 1,16–1,23 | 0,88–0,91 |
| Middels, 20 + 1,5 kPa/m | 1,55–1,65 | 1,16–1,21 |

- Dagens tilstand står med FS 1,0 ved ca. 1,1–1,12 × bløt (su ca. 11 + 1,1 kPa/m). Det er den laveste profilen som er troverdig, fordi skråningen har stått i over 150 år, også ved 20-års lavvann. Med 1,1 × bløt gir G-D 0,75–0,77 med γQ 1,3. De andre løsningene er ikke regnet med den profilen.

**su-grensen for trykksonderingen, isotrop su** (G-D, full armering, laveste av kar, mur og sammensatt). Grensene for aktiv su står under «su-grensene etter tredje runde» over:

| su-profil under laggrensen fyll/leire | γQ 1,3 | ψ2 |
|---|---|---|
| 0,9 × middels (18 + 1,35 kPa/m) | 1,05–1,09 | – |
| Middels (20 + 1,5) | 1,16–1,21 | 1,30–1,36 |
| 1,1 × middels (22 + 1,65) | 1,27–1,32 | – |
| 1,2 × middels (24 + 1,8) | 1,37–1,44 | 1,54–1,63 |
| 1,3 × middels (26 + 1,95) | 1,47–1,56 | 1,66–1,76 |

- **Grensen med isotrop su:** med det strengeste lastnivået holder G-D 1,4 fra ca. 1,25 × middels (ca. 25 + 1,9 kPa/m, interpolert mellom 1,2 og 1,3). Med ψ2 er grensen anslått til ca. 1,05 × middels (ikke regnet). **For trykksonderingen gjelder grensene for aktiv su**: ca. 1,8 × middels for G-D og ca. 1,35 × middels for kar på peler (se «su-grensene etter tredje runde»).
- **Uten armeringsvirkningen** trengs ca. 1,35–1,4 × middels (anslått ved forholdstall fra tabellen, ikke regnet).
- Trykksonderingen leses direkte mot denne profilen: ligger su over den i hele dybden fra laggrensen til ca. −20, kan G-D brukes. Ligger den under, må lasten ned eller karet bæres på annen måte.

**Byggefasene** (middels leire, ψ2, uten armering der pelene ikke er satt):

| Fase | Kar / gata | Sammensatt |
|---|---|---|
| I dag | 1,55–1,65 | – |
| Plata i landkaret (7,5 kPa) før pelene | 1,55–1,61 | – |
| Plata og trapperommet før pelene | 1,39–1,44 | – |
| Karet støpt før pelene, uten nyttelast | 1,38–1,44 (mur 1,23–1,49) | 1,42–1,56 |
| Karet støpt med pelene, uten nyttelast | 1,65–1,77 | 1,59–1,70 |

- **Rekkefølgen er fastsatt:** plata i landkaret, så pelene (presset mot plata) og koblingen til plata, så trapperommet og karet. Trapperommet og karet belastes ikke før pelene er satt og koblet. Da er ingen mellomfase lavere enn i dag for sirklene under karet og fra gata. Glideflatene fra muren er 1,23–1,49 hvis karet støpes før pelene, og det er en grunn til at karet ikke kan støpes før pelene. Pressutstyret er en lokal last på plata og ikke regnet med.
- Gravingen for karet avlaster grunnen der de dype glideflatene starter, og er gunstig for dem. Bermfasen foran sydveggen står i `beskrivelse/G-02_midlertidig_sikring.md`.

**Hva 20 mm og 50 mm forskyvning betyr** (armeringsvirkningen krever at jorda forskyves ved glideflaten, AN129). Kontrollplanen for geoteknikk (KG2) krever at elementberegningen viser at natursteinsmuren tåler forventet forskyvning og rotasjon, og at armeringsløsningen ellers ikke er akseptabel:

- **Natursteinsmuren** står i bruddlegemet for sirklene fra muren og under karet. Følger den jorda, flytter foten seg 20 mm (50 mm) mot kanalen i forhold til karet. Om den tåler det, avhenger av om den roterer eller forskyves. Det er ikke vist. 20 mm i rotasjon over ca. 2,6 m høyde er ca. 1:130, som er mye for en tørrmur.
- **Fugen mellom trapperommet og karet** er dimensjonert for 20–50 mm åpning og 10 mm lukking (AN144). Med peler også under utvidelsen og stripen (AN147) er utnyttelsen 0,63–0,99, og bevegelsen måles med tiltaksgrense (`notat_heis.md`).
- Beregningen over sammenligner krefter. Den sier ikke om jorda flytter seg ca. 20 mm og stopper der, om leira flyter mellom pelene, eller hvor mye muren, karet og fugen flytter seg på veien. **Armeringsvirkningen vises med prosjektets egen elementberegning med styrkereduksjon, prøvd mot et kjent regneeksempel, før løsningen kan låses.** Som kontroll dimensjoneres pelene også for full flytelast fra jorda uten antakelse om forskyvning (`notat_sporsmal_geoteknikk.md`, spørsmål 7).

#### Alternativer og valg (revidert etter tredje kontrollrunde)

Veiene videre stilt opp mot hverandre. FS er laveste flate med γQ 1,3 og middels leire tolket som midlere skjærstyrke, med ψ2 i parentes. «Holder for» er den aktive su-profilen fra CPTU som trengs for 1,4 med γQ 1,3 (se «su-grensene etter tredje runde» for hvordan hver grense er funnet).

**Med middels leire tolket som aktiv skjærstyrke holder ingen vei 1,4.** Det er et gyldig resultat. Tabellen viser derfor hva hver vei krever av leira, og hva den koster i grove mengder.

| Vei videre | FS, middels (midlere su) | Holder for (aktiv su) | Mengder (grove) | Krever |
|---|---|---|---|---|
| A. Pelene ved kanten (G-D) | 1,16–1,21 (ψ2 1,30–1,36) | ≥ ca. 1,8 × middels (36 + 2,7 kPa/m) | 60 Ø406×12,5, ca. 1 370 pelemeter, ca. 166 t stål | At armeringsvirkningen vises med prosjektets elementberegning |
| A2. A med spiss −28 | 1,17–1,22 (ψ2 1,31–1,39) | ≥ ca. 1,8 × middels | 60 × 28,3 m, ca. 1 700 pelemeter, ca. 206 t stål | Som A. Gir ingenting. |
| B. A og motfylling 1,5 m i kanalen | 1,21–1,26 (ψ2 1,36–1,43) | ≥ ca. 1,7 × middels (34 + 2,5) | A, ca. 420 m³ stein og ca. 165 m³ mudring | Tillatelse til tiltak i sjø og mudring (kommunen, havnemyndigheten, og Statsforvalteren ved forurenset sjøbunn) |
| C. A, strekkpeler med sideveis motstand og 7,5 kPa lettere kar | 1,29–1,34 (ψ2 1,46–1,53) | ≥ ca. 1,55 × middels (31 + 2,3) med 7 rader à 15 | A og 60–105 strekkpeler Ø406×12,5 til −22,5: minst 60 med ψ2 og midlere su (ca. 1 400 pelemeter, ca. 170 t), 105 ved grensen for aktiv su (ca. 2 450 pelemeter, ca. 297 t). Ca. 100 m³ mindre betong i karet. | Innspente pelehoder. Oppdriften regnes på nytt. Holder ikke med γQ 1,3 og midlere su, uansett antall (høyst 1,35–1,40). |
| D. A og kortere kjeller (karet slutter ved v 15,45) | 1,18–1,22 (ψ2 1,32–1,39) | ≥ ca. 1,75 × middels (35 + 2,6) | A, ca. 68 m² (ca. 21 %) mindre kjeller, ca. 100 m³ mindre betong | Endring av prosjektet og arealet |
| **E. Kar på peler og A** | **1,46–1,51 (ψ2 1,62–1,67)** | **≥ ca. 1,35 × middels (27 + 2,0)** | **ca. 180 peler Ø406×12,5 (105 under karet og 15 under utvidelsen og stripen), ca. 4 170 pelemeter, ca. 506 t stål, ca. 75 m³ mindre betong i karet** | **Innspente pelehoder i plata (137–156 kNm per pel ved 10 mm). Det som står under «Følger for resten av kjelleren hvis karet står på peler».** |

**Valgt som prisgrunnlag: E, kar på peler med pelene ved kanten.** Begrunnelsen:

- Det er den eneste veien som holder 1,4 med γQ 1,3 når middels leire er midlere skjærstyrke, og den som krever minst av leira når su er aktiv (ca. 1,35 × middels, mot 1,55–1,8 × for de andre).
- Den angriper årsaken: karets last føres ned under glideflatene, og pelene under karet tar skyvet fra Fjordgata (115–158 kN/m) med 334–404 kN/m.
- Den avhenger mindre av armeringsvirkningen ved kanten. Uten den er A bare 1,03–1,08.
- Marginen er liten (1,46). Den forutsetter innspente hoder, og faller til 1,42 hvis pelene side om side gir 20 % mindre. Med leddet hode holder den ikke (1,27).
- Den er dyrest: ca. 340 t mer stål enn A (pelene under karet, utvidelsen og stripen). Det er prisen for at løsningen holder med middels leire når su er midlere.
- **C er ikke valgt:** ved grensen for aktiv su (ca. 1,55 ×) trenger C like mange peler under karet som E (105), og den holder for et smalere spenn. Med midlere su holder C bare med ψ2. C sparer bare der leira er så fast at A nesten holder alene.

**Reserve og besparelse:**

- **Aktiv su minst ca. 1,8 × middels:** pelene under karet sløyfes, og A holder alene. Det er besparelsen mot prisgrunnlaget (ca. 120 peler og 340 t stål).
- **Aktiv su mellom ca. 1,35 og 1,8 × middels:** E står. I den øvre delen av spennet kan antallet rader under karet regnes ned («Slik låses antallet»).
- **Aktiv su under ca. 1,35 × middels:** ingen av veiene holder. Da må kjelleren i tillegg gjøres mindre eller lettere (D og C kan kombineres med E), og det regnes på nytt med den målte profilen. Holder ikke det heller, må kjellerkonseptet vurderes på nytt.
- **Viser prøveserien mindre anisotropi** (direkte og passiv skjær nærmere aktiv), går grensene ned mot grensene for midlere su. Da holder E med middels leire.
- B (motfylling) er ikke reserve. Den gir lite (ca. 0,05) og krever tillatelser.

**Forbeholdene som betyr mest:**

- Leira er ikke målt (AN74), og anisotropifaktorene er anslag (AN196). Alle grensene hviler på dem.
- Lastnivået låses mot NS-EN 1997-1 og NS-EN 1990 med nasjonalt tillegg, som ikke er skaffet (AN191).
- Armeringsvirkningen ved kanten er ikke vist med deformasjonsberegning. Den vises med prosjektets egen elementberegning (AN128–AN131, `notat_sporsmal_geoteknikk.md`).
- Kar på peler er et overslag. Pelenes sideveis motstand under karet er regnet ved 10 mm forskyvning med innspent hode (AN137, AN138), og pelene under karet er ikke dimensjonert.
- Skyvet er regnet med jordtrykk i hvile, og Janbu er regnet uten korreksjonsfaktor.

#### Følger for resten av kjelleren hvis karet står på peler

Det som står her, er ikke regnet. Det må gjøres før veien kan låses (AN199).

**Peler under utvidelsen og stripen (AN147):** når karet står på peler, kommer 15 peler i tillegg: tre rader ved v ca. 20,6, 22,8 og 25,0, 5 per rad, samme type og spiss som pelene under karet, ca. 350 pelemeter. Antallet under karet går da fra ca. 105 til ca. 120. Pelene presses fra gropa før utvidelsen støpes, mellom vangene E og F eller gjennom dem. I stabiliteten er de regnet med som armering, men ikke med sideveis motstand eller last ned i dem (samkjøringen etter trapperommet, «Tiltak for de dype glideflatene»). Uten dem er FS for E 0,02–0,05 lavere, som er på den sikre siden. Uten dem holder ikke fugen (`notat_heis.md`). Pelemeter og tonn i «Alternativer og valg» er regnet med dem.

- **Glidningen med tennene:** FS 1,70 og FSd 1,08 (avsnittet «Tennene ved veggene» over, og `notat_fundamentering.md`) bygger på normalkraften under plata. Når pelene bærer karet, faller den bort, helt eller delvis, fordi jorda under plata setter seg fra den. Glidningen må regnes på nytt med pelenes sideveis motstand som det som holder igjen (334–404 kN/m ved 10 mm) og uten friksjon under plata. Tennene kan da bli overflødige, eller de må beholdes for byggefasen før pelene er koblet.
- **Oppdriften:** ved stormflo (+3,20) løfter vannet karet, og pelene får strekk. Med tidevannet veksler aksiallasten mellom trykk og strekk to ganger i døgnet. Skjøtene, koblingen til plata og friksjonen langs pelene må tåle vekslende last, og friksjonen i leire kan falle ved gjentatt last. Ballasten i karet (6 kPa lettere) bestemmes etter det.
- **Plata som pelebåret:** plata blir en flatdekke på ca. 120 peler (105 under karet i ca. 2,8 × 1,16 m rutenett og 15 under utvidelsen og stripen). Gjennomlokking ved hvert pelehode og momentene fra de innspente hodene (137–156 kNm per pel ved 10 mm) må tas i plata. Det kan kreve tykkere plate eller forsterkning ved hodene, og det motvirker de 75 m³ som spares.
- **Setningsforskjeller:** karet på peler setter seg lite. Langveggene mot naboene, natursteinsmuren og trapperommet (delvis på pelene ved kanten) står på jord eller på andre fundamenter. Fugene og overgangene må tåle forskjellen, og den må regnes når leira er målt.
- **Pelesetting i gropa:** pelene ved kanten presses mot plata i landkaret. Pelene under karet må settes i gropa før plata er støpt, uten plate å ta mothold i. Mothold må da komme fra en ramme forankret i allerede satte peler, eller fra en plate støpt først med utsparinger. Pelene settes ved siden av understøpingene av nabobyggene, og fortrengningen (åpne rør med plugg, AN136) og eventuelle vibrasjoner må holdes innenfor grenser som kontrollplanen fastsetter.

#### Hva trykksonderingen låser

Kontrollplanen for geoteknikk (KG1–KG3) viser til denne tabellen.

| Utfall (aktiv su under laggrensen fyll/leire, forsiktig karakteristisk verdi) | Tiltak |
|---|---|
| ≥ ca. 1,8 × middels (ca. 36 + 2,7 kPa/m) | A: pelene ved kanten alene. Pelene under karet sløyfes. |
| Ca. 1,35–1,8 × middels | E: kar på peler og pelene ved kanten (prisgrunnlaget) |
| Under ca. 1,35 × middels (ca. 27 + 2,0 kPa/m) | Ingen vei holder. Kjelleren gjøres mindre eller lettere i tillegg, og det regnes på nytt. |
| Bløt (ca. 11 + 1,1 kPa/m, den laveste troverdige) | Ingen løsning holder. Kjellerkonseptet må vurderes på nytt. |
| Sprø leire eller kvikkleire | Kravet økes med fs etter NVE (K169). Om pelene kan regnes som armering i sprø leire, må prosjektets elementberegning vise (`notat_sporsmal_geoteknikk.md`, spørsmål 3 og 7). |
| Fast grunn eller berg innen ca. 25 m | Spissbærende peler til fast grunn, også under karet |
| Prøveserien gir andre forhold for direkte og passiv skjær enn 0,65 og 0,4 | Grensene regnes om med de målte forholdene før tabellen brukes |

**Slik låses antallet:** su-profilen settes inn i `skraaning.json` og `kantsone.json`. Deretter kjøres `uv run scripts/kjeller_kantsone.py` (η per rad i `kantsone_resultat.json`, «peler» → «sideveis_jord_i_bevegelse» → «armering»), η settes inn i alternativene, og `uv run scripts/kjeller_skraaning.py --global-measures --only <navn>` kjøres, med «adp» og faktorene for anisotropi fra prøveserien. Det minste antallet rader à 15 som gir FS ≥ 1,4 for «kar», «gata», «mur», «sammensatt» og snittet gjennom trapperommet, velges.
