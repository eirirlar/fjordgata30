# Klimagass: metode for beregning av klimagevinsten

**Kobling:** T220.08

Notatet beskriver hvordan klimagevinsten i mulighetsstudien for ombruk og fleksibilitet i Fjordgata 30 beregnes. Det er grunnlaget for kapittel 11 i studien (`../krav_og_disposisjon.md:370`). Beregningen gjøres i prosjektet med et eget script, med utslippsfaktorer fra `faktorer.csv`, nøkkeltall fra `referanse.md` og mengder fra `mengder.csv`. Resultatet skrives til `resultat.md`. Tallene står i de filene og gjentas ikke her, bortsett fra i regneeksemplene, som er merket.

Hovedresultatet bruker de anbefalte middelverdiene i `referanse.md`. Der et metodevalg står mellom en regel som gir mindre og en som gir større gevinst, er den som gir mindre gevinst valgt, og valget er sagt der det gjøres. Unntaket er fundamentene mot kanalen (4.2): i middels og høyt tilfelle går kravet om at scenarioene skal ha samme tekniske krav foran. Lavt tilfelle bruker regelen som gir minst gevinst. Hvert metodevalg har kilde. Valgene og alternativene som er valgt bort, står samlet i avsnitt 10.

Dato: 2026-12-20.

## Kilder og forkortelser

`DIBK:649 (s. 34)` betyr linje 649 i kildefilen, side 34 i originalen (PDF-side). Kildefilene under `kilder/` har originalens URL og hentedato i forsiden. NS 3720, NS-EN 15804 og NS-EN 15978 er betalte standarder og er ikke lest i fulltekst. Det notatet sier om innholdet i dem, er hentet fra DiBKs veileder, Standard Norges egen presentasjon og FutureBuilts sammenligning, som siterer NS 3720 ordrett.

| Kode | Fil | Hva |
|:---|:---|:---|
| DIBK | `kilder/metode_dibk_veileder_klimagassregnskap_2023.md` | DiBK: Veileder for utarbeidelse av klimagassregnskap (2023) |
| DIBK31 | `kilder/metode_dibk_veileder_klimagassregnskap_2023_s31.md` | Samme veileder, side 31 (kapp og svinn) |
| TEK | `kilder/metode_tek17_14-1_14-2_lovdata.md` | Byggteknisk forskrift § 14-1 og § 14-2, ordrett fra Lovdata |
| NS | `kilder/metode_ns3720_presentasjon_2018.md` | Standard Norge: presentasjon av NS 3720:2018 |
| NSG2 | `kilder/metode_ns3720_g2_veiledning_2025.md` | Standard Norge: NS 3720:2018/G2, lansering 2025 |
| FBS | `kilder/metode_futurebuilt_zero_sammenligning_ns3720.md` | FutureBuilt ZERO V3.1: sammenligning med NS 3720 |
| FBM | `kilder/metode_futurebuilt_zero_materialbruk_v3-1.md` | FutureBuilt ZERO V3.1: regneregler for materialbruk |
| FBK | `kilder/metode_futurebuilt_zero_bygg_v3-1_kriterier.md` | FutureBuilt ZERO-Bygg V3.1: kriterier |
| OKE | `kilder/eksempel_oslo_klimaetaten_rehabilitering.md` | Oslo kommune, Klimaetaten (2020): klimagassberegninger for bygg, kap. 6.2 |
| AVO | `kilder/metode_asplanviak_oslo_veileder_2021.md` | Asplan Viak for Oslo kommune (2021): veileder for klimakonsekvenser |
| AVI | `kilder/metode_asplanviak_innlandet_oppgradering_ombruk_2021.md` | Asplan Viak for Innlandet fylkeskommune (2021): oppgradering og ombruk |
| EKB | `kilder/metode_enova_klimagassberegninger_tiltak_2026.md` | Asplan Viak for Enova (2026): klimagassberegninger av tiltak støttet av Enova |
| EV | `kilder/metode_enova_vilkaar_mulighetsstudie.md` | Enova: vilkår for støtte til mulighetsstudie, ombruk og fleksibilitet |
| NOR | `kilder/metode_norden_lca_data_scenario_2024.md` | Nordisk ministerråd (2024): data og scenarier for livsløpsberegning av bygg |
| RA | `kilder/metode_riksantikvaren_sintef_publikumsrapport_2021.md` | Riksantikvaren (2021): Bevaring er mest bærekraftig |
| DFO | `kilder/metode_dfo_referansenivaer_2026.md` | Asplan Viak for DFØ (2026): referansenivåer |
| KA13 | `kilder/eksempel_ka13_findings_report.md` | Kristian Augusts gate 13, erfaringsrapport (2021) |
| KD | `../krav_og_disposisjon.md` | Krav fra Enova og løfter i søknaden, med disposisjon |
| SOK | `bakgrunn/stotte/enova_om/enova_soeknad_ombrukskartlegging.md` | Søknaden til Enova |
| FLEKS | `../fleksibilitet.md` | Fleksibilitet og arealtall |
| REF | `referanse.md` | Nøkkeltall for nybygg, riving, avfall, strøm, fjernvarme og biogent karbon |
| FF | `../avfall/franzefoss_uttrekk.md` | Avfall levert til Franzefoss |
| EK | `bakgrunn/enova/energikartlegging_v2/energikartlegging_v2.md` | Energikartleggingen (HRP, 06.07.2026) |
| BK23 | `bakgrunn/brann/2023-07-06_rammesoknad_kontor_brannkonsept.txt` | Brannkonsept for kontorprosjektet (HRP, 2023), med grunnflaten |
| STOKK | `../stokker.md` | Tømmeret i bygget, med 3.–5. etasje per etasje |

## Kort oppsummert

| Valg | Valgt | Avsnitt |
|:---|:---|:---|
| Standard og praksis | NS 3720:2018, med regnereglene i DiBKs veileder. FutureBuilt ZERO for ombruk, og Oslo-praksis for bevarte bygningsdeler | 3 |
| Verktøy og data | Eget script, mengde ganger utslippsfaktor per modul. Faktorer fra EPD-er, med generiske verdier og 25 % påslag der EPD mangler | 3 |
| Livsløpsmoduler | A1–A3, A4, A5 (kapp og svinn), B2 og B4 i begge scenarioer. C1–C4 for det som rives eller tas ut nå. Driftsenergi (B6) i en egen variant av resultatet. Modul D for seg | 4 |
| Beregningsperiode | 50 år, med 60 år som følsomhet | 4.3 |
| Bevart bygningsdel | Null produksjonsutslipp, men vedlikehold og utskifting (B2, B4) som i referansen | 5.1 |
| Ombruk | Produksjonsutslipp 80 % lavere enn for tilsvarende nytt produkt. Reell transportavstand, som er null for stokkene fra kjelleren fordi de ikke forlater tomten | 5.2 |
| Grunnarbeider på tomten | Fundamentene mot kanalen og pelene står også i referansen i middels og høyt tilfelle. Karet, tennene og ytterveggene mot muren står bare i rehabiliteringen. I lavt tilfelle står alt bare i rehabiliteringen | 4.2 |
| Ombruk hos andre | Bare unngått avfallsbehandling i vårt resultat. Unngått nyproduksjon hos mottakeren vises for seg | 5.3 |
| Biogent karbon | Ikke med i hovedresultatet. Karbonlageret i tømmeret vises som tilleggsopplysning | 6 |
| Referanse | Riving av bygget og nytt minilager med samme funksjon og bruttoareal (3 456 m², seks plan med krypkjelleren), bygget med nye materialer | 7 |
| 3.–5. etasje | Det skadde treverket skiftes med nytt. Hovedtilfellet er nedplukking og reetablering med ombruk av det uskadde; reparasjon på stedet vises ved siden av | 5.4 |
| Resultat | Samlet gevinst = rehabilitering fremfor riving og nybygg + ombruk. Fleksibilitet vises for seg, per m² areal som ikke må bygges | 7.3 |
| Visning | Materialer alene, og materialer pluss driftsenergi | 7.4 |
| Usikkerhet | Lav, middels (hovedresultat) og høy gevinst | 8 |

## 1. Hva Enova krever og hva søknaden lover

### 1.1 Krav fra Enova

- Studien «Skal inkludere beregning av klimagevinsten forbundet med tiltakene som utredes» (`KD:124–125`, `EV:162` (s. 3)).
- Sluttrapporten skal inneholde «Kopi av mulighetsstudien, inkludert dokumentasjon av beregnet klimagevinst» (`KD:179`, `EV:270` (s. 6)).
- Søknadene rangeres blant annet etter «Plan for prosjektgjennomføring og beregning av klimagevinst» og «Hvor mange av de tre temaene som omfattes av mulighetsstudien» (`EV:179–180` (s. 4)).
- De tre temaene i programmet er «1. bygge med mest mulig ombruk», «2. ombruke hele bygg, altså la eksisterende bygg stå og rehabilitere heller enn å bygge» og «3. bygge for fleksibilitet/flerbruk med den hensikt å redusere behov for nytt areal» (`KD:114–117`).

Vilkårene sier ikke hvilken metode, standard eller beregningsperiode som skal brukes. Ordene «metode», «NS 3720» og «beregningsperiode» finnes ikke i vilkårene (`EV`, søk i hele filen). Metoden velges derfor her.

### 1.2 Løfter i søknaden

Søknaden valgte alle tre temaene: «Å bygge med mest mulig ombruk», «Å ombruke hele bygg, eller rehabilitere ved å "la stå"» og «Å bygge for fleksibilitet/flerbruk med den hensikt å redusere behov for nye arealer» (`KD:232–235`, `SOK:26–28`). Om klimagassberegningen lover søknaden dette:

- **Referansescenario:** «Klimagevinsten i mulighetsstudien vil beregnes ved å sammenligne foreslåtte ombruksløsninger og fleksibilitetstiltak med et referansescenario basert på konvensjonell rivning, nyproduksjon av materialer og tradisjonell arealbruk.» (`KD:285–286`, `SOK:84`)
- **Faktorer og verktøy:** «Beregningene vil ta utgangspunkt i standardiserte utslippsfaktorer for produksjon, transport og avfallshåndtering av byggevarer, basert på EPD-er og anerkjente klimagassregnskapssystemer som One Click LCA eller tilsvarende verktøy.» (`KD:288–289`, `SOK:84`)
- **Ombruk:** «For bygningsdeler og materialer som identifiseres med ombrukspotensial, vil spart klimagassutslipp beregnes ut fra estimert vekt, volum og type materiale.» (`KD:291–292`, `SOK:86`)
- **Fleksibilitet:** «For tiltak knyttet til fleksibilitet og flerbruk, vil klimagevinst vurderes i form av unngått behov for nytt areal og reduserte fremtidige investeringer i nybygg.» (`KD:294–295`, `SOK:86`)
- **Resultatet:** «Resultatet vil inngå som del av sluttrapporten, og vil danne grunnlag for videre valg av løsninger med lavest mulig klimaavtrykk.» (`KD:297–298`, `SOK:88`)
- **Arbeidspakke 4:** «Beregning av klimagassbesparelser knyttet til foreslåtte ombrukstiltak og fleksible løsninger.» (`KD:275–277`). Studien skal også vurdere «klimagassreduksjoner knyttet til sirkulær materialbruk og arealeffektivisering» (`KD:258–259`).

Tabellen viser hvor løftene er besvart.

| Løfte | Besvart i |
|:---|:---|
| Referansescenario med konvensjonell rivning, nyproduksjon og tradisjonell arealbruk | 7.1–7.3 |
| Standardiserte utslippsfaktorer for produksjon, transport og avfall, fra EPD-er | 3.3, 4.5, 9 |
| One Click LCA eller tilsvarende verktøy | 3.2 |
| Ombruk regnet fra vekt, volum og materialtype | 5, 9 |
| Fleksibilitet regnet som unngått nytt areal | 7.3 |
| Resultat per tema og samlet | 7.4 |

## 2. Ord som brukes

- **Klimagassutslipp i CO2e:** utslipp av alle klimagasser regnet om til den mengden CO2 som gir samme oppvarming. Resultatet oppgis i tonn CO2-ekvivalenter (t CO2e), og per kvadratmeter i kg CO2e/m².
- **Livsløpsmoduler:** NS 3720 deler livsløpet til et bygg inn i moduler (`DIBK:103–105` (s. 9), `DIBK:156–171` (s. 10), `DIBK:202–227` (s. 11)):
  - **A1–A3** produksjon av byggevarene
  - **A4** transport av byggevarene til byggeplassen
  - **A5** byggeplassen, med blant annet kapp og svinn av materialer
  - **B1–B8** bruksfasen. Her brukes **B2** vedlikehold og **B4** utskifting. **B6** er energibruk i drift.
  - **C1–C4** slutten av livsløpet: riving, transport av riveavfallet, avfallsbehandling og avhending
  - **D** gevinster når materialer og energi går ut av systemet, som ombruk, materialgjenvinning og energiutnyttelse. Modulen er en tilleggsmodul og inngår ikke i et klimagassregnskap etter NS 3720 (`DIBK:167–171` (s. 10)).
- **EPD (miljødeklarasjon):** et tredjepartskontrollert dokument fra produsenten med utslippet for en byggevare per modul. NS 3720 har to nivåer for datakvalitet. En gyldig, tredjepartsverifisert EPD etter NS-EN 15804 for et konkret produkt er nivå 1. Bransje-EPD-er og alle andre data er nivå 2 (`NS:118–127` (s. 7)).
- **Biogent karbon:** karbon som trærne har tatt opp fra CO2 i lufta gjennom fotosyntesen og bundet i treet. Det frigjøres når treet brennes eller brytes ned (`DIBK:382–384` (s. 20)). Avsnitt 6 forklarer hvordan det regnes.
- **Referansescenario:** det som ville skjedd uten tiltakene, her riving og et nytt bygg med samme funksjon. **Referansebygg** er det nye bygget i referansescenarioet.
- **Funksjonell ekvivalent:** det to alternativer må ha felles for å kunne sammenlignes. Etter NS 3720 skal den minst omfatte bygningstype, tekniske og funksjonelle krav, totalt areal, bruksmønster og påkrevd levetid (`NS:88–93` (s. 5)). DiBK skriver at bygninger «må ha samme funksjon for at resultatene skal kunne sammenlignes» (`DIBK:97–99` (s. 9)).
- **Bruttoareal (BTA) og bruksareal (BRA):** nøkkeltallene for nybygg er oppgitt per m² BTA eller per m² bebygd areal (BYA) (`REF:13–17`). Beregningen bruker bruttoarealet til hele bygget, ut til ytterveggen og med krypkjelleren, både for tiltaket og for referansebygget (7.1), så arealbegrepene stemmer overens. Bruksarealet i søknaden er uten krypkjelleren, og energikartleggingen bruker bruksarealet etter ombyggingen (`FLEKS:136–144`, `EK:399`).

## 3. Standard, praksis og verktøy

### 3.1 NS 3720 og praksisen rundt den

Beregningen følger NS 3720:2018 «Metode for klimagassberegninger for bygninger». Standarden angir «en metode for å beregne klimagassutslipp knyttet til en bygning gjennom hele livsløpet, fra vugge til grav» og kan brukes for en hel bygning eller deler av den (`DIBK:91–94` (s. 9)). NS 3720 gir «i mindre grad faste systemgrenser og fremgangsmåter» og gir fleksibilitet til å avgrense systemgrensene etter formålet (`FBS:46`). Valgene i avsnitt 4–7 fyller dette rommet. Standard Norges presentasjon av veiledningen NS 3720:2018/G2 nevner «Evt. endringer i beregningsregler når NS 3720 revideres» (`NSG2:42` (s. 3)). Beregningen bruker 2018-utgaven.

Tre praksiser utfyller standarden der den er åpen:

1. **DiBKs veileder for klimagassregnskap** gir regnereglene for moduler, bygningsdeler, datakilder, biogent karbon, ombrukte byggevarer, transport, kapp og svinn og beregningsperiode (`DIBK`, `DIBK31`). Det er den norske praksisen for klimagassregnskap for bygg. Å bruke de samme reglene gjør at mengdene og faktorene kan brukes igjen i senere klimagassregnskap for bygget. Søknaden lover at resultatene skal brukes «som dokumentasjon i klimagassregnskap og bærekraftsrapportering» (`KD:331`).
2. **FutureBuilt ZERO** gir en regel for ombrukte materialer, som NS 3720 ikke omtaler: «Ombruk av tidligere brukte bygningsmaterialer omtales ikke av NS 3720» (`FBS:115`). Regelen er brukt i avsnitt 5.2.
3. **Oslo kommune og Asplan Viak** beskriver praksisen for rehabilitering mot riving og nybygg: bevarte bygningsdeler regnes med null utslipp (`OKE:81–83` (s. 98)), og rehabiliteringen sammenlignes med et nybyggscenario (`AVO:115–116` (s. 57)). Dette er brukt i avsnitt 5.1 og 7.

**Forskjeller fra Enovas egen konsulentrapport.** Rapporten om klimagassberegninger av tiltak støttet av Enova følger NS 3720 «i stor grad» med beregningsperiode 50 år (`EKB:175–177` (s. 13)), som her. Den tar med A1–A3, A4, A5, B2, B4 og C1–C4 for materialene, og i tillegg energibruk i drift (B6) (`EKB:162–165` (s. 12)). Den regner utskifting som desimaltall, så et produkt med 30 års levetid gir to tredjedeler av et nytt utslipp over 50 år (`EKB:177–183` (s. 13)). Metoden her avviker på tre punkter:

- C1–C4 regnes bare for det som rives eller tas ut nå, ikke for riving av byggene ved slutten av perioden (4.1).
- Driftsenergien vises i en egen variant av resultatet, ved siden av resultatet for materialer alene (4.4 og 7.4).
- Antall utskiftinger rundes opp til nærmeste hele tall, slik DiBK beskriver (`DIBK:658–664` (s. 34)).

### 3.2 Hvorfor et eget script med åpne EPD-data er «tilsvarende» verktøy

Søknaden lover beregninger «basert på EPD-er og anerkjente klimagassregnskapssystemer som One Click LCA eller tilsvarende verktøy» (`SOK:84`). Beregningen gjøres med et eget script i prosjektet og ikke i et kommersielt verktøy. Den regnes som tilsvarende av disse grunnene:

- **Samme regneoperasjon.** Etter DiBKs veileder framkommer utslippet for en byggevare «ved å multiplisere mengden av byggevaren med utslippsverdiene for alle livsløpsmodulene», og utslippet for bygget er summen av alle byggevarer, prosesser og tjenester (`DIBK:175–178` (s. 10)). Det er det scriptet gjør, modul for modul.
- **Verktøyet er ikke en del av metoden.** Oslo kommunes kartlegging nevner One Click LCA og ByggLCA som dedikerte verktøy, og skriver at klimagassberegninger for bygg «kan også utføres uten bruk av dedikerte verktøy (for eksempel ved bruk av regneark)» (`OKE:97–101` (s. 98)). Den anbefaler at krav er verktøynøytrale og stilles som krav om beregning etter NS 3720 (`OKE:103–106` (s. 98)).
- **Samme datagrunnlag.** DiBK godtar verdier fra EPD-er og egne beregninger for modulene A1–A3, A4, A5, B2 og B4, ved siden av verdier i anerkjente verktøy (`DIBK:502–547` (s. 28), tabell 6-2). Faktorene i `faktorer.csv` er hentet fra EPD-er med EPD-nummer, gyldighet, kildefil og URL per rad. Det er datakvalitet nivå 1 etter NS 3720 når EPD-en gjelder produktet (`NS:118–121` (s. 7)).
- **Andre bruker også ulike verktøy.** Enovas konsulentrapport brukte EPD-er, databasen Ecoinvent og verktøyet Reduzer (`EKB:185–190` (s. 13)).
- **Etterprøvbart.** Mengder, faktorer og script ligger i prosjektet, og hvert tall kan følges tilbake til kilden og regnes på nytt.

Det et kommersielt verktøy har og scriptet ikke har, er en innebygd database med generiske verdier. Der det mangler EPD, brukes generiske verdier med 25 % påslag, slik DiBK krever (`DIBK:351` (s. 20), `DIBK:486–488` (s. 28)). Påslaget brukes ikke når verdien kommer fra en EPD for byggevaren (`DIBK:494–495` (s. 28)).

### 3.3 Datakvalitet

- **Nye byggevarer:** EPD, helst produktspesifikk eller prosjektspesifikk, ellers bransje-EPD (`DIBK:559–561` (s. 29)). Det samme datakvalitetsnivået brukes i begge scenarioene der det er mulig, fordi NS 3720 sier at «Ved sammenligning er det viktig at samme nivå på datakvaliteten benyttes» (`NS:129` (s. 7)). Data bør ikke være eldre enn ti år (`NS:127` (s. 7)).
- **Referansebygget:** nøkkeltall per m² fra `REF` kapittel 1, ikke materialmengder. Asplan Viaks veileder for rehabilitering mot nybygg nevner normtall per m² for nybygget og nye tilførte materialer for det rehabiliterte bygget (`AVO:136–157` (s. 57–58)). At de to scenarioene regnes med ulikt detaljnivå, er en usikkerhet (avsnitt 8).

## 4. Systemgrenser

### 4.1 Livsløpsmoduler

| Modul | Med? | Hva og hvorfor | Kilde |
|:---|:---|:---|:---|
| A1–A3 | Ja | Produksjon av alle nye materialer, i begge scenarioer. For tre uten biogent opptak (avsnitt 6). | `DIBK:234` (s. 11), `DIBK:570` (s. 29) |
| A4 | Ja | Transport til byggeplass. EPD-verdi, eller forenklet 300 km i Norge og 50 km for betong. For ombrukte produkter brukes reell transportavstand. Ombrukte materialer som ikke forlater tomten, får ingen transport. | `DIBK:610–612` (s. 30), `FBM:192` |
| A5 | Ja, kapp og svinn | Kapp og svinn regnes som en andel av A1–A3 og A4 etter tabell 6-3. Øvrig byggeplassaktivitet holdes utenfor i begge scenarioer, som i DiBKs minimum. | `DIBK:236–247` (s. 11), `DIBK31:17–55` |
| B2, B4 | Ja, i begge scenarioer | Vedlikehold og utskifting innenfor 50 år. Gjelder både nye materialer og bevarte overflater og komponenter som må vedlikeholdes eller skiftes i perioden, som malt kledning, vinduer og tekking (5.1). Antall utskiftinger rundes opp til nærmeste hele tall. Ingen utskifting for varer som varer hele perioden. | `DIBK:248–253` (s. 11), `DIBK:658–664` (s. 34) |
| B6 | Egen variant | Energibruk i drift, regnet som differansen mellom bygget etter tiltakene og et nytt minilager (4.4). | `EKB:162–165` (s. 12), `AVO:52–55` (s. 17) |
| B1, B3, B5, B7, B8 | Nei | Ikke en del av DiBKs minimum og forutsatt like i begge scenarioer. | `DIBK:232–255` (s. 11) |
| C1–C4 for det som rives eller tas ut nå | Ja | Riving av det eksisterende bygget i referansen, og det som tas ut av bygget i rehabiliteringen. FutureBuilt ZERO tar med «energi brukt til riving/demontering, transport og avfallshåndtering av eksisterende» bygg. | `FBS:53` |
| C1–C4 ved slutten av perioden | Nei | Rivingen av det rehabiliterte bygget og av referansebygget om 50 år holdes utenfor i begge, som i klimagassregnskap etter byggteknisk forskrift. | `DIBK:255` (s. 11) |
| D | Nei, vises for seg | Energiutnyttelse av avfall, materialgjenvinning og ombruk hos andre. Resultatet i modul D skal etter NS 3720 rapporteres separat. | `DIBK:167–171` (s. 10), `FBS:120` |

Beregningen er statisk: et utslipp teller likt uansett når i perioden det skjer. NS 3720 bruker statisk beregning i hovedscenarioet, mens FutureBuilt ZERO vekter tidspunktet for utslippene (`FBS:48`).

### 4.2 Bygningsdeler

Beregningen tar med bygningsdelene 22–26 etter NS 3451:2022 (bæresystemer, yttervegger, innervegger, dekker og yttertak) og fundamentene 215 og 216, som klimagassregnskapet etter byggteknisk forskrift (`DIBK:59–79` (s. 5), `DIBK:325–326` (s. 13)). Produkter som til sammen utgjør under 5 vektprosent av en bygningsdel, kan utelates (`DIBK:327–329` (s. 13)).

To grupper holdes utenfor i begge scenarioer, fordi de er like i begge og ville gått mot hverandre:

- **Bodene**, 478 boder i lettvegger (`FLEKS:52`). Referansebygget skal ha det samme bodsystemet, og nøkkeltallene for nybygg i `REF` kapittel 1 gjelder lager- og industrihaller, ikke minilager med boder (`REF:15–16`).
- **Tekniske installasjoner**: ventilasjon, sprinkler, slokkeanlegg, el og heis. Et nytt minilager trenger de samme. KA13 holdt også tekniske installasjoner utenfor (`KA13:332` (s. 101)).

Den nye betongkjelleren tas med i rehabiliteringen med alle materialer. Asplan Viaks veileder sier at rehabiliteringen skal regnes med «Alle nye materialer som tilføres, inkludert evt. behov for ekstra fundamentering, hvis relevant» (`AVO:136–140` (s. 57)), og at nybygget skal ha en «Tomtespesifikk vurdering av materialbruk til fundamentering» (`AVO:159–160` (s. 58)).

**Fundamentene mot kanalen regnes også i referansen.** Nøkkeltallet for nybygg gjelder lagerhaller på vanlig grunn og har med vanlig fundamentering og gulv på grunn (`REF:15–16`). Det ganges med bruttoarealet i seks plan (7.1), så det har med mer gulv på grunn enn et nybygg med samme grunnflate ville hatt. I referansen legges derfor bare det til som går ut over vanlig fundamentering og som et nybygg på samme tomt også ville trengt: fundamentene mot kanalen (plate, kantbjelke og armering, støpt under vann) og stålrørspelene i leira mot kanalen. Bunnplata, renseskiktet, utstøpingen og XPS under plata erstatter gulv på grunn, som nøkkeltallet har med. Tennene mot glidning og ytterveggene mot muren følger av at muren bevares. Understøpingen av murene og stiverne følger også av at muren bevares, og innervegger, trapp, heisgrube og heissjakt har et nybygg i nøkkeltallet. Alt dette regnes bare i rehabiliteringen. Begrunnelsen per post står i `beregning_inndata.json` og i resultatet. Avgrensningen er vår vurdering. I lavt tilfelle regnes også fundamentene mot kanalen bare i rehabiliteringen, fordi lavt tilfelle skal være det minst gunstige (8). Å holde dem utenfor i begge gir samme gevinst i tonn som middels tilfelle, men en mindre referanse og dermed høyere prosent.

### 4.3 Beregningsperiode: 50 år

Kildene spriker. NS 3720:2018 bruker 60 år «hvis ikke annet oppgis» (`NS:94–96` (s. 5)), og Asplan Viaks veileder for rehabilitering mot nybygg bruker 60 år (`AVO:115–116` (s. 57)). DiBK krever 50 år for klimagassregnskapet og skriver at perioden brukes i de fleste europeiske land og i EUs rammeverk Level(s) (`DIBK:649–651` (s. 34)). DFØs referansenivåer bygger på 50 år (`DFO:62–63` (s. 2)), Enovas konsulentrapport bruker 50 år (`EKB:175–177` (s. 13)), og den nordiske gjennomgangen foreslår 50 år for alle bygningstyper (`NOR:211–213` (s. 11)).

Beregningen bruker **50 år**, av fire grunner:

1. Nøkkeltallene for nybygg som referansen bygger på, er regnet for 50 år (`REF:16`, `REF:27`).
2. Enovas egen konsulentrapport bruker 50 år.
3. Forskjellen mellom 50 og 60 år er liten for nybygg: under 1 % for DiBKs referansebygg for kontor (`REF:26`).
4. Faktorene kan brukes i et senere klimagassregnskap, som krever 50 år.

Riksantikvarens oppsummering sier at levetiden som regnes, er «En avgjørende faktor» i sammenligninger av rehabilitering og nybygg (`RA:361` (s. 15)). 60 år vises derfor som følsomhet (avsnitt 8). Norske EPD-er har normalt vært basert på 60 år (`DIBK:652–654` (s. 34)), så antall utskiftinger regnes ut på nytt for 50 år og leses ikke direkte av EPD-ens B4.

### 4.4 Driftsenergi (B6)

Enovas konsulentrapport tar med energibruk i drift (`EKB:162–165` (s. 12)). Asplan Viaks veileder skriver at en rehabilitering «kan i noen tilfeller gi en dårligere energistandard enn et nybygg», og at energibruk og materialbruk «bør derfor sees i sammenheng» (`AVO:52–55` (s. 17)). Asplan Viaks studie for Innlandet fant at driftsenergien var det største bidraget over 60 år for alle bygningskategoriene (`AVI:636–640` (s. 41)). Resultatet vises derfor på to måter: for materialer alene, og for materialer pluss driftsenergi (7.4). Resultatet for driftsenergi kan trekke begge veier.

**Bygget etter tiltakene.** Energikartleggingen regner bruksarealet etter ombyggingen til 3 113 m². Av det er 310 m² næring og kontor, fullt oppvarmet til 21 °C, og resten er minilager, delvis oppvarmet til ca. 10 °C (`EK:399–400`). Med tiltakspakke 1 (etterisolering, tetting, nye vinduer, porter og balansert ventilasjon med varmegjenvinning, `EK:1085–1086`) er netto energibehov 60,6 kWh/m² per år og netto levert energi 64,4 kWh/m² per år (`EK:1127–1131`). Tallene er normerte beregninger, ikke målt forbruk.

**Nytt minilager på forskriftsnivå.** Byggteknisk forskrift har energirammer i kWh per m² oppvarmet BRA per år, men ingen ramme for lager (`TEK:24–53`). Energikravene gjelder ikke for bygning eller del av bygning «som skal holde lav innetemperatur», dersom energibehovet holdes på et forsvarlig nivå (`TEK:16`). Det nye minilageret får derfor de samme sonene som i energikartleggingen:

- **Næring og kontor, 310 m²:** rammen for kontorbygning, 115 kWh/m² per år (`TEK:34–35`).
- **Minilager, resten av arealet:** i hovedresultatet bare varmtvann, vifter, belysning og teknisk utstyr, og ingen romoppvarming. Tallet, 47,0 kWh/m² per år, er summen av de fire postene i netto energibehov for hele bygget før tiltak (`EK:495–499`). Energikartleggingen og sluttrapporten til Enova gir ikke tallene for minilagersonen eller etter tiltak, så tallet er et anslag. Det er et lavt anslag for energibehovet i et nytt minilager med samme normerte bruk, valgt fordi det gir minst gevinst for rehabiliteringen. I høyt tilfelle settes energibruken i det nye bygget lik bygget etter tiltakene, slik at driftsenergien ikke endrer resultatet. Rammen for lett industri og verksteder, 140 kWh/m² (`TEK:52–53`), brukes ikke for minilagersonen: kravene gjelder ikke for lav innetemperatur, og rammen ville gitt det nye bygget høyere energibruk enn bygget etter tiltakene.

**Fra energibehov til utslipp.** Netto energibehov i det nye bygget regnes om til levert energi med samme forhold som for bygget etter tiltakene (64,4 / 60,6), fordi begge forutsettes å ha samme energiforsyning. Utslippsforskjellen er

ΔB6 (kg CO2e) = (levert energi etter tiltak − levert energi nybygg) (kWh/m² per år) × 3 113 m² × 50 år × f (kg CO2e/kWh)

Arealet er det samme i begge scenarioene, bruksarealet etter ombyggingen som energitallene gjelder for (`EK:399`). Det er ikke bruttoarealet i 7.1: energitallene er per m² av dette bruksarealet, så forskjellen i energi regnes på det. Det regnes for to energiforsyninger:

- **Strøm** for alt, som i tiltakspakke 1: f = 0,018 kg CO2e/kWh (norsk forbruksmiks) og 0,136 kg CO2e/kWh (europeisk forbruksmiks) (`REF:115`). At NS 3720 bruker disse to scenarioene, har vi bare fra en andrehåndskilde, en rapport fra Norsk Fjernvarme (2020) som siterer standarden.
- **Fjernvarme.** Bygget skal kobles til fjernvarme (`FLEKS:87`). Kilden sier ikke hva fjernvarmen skal dekke. Beregningen antar at forskjellen i energibruk mellom bygget etter tiltakene og et nytt minilager er varme, og regner den med fjernvarmefaktoren. Fjernvarmefaktoren i `REF` er et eksempel for et typisk anlegg, ikke Trondheim (`REF:117–119`). Den brukes med forbehold. NS 3720 legger utslippene fra avfallsforbrenning i fjernvarme til avfallssektoren (`FBS:73`), så en faktor for Trondheim etter NS 3720 kan bli lavere.

En positiv ΔB6 betyr at bygget etter tiltakene bruker mer energi enn det nye bygget, og den trekkes fra gevinsten for materialene.

**Tålegrense (tillegg).** Testen viser hvor mye mer levert energi bygget etter tiltakene kan bruke enn et nytt minilager før gevinsten for materialene er spist opp:

ΔE (kWh/m² per år) = G (kg CO2e) / (3 113 m² × 50 år × f (kg CO2e/kWh))

der G er den samlede gevinsten for materialer (7.4). ΔE regnes for strøm med begge faktorene og for fjernvarme.

### 4.5 Hva ellers holdes utenfor

- **Biogent karbon** holdes utenfor hovedresultatet og vises for seg (avsnitt 6).
- **Modul D** vises for seg (4.1).
- **Senere bruksendring** inngår ikke i den samlede gevinsten. Den vises som gevinst per m² for fleksibilitet (7.3).
- **Byggeplassen ut over kapp og svinn**, som arbeidsmaskiner og oppvarming, holdes utenfor i begge scenarioer (4.1).

### 4.6 Data per modul

| Modul | Datakilde | Regel |
|:---|:---|:---|
| A1–A3 | EPD i `faktorer.csv`. Ellers generisk verdi | 25 % påslag på generiske verdier (`DIBK:563–566` (s. 29)) |
| A4 | A4 i EPD-en. Den justeres ikke for avstand, fordi leverandørene ikke er valgt. Ellers forenklet avstand og transportfaktor i `faktorer.csv` | `DIBK:590–612` (s. 29–30) |
| A5 | Andel kapp og svinn ganger A1–A3 og A4 | `DIBK31:17–24`. Andelen er 10 % for trevirke og bygningsplater, 5 % for betong, armering og isolasjon og 1 % for element og stål (`DIBK31:27–55`). Når mengden er hentet fra faktura, er kapp og svinn med i mengden (`DIBK31:64–66`) |
| B2, B4 | Levetid fra EPD-en | Utskiftinger rundes opp (`DIBK:658–664` (s. 34)) |
| B6 | Energikartleggingen, energirammene og faktorer for strøm og fjernvarme | 4.4 |
| C1–C4 | `REF` kapittel 2 og 4 | Bare fossil del (avsnitt 6) |
| Referansebygg | `REF` kapittel 1 og «Vurdering» | Avsnitt 7 og 8 |

## 5. Ombrukte og bevarte materialer

Materialene i Fjordgata 30 havner i fire grupper. Gruppene regnes ulikt, og et element hører bare til én gruppe.

| Gruppe | Eksempel | Regnes som | Del av gevinsten |
|:---|:---|:---|:---|
| Bevart: står i bygget | laftvegger, etasjeskillere, bjelkelag som blir stående | null produksjonsutslipp, B2 og B4 der det trengs (5.1) | Rehabilitering |
| Ombrukt i bygget | stokker fra kjelleren som brukes igjen i bygget, og det uskadde treverket i 3.–5. etasje hvis etasjene plukkes ned og settes opp igjen (5.4) | 80 % lavere produksjonsutslipp enn tilsvarende nytt produkt (5.2) | Ombruk |
| Ombrukt hos andre | stokker og bygningsdeler som gis eller selges videre | unngått avfallsbehandling (5.3) | Ombruk |
| Avfall | det som leveres til Franzefoss | C2–C4 (4.1) | Rehabilitering |

Klassifiseringen i stokkregisteret (ombruk N = konstruktivt, O = uten bærende funksjon, K = kastes, og demonteres ja/nei/usikker, `prosjektering/ombruk/README.md:21–26`) avgjør hvilken gruppe et element hører til.

### 5.1 Bevarte bygningsdeler: null produksjonsutslipp

Bygningsdeler som blir stående, regnes med null produksjonsutslipp. Oslo kommunes kartlegging kaller dette standard praksis: «elementer i det eksisterende bygget som bevares, typisk bæresystem og dekker, regnes med nullutslipp» (`OKE:81–83` (s. 98)). Riksantikvarens oppsummering sier det samme: «Ved en rehabilitering regnes kun utslippene knyttet til nye materialer, transport og byggevirksomhet» (`RA:262` (s. 9)).

Oslo-rapporten nevner et forbehold: for å være konsistent burde bygningsdeler som ikke har nådd forventet levetid, regnes med en restlevetid, for eksempel for bygg som har stått kortere enn 60 år (`OKE:89–95` (s. 98)). Fjordgata 30 ble bygget i 1857 og påbygd i 1904 (`FLEKS:40`), så forbeholdet endrer ikke regelen her.

Bevarte overflater og komponenter som må vedlikeholdes eller skiftes i løpet av 50 år, får B2 og B4 i rehabiliteringen, på samme måte som referansebygget har vedlikehold og utskifting i nøkkeltallet sitt (`REF:16`). Det gjelder for eksempel malt kledning, vinduer og porter som blir stående, og tekking. DiBK nevner maling av fasade og nye vinduer som eksempler på B2 og B4 (`DIBK:248–253` (s. 11)).

### 5.2 Ombruk: 80 % lavere produksjonsutslipp

Et element som demonteres og brukes igjen, erstatter et nytt produkt som ellers måtte vært kjøpt. Gevinsten er utslippet for det nye produktet minus utslippet for ombruket.

**Regelen:** produksjonsutslippet (A1–A3) for det ombrukte elementet settes til 20 % av utslippet for et tilsvarende nytt produkt. FutureBuilt ZERO gir et standardfratrekk: «Ved ombruk av materialer i byggefasen kan en forenklet anta at produksjonsutslippene (A1-3) er 80% lavere enn for et tilsvarende nytt produkt som ellers ville blitt brukt i bygningen» (`FBM:102–106`). KA13 brukte en fast sats på 80 % i stedet for å regne demontering, transport og lagring for hvert element, og kalte den «rather conservatively» sammenlignet med besparelser på 89–98 % i studentoppgavene (`KA13:290–300` (s. 99)).

**Transport:** FutureBuilt sier: «For ombrukte produkter skal reel transportavstand benyttes. For materialer som er bevart på tomten er det ingen transportutslipp i byggefasen» (`FBM:192`). Stokker fra kjelleren som brukes igjen i bygget, er ombrukt på stedet, ikke bevart: de er tatt ut, kappet og lagret i kjelleren (`../rehabilitering_mot_nytt.md:99`). De forlater ikke tomten, så den reelle transportavstanden er null, og flytting innenfor tomten regnes ikke. Ombrukte materialer som hentes andre steder fra, får transport med reell avstand.

**Strengere enn DiBK.** DiBKs regel for klimagassregnskap tar bare med utslipp fra bearbeiding og transport for ombrukte byggevarer (`DIBK:573–578` (s. 29)), og «Det kan ses bort fra bearbeiding som kun gir ubetydelige utslipp» (`DIBK:596` (s. 29)). For tømmer som sages eller høvles i bygget, gir det nesten 100 % gevinst. Den regelen brukes i høyt tilfelle i avsnitt 8, mens hovedresultatet bruker 80 %.

**Hva som erstattes.** For hvert ombrukt element angis det nye produktet det erstatter, og mengden av det nye produktet som ville vært brukt. Det er mengden nytt produkt som teller, ikke volumet av den gamle stokken. Stokker i klasse N (konstruktivt ombruk) erstatter konstruksjonsvirke eller limtre. Stokker i klasse O erstatter produktet de faktisk brukes til, for eksempel panel eller kledning. Søknaden lover at spart utslipp beregnes «ut fra estimert vekt, volum og type materiale» (`SOK:86`).

**Unngått avfall.** Et ombrukt element som ellers ville blitt levert som avfall, gir også unngått C2–C3, regnet med fossil del (avsnitt 6).

**Bare byggefasen.** Gevinsten gjelder bare byggefasen. Det ombrukte elementet gir ikke gevinst ved senere utskiftinger (`FBM:102`).

### 5.3 Ombruk hos andre: bare unngått avfall i vårt resultat

Materialer som gis eller selges til andre prosjekter, gir to gevinster: avfallsbehandlingen som ikke skjer hos oss, og nyproduksjonen mottakeren slipper.

- **Unngått avfallsbehandling (C2–C3)** regnes med i vårt resultat, fordi den skjer i vårt prosjekt.
- **Unngått nyproduksjon hos mottakeren** vises som tilleggsopplysning og legges ikke til gevinsten. Mottakeren regner selv det ombrukte materialet med bare bearbeiding og transport etter DiBKs regel (`DIBK:573–578` (s. 29)), og gevinsten ville da blitt telt to ganger, én gang hos oss og én gang hos mottakeren. NS 3720 sier at konsekvenser av ombruk utenfor systemgrensen kan beregnes i modul D og skal rapporteres separat (`FBS:120`).

Tilleggsopplysningen regnes med samme regel som i 5.2 (80 % av utslippet for tilsvarende nytt produkt). Transporten til mottakeren er mottakerens utslipp etter DiBKs regel og regnes ikke her.

### 5.4 3.–5. etasje: reparasjon på stedet eller nedplukking

Kartleggingen viser at mye av treverket i 3.–5. etasje er skadet: anslagsvis 65 % i 3., 70 % i 4. og 75 % i 5. etasje. Andelene er HRPs vurdering ved prosjekteringsgruppelederen (formidlet av byggherren 2026-12-20) og ikke målt element for element. Tilstandsanalysen fra 2023 beskriver bindingsverket i 4. og 5. etasje som «til dels sterkt angrepet av fukt og råteskader» (`bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt:1413–1414`, `:1466–1467`). Volumet per etasje står i `STOKK` (avsnitt 5.1): bjelker, dragere og søyler fra modellen, ytterveggene regnet som lafteveggene, og gulv og dekker av tre fra modellen. Andelen skadet gjelder tømmeret og gulvene sammen.

Det skadde må skiftes også ved reparasjon. Det regnes derfor likt i begge alternativene: like mye nytt konstruksjonsvirke i S og T, og det skadde leveres som treavfall til energigjenvinning (C3, fossil del, avsnitt 6). Alternativene skiller seg i det uskadde:

- **Reparasjon på stedet:** det uskadde blir stående og regnes som bevart (5.1). Det hører til temaet rehabilitering.
- **Nedplukking og reetablering:** etasjene plukkes ned, og det uskadde settes opp igjen. Det regnes som ombrukt i bygget (5.2), uten transport fordi det ikke forlater tomten. Det hører til temaet ombruk. I S kjøpes like mye nytt, og det uskadde blir avfall (7.2).

Det er ikke avgjort hva som gjøres. Planene sier nedplukking (`referat/2026-06-11_referat_statusmote_tbrt.md:41`: «Etasje 3–5 plukkes ned og reetableres i sin helhet», `bakgrunn/2026-06-01_arbeidsbeskrivelse.md:140`, `referat/2026-11-24_statusmote_14.md:66`), men byggherren opplyser at det bare er kartlagt. Når valget er åpent, brukes det som gir lavest gevinst som hovedtilfelle. Det er nedplukking, fordi det ombrukte får 20 % av produksjonsutslippet, mens det som blir stående, får null. Reparasjon vises ved siden av i alle tre tilfellene. Det uskadde tømmeret er med i karbonlageret i begge alternativene (6.3). Tap av uskadd treverk under demonteringen er ikke regnet.

## 6. Biogent karbon i tømmeret

### 6.1 Hva problemet er

Et tre tar opp CO2 fra lufta mens det vokser og lagrer karbonet i veden. DiBK antar at karbon utgjør 50 % av tørrvekten, slik at ett kilo tørt tre tilsvarer 1,83 kg CO2 (`DIBK:473–476` (s. 24)). Karbonet blir liggende i treet så lenge det står i et bygg, og frigjøres når treet brennes eller brytes ned (`DIBK:382–384` (s. 20)).

EPD-er og NS 3720 bruker prinsippet som kalles **−1/+1**: opptaket regnes som et negativt utslipp i produksjonen (modul A1), og det samme karbonet regnes som et utslipp ved slutten av livsløpet (C1–C4). Over hele livsløpet blir summen null (`DIBK:397–400` (s. 21), `NS:283–290` (s. 14), `NOR:334–335` (s. 13)). NS 3720 sier at biogent karbon «skal også rapporteres separat» (`FBS:102`).

I denne beregningen passer prinsippet dårlig av to grunner:

1. Tømmeret i Fjordgata 30 tok opp karbonet for mer enn 150 år siden, utenfor beregningen. Hvis tømmeret brennes i referansescenarioet, ville −1/+1 gi et utslipp (+1) uten det tilhørende opptaket (−1) i beregningen.
2. De nye trematerialene i referansebygget og i rehabiliteringen får et opptak (−1) i A1, men utslippet (+1) kommer først når bygget rives, og det er utenfor perioden (4.1). Opptaket ville da trekke ned utslippene uten å bli nullet ut.

DiBK peker på det samme: når C1–C4 ikke er med, «vil opptak i modul A1 ikke bli nullet ut», og verdiene for A1–A3 må korrigeres (`DIBK:402–405` (s. 21)).

### 6.2 Valget: biogent karbon holdes utenfor hovedresultatet

- **Nye trematerialer** regnes uten biogent opptak. For EPD-er fra EPD-Norge brukes GWP-IOBC, for svenske EPD-er GWP-GHG, og for andre EPD-er GWP-total pluss beregnet GWP-BC (`DIBK:429–436` (s. 21), `DIBK:446–455` (s. 22)). Prinsippet kalles umiddelbar oksidasjon: det biogene karbonet regnes som tatt opp og sluppet ut i samme modul (`DIBK:414–419` (s. 21)). Den nordiske gjennomgangen beskriver GWP-GHG (også kalt GWP-IOBC) som indikatoren som gjør modulene sammenlignbare når beregningen ikke dekker hele livsløpet, og anbefaler den når en grenseverdi bare gjelder en del av livsløpet (`NOR:57–60` (s. 8), `NOR:68–73` (s. 9), `NOR:80–81` (s. 9)).
- **Tre som brennes** regnes bare med det fossile utslippet fra behandlingen (`REF` kapittel 4.2). CO2 fra selve treet regnes ikke.
- **Gammelt tømmer som blir stående eller ombrukes**, regnes verken med opptak eller utslipp.

Valget gjelder begge scenarioene likt. Med −1/+1 ville utslippet i referansescenarioet økt med det biogene CO2-et fra tømmer som brennes (`REF:159`, størrelsen per m³ i `REF` kapittel 6), og nye trematerialer ville fått et opptak i begge scenarioene.

### 6.3 Karbonlageret vises som tilleggsopplysning

Karbonet som er lagret i tømmeret som blir stående eller ombrukes, vises i en egen linje og trekkes ikke fra utslippene:

karbonlager (t CO2) = volum tre (m³) × tørr densitet (kg/m³) × 1,83 / 1 000

Faktoren 1,83 kg CO2 per kg tørt tre er fra DiBKs veileder (`DIBK:473–476` (s. 24)). Densiteten måles der det er mulig, og ellers brukes verdiene i `REF` kapittel 6. Den nordiske gjennomgangen viser at EUs bygningsenergidirektiv åpner for å rapportere «information on carbon removals associated to the temporary storage of carbon in or on buildings» (`NOR:509–511` (s. 28)). En egen linje viser også hvor mye biogent CO2 som ville blitt frigjort hvis tømmeret ble brent i referansescenarioet. Heller ikke den legges til gevinsten.

## 7. Referansescenario og klimagevinst

### 7.1 Funksjonell ekvivalent og areal

Begge scenarioene leverer det samme: et minilager i Trondheim med 478 boder, krypkjeller for båtutstyr og et næringslokale på 193 m² (`FLEKS:166`), i 50 år.

| Areal | Tiltaket (Fjordgata 30) | Referansebygget | Kilde |
|:---|:---|:---|:---|
| Bruttoareal (BTA) ut til ytterveggen, hovedtall | 6 plan × ca. 576 m² = 3 456 m² (krypkjelleren og 1.–5. etasje) | 3 456 m² i middels og høyt tilfelle | `BK23:58–59`, `:571`, tegningene E-09, E-10 og E-14 |
| Bruttoareal, usikkerhet | 6 × 551,6 m² = 3 309 m² etter aksemålene (31,7 × 17,4 m) | – | `FLEKS:142` |
| Bruttoareal, lavt tilfelle | – | 2 011 m², samme utleibare areal i et nytt, mer arealeffektivt minilager (anslag) | `FLEKS:171` |
| Bruksareal (BRA) i søknaden, uten krypkjelleren | ca. 2 655 m² | følsomhet | `FLEKS:138`, `SOK` |
| Bruksareal etter ombyggingen, med ny kjeller | 3 113 m² | 3 113 m² (bare for driftsenergi, 4.4) | `EK:399` |

For ombrukskartleggingen er arealet hele bygget, ut til der ytterveggen er eksponert mot luft, i seks plan med samme grunnflate: krypkjelleren og 1.–5. etasje (byggherren 2026-12-20). Krypkjelleren er med fordi mye av arbeidet er gjort der. Grunnflaten «ca. 576 m2» er fra brannkonseptet fra 2023 (`BK23:58–59`, `:571`) og stemmer med det utvendige målet skalert fra tegningene, ca. 32,2 × 17,7 m ≈ 570 m². Utvendige mål er ikke påsatt tegningene. Aksemålene gir 551,6 m² per plan og er nedre ende av usikkerheten. Lavt tilfelle regner rivingen av dagens bygg på dette arealet, 3 309 m². Nøkkeltallene for nybygg er per m² BTA (Boverket) eller per m² BYA (Asplan Viak), så arealbegrepene stemmer overens.

Bruksarealet i søknaden, 2 655 m², er arealet uten krypkjelleren. Det siteres fra søknaden, men er ikke hovedareal i beregningen. Det vises som følsomhet. Energikartleggingen bruker bruksarealet etter ombyggingen, 3 113 m², og energitallene er per m² av det arealet. Det beholdes derfor for driftsenergien (4.4).

Lavt tilfelle har et mindre referansebygg: 2 011 m² med samme utleibare areal. Fleksibilitetskapittelet regner arealet som 65 % utleibart av bruttoarealet for lager og 85 % for kontor, så det er bruttoareal og passer med nøkkeltallet (`FLEKS:171`). Det er det minst gunstige ytterpunktet. Å skalere det tidligere forholdet mellom referansene til det nye arealet er valgt bort, fordi det ikke har noen kilde. Riving i referansen regnes per m² bruttoareal for det samme bygget (9.1, M1).

### 7.2 Scenarioene

**Referansescenarioet (R)** følger løftet i søknaden om «konvensjonell rivning, nyproduksjon av materialer og tradisjonell arealbruk» (`SOK:84`):

- **Konvensjonell rivning:** det eksisterende bygget rives. Rivingen regnes med nøkkeltall per m² bruttoareal for riving (C1) og transport av avfallet (C2) (`REF:159`). Avfallsbehandlingen (C3–C4) av det eksisterende bygget regnes ikke, fordi mengden per materialtype ikke er kjent. Det gjør utslippet i R lavere. Som kontroll er C1–C4 samlet for trebygg i svenske studier av samme størrelse som C1 og C2 her (`REF:41`).
- **Nyproduksjon:** et nytt minilager med samme bruttoareal, 3 456 m², bygges med nye materialer. Utslippet regnes med nøkkeltall per m² for A1–A5, B2 og B4 over 50 år fra `REF` kapittel 1 og vurderingen der (8.1), pluss fundamentene mot kanalen og pelene med de samme mengdene som i rehabiliteringen, unntatt i lavt tilfelle (4.2). KA13 brukte samme type referanse: «a reference building with the same area ... but built new using conventional materials» (`KA13:306–309` (s. 99)).
- **Tradisjonell arealbruk:** referansebygget er et vanlig minilager som brukes til det det er bygget for. Gevinsten av at Fjordgata 30 kan brukes til mer og tilpasses senere, vises for seg (7.3).

**Rehabilitering uten ombruk (S)** er tiltaket uten ombruk av materialer:

- Bevarte bygningsdeler: null produksjonsutslipp, med B2 og B4 der det trengs (5.1).
- Nye materialer for rehabiliteringen: A1–A5, B2 og B4. Det gjelder blant annet ny betongkjeller, nye bjelker i etasjeskillerne, nytt virke for det skadde treverket i 3.–5. etasje (5.4), forsterkning eller utskifting av hovedbjelker og søyler, ny konstruksjon i plan 0 og 1, nytt tak, ny avstiving og brannbeskyttelse (`FLEKS:67–73`).
- Det som tas ut av bygget: C2–C4 per fraksjon. Avfallet som er levert til Franzefoss, er veid per fraksjon (`FF:46–54`). Avfall som ennå ikke er levert, anslås. Stokker og bygningsdeler som i tiltaket ombrukes, regnes her som avfall, og materialene de erstatter, kjøpes nye.

**Tiltaket (T)** er S med ombruket etter 5.2 og 5.3.

### 7.3 Klimagevinsten og fleksibiliteten

Den samlede gevinsten har to deler, som summeres:

| Del | Beregnes som | Tema i søknaden |
|:---|:---|:---|
| Rehabilitering fremfor riving og nybygg | R − S | 2, ombruke hele bygg |
| Ombruk av materialer | S − T | 1, bygge med mest mulig ombruk |
| **Samlet gevinst G** | **R − T** | |

Fordi S ligger mellom R og T, telles ingenting to ganger: bevarte bygningsdeler gir gevinst bare i den første delen, og ombrukte elementer bare i den andre.

**Fleksibilitet og flerbruk (tema 3)** vises for seg og legges ikke til G. Gevinsten oppgis som unngått nybygg per m² areal som slipper å bygges fordi bygget kan brukes til mer og tilpasses senere, i kg CO2e per m², med nøkkeltallet for nybygg (9.2, F1). Søknaden lover klimagevinst «i form av unngått behov for nytt areal og reduserte fremtidige investeringer i nybygg» (`SOK:86`). Hvor mye areal det gjelder, og når, er ikke kjent (`FLEKS:177–182`). Derfor vises gevinsten per m² og med et regneeksempel merket som illustrasjon, ikke som et beregnet resultat.

**Regneeksempel (tenkte tall, bare for å vise regnemåten):**

| Linje | Regnestykke | Tall |
|:---|:---|:---|
| R, nybygg | 3 456 m² × 330 kg/m² (middelverdi i `REF:154`) | 1 140 t |
| R, riving | 3 456 m² × (10 + 0,6) kg/m² (`REF:159`) | 37 t |
| R | | 1 177 t |
| S | tenkt tall | 350 t |
| T | tenkt tall | 330 t |
| Rehabilitering fremfor riving og nybygg | 1 177 − 350 | 827 t, 70 % av R |
| Ombruk | 350 − 330 | 20 t, 2 % av R |
| G | 1 177 − 330 | 847 t, 245 kg/m², 72 % av R |
| Fleksibilitet, illustrasjon | 540 m² (én etasje i matrikkelen, `FLEKS:139`) tas i bruk til ny bruk i stedet for å bygges nytt: 540 m² × 330 kg/m² | 178 t, ikke en del av G |

### 7.4 Hvordan resultatet oppgis

- **Samlet gevinst G** = utslipp i R − utslipp i T, i tonn CO2e over 50 år, og delene etter 7.3.
- **Per m²:** gevinsten delt på byggets bruttoareal, 3 456 m² (7.1), i kg CO2e/m².
- **Prosent:** gevinsten delt på utslippet i R. Prosentene for de to delene summeres til prosenten for G.
- **To varianter:** materialer alene, og materialer pluss driftsenergi (G − ΔB6, 4.4), med strøm og fjernvarme og med begge strømscenarioene.
- **Utslippene i R, S og T** vises også per modul (A1–A3, A4, A5, B2/B4, C1–C4), så leseren ser hvor gevinsten kommer fra.
- **Fleksibilitet:** kg CO2e per m² areal som ikke må bygges, og regneeksempelet (7.3).
- **For seg, utenfor G:** karbonlageret i tømmeret og biogent CO2 fra brenning av tømmeret i referansen (6.3), unngått nyproduksjon hos mottakere av ombrukte materialer (5.3) og modul D for energiutnyttelse av avfall.

### 7.5 Regler mot dobbelttelling

1. G deles i to deler med S som mellomtrinn (7.3).
2. Et element hører til én gruppe i 5: bevart, ombrukt eller avfall.
3. Fleksibilitet legges ikke til G, fordi arealet bygget har i dag, allerede er med i referansen.
4. Avfallet i referansen er rivingen av hele bygget, regnet per m². Franzefoss-tallene brukes bare i S og T.
5. Gevinst hos mottakere av ombrukte materialer, modul D og biogent karbon legges ikke til G.

## 8. Usikkerhet og følsomhet

NS 3720 sier at det skal utføres følsomhetsanalyse for å undersøke hvordan datagrunnlag og forutsetninger påvirker beregningene (`FBS:60`). Resultatet regnes for tre tilfeller:

- **Lav gevinst:** et ytterpunkt der alle forutsetninger er satt slik at gevinsten blir minst. Mengdene i rehabiliteringen er øvre ende av spennet i `mengder.csv` for alle rader som har et spenn, og det legges ikke noe flatt påslag på i tillegg, så ugunstige forutsetninger ikke stables
- **Middels:** hovedresultatet
- **Høy gevinst:** forutsetninger som er begrunnet i kildene, men gir større gevinst

### 8.1 Forutsetningene

| Forutsetning | Lav gevinst | Middels (hovedresultat) | Høy gevinst | Betydning | Usikkerhet |
|:---|:---|:---|:---|:---|:---|
| Nybygg per m², A1–A5, B2, B4, 50 år | Asplan Viaks isolerte hall med 4 m takhøyde, 306 (A1–A5 263) (`REF:16`), fordi referansebygget er oppvarmet. Lavverdien i vurderingen i `REF` gjelder en uisolert hall | «Middels» i vurderingen i `REF` | «Høy» i vurderingen i `REF` | Stor: avgjør utslippet i R | Høy |
| Areal i referansen | 2 011 m² bruttoareal, samme utleibare areal (`FLEKS:171`) | 3 456 m² bruttoareal, som bygget (7.1) | 3 456 m² | Stor | Middels: grunnflaten er et ca.-tall, 552–576 m² per plan. Med bruksarealet i søknaden (2 655 m², uten krypkjelleren) vises som følsomhet |
| 3.–5. etasje | Nedplukking og reetablering | Nedplukking og reetablering | Nedplukking og reetablering. Reparasjon på stedet vises ved siden av i alle tilfellene | Liten for G, stor for fordelingen mellom temaene | Høy: skadeandelen er HRPs vurdering (5.4) |
| Riving, C1 | 3,5 kg/m² | 10 kg/m² | 13 kg/m² | Liten | Middels |
| Mengder nye materialer i rehabiliteringen | Øvre ende av spennet i `mengder.csv` (kolonnen `hoy`) for alle rader som har et spenn, uansett status; ellers verdien. Ikke noe flatt påslag | Verdiene i `mengder.csv` og påslaget i neste rad | Som middels (verdiene) | Stor: avgjør utslippet i S og T, særlig betongkjelleren og taket | Middels for kjelleren, høy for tak og forsterkninger |
| Kjente mengder som ikke er kartlagt | 25 % påslag | 25 % påslag | 25 % påslag | Middels | Høy. Påslaget legges på nye materialer og vedlikehold over kjelleren og dekker limtre, hovedbjelker, innlaftet tømmer, isolasjon på gavlveggene, trapper, avstiving, dører og porter, og maling, som ikke har faktor. Størrelsen er vår vurdering, satt lik DiBKs påslag for manglende data (3.2) |
| B2 og B4 i rehabiliteringen | Som middels, med øvre ende av mengdespennene | Vinduer etter EPD-en, og tekking, stålplater og kledning skiftet én gang i perioden (vår vurdering, levetidene står ikke i kildene) | Som middels | Middels | Høy |
| Ombruk | 80 %. Bare stokker i klasse N (konstruktivt ombruk) regnes som ombrukt; stokker i klasse O regnes som avfall også i tiltaket | 80 % (FutureBuilt) | Bare bearbeiding og transport (DiBK), nær 100 % | Liten for G, stor for ombruksdelen | Middels |
| Avfallsbehandling av tre, fossil | `REF` 4.1 (20 kg/t), fordi høyere utslipp fra avfallet i rehabiliteringen gir lavere gevinst | `REF` 4.2, norsk EPD | `REF` 4.2 | Liten | Middels |
| Fundamentene mot kanalen og pelene | Bare i rehabiliteringen | Også i referansen (4.2) | Også i referansen | Stor | Høy: et nybygg på tomten er ikke prosjektert |
| Beregningsperiode | 50 år | 50 år | 50 år. 60 år (`NS:94–96`) vises som egen følsomhet, fordi den øker vedlikeholdet i rehabiliteringen mer enn nøkkeltallet for nybygg (`REF:26`) og dermed ikke gir høyere gevinst | Liten til middels | Lav |
| Driftsenergi, nytt minilager | Minilagersone uten romoppvarming (4.4), europeisk strømmiks | Minilagersone uten romoppvarming, norsk strømmiks og fjernvarme | Samme energibruk som bygget etter tiltakene | Kan være stor, og kan trekke begge veier | Høy |

Verdiene for nybygg følger anbefalingen i `REF` for middels og høy: A1–A5 290 og 330 kg CO2e/m², med B2 og B4 330 og 370 kg CO2e/m² (`REF:153–154`). Lav er Asplan Viaks isolerte hall, A1–A5 263 og med B2 og B4 306 kg CO2e/m² (`REF:16`), fordi lavverdien i `REF` (250 og 290) er begrunnet med en uisolert hall, mens referansebygget er oppvarmet. Riving følger `REF`: og riving C1 3,5, 10 og 13 kg CO2e/m² (`REF:159`). **Kontroll av nybyggstallet:** tallet fra Asplan Viak for DiBK, 306 kg CO2e/m², gjelder per m² bebygd areal for en isolert hall i én etasje med 4 m takhøyde (`REF:16`). Det er brukt som lavt tilfelle. Boverkets lagerhaller ligger på 291 (median) og 330 (75-persentil) kg CO2e/m² BTA for A1–A5 (`REF:15`), og Asplan Viaks anbefalte nivå for forretningsbygg, som har flere etasjer, er 326 kg CO2e/m² BTA med B2 og B4 (`REF:25`). Middelverdien 330 ligger i samme område.

Biogent karbon og modul D er ikke med i noen av tilfellene.

### 8.2 Hva som betyr mest

1. **Nøkkeltallet for nybygg og arealet** avgjør nesten hele utslippet i referansen. Det finnes ikke et norsk tall for minilager (`REF:19`).
2. **Grunnarbeidene på tomten og mengdene i rehabiliteringen**, særlig om kjelleren og fundamentene mot kanalen også ville trengtes for et nybygg (4.2), og materialene til nytt tak og forsterkninger. Riksantikvarens oppsummering advarer om at «En altfor omfattende oppgradering kan gi kraftig økning i de bundne utslippene» (`RA:487` (s. 22)).
3. **Driftsenergien.** Forskjellen avhenger av energibruken et nytt minilager ville hatt, som ikke er beregnet, og av strømscenarioet (4.4).
4. **Tilstanden til det bevarte tømmeret.** I 3.–5. etasje er det skadde treverket regnet med HRPs vurdering fra kartleggingen (5.4). For kjelleren og 1.–2. etasje forutsetter beregningen at bærende bevarte bygningsdeler varer i 50 år uten utskifting. Må deler skiftes der, øker utslippet i S og T.

## 9. Mengder og faktorer beregningen trenger

Listen styrer arbeidet med `mengder.csv` og `faktorer.csv`. «Brukes i» viser scenario (7.2).

### 9.1 Mengder

| Nr. | Mengde | Enhet | Brukes i | Kilde i prosjektet | Status 2026-12-20 |
|:---|:---|:---|:---|:---|:---|
| M1 | Bruttoareal for bygget og referansebygget: 3 456 m² (6 × 576 m²), lavt tilfelle 2 011 m². Bruksarealet i søknaden, 2 655 m², som følsomhet | m² BTA | R, per m² | `BK23:58–59`, `FLEKS:138`, `FLEKS:171` | Finnes |
| M2 | Bruksareal etter ombyggingen, for driftsenergi: 3 113 m², hvorav 310 m² næring og kontor | m² BRA | B6 | `EK:399–400` | Finnes |
| M3 | Andre arealtall til sammenligning: 500 m² per etasje etter arkitekten, grunnflaten | m² | Arealoversikt | `FLEKS:140`, `BK23:58–59` | Finnes. Riving regnes med M1 |
| M4 | Nye materialer i rehabiliteringen per materialtype og bygningsdel: betong, armering, isolasjon, limtre, konstruksjonsvirke, stål, plater, takmaterialer, vinduer og dører | m³, kg, m², stk. | S, T | Kjelleren: `prosjektering/kjeller/mengder.md` (betong levert, armering, XPS). Etasjeskillere, bjelker, søyler, tak og avstiving: RIB-notatet `bakgrunn/kjeller/2026-02-10_notat_rib.md:64–101`, gjengitt i `FLEKS:67–73`. Brannbeskyttelse: brannkonseptet | Kjelleren finnes, resten må anslås |
| M5 | Bevarte overflater og komponenter med vedlikehold eller utskifting i perioden: malt kledning, vinduer, porter, tekking | m², stk. | S, T (B2, B4) | `../inventar.md` og tegningene | Må anslås |
| M6 | Levetid for nye materialer og for bevarte komponenter i M5 | år | B4 | EPD-ene i `faktorer.csv`. DiBK viser ellers til SINTEF Byggforsk 700.320 (`DIBK:526–530` (s. 28)), som ikke er lagret | Delvis |
| M7 | Avfall levert per fraksjon | kg | S, T (C2–C4) | `../avfall/franzefoss.csv`, oppsummert i `FF:46–54` (til 09.12.2026) | Finnes |
| M8 | Avfall som gjenstår i byggeperioden, per fraksjon | tonn | S, T | Anslag fra M4 (det som skiftes ut) og strategien for demontering | Må anslås |
| M9 | Transportavstand til avfallsmottak | km | C2 | Kolonnen `mottak` i `../avfall/franzefoss.csv` | Må slås opp |
| M10 | Tømmer ombrukt i bygget, per klasse (N, O): volum, nytt produkt det erstatter og mengden av det nye produktet | m³ | T | Stokkregisteret (`../stokker.json`, `../stokker_bilder.csv`) og klassifiseringen av stokkene. Diameter finnes for mange rader, lengde mangler (`../README.md:28`) | Må anslås |
| M11 | Tømmer og bygningsdeler gitt til andre: type, volum eller vekt | m³ eller kg | T, tilleggsopplysning | Strategien for demontering, lagring og gjenbruk, og `../inventar.md` | Mangler |
| M12 | Tømmer som blir stående i kjelleren og 1.–2. etasje | m³ | Karbonlager (6.3) | `STOKK` | Anslag |
| M16 | Treverket i 3.–5. etasje per etasje: tømmer, gulv og andel skadet | m³, andel | S, T, karbonlager | `STOKK` (avsnitt 5.1), HRPs vurdering (formidlet av byggherren 2026-12-20) | Anslag |
| M13 | Densitet for gammelt tømmer, tørr | kg/m³ | 6.3 | Måles helst. Ellers `REF` kapittel 6 | Må velges |
| M14 | Energi for bygget etter tiltakene: netto energibehov 60,6 og netto levert energi 64,4 kWh/m² per år (tiltakspakke 1), og fordelingen på varme og strøm | kWh/m² per år | B6 | `EK:1127–1131`, `EK:491–502` (fordeling før tiltak) | Finnes. Fordelingen etter tiltak må leses ut |
| M15 | Energi for nytt minilager: kontorsonen 115 kWh/m², minilagersonen 47,0 kWh/m² (varmtvann, vifter, belysning og teknisk utstyr, anslag: snittet for hele bygget før tiltak) | kWh/m² per år | B6 | `TEK:34–35`, `EK:495–499` | Anslag. Tall for minilagersonen etter tiltak finnes ikke |

### 9.2 Faktorer

| Nr. | Faktor | Enhet | Brukes i | Kilde |
|:---|:---|:---|:---|:---|
| F1 | Nybygg per m², A1–A5, B2, B4, 50 år: 290, 330 og 370 | kg CO2e/m² | R, fleksibilitet | `REF:154` |
| F2 | Riving, C1: 3,5, 10 og 13 | kg CO2e/m² BTA | R | `REF:159` |
| F3 | Transport av avfall, C2: 0,6 kg CO2e/m² for trebygg, eller per tonn-km for avfall i S og T | kg CO2e/m² eller per tonn-km | R, S, T | `REF:40`, transportradene i `faktorer.csv` |
| F4 | Avfallsbehandling per fraksjon, C3 og C4, fossil del: tre, behandlet tre, gips, mineralull, blandet avfall, EE-avfall | kg CO2e/t | S, T | `REF` kapittel 4. Blandet avfall og behandlet tre mangler (`REF:142`) |
| F5 | Nye byggevarer, A1–A3 uten biogent opptak, A4, B2, B4 | kg CO2e per deklarert enhet | S, T, og nytt produkt som ombruket erstatter | `faktorer.csv` |
| F6 | Kapp og svinn | % | A5 | `DIBK31:27–55` |
| F7 | Forenklet transportavstand | km | A4 | `DIBK:610–612` (s. 30) |
| F8 | Reduksjon for ombruk: 80 %, høyt tilfelle nær 100 % | % | T | `FBM:106`, `DIBK:573–596` (s. 29) |
| F9 | Påslag på generiske verdier | % | A1–A3 uten EPD | `DIBK:351` (s. 20) |
| F10 | Biogent karbon per kg tørt tre: 1,83 | kg CO2/kg | 6.3 | `DIBK:473–476` (s. 24), `REF` kapittel 6 |
| F11 | Strøm, norsk og europeisk forbruksmiks: 0,018 og 0,136 | kg CO2e/kWh | B6 | `REF:115` |
| F12 | Fjernvarme: eksempelverdi 0,072–0,084, ikke Trondheim | kg CO2e/kWh | B6 | `REF:117–119`. En faktor for Trondheim mangler |
| F13 | Modul D for energiutnyttelse av tre | kg CO2e/m³ | Tilleggsopplysning | `REF` 4.2 |

## 10. Alternativer og valg

| Valg | Valgt | Valgt bort | Konsekvens av valget | Begrunnelse |
|:---|:---|:---|:---|:---|
| Verktøy | Eget script med EPD-data | One Click LCA, Reduzer eller et annet kommersielt verktøy | Ingen innebygd database med generiske verdier, så hver faktor må hentes og dokumenteres. Til gjengjeld kan alle tall etterprøves | Samme regneoperasjon og datagrunnlag (3.2). Verktøy er ikke en del av metoden (`OKE:97–106` (s. 98)) |
| Rammeverk | NS 3720 med DiBKs regneregler, FutureBuilt for ombruk | Hele FutureBuilt ZERO | Ingen tidsvekting og ingen kreditt for framtidig ombrukbarhet | FutureBuilt ZERO har faste systemgrenser og dynamisk beregning (`FBS:47–53`). Rehabiliteringsprosjekter kan få unntak fra kriterienivåene, «i samråd med og etter godkjenning fra FutureBuilt» (`FBK:2573`) |
| Beregningsperiode | 50 år | 60 år | Litt færre utskiftinger enn med 60 år | 4.3 |
| Moduler | A1–A5 (kapp og svinn), B2, B4 og riving av det som rives nå. Driftsenergi i en egen variant | C1–C4 om 50 år. Driftsenergi bare i én samlet sum | Materialer og driftsenergi kan leses hver for seg | 4.1 og 4.4 |
| Driftsenergi i nytt minilager | Minilagersone uten romoppvarming | Rammen for lett industri og verksteder | Driftsenergien kan trekke gevinsten ned | Kravene gjelder ikke for lav innetemperatur (`TEK:16`), 4.4 |
| B2 og B4 for bevarte deler | Med, som i referansen | Null | Høyere utslipp i S og T | Samme systemgrenser i begge scenarioer (`DIBK:97–99` (s. 9)) |
| Ombruk | 80 % lavere produksjonsutslipp | DiBKs regel (bare bearbeiding og transport), eller egen livsløpsberegning per element | Lavere gevinst for ombruk enn med DiBKs regel | Standardverdi i FutureBuilt og KA13 (5.2) |
| Ombruk hos andre | Bare unngått avfall i G | Hele gevinsten i G | Lavere G | Unngår at gevinsten telles både hos oss og hos mottakeren (5.3) |
| Biogent karbon | Utenfor hovedresultatet, karbonlageret for seg | −1/+1 i hovedresultatet, eller FutureBuilts tidsvektede karbonopptak | Biogent CO2 fra brenning av gammelt tømmer og opptak i nye trematerialer påvirker ikke G | 6.1–6.2 |
| Nøkkeltall for nybygg | Middelverdien i `REF`, og Asplan Viaks isolerte hall (306) i lavt tilfelle | Asplan Viaks hall som hovedverdi; lavverdien 290 i `REF` | Hallen gjelder per m² bebygd areal i én etasje | Lavverdien i `REF` gjelder uisolert hall, og referansebygget er oppvarmet (8.1) | 8.1 |
| Areal i referansen | 3 456 m² bruttoareal, hele bygget med krypkjelleren | 2 655 m² (bruksareal i søknaden, uten krypkjelleren), 2 700 m² (matrikkelen), 3 113 m² (energikartleggingen) eller 6 × 500 m² (arkitekten) | 2 011 m² vises som lavt tilfelle, 2 655 m² som følsomhet | Byggherren 2026-12-20: hele bygget ut til ytterveggen. Nøkkeltallet er per m² bruttoareal (7.1) |
| 3.–5. etasje | Nedplukking og reetablering | Reparasjon på stedet | Litt lavere G, og det uskadde regnes som ombruk i stedet for rehabilitering | Ikke avgjort. Gir lavest gevinst, og er det planene sier (5.4) |
| Riving i referansen | C1 og C2 per m² BTA | Avfallsbehandling per materialtype for hele bygget | Lavere utslipp i R | Mengden per materialtype er ikke kjent. C1–C4 samlet for trebygg er av samme størrelse (`REF:41`) |
| Ny betongkjeller | Med i S og T med alle materialer. Fundamentene mot kanalen og pelene legges også til i R i middels og høyt tilfelle | Hele kjelleren også i R; bare i S og T i alle tilfellene; utenfor i alle tre | Bare i S og T i middels tilfelle gir lavere gevinst, og vises som følsomhet. Hele kjelleren i R ville telt gulv på grunn to ganger | Asplan Viaks veileder: alle nye materialer i rehabiliteringen, «inkludert evt. behov for ekstra fundamentering» (`AVO:136–140` (s. 57)), og «Tomtespesifikk vurdering av materialbruk til fundamentering» for nybygget (`AVO:159–160` (s. 58)). Samme tekniske krav i begge (`NS:88–93` (s. 5)). 4.2 |
| Boder og tekniske installasjoner | Utenfor i begge scenarioer | Med i begge | Ingen, fordi de er like i begge | Samme funksjon og systemgrenser (`DIBK:97–99` (s. 9)), og KA13 (`KA13:332`) |
| Oppdeling av gevinsten | Rehabilitering + ombruk = G. Fleksibilitet for seg, per m² | Tre temaer som summeres, med fleksibilitet regnet som areal fra kontorprosjektet fra 2023 | Fleksibiliteten får et beregnet tall per m², men øker ikke G | Arealet bygget har i dag, er allerede med i referansen, og senere bruksendring har ukjent omfang og tidspunkt (`FLEKS:182`) |
| Tidsvekting | Statisk | Dynamisk, som i FutureBuilt ZERO | Tidlige kutt teller ikke mer enn sene | NS 3720 bruker statisk beregning i hovedscenarioet (`FBS:48`) |
