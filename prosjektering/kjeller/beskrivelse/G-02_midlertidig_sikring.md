# G-02 Midlertidig sikring, oppstempling og rekkefølge

Del av felles grunnlag for kjelleren, versjon 3 (2026-12-03, revidert etter review og S28). Planen for oppstempling og rekkefølge er laget 2026-12-20 (oppgaven om midlertidig oppstempling og rekkefølge) og revidert to ganger samme dag etter kontrollen. Kilde-ID-ene (K…) står i `../kilder.md`, antakelsene (AN…) i `../antakelser.md`, beregningene i `../beregninger/beregninger.md` og mengdene i `../mengder.md`. Gulvet er +1,70 (E-25). **B** er plate 0,70 m som såle (anbefalt), og **A** er ISY-løsningen (prosjekteringslederen) med plate 0,45 m og punktfundamenter. Valget av fundamentering er ikke tatt (B1). Planen under gjelder B. Koter i NN2000. u er målt fra akse A, v fra akse 9 mot elva.

Tallene for oppstemplingen er regnet med `scripts/kjeller_oppstempling.py` og står i `../beregninger/oppstempling.json`. Planen skal kunne brukes av eget team og av en entreprenør. Den som utfører, lager arbeidstegningene (K-600) etter den.

## Omfang

- midlertidig oppstempling av bygget mens dagens søylefundamenter brytes ut og det graves og støpes under dem
- rekkefølgen for hele kjellerarbeidet, fase for fase, med stoppunkter
- sikring av sydveggen mot Fjordgata, langveggene og natursteinsmuren
- stempling av bjelkelag og vegger ved åpninger og der muren tas ned
- flomåpninger i byggefasen
- setningsmåling, peilerør og grenseverdier

## Svar først

- **Alle 35 søylene i kjelleren og utvidelsen** må avlastes før det graves under eller ved fundamentene deres. Ingen av dagens fundamenter kan bære under graving (`../notat_soyler_dybde.md`).
- **Lasten er liten fordi bygget er tømt:** høyst ca. 85 kN egenvekt per søyle og høyst ca. 210 kN dimensjonerende med byggeplasslast og snø (AN164, AN167, `oppstempling.json`, `per_soyle`). Tallet ca. 450 kN i bruksgrense, som stod her før, er lasten i drift og gjelder ikke byggefasen.
- **Valgt: stålbjelker under søylerekkene, felt for felt, med opplegg på plata som alt er støpt.** Plata støpes i felt fra tverrmuren mot Fjordgata. Søylene i et felt henges av på et bjelkepar under drageren før feltet graves, og får ny fot rett på plata når feltet er støpt.
  - I B4 og B3 ligger bjelkene på to opplegg: toppen av tverrmuren eller plata i nord, og en pute på urørt grunn sør for feltet.
  - I B2, B1 og bermen foran sydveggen krager bjelkene ut fra plata i forrige felt, med innstøpte ankerstag i plata bak. Der står ingen puter.
- **Det sterkeste argumentet er den vanntette plata.** Ingen stempler går gjennom den, og ingen last står på løs bunn under vann. Puter på bunnen av gropa ville måtte være 1,3–2,1 m brede og dekke 36–59 % av bunnen (`puter_paa_bunnen_forkastet`).
- **Hvert felt er 24–64 m³** og støpes med én pumpe i et tørt vindu.
- **Pelene er betinget av trykksonderingen:** plata i landkaret først, så pelene ved kanten, så trapperommet og karet. Planen virker både med og uten peler under karet.

## Grunnlag og forutsetninger

- **Søylene:** 35 søyler i K-102 rev. A (`tegninger_grunnlag.json`, `soyle_id`): 20 målte i akse 9–6, 10 langs murlinja, B-5 og 4 i utvidelsen i E–G. Fundamentene til de målte ligger over bunnen av gropa og brytes ut. Søylene langs murlinja og i E–G går trolig dypere, men mister innbindingen og stemples likevel (`../notat_soyler_dybde.md`).
- **Lasten** er regnet per søyle med lastareal etter nærmeste opplegg (AN167): egenvekt før ombyggingen 5,7 kPa, byggeplasslast 2,0 kPa (AN164) og snø 2,8 kPa. Veggene tar ca. 103 av 347 m². Dimensjonerende last er den største av likning 6.10a og 6.10b (K195). Byggeplasslasten og snøen er ca. 46 % av den karakteristiske lasten.
- **«Bygget er tømt»** betyr at det ikke står lager, materialer eller utstyr i etasjene over utover kravet under, og at det ikke legges påstøp, tegl eller nye innskudd før søylene står på ny fot. I fase 0 kontrolleres det at det ikke finnes tunge innskudd, påstøp eller takstein som lastkjeden ikke har med. Jekkraften kontrollerer lasten.
- **Dragerne:** underkant bjelker og dragere er ca. +4,10 (AN1). Hvilken vei dragerne går, dimensjonene og om de er skjøtt over søylene, er ikke kjent (AN165). Planen virker for begge retninger, men kartleggingen i fase 0 avgjør detaljene.
- **Grunnen der putene står** ligger på ca. +1,60 (`../notat_gravedybde_koter.md`). Det er ikke over vann: høyeste astronomiske tidevann er +1,63, med værtillegg 0,4 m mer (beregninger § 3), og gropa fylles fra kanalen før floa ved varslet oppstuving. Putene er derfor regnet med neddykket romvekt.
- **Tennene** (K-103, `tegninger_grunnlag.json`): ti tenner på tvers, bunn +0,10, senter v 1,935–18,00 med 1,785 m mellom.
- **Heisgruben:** lav grube i grunnlaget, støpt i ett med plata, vanlig grube i spuntkasse som reserve (`../notat_heis.md`, «Alternativer og valg for heisen»).
- **Pelene:** prisgrunnlaget er fra 2026-12-20 peler ved kanalkanten og peler under karet (`../notat_glidning.md`, toppen og «Byggefasene», F-02, `../notat_fundamenter_kanal.md`). Antallet, dimensjonen og plasseringen står der og gjentas ikke her. Stabiliteten rettes fortsatt. Om karet får peler under seg, færre strekkpeler eller ingen, er ikke avgjort. **Hele pelefasen er betinget av trykksonderingen.** Viser den bløt leire, holder ingen fase etter at karet er belastet, og planen må gjøres om.

## Krav til byggeplassen (kontraktskrav)

- **Last i etasjene over** stemplede felt: høyst 1,0 kPa i høyst to etasjer samtidig, og ingen lagring av materialer. Byggherren skal godkjenne unntak skriftlig.
- **Plata som opplegg og forankring:** stempler, vippepunkter, strekkforankringer og pressrammer settes på en plate først når den har minst 30 MPa målt med modenhetsmåling eller terninger (ca. 70 % av B45, AN168). For en utkraget bjelke gjelder kravet plata med vippepunktet, plata med ankeret og skjøten mellom dem. Det bores ikke i den vanntette plata i kjelleren. Ankre for pressrammer i den plata støpes inn på samme måte som ankerstagene for bjelkene.
- **Skjøtene mellom feltene** har gjennomgående armering i over- og underkant, minst minimumsarmeringen, så feltene virker sammen (AN186). Uten det holder ikke forankringen og bæreevnen under vippepunktene (under).
- **Toppen av tverrmuren som opplegg:** steinene der stempelet skal stå, må ligge fast, uten åpne fuger eller riss. Lastfordelingsplata (ca. 0,6 × 0,6 m stål på mørtelseng minst 30 mm) skal ligge på minst to steiner, minst 0,5 m fra innsiden av muren. Trykket er høyst ca. 0,3 MPa. Holder ikke steinene, legges en lastfordelende bjelke over flere steiner (AN168).
- **Ingen opphenging i bjelkelaget** som bæres av stemplene, verken av bjelker, løfteutstyr eller annet.
- **Tallene i G-02 gjelder** til kontrollplanen for geoteknikk eller den kontrollerende godkjenner andre tall skriftlig. Kontrollplanen kan skjerpe dem, men ikke lempe dem uten ny beregning.

## Hva som stemples

| Del | Hvordan | Når |
|---|---|---|
| Søylene langs murlinja og i akse 6 (felt B4 og B3) | Bjelkepar på to opplegg langs søylerekka (type U) | Før feltet deres graves |
| Søylene i akse 7 og 8 (felt B2 og B1) | Utkraget bjelkepar fra plata i forrige felt (type K) | Før feltet deres graves |
| Søylene i akse 9 (innerste rad, stål) | Står på sine fundamenter mens B1 graves, med avstivet sørkant av B1 (stendere, planker og stivere mot B2). Så utkraget bjelkepar fra plata i B1 (type K) | Fra før bermen tas bort til platestripen under dem har fått styrke |
| Søylene i utvidelsen (E-3a/b, F-3a/b) | Søyleåk på to stempler på plata i landkaret (type Å) | Før vangene E og F pigges ned til +0,75 |
| B-7 og C-7 ved heisgruben | Som de andre i B2. Bjelkene krager ut over gruben og grøftene, og ingen stempler står i dem | Fra før B2 graves til plata med gruben har fått styrke |
| Bjelkelaget ved tilkomståpningen (gulvåsen fjernet, stemplet med 2x6, e-post 23.11) | Utveksling med stålbjelke på to stempler, dimensjonert når åpningen er målt | Før kjellerarbeidet starter |
| Svillen og bjelkelaget på den delen av tverrmuren som tas ned i trappesonen (N-01) | Kort utvekslingsbjelke på stempler, nord på plata i landkaret og sør på plata i B4 | Før muren plukkes ned, etter at B4 er støpt |
| Toppen av sydveggen | Holdes av etasjeskillet, ellers skråstivere fra plata (under) | Fra understøpingen til V-01 har fått styrke |
| Langveggene | Ingen toppstøtte. Berm til plata er støpt inntil (under) | – |
| Tverrmuren | Undergraves ikke, og stemples ikke. Toppen brukes som opplegg for bjelkene i B4 | – |

## Feltene

I B4, B3 og B2 ligger feltgrensa 1,30 m sør for senteret av den sørligste tanna i feltet (mellom 1,0 og 1,535 m). Da står grøfta for tanna minst ca. 1,8 m fra putene, og neste tann ligger helt i neste felt. B1 slutter ved nordkanten av grøfta for tann 3 (v 5,76, 1,53 m sør for tanna i B1), så tann 3 hører til bermen. Feltkantene mellom feltene forbaues og er 0,75 m høye (`utvekslingsbjelker_per_felt`, `utkragede_bjelker`). Sørkanten av B1 er avstivet mot B2 (fase 5).

| Felt | v | Søyler | Plate | Bjelkene |
|---|---|---|---|---|
| B4 | 16,70–19,45 | langs murlinja | ca. 33 m³ | To opplegg: toppen av tverrmuren og pute sør for akse 6 |
| B3 | 13,13–16,70 | B-5 og akse 6 | ca. 43 m³ | To opplegg: plata i B4 og pute mellom akse 7 og 8 |
| B2 | 7,775–13,13 | akse 7 og heisgruben | ca. 64 m³ | Utkraget fra plata i B3 |
| B1 | 5,76–7,775 | akse 8 | ca. 24 m³ | Utkraget fra plata i B2 |
| Bermen | 0,45–5,76 | akse 9 | ca. 63 m³ i lengder | Utkraget fra plata i B1 |

- **B3 kan ikke krage ut fra B4.** Med vippepunktet 0,4 m inn på B4 og ankeret 0,6 m fra kanten mot tverrmuren blir den bakre armen bare 1,75 m, og forankringene blir til sammen ca. 1 460 kN. B4 veier ca. 820 kN tørr og ca. 470 kN når gropa er fylt, og har ingen plate nord for seg (`B3_utkraget_fra_B4_forkastet`).
- **F-8 står over sørkanten av B2.** Kanten trekkes rundt fundamentet med minst 0,5 m klaring, og hjørnet graves med B1. Der vippepunktet for F-8 kommer i den hakken, flyttes det minst 0,4 m inn på plata i B2.
- **Gamle fundamenter som fortsatt bærer** og ligger innenfor linja 1:1 fra bunnen av en tanngrøft i nabofeltet (B-8 ved tann 5 i B2): grøfta graves der i korte lengder, høyst 1,5 m, forbaues og støpes i samme vindu.
- **Tann 3** (v 5,26–5,76) hører til bermen. Grøfta graves inntil kanten av plata i B1 i lengdene i bermen i fase 5 (høyst ca. 2,1 m). Grøftesiden mot B1 holdes av plankene mot stenderne i sørkanten av B1. Plata i B1 er regnet utkraget over sonen innenfor 1:1 fra grøfta (under, «Vippepunktene ved en åpen grøft»).

## Typene

**Type U, bjelkepar på to opplegg (B4 og B3):**
- To stålbjelker, én på hver side av søylen, med tverrstykker under drageren tett inntil søylen på begge sider. Går drageren på tvers av bjelkene, ligger den rett på dem.
- Hver ende står på ett stempel under et felles tverrstykke. Nordre ende står på toppen av tverrmuren (B4) eller plata i B4 (B3). Søndre ende står på en pute på urørt grunn sør for feltet, minst 0,75 m fra den forbaute feltkanten (utenfor linja 1:1 fra bunnen av den) og minst 0,5 m fra et gammelt fundament som fortsatt bærer. Er det ikke plass før neste søyle i rekka, føres bjelken forbi den.
- 2 × HEB 160–340, spenn 4,5–8,8 m. Utnyttelsen er høyst ca. 0,6, og reaksjonene er høyst ca. 160 kN dimensjonerende.

**Type K, utkraget bjelkepar (B2, B1 og bermen):**
- Bjelkeparet ligger over et vippepunkt, et stempel på plata i forrige felt 0,4 m inn fra kanten. Bakenden holdes ned av innstøpte ankerstag i plata bak (under).
- 2 × HEB 160–450, utkraging 0,7–3,25 m. Vippepunktet tar høyst ca. 355 kN og forankringen høyst ca. 170 kN dimensjonerende per bjelkepar.
- Søndre feltkant har ingen last, og det trengs ingen puter.

**Strekkforankringen (type K)** (`forankring_og_plata`, AN186):

| Felt som henger | Vippepunkt | Ankeret | Bakre arm | Forankring, sum / største par |
|---|---|---|---|---|
| B2 (akse 7) | plata i B3, v 13,53 | plata i B4, v 17,30 (0,6 m fra skjøten mot B3) | 3,77 m | ca. 635 / 167 kN |
| B1 (akse 8) | plata i B2, v 8,175 | plata i B2, v 11,675 (1,46 m fra skjøten mot B3) | 3,5 m | ca. 320 / 88 kN |
| Bermen (akse 9) | plata i B1, v 6,16 | plata i B2, v 9,66 (1,88 m fra skjøten mot B1) | 3,5 m | ca. 465 / 104 kN |

- **Typen:** innstøpte ankerstag, ett per bjelke. Gjengestang M24 8.8 med ankerplate 150 × 150 × 20 mm på underkantarmeringen og skjøtehylse i en plastkonus ca. 0,1 m under overflaten, og svellering midt på staget. Stanga over plata skrus i hylsa når bjelken settes, og skrus ut når den flyttes. Konusen støpes igjen med svellende mørtel. Staget går ikke gjennom undersiden av plata, og den vanntette plata får ingen hull. Ankrene støpes inn når plata støpes, etter en mal for hver søylerekke, med ett reserveanker 0,3 m lenger bak per bjelke. **Ingenting bores** (største borehullsdybde 0).
- **Kapasitet:** staget har utnyttelse høyst ca. 0,49. Betongkjeglen (utriving) for de to ankrene i et par, 0,6 m fra skjøten, tar ca. 433 kN dimensjonerende mot 167 kN (ca. 0,39). Det tilsvarer at kjeglen holder fra ca. 5 MPa. Kravet om 30 MPa styrer, og det nås vanligvis etter 5–7 døgn. Limte stag ble forkastet fordi godkjenningene ofte krever eldre betong, og hullene går inn i den vanntette plata.
- **Oppløft under vann (gropa fylt, egenvekt × 0,9 med oppdrift):** B4 alene løfter av forankringene for B2 (ca. 70 kN for lite). Med B3 og B4 sammen over skjøten står resultanten på jorda, og det holder. For bermen har B1 alene for liten bæreevne under vippepunktene (ca. 3,2) og velter uten jorda innenfor 1:1 fra grøfta. Med B1 og B2 sammen holder det. Søylene i B1 henger i B2 alene, og det holder.
- **Bæreevnen under vippepunktene** (Fyll, middels under vann, som putene): med skjøten virksom og grøfta ved plata forbaut er utnyttelsen høyst ca. 0,88 (B2 henger i B3 og B4, gropa fylt), 0,65 (B1) og 0,43 (bermen). Uten samvirke over skjøten (B3 alene) blir den ca. 2,0, og uten jord innenfor 1:1 fra en uforbaut tanngrøft langs hele plata ca. 2,0 (B2) og 1,5 (B1). Bermen holder også uten jorda innenfor 1:1 fra grøfta for tann 3 (ca. 0,96).
- **Skjøtene må overføre** høyst ca. 105 kNm/m og 6 kN/m (B3/B4) og 71 kNm/m og 27 kN/m (B1/B2), med 1,1–1,3 ganger gjennomsnittet for den tyngste søylerekka. Minimumsarmeringen (ca. 934 mm²/m i over- og underkant) gir ca. 227 kNm/m og 233 kN/m ved 30 MPa. Plata mellom vippepunkt og anker får høyst ca. 106 kNm/m, som trenger ca. 440 mm²/m (`betong_minimumsarmering`).

**Vippepunktene ved en åpen grøft** (`kant_ved_grøft`): vippepunktene står 0,11–0,34 m innenfor linja 1:1 fra bunnen av den nærmeste tanngrøfta i feltet som graves (tann ved B3-kanten, tanna i B1 og tann 3). Plata er regnet som utkraget fra linja med full last i vippepunktet og uten jord under. Det verste er kanten av B1 ved tann 3: ca. 65 kNm/m og ca. 270 mm²/m, mot minimumsarmeringen ca. 934 mm²/m, og skjær ca. 0,08 mot 0,38 MPa.

**Nedbøyning:** jekkingen tar ut nedbøyningen fra egenvekten. Byggeplasslasten og snøen gir høyst ca. 7 mm etterpå (1/500 av ca. 3,5 m mellom søylene, `nedboyning_variabel_mm`). Det er derfor bjelkene er så stive.

**Stemplene:** stålstempler med skrujekk, CHS 114,3 × 6,3 (S355) eller tilsvarende med dokumentert kapasitet: minst ca. 200 kN i endene av type U og minst ca. 400 kN i vippepunktene. Lengden er 0,8–2,0 m, og utnyttelsen er høyst ca. 0,62 med knekkurve c.
- **Sidestabilitet:** et stempel under et felles tverrstykke er et ledd. Toppen boltes til tverrstykket og bjelkeparet. Hvert stempel får to skråavstivere i hver sin retning ned til puta eller plata. På puta festes de med ankre. På plata festes de til en fotplate som er boltet til lastfordelingsplata under stempelet, fordi det ikke bores i plata. Bjelkeparet bindes sammen med tverrbånd ca. hver 2. m, og overflensen festes med klammer til drageren eller tverrstykkene.
- Stemplene beskyttes mot påkjørsel fra minidumperen.

**Putene (B4 og B3):**
- Betongplate eller stålplate på treunderlag, 0,15 m, på avrettet grunn. Størrelsene er 0,8 × 0,8 m til ca. 1,6 × 1,6 m, med dimensjonerende trykk høyst ca. 35 kPa (`pute_sor`).
- Regnet med neddykket romvekt for «Fyll, middels» og dimensjonerende bæreevne (baereevne.json, AN166). Viser prøvehullet fylling med mye koks («Fyll, svak og lett»), økes putene til bredden i `B_m_kvadrat_per_sett_under_vann` (høyst ca. 2,0 m).
- Puta står utenfor linja 1:1 fra bunnen av den forbaute feltkanten, så kanten ikke reduserer bæreevnen. Forbauingen dimensjoneres for lasten fra puta.
- Putene kontrolleres etter hver flo som har fylt gropa.

**Type Å, søyleåk:** 2 × HEB 160, ca. 1,8 m, tvers under drageren ved søylen, ett stempel i hver ende på plata i landkaret (`aak_i_utvidelsen`).

**Lastoverføring:**
- Endestemplene og vippepunktet settes til anlegg og låses først.
- Ved hver søyle står en flatjekk eller hydraulisk jekk med lastcelle mellom bjelkeparet og tverrstykket (det er satt av 0,20 m til tverrstykke, jekk og kiler). Høyden ved søylen måles med laser eller måleur.
- **Før søylen kappes, festes den til drageren** med stålvinkler og bolter, så den følger drageren. Kan den ikke festes, kappes den under drageren og erstattes av den nye søylen.
- Søylene på samme bjelke jekkes én om gangen fra den som står nærmest opplegget med størst last, og så etterjusteres alle til målkraften.
- **Målkraften** er beregnet egenvekt (`jekk_maal_kN`), men minst 20 kN for de ti søylene med beregnet egenvekt under 20 kN (B-4c, B-4b, B-4a, C-4b, D-4, E-3a, E-3b, E-4b, F-3b og F-4b). Det jekkes til søylen løfter seg ca. 1–2 mm av fundamentet. Når jekkraften når 1,15 × målkraften (`jekk_stopp_kN`) før søylen løfter seg, stanses det, og lastveien undersøkes.
- Så kiles det, og jekken avlastes. Lastcellen blir stående ved hver søyle mens den står på bjelken.
- Den nye foten (K-301, F-01) støpes eller monteres på plata, og lasten jekkes over til den på samme måte før bjelkene senkes.

**Adkomst, løft og flytting:**
- Bjelkene er opptil ca. 9,2 m og ca. 1,3 t (`bjelkeliste`). De leveres i deler på høyst ca. 4,5 m med boltet endeplateskjøt, og skjøten dimensjoneres for momentet der den står. I type K faller momentet lineært fra vippepunktet til null ved ankeret. Med den fremre delen på høyst 4,5 m står skjøten 0,95–3,5 m bak vippepunktet og får høyst ca. 285 kNm per bjelke, under 0,3 av kapasiteten (`utkragede_bjelker`, `skjot`). I type U lages skjøten for full kapasitet i profilet. Delene tas inn gjennom tilkomståpningen og kjøres på rulleplater eller minidumper.
- Bjelkene løftes ca. 2 m med jekketårn (kryssstabler med jekk) eller løftebukker som står på plata eller på puter, aldri hengt i bjelkelaget.
- Den frie høyden (1,75–2,8 m, ikke målt) måles i fase 0, og utstyret velges etter den.
- Det er fem oppsett (B4, B3, B2, B1, bermen) med fem bjelkepar hver, til sammen 25 oppsett og 25 flyttinger av par. Med to sett bjelker kan neste felt forberedes mens stripene i forrige felt støpes.

## Rekkefølge, fase for fase

Hver fase har et stoppunkt. Neste fase starter ikke før det som står i stoppunktet er kontrollert og ført i loggen.

**Fase 0 – forarbeid.**
- Kartlegging per søyle: drageren (retning, dimensjon, skjøter over søylen), søylefestet og hvordan søylen kan festes til drageren, og hvor fundamentet ligger og hvor stort det er (G4). Søyle-ID etter K-102.
- Lasten: tunge innskudd, påstøp og takstein som lastkjeden ikke har med, og den frie høyden under dragerne og i krypkjelleren.
- Foten av langveggene kontrolleres på stedet før det graves langs dem, også de øverste 20 cm. Det graves ikke under en linje 1:1 fra foten uten regnet avstiving. Fram til foten er sett, gjelder stripene på K-403, som er regnet fra høyeste antatte fot.
- Det kontrolleres at etasjeskillet holder toppen av sydveggen (AN87), ellers planlegges skråstivere.
- Toppen av tverrmuren der stemplene for B4 skal stå, kontrolleres (kravene over).
- Nullmåling av setningspunktene på sydveggen og på Fjordgata 28 og 32, og av de fire peilerørene gjennom minst én springflo–nippflo-syklus (beregninger § 5). Peilerørene utenfor langveggene står i fyllet under nabobyggene. Det krever lov fra naboen, eller rør som bores skrått gjennom muren fra innsiden (Riksantikvaren).
- Utvekslingen ved tilkomståpningen settes opp.
- Resultatet fra prøvehullet og trykksonderingen avgjør jordsettet for putene og om pelefasen gjelder.
- *Stoppunkt 0:* kartleggingen, foten, etasjeskillet, toppen av tverrmuren, nullmålingen, materiellet (bjelker, stempler, jekker, lastceller og puter med dokumentert kapasitet) og arbeidstegningen K-600 er på plass.

**Rekkefølgen for pelene og karet er fastsatt av den globale stabiliteten** (`../notat_glidning.md`, «Byggefasene», middels leire): plata i landkaret, så pelene ved kanten og koblingen til plata, så trapperommet og karet. Trapperommet og karet belastes ikke før pelene under dem er satt og koblet. Plata i landkaret før pelene endrer sikkerheten lite. Trapperommet eller karet før pelene senker den så mye at de rekkefølgene ikke er tillatt. Gravingen for karet avlaster grunnen der de dype glideflatene starter, og kan gå før pelene er ferdige. **Fase 1, 2, 4 (pelene under karet) og 9 er betinget av trykksonderingen,** som skal foreligge før rekkefølgen låses.

**Fase 1 – landkaret (F-02).**
- Kantbjelken og plastringen graves og støpes i korte seksjoner ved springlavvann. Hver seksjon er et stoppunkt, og seksjonslengden og tiden åpen settes av den prosjekterende når stabiliteten for den åpne seksjonen er regnet (tillegg 2026-12-20, kontrollplanen for geoteknikk KG20).
- Plata i landkaret støpes i seksjoner ved lavvann, med utsparinger for pelene.
- *Stoppunkt 1:* plata har minst 30 MPa før den brukes som opplegg eller mothold.
- *Før plata i landkaret støpes* (tillegg 2026-12-20): armeringen i vangene E og F er skannet og beslutningen om vangene er tatt, og målepunktene og inklinometrene ved kanten er satt og nullmålt (`../notat_heis.md`, «Det som låses når det støpes», kontrollplanen for geoteknikk KG5 og KG6).

**Fase 2 – pelene ved kanalkanten (betinget av trykksonderingen, under revisjon 2026-12-20).** Antallet, dimensjonen og detaljene står i F-02 og `../notat_fundamenter_kanal.md`.
- **Før pelingen** (tillegg 2026-12-20): prosjektets elementberegning av armeringsvirkningen er gjort, viser at natursteinsmuren tåler bevegelsen, og grensene og tiltakene for muren og karet er satt fra den (`../notat_sporsmal_geoteknikk.md`). Det er et stoppunkt (kontrollplanen for geoteknikk KG2 og KG16).
- **To prøvepeler først,** med registrert pressekraft og plugghøyde per meter og en statisk prøvebelastning. Motholdet kontrolleres med plugg i prøvepelene før de andre settes.
- **Åpne rør:** lukket spiss er ikke tillatt. Plugghøyden registreres i hvert rør. Henger jorda inne i røret etter, eller stiger pressekraften mot motholdet, bores eller spyles pluggen ut før pressingen fortsetter.
- **Rekkefølgen:** fra raden ved kanalkanten og innover mot muren, annenhver pel i hver rad, så jorda presses innover og ikke mot kanalen.
- **Stoppkriterier:** poretrykksmålere i leira og inklinometer ved kanten (kontrollplanen). Arbeidet stanses ved poreovertrykk over ca. 20 % av effektivspenningen, ca. 5 mm bevegelse ved kanten, eller plugg i røret, og fortsetter når poretrykket har falt og årsaken er funnet.
- **Mothold:** fra en ramme forankret i plata i landkaret og i 2–4 peler som alt er presset ned og kan ta strekk. Den første pelen i hvert felt presses mot midlertidige forankringer. Motholdet er ikke stempler, bjelker eller noe annet som bærer bygget. Pressutstyret holdes unna kanten når det ikke presses der.
- **Fri høyde** i krypkjelleren (ca. 2,0–2,5 m, ikke målt) måles før metoden låses.
- **Vibrasjoner og setning** (tillegg 2026-12-20): grensene for bygget, naboene, natursteinsmuren og understøpingene settes før pelingen starter, og følges mens det presses. Til grensene finnes, rammes eller vibreres ingenting (kontrollplanen for geoteknikk KG4 og KG15, arbeidsbeskrivelsen for målinger og prøver M10).
- Arbeidet kan gå samtidig med fase 3 og gravingen i fase 4. Det presses ikke peler mens en seksjon av kantbjelken eller plastringen står åpen, og raden nærmest muren presses ikke mens grøfta for den siste tanna eller seksjoner langs tverrmuren står åpne (felt B4).
- *Stoppunkt 2:* pelene ved kanten er satt, kontrollert (skjøtene, lengden, pressekraften og plugghøyden) og koblet til plata, og utsparingene er støpt igjen. Før det støpes ingen plate i kjelleren, og trapperommet bygges ikke.

**Fase 3 – understøping av sydveggen og langveggene fra dagens nivå** (`../notat_natursteinsmur.md`, avsnittet «Understøpingen av sydveggen og langveggene», og avsnittet om veggene under).
- Én av fire seksjoner under sydveggen og én av tre under langveggene om gangen.
- Seksjonene ned til +0,10 graves og støpes i det samme tørre vinduet ved lavvann, og lenses bare mens peilerøret utenfor den veggen står under ca. 0,0 (beregninger § 5). Fiberduk og pukk legges i bunnen og mot muren før støpen. En seksjon står aldri åpen over en flo. Rekker den ikke å bli støpt, fylles den med filter og pukk, og gropa fylles fra kanalen før floa.
- Står et gammelt søylefundament nærmere arbeidsgropa enn linja 1:1 fra bunnen av den (søylene i akse 9, B-rekka og eventuelt F-rekka), forbaues arbeidsgropa også mot innsiden, slik jordveggen forbaues.
- **Før hver seksjon støpes** (tillegg 2026-12-20): bunnen kontrolleres og signeres som stoppunkt (kontrollplanen for geoteknikk KG7), og forbauingen kontrolleres som kontrollpunkt (KG8).
- *Stoppunkt 3:* alle seksjonene er støpt og tørrpakket. Målingene etter hver seksjon er under varselgrensen.

**Fase 4 – felt for felt fra tverrmuren mot Fjordgata** (B4, B3, B2, B1, tabellen under «Feltene»). I hvert felt, i denne rekkefølgen:
1. Bjelkeparene settes under søylerekkene, søylene festes til dragerne, og lasten jekkes over (over).
2. *Stoppunkt 4a:* jekkraften ved hver søyle er mellom målkraften og 1,15 × målkraften, høyden etter jekking er lest av, materiellet til forbauingen av feltkanten ligger klart, og puter og vippepunkter er kontrollert.
3. Feltet graves til +0,85. Feltkanten mot neste felt forbaues, 0,75 m høy. De gamle fundamentene i feltet brytes ut ned under renseskiktet (G-03). Fiberduk og pukk legges langs murene parti for parti, i det samme tørre vinduet som partiet graves. Gropa lenses med høyst 15 l/s, først når peilerørene står under ca. +0,96 (beregninger § 5).
4. **Pelene under karet i feltet, hvis de blir en del av løsningen (betinget av trykksonderingen, etter stoppunkt 2):**
   - De presses fra bunnen av feltet med de samme kravene som i fase 2: åpne rør, plugghøyden, annenhver pel og stoppkriteriene.
   - Rekkefølgen i feltet er fra nord mot sør, som feltene, så jorda presses bort fra kanalen.
   - Motholdet tas av en ramme forankret i peler som alt står og i plata i forrige felt. De første pelene i B4 presses mot midlertidige forankringer.
   - Pressutstyret står mellom bjelkeparene, der den frie høyden er ca. 3,2 m (fra +0,85 til ca. +4,10). Pelene står minst ca. 0,9 m fra senterlinja til hver søylerekke (AN169).
   - En pel i en tannlinje støpes inn i tanna.
   - Høyden ved søylene og putene følges mens det presses, og pressingen stanses ved ca. 5 mm bevegelse.
   - Setningen av understøpingene og nabobyggene og vibrasjonene følges også, med grensene som er satt før pelingen (tillegg 2026-12-20, kontrollplanen for geoteknikk KG15, AN199).
5. Tennene i feltet graves til +0,10 og støpes i det samme tørre vinduet, med duk og pukk i bunnen og mot muren. Grøftene lenses bare mens peilerøret utenfor står under ca. 0,0 (beregninger § 5). En grøft ved muren står aldri åpen over en flo. Der en tann møter en langvegg, er seksjonen under veggen støpt før grøfta graves. Ligger en grøft innenfor linja 1:1 fra et gammelt fundament som fortsatt bærer, graves den i forbaute lengder på høyst 1,5 m og støpes i samme vindu. Ligger den innenfor 1:1 fra vippepunktene (tanna nærmest plata med vippepunktene), forbaues og avstives grøftesiden mot plata, og grøfta graves i lengder på høyst 1,5 m, én om gangen ved hvert vippepunkt. Jorda under plata må bli stående: uten den er bæreevnen under vippepunktene for liten (over). Bermen i fase 5 har egne lengder.
6. I B2: heisgruben graves til +0,35 i et tørt vindu rett før plata støpes, og støpes i ett med plata, delen ved gruben først ved lavvann. Den lenses bare mens peilerørene mot Fjordgata 32 og mot nord står under ca. +0,25.
7. Renseskikt, XPS og armering. XPS-en festes eller ballasteres så den ikke flyter opp når gropa fylles. Etter hver flo spyles bunnen og støpeskjøten mot forrige felt.
8. *Stoppunkt 4b:* pelene i feltet (hvis de finnes) er satt og kontrollert, tennene er støpt, XPS-en ligger fast, armeringen og fugebåndet mot forrige felt er kontrollert og rent, og det er et tørt vindu og ikke varslet stormflo.
9. Midten av feltet støpes med én pumpe, over eventuelle pelehoder, som kobles til plata slik F-02 viser. Plata støpes ikke før pelene under den er satt.
10. Langs langveggene står bermen til midten av feltet er støpt. Så tas den bort i lengder på ca. 1,4 m, én av fem om gangen, med stivere der veggen ikke står fritt (fra Fjordgata til ca. v 8), og stripene støpes.
11. *Stoppunkt 4c:* plata under søylene har minst 30 MPa. Søylene i feltet får ny fot på plata, og lasten jekkes over. Bjelkene senkes og flyttes til neste felt når høyden har vært stabil i 24 timer.

**Hva pelene inne i bygget betyr for stemplingen (bare hvis karet får peler):**
- Bjelkeparene ligger over søylerekkene, og pelene settes mellom dem. Pelene under karet må derfor stå utenfor en stripe på ca. 1,8 m langs hver søylerekke (u ca. 2,3, 5,6, 9,1, 12,2 og 14,6). Det er en følgeendring til pelene.
- Putene står sør for B4 og B3 og blir nærmest der det presses sist. Høyden og stoppgrensen fanger løft og poreovertrykk. I B2, B1 og bermen står ingen puter.
- Bjelkene står lenger, fordi feltet står åpent til pelene er satt. Med to sett bjelker holdes framdriften. Bunnen kan bli fylt av springflo mens det presses, og pressutstyret må tåle det eller løftes opp før floa.
- Peler under stripa foran sydveggen (v under ca. 5,8) kan ikke presses i en åpen bermlengde, som bare står åpen noen dager. De plasseres nord for B1 (anbefalt), eller presses fra bermtoppen med forlenger før bermen tas bort. Det samme gjelder pelene nærmest langveggene: de settes innenfor bermfoten, eller presses fra bermen før den tas bort.
- Uten peler under karet faller punkt 4 bort, og resten av rekkefølgen står.

**Fase 5 – bermen foran sydveggen og søylene i akse 9.**
- Mens B1 graves, står søylene i akse 9 på sine fundamenter. Sørkanten av B1 (v 5,76) står loddrett i stedet for skråningen, så bermen står helt fram til B1 og fundamentene i akse 9 ligger utenfor linja 1:1 fra bunnen av kanten (minst ca. 1,6 m, mot høyst ca. 1,45 m som trengs). Bermen blir da større enn i dimensjoneringen, som er på den sikre siden for sydveggen. Ingen puter står på bermen.
- **Sørkanten av B1** (`sorkant_B1`, AN187): terrenget ved kanten er ca. +1,60, så kanten er trolig ca. 0,75 m høy. Den er dimensjonert for opptil 1,3 m (+2,15), fordi terrenget ikke er målt, med jord- og vanntrykk i hvile (vann bak på +1,35 og gropa lenset), 20 kPa på bermen og lasten fra fundamentene i akse 9 bak.
  - B1 graves langs kanten i strekk på ca. 3 m. I hvert strekk presses stendere HEB 160 ned fra bunnen, c/c 1,4 m (14 stk.), ned til +0,05 (innbinding 0,8 m, ca. 2,1 m lange), og planker 73 mm (C24) settes i kanten etter hvert som det graves.
  - Hver stender holdes av en stiver CHS 88,9 × 5,0, ca. 1,75 m, på +1,15 mot kanten av plata i B2, med lastfordelingsplate. Kraften er høyst ca. 85 kN per stiver (utnyttelse ca. 0,28), ca. 990 kN i alt. Den tas av friksjonen under B2–B4 og tennene i B2 (ca. 0,60).
  - Stiveren står 0,2 m under fugeblikket (+1,35) og trenger ingen utsparing for det. Stenderne står med bakre flens ca. 0,1 m inn fra kanten, med stålklosser mot plankene, så fugeblikket i skjøten mot platestripen går klar. Stenderne og stiverne støpes inn i B1 og blir stående.
  - Tanna skyves inn i bermen. Kilen bak er ca. 1,2 m og når ikke fundamentene i akse 9 (minst 1,6 m). Ved forventet høyde (0,75 m) er kraften ca. 41 kN per stiver.
- Når plata i B1 har minst 30 MPa, settes søylene i akse 9 på utkragede bjelkepar fra plata i B1. Vippepunktet står på v ca. 6,16, og ankrene i plata i B2 på v 9,66 (`utkragede_bjelker`, «Bermen (akse 9)»: utkraging 2,6–2,9 m, 2 × HEB 300–320). For rad B og C står ankrene i bunnen av heisgruben, som er en del av plata.
- Bermen tas bort i lengder på høyst ca. 2,1 m, én av fem om gangen, med stivere fra plata til foten av understøpingen (`../notat_natursteinsmur.md`, «Fasen der bermen tas bort»). Plankene i sørkanten av B1 tas ut i lengden etter hvert som det graves. Tennene 1–3 graves og støpes i det samme tørre vinduet, og platestripen støpes de neste dagene. Grøftesiden for tann 3 mot B1 holdes av planker mot stenderne. Den lengste lengden (2,1 m) gjelder også ved vippepunktene, fordi plata i B1 holder vippepunktene uten jorda innenfor 1:1 fra grøfta (over). Neste runde starter når stripene har fått ca. 2 døgn. Rekkefølgen av lengdene er fri, fordi søylene i akse 9 henger i bjelkene over hele bermen.
- **Stiverne og fugeblikket:** stiverne står midt i platas tykkelse (+1,35), der fugeblikket i skjøten mellom B1 og platestripen ligger (T-01). Stiveren settes mot en lastfordelingsplate med utsparing for fugeblikket, festet over og under blikket til hylser som støpes inn i kanten av B1 (det bores ikke). Senteret blir +1,35, og blikket blir helt.
- Søylene i akse 9 får ny fot når platestripen under dem har minst 30 MPa.
- *Stoppunkt 5:* stripene langs langveggene er støpt før bermen foran sydveggen tas bort, og søylene i akse 9 henger i bjelkene før den første lengden graves.

**Fase 6 – vegger og overføring av lasten.**
- V-01 støpes mot understøpingen. Toppstøtten av sydveggen fjernes når V-01 har fått styrke.
- Søylene som ennå står på bjelker, får ny fot, og lasten jekkes over.
- *Stoppunkt 6:* alle søylene står på ny fot, og høyden er stabil.

**Fase 7 – utvidelsen i E–G og muren i trappesonen.** Etter B4.
- Svillen og bjelkelaget på den delen av tverrmuren som skal tas ned, stemples (nord på plata i landkaret, sør på plata i B4). Muren plukkes ned (N-01).
- Søylene E-3a/b og F-3a/b settes på søyleåk på plata i landkaret før vangene E og F pigges ned til +0,75. Plata i utvidelsen støpes, og søylene får ny fot.

**Fase 8 – deleveggene og karet koblet til bygget.** Deleveggene (V-03, ballast) støpes når pelene under hele karet (hvis de finnes) er satt og koblet. Flomåpningene plugges når karet er koblet til bygget (T-01).

**Fase 9 – trapperommet (V-04), med forbehold, betinget av trykksonderingen.** Trapperommet regnes om etter at pelene ble lagt under kassen. Fasen bygger på løsningen i V-04 slik den står, og kan bli endret. Kassen bygges etter stoppunkt 2, på plata i landkaret og vangene E og F, og kan gå samtidig med fase 3–6. Fugen mot karet monteres når både kassen og utvidelsen er støpt.
- *Tillegg 2026-12-20:* stagene i vangene E og F settes først når kjerneprøvene viser minst C20/25, og prøves før XPS-en legges. Fugeprofilen monteres med den forhåndsforskyvningen som er bestemt, og målepunktene over fugen nullmåles ved montering (`../notat_heis.md`, kontrollplanen for geoteknikk KG5 og KG17).

**Det som ikke kan stå åpent samtidig:**
- en grøft eller seksjon ved muren og en flo over +0,85
- to nabolengder i bermen eller understøpingen
- et felt i kjelleren og graving under oppleggene for bjelkene i feltet
- pressing av peler og en åpen seksjon av kantbjelken eller plastringen, eller en åpen grøft ved tverrmuren for raden som ligger nærmest muren
- trapperommet eller plate i kjelleren og et område der pelene under ikke er satt og koblet (når karet har peler)
- pressing av peler og et stempel eller en pute innenfor ca. 0,9 m av pelen
- heisgruben (reserven) og stempler innenfor spuntlinja

**Reserven for heisgruben (vanlig grube i spuntkasse):**
- B-7 og C-7 henger i bjelkene i B2 hele tiden kassen står, 2–4 uker eller mer.
- Spunten settes mellom bjelkeparene, og vippepunktene står utenfor spuntlinja.
- Åpningen for heissjakta i dekket kan måtte lages før spunten settes. Da trengs en egen utveksling for bjelkelaget rundt den.
- Kassen har egne krav (beregninger § 5).

## Overvåking og grenseverdier

- **Myndighet** (rettet 2026-12-20): den som måler, stanser arbeidet når en tiltaksgrense nås, og varsler den ansvarlige utførende og den prosjekterende samme dag. Den prosjekterende bestemmer tiltaket og gir skriftlig lov til ny start. Den uavhengige kontrolløren varsles og kontrollerer avviksbehandlingen, men godkjenner ikke tekniske tiltak. Grønn, gul og rød og hvilke punkter som er stoppunkter, står i kontrollplanen for geoteknikk, avsnitt 3.3.
- **Søylene på bjelker:** høyden ved hver søyle, midt mellom søylene på dragerne og ved hvert stempel og hver pute måles etter jekking, daglig mens feltet står åpent, før og etter hver støp, og etter hver flo som har fylt gropa. Høyden måles mot forventet nedbøyning for den lasten som står på (snø og byggeplasslast, høyst ca. 7 mm, `nedboyning_variabel_mm`).
  - Varsel ved ca. 5 mm avvik fra forventet i ett punkt, eller når avviket fra forventet i to nabopunkter på en drager skiller seg med mer enn 1/500 av avstanden mellom dem. Den regnede nedbøyningen i seg selv utløser ikke varsel.
  - Tiltak ved ca. 10 mm: søylen jekkes opp igjen, og setter en pute seg videre, gjøres den større.
- **Lastcellene:** varsel når kraften ved en søyle endrer seg mer enn 20 % fra kraften etter jekking uten at lasten i bygget er endret.
- **Sydveggen og nabobyggene:** varsel ved ca. 5 mm setning av muren over en seksjon eller nye riss, stans ved ca. 10 mm eller riss som vokser. Da går arbeidet over til én av fem med seksjoner på 0,8 m.
- **Grunnvannet og lensingen:** peilerørene, startnivåene for lensing (+0,96 for gropa, 0,0 for grøftene og seksjonene, +0,25 for gruben) og grenseverdiene står i beregninger § 5. Synlig sand eller økende slam i sedimenteringen fra én grøft eller seksjon betyr at duken eller filteret ikke virker der.
- **Forbauingen** (tillegg 2026-12-20): kontrolleres i hver åpen seksjon og ved hver feltkant før det graves videre. Ubeskyttet jordvegg eller jord som renner inn under eller mellom plankene, stanser gravingen til forbauingen er utbedret (kontrollplanen for geoteknikk KG8).
- **Pelingen, natursteinsmuren og trapperommet** (tillegg 2026-12-20): poretrykket og inklinometrene ved kanten (KG14), vibrasjonene (KG15), bevegelsen av natursteinsmuren og karet mot kanalen (KG16) og bevegelsen over fugen ved trapperommet (KG17) følges med grensene i kontrollplanen for geoteknikk. G-02 har ingen egne grenser for dem.
- **Alle kontrollpunktene samlet:** kontrollplanen for geoteknikk, avsnitt 3.3 (`../../../bakgrunn/2026-12-09_kontrollplan_geoteknikk.md`). Målingene før arbeidet: `../../../leveranser/2026-12-20_arbeidsbeskrivelse_malinger_og_prover.md`.
- **Fylling av gropa fra kanalen:** pumpe og slange i riggen, ca. 30–50 l/s inn. Gropa fylles før floa når Kartverkets vannstandsvarsel ligger mer enn 0,1 m over tidevannet, når en grøft ved muren ikke er støpt før floa, og ved hvert høyvann over +0,85 hvis arbeidet i bunnen havner i stormflosesongen (fra oktober).

## Sikringen av veggene

- **Sydveggen mot Fjordgata:** gropa går 3,2–3,6 m (B) ned rett innenfor fasaden. Terrenget ute ligger på +4,5–4,6, med trafikklast og ledninger (sprinkler og VA, K40, K44). Mot gropa står en tørrmur av skifer, med betong bare øverst mot etasjeskillet (fotokontrollen 2026-12-11, K139). Foten er ikke sett, og den er antatt på ca. +2,35 (AN83). Det er tørrmuren som skal understøpes.
  - **Understøping i seksjoner med berm** (dimensjonert 2026-12-19, `../notat_natursteinsmur.md`, avsnittet «Understøpingen av sydveggen og langveggene», K-305). Understøpingen er like bred som muren, minst 0,6 m, i flukt med innsiden og ut under muren. Den føres ned til bunnen av tennene, +0,10 (ca. 2,25 m høy), og er den første nøkkelen mot glidning (B15, `../notat_glidning.md`, avsnittet «Tennene ved veggene»). **Understøpingen er derfor varig konstruksjon:** uarmert betong B45 M40, XS3, som karet (beregninger § 6). Seksjonene er 1,0 m (maks 1,2), og én av fire graves om gangen (fire runder). Én av fem prises som opsjon. **Jordveggen i seksjonen står ikke av seg selv:** den forbaues med planker eller stålplater etter hvert som det graves, stemples mot arbeidsgropa og blir stående når seksjonen støpes (inntil ca. 112 kN per seksjon). Spalten øverst tørrpakkes tidligst ett døgn etter støp, og neste runde starter tidligst ett døgn etter tørrpakkingen.
  - Understøpingen står ikke alene mot gata. Gropa graves derfor med **berm** foran veggen til plata er støpt inntil: topp ca. +2,15, toppbredde ca. 3,2 m, bunnbredde ca. 5,15 m, skråning 1:1,5, regnet med 20 kPa i byggefasen (AN112). **Bermen tas bort** i fase 5, med stivere midt i platas tykkelse (+1,35) fra plata til understøpingen: CHS 139,7 × 8 (S355), ca. 5,55 m lange, én per meter vegg, støpt inn i platestripen. Plata tar stiverne og eventuelle skråstivere mot toppen med utnyttelse høyst 0,81, også ved høyvann. I hjørnene tas den sørligste delen av stripene langs langveggene sammen med hjørnelengden foran sydveggen.
  - **Toppen av veggen holdes i alle faser**, til V-01 har fått styrke. Kraften blir ca. 1,6–2,3 ganger dagens, inntil ca. 62 kN/m dimensjonerende (AN87, jordtrykk i hvile). Før gravingen kontrolleres det at etasjeskillet er festet til veggen og kan ta den. Ellers settes skråstivere fra plata i midten til veggen.
  - Spunt innenfor fasaden går ikke med 2,5–2,8 m høyde under taket. Spunt i Fjordgata gir graving utenfor gravegrensa og flytting av ledningene, og prises ikke.
- **Langveggene** er natursteinsmur. I vest er det støpt en betongvegg på innsiden i 1983 (K11), men den ses bare på den sørlige delen. Lenger nord står tørrmuren av skifer fram under svillen (K139). Foten er estimert, ikke sett (AN82), og kontrolleres i fase 0. Understøping i seksjoner er nødvendig de første ca. 15 m fra Fjordgata, opptil ca. 1,5 m høyt, og det skjer over vann. Understøpingen er like bred som muren, minst 0,6 m, i seksjoner på 1,0 m, én av tre om gangen (én av fem som opsjon). Jordveggen mot naboen forbaues som under sydveggen. Gropa graves med en berm på 0,65–1,15 m langs veggen til plata er støpt inntil, fordi bæreevnen under understøpingen er for liten uten overlast foran. Toppen trenger ingen støtte når plata er støpt. Der tennene møter veggene, understøpes én seksjon på 1,0 m ned til +0,10, sentrert på tanna, før grøfta graves (20 steder, ca. 8 m³, B15). Understøping under vann er urealistisk.
- **Natursteinsmuren mot elva:** undergraves ikke av gropa. Graving langs foten skjer i korte seksjoner med umiddelbar støp. Muren belastes ikke av støpetrykket (V-01, beregninger § 4). Toppen tar det nordre opplegget for bjelkene i B4 (AN168).
- **Fiberduk og filter mot murene:** fiberduk mot innsiden av alle murene og ca. 1 m ut på bunnen langs foten, med renseskikt eller minst 0,1 m pukk over, lagt parti for parti mens det graves (beregninger § 5, G7). Duken blir stående bak den tapte forskalingen.
- **Flomåpninger:** passive åpninger i veggene med terskel ca. +2,30, til karet er koblet til bygget (AN48, beregninger § 1). Plugges etterpå (T-01).

## Alternativer og valg

| Valg | Alternativene | Valgt og hvorfor |
|---|---|---|
| Hva søylene bæres av mens det graves | (a) Eget fundament for hvert stempel på bunnen av gropa, med gjennomføring i plata (grunnlaget til nå). (b) Armert renseskikt som fordeler lasten. (c) Peler eller skruepeler som stempelfundament. (d) Understøping av hvert gammelt fundament i seksjoner ned under plata. (e) Opphenging fra etasjene over. (f) Utveksling på dekket til veggene. (g) Bjelkepar felt for felt, med opplegg på ferdig plate, toppen av tverrmuren og puter på urørt grunn utenfor feltet. | **(g).** Det sterkeste argumentet er at den vanntette plata ikke får gjennomføringer og at søylene får ny fot rett på plata. (a) gir ca. 70 gjennomføringer, og putene må være 1,3–2,1 m brede og dekke 36–59 % av bunnen, i konflikt med grøftene og gruben. (b) løser ikke det første trinnet, før renseskiktet finnes, og gir også gjennomføringer. (c) *Uten peler under karet* krever 70 peler i løs fylling og bløt leire, som må gå langt ned for å bære, gjennom urørte masser, bare for byggetiden. *Med peler under karet* kan de varige pelene ikke presses før feltet er gravd, og da må søylene alt være avlastet. Mothold for pressing finnes ikke i et bygg som veier ca. 85 kN per søyle. I begge tilfellene gir stempler på peler gjennomføringer i plata. (d) etterlater harde punkter og skjøter i plata, og arbeidsgropene undergraver nabofundamentene. (e) går ikke: etasjene over bæres av de samme søylene. (f) går ikke: veggene understøpes og kan ikke ta mer last, og bjelkene måtte spenne 17 m. Ulempen med (g) er tunge bjelker (høyst ca. 1,3 t) og en fast rekkefølge. |
| B2, B1 og bermen: to opplegg eller utkraging | (a) Bjelker på to opplegg med pute sør for feltet. (b) Utkraget fra plata i forrige felt, med strekkforankring. | **(b).** Søylelinjene ligger så tett at puta må stå bak neste søyle (spenn 12–13 m) eller på bermen. Bermen kan ikke ta putene: de ville stått over den gjenfylte arbeidsgropa for understøpingen, nær skråningen, og i lengdene som skal graves. Utkragingen trenger ingen puter. For B3 gir utkraging fra B4 større forankringskraft enn B4 veier, så B3 og B4 har to opplegg. |
| Feltgrensene | (a) Midt mellom tennene. (b) 1,0–1,535 m sør for den sørligste tanna i feltet. | **(b).** Med (a) står putene og de gamle fundamentene innenfor linja 1:1 fra grøftene, og kanten blir i praksis 1,5 m høy. Med (b) står grøfta minst ca. 1,8 m fra putene, kanten er 0,75 m, og neste tann ligger helt i neste felt. |
| Rekkefølgen for plata | (a) Hele gropa til bunnen med berm, plata i midten i én støp (ca. 240 m³ med to pumper), så stripene. (b) Felt fra tverrmuren mot Fjordgata. (c) Felt fra Fjordgata mot tverrmuren. | **(b).** Hvert felt er opplegget for bjelkene i neste. Feltene er 24–64 m³ og kan støpes med én pumpe i et tørt vindu. Fiberduken ved muren mot nord, der utvaskingen er størst, kommer først. (a) krever at søylene står på noe mens hele gropa er åpen. (c) går ikke: søylene i akse 9 står i bermen, og det finnes ingen ferdig plate å stå på. Ulempen er tre støpeskjøter til på tvers (ca. 51 m med fugebånd). |
| Søylene i akse 9 | (a) Stå på de gamle fundamentene gjennom hele bermfasen. (b) Bredere berm. (c) Bjelker fra bermtoppen ved veggen til plata. (d) Stå på fundamentene mens B1 graves, med loddrett avstivet sørkant, og så henge i utkragede bjelker fra B1. | **(d).** (a) går ikke når lengdene graves. (b) flytter bermfoten inn over akse 8. (c) setter puter på bermen, som graves bort i nabolengdene og ikke er kontrollert for lasten. (d) lar lengdene graves i fri rekkefølge. |
| Sørkanten av B1 mens B1 er åpen | (a) Utkraget spunt eller stendere med innbinding. (b) Stendere med planker, stivere på +1,15 mot kanten av B2 og kort innbinding. (c) Skråning 1:1,5. (d) Stivere over plata mot B2. | **(b).** Stiverne støpes inn i B1, står under fugeblikket og krysser grøfta for tanna i B1 over bunnen. Innbindingen er 0,8 m, og stenderne kan presses fra bunnen av B1, der det er ca. 3,2 m fri høyde. (a) trenger lengre profiler enn det er plass til å presse fra bermen (1,95–2,5 m under dragerne) og flytter seg mer mot fundamentene i akse 9. (c) går inn under fundamentene i akse 9 når kanten er 1,3 m, og toppen kommer ca. 0,5 m fra dem når den er 0,75 m. (d) står i veien for støpen. Ulempen med (b) er ca. 1,5 t stål som blir stående i plata. |
| Strekkforankringen | (a) Limte stag med ETA, boret etter støpen. (b) Innstøpte ankerstag med ankerplate, skjøtehylse og plastkonus. (c) Motvekt på bakenden. | **(b).** Ingenting bores i den vanntette plata, staget går ikke gjennom undersiden, og ankeret kan brukes så snart plata har 30 MPa. (a) gir hull i plata, og godkjenningene krever ofte eldre betong. (c) trenger opptil ca. 17 t per bjelkepar. Ulempen med (b) er at ankrene må stå riktig når plata støpes. Derfor støpes ett reserveanker inn per bjelke. |
| Hvor ankeret for B2 står | (a) I B4, 0,33 m fra skjøten (første utgave). (b) I B4, 0,6 m fra skjøten. (c) I B3, minst 0,6 m fra skjøten. | **(b).** Kantavstanden holder for betongkjeglen. (c) gir en bakre arm på ca. 2,6 m, så forankringen blir ca. 45 % større og vippepunktet ca. 20 % større. Begge trenger at B3 og B4 virker sammen over skjøten, fordi B4 alene løfter og B3 alene ikke har bæreevne nok under vippepunktene. |
| Nordre opplegg i B4 | (a) Toppen av tverrmuren. (b) Plata i landkaret, over muren. (c) Pute nord i feltet. | **(a).** Muren undergraves ikke og er det stiveste i kjelleren. (b) har ikke plass over muren under svillen. (c) står i grøfta for den siste tanna. |
| Søylene nær veggene under understøpingen | (a) Forbauing av arbeidsgropa også mot innsiden. (b) Stemple søylene før understøpingen. | **(a).** Det er det samme arbeidet som jordveggen, og det trengs ingen opplegg før det finnes en plate. |
| Nedbøyning fra variabel last | (a) Bjelkene dimensjoneres for høyst 1/500 av søyleavstanden, ca. 7 mm. (b) Lette bjelker og forbud mot lagring og krav om snørydding. | **(a).** Grensen holder uten at noen må handle når det snør. Lagring er forbudt uansett. Ulempen er stivere og tyngre bjelker. |
| Lastoverføringen | (a) Jekk med lastcelle ved hver søyle, målkraft lik beregnet egenvekt (minst 20 kN), stopp ved 1,15 ganger. (b) Jekking i endestemplene. (c) Kiler uten jekk. | **(a).** Hver søyle kontrolleres for seg. (b) viser bare summen når en bjelke bærer flere søyler. (c) gir setning før bjelken bærer. |
| Når pelene ved kanten presses (betinget av trykksonderingen) | (a) Før all graving i kjelleren. (b) Etter plata i landkaret, samtidig med understøpingen og gravingen, men før noen plate i kjelleren og før trapperommet. (c) Etter at karet er ferdig. | **(b).** Rekkefølgen plate, peler, trapperom og kar er fastsatt i `../notat_glidning.md` («Byggefasene»). Gravingen avlaster grunnen og kan gå før. (a) forsinker kjelleren uten å gi sikkerhet. (c) er ikke tillatt: med karet støpt før pelene faller sikkerheten for glideflatene fra muren til 1,23–1,49. |
| Hvordan pelene under karet settes, hvis de blir valgt | (a) Fra bunnen av hvert felt før plata, mellom bjelkeparene, med mothold i peler som står og plata i forrige felt. (b) Plata i feltet først med utsparinger, og pelene presset mot plata, som i landkaret. | **(a).** Pelehodene støpes inn fra undersiden, så den vanntette plata får ingen utsparinger, og karet støpes ikke før pelene (notatet). (b) gir enklere mothold, men ca. 105 utsparinger i den vanntette plata og en fase med plate uten peler som ikke er regnet. Ulempen med (a) er at de første pelene i B4 trenger midlertidige forankringer, og at feltet står åpent lenger. |
| Stemplene | (a) Stålstempler med skrujekk, minst ca. 200 kN i endene og 400 kN i vippepunktene. (b) Lette stålstempler (20–40 kN). (c) Tømmer. | **(a).** Reaksjonene er opptil ca. 355 kN. (b) holder ikke, og (c) krever kontroll av hvert stykke og tåler fukt og påkjørsel dårligere. |

## Endringer mot ISY

ISY har ingen poster for midlertidig sikring (B8). Malen for prising har «sikring og jekking» som rundsum (D5). Mengdene står i `../mengder.md`, G-02: oppstemplingen felt for felt med bjelkelista, stemplene, ankerstagene, putene, jekkene med lastcelle, flyttingene, forbauingen av feltkantene og sørkanten av B1. De erstatter den gamle posten for stempler på egne fundamenter med gjennomføring i plata.

## Forbehold

- Retningen og dimensjonen på dragerne er ikke kjent (AN165). Bjelkene er regnet uten hjelp fra drageren.
- Lastarealet er regnet etter nærmeste opplegg på plan, ikke etter bjelkelaget (AN167). Lastcellene kontrollerer det.
- Putene er regnet med dimensjonerende bæreevne for «Fyll, middels» under vann (AN166). Prøvehullet og høyden etter jekking kontrollerer det.
- Forbauingen av feltkantene mellom feltene (0,75 m, foran putene i B4 og B3) er ikke dimensjonert her. Den dimensjoneres av den som utfører, for lastene i `oppstempling.json`. Ankrene og sørkanten av B1 er dimensjonert.
- Forankringen og bæreevnen under vippepunktene forutsetter at skjøtene mellom feltene har gjennomgående armering (minst minimumsarmeringen, AN186), og at jorda under plata blir stående ved tanngrøftene i nabofeltet. Utnyttelsen av bæreevnen er høyst ca. 0,88 med «Fyll, middels». Med «Fyll, svak» blir den ca. 1,17 og med mye koks ca. 1,86 der B2 henger i B3 og B4, og ca. 1,38 der B1 henger i B2 (`baereevne_utnyttelse_per_sett`). Viser prøvehullet svakere fyll enn «Fyll, middels», regnes vippepunktene for B2 og B1 om før fase 4, med vippepunktet lenger inn på plata eller en lastfordelende bjelke under vippepunktene.
- Betongen er regnet med fck 30 MPa og standardformlene for minimumsarmering, skjær og betongkjegle (AN188). Terrenget ved sørkanten av B1 og grunnvannet bak den er antatt (AN187).
- **Riss fra tvang:** hvert felt støpes mot et eldre felt og holdes igjen av det. Feltene er korte (2–5,4 m i v), som gir mindre tvang enn en lang støp. Minimumsarmeringen for rissvidde 0,2 mm (AN37) er ikke kontrollert for skjøtene og må tas i P-01.
- Byggefasene for den globale stabiliteten er regnet med middels leire (`../notat_glidning.md`, «Byggefasene»). Pressutstyret er en lokal last på plata som ikke er regnet med. Hele pelefasen og trapperommet er betinget av trykksonderingen og under revisjon. Plasseringen av pelene under karet utenfor stripene langs søylerekkene er ikke avstemt med pelene (AN169).
- Tennene er lest av `tegninger_grunnlag.json` (senter v 1,935–18,00), som er riktig. `notat_heis.md` oppgir tennene ved gruben på v 9,95 og 11,80, og det er feil.

## Åpne punkter

- F4: stabiliteten av gropa inntil murene og nabobyggene under grunnvannet. G7 og G8 er regnet (beregninger § 5).
- Tykkelsen på sydveggen (A10, AN87) og om etasjeskillet tåler toppstøtten.
- Kontrollplanen for geoteknikk har fått kontrollpunktene KG1–KG20 (avsnitt 3.3, 2026-12-20), blant dem understøpingen (KG7) og oppstemplingen (KG18).
- Det som bare kan avklares ved å se eller måle: foten av murene, tykkelsen på sydveggen, om etasjeskillet holder toppen av sydveggen, fyllet og terrenget hos naboene (`../notat_natursteinsmur.md`, «Punktene fra kontrollen»), dragerne over hver søyle og den frie høyden.
- G3 og G4.
- Søylene i rekke E og F ved akse 3 (på karets utvidelse) og akse 2 (på pelesonen) bærer den gamle brygga og kan få setningsforskjell seg imellom. Størrelsen står i `../notat_heis.md` («Utvidelsen, vangene og plata ved overgangen») og avhenger av om karet og utvidelsen får peler. Søylefoten ved akse 3 bør kunne justeres i høyden når den settes på karet. Hvor stor forskjell brygga over tåler, er ikke vurdert (ført 2026-12-20 etter omregningen av trapperommet).
