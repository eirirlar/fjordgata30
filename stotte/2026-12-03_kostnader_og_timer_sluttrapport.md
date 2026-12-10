# KodeWorks Eiendom: fakturaer og timer på de seks støtteordningene (desember 2026)

> **Versjon 2026-12-09.** Oppdatert etter at HRP-faktura 146510 ble delt mellom Kulturminnefondet og Byantikvaren, og Kulturminnefondet tar Marko Kiivets timer fra 9. september. Alle tabeller er regnet direkte fra motorens utdata og kontrollregnet med `../stotte/scripts/kodeworks_eiendom/invoice_groups.py` (del 4): hver faktura ligger i nøyaktig én gruppe, gruppene summerer til totalen eksklusive MVA, og fakturaer + timer per ordning stemmer på øret med motoren (`python src/engine.py kodeworks_eiendom` i `../stotte`).
>
> Skrevet 2026-12-03 i `../stotte`-repoet (eget git-prosjekt), på grunnlag av den presise fordelingen for KodeWorks Eiendom (`../stotte/docs/kodeworks_eiendom_split_2026-12.md`, som lister hvert bilag og hver timeføring). Flyttet til dette repoet og oversatt til norsk samme dag. En nøktern beskrivelse av hva fakturaene og timene er, slik en regnskapsfører ville sett dem ut fra hovedboken, Werkz-eksporten og lønnsslippene. Ment som arbeidsgrunnlag for den økonomiske rapporteringen for Fjordgata 30.

Beløp er i NOK eksklusive MVA. Gruppesummene i del 1 teller hver faktura én gang (2 085 736 i alt). Rettet 2026-12-04 etter to uavhengige gjennomganger: gruppesummene var først anslått og for høye, og MVA-beregningen for de kommunale vanngebyrene i 2026 og for reisefakturaen fra KodeWorks AS er rettet. En faktura er ofte ført på to eller tre ordninger samtidig (stabling under taket for statsstøtte), så ordningskolonnene kan ikke summeres på tvers.

## 1. Fakturagrupper

### A. Rådgivere: arkitekt og ingeniører (1 451 641, den største gruppen)

- **HRP AS** (rådgivende ingeniør).
  - Faktura 140366: 400 000, datert 2026-01-29, ett rundsumbeløp, ført på energikartleggingen. Datert før Enovas startdato (2026-02-25); tatt med fordi selskapet legger til grunn at Enova godtar den (selskapets beslutning 2026-12-02, ikke avklart med Enova).
  - Fakturaene 146510 og 146511: juni 2026, til sammen ca. 204 000.
  - Faktura 149991: september 2026, 30 000. Faktura 151679: november 2026, 10 000.
  - Hovedbokslinjene har bare fakturanummeret, ingenting om hva som er levert. 2026-fakturaene er ført på bygg- og rehabiliteringskontoene (1160, 1172); juni-fakturaene med bare delvis MVA-fradrag.
- **SAAHA AS** (arkitekt).
  - 2024: 80 430 på byggkontoen.
  - Desember 2025: én faktura på 300 000, ført 31. desember som aktivert kostnad på bygget.
  - Januar 2026: et honorar på 104 000 («Honorar») og et elektronisk nabovarsel på 1 192.
  - 2026: mindre fakturaer, 1646 (24 700) og 1697 (2 988), begge mars.
  - August 2026: fakturaene 1822 og 1823, til sammen 88 720, begge med teksten «Minilager» — lest bokstavelig er dette leie av lagerplass, ikke prosjektering.
  - September 2026: faktura 1846, 5 200.
  - Alle er betalt. Faktura 1621 (honorar og nabovarsel, januar 2026) står som ubetalt i hovedbokeksporten, men er betalt etter at eksporten ble tatt.
- **Rambøll Norge** (rådgivende ingeniør), 2024: 138 086 på byggkontoen, flere fakturaer april–juli.
- **Sivilingeniørene Harboe og Leganger** (RIB): 47 100 i november 2025, 5 400 i mars 2026, og 9 450 i juni 2026 merket «Forprosjekt».

### B. Håndverkere og entreprenører (105 267)

- **Reparasjoner 2024:** en snekker (Snekker Per Bykvist Aune, 24 500), en blikkenslager (Blikkenslager Alfred Vikhals, 17 780) og en elektriker (Nidaros Elektro, 3 040). Små reparasjonsfakturaer ført som driftskostnader.
- **KMTE AS:** en faktura på 371 250 i januar 2026 ble kreditert i sin helhet og erstattet av en faktura på 40 000 i februar 2026, uten beskrivelse av arbeidet. Den krediterte fakturaen og kreditnotaen er ikke tatt med.
- **Elektrikerservice:** 17 267, «Byggestrøm» — midlertidig byggestrøm for byggearbeidene.
- **Ruta Entreprenør:** 2 680, midlertidig adkomst til kjelleren.

### C. Avfall og containere (184 083)

- **Franzefoss Gjenvinning:** åpne liftcontainere (10 m³) med avfallsfraksjoner som rent trevirke, gips, mineralull og blandet avfall, samt noe bompenger og gateleie; for det meste april–november 2026 — tydelig rivingsavfall fra arbeidene. Fra juli 2026 ført uten MVA-fradrag; MVA er trukket ut her (beløp ÷ 1,25).
- **Retura TRV:** fast tømming og leie av beholdere for papir, papp og blandet avfall, to–tre fakturaer i måneden siden april 2024 (85 i alt). Dette ser ut som byggets ordinære avfallsabonnement heller enn prosjektavfall. 10 av de 28 fakturaene i 2026, alle fra 30. juni, er ført på rehabiliteringskontoen.

### D. Kommunale gebyrer (Trondheim kommune, 112 067)

- **Vann og avløp:** månedlige fakturaer på konto for renovasjon, vann og avløp. Mange av dem inneholder også eiendomsskatt (konto 7750), som ikke er tatt med.
- **MVA:** vann og avløp har 15 % MVA. Fra mars 2026 ble den bare delvis trukket fra, og fra august 2026 ikke i det hele tatt; beløpene her er regnet om til eksklusive MVA (for eksempel 1 393,68 ført, 1 211,90 eksklusive MVA).
- **To 2024-fakturaer uten forklaring:** 71 480 i mai og 8 950 i juni, ført som andre lokalkostnader, MVA-fritt. Hovedboken sier ikke hva de gjelder (et gebyr, et saksbehandlingsgebyr?).

### E. Strøm og nettleie (214 290)

- **TrøndelagKraft:** månedlig strøm for Fjordgata 30 siden 2024, fra ca. 400 til 24 600 i måneden, høyest om vinteren; sommermånedene ca. 2 000–3 700, og september–november 2026 under 1 200.
- **Tensio:** nettselskapet, små beløp.
- En regnskapsfører ville spurt hvor mye av dette som er byggearbeidenes eget forbruk, og hvor mye som er leietakernes og eiendommens normale forbruk; hovedboken skiller ikke.

### F. Brannalarm (AddSecure, 9 305)

- Kvartalsvise gebyrer for alarmoverføring fra brannalarmen. Ordinære driftskostnader, men brannrelaterte, og derfor tatt på UNI.

### G. Småposter (9 083)

- Øistein Holangers utleggsrefusjoner 2024–2025 (4 199: lokalkostnader og parkering).
- En reisefaktura fra KodeWorks AS (2 984, januar 2026; 12 % MVA, fullt fradragsført).
- Trondheim Management (1 900).

### Felles for alle fakturaene

- Alle er betalt. Hovedbokeksporten viser betaling for alle unntatt SAAHA-faktura 1621 og to Retura-fakturaer fra november 2026 (265 hver); disse er betalt etter at eksporten ble tatt.
- MVA er holdt utenfor gjennomgående. Fra mars 2026 ble mange fakturaer ført med bare delvis MVA-fradrag, og fra juli 2026 mange uten fradrag, så MVA lå i kostnaden; MVA er trukket ut her.
- Linjetekstene er stort sett «Faktura nummer X fra Y». En tilskuddsgiver som spør hva som er levert, trenger fakturakopiene.

## 2. Hva hver ordning bruker

| Fakturatype | Kulturminnefondet | Byantikvaren | UNI | Enova energikartlegging | Enova ombrukskartlegging | SkatteFUNN |
|---|--:|--:|--:|--:|--:|--:|
| Rådgivere | 1 052 463 | 746 279 | 72 556 | 634 375 | 250 458 | — |
| Håndverkere og entreprenører | 85 320 | 59 947 | 17 267 | — | 19 947 | 40 000 |
| Avfall og containere | 40 686 | 161 358 | 138 641 | 13 024 | 131 968 | 2 599 |
| Kommunale gebyrer | 94 408 | 22 828 | — | — | 17 659 | 313 |
| Strøm og nettleie | 153 690 | 129 568 | — | 3 768 | 56 832 | 36 245 |
| Brannalarm | 6 435 | 4 754 | 7 536 | — | 2 870 | — |
| Småposter | 9 083 | 3 934 | — | — | — | 2 984 |
| **Fakturaer totalt** | **1 442 084** | **1 128 669** | **236 000** | **651 167** | **479 734** | **82 142** |

Cellene er avrundet hver for seg, så en kolonne kan avvike med 1 kr fra totalen (Kulturminnefondet, Byantikvaren, SkatteFUNN); totalene er de riktige.

- **Kulturminnefondet:** ca. tre firedeler rådgivere — HRPs kartleggingsfaktura 140366 og 86 846 av 146510 (486 846), SAAHA, Rambøll og Harboe og Leganger (47 100). Resten er driftskostnader (strøm, vann, avfall) fra 2024 og utover, håndverkerne i 2024 og KMTEs 40 000 fra februar 2026.
- **Byantikvaren:** for det meste SAAHA, inkludert fakturaen på 300 000 fra desember 2025 og lagerfakturaene, deretter avfallscontainerne og strømmen i 2026, HRP-faktura 146511 (47 500) og 70 029 av HRP-faktura 146510. HRP 146511, to Franzefoss-fakturaer og en Retura-faktura ble flyttet hit fra Kulturminnefondet 2026-12-08, og en del av 146510, en strømfaktura (160-2026) og en nettleiefaktura (162-2026) 2026-12-09, så Kulturminnefondet kunne ta Markos timer i stedet; Byantikvarens del av 146510 fyller budsjettet. En Retura-faktura (167-2026) gikk samtidig til Kulturminnefondet.
- **UNI:** brannrelatert: Franzefoss-containere, brannalarmen, byggestrøm, 6 097 av Returas avfallsfakturaer på rehabiliteringskontoen, og 72 556 av HRP-faktura 146510 som «brannrådgivning». Hvilken HRP-faktura som inneholder brannrådgivningen, står ikke i hovedboken; denne er en antakelse som må bekreftes.
- **Enova energikartlegging:** nesten bare HRPs kartleggingsfakturaer (634 375); resten er små driftskostnader i perioden.
- **Enova ombrukskartlegging:** SAAHAs honorar og lagerfakturaer, RIB, HRPs siste faktura, og driftskostnadene på byggeplassen i 2026 (containere, strøm, vann).
- **SkatteFUNN:** fakturaer bare fra januar–februar 2026: KMTEs 40 000, strøm, avfall, kommunale vanngebyrer (313) og reisen fra KodeWorks AS. Det meste er driftskostnader heller enn FoU-arbeid; SkatteFUNN godtar andre prosjektkostnader bare for arbeid ut over ordinært byggearbeid, på egne bestillinger.

## 3. Timer

| Ordning | Timer | Hvem | Prising |
|---|--:|---|---|
| Kulturminnefondet | 2 988,5 | Marko Kiivet 357 (9. september–4. desember 2026, lønn, faktisk kostnad 383,38 = 136 867); frivillige (dugnadstimer): Kristian Brandsegg 846, Ole Morten Lagmannssveen 730,5, Eirik Larsen 365,5, Lasse Holanger 263, studentgrupper (bygg- og bergstudenter), en russegruppe, Thora med hjelpere og enkeltpersoner 417, Øistein Holanger 9,5 | dugnad 350 kr/t, fastsatt av fondet: 921 025; Markos lønn 136 867 |
| Byantikvaren | 1 293,5 | Ain Hansumäe 704,5, Marko Kiivet 589 (juli–desember 2026) | faktisk kostnad: Ain 442,39, Marko 383,38 = 537 475 |
| UNI | 271,5 | Ain, august og september | faktisk kostnad = 120 109 |
| Enova energikartlegging | 187,5 | Ain, juli–august | Enovas sats 793,77 = 148 832 |
| Enova ombrukskartlegging | 673,5 | Ain september–desember 517; Marko de første 156,5 timene (juli, august og 44,5 timer i september, til og med deler av 8. september) | Ain 793,77, Marko 702,00 = 520 242 |
| SkatteFUNN | 432 | Marko Kiivet, 9. september–desember 2026 (timene som ikke er på Enova) | 700 kr/t (SkatteFUNNs tak): 19 % på 75 timer, redusert sats 15,57 % på de 357 timene Kulturminnefondet også tar, så summen holder seg under 80 %-taket = 302 400 |

### Verdt å vite om timene

1. **Mange av dugnadstimene er rekonstruert.** 1 426 av de 2 631,5 timene (innenfor perioden fra 2024-04-01) ble ført i ettertid: Kristian 333, Ole Morten 464,5, Eirik 365,5, Lasse 263. Hver persons totale timer for 2024–2026 ble fordelt på dager etter et angitt mønster og bekreftet av de fire bidragsyterne (2026-12-02). 60,5 av disse timene er datert 5.–29. desember 2026, altså planlagte timer (21 175 kr). I Werkz ser de rekonstruerte radene ut som alle andre timer; hvordan de ble laget, er dokumentert i `../stotte`-repoet (`legacy/kodeworkseiendom/timer/README.md`, `history-log.md` 2026-12-02), ikke i dataene en tilskuddsgiver ser. Ole Mortens 266 timer for 2025–2026 kommer fra hans egen timeliste; gruppenes og enkeltpersonenes 417 timer fra dugnadsplanen; en del av Kristians timer ble ført i Werkz fortløpende. Kulturminnefondet krever timelister for dugnadsarbeid; spør de hvordan timelistene er ført, må svaret komme fra selskapet.
2. **Desember.** Ains og Markos desembertimer er planlagte timer (7,5 t per dag til 18. desember); selskapet betaler desember forskuddsvis, så lønnen vil ligge i regnskapet (ellers bokføres lønn måneden etter arbeidet). Ains tillegg for november–desember er anslått etter novembers timesats til lønnskjøringene er bokført.
3. **Samme time har ulik verdi hos ulike tilskuddsgivere, etter hver sine regler.**
   - Byantikvaren og UNI dekker faktisk kostnad: timelønn pluss feriepenger og arbeidsgiveravgift (Ain 442,39, Marko 383,38).
   - Enova bruker en fast sats «inkludert overhead» på 1,2 promille av brutto årslønn, maks 1 200 kr/t (Enovas kontrolldokument, punkt 6; Enovas eksempel: årslønn 600 000 gir 720 kr/t). For timelønnede har Enova bekreftet (2026-12-09) at årslønnen regnes som timelønn × 1 950 timer, og at Enovas vanlige formel brukes på dette tallet. Ain: 339,2175 × 1 950 = 661 474 → 793,77 kr/t; Marko: 300 × 1 950 = 585 000 → 702,00 kr/t. Satsen er ca. 2,34 ganger timelønnen fordi den også skal dekke overhead.
   - Hver tilskuddsgiver ser bare sine egne tall; forskjellen følger av ulike regler, ikke av en feil.

## 4. Kontrollregning

Alle tall i NOK eksklusive MVA, regnet fra allokeringene slik motoren leser dem (2026-12-09).

**Fakturagruppene (del 1)** teller hver faktura én gang: A 1 451 641 + B 105 267 + C 184 083 + D 112 067 + E 214 290 + F 9 305 + G 9 083 = 2 085 736 (2 085 736,48 før avrunding), lik summen av alle fakturaene eksklusive MVA. Alle fakturaene er ført på minst én ordning; KMTEs faktura 10000 og kreditnota 10001 opphever hverandre og er utelatt.

**Per ordning:** fakturaene (del 2) + timene (del 3) = kostnadene ført på ordningen, som stemmer på øret med motoren.

| Ordning | Fakturaer | Timer | Kostnader ført | Godkjent budsjett | Støtte | Kontroll |
|---|--:|--:|--:|--:|--:|---|
| Kulturminnefondet | 1 442 084,07 | 1 057 891,66 | 2 499 975,73 | 2 500 000 | 749 992,72 | stemmer |
| Byantikvaren | 1 128 668,61 | 537 474,57 | 1 666 143,18 | 1 666 667 | 499 842,95 | stemmer |
| UNI | 236 000,00 | 120 108,89 | 356 108,89 | 357 000 | 99 749,66 | stemmer |
| Enova energikartlegging | 651 167,21 | 148 831,88 | 799 999,09 | 800 000 | 399 999,55 | stemmer |
| Enova ombrukskartlegging | 479 734,06 | 520 242,09 | 999 976,15 | 1 000 000 | 499 988,08 | stemmer |
| SkatteFUNN | 82 142,09 | 302 400,00 | 384 542,09 | 9 700 000 (2026–2028) | 61 686,24 | stemmer |
| **Sum støtte** | | | | | **2 311 259,20** | |

**Timene** (del 3) er Werkz-timer × sats per ordning: for eksempel Kulturminnefondet 2 631,5 dugnadstimer × 350 = 921 025,00 og Marko 357 t × 383,38 = 136 866,66, til sammen 1 057 891,66.

**Tak og budsjett** (motoren): ingen faktura og ingen time over taket for statsstøtte; ingen budsjettpost overskredet; Kulturminnefondets private andel 70,0 % (minstekrav 30 %) og støtten innenfor det som er betalt for varer og tjenester (1 442 084).

**Ikke tatt med:** MVA i kostnadene, 80 825 (skal hentes tilbake); Adnan Harambasics og Mikael Hesslunds timer (215 t, besluttet holdt utenfor); 59 dugnadstimer før 2024-04-01 (før Kulturminnefondets periode).

