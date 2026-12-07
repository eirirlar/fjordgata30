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
- **Setning, revidert 2026-12-06** med de opptalte lastene. Regnet med `scripts/kjeller_setning.py`, med inndata i `beregninger/setning.json` og resultatet i `beregninger/setning_resultat.json`. Det første anslaget (20–70 mm, med netto 15–25 kPa fra før lastene ble telt opp) er erstattet.
  - **Nettolast mot grunnen** er last i drift minus last før ombyggingen minus massene som graves ut. Gjennomsnittlig gravedybde i kjellersonen er 1,36 m, som gir ca. 24,5 kPa med 18 kN/m³. Netto blir ca. **+7,6 kPa** i kjellersonen og **+10,9 kPa** i landkaret med faktisk last. Med tungt gods er det ca. +12,6 og +15,9 kPa, og med Eurokode-last +31,9 og +29,7 kPa.
  - **Metode:** spenningsøkning under jevnt belastede rektangler (Boussinesq, Newmarks hjørneformel) for kjellersonen og landkaret, og setning s = Σ Δσ · Δz / M. Fyllet har M = 20 MPa, og leira M = 2, 3,5 eller 5 MPa ned til −15 (−10 og −20 som spenn). Laggrensen grus/leire er −1,5 (−0,5 til −3,0). Bare primærsetning er regnet. Kryp og en eventuell forbelastning fra eldre laster er ikke med. At forbelastningen ikke er med, er på den sikre siden. At kryp ikke er med, er det ikke, og heller ikke kryp under eldre fyll som fortsatt kan pågå. Oppdrift er ikke trukket fra: grunnvannet ligger normalt under underkant plate (+1,00), og bare ved flo over middel høyvann reduserer det lasten under karet.

  | Punkt | Faktisk last | Faktisk last, tungt gods | Eurokode-last (øvre grense) |
  |---|---|---|---|
  | Midt i karet | 17–41 mm | 28–68 mm | 69–168 mm |
  | Karet ved muren | 20–49 mm | 31–76 mm | 69–168 mm |
  | Karet ved Fjordgata | 10–24 mm | 17–40 mm | 42–101 mm |
  | Karet ved langveggen mot nabobygget | 10–25 mm | 17–41 mm | 42–101 mm |
  | Under nabobygget, 3 m utenfor langveggen | 5–12 mm | 8–20 mm | 19–48 mm |
  | Midt i landkaret | 22–53 mm | 32–78 mm | 62–150 mm |
  | Landkaret ved kanalen | 14–34 mm | 21–50 mm | 40–95 mm |

  Spennet i tabellen er M 2–5 MPa, med laggrensen på −1,5 og leira ned til −15. Med alle variantene av laggrensen og hvor dypt leira går, er spennet med faktisk last 11–54 mm midt i karet (`setning_resultat.json`).

  - **Vurdering:** med faktisk last blir setningen ca. 2–5 cm midt i karet og under landkaret, og ca. 1–2,5 cm ved kantene. **Differansesetningen** er ca. 1–2,5 cm over 8–9 m fra midten til kanten. Mot nabobyggene er den ca. 1–1,5 cm over de nærmeste 3 m. Det tåler en armert plate. Overgangen mellom kar og murer og langveggene mot naboene må likevel tåle at karet setter seg mer enn murene. Nabobyggene får et lite slep (ca. 0,5–1 cm).
  - **Eurokode-lasten** gir 7–17 cm midt i karet. Den er et dimensjoneringsgrunnlag og ikke den lasten grunnen faktisk får over tid (`beregninger.md` § 11). Den viser likevel at setningen er følsom for hvor mye som lagres. En vektgrense i driften holder setningen nede.
  - **Helning:** karet setter seg mer mot muren (20–49 mm) enn mot Fjordgata (10–24 mm). Det gir en helning mot kanalen på ca. 1:700 til 1:1 800, som er uten betydning for et lager. Overgangen ved muren må tåle det.
  - **Følsomhet:** nettolasten i kjellersonen er en differanse mellom store tall (41,0 − 8,9 − 24,5 kPa). Med tyngden av massene som graves ut på 17–19 kN/m³ blir den 6,2–9,0 kPa (`setning_resultat.json`, `utgravd_kPa`), og setningen endres tilsvarende, ca. ±20 %. Er leira normalkonsolidert og bløt (M ca. 1 MPa), blir setningen midt i karet 58–100 mm med faktisk last.
  - **Usikkerheten er leira:** stivheten, tykkelsen og om den er forbelastet. Trykksonderingen og eventuelt et ødometerforsøk avgjør. Er leira forbelastet av eldre lagerlast (pakkhus, trolig kull), blir setningen vesentlig mindre.
- **Kvikkleire** er ikke vurdert i NADAG for de nærmeste borehullene. NGU har «stor» mulighet for marin leire. Nettolasten er liten og terrenget flatt, så stabiliteten er neppe et problem for selve plata. Graving i tidevann nær kanalen bør likevel vurderes av en geotekniker.

## Svar på spørsmålet

- **Bæreevnen for plata som såle er 180–650 kPa for hele plata,** og minst ca. 250 kPa lokalt under søylene med plata rundt som last. 80 kPa er svært konservativt for plata, og bæreevnen er ikke dimensjonerende.
- **For punktfundamenter og vange** på +0,85 er bæreevnen derimot bare 18–50 kPa i fyllmasse uten attraksjon. Med RIBs parametre er den 117–134 kPa. ISY-løsningen med punktfundamenter, og vange, er derfor svært følsom for hva fyllet er. Det styrker valget av plate som såle.
- **Det som kan bli dimensjonerende, er setning i leirlaget:** ca. 2–5 cm midt i karet med faktisk last, og 1–2,5 cm ved kantene (revidert 2026-12-06, se over). Det krever kunnskap om leira som ingen kilde gir.

**Anbefaling:**

- AN28 erstattes: plata som såle kan regnes med minst 150 kPa dimensjonerende bæreevne (AN72), som dekker det svakeste realistiske settet.
- Én totalsondering med trykksondering (CPTU) i kjelleren ville gi leiras tykkelse og stivhet, og om det er kvikkleire. Det er en liten undersøkelse sammenlignet med usikkerheten den fjerner. Det hører sammen med spørsmålet om geotekniker og kontrollkrav.

**Kontrolleres av:** RIB (bæreevnen) og geotekniker (leirlaget og setningene).
