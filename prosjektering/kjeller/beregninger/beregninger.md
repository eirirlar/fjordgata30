# Beregninger – kjelleren i Fjordgata 30

Beregninger til felles grunnlag. Versjon 3 er fra 2026-12-03 og er revidert etter review i fire roller (faktasjekker, RIB, prosjekteringsleder og betongentreprenør) og etter rettingen av «taket» (AN1, S28): det er bare ett gulvnivå, +1,70. Hver beregning viser inndata med kilde eller antakelse, metode og resultat. Formålet er at RIB eller en innleid geotekniker kan kvalitetssikre beregningene uten å gjøre dem på nytt (S14b).

- **Inndata:** `inndata.json`. Antakelsene (AN-nummer) står i `../antakelser.md`.
- **Utregning:** `uv run scripts/kjeller_beregninger.py`, med resultatet i `resultat.json`.
- **Tidevannsprognose:** hentes til `temp/` med  
  `curl -s "https://vannstand.kartverket.no/tideapi.php?tide_request=locationdata&lat=63.4365&lon=10.398&datatype=PRE&refcode=nn2000&fromtime=2027-04-01T00:00&totime=2027-10-01T00:00&interval=10&lang=nb" -o temp/kartverket/tide_TRD_2027-04_2027-09_nn2000.xml`

Alle koter er i NN2000.

Gulvet er +1,70 (E-25). To løsninger for plate og fundamenter er regnet:

| | Gulv | Plate | Underkant plate | Bunn grop | Fundamenter |
|---|---|---|---|---|---|
| **A**: ISY-løsningen (prosjekteringslederen) | +1,70 | 0,45 m | +1,25 | +1,10 | punktfundamenter til +0,70 |
| **B**: plate som såle (anbefalt) | +1,70 | 0,70 m (AN45) | +1,00 | +0,85 | ingen, plata er såle |

Begge har XPS 0,05 m og renseskikt av betong 0,10 m (AN44). Plateareal 347 m² (324 m² + 23,5 m² i akse E–G), omkrets 81 m.

**Status:** beregningene er overslag. Partialfaktorer og metoder er vanlige verdier, ikke kontrollert mot de nasjonale tilleggene (AN27). De gir retning til grunnlaget, men RIB må kontrollere dem før de brukes til dimensjonering.

## 1. Oppdrift og vanntrykk (A1, B11)

**Metode:** vanntrykket mot underkant plate settes lik (vannstand − underkant plate) × 10 kN/m³. Grunnvannet antas å følge sjøen (AN18). Faktorene er 0,9 på stabiliserende og 1,0 på destabiliserende last (AN27). Stabiliserende last:

- **plata**
- **veggene:** i byggefasen bare den ensidige delen opp til murtoppen +2,90, i ferdig tilstand også den tosidige delen til +4,50
- **bygget over** (bare ferdig tilstand): 8,3 kPa egenvekt over 25 søylefelt à 11,5 m² = 288 m². Lasten i ytterfeltene går ned i langveggene (AN46). Den beregnes for 5 etasjer, og for 2 etasjer hvis 3.–5. etasje tas ned (statusmøte 14, AN25).
  **Merk (2026-12-06):** 8,3 kPa er RIBs generelle egenvekt. Opptellingen i § 10 gir bygget over kjelleren etter ombyggingen ca. 450 t (egenvekt etter ombyggingen minus karet), altså ca. 13 kPa fordelt på kjellersonen. Det er mer enn 8,3 kPa. Oppdriftsberegningen med 8,3 kPa er derfor på den sikre siden og er ikke regnet på nytt.

**Med de opptalte lastene (2026-12-06):** når deleveggene, heissjakta, tennene og den opptalte egenvekten av bygget regnes med, er utnyttelsen for 0,70 m høyst 0,87 (+3,35, 2 etasjer). Da styrer ikke oppdriften lenger tykkelsen, men glidningen gjør det (`notat_fundamentering.md`, avsnittet «Platetykkelsen», `scripts/kjeller_oppdrift_tykkelse.py`). Tabellen under er regnet med RIBs generelle egenvekter og er konservativ.

**Utnyttelse** (destabiliserende delt på stabiliserende last; over 1,0 betyr at karet løftes):

| Vannstand | A byggefase | A ferdig, 5 etg. | A ferdig, 2 etg. | B byggefase | B ferdig, 5 etg. | B ferdig, 2 etg. |
|---|---|---|---|---|---|---|
| Høyeste astronomiske tidevann +1,71 | 0,38 | 0,23 | 0,27 | 0,40 | 0,27 | 0,31 |
| Flomåpninger i byggefasen +2,30 | 0,87 | 0,52 | 0,62 | 0,74 | 0,50 | 0,58 |
| 200-års stormflo med klima +2,86 (F-04) | 1,34 | 0,79 | 0,95 | 1,05 | 0,72 | 0,82 |
| Dimensjonerende vannstand +3,20 (RIB) | 1,62 | 0,96 | **1,15** | 1,25 | 0,85 | 0,97 |
| Kartverkets øvre estimat +3,35 (K129) | 1,75 | **1,03** | **1,24** | 1,33 | 0,91 | **1,04** |

Uten faktorer løftes karet med plate og vegg til murtoppen ved +2,58 (A) og +2,96 (B).

**Byggefase:**

- Karet sikres med **passive flomåpninger** i veggene, med terskel ca. +2,30 (AN48). Ved høyere vannstand fylles karet fra utsiden, så vanntrykket under plata ikke kan bli større enn ved +2,30. Da er utnyttelsen 0,87 (A) og 0,74 (B).
- Åpningene støpes igjen når karet er koblet til bygget.
- Det erstatter manuell vannfylling ved stormflovarsel.

**Ferdig tilstand:**

- Med plata på 0,70 m (B), 5 etasjer over og karet koblet til søylene er det OK opp til +3,35, med utnyttelse 0,85–0,91.
- Med plata på 0,45 m (A) alene er utnyttelsen 0,96 ved +3,20 og 1,03 ved +3,35. Med punktfundamenter eller vange i riktig størrelse gir fundamentvekten 0,74–0,83 og 0,79–0,89 (`notat_fundamentering.md`).
- Hvis 3.–5. etasje tas ned, blir det for svakt i A og marginalt i B (1,04 ved +3,35). Da trengs en tykkere plate eller forankring.

**Platetykkelse:** plata alene trenger ca. 0,70 m når gulvet er +1,70 (AN45). Plata på 0,45 m i ISY holder bare sammen med fundamenter eller vange (`notat_fundamentering.md`).

**Margin for havstigning (A1):** kilde er Kartverkets «Se havnivå» for Trondheim, med landheving trukket fra (`bakgrunn/kjeller/2026-12-03_kartverket_havnivastigning_trondheim.md`, K130).

Relativ havstigning fra 1995–2014, middel og øvre grense for sannsynlig utfall:

| Scenario | 2100 | 2130 |
|---|---|---|
| SSP2-4.5 | +11 cm (øvre +37) | +13 cm (øvre +53) |
| SSP3-7.0 | +18 cm (øvre +48) | +25 cm (øvre +72) |
| SSP5-8.5 | +29 cm (øvre +61) | +39 cm (øvre +91) |

Se havnivå legger til et klimapåslag lik den øvre grensen for SSP3-7.0 i 2100 (+48 cm) og runder opp til nærmeste 10 cm:

| Nivå | Uten klimapåslag | Med klimapåslag (2100) | Mot +3,20 |
|---|---|---|---|
| 200-års stormflo (sikkerhetsklasse 2) | +2,32 | **+2,80** | 0,40 m margin |
| 1000-års stormflo (sikkerhetsklasse 3) | +2,42 | **+2,90** | 0,30 m margin |
| Øvre estimat stormflo | +3,35 | **+3,90** | 0,70 m over |

Med lengre levetid (AN63: ca. 100 år, til ca. 2130) og samme metode:

- 200-års stormflo blir +3,04 med SSP3-7.0 og +3,23 med SSP5-8.5 (øvre grense).
- F-04 (Rambøll 2023) brukte Kartverkets tall fra 2017 og fikk +2,86, som stemmer med dette.

**Vurdering:**

- +3,20 dekker 200- og 1000-års stormflo med klimapåslag fram til 2100, med 0,3–0,4 m margin.
- Med 100 års levetid dekker +3,20 200-års stormflo fram til ca. 2130 i SSP3-7.0. Ved høyt utslipp (SSP5-8.5, øvre grense) ligger nivået omtrent på +3,20.
- +3,20 beholdes som dimensjonerende vannstand.
- «Øvre estimat stormflo» (+3,90 med klimapåslag) dekkes ikke. Ved +3,90 er utnyttelsen mot oppdrift ca. 1,12 med plate 0,70 m og 5 etasjer, altså løftes karet.
- Karet bør derfor være robust for en hendelse over dimensjonerende nivå. Forslaget er permanente, lukkbare overløp eller kontrollert oversvømmelse over ca. +3,3, så karet fylles i stedet for å løftes (AN64). Dette avgjøres i deloppgaven om gjennomlokking og bøyning.

**Vanntrykk på veggene ved +3,20:** fra 0 ved +3,20 til 19,5 kPa (A) eller 22 kPa (B) ved underkant plate. Gradienten i en vegg på 0,30 m er (3,20 − 1,00) / 0,30 ≈ 7,3 i B.

## 2. Fundamentering: punktfundamenter, vange eller plate som såle (B1, S16)

**Laster** (RIB-notat 10.02.2026):

- egenvekt: 5 × 1,5 + 0,8 = 8,3 kPa
- nyttelast: 7,5 (plan 1) + 4 × 5,0 (plan 2–5) = 27,5 kPa
- snø: 2,8 kPa

Bruddgrense med 1,2G + 1,5Q + 1,5 × 0,7 × snø gir 54,1 kPa. Største søylefelt er 3,2 × 4,35 = 14 m², som gir **758 kN**. Midlere felt er 11,5 m², som gir 623 kN. Største linjelast under en søylerekke er 173 kN/m.

**Bæreevne** (AN28, erstattet 2026-12-04 av AN72, se `notat_baereevne.md`):

- 130 kPa, etter RIB 13.06.2025. RIB regnet allerede med grunnvann 2 m over fundamentet, så tallet gjelder under vann.
- 80 kPa, konservativt under vannspeilet med neddykket tyngde. Halveringen var dobbelttelling.
- **Ny vurdering:** plata som såle har minst ca. 150 kPa (180–650 kPa for hele plata). Punktfundamenter og vange på +0,85 har bare 18–50 kPa i fyllmasse uten attraksjon, og 117–134 kPa med RIBs parametre. Tabellen under er beholdt fra første versjon.

| Løsning | 130 kPa | 80 kPa |
|---|---|---|
| Punktfundament 2,0 × 2,0 m (ISY 05.1), største søyle | 190 kPa, **utnyttelse 1,46** | **2,37** |
| Punktfundament, nødvendig bredde | 2,4 m (58 m³) | 3,1 m (95 m³) |
| Vange under søylerekkene, nødvendig bredde | 1,3 m (51 m³) | 2,2 m (82 m³) |
| Plate 0,45 m som såle | 58 kPa, utnyttelse 0,45 | 0,73 |
| Plate 0,70 m som såle | 66 kPa, utnyttelse 0,51 | 0,82 |

For plate som såle er lasten fra søylene i kjelleren og plata fordelt over hele platearealet. Lokale topper under søylene tas av platas stivhet.

**Vurdering:**

- Punktfundamentene i ISY er for små. RIB-notatet 13.06.2025 krevde allerede 2,1 × 2,1 m mot Fjordgata med kontorlast, og minilager gir ca. 50 % mer last (K13, K14).
- Under vann blir både punktfundamenter og vange så store at de i praksis blir en ribbet plate.
- **Plata som såle** holder med god margin i begge alternativene. Det gir:
  - flat bunn uten groper under middel høyvann
  - én støp
  - vekt mot oppdrift
  - ingen kollisjon med heisgruben
- **Anbefaling:** plate som stiv såle, 0,70 m. Tykkelsen styres av oppdriften (§ 1), ikke av bæreevnen. Lokale fortykkelser under de største søylene vurderes av RIB, sammen med gjennomlokking og bøyning.
- **Alternativene som er vurdert:**
  - punktfundamenter (ISY), som også var prosjekteringslederens alternativ med forsterkning under hver søyle (statusmøte 14)
  - vange (Kristians forslag: en stripe i ett med gulvet, «slik det er gjort ytterst mot kanalen»)

  Byggherren har bedt om at det som gir best løsning, skal velges (S16). Valget er ikke tatt (B1).
- **Eksisterende søyler** som går dypere enn bunnen, og de fire ubrukte fundamentene fra 1980, støpes inn eller rives (G-03). Søylene i akse 4 står på eller ved natursteinsmuren og avklares med § 4.
- XPS under en plate med varig last må være en trykkfast kvalitet (XPS 500/700), og kryp må kontrolleres. RIB bør vurdere om XPS i det hele tatt skal ligge permanent i tidevannssonen (AN49).

## 3. Tidevannsvindu og byggemetode (C5, S17, S18)

**Metode:** prognosen fra Kartverket for Trondheim, april–september 2027, i NN2000 hvert 10. minutt. Prognosen er astronomisk, så et værtillegg på 0,4 m er også regnet (AN47). Grunnvannet antas å følge sjøen uten forsinkelse (AN18).

| Kote | Under vann (astronomisk) | Under vann med værtillegg | Median tørt vindu | Tørre perioder ≥ 48 t |
|---|---|---|---|---|
| A bunn heisgrube −0,10 | 53 % | 64 % | 6,5 t | 0 |
| B bunn heisgrube +0,35 | 30 % | 46 % | 8,3 t | 0 |
| A bunn fundament +0,70 | 15 % | 33 % | 9,5 t | 13 |
| B bunn grop +0,85 | 10 % | 26 % | 10,2 t | 13 |
| B underkant plate +1,00 | 5 % | 19 % | 10,5 t | 13 |
| A bunn grop +1,10 | 3 % | 15 % | 10,9 t | 11 |
| A underkant plate +1,25 | 1 % | 10 % | 11,1 t | 8 |
| Gulv +1,70 | 0 % | 1 % | – | – |

«Under vann» er andelen av tiden vannstanden står over koten. Høyeste predikerte vannstand i perioden er +1,63.

**Grunnvannet (2026-12-07, `notat_grunnvann.md`):** tabellen antar at grunnvannet i gropa følger sjøen uten forsinkelse. Modellen for grunnvannet gir demping og forsinkelse inne i gropa, men nær muren følger grunnvannet sjøen nesten fullt når floa står inn under brygga. Bunnen av gropa ved muren er da tørr 91–100 % av tiden, omtrent som i tabellen. Grøftene for tennene (+0,35) er tørre med 0,2 m margin 62–90 % av tiden ved muren i vanlig vær, og oftere lenger inn. Tabellen er omtrent riktig nær muren og konservativ inne i gropa. Vannloggen fra prøvehullet avgjør.

**Vurdering:**

- **Gravingen, renseskiktet, membranen og armeringen tar uker.** Bunnen i B (+0,85) står under vann ca. 10 % av tiden, og opptil 26 % med vær. Det skjer ved springflo, i perioder på noen timer. I A står fundamentgropene (+0,70) under vann 15–33 % av tiden.
  - Å lense mot springflo er urealistisk med permeable murer (§ 5).
  - Grunnlaget forutsetter derfor at **gropa kan fylles ved springflo**. Arbeidet planlegges i nippperioder (13 tørre perioder på over 48 t mellom april og september 2027).
  - Renseskiktet av betong støpes tidlig, så bunnen tåler oversvømmelse.
  - Lensing er bare for restvann og regn.
- **Støp av plata:** ca. 243 m³ (B: 347 × 0,70) tar 10–12 t med pumpe (20–25 m³/t gjennom 30–50 m rørledning, AN31), pluss glatting. Det brukes to pumper og leveranse fra to betongverk. XPS, membran og armering legges, og plata støpes, i samme nippperiode. XPS-en festes eller ballasteres så den ikke flyter opp hvis gropa fylles. Det kritiske er at vannet ikke kommer over overkant plate mens betongen er fersk. Gulvet (+1,70) ligger over all predikert vannstand. Ved stormflovarsel utsettes støpen.
- **Heisgruben** (B: lav grube +0,35) står under vann 30–46 % av tiden. Den støpes for seg i fjæra, med lokal lensing eller en tett kassett.
- **Plate og vegger (S18):** plata støpes først, deretter veggene. Det må gjøres før stormflosesongen, som regnes fra oktober. Karet sikres med flomåpninger (§ 1).

## 4. Støpetrykk mot natursteinsmuren (B2)

**Metode:** fersk betong gir fullt hydrostatisk trykk (25 kN/m³) fra overkant plate til murtoppen +2,90 (AN35). Muren kontrolleres som et fritt stående gravitasjonslegeme med fot på bunnen av gropa og tyngde 20 kN/m³ (AN26).

| | A | B |
|---|---|---|
| Ensidig støpehøyde | 1,20 m | 1,20 m |
| Kraft | 18 kN/m | 18 kN/m |
| Sikkerhet mot velting, mur 0,6 / 1,2 / 2,1 m | **0,36** / 1,4 / 4,4 | **0,33** / 1,3 / 4,1 |
| Minste murbredde for velting 1,5 | 1,2 m | 1,3 m |

**Vurdering** (revidert etter review):

- **Modellen er ikke konservativ for en tørrmur.** Steiner kan presses ut lokalt før muren velter som helhet. Støp i etapper på 0,5 m gir heller ikke trygghet for en smal mur, og etappene gir horisontale kaldskjøter langs hele veggen.
- **Grunnlaget forutsetter at muren ikke belastes av støpetrykket.** Mot muren settes en tapt bakforskaling som er stagt til innerforskalingen: XPS-glidesjikt etter ISY 05.27/05.28, med plate bak. Veggen støpes i full høyde per seksjon, med kontrollert stigehastighet. Da trengs ingen horisontale etappeskjøter.
- **Til sammenligning:** muren har historisk holdt fyll på innsiden. Jordtrykket var av samme størrelse som støpetrykket (ca. 20 kN/m). Det tyder på at muren tåler noe, men det er ikke dokumentert.
- **Undergraving:** foten av tverrmuren er estimert til ca. +0,5 (AN81, 2026-12-10), under bunnen av gropa. Gropa undergraver den ikke. Grøfta for den siste tanna kan gjøre det (B15). Graving langs foten skjer i korte seksjoner med umiddelbar støp (G-02).
- **Steinene som ble lagt langs foten** i høst (AN23), skal stabilisere muren. Om de skal fjernes, avgjøres med RIB.

## 5. Innstrømning i gropa (C5, F4)

**Metode:** Darcy (Q = k·i·A) langs hele omkretsen (81 m), gjennom to strømningsveier:

- gjennom og under murene: strømningslengde 3,1 m
- opp gjennom bunnen i en 5 m bred sone langs murene: strømningslengde 5 m

Hodet er vannstanden minus bunnen av gropa. Permeabiliteten settes til k = 10⁻³–10⁻² m/s, fordi tørrmur med hulrom og fyll av stein, tegl og koks er svært permeabelt (AN29, AN33).

| Vannstand | A (bunn +1,10) | B (bunn +0,85) |
|---|---|---|
| Middel høyvann +0,86 | 0 | ca. 0 |
| Høyeste astronomiske tidevann +1,71 | 59–590 l/s | 89–890 l/s |
| Årlig høyvann +1,87 | 78–780 l/s | 110–1 100 l/s |

**Vurdering:**

- **Grunnvannet (2026-12-07, `notat_grunnvann.md`):** innstrømningen er regnet med vannstanden i sjøen mot bunnen av gropa. Modellen for grunnvannet viser at grunnvannet i gropa er dempet og forsinket, så innstrømningen er trolig mindre. Med høy permeabilitet følger grunnvannet sjøen nær muren, og konklusjonen under står.
- Gropa kan ikke holdes tørr ved springflo med vanlig lensing, siden innstrømningen er 0,1–1 m³/s.
- Grunnlaget forutsetter derfor arbeid i nippperioder og at gropa kan fylles ved springflo (§ 3).
- Lensepumpene dimensjoneres for å tømme gropa etter flo (ca. 30–50 l/s, slik at det tar noen timer) og for restvann, ikke for å holde gropa tørr mot springflo.
- Alternativet er tetting av murene (injeksjon) eller spunt. Det er dyrt og berører muren og massene utenfor, som Riksantikvaren skal vurdere.
- Lensevann fra fyll med koks og kull kan inneholde PAH og partikler. Det trengs sedimentering og påslippstillatelse (G9).

**Spørsmål som trenger data fra stedet (S14b), og hvor dataene kan hentes:**

| Nr. | Spørsmål | Datakilde |
|---|---|---|
| G1 | Hvor permeable er fyllmassene og massene under? | Ingen nye data. Modellen for grunnvannet bruker k 10⁻³–10⁻² m/s (AN29), og resultatet er følsomt for k (`notat_grunnvann.md`). Kornfordeling av prøver fra dungen (fyllittskifer, koks, kull, tegl: e-post 14.11, statusmøte 24.11). Senere: prøvegrop og infiltrasjonsforsøk. |
| G2 | Følger grunnvannet i gropa sjøen, og med hvor stor forsinkelse? | **Regnet 2026-12-07 (`notat_grunnvann.md`):** dempet og forsinket, 30–77 % av tidevannet ved muren, 0,5–2,3 t forsinket. Bilder av vann under brygga ved flo (e-post 27.10 og 29.10, og Ole Mortens bilder ved stormflo, e-post 05.11). Kontroll: vannloggen fra prøvehullet eller peilerør gjennom ett springflodøgn. |
| G3 | Hvor dypt står natursteinsmuren og langveggene, og på hva? | Bilder (`bilder/202611*`), kontrollmål når arbeidet er tillatt (S26) |
| G4 | Hvilke søyler går dypere enn bunnen? | Kristian (statusmøte 24.11, ikke skriftlig). Posisjonene er nå kjent fra Ole Mortens oppmåling (K135, AN67), dybden ikke. Fotorunden med søyle-ID skal gi hva hver søyle står på. |
| G5 | Lagdeling og bæreevne under +1,0 | Delvis avklart 2026-12-03 fra kilder (K131–K133, AN65): sandig, grusig fyllmasse med tegl og trerester til minst +0,1 ved Jernbanebrua (31 m unna), friksjonsmasser ned til ca. kote 0 til −3 langs bryggerekken, deretter silt med overgang til leire. Ingen berg til −15,7. Bæreevnen er regnet 2026-12-04 (`notat_baereevne.md`, AN72): plata har minst ca. 150 kPa. Setning i leirlaget (grovt 20–70 mm) er det som er usikkert. |
| G6 | Saltinnhold i grunnvannet | Avgjør lite, siden XS3 velges uansett |
| G7 | Hydraulisk grunnbrudd og utvasking av finstoff under murene og nabofundamentene (gradient ca. 1 lokalt) | Ingen kilde. Geotekniker. |
| G8 | Senking av grunnvannet mot tømmerfundamentene til nabobryggene | Ingen kilde. Begrenses ved å arbeide i nipp uten lensing mot flo. |
| G9 | Påslipp av lensevann fra forurenset fyll (PAH) | Miljøprøvene (S22), kommunen |

## 6. Eksponeringsklasse, kloridklasse og tetthet (B5, B12)

| Del | Miljø | Klasse |
|---|---|---|
| Bunnplate og yttervegger mot grunn og mur | Tidevannssone, saltvann | XS3, B45 M40 Cl 0,10 (ISY 05.12, 05.14) |
| Delevegger inne | Innvendig | Samme resept som plata. Én resept for hele kjelleren (ISY har XC1 i 05.9 og Cl 1,0 i 05.17, B5). |

- **Overdekning:** ca. 60 mm (nominell) i XS3 (AN50). Fastsettes av RIB.
- **Tetthet og riss:**
  - Hydraulisk gradient i plata (B) er (3,20 − 1,00) / 0,70 ≈ 3,1, og i veggene ca. 7.
  - Plata er 347 m² uten fuger, og veggene støpes mot herdet plate. Det gir store tvangskrefter.
  - Rissvidde ca. 0,2 mm (tetthetsklasse 1, AN37) krever trolig 180–220 kg armering per m³ (AN40, revidert).
- **Lavvarmebetong** (med flygeaske eller slagg) anbefales for den tykke plata.
- **For tørre lagerceller og teknisk rom:** at riss tetter seg selv i strømmende saltvann er usikkert. RIB og byggherren bør vurdere tetthetsklasse 2 eller en utvendig membran (B12). Uansett skal det være injeksjonsslanger i alle støpeskjøter, og sluk med tilbakeslag og lensepumpe som sikkerhet.

## 7. Glidning av karet mot elva (B1)

Beregnet 2026-12-04 med `sliding` i `scripts/kjeller_beregninger.py`. Inndata står i `inndata.json` (`glidning`), og resultatene i `resultat.json` (`7_glidning`). Den globale stabiliteten (glideflater gjennom leira) er regnet med `scripts/kjeller_skraaning.py`, med inndata i `skraaning.json` og resultat i `skraaning_resultat.json`. Scriptet leser lastene fra `laster_resultat.json` (§ 11) og sonene fra `egenvekt_ifc.json`. Det leser betongvangene mot kanalen fra `vanger_ifc.json`, laget av `scripts/kjeller_vanger_ifc.py` fra IFC «eksisterende» (revidert 2026-12-06).

**Tallene, vurderingen og konklusjonen står i `notat_glidning.md`.** De gjentas ikke her, så de bare står ett sted. Kort sagt: ingen glidesjikt under plata, og ti tverrgående tenner på ca. 0,5 m med ca. 1,8 m avstand, med understøpingen av sydveggen som første nøkkel (AN73, avstanden regnet 2026-12-06 med to mekanismer, den opptalte egenvekten gjennom søylene × 0,9 og FSd; elleve tenner med ca. 1,9 m før 2026-12-19). Med 20 kPa trafikk samtidig med +3,20 blir det åtte tenner på 1,0 m. **Revidert 2026-12-19** (`notat_glidning.md`, avsnittet «Tennene ved veggene»): understøpingen av sydveggen til +0,35 er den første nøkkelen, og ti tenner går til v 18,00. `sliding` regner nå også blokken bare mellom nøklene, med friksjon under understøpingen og uten passiv motstand foran den siste tanna i basis (inndata `tenner.plasseringer`, resultat `tenner_plassert`). FS 1,61 og FSd 1,11 ved +3,20 med 10 kPa, og med trafikklasten fastsatt 2026-12-20 (10,5 kPa samtidig med +3,20, N200 og N400, γQ 1,3) og tennene og understøpingen til +0,10: FS 1,70 og FSd 1,08. Den globale stabiliteten er regnet på nytt med lastene i § 9–11, og betongvangene mot kanalen er ikke avgjørende for den (2026-12-06). Den første versjonen står i vedlegg A.2.

**Kanalkanten** (2026-12-19, revidert 2026-12-20): plata i landkaret er regnet som stripe på fjærende grunn, og stabiliteten ved kanalkanten før og etter ombyggingen, alternativene og pelene som er valgt, er regnet med `uv run scripts/kjeller_kantsone.py --stability` (inndata `kantsone.json`, resultat `kantsone_resultat.json`). Tallene og valget står i `notat_fundamenter_kanal.md`, avsnittet «Kanalkanten: kantbjelke, plastring og peler». Den første beregningen 2026-12-19 (`kjeller_skraaning.py --edge`, kantsone med flyteledd) er forkastet, og resultatfila `kanalkant_resultat.json` er fjernet.

## 8. Laster fra bygget før, etter og i drift: lagerlasten

Lagerlasten nedenfor gjelder. Egenvekten før og etter ombyggingen står i § 9 og § 10, og summen per sone i § 11.

Beregnet 2026-12-05 med `scripts/kjeller_laster.py`. Inndata med kilde per post står i `laster_bygg.json`, og resultatet i `laster_resultat.json`. Lastene er per m² grunnflate i to soner: kjelleren (karet, 347 m²) og landkaret mot kanalen (ca. 213 m²). Massene som graves ut, er ikke med her. De ligger i terrenget i stabilitetsmodellen, og tilsvarer ca. 21–24 kPa i kjellersonen (ca. 1,3 m fyll i snitt).

### Faktisk last i minilageret, regnet nedenfra

**Formelen:** last per etasje = celleareal × utleiegrad × høyde i cellene × fyllingsgrad × densitet.

| Grunnlag | Verdi | Kilde |
|---|---|---|
| Celleareal | kjeller 107,6 m², 1. etasje 86,5 m² (pluss butikk 193,4 m²), 2.–5. etasje 208,5 m² hver | summert fra E-16 til E-22 (SAAHA, 14.08.2026) |
| Høyde i cellene | 2,1 m i kjelleren og 1. etasje, 1,9 m i 2.–5. etasje | E-25 |
| Densitet, pakket husholdningsgods | 1,12 kN/m³ (7 lb/ft³) | flyttebransjens standard, brukt som beregnet vekt i amerikansk regelverk (41 CFR 302-7.13) |
| Densitet, tungt gods (arkiv, bøker, verktøy) | 5,5 kN/m³ | arkivesker: 25–30 kg per 0,035–0,065 m³ |
| Utleiegrad | 85–95 % | Self Storage Group, 85,6–88,8 % for modne anlegg (2022) |
| Fyllingsgrad og andel tungt gods | se scenariene | antatt (AN75), ingen kilde funnet |

| Scenario | Fylling | Andel tungt | Densitet blanding | Last i cellen | Sum alle etasjer, fordelt på kjellersonen | Sum over landkaret |
|---|---|---|---|---|---|---|
| Lett | 40 % | 0 % | 1,12 kN/m³ | 0,9 kPa | 2,0 kPa | 1,7 kPa |
| **Typisk** | **60 %** | **10 %** | **1,56 kN/m³** | **1,8–2,0 kPa** | **3,7 kPa** | **3,2 kPa** |
| Tungt | 80 % | 25 % | 2,21 kN/m³ | 3,4–3,7 kPa | 7,0 kPa | 5,9 kPa |

- **Lasten fordeles slik:** cellene i kjelleren fordeles på kjellersonen. Cellene i 1.–5. etasje og butikken (1,5 kPa) fordeles på hele grunnflaten, 551,6 m².
- **Lokalt:** én celle full av arkivesker (1,9–2,1 m høyde, 80 % fylling, 5,5 kN/m³) gir ca. 9 kPa på cellens gulv. Det er mer enn dimensjonerende last for etasjene (5,0 kPa i 2.–5. etasje, 7,5 kPa i kjelleren og 1. etasje). Det er et spørsmål om bjelkelaget og om driften, f.eks. en vektgrense per celle, ikke om grunnen. RIB må vurdere det.

### Laster per sone

Erstattet 2026-12-06 av § 9–11. Den første versjonen med RIBs generelle egenvekter står i vedlegg A.

## 9. Egenvekt av bygget før ombyggingen, telt opp fra IFC

Beregnet 2026-12-06 med to script:

- `scripts/ifc_egenvekt.py` henter volum per element fra IFC «eksisterende» (SAAHA 2023), fordelt på etasje, sone og materiale. Lange elementer deles mellom sonene etter lengde. Resultatet står i `egenvekt_ifc_resultat.json`.
- `scripts/kjeller_egenvekt_for.py` legger inn korreksjonene. Resultatet står i `egenvekt_for_resultat.json`.

Densiteter, korreksjoner og kilder står i `egenvekt_ifc.json`. Vekten er i tonn. Trykk mot grunnen regnes bare i siste steg.

**Tømmeret i IFC, løpemeter og tverrsnitt:**

| Etasje | Bjelker og dragere | Løpemeter | Ekv. diameter | Stolper | Løpemeter |
|---|---|---|---|---|---|
| Kjeller og krypkjeller | 74 | 465 m | ca. 185 mm | 3 (eik) | 7 m |
| 1. etasje | 14 | 171 m | ca. 220 mm | 20 | 46 m |
| 2. etasje | 237 | 687 m | ca. 175 mm | 16 | 34 m |
| 3. etasje | 248 | 721 m | ca. 180 mm | 87 | 164 m |
| 4. etasje | 311 | 1 074 m | ca. 170 mm | 128 | 261 m |
| 5. etasje | 242 | 1 043 m | ca. 135 mm | 146 | 309 m |
| Under brygga | 6 | 105 m | ca. 240 mm | 58 | 128 m |

**Korreksjoner:**

- **Massive skiver:** bjelkelagene i 1. og 2. etasje og i krypkjelleren er modellert som massive skiver. Tilstandsanalysen (HRP 2023, pkt. 223.1–223.2) sier at de er kledd på begge sider og ikke inspisert, og at gulvet over underetasjen har asfaltplater. Skivene er erstattet med et ekvivalent bjelkelag fra 3. og 4. etasje (0,107 m³ tre per m², ca. 0,53 kPa), pluss 0,15 kPa asfaltplater i 1. etasje.
- **Tømmeret i kjelleren** er satt til 30 m³, fordi IFC bare har 12 m³ og e-postene har «20 m³ tømmer bort» på én dag (AN76).
- **Grunnflata under landkaret** (−0,7 til −0,2) er ikke med, fordi den er grunn og ikke bygning.
- **Små skiver ved labankene,** ca. 57 m³ merket «Dekke», er uavklart. De kan være fundamentene under labankene, eller dobbeltmodellering. De er holdt utenfor summen.

**Vekt før ombyggingen, tonn:**

| Del | Kjellersonen | Landkaret | Sum |
|---|---|---|---|
| Laftvegger og svill (står på langveggene og gavlene) | 121 | 87 | 208 |
| Gulv, bjelkelag og tak | 84 | 58 | 142 |
| Bjelker og dragere | 34 | 24 | 58 |
| Stolper og søyler | 6 | 6 | 11 |
| Betong (sokler i kjelleren, labanker fra 1983 og pilarer fra 1994 under brygga) | 6 | 175 | 181 |
| Stål, vinduer, dører og annet | 3 | 4 | 7 |
| **Sum** | **255** | **353** | **608** |
| Uavklart: små skiver ved labankene | – | 28 (ca. 140 hvis betong) | |

**Etter etasje, uten de uavklarte skivene,** i tonn for kjellersonen / landkaret:
- kjeller 26 / 31
- 1. etasje 68 / 64
- 2. etasje 70 / 42
- 3. etasje 41 / 23
- 4. etasje 22 / 15
- 5. etasje 18 / 12
- tak 9 / 6
- under brygga 0 / 190

**Trykk mot grunnen, uten laftveggene:**
- **Kjellersonen:** ca. 134 t over 347 m², det vil si **3,8 kPa**.
- **Landkaret:** ca. 263 t over 213 m², det vil si **12,2 kPa**. Det meste er labankene og pilarene ved kanalen.

**Vurdering:**

- **IFC har bare den bærende konstruksjonen.** Innervegger, himlinger, gulvbelegg og installasjoner er ikke modellert. Det gjelder også det gamle minilageret i 2. etasje som ble revet høsten 2026. Scriptet legger til ca. 0,8 kPa per innredet etasje (1.–2.) og ca. 0,1 kPa per uinnredet etasje (3.–5.). Da blir kjellersonen **5,7 kPa** (spenn ca. 4,5–7) og landkaret 14,1 kPa. Innbo og bruk før ombyggingen (3,2 kPa i kjellersonen) er ikke med i dette. De står som nyttelast før i § 11.
- **RIBs generelle verdi** (1,5 kPa per etasjeskiller, til sammen 8,3–9,2 kPa) er en dimensjoneringsverdi med lettvegger og margin. Den er ca. 50–100 % høyere enn opptellingen.
- **For sammenligningen før og etter** brukes opptellingen, så begge tilstandene telles opp på samme måte.
- **Landkaret** bærer mye betong, ca. 175 t. Det ligger ved foten av skråningen mot kanalen og virker som motvekt i stabiliteten.
- **Usikkert:**
  - de små skivene ved labankene (28–140 t)
  - tømmeret i kjelleren (20–45 m³)
  - densiteten i gammelt tømmer (4,5–6 kN/m³)
  - om laserskanningen fant alt innenfor natursteinsmuren

## 10. Egenvekt av bygget etter ombyggingen

Beregnet 2026-12-06 med `scripts/kjeller_egenvekt_etter.py`. Metoden er egenvekten før ombyggingen (§ 9), minus det som rives, pluss det som bygges. Postene og kildene står i `egenvekt_etter.json`, og resultatet står i `egenvekt_etter_resultat.json`. Laftveggene er uendret og holdes utenfor, som i § 9.

| Post | Kjellersonen, t | Landkaret, t | Kilde |
|---|---|---|---|
| **Før ombyggingen** (§ 9, uten laftvegger) | **200** | **307** | IFC og tilstandsanalysen |
| Tømmer, stolper og gulv i kjelleren, fjernet | −12 | – | Rivingen høsten 2026 |
| Innredning før (innervegger, himling, installasjoner), fjernet | −67 | −41 | AN76 |
| Eksisterende tak, fjernet | −9 | −6 | RIB 10.02.2026: nytt tak |
| Karet: bunnplate | +620 | – | § 1 |
| Karet: yttervegger | +157 | – | § 1 |
| Karet: delevegger | +94 | – | mengder.md, `delevegger_resultat.json` (147,4 m², 921 kN) |
| Karet: heisgrube og pumpekum | +6 | – | antatt |
| Trappegangen mot nordøst (lett kasse med XPS, rettet 2026-12-19 fra +121) | – | +81 | `trappegang_resultat.json`, mengder.md V-04 |
| Nye betongsøyler under brygga | – | +5 | RIB og tilstandsanalysen, antatt 5 stk. |
| Plate i landkaret med kantbjelke mot kanalen (lagt til 2026-12-10, revidert 2026-12-20: kantsonen fjernet, 1 209 kN) | – | +123 | AN86, `notat_fundamenter_kanal.md` |
| Cellevegger, 0,4 kPa per lagerplan | +85 | +44 | AN75 |
| Installasjoner, 0,3 kPa per lagerplan | +64 | +33 | AN75 |
| Nytt bjelkelag i 2.–5. etasje, 0,27 kPa | +38 | +24 | RIB 10.02.2026, AN77 |
| Brannbeskyttelse av etasjeskillerne, 0,25 kPa | +44 | +27 | RIB 10.02.2026, AN77 |
| Heissjakt i betong nærmest Fjordgata, 1. etasje til ca. +17,5 | +69 | – | Byggherren 06.12.2026, AN77 |
| Trappesjakter, lette, 0,05 kPa per etasje | +9 | +5 | Byggherren 06.12.2026, AN77 |
| Nytt tak, 0,8 kPa | +28 | +17 | RIB 10.02.2026 |
| **Etter ombyggingen** | **1 327** | **619** | |
| **Trykk mot grunnen** | **37,5 kPa** (før 5,7) | **28,5 kPa** (før 14,1) | |

**Revidert 2026-12-10:** plata i landkaret som forsterker fundamentene mot kanalen (ca. 112 t) er lagt til. Landkaret gikk fra 536 til 648 t (24,7 til 29,8 kPa). Kjellersonen er uendret. **Revidert 2026-12-19:** kantbjelken er 1,0 m dyp og plata har en kantsone på 0,4 m mot kanalen (`notat_fundamenter_kanal.md`, «Kantbjelken og plastringen»). Plata er ca. 150 t, og landkaret gikk fra 648 til 686 t (29,8 til 31,6 kPa). **Revidert 2026-12-20:** kantsonen er fjernet, og kanten holdes av peler. Plata er ca. 123 t, og landkaret er 619 t (28,5 kPa), etter trappegangen (792 kN). **Pelene ved kanalkanten** (60 stålrør, ca. 640 kN, `notat_fundamenter_kanal.md`) er ikke med i egenvekten. De bærer seg selv og lasten fra plata ned i leira under bruddlegemet, og gir ingen flatelast på terrenget i setningen, bæreevnen eller stabiliteten. Der stabiliteten ved kanten regner pelene, går lasten langs skaftet (`kjeller_kantsone.py`). Posten ble ført inn 2026-12-20 og tatt ut igjen samme dag før lastkjeden ble kjørt. **Tennene og understøpingen** er heller ikke med i egenvekten. De regnes for seg i glidningen (§ 7) og i oppdriften (`oppdrift_tykkelse.json`, «tenner»), så de ikke telles to ganger. I setningen er de utelatt. Netto er det betong minus jorda som graves ut, ca. 7 kN/m³ over ca. 64 m³ grøfter, altså under 1,5 kPa av ca. 41 kPa i kjellersonen.

**Merknad 2026-12-19 (deleveggene):** deleveggene er 147,4 m² etter at veggen mellom heis og trapp er lagt til (`mengder.md` V-03). Opptellingen brukte 141 m² (ca. 90 t). **Rettet 2026-12-19:** `egenvekt_etter.json` bruker nå 147,4 m² og 921 kN fra `delevegger_resultat.json`, og lastkjeden er kjørt på nytt. Kjellersonen ble ca. 4 t tyngre (1 322 til 1 327 t, 37,3 til 37,5 kPa). Veggene rundt heisen bærer heissjakta. Vekten av de andre trengs delvis mot glidning, og de er permanent ballast i grunnlaget (`notat_fundamentering.md`, avsnittet «Deleveggene», `scripts/kjeller_delevegger.py`).

**Vurdering:**

- **Karet dominerer.** Plata, ytterveggene og deleveggene er ca. 874 t av økningen på ca. 1 124 t i kjellersonen. Bygget over blir ca. 250 t tyngre: cellevegger, installasjoner, bjelkelag, brannbeskyttelse, heissjakten i betong og nytt tak, minus innredningen som rives.
- **Heissjakten** (ca. 69 t, 674 kN) står samlet på et fotavtrykk på ca. 3 × 3 m. Det gir ca. 75 kPa lokalt på plata, i tillegg til plata selv. Det må med i dimensjoneringen av plata og i kontrollen av bæreevnen lokalt.
- **Massene som graves ut** (ca. 21–24 kPa, § 8) er ikke med. Mot grunnen øker egenvekten i kjellersonen netto med ca. 8–11 kPa.
- **RIB-verdiene ga 37,1 kPa** for etter ombyggingen. Det er nesten det samme som opptellingen (37,3 kPa). Forskjellen før og etter er likevel mye større med opptellingen, fordi før-tallet er lavere (5,7 mot 9,2 kPa).
- **Det mest usikre:**
  - om trappesjakten nærmest Fjordgata blir i betong. Blir den det, kommer det ca. 95 t i tillegg (ca. 2,7 kPa i kjellersonen).
  - veggtykkelsen i heissjakten. Med 250 mm i stedet for 200 mm kommer det ca. 17 t i tillegg.
  - hvor mye nytt bjelkelag som trengs
  - om de langsgående stokkene i kjelleren står igjen. Det endrer lite, under 10 t.

## 11. Last i drift som minilager, oppdatert med opptalt egenvekt

`scripts/kjeller_laster.py` leser nå egenvekten før og etter fra § 9 og § 10. Lagerlasten er regnet nedenfra som i § 8, uendret. Resultatet står i `laster_resultat.json`.

| | Kjellersonen | Landkaret |
|---|---|---|
| Egenvekt før ombyggingen | 5,7 kPa | 14,1 kPa |
| Bruk før ombyggingen (antatt, AN75) | 3,2 kPa | 2,9 kPa |
| **Sum før** | **8,9 kPa** | **17,0 kPa** |
| Egenvekt etter ombyggingen | 37,5 kPa | 28,5 kPa |
| Lagergods, faktisk, typisk (lett–tungt) | 3,7 (2,0–7,0) kPa | 3,2 (1,7–5,9) kPa |
| **Sum i drift, faktisk** | **41,2 kPa** | **31,7 kPa** |
| Sum i drift med Eurokode (0,8 × dimensjonerende) | 65,5 kPa | 50,5 kPa |
| **Økning, faktisk** | **+32,3 kPa** | **+14,7 kPa** |
| Økning med Eurokode | +56,6 kPa | +33,5 kPa |

Rettet 2026-12-19 fra `laster_resultat.json`: deleveggene (kjellersonen) og kantsonen og kantbjelken (landkaret). Før 37,3 / 41,0 / 65,3 og 29,8 / 33,0 / 51,8 kPa. Landkaret er rettet igjen samme dag for trappegangen (1 188 til 792 kN): før 31,6 / 34,8 / 53,6 kPa. Rettet 2026-12-20 med kantsonen fjernet (plata 1 472 til 1 209 kN, lastkjeden kjørt): før 29,7 / 32,9 / 51,7 kPa.

Landkaret er revidert 2026-12-10 med plata som forsterker fundamentene mot kanalen (§ 10).

**Netto mot grunnen i kjellersonen,** når massene som graves ut (ca. 21–24 kPa) trekkes fra:
- **med faktisk last:** ca. **+8 til +11 kPa** (typisk ca. +9,5). Med tungt gods blir det ca. +13 til +16 kPa.
- **med Eurokode-last:** ca. **+32 til +35 kPa**

**Landkaret** graves ikke ut. Der øker lasten med ca. +16 kPa med faktisk last (revidert 2026-12-19 med kantsonen og med trappegangen rettet fra 121 til 81 t, `laster_resultat.json`, før ca. +18 kPa). Trappegangen er ca. 81 t over 213 m², som gir ca. 3,7 kPa i snitt, men lasten står samlet i hjørnet mot nordøst (24,9 kPa over 31,9 m², `notat_heis.md`, avsnittet «Trappegangen mot nordøst», rettet 2026-12-19 fra 121 t). I tillegg kommer plata mot kanalen, ca. 112 t eller ca. 5,2 kPa jevnt fordelt (revidert 2026-12-10).

**Faktisk last mot Eurokode-last:** faktisk minilagerlast er ca. en åttendedel av den vedvarende Eurokode-lasten. Et minilager er mest luft og lett husholdningsgods, og Eurokode-lasten er et dimensjoneringsgrunnlag med stor margin. For setninger og varig belastning av leira er faktisk last mest relevant. For bruddkontroller bruker RIB og geoteknikeren Eurokode-lastene. Den nye stabilitetsberegningen skal vise begge.

**Konsekvens for argumentet om betongvangene** (40 år uten bevegelse): grunnen får mer last i drift enn den har båret før ombyggingen, ca. +9,5 kPa i snitt i kjellersonen, og ca. 75 kPa lokalt under heissjakten. Det er en moderat økning. Den er ikke vektnøytral, slik § 8 antydet med RIB-verdiene. Om økningen er innenfor marginen, avhenger av hvor stor historisk lagerlast grunnen har båret. Det er fortsatt ukjent (scenario 3–10 kPa per etasje).

## Vedlegg A. Erstattede beregninger

Beregningene her gjelder ikke lenger. De står som historikk, slik at eldre løsningsnotater i TASKS.md og eldre tall i e-poster kan spores.

### A.1 Laster per sone med RIBs generelle egenvekter (2026-12-05)

Den aller første versjonen samme dag brukte et grovt anslag med 2,0 kN/m³ for lagergodset, som ga 8,0 kPa faktisk last i kjellersonen. Den ble rettet til lagerlasten regnet nedenfra (§ 8), fordi 2,0 kN/m³ var for høyt for husholdningsgods.

Erstattet 2026-12-06 av opptellingen i § 9–11. Den første versjonen brukte 1,5 kPa per etasjeskiller og 0,8 kPa tak (RIB 10.02.2026), og et anslag for tømmeret i kjelleren. Med opptellingen er egenvekten før ombyggingen lavere (5,7 mot ca. 9,2 kPa i kjellersonen), og konklusjonen om at karet og minilageret er nesten vektnøytralt mot grunnen gjelder ikke lenger.

| kPa per m² grunnflate | Kjelleren | Landkaret |
|---|---|---|
| **Før, sum:** egenvekt av bygget, tømmer eller gulv i krypkjelleren, og lett bruk | 12,4 | 12,2 |
| **Etter, egenvekt:** bygget, lagerceller, installasjoner, og karet (24,5) i kjelleren | 37,1 | 12,8 |
| **Drift, faktisk nyttelast** (typisk, spenn lett–tungt) | **3,7** (2,0–7,0) | **3,2** (1,7–5,9) |
| **Drift, vedvarende etter Eurokode** (0,8 × dimensjonerende) | 28,0 | 22,0 |
| **Drift, dimensjonerende** | 35,0 | 27,5 |

**Netto endring mot grunnen i kjellersonen** (etter og i drift minus før, minus massene som er gravd ut, ca. 22 kPa):
- med faktisk last: 37,1 + 3,7 − 12,4 − 22 ≈ **+6 kPa** (spenn ca. +4 til +10)
- med vedvarende last etter Eurokode: 37,1 + 28,0 − 12,4 − 22 ≈ **+31 kPa**

**I landkaret:** +4 kPa med faktisk last, og +23 kPa etter Eurokode.

**Vurdering:**
- **Faktisk minilagerlast er ca. en åttendedel av Eurokode-lasten.** Et minilager er for det meste luft og lett husholdningsgods. Eurokode-lasten er dimensjoneringsgrunnlag med stor margin, og overvurderer belastningen på grunnen i drift.
- **Med faktisk last er karet og minilageret nesten vektnøytralt mot grunnen:** ca. +6 kPa i kjellersonen og +4 kPa i landkaret. Det støtter Kristians poeng.
- **Hva som brukes:** for setninger og varig belastning av leira er faktisk last mest relevant. For bruddkontroller bruker RIB og geoteknikeren Eurokode-lastene. Den nye stabilitetsberegningen skal vise begge.
- **Historisk last** (pakkhus, trolig kull) er ukjent. Den kan ha forbelastet grunnen mer enn minilageret vil belaste den.
- **Ikke med:** ytterveggene (laft), som går ned i langveggene, og snø.

### A.2 Global stabilitet med RIBs generelle egenvekter (2026-12-04)

Erstattet 2026-12-06 av beregningen med de opptalte lastene og betongvangene (`notat_glidning.md`, avsnittet «Global stabilitet»). Den første versjonen hadde karet som en last med egenvekt 28,8 kPa og vedvarende nyttelast 18,3 kPa på +0,85. Før ombyggingen ble det regnet uten bygget og bruken, og landkaret og vangene var ikke med. Scriptet kan ikke lenger gjenskape tallene, fordi inndataene er byttet ut.

Laveste FS for glideflater under karet (før → etter, fyll ned til −1,5):

| Vannstand | Bløt leire | Middels leire | Fast leire |
|---|---|---|---|
| Middel lavvann −0,99 | 1,09 → 0,98 | 1,89 → 1,71 | 2,24 → 2,30 |
| 20-års lavvann −2,05, grunnvann 1 m høyere | 1,04 → 0,91 | 1,78 → 1,61 | 2,31 → 2,29 |
| Middel høyvann +0,86 | 1,32 → 1,18 | 1,78 → 1,82 | 1,78 → 1,82 |
| Fallende fra +3,20 til middel lavvann, grunnvann igjen på +2,0 | 1,06 → 0,95 | 1,66 → 1,68 | 1,66 → 1,70 |

### A.3 Setning i leirlaget, første anslag (2026-12-04)

Erstattet 2026-12-06 av `scripts/kjeller_setning.py` med de opptalte lastene (`notat_baereevne.md`, avsnittet om leirlaget). Det første anslaget sto i `notat_baereevne.md`:

- **Nettolast mot leira:** vedvarende last (egenvekt pluss 0,8 × nyttelasten for lager) ga ca. 45 kPa under plata. Gravingen fjernet ca. 21 kPa (snitt 1,3 m fyll), og bygget sto der allerede med egenvekten (ca. 7 kPa fordelt). Økningen ned mot leira ble anslått til ca. 15–25 kPa, nesten uten spredning fordi plata er så bred.
- **Setning:** med 5–10 m leire med stivhetsmodul 2–5 MPa ble setningen grovt anslått til 20–70 mm. Anslaget ble gjort i samtalen uten at formelen ble skrevet ned. Med s = Δσ · H / M og spennene over blir spennet 15–125 mm.

### A.4 Gjennomlokking og bøyning med RIBs generelle laster (2026-12-03)

Erstattet 2026-12-06 av kontrollen med de opptalte lastene (`notat_fundamentering.md`, avsnittet «Gjennomlokking og bøyning med de opptalte lastene»). Den første versjonen brukte største søyle 758 kN og et netto opptrykk på 45 kPa (forutsetningene ble rekonstruert 2026-12-06). Resultatet var gjennomlokking ca. 0,29 (0,70 m) og 0,69 (0,45 m), og bøyningsarmering ca. 500 og 840 mm²/m.

