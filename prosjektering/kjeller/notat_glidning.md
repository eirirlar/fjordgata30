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
- **Netto vanntrykk** mot elva oppstår når grunnvannet på landsiden henger etter sjøen ved fallende tidevann. Etterslepet er ukjent fordi permeabiliteten ikke er avklart, så det er regnet med 0,5, 1,0 og 1,5 m.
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

## Vurdering

- **Ved normal vannstand** er glidning ikke et problem, uansett glideflate.
- **Ved dimensjonerende vannstand +3,20 glir karet hvis plata ligger på membran eller XPS med PE** (FS 0,6–1,3). Det samme gjelder i byggefasen med flomåpninger på +2,30 (FS 0,8–1,1). Grunnlaget med membran og XPS under plata er derfor ikke trygt mot glidning.
- **Plata direkte på et ru renseskikt,** eller XPS uten PE-folie, gir FS ca. 1,8 med aktivt jordtrykk ved +3,20, men bare ca. 1,2 i hvile, og ca. 1,4 med trafikklast 20 kPa. Det er i underkant av det vanlige kravet på ca. 1,5.
- **Med tverrgående tenner på 0,5–1,0 m** blir FS 2,2–2,7 med aktivt jordtrykk, og 1,6–1,8 i hvile. Det er tilfredsstillende.
- **Byggefasen er kritisk** før bygget er koblet til. Den krever plate uten glidesjikt, og at understøpingen og stemplingen mot Fjordgata står til karet er ferdig og koblet til bygget. Alternativt må terskelen for flomåpningene senkes.
- **Det som er usikkert, er skyvekraften:**
  - jordtrykket fra fyllet under Fjordgata, der verken friksjonsvinkel eller terreng er kontrollert
  - trafikklasten (busser og varelevering kan gi 20 kPa)
  - hvor stivt karet er, altså om jordtrykket er aktivt eller i hvile
  - etterslepet for grunnvannet
- **Global stabilitet mot kanalen** (glideflate gjennom leira under) er ikke regnet. Det er et geoteknisk spørsmål som henger på trykksonderingen. Karet er lettere enn massene som er gravd ut, så den globale stabiliteten blir neppe dårligere enn i dag. Det må likevel kontrolleres.

## Anbefaling

1. **Ingen glidesjikt under plata.** Plata støpes direkte på et ru renseskikt, uten membran og uten PE-folie.
   - **Radon og fukt:** karet er vanntett betong, og radonsperre søkes det dispensasjon fra. Det henger sammen med dispensasjonen fra kravet om radonsperre.
   - **Isolasjon:** XPS flyttes over plata, eller legges uten PE-folie (friksjon ca. 0,5–0,6 målt) og med tenner gjennom. Det henger sammen med XPS-vurderingen.
2. **Tverrgående tenner under plata,** ca. 0,5 m dype, parallelt med Fjordgata, med ca. 3–4 m avstand, f.eks. under tverraksene 8, 7, 6 og 5 og ved veggen mot Fjordgata. De gir FS ca. 2,3 med aktivt jordtrykk og 1,6 i hvile ved +3,20.
   - **Ulempe:** tennene graves ned til ca. +0,35, under middel høyvann, og øker gravingen med ca. 15–20 m³.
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
- **Graveplanen:** tennene gir grøfter til ca. +0,35 på tvers av gropa.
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

**Metode:** Bishops forenklede metode med sirkulære glideflater og et søk over sentrum og dybde.
- Fyllet regnes drenert (φ 30°), leira og slammet udrenert.
- Under kanalnivået brukes oppdrift (neddykket tyngde), og bare vanntrykket over kanalnivået regnes med.
- Karet er en last på +0,85, med egenvekt 28,8 kPa og vedvarende nyttelast 18,3 kPa.
- Natursteinsmuren er en last. Før karet regnes med terrenget fra E-23 og uten last fra bygget.
- Leira regnes i tre varianter: bløt (su 10 kPa + 1 kPa/m), middels (20 + 1,5) og fast (30 + 2).

**Resultat, laveste FS for glideflater som går under karet** (før → etter, fyll ned til −1,5):

| Vannstand | Bløt leire | Middels leire | Fast leire |
|---|---|---|---|
| Middel lavvann −0,99 | 1,09 → **0,98** | 1,89 → 1,71 | 2,24 → 2,30 |
| 20-års lavvann −2,05, grunnvann 1 m høyere | 1,04 → **0,91** | 1,78 → 1,61 | 2,31 → 2,29 |
| Middel høyvann +0,86 | 1,32 → 1,18 | 1,78 → 1,82 | 1,78 → 1,82 |
| Fallende fra +3,20 til middel lavvann, grunnvann igjen på +2,0 | 1,06 → **0,95** | 1,66 → 1,68 | 1,66 → 1,70 |

- **Den kritiske glideflaten** er dyp. Den går fra under Fjordgata, under hele karet, ca. 12 m ned i leira, og ut i kanalbunnen ca. 15–20 m utenfor bygget.
- **Dybden på fyllet** (−0,5 til −3,0) endrer FS med under ±0,1 for middels leire.
- **Lokalt** gir en grunn glideflate ved muren og krypkjelleren FS ca. 1,7–1,8. Den styres av fyllet.

**Vurdering:**

- **Med middels eller fast leire** er stabiliteten tilfredsstillende (FS 1,55–2,3). Karet senker FS med ca. 10 % for de dype glideflatene, fordi det legger mer last på enn massene som er gravd ut, når nyttelasten for lager tas med.
- **Med bløt leire** ligger stabiliteten allerede i dag bare rundt 1,0–1,3, og karet tar den under 1,0. At bygget og kanalskråningen har stått i over 150 år, tyder på at leira ikke er så bløt, men det er ikke bevis. Leira kan være sprø eller kvikk, og da gjelder strengere krav.
- **Trykksonderingen avgjør.** Den gir su og om leira er sprø. Til den foreligger, kan ikke global stabilitet godkjennes.
- **Hvis leira er bløt,** kan det kompenseres for den ekstra lasten:
  - en lettere oppbygging, eller mindre nyttelast i kjelleren
  - motfylling eller erosjonssikring ved foten av kanalskråningen (krever tillatelser)
  - kalk- og sementstabilisering (inngrep i grunnen, krever Riksantikvaren)
- **Kravet:** global stabilitet ved kanaler og i områder med marin leire skal dokumenteres av geotekniker etter NVEs veiledning og byggteknisk forskrift. Kravene er ikke lastet ned og ikke sitert her.
- **Beregningen er et overslag:** ett snitt, ingen tredimensjonale effekter, antatt leire og antatt kanalbunn. Den viser hvor følsomt resultatet er, men er ingen dokumentasjon.

