# Bæreevne under vannspeilet – plata som såle på +0,85

Notat 2026-12-04. Spørsmålet er hvilken bæreevne som gjelder under vannspeilet på bunn grop (+0,85), i fyllmasser og sand, og om 80 kPa (AN28) er konservativt nok for en stiv plate. Grunnlaget er grunnforholdene fra eksisterende kilder (AN65) og det estimerte resultatet fra prøvehullet (AN71). Koter i NN2000.

## Metode og kontroll mot RIB

- **RIBs beregning 13.06.2025** (`bakgrunn/kjeller/2025-06-13_notat_fjordgata30/img-000.png`, `img-008.png`) bruker effektivspenningsanalyse etter Janbu (norsk standard):
  - materialkoeffisient 1,3, friksjonsvinkel 33°, attraksjon 5 kPa, tyngde 17 kN/m³, ruhet 0,9
  - fundamentdybde 0,15 m
  - **grunnvannsnivå 2,0 m over underkant fundament.** RIBs bæreevne på 101–132 kPa er altså allerede regnet under vann. At den ble halvert til 80 kPa «under vann» i grunnlaget (AN28), var dobbelttelling.
- **Formelen her:**
  - σ = Nq · (p′ + a) + ½ · Nγ · γ′ · B − a
  - tan ρ = tan φ / 1,3
  - Nq = (1 + sin ρ)/(1 − sin ρ) · e^(π tan ρ)
  - Nγ = 1,5 · (Nq − 1) · tan ρ
  - Formfaktorer er ikke tatt med.
- **Beregningen** er gjenskapt som `uv run scripts/kjeller_baereevne.py`, med inndata i `beregninger/baereevne.json`. Scriptet gir tallene i tabellen nedenfor. **Merk:** attraksjonen er ikke delt på materialkoeffisienten. Slik går kontrollen mot RIB opp (123 mot 124 kPa). Deles attraksjonen også på 1,3, blir RIB-raden ca. 10 % lavere. Fyllsettene har ingen attraksjon og påvirkes ikke, og konklusjonen står.
- **Kontroll:** med RIBs forutsetninger (B = 1,7 m, p′ = 0,15 × 7 kPa) gir formelen 123 kPa. RIB fikk 124 kPa. Metoden reproduserer RIB innenfor 2 %.

## Parametre på +0,85

Bunnen ligger i sandig, grusig fyllmasse med koks, kull, tegl og fyllittskifer (AN65, AN71). Det er regnet med fire sett:

| Sett | Friksjonsvinkel | Attraksjon | Neddykket tyngde γ′ |
|---|---|---|---|
| RIB | 33° | 5 kPa | 8 kN/m³ |
| Fyll, middels | 30° | 0 | 8 kN/m³ |
| Fyll, svak | 28° | 0 | 8 kN/m³ |
| Fyll, svak og lett (mye koks) | 28° | 0 | 5 kN/m³ |

Det er ingen overliggende masse ved siden av fundamentet (p′ = 0), fordi plata fyller hele gropa. Unntaket er kolonnen «lokalt, med plata rundt som last», der plata rundt en søyle virker som last på bruddmekanismen (p′ ≈ 20 kPa, egenvekten av plata).

## Resultat: dimensjonerende bæreevne (kPa)

| Sett | Punktfundament 1,7 m | Vange 2,2 m | Plata, lokalt (B ≈ 8 m) | Plata, lokalt, med plata rundt som last | Hele plata (B ≈ 17 m) |
|---|---|---|---|---|---|
| RIB | 117 | 134 | 335 | 586 | 647 |
| Fyll, middels | 39 | 50 | 182 | 373 | 387 |
| Fyll, svak | 29 | 38 | 138 | 298 | 293 |
| Fyll, svak og lett | 18 | 24 | 86 | 246 | 183 |

**Belastningen fra plata:**

- **Midlere grunntrykk** er 66 kPa i bruddgrense (beregninger § 2). Det er totalt trykk. Med vann over bunnen trekkes poretrykket fra, så 66 kPa er det verste tilfellet (lavvann).
- **Lokale topper under søylene:** plata er 0,70 m tykk og stiv. Regnet som plate på elastisk underlag (karakteristisk lengde 2,2–3,1 m for underlagsmodul 10–40 MN/m³) gir den største søylen (758 kN) en topp på 10–20 kPa. Søylene står 3,5–4 m fra hverandre, så toppene overlapper og jevnes ut. Lokalt trykk under søylene anslås til ca. 80–90 kPa.

**Utnyttelse for plata som såle:**

- **Hele plata:** 66 / 183–647 = 0,10–0,36.
- **Lokalt under den største søylen**, ca. 90 kPa:
  - med plata rundt som last: 90 / 246–586 = 0,15–0,37
  - uten plata rundt som last, svakeste sett: 90 / 86 ≈ 1,0

  Det siste er ikke en realistisk bruddmekanisme, fordi plata rundt alltid ligger der. Det viser likevel at lokale fortykkelser ikke trengs for bæreevnen, men at de største søylene bør kontrolleres sammen med gjennomlokking.

## Leirlaget under sanden

- **Leirlaget:** rapporten fra bryggerekken (K133) har silt med overgang til leire fra ca. kote 0 til −3 (eldre høydesystem), altså ca. 1–4 m under bunn grop. Boringen 31 m unna (K132) har ingen berg ned til −15,7, og lav motstand fra ca. 11 til 15 m under terreng. Leirlaget kan være tykt.
- **Brudd i leira** er ikke dimensjonerende. Plata er 17–19 m bred, men nettolasten er liten.
- **Setning, revidert 2026-12-06** med de opptalte lastene (tallene oppdatert 2026-12-19 med vekten av deleveggene, ca. 1–3 mm mer). Regnet med `scripts/kjeller_setning.py`, med inndata i `beregninger/setning.json` og resultatet i `beregninger/setning_resultat.json`. Det første anslaget (20–70 mm, med netto 15–25 kPa fra før lastene ble telt opp) er erstattet.
  - **Nettolast mot grunnen** er last i drift minus last før ombyggingen minus massene som graves ut. Gjennomsnittlig gravedybde i kjellersonen er 1,36 m, som gir ca. 24,5 kPa med 18 kN/m³. Netto blir ca. **+7,8 kPa** i kjellersonen og **+14,7 kPa** i landkaret med faktisk last. Med tungt gods er det ca. +12,8 og +19,7 kPa, og med Eurokode-last +32,1 og +33,5 kPa (landkaret med plata og kantbjelken mot kanalen, uten kantsonen, og trappegangen med 792 kN, `setning_resultat.json`, lastkjeden kjørt 2026-12-20). Landkaret er revidert 2026-12-10 med plata som forsterker fundamentene mot kanalen (`notat_fundamenter_kanal.md`), ca. +5,1 kPa.
  - **Metode:** spenningsøkning under jevnt belastede rektangler (Boussinesq, Newmarks hjørneformel) for kjellersonen og landkaret, og setning s = Σ Δσ · Δz / M. Fyllet har M = 20 MPa, og leira M = 2, 3,5 eller 5 MPa ned til −15 (−10 og −20 som spenn). Laggrensen grus/leire er −1,5 (−0,5 til −3,0). Bare primærsetning er regnet. Kryp og en eventuell forbelastning fra eldre laster er ikke med. At forbelastningen ikke er med, er på den sikre siden. At kryp ikke er med, er det ikke, og heller ikke kryp under eldre fyll som fortsatt kan pågå. Oppdrift er ikke trukket fra: grunnvannet ligger normalt under underkant plate (+1,00), og bare ved flo over middel høyvann reduserer det lasten under karet.

  | Punkt | Faktisk last | Faktisk last, tungt gods | Eurokode-last (øvre grense) |
  |---|---|---|---|
  | Midt i karet | 18–43 mm | 29–70 mm | 70–170 mm |
  | Karet ved muren | 24–59 mm | 35–86 mm | 73–178 mm |
  | Karet ved Fjordgata | 10–25 mm | 17–41 mm | 42–102 mm |
  | Karet ved langveggen mot nabobygget | 11–26 mm | 18–42 mm | 43–103 mm |
  | Under nabobygget, 3 m utenfor langveggen | 5–13 mm | 8–21 mm | 20–49 mm |
  | Midt i landkaret | 29–70 mm | 39–95 mm | 69–167 mm |
  | Landkaret ved kanalen | 19–46 mm | 26–62 mm | 45–107 mm |

  Tabellen gjelder plata i landkaret med kantbjelken mot kanalen (ca. 1 210 kN, uten kantsonen) og trappegangen med 792 kN (hele trapperommet fra v 24,12. Tallet beholdes bevisst: kassen er 682 kN og stripen ca. 110 kN som en del av karet, så summen er den samme, og det skal ikke rettes til 682), smurt ut over landkaret (lastkjeden kjørt 2026-12-20). Kantsonen fra 2026-12-19 er fjernet, og pelene ved kanalkanten er ikke med i setningen. Den lokale setningen under trappegangen står i `notat_heis.md`.

  Spennet i tabellen er M 2–5 MPa, med laggrensen på −1,5 og leira ned til −15. Med alle variantene av laggrensen og hvor dypt leira går, er spennet med faktisk last 11–57 mm midt i karet og 18–89 mm midt i landkaret (`setning_resultat.json`).

  - **Vurdering (revidert 2026-12-10 med plata i landkaret):** med faktisk last blir setningen ca. 2–4 cm midt i karet, ca. 2,5–6 cm ved muren og ca. 3–7 cm midt i landkaret (revidert 2026-12-19 med trappegangen), og ca. 1–2,5 cm ved kantene mot Fjordgata og nabobyggene. **Differansesetningen** i karet er ca. 1–3,5 cm over 8–9 m fra muren til kantene. Mot nabobyggene er den ca. 1–1,5 cm over de nærmeste 3 m. Det tåler en armert plate. Overgangen mellom kar og murer og langveggene mot naboene må likevel tåle at karet setter seg mer enn murene. Nabobyggene får et lite slep (ca. 0,5–1 cm).
  - **Eurokode-lasten** gir 7–17 cm midt i karet. Den er et dimensjoneringsgrunnlag og ikke den lasten grunnen faktisk får over tid (`beregninger.md` § 11). Den viser likevel at setningen er følsom for hvor mye som lagres. En vektgrense i driften holder setningen nede.
  - **Helning:** karet setter seg mer mot muren (24–59 mm) enn mot Fjordgata (10–25 mm). Det gir en helning mot kanalen på ca. 1:450 til 1:1 200 over ca. 19 m, som er uten betydning for et lager. Overgangen ved muren må tåle det. Landkaret setter seg mer enn karet (29–70 mm midt i landkaret), så muren mellom dem får en liten skjevhet mot kanalen.
  - **Følsomhet:** nettolasten i kjellersonen er en differanse mellom store tall (41,2 − 8,9 − 24,5 kPa). Med tyngden av massene som graves ut på 17–19 kN/m³ blir den 6,4–9,2 kPa (`setning_resultat.json`, `utgravd_kPa`), og setningen endres tilsvarende, ca. ±20 %. Er leira normalkonsolidert og bløt (M ca. 1 MPa), blir setningen midt i karet 60–106 mm med faktisk last, med laggrensen på −1,5 og leira ned til −10 til −20. Med alle variantene av laggrensen er den 49–113 mm (revidert 2026-12-20 med kantsonen fjernet, før 60–107 og 49–114 mm. Revidert 2026-12-19 med trappegangen rettet til 792 kN, før 61–109 og 50–116 mm. Revidert 2026-12-19 med kantsonen og kantbjelken i landkaret, før 60–107 og 49–115 mm. Revidert 2026-12-19 med vekten av deleveggene fra `delevegger_resultat.json`, før 59–105 og 48–112 mm. Revidert 2026-12-11. Før plata i landkaret var tallene 58–100 og 47–107 mm, og forutsetningene sto ikke her).
  - **Usikkerheten er leira:** stivheten, tykkelsen og om den er forbelastet. Trykksonderingen og eventuelt et ødometerforsøk avgjør. Er leira forbelastet av eldre lagerlast (pakkhus, trolig kull), blir setningen vesentlig mindre.
- **Kvikkleire** er ikke vurdert i NADAG for de nærmeste borehullene. NGU har «stor» mulighet for marin leire. Nettolasten er liten og terrenget flatt, så stabiliteten er neppe et problem for selve plata. Graving i tidevann nær kanalen bør likevel vurderes geoteknisk. Prosjektet gjør det selv (S48), og om leira er sprø eller kvikk, svarer prøvene fra sonderingen på (`notat_sporsmal_geoteknikk.md`).

## Svar på spørsmålet

- **Bæreevnen for plata som såle er 180–650 kPa for hele plata,** og minst ca. 250 kPa lokalt under søylene med plata rundt som last. 80 kPa er svært konservativt for plata, og bæreevnen er ikke dimensjonerende.
- **For punktfundamenter og vange** på +0,85 er bæreevnen derimot bare 18–50 kPa i fyllmasse uten attraksjon. Med RIBs parametre er den 117–134 kPa. ISY-løsningen med punktfundamenter, og vange, er derfor svært følsom for hva fyllet er. Det styrker valget av plate som såle.
- **Det som kan bli dimensjonerende, er setning i leirlaget:** ca. 2–6 cm i karet og 3–7 cm i landkaret med faktisk last, og 1–2,5 cm ved kantene (revidert 2026-12-06, 2026-12-10 og 2026-12-19, se over). Under trappegangen mot nordøst setter den lette kassen seg 3–10 cm (`notat_heis.md`). Det krever kunnskap om leira som ingen kilde gir.

**Anbefaling:**

- AN28 erstattes: plata som såle kan regnes med minst 150 kPa dimensjonerende bæreevne (AN72), som dekker det svakeste realistiske settet.
- Én totalsondering med trykksondering (CPTU) i kjelleren ville gi leiras tykkelse og stivhet, og om det er kvikkleire. Det er en liten undersøkelse sammenlignet med usikkerheten den fjerner. Det hører sammen med spørsmålet om ansvarsrett og kontrollkrav for geoteknikken.

**Kontrolleres av:** RIB (bæreevnen). Leirlaget og setningene regner prosjektet på nytt med data fra trykksonderingen og ødometerforsøk (S48, `notat_sporsmal_geoteknikk.md`).
