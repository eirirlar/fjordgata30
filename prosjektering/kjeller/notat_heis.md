# Heistype og heisgrube

Notat 2026-12-14. Spørsmålet er hvilken heistype og grubedybde grunnlaget skal bygge på (tidligere D11, AN10), og hva valget betyr for graving, oppdrift og plata. Det er ingen leverandør for heisen. Tallene for heisene er hentet fra leverandørenes egne datablad (K140–K142). De er eksempler på hva som finnes, og ikke et valg av leverandør. Byggherren velger heistype. Kravene i TEK17 er lest ordrett (revidert 2026-12-14), og de avgjør kabinstørrelsen og utelukker plattformheis.

**Lagt til 2026-12-19:** fundamenteringen av trappegangen mot nordøst og skjøten mot karet (avsnittet «Trappegangen mot nordøst»).

**Revidert 2026-12-18 (research før tilbud):** de tre spørsmålene som sto til en heisleverandør, er undersøkt i åpne kilder (avsnittet «Research før tilbud»). Lav grube er nå en *betinget* forutsetning: TEK17 § 15-11 annet ledd tillater andre midler enn fritt sikkerhetsrom bare der det ikke er mulig å oppnå det. Lastene i gruben er omtrent det dobbelte av overslaget fra 2026-12-14. Gruben kan prosjekteres som del av det vanntette karet uten sluk, med vannføler og bærbar pumpe, så lenge det ikke kreves brannheis. Det som står igjen, er samlet i avsnittet «Tilbudsforespørselen til heisleverandører», som erstatter «Spørsmål som må besvares».

Koter i NN2000. Plata som såle (B): gulv +1,70, plate 0,70 m, renseskikt og XPS 0,15 m. Under innvendig bunn i gruben er det altså 0,85 m til bunnen av utgravingen. Graveplanen har gruben som 2,7 × 2,4 m (u 2,7–5,4, v 9,6–12,0). Det er omtrent heisrommets innvendige mål i E-16: ca. 2,45 m mellom aksene B og C og ca. 2,38 m på langs, 6,1 m² (målt mot aksene på E-16, revidert 2026-12-14). Veggene kommer utenpå.

## Tre typer heis

| | Personheis, vanlig grube | Personheis, lav grube | Plattformheis (ikke tillatt her, se TEK17) |
|---|---|---|---|
| Eksempel | TK Elevator EOX, KONE MonoSpace 500 | TK Elevator EOX med «reduced pit» | Cibes A5000 |
| Grube | 1 000 mm (EOX), 1 050 mm (MonoSpace 500 ved 0,63–1,0 m/s) | 450 mm | 50 mm, eller 0 mm med rampe |
| Last | 450–1 000 kg og mer | 450–1 000 kg | 400/500 kg |
| Fart | 1,0 m/s | 1,0 m/s | maks 0,15 m/s |
| Begrensning | – | Typeprøvd etter EN 81-20/50 og EN 81-21 (leverandørens opplysning) | maks 15 m løftehøyde og 6 stopp. EN 81-41, maskindirektivet |
| Kilde | K140, K141 | K140 | K142 |

- *Faktum:* KONE oppgir at gruber under det publiserte minstemålet må avklares med KONE (K141). TK Elevator oppgir 450 mm som minste grube for EOX, mot 1 000 mm som standard, for 450–1 000 kg (K140).
- *Faktum:* lav grube er en løsning for nye heiser i eksisterende bygg der det er lite plass, og leverandøren oppgir EN 81-21 for den. Fjordgata 30 er et eksisterende bygg. ~~Om lav grube kan brukes her, må leverandøren bekrefte (spørsmål 1 under).~~ Om lav grube kan brukes her, avgjøres ikke av produktet alene (revidert 2026-12-18, avsnittet «Research før tilbud»).

## Hva grubedybden betyr for kjelleren

| | Vanlig grube (1,0 m) | Reserve (1,1–1,2 m, ny 2026-12-18) | Lav grube (0,45 m) | Grunnlaget i dag (AN10, 0,5 m) | Plattformheis (0,05 m, ikke tillatt) |
|---|---|---|---|---|---|
| Innvendig bunn i gruben | +0,70 | +0,60 til +0,50 | +1,25 | +1,20 | +1,65 |
| Bunn av utgravingen | −0,15 (−0,20 med 1,05 m) | −0,25 til −0,35 | +0,40 | +0,35 | +0,80, i praksis bunnen av gropa (+0,85) |
| Graving under bunnen av gropa | 1,00 m, ca. 6,5 m³ | 1,10–1,20 m, ca. 7,1–7,8 m³ | 0,45 m, ca. 2,9 m³ | 0,50 m, ca. 3,2 m³ | ingen |
| Mot middel høyvann (+0,86) | ca. 1,0 m under | ca. 1,1–1,2 m under | ca. 0,5 m under, som grøftene for tennene (+0,35) | som lav grube | over |

- *Resultat:* volumet er 2,7 × 2,4 m ganger dybden under bunnen av gropa (+0,85). Med A (plate 0,45 m) gir grunnlaget i dag bunn −0,10 og 7,8 m³ (`tegninger/graveplan_resultat.json`).
- *Resultat (reserven, ny 2026-12-18):* reserven er satt til 1,1–1,2 m. Kleemanns tegning for samme heis (1 000 kg, 1 m/s, kabin 1100 × 2100) har grube 1 100 mm (K163), og variant A i grunnlaget har 1,2 m (AN10). Tallene er regnet med samme metode som kolonnene ved siden av, med plata i B. Variant A har samme volum (7,8 m³), men bunn −0,10 fordi plata er 0,45 m. Med veggene på 250 mm blir det ca. 9,4–10,3 m³ under bunnen av gropa. Reserven går 0,60–0,70 m under bunnen av tennene og gir ca. 40–45 kN mer oppdrift enn grunnlaget i dag.
- *Resultat:* oppdriften øker lite. Vanlig grube gir ca. 0,5 m × 6,5 m² × 10 kN/m³ ≈ 32 kN mer enn grunnlaget i dag. Det er under 1 % av oppdriften på karet ved +3,20 (324 m² × 2,2 m × 10 kN/m³ ≈ 7 100 kN). Oppdriften avgjør ikke valget.
- *Slutning:* vanlig grube går ca. 0,55 m dypere enn noe annet i graveomfanget og ca. 1 m under middel høyvann. Det betyr graving og støp under vann, og mer graving i masser som ikke er undersøkt. Det må med i dispensasjonssøknaden til Riksantikvaren. Lav grube ligger på samme dybde som grøftene for tennene og endrer ikke det dypeste nivået i graveomfanget. Plattformheisen ville ikke gitt graving utover gropa, men den er ikke tillatt (avsnittet «Kravene i TEK17»).

## Kravene i TEK17 (revidert 2026-12-14)

- *Faktum (TEK17 § 12-3 første ledd, `bakgrunn/lovverk/tek17_12-3_krav_om_heis.md`):* «Det er krav om heis i byggverk for publikum og i arbeidsbygninger med to etasjer eller flere. I byggverk med inntil tre etasjer og med liten persontrafikk kan løfteplattform erstatte heis.» Bokstav a: «I byggverk med tre etasjer eller flere skal minst én heisstol ha innvendig størrelse på minimum 1,1 m x 2,1 m.»
- *Faktum (§ 12-3 fjerde ledd og § 6-1, `bakgrunn/lovverk/tek17_6-1_etasjeantall.md`):* «Ved beregning av etasjetall for krav om heis, gjelder ikke unntakene i § 6-1 bokstav a til c.» Kjelleren teller altså som etasje.
- *Faktum:* bygget har planer fra −1 til 5. etasje (E-09–E-14 eksisterende, E-16–E-21 planlagt).
- *Slutning:* minilageret er et byggverk for publikum med langt flere enn tre etasjer. **Det kreves heis med minst én heisstol på 1,1 × 2,1 m innvendig. Plattformheis er ikke tillatt.**
- *Faktum (plan- og bygningsloven § 31-4, `bakgrunn/lovverk/pbl_31-4_unntak_tekniske_krav.md`):* «Ved tiltak etter § 20-1 på eksisterende byggverk kan kommunen gi helt eller delvis unntak fra tekniske krav, dersom det vurderes som forsvarlig ut fra sikkerhet, helse og miljø.» Grunnlaget forutsetter ikke noe unntak.

## Plassen i sjakta

- *Faktum (K140):* sjaktmål for EOX ved 1,0 m/s, enkel inngang. For 1 000 kg med kabin 1100 × 2100 er sjakta 1 600 mm bred og 2 380 mm dyp med døra i nisje, 2 460 mm med døra delvis i sjakta og 2 505 mm med døra i sjakta.
- *Resultat:* heisrommet i E-16 er ca. 2,45 m mellom aksene B og C og ca. 2,38 m på langs. Med sjaktdybden på tvers (2 380–2 505 mm mot ca. 2,45 m) og bredden på langs (1 600 mm mot ca. 2,38 m) får kabinen på 1100 × 2100 plass. Det er knapt på tvers, så døra må ligge i nisje eller delvis i sjakta.
- *Rettet 2026-12-14:* første utgave av notatet trakk veggene fra målene i graveplanen og fikk ca. 2,2 × 1,9 m innvendig, og kom til at kabin 1100 × 2100 ikke fikk plass. Det var feil: graveplanen bruker de innvendige målene.
- *Resultat:* med vegger på 250 mm blir utgravingen ca. 2,95 × 2,9 m. Med lav grube blir det ca. 3,8 m³ under bunnen av gropa, mot 3,2 m³ i graveplanen i dag. Forskjellen er under 1 m³ og endrer ikke graveomfanget vesentlig. Graveplanen rettes når heisgruben tegnes (K-306).

## Søylene og tennene ved gruben

- *Faktum:* søylene B-7 (v 10,55) og C-7 (u 5,57, v 10,39) står i aksene B og C, langs hver sin side av gruben (K137). Fundamentene deres har bunn på ca. +1,9 (C-7) og +2,3 (B-7). De ligger over bunnen av gropa og brytes ut, og søylene får ny fot i plata (beslutningsloggen 2026-12-09).
- *Slutning:* søylene står på kanten av gruben eller på veggene i den. Med lav grube er spranget i plata 0,45 m, med vanlig grube 1,0 m og med reserven 1,1–1,2 m. ~~Detaljen tegnes på K-306, og RIB kontrollerer den.~~ Detaljen tegnes og kontrolleres av prosjektet på K-306 (revidert 2026-12-18 etter S39).
- *Faktum:* to av tennene mot glidning (senter v 9,95 og 11,80) går under gruben (`tegninger/tegninger_grunnlag.json`, `tenner`).
- *Slutning:* med lav grube ligger bunnen av gruben (+0,40) omtrent der bunnen av tennene ligger (+0,35). Gruben virker da selv som en tann på det stykket. Med vanlig grube går gruben 0,55 m under tennene. Tennene blir ikke svakere av noen av løsningene.

## Research før tilbud (2026-12-18)

Spørsmålene 1 og 3 som sto til en heisleverandør 2026-12-14, er undersøkt i dette avsnittet, og spørsmål 2 i avsnittet «Laster fra heisen i gruben». Standardene EN 81-20 og EN 81-21 er ikke kjøpt. Det som står om dem, er fra en uoffisiell kopi av EN 81-20:2014, forhåndsvisningen av EN 81-21:2009 og annenhåndskilder, og det er merket. Utenlandske veiledninger er ikke norsk rett, men de tolker den samme EU-regelen som heisforskriften gjennomfører. Det bindende svaret for et bestemt produkt kommer i tilbudet.

### Lav grube og sikkerhetsrommet

- *Faktum (TEK17 § 15-11, K157):* «(1) Det skal være fritt sikkerhetsrom over og under heisens ytterstilling.» «(2) I eksisterende bygning der det ikke er mulig å oppnå tilfredsstillende sikkerhetsrom, skal andre hensiktsmessige midler for å unngå risiko for personskade være i henhold til forskrift om omsetning og dokumentasjon av heiser og sikkerhetskomponenter for heiser. Ved installasjon av nye heiser i eksisterende bygg skal eksisterende sikkerhetsrom ikke reduseres.» Den siste setningen har ingen betydning her, fordi det ikke finnes noe sikkerhetsrom fra før.
- *Faktum (heisforskriften § 4 og § 28, K158):* «Heiser som omfattes av denne forskriften, skal oppfylle de grunnleggende helse- og sikkerhetskravene fastsatt i vedlegg I.» «Direktoratet for byggkvalitet er markedstilsynsmyndighet for heiser.» Vedlegg I er ikke lest fra primærkilde.
- *Faktum (EN 81-21:2009, første utgave, forhåndsvisning, K159):* standarden gjelder der krav i EN 81-1 eller EN 81-2 «cannot be fulfilled, due to reasons such as the constraints of the structure of the existing building». Innledningen sier at alternative tiltak etter heisdirektivet vedlegg I punkt 2.2 er «restricted to installations where the requirement for free space or refuge is impossible to fulfil and may be subject to prior approval by national authorities». Utgavene fra 2018 og 2022 er ikke lest.
- *Faktum (irsk myndighet, oktober 2025, K160, gjelder Irland):* veiledningen knytter EN 81-21:2022 til samme vilkår. Standarden gir presumsjon for samsvar «only in cases where the requirement for free space or refuge is impossible to fulfill and where a derogation has been granted». «Umulig» er fysisk eller juridisk, med «preservation orders» som eksempel, og «It is not an economic concept». Søkeren må vise at mulighetene i bygget er prøvd, blant annet en dypere grube, og «the presence of significant archaeological remains below the building» er nevnt som særlig forhold i eksisterende bygg. Veiledningen siterer heisdirektivet vedlegg I punkt 2.2, som dermed bare er lest i annenhånd.
- *Faktum (DiBK, veiledning til TEK10 § 15-11b, publisert 02.03.2016, K161, foreldet):* «Nye sjakter for heis skal alltid utformes slik at de oppfyller kravene til sikkerhetsrom ved heisens ytterstillinger, dvs. sjakttopp og sjaktgruve.» «Kravet gjelder også for nye sjakter i eksisterende bygninger.» Gjeldende veiledning til TEK17 § 15-11 er ikke funnet.
- *Faktum:* TK Elevator oppgir lav grube som typeprøvd etter EN 81-21 (K140). Ingen norsk prosedyre for forhåndsgodkjenning er funnet, og heller ingen norsk veiledning om hva «ikke mulig» betyr.
- *Slutning (prosjektets tolkning):* vilkåret står i norsk rett, ikke bare i standarden. TEK17 § 15-11 annet ledd tillater andre midler enn fritt sikkerhetsrom bare der det «ikke er mulig» å oppnå det. Heisrommet i kjelleren er en ny sjakt, og en dypere grube er fysisk mulig. Den koster mer og gir graving og støp under vann, men tidevannet og grunnvannet gjør den ikke umulig. Etter den irske tolkningen og den eldre norske veiledningen er det ikke nok.
- *Slutning:* det sterkeste grunnlaget er juridisk. Grunnen er vernet etter kulturminneloven, og graving krever dispensasjon fra Riksantikvaren (F2). Avslår Riksantikvaren graving ved heisgruben ned til bunnen av en vanlig grube, er det et hinder av den typen den irske veiledningen godtar. Det er ikke avklart. Forslaget om videre graving som er sendt Riksantikvaren (S40), gjelder prøvehull og ca. 20 cm over hele grunnen, ikke dybden ved heisgruben.
- *Slutning (revidert 2026-12-18):* hinderet må komme fra Riksantikvarens vurdering, ikke fra prosjektet. Ber prosjektet selv om at gravingen ved gruben begrenses, er hinderet selvskapt, og det står svakt som begrunnelse for at sikkerhetsrommet «ikke er mulig». 0,5 m i grunnlaget er derfor bare forsvarlig hvis dispensasjonssøknaden viser gruben med vanlig dybde og lar Riksantikvaren ta stilling til den.
- *Slutning:* lav grube er en forsvarlig forutsetning for grunnlaget bare som *betinget* forutsetning. Grunnlaget beholder 0,5 m (AN10), men bør ha en reserve for vanlig grube på ca. 1,1–1,2 m til vilkåret er avklart (revidert 2026-12-18, ut fra K163 og variant A). Konsekvensene står i avsnittene «Hva grubedybden betyr for kjelleren» og «Søylene og tennene ved gruben»: bunn ca. −0,25 til −0,35, ca. 7,1–7,8 m³ graving mot 3,2 m³, ca. 1,1–1,2 m under middel høyvann, mer graving i masser som Riksantikvaren skal vurdere, og et sprang på 1,1–1,2 m i plata ved søylene.
- *Må avklares (revidert 2026-12-18, prosjektets vurdering av hvem som avgjør hva):* (1) Riksantikvaren, i dispensasjonssøknaden: om gruben kan graves til vanlig dybde. (2) Kommunen, som håndhever TEK17 i byggesaken: om vern etter kulturminneloven godtas som at sikkerhetsrommet «ikke er mulig». Ansvarlig prosjekterende må dokumentere at vilkåret i § 15-11 annet ledd er oppfylt. Rammetillatelsen er gitt 17.12.2026 (K155), så spørsmålet hører hjemme før eller i søknaden om igangsetting. (3) DiBK, som er markedstilsyn for heiser og forvalter regelverket: et generelt tolkningsspørsmål om vilkåret, og om det kreves forhåndsgodkjenning i Norge. DiBK avgjør ikke enkeltsaken. (4) Leverandøren, i tilbudet: hvilke tiltak som erstatter sikkerhetsrommet, og hvilken dokumentasjon kontrollorganet har krevd. Valgene byggherren må ta, står under «Anbefaling» og i A12 i `avklaringer.md`.
- *Hvis svaret blir nei:* gruben må være vanlig, ca. 1,1–1,2 m, med konsekvensene over. Tillater Riksantikvaren samtidig ikke graving så dypt, men lav grube ikke godtas, er ingen av løsningene i notatet avklart. Det er ikke undersøkt.

### Vann i gruben

- *Faktum (EN 81-20:2014 punkt 5.2.1.9, uoffisiell kopi, K162):* «After the building-in of guide rail fixings, buffers, any grids, etc., the pit shall be impervious to infiltration of water.» «The floor of working areas shall be approximately level, except for any buffer and guide rail bases and water drainage devices.» Standarden krever altså tett grube. Den tillater innretninger for drenering, men krever verken sluk eller pumpe.
- *Faktum (TEK17 § 15-10 annet ledd bokstav a, K157):* heissjakten skal «ikke inneholde rørinstallasjoner, kabel-/ledningsinstallasjoner eller annen utrustning enn det som er nødvendig for å sikre forsvarlig drift og sikker bruk av heisen».
- *Faktum (leverandører):* TK Elevator i Tyskland krever «Aufzugsschacht und Schachtgrube trocken und sauber.» før montasjen (K166). I planleggingsguiden fra KONE for MonoSpace 4 DX er det ikke funnet noe om vann i gruben (søk 2026-12-18, K143). Et tilbud fra Otis i USA krever at gruben er «so designed as to prevent entry of ground water into the pit», og «a floor drain or sump pump» (K167). Det gjelder amerikanske regler, ikke EN 81.
- *Slutning (prosjektets tolkning, revidert 2026-12-18):* gruben kan prosjekteres som del av det vanntette karet, uten sluk og med pumpekummen utenfor sjakta (R-01), med forbeholdene under. Det bærende argumentet er tettheten: gruben ligger under grunnvannsnivået, innvendig bunn på ca. +1,25 ligger under høyeste astronomiske tidevann (+1,71), og et sluk ville gitt en vei for vann inn og fare for tilbakestrømning fra pumpekummen. Karet er uansett prosjektert tett mot vann (oppdriften er regnet ved +3,20). Et tilleggsargument er at et rør fra gruben ville gått gjennom sjakta (§ 15-10), men EN 81-20 punkt 5.2.1.9 nevner selv innretninger for drenering, så det avgjør ikke. Vilkåret er at festene for skinner og buffere ikke bryter tettheten.
- *Forbehold:* gruben er byggets laveste punkt, så vann som kommer inn ovenfra (lekkasje, vasking, sprinkler) samles der. Heisen skal derfor ha vannføler i gruben som parkerer heisen, og gruben tømmes med bærbar pumpe. Om heisen skal være brannheis eller evakueringsheis, og om det skal være sprinkler i sjakta, er ikke avklart. Det avklarer brannrådgiveren, og svaret kan kreve drenering av gruben.
- *Usikkert:* (1) om leverandøren krever forsenkning eller sump i gruben. (2) krav til vann i gruben for brannheis (EN 81-72). Det er ikke undersøkt. (3) vann fra vasking eller sprinkler ved dørene. EN 81-20 anbefaler fall ut fra terskelen (merknad til punkt 5.3.3.1, K162). Ingen norsk veiledning om vann i heisgrube er funnet.

## Laster fra heisen i gruben (revidert 2026-12-18)

Lastene fra heisen står her og ikke andre steder i grunnlaget. Andre dokumenter viser hit.

- *Faktum:* planleggingsguidene fra KONE for MonoSpace 500 (finsk og engelsk) og MonoSpace 4 DX, og brosjyren for EOX fra TK Elevator, oppgir grubehøyde og sjaktmål, men ingen laster i gruben (K140, K141, K143; K140 tilføyd 2026-12-18).
- ~~*Overslag (ikke kilde):* bufferen under kabinen må ta kabin og last med støt. Med kabin og last på ca. 1 000 kg hver og et tillegg på 100 % for støt blir det ca. 2 × 20 kN ≈ **40 kN** per buffer. Bufferen under motvekten får noe mindre. Lastene fra føringsskinnene på veggene er små, i størrelsesorden 1 kN.~~ Erstattet 2026-12-18 av kildene og spennet under. Overslaget brukte faktor 2 på kabin og last. Standarden bruker faktor 4.
- *Faktum (EN 81-20:2014 punkt 5.2.1.8.5 og 5.2.1.8.6, uoffisiell britisk kopi, K162):* bunnen av gruben skal tåle «four times the static load being imposed by the mass of the fully loaded car, evenly distributed between the total number of car buffers», med «F = 4 · gn · (P + Q)», der «F is the total vertical force in newtons». For motvekten gjelder «F = 4 · gn · (P + q · Q)». P er massen av tom kabin med det kabinen bærer, Q er merkelasten, og q er balansefaktoren. Tallet er altså summen under alle bufferne under kabinen, ikke lasten per buffer. Under hver føringsskinne skal bunnen tåle vekten av skinna og reaksjonen når fangbremsen griper (punkt 5.2.1.8.4), uten formel. Utgaven fra 2020, som gjelder nå, er ikke lest.
- *Faktum (K163):* en tilbudstegning fra Kleemann (2019, 1 000 kg, 1 m/s, kabin 1100 × 2100, grube 1 100 mm) oppgir «PIT FORCES» P1–P6: 83 kN (P3), 63 kN (P6), 28 og 43 kN (P1, P2) og 19 og 22 kN (P4, P5). Horisontalt per skinnefeste oppgir den 1,9 og 2,7 kN, og i toppen 1,0–6,5 kN på veggene og 8,6 og 10,4 kN fra maskinbæreren. Tegningen sier ikke hvilket punkt som er hva. *Tolkning:* P3 midt i sjakta er bufferen under kabinen, P6 bufferen under motvekten, og de andre er skinnene. Med formelen gir 83 kN en tom kabin på ca. 1 115 kg, og 63 kN gir da en balansefaktor på ca. 0,49, som er vanlig. Det støtter tolkningen.
- *Faktum (K164):* SCI P103 (Storbritannia, 1994, etter BS 5655) oppgir 119 kN under kabinen og 99 kN under motvekten for 1 000 kg, med en fullastet kabin på 2 960 kg. Det er en tung kabin, og tabellen er eldre enn EN 81-20. Den viser øvre del av spennet.
- *Faktum (K165, ikke lest ordrett):* et søketreff på et faktablad fra TK Elevator (synergy, 1 000 kg, 1 m/s, grube 425 mm) viser 86 kN under kabinen og 62 kN under motvekten, og at redusert grube har to buffere under kabinen. Bladet lot seg ikke laste ned. Tallene ligger inne i spennet, men brukes ikke som grunnlag alene.
- *Resultat (formelen, prosjektets regning 2026-12-18):* med tom kabin på 1 000–1 500 kg og Q = 1 000 kg gir formelen 78–98 kN under kabinen og 55–79 kN under motvekten (q = 0,4–0,5). Overslaget fra 2026-12-14 tilsvarer faktor 2 på 2 000 kg (ca. 39 kN).

| Last (1 000 kg, 1,0 m/s, linedrevet) | Spenn grunnlaget bruker | Kilde |
|---|---|---|
| Under bufferne under kabinen, sum | **80–120 kN** | K162 (formel), K163 (83), K164 (119) |
| Under bufferne under motvekten, sum | **55–100 kN** | K162 (formel 55–79), K163 (63), K164 (99) |
| Under hver føringsskinne, vertikalt (fangbrems) | **20–45 kN**, forutsatt at motvekten ikke har fangbrems (det er ikke rom under gruben). Med fangbrems på motvekten oppgir SCI 68 kN under motvektsskinnene | K163 (19–43), K164 (38 for kabinskinner over 0,63 m/s, 68 med fangbrems på motvekten) |
| Per skinnefeste på veggen, horisontalt | **ca. 2–3 kN** | K163 |
| I toppen, vegger og etasjeskille | **ca. 1–10 kN per punkt**, kroker 1 t | K163 (én kilde) |

- *Slutning (prosjektets tolkning):* lastene er statiske ekvivalenter for støt, slik standarden definerer dem. Kildene sier ikke hvilken lastfaktor som skal brukes. Det er ikke avgjort om bufferstøtet regnes som ulykkeslast eller variabel last. Det avgjøres i dimensjoneringen (revidert 2026-12-18). SCI skriver at reaksjonene ikke alle kan opptre samtidig («Reactions cannot all occur simultaneously»), men at det verste tilfellet er at kabin og motvekt stoppes samtidig av fangbrems eller buffere (K164). På den sikre siden kan bufferne under kabinen og motvekten regnes samtidig, ca. 220 kN med de øvre verdiene. Med to buffere under kabinen deles summen på to punkter.
- *Slutning:* overslaget var omtrent halvparten av det kildene viser. I størrelsesorden er 80–120 kN en femdel eller mindre av en dimensjonerende søylelast på ca. 620 kN (430–810 kN, `notat_soyler_dybde.md`), og også ca. 220 kN er godt under den. Heisen forventes derfor ikke å dimensjonere plata på 0,70 m under gruben (revidert 2026-12-18). Gjennomlokking under bufferfoten, punktlasten fra skinnefoten ved spranget nær B-7 og C-7 og vanntrykket mot bunnen av gruben kontrolleres i detaljen av gruben (K-306). Lastene virker nedover og endrer ikke oppdriften. ~~De endelige lastene kommer fra leverandøren, og RIB kontrollerer dem i detaljen av heisgruben (K-306).~~ De endelige lastene kommer fra leverandøren, og prosjektet kontrollerer plata med dem i detaljen av heisgruben (K-306, revidert 2026-12-18 etter S39). Det hindrer ikke resten av grunnlaget.
- *Begrensning:* tre kilder, der den ene ikke er lest ordrett, og ingen for heis med lav grube. Lastene for et bestemt produkt (masse av kabin og motvekt, antall buffere, fangbrems) kommer i tilbudet.

## Anbefaling

1. **Personheis med lav grube (ca. 0,45 m), 1 000 kg, kabin minst 1100 × 2100** (TEK17 § 12-3 første ledd bokstav a). Den får plass i heisrommet i E-16 med døra i nisje eller delvis i sjakta, og den endrer ikke det dypeste nivået i graveomfanget. Grunnlaget beholder 0,5 m (AN10). Det er litt på den sikre siden av 0,45 m. **Betinget (revidert 2026-12-18):** anbefalingen står bare hvis det kan dokumenteres at fritt sikkerhetsrom under kabinen ikke er mulig (TEK17 § 15-11 annet ledd). Det sterkeste grunnlaget er at Riksantikvaren avslår graving ned til vanlig grube. Kostnad, tidevann og grunnvann er etter prosjektets vurdering ikke nok (avsnittet «Research før tilbud»). 0,5 m i grunnlaget er bare forsvarlig hvis dispensasjonssøknaden viser gruben med vanlig dybde og lar Riksantikvaren ta stilling til den. Et hinder prosjektet selv ber om, står svakt.
2. **Vanlig grube frarådes, men er reserven** (revidert 2026-12-18): reserven er ca. 1,1–1,2 m. Den gir graving og støp ca. 1,1–1,2 m under middel høyvann og mer graving i masser som Riksantikvaren skal vurdere. Blir lav grube ikke godtatt, er vanlig grube løsningen, og konsekvensene står i avsnittet «Hva grubedybden betyr for kjelleren».
3. **Plattformheis er ikke tillatt** (revidert 2026-12-14). Bygget har mer enn tre etasjer når kjelleren regnes med.

Byggherren velger mellom lav og vanlig grube. Til valget er tatt, bygger grunnlaget på anbefaling 1. Byggherren tar også stilling til (2026-12-18, revidert etter kontroll samme dag, A12 i `avklaringer.md`):

- om dispensasjonssøknaden til Riksantikvaren skal vise gruben med vanlig dybde (ca. 1,1–1,2 m) og la Riksantikvaren ta stilling til den. Prosjektet anbefaler det. Alternativet er å spørre om gravingen der kan begrenses, men da blir hinderet selvskapt og står svakt som begrunnelse for at sikkerhetsrommet «ikke er mulig».
- om det bør tas et prøvehull ved heisgruben i gravingen som nå skal gjøres. Forslaget som er sendt Riksantikvaren (S40), dekker ikke dybden der.
- om vilkåret skal tas opp med kommunen før eller i søknaden om igangsetting, og om DiBK skal få et generelt tolkningsspørsmål før tilbudsforespørselen.
- om heisen skal være brannheis eller evakueringsheis, og om sjakta skal ha sprinkler. Det avklares med brannrådgiveren før tilbudsforespørselen.

## Tilbudsforespørselen til heisleverandører (2026-12-18)

Erstatter «Spørsmål som må besvares» fra 2026-12-14. De tre spørsmålene der er besvart så langt åpne kilder rekker (avsnittet «Research før tilbud» og «Laster fra heisen i gruben»). Det som står igjen, hører hjemme i tilbudsforespørselen, i anbudsgrunnlaget. Spørsmålene til SAAHA og byggherren om kabinstørrelse og plattformheis er besvart av TEK17.

Forutsetninger forespørselen gir: personheis, linedrevet, 1 000 kg, kabin 1100 × 2100, 1,0 m/s, heisrommet i E-16 (ca. 2,45 × 2,38 m innvendig), stoppene etter anbudsgrunnlaget, grube i et vanntett kar med innvendig bunn ca. +1,25 (lav grube) eller ca. +0,60 til +0,50 (vanlig grube, 1,1–1,2 m).

**Grube og sikkerhetsrom**

1. Pris og tegning for to alternativer: vanlig grube etter EN 81-20 og lav grube etter EN 81-21, med grubehøyde, høyde over øverste stopp og sjaktmål. Døra i nisje eller delvis i sjakta.
2. For lav grube: hvilken utgave av EN 81-21 løsningen følger, EU-typeprøvingssertifikat og teknisk kontrollorgan, og hvilke tiltak som erstatter sikkerhetsrommet i gruben og over kabinen.
3. For lav grube: om leverandøren har levert lav grube i Norge, og hvilken dokumentasjon kontrollorganet da krevde (revidert 2026-12-18).
4. Om lav grube må kombineres med redusert høyde i toppen, og hvilke begrensninger det gir.

**Laster**

5. Lastene på bunnen av gruben i kN etter gjeldende utgave av EN 81-20: bufferne under kabinen og under motvekten, som sum og per buffer, med antall buffere og plassering. Massen av tom kabin (P), balansefaktoren (q) og massen av motvekten.
6. Lastene under hver føringsskinne når fangbremsen griper, og hvilken fangbrems som er lagt til grunn. Forutsetning: motvekten har ikke fangbrems, fordi det ikke er rom under gruben.
7. Horisontale laster per skinnefeste, avstanden mellom festene, og lastene i toppen på vegger og etasjeskille (maskinbærer, kroker for løft).
8. For lav grube: stoppere eller støtter i gruben og lastene fra dem.

**Vann og grensesnitt mot karet**

9. Bekreftelse på at en tett grube uten sluk og uten pumpesump er godtatt, med pumpekummen utenfor sjakta og tømming med bærbar pumpe. Krav til tørrhet ved montasjen. Forbehold: brannheis er ikke avklart (punkt 12).
10. Hvordan skinner og buffere festes i bunnen og veggene (innstøpte eller borrede fester, største borredybde), så tettheten i karet ikke brytes.
11. *Krav (revidert 2026-12-18):* vannføler i gruben som parkerer heisen. Leverandøren oppgir hvilken tetthetsklasse utstyret i gruben har.
12. Hva det endrer hvis heisen skal være brannheis eller evakueringsheis, eller sjakta skal ha sprinkler. Det avklarer brannrådgiveren før forespørselen.

## Trappegangen mot nordøst (2026-12-19, revidert 2026-12-20 etter kontrollen)

Spørsmålet er hvordan trapperommet mot nordøst fundamenteres, og hvordan det skjøtes til karet. Det står i landkaret utenfor natursteinsmuren, i hjørnet mot Fjordgata 28 og Nidelva. Geometrien er bekreftet av byggherren (S43). Gulvet ligger på +1,70 fra kjellerdøra (v 24,12) til toppen av den nedre trappa (v 27,44). Platået (v 27,44–29,40) og inngangsrommet ligger på +3,0. Under platået og trappa skal det ikke være hulrom. Karet er tett til +3,20 med flomskott eller flomdør mot inngangsrommet (S44). Beregningen står i `scripts/kjeller_trappegang.py`, med inndata i `beregninger/trappegang.json` og resultatet i `beregninger/trappegang_resultat.json`. Tallene gjelder terreng +0,3 under rommet, leira 2–5 MPa og fyllet til −0,5, −1,5 eller −3,0, som i setningene for karet (`notat_baereevne.md`).

**Revidert 2026-12-20 etter kontrollen:**
- Fugen er dimensjonert med Eurokode-last (ψ2) uten vektgrense, med kryp, svinn og glidning med. Valgt fugesystem er klemt Omega-profil i stedet for innstøpt fugebånd.
- Stagene er regnet som limanker etter NS-EN 1992-4 med ETA.
- Oppdriften er regnet ved +3,35, som karet.
- Kriteriet 1/500 er omtalt som skadekriterium.
- Gulv på +1,75 er regnet som følsomhet.

### Løsningen

Trapperommet er en lett kasse i karet, med bevegelsesfuge mot karet ved v 24,12 (AN54, AN96).

- **Oppbygging nedenfra:**
  - plata i landkaret (overkant ca. +0,6)
  - ca. 0,8 m XPS 500 med betongkant 0,15 m rundt
  - karplate 0,30 m, med underkant +1,40 og gulv +1,70, fortykket til 0,50 m i 1,0 m langs fugen
  - vegger 250 mm i vest, nord og øst, vanntette til +3,20, med pilastre 0,5 × 0,5 m ved fugen
  - platået som dekke 0,20 m på XPS, og den nedre trappa støpt på XPS
- **Last:** kassen veier 792 kN, 24,9 kPa over u 11,84–17,60, v 24,12–29,65 (31,9 m²). Det er ca. 25 kPa mot 41–50 kPa med betong under platået og under karplata.
- **Fugen:** Sika Waterbar Omega Clamped Type OKB 41 (fiberarmert elastomer, klemt i vippeflens, utskiftbar) i plata og i vest- og østveggen opp til +3,35.
  - Profilen monteres når kassen og utvidelsen er støpt, med 25 mm forhåndsforskyvning: flensen på kassens side settes 25 mm høyere (AN109).
  - Over +3,35 fortsetter fugen åpen med fugemasse til dekket. Toppen av veggene skilles fra dekket med en komprimerbar fuge på 30 mm.
- **Forankringen:** 12 gjengestenger M16 A4-70, limt 250 mm inn i vangene E og F (AN96). De går gjennom XPS-en og karplata i glidehylse, så de bare tar strekk.

### Fugen: bevegelse og kapasitet

**Pelene under nordenden (2026-12-20):** pelene under plata mot kanalen (`notat_fundamenter_kanal.md`, AN120) begynner ved v 28,2 og står under de nordligste 1,45 m av kassen. Uten dem holder ikke kanalkanten i snittet gjennom trapperommet (FS 1,12–1,13 med pelene fra v 29,65, utenfor kassen, middels leire, Eurokode-last, varianten «b3» i `kantsone_resultat.json`). Kassen er stiv og blir holdt mot setning der, så den roterer om pelesonen (AN125). Setningen fra kassens egen last blir 1,31 ganger så stor ved fugen, og pelene tar ca. 52 % av kassens last (ca. 410 kN). Rotasjonen åpner fugen. Den er regnet med `scripts/kjeller_trappegang.py` (`fuge.peler_under_nordenden`). Å sette hele kassen på peler gir et sprang på 40–170 mm (alternativ E), og å flytte pelene ut av kassen holder ikke kanten. Derfor er pelene under nordenden valgt, med større forhåndsforskyvning i fugen.

**Dimensjoneringsgrunnlaget (AN107):**
- Eurokode-last (ψ2), som er varig last i bruksgrensetilstanden for et tett kar.
- Hele spennet i leira.
- Ingen vektgrense i driften og ingen krav til byggefølge.
- Karet regnes ikke som at det følger trauet under kassen, som er øvre grense for spranget.

| Del av bevegelsen | Retning | Største verdi |
|---|---|---|
| Setningsforskjell, stiv kasse mot karet, med pelene under nordenden | vy (sprang på tvers av fugen) | 65 mm |
| Kryp i 0,8 m XPS under kassen (21 kPa, CC(2/1,5/50)180, K171, regnet 1,9 mm) | vy | 4 mm |
| Rotasjon av kassen mot karet, om pelene og ved +3,35 | vx (åpning) | ca. 41 mm |
| Svinn i kassen | vx | 2 mm (AN108) |
| Glidning av karet mot kanalen | vx (lukking) | 5 mm (AN108) |
| Langs fugen | vz | 0 |
| **Samlet, √(vx² + vy²)** | | **84 mm** |

**Kapasiteten:** OKB 41 tåler 65 mm samlet bevegelse ved 3,0 bar (K170). Vanntrykket her er ca. 0,19 bar ved +3,35, altså under en tidel av det databladet gjelder for.
- **Utnyttelsen** er 1,29 uten forhåndsforskyvning og uten byggefølge. Fugen holder da ikke.
- **Med kassen bygget et halvt år før hovedplata** er den 1,14 (74 mm).
- **Med forhåndsforskyvningen**, som er grunnlagets løsning, med 35 mm (AN109), går spranget i profilen fra +35 til ca. −34 mm. Samlet bevegelse blir høyst 60 mm, og utnyttelsen 0,92.
- **Det eneste som gjenstår for fugen:** leverandøren skal gi en skriftlig verdi for skjærforskyvning (vy) ved 0,2 bar, og godta forhåndsforskyvningen. Databladet skriver at verdiene gjelder «a typical situation». Forhåndsforskyvningen er nå nødvendig: uten den er utnyttelsen 1,29. Godtar ikke leverandøren den, må kassen bygges et halvt år før hovedplata og i tillegg få forhåndsforskyvning, eller pelene under nordenden byttes med en mykere overgang.

### Helningen av kassen (regnet etter den avsluttende kontrollen 2026-12-20, ikke kontrollert i egen runde)

Rotasjonen om pelene under nordenden (AN125) gjør at kassen heller mot karet. Helningen og den vannrette bevegelsen i toppen av veggene (+4,50, ca. 3,1 m over underkant karplata) er regnet med `scripts/kjeller_trappegang.py` (`fuge.helning_av_kassen`), fra den samme rotasjonen som gir åpningen i fugen:

| Leira | Helning, Eurokode-last | Vannrett i toppen | Helning, faktisk last | Vannrett i toppen |
|---|---|---|---|---|
| M 2 MPa | 1/55 | 56 mm | 1/67 | 47 mm |
| M 3,5 MPa | 1/95 | 33 mm | 1/114 | 27 mm |
| M 5 MPa | 1/133 | 23 mm | 1/159 | 19 mm |

Hva det betyr:
- **Gulvet og platået** heller opptil ca. 1,8 % mot karet, ca. 10 cm over kassens lengde med den bløteste leira. Det er mer enn et gulv tåler uten å rettes av. Gulvet i trapperommet legges derfor som et justerbart, oppforet gulv (se døra under), som også rettes opp i lengderetningen.
- **Trappa** får skjeve trinn når kassen heller. Med 1/55 blir høydeforskjellen langs trappa ca. 1/55 av lengden, ca. 3 cm over ca. 1,7 m i den nedre trappa. Opptrinnene må justeres når gulvet rettes av, eller trappa festes til et justerbart vederlag.
- **Fugen mot dekket** på toppen av veggene må ta både det loddrette spranget og en vannrett bevegelse på opptil ca. 60 mm. Den komprimerbare fugen økes fra 30 mm til minst 70 mm, med glidende avslutning mot dekket.
- **Den gamle veggen i akse G** må stå fri av kassen, med en åpning på minst ca. 60 mm i toppen.
- Dette er dimensjonering for verste tilfelle (M 2 MPa og Eurokode-last). Med målt M ≥ 3,5 MPa blir bevegelsen omtrent halvparten.

**Beslutningsregel (måling ved trapperommet):** trykksondering med poretrykksmåling og ødometerforsøk på prøver av leira under trapperommet gir stivheten M og konsolideringskoeffisienten cv (`notat_plassering_provehull.md`).
- Uten forhåndsforskyvning er bevegelsen 30–39 mm med M 5 MPa, 38–52 mm med M 3,5 MPa og 57–84 mm med M 2 MPa (ψ2, alle fylldybder). Med pelene under nordenden holder det innstøpte fugebåndet FM 500 eller FMS 500 HS (K173, ca. 48 mm ved 1,75 m vanntrykk, utnyttelse ≤ 0,8) ikke for noen av dem, og Omega-profilen beholdes uansett målt M (revidert 2026-12-20, før kunne FM 500 brukes med M ≥ 3,5 MPa).
- **Målingen** avgjør hvor mye forhåndsforskyvning profilen skal ha: omtrent halve det målte spranget.
- **cv** bestemmer hvor ofte gulvet ved døra må rettes av (se under).

### Oppdrift og forankring

**Kravet** er NS-EN 1997-1 UPL, 0,9 · G ≥ 1,0 · U (`inndata.json`, AN27). Kassen regnes ved samme vannstand som karet, +3,35 (Kartverkets øvre estimat, K129).

**Kreftene:** vannet trykker opp med U = 876 kN under XPS-en. Kassen veier 792 kN, så den dimensjonerende forankringskraften er 876 − 0,9 · 792 = 162 kN. Kassen løftes først når vannet står over ca. +3,09. Stagene har derfor bare strekk ved stormflo, og ingen vedvarende strekk.

**Hva den forankres i:** plata i landkaret og vangene E og F under fotavtrykket, 15,7 m³ betong. Neddykket gir det 0,9 · 15 · 15,7 = 212 kN (utnyttelse 0,77). Plata henger i vangene med den innborede armeringen den allerede har (AN86).

**Stagene etter NS-EN 1992-4** (limanker, ETA-17/0979 for fischer FIS EM Plus, K172). Betongen i vangene regnes som sprukket C20/25 (AN110), boringen som hammerboring i vannfylt hull (γinst 1,4) og γMc = 1,5 · 1,4 = 2,1. Kapasiteten per stag:

| Bruddform | Regning | NRd |
|---|---|---|
| Stål, A4-70 | 109,9 / 1,87 | 58,8 kN |
| Kombinert uttrekk og betongbrudd | ψ0sus 1,0 · τRk,cr 7,7 · π · 16 · 250 / 2,1 | **46,1 kN** |
| Betongkjegle | 7,7 · √20 · 250^1,5 / 2,1 | 64,8 kN |

- **Utnyttelse:** 12 stag gir 553 kN mot 162 kN (0,29), ca. 13,5 kN per stag.
- **Plasseringen:** 6 stag per vange gir en avstand på ca. 0,9 m (krav ≥ 3 hef = 0,75 m) og en kantavstand på 0,58 og 0,78 m (krav ≥ 1,5 hef = 0,38 m). Vange F er 0,5 m tykk (h/hef = 2,0), så det blir ikke splitting.
- **Detaljen:** stagene står i glidehylse gjennom XPS-en og karplata, med mutter og skive på en stålplate i en lomme i overkant av karplata. Når XPS-en kryper, glir karplata ned langs staget, så stagene ikke blir harde punkter. Mutteren etterstrammes ved kontroll. Gjengene i lommen beskyttes med fett og en kappe.
- **Som må måles:** kjerneprøver av vangene E og F under trapperommet skal vise minst C20/25 før stagene settes (AN110).

### Tidsforløpet og døra

Setningen i fyllet kommer straks. I leira kommer den over år (Terzaghi, leira drenert opp og ned, dreneringslengde 6,75 m, cv 1–10 m²/år, AN97). Spranget ved døra mellom kjelleren og trapperommet, regnet med Eurokode-last:

| | cv 1 m²/år | cv 3 m²/år | cv 10 m²/år |
|---|---|---|---|
| Etter at døra er montert (1 år) | 54 mm | 48 mm | 35 mm |
| Etter avretting etter 5 år | 43 mm | 29 mm | 12 mm |

Med faktisk lagerlast er tallene ca. 10 % lavere (49 og 38 mm med cv 1). Tallene er med pelene under nordenden (2026-12-20, før 44 og 35 mm).

**Følgen i bruk:** trapperommet synker sakte i forhold til kjelleren i mange år etter at bygget er ferdig.
- Med den bløteste leira og full lagerlast kan gulvet i trapperommet bli opptil ca. 5,5 cm lavere enn terskelen fra døra monteres og fram til ca. fem år etter. Etter det kommer opptil ca. 4,5 cm til, over flere tiår.
- Med middels fast eller fast leire er det ca. halvparten.

**Slik tas det opp:**
- **Døra** står i veggen til kjelleren og følger den, så den kiler seg ikke.
- **I gulvet ved døra** ligger klemflensen til Omega-profilen i en lomme under et gulvfugeprofil med glideplate. Platen er festet på karets side og glir på kassens side, og tåler det loddrette spranget.
- **Terskelen** har skrå overgang som tar ±20 mm, og skal oppfylle tilgjengelighetskravene til terskler i TEK17. Paragrafen er ikke lastet ned, så kravet er omtalt generelt.
- **Spranget ved døra** blir med den bløteste leira ca. 54 mm etter ett år (49 mm med faktisk last), og det tar terskelen (±20 mm) ikke. Med cv 1 m²/år brytes ±20 mm innen få måneder, og døra står i den enden av kassen som synker.
- **Gulvet i trapperommet ved døra** legges derfor som et justerbart, oppforet gulv (justerbare føtter eller kiler under gulvplater, justerbart minst ca. 60 mm), som rettes opp når spranget nærmer seg ca. 15 mm. Med middels eller fast leire skjer det sjeldnere. Målingen av cv avgjør hvor ofte det må justeres.
- **Alternativ:** en rampe i trapperommet ved døra, dimensjonert for et sprang på ca. 55 mm, med helning som tilfredsstiller tilgjengelighetskravene. Den er ikke valgt, fordi den tar plass på platået.
- **Toppen av veggene** skilles fra dekket over med en komprimerbar fuge på minst ca. 70 mm, med glidende avslutning, så kassen ikke henger i dekket og kan flytte seg opptil ca. 60 mm vannrett (helningen over).

### Utvidelsen, grunntrykket og vangene

- **Utvidelsen i E–G** (en del av karet) holder seg rett. Regnet fleksibelt får den en krumning på 1/209 i verste fall, mot 1/4 790 uten trapperommet. Avviket på 25 mm gir ca. 5 kPa ekstra kontakttrykk og et moment på ca. 20 kNm/m, mot et rissmoment på ca. 310 kNm/m (utnyttelse 0,07). Den følger derfor karet, og bevegelsen tas i fugen.
- **Grunntrykket** under kassen er 108 kPa i bruddgrense. Utnyttelsen for «Fyll, svak» er 0,82 med bare plata rundt og 0,49 med egenvekten rundt (`trappegang_resultat.json`, `grunntrykk`).
- **Vangene E og F** stikker opp i renseskiktet i utvidelsen i E–G (topp +0,98–1,35 mot bunnen +0,85). De pigges ned til +0,75, 1,1–1,5 m³ (IFC ±0,1 m), så de ikke er harde punkter under karet og ikke binder utvidelsen og trapperommet sammen over fugen. Under trapperommet blir de stående og bærer kassen og stagene.

### Gulv på +1,75 (følsomhet, AN111)

Alternativet til ballastveggene er å gjøre hovedplata i karet ca. 5 cm tykkere, så gulvet i kjelleren kommer på ca. +1,75. Gulvet i trapperommet må da også ligge på +1,75 ved døra. Kassen tar det med 5 cm mer XPS under karplata (23,0 i stedet for 21,6 m³), uten påstøp.
- Vekten blir 790 kN i stedet for 792 kN, fordi veggene blir 5 cm lavere.
- Oppdriften blir 1,05 i stedet for 1,06.
- Den nedre trappa får 7 opptrinn à 179 mm i stedet for 186 mm, altså slakere.
- Vanntrykket ved fugen blir 5 cm lavere.
- Bevegelsen i fugen og lasten på plata i landkaret endres ikke.

Grunnlaget har +1,70.

### Lasten på plata i landkaret og stabiliteten mot kanalen

- **Lasten:** trapperommet gir **792 kN** på plata i landkaret, **24,9 kPa** egenvekt, jevnt fordelt over **u 11,84–17,60, v 24,12–29,65** (31,9 m²). Det er 21,2 kPa mer enn det som er smurt ut over landkaret (3,7 kPa). Nyttelasten er som i landkaret. Lastkjeden har posten med 792 kN i landkaret, og `fundamenter_kanal.json` holder den utenfor utsmøringen over vangene og regner den lokalt her.
- **Stabiliteten** i et snitt gjennom trapperommet, med trapperommet som en uendelig lang stripe (2D, på den sikre siden): middels leire i drift gir FS 1,39 uten og 1,30 med trapperommet. Med Eurokode-last er det 1,16 og 1,10. Med fast leire er glideflatene under karet 1,98 og 1,88, og den laveste er den lille glideflaten i slammet ved kanalkanten (1,16 for begge), som er et modellartefakt (`notat_fundamenter_kanal.md`). Bløt leire gir under 1 i begge tilfellene, som ellers i grunnlaget (`trappegang_resultat.json`, `stabilitet_gjennom_trapperommet`). Begge er under 1,4. Kanalkanten i dette snittet er løst med pelene under plata de siste 4 m (FS 1,64–1,95 med Eurokode-last, `notat_fundamenter_kanal.md`). De dype glideflatene fra muren hører til den globale stabiliteten, som trykksonderingen avgjør (revidert 2026-12-20 med lastkjeden, før 1,37 og 1,29).

### Alternativer og valg

Alternativene er regnet i rekkefølgen byggherren bestemte. Tallene er med Eurokode-last, og oppdriften ved +3,35 for kassen alene.

| Alternativ | Last på grunnen | Oppdrift (krav ≥ 1,0) | Setningsforskjell eller bevegelse | Konsekvens |
|---|---|---|---|---|
| 0 Betong under platået og trappa, støpt sammen med karet | 1 583 kN | 1,52 | vinkelendring 1/72–1/271 | Karet risser ved overgangen. Et tett kar tåler langt mindre enn 1/500, som allerede er et skadekriterium for vanlige bygg (AN95). |
| B XPS under platået og trappa, støpt sammen | 1 307 kN | 1,19 | 1/87–1/328 | Samme som 0 |
| B med tynneste karplate (0,35 m) | 1 307 kN | 1,00 | som B | Utstøpingen fyller det plata mister, så lasten blir den samme |
| A Bevegelsesfuge, betong under platået | 1 583 kN | 1,52 | 98 mm | Ingen fuge i K168–K174 tåler det |
| A+B Bevegelsesfuge, XPS under platået | 1 307 kN | 1,19 | 83 mm | Ingen fuge i K168–K174 tåler det |
| **A+B lettest (valgt)** | **792 kN** | **1,06 med forankringen** | **84 mm (60 mm med forhåndsforskyvning 35 mm)** | Holder med Omega-profilen. Krever stag, XPS-kassen, justerbart gulv ved døra og en vannrett glidefuge mot dekket. |
| C Utenfor karet, flomdør mot kjelleren | 1 116 kN | – | 4–70 mm ved døra | Trapperommet fylles med vann ved høyvann, og flomdøra mot kjelleren må stenges. Endrer arkitektens plan, og spranget ved døra blir like stort. |
| D Forbelastning | – | – | 90 % av setningen i leira tar 4–39 år | For lang tid til å vente på |
| E Peler | – | – | 40–170 mm | Kassen står stille mens karet setter seg, så spranget blir større enn uten peler. Dyrt. Tallet gjelder til leira er målt. |

**Alternativene som avgjøres når M er målt** (pelene ved kanalkanten står under nordenden av kassen, og dagens løsning er dimensjonering for verste tilfelle):
- **(a) Kassen fri fra pelene:** et mykt sjikt eller en avbrutt plate over pelesonen under kassen (v 28,2–29,65), så pelene holder kanalkanten uten å gi kassen et hardt vederlag. Da faller rotasjonen bort (faktoren 1,31 på setningen ved fugen) og helningen over, og bevegelsen i fugen blir mindre. Varianten er ikke kjørt. Pelene må da ta plata uten lasten fra kassen der, og stabiliteten i snittet gjennom trapperommet må regnes for det.
- **(b) Lettfylling eller avlastning under plata i snittet gjennom trapperommet** i stedet for peler der. Lettfylling 2 m under de siste 4 m gir 1,42–1,95 i snitt A med de tre fylldybdene (`notat_fundamenter_kanal.md`), men krever ca. 139 m³ graving. Gjennom trapperommet er det ikke regnet.
- **(c) Hele kassen på peler sammen med karet,** med et fugesystem som tar ±90–100 mm. Spranget blir 40–170 mm (alternativ E) til leira er målt. Det tas av fugen bare hvis karet også står på peler.
- **Pelene flyttet ut av kassen** (fra v 29,65) holder ikke kanten: FS 1,29 i snitt A og 1,12–1,13 gjennom trapperommet (middels leire, Eurokode-last, varianten «b3» i `kantsone_resultat.json`).
- Dagens løsning (pelene under nordenden, forhåndsforskyvning 35 mm, justerbart gulv og glidefuge mot dekket) holder med den bløteste leira. Med målt M ≥ 3,5 MPa vurderes (a) på nytt.

**Fugesystemene:**

| Fugesystem | Kapasitet | Vurdering |
|---|---|---|
| PVC-bånd (Sika Waterbar) | høyst 15 mm skjær (K168) | Tåler ikke bevegelsen |
| Bevegelsesfuge med dybler (Haucon DFI, K21) | låser spranget | Kan ikke brukes |
| Innstøpt elastomerbånd FM 500 / FMS 500 HS | 50 mm ved 0 bar, ca. 48 mm her (K168, K173) | Holder ikke med pelene under nordenden av kassen, uansett målt M (30–84 mm uten forhåndsforskyvning). |
| Utvendig elastomerbånd AM 500 | 40 mm ved 0 bar (K168) | For lite |
| **Klemt Omega-profil Sika OKB 41 (valgt)** | 65 mm ved 3,0 bar (K170) | Holder med hele spennet i leira (utnyttelse 0,92 med forhåndsforskyvning 35 mm og pelene under nordenden). Utskiftbar. Krever vippeflens og erfaren montør. |
| Omega-profil fra Trelleborg (OS-360/100) | −100/+90 mm fugebredde med sikkerhetsfaktor 2,5 (K174) | Likeverdig alternativ for store bevegelser. Skjærkapasiteten er ikke tallfestet i brosjyren. |

**Hvorfor A+B lettest med klemt Omega-profil:**
- Det er den eneste varianten som holder med hele spennet i leira uten vektgrense, og den endrer ikke arkitektens plan.
- Det er vekten på grunnen som teller. En tynnere karplate hjelper ikke når utstøpingen under er betong. Det tyngste som er igjen i A+B, er utstøpingen og karplata. Utstøpingen kan bare byttes med XPS hvis kassen holdes nede på en annen måte. Det gjør plata i landkaret og vangene, som står der uansett.
- Omega-profilen er valgt fordi den tåler bevegelsen med forhåndsforskyvning og kan skiftes. Målt M avgjør bare hvor stor forhåndsforskyvningen skal være. FM-båndet holder ikke med pelene under nordenden.

### Forbehold

- Leira er ikke målt. Stivheten og cv avgjør om bevegelsen blir 30 eller 84 mm uten forhåndsforskyvning, og hvor ofte gulvet ved døra må rettes av. Trykksonderingen og ødometerforsøk ved trapperommet gir dem (`notat_plassering_provehull.md`).
- Kapasiteten til Omega-profilen er gitt for 3,0 bar og en «typical situation». Leverandøren skal bekrefte skjærforskyvningen ved 0,2 bar og forhåndsforskyvningen.
- Setningen er regnet fleksibelt med Boussinesq. Trapperommet er regnet som stiv kasse. Karet ved fugen er regnet uten at det følger trauet (AN98).
- Forskyvningen av karet ved glidning (5 mm) er antatt (AN108).
- Betongen i vangene er ikke målt (AN110).

## Grunnlag

Trappegangen: K168, K170–K174 (fugene, XPS og stagene), `beregninger/trappegang_resultat.json`, S43, S44. Heisen: K140 (TK Elevator EOX, sjaktmål og redusert grube), K141 (KONE MonoSpace 500), K143 (planleggingsguidene fra KONE), K142 (Cibes A5000), TEK17 § 12-3 og § 6-1 og plan- og bygningsloven § 31-4 (`bakgrunn/lovverk/`), K137 (Kristians mål av søylefundamentene), E-16 (heisen), `tegninger/graveplan_resultat.json`, `tegninger/tegninger_grunnlag.json`, AN10. ~~Standardene for heis (EN 81-20, EN 81-21 og EN 81-41) er ikke lest. Det notatet sier om dem, er leverandørenes egne opplysninger.~~

Revidert 2026-12-18 (research før tilbud): TEK17 § 15-10 og § 15-11 (K157) og heisforskriften § 4, § 28 og § 29 (K158), lest ordrett. EN 81-21:2009 i forhåndsvisning (K159) og EN 81-20:2014 i uoffisiell britisk kopi (K162), lest i utdrag. Irsk myndighets veiledning (K160), DiBKs foreldede veiledning til TEK10 (K161), lastene fra Kleemann, SCI og TK Elevator (K163–K165) og leverandørenes krav til gruben (K143, K166, K167). Ingen kjøpt utgave av standardene er lest, og heller ikke EN 81-20:2020, EN 81-21:2018 eller :2022, EN 81-41 eller EN 81-72.
