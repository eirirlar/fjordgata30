# XPS under plata som er såle – vurdering

Notat 2026-12-04, revidert samme dag og 2026-12-06 (glidning). Spørsmålet er om det skal ligge XPS under bunnplata når plata er såle (AN45), og i så fall hvor tykk, med hvilken trykkfasthet og hvordan kryp håndteres. Grunnlaget har 50 mm XPS 500/700 under plata (AN49), fra ISY 05.14 og 05.29.

Første versjon anbefalte å sløyfe XPS. Byggherren pekte på at overslaget viste at XPS lønner seg over 30 år, og at det kan påvirke Enova-støtten. Vurderingen er derfor gjort på nytt, med flere tykkelser, levetiden og Enova.

## Krav

- **Energikravene i TEK17** gjelder for oppvarmet bruksareal (§ 14-1 andre ledd). For en bygning eller del av en bygning som skal holde lav innetemperatur, gjelder de ikke dersom energibehovet holdes på et forsvarlig nivå (§ 14-1 fjerde ledd). Kilde: `bakgrunn/lovverk/tek17_14-1_energi_generelle_krav.md`.
- **Minimumsnivået** for gulv på grunn er U ≤ 0,18 W/(m²K) (§ 14-3 første ledd bokstav a). Kilde: `bakgrunn/lovverk/tek17_14-3_minimumsniva_energieffektivitet.md`.
- **Energikartleggingen** (HRP, v2, grunnlaget for Enova-søknaden) regner minilagerarealene som «delvis oppvarmet til ca. 10°C». Om referansebygget skriver den: «Kjeller antas utbygd iht minstekrav i TEK17.» Kundesentralen for fjernvarme skal stå i den nye kjelleren (Enova-søknaden, `leveranser/2026-09-18_enova_soeknad_yrkesbygg_vedlegg.md`).

## Overslag

Metoden er gulv på grunn etter NS-EN ISO 13370. Overslaget regnes med `uv run scripts/kjeller_xps.py`. Inndata med kilde står i `beregninger/xps.json`, og resultatet i `beregninger/xps_resultat.json`. Forutsetningene:

- plateareal 347 m², omkrets 81 m (B' = 8,6 m)
- friksjonsmasse med varmeledningsevne 2,0 W/(mK), XPS 0,034 W/(mK)
- 10 °C inne og 5,5 °C årsmiddel ute (AN68)
- energipris 1,0 kr/kWh (0,8–1,2)
- XPS lagt i gropa ca. 200 kr/m² for 50 mm og ca. 130 kr/m² per ekstra 50 mm, og graving ca. 1 200 kr/m³ for de ekstra centimeterne (AN70)
- nåverdi med 4 % realrente
- karakteristisk bredde B′ = 2 × areal / omkrets = 8,6 m, og ekvivalent tykkelse med veggtykkelse ca. 0,3 m, Rsi 0,17 og Rse 0,04 (NS-EN ISO 13370)

**Slik leses tabellen:** U-verdien sier hvor lett varmen går gjennom gulvet ned i grunnen (lavere er bedre). Varmetapet er U × areal × temperaturforskjell × timer i året. «Spart» er forskjellen mot ingen XPS. Investeringen er XPS-platene og den ekstra gravingen, fordi gulvet ligger fast på +1,70, og hver 50 mm XPS gjør gropa 5 cm dypere. Nåverdien er de sparte kronene over 30 eller 100 år regnet om til dagens kroner med 4 % realrente, minus investeringen. Positiv betyr at det lønner seg. «Uten rente» er det samme uten omregning.

| Under plata | U-verdi | Varmetap kWh/år | Spart kWh/år | Investering | Nåverdi 30 år | Nåverdi 100 år | Uten rente 30 år | Bunn grop |
|---|---|---|---|---|---|---|---|---|
| Ingen XPS | 0,53 | 7 200 | – | – | – | – | – | +0,90 |
| **50 mm** | **0,28** | **3 800** | **3 400** | **90 000 kr** | **−31 000** | **−6 000** | **+12 000** | **+0,85** |
| 100 mm | 0,19 | 2 650 | 4 600 | 156 000 kr | −77 000 | −44 000 | −19 000 | +0,80 |
| 115 mm (U ≤ 0,18) | 0,18 | 2 450 | 4 800 | 176 000 kr | −93 000 | −58 000 | −32 000 | +0,785 |
| 150 mm | 0,15 | 2 050 | 5 200 | 222 000 kr | −132 000 | −95 000 | −66 000 | +0,75 |
| 200 mm | 0,12 | 1 650 | 5 550 | 288 000 kr | −192 000 | −152 000 | −121 000 | +0,70 |
| Kantisolasjon 50 mm, 1 m bred langs omkretsen | 0,44 | 5 950 | 1 300 | 21 000 kr | +1 000 | +10 000 | +17 000 | +0,90, grøft langs kanten |

Tabellen ble først regnet direkte i samtalen 2026-12-04, og bare noen av cellene ble ført inn. 2026-12-06 er overslaget gjenskapt som script med de samme forutsetningene. Scriptet gir de samme tallene som den første tabellen, og de tomme cellene og raden for 200 mm er fylt inn fra det.

**Følsomhet for 50 mm:**

- Grunnvannsstrøm øker varmetapet. Regnet som 30 % større varmetap både med og uten XPS: med 30 % mer tap og 1,0 kr/kWh blir nåverdien over 100 år ca. +19 000 kr. Med 1,2 kr/kWh blir den ca. +41 000 kr.
- Uten diskontering gir 50 mm ca. +12 000 kr over 30 år.

**Trykk og kryp:** grunntrykket under plata er ca. 66 kPa i bruddgrense (beregninger § 2). XPS 500 har trykkfasthet 500 kPa ved 10 % deformasjon. Langtidsverdien som produsentene typisk oppgir for 50 års kryp, er ca. 180 kPa. Det holder med god margin, uansett tykkelse.

**Utførelsen:** XPS flyter opp hvis gropa fylles med vann ved flo, og må ballasteres eller festes før armering og støp (P-01). Den ligger permanent i vannmettet grunn og mister noe av isolasjonsevnen over tid.

## Enova

- **Referansebygget** i energikartleggingen har kjelleren isolert etter minstekravene i TEK17, det vil si U ≤ 0,18 for gulvet. Med 50 mm er gulvet U ≈ 0,28, og kjelleren bruker ca. 1 300 kWh/år mer enn forutsatt. Uten XPS er det ca. 4 800 kWh/år mer (`scripts/kjeller_xps.py`, (U − 0,18) × areal × temperaturforskjell × timer). Den første versjonen, som ble regnet i samtalen, hadde ca. 1 100 og 4 600 kWh/år.
- **Målet mot Enova** er 108 796 kWh/år. 1 300 kWh er ca. 1 % av målet, og 4 800 kWh ca. 4 %. Målet er satt konservativt under HRPs beregnede potensial på ca. 269 000 kWh/år, så 50 mm setter ikke støtten i fare. Å sløyfe XPS ville gi et merkbart avvik som energirådgiveren måtte forklare.
- **Kjelleren er ikke et energitiltak** i søknaden («En utvidelse av bruksareal vil ikke gi en energi- og effektbesparelse som sådan, og godkjennes ikke av Enova som et energitiltak»). Ekstra isolasjon i kjellergulvet gir derfor ikke mer støtte.

## Vurdering og anbefaling

**50 mm XPS under plata beholdes, som i grunnlaget (AN49), men uten PE-folie og membran, og med tennene mot glidning gjennom XPS-en (avsnittet «Glidning» under, 2026-12-06).**

- 50 mm er omtrent i balanse over kjellerens levetid på ca. 100 år, og lønnsomt med grunnvannsstrøm eller energipris over ca. 1,0 kr/kWh.
- 50 mm holder energiberegningen og Enova-sporet nær forutsetningene. Avviket mot referansebygget er ca. 1 % av Enova-målet.
- **Tykkere isolasjon anbefales ikke.**
  - 100–150 mm har klart negativ nåverdi.
  - Hver 50 mm gjør gropa 0,05 m dypere, under middel høyvann (+0,86) og lenger ned mot det Riksantikvaren skal ta stilling til.
  - Minimumsnivået i § 14-3 (ca. 115 mm) trengs ikke, fordi kjelleren holder lav innetemperatur (§ 14-1 fjerde ledd, AN68).
- **Kantisolasjon alene** er billigst, men sparer bare en tredjedel så mye som 50 mm over hele flaten, og krever en grøft langs kanten. Den er ikke valgt.
- **XPS 500** er nok for trykket. Den ballasteres i gropa, som beskrevet i P-01.

**Følger:**

- Grunnlaget er uendret: bunn grop +0,85, XPS 347 m² (P-01).
- Energirådgiveren (HRP) bør få beskjed om at kjellergulvet får U ≈ 0,28, ikke 0,18, og at kjelleren regnes med lav innetemperatur. Avviket er lite.
- Holder deler av kjelleren 15–20 °C, for eksempel teknisk rom med kundesentralen, gjelder minimumsnivået for den delen. Da kan det legges 100 mm under teknisk rom (ca. 32 m²). Det avgjøres med energirådgiveren.

## Glidning: hvor XPS-en kan ligge (2026-12-06)

**Bakgrunn:** XPS med PE-folie eller membran under plata gir FS 0,6–1,3 mot glidning ved +3,20 (`notat_glidning.md`). Glidningsvurderingen krever derfor at det ikke er noe glidesjikt under plata, og at plata får tverrgående tenner på ca. 0,5 m. Anbefalingen over gjaldt bare energi, Enova, trykk og kryp. Her er de tre måtene XPS kan legges på uten glidesjikt, regnet med `scripts/kjeller_xps.py` (inndata `glidning` i `beregninger/xps.json`):

| Løsning | U-verdi | Spart kWh/år | Investering | Nåverdi 30 år | Nåverdi 100 år | Bunn grop |
|---|---|---|---|---|---|---|
| Ingen XPS under plata | 0,53 | – | – | – | – | +0,90 |
| **50 mm under plata uten PE-folie, tennene gjennom XPS-en** | **0,34** | **2 580** | **77 000 kr** | **−33 000** | **−14 000** | **+0,85** |
| 50 mm over plata, med armert påstøp 80 mm | 0,28 | 3 400 | 262 000 kr | −203 000 | −179 000 | +0,77 |

Forutsetningene i tillegg til de over:
- **Tennene:** ti rektangulære tenner (tann A) med ca. 1,79 m avstand, 17,05 m lange og 0,5 m brede (`notat_glidning.md`, avsnittene «Tannform» og «Tennene ved veggene»). Den første nøkkelen er understøpingen av sydveggen, som ligger utenfor plata. Der tennene går, er det ikke XPS. Det er ca. 85 m², eller 25 % av plata, og U-verdien er vektet etter arealet. Tidligere versjoner hadde fem tenner (43 m²), åtte (68 m²), elleve sagtenner (117 m²) og elleve rektangulære tenner (94 m², 27 %, til 2026-12-19, med U 0,35, 2 490 kWh/år og 75 000 kr).
- **Skjøtene** tapes i stedet for å dekkes med PE-folie, anslått til ca. 15 kr/m².
- **Påstøpen** er anslått til ca. 400 kr/m² lagt med armeringsnett. Den gjør gropa 8 cm dypere.
- Disse tallene er antatt (AN70).

**Friksjonen uten PE-folie:** XPS lagt på avrettingsbetong uten PE-folie har friksjon 0,49–0,60 statisk og 0,46–0,57 glidende (Koren, Kilar og Azinović 2016, tabell 3). Det er omtrent det samme som plata direkte på et ru renseskikt (tan 30° ≈ 0,58), som glidningsvurderingen regner med. XPS uten PE-folie gjør derfor glidningen omtrent ikke verre enn uten XPS. Med PE-folie (0,41) eller membran (0,30) blir den klart verre.

**Tennene:** den første versjonen av dette avsnittet sa at glideplanet går i jorda på tennenes dybde, slik at XPS-friksjonen ikke betyr noe. Det forutsetter at jorda mellom tennene følger med karet, og det krever en avstand under 3–4 ganger dybden, altså 1,5–2 m for tenner på 0,5 m (`notat_glidning.md`). Glidningsvurderingen anbefaler 3–4 m. Med den avstanden glir plata på XPS-en eller renseskiktet, mens hver tann gir passiv motstand i fyllet. Friksjonen under plata er da en del av motstanden. Avstanden er regnet i `notat_glidning.md` (avsnittene «Avstanden mellom tennene» og «Tennene ved veggene»): med ti tenner med ca. 1,79 m avstand og understøpingen av sydveggen som første nøkkel holder glidningen, med FS 1,61 og FSd 1,11 ved +3,20. Friksjonen under plata er en del av motstanden når vekten regnes med faktor 0,9. Valget av XPS uten PE-folie ville uansett gjelde, fordi friksjonen er omtrent den samme som uten XPS.

**Vurdering:**

- **50 mm XPS under plata, uten PE-folie og med tennene gjennom, gjør ikke glidningen vesentlig verre enn plata direkte på renseskikt** og er den rimeligste av de to løsningene med XPS. Tennene blir kuldebroer. Det reduserer besparelsen fra ca. 3 400 til ca. 2 490 kWh/år. Nåverdien over 100 år blir ca. −14 000 kr. Med grunnvannsstrøm (30 % større varmetap) blir den svakt positiv, ca. +4 000 kr (`xps_resultat.json`). Nytten av XPS-en under plata har blitt liten etter hvert som tennene er blitt flere.
- **XPS over plata** gir samme isolasjon og holder XPS-en tørr, men påstøpen koster ca. 170 000 kr mer, og gropa blir 8 cm dypere under middel høyvann. Den er ikke valgt.
- **Ingen XPS under plata** er det enkleste for glidning og utførelse, og nåverdien er omtrent den samme. Avviket mot referansebygget i energikartleggingen blir da ca. 4 % av Enova-målet mot ca. 2,1 % med XPS og tenner. Det er derfor ikke valgt, men det er et fullgodt alternativ hvis RIB eller utførelsen i tidevann tilsier det.
- **Forutsetninger for løsningen:**
  - Det er ingen membran eller PE-folie mellom renseskikt, XPS og plata. Radonsperren under plata faller bort, og det søkes dispensasjon (B14, `notat_glidning.md`).
  - Plata støpes rett på XPS-en, med tapede eller falsede skjøter så sementlimet ikke renner ned.
  - Tennene støpes mot renseskiktet eller jorda, gjennom XPS-en.
  - XPS-en ballasteres eller festes som før, så den ikke flyter opp ved flo.
- **XPS 500** holder fortsatt for trykket og krypet (66 kPa mot ca. 180 kPa langtid).
- **Fukt:** XPS som ligger permanent i vannmettet grunn, tar opp noe fukt. Med λ 0,039 i stedet for 0,034 blir U 0,35, besparelsen ca. 2 420 kWh/år og nåverdien over 100 år ca. −18 000 kr (`xps_resultat.json`, `fuktig_xps`). Valget endres ikke.
- **Kuldebroen ved tennene** er regnet med arealvekting. Tanna ved veggen mot Fjordgata ligger i kantsona, der varmetapet er størst, så tapet er noe undervurdert. Tennene kan kles med XPS på sidene hvis energirådgiveren ønsker det.
- **Utførelsen i tidevann:**
  - Tape fester dårlig på våte plater. Skjøtene kan i stedet lages med falsede kanter (not og fjær), og gropa holdes lenset fram til støpen.
  - Tennene er grøfter under grunnvannet i løs sand og kan rase. Rekkefølgen er: grøft, renseskikt eller utstøping i grøfta, XPS mellom grøftene, så støp. XPS-kantene langs grøftene må støttes.
  - XPS-en ballasteres eller festes, som før.

**Kontrolleres av:** RIB (trykk, kryp og ballastering) og energirådgiveren (unntaket for lav innetemperatur, energiberegningen og Enova).
