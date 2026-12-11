# Glidning og horisontal stabilitet av karet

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

**Krav som er brukt** (antatt, RIB fastsetter): FS ≥ 1,5 karakteristisk og FSd ≥ 1,0. Vekten regnes med faktor 0,9 og 10 kPa trafikk samtidig med +3,20. +3,20 er allerede over 200-årsflommen med klimapåslag (+2,80). 20 kPa samtidig er tatt med som følsomhet.

**Vurdering:**
- **Fem eller åtte tenner på 0,5 m holder ikke.** Med vekt × 0,9 er FSd 0,81–0,98, og mekanisme (b) styrer, altså at plata glir over jorda mellom tennene.
- **Elleve tenner på 0,5 m med ca. 1,9 m avstand** oppfyller kravet: FS 1,54 og FSd 1,06 ved +3,20, og 1,64 og 1,15 ved fallende tidevann. Blokken styrer, så den antatte mobiliseringen betyr ikke noe. Avstanden er under 3–4 ganger dybden. Marginen er liten.
- **Åtte tenner på 1,0 m** gir mer margin: FS 1,79 og FSd 1,23, og FSd 0,99 med 20 kPa trafikk samtidig med +3,20. De graves ned til ca. −0,15, under middelvann, og gravingen for tennene blir ca. 68 m³ mot ca. 47 m³.
- **Flere tenner hjelper ikke** når blokken styrer. Da må tennene gå dypere.
- **Anbefaling:** grunnlaget får elleve tenner på 0,5 m med ca. 1,9 m avstand, ned til ca. +0,35. **Tannform A, rektangulær 0,5 m,** er valgt (byggherren, 2026-12-06, avsnittet «Tannform»). Alternativ B, sagtann med bunn 0,3 m og 1:1 mot Fjordgata, brukes hvis grøfta ikke står. Krever RIB 20 kPa trafikk samtidig med +3,20, blir det åtte tenner på 1,0 m. Blir bygget vesentlig lettere enn opptalt, for eksempel uten 3.–5. etasje, må glidningen regnes på nytt.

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

Alle har bunnen på +0,35, og det er elleve tenner:

| Form | Glidning +3,20, FS (FSd), 10 / 20 kPa | Løft fra skrå side ved arbeidslast | Holder mot løft | Betong | Graving under bunn grop | Bredde ved XPS | Utførelse |
|---|---|---|---|---|---|---|---|
| **A. Rektangulær 0,5 m, loddrette sider** | **1,54 (1,06) / 1,23 (0,84)** | 0 | 68 kN | **61 m³** | 47 m³ | **0,50 m** | to loddrette sider, står bare kort tid i tørr masse |
| B. Sagtann, bunn 0,3 m, loddrett mot kanalen, 1:1 mot Fjordgata | 1,54 (1,06) / 1,23 (0,84) | 0 | 34 kN | 76 m³ | 52 m³ | 0,92 m | én loddrett side, den skrå står i tørr masse |
| C. Sagtann, bunn 0,3 m, loddrett mot kanalen, 60° mot Fjordgata | 1,54 (1,06) / 1,23 (0,84) | 0 | 34 kN | 59 m³ | **42 m³** | 0,66 m | den skrå siden står omtrent som en loddrett |
| D. Trapes, bunn 0,3 m, 1:1 på begge sider | 1,54 (1,06) / 1,23 (0,84) | **59 % av N** | 0 | 116 m³ | 75 m³ | 1,55 m | ingen loddrette sider, står best |
| E. Sagtann, bunn 0,3 m, loddrett mot kanalen, 1:1,5 mot Fjordgata | 1,54 (1,06) / 1,23 (0,84) | 0 | 34 kN | 96 m³ | 63 m³ | 1,24 m | den skrå siden står under vann, den loddrette ikke |

Ved fallende tidevann (0,5 m etterslep) er FS 1,64 (1,15) for alle formene. Vanntrykket mot plata ved +3,35 er 8 160 kN. Tennene holder høyst 0,8 % av det mot løft.

**Vurdering:**
- **Glidningen er lik for alle formene.** Blokken gjennom bunnen av tennene styrer, og den avhenger bare av dybden. Formen kan velges etter utførelse og volum.
- **Løft:** ingen form holder karet nede (under 1 % av vanntrykket). Det er vekten som gjør det (utnyttelse høyst 0,87, `notat_fundamentering.md`). Men en skrå side mot kanalen (D) overfører glidekraften som løft. Ved arbeidslast ved +3,20 tar den ca. 59 % av normalkraften bort fra kontakten under plata. Den bør derfor ikke brukes, selv om den står best i grøfta.
- **Den loddrette siden mot kanalen** må graves i tørr masse i alle de anbefalte formene. Det krever at grunnvannet i gropa ved lavvann ligger under +0,35. Det er ikke kjent (oppgaven om permeabilitet). Gjør det ikke det, må grøfta støttes, for eksempel med en stålplate mot kanalsiden som blir stående.
- **A, rektangulær 0,5 m,** er den enkleste: vanlig skuff, minst betong og minst XPS som faller bort. Den har to loddrette sider, som raser lettere.
- **B, sagtann med 1:1 mot Fjordgata,** har bare én loddrett side, og grøfta står bedre. Den har ca. 15 m³ mer betong enn A og tar ca. 0,4 m mer av XPS-en per tann.
- **C** sparer litt graving, men den skrå siden står omtrent som en loddrett. Den gir ingen fordel i utførelsen.
- **E** trengs bare hvis den skrå siden må stå under vann. Den loddrette siden må likevel graves i tørr masse.

**Anbefaling:** A, rektangulær 0,5 m, med B, sagtann med bunn 0,3 m og 1:1 mot Fjordgata, som alternativ hvis entreprenøren mener grøfta ikke står. De gir samme sikkerhet. I B må den loddrette siden vende mot kanalen, og det må stå tydelig på tegningene. **Byggherren valgte A 2026-12-06.** Grunnlaget er rettet.

## Vurdering

- **Ved normal vannstand** er glidning ikke et problem, uansett glideflate.
- **Ved dimensjonerende vannstand +3,20 glir karet hvis plata ligger på membran eller XPS med PE** (FS 0,6–1,3). Det samme gjelder i byggefasen med flomåpninger på +2,30 (FS 0,8–1,1). Grunnlaget med membran og XPS under plata er derfor ikke trygt mot glidning.
- **Plata direkte på et ru renseskikt,** eller XPS uten PE-folie, gir FS ca. 1,8 med aktivt jordtrykk ved +3,20, men bare ca. 1,2 i hvile, og ca. 1,4 med trafikklast 20 kPa. Det er i underkant av det vanlige kravet på ca. 1,5.
- **Med tverrgående tenner på 0,5–1,0 m** blir FS 2,2–2,7 med aktivt jordtrykk, og 1,6–1,8 i hvile, forutsatt at tennene står tett nok til at jorda mellom dem følger med. Med elleve tenner (ca. 1,9 m avstand) og den opptalte egenvekten er kravet oppfylt, med liten margin (avsnittet «Avstanden mellom tennene»).
- **Vekten i tabellene over** er RIBs generelle egenvekter (§ 1, 10 009 kN). Den opptalte egenvekten etter ombyggingen er 12 958 kN (`beregninger.md` § 10). Ved stormflo tar oppdriften det meste, så den opptalte vekten gir vesentlig høyere FS. Tabellene er derfor konservative.
- **Byggefasen er kritisk** før bygget er koblet til. Den krever plate uten glidesjikt, og at understøpingen og stemplingen mot Fjordgata står til karet er ferdig og koblet til bygget. Alternativt må terskelen for flomåpningene senkes.
- **Det som er usikkert, er skyvekraften:**
  - jordtrykket fra fyllet under Fjordgata, der verken friksjonsvinkel eller terreng er kontrollert
  - trafikklasten (busser og varelevering kan gi 20 kPa)
  - hvor stivt karet er, altså om jordtrykket er aktivt eller i hvile
  - etterslepet for grunnvannet
- **Global stabilitet mot kanalen** (glideflate gjennom leira under) er ikke regnet. Det er et geoteknisk spørsmål som henger på trykksonderingen. Den er regnet senere i dette notatet (avsnittet «Global stabilitet»), med de opptalte lastene og med betongvangene mot kanalen (revidert 2026-12-06).

## Anbefaling

1. **Ingen glidesjikt under plata.** Plata støpes direkte på et ru renseskikt, uten membran og uten PE-folie.
   - **Radon og fukt:** karet er vanntett betong, og radonsperre søkes det dispensasjon fra. Det henger sammen med dispensasjonen fra kravet om radonsperre.
   - **Isolasjon:** XPS flyttes over plata, eller legges uten PE-folie (friksjon ca. 0,5–0,6 målt) og med tenner gjennom. Det henger sammen med XPS-vurderingen.
2. **Tverrgående tenner under plata,** ca. 0,5 m dype, parallelt med Fjordgata, **elleve stk. med ca. 1,9 m avstand** (revidert 2026-12-06, avsnittet «Avstanden mellom tennene»). Den første versjonen hadde 3–4 m avstand, og det var for langt. Med opptalt egenvekt × 0,9 gir elleve tenner FS 1,54 og FSd 1,06 i hvile ved +3,20. Skal 20 kPa trafikk regnes samtidig med +3,20, blir det åtte tenner på 1,0 m.
   - **Ulempe:** tennene graves ned til ca. +0,35, under middel høyvann, og øker gravingen med ca. 47 m³ (11 × 17,05 × 0,5 × 0,5, tann A), eller ca. 68 m³ med åtte tenner på 1,0 m.
   - **Fordel:** tennene stiver også av plata og kan kombineres med lokale fortykkelser under søylene.
3. **Byggefasen:** plata støpes uten glidesjikt, og sikringen mot Fjordgata (understøping og stempling) beholdes til karet er koblet til bygget.
4. **Avklares før detaljprosjekteringen:**
   - fyllet under Fjordgata og trafikklasten
   - etterslepet for grunnvannet (permeabiliteten)
   - om natursteinsmuren kan regnes med
   - global stabilitet ved trykksondering
5. **Kontroll:** RIB kontrollerer etter Eurokode 7 med nasjonalt tillegg, og geotekniker kontrollerer jordtrykk, glideplan og global stabilitet.

## Følger for grunnlaget

- **Fundamentløsningen:** «plate som såle» står, men med krav om ingen glidesjikt under og med tverrgående tenner.
- **Graveplanen:** tennene gir elleve grøfter, 0,5 m brede, til ca. +0,35 på tvers av gropa, med ca. 1,9 m avstand (åtte grøfter til ca. −0,15 hvis RIB krever 1,0 m).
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

**Revidert 2026-12-10:** regnet på nytt med plata i landkaret (ca. 1 100 kN), som forsterker fundamentene mot kanalen (`notat_fundamenter_kanal.md`, AN86). Plata ligger i lastkjeden som en post i egenvekten etter ombyggingen, så lasten i landkaret i drift er ca. 5 kPa høyere. Tabellene under er rettet. Plata senker FS for glideflatene under karet med 0,02–0,13 i drift. Før ombyggingen er tallene uendret.

**Revidert 2026-12-06:** regnet på nytt med de opptalte lastene og med betongvangene mot kanalen. Den første beregningen (2026-12-04) brukte RIBs generelle egenvekter, hadde ingen last fra bygget før ombyggingen og ingen nyttelast i kjelleren. Den står som historikk i `beregninger/beregninger.md`, vedlegg A. Figuren viser laggrensen grus/leire som antatt, med spenn fra −0,5 til −3,0, fordi den ikke er kjent (Kristian, e-post 04.12.2026). Setningene står i `notat_baereevne.md`.

**Metode:** Bishops forenklede metode med sirkulære glideflater og et søk over sentrum og dybde. Inndata står i `beregninger/skraaning.json`, og resultatet i `beregninger/skraaning_resultat.json`.
- Fyllet regnes drenert (φ 30°), leira og slammet udrenert.
- Under kanalnivået brukes oppdrift (neddykket tyngde), og bare vanntrykket over kanalnivået regnes med.
- **Lastene** er de opptalte per m² grunnflate i kjellersonen og landkaret (`beregninger/beregninger.md` § 9–11). Scriptet leser dem fra `laster_resultat.json`, så tallene står bare der. Tre faser:
  - **før** ombyggingen: bygget med bruk, på det opprinnelige terrenget
  - **i drift** med faktisk lagerlast
  - **i drift med Eurokode-last** (vedvarende nyttelast, ψ2). Den er strengere og er den RIB og geoteknikeren bruker i bruddkontrollen.
- **Karet** er en last på +0,85. Glideflater som skjærer gjennom karet, er utelatt.
- **Landkaret** mellom muren og kanalen har sin opptalte last i alle fasene. Natursteinsmuren er en egen last.
- **Betongvangene** er regnet som egne bjelker på en skrå bunnlinje fra muren til kanalen (se avsnittet om vangene under).
- Leira regnes i tre varianter: bløt (su 10 kPa + 1 kPa/m), middels (20 + 1,5) og fast (30 + 2).

**Resultat, laveste FS for glideflater som går under karet,** med vangene fra IFC og fyll ned til −1,5. Hver celle viser før / i drift / i drift med Eurokode-last. Søket har et grovt rutenett (3 m) og et finsøk (0,5 m) rundt minimum:

| Vannstand | Bløt leire | Middels leire | Fast leire |
|---|---|---|---|
| Middel lavvann −0,99, grunnvann ved middelvann | 1,03 / 0,83 / 0,69 | 1,78 / 1,49 / 1,23 | 2,51 / 2,13 / 1,75 |
| 20-års lavvann −2,05, grunnvann 1 m høyere | 0,92 / **0,77** / **0,64** | 1,67 / 1,38 / 1,16 | 2,36 / 1,97 / 1,65 |
| Middel høyvann +0,86 | 1,24 / 1,01 / 0,81 | 2,13 / 1,80 / 1,43 | 3,01 / 2,58 / 2,04 |
| Fallende fra +3,20 til middel høyvann, grunnvann igjen på +3,20 | 1,17 / 0,96 / 0,77 | 2,04 / 1,74 / 1,38 | 2,59 / 2,51 / 1,98 |
| Fallende fra +3,20 til middel lavvann, grunnvann igjen på +2,0 | 0,99 / 0,79 / 0,66 | 1,73 / 1,43 / 1,19 | 2,45 / 2,07 / 1,70 |

- **Den kritiske glideflaten under karet i drift** går fra inne under karet (v ≈ 17, ved akse 5), under muren og landkaret, ned til ca. −7 til −8 (ca. 6 m ned i leira), og ut i kanalbunnen ca. 14 m utenfor akse 1. Sentrum ligger ca. 2 m utenfor akse 1. Før ombyggingen er den kritiske glideflaten dypere og lengre, fra under Fjordgata.
- **Dybden på fyllet** (−0,5 til −3,0) endrer FS med opptil ca. ±0,1 for middels leire (`skraaning_resultat.json`, `fyll_bunn`).
- **Grunnvannet ved lavvann:** modellen for grunnvannet (`notat_grunnvann.md`) gir inntil ca. 1,5 m høyere grunnvann enn sjøen ved Fjordgata. Tilstanden «20-års lavvann, grunnvann 1,5 m høyere» er lagt til (2026-12-07). Den endrer FS med høyst 0,01 mot 1,0 m, fordi glideflatene går i leira.
- **Karet og plata i landkaret senker FS** med ca. 10–20 % med faktisk last, og med ca. 25–35 % med Eurokode-last, sammenlignet med før. Unntaket er fast leire ved fallende vannstand, der glideflaten under karet skifter form og FS endres lite (ca. −3 %).
- **Glideflater nær overflaten ved kanalkanten** (v ≈ 31,6–33,5, rett ved akse 1) gir lavere FS enn glideflatene under karet når leira er fast: 1,6–1,7 før, 1,36–1,41 i drift og 1,14–1,16 med Eurokode-last (med plata i landkaret, 2026-12-10). De går gjennom endene av vangene og fyllet under dem. Modellen gir betongen ingen styrke. Glideflatene viser derfor at kanalkanten under endene av vangene er det lokale svake punktet, ikke at kanten raser ut. Med bløt og middels leire styrer de dype glideflatene. **Med fyll ned til −3,0** gir en liten glideflate i selve kanalkanten (radius ca. 1,5 m, fra v ≈ 32,2 ned til ca. −1,0 og ut i kanalen) FS 0,57 i drift med middels leire. Den var 0,65 før plata ble lagt inn. Den kutter enden av vangene og kantbjelken, som modellen ikke gir styrke. Den viser at kanalkanten må sikres lokalt. Det er kantbjelken og plastringen i F-02, og dybden på kantbjelken bør kontrolleres mot denne glideflaten når fyllet er kjent.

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
| Ingen vanger | 0 | 0,80 | 1,67 | 1,43 | 1,20 | 2,04 |
| Lite tverrsnitt, 4 × 1,0 × 0,6 m (anslaget fra stedet) | 2,4 | 0,78 | 1,67 | 1,41 | 1,18 | 2,01 |
| **IFC (fire vanger)** | **4,8** | **0,77** | **1,67** | **1,38** | **1,16** | **1,97** |
| Stort, 4 × 1,4 × 2,0 m (ca. 2,3 × IFC) | 11,2 | 0,72 | 1,58 | 1,32 | 1,11 | 1,90 |
| Svært stort, 4 × 2,8 × 2,0 m (ca. 4,7 × IFC) | 22,4 | 0,66 | 1,42 | 1,21 | 1,03 | 1,75 |
| Snitt gjennom én vange (IFC, vange 1), indikasjon | – | 0,70 | 1,51 | 1,27 | 1,07 | 1,83 |

**For alle faser, vannstander og leirvarianter** (FS under 2,0) endrer FS seg slik:
- fra ingen vanger til IFC: −0,07 til +0,01
- fra det lille tverrsnittet til IFC: −0,05 til +0,01
- fra IFC til snittet gjennom én vange: −0,01 til −0,20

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

- **Med middels leire** er FS 1,38–1,80 i drift med faktisk last, og 1,16–1,43 med Eurokode-last (med plata i landkaret, 2026-12-10). Med fast leire er den 2,0–2,6 med faktisk last og 1,65–2,0 med Eurokode-last for glideflatene under karet. Ved kanalkanten er den lavere (se over). Karet senker FS fordi det legger mer last på enn massene som graves ut.
- **Med bløt leire** ligger FS allerede før ombyggingen bare rundt 0,9–1,25, og karet tar den under 1,0 (0,77–1,01 med faktisk last, 0,64–0,81 med Eurokode-last). At bygget og kanalskråningen har stått i over 150 år, tyder på at leira ikke er så bløt, men det er ikke bevis. Leira kan være sprø eller kvikk, og da gjelder strengere krav.
- **Trykksonderingen avgjør.** Den gir su og om leira er sprø. Til den foreligger, kan ikke global stabilitet godkjennes.
- **Hvis leira er bløt,** kan det kompenseres for den ekstra lasten:
  - en lettere oppbygging, eller mindre nyttelast i kjelleren
  - motfylling eller erosjonssikring ved foten av kanalskråningen (krever tillatelser)
  - kalk- og sementstabilisering (inngrep i grunnen, krever Riksantikvaren)
- **Kravet:** global stabilitet ved kanaler og i områder med marin leire skal dokumenteres av geotekniker etter NVEs veiledning og byggteknisk forskrift. Kravene er ikke lastet ned og ikke sitert her.
- **Beregningen er et overslag:** ett snitt, ingen tredimensjonale effekter, antatt leire og antatt kanalbunn. Den viser hvor følsomt resultatet er, men er ingen dokumentasjon.
