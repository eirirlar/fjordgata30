# Stokkene i Fjordgata 30: klassifisering til ombruk

Dato: 2026-12-20\
Grunnlag for: kapittelet om kartlegging og tilstand for tømmeret i mulighetsstudien for ombruk\
Tabellene lages med: `uv run scripts/stokker_klassifisering.py` (skriver `stokker.csv` og tabellene i denne fila)

Notatet deler tømmeret som er tatt ut eller skal tas ut, i tre klasser: **bærende ombruk**, **annen ombruk** og **ikke egnet**. Tømmeret som står i sin opprinnelige funksjon, får en egen kategori: **bevares i bygget**. Notatet gir kriteriene for klassene, klassifiserer de 73 stokkene i kjelleren som er målt én og én, og gir en mengdeoversikt for resten av tømmeret i bygget. Tabellene og tallene mellom markørene `<!-- BEGIN -->` og `<!-- END -->` lages av scriptet og skal ikke rettes for hånd.

## 1. Klassene

| Kategori | Betyr | Kode i regnearket |
|---|---|---|
| **Bevares i bygget** | Tømmeret står i sin opprinnelige funksjon og er ikke klassifisert for ombruk. | – |
| **Bærende ombruk (kandidat)** | Stokken kan brukes i en bærende konstruksjon, for eksempel som stolpe i de ytre stolperekkene, når kontrollene før innbygging er gjort og RIB har godkjent bruken. Til da er den en kandidat. | N |
| **Annen ombruk** | Stokken kan brukes uten bærende funksjon: kortere elementer, kubbing, avstivning uten beregnet last, inventar, formidling eller materiale til forsøk. | O |
| **Ikke egnet** | Stokken kan ikke brukes som materiale. Den leveres som trevirke til gjenvinning. | K |

Klassen settes i to trinn:

1. **Foreløpig klasse, i dag:** ut fra det bildene og målene viser: diameter, om stokken er kort, og synlig fukt, råte og skade.
2. **Endelig klasse, før innbygging:** etter kontrollene på selve stokken (avsnitt 2.2). En kandidat kan flyttes til annen ombruk eller ikke egnet, og en stokk i annen ombruk kan flyttes opp når den er målt.

## 2. Kriteriene

Kriteriene bygger på prosjektets egne kilder: kartleggingen av stokkene i regnearket (`README.md`), e-postene om kappingen av tømmeret i kjelleren i november 2026, notatet om bæresystemet i kjellergulvet (15.08.2026), tilstandsanalysen fra 2023, ombrukskartleggingen fra 2023 og SkatteFUNN-søknaden om konstruktivt ombruk av historisk rundtømmer.

### 2.1 Kriterier per klasse

| Kriterium | Bærende ombruk (kandidat) | Annen ombruk | Ikke egnet | Kan avgjøres i dag fra bilder og mål | Må kontrolleres på stokken før innbygging |
|---|---|---|---|---|---|
| **Dimensjon** | Diameter minst 180 mm. Grensen er prosjektets egen, satt da stokkene i kjelleren ble kartlagt 11.12.2026. Til sammenligning har stolpene under brygga en ekvivalent diameter på ca. 190 mm i den lasermålte modellen (avsnitt 5.7). | Diameter under 180 mm, eller ikke målt. | Dimensjonen alene gjør ikke en stokk uegnet. | Delvis: for kjellerstokkene er diameteren målt med målebånd på én endeflate, og det står ikke hvilken ende. Stokker nær grensen kan være under 180 mm i den andre enden. Ellers bare anslått fra bilder. | Diameter i begge ender og på midten, og hvor rett stokken er. RIB fastsetter dimensjonen for lasten der stokken skal brukes. |
| **Lengde** | Som stolpe i de ytre stolperekkene: minst 2,60 m, og helst 20 cm mer til tilpasning eller tapp inn i bjelken over (e-post 07.11 og 08.11.2026, og oppsummeringen av e-postene). Andre bærende bruk: den lengden bruken krever. | Kortere enn bruken krever. Kort tømmer er tenkt til kortere stolper eller kubbing (gjennomgangen av regnearket). En kort stokk kan flyttes til bærende ombruk når lengden er målt og passer en bestemt bærende bruk. | Lengden alene gjør ikke en stokk uegnet. | Delvis: «kort» er notert for stokkene ved søylene. Tømmeret midt i kjelleren ble kappet kortere enn 2,60 m på grunn av søylene (e-post 08.11.2026), og stokkene ved søylene er trolig slike. De andre er trolig kappet til 2,60 m, men det er kappemålet fra kildene, ikke målt per stokk. | Lengden måles etter at skadde ender, sprekker og innhugg er kappet bort. Kappingen kan gjøre en stokk for kort til stolpe. |
| **Råte og fuktskade** | Ingen synlig råte i kappesnittet eller overflaten. Fuktig stokk kan være kandidat, men må tørkes og fuktmåles før innbygging. | Råte i overflaten eller i en ende som kan kappes eller høvles bort, så resten har lengden bruken krever. | Råte gjennom tverrsnittet, myk eller oppsmuldret ved, eller skadet og kort. Tømmer som har ligget nedpakket i jord, er ofte i denne klassen (notatet om bæresystemet, 15.08.2026). | Delvis: fukt og skade er notert ved målingen, og bildene viser kappesnitt og overflate. Råte inne i stokken ses ikke. | Fuktmåling. Borkraftmotstand i faste snitt for å finne råte inne i stokken. |
| **Sprekker** | Tørkesprekker på langs som ikke går gjennom tverrsnittet og ikke ligger der forbindelsene skal lages. | Sprekker som utelukker bæring, men ikke annen bruk. | Gjennomgående sprekker eller brudd over store deler av lengden. | Delvis: noen bilder viser sprekker inn fra kanten. | Hele lengden ses over. RIB vurderer sprekkene sammen med forbindelsene. |
| **Insekt- og soppangrep** | Ingen tegn til angrep: flyhull, boremel, soppvev eller myk ved. | Gammelt angrep i overflaten som kan fjernes. | Aktivt angrep, eller angrep inn i tverrsnittet. | Nei. Kildene registrerer ikke insektangrep i stokkene, og sopp er bare notert på planker. Endebildene viser ikke overflaten. | Hele overflaten ses over, og borprøve tas der det er tvil. |
| **Brannskade** | Sotet eller svertet overflate med frisk ved under. Restfastheten i tømmer som brant på 1980-tallet, kan ikke tallfestes i dag (SkatteFUNN-søknaden). | Forkulling som gjør tverrsnittet for lite til bæring. | Dyp forkulling over store deler av stokken. | Delvis: sot og svertet overflate ses på bildene av stokkene i haugen for ombruk. | Forkullingsdybden måles. Et sjikt innenfor forkullingen trekkes også fra, og bare restsnittet regnes med. |
| **Tidligere innhugg** (lafteknuter, meddrag, tappehull) | Godtas når innhuggene ligger utenfor den delen som tar last, eller kappes bort. | Innhugg midt på stokken som utelukker bæring. | Innhugg alene gjør ikke en stokk uegnet. | Nei. Innhuggene ses ikke på endebildene. Søknaden sier at tømmeret bærer slike spor. | Plassering og størrelse registreres per stokk. |

### 2.2 Kontroller før bærende bruk

Ingen av stokkene er kontrollert ennå. Før en stokk bygges inn i en bærende konstruksjon:

1. **Merking og registrering.** Stokken får et varig løpenummer. Posisjon i den gamle konstruksjonen, dimensjon, treslag, opprinnelig funksjon, fukt, skadetype og skadegrad og eldre bearbeidingsspor registreres og fotograferes (SkatteFUNN-søknaden, arbeidspakke 1).
2. **Visuell sortering av hele stokken** etter kriteriene i tabellen, også kvist, fiberhelning, krok og avsmalning. Prosjektet har ikke funnet en norsk sorteringsregel for brukt rundtømmer, og søknaden sier at ingen anerkjent metode gir fasthetsklasse for slikt tømmer i dag. Inntil prosjektets sorteringsprotokoll finnes, er det RIBs vurdering som gjelder.
3. **Treslag og andel kjerneved.** Det avgjør holdbarheten for stolper som skal stå fuktig mot kanalen.
4. **Fukt** etter tørking. Salt i veden kan gi feil i resistive fuktmålere, så fukten bør bestemmes ved å tørke borprøver. RIB fastsetter grensen ut fra hvor stokken skal stå, og stolpene mot kanalen står fuktigere enn stolpene inne i bygget.
5. **Ikke-ødeleggende måling:** borkraftmotstand i faste snitt (resistograf) og lydhastighet på langs, som i måleoppsettet i søknaden (arbeidspakke 2).
6. **Forkullingsdybde** der stokken er brannskadet, med et sjikt innenfor forkullingen i tillegg.
7. **Metall i veden:** spiker og bolter finnes og fjernes eller tas hensyn til før kapping og innfesting.
8. **Tidligere behandling og miljøgifter:** om stokken er impregnert, malt eller tjæret, og om den må behandles som farlig avfall i stedet.
9. **Endeflater og opplegg:** om endene og oppleggene holder for innfestingen stokken skal ha.
10. **RIBs godkjenning** av bruken: dimensjonering, forbindelser og dokumentasjonen per stokk. Søknaden peker på at ombrukte byggevarer ikke kan CE-merkes, så egnetheten må dokumenteres for hver enkelt stokk.

**Standarder som gjelder temaet.** Disse er slått opp i Standard Norges katalog (standard.no, 2026-12-20). Bare tittelen er kontrollert, ikke om utgaven gjelder. Ingen krav eller tallverdier fra dem er brukt i kriteriene over.

- NS-EN 17121:2019 *Bevaring av kulturminner – Historiske trekonstruksjoner – Veiledning for tilstandsvurdering av bærende trekonstruksjoner*: tilstandsvurdering av trekonstruksjoner der de står, aktuell for tømmeret som blir stående.
- NS-INSTA 142:2009 *Nordiske regler for visuell styrkesortering av trelast* og NS-EN 14081-1:2016+A1:2019 *Trekonstruksjoner – Styrkesortert konstruksjonstrevirke med rektangulært tverrsnitt – Del 1: Generelle krav*: sortering av trelast. Søknaden viser hvorfor de ikke kan brukes direkte på gammelt rundtømmer.
- NS-EN 338:2016 *Konstruksjonstrevirke – Fasthetsklasser*: klassene en sortering til slutt skal gi.
- NS-EN 408:2010+A1:2012 *Trekonstruksjoner – Konstruksjonstre og limtre – Bestemmelse av noen fysiske og mekaniske egenskaper*: prøving til brudd, som søknaden legger til grunn.
- NS-EN 335:2013 *Holdbarhet av tre og trebaserte produkter – Bruksklasser*: bruksklassen for stedet stokken skal stå.

## 3. Metode

### 3.1 Kjellerstokkene

Stokkene i kjelleren ble målt 11.12.2026 av koordinatoren fra KMTE. Hver stokk er fotografert med målebånd over endeflaten, og nummeret, diameteren i mm og tilstanden (fukt, kort, skadet, behold) står i filnavnet. Bildene er radene nr 2018–2090 i regnearket. Det er de eneste stokkene som er målt én og én.

- **Nummereringen:** Ø1–54, N1–10 og stokker ved søylene 31, 32, 33, 35 og 51. Bildene av murfoten fra samme morgen er navngitt etter himmelretning (Øst, Nord), så Ø- og N-serien ligger trolig langs langveggen i øst og tverrmuren mot nord. Det er en tolkning.
- **Hvor stokkene ligger:** de ble fotografert i kjelleren 11.12.2026. Det brukbare tømmeret som ble tatt ut, er kappet og lagret for ombruk som stolper (e-postene og `rehabilitering_mot_nytt.md`), men om de målte stokkene er blant dem, eller ligger igjen på muren, er ikke avklart.
- **Klassen** settes av scriptet etter kriteriene som kan avgjøres i dag: kort og skadet gir ikke egnet, kort gir annen ombruk, diameter under 180 mm eller ikke målt gir annen ombruk, og resten er **kandidater til bærende ombruk, med lengden ikke målt per stokk**. Kolonnen `grunnlag` i `stokker.csv` sier hvorfor, og om klassen er den samme som prosjektets anslag i regnearket.
- **Lengden** er ikke målt. Kolonnen `lengde_m` er derfor tom. Volumet er et anslag med lengden i `lengde_anslag_m`:
  - stokker som ikke er merket kort: 2,60 m, kappemålet fra kildene (e-post 07.11.2026, med 20 cm i tillegg som ønske i e-post 08.11.2026). Det er ikke målt per stokk. Spennet går fra 2,0 m, fordi kapping av skadde ender kan gjøre stokken kortere (skjønn), til 2,80 m.
  - stokker merket kort: 1,3 m, halvparten av 2,60 m, med spenn 1,0–2,6 m. Det er skjønn.
  - stokken uten målt diameter (Ø49) regnes med medianen av de målte diametrene.
- **Volum** = π/4 · d² · L per stokk. **Vekt** = volum · 5,0 kN/m³ / 9,81, densiteten kjellergrunnlaget bruker for gammelt tømmer (`egenvekt_ifc.json`).

### 3.2 Resten av tømmeret i bygget

- **Mengdene** kommer fra tre kilder, og tabellen sier hvilken som er brukt:
  - **modell (IFC):** den lasermålte modellen av bygget (SAAHA 2023). Antall og løpemeter per etasje står i kjellergrunnlaget (`beregninger.md`, «Tømmeret i IFC»), og volumet per etasje, sone og materiale i `egenvekt_ifc_resultat.json`. Regnet fra modell, ikke målt på stedet.
  - **estimat 2023:** ombrukskartleggingen fra 22.06.2023, med mengder per bygningsdel etter NS 3451. Dokumentet sier selv at mengdene er estimater.
  - **antakelse og anslag:** tømmeret som er tatt ut av kjelleren (antakelse AN76 i kjellergrunnlaget), og volumet av lafteveggene (areal fra 2023 ganger en anslått tykkelse).
- **Det som står i sin opprinnelige funksjon** i kjelleren og 1.–2. etasje (søyler, dragere, bjelker, laftevegger og tømmeret i krypkjelleren og under brygga) er kategorien **bevares i bygget**. Tømmeret i 3.–5. etasje står for seg, med volum per etasje og kartlagt skadeandel, fordi det ikke er avgjort om etasjene repareres på stedet eller plukkes ned og reetableres (avsnitt 5.1). Det er ikke klassifisert for ombruk. Tilstanden slik den ser ut på bildene, står som en egen opplysning (avsnitt 5.3).
- **Tømmeret som er tatt ut** og ikke målt én og én, fordeles på klassene etter regnearket. Hver rad i regnearket er et utsnitt av et bilde, og samme stokk kan stå i mange rader. Radene telles derfor ikke som stokker. De brukes bare til å finne andelen N, O og K, og andelen ganges med mengden fra kildene. Fordelingen er et anslag.
  - Elementtypen leses av beskrivelsen i raden (laft, stolpe, drager, bjelke, stokk), med sted (etasjene, kjelleren, under brygga) og om elementet skal demonteres. Bord, planker, dører, betong o.l. er holdt utenfor.
  - Regnearket er hentet fra Drive 2026-12-20 og er gjennomgått av prosjekteringsgruppelederen fra HRP AS. Der kommentaren fra gjennomgangen sier at stokken skal brukes til stolper eller i konstruksjon utenfor landkaret, er raden regnet som kandidat til bærende ombruk. Ellers brukes ombruksverdien i arket.

## 4. Kjellerstokkene

Én rad per stokk står i `stokker.csv` (kolonnene `id`, `bilde`, `type`, `diameter_mm`, `lengde_m`, `tilstand`, `klasse`, `grunnlag`, `kilde_nr`, `lengde_anslag_m`, `volum_anslag_m3`). `kilde_nr` er `nr` i regnearket.

**Per klasse.** Antall og diameter er målt. Løpemeter, volum og vekt er anslag med lengdene i avsnitt 3.1.

<!-- BEGIN:kjeller_klasser -->
| Klasse | Antall | Diameter, mm (min–maks) | Løpemeter (anslag) | Volum, m³ (anslag) | Spenn, m³ | Vekt, tonn (anslag) |
|---|---:|---|---:|---:|---|---:|
| bærende ombruk (kandidat) | 55 | 180–290 | 143,0 | 4,94 | 3,80–5,32 | 2,5 |
| annen ombruk | 17 | 150–360 | 33,8 | 1,15 | 0,89–1,84 | 0,6 |
| ikke egnet | 1 | 360 | 1,3 | 0,13 | 0,10–0,26 | 0,1 |
| **Sum** | **73** | | **178,1** | **6,22** | 4,79–7,42 | **3,2** |
<!-- END:kjeller_klasser -->

**Per gruppe:**

<!-- BEGIN:kjeller_grupper -->
| Gruppe | Antall | Kandidat til bærende ombruk | Annen ombruk | Ikke egnet | Tilstand (ordene i filnavnet) | Median diameter, mm |
|---|---:|---:|---:|---:|---|---:|
| Ø-serien | 54 | 46 | 8 | 0 | fuktig 54 | 200 |
| N-serien | 9 | 8 | 1 | 0 | fuktig 5, beholdes 4 | 210 |
| Ved søylene | 10 | 1 | 8 | 1 | kort 9, fuktig 2, skadet 1 | 265 |
<!-- END:kjeller_grupper -->

- **55 kandidater til bærende ombruk, lengde ikke målt per stokk.** Diameteren er målt i én ende. 19 av dem ligger mellom 180 og 195 mm og kan være under grensen i den andre enden (avsnitt 5.7).
- Fire stokker i N-serien er merket «behold». De skal bli liggende der de ligger, men oppfyller kriteriene for kandidat. De er talt med blant de 55.
- Stokkene ved søylene er merket kort og er trolig kappet mellom fundamentene. De er grovere enn de andre, men for korte til stolper i de ytre rekkene. Én er merket både kort og skadet og er ikke egnet.
- Klassene er de samme som prosjektets anslag i regnearket for alle stokkene unntatt Ø49, som mangler diameter.

## 5. Bygget samlet

### 5.1 Mengder per elementtype

Kolonnen «Kilde» sier om tallet er regnet fra modellen, estimert i 2023, antatt eller anslått.

<!-- BEGIN:bygg_elementer -->
| Elementtype | Status | Antall | Løpemeter | Volum, m³ | Spenn, m³ | Vekt, tonn | Kilde |
|---|---|---:|---:|---:|---|---:|---|
| Søyler og stolper av tømmer, 1.–2. etasje | blir stående | 36 | 80 | 2,2 | – | 1 | modell (IFC) |
| Søyler av limtre, 1.–5. etasje (nyere, ikke historisk tømmer) | blir stående | 1 | – | 0,1 | – | 0 | modell (IFC) |
| Stolper i kjelleren (eik) og under brygga | blir stående (noen i de ytre rekkene skiftes) | 61 | 135 | 4,2 | – | 2 | modell (IFC) |
| Dragere og bjelker, 1.–2. etasje | blir stående for det meste | 251 | 858 | 22,8 | – | 12 | modell (IFC), nedre grense |
| Bjelker og stokker som blir liggende i krypkjelleren og under brygga | blir liggende til Riksantikvaren har vurdert dem | 47 | 444 (anslag) | 13,8 | – | 7 | modell (IFC) |
| Laftevegger (yttervegger U1–2. etasje) | blir stående | – | – | 170,9 | 128–214 | 87 | anslag (areal fra 2023, fordelt etter veggvolumet i IFC, × tykkelse) |
| Tømmer i 3. etasje: bjelker, dragere, søyler og yttervegger | ikke avgjort: repareres på stedet, eller plukkes ned og reetableres | 335 | 885 | 45,8 | 40–52 | 23 | modell (IFC) for bjelker og søyler; veggene som lafteveggene (anslag) |
| Tømmer i 4. etasje: bjelker, dragere, søyler og yttervegger | ikke avgjort: repareres på stedet, eller plukkes ned og reetableres | 439 | 1 335 | 44,2 | 41–48 | 23 | modell (IFC) for bjelker og søyler; veggene som lafteveggene (anslag) |
| Tømmer i 5. etasje: bjelker, dragere, søyler og yttervegger | ikke avgjort: repareres på stedet, eller plukkes ned og reetableres | 387 | 1 352 | 31,9 | 29–35 | 16 | modell (IFC) for bjelker og søyler; veggene som lafteveggene (anslag) |
| Løse stokker: øvrig tømmer tatt ut av kjelleren | tatt ut 13.–27.11.2026 | – | – | 23,8 | 13–40 | 12 | antakelse AN76 minus kjellerstokkene |
| Kjellerstokkene, målt én og én (tabellen over) | fotografert i kjelleren 11.12.2026; om de er blant stokkene som er tatt ut, er ikke avklart | 73 | 178 (anslag) | 6,2 | 5–7 | 3 | diameter målt, lengde anslag |
| **Sum** | | | | **366** | 298–439 | **186** | |
<!-- END:bygg_elementer -->

- **Søyler og stolper, dragere og bjelker:** antall og løpemeter fra modellen. Søylene av limtre er nyere og ikke historisk tømmer, så de står i en egen rad. Løpemeterne for søylene har limtresøylene med, fordi modellens tabell ikke skiller dem ut. Modellen fører et element i etasjen det står i, så trestolpene i kjelleren kan være ført i 1. etasje. Bjelkelagene i 1. og 2. etasje er modellert som massive skiver, så bjelkene der er ikke med. Volumet av bjelkene er derfor en nedre grense.
- **Krypkjelleren og under brygga:** bjelkene i kjellersonen er tatt ut og ligger i AN76. Løpemeterne i sonen mot kanalen er delt etter volum og er et anslag. Tømmeret her skal ligge til Riksantikvaren har vurdert det.
- **Laftevegger:** arealet er fra 2023 (81 m² i U1 og 1 019 m² i 1.–5. etasje, oppgitt som «BRA»), ganget med 0,20 m tykkelse, som er anslaget for laftestokkene i regnearket. Spennet bruker 0,15–0,25 m. Raden har bare U1 og den delen av de 1 019 m² som svarer til andelen av veggvolumet i modellen som ligger i 1. og 2. etasje. Veggene i 3.–5. etasje står i raden for hver etasje. Modellen har mer i yttervegger og sviller (avsnitt 5.5), men den skiller ikke tømmeret fra annet i veggene.
- **Løse stokker:** tømmeret som ble tatt ut av kjelleren 13.–27.11.2026, med antakelsen AN76 i kjellergrunnlaget. Om kjellerstokkene er blant dette tømmeret, er ikke avklart. De er trukket fra, så de ikke telles to ganger.
- **3.–5. etasje:** bjelker, dragere og søyler fra modellen (IFC), per etasje. Ytterveggene er regnet som lafteveggene over: etasjens andel av arealet fra 2023, fordelt etter veggvolumet i modellen, ganget med 0,20 m (spenn 0,15–0,25 m). 3. etasje er laftet, 4. og 5. etasje er bindingsverk fra påbygget i 1904, så tykkelsen er et grovt anslag der. Kartleggingen viser at mye av treverket er skadet: anslagsvis 65 % i 3., 70 % i 4. og 75 % i 5. etasje (HRPs vurdering ved prosjekteringsgruppelederen, formidlet av byggherren 2026-12-20). Tilstandsanalysen fra 2023 beskriver bindingsverket i 4. og 5. etasje som «til dels sterkt angrepet av fukt og råteskader» (`bakgrunn/2023-11-01_tilstandsanalyse_nivaa1.txt:1413–1414`, `:1466–1467`). Det er **ikke avgjort** hva som gjøres. Det er to alternativer: **reparasjon på stedet**, der det skadde skiftes med nytt virke og det uskadde blir stående, eller **nedplukking og reetablering**, der etasjene plukkes ned, det uskadde ombrukes når etasjene settes opp igjen, og det skadde erstattes med nytt virke (`referat/2026-06-11_referat_statusmote_tbrt.md:41`, `bakgrunn/2026-06-01_arbeidsbeskrivelse.md:140`, `referat/2026-11-24_statusmote_14.md:66`). I begge alternativene leveres det skadde treverket som avfall. Tabellen viser også gulv og dekker i modellen, som ikke er tømmer, men treverk som skiftes på samme måte:

<!-- BEGIN:etasjer_3_5 -->
| Etasje | Bjelker og dragere, m³ | Søyler, m³ | Yttervegger, m³ | Tømmer i alt, m³ | Gulv og dekker (treverk), m³ | Skadet andel | Skadet, m³ | Uskadd, m³ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3. etasje | 18,4 | 4,1 | 23,3 | 45,8 | 59,2 | 65 % | 68,3 | 36,8 |
| 4. etasje | 23,9 | 6,6 | 13,6 | 44,2 | 16,5 | 70 % | 42,5 | 18,2 |
| 5. etasje | 14,6 | 5,2 | 12,2 | 31,9 | 16,7 | 75 % | 36,5 | 12,2 |
| **Sum** | **56,9** | **15,9** | **49,1** | **121,9** | **92,4** | 69 % | **147,2** | **67,1** |

Skadet andel: HRPs vurdering ved prosjekteringsgruppelederen (formidlet av byggherren 2026-12-20, notes.md:37). Skadet og uskadd gjelder tømmeret og gulvene sammen. Vekten av tømmeret i 3.–5. etasje er ca. 62 tonn.
<!-- END:etasjer_3_5 -->

### 5.2 Fordeling på klasse for de løse stokkene

Andelene i regnearket for tømmeret som er tatt ut og ikke målt én og én:

<!-- BEGIN:bygg_andeler -->
| Elementtype | Rader i regnearket | Bærende ombruk (N) | Annen ombruk (O) | Ikke egnet (K) | Rader der kommentaren fra gjennomgangen gir N |
|---|---:|---:|---:|---:|---:|
| Løse stokker: øvrig tømmer tatt ut av kjelleren | 597 | 174 (29 %) | 376 (63 %) | 47 (8 %) | 20 |
<!-- END:bygg_andeler -->

### 5.3 Tilstanden i det som bevares (anslag fra bilder)

Dette er ikke en ombruksklasse. Tabellen viser bare hvordan radene i regnearket for det som står, fordeler seg på N, O og K. Verdiene er anslått fra bilder med lav sikkerhet. Lafteveggene er ikke sett under kledningen, og tilstandsanalysen gir dårligere tilstand for noen av elementene (avsnitt 6).

<!-- BEGIN:bygg_tilstand -->
| Elementtype | Rader i regnearket | N: frisk nok til bærende bruk | O: bare annen bruk | K: dårlig |
|---|---:|---:|---:|---:|
| Søyler og stolper av tømmer, 1.–5. etasje | 208 | 196 (94 %) | 1 (<1 %) | 11 (5 %) |
| Stolper i kjelleren (eik) og under brygga | 197 | 171 (87 %) | 15 (8 %) | 11 (6 %) |
| Dragere og bjelker, 1.–5. etasje | 429 | 410 (96 %) | 2 (<1 %) | 17 (4 %) |
| Bjelker og stokker som blir liggende i krypkjelleren og under brygga | 195 | 188 (96 %) | 3 (2 %) | 4 (2 %) |
| Laftevegger (yttervegger U1–5. etasje) | 258 | 246 (95 %) | 7 (3 %) | 5 (2 %) |
<!-- END:bygg_tilstand -->

### 5.4 Antall, løpemeter og volum per kategori

Det som står i kjelleren og 1.–2. etasje, er **bevares i bygget**. Tømmeret i 3.–5. etasje er delt i skadet og uskadd etter skadeandelen per etasje (avsnitt 5.1). Om det uskadde står eller ombrukes, er ikke avgjort. De løse stokkene er fordelt med andelene i avsnitt 5.2, og kjellerstokkene har klassen fra avsnitt 4. Alle tall i tabellen er anslag. Løpemeter og antall er bare med for elementtypene der kildene gir dem (søyler, stolper, bjelker og kjellerstokkene).

<!-- BEGIN:bygg_klasser -->
| Kategori | Volum, m³ | Spenn, m³ | Vekt, tonn | Løpemeter der kildene gir dem | Antall der kildene gir dem |
|---|---:|---|---:|---:|---:|
| bevares i bygget (kjeller og 1.–2. etasje) | 214,0 | 171,3–256,7 | 109,1 | 1 517 | 396 |
| 3.–5. etasje, uskadd: står eller ombrukes (ikke avgjort) | 37,3 | 33,4–41,1 | 19,0 | 1 048 | 346 |
| 3.–5. etasje, skadet: skiftes | 84,6 | 76,2–93,1 | 43,1 | 2 524 | 815 |
| bærende ombruk (kandidat) | 11,9 | 7,5–17,0 | 6,0 | 143 | 55 |
| annen ombruk | 16,1 | 8,8–27,2 | 8,2 | 34 | 17 |
| ikke egnet | 2,0 | 1,1–3,4 | 1,0 | 1 | 1 |
| **Sum** | **366** | 298–439 | **186** | 5 267 | 1 630 |
<!-- END:bygg_klasser -->

- **Bevares i bygget:** tømmeret som beholder sin funksjon. Det er den største mengden, og den teller som bevart, ikke som demontert og ombrukt.
- **De tre ombruksklassene:** kjellerstokkene og de løse stokkene. Det er tømmeret som kan ombrukes i ny konstruksjon, i hovedsak som stolper i de ytre stolperekkene.

### 5.5 Kandidater mot behov

- **Behovet i bygget:** tilstandsanalysen fra 2023, gjengitt i ombrukskartleggingen, har «Beregnet utskifting av 5 stk stolper» under brygga. Det nyere grunnlaget sier at råteskadde stolper i de to ytre stolperekkene skal skiftes med ombrukt rundtømmer fra kjelleren, men antallet er ikke endelig. Det avklares når stolpene dimensjoneres (`rehabilitering_mot_nytt.md`, avsnittet om stolpene under brygga).
- **Kandidatene:** antallet kandidater blant kjellerstokkene alene er høyere enn det kjente behovet for stolper i bygget, også om noen faller ut ved kontrollene.
- **Resten** kan brukes til annet i bygget eller tilbys andre. Strategien for det skrives i `strategi.md`.

### 5.6 Ombrukskartleggingen fra 2023

Mengdene i 2023-kartleggingen, som kontroll av modellen. Antallet søyler er bare de synlige, og søyler i vegg er ikke med. Kolonnen «fjernes» har 62 lm dragere og 255 og 235 lm bjelker, med «tenkt ombruk: Ja».

<!-- BEGIN:kartlegging_2023 -->
| Bygningsdel (NS 3451-post) | Antall | Løpemeter |
|---|---:|---:|
| Søyler, Under brygga (222.0) | 35 | – |
| Søyler, Underetasjen (222.1) | 14 | – |
| Søyler, 1. etasje (222.2) | 20 | – |
| Søyler, 2. etasje (222.3) | 14 | – |
| Søyler, 3. etasje (222.4) | 81 | – |
| Søyler, 4. etasje (222.5) | 75 | – |
| Søyler, 5. etasje (222.6) | 99 | – |
| **Søyler, sum** | **338** | – |
| Bjelker, U1–1. etg. (223.1) | 24 | 70 |
| Bjelker, 1.–2. etg. (223.2) | 21 | 62 |
| Bjelker, 2.–3. etg. (223.3) | 180 | 528 |
| Bjelker, 3.–4. etg. (223.4) | 175 | 508 |
| Bjelker, 4.–5. etg. (223.5) | 223 | 651 |
| **Bjelker, sum** | **623** | **1 819** |
| Dragere (ikke med i bjelkene) | – | 158,5 |
| Bjelker og dragere som fjernes, med «tenkt ombruk: Ja» (223.1, 223.3, 223.4) | – | 552 (62 + 255 + 235) |
| Laftede yttervegger, U1 (231.1) og 1.–5. etasje (posten under) | 81 + 1 019 = 1 100 m² («BRA») | – |
<!-- END:kartlegging_2023 -->

### 5.7 Tall brukt i teksten

<!-- BEGIN:tall -->
- Kjellerstokker: 73 rader (nr 2018–2090), median målt diameter 200 mm.
- Kandidater til bærende ombruk med diameter 180–195 mm, målt i én ende: 19 av 55.
- Stolper som skal skiftes, beregnet i 2023 (tilstandsanalysen, gjengitt i ombrukskartleggingen post 222.0): 5.
- Stolpene under brygga i IFC: 58 stk, 128 m, 3,57 m³, altså ekvivalent diameter ca. 188 mm.
- Laftevegger: IFC-elementene «Yttervegg» har til sammen 393 m³, og «Svill» i 1. etasje 14,8 m³.
- Tømmer tatt ut av kjelleren (AN76): 30 m³ (spenn 20–45).
- Densitet: 5,0 kN/m³ (510 kg/m³), fra `egenvekt_ifc.json`.
- Regnearket: 2 230 rader. Ikke tømmerstokker (bord, planker, dører, betong o.l.) og uklare: 273 rader (annet 261, uklart 12).
- Rader der kommentaren fra gjennomgangen sier stolpe eller konstruksjon, og prosjektets anslag er O eller K: 20. De er regnet som kandidater til bærende ombruk.
<!-- END:tall -->

## 6. Usikkerhet

- **Kjellerstokkene:** diameteren er målt på én endeflate, og det står ikke hvilken ende. Lengdene er ikke målt per stokk. 2,60 m er kappemålet fra kildene, og kapping av skadde ender kan gjøre en stokk for kort til stolpe, så løpemeter og volum er anslag med spenn ned til 2,0 m. To filnavn er uklare (Ø29 to ganger, trolig Ø39, og «N210», trolig N8). N5 og N8 mangler ellers, og Ø49 har ikke diameter. Om stokkene er blant dem som er tatt ut, eller ligger igjen på muren, er ikke avklart.
- **Regnearket:** radene er utsnitt av bilder. Elementer som er fotografert ofte, teller mer enn andre. Prosjektets verdier er anslag fra bilder med lav sikkerhet. Elementtypen er lest av beskrivelsen i raden, og noen rader kan ha havnet i feil type.
- **Tilstanden i det som bevares:** tilstandsanalysen og 2023-kartleggingen gir tilstandsgrad 3 for bjelkelagene mellom 3. og 5. etasje og for lafteveggene, med råte og saltutslag i bjelkelaget mellom 4. og 5. etasje og dårlig tømmer ved den ene langveggen. Andelen N i tabellen i avsnitt 5.3 er trolig for høy for disse elementene. For 3.–5. etasje er skadeandelen HRPs vurdering fra kartleggingen, ikke målt element for element.
- **Modellen:** bjelkelagene i 1. og 2. etasje er massive skiver, og laserskanningen dekket trolig ikke innsiden av natursteinsmuren godt. Bjelkevolumet er en nedre grense.
- **Lafteveggene:** arealet er et estimat fra 2023, og tykkelsen er anslått. Lafteveggene er den største posten, så de styrer summen.
- **Tømmeret som er tatt ut:** AN76 er en antakelse med spenn. En del av tømmeret gikk rett i container (e-post 23.11.2026), og hvor mye, står ikke i kildene. Avfallsrapportene viser hvor mye trevirke som er levert.
- **Vekt:** densiteten 5,0 kN/m³ gjelder lufttørt tømmer. Fuktig tømmer er tyngre.

## 7. Hva som gjenstår å måle

1. **Lengden på hver kjellerstokk**, og diameteren i begge ender. Diameteren på Ø49. Nummeret på stokkene som har uklart filnavn.
2. **Stokkene i haugen i 1. etasje:** antall og mål, og om de er de samme som Ø-serien.
3. **Hvor mye tømmer som gikk til container**, fra avfallsrapportene, for å kontrollere AN76.
4. **Kontrollene i avsnitt 2.2** på kandidatene til bærende ombruk, før de bygges inn.
5. **Behovet:** hvor mange stolper i de ytre stolperekkene som skal skiftes, når stolpene dimensjoneres (avsnitt 5.5).
6. **Lafteveggene:** areal og tykkelse målt i modellen eller på stedet, og tilstanden under kledningen.

## Kilder

- `prosjektering/ombruk/README.md`, `stokker.json` og `stokker_bilder_drive_2026-12-20.csv` (regnearket på Drive 2026-12-20)
- `bakgrunn/2023-06-22_ombrukskartlegging.md` (ombrukskartleggingen 22.06.2023)
- `bakgrunn/kjeller/2023-02-17_tilstandsanalyse_ns3451_utdrag_kjeller.md` (tilstandsanalysen, post 222.0)
- `bakgrunn/2026-08-15_notat_baeresystem_kjellergulv.md` (bæresystemet i kjellergulvet)
- `bakgrunn/2026-11-27_epostkorrespondanse_riving_kjeller_okt_nov.md` (kappingen av tømmeret, 05.11–26.11.2026)
- `prosjektering/ombruk/rehabilitering_mot_nytt.md` (stolpene under brygga)
- `bakgrunn/stotte/skattefunn/soeknad.md` (SkatteFUNN-søknaden om ombruk av historisk rundtømmer)
- `prosjektering/kjeller/beregninger/beregninger.md`, `egenvekt_ifc.json`, `egenvekt_ifc_resultat.json` og `antakelser.md` (AN76)
- `prosjektering/kjeller/mengder.md` (post N-01, tømmer kappet til stolper)
