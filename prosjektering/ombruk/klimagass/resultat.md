# Klimagass: resultat av beregningen

**Kobling:** T220.16

Notatet er resultatet av klimagassberegningen i mulighetsstudien for ombruk og fleksibilitet i Fjordgata 30. Metoden står i `metode.md`. Hele notatet, også teksten, lages av `uv run scripts/ombruk_klimagass.py` fra mengdene i `mengder.csv`, utslippsfaktorene i `faktorer.csv` og valgene og nøkkeltallene i `beregning_inndata.json`, der hver verdi har kilde. De samme tallene står maskinlesbart i `resultat.json`. Tallene skal ikke rettes for hånd: endres en mengde eller en forutsetning, kjøres scriptet på nytt.

Alle tall er i tonn CO2-ekvivalenter (t CO2e) over 50 år, hvis ikke annet står. «Per m²» er delt på byggets bruttoareal, 3 456 m² (seks plan med krypkjelleren, ut til ytterveggen, rad M1.01), som også er arealet til referansebygget i middels og høyt tilfelle. Koder som M5.16 er rad-id i `mengder.csv`: M1 areal, M2 areal i kontorprosjektet, M3 areal til sammenligning, M4 det eksisterende bygget, M5 nye materialer, M7 levert avfall, M8 gjenstående avfall, M9 transport, M10 ombrukt i bygget, M11 ombruk hos andre, M12 tømmer som blir stående, M13 densitet, M14 driftsenergi, M15 bevarte deler med vedlikehold, M16 treverket i 3.–5. etasje.

Dato: 2026-12-20.

## 1. Hovedresultat

Beregningen sammenligner tre scenarioer (metode.md, avsnitt 7.2):

- **Referansen (R):** dagens bygg rives, og det bygges et nytt minilager med samme funksjon, med nye materialer.
- **Rehabilitering uten ombruk (S):** bygget rehabiliteres slik det er planlagt, men alt nytt kjøpes nytt, og det som tas ut, blir avfall.
- **Tiltaket (T):** rehabiliteringen med ombruket av materialer som er kartlagt.

Gevinsten for tema 2 (rehabilitere i stedet for å rive og bygge nytt) er R − S. Gevinsten for tema 1 (ombruk av materialer) er S − T. Samlet gevinst G er R − T. Tema 3 (fleksibilitet) vises for seg og legges ikke til.

**Middels tilfelle (hovedresultatet):** referansen gir 1 644 t og tiltaket 888 t. Samlet gevinst for materialene er 756 t, eller 219 kg CO2e per m² og 46 % av referansen. Med driftsenergi er gevinsten 736 t med norsk strømmiks og 675 t med fjernvarme. Nesten hele gevinsten kommer fra at bygget rehabiliteres.

**Spennet:** samlet gevinst for materialene er −365 t i lavt og 906 t i høyt tilfelle (−105 til 262 kg/m², −58 % til 51 % av referansen). Med driftsenergi etter forutsetningen i hvert tilfelle er spennet −518 til 906 t.

**Lavt tilfelle er et ytterpunkt**, der alle forutsetninger er satt slik at gevinsten blir minst (metode.md 8). Gevinsten er da −365 t for materialene, altså negativ, og −518 t med driftsenergi og europeisk strømmiks, altså negativ. Det krever at alt dette gjelder samtidig: et nytt minilager trenger ikke fundamentene mot kanalen og pelene, det kan bygges med 2 011 m² i stedet for 3 456 m² og med 306 kg CO2e/m², alle mengder i rehabiliteringen ligger i øvre ende av spennet i `mengder.csv` (kolonnen hoy), og strømmen har europeisk utslipp. Forutsetningen om at et nybygg ikke trenger peler, går mot vurderingen i avsnitt 2.3, der et nybygg trolig måtte pelet mer av grunnflaten enn rehabiliteringen. Regnes fundamentene mot kanalen likt i begge også i lavt tilfelle, er gevinsten 162 t.

**3.–5. etasje:** kartleggingen viser at mye av treverket i de øverste etasjene er skadet, anslagsvis 65 % i 3. etasje, 70 % i 4. etasje, 75 % i 5. etasje (HRPs vurdering). Det skadde, ca. 147 m³ med gulvene, må skiftes uansett. Det er ikke avgjort om etasjene repareres på stedet eller plukkes ned og reetableres med ombruk av det uskadde, ca. 67 m³. Hovedtilfellet er nedplukking og reetablering, fordi det er det planene sier, og fordi det gir lavest gevinst. Med reparasjon på stedet er gevinsten 757 t i middels tilfelle, mot 756 t. Valget flytter mest mellom temaene: ved nedplukking hører det uskadde til tema 1 (ombruk), ved reparasjon til tema 2 (rehabilitering). Avsnitt 2.6 har mengdene.

|  | Lav | Middels | Høy |
|:---|---:|---:|---:|
| Referansen R: riving og nytt minilager | 629 | 1 644 | 1 793 |
| Rehabilitering uten ombruk S | 999 | 893 | 893 |
| Tiltaket T: rehabilitering med ombruk | 994 | 888 | 887 |
| **Tema 2: rehabilitering fremfor riving og nybygg (R − S)** | **−370** | **751** | **900** |
| **Tema 1: ombruk av materialer (S − T)** | **5,8** | **5,2** | **6,2** |
| **Samlet gevinst G (R − T), materialer** | **−365** | **756** | **906** |
| – av dette bygging og riving (A1–A5, C) | −403 | 667 | 816 |
| – av dette vedlikehold og utskifting (B2, B4) | 38 | 90 | 90 |
| – per m², kg CO2e/m² | −105 | 219 | 262 |
| – i prosent av R | −58 % | 46 % | 51 % |
| G med driftsenergi, etter forutsetningen i tilfellet | −518 | 736 / 675 | 906 |
| – energiforsyning | strøm, europeisk forbruksmiks | strøm, norsk forbruksmiks / fjernvarme, med norsk strømmiks | lik energibruk (ΔB6 = 0) |
| Fundamentene mot kanalen og pelene | bare i S og T | likt i begge | likt i begge |
| Referansebygget, m² bruttoareal | 2 011 | 3 456 | 3 456 |
| 3.–5. etasje | nedplukking og reetablering | nedplukking og reetablering | nedplukking og reetablering |

Tema 2 og G er nesten like, fordi tema 1 er lite. S og T er 106 t høyere i lavt enn i middels tilfelle, fordi lavt tilfelle bruker øvre ende av mengdespennene, høyere avfallsfaktor for tre og regner klasse O som avfall. Høyt tilfelle bruker de samme mengdene som middels. Gevinsten for B2 og B4 er positiv fordi nøkkeltallet for nybygg har 138 t vedlikehold og utskifting for hele bygget, mens rehabiliteringen har 48 t for det som er kartlagt. B2 og B4 i nøkkeltallet gjelder en hall i én etasje, med hele tak og fasade per m² gulv, og er trolig høyt per m² for et bygg i 6 plan.

Driftsenergien er forskjellen mellom bygget etter tiltakene og et nytt minilager (avsnitt 3.6), regnet på 3 113 m² for begge bygg. Det er bruksarealet etter ombyggingen som energiberegningen gjelder for, og energitallene er per m² av det arealet, så det beholdes her. Arealet for materialene er 3 456 m² bruttoareal ut til ytterveggen. Bruttoarealet har med ytterveggene og areal som ikke regnes som bruksareal; kildene sier ikke hvordan forskjellen på 343 m² fordeler seg. Metoden bruker europeisk strømmiks i lavt tilfelle, norsk strømmiks og fjernvarme i middels, og i høyt tilfelle samme energibruk i begge bygg, slik at driftsenergien ikke endrer gevinsten (metode.md 4.4 og 8.1). Avsnitt 3.6 viser alle energivariantene.

**Tema 1, ombruk av materialer,** gir 5,2–6,2 t. Det meste er det uskadde treverket i 3.–5. etasje, som plukkes ned og settes opp igjen (4,6 t i middels tilfelle). Tallet er lite av tre grunner. Det bevarte tømmeret i kjelleren og 1.–2. etasje ligger i tema 2, fordi det blir stående, og karbonlageret vises på egen linje. Gevinsten hos mottakere av overskuddsmaterialer føres i deres regnskap, og i vårt resultat gir de bare unngått avfallsbehandling. Og nytt konstruksjonsvirke har lavt produksjonsutslipp, så det ombruket sparer, er lite. Stolpene av ombrukt tømmer sparer ca. 0,92 t mot betongsøyler. Ombruksdelen er litt høyere i lavt enn i middels tilfelle fordi avfallsfaktoren for tre er høyere der (20 mot 11 kg/t), så unngått avfall teller mer, og fordi øvre ende av spennet for ytterveggene i 3.–5. etasje gir mer uskadd tømmer å ombruke.

**Tema 3, fleksibilitet (illustrasjon, ikke en del av G):** hver kvadratmeter som slipper å bygges fordi bygget kan brukes til mer eller tilpasses senere, sparer 306–370 kg CO2e, med 330 kg som middelverdi. Hvor mye areal det gjelder, og når, er ikke kjent (avsnitt 3.7).

**Karbonlager (for seg, ikke en del av G):** tømmeret som blir stående eller ombrukes i bygget, ca. 252 m³ med det uskadde tømmeret i 3.–5. etasje, holder på ca. 198 t CO2 (150–246 t). Det er biogent karbon som ble bundet før beregningsperioden, og det trekkes ikke fra utslippene (avsnitt 3.8).

### 1.1 Resultatet mot litteraturen

Litteraturen prosjektet viser til, oppgir at rehabilitering gir 4–46 % lavere livsløpsutslipp enn riving og nybygg, og at livsløpsutslippet «ofte bare» er halvparten av nybyggets (`referanse.md:53–54`, `:161`). Hovedresultatet her, 46 %, ligger i øvre ende av det spennet. Det har fire forklaringer:

- **Bare materialer.** Tallene i litteraturen gjelder hele livsløpet med driftsenergi. Tas driftsenergien med i begge scenarioene, er gevinsten 41 % av livsløpsutslippet til referansen med norsk og 21 % med europeisk strømmiks (driftsenergi 57,2 og 64,4 kWh/m² per år på 3 113 m²).
- **Det meste blir stående eller ombrukes.** Bæresystemet, dekkene og ytterveggene beholdes, eller plukkes ned og settes opp igjen i 3.–5. etasje, og et minilager har lite innvendige overflater og tekniske installasjoner, som holdes utenfor i begge.
- **Det som ikke er med, trekker gevinsten opp.** Byggeplassen ved grunnarbeidene (peling, lensing, oppstempling) og brannsikring ut over gipsen er ikke regnet og er trolig større i rehabiliteringen.
- **Krypkjelleren er med i referansen.** Referansebygget har hele bruttoarealet, 3 456 m² i 6 plan, og nøkkeltallet gjelder en hall i én etasje, med gulv på grunn og tak per m². Det kan gjøre referansen høy for et bygg i flere plan (avsnitt 2.3). Med bruksarealet i søknaden, 2 655 m² uten krypkjelleren, er gevinsten 492 t (36 %).

## 2. Forutsetninger

### 2.1 Referansen

- **Nytt minilager:** 3 456 m² bruttoareal, det samme som Fjordgata 30: 6 plan med krypkjelleren, ut til ytterveggen (rad M1.01). I lavt tilfelle 2 011 m² bruttoareal med samme utleibare areal, i et nytt og mer arealeffektivt minilager (rad M1.02). Bruksarealet i søknaden, 2 655 m², er uten krypkjelleren (rad M1.03) og vises som følsomhet. Nøkkeltall 306, 330 og 370 kg CO2e/m² for A1–A5, B2 og B4 over 50 år, hvorav A1–A5 263, 290 og 330. Det lave tallet er Asplan Viaks isolerte hall med 4 m takhøyde (`referanse.md:16`), fordi referansebygget er oppvarmet. Middels og høyt er fra vurderingen i `referanse.md:153–154`. Nøkkeltallet gjelder lagerhaller på vanlig grunn og er per m² bruttoareal, så arealbegrepene stemmer overens.
- **Riving:** C1 3,5, 10 og 13 kg/m² og C2 0,6 kg/m² (`referanse.md:159`), ganget med bruttoarealet som rives, 3 309 m² i lavt tilfelle (aksemålene) og 3 456 m² ellers (rad M1.01). Avfallsbehandlingen av det revne bygget regnes ikke (metode.md 7.2).
- **Fundamentene mot kanalen og pelene** er lagt til med de samme mengdene og faktorene som i rehabiliteringen (467 t), i middels og høyt tilfelle. Se 2.3.

### 2.2 Rehabiliteringen

- **Nye materialer:** mengdene i `mengder.csv` ganget med faktorene i `faktorer.csv`, uten biogent opptak (total minus biogen, metode.md 6.2). A4 er EPD-ens verdi, eller 300 km med lastebil når EPD-en mangler A4 og densiteten er kjent. A5 er kapp og svinn: 10 % for tre og plater, 5 % for betong, armering og isolasjon, 1 % for stål og elementer (metode.md 4.6). I lavt tilfelle brukes øvre ende av spennet i `mengder.csv` (kolonnen hoy) for alle rader som har et spenn, uansett status, og verdien for resten (metode.md 8.1). Det legges ikke noe flatt påslag på i tillegg. Høyt tilfelle bruker verdiene, som middels.
- **Påslag for kjente mengder som ikke er kartlagt:** 25 % på nye materialer og vedlikehold over kjelleren, i alle tilfellene (36 t i middels). Det dekker limtre i plan 0 og 1, hovedbjelker, innlaftet tømmer, isolasjon på gavlveggene, trapper, avstiving og dører (rad M5.35–M5.41, uten verdi), og maling av kledningen, porter og tregulv (rad M15.02, M15.04, M15.05), som ikke har faktor. Størrelsen er vår vurdering, satt lik DiBKs påslag for manglende data.
- **Armeringen** (96 732 kg, rad M5.14) er fordelt etter volum på de armerte betongradene som er i bruk.
- **Vedlikehold og utskifting (B2, B4):** vinduene etter vindus-EPD-en, med levetid 40 år, glassinnsats skiftet etter 30 år og antall utskiftinger rundet opp. Tekking, stålplater og kledning skiftes 1 gang i perioden (vår vurdering, levetidene står ikke i kildene). Maling ligger i påslaget over. B2 og B4 i S er 48 t, mot 138 t i nøkkeltallet for nybygget.
- **Avfall:** levert avfall er veid (rad M7.01–M7.06), gjenstående avfall er anslått (rad M8). Avfallsbehandlingen er fossilt utslipp per tonn fra `referanse.md` kapittel 4: tre 11 kg/t (20 i lavt tilfelle), betong 6, metall 2, gips 6,3 og mineralull 57. Betong er regnet om med 2,55 t/m³ og tre med 509,7 kg/m³. Transporten (C2) er 0,6 kg/m² BTA, fordi avstandene til mottakene ikke er kjent (rad M9.01).
- **Ombruk (bare i T):** produksjonsutslippet for det ombrukte er 20 % av et tilsvarende nytt produkt, og 0 % i høyt tilfelle (metode.md 5.2). Stokkene fra kjelleren er ombrukt på stedet: de er tatt ut, kappet og lagret i kjelleren og forlater ikke tomten, så de får ingen transport. Materialer som gis til andre, gir bare unngått avfallsbehandling i G. I lavt tilfelle regnes bare stokker i klasse N (konstruktivt ombruk) som ombrukt; klasse O (rad M11.02) er avfall også i T.

### 2.3 Grunnarbeidene: hva som står i referansen

Rehabiliteringen har store mengder ny betong, armering og stål i kjelleren og fundamentene mot kanalen. Nøkkeltallet for nybygg gjelder lagerhaller på vanlig grunn og har med vanlig fundamentering og gulv på grunn (`referanse.md:15–16`). Det ganges med 3 456 m² fordelt på 6 plan, så det inneholder mer gulv på grunn enn et nybygg med samme grunnflate ville hatt. I referansen legges derfor bare det til som går ut over vanlig fundamentering og som et nybygg på samme tomt også ville trengt: fundamentene mot kanalen og pelene. Asplan Viaks veileder sier at nybygget i en slik sammenligning skal ha en «Tomtespesifikk vurdering av materialbruk til fundamentering» (`AVO:159–160` (s. 58)). Post for post:

| Rad | Mengde | Regnes i | Begrunnelse |
|:---|:---|:---|:---|
| M5.01 | Kjeller: bunnplate (P-01), B45 M40 | S og T | Bare i rehabiliteringen. Erstatter gulvet på grunn, som nøkkeltallet for nybygg har med (klimaskjerm og bæresystem, referanse.md:15–16). Tykkelsen (0,70 m som såle) følger av at plata holder de bevarte murene og karet tett (mengder.csv, rad M5.01) |
| M5.02 | Kjeller: renseskikt 0,10 m | S og T | Bare i rehabiliteringen. Del av gulvet på grunn |
| M5.03 | Kjeller: tenner mot glidning, B45 | S og T | Bare i rehabiliteringen. Tennene sikrer karet mot glidning, med understøpingen av den bevarte sydveggen som første nøkkel (prosjektering/kjeller/mengder.md:77) |
| M5.04 | Kjeller: yttervegger mot mur og over muren (V-01, V-02), B45 | S og T | Bare i rehabiliteringen. Veggene står mot og over den bevarte muren (mengder.csv, rad M5.04). Et nybygg har yttervegger i nøkkeltallet |
| M5.08 | Kjeller: utstøping under plata i akse E–G | S og T | Bare i rehabiliteringen. Del av gulvet på grunn |
| M5.11 | Fundamentene mot kanalen: plate 0,3 m og kantbjelke (F-02), betong som tåler støp under vann | R, S og T | Også i referansen. Fundamentene mot kanalen trengs for alle bygg med samme grunnflate ut mot kanalen, og støpes under vann (mengder.csv, rad M5.11). Vanlig fundamentering i nøkkeltallet dekker ikke dette (referanse.md:15–16, lagerhaller på vanlig grunn). Asplan Viak: «Tomtespesifikk vurdering av materialbruk til fundamentering» for nybygget (AVO:159–160) |
| M5.15 | Armering i plata i landkaret og kantbjelken mot kanalen (F-02) | R, S og T | Også i referansen. Armeringen i fundamentene mot kanalen (rad M5.11) |
| M5.16 | Stålrørspeler Ø406×12,5 mm under plata i en sone på 6,4 m mot kanalen | R, S og T | Også i referansen. Pelene står i bløt eller middels leire mot kanalen (mengder.csv, rad M5.16) og trengs for alle bygg på denne delen av tomten. Nøkkeltallet gjelder vanlig grunn (referanse.md:15–16), og AVO:159–160 |
| M5.18 | Kjeller: XPS under plata, kantisolasjon og glidesjikt mot muren | S og T | Bare i rehabiliteringen. Isolasjon under gulvet på grunn, som nøkkeltallet har med |
| M5.20 | Plastring med sprengstein foran kantbjelken mot kanalen | ingen | Også i referansen i prinsippet (plastring foran kantbjelken mot kanalen), men ingen faktor for sprengstein |
| M5.05–M5.07, M5.09, M5.10, M5.17, M5.19 | Understøping av murene, stivere, innervegger, trapp og heisgrube | S og T | Understøpingen følger av at murene bevares; innervegger, trapp og heis har et nybygg i nøkkeltallet |

I middels og høyt tilfelle står fundamentene mot kanalen og pelene (467 t) i begge scenarioene. I lavt tilfelle står de bare i rehabiliteringen, fordi lavt tilfelle skal være det minst gunstige. Regnes de bare i rehabiliteringen også i middels tilfelle, er gevinsten 290 t i stedet for 756 t. Holdes de utenfor i begge, er gevinsten den samme i tonn, men 64 % av en mindre referanse mot 46 %.

**Hva som skiller dem:** hovedtilfellet forutsetter at et nybygg på tomten trenger like mye fundamentering mot kanalen som rehabiliteringen. Det kan være for lite, fordi et nybygg trolig måtte pelet mer av grunnflaten, eller for mye, hvis nybygget ble trukket bort fra kanalen. Kildene gir ikke grunnlag for å prosjektere et nybygg på tomten.

### 2.4 Rader som utelukker hverandre

- **Stolpene under brygga:** ombrukt rundtømmer fra kjelleren (rad M10.01) er valgt, fordi det er valget i `rehabilitering_mot_nytt.md:108`. Betongsøyler (rad M5.12), som kjellergrunnlaget regner med, er følsomhet.
- **Stålplatene på langveggene:** ikke avklart (`rehabilitering_mot_nytt.md:255`). Hovedtilfellet regner hele platearealet som nytt (rad M5.33), og dagens plater som metall til gjenvinning. At platene beholdes (rad M15.06), er følsomhet. Plater gitt til andre (rad M11.03) er ikke regnet, fordi det ikke er avklart.

### 2.5 Betongmengden i kjelleren

Betongradene i `mengder.csv` er til sammen 621 m³, mens kjellergrunnlaget oppgir «ca. 546 m³» levert (`prosjektering/kjeller/mengder.md:33`). Det tallet omfatter plata, renseskiktet, tennene, ytterveggene, deleveggene, trapperommet, fundamentene mot kanalen og understøpingen. Disse radene er ikke med i det og forklarer det meste av forskjellen:

| Rad | Mengde | m³ |
|:---|---:|---:|
| M5.07 | Kjeller: heisgrube, vegger og bunn | 6,0 |
| M5.08 | Kjeller: utstøping under plata i akse E–G | 5,0 |
| M5.10 | Kjeller: understøping av langveggene, også lokalt ved tennene, uarmert | 26,0 |
| M5.12 | Nye betongsøyler i de ytre stolperekkene under brygga | 2,0 |
| M5.13 | Heissjakt i betong fra 1. etasje til over 5. etasje | 27,0 |

Radene tallet 546 m³ lister opp, gir 555 m³ med understøpingen av sydveggen (23 m³, rad M5.09). Tallet 546 svarer til ca. 14 m³ understøping. Restavviket på ca. 9 m³ ligger trolig i understøpingen, som er endret flere ganger, men kildene sier det ikke. Beregningen bruker radene i `mengder.csv`, som er det høyeste tallet.

### 2.6 3.–5. etasje: reparasjon eller nedplukking

Kartleggingen viser at mye av treverket i 3.–5. etasje er skadet. Andelen per etasje er HRPs vurdering ved prosjekteringsgruppelederen (formidlet av byggherren 2026-12-20) og ikke målt element for element. Tilstandsanalysen fra 2023 beskriver bindingsverket i 4. og 5. etasje som til dels sterkt angrepet av fukt og råte. Tømmeret er bjelker, dragere og søyler fra modellen (IFC) og ytterveggene regnet som lafteveggene (`../stokker.md`, avsnitt 5.1). Gulv og dekker er treverk fra modellen, modellert som massive skiver, så volumet kan være for høyt (rad M16).

| Etasje | Tømmer, m³ | Gulv og dekker, m³ | Skadet andel | Skadet, m³ | Uskadd, m³ | Herav uskadd tømmer, m³ |
|:---|---:|---:|---:|---:|---:|---:|
| 3. etasje | 45,8 | 59,2 | 65 % | 68,3 | 36,8 | 16,0 |
| 4. etasje | 44,2 | 16,5 | 70 % | 42,5 | 18,2 | 13,2 |
| 5. etasje | 31,9 | 16,7 | 75 % | 36,5 | 12,2 | 8,0 |
| **Sum** | **121,9** | **92,4** | 69 % | **147,2** | **67,1** | **37,3** |

I begge alternativene skiftes det skadde, 147 m³, med like mye nytt konstruksjonsvirke, og det skadde leveres som treavfall til energigjenvinning, ca. 75 t. Alternativene skiller seg i det uskadde, 67 m³:

- **Reparasjon på stedet:** det uskadde blir stående og regnes som bevart, med null produksjonsutslipp. Det hører til tema 2 (rehabilitering).
- **Nedplukking og reetablering:** etasjene plukkes ned, og det uskadde settes opp igjen. Det regnes som ombruk i bygget med 20 % av produksjonsutslippet for nytt konstruksjonsvirke og uten transport, fordi det ikke forlater tomten. Det hører til tema 1 (ombruk). I S kjøpes like mye nytt, og det uskadde blir avfall (metode.md 7.2).

Det uskadde tømmeret, 37 m³, er med i karbonlageret i begge alternativene, fordi det blir i bygget. Gulvene er ikke med i karbonlageret, som før. Planene fra juni 2026 sier at etasjene plukkes ned og reetableres (`referat/2026-06-11_referat_statusmote_tbrt.md:41`, `bakgrunn/2026-06-01_arbeidsbeskrivelse.md:140`), men byggherren opplyser at det ikke er avgjort. Nedplukking er hovedtilfellet, fordi det gir lavest gevinst. Det nye bjelkelaget i 2.–5. etasje (rad M5.21) og påslaget for kjente mengder som ikke er kartlagt, er regnet i begge alternativene. Ved nedplukking kan noe av det uskadde bli ødelagt under demonteringen; det er ikke regnet.

| t CO2e | Lav | Middels | Høy |
|:---|---:|---:|---:|
| Nedplukking og reetablering *: T | 994 | 888 | 887 |
| Nedplukking og reetablering *: Tema 2 (R − S) | −370 | 751 | 900 |
| Nedplukking og reetablering *: Tema 1 (S − T) | 5,8 | 5,2 | 6,2 |
| Nedplukking og reetablering *: G | −365 | 756 | 906 |
| Nedplukking og reetablering: G, kg CO2e/m² | −105 | 219 | 262 |
| Reparasjon på stedet: T | 993 | 887 | 887 |
| Reparasjon på stedet: Tema 2 (R − S) | −364 | 757 | 906 |
| Reparasjon på stedet: Tema 1 (S − T) | 0,19 | 0,22 | 0,23 |
| Reparasjon på stedet: G | −364 | 757 | 906 |
| Reparasjon på stedet: G, kg CO2e/m² | −105 | 219 | 262 |

* = hovedtilfellet. R er den samme i begge alternativene.

## 3. Tabeller

### 3.1 Utslipp per livsløpsmodul, middels tilfelle

| Modul | R | S | T |
|:---|---:|---:|---:|
| A1–A3 | 1 462 | 800 | 796 |
| A4 | 1,9 | 15 | 14 |
| A5 | 5,3 | 24 | 24 |
| B2, B4 | 138 | 48 | 48 |
| C1 | 35 | 0,00 | 0,00 |
| C2 | 2,1 | 2,1 | 2,1 |
| C3, C4 | 0,00 | 3,2 | 2,6 |
| **Sum** | **1 644** | **893** | **888** |
| Per m², kg CO2e/m² | 476 | 258 | 257 |

Referansen er nøkkeltall per m², så A1–A5 for nybygget står samlet under A1–A3. Fundamentene mot kanalen i R er fordelt på modulene som i S. S og T skiller seg bare i det som ombrukes (det uskadde treverket i 3.–5. etasje og stolpene) og i avfallet, så kolonnene er nesten like.

| Referansen i middels tilfelle | t CO2e |
|:---|---:|
| Nytt minilager, A1–A5 | 1 002 |
| Nytt minilager, B2 og B4 | 138 |
| Riving av dagens bygg, C1 | 35 |
| Transport av riveavfallet, C2 | 2,1 |
| Fundamentene mot kanalen og pelene, som i rehabiliteringen | 467 |

### 3.2 Rehabiliteringen per bygningsdel, middels tilfelle

| Bygningsdel | S | S − T (ombruk) |
|:---|---:|---:|
| Fundamenter mot kanalen (stedsbetinget, også i referansen) | 467 | 0,00 |
| Kjellerkaret: bunnplate, renseskikt, tenner og yttervegger mot muren | 176 | 0,00 |
| Kjeller ellers: understøping av murene, innervegger, trapp og heisgrube | 61 | 0,00 |
| Heissjakt over kjelleren | 12 | 0,00 |
| Etasjeskillere: nytt bjelkelag, gulv og brannbeskyttelse | 33 | 0,00 |
| Søyler og stolper med brannbeskyttelse | 3,2 | 0,03 |
| Tak | 44 | 0,00 |
| Fasader og vinduer | 35 | 0,00 |
| 3.–5. etasje: skadet treverk som skiftes, og uskadd som ombrukes | 18 | 4,6 |
| Vedlikehold og utskifting av bevarte deler (B2, B4) | 2,7 | 0,00 |
| Påslag for kjente mengder som ikke er kartlagt | 36 | 0,00 |
| Avfall som tas ut av bygget (C2–C4) | 5,2 | 0,57 |
| **Sum** | **893** | **5,2** |

T er S minus siste kolonne. Gevinsten for tema 2 kan ikke deles på bygningsdeler, fordi referansen er et nøkkeltall for hele bygget.

### 3.3 Nye materialer og vedlikehold per mengderad, middels tilfelle (S)

| Rad | Mengde | Bygningsdel | Også i R | A1–A3 | A4 | A5 | B2, B4 | Sum |
|:---|:---|:---|:---|---:|---:|---:|---:|---:|
| M5.01 | Kjeller: bunnplate (P-01), B45 M40 | Kjellerkaret |  | 82 | 0,92 | 4,2 | 0,00 | 87 |
| M5.01+M5.14 | Armering i kjeller: bunnplate (P-01), B45 M40 | Kjellerkaret |  | 15 | 2,0 | 0,84 | 0,00 | 18 |
| M5.02 | Kjeller: renseskikt 0,10 m | Kjellerkaret |  | 7,7 | 0,04 | 0,38 | 0,00 | 8,1 |
| M5.03 | Kjeller: tenner mot glidning, B45 | Kjellerkaret |  | 26 | 0,29 | 1,3 | 0,00 | 28 |
| M5.03+M5.14 | Armering i kjeller: tenner mot glidning, B45 | Kjellerkaret |  | 4,7 | 0,62 | 0,27 | 0,00 | 5,6 |
| M5.04 | Kjeller: yttervegger mot mur og over muren (V-01, V-02), B45 | Kjellerkaret |  | 21 | 0,24 | 1,1 | 0,00 | 23 |
| M5.04+M5.14 | Armering i kjeller: yttervegger mot mur og over muren (V-01, V-02), B45 | Kjellerkaret |  | 3,9 | 0,51 | 0,22 | 0,00 | 4,6 |
| M5.05 | Kjeller: delevegger 250 mm (V-03) | Kjeller ellers |  | 12 | 0,14 | 0,63 | 0,00 | 13 |
| M5.05+M5.14 | Armering i kjeller: delevegger 250 mm (V-03) | Kjeller ellers |  | 2,3 | 0,30 | 0,13 | 0,00 | 2,7 |
| M5.06 | Kjeller: trappegangen mot nordøst (karplate, vegger, platå, nedre trapp) | Kjeller ellers |  | 9,9 | 0,11 | 0,50 | 0,00 | 10 |
| M5.06+M5.14 | Armering i kjeller: trappegangen mot nordøst (karplate, vegger, platå, nedre trapp) | Kjeller ellers |  | 1,8 | 0,24 | 0,10 | 0,00 | 2,1 |
| M5.07 | Kjeller: heisgrube, vegger og bunn | Kjeller ellers |  | 2,0 | 0,02 | 0,10 | 0,00 | 2,2 |
| M5.07+M5.14 | Armering i kjeller: heisgrube, vegger og bunn | Kjeller ellers |  | 0,37 | 0,05 | 0,02 | 0,00 | 0,44 |
| M5.08 | Kjeller: utstøping under plata i akse E–G | Kjellerkaret |  | 1,1 | 0,01 | 0,05 | 0,00 | 1,2 |
| M5.09 | Kjeller: understøping av sydveggen, uarmert B45 M40 | Kjeller ellers |  | 7,8 | 0,09 | 0,39 | 0,00 | 8,2 |
| M5.10 | Kjeller: understøping av langveggene, også lokalt ved tennene, uarmert | Kjeller ellers |  | 8,8 | 0,10 | 0,44 | 0,00 | 9,3 |
| M5.11 | Fundamentene mot kanalen: plate 0,3 m og kantbjelke (F-02), betong som tåler støp under vann | Fundamenter mot kanalen | ja | 16 | 0,18 | 0,83 | 0,00 | 17 |
| M5.13 | Heissjakt i betong fra 1. etasje til over 5. etasje | Heissjakt over kjelleren |  | 9,1 | 0,10 | 0,46 | 0,00 | 9,7 |
| M5.13+M5.14 | Armering i heissjakt i betong fra 1. etasje til over 5. etasje | Heissjakt over kjelleren |  | 1,7 | 0,22 | 0,09 | 0,00 | 2,0 |
| M5.15 | Armering i plata i landkaret og kantbjelken mot kanalen (F-02) | Fundamenter mot kanalen | ja | 0,58 | 0,08 | 0,03 | 0,00 | 0,69 |
| M5.16 | Stålrørspeler Ø406×12,5 mm under plata i en sone på 6,4 m mot kanalen | Fundamenter mot kanalen | ja | 443 | 1,6 | 4,4 | 0,00 | 449 |
| M5.17 | Kjeller: stivere ved foten av understøpingen (CHS 139,7 × 8), støpt inn i plata | Kjeller ellers |  | 9,9 | 0,04 | 0,10 | 0,00 | 10 |
| M5.18 | Kjeller: XPS under plata, kantisolasjon og glidesjikt mot muren | Kjellerkaret |  | 1,5 | 0,03 | 0,07 | 0,00 | 1,6 |
| M5.19 | Kjeller: XPS 500 i trappegangen (under karplata, platået og trappa) | Kjeller ellers |  | 2,5 | 0,05 | 0,13 | 0,00 | 2,6 |
| M5.21 | Nytt bjelkelag i 2.–5. etasje, i tillegg til rundåsene | Etasjeskillere |  | 7,8 | 1,4 | 0,92 | 0,00 | 10 |
| M5.22 | Gipsplater som brannbeskyttelse under etasjeskillerne i 1.–5. etasje | Etasjeskillere |  | 16 | 0,00 | 1,6 | 0,00 | 18 |
| M5.23 | Gipsplater som brannbeskyttelse rundt tømmersøylene i 1.–5. etasje | Søyler og stolper med brannbeskyttelse |  | 2,8 | 0,00 | 0,28 | 0,00 | 3,1 |
| M5.24 | Søyler som settes inn igjen i 2.–5. etasje | Søyler og stolper med brannbeskyttelse |  | 0,03 | 0,01 | 0,00 | 0,00 | 0,04 |
| M5.25 | Ny takkonstruksjon i tre | Tak |  | 4,8 | 0,87 | 0,57 | 0,00 | 6,2 |
| M5.26 | Ny isolasjon i taket, 25 cm | Tak |  | 6,6 | 0,30 | 0,35 | 0,00 | 7,3 |
| M5.27 | Ny taktekking (B4 innenfor 50 år avhenger av levetiden) | Tak |  | 15 | 0,03 | 0,15 | 15 | 31 |
| M5.32 | Nye vinduer (av de 28 som utbedres eller skiftes) | Fasader og vinduer |  | 2,9 | 0,09 | 0,03 | 8,8 | 12 |
| M5.33 | Nye stålplater på langveggene (metallplater på E-5 og E-6) | Fasader og vinduer |  | 12 | 0,03 | 0,12 | 12 | 23 |
| M5.34 | Nye gulv i 1. og 2. etasje | Etasjeskillere |  | 4,2 | 0,40 | 0,46 | 0,00 | 5,1 |
| M10.01 | Rundtømmer fra kjelleren brukt som stolper i de ytre stolperekkene under brygga (i S kjøpes like mye nytt konstruksjonsvirke) | Søyler og stolper med brannbeskyttelse |  | 0,03 | 0,01 | 0,00 | 0,00 | 0,04 |
| M16 (skadet) | 3.–5. etasje: nytt konstruksjonsvirke for det skadde treverket | 3.–5. etasje |  | 9,4 | 1,7 | 1,1 | 0,00 | 12 |
| M16 (uskadd) | 3.–5. etasje: uskadd treverk (i S kjøpes like mye nytt konstruksjonsvirke) | 3.–5. etasje |  | 4,3 | 0,78 | 0,51 | 0,00 | 5,6 |
| M15.03 | Vinduer som blir stående (6 stk) | Vedlikehold og utskifting av bevarte deler |  | 0,00 | 0,00 | 0,00 | 1,9 | 1,9 |
| M15.01 | Trekledning på gavlveggene skiftes 1 gang(er) | Vedlikehold og utskifting av bevarte deler |  | 0,00 | 0,00 | 0,00 | 0,84 | 0,84 |
| påslag | Påslag for kjente mengder som ikke er kartlagt | Påslag for kjente mengder som ikke er kartlagt |  | 23 | 1,3 | 1,5 | 9,7 | 36 |

«+M5.14» er armeringen i den betongraden. «Også i R» = fundamentene mot kanalen og pelene, som i middels og høyt tilfelle også står i referansen.

### 3.4 Faktorer som er brukt

| Materiale | EPD | Per | A1–A3 | A4 | Kapp og svinn | Påslag | Valg |
|:---|:---|:---|---:|---:|---:|---:|:---|
| konstruksjonsvirke | NEPD-5140-4477-NO | m³ | 64,0 | 11,70 | 10 % |  | Norsk EPD med alle moduler. Høyere fossilt A1–A3 enn Moelven (faktorer.csv:10) |
| betong (ferdigbetong, B35) | NEPD-4222-3442-NO | m³ | 337,8 | 3,77 | 5 % |  | Høyest utslipp av betongene i faktorer.csv (sement 494 kg/m³) |
| betong (ferdigbetong, B30) | NEPD-4467-3723-NO | m³ | 218,9 | 1,05 | 5 % |  | Vanlig B30, ikke lavkarbon |
| armeringsstål | NEPD-3341-1978-EN (S-P-04910) | tonn | 304,9 | 40,30 | 5 % |  | Eneste armerings-EPD. Utløpt 2026-11-10 |
| konstruksjonsstål (hulprofiler) | NEPD-7999-7662-NO | kg | 2,669 | 0,010 | 1 % |  | Den høyeste av de to hulprofil-EPD-ene (IPOA, faktorer.csv:79, er lavere) |
| XPS | NEPD-4130-3357-EN | m² à 34 mm | 2,536 | 0,049 | 5 % |  | Eneste XPS-EPD |
| mineralull (steinull) | NEPD-4120-3334-EN | m² à 39 mm | 1,805 | 0,081 | 5 % |  | Eneste mineralull-EPD |
| gipsplate | NEPD113E | m² | 2,300 | 0,000 (mangler) | 10 % | + 25 % | Eneste gips-EPD. Data fra 2008 og utløpt 2014, så påslaget for generiske verdier brukes |
| OSB | EPD-EGG-20240403-IBD2-EN | m³ | 173,0 | 16,42 (forenklet) | 10 % |  | Materialet er ikke valgt (mengder.csv, rad M5.34). A4 mangler i EPD-en og regnes forenklet |
| vindu (trevindu, 3-lags glass) | NEPD-4399-3628-NO | stk | 105,3 | 3,39 | 1 % |  | Eneste vindus-EPD |
| stålplater / trapesplater (galvanisert tynnplate) | EPD-PPA-20180077-CBG1-EN | m² | 26,7 | 0,060 | 1 % |  | Eneste EPD for tynnplate. Utløpt 2023, data fra 2018 |
| trepanel/kledning | NEPD-7936-7604-NO | m² | 1,600 | 0,096 | 10 % |  | Eneste kledningsfaktor |

A1–A3 og A4 er i kg CO2e per enhet, uten biogent opptak. Faktoren for armering og faktoren for stålplater er utløpt. Gipsfaktoren er eldre enn NS 3720 tillater (metode.md 3.3) og har påslag.

### 3.5 Avfall fra rehabiliteringen, middels tilfelle

| Rad | Avfall | Behandling som | Mengde | C3, C4 (t CO2e) | Avfall i T? |
|:---|:---|:---|---:|---:|:---|
| M7.01 | Levert avfall: Rent Trevirke (1141) | tre | 52,7 t | 0,58 | ja |
| M7.02 | Levert avfall: Behandlet Trevirke (1142) | tre | 2,1 t | 0,02 | ja |
| M7.03 | Levert avfall: Blandet EE-avfall (1599) | metall | 0,8 t | 0,00 | ja |
| M7.04 | Levert avfall: Gips (1615) | gips | 12,7 t | 0,08 | ja |
| M7.05 | Levert avfall: Mineralull (1617) | mineralull | 1,7 t | 0,10 | ja |
| M7.06 | Levert avfall: Blandet avfall (9912) | annet deponert | 4,4 t | 0,25 | ja |
| M8.01 | Eksisterende takkonstruksjon av tre (sperrer, åser og taktro) | tre | 14,3 t | 0,16 | ja |
| M8.03 | Søylefundamenter i betong som brytes ut, målt (akse 9–6) | betong | 28,9 t | 0,17 | ja |
| M8.04 | Søylefundamenter i betong som brytes ned, ikke målt | betong | 40,3 t | 0,24 | ja |
| M8.05 | Betongrester i kjelleren | betong | 5,1 t | 0,03 | ja |
| M8.07 | Tømmer som ikke er egnet til ombruk (klasse K) | tre | 1,0 t | 0,01 | ja |
| M8.08 | Vinduer som skiftes | vindu | 28 stk | 0,10 | ja |
| M5.33 | Dagens stålplater på langveggene (metall til gjenvinning) | metall | 4,9 t | 0,01 | ja |
| M10.01 | Stokker som i tiltaket brukes som stolper | tre | 0,2 t | 0,00 | nei, ombrukes |
| M16 (skadet) | 3.–5. etasje: skadet treverk, til energigjenvinning | tre | 75,0 t | 0,83 | ja |
| M16 (uskadd) | 3.–5. etasje: uskadd treverk som i tiltaket ombrukes | tre | 34,2 t | 0,38 | nei, ombrukes |
| M11.01 | Tømmer i klassen bærende ombruk som ikke brukes som stolper i bygget | tre | 5,8 t | 0,06 | nei, ombrukes |
| M11.02 | Tømmer i klassen annen ombruk (uten bærende funksjon) | tre | 8,2 t | 0,09 | nei, ombrukes |
| M11.04 | Vinduer som faller bort (ca. 6 på nordgavlen) og butikkvinduer på sørgavlen (4) | vindu | 10 stk | 0,04 | nei, ombrukes |

I tillegg kommer transport (C2) med 0,6 kg/m² BTA, likt i S og T. Avfallet fra rehabiliteringen gir til sammen 5,2 t, som er lite sammenlignet med de nye materialene. Rad M8.07 kan overlappe rad M7.01, fordi noe av det kan være levert alt; det er regnet to ganger (forsiktig).

### 3.6 Driftsenergi

Bygget etter tiltakene har netto energibehov 60,6 kWh/m² og netto levert energi 64,4 kWh/m² per år (tiltakspakke 1, energikartleggingen). Et nytt minilager får kontorsonen (310 m²) på energirammen for kontor, 115 kWh/m², og resten uten romoppvarming, med 47,0 kWh/m² til varmtvann, vifter, belysning og teknisk utstyr. Det tallet er et anslag: det er snittet for hele bygget før tiltak, fordi energikartleggingen ikke gir tall per sone eller etter tiltak. Netto energibehov regnes om til levert energi med samme forhold som for bygget etter tiltakene. Begge bygg regnes på 3 113 m².

|  | Verdi |
|:---|---:|
| Netto energibehov, nytt minilager, kWh/m² per år | 53,8 |
| Levert energi, nytt minilager, kWh/m² per år | 57,2 |
| Levert energi, bygget etter tiltakene, kWh/m² per år | 64,4 |
| Forskjell, kWh/m² per år | 7,3 |
| Forskjell over 50 år for 3 113 m², MWh | 1 130 |
| ΔB6, strøm, norsk forbruksmiks (0,018 kg CO2e/kWh), t CO2e | 20 |
| ΔB6, strøm, europeisk forbruksmiks (0,136 kg CO2e/kWh), t CO2e | 154 |
| ΔB6, fjernvarme, med norsk strømmiks (0,072 kg CO2e/kWh), t CO2e | 81 |
| ΔB6, fjernvarme, med europeisk strømmiks (0,084 kg CO2e/kWh), t CO2e | 95 |

En positiv ΔB6 betyr at bygget etter tiltakene bruker mer energi enn et nytt minilager, og den trekkes fra gevinsten. Med fjernvarme er forskjellen regnet som varme. Fjernvarmefaktoren er et eksempel for et typisk anlegg, ikke Trondheim (`referanse.md:117–119`).

G minus ΔB6 for alle energivariantene. Tallet metoden bruker i hvert tilfelle, er markert med *. I høyt tilfelle bruker metoden samme energibruk i begge bygg, altså G uendret; de andre tallene i den kolonnen er følsomhet.

| Energiforsyning | Lav | Middels | Høy |
|:---|---:|---:|---:|
| strøm, norsk forbruksmiks | −385 | 736 * | 886 |
| strøm, europeisk forbruksmiks | −518 * | 603 | 752 |
| fjernvarme, med norsk strømmiks | −446 | 675 * | 825 |
| fjernvarme, med europeisk strømmiks | −460 | 662 | 811 |
| lik energibruk (ΔB6 = 0) | −365 | 756 | 906 * |

**Tålegrense:** hvor mye mer levert energi bygget etter tiltakene kan bruke enn et nytt minilager før gevinsten for materialene er spist opp (metode.md 4.4), i kWh/m² per år:

| Tilfelle | Strøm, norsk | Strøm, europeisk | Fjernvarme, norsk | Fjernvarme, europeisk |
|:---|---:|---:|---:|---:|
| Lav | −130 | −17 | −33 | −28 |
| Middels | 270 | 36 | 68 | 58 |
| Høy | 323 | 43 | 81 | 69 |

Til sammenligning er forskjellen som er regnet, 7,3 kWh/m². Negative tall betyr at gevinsten for materialene alt er negativ.

### 3.7 Fleksibilitet og flerbruk (tema 3), illustrasjon

Gevinsten er unngått nybygg per m² areal som ikke må bygges, med nøkkeltallet for nybygg (metode.md 7.3). Arealene under er tenkte eksempler, ikke beregnet resultat, og legges ikke til G.

|  | Lav | Middels | Høy |
|:---|---:|---:|---:|
| Per m² areal som ikke må bygges, kg CO2e/m² | 306 | 330 | 370 |
| Én etasje tas i bruk til ny bruk i stedet for at det bygges nytt: 540 m², t CO2e | 165 | 178 | 200 |
| Arealet minilageret bruker ut over kontorprosjektet fra 2023: 405 m², t CO2e | 124 | 134 | 150 |

### 3.8 Utenfor G: biogent karbon, modul D og ombruk hos mottakere

| Linje | t CO2 / CO2e | Spenn |
|:---|---:|---:|
| Karbonlager i tømmer som blir stående eller ombrukes i bygget (kjeller og 1.–2. etasje 214 m³, stolpene 0,5 m³ og det uskadde i 3.–5. etasje 37 m³), 252 m³ (205–298), tørr densitet 430 kg/m³ (399,5–451) | 198 | 150–246 |
| Biogent CO2 som ville blitt frigjort om alt tømmeret i bygget ble brent i referansen, 366 m³ (298–439) | 288 | 218–362 |
| Modul D, energiutnyttelse av treavfall i S (194 t) | −16 |  |
| Modul D, energiutnyttelse av treavfall i T (145 t) | −12 |  |
| Unngått nyproduksjon hos mottakere: 27,5 m³ tømmer som konstruksjonsvirke | 1,4 |  |
| Unngått nyproduksjon hos mottakere: 10 vinduer | 0,84 |  |

Karbonlageret og det biogene CO2-et er i tonn CO2, regnet med 1,83 kg CO2 per kg tørt tre (`referanse.md:127`). Densiteten er ikke målt. Modul D er negativ fordi energien fra brent tre erstatter annen energi. Ombruket hos mottakere er regnet med 80 % av utslippet for et nytt produkt og hører til mottakerens regnskap (metode.md 5.3).

## 4. Følsomhet

Tabellen endrer én forutsetning om gangen fra middels tilfelle (G = 756 t). R og T er utslippene i referansen og tiltaket med endringen, G = R − T.

| Endring | R | T | G | Endring i G | G − ΔB6, strøm norsk | G − ΔB6, strøm europeisk |
|:---|---:|---:|---:|---:|---:|---:|
| Referansebygget har samme utleibare areal som tiltaket (2 011 m² bruttoareal) | 1 167 | 888 | 280 | −477 | 259 | 126 |
| Referansebygget med bruksarealet i søknaden, uten krypkjelleren (2 655 m²) | 1 380 | 888 | 492 | −264 | 472 | 338 |
| Bygget og referansebygget med aksemålene (3 309 m²), også arealet som rives | 1 594 | 887 | 707 | −50 | 686 | 553 |
| 3.–5. etasje repareres på stedet i stedet for å plukkes ned (det uskadde blir stående) | 1 644 | 887 | 757 | 0,94 | 737 | 604 |
| Nøkkeltall nybygg 306 kg/m² (lavt) | 1 561 | 888 | 674 | −83 | 653 | 520 |
| Nøkkeltall nybygg 370 kg/m² (høyt) | 1 782 | 888 | 895 | 138 | 874 | 741 |
| Fundamentene mot kanalen og pelene regnes bare i rehabiliteringen | 1 177 | 888 | 290 | −467 | 269 | 136 |
| Fundamentene mot kanalen og pelene holdes utenfor i begge scenarioene | 1 177 | 421 | 756 | 0,00 | 736 | 603 |
| Alle nye materialer og vedlikehold + 25 %, også målte og beregnede mengder og i tillegg til påslaget over kjelleren | 1 761 | 1 108 | 653 | −104 | 632 | 499 |
| Mengdene øverst i spennet i mengder.csv | 1 704 | 992 | 712 | −45 | 691 | 558 |
| Mengdene nederst i spennet i mengder.csv | 1 367 | 519 | 848 | 92 | 828 | 695 |
| Uten påslag for kjente mengder som ikke er kartlagt | 1 644 | 852 | 792 | 36 | 772 | 638 |
| Riving C1 3,5 kg/m² | 1 622 | 888 | 734 | −22 | 714 | 580 |
| Riving C1 13 kg/m² | 1 654 | 888 | 767 | 10 | 747 | 613 |
| Bruttoareal som rives 3 309 m² (aksemålene) | 1 642 | 887 | 755 | −1,5 | 735 | 601 |
| Stolpene under brygga av betong i stedet for ombrukt tømmer | 1 644 | 888 | 756 | −0,92 | 735 | 602 |
| Stålplatene på langveggene beholdes | 1 644 | 873 | 771 | 15 | 751 | 617 |
| Ombruk etter DiBKs regel (100 % lavere produksjonsutslipp) | 1 644 | 887 | 757 | 0,95 | 737 | 604 |
| Avfallsbehandling av tre 20 kg/t | 1 644 | 889 | 755 | −1,3 | 735 | 601 |
| Tekking, stålplater og kledning skiftes ikke i perioden | 1 644 | 853 | 791 | 35 | 771 | 638 |
| Beregningsperiode 60 år | 1 644 | 889 | 755 | −1,2 | 731 | 571 |

### 4.1 Hva som betyr mest

1. **Arealet i referansen:** endrer G med opptil 477 t (63 % av G i middels tilfelle).
2. **Fundamentene mot kanalen og pelene:** endrer G med opptil 467 t (62 % av G i middels tilfelle).
3. **Driftsenergien med europeisk strømmiks:** endrer G med opptil 154 t (20 % av G i middels tilfelle).
4. **Nøkkeltallet for nybygg:** endrer G med opptil 138 t (18 % av G i middels tilfelle).
5. **Mengdene i rehabiliteringen:** endrer G med opptil 104 t (14 % av G i middels tilfelle).

Beregningsperioden betyr lite for materialene (−1,2 t med 60 år), fordi nøkkeltallet for nybygg er regnet for 50 år og forskjellen mot 60 år er liten for nybygg (`referanse.md:26`). Den betyr mer for driftsenergien: med europeisk strømmiks 154 t over 50 år og 184 t over 60 år.

### 4.2 Når blir gevinsten negativ?

| Tilfelle | Fundamentene mot kanalen | G, materialer | Strøm, norsk | Strøm, europeisk | Fjernvarme, norsk | Fjernvarme, europeisk |
|:---|:---|---:|---:|---:|---:|---:|
| Lav | likt i begge | 162 | 142 | 8,5 | 81 | 67 |
| Lav * | bare i S og T | −365 | −385 | −518 | −446 | −460 |
| Middels * | likt i begge | 756 | 736 | 603 | 675 | 662 |
| Middels | bare i S og T | 290 | 269 | 136 | 208 | 195 |
| Høy * | likt i begge | 906 | 886 | 752 | 825 | 811 |
| Høy | bare i S og T | 439 | 419 | 285 | 358 | 344 |

* = forutsetningen tilfellet bruker. De fire siste kolonnene er G minus driftsenergien.

Gevinsten for materialer og driftsenergi samlet blir negativ i disse kombinasjonene: lavt tilfelle med fundamentene mot kanalen bare i rehabiliteringen, også uten driftsenergi.

I middels tilfelle må nøkkeltallet for nybygg ned i ca. 111 kg/m² (191 kg/m² med referansearealet 2 011 m²) før gevinsten for materialene blir null. Regnes fundamentene mot kanalen bare i rehabiliteringen, er nullpunktet ca. 246 kg/m² (423 kg/m² med 2 011 m²). Nøkkeltallene som er brukt, er 306–370 kg/m².

## 5. Stedfortredere og det som er utelatt

### 5.1 Stedfortredere

| Rad | Mengde | Brukt faktor | Begrunnelse |
|:---|:---|:---|:---|
| M5.01 | Kjeller: bunnplate (P-01), B45 M40 | betong (ferdigbetong, B35) | B45 M40 har ingen faktor |
| M5.02 | Kjeller: renseskikt 0,10 m | betong (ferdigbetong, B30) | Betongklassen er ikke oppgitt |
| M5.03 | Kjeller: tenner mot glidning, B45 | betong (ferdigbetong, B35) | B45 har ingen faktor |
| M5.04 | Kjeller: yttervegger mot mur og over muren (V-01, V-02), B45 | betong (ferdigbetong, B35) | B45 har ingen faktor |
| M5.09 | Kjeller: understøping av sydveggen, uarmert B45 M40 | betong (ferdigbetong, B35) | B45 M40 har ingen faktor |
| M5.11 | Fundamentene mot kanalen: plate 0,3 m og kantbjelke (F-02), betong som tåler støp under vann | betong (ferdigbetong, B35) | Betong som tåler støp under vann har ingen faktor |
| M5.13 | Heissjakt i betong fra 1. etasje til over 5. etasje | betong (ferdigbetong, B35) | Betongklassen er ikke valgt |
| M5.16 | Stålrørspeler Ø406×12,5 mm under plata i en sone på 6,4 m mot kanalen | konstruksjonsstål (hulprofiler) | Pelene er stålrør; faktoren gjelder kaldvalsede hulprofiler |
| M5.26 | Ny isolasjon i taket, 25 cm | mineralull (steinull) | Produktet er ikke valgt; steinull med samme densitet som i EPD-en |
| M5.27 | Ny taktekking (B4 innenfor 50 år avhenger av levetiden) | stålplater / trapesplater (galvanisert tynnplate) | Tekkingen er ikke valgt, og faktorer.csv har ingen faktor for takduk eller membran. Stålplater for tak er den eneste takfaktoren i faktorer.csv, og et tak av stålplater er et mulig valg |
| M5.34 | Nye gulv i 1. og 2. etasje | OSB | Materialet i gulvet er ikke valgt |
| M7.02 | Levert avfall: Behandlet Trevirke (1142) | tre | Behandlet trevirke har ingen faktor (referanse.md:142); rent tre brukes |
| M7.03 | Levert avfall: Blandet EE-avfall (1599) | metall | EE-avfall har ingen faktor; metall (materialgjenvinning) brukes |
| M7.06 | Levert avfall: Blandet avfall (9912) | annet deponert | Blandet avfall har ingen faktor (referanse.md:142); den høyeste generelle faktoren (annet deponert) brukes |
| M8.08 | Vinduer som skiftes | vindu | Vekten er ikke kartlagt; C3 og C4 per vindu i vindus-EPD-en brukes |
| M11.02 | Tømmer i klassen annen ombruk (uten bærende funksjon) | konstruksjonsvirke | Produktet klasse O erstatter, er ikke kjent; konstruksjonsvirke brukes i tilleggsopplysningen |
| M11.04 | Vinduer som faller bort (ca. 6 på nordgavlen) og butikkvinduer på sørgavlen (4) | vindu | Butikkvinduene er fastkarm med 1-lags glass; faktoren for nytt trevindu passer dårlig |
| M5.22, M5.23 | Gipsplater | gipsplate + 25 % | Eneste gips-EPD. Data fra 2008 og utløpt 2014, så påslaget for generiske verdier brukes |

B45 M40 og betong for støp under vann har trolig høyere utslipp enn B35 M40, så utslippet i rehabiliteringen er trolig noe for lavt for de radene. Det samme gjelder gipsfaktoren, som er gammel. Avvikene er ikke anslått og er ikke dekket av noe påslag: påslaget for kjente mengder som ikke er kartlagt, gjelder manglende mengder, ikke faktorer.

### 5.2 Utelatt

| Rad | Hva | Hvorfor | Vurdering |
|:---|:---|:---|:---|
| M5.20 | Plastring med sprengstein mot kanalen | Ingen faktor for sprengstein | Stedsbetinget og ville stått i begge scenarioene, så den påvirker gevinsten lite |
| M5.28 | Diffusjonsåpent undertak | Ingen faktor | Ikke anslått. Et tynt sjikt over hele takflaten |
| M5.29, M5.30 | Takrenner og nedløp i sink | Ingen faktor for sink | Ikke anslått. Liten mengde |
| M5.31 | Solceller i taket | Teknisk installasjon, holdes utenfor i begge scenarioer (metode.md:171) | Påvirker ikke gevinsten så lenge referansebygget forutsettes å ha det samme |
| M5.35–M5.41 | Limtre i plan 0 og 1, hovedbjelker, innlaftet tømmer, isolasjon på gavlveggene, trapper, avstiving, dører | Ikke kartlagt (ingen verdi i mengder.csv) | Dekket av påslaget for kjente mengder som ikke er kartlagt (36 t i middels) |
| M15.02, M15.04, M15.05 | Maling av kledningen, porter og lemmer, og vedlikehold av tregulvene (B2) | Ingen faktor for maling eller dører | Dekket av påslaget for kjente mengder som ikke er kartlagt (36 t i middels) |
| M11.05 | Ytterdører gitt til andre | Ingen faktor for dører | Ikke anslått. Bare unngått avfall |
| M8.02, M8.09–M8.12 | Avfall: takduk av PVC, takrenner, laminat, puss, limtre, asfaltplater og råteskadde bjelker | Vekten eller mengden er ikke kartlagt | Ikke anslått. Alt kartlagt avfall i rehabiliteringen gir 5,2 t, så dette er trolig lite |
| M8.06, M9.01–M9.03 | Transport av gravemassene til deponi og avstander til mottakene | Avstandene er ikke kjent | 1 018 t masser gir ca. 0,91 t per 10 km transport (`faktorer.csv:178`; avstanden er et anslag). Annet avfall er dekket av nøkkeltallet for C2 |
| M10.02 | Naturstein fra muren brukt igjen | Ingen faktor, og det er ikke avklart hvilket nytt produkt steinen erstatter | Erstatter steinen like mye ny betong (B30), øker gevinsten for ombruk med ca. 1,5 t (2,6 t med 15 m³). Ikke regnet, fordi det ikke er avklart hva steinen erstatter |
| M10.03 | Løs stein lagt som fundament | Erstatter ikke et bestemt produkt, og stein har ingen avfallsfaktor | Ikke anslått |
| M10.04, M10.05 | Gulvbord og kledning som tas ned og settes tilbake | Ikke kartlagt. Kledningen regnes som bevart | Ikke anslått |
| M10.06 | Materialer fra bodene brukt i midlertidige rom | Midlertidig bruk, mengden er ikke registrert (mengder.csv, rad M10.06) | Holdes utenfor |
| M5.22 | A4 for gipsplatene og lekter under gipsen | Gips-EPD-en oppgir ikke vekt, og lekter er ikke med i mengden | Ikke anslått |
| – | Byggeplassen ved grunnarbeidene (peling, lensing, pumping, oppstempling) og brannsikring ut over gipsen | Byggeplassen ut over kapp og svinn holdes utenfor i begge scenarioer (metode.md 4.5) | Trolig større i rehabiliteringen enn for et nybygg, så utelatelsen trekker gevinsten opp |

Boder og tekniske installasjoner (ventilasjon, sprinkler, el, heis) holdes utenfor i begge scenarioene, fordi de er like (metode.md 4.2).

### 5.3 Rader i mengdetabellen som ikke er brukt

| Rad | Hvorfor |
|:---|:---|
| M1.05, M1.06, M2.01, M3.01, M3.02 | Arealer til sammenligning i mengder.csv. Beregningen bruker bruttoarealet til bygget (M1.01), referansen i lavt tilfelle (M1.02), bruksarealet i søknaden som følsomhet (M1.03), arealet i energikartleggingen (M1.04) og M2.02 |
| M4.02, M4.03 | Betong og stål som blir stående: null produksjonsutslipp (metode.md 5.1). M4.02 gir densiteten for betong |
| M9.05 | A4 for betong er tatt fra EPD-ene, ikke fra forenklet avstand |
| M14.01, M14.03, M14.05, M14.06 | Andre energitall i energikartleggingen. Beregningen bruker tiltakspakke 1 (M14.02), og fjernvarme regnes med faktoren på forskjellen (avsnitt 3.6) |
| M11.03, M15.06 | Stålplatene gitt til andre eller beholdt: utelukker raden med nye plater. M15.06 er følsomhet, M11.03 er ikke avklart |

## 6. Alternativer og valg

| Valg | Valgt | Valgt bort | Konsekvens | Begrunnelse |
|:---|:---|:---|:---|:---|
| Areal | 3 456 m² bruttoareal for bygget og referansebygget, med krypkjelleren | 2 655 m² bruksareal i søknaden (uten krypkjelleren), 3 113 m² i energikartleggingen, 6 × 500 m² etter arkitekten | G 492 t med 2 655 m² | Hele bygget ut til ytterveggen, der mye av arbeidet er gjort (byggherren 2026-12-20). Nøkkeltallet er per m² bruttoareal |
| Referansebygget i lavt tilfelle | 2 011 m² bruttoareal, samme utleibare areal | Samme andel av det nye arealet som før | Lavere R i lavt tilfelle | Arealet er regnet som bruttoareal i kilden (65 % og 85 % utleibart), så det passer med nøkkeltallet og gir det minst gunstige ytterpunktet |
| 3.–5. etasje | Nedplukking og reetablering | reparasjon på stedet | G 0,94 t høyere med reparasjon | Ikke avgjort. Planene fra juni 2026 sier nedplukking, og det gir lavest gevinst (avsnitt 2.6) |
| Fundamentene mot kanalen og pelene | I referansen i middels og høyt tilfelle, med de samme mengdene | Bare i rehabiliteringen (brukt i lavt tilfelle); utenfor i begge | G 756 t mot 290 t i middels tilfelle | Et nybygg på samme tomt trenger fundamentering mot kanalen; «Tomtespesifikk vurdering av materialbruk til fundamentering» (`AVO:159–160`). Avsnitt 2.3 |
| Karet, tennene og ytterveggene mot muren | Bare i rehabiliteringen | Også i referansen | Lavere G | Gulv på grunn og vanlig fundamentering er i nøkkeltallet; resten følger av at muren bevares |
| Kjente mengder uten verdi | Påslag 25 % i alle tilfellene | Bare i lavt tilfelle | S 36 t høyere i middels | Lik behandling av vedlikehold og bygningsdeler som nøkkeltallet for nybygg har med |
| Utskifting av tekking, stålplater og kledning | 1 gang i perioden | Ingen utskifting | Høyere S | Nøkkeltallet for nybygg har B2 og B4 |
| Nøkkeltall nybygg, lavt | 306 kg/m², isolert hall | Lavverdien i `referanse.md:154`, uisolert hall | Høyere R i lavt tilfelle | Referansebygget er oppvarmet |
| Stolpene under brygga | Ombrukt rundtømmer | Betongsøyler | T 0,92 t høyere med betong | `rehabilitering_mot_nytt.md:108` |
| Stålplatene | Nye plater | Platene beholdes | G 15 t høyere om de beholdes | Ikke avklart; det forsiktige valget i `mengder.csv` |
| B45 og undervannsbetong | B35 M40 | Holdes utenfor | Trolig noe for lavt utslipp i S | Høyeste betongfaktor i `faktorer.csv` |
| Tekking | Stålplater for tak som stedfortreder | Holdes utenfor | Høyere S | Et tak av stålplater er et mulig valg, og det er den eneste takfaktoren |
| Hulprofiler for pelene | NEPD-7999-7662-NO (2,67 kg/kg) | NEPD-6136-5395-NO (2,36 kg/kg) | Høyere S | Den høyeste av to EPD-er |
| Gips | Gammel EPD med 25 % påslag | Uten påslag | Høyere S | Data eldre enn NS 3720 tillater (metode.md 3.3) |
| Avfallstransport (C2) | Nøkkeltall per m² BTA | Per tonn-km | Samme C2 i S og T | Avstandene er ikke kjent (rad M9.01) |
| Avfallsbehandling av tre i lavt tilfelle | 20 kg/t | 11 kg/t | Lavere G i lavt tilfelle | Høyere utslipp fra avfallet i rehabiliteringen gir lavere gevinst |
| Beregningsperiode | 50 år, 60 år som egen følsomhet | 60 år i høyt tilfelle | Ingen | Lengre periode øker vedlikeholdet i S mer enn nøkkeltallet for nybygg, så den gir ikke høyere gevinst |
| Vinduer | Levetid 40 år, glassinnsats etter 30 år, B2 skalert | B2 og B4 fra EPD-en uten skalering | Høyere S | EPD-en gjelder vindu uten aluminiumskledning |
| Energi i minilagersonen i nytt bygg | 47,0 kWh/m², uten romoppvarming | Rammen for lett industri | Driftsenergien trekker gevinsten ned | Metode.md 4.4. Tallet er et anslag |
| Fjernvarme | Forskjellen i energi regnet som varme | Fordeling på strøm og varme fra energiberegningen | Usikker | Fordelingen etter tiltak er ikke kartlagt (rad M14.04) |

## Kilder

`metode.md` (metoden og kildeforkortelsene), `mengder.csv` (mengdene, omtalt med rad-id), `faktorer.csv` (EPD-ene), `referanse.md` (nøkkeltall for nybygg, riving, avfall, strøm og biogent karbon), `beregning_inndata.json` (valg og nøkkeltall med kilde per verdi), `bakgrunn/enova/energikartlegging_v2/energikartlegging_v2.md` (energi), `../rehabilitering_mot_nytt.md` (status for valgene), `../stokker.md` (tømmeret og 3.–5. etasje) og `prosjektering/kjeller/mengder.md:33` (levert betong).
