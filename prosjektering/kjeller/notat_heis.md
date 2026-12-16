# Heistype og heisgrube

Notat 2026-12-14. Spørsmålet er hvilken heistype og grubedybde grunnlaget skal bygge på (tidligere D11, AN10), og hva valget betyr for graving, oppdrift og plata. Det er ingen leverandør for heisen. Tallene for heisene er hentet fra leverandørenes egne datablad (K140–K142). De er eksempler på hva som finnes, og ikke et valg av leverandør. Byggherren velger heistype. Kravene i TEK17 er lest ordrett (revidert 2026-12-14), og de avgjør kabinstørrelsen og utelukker plattformheis.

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
- *Faktum:* lav grube er en løsning for nye heiser i eksisterende bygg der det er lite plass, og leverandøren oppgir EN 81-21 for den. Fjordgata 30 er et eksisterende bygg. Om lav grube kan brukes her, må leverandøren bekrefte (spørsmål 1 under).

## Hva grubedybden betyr for kjelleren

| | Vanlig grube (1,0 m) | Lav grube (0,45 m) | Grunnlaget i dag (AN10, 0,5 m) | Plattformheis (0,05 m, ikke tillatt) |
|---|---|---|---|---|
| Innvendig bunn i gruben | +0,70 | +1,25 | +1,20 | +1,65 |
| Bunn av utgravingen | −0,15 (−0,20 med 1,05 m) | +0,40 | +0,35 | +0,80, i praksis bunnen av gropa (+0,85) |
| Graving under bunnen av gropa | 1,00 m, ca. 6,5 m³ | 0,45 m, ca. 2,9 m³ | 0,50 m, ca. 3,2 m³ | ingen |
| Mot middel høyvann (+0,86) | ca. 1,0 m under | ca. 0,5 m under, som grøftene for tennene (+0,35) | som lav grube | over |

- *Resultat:* volumet er 2,7 × 2,4 m ganger dybden under bunnen av gropa (+0,85). Med A (plate 0,45 m) gir grunnlaget i dag bunn −0,10 og 7,8 m³ (`tegninger/graveplan_resultat.json`).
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
- *Slutning:* søylene står på kanten av gruben eller på veggene i den. Med lav grube er spranget i plata 0,45 m, og med vanlig grube 1,0 m. Detaljen tegnes på K-306, og RIB kontrollerer den.
- *Faktum:* to av tennene mot glidning (senter v 9,95 og 11,80) går under gruben (`tegninger/tegninger_grunnlag.json`, `tenner`).
- *Slutning:* med lav grube ligger bunnen av gruben (+0,40) omtrent der bunnen av tennene ligger (+0,35). Gruben virker da selv som en tann på det stykket. Med vanlig grube går gruben 0,55 m under tennene. Tennene blir ikke svakere av noen av løsningene.

## Laster fra heisen i gruben

- *Faktum:* planleggingsguidene fra KONE for MonoSpace 500 (finsk og engelsk) og MonoSpace 4 DX, og brosjyren for EOX fra TK Elevator, oppgir grubehøyde og sjaktmål, men ingen laster i gruben (K141, K143). Ingen av kildene som ble funnet, oppgir lastene.
- *Faktum:* lastene fra buffere og fangbremser kommer i leverandørens tegninger for den bestilte heisen. Det står ikke i en kilde i grunnlaget, men det er det diskusjoner mellom konstruktører på nett beskriver. De er ikke brukt som kilde for tall.
- *Overslag (ikke kilde):* bufferen under kabinen må ta kabin og last med støt. Med kabin og last på ca. 1 000 kg hver og et tillegg på 100 % for støt blir det ca. 2 × 20 kN ≈ **40 kN** per buffer. Bufferen under motvekten får noe mindre. Lastene fra føringsskinnene på veggene er små, i størrelsesorden 1 kN.
- *Slutning:* noen titalls kN i gruben er lite mot en dimensjonerende søylelast på ca. 620 kN (430–810 kN, `notat_soyler_dybde.md`). Plata på 0,70 m blir ikke dimensjonert av heisen. De endelige lastene kommer fra leverandøren, og RIB kontrollerer dem i detaljen av heisgruben (K-306). Det hindrer ikke resten av grunnlaget.

## Anbefaling

1. **Personheis med lav grube (ca. 0,45 m), 1 000 kg, kabin minst 1100 × 2100** (TEK17 § 12-3 første ledd bokstav a). Den får plass i heisrommet i E-16 med døra i nisje eller delvis i sjakta, og den endrer ikke det dypeste nivået i graveomfanget. Grunnlaget beholder 0,5 m (AN10). Det er litt på den sikre siden av 0,45 m.
2. **Vanlig grube frarådes:** den gir graving og støp ca. 1 m under middel høyvann og mer graving i masser som Riksantikvaren skal vurdere.
3. **Plattformheis er ikke tillatt** (revidert 2026-12-14). Bygget har mer enn tre etasjer når kjelleren regnes med.

Byggherren velger mellom lav og vanlig grube. Til valget er tatt, bygger grunnlaget på anbefaling 1.

## Spørsmål som må besvares

Revidert 2026-12-14: hvert spørsmål sier hvorfor prosjektet ikke kan finne svaret selv. Spørsmålene til SAAHA og byggherren om kabinstørrelse og plattformheis er besvart av TEK17. Høyden over øverste stopp og sjaktmålene står i databladene (K140), og de bekreftes i tilbudet når en leverandør er valgt.

Til en heisleverandør (det er ingen leverandør ennå):

1. **Kan heis med lav grube (ca. 450 mm) brukes her, i et eksisterende bygg? Hvilke vilkår gjelder for sikkerhetsrommet i gruben og over kabinen?** Vilkårene står i EN 81-20 og EN 81-21, som ikke er fritt tilgjengelige. Om løsningen kan brukes, avhenger av produktet og leverandørens vurdering. Anbefalingen står på dette svaret.
2. **Hvilke laster fra heisen går på bunnen av gruben (buffere, støt) og på veggene og etasjeskillet (føringsskinner)?** Leverandørene publiserer dem ikke (K141, K143), og de avhenger av produktet. Overslaget er ca. 40 kN per buffer, og det hindrer ikke grunnlaget (avsnittet «Laster fra heisen i gruben»).
3. **Hvilke krav gjelder for tetthet og vann i gruben? Kreves det sluk eller pumpesump i gruben?** Innvendig bunn ligger på ca. +1,25, under høyeste astronomiske tidevann (+1,71). Kravene står i EN 81-20, som ikke er fritt tilgjengelig, og leverandøren har egne krav.

## Grunnlag

K140 (TK Elevator EOX, sjaktmål og redusert grube), K141 (KONE MonoSpace 500), K143 (planleggingsguidene fra KONE), K142 (Cibes A5000), TEK17 § 12-3 og § 6-1 og plan- og bygningsloven § 31-4 (`bakgrunn/lovverk/`), K137 (Kristians mål av søylefundamentene), E-16 (heisen), `tegninger/graveplan_resultat.json`, `tegninger/tegninger_grunnlag.json`, AN10. Standardene for heis (EN 81-20, EN 81-21 og EN 81-41) er ikke lest. Det notatet sier om dem, er leverandørenes egne opplysninger.
