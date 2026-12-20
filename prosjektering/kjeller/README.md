# Kjelleren i Fjordgata 30 – grunnlag for prosjekteringen

Mappa har grunnlaget for den nye kjelleren: et vanntett kar av betong innenfor natursteinsmuren, med gulv på +1,70 (NN2000). Grunnlaget lages av prosjektet selv. RIB og prosjekteringslederen (Ole Morten) kontrollerer det etterpå (S14, S14b). Geoteknikken gjør prosjektet også selv, uten innleid geotekniker (S48, `notat_sporsmal_geoteknikk.md`). Bare grunnlaget lages nå. Anbudsgrunnlag, arbeidsbeskrivelse og beskrivelse til myndighetene kommer senere (S27). Det skal ikke måles eller kontrolleres noe på stedet før grunnlaget er ferdig (S26).

Oppgavene, med status, estimat, tidsbruk og løsningsnotat, står i `TASKS.md` under hovedoppgaven for kjellergrunnlaget og deloppgavene dens. Avhengighetstabellen i hovedoppgaven viser rekkefølgen.

## Slik leser du mappa

1. **Denne README.**
2. **`avklaringer.md`:** forutsetningene, byggherrens svar og beslutningsloggen. Svarene (S1–S38) er bindende for arbeidet. Åpne spørsmål står som deloppgaver under T197 i `TASKS.md`, ikke i `avklaringer.md` (2026-12-10).
3. **`antakelser.md`:** alt som er antatt (AN1–AN199). Hver antakelse har grunnlag, bruk og konsekvens.
4. **Notatet eller beregningen** for spørsmålet du arbeider med (se indeksene under).
5. **`kilder.md`** når du trenger kilden bak et tall.

## Registrene

| Fil | Kode | Innhold | Slik slår du opp |
|---|---|---|---|
| `kilder.md` | K1–K201 | Alle kilder, med dato, om de gjelder, hva de sier om kjelleren og sitater | Oversiktstabellen øverst. Søk på K-nummer eller emne. Detaljene står i seksjoner sortert etter type (A gjeldende beskrivelser og tegninger, deretter tegninger, RIB, møter, priser osv.). |
| `antakelser.md` | AN1–AN199 | Antakelser med grunnlag, hvor de brukes, konsekvens og status | Én tabell, sortert på nummer |
| `avklaringer.md` | A/B/C/D/F + nummer, S + nummer | Forutsetninger (F), tidligere åpne punkter (A, B, C, D, R, lukket 2026-12-10 med henvisning til oppgaven som løste eller eier dem), svar fra byggherren (S) og beslutningslogg | F: rammer prosjektet ikke løser selv. A–D: historiske ID-er som antakelsene og notatene viser til. S: byggherrens svar. Nye åpne spørsmål blir deloppgaver i `TASKS.md`. |
| `mengder.md` | Postene A-01 … N-01 | Mengder med formel og kilde, per post | Samme postnummer som i `beskrivelse/` |

## Notatene

Hvert notat svarer på ett spørsmål. **Notatet er stedet der vurderingen og tallene står.** Løsningsnotatene i `TASKS.md` peker hit.

| Type | Notat | Spørsmål | Lukker eller bruker | Status |
|---|---|---|---|---|
| Beslutning | `notat_fundamentering.md` | Hvordan føres søylelastene ned: plate som såle, punktfundamenter eller vange? Må deleveggene være bærende, avstive karet eller gi vekt? | B1, S16. AN45, AN49, AN53, AN72, AN94 | Anbefaling: plate som såle. RIB kontrollerer. Deleveggene (revidert 2026-12-20): alle i betong. Veggene rundt heisen er bærende. De andre er permanent ballast mot glidning (marginen er ca. 404 kN, ca. 358 kN av vekten må stå). Endeveggene som lettvegger er en opsjon. Hovedalternativet er plata 5 cm tykkere oppover. Ingen av veggene trengs som avstivning. |
| Beslutning | `notat_xps.md` | Skal det ligge XPS under plata som såle, og hvor tykk? | AN45, AN49, AN68, AN70 | 50 mm under plata, uten PE-folie, med tennene gjennom (avsluttet mot glidningen 2026-12-06). RIB kontrollerer. |
| Analyse | `notat_grunnvann.md` | Følger grunnvannet i gropa sjøen, og med hvor stor forsinkelse? | G1, G2, AN18, AN29, AN78 | Ferdig (modell). Vannloggen fra prøvehullet kontrollerer. |
| Analyse | `notat_baereevne.md` | Bæreevnen under vannspeilet på +0,85 | AN28, AN65, AN71, AN72, S32 | Ferdig. Prøvehullet kontrollerer. |
| Analyse | `notat_glidning.md` | Glidning av karet mot elva, og global stabilitet mot kanalen | B1, B15, AN73, AN74, AN90 | Ferdig. Den globale stabiliteten er regnet på nytt med de opptalte lastene og vangene (2026-12-06), og med plata i landkaret (2026-12-10), med laggrensen som antatt. Vangene er ikke avgjørende. Leira avgjøres av trykksonderingen. Tennene ved veggene 2026-12-19: understøpingen av sydveggen er den første nøkkelen, ti tenner til v 18,00 (B15, AN90). tennene og understøpingen til +0,10 fra 2026-12-20. FS 1,70 og FSd 1,08 uten passiv motstand foran den siste tanna, med trafikklasten fra N200 (10,5 kPa samtidig med +3,20, γQ 1,3), og ca. 404 kN kan tas bort fra karet. |
| Analyse | `notat_gravedybde_koter.md` | Gravedybde, koter og gravevolum | A1, A6, A9, S28, AN1–AN5, AN10, AN20, AN22, AN44, AN45 | Ferdig, grunnlag for K-400–K-402 |
| Analyse | `notat_soyler_dybde.md` | Hvilke søyler går dypere enn ca. +0,6? | AN66, AN67, AN79, AN80 | Revidert 2026-12-09 med Kristians mål: ingen av de 20 målte går under bunn grop. Bare søylene langs murlinja og i E–G går trolig dypt (estimat). Lastveien er avklart 2026-12-06: alle søyler fører lasten inn i plata. |
| Analyse | `notat_foringer.md` | Hvor går føringene inn og ut, og hvordan holdes karet tett? | C1–C4, C7 | Ferdig |
| Beslutning | `notat_fundamenter_kanal.md` | Hvilken tilstand har fundamentene mot kanalen, og hvilke må forsterkes? Hvor dyp må kantbjelken mot kanalen være? | B4, AN59, AN84–AN86, AN91–AN93, AN106, AN126–AN134, AN190–AN195 | Ferdig 2026-12-10, revidert 2026-12-20. Betongen er god. Alle må forsterkes for lastene etter ombyggingen. Valgt: armert plate 0,3 m i landkaret som binder vangene sammen, kantbjelke 0,5 × 1,0 m, plastring 1,5 m ut og 60 peler Ø406×12,5 til ca. −22,5 under de siste 6,4 m (FS ved kanten 1,69–1,95). Pelene ved kanten holder ikke alene med middels leire. Prisgrunnlaget er kar på peler (ca. 120 peler under karet, utvidelsen og stripen i tillegg, `notat_glidning.md`, vei E), betinget av trykksonderingen. Med middels leire tolket som aktiv su holder ingen vei (`notat_glidning.md`). |
| Beslutning | `notat_heis.md` | Hvilken heistype og grubedybde, og hva betyr den for graving, plata og sjakta? Hvordan fundamenteres trappegangen mot nordøst, og hvordan skjøtes den til karet? | D11, AN10, AN54–AN56, AN95–AN99, AN107–AN111, AN140–AN147, AN150–AN153, K186, S43, S44 | Lav grube 0,5 m valgt 2026-12-20, vanlig grube i spuntkasse som reserve (A12). Tidligere: anbefaling 2026-12-14, betinget fra 2026-12-18 (A12): personheis med lav grube (ca. 0,45 m), kabin 1100 × 2100 (TEK17), med vanlig grube (ca. 1,1–1,2 m) som reserve til vilkåret i TEK17 § 15-11 er avklart. Plattformheis er ikke tillatt. Byggherren velger. Punktene til tilbudsforespørselen til heisleverandører står i notatet. Trappegangen 2026-12-19, revidert 2026-12-20 etter kontrollen: lett kasse med XPS, forankret med limte stag til plata i landkaret og vangene, med bevegelsesfuge mot karet (klemt Omega-profil, 84 mm med Eurokode-last, 60 mm med 35 mm forhåndsforskyvning, med pelene under nordenden). Med M ≥ 3,5 MPa målt kan et innstøpt fugebånd brukes. |
| Registrering | `notat_natursteinsmur.md` | Hvor står natursteinsmuren, hvor bred er den, hvor dypt står murene, og hvordan understøpes de? | A5, B2, B15, S6, S8, S9, AN11, AN61, AN81–AN83, AN87–AN89 | Ferdig. Foten estimert 2026-12-10: tverrmuren undergraves ikke, langveggene og sydveggen understøpes. Understøpingen dimensjonert 2026-12-19 og revidert etter kontrollen samme dag: i seksjoner, én av fire under sydveggen og én av tre under langveggene (én av fem som opsjon), med forbauet jordvegg, berm til plata er støpt, og toppen av sydveggen holdt (jordtrykk i hvile). |
| Analyse | `notat_arkeologi_provehull.md` | Kan prøvehullet eller trykksonderingen gi kunnskap om arkeologien, og hvordan foreslås det for Riksantikvaren? | K144–K154 | Ferdig 2026-12-18 (research). Riksantikvaren avgjør hva som kreves. |
| Analyse | `notat_plassering_provehull.md` | Hvor gir prøvehull og trykksondering mest kunnskap, og hvor er det praktisk mulig? | AN22, AN65, AN74, F4, F7, S30 | Anbefaling 2026-12-18: to prøvehull og to punkter for sondering som ett samlet opplegg. Riksantikvaren godtar stedene, og prosjektet avgjør det geotekniske opplegget (S48). |
| Liste | `notat_sporsmal_geoteknikk.md` | Hva vet prosjektet ikke om grunnen, og hvordan finner det svaret uten innleid geotekniker? | S48, AN74, AN97, AN107, AN128–AN131, AN144, AN185, AN196, AN198 | Ferdig 2026-12-20: ni spørsmål, hvert med hvorfor det betyr noe og hvordan svaret skaffes (data, kilde, egen beregning eller byggherrens beslutning). |
| Registrering | `notat_bilder_graving.md` | Hva viser bildene fra rivingen og gravingen? | AN11, AN12, AN14, AN22, AN66 | Ferdig. Bildene fra prøvehullet mangler. |
| Registrering | `notat_bilder_grunn.md` | Hva viser bildene av bakken fra 14.12, felt for felt, og hva betyr det for steinene, gravenivået og prøvehullene? | AN22, AN23, AN80, AN170–AN173, A10, A11, K197, K198 | Ferdig 2026-12-20. Feltene for gruppe 2–5 er trolige. Motstriden mellom AN22 og AN80 ved akse 5 venter på et mål. |
| Verktøy | `verktoy.md` | Hvordan DWG, IFC og punktsky kan brukes til tegningene | A3, S7 | Ferdig |
| Liste | `rettinger_isy_beskrivelse.md` | Hvilke rettinger må gjøres i ISY-beskrivelsen 19.10.2026 for at den skal stemme med grunnlaget? | A7, B8, B1, B14 | Ferdig 2026-12-20: 61 rettinger, 14 under revisjon 2026-12-20 og 3 delvis. Sendes ikke nå. |

## Beregningene (`beregninger/`)

`beregninger/beregninger.md` har metode, inndata med kilde og resultat for hver beregning. Tallene står i JSON-filene, og scriptene ligger i `scripts/` og kjøres fra prosjektroten.

| § | Beregning | Script | Inndata | Resultat |
|---|---|---|---|---|
| 1–6 | Oppdrift, fundamentering, tidevann, støpetrykk, innstrømning, eksponeringsklasse | `kjeller_beregninger.py` | `inndata.json` | `resultat.json` |
| 7 | Glidning (vannrett plan), også med tennenes plassering (`tenner_plassert`, 2026-12-19). Tallene står i `notat_glidning.md`. | `kjeller_beregninger.py` (`sliding`) | `inndata.json` (`glidning`, `tenner.plasseringer`) | `resultat.json` (`7_glidning`) |
| 7 | Global stabilitet mot kanalen (Bishop), med de opptalte lastene og vangene | `kjeller_skraaning.py` | `skraaning.json`, `laster_resultat.json`, `egenvekt_ifc.json` (sonene), `vanger_ifc.json` | `skraaning_resultat.json`, `skraaning_snitt.svg/png` |
| 7 | Tiltak for de dype glideflatene under karet og fra muren, med skyvet fra Fjordgata, glideflater fra gata, en sammensatt flate, to lastnivåer, su-profiler og byggefaser: motfylling i kanalen, kar på peler, og pelene ved kanten som armering gjennom glideflatene med gruppevirkning, anisotropi (aktiv su, også i pelene), kar på peler og strekkpeler med sideveis motstand per rad (p-y, gruppevirkning, uten dobbelttelling på den sammensatte flaten), og kortere kar (2026-12-20, regnet om etter kontrollen, tallene står i `notat_glidning.md`, «Tiltak for de dype glideflatene») | `kjeller_skraaning.py --global-measures [--only <navn> …]` | `skraaning.json` («globale_tiltak»), `laster_resultat.json`, `egenvekt_ifc.json`, `vanger_ifc.json`, `fundamenter_kanal.json` | `skraaning_tiltak_resultat.json` |
| 7 | Kantsonen i plata mot kanalen: plata som stripe på fjærende grunn (avlastning, moment, skjær, kontakttrykk, nedbøyning) og stabiliteten ved kanalkanten før og etter ombyggingen og for alternativene, også i snittet gjennom trapperommet, og pelene som er valgt, med sideveis last fra jord som beveger seg (p-y) og armeringskraften per rad (2026-12-20, tallene står i `notat_fundamenter_kanal.md`) | `kjeller_kantsone.py [--stability [--only <navn> …]]` | `kantsone.json`, `fundamenter_kanal.json`, `fundamenter_kanal_resultat.json`, `laster_resultat.json`, `setning.json`, `skraaning.json`, `vanger_ifc.json` | `kantsone_resultat.json` |
| 7 | Betongvangene mot kanalen, lest av IFC «eksisterende» | `kjeller_vanger_ifc.py` | IFC «eksisterende» | `vanger_ifc.json` |
| 7 | Betongvangene mot kanalen, talt i punktskyen fra laserskanningen | `kjeller_vanger_punktsky.py` | `vanger_punktsky.json`, punktskyen «UB» og IFC «eksisterende» (begge i `temp/`) | `vanger_punktsky_resultat.json`, `vanger_punktsky.png/svg` |
| 8 | Lagerlasten i minilageret, regnet nedenfra | `kjeller_laster.py` | `laster_bygg.json` (`minilager`) | `laster_resultat.json` |
| – | Bæreevne under vannspeilet (tallene står i `notat_baereevne.md`) | `kjeller_baereevne.py` | `baereevne.json` | `baereevne_resultat.json` |
| – | Setning under karet og landkaret (tallene står i `notat_baereevne.md`) | `kjeller_setning.py` | `setning.json`, `laster_resultat.json`, `egenvekt_ifc.json`, `skraaning.json` | `setning_resultat.json` |
| – | Grunnvann i gropa: demping, forsinkelse, tørre vinduer og etterslep ved stormflo (tallene står i `notat_grunnvann.md`) | `kjeller_grunnvann.py` | `grunnvann.json`, Kartverkets prognose i `temp/` | `grunnvann_resultat.json`, `grunnvann.png/svg` |
| – | Grunnbrudd, utvasking og senking av grunnvannet mot naboene ved lensing (gropa, grøftene og kassen rundt heisgruben), setning hos naboene, og mengdene og sedimenteringen av lensevannet (tallene står i `beregninger.md` § 5 og A-01) | `kjeller_grunnbrudd_nabo.py` | inndata i scriptet (med kilde), `grunnvann.json`, `grunnvann_resultat.json`, `setning.json`, Kartverkets prognose i `temp/` | `grunnbrudd_nabo.json` |
| – | Heisgruben: koter, graving, oppdrift og tid med tørr bunn for lav og vanlig grube (tallene står i `notat_heis.md`) | `kjeller_heisgrube.py` | `inndata.json`, `grunnvann.json` | `heisgrube.json` |
| – | Tannformer: glidning, løft, volumer og bredde ved XPS for fem former (tallene står i `notat_glidning.md`) | `kjeller_tannformer.py` | `tannformer.json`, `inndata.json` | `tannformer_resultat.json`, `tannformer.png/svg` |
| – | Platetykkelse med de opptalte lastene: oppdrift, glidning med tenner, gjennomlokking og graving per tykkelse (tallene står i `notat_fundamentering.md`) | `kjeller_oppdrift_tykkelse.py` | `oppdrift_tykkelse.json`, `inndata.json`, `egenvekt_etter_resultat.json`, `laster_resultat.json`, `plate_kontroll.json`, `graveplan_resultat.json` | `oppdrift_tykkelse_resultat.json` |
| – | Lastveien for de dype søylene: søylelast mot kapasiteten til de eksisterende fundamentene (tallene står i `notat_soyler_dybde.md`) | `kjeller_soyler_lastvei.py` | `soyler_lastvei.json`, `egenvekt_etter_resultat.json`, `laster_bygg.json`, `laster_resultat.json`, `baereevne_resultat.json` | `soyler_lastvei_resultat.json` |
| – | Kristians mål av søylefundamentene: koter, tykkelse, volum, og estimat for søylene som ikke er målt (tallene står i `notat_soyler_dybde.md`) | `kjeller_soyler_maal.py` | `soyler_maal.json`, `tegninger/tegninger_grunnlag.json` | `soyler_maal_resultat.json` |
| – | Fot på murene: tverrmuren, langveggene og sydveggen, understøping og tennene ved veggene (tallene står i `notat_natursteinsmur.md`) | `kjeller_murfot.py` | `murfot.json`, `tegninger/graveplan_grunnlag.json` | `murfot_resultat.json` |
| – | Understøpingen av sydveggen og langveggene: bredde, seksjoner, berm, toppstøtte og jordveggen i den åpne seksjonen, og den lokale understøpingen der tennene møter veggene (tallene står i `notat_natursteinsmur.md` og `notat_glidning.md`) | `kjeller_understoping.py` | `understoping.json`, `murfot.json`, `murfot_resultat.json`, `baereevne.json`, `egenvekt_for_resultat.json`, `tegninger/graveplan_grunnlag.json`, `tegninger/tegninger_grunnlag.json` | `understoping_resultat.json` |
| – | Oppstemplingen: lastareal og last per søyle i byggefasen, hvorfor puter på bunnen ikke brukes, bjelkene per felt og søylerekke (to opplegg i B4 og B3, utkraget i B2, B1 og bermen: spenn, reaksjoner, strekkforankring, HEB, nedbøyning fra variabel last, skjøtene), stemplene (knekking), putene under vann, gamle fundamenter innenfor 1:1 fra grøftene, ankerstagene, oppløft og bæreevne for platene med og uten samvirke over skjøtene, kanten ved en åpen grøft, og sørkanten av B1 (stendere og stivere) (tallene står i `beskrivelse/G-02_midlertidig_sikring.md`) | `kjeller_oppstempling.py` (bruker `bearing()` i `kjeller_baereevne.py`) | `tegninger/tegninger_grunnlag.json`, `laster_resultat.json`, `baereevne.json`, `soyler_maal_resultat.json` (inndata med kilde i scriptet) | `oppstempling.json` |
| – | Fundamentene mot kanalen: tilbakeregning av lasten de har båret, kontroll med lastene etter ombyggingen, nødvendig bredde og plate i landkaret (tallene står i `notat_fundamenter_kanal.md`) | `kjeller_fundamenter_kanal.py` | `fundamenter_kanal.json`, `egenvekt_for_resultat.json`, `egenvekt_etter_resultat.json`, `laster_resultat.json`, `baereevne.json`, `vanger_ifc.json` | `fundamenter_kanal_resultat.json` |
| – | Deleveggene: bæring rundt heisen, avstivning av ytterveggene (utkraget fra plata) og vekten mot glidning og oppdrift per variant, med alternativene til ballastveggene (tallene står i `notat_fundamentering.md`, avsnittene «Deleveggene» og «Alternativer til ballastveggene») | `kjeller_delevegger.py` (bruker `sliding()` i `kjeller_beregninger.py`) | `delevegger.json`, `tegninger/tegninger_grunnlag.json`, `inndata.json`, `egenvekt_etter_resultat.json`, `laster_resultat.json`, `oppdrift_tykkelse.json`, `oppdrift_tykkelse_resultat.json` | `delevegger_resultat.json` |
| – | Trappegangen mot nordøst: vekt, oppdrift, grunntrykk, setning og bevegelse i fugen mot karet for alternativene 0, A, B, C, D og E, tidsforløpet og forankringen (2026-12-19, valgt: den letteste kassen med bevegelsesfuge). Fra 2026-12-20 også alternativene med pelesonen fra v 25,8 (lest fra `kantsone.json`), plasseringen av fugen med momentlikevekt for stagene og byggefasen, og vangene og plata ved overgangen som bjelke på fjærer. Stabiliteten mot kanalen i snittet gjennom trapperommet med pelene regnes i `kjeller_skraaning.py --global-measures`. Den gamle uten peler kjøres bare med `--stability` | `kjeller_trappegang.py` (bruker `Section` og `search()` i `kjeller_skraaning.py`) | `trappegang.json`, `vanger_ifc.json`, `fundamenter_kanal.json`, `fundamenter_kanal_resultat.json`, `egenvekt_etter.json`, `setning.json`, `setning_resultat.json`, `skraaning.json`, `baereevne.json` | `trappegang_resultat.json` |
| – | Gjennomlokking, bøyning og oppdrift med fundamenter (tallene står i `notat_fundamentering.md`) | `kjeller_plate_kontroll.py` | `plate_kontroll.json`, `soyler_lastvei_resultat.json` og `resultat.json` | `plate_kontroll_resultat.json` |
| – | XPS under plata: U-verdi, varmetap, investering og nåverdi (tallene står i `notat_xps.md`) | `kjeller_xps.py` | `xps.json` | `xps_resultat.json` |
| 9 | Egenvekt før ombyggingen, telt opp fra IFC og tilstandsanalysen | `ifc_egenvekt.py`, `kjeller_egenvekt_for.py` | `egenvekt_ifc.json` og IFC «eksisterende» | `egenvekt_ifc_resultat.json`, `egenvekt_for_resultat.json` |
| 10 | Egenvekt etter ombyggingen | `kjeller_egenvekt_etter.py` | `egenvekt_etter.json` | `egenvekt_etter_resultat.json` |
| 11 | Laster per sone før, etter og i drift | `kjeller_laster.py` | `laster_bygg.json` og resultatene fra § 9–10 | `laster_resultat.json` |
| Vedlegg A | Erstattede beregninger (historikk) | – | – | – |

**Lastkjeden** (§ 8–11) kjøres i én operasjon når et av inndataene endres:

```bash
uv run scripts/kjeller_lastkjede.py            # med IFC-uttrekket (ca. 4 min)
uv run scripts/kjeller_lastkjede.py --skip-ifc # når bare egenvekt_etter.json eller laster_bygg.json er endret
```

IFC-fila ligger i `temp/drive_fjordgata30/` (ikke i git, lastes ned fra Drive).

**Rollene til inndatafilene for lastene:**
- `egenvekt_ifc.json`: densiteter, soner og korreksjoner av IFC-uttrekket (før ombyggingen)
- `egenvekt_etter.json`: det som rives og bygges (etter ombyggingen)
- `laster_bygg.json`: soner, nyttelaster, lagerlasten og bruk før ombyggingen. RIBs generelle egenvekter står bare som kontroll.

## Gjeldende tall – hvor de står

Tallene gjentas ikke her. Tabellen sier hvor det gjeldende tallet står.

| Tall | Står i |
|---|---|
| Gulvnivå, plate, bunn grop, gravedybde | `notat_gravedybde_koter.md`, `beregninger.md` innledningen |
| Dimensjonerende vannstand og oppdrift | `beregninger.md` § 1 |
| Bæreevne under plata og setninger | `notat_baereevne.md` |
| Glidning og tenner under plata | `notat_glidning.md` |
| Understøpingen av sydveggen og langveggene | `notat_natursteinsmur.md` (tallene i `beregninger/understoping_resultat.json`) |
| Oppstemplingen og rekkefølgen for kjellerarbeidet | `beskrivelse/G-02_midlertidig_sikring.md` (tallene i `beregninger/oppstempling.json`) |
| XPS | `notat_xps.md` |
| Egenvekt før og etter ombyggingen, laster i drift | `beregninger.md` § 9–11 |
| Lagerlasten i minilageret | `beregninger.md` § 8 |
| Mengder | `mengder.md` |
| Deleveggene: hvilke som er bærende, og vekten mot glidning | `notat_fundamentering.md`, avsnittet «Deleveggene» (tallene i `beregninger/delevegger_resultat.json`) |
| Betongvangene mot kanalen | `beregninger/vanger_ifc.json`, `beregninger/vanger_punktsky_resultat.json` (antallet) og `antakelser.md` AN59 (IFC er fasit, S33). Betydningen for stabiliteten: `notat_glidning.md` |
| Global stabilitet mot kanalen | `notat_glidning.md` (tallene i `beregninger/skraaning_resultat.json`, og med tiltak i `beregninger/skraaning_tiltak_resultat.json`) |
| Trappegangen mot nordøst: vekt, forankring, pelene under kassen, fugen, døra og alternativene | `notat_heis.md`, avsnittet «Trappegangen mot nordøst» (tallene i `beregninger/trappegang_resultat.json`) |
| Fundamentene mot kanalen og plata i landkaret | `notat_fundamenter_kanal.md` (tallene i `beregninger/fundamenter_kanal_resultat.json`) |
| Kantbjelken, plastringen, pelene og stabiliteten ved kanalkanten | `notat_fundamenter_kanal.md`, avsnittet «Kanalkanten: kantbjelke, plastring og peler» (tallene i `beregninger/kantsone_resultat.json`) |
| Grunnbrudd, utvasking, startnivåer for lensing og senking av grunnvannet mot naboene | `beregninger.md` § 5 (tallene i `beregninger/grunnbrudd_nabo.json`) |
| Lensevann: hvor det går, mengder, rensing og tillatelse | `beskrivelse/A-01_rigg_og_drift.md` (mengdene i `beregninger/grunnbrudd_nabo.json`, `c_lensevann`) |

## Beskrivelse, mengder og tegninger

- **`beskrivelse/`:** postene A-01 til N-01 med en README. Strukturen følger arbeidsoperasjonene. Mengdene står i `mengder.md` med samme postnummer.
- **`tegninger/`:** K-100 til K-500 og K-403–K-405 (tegningene til forslaget til Riksantikvaren om videre graving, `scripts/kjeller_snitt_riksantikvaren.py`) som SVG og PNG, ikke i git. Alle figurene og tegningene lages med `uv run scripts/build_figures.py` (`--list` viser hvilke filer fra Drive og `temp/` som trengs). De er laget av `kjeller_tegninger.py` (fra `tegninger_grunnlag.json`) og `kjeller_graveplan.py` (fra `graveplan_grunnlag.json`). Skissen K-103 med tennene mot glidning lages av `kjeller_tenner_figur.py`. Oversikten står i `tegningsliste.md`. PDF lages bare på bestilling og committes ikke.
- **`skisser/`:** arbeidsskisser som ligger i git. `provehull_plan.svg` og `provehull_snitt.svg` viser prøvehullene i forslaget til Riksantikvaren 18.12.2026 og lages med `uv run scripts/kjeller_provehull_skisse.py`. De er ikke målt på stedet, og plasseringen av hull 1 og hull 2 er ikke bekreftet. `grunnlag/stolpeplan_3dscan.svg` er en kopi av stolpeplanen fra naboprosjektet 3dscan.
- **`leveranser/`:** graveomfanget til befaringen med Riksantikvaren 14.12.2026. Leveransen lenker til K-103 og K-400–K-402. Kjør `uv run scripts/build_figures.py` før den gjøres om til PDF eller DOCX. Leveranser til personer på stedet (arbeidsinstruks for prøvehullet, fotoinstruks for søylene, arbeidsbeskrivelse for målinger og prøver utenom trykksonderingen) ligger i `leveranser/` i prosjektroten.

## Arbeidsmåte

- **Prosjektet finner svarene selv** med beregning og kilder der det går (S14b, S36, S39). «RIB kontrollerer» er ikke en del av deloppgavene. Den påbudte tredjepartskontrollen tas samlet der den kreves (kontrollplanene i `bakgrunn/`). Skal et spørsmål til RIB eller andre, må deloppgaven si hvilket spørsmål og hvorfor prosjektet ikke kan finne svaret selv (S39). Bare deloppgaver merket «Krever andre» venter på andre.
- **Deloppgaver som bygger på et resultat som ennå ikke er funnet,** startes ikke og foreslås ikke før det er funnet. Avhengighetstabellen i hovedoppgaven i `TASKS.md` viser rekkefølgen.
- **Ett spørsmål per deloppgave.** Oppfølgingsspørsmål blir egne deloppgaver.
- **Review, iterativt:** agenter med hver sin rolle leser resultatet og gir bare tilbakemelding. De endrer ingenting. Hovedsesjonen tar inn det som er riktig, avviser resten med begrunnelse og logger det i oppgaven. Maks ca. 20 minutter per runde-serie. Påstander fra prosjektets egne folk (Ole Morten, Kristian, RIB, HRP) svekkes eller strykes ikke uten å spørre byggherren.
- **Estimat og tidsbruk** føres per deloppgave (se `CLAUDE.md`).

## Regler for dokumentasjonen

- **Alle tall som er regnet, har et script.** Beregninger gjøres ikke bare i en samtale. Inndata står med kilde i en JSON-fil i `beregninger/`, og scriptet ligger i `scripts/`.

- **Et tall står ett sted.** Notatet eller beregningen er kilden. Løsningsnotatet i `TASKS.md` gir konklusjonen og peker til kilden. Når et tall revideres, rettes det i kilden, og løsningsnotatet får en linje om revisjonen. Eldre løsningsnotater kan ha tall som senere er revidert. Da gjelder kilden.
- **Erstattede beregninger** flyttes til vedlegg A i `beregninger.md`, med dato og hva som erstattet dem. De slettes ikke.
- **Byggherrens svar og beslutninger** føres i `avklaringer.md` (S-nummer og beslutningsloggen), også når de gis muntlig eller i en samtale. Ingenting skal være kjent bare fra en samtale.
- **Åpne spørsmål** føres som deloppgaver under T197 i `TASKS.md`, ikke som punkter i `avklaringer.md`. Punktene A, B, C, D og R får ikke nye ID-er (2026-12-10).
- **Nye kilder** (e-poster, notater, bilder) lagres i `bakgrunn/kjeller/` med dato-prefiks og føres i `kilder.md`.
- **IFC-modellen er lasermålt og er fasit for eksisterende geometri.** Et anslag fra stedet overstyrer den ikke (S33).
- **Laster regnes, de slås ikke opp.** Faktisk last regnes nedenfra fra kildene (S34). Egenvekt telles opp i tonn per del og sone, og gjøres om til trykk (kPa) bare i siste steg (S35).
