# A-01 Rigg og drift

Del av felles grunnlag for kjelleren, versjon 3 (2026-12-03, revidert etter review og S28). Kilde-ID-ene (K…) står i `../kilder.md`, antakelsene (AN…) i `../antakelser.md`, beregningene i `../beregninger/beregninger.md` og mengdene i `../mengder.md`. Gulvet er +1,70 (E-25). **B** er plate 0,70 m som såle (anbefalt), og **A** er ISY-løsningen (prosjekteringslederen) med plate 0,45 m og punktfundamenter. Valget av fundamentering er ikke tatt (B1). Koter i NN2000.

## Omfang

Grunnlag for kapittel 01 Rigg og drift, som mangler i ISY (B8). Kjelleren er en trang byggeplass under et bygg som skal stå, med tilkomst fra Fjordgata og 1. etasje.

## Løsning og krav

- **Tilkomst:**
  - Ny nedgang fra 1. etasje der kjøkkenet var (e-post 05.10 og 07.11). Den gamle trappa ved sikringsskapet flyttes før kjellerarbeidet starter (e-post 16.10).
  - En åpning i dekke eller fasade for maskiner og betongrør utveksles med stålbjelke på stempler (gulvåsen er fjernet og stemplet med 2x6, e-post 23.11, G-02).
- **Masser:**
  - Ca. 575 m³ løs masse (B) skal opp og ut, også dungen fra høsten 2026.
  - Elektrisk minidumper (lånt fra KMTE, e-post 08.11) og rampe, eller transportbånd rett i container (statusmøte 14, Søbstad).
  - Containere i Fjordgata med arbeidsvarsling og leie av gategrunn.
- **Betong:**
  - Stasjonær betongpumpe med rørledning på 30–50 m inn under dekket, 20–25 m³/t (AN31). Én pumpe holder for feltene (G-02). En bompumpe når ikke inn.
  - Billass à 7,5 m³ etter `../mengder.md` (A-01, «Betong levert»), med plan for stopp av biler i Fjordgata. Antallet endres ikke av at plata støpes i felt.
- **Rigg- og rekkefølgeplan** (stempler, seksjoner for understøping, tilkomståpning, trasé for pumpeledning og transportbånd, containerplass): rekkefølgen og stemplingen står i G-02. Arbeidstegningen K-600 lages etter den.
  - Stålglatting av 347 m² som kan gå inn i natten.
- **Framdrift etter tidevann:** arbeid i bunnen av gropa og støp i nippperioder. Gropa kan fylles ved springflo (beregninger § 3 og 5). Stormflovarsel følges.
- **Lensing (revidert 2026-12-20 etter kontrollen):** fast øvre rate 15 l/s, også for tømming av gropa etter flo. Gropa lenses først når peilerørene i fyllet utenfor veggene står under ca. +0,96, og grøftene og seksjonene ved murene bare når peilerøret utenfor den veggen står under ca. 0,0. Nivåene leses ikke på sjøen. Den lave heisgruben graves tørt som tennene og lenses bare for restvann. Spuntkassen er bare reserve. Fiberduk legges mot innsiden av murene parti for parti mens det graves. En grøft ved muren støpes før neste flo når bunnen av gropa, og gropa fylles fra kanalen før floa ved varslet oppstuving (pumpe fra kanalen i riggen). Dette og overvåkingen står i beregninger § 5 (G7 og G8). Lensevannet behandles som under.
- **Lensevann (G9, 2026-12-20):**
  - *Hvor det går:* til kanalen, gjennom en slange over muren med utløp i vannet ved kanalkanten og erosjonssikring rundt utløpet. Det går ikke på kommunalt nett.
  - *Hvorfor:* vannet er sjøvann og brakkvann som strømmer inn fra kanalen gjennom fyllet (AN160), og det tømmer seg selv tilbake samme vei når sjøen faller. Kommunens krav til påslipp på spillvanns- og fellesnettet setter klorid til 2 500 mg/l og konduktivitet til 500 mS/m, og sanitærreglementet nevner bygg- og anleggsvirksomhet blant dem kravene gjelder (K189, K190). Sjøvann ligger langt over begge. Avløpet fra bygget er dessuten en 125 mm stikkledning (`../notat_foringer.md`) med kapasitet 6,2 l/s.
  - *Mengder* (beregninger § 5, tallene i `../beregninger/grunnbrudd_nabo.json`, `c_lensevann`): 45–110 m³ per tømming av gropa, med 7–17 m³ porevann fra fyllet under bunnen. Det er ca. 6–11 tømminger i uka i snitt, mest i springflo, og til sammen ca. 1 500–12 600 m³ i de 6–10 ukene bunnen står åpen (AN161). Den lave heisgruben gir ca. 1 m³ per lensing pluss tilsig. *Bare ved reserven* (vanlig grube i spuntkasse) kommer ca. 20 m³ ved første tømming, ca. 18 m³ hver gang kassen er fylt over toppen (5–11 ganger i uka) og lekkasje på 0,1–2 l/s i 2–4 uker (ca. 100–5 000 m³) i tillegg. Raten er satt fast til høyst 15 l/s. Regnvann kommer ikke til, fordi gropa ligger under bygget.
  - *Rensing (revidert 2026-12-20 etter kontrollen):*
    - Sedimenteringen dimensjoneres for kull- og kokspartikler på 0,06 mm, fordi PAH sitter på dem (AN162, AN163). De synker ca. 4 ganger langsommere enn sand av samme størrelse.
    - Ved den faste raten på 15 l/s trengs ca. 26 m² overflate. Det gir to sedimenteringscontainere i serie, eller ett basseng, med til sammen minst ca. 27 m². Det er et idealt minimum uten tillegg for ujevn strømning. Lamellseparatoren (opsjonen under) dekker det tillegget hvis turbiditeten viser at det trengs. Ved 30 l/s måtte det vært ca. 52 m², og for grov silt (0,02 mm) ca. 55 m² ved 15 l/s.
    - Opplegget er pumpesump med fiberduk, deretter sedimenteringen, deretter filtersekk eller fiberdukfilter, og til slutt pH-justering.
    - Det finere slammet holdes igjen av filteret så langt det går, og turbiditeten måles kontinuerlig på utløpet. Overskrides grensen kommunen setter, senkes raten til 10 l/s, eller det settes inn en lamellseparator (opsjon). Flokkulering er ikke valgt, fordi det gir kjemikalier i kanalen og krever egen godkjenning.
    - *pH:* vann som har vært i kontakt med fersk betong (renseskiktet, gruben og plata) får pH ca. 11–12. pH måles kontinuerlig på utløpet fra første støp av renseskiktet til ca. to uker etter siste støp som lensevannet berører. Vannet nøytraliseres med CO₂-dosering til den grensen kommunen setter. CO₂ er valgt framfor syre fordi overdosering ikke gir lav pH.
  - *Hva miljøprøvene avgjør:* om massene er forurenset, og dermed hva tiltaksplanen må omfatte, og om vannet trenger mer enn sedimentering og filter. Prøvene av massene analyseres for PAH, olje og tungmetaller. I tillegg tas to vannprøver fra prøvehullet ved flo (suspendert stoff, turbiditet, PAH, olje, tungmetaller, pH, klorid). Er det løst PAH eller olje over det kommunen godtar, settes det inn en egen renseenhet etter sedimenteringen (oljeutskiller og aktivt kull, AN163).
  - *Tillatelse og hvem som søker:* lensevannet tas inn i tiltaksplanen for forurenset grunn, som rammetillatelsen krever før igangsetting, og som Klima- og miljøenheten i kommunen godkjenner (K155). Tiltakshaveren søker, og miljørådgiveren som lager tiltaksplanen, skriver delen om lensevannet. Kommunen avgjør om utslippet til kanalen kan godkjennes i tiltaksplanen eller krever egen tillatelse. Søknaden sendes ikke nå.
  - *Det søknaden om utslipp av lensevann må inneholde:*
    1. Tiltakshaver, eiendom, kontaktperson og ansvarlig utførende for grunnarbeidene.
    2. Tiltaket og tidsrommet: graving av kjelleren, lensing etter flo i de 6–10 ukene bunnen står åpen, og ved reserven lensing av spuntkassen rundt heisgruben i 2–4 uker.
    3. Mengder og rater: per tømming, per uke, samlet og høyeste rate, med henvisning til beregningen.
    4. Hvor vannet kommer fra: sjøvann og brakkvann fra kanalen gjennom fyllet, med klorid og konduktivitet målt.
    5. Massene: resultatene av miljøprøvene og tilstandsklassene.
    6. Vannprøvene fra prøvehullet: suspendert stoff, turbiditet, PAH, olje, tungmetaller, pH og klorid.
    7. Rensingen: sumpen, sedimenteringen (areal og fast rate), filteret, pH-justeringen og eventuelt renseenheten, med dimensjoneringen.
    8. Utslippspunktet på kart og i snitt, resipienten (kanalen) og erosjonssikringen.
    9. Kontrollen: kontinuerlig turbiditet og pH på utløpet, vannmåler, prøvetaking (hyppighet og parametre), og de grenseverdiene kommunen setter.
    10. Beredskap: stans ved overskridelse eller uhell, varsling av kommunen og logg over avvik.
    11. Slammet fra sedimenteringen: leveres som massene, etter miljøprøvene, til godkjent mottak.
- **Vinter:** tiltak hvis det støpes etter oktober. Karet må kobles til bygget, eller flomåpningene være på plass, før stormflosesongen.
- **Kontroll:**
  - utførelsesklasse 3 for armering (ISY)
  - uavhengig kontroll
  - tetthetskontroll av karet før det belastes
  - rissregistrering etter herding og ved springflo, og injisering av gjennomgående riss (P-01)
  - setnings- og vibrasjonsmåling hos naboene (Fjordgata 28 og 32)
  - kontrollpunktene i kontrollplanen for geoteknikk, avsnitt 3.3 (KG19 har pH og turbiditet)
- **Stopp ved funn:** arbeidet stoppes ved funn, slik det er gjort i høst (K103). Hvem som bærer risikoen for stopp og ukjente masser, er et kontraktsspørsmål og ligger utenfor grunnlaget (S23).
