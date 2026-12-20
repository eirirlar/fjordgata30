# Det prosjektet ikke vet om grunnen, og hvordan det finner svaret

Notat 2026-12-20. Byggherren har bestemt at prosjektet ikke leier inn geotekniker, men gjør arbeidet selv (S48 i `avklaringer.md`, som S39 for RIB). Der grunnlaget før sa at en geotekniker må bekrefte, tolke eller sette noe, står spørsmålet her: hva prosjektet lurer på, hvorfor det betyr noe, og hvordan svaret skaffes. Tallene står i notatene og antakelsene det vises til, ikke her.

Fire av spørsmålene trenger data fra grunnen. Det er målinger som krever utstyr og laboratorium, ikke rådgivning, og tolkningen gjør prosjektet selv. To trenger en omregningsfaktor, én trenger en metode prosjektet ikke har brukt før, én gjelder natursteinsmuren, og den siste er formell og byggherrens.

## Data fra grunnen

### 1. Hvor sterk er leira nedover, meter for meter?

- **Hva prosjektet lurer på:** den udrenerte skjærstyrken i leira fra underkant fyll og ned til ca. 25–30 m under terreng, som en profil og ikke som ett tall.
- **Hvorfor:** leirstyrken er antatt (AN74), og den laveste troverdige profilen er tilbakeregnet (AN194). Hele valget mellom veiene for global stabilitet avhenger av den (`notat_glidning.md`, «Alternativer og valg» og «Hva trykksonderingen låser», A13). Pelene ved kanten og under karet får bæreevnen og armeringskraften fra den samme profilen (`notat_fundamenter_kanal.md`, AN128, AN197).
- **Slik skaffes svaret:** trykksondering (CPTU) ved kanalkanten, ved muren og ved trapperommet, ned forbi pelespissen (`notat_fundamenter_kanal.md`, «Hva trykksonderingen og prøvehullene kan endre»). Sonderingen bestilles som en måling med rigg. Prosjektet regner profilen om til skjærstyrke selv (spørsmål 5) og velger den forsiktige karakteristiske verdien etter kravet i AN198.

### 2. Hvor går laggrensene?

- **Hva prosjektet lurer på:** hvor overkant leire ligger under fyllet, om lagene faller mot kanalen, og om det er berg eller fast grunn innen pelelengden.
- **Hvorfor:** fyllets underkant er et spenn, ikke et mål (AN74). Laggrensen styrer glideflatene, setningene og hvor friksjonen i pelene begynner. Står det berg eller fast grunn innen ca. 25 m, kan pelene bli spissbærende (`notat_fundamenter_kanal.md`, «Hva trykksonderingen og prøvehullene kan endre», og `notat_glidning.md`, «Hva trykksonderingen låser»).
- **Slik skaffes svaret:** CPTU-en gir laggrensen fyll/leire, og en totalsondering til berg eller fast grunn gir pelelengden. Begge er målinger med rigg. Plasseringen står i `notat_plassering_provehull.md`.

### 3. Er leira sprø eller kvikk?

- **Hva prosjektet lurer på:** om leira mister det meste av styrken når den røres om (høy sensitivitet, kvikkleire).
- **Hvorfor:** bygget ligger i et aktsomhetsområde for kvikkleireskred (F7). Er leira sprø, økes kravet til sikkerhet etter NVEs veileder (K169, AN92), områdestabiliteten må utredes før det graves eller peles (kontrollplanen for geoteknikk, KG1), og det er usikkert om pelene kan regnes som armering (spørsmål 7).
- **Slik skaffes svaret:** prøver tas opp i en prøveserie ved siden av sonderingen, og laboratoriet måler uforstyrret og omrørt styrke, vanninnhold og densitet. Sonderingen alene kan ikke vise det (`notat_plassering_provehull.md`). Prosjektet vurderer resultatet mot veilederen.

### 4. Hvor stiv er leira, og hvor fort setter den seg?

- **Hva prosjektet lurer på:** stivheten (M) og konsolideringskoeffisienten (cv) i leira, og om den er forbelastet.
- **Hvorfor:** stivheten styrer setningen av karet og ved søylene (AN72, `notat_baereevne.md`), setningen av trapperommet og bevegelsen i fugen mot karet (AN98, AN107, `notat_heis.md`), og om reserveløsningen for trapperommet kan brukes (AN141). Konsolideringskoeffisienten er bare et vanlig spenn (AN97).
- **Slik skaffes svaret:** ødometerforsøk i laboratoriet på prøvene fra spørsmål 3, og dissipasjonsforsøk med CPTU-en ved trapperommet. Prosjektet regner setningene på nytt med de målte verdiene.

## To omregningsfaktorer

### 5. Fra spissmotstand til skjærstyrke (konusfaktoren)

- **Hva prosjektet lurer på:** hvilken konusfaktor (Nkt) som gjelder for denne leira, altså hvordan sonderingens spissmotstand regnes om til skjærstyrke.
- **Hvorfor:** grensene for leirstyrken gjelder skjærstyrke regnet om med en kalibrert faktor (AN196, AN198). En for høy faktor gir for lav styrke, og omvendt.
- **Slik skaffes svaret:** målt, ved å kalibrere mot treaksforsøk på uforstyrrede prøver fra prøveserien, eller hentet fra publiserte norske anbefalinger og valgt forsiktig. Ingen slike anbefalinger er lastet ned til prosjektet, og ingen er navngitt i grunnlaget. De må skaffes før faktoren velges.

### 6. Hvor mye svakere er leira langs dype glideflater?

- **Hva prosjektet lurer på:** forholdet mellom styrken leira har i retningen sonderingen måler (aktiv), og styrken langs den flate og den stigende delen av en dyp glideflate (direkte og passiv skjær).
- **Hvorfor:** grunnlaget bruker anslåtte faktorer for begge, uten målinger (AN196). Alle grensene for leirstyrken i `notat_glidning.md` hviler på dem, og grensene endres tydelig hvis faktorene er andre.
- **Slik skaffes svaret:** målt med treaksforsøk og direkte skjær på prøvene, eller hentet fra publiserte norske anbefalinger og valgt forsiktig. Kildene er ikke lastet ned, som i spørsmål 5. Grensene regnes om med de valgte forholdene før de brukes (kontrollplanen for geoteknikk, KG1).

## Metoden

### 7. Virker pelene slik beregningen forutsetter?

- **Hva prosjektet lurer på:** beregningen sammenligner krefter. Den forutsetter full motstand i pelene når jorda har flyttet seg ca. 20 mm ved glideflaten (AN128–AN131, AN129). Den sier ikke om jorda flytter seg 20 mm og stopper der, om leira flyter mellom pelene, eller hvor mye muren, karet og fugen ved trapperommet flytter seg på veien (AN144, `notat_glidning.md`, «Hva 20 mm og 50 mm forskyvning betyr»).
- **Hvorfor:** armeringsvirkningen er det som får pelene ved kanten og kar på peler til å holde. Kontrollplanen for geoteknikk gjør den til et stoppunkt før pelingen (KG2).
- **Tre måter å løse det på selv:**
  - egen elementberegning med styrkereduksjon, prøvd mot et kjent regneeksempel før den brukes på kjelleren
  - pelene dimensjoneres for full flytelast fra jorda (leira som strømmer forbi pelen, AN128), uten antakelse om forskyvning. Det er på sikker side og gir trolig flere eller grovere peler.
  - en løsning som når kravet uten armeringsvirkning (`notat_glidning.md`, «Alternativer og valg»)
- **Prosjektets valg:** prosjektet regner det selv med elementberegning, og bruker flytelasten som kontroll. Grenseverdiene for overvåkingen av muren og karet (varsel, tiltak og hastighet) følger av den samme beregningen (KG2, KG16, AN185).

### 8. Hva tåler natursteinsmuren?

- **Hva prosjektet lurer på:** hvor mye forskyvning og rotasjon tørrmuren tåler før steiner løsner.
- **Hvorfor:** muren står i bruddlegemet for de dype glideflatene, og armeringsløsningen er ikke akseptabel hvis muren ikke tåler bevegelsen (KG2, AN129, `notat_glidning.md`, «Hva 20 mm og 50 mm forskyvning betyr»).
- **Slik skaffes svaret:** litteratur om tørrmurer (ikke skaffet), egen tilstandsregistrering av muren før arbeidet (helningen og nullpunktet, arbeidsbeskrivelsen for målinger og prøver, M12), og måling underveis med observasjonsmetoden (KG16). Elementberegningen i spørsmål 7 gir forventet bevegelse ved muren å sammenligne med.

## Den formelle rollen

### 9. Ansvarsrett for geoteknisk prosjektering, og uavhengig kontroll

- **Hva det gjelder:** rammetillatelsen forutsetter at geoteknikken belegges med ansvar (F7), og kontrollen skal være uavhengig av den som prosjekterer. Ansvarsretten kan ligge hos prosjektet hvis noen der fyller kravene. Kontrollen kan ikke være prosjektet.
- **Hvorfor det står her:** det er ikke et faglig spørsmål, og det løses ikke med data eller beregning. Det er byggherrens spørsmål.
- **Hvor det står:** `bakgrunn/2026-12-20_avklaringer_for_igangsetting.md` (P1 og K4) og `bakgrunn/2026-12-09_notat_uavhengig_kontroll.md`. Kontrollplanen for geoteknikk bruker rollene prosjekterende, utførende og uavhengig kontrollør (`bakgrunn/2026-12-09_kontrollplan_geoteknikk.md`).

## Oversikt

| Spørsmål | Hva som bestilles eller gjøres | Hva det låser |
|---|---|---|
| 1. Leirstyrken nedover | CPTU ved kanten, muren og trapperommet (bestilles). Tolkningen gjør prosjektet | Veien for global stabilitet (A13), pelene |
| 2. Laggrensene | CPTU og totalsondering (bestilles) | Glideflatene, setningene, pelelengden og om pelene kan stå på berg |
| 3. Sprø eller kvikk leire | Prøveserie og laboratorieforsøk (bestilles). Vurderingen gjør prosjektet | Kravet til sikkerhet, områdestabiliteten, om armeringen kan regnes med |
| 4. Stivhet og setningstid | Ødometerforsøk og dissipasjon (bestilles). Setningene regner prosjektet | Setningene, fugen ved trapperommet, reserveløsningen |
| 5. Konusfaktoren | Treaksforsøk (bestilles), eller publiserte anbefalinger (må skaffes) | Skjærstyrken fra sonderingen |
| 6. Svakere langs dype glideflater | Treaksforsøk og direkte skjær (bestilles), eller publiserte anbefalinger (må skaffes) | Grensene for leirstyrken |
| 7. Pelenes virkning | Egen elementberegning, prøvd mot kjent eksempel, med flytelast som kontroll | Pelene ved kanten, kar på peler, grensene for overvåkingen |
| 8. Natursteinsmuren | Litteratur, egen tilstandsregistrering, måling underveis | Om armeringsløsningen er akseptabel |
| 9. Ansvarsrett og kontroll | Byggherrens beslutning | Igangsettingen for kjelleren |
