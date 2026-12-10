---
tittel: "Kontrollplan – uavhengig kontroll av konstruksjonssikkerhet, Fjordgata 30"
dato: 2026-12-09
status: utkast. Bygger på det prosjektet har per 09.12.2026. Gjennomføringsplanen fra ansvarlig søker (SAAHA) mangler, og deler av prosjekteringen er ikke gjort.
---

# Kontrollplan – konstruksjonssikkerhet

**Tiltak:** ombygging av Fjordgata 30 (gnr./bnr. 401/149) til minilager, med ny vanntett kjeller\
**Tiltakshaver:** KodeWorks Eiendom AS\
**Ansvarlig prosjekterende, konstruksjonssikkerhet:** Sivilingeniørene Harboe og Leganger AS (Ole Stenmo), tiltaksklasse 2\
**Uavhengig kontrollerende:** Fritt Spenn AS er oppført i fagoversikten, men ikke bekreftet

## Kort fortalt

- Uavhengig kontroll av konstruksjonssikkerheten er **påbudt**, fordi oppgaven er i tiltaksklasse 2 (byggesaksforskriften § 14-2 bokstav b). Den gjelder både **prosjekteringen** og **utførelsen** av hovedbæresystemet.
- Kontrolløren kontrollerer arbeidet til den ansvarlige prosjekterende (Harboe og Leganger). Prosjektet har selv regnet og tegnet mye av kjelleren, men det blir først en del av prosjekteringen når Harboe og Leganger har gått god for det.
- **Kjelleren** har et grunnlag som er klart til å se på: beregninger, notater og tegninger. Fire deler mangler: understøpingen av veggene, den midlertidige oppstemplingen, heisgruben og trappegangen, og armeringen.
- **Bæresystemet over kjelleren** (plan 0–5 og taket) er bare vurdert overordnet i RIB-notatet 10.02.2026. Detaljprosjekteringen er ikke gjort, så det finnes ingenting å kontrollere ennå.
- Kontrollen av prosjekteringen må være ferdig før igangsettingstillatelsen for den delen den gjelder. Kjelleren kan tas først.

## Slik leses planen

Utsagnene er merket der det betyr noe:
- **[F]** faktum, med kilde
- **[V]** vurdering, prosjektets egen slutning
- **[A]** antakelse, lagt til grunn fordi data mangler
- **[M]** mangler

Tall gjentas ikke her. Planen peker til dokumentet der tallet står, slik at det bare står ett sted.

## 1. Hva kontrollen skal dekke

**[F]** Etter byggesaksforskriften § 14-2 bokstav b begrenses kontrollen av prosjekteringen til «risiko for sammenbrudd i hovedbæresystem, herunder prosjekteringsgrunnlaget, lastantakelser, stabilitet og materialegenskaper». Kontrollen av utførelsen begrenses til «at hovedbæresystem er gjennomført og dokumentert som prosjektert, herunder at valgte materialer har egenskaper som bestemt i prosjekteringen».

**[F]** Etter § 14-7 skal kontrolløren blant annet sjekke at den prosjekterende har og følger rutiner for kvalitetssikring, «at utarbeidet konsept gir tilstrekkelig grunnlag for detaljprosjektering» og «at detaljprosjekteringen er tilstrekkelig som produksjonsunderlag for utførelsen». På byggeplassen sjekker kontrolløren at produksjonsunderlaget er tilgjengelig og blir fulgt. Avvik skal lukkes.

**[V]** Kontrollen gjelder altså **sammenbrudd**: laster, stabilitet, styrke og at det bygges som prosjektert. Vanntetthet, varmeisolasjon og fukt hører ikke hit.

## 2. Kontroll av prosjekteringen

### 2.1 Kjelleren

Tabellen viser hva kontrolløren får, og om det er klart. «Prosjektet» betyr prosjektets eget grunnlag i `prosjektering/kjeller/`. Alt der er utkast til kontroll av RIB og prosjekteringslederen.

| Del | Hva kontrolløren skal se på | Dokumenter | Klart? |
|---|---|---|---|
| Prosjekteringsgrunnlag og laster | Lastforutsetningene, egenvekt før og etter ombyggingen, lagerlasten | RIB-notat 10.02.2026, `beregninger/beregninger.md` § 8–11 | **[F]** Ja, utkast |
| Oppdrift og dimensjonerende vannstand | At karet ikke løftes av vannet, ved dimensjonerende vannstand | `beregninger/beregninger.md` § 1, `notat_fundamentering.md` | **[F]** Ja, utkast |
| Plata som såle | Bæreevne, gjennomlokking under søylene, bøyning | `notat_fundamentering.md`, `notat_baereevne.md`, tegning K-101 og K-200 | **[F]** Beregnet. **[M]** Armeringen er ikke prosjektert (RIB) |
| Glidning mot kanalen | Tennene under plata mot glidning | `notat_glidning.md`, tegning K-103 | **[F]** Ja, utkast |
| Global stabilitet mot kanalen | Glideflater under karet og bygget | `notat_glidning.md` (avsnittet «Global stabilitet») | **[F]** Beregnet. **[M]** Leirstyrken er ikke målt. Kontrolleres også under geoteknikk |
| Søylene | At lasten føres inn i plata, også for de dype søylene | `notat_soyler_dybde.md`, tegning K-301 | **[F]** Ja, utkast |
| Vegger mot natursteinsmuren | Støpetrykket mot muren, veggen som bærende | `beregninger/beregninger.md` § 4, tegning K-300 og K-304, beskrivelse V-01 og V-02 | **[F]** Delvis |
| Fundamentene mot kanalen | Utvidelse av bankettene fra 1983 | Tegning K-303, beskrivelse F-02, RIB-notat 13.06.2025 | **[M]** Tilstanden til fundamentene er ikke avklart |
| Understøping av sydveggen og langveggene | Seksjoner, dimensjoner, rekkefølge | Tegning K-305 (bare prinsipp), beskrivelse G-02 | **[M]** Ikke dimensjonert (RIB) |
| Midlertidig oppstempling og rekkefølge | Stempler ved søylene, fundamentene deres, rekkefølgen for graving og støp | Ingen. Rigg- og rekkefølgeplanen K-600 er ikke tegnet | **[M]** Ikke prosjektert (RIB) |
| Heisgrube og trappegang | Grubeplata, kobling til plata, trapperommet | Tegning K-306 og K-308 er ikke tegnet | **[M]** Heistypen er ikke valgt |
| Deleveggene | Om de er bærende | Beskrivelse V-03 | **[M]** Ikke avklart |

### 2.2 Bæresystemet over kjelleren

**[F]** RIB-notatet 10.02.2026 konkluderer at råteskadede søyler under bryggen må skiftes ut, at limtrekonstruksjonen på plan 0 og plan 1 er underdimensjonert og må skiftes, at de fleste heltreelementene på plan 2–4 er for små og må brannbeskyttes, at taket bygges nytt, og at «Ny avstiving etableres ifbm. nye heis- og trappesjakter».

| Del | Hva kontrolløren skal se på | Klart? |
|---|---|---|
| Utskifting av søyler under bryggen (plan 0) | Nye søyler i tre eller betong, lastvei til fundamentene | **[M]** Ikke detaljprosjektert |
| Bjelkelag og søyler plan 1–4 | Forsterkning og utskifting | **[M]** Ikke detaljprosjektert |
| Avstiving mot skjevstilling og vind | Heis- og trappesjaktene som avstiving | **[M]** Ikke detaljprosjektert |
| Ny takkonstruksjon | Dimensjonering for snølast | **[M]** Ikke detaljprosjektert |

**[V]** Denne delen kan kontrolleres først når Harboe og Leganger har detaljprosjektert den. Den kan tas i en egen runde, knyttet til en egen del av igangsettingstillatelsen.

### 2.3 Prosjektets grunnlag og RIBs ansvar

**[F]** Byggherren har bestemt at prosjektet regner selv, og at RIB eller en innleid fagperson kvalitetssikrer etterpå (`prosjektering/kjeller/avklaringer.md`, beslutning S14b).

**[V]** Den uavhengige kontrollen gjelder arbeidet til den **ansvarlige prosjekterende**. Det er Harboe og Leganger, ikke prosjektet. Prosjektets beregninger og tegninger må derfor gjennomgås og overtas av Harboe og Leganger, eller legges inn som grunnlag i deres prosjektering, før kontrolløren ser på dem. Hvordan det skal gjøres, er et spørsmål til RIB.

## 3. Kontroll av utførelsen

**[V]** Forslag til kontrollpunkter på byggeplassen. Kontrolløren bestemmer det endelige omfanget, og § 14-7 sier at det skal tilpasses kvalitetssikringen til den utførende.

| Kontrollpunkt | Når | Hva sjekkes |
|---|---|---|
| Midlertidig oppstempling | Før det graves under eller ved søylene | At stemplene og fundamentene deres er som prosjektert |
| Understøping av sydveggen og langveggene | Hver seksjon, før neste seksjon graves | Dimensjoner, rekkefølge, at seksjonen er støpt mot foten |
| Bunn av gropa | Før renseskiktet støpes | Kote og masser som forutsatt. Felles kontrollpunkt med geoteknikken |
| Armering i plata og tennene | Før støp | Armering, overdekning, skjøter og innstøpingsdetaljer som prosjektert |
| Søylene mot plata | Før støp | Fotplater, ankerbolter, dybler og innstøping (K-301) |
| Armering i veggene | Før hver støp | Som for plata |
| Betongleveranse | Ved hver støp | Betongklasse og dokumentasjon som prosjektert |
| Utskifting av bærende elementer over kjelleren | Når de er montert, før de dekkes til | Dimensjoner, materialer og forbindelser |
| Avstiving i sjaktene og nytt tak | Når de er montert | Som prosjektert |

**[A]** Antallet kontrollbesøk er ikke anslått. Det avhenger av hvor mange støper kjelleren deles i, og av rekkefølgeplanen, som ikke er laget.

## 4. Når

| Milepæl | Hva må være gjort | Grunnlag |
|---|---|---|
| Før søknad om igangsetting for kjelleren | Kontrolløren har erklært ansvarsrett for kontroll av prosjektering og utførelse. Kontrollen av prosjekteringen av kjelleren er gjennomført, og avvik er lukket. | **[F]** Plan- og bygningsloven § 21-4: igangsettingstillatelse gis ikke før «ansvarsrett er tildelt og kontrollomfang er avgjort». **[V]** At kontrollen av prosjekteringen bør være ferdig, følger av at kontrollen skal sjekke at detaljprosjekteringen holder som produksjonsunderlag. |
| Før søknad om igangsetting for resten av bygget | Kontrollen av prosjekteringen av bæresystemet over kjelleren | Som over. **[V]** Igangsettingstillatelsen kan deles (§ 21-4). |
| Under byggingen | Kontrollpunktene i avsnitt 3 | § 14-7 |
| Før ferdigattest | Kontrollerklæringer og sluttrapport | Plan- og bygningsloven § 21-10, byggesaksforskriften § 14-8 |

## 5. Hva prosjektet leverer for å gjøre kontrollen enkel

**[F]** § 14-7 siste ledd: «Ved godt gjennomført og dokumentert kvalitetssikring, kan kontrollen av prosjekteringen og utførelsen forenkles.»

Grunnlaget for kjelleren er laget for at en kontrollør skal kunne følge hvert tall uten å regne alt på nytt:

- **Kilder:** `prosjektering/kjeller/kilder.md` har hver kilde med dato, status og sitater.
- **Antakelser:** `prosjektering/kjeller/antakelser.md` har hver antakelse med grunnlag, bruk og konsekvens.
- **Avklaringer:** `prosjektering/kjeller/avklaringer.md` har åpne punkter og byggherrens beslutninger.
- **Beregninger:** `prosjektering/kjeller/beregninger/` har inndata med kilde i JSON, et script per beregning og resultatet i egen fil. Samme inndata gir samme resultat.
- **Review:** notatene og tegningene er gjennomgått i rollene prosjekteringsleder, RIB og entreprenør. Det er logget i prosjektets oppgaveliste.

## 6. Hva som ikke er med

- **Geoteknikk:** egen kontrollplan (`bakgrunn/2026-12-09_kontrollplan_geoteknikk.md`). Den globale stabiliteten og bunnen av gropa berører begge planene.
- **Brannmotstanden til bæresystemet:** kravet står i brannkonseptet (fravik 1) og kontrolleres i kontrollen av brannkonseptet. **[V]** At Harboe og Leganger har dimensjonert bæresystemet for kravet, hører til denne kontrollen.
- **Vanntetthet, fuktsikring og isolasjon:** ikke konstruksjonssikkerhet.
- **Sekundære konstruksjoner:** ikke-bærende vegger, trapper og rekkverk, med mindre de er en del av avstivingen.

## 7. Hva som mangler før kontrollen kan starte

1. **[M]** Bekreftelse på at Fritt Spenn er engasjert, og erklæringer om ansvarsrett for kontroll av prosjektering og av utførelse.
2. **[M]** At Harboe og Leganger har gjennomgått og overtatt prosjektets grunnlag for kjelleren, eller avtalt hvordan det skal brukes (avsnitt 2.3).
3. **[M]** Prosjekteringen av delene som mangler i kjelleren: understøping, oppstempling, heisgrube og trappegang, fundamentene mot kanalen og armeringen.
4. **[M]** Leirstyrken fra trykksonderingen. Den avgjør den globale stabiliteten.
5. **[M]** Detaljprosjekteringen av bæresystemet over kjelleren.
6. **[M]** Gjennomføringsplanen fra SAAHA, for å se hvordan kontrollen er meldt til kommunen.

## Kilder

- Lovtekster: `bakgrunn/lovverk/byggesaksforskriften_kap14_kontroll_av_tiltak.md`, `bakgrunn/lovverk/pbl_kap21_soknad_og_saksbehandling.md`
- Ansvarsrett: `bakgrunn/brann/2026-02-09_ansvarsrett_signert_09022026.md`
- Fagoversikten: `bakgrunn/kjeller/2026-01-23_oversikt_fag_og_ansvarlige.md`
- RIB-notat 10.02.2026: `bakgrunn/kjeller/2026-02-10_notat_rib.md`
- Kjellergrunnlaget: `prosjektering/kjeller/README.md` og dokumentene det viser til, tegningslista `prosjektering/kjeller/tegninger/tegningsliste.md`, beskrivelsene `prosjektering/kjeller/beskrivelse/`
- Notatet om uavhengig kontroll: `bakgrunn/2026-12-09_notat_uavhengig_kontroll.md`
