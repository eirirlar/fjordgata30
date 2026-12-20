# stotte/ – Fjordgata 30 tilskuddsdata

Denne mappen inneholder tilskuddsdata for Fjordgata 30 i `project_cards.json`-format, basert på malen i `../stotte/project_cards_template.json`, og rapporter og meldinger til tilskuddsgiverne.

## Støtteordninger for Fjordgata 30

Dette er stedet å se hvilke støtteordninger prosjektet har, har søkt eller har fått avslag på. Beløp, intensitet, kumulering og andre detaljer håndteres i `../stotte` (eget git-prosjekt) og i `project_cards.json`. De gjentas ikke her. Oppdater tabellen når en søknad sendes, innvilges, avslås eller avsluttes.

| Ordning | Status | Mottatt underlag (søknad, tilsagn, vilkår) | Rapporter og meldinger |
|---|---|---|---|
| Kulturminnefondet – tilbakeføring av bæring i kjeller og 1. etasje (prosjekt 240126) | Innvilget. Sluttrapport utarbeidet 30.11.2026 | `bakgrunn/stotte/kmf/` | `stotte/*_kmf_*` |
| Byantikvaren Trondheim – rehabilitering av bærekonstruksjon (ref. 2025/5928) | Innvilget. Sluttrapport utarbeidet 30.11.2026 | `bakgrunn/stotte/bya/` | `stotte/*_bya_*` |
| Stiftelsen UNI – brann- og bygningsvern (ref. UNI-38702) | Innvilget. Sluttrapport under arbeid | `bakgrunn/stotte/uni/` | `stotte/*_uni_*` |
| Enova – energikartlegging (26/2548) | Innvilget. Sluttrapport levert 17.12.2026, prosjektet er avsluttet | `bakgrunn/stotte/enova_kl/` | `stotte/2026-12-16_enova_kl_sluttrapport.md` |
| Enova – mulighetsstudie/ombrukskartlegging (26/2555) | Innvilget | `bakgrunn/stotte/enova_om/` | – |
| Enova – forbedring av energitilstand i yrkesbygg | Innvilget | `bakgrunn/enova/` (vilkår og underlag) | `leveranser/2026-09-18_enova_soeknad_yrkesbygg_*.md` |
| SkatteFUNN (Forskningsrådet) – «Fra gammel stokk til dokumentert bæreevne» (søknad 50175835) | Søkt. Mottatt av Forskningsrådet 01.12.2026 | `bakgrunn/stotte/skattefunn/` (sendt søknad og utkast) | `stotte/fg30_skattefunn_vurdering.md` |

**Avslått:** Sparebankstiftelsen SMN, Doga, Sparebank 1 Midtnorge, Kavlifondet, E C Dahls Stiftelse, Øienfondet, Håndverksløftet (Sparebankstiftelsen DNB), Norsk Kulturarv «Ta et tak» (inkompatibel med UNI). Kilde: `bakgrunn/stotte/2026-06-26-fg30-stotte.md`, som også beskriver mulige framtidige søknader.

**Vurdert, ikke søkt:** Innovasjon Norge (`stotte/fg30_innovasjon_norge_vurdering.md`).

`project_cards.json` inneholder foreløpig bare de fem første ordningene. Enova yrkesbygg og SkatteFUNN legges inn via `../stotte`.

## Filer

| Fil | Innhold |
|-----|---------|
| `project_cards.json` | Tilskuddsprosjekter for KodeWorks Eiendom AS / Fjordgata 30 i malformatet fra `../stotte` |
| `*_framdriftsrapport.md`, `*_endringsmelding*.md`, `*_omdisponering_*.md` | Framdriftsrapporter og endringsmeldinger til Kulturminnefondet og Byantikvaren (juni 2026) |
| `2026-11-30_{bya,kmf,uni}_sluttrapport.md` | Sluttrapporter. PDF bygges med `scripts/build_kodeworks_pdf.py` til `leveranser/` |
| `2026-12-16_enova_kl_sluttrapport.md` | Sluttrapport til Enovas energikartlegging: forklarer driftspostene, egne timer, fordelingen mellom budsjettpostene og HRP-fakturaen før oppstart. Prosjektregnskapet (`.md` og `.xlsx` i Enovas mal) og kontoutskriften lages i `../stotte` (`out/kodeworks_eiendom/reports/ENOVA-KL-FG30/`). PDF av regnskapet lages her med pandoc og Edge til `temp/enova_kl/` |
| `aktivitet/` | Aktivitetsoversikt per ordning til annotering: `<ordning>_timer.csv` (person og måned) og `<ordning>_fakturaer.csv` (leverandør og måned), med forslag til aktivitet fra `forslag.json`. Lages med `uv run python scripts/aktivitet.py --grant KMF` (KMF, BYA, UNI, ENOVA-KL, ENOVA-OM, SF). Timene leses fra Werkz-eksporten i `../stotte`, som ikke kopieres hit. **Scriptet skriver over fila og bruker `../stotte/docs/kodeworks_eiendom_split_2026-12.md`, som er eldre enn fordelingene 15., 16. og 19.12.2026. Det må derfor ikke kjøres for en ordning før den kilden er oppdatert.** `uni_timer.csv` (ny 19.12.2026) og lønnsradene i `kmf_timer.csv` er ført for hånd etter fordelingen i `../stotte/data/kodeworks_eiendom/hour_alloc.csv`. `../stotte` importerer listene når brukeren sier fra. |
| `2026-12-09_okonomirapportering_krav_og_form.md` | Hva Kulturminnefondet, Byantikvaren, UNI og de to Enova-ordningene krever av regnskap, bilag og form ved sluttrapport og utbetaling, og foreslått oppbygning av kostnadsredegjørelsene |
| `2026-12-03_okonomigjennomgang.md` | Kritisk gjennomgang av kostnadene mot Kulturminnefondet, Byantikvaren og UNI: krav, vurderingsmatrise, avklaringer og beslutninger |
| `../stotte/data/kodeworks_eiendom/allocs.json` og `../stotte/out/kodeworks_eiendom/reports/<ordning>/` | Grunnlag for økonomidelen av sluttrapportene: fakturaer og timer per ordning, og prosjektregnskapene (KMF-FG30, BYA-FG30, ENOVA-KL-FG30). Master i `../stotte`, ikke kopiert hit. |
| `2026-06-27_stotte_sammendrag.md` | Sammendrag av `../stotte`-prosjektet: datamodell, støttekoordinering og kumulering |
| `2026-06-23_hrp_brev_stoetteordninger_ek.md` | Brev til HRP om støtteordninger og egenkapital |
| `fg30_skattefunn_vurdering.md` | Intern vurdering av Skattefunn-egnethet |
| `fg30_innovasjon_norge_vurdering.md` | Intern vurdering av IN-egnethet |

## Prosjekter i project_cards.json

| ProjectID | Ordning | Tilskudd | Status |
|-----------|---------|----------|--------|
| KMF-FG30 | Kulturminnefondet | 750 000 NOK | active |
| BYA-FG30 | Byantikvaren | 500 000 NOK | active |
| UNI-FG30 | Stiftelsen UNI | 100 000 NOK | active |
| ENOVA-KL-FG30 | Enova – Energikartlegging | 400 000 NOK | active |
| ENOVA-OM-FG30 | Enova – Mulighetsstudie ombruk | 500 000 NOK | active |

---

## Avvik fra malen (`../stotte/project_cards_template.json`)

### Tillegg (i vår fil, ikke i malen)

| Felt | Berørte prosjekter | Notat |
|------|-------------------|-------|
| `UsageConstraints` (objekt med `eligible`/`ineligible`) | Alle 5 | FG30-spesifikt tillegg — dokumenterer hva som er støtteberettiget per tilskuddsordning. Beholdes. |
| `ConsortiumPartners[*].Role` | ENOVA-KL-FG30, ENOVA-OM-FG30 | Ikke i malen; beskriver leverandørrollen. Beholdes som nyttig tillegg, men malen bruker `Comments`-feltet til dette. |

### Manglende felt (malen har, vi mangler)

**`ConsortiumPartners`-oppføringer** — ENOVA-KL-FG30 og ENOVA-OM-FG30:

| Felt (mal) | Status i vår fil |
|-----------|-----------------|
| `PartnerBudget` | Mangler — null/ukjent for disse leverandørene |
| `PartnerGrantAmount` | Mangler — ikke relevant (underleverandører, ikke tilskuddsmottakere) |
| `Comments` | Mangler per partner — bør vurderes |

**`workpackages`-oppføringer** — alle prosjekter med WP-er (KMF-FG30, ENOVA-OM-FG30):

| Felt (mal) | Status i vår fil |
|-----------|-----------------|
| `DurationFromDate` | Mangler — ikke fastsatt per WP |
| `DurationToDate` | Mangler — ikke fastsatt per WP |
| `DurationFromMonth` | Mangler — ikke relevant (ikke Horizon-prosjekt) |
| `DurationToMonth` | Mangler — ikke relevant (ikke Horizon-prosjekt) |
| `BudgetValue` | Mangler — budsjett ikke fordelt per WP |
| `BudgetUnit` | Mangler (henger sammen med BudgetValue) |
| `IntensityOverride` | Mangler — uniform intensitet i alle prosjekter |
| `Participants` | Mangler — bare EL er involvert i alle |
| `Comments` | Mangler per WP |

### Navnefeil (bør rettes)

| Prosjekt | Feil | Korrekt (mal) |
|---------|------|---------------|
| ENOVA-OM-FG30 | `ConsortiumPartners[*].Name` | `PartnerName` |

### WPID-format

Malen sier WPID skal følge mønsteret `{ProjectID}-WP{n}` (f.eks. `KMF-FG30-WP1`). Vi bruker `AP1`, `AP2` etc. (arbeidspaккebetegnelse fra tilskuddsbrevet). Avviket er bevisst — `AP`-betegnelsene samsvarer med ordlyden i tilskuddsavtalene og gjør det enklere å referere til dem i rapporter.

### SchemeID-verdier

Malen nevner eksempler `HORIZON | ENOVA | SF | IN`. Våre SchemeIDs:

| SchemeID | Ordning |
|----------|---------|
| `KMF` | Kulturminnefondet |
| `BYA` | Byantikvaren Trondheim |
| `UNI` | Stiftelsen UNI |
| `ENOVA_KART` | Enova – Energikartlegging og mulighetsstudie |

Ingen `schemes.csv` brukes i dette prosjektet — SchemeID er kun en intern nøkkel i `project_cards.json`.
