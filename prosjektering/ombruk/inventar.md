# Bygningsdeler utenom tømmer – oversikt for ombruk

Oversikt over bygningsdeler i Fjordgata 30, utenom det bærende tømmeret, som kan bevares, ombrukes eller må leveres som avfall. Den er en del av mulighetsstudien for ombruk (Enova). Tømmeret er kartlagt for seg: se `README.md` og `stokker_bilder.csv` i denne mappen.

Laget 2026-12-20 fra dokumentene i repoet, og revidert samme dag etter avklaringer fra byggherren (de gamle bodene, 3.–5. etasje). Det er ikke målt eller telt noe på stedet for denne oversikten.

## Slik leses tabellene

- **Mengde** har enhet og kilde (fil og linje, tegning eller bilde). Står det **anslag**, er tallet regnet eller telt fra en tegning eller et bilde, og det står hvordan. Står det **ikke kartlagt**, finnes ikke mengden i kildene, og det står hva som må måles eller telles.
- **Planlagt bruk** er én av fem: *blir stående*, *tas ned og settes tilbake*, *ombrukes et annet sted i bygget*, *tilbys andre*, *leveres som avfall*. Der kildene ikke avgjør det, står det **ikke avklart**, med et forslag merket «forslag».
- **TG** er tilstandsgrad fra tilstandsanalysen fra 2023 (0 er best, 3 er verst).
- Tilstanden gjelder da kilden ble laget. I 2026 er mye av den senere innredningen tatt ned for å avdekke konstruksjonen til kartleggingen, så det som står fra 2023 kan være endret.

### Kilder og forkortelser

| Forkortelse | Fil |
|---|---|
| TA | `bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt` (tilstandsanalyse nivå 1, med vindusskjema) |
| OK23 | `bakgrunn/2023-07-06_rammesoknad_kontor_beskrivelse.txt`, linje 183–1490: ombrukskartlegging på nivå rammesøknad for kontorprosjektet (SAAHA, 22.06.2023). Tekstuttrekket har brutt kolonneoppsett, så tall som ikke står entydig på sin rad er merket. Originalen («230622 Ombrukskartlegging.pdf») ligger på Drive i fillista fra 01.12 og er ikke lest. |
| F23 | `bakgrunn/2023-07-06_rammesoknad_kontor_vedlegg_F.txt` (følgebrev, Byantikvarens innspill om fasaden) |
| RT | `bakgrunn/2026-12-17_rammetillatelse_minilager.md` |
| KMF | `bakgrunn/2026-07-02_kmf_omdisponering_innvilget.md` |
| EK | `bakgrunn/enova/energikartlegging_v2/energikartlegging_v2.md` |
| EP | `bakgrunn/2026-11-27_epostkorrespondanse_riving_kjeller_okt_nov.md` |
| SM13 | `referat/2026-10-20_statusmote_13.md` |
| SM14 | `referat/2026-11-24_statusmote_14.md` |
| E-01 til E-04 | `tegninger/2026-05-12_E-0x_fasade_*_eksisterende.png` (fasader, eksisterende) |
| E-06 til E-08 | `tegninger/2026-09-24_E-0x_fasade_*_planlagt.png` (fasader, planlagt) |
| Kjeller | `prosjektering/kjeller/` (notater, antakelser AN, mengder, kilder) |
| Bilder | `temp/bilder/processed/<filnavn>` (bildebasen, ikke i git) |

**Befaringene 11.03.2026 og 11.04.2026:** I `historikk.md` står de bare som estimerte arbeidsøkter med rådgiver for ombrukskartlegging (merket (E), fra `bakgrunn/2026-06-19_arbeidsokter_kmte.md`). Det finnes ikke notater, referat eller mengder fra dem i repoet. Statusmøtene 13.03 og 14.04 sier bare at ombrukskartleggingen venter.

**Hva rammetillatelsen sier:** Fasader og tak skal rehabiliteres skånsomt. Hovedkonstruksjonen bevares så langt det er teknisk mulig, og fasadeendringene er de samme som i rammetillatelsen fra 2023 (RT linje 98). Byantikvaren ønsket i 2023 at lemmene i lasteportene beholdes, og at åpningene mot elva i de to nederste etasjene åpnes igjen (F23 linje 63–72). Tilskuddet fra Kulturminnefondet forutsetter at opprinnelige og eldre paneler, gulvplater, himlinger og interiør i kjeller og 1. etasje tas vare på, og at så lite som mulig skiftes ut (KMF linje 21 og 25).

## 1. Murverk og stein

| Bygningsdel | Hvor | Mengde | Kilde | Tilstand | Planlagt bruk |
|---|---|---|---|---|---|
| **Natursteinsmur, tverrmuren** (tørrmur av skifer) | Kjeller, på tvers ca. 2/3 inn fra Fjordgata | Ny kjellervegg mot muren: 11,6 m. Synlig høyde 0,8–1,15 m over overflaten. Bredden er usikker (0,4–2,1 m). | Kjeller: `mengder.md` linje 15, `notat_natursteinsmur.md` linje 32 og 109 | Står, foten er ikke sett. Løs stein langs foten. | **Blir stående**, med ny betongvegg på innsiden (`notat_natursteinsmur.md` linje 39). Byantikvaren avslo utvidelse utenfor muren. |
| **Natursteinsmur, langveggene** (tørrmur av skifer, betongvegg fra 1983 foran deler av vestveggen) | Kjeller, mot Fjordgata 28 og 32 | 2 × 19,0 m mot ny kjellervegg. Høyde opptil ca. 1,5 m til bunnen av gropa. | Kjeller: `mengder.md` linje 16, `notat_natursteinsmur.md` linje 110–112 og 132 | Foten er ikke sett. TA kaller gråsteinsmuren mot øst «uten vesentlige mangler» (TA linje 420–422). | **Blir stående**, understøpes i seksjoner (`notat_natursteinsmur.md` linje 130–133) |
| **Natursteinsmur, sydveggen** (tørrmur av skifer, betong øverst) | Kjeller, mot Fjordgata | 17,05 m lang, ca. 0,34 m tykk, ca. 2,25 m høy etter understøping | Kjeller: `mengder.md` linje 17, AN87 i `antakelser.md` linje 118, `notat_natursteinsmur.md` linje 111 og 132 | Foten er ikke sett | **Blir stående**, understøpes |
| **Natursteinsmur som demonteres** | Kjeller, akse E–G (trappesonen mot nordøst) | Ca. 5,3 m lengde. En pris fra entreprenør har «Demontering av deler av tørrmur» 25 m². **Anslag** 8,5–15 m³ stein: 25 m² × 0,34–0,6 m tykkelse (`uv run scripts/ombruk_inventar.py areas`). | Kjeller: `notat_gravedybde_koter.md` linje 109, `notat_natursteinsmur.md` linje 44, `kilder.md` linje 878 | Ikke vurdert | **Ikke avklart.** Forslag: steinen **ombrukes et annet sted i bygget**, for eksempel til å bygge opp igjen synlig murliv eller som fotstein. Berører Riksantikvarens vurdering. |
| **Løs stein langs foten av tverrmuren** | Kjeller, innenfor tverrmuren | Anslagsvis 5–15 m³ (anslaget står i kilden) | Kjeller: AN23 i `antakelser.md` linje 54. SM14 linje 25. | Store steiner, flyttet fra området mot Fjordgata høsten 2026 | **Ombrukt et annet sted i bygget** (lagt som fundament langs foten for å stabilisere muren). Om de må flyttes igjen før graving, avgjøres med RIB. |
| **Heller og annen naturstein** (trapper, murfot, belegg) | – | **Ikke kartlagt.** Ingen kilde nevner heller. Må sjekkes ved befaring: se etter heller i kjelleren, under brygga og ved inngangene. | – | – | – |
| **Tegl i fyllmassene** (tegl, ildfast tegl) | Kjeller, i massene som er gravd ut | **Ikke kartlagt.** Inngår i ca. 200 m³ masser i dunge (AN22). Må sorteres og telles eller veies hvis den skal tas ut. | EP linje 1038. Kjeller: `beskrivelse/G-01_graving_og_masser.md` linje 22, AN22 i `antakelser.md` linje 53 | Yngre fyll, omrørt | **Leveres med massene** (avfall). Dungen skal ligge til Riksantikvaren har kunnet etterprøve den. |
| **Teglkonstruksjon utenfor kjelleren** (rund, oppmurt, en slags eldre varmeovn, opplyst av byggherren 2026-12-21) | Utenfor kjelleren | 1 stk. Størrelse ikke kartlagt. | Kjeller: `notat_bilder_graving.md` linje 26 (bilde 20261123_143713, 20261124_135735). Hva den er, og bruken av teglet: opplyst av byggherren 2026-12-21: «dette er en slags varmeovn som ikke er spesielt interessant ifølge BYA sine tilbakemeldinger på div befaringer. Teglet er brukandes som fyllmasse på bakken.» | Ikke vurdert. Teglet kan brukes som fyllmasse på bakken (opplyst av byggherren 2026-12-21). | **Ikke avklart.** Forslag: teglet **ombrukes et annet sted i bygget** som fyllmasse på bakken (opplyst av byggherren 2026-12-21). Byantikvaren har ifølge byggherren ikke regnet den som spesielt interessant på befaringene. |
| **Piper** (murte) | – | Ingen registrert. TA nevner ingen piper. Et kostnadsestimat har posten «Murte piper og ildsteder» som «ikke aktuelt». | `bakgrunn/kjeller/2025-08-28_ruta_estimat_rev1.md` linje 43 | – | – |

## 2. Vinduer, dører, porter og lemmer

Vindusskjemaet i TA (linje 3424–3834) har 33 vinduer: N-V1–N-V19 på nordgavlen og S-V1–S-V14 på sørgavlen, pluss ytterdørene YD-1–YD-4. Det stemmer per etasje med tellingen på fasadetegningene E-03 og E-04 (2, 12, 7, 4, 4 og 4 fra kjeller til 5. etasje). Teksten i TA sier «34 vindu» (linje 1557), og avviket er ikke forklart. Langfasadene mot øst og vest har ingen vinduer eller dører (E-01, E-02). Telling: `uv run scripts/ombruk_inventar.py count`.

| Bygningsdel | Hvor | Mengde | Kilde | Tilstand | Planlagt bruk |
|---|---|---|---|---|---|
| **Vinduer, nordgavl** | Mot elva, kjeller–5. etasje | 19 stk (N-V1–N-V19) | TA linje 3430–3592. Telt på E-04. | Varierer. Ingen opprinnelige vinduer, men de øverste etasjene har vinduer fra ca. 1900 (TA linje 59–60). Produksjonsår 1977, 1988 og 2016 på noen, resten ukjent. 6 av alle vinduene har TG 1, de andre 28 trenger utbedring eller utskifting (TA linje 1573–1577). | De fleste **blir stående** og restaureres (OK23 linje 620, 645). **Anslag:** ca. 6 vinduer faller bort eller blir dør eller lemme (19 på E-04, 13 på E-08), bl.a. de to i de gjenlukkede portåpningene i 1. etasje. Forslag for dem: **ombrukes et annet sted i bygget** eller **tilbys andre**. |
| **Vinduer, sørgavl 2.–5. etasje** | Mot Fjordgata | 10 stk (S-V1–S-V10) | TA linje 3593–3705. Telt på E-03. | S-V7–S-V10 er fra 2010, S-V1–S-V6 har ukjent årstall. Tilstanden per vindu er ikke entydig i uttrekket av skjemaet. | **Blir stående** (samme plassering på E-07 som på E-03) |
| **Butikkvinduer, sørgavl 1. etasje** (fastkarm, 1-lags glass) | Mot Fjordgata | 4 stk (S-V11–S-V14), 210 × 200 og 135 × 200 cm | TA linje 3707–3729, 3767–3774 | Ikke entydig i uttrekket av skjemaet. Skjemaet bruker «funksjonelt» og «i god stand» om vinduene i denne delen (TA linje 3776–3783). | **Anslag:** erstattes av nye glassdører (E-07 har andre åpninger enn E-03). Forslag: **tilbys andre**. |
| **Ytterdører, sørgavl 1. etasje** | Mot Fjordgata | 4 stk (YD-1–YD-4), 100 × 200 og 130 × 210 cm | TA linje 3731–3753, 3785–3798 | To Nordan-dører og to dører med glassfelt, funksjonelle | **Anslag:** erstattes (E-07). Forslag: **ombrukes et annet sted i bygget** (bod, teknisk rom, kjeller) eller **tilbys andre**. |
| **Lemmer og porter** (labankdører av tre, to innadslående fløyer, smijernshengsler) | Nordgavl kjeller (2 lemmer og 1 port brukt som dør) og 2.–5. etasje, sørgavl 2.–5. etasje | 19 åpninger: 3 i kjeller og 4 i hver av 2.–5. etasje. Telt på E-03 og E-04: 2 per etasje på hver gavl. | TA linje 1505–1528, 1600–1606, 1630–1773. OK23 linje 600–795. Bilde 20230113_133917. | TG 2–3. Preget av alder og slitasje, men i grei stand. Sørlemmene er kledd med moderne dobbelfals utvendig. Ikke i bruk. | **Blir stående** og restaureres. Byantikvaren vil at lemmene beholdes (F23 linje 68–70). E-08 viser 12 lemmer på nordgavlen mot 10 i dag. **Anslag:** 2 nye lemmer i 1. etasje der portene er gjenlukket. Forslag: lag dem av ombrukte bord fra bygget. |
| **Innerdører** | Alle etasjer | 64 stk: 1 i kjeller, 18 i 1. etasje, 43 i 2. etasje (av dem 21 dører til minilagerboder), en tofløyet labankdør i 3. etasje, ingen i 4. og 1 i 5. etasje | TA linje 2019–2023, 2114–2150 | Branndører og bod-dører relativt nye og uten avvik. De andre er av ulik alder, funksjonelle, TG 2. | Delvis **ombrukt et annet sted i bygget**: dører fra demonterte boder i 2. etasje er brukt i toalett og lunsjrom i 1. etasje (EP linje 776). Forslag for resten: bod-dørene og branndørene **ombrukes et annet sted i bygget** i nytt minilager hvis mål og brannklasse passer. Labankdøren i 3. etasje **blir stående** eller settes inn igjen. **Ikke kartlagt** hvor mange som står igjen etter demonteringen i 2026: må telles. |
| **Overlys** (takluke med buet glass) | Tak | 1 stk, karmmål 67 × 67 cm | TA linje 2634–2653 | TG 3, hengsel løs, lekker | **Leveres som avfall** (OK23 linje 1161: nye overlys) |

## 3. Gulv, panel og himlinger

| Bygningsdel | Hvor | Mengde | Kilde | Tilstand | Planlagt bruk |
|---|---|---|---|---|---|
| **Grove gulvbord** | Kjeller (U1) | 515 m² (TA). Kalkylene har 568 m², en pris fra entreprenør 75 m². | TA linje 2172–2189. Kjeller: `kilder.md` linje 878–879 og 896, `avklaringer.md` linje 99. | TG 3. Ubehandlet. | Fjernet i kjellersonen høsten 2026. De var dårlige og for små til å brukes i vegger (SM14 linje 24). **Leveres som avfall.** **Ikke kartlagt** om det ligger gulvbord igjen utenfor kjellersonen. |
| **Laminat og gulvbelegg** | 1. og 2. etasje | **Ikke kartlagt** som eget areal. 1. etasje har nesten bare laminat og belegg. | TA linje 2197–2226, 2250–2275 | TG 3, over levetiden | **Leveres som avfall** (OK23 linje 907). **Ikke kartlagt** om det ligger eldre gulvbord under, og hvor mye. Det må sjekkes med hulltaking. |
| **Tregulv, 2. etasje** | 2. etasje | Ca. 100 m² lakkert tregulv og ca. 70 m² ubehandlet, grovt tregulv | TA linje 2266–2272 | TG 3, slitt | **Ikke avklart.** Forslag: tas opp og **ombrukes et annet sted i bygget** (gulv eller kledning i boder), i tråd med vilkåret fra Kulturminnefondet. |
| **Tregulv av høvlede bord med not og fjær** | 3., 4. og 5. etasje | 4. etasje ca. 544 m², 5. etasje ca. 550 m². 3. etasje er ikke entydig i kilden (174 eller 389 m²). | OK23 linje 936–1037 (kolonnene er brutt i uttrekket). TA linje 2299–2401. | TG 2. Høy alder, skjevheter, noe råte og hull. Deler er solide. Kartleggingen i 2026 viser at mye av treverket i 3.–5. etasje er skadet (anslagsvis 65–75 % per etasje, opplyst av byggherren 2026-12-20). | **Ikke avklart.** Det er ikke avgjort om 3.–5. etasje repareres på stedet eller plukkes ned og reetableres (`rehabilitering_mot_nytt.md` 2.8). Kjellerberegningene antar nytt bjelkelag i 2.–5. etasje (AN77 i `antakelser.md` linje 108). I begge tilfeller må gulvet opp. Forslag: bord i god stand **tas ned og settes tilbake** på det nye bjelkelaget. Resten **ombrukes et annet sted i bygget** som kledning, eller **tilbys andre**. Det som er råttent, **leveres som avfall**. Andelen brukbare bord må telles når gulvet tas opp. |
| **OSB-plater** (gulv, vegger og himling i minilageret) | 2. etasje | **Ikke kartlagt** | TA linje 2263–2266, 3338–3339 | Provisoriske | **Ombrukt et annet sted i bygget**: plater, stendere og isolasjon fra demonterte boder er brukt til toalett og lunsjrom i 1. etasje (EP linje 443 og 776) |
| **Panel og panelte himlinger** | Himlinger i 2. etasje, innvendig panel i flere etasjer | **Ikke kartlagt.** Må måles per rom før demontering. | TA linje 2476–2497. OK23 linje 1072–1074. | Overflatebehandlet, preget av alder | **Ombrukes et annet sted i bygget**: himling i trebord skal gjenbrukes (OK23 linje 1073–1074). I kjeller og 1. etasje skal paneler, himlinger og interiør tas vare på (KMF linje 21). |
| **Asfaltplater i himlingen** (stubbloftsplater med trebord i skjøtene) | Kjeller | **Ikke kartlagt.** Må måles. | TA linje 2408–2420 | God stand, men ikke egnet som himling i innredet rom | **Ikke avklart.** Forslag: **leveres som avfall** når dekket over kjelleren åpnes. Trebordene i skjøtene kan **ombrukes et annet sted i bygget**. |

## 4. Kledning og tak

Arealene er regnet fra fasadetegningene i målestokk 1:100 med to høydekoter på hver tegning som skala (ca. 18 mm per bildepunkt). Ingen åpninger er trukket fra. Usikkerheten er ca. ±15 %. Regnet med `uv run scripts/ombruk_inventar.py areas`.

| Bygningsdel | Hvor | Mengde | Kilde | Tilstand | Planlagt bruk |
|---|---|---|---|---|---|
| **Trekledning, nordgavl** (stående tømmermannskledning under magebåndet, stående dobbelfals over) | Mot elva | **Anslag** ca. 243 m² brutto: 17,7 × 13,7 m målt på E-04 | TA linje 1785–1803. E-04. | TG 2. Bord løse, lokal råte, rust fra spiker, skjevheter. | **Ikke avklart.** TA anbefaler å demontere kledningen, vindtette og lekte ut og kle på nytt (linje 1815–1822). OK23 sier utskifting (linje 815). Forslag: bord i god stand **tas ned og settes tilbake**, og resten suppleres med bord av samme profil. |
| **Trekledning, sørgavl** (liggende dobbelfals i 1. etasje, stående tømmermannskledning over, magebånd mellom 3. og 4. etasje) | Mot Fjordgata | **Anslag** ca. 205 m² brutto: 17,9 × 11,5 m målt på E-03 | TA linje 1876–1896. E-03. | TG 2. Dobbelfalsen i 1. etasje og tømmermannskledningen ser skiftet ut. Malingen er slitt. | **Ikke avklart.** Samme forslag som for nordgavlen. Magebåndet **blir stående** (E-07). |
| **TRP-plater, vestfasaden** (lakkerte stålplater på punktvise spikerslag) | Langvegg mot Fjordgata 28 | **Anslag** ca. 351 m²: 28,5 × 12,3 m målt på E-02 | TA linje 1862–1875, 3394–3400 | God stand. Bryter med bryggens byggeskikk. | TA anbefaler å fjerne dem og kle med trepanel (linje 1845–1853). E-06 viser «Metalplater» og «Liggende panel». **Ikke avklart** om platene som sitter nå kan brukes. Forslag: **tilbys andre** (de er i god stand), eller **ombrukes et annet sted i bygget** (tak over containerplass, bodvegger). |
| **TRP-plater, østfasaden** | Langvegg mot Fjordgata 32, to felt | **Anslag** ca. 83 m² (24 + 59 m²) målt på E-01 | TA linje 1928–1946. E-01. | God stand | Som vestfasaden |
| **Puss, østfasaden** (rabitzpuss med kalkpuss) | Langvegg mot Fjordgata 32 | **Ikke kartlagt.** Må måles fra E-01 eller på stedet: hele østveggen minus TRP-feltene. | TA linje 1920–1957 | TG 3. Sprekker, avskalling, utbulinger. | **Leveres som avfall** (løs puss pigges ned, TA linje 1954–1957) |
| **Taktekking** (Protan Sernafil, PVC-duk, produsert 1989) | Tak | 572 m² | OK23 linje 1120–1122. TA linje 2581–2605. | TG 2, nær forventet levetid på 40 år | **Leveres som avfall** (eventuelt returordning for PVC). Ny tekking med integrerte solceller (RT linje 100). |
| **Takstein** | – | Finnes ikke. Taket er tekket med takduk. | TA linje 2581 | – | – |
| **Taktro** (bord med not og fjær) | Tak | **Ikke kartlagt.** Omtrent like stort som taktekkingen. | TA linje 2539–2540, 2615 | Preget av alder | **Blir stående**, og skiftes der det trengs (TA linje 2615) |
| **Takrenner og nedløp** (sink og lakkert stål) | Takfot og fasader | 64 m takrenne og 75 m nedløp | OK23 linje 1202–1206 (uttrekket er brutt, men tallene står samlet). TA linje 2660–2680. | TG 3. Lekker, skjøter glidd fra hverandre. | **Leveres som avfall** (metall til gjenvinning). Skiftes til antikvarisk riktig utførelse (OK23 linje 1182–1183). |

## 5. Beslag, smijern og heiseinnretning

| Bygningsdel | Hvor | Mengde | Kilde | Tilstand | Planlagt bruk |
|---|---|---|---|---|---|
| **Heisehjul av tre** med kjetting viklet på akselen | Øverste etasje (taksperrer synlige i bildet), trolig 5. etasje | 1 stk (bilde) | Bilde 20230113_140320 | Ser helt ut i bildet. Ikke vurdert. | **Ikke avklart.** Forslag: **blir stående** som del av bryggens historie, eventuelt vist fram. |
| **Elektrisk vinsj** (støpejern, tannhjul og wiretrommel) med trinser i bjelkelaget | Samme sted som heisehjulet | 1 vinsj og minst 3 trinser (telt i bildet) | Bilde 20230113_140459. EK linje 341: egen kurs for «talje i 5.etg». | Ikke vurdert. Kursen var i bruk i 2023. | **Ikke avklart.** Forslag: **blir stående**. Kan også brukes til å heise materialer gjennom lemmene i byggeperioden, etter kontroll. |
| **Takoppbygg over lemmeaksene** (trolig heisehus eller heisebom) | Mønet ved begge gavlene | **Anslag** 2 stk: ett ved hver gavl på E-01 og E-02, det på sørgavlen også på E-03 | E-01, E-02, E-03. E-07 og E-08 viser dem fortsatt. | Ikke kartlagt. Funksjonen er ikke bekreftet. | **Blir stående** (tegnet på planlagte fasader) |
| **Smijernshengsler på lemmer og porter** | Alle lemmer og porter | **Ikke kartlagt.** Må telles per fløy (19 åpninger med 2 fløyer hver). | TA linje 1524, 1638–1756 | Rust, malt | **Blir stående** med lemmene, restaureres |
| **Skåter, kroker og løkker av smijern** | Porter og bjelkelag ved lemmene | **Ikke kartlagt.** Bildene viser en skåte på en labankdør, en krok i en bjelke og en rad tauløkker over lemmene. Må telles. | Bilder 20230112_144250, 20230112_144846, 20230113_133917 | Rust, ser hele ut | **Ikke avklart.** Forslag: **blir stående**, eller **tas ned og settes tilbake** etter rens. |
| **Kryssavstivere i stål** | Under brygga | **Ikke kartlagt** | TA linje 39–40 | God stand | **Blir stående** |

## 6. Trapper, innredning og tekniske deler

| Bygningsdel | Hvor | Mengde | Kilde | Tilstand | Planlagt bruk |
|---|---|---|---|---|---|
| **Innvendige tretrapper** (vanger og trinn av tre) | 1.–4. etasje | 7 trapper: 2 fra 1. etasje (D190, D156), 2 fra 2. etasje (D123, D165), 2 fra 3. etasje (O186, O124), 1 fra 4. etasje | TA linje 2773–2868, 2946–2953 | Ikke opprinnelige, men gamle. TG 2–3. Trappen i O186 kan ikke brukes. Rekkverk mangler. | OK23: trappene erstattes (linje 1270, 1319, 1344). Minilagerprosjektet har nye trappesjakter (AN77). **Ikke avklart** for disse trappene. Forslag: trinn og vanger i god stand **ombrukes et annet sted i bygget** (benker, hyller, kledning). Resten **leveres som avfall**. |
| **Kjøkkeninnredning** (over- og underskap, MDF og finer) | 1. og 2. etasje (O110 med flere) | **Ikke kartlagt** (ikke beregnet i OK23) | OK23 linje 1185–1250. TA linje 3325–3327. | Funksjonell, slitt | Minikjøkken er flyttet ned til 1. etasje (EP linje 860) og **ombrukes et annet sted i bygget** (lunsjrom). Resten: forslag **tilbys andre**. |
| **Panelovner** | Alle utleide lokaler | **Ikke kartlagt.** Må telles. | EK linje 318 | De fleste fra 1980-tallet eller nyere | 2 stk er **ombrukt et annet sted i bygget** i lunsjrommet (EP linje 443). Bygget får vannbåren varme (EK linje 809). Resten: forslag **tilbys andre**. Radiatorer finnes ikke i kildene. |
| **Varmtvannsberedere** | Kjøkken og toaletter | Minst 3 (en OSO på ca. 3 kW, «et par» små) | EK linje 314–316 | God stand | **Ikke avklart.** Forslag: **ombrukes et annet sted i bygget** (lunsjrom, teknisk rom). |
| **Lysarmaturer i tak** | 2. etasje | **Ikke kartlagt** | `bakgrunn/2026-10-16_kristian_statusoppdatering.md` linje 28 | – | Tatt ned høsten 2026 og **levert som avfall** (container for elektrisk avfall) |
| **Annet elektrisk utstyr** | Hele bygget | **Ikke kartlagt** | `bakgrunn/2026-08-25_sammenstilling_fremdrift_sommer_2026.md` linje 136. OK23 linje 1449–1452. | Blanding av nytt og gammelt | Utstyr som kan brukes igjen, er demontert og tatt vare på sommeren 2026. Hva og hvor mye er ikke registrert. Resten skiftes. |
| **Sprinkleranlegg og brannslangeskap** | Alle etasjer | **Ikke kartlagt** | OK23 linje 1410–1415. EP linje 1126. | Fungerer | OK23: stor sannsynlighet for utskifting. **Ikke avklart.** Rør **leveres som avfall** (metall til gjenvinning) hvis anlegget skiftes. |

## 7. De gamle bodene, lettveggene og innredningen fra tidligere bruk

Bodene og lettveggene som sto i bygget fra tidligere bruk, var permanente installasjoner. De er undersøkt i kartleggingen og tatt ned for å komme til tømmerveggene og etasjeskillet bak, og mye av materialet fra dem er brukt videre i bygget, blant annet til varmebod for arbeiderne (opplyst av byggherren 2026-12-20). Før 2026 var 1. og 2. etasje brukt til kontorer, butikklokaler, selskapslokaler og boder (EK linje 256–257).

| Bygningsdel | Hvor | Mengde | Kilde | Tilstand | Planlagt bruk |
|---|---|---|---|---|---|
| **Minilagerboder** (lettvegger, OSB-plater, stendere, isolasjon og bod-dører) | 2. etasje | 21 bod-dører i 2023 (TA). Veggareal og antall boder **ikke kartlagt**. | TA linje 2126–2131. EP linje 776. | Provisoriske, men hele | **Ombrukt et annet sted i bygget.** Materialene fra bodene ved kortklubben er brukt til toalett og varme- og lunsjrom i 1. etasje (EP linje 776; SM13 linje 143: «gjenbruk av 2 panelovner, isolasjon, osb-plater og stendere»). |
| **Utleide boder og bod i butikklokalet** | 1. etasje og kjeller | **Ikke kartlagt** | `bakgrunn/2026-08-25_sammenstilling_fremdrift_sommer_2026.md` linje 69. `referat/2026-07-01_statusmote_08.md` linje 124. | Ikke registrert | **Ombrukt et annet sted i bygget** der materialet var brukbart (opplyst av byggherren 2026-12-20). Hva som ble brukt fra hvilken bod, er ikke registrert. |
| **Lettvegger og veggplater fra senere ombygginger** | 1. etasje, også mot tømmerkassen mot Fjordgata 32 | **Ikke kartlagt** | `bakgrunn/2026-08-25_sammenstilling_fremdrift_sommer_2026.md` linje 30 og 128. `stotte/2026-11-30_kmf_sluttrapport.md` linje 75. | Ikke registrert | Tatt ned så tømmerveggene kunne kartlegges. Plater, stendere og dører er **ombrukt et annet sted i bygget** (`stotte/2026-11-30_kmf_sluttrapport.md` linje 87: toalett og oppholdsrom «bygget med plater og dører fra demonteringen»). Resten er sortert og levert (`avfall/README.md`). |
| **Toalett, varmebod og oppholdsrom for arbeiderne** (bygget av materialene over) | 1. etasje | 1 toalettrom, 1 varmebod med minikjøkken og lunsjplass, 1 kontor eller arbeidsplass. Mengden materiale som er brukt, er **ikke kartlagt**. | SM13 linje 87 og 143. SM14 linje 71. `stotte/2026-11-30_kmf_sluttrapport.md` linje 87. | I bruk | **Ombrukt** i byggeperioden. Når rommene ikke trengs lenger, brukes materialet igjen i bygget eller tilbys andre (`strategi.md`, avsnitt 3.4). |

## Det som må måles eller telles

Sortert etter hvor mye det betyr for ombruken:

1. **Tregulv i 2.–5. etasje:** andel bord som kan brukes igjen (bredde, tykkelse og lengde), telles når gulvet tas opp. Areal i 3. etasje.
2. **Trekledning på gavlene:** areal netto for åpninger, og andel bord som tåler demontering.
3. **Innerdører, lemmer og beslag:** hvor mange dører som står igjen etter demonteringen i 2026, med mål og brannklasse. Hengsler, skåter og kroker per lemme.
4. **Natursteinsmuren i akse E–G:** høyde og tykkelse der den skal demonteres, slik at steinvolumet kan regnes.
5. **Panel og himling** per rom i kjeller og 1. etasje (vilkåret fra Kulturminnefondet), og asfaltplatene i kjelleren.
6. **Heiseinnretningen:** etasje, mål, tilstand og om vinsjen virker.
7. **Puss på østfasaden**, taktro, panelovner, kjøkkeninnredning og elektrisk utstyr.
8. **Heller og annen naturstein:** sjekk om det finnes noe.
9. **Materialene fra de gamle bodene:** hva som er brukt i toalett, varmebod og oppholdsrom (plater, stendere, dører, isolasjon, panelovner), så det kan føres i ombruksregisteret.

## De viktigste ombruksmulighetene

- **Tregulvet i 3.–5. etasje**, opptil ca. 1 100 m² i 4. og 5. etasje alene. Gulvet må opp både når bjelkelaget skiftes og hvis etasjene plukkes ned og reetableres, og bord i god stand kan legges tilbake eller brukes som kledning i boder.
- **Materialene fra de gamle bodene og lettveggene** er allerede brukt i bygget, til toalett, varmebod og oppholdsrom for arbeiderne (avsnitt 7).
- **Lemmer, porter og vinduer** blir stående og restaureres i stedet for å skiftes. Ca. 6 vinduer på nordgavlen og 4 butikkvinduer og 4 ytterdører på sørgavlen blir til overs og kan brukes i bygget eller gis bort.
- **Natursteinen fra akse E–G** (anslag 8,5–15 m³) og steinen som allerede er lagt langs muren, kan brukes i bygget i stedet for ny stein eller betong.
- **TRP-platene** (anslag ca. 430 m² på vest- og østfasaden) er i god stand. De kan gis bort eller brukes til sekundære formål i stedet for å bli metallavfall.

## Usikkerhet

- Det meste av tilstanden er fra 2023. Bygget er ryddet og delvis åpnet for kartlegging i 2026, så noe kan være tatt ned.
- Tekstuttrekket av ombrukskartleggingen fra 2023 (OK23) har brutt kolonneoppsett. Tallene for tregulv og takrenner er lest der de står samlet, men kolonnen de hører til er ikke sikker. Original-PDF-en ligger på Drive og er ikke lest.
- Hvilke vindus-ID-er som faller bort, går ikke fram av skjemaet, fordi det ikke viser plasseringen. Tellingen bygger på tegningene.
- Kildene sier ikke hvilken etasje heiseinnretningen står i. «Talje i 5.etg» og taksperrene i bildet peker mot 5. etasje.
