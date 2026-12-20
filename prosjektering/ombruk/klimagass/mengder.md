# Klimagass: mengder

**Kobling:** T220.15

Notatet forklarer `mengder.csv`, tabellen med mengdene klimagassberegningen trenger (metode.md, avsnitt 9.1). Tallene står i tabellen og gjentas ikke her. Radene omtales med `id`.

Dato: 2026-12-20.

**Kjelleren prosjekteres fortsatt.** Mengdene fra kjellergrunnlaget (`prosjektering/kjeller/`) gjelder grunnlaget slik det sto da tabellen sist ble laget:

<!-- BEGIN:grunnlag -->
Kjellergrunnlaget slik det sto 2026-12-20 20:40 (sist endrede kildefil: `prosjektering/kjeller/antakelser.md`). Kildefilene fra grunnlaget er listet i `CELLAR_SOURCES` i scriptet.
<!-- END:grunnlag -->

Linja over skrives av scriptet. `--check` sier fra når en kildefil i grunnlaget er endret etter at tabellen ble laget, også når mengdene er de samme. Da må radene som bygger på tall i markdown-filer (lista under «Rader som bygger på tall i markdown-filer»), sjekkes mot kilden før scriptet kjøres på nytt. Tidspunktet er endringstiden til filene, så det kan bli feil etter at repoet er klonet eller sjekket ut på nytt.

## Slik er tabellen laget

`uv run scripts/ombruk_mengder.py` skriver `mengder.csv`, og `--check` svarer `ok` når fila er lik det scriptet lager. Scriptet henter mengdene som finnes maskinlesbart rett fra kildefilene:

- **Tømmeret** med funksjonene i `scripts/stokker_klassifisering.py`, de samme som lager tabellene i `../stokker.md`, kontrollert mot `../stokker.csv`. Det gjelder også treverket i 3.–5. etasje per etasje og andelen som er skadet (M16).
- **Levert avfall** fra `../avfall/franzefoss.csv`, summert per avfallskode.
- **Kjelleren** fra JSON-resultatene i `prosjektering/kjeller/beregninger/`: tennene, deleveggene, trappegangen, fundamentene mot kanalen, pelene, søylefundamentene, egenvekten før ombyggingen og postene i `egenvekt_etter.json` (heissjakt, betongsøyler, nytt bjelkelag, brannbeskyttelse og taket som rives).
- **Materialnavn og densiteter** fra `faktorer.csv`. Scriptet stopper hvis et materiale ikke finnes der.

Resten står i `mengder_inndata.json`, med fil og linje for hver verdi. Fila bestemmer også rekkefølgen på radene.

Tabellen inneholder fysiske mengder og arealer, ikke gevinster. Den er ikke delt på temaer eller scenarioer, så den kan brukes selv om temaoppdelingen i metoden endres.

**Kolonnene:** `id` er M-nummeret fra metode.md med løpenummer. M14 (driftsenergi) og M15 (vedlikehold av det som blir stående) er lagt til etter den faglige kontrollen av metoden, og M16 (treverket i 3.–5. etasje) etter avklaringene fra byggherren 2026-12-20. `materiale` er navnet i `faktorer.csv`, og er tom når det ikke finnes en faktor. `lav` og `hoy` er spennet i selve mengden, ikke i gevinsten. Påslaget på 25 % for kjente mengder som ikke er kartlagt (metode.md:424) legges på i beregningen og ikke i tabellen.

## Rader som bygger på tall i markdown-filer

Disse radene og parametrene fra kjellergrunnlaget leses fra `mengder_inndata.json` og ikke fra JSON-resultatene, fordi tallene bare står i markdown-filer, eller fordi JSON-filene har flere alternativer uten et entydig valgt tall. De må sjekkes for hånd når grunnlaget endres:

| Rad eller parameter | Kilde |
|---|---|
| M5.01 bunnplate | `prosjektering/kjeller/mengder.md:147` |
| M5.02 renseskikt | `prosjektering/kjeller/mengder.md:68` |
| M5.04 yttervegger | `prosjektering/kjeller/mengder.md:216, :229` |
| M5.07 heisgrube | `prosjektering/kjeller/mengder.md:156` |
| M5.08 utstøping i E–G | `prosjektering/kjeller/mengder.md:69` |
| M5.09 understøping av sydveggen | `prosjektering/kjeller/mengder.md:106` |
| M5.10 understøping av langveggene | `prosjektering/kjeller/mengder.md:107` |
| M5.15 armering i fundamentene mot kanalen | `prosjektering/kjeller/mengder.md:186` |
| M5.17 stivere | `prosjektering/kjeller/mengder.md:114` |
| M5.18 XPS (arealene og tykkelsen) | `prosjektering/kjeller/mengder.md:150, :154, :214`, `prosjektering/kjeller/kilder.md:233` |
| M5.20 plastring | `prosjektering/kjeller/mengder.md:182` |
| M8.05 betongrester | `prosjektering/kjeller/mengder.md:140` |
| M8.06 gravemasser | `prosjektering/kjeller/mengder.md:65–66` |
| Armering per m³ (M5.14) | `prosjektering/kjeller/antakelser.md:71` (AN40) |
| Gipslag (M5.22–M5.23) og egenvekt for nytt tak (M5.25) | `prosjektering/kjeller/antakelser.md:108` (AN77) |

Radene er kontrollert mot kildene 2026-12-20 etter at kjellergrunnlaget var ferdig endret. Kantisolasjonen i M5.18 (19 m² i B, før 57 m²) og gravemassene i M8.06 (670 m³ løs, før 644 m³) er rettet, og linjenumrene er oppdatert, fordi `prosjektering/kjeller/mengder.md` er skrevet om. Stålet i pelene (M5.16) leses bare fra `kantsone_resultat.json`.

## Status

| Status | Hva det betyr | Eksempler |
|---|---|---|
| målt | Veid eller målt på stedet | Avfall levert til Franzefoss (M7), søylefundamentene som er målt (M8.03), målt energibruk (M14.06) |
| beregnet fra modell/tegning | Regnet fra IFC-modellen, tegninger, prosjektert mengde eller energiberegning | Betong i kjelleren (M5.01–M5.11), tømmer i søyler og bjelker (M12.01–M12.05), driftsenergi (M14.01–M14.03) |
| anslag | Regnet med en forutsetning som ikke er målt | Bruttoarealet (M1.01), lafteveggene (M12.06), tømmeret i 3.–5. etasje og andelen skadet (M16), nytt bjelkelag (M5.21), nytt tak (M5.25), gips (M5.22–M5.23), pelene (M5.16), nye vinduer og stålplater |
| ikke kartlagt | Finnes ikke i kildene. Kolonnen `forutsetning` sier hvordan det kan håndteres | Limtre i plan 0 og 1, hovedbjelker, innlaftet tømmer, trapper, transportavstander til mottak, energi for et nytt minilager |

Antallet rader per status skriver scriptet ut når det kjøres.

## De viktigste forutsetningene

- **Arealet** (M1.01) er hele bygget ut til ytterveggen, i seks plan med samme grunnflate: krypkjelleren og 1.–5. etasje, 6 × ca. 576 m² = 3 456 m² (byggherren 2026-12-20). Grunnflaten er fra brannkonseptet fra 2023 og stemmer med utvendig mål skalert fra tegningene. Aksemålene gir 3 309 m² og er nedre ende, og lavt tilfelle regner rivingen på det arealet. Arealet brukes både for tiltaket og for referansebygget, og rivingen regnes med det samme arealet. Bruksarealet i søknaden, 2 655 m² (M1.03), er uten krypkjelleren og er ikke hovedareal. Referansebygget i lavt tilfelle (M1.02) er bruttoareal med samme utleibare areal.
- **3.–5. etasje** (M16) står per etasje med tømmer (bjelker, dragere og søyler fra modellen, ytterveggene som lafteveggene), gulv og dekker av tre fra modellen, og andelen som er skadet: 65 %, 70 % og 75 % (HRPs vurdering ved prosjekteringsgruppelederen, formidlet av byggherren 2026-12-20). Det er ikke avgjort om etasjene repareres på stedet eller plukkes ned og reetableres. Tabellen gir mengdene, og beregningen regner begge alternativene. Tømmeret som blir stående (M12), er derfor bare kjelleren og 1.–2. etasje.
- **Kjelleren** er regnet med alternativ B (plate 0,70 m som såle), som er anbefalt. Alternativ A står som `lav` der kilden gir det. Summen av betongradene i kjelleren er større enn «ca. 546 m³ levert» i `prosjektering/kjeller/mengder.md:33`, fordi radene også tar med understøpingen av langveggene, heisgruben og utstøpingen, og bruker de største volumene kildene oppgir. Det er det forsiktige valget. Avviket bør avklares med kjellergrunnlaget.
- **Betongklassen** B45 M40 har ingen faktor. Raden peker på B35 M40, som er den med høyest utslipp i `faktorer.csv`. Den reelle verdien for B45 er trolig høyere.
- **Armering** er 200 kg/m³ armert betong (AN40), med 180 og 220 kg/m³ som spenn.
- **Nytt over kjelleren** bygger på lastantakelsene i kjellergrunnlaget (AN77), fordi bjelkelag, tak og brannbeskyttelse ikke er prosjektert. Taket er regnet forsiktig: hele egenvekten RIB bruker for nytt tak, minus isolasjonen, er regnet som tre. Alle 28 vinduene som utbedres eller skiftes, og hele platearealet på langveggene, er regnet som nytt.
- **Rader som utelukker hverandre:** stolpene under brygga er enten ombrukt tømmer (M10.01) eller betongsøyler (M5.12). Stålplatene på langveggene beholdes (M15.06), byttes med nye (M5.33) eller gis bort (M11.03). Beregningen skal bruke én rad i hver gruppe.
- **Tømmeret** følger klassene i `../stokker.md`. Volumene for kjellerstokkene og de løse stokkene er anslag, fordi lengden ikke er målt og mengden som er tatt ut, er en antakelse (AN76).
- **Det eksisterende bygget** (M4) er bare tatt med der det var lett tilgjengelig: tømmervolumet, betongen fra 1980- og 1990-tallet og stålet i IFC-modellen. Rivingen i referansen regnes med et nøkkeltall per m² bruttoareal (M1.01). Biogent karbon regnes med tørr densitet (M13.01), som ikke er målt.
- **Driftsenergi** er netto levert energi fra energikartleggingen (Simien, NS 3031:2025) for 3 113 m². Raden med fjernvarme (M14.03) er regnet fra en tabell som er brutt i tekstuttrekket. Rekkefølgen er kontrollert med tiltakspakke 1, som stemmer med tallet rapporten oppgir.
- **Utenfor tabellen:** bodene og de tekniske installasjonene, som holdes utenfor i begge scenarioer (metode.md:170–171), og levetidene (M6), som hentes fra EPD-ene.

## Det som ikke er kartlagt

- **Nytt i bygget:** limtre i plan 0 og 1, forsterkning av hovedbjelkene, innlaftet tømmer i ytterveggene, innvendig isolasjon på gavlveggene (tykkelsen mangler), trapper, avstiving og nye dører i 1. etasje. Dekkes av påslaget på 25 % til RIB og arkitekten har prosjektert.
- **Avfall:** laminat og gulvbelegg, puss på østfasaden, limtre, asfaltplater og råteskadde bjelker. Vekten av takduken, vinduene og takrennene.
- **Transport:** avstanden til mottakene i `franzefoss.csv` og til deponi for gravemassene. Mottakene er kjent, men ikke adressene. Kan slås opp som kjørerute, eller C2 kan regnes med nøkkeltallet per m² i referanse.md.
- **Energi:** fordelingen på strøm og fjernvarme etter tiltak, og energibruken til et nytt minilager etter forskriftsnivå. Forslag står i M14.04 og M14.07.
- **Ombruk:** andelen gulvbord og kledning som kan tas ned og settes tilbake. I 3.–5. etasje regnes gulvene med andelen uskadd treverk (M16), som ikke er målt.

## Mengder uten faktor i faktorer.csv

B45 M40 og undervannsbetong (B35 er brukt), takduk eller membran, diffusjonsåpent undertak, sink i takrenner og nedløp, solceller, maling, naturstein, sprengstein, labankdører og dører, og PVC-takduken som avfall. Avfallsfaktorene står i referanse.md, som mangler blandet avfall og behandlet trevirke (referanse.md:142). Faktoren for gips er utløpt (2014), og faktoren for pelene gjelder kaldformede hulprofiler.

## Det som betyr mest for resultatet

1. **Arealet i referansen** (M1.01, M1.02) ganget med nøkkeltallet for nybygg avgjør nesten hele utslippet i referansen.
2. **Betong og armering i kjelleren og heissjakta** (M5.01–M5.15) er den største mengden nye materialer.
3. **Stålrørspelene** (M5.16) er mange tonn stål, og overslaget avhenger av leira, som ikke er målt.
4. **Nytt bjelkelag, nytt tak og gips** (M5.21–M5.25) er anslag fra lastantakelser og kan bli både større og mindre.
5. **Driftsenergien** (M14) hvis den regnes som eget scenario: forskjellen mellom referansebyggets energibruk og tiltaket over 50 år.

Tømmeret som blir stående (M12), er den største mengden i bygget, men regnes med null utslipp og har bare betydning for karbonlageret. Det skadde treverket i 3.–5. etasje (M16) må skiftes og gir nytt virke og avfall i begge alternativene.
