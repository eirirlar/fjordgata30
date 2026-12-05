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
- **Nettolast mot leira:** vedvarende last (egenvekt pluss 0,8 × nyttelasten for lager) gir ca. 45 kPa under plata. Gravingen fjernet ca. 21 kPa (snitt 1,3 m fyll), og bygget sto der allerede med egenvekten (ca. 7 kPa fordelt). Økningen ned mot leira blir ca. 15–25 kPa, nesten uten spredning fordi plata er så bred.
- **Setning:** med 5–10 m leire med stivhetsmodul 2–5 MPa blir setningen grovt anslått **20–70 mm**, og den kan komme over flere år. Murene og nabobyggene står på egne fundamenter og setter seg ikke på samme måte. Overgangen mellom kar og murer må tåle forskjellen.
- **Kvikkleire** er ikke vurdert i NADAG for de nærmeste borehullene. NGU har «stor» mulighet for marin leire. Nettolasten er liten og terrenget flatt, så stabiliteten er neppe et problem for selve plata. Graving i tidevann nær kanalen bør likevel vurderes av en geotekniker.

## Svar på spørsmålet

- **Bæreevnen for plata som såle er 180–650 kPa for hele plata,** og minst ca. 250 kPa lokalt under søylene med plata rundt som last. 80 kPa er svært konservativt for plata, og bæreevnen er ikke dimensjonerende.
- **For punktfundamenter og vange** på +0,85 er bæreevnen derimot bare 18–50 kPa i fyllmasse uten attraksjon. Med RIBs parametre er den 117–134 kPa. ISY-løsningen med punktfundamenter, og vange, er derfor svært følsom for hva fyllet er. Det styrker valget av plate som såle.
- **Det som kan bli dimensjonerende, er setning i leirlaget**, grovt 20–70 mm over tid. Det krever kunnskap om leira som ingen kilde gir.

**Anbefaling:**

- AN28 erstattes: plata som såle kan regnes med minst 150 kPa dimensjonerende bæreevne (AN72), som dekker det svakeste realistiske settet.
- Én totalsondering med trykksondering (CPTU) i kjelleren ville gi leiras tykkelse og stivhet, og om det er kvikkleire. Det er en liten undersøkelse sammenlignet med usikkerheten den fjerner. Det hører sammen med spørsmålet om geotekniker og kontrollkrav.

**Kontrolleres av:** RIB (bæreevnen) og geotekniker (leirlaget og setningene).
