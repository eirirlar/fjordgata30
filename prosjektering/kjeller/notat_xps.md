# XPS under plata som er såle – vurdering

Notat 2026-12-04, revidert samme dag. Spørsmålet er om det skal ligge XPS under bunnplata når plata er såle (AN45), og i så fall hvor tykk, med hvilken trykkfasthet og hvordan kryp håndteres. Grunnlaget har 50 mm XPS 500/700 under plata (AN49), fra ISY 05.14 og 05.29.

Første versjon anbefalte å sløyfe XPS. Byggherren pekte på at overslaget viste at XPS lønner seg over 30 år, og at det kan påvirke Enova-støtten. Vurderingen er derfor gjort på nytt, med flere tykkelser, levetiden og Enova.

## Krav

- **Energikravene i TEK17** gjelder for oppvarmet bruksareal (§ 14-1 andre ledd). For en bygning eller del av en bygning som skal holde lav innetemperatur, gjelder de ikke dersom energibehovet holdes på et forsvarlig nivå (§ 14-1 fjerde ledd). Kilde: `bakgrunn/lovverk/tek17_14-1_energi_generelle_krav.md`.
- **Minimumsnivået** for gulv på grunn er U ≤ 0,18 W/(m²K) (§ 14-3 første ledd bokstav a). Kilde: `bakgrunn/lovverk/tek17_14-3_minimumsniva_energieffektivitet.md`.
- **Energikartleggingen** (HRP, v2, grunnlaget for Enova-søknaden) regner minilagerarealene som «delvis oppvarmet til ca. 10°C». Om referansebygget skriver den: «Kjeller antas utbygd iht minstekrav i TEK17.» Kundesentralen for fjernvarme skal stå i den nye kjelleren (Enova-søknaden, `leveranser/2026-09-18_enova_soeknad_yrkesbygg_vedlegg.md`).

## Overslag

Metoden er gulv på grunn etter NS-EN ISO 13370. Forutsetningene:

- plateareal 347 m², omkrets 81 m (B' = 8,6 m)
- friksjonsmasse med varmeledningsevne 2,0 W/(mK), XPS 0,034 W/(mK)
- 10 °C inne og 5,5 °C årsmiddel ute (AN68)
- energipris 1,0 kr/kWh (0,8–1,2)
- XPS lagt i gropa ca. 200 kr/m² for 50 mm og ca. 130 kr/m² per ekstra 50 mm, og graving ca. 1 200 kr/m³ for de ekstra centimeterne (AN70)
- nåverdi med 4 % realrente

| Under plata | U-verdi | Varmetap kWh/år | Spart kWh/år | Investering | Nåverdi 30 år | Nåverdi 100 år | Bunn grop |
|---|---|---|---|---|---|---|---|
| Ingen XPS | 0,53 | 7 200 | – | – | – | – | +0,90 |
| **50 mm** | **0,28** | **3 800** | **3 400** | **90 000 kr** | **−31 000** | **−6 000** | **+0,85** |
| 100 mm | 0,19 | 2 650 | 4 600 | 156 000 kr | −77 000 | −44 000 | +0,80 |
| 115 mm (U ≤ 0,18) | 0,18 | – | – | ca. 175 000 kr | – | – | +0,785 |
| 150 mm | 0,15 | 2 050 | 5 200 | 222 000 kr | −132 000 | – | +0,75 |
| Kantisolasjon 50 mm, 1 m bred langs omkretsen | 0,44 | 5 950 | 1 300 | 21 000 kr | +1 000 | – | +0,90, grøft langs kanten |

**Følsomhet for 50 mm:**

- Grunnvannsstrøm øker varmetapet uten isolasjon. Med 30 % mer tap og 1,0 kr/kWh blir nåverdien over 100 år ca. +19 000 kr. Med 1,2 kr/kWh blir den ca. +41 000 kr.
- Uten diskontering gir 50 mm ca. +12 000 kr over 30 år.

**Trykk og kryp:** grunntrykket under plata er ca. 66 kPa i bruddgrense (beregninger § 2). XPS 500 har trykkfasthet 500 kPa ved 10 % deformasjon. Langtidsverdien som produsentene typisk oppgir for 50 års kryp, er ca. 180 kPa. Det holder med god margin, uansett tykkelse.

**Utførelsen:** XPS flyter opp hvis gropa fylles med vann ved flo, og må ballasteres eller festes før armering og støp (P-01). Den ligger permanent i vannmettet grunn og mister noe av isolasjonsevnen over tid.

## Enova

- **Referansebygget** i energikartleggingen har kjelleren isolert etter minstekravene i TEK17, det vil si U ≤ 0,18 for gulvet. Med 50 mm er gulvet U ≈ 0,28, og kjelleren bruker ca. 1 100 kWh/år mer enn forutsatt. Uten XPS er det ca. 4 600 kWh/år mer.
- **Målet mot Enova** er 108 796 kWh/år. 1 100 kWh er ca. 1 % av målet, og 4 600 kWh ca. 4 %. Målet er satt konservativt under HRPs beregnede potensial på ca. 269 000 kWh/år, så 50 mm setter ikke støtten i fare. Å sløyfe XPS ville gi et merkbart avvik som energirådgiveren måtte forklare.
- **Kjelleren er ikke et energitiltak** i søknaden («En utvidelse av bruksareal vil ikke gi en energi- og effektbesparelse som sådan, og godkjennes ikke av Enova som et energitiltak»). Ekstra isolasjon i kjellergulvet gir derfor ikke mer støtte.

## Vurdering og anbefaling

**50 mm XPS under plata beholdes, som i grunnlaget (AN49).**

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

**Gjenåpnet 2026-12-04 (andre gang):** glidning er vurdert i `notat_glidning.md`. XPS med PE-folie eller membran under plata gir FS 0,6–1,3 mot glidning ved +3,20. XPS må enten flyttes over plata, eller legges uten PE-folie (friksjon ca. 0,5–0,6) med tverrgående tenner gjennom. Glidning var ikke vurdert da anbefalingen under ble skrevet. XPS og membran under plata gir en glideflate med lav friksjon, og karet kan gli mot elva ved stormflo. Anbefalingen over gjelder bare energi, Enova, trykk og kryp, og avgjøres på nytt etter glidningsvurderingen.

**Kontrolleres av:** RIB (trykk, kryp og ballastering) og energirådgiveren (unntaket for lav innetemperatur, energiberegningen og Enova).
