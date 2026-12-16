# Kjelleren i Fjordgata 30 – grunnlag for prosjekteringen

Mappa har grunnlaget for den nye kjelleren: et vanntett kar av betong innenfor natursteinsmuren, med gulv på +1,70 (NN2000). Grunnlaget lages av prosjektet selv. RIB, prosjekteringslederen (Ole Morten) og eventuelt en geotekniker kontrollerer det etterpå (S14, S14b). Bare grunnlaget lages nå. Anbudsgrunnlag, arbeidsbeskrivelse og beskrivelse til myndighetene kommer senere (S27). Det skal ikke måles eller kontrolleres noe på stedet før grunnlaget er ferdig (S26).

Oppgavene, med status, estimat, tidsbruk og løsningsnotat, står i `TASKS.md` under hovedoppgaven for kjellergrunnlaget og deloppgavene dens. Avhengighetstabellen i hovedoppgaven viser rekkefølgen.

## Slik leser du mappa

1. **Denne README.**
2. **`avklaringer.md`:** forutsetningene, byggherrens svar og beslutningsloggen. Svarene (S1–S38) er bindende for arbeidet. Åpne spørsmål står som deloppgaver under T197 i `TASKS.md`, ikke i `avklaringer.md` (2026-12-10).
3. **`antakelser.md`:** alt som er antatt (AN1–AN86). Hver antakelse har grunnlag, bruk og konsekvens.
4. **Notatet eller beregningen** for spørsmålet du arbeider med (se indeksene under).
5. **`kilder.md`** når du trenger kilden bak et tall.

## Registrene

| Fil | Kode | Innhold | Slik slår du opp |
|---|---|---|---|
| `kilder.md` | K1–K143 | Alle kilder, med dato, om de gjelder, hva de sier om kjelleren og sitater | Oversiktstabellen øverst. Søk på K-nummer eller emne. Detaljene står i seksjoner sortert etter type (A gjeldende beskrivelser og tegninger, deretter tegninger, RIB, møter, priser osv.). |
| `antakelser.md` | AN1–AN86 | Antakelser med grunnlag, hvor de brukes, konsekvens og status | Én tabell, sortert på nummer |
| `avklaringer.md` | A/B/C/D/F + nummer, S + nummer | Forutsetninger (F), tidligere åpne punkter (A, B, C, D, R, lukket 2026-12-10 med henvisning til oppgaven som løste eller eier dem), svar fra byggherren (S) og beslutningslogg | F: rammer prosjektet ikke løser selv. A–D: historiske ID-er som antakelsene og notatene viser til. S: byggherrens svar. Nye åpne spørsmål blir deloppgaver i `TASKS.md`. |
| `mengder.md` | Postene A-01 … N-01 | Mengder med formel og kilde, per post | Samme postnummer som i `beskrivelse/` |

## Notatene

Hvert notat svarer på ett spørsmål. **Notatet er stedet der vurderingen og tallene står.** Løsningsnotatene i `TASKS.md` peker hit.

| Type | Notat | Spørsmål | Lukker eller bruker | Status |
|---|---|---|---|---|
| Beslutning | `notat_fundamentering.md` | Hvordan føres søylelastene ned: plate som såle, punktfundamenter eller vange? | B1, S16. AN45, AN49, AN72 | Anbefaling: plate som såle. RIB kontrollerer. |
| Beslutning | `notat_xps.md` | Skal det ligge XPS under plata som såle, og hvor tykk? | AN45, AN49, AN68, AN70 | 50 mm under plata, uten PE-folie, med tennene gjennom (avsluttet mot glidningen 2026-12-06). RIB kontrollerer. |
| Analyse | `notat_grunnvann.md` | Følger grunnvannet i gropa sjøen, og med hvor stor forsinkelse? | G1, G2, AN18, AN29, AN78 | Ferdig (modell). Vannloggen fra prøvehullet kontrollerer. |
| Analyse | `notat_baereevne.md` | Bæreevnen under vannspeilet på +0,85 | AN28, AN65, AN71, AN72, S32 | Ferdig. Prøvehullet kontrollerer. |
| Analyse | `notat_glidning.md` | Glidning av karet mot elva, og global stabilitet mot kanalen | B1, AN73, AN74 | Ferdig. Den globale stabiliteten er regnet på nytt med de opptalte lastene og vangene (2026-12-06), og med plata i landkaret (2026-12-10), med laggrensen som antatt. Vangene er ikke avgjørende. Leira avgjøres av trykksonderingen. |
| Analyse | `notat_gravedybde_koter.md` | Gravedybde, koter og gravevolum | A1, A6, A9, S28, AN1–AN5, AN10, AN20, AN22, AN44, AN45 | Ferdig, grunnlag for K-400–K-402 |
| Analyse | `notat_soyler_dybde.md` | Hvilke søyler går dypere enn ca. +0,6? | AN66, AN67, AN79, AN80 | Revidert 2026-12-09 med Kristians mål: ingen av de 20 målte går under bunn grop. Bare søylene langs murlinja og i E–G går trolig dypt (estimat). Lastveien er avklart 2026-12-06: alle søyler fører lasten inn i plata. |
| Analyse | `notat_foringer.md` | Hvor går føringene inn og ut, og hvordan holdes karet tett? | C1–C4, C7 | Ferdig |
| Beslutning | `notat_fundamenter_kanal.md` | Hvilken tilstand har fundamentene mot kanalen, og hvilke må forsterkes? | B4, AN59, AN84–AN86 | Ferdig 2026-12-10. Betongen er god. Alle må forsterkes for lastene etter ombyggingen. Valgt: armert plate 0,3 m i landkaret som binder vangene sammen. |
| Beslutning | `notat_heis.md` | Hvilken heistype og grubedybde, og hva betyr den for graving, plata og sjakta? | D11, AN10 | Anbefaling 2026-12-14: personheis med lav grube (ca. 0,45 m), kabin 1100 × 2100 (TEK17). Plattformheis er ikke tillatt. Byggherren velger. Tre spørsmål til leverandør står i notatet. |
| Registrering | `notat_natursteinsmur.md` | Hvor står natursteinsmuren, hvor bred er den, og hvor dypt står murene? | A5, B2, B15, S6, S8, S9, AN11, AN81–AN83 | Ferdig. Foten estimert 2026-12-10: tverrmuren undergraves ikke, langveggene og sydveggen understøpes. |
| Registrering | `notat_bilder_graving.md` | Hva viser bildene fra rivingen og gravingen? | AN11, AN12, AN14, AN22, AN66 | Ferdig. Bildene fra prøvehullet mangler. |
| Verktøy | `verktoy.md` | Hvordan DWG, IFC og punktsky kan brukes til tegningene | A3, S7 | Ferdig |

## Beregningene (`beregninger/`)

`beregninger/beregninger.md` har metode, inndata med kilde og resultat for hver beregning. Tallene står i JSON-filene, og scriptene ligger i `scripts/` og kjøres fra prosjektroten.

| § | Beregning | Script | Inndata | Resultat |
|---|---|---|---|---|
| 1–6 | Oppdrift, fundamentering, tidevann, støpetrykk, innstrømning, eksponeringsklasse | `kjeller_beregninger.py` | `inndata.json` | `resultat.json` |
| 7 | Glidning (vannrett plan). Tallene står i `notat_glidning.md`. | `kjeller_beregninger.py` (`sliding`) | `inndata.json` (`glidning`) | `resultat.json` (`7_glidning`) |
| 7 | Global stabilitet mot kanalen (Bishop), med de opptalte lastene og vangene | `kjeller_skraaning.py` | `skraaning.json`, `laster_resultat.json`, `egenvekt_ifc.json` (sonene), `vanger_ifc.json` | `skraaning_resultat.json`, `skraaning_snitt.svg/png` |
| 7 | Betongvangene mot kanalen, lest av IFC «eksisterende» | `kjeller_vanger_ifc.py` | IFC «eksisterende» | `vanger_ifc.json` |
| 7 | Betongvangene mot kanalen, talt i punktskyen fra laserskanningen | `kjeller_vanger_punktsky.py` | `vanger_punktsky.json`, punktskyen «UB» og IFC «eksisterende» (begge i `temp/`) | `vanger_punktsky_resultat.json`, `vanger_punktsky.png/svg` |
| 8 | Lagerlasten i minilageret, regnet nedenfra | `kjeller_laster.py` | `laster_bygg.json` (`minilager`) | `laster_resultat.json` |
| – | Bæreevne under vannspeilet (tallene står i `notat_baereevne.md`) | `kjeller_baereevne.py` | `baereevne.json` | `baereevne_resultat.json` |
| – | Setning under karet og landkaret (tallene står i `notat_baereevne.md`) | `kjeller_setning.py` | `setning.json`, `laster_resultat.json`, `egenvekt_ifc.json`, `skraaning.json` | `setning_resultat.json` |
| – | Grunnvann i gropa: demping, forsinkelse, tørre vinduer og etterslep ved stormflo (tallene står i `notat_grunnvann.md`) | `kjeller_grunnvann.py` | `grunnvann.json`, Kartverkets prognose i `temp/` | `grunnvann_resultat.json`, `grunnvann.png/svg` |
| – | Tannformer: glidning, løft, volumer og bredde ved XPS for fem former (tallene står i `notat_glidning.md`) | `kjeller_tannformer.py` | `tannformer.json`, `inndata.json` | `tannformer_resultat.json`, `tannformer.png/svg` |
| – | Platetykkelse med de opptalte lastene: oppdrift, glidning med tenner, gjennomlokking og graving per tykkelse (tallene står i `notat_fundamentering.md`) | `kjeller_oppdrift_tykkelse.py` | `oppdrift_tykkelse.json`, `inndata.json`, `egenvekt_etter_resultat.json`, `laster_resultat.json`, `plate_kontroll.json`, `graveplan_resultat.json` | `oppdrift_tykkelse_resultat.json` |
| – | Lastveien for de dype søylene: søylelast mot kapasiteten til de eksisterende fundamentene (tallene står i `notat_soyler_dybde.md`) | `kjeller_soyler_lastvei.py` | `soyler_lastvei.json`, `egenvekt_etter_resultat.json`, `laster_bygg.json`, `laster_resultat.json`, `baereevne_resultat.json` | `soyler_lastvei_resultat.json` |
| – | Kristians mål av søylefundamentene: koter, tykkelse, volum, og estimat for søylene som ikke er målt (tallene står i `notat_soyler_dybde.md`) | `kjeller_soyler_maal.py` | `soyler_maal.json`, `tegninger/tegninger_grunnlag.json` | `soyler_maal_resultat.json` |
| – | Fot på murene: tverrmuren, langveggene og sydveggen, understøping og tennene ved veggene (tallene står i `notat_natursteinsmur.md`) | `kjeller_murfot.py` | `murfot.json`, `tegninger/graveplan_grunnlag.json` | `murfot_resultat.json` |
| – | Fundamentene mot kanalen: tilbakeregning av lasten de har båret, kontroll med lastene etter ombyggingen, nødvendig bredde og plate i landkaret (tallene står i `notat_fundamenter_kanal.md`) | `kjeller_fundamenter_kanal.py` | `fundamenter_kanal.json`, `egenvekt_for_resultat.json`, `egenvekt_etter_resultat.json`, `laster_resultat.json`, `baereevne.json`, `vanger_ifc.json` | `fundamenter_kanal_resultat.json` |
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
| XPS | `notat_xps.md` |
| Egenvekt før og etter ombyggingen, laster i drift | `beregninger.md` § 9–11 |
| Lagerlasten i minilageret | `beregninger.md` § 8 |
| Mengder | `mengder.md` |
| Betongvangene mot kanalen | `beregninger/vanger_ifc.json`, `beregninger/vanger_punktsky_resultat.json` (antallet) og `antakelser.md` AN59 (IFC er fasit, S33). Betydningen for stabiliteten: `notat_glidning.md` |
| Global stabilitet mot kanalen | `notat_glidning.md` (tallene i `beregninger/skraaning_resultat.json`) |
| Fundamentene mot kanalen og plata i landkaret | `notat_fundamenter_kanal.md` (tallene i `beregninger/fundamenter_kanal_resultat.json`) |

## Beskrivelse, mengder og tegninger

- **`beskrivelse/`:** postene A-01 til N-01 med en README. Strukturen følger arbeidsoperasjonene. Mengdene står i `mengder.md` med samme postnummer.
- **`tegninger/`:** K-100 til K-500 som SVG og PNG, ikke i git. Alle figurene og tegningene lages med `uv run scripts/build_figures.py` (`--list` viser hvilke filer fra Drive og `temp/` som trengs). De er laget av `kjeller_tegninger.py` (fra `tegninger_grunnlag.json`) og `kjeller_graveplan.py` (fra `graveplan_grunnlag.json`). Skissen K-103 med tennene mot glidning lages av `kjeller_tenner_figur.py`. Oversikten står i `tegningsliste.md`. PDF lages bare på bestilling og committes ikke.
- **`leveranser/`:** graveomfanget til befaringen med Riksantikvaren 14.12.2026. Leveransen lenker til K-103 og K-400–K-402. Kjør `uv run scripts/build_figures.py` før den gjøres om til PDF eller DOCX. Leveranser til personer på stedet (arbeidsinstruks for prøvehullet, fotoinstruks for søylene) ligger i `leveranser/` i prosjektroten.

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
