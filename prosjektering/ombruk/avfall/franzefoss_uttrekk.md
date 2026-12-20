---
tittel: Avfall fra Fjordgata 30 levert til Franzefoss – uttrekk fra kundeportalen
kilde: Franzefoss kundeportal (https://kundeportal.franzefoss.no/Gjenvinning/avfallsrapport1/), Power BI-rapporten «Avfallsrapport»
hentet: 2026-12-20
script: scripts/franzefoss_fetch.py
---

# Avfall fra Fjordgata 30 levert til Franzefoss

Uttrekket ble gjort i Franzefoss sin kundeportal 20.12.2026, med innlogging som KodeWorks Eiendom AS. Tabellen over alle leveranser står i `franzefoss.csv` (én rad per veiing), containerturene med transportutslipp står i `franzefoss_transport.csv`, og rådataene ligger i `portal/franzefoss_ordrelinjer.json`. Alle lages på nytt med `uv run scripts/franzefoss_fetch.py`. Klimatallene ble hentet i en ny kjøring samme dag (se [Klimaregnskapet](#klimaregnskapet)). Ordrelinjene og mengdene var de samme som i første kjøring.

## Hva som ble hentet, og hvordan

- Portalen har tre sider under Gjenvinning: Avfallsrapport, Ordre og Fakturaer. Ordresiden viser bare ordrer fra de siste tre månedene, og den viser ikke vekt. Avfallsrapporten er en innebygd Power BI-rapport med hele historikken, og den er kilden her.
- Scriptet logger inn med vanlig brukerinnlogging (Azure AD B2C) og leser rapportens datasett med de samme spørringene som rapporten selv bruker. Spørringen henter alle ordrelinjer kunden har tilgang til, uten dato- eller fakturafilter. Bare lesing er brukt.
- Kunden har én kunde-ID (KODEWORKS EIENDOM AS, 10007330), én kontrakt (Fjordgata 30, 120133) og én henteadresse (Fjordgata 30, 7010 Trondheim). Andre anlegg eller adresser finnes ikke i portalen.
- Portalen ga 184 ordrelinjer. 36 av dem er avfall veid i kg, én linje per veieseddel. De andre 148 er tjenester og avgifter målt i stykk eller dager, som containere, bur til EE-avfall, bompenger, leie av gate, CO2-avgift og hengelås. De er ikke med i tabellen.
- Alle 184 linjene har status «Fakturert». Leveranser som ikke er fakturert ennå (etter 09.12.2026), kommer med ved neste kjøring.

## Kolonner i `franzefoss.csv`

| Kolonne | Innhold |
|---|---|
| `dato` | Ordredato (leveringsdato) |
| `behandlingsdato` | Franzefoss sin behandlingsdato. Den er lik ordredatoen på alle linjer unntatt én (16.06.2025 mot 17.06.2025). |
| `fraksjon` | Avfallstype slik Franzefoss skriver den |
| `varenummer` | Franzefoss sitt varenummer |
| `avfallskode` | Avfallskode etter NS 9431 (kalt «Gruppe» i rapporten) |
| `serie` | Hovedgruppe etter NS 9431 (kalt «Seriekode» i rapporten) |
| `mengde_kg` | Veid mengde |
| `behandling` | Behandlingsmåten Franzefoss oppgir |
| `mottak` | Anlegget avfallet ble levert til. Feltet er tomt på to linjer. |
| `sted_eller_ordre` | Ordrenummer og ordrenavn |
| `ordrelinje` | Linjenummer i ordren |
| `veieseddel` | Veieseddelnummer fra Franzefoss sitt veiesystem |
| `veieseddel_ekstern` | Eksternt veieseddelnummer der det finnes |
| `fakturadato` | Fakturadato |
| `co2_utslipp_kg` | Utslipp i Franzefoss sitt klimaregnskap, kg CO₂-ekvivalenter. Portalen lagrer tallet i tonn, og scriptet regner om til kg. |
| `co2_gevinst_kg` | Klimagevinst i Franzefoss sitt klimaregnskap, kg CO₂-ekvivalenter |
| `kilde` | Kilde og dato for oppslaget |

`franzefoss_transport.csv` har én rad per containertur som har transportutslipp: `dato`, `tjeneste` (containertypen), `varenummer`, `antall`, `drivlinje` (diesel, gass eller elektrisk), `co2_utslipp_kg`, `sted_eller_ordre`, `ordrelinje` og `kilde`. Kostnader er ikke hentet.

## Periode

Den første leveransen er fra 17.06.2025, og den siste er fra 09.12.2026. Fra juni 2025 til april 2026 er det ingen leveranser. Portalen har ingen data fra før juni 2025.

## Sum per fraksjon

| Avfallskode | Fraksjon | Behandling | Leveranser | kg |
|---|---|---|---:|---:|
| 1141 | Rent Trevirke | Forbrenning med energiutnyttelse | 21 | 52 720 |
| 1142 | Behandlet Trevirke | Forbrenning med energiutnyttelse | 1 | 2 140 |
| 1599 | Blandet EE-avfall | Materialgjenvinning | 1 | 760 |
| 1615 | Gips | Deponering | 4 | 12 720 |
| 1617 | Mineralull | Deponering | 6 | 1 700 |
| 9912 | Blandet avfall | Forbrenning med energiutnyttelse | 3 | 4 400 |
| | **Sum** | | **36** | **74 440** |

## Sum per år

| År | Leveranser | kg | Fraksjoner |
|---|---:|---:|---|
| 2025 | 1 | 2 140 | Behandlet Trevirke |
| 2026 | 35 | 72 300 | Rent Trevirke 52 720, Gips 12 720, Blandet avfall 4 400, Mineralull 1 700, Blandet EE-avfall 760 |

## Behandling og sorteringsgrad

| Behandling | kg | Andel |
|---|---:|---:|
| Forbrenning med energiutnyttelse | 59 260 | 79,6 % |
| Deponering | 14 420 | 19,4 % |
| Materialgjenvinning | 760 | 1,0 % |

Sorteringsgraden er 94,1 %. Den er regnet som andelen som ikke er blandet avfall: (74 440 − 4 400) / 74 440. Det er samme definisjon og samme tall som i Franzefoss sin rapport. Bare EE-avfallet (1,0 %) går til materialgjenvinning. Trevirket går til forbrenning med energiutnyttelse, og gips og mineralull går til deponi.

## Klimaregnskapet

**Hva portalen sier om regnskapet.** Siden «Klimaregnskap» i portalen har denne forklaringen (avskrift fra skjermbildet `temp/image2.png`):

> Klimaregnskapet tar utgangspunkt i livsløpet til avfallet fra det oppstår til det er sluttbehandlet. Det er basert på egne utslippsfaktorer pr avfallstype. Faktorene er hentet fra klimaregnskapssystemet Asplan Viak laget på oppdrag fra Norsk Industri. Utslipp fra transport er basert på standard kjørelengde og standard utslippsfaktorer pr biltype.
>
> Klimagevinsten sammenlikner utslippet til avfallet med å produsere materielt på nytt. Feks vil materialgjenvunnet metall ha et lavere klimautslipp en å produsere nytt metall. Forskjellen i utslipp registreres som en klimagevinst. Forbrenning med energigjenvinning vil gi en lavere gevinst enn materialgjenvinning, og avfall til deponi gir ingen gevinst.

**Hva som er hentet.** Datasettet har utslipp og klimagevinst per ordrelinje (`OrderLine_CO2Emission` og `OrderLine_CO2Gain`, i tonn CO₂-ekvivalenter). Avfallslinjene har utslipp og gevinst, og containerlinjene har transportutslippet. Scriptet henter også faktorene bak tallene (tabellen `FGJ CO2EmissionFactor`) for varenumrene i ordrelinjene, og drivlinjen til bilene (`FGJ Vehicle`, uten registreringsnummer).

**Faktorene.** Utslippet på hver avfallslinje er veid mengde ganger faktoren for varenummeret. Det er kontrollert for alle 36 linjene. Faktorene var de samme hver dag fra 01.01.2022 til 31.12.2026 (første kjøring, som hentet faktorene per dag).

| Varenummer | Fraksjon | Utslipp, kg CO₂-ekv. per tonn | Klimagevinst, kg CO₂-ekv. per tonn |
|---|---|---:|---:|
| 1141100A | Rent Trevirke | 1 468,79 | 930,01 |
| 1142100A | Behandlet Trevirke | 1 468,79 | 3 534,02 |
| 1599100A | Blandet EE-avfall | 1 427,67 | 0 |
| 1615100A | Gips | 9,28 | 0 |
| 1617100A | Mineralull | 15,93 | 0 |
| 9912100A | Blandet avfall | 1 322,18 | 568,34 |

Transportfaktoren er per containertur: 51,91 kg CO₂-ekv. for dieselbil og 44,12 kg for gassbil. 76 av de 86 linjene med åpen eller lukket container har transportutslipp (56 med dieselbil og 20 med gassbil). På åtte av dem er utslippet det dobbelte av faktoren, selv om antallet er 1. De andre ti linjene har ingen bil eller intet utslipp registrert.

**Tallene.** Sum per fraksjon, transporten og tallene for tilskuddsperioden står i `README.md` (blokken «klima», laget av `scripts/ombruk_avfallsbilder.py`), og figuren er `figurer/avfall_klimaregnskap.png`. For alle leveranser er utslippet 87,6 t CO₂-ekv. fra avfallet og 4,2 t fra transporten, og gevinsten er 59,1 t. Trevirket står for 80,6 t av utslippet.

## Sammenligning med skjermbildene fra portalen

Prosjektleder tok tre skjermbilder i portalen samme dag, med perioden 02.01.2025–31.12.2026 og filteret «Fakturert».

1. **Avfallsrapport** (`temp/image0.png`): Rapporten viser de samme seks fraksjonene, de samme mengdene, totalt 74 440 kg, sorteringsgrad 94,1 % og materialgjenvinning 1,0 %. Det er ingen avvik.
2. **Startside** (`temp/image3.png`, lav oppløsning): Startsiden viser 68 760 kg avfall, sorteringsgrad 93,6 %, forbrenning 77,9 %, deponering 21,0 % og materialgjenvinning 1,1 %. Det er 5 680 kg mindre enn summen av veiesedlene. Prosentene stemmer med at alle de 5 680 kg er avfall som går til forbrenning, og at blandet avfall (4 400 kg) er det samme. Kontrollen 2026-12-20 fant årsaken: forskjellen er nøyaktig de to siste leveransene, begge 09.12.2026 (Rent Trevirke, 2 640 og 3 040 kg, fakturert 16.12.2026). Startsiden hadde altså ikke med desember 2026 da skjermbildet ble tatt. Avfallsrapporten og veiesedlene stemmer overens, så tabellen bruker 74 440 kg. Startsiden viser også kostnad (149 956,1 kr, 2,2 kr/kg), som ikke er hentet ut, og klimatall: «CO2 utslipp totalt» 79 tonn, «CO2 utslipp – avfall» 1,15 t CO2-ekv. per tonn og «CO2 gevinst per tonn avfall behandlet» 0,78. Avfallslinjene uten de to leveransene 09.12.2026 gir 79,3 t utslipp av 68 760 kg, altså 1,15 t per tonn, og 53,8 t gevinst, altså 0,78 t per tonn. Startsidens klimatall gjelder altså avfallet uten transporten og uten desember 2026, og de stemmer med de hentede tallene.
3. **Klimaregnskap** (`temp/image2.png`): Siden har ingen mengder i kg. Den viser tre diagrammer: «Tonn CO2 utslipp per avfallskategori» (søyler), «Transportoppdrag pr biltype» (andel diesel, elektrisk og gass) og «CO2 utslipp og gevinst per måned» (t CO2 per tonn), i tillegg til forklaringen som er sitert over. Søylene stemmer med de hentede tallene når fraksjonene slås sammen til Franzefoss sine kategorier: «Bioavfall og slam» er trevirket (rent og behandlet, 80,6 t), «Blandet avfall» 5,8 t, «EE-avfall» 1,1 t og «Masser og uorganisk materiale» gips og mineralull (0,1 t). Kategoriene står ikke i ordrelinjene; sammenslåingen er lest ut av summene. Månedene i linjediagrammet (juni 2025 og april–desember 2026) stemmer med leveransedatoene. Månedsverdiene i det diagrammet er ikke regnet etter, og de er ikke brukt.

## Hva som mangler

- Avfall som ikke er levert til Franzefoss, er ikke med. Det gjelder for eksempel avfall levert av andre aktører, materialer som er solgt eller gitt bort, og materialer som er tatt vare på for ombruk.
- Tjenestelinjene (antall containere og tømminger) er ikke regnet om til volum.
- Kostnadene i datasettet er ikke hentet ut.

## Figurer

Figurene lages fra tabellene, ikke fra skjermbildene, med `uv run scripts/ombruk_avfall_figurer.py` (eller `uv run scripts/build_figures.py --only avfall`). De står i `figurer/` som SVG og PNG.

| Fil | Viser |
|---|---|
| `figurer/avfall_per_maaned` | Levert avfall per måned og fraksjon i tilskuddsperioden, i tonn (stablede søyler) |
| `figurer/avfall_behandling_sortering` | Fordeling på behandling og sorteringsgrad, alle leveranser |
| `figurer/avfall_klimaregnskap` | Franzefoss sitt utslipp og sin klimagevinst per fraksjon, og transporten |
