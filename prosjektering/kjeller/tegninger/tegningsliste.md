# Tegningsliste – kjelleren i Fjordgata 30

Tegninger til felles grunnlag, versjon 2 (2026-12-03, revidert etter review: prosjekteringsleder, RIB og entreprenør). Alle tegningene er utkast til kontroll av prosjekteringsleder og RIB. Det er ikke målt noe på stedet (S26).

**Format:**

- Tegningene er A3 og lages som SVG og PNG. De ligger ikke i git og lages med `uv run scripts/build_figures.py` (se `docs/referanse.md`, Figurer og tegninger). PDF lages ikke før byggherren ber om det (S29).
- Datoen i tittelfeltet står i `tegningsdato` i `graveplan_grunnlag.json` (K-400–K-402) og `tegninger_grunnlag.json` (de andre). Revideres en tegning, endres datoen der.
- Nye bygningsdeler er tegnet i egne lag med samme ID som i `../beskrivelse/` (P-01, V-01 osv.), så de kan flyttes over til CAD eller IFC senere uten at beskrivelsene må skrives om.
- Planene har arkitektens E-16 (SAAHA, 14.08.2026) som låst, lys bakgrunn i 1:100.
- Koter i NN2000. Gulvet er +1,70 (S28).
- **Orientering som arkitekttegningene (SAAHA):** planer med Nidelva (nord) til venstre, Fjordgata (sør) til høyre, Fjordgata 28 (øst, akse G) øverst og Fjordgata 32 (vest, akse A) nederst. Snitt langs bygget er sett fra Fjordgata 32, med Nidelva til venstre. Gjelder også figurer i notatene (f.eks. `beregninger/skraaning_snitt.png`). Himmelretningene står i beslutningsloggen i `../avklaringer.md` (2026-12-03, S11). Trappehuset ligger mot nordøst, øverst til venstre i planen.

**Slik lages tegningene** (alle på én gang: `uv run scripts/build_figures.py`):

- `uv run scripts/kjeller_graveplan.py` lager K-400–K-402, med inndata i `graveplan_grunnlag.json` og den estimerte foten av murene i `beregninger/murfot.json`.
- `uv run scripts/kjeller_tegninger.py` lager K-100–K-500 (også K-102), med inndata i `graveplan_grunnlag.json` og `tegninger_grunnlag.json`.
- `uv run scripts/kjeller_tenner_figur.py` lager skissen K-103 (bunnplate med tenner), med inndata i `graveplan_grunnlag.json` og `tegninger_grunnlag.json` (`tenner`).

Hvert tall i datafilene har kilde eller antakelse (AN-nummer i `../antakelser.md`).

| Nr. | Tegning | Målestokk | Formål | Underlag | Bygger på | Status |
|---|---|---|---|---|---|---|
| K-100 | Plan −1, oversikt | 1:100 | Akser, natursteinsmur, søyler, nye yttervegger og delevegger, rom og trapperom. Revidert 2026-12-19: veggen mellom heis og trapp lagt til. Deleveggene er vist etter funksjon: heldekkende svart er bærende for heissjakta, og skravert er permanent ballast mot glidning, som ikke skal fjernes uten ny beregning (føres i FDV). Revidert 2026-12-20: tegnforklaringen viser til «Alternativer og valg» i notat_fundamentering.md i stedet for prisopsjonen | E-16, IFC «eksisterende», `beregninger/delevegger.json` | AN11, AN13, AN53, AN54; A5, A9 | utkast |
| K-101 | Plan bunnplate og fundamentering | 1:100 | Plate som såle, heisgrube, pumpekum, søyler, flomåpninger, banketter mot kanalen, målkjeder fra aksene, snittmarkører. Punktfundament og vange vist som alternativer, og konflikten mellom søyle og heisgrube er merket. | E-16, beregninger § 1–2 | AN10, AN44, AN45, AN49, AN54, AN58; B1, B11, B12, B14, D11 | utkast. Fundamenteringen avklares i egen oppgave. |
| K-102 | Plan −1, søyle-ID | 1:100 | Søylene innenfor den nye kjelleren med ID (rekke – tverrakse, a/b/c fra Fjordgata), felt for søyler som ikke står på planen (N1 …), fotoretninger. Til merking og fotografering på stedet. | IFC «eksisterende», kryssjekket mot E-9 og E-16 | AN24, AN66 | utkast (fotoinstruks 2026-12-04) Rev. A (2026-12-04): de 12 søylene fra søyleoppmålingen (K135, AN67) i blått. PDF laget på bestilling med en engangskjøring, et unntak fra S29. Scriptet lager ikke PDF. |
| K-103 | Plan og snitt: bunnplate med tenner mot glidning (skisse) | uten målestokk (A3) | Plan med de 10 tverrgående tennene, understøpingen av sydveggen som første nøkkel, den lokale understøpingen av langveggene ved tennene (2026-12-19), søylene og heisgruben, snitt A med plate, XPS, renseskikt, tenner og vannstander, og detalj av én tann. Alternativet med 8 tenner til −0,15 vist stiplet. | `notat_glidning.md`, `notat_xps.md`, P-01, IFC | AN49, AN73; B14 | skisse 2026-12-06 |
| K-104 | Plan −1, foten av murene (fotokontroll) | 1:100 | De fire eksisterende murene nummerert 1–4, søylene med ID bare for orientering, og plass til kryss, pil og bildenavn for hvert bilde. Bakerst i fotoinstruksen for foten av murene. | IFC, E-16, K-102 | AN11, AN13, AN81–AN83 | utkast |
| K-200 | Snitt tvers, ferdig konstruksjon | 1:50 | Plate, vegger mot muren, langveggene med estimert fot og understøping, heisgrube, søyler, bjelker og fri høyde (2,80 / ca. 2,40), vannstander | E-25/E-26, IFC, beregninger, `murfot.json`, K139 | AN1, AN10, AN12 (murtopp), AN13, AN44, AN45, AN82; S28 | utkast |
| K-201 | Snitt langs, ferdig konstruksjon | 1:100 | Plate, vegg mot elva (V-01/V-02) og mot Fjordgata, natursteinsmur og sydveggen (tørrmur) med estimert fot, flomåpning, vannstander | E-23, E-25, `murfot.json`, K139 | AN1, AN11, AN12 (murtopp), AN45, AN58, AN81, AN83 | utkast |
| K-300 | Detalj: vegg og plate mot natursteinsmuren | 1:25 | Veggen mot elva i akse A–E: tapt bakforskaling med XPS fra renseskiktet, vegg i én høyde til dekket med støpehull, membran med oppbrett, flomåpning med hylse og rist, mur ca. 2,1 m med antatt fot (ca. +0,49) | Ole Mortens snitt 28.08.2026 (K03–K05), ISY 05.2–05.7, 05.27/05.28, `murfot.json` | AN11, AN12 (murtopp), AN35, AN44, AN48–AN50, AN81; beregninger § 4; B2, B12 | utkast |
| K-301 | Detalj: søyler mot bunnplata | 1:10 | A: søyle på fotplate med ankerbolter. B: eksisterende betongsøyle støpt inn med dybler, svellering og injeksjonsslange. Lastvei inn i plata. | ISY 05.8, statusmøte 13 (stålsøyler) | AN37, AN45, AN46; B1, B12 | utkast |
| K-302 | Detalj: støpeskjøt plate/vegg | 1:10 | Fugeblikk, svelleprofil og injeksjonsslange, langs hele omkretsen og i vertikale skjøter, og i plata der bermene graves bort (ca. 241 m i alt, revidert 2026-12-20) | ISY 05.6, 05.7 | AN37, AN41; B12 | utkast |
| K-303 | Detalj: fundamenter mot kanalen (plate i landkaret) | 1:25 | Armert plate 0,3 m mellom vangene fra 1983, innboret armering, kantbjelke mot kanalen, tidevann. Revidert 2026-12-10: erstatter utvidelsen på 0,4 m. Revidert 2026-12-19: kantbjelken 0,5 × 1,0 m under plata (underkant ca. −1,18), kantsone de siste 8,5 m med plata 0,4 m og Ø20 c140 langs v, og plastring 1,5 m ut og 0,5 m tykk, etter stabiliteten ved kanalkanten. | `notat_fundamenter_kanal.md`, `beregninger/fundamenter_kanal.json`, `beregninger/skraaning.json` (`kanalkant`), IFC, RIB 13.06.2025 (K14) | AN59; AN84–AN86; AN91–AN93; S20; B4 | utkast |
| K-304 | Detalj: topp vegg mot bjelkelaget, langvegg | 1:25 | Ny vegg til etasjeskillet, kappede bjelker, vektergang, klimaskille og jernstag | Prosjekteringslederens snitt 28.08.2026 (K03, K04), befaring 01.10.2026 (RIB om jernstag) | AN12 (murtopp), AN13, AN60, AN82; V-02 | prinsipp |
| K-305 | Detalj: sydveggen mot Fjordgata | 1:25 | Understøping av tørrmuren av skifer i seksjoner på 1,0 m, én av fire, fra foten (ca. +2,35) til bunn grop eller +0,35 (B15), forbauet jordvegg, berm i byggefasen, toppen holdt, V-01 ensidig mot understøpingen (revidert 2026-12-19) | G-02, K139, `beregninger/understoping_resultat.json` | AN83, AN61, AN87, AN89; F4, D13 | prinsipp |
| K-400 | Graveplan med graveomfang | 1:100 | Graveomfang og gravedybde, natursteinsmur, utvidelse i E–G, trapperom, grøfter for tennene mot glidning (2026-12-06, ti grøfter til v 18,00 fra 2026-12-19) | E-16, E-23, E-25, IFC, `tegninger_grunnlag.json` (`tenner`) | AN1–AN22, AN44, AN45, AN73; A2, A5, A6, A8 | utkast (befaring 14.12) |
| K-401 | Snitt langs med graveomfang | 1:100 / 1:50 | Terreng før graving, gravd høsten 2026, bunn grop, grøfter for tennene (2026-12-06, revidert 2026-12-19), natursteinsmuren og sydveggen (tørrmur) med estimert fot (2026-12-11) | E-23, E-25, `tegninger_grunnlag.json` (`tenner`), `murfot.json`, K139 | AN2–AN6, AN22, AN73, AN81, AN83 | utkast (befaring 14.12) |
| K-402 | Snitt tvers med graveomfang | 1:50 | Graveomfang på tvers (terreng antatt vannrett), langveggene med estimert fot (2026-12-11), laget på nytt 2026-12-19 med tennene ved veggene | E-23, IFC, `murfot.json`, K139 | AN5, AN10, AN82 | utkast (befaring 14.12) |
| K-500 | Føringer: sluk, pumpekum og gjennomføringer | 1:100 | Skjematisk plassering av sluk, pumpekum og gjennomføringer for avløp, vann, sprinkler, fjernvarme og el | VA-notat (K40), el-notat (K41), kart 1994 (K44), statusmøte 24.11 | AN42, AN57; C1–C4, C7 | skjematisk. Plasseringene avventer VVS og elektro. Ikke tegnet om etter vurderingen av føringene (2026-12-04, AN69, kote for gjennomføringene over +3,20), fordi plasseringen i plan står og kotene ikke vises på planen. |

**Endret i forhold til planen for tegningene:**

- Snittene med graveomfang heter K-401 og K-402 og hører til graveplanen (K-4xx).
- K-200 og K-201 er snitt av den ferdige konstruksjonen.
- K-200 er tegnet i 1:50 for å vise oppbyggingen.

**Ikke tegnet ennå:**

- K-306 heisgrube: grubeplate, skjøter under vann, kobling til plata
- K-307 endepartiet av natursteinsmuren ved akse E, der muren demonteres i E–G
- K-308 trapperommet (V-04): utstøping, plate på bankettene fra 1983, overgang til karet
- K-600 rigg- og rekkefølgeplan: stempler og fundamentene deres, seksjoner for understøping, tilkomståpning, trasé for pumpeledning og transportbånd, containerplass i Fjordgata
- plassering av de vertikale støpeskjøtene og utsparingene for sluk (K-101)
- armeringstegninger, som lages av RIB

Disse står igjen fordi de enten bygger på avklaringer som ikke er tatt (fundamentering, heistype, A9), eller hører til anbudsgrunnlaget (rigg og rekkefølge).
