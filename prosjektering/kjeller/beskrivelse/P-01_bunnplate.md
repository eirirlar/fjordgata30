# P-01 Bunnplate med XPS og tenner

Del av felles grunnlag for kjelleren, versjon 3 (2026-12-03, revidert etter review og S28). Kilde-ID-ene (K…) står i `../kilder.md`, antakelsene (AN…) i `../antakelser.md`, beregningene i `../beregninger/beregninger.md` og mengdene i `../mengder.md`. Gulvet er +1,70 (E-25). **B** er plate 0,70 m som såle (anbefalt), og **A** er ISY-løsningen (prosjekteringslederen) med plate 0,45 m og punktfundamenter. Valget av fundamentering er ikke tatt (B1). Koter i NN2000.

## Omfang

Vanntett bunnplate som også er såle for søylene. Den støpes som én helhetlig plate (347 m², med utvidelsen i E–G).

## Løsning og krav

- **Oppbygging** (fra toppen):
  - plate 0,70 m (B) eller 0,45 m (A)
  - ingen radon- og fuktsperre under plata i B. Den ville vært et glidesjikt (`notat_glidning.md`). Det søkes dispensasjon (B14). Får prosjektet ikke dispensasjon, må sperren ligge over plata, og det avgjøres med RIB og arkitekten.
  - XPS 500, 50 mm (AN49, `notat_xps.md`). **Uten PE-folie:** plata støpes rett på XPS-en, og skjøtene tapes eller lages med falsede kanter. Ballasteres eller festes i gropa. De tverrgående tennene mot glidning går gjennom XPS-en (`notat_glidning.md`).
  - renseskikt av betong 0,10 m (AN44)
- **Tenner mot glidning (B):** ti tverrgående tenner under plata, parallelt med Fjordgata, fra v ca. 1,94 til v 18,00 med ca. 1,79 m senteravstand. Den første nøkkelen er understøpingen av sydveggen, ført til bunnen av tennene (G-02, K-305), og den siste tanna ligger ca. 1,2 m fra tverrmuren, så grøfta ikke går under foten. Der tennene møter langveggene, understøpes veggene lokalt til bunnen av tennene først (G-02, B15). Tennene er rektangulære, 0,5 m brede med loddrette sider, **bunn 0,75 m under bunn grop (+0,10)** (revidert 2026-12-20, før +0,35). De er 0,9 m høye fra underkant plata, og støpt rett mot jorda (tann A, `notat_glidning.md`, avsnittene «Tannform» og «Tennene ved veggene»). Grøftene graves og støpes ved lavvann i tørr masse: +0,10 er tørt 52–72 % av tiden med 0,2 m margin. Langs sydveggen fylles grøftene med betong i samme tidevannsvindu som de graves, og plata støpes etterpå (G-02). Står grøfta ikke, brukes alternativ B: sagtann med bunn 0,3 m, loddrett side mot kanalen og 1:1 mot Fjordgata, støpt sammen med plata. Trafikklasten er fastsatt 2026-12-20 (`notat_glidning.md`, avsnittet «Trafikklasten fra Fjordgata»). Er ψ0 i NS-EN 1990 NA 1,0, gjelder sju tenner på 1,0 m, til ca. −0,15. Tennene graves og støpes i nipp, som plata.

  Kilder: ISY 05.14, 05.19 og 03.10.
- **Betong:** B45 M40 Cl 0,10 MF40, toleranse PB (ISY 05.14). Eksponeringsklasse XS3, og lavvarmebetong for den tykke plata (beregninger § 6).
- **Armering:** ca. 200 kg/m³ for å begrense riss (AN40). Nominell overdekning ca. 60 mm (AN50). RIB dimensjonerer.
- **Tetthet:** tetthetsklasse 1 og rissvidde ca. 0,2 mm (AN37). For tørre lagerceller og teknisk rom vurderes tetthetsklasse 2, eller en membran over plata. En utvendig membran under plata kan ikke brukes, fordi den ville vært et glidesjikt (B12).
- **Helhetlig plate:** ingen dilatasjonsfuger (beslutningsloggen 22.10.2026).
- **Oppdrift:**
  - I byggefasen sikres karet med flomåpninger på ca. +2,30 (G-02, AN48).
  - Ferdig tilstand er OK med 5 etasjer over og karet koblet til søylene (utnyttelse 0,85 ved +3,20).
  - Tas 3.–5. etasje ned, blir det marginalt (beregninger § 1).
- **Støp:** én etappe på ca. 243 m³ (B), 10–12 t med to pumper (AN31), i en nippperiode. Tennene, XPS og armering legges i samme nippperiode, og XPS-en festes eller ballasteres så den ikke flyter opp hvis gropa fylles. Vannet skal ikke komme over overkant plate mens betongen er fersk, og ved stormflovarsel utsettes støpen (beregninger § 3).
- **Overflate:** stålglatting og syrevask (ISY 05.20 og 05.25), 347 m².
- **Radonsperre:** ikke under plata, fordi den ville vært et glidesjikt. Det søkes dispensasjon fra kravet (B14, statusmøte 22.10). Får prosjektet ikke dispensasjon, legges sperren over plata.
- **Heisgrube:**
  - Lav grube på 0,5 m i B, som er den dypeste delen (+0,35). Den står under vann ca. 30 % av tiden.
  - Den støpes for seg i fjæra eller med tett kassett, og kobles til plata med fugeprofil og injeksjonsslange (AN10).
- **Lensing** i byggefasen skjer fra pumpekummen (K-101), som senere blir permanent.
- **Søylene** står på plata med fotplate, eller støpes inn med dybler hvis de går dypere (K-301). All søylelast skal inn i plata (AN45, AN46, `notat_soyler_dybde.md`). Dype søyler kappes over det gamle fundamentet, og fundamentet rives under renseskiktet.
- **Gjennomlokking og bøyning:** utnyttelse 0,36–0,41 uten skjærarmering, og bøyningen dekkes av rissarmeringen. Ingen lokale fortykkelser (`notat_fundamentering.md`). Rissvidden med tvang dimensjoneres av RIB.
- **Kanten mot muren** støpes mot den tapte bakforskalingen med XPS fra renseskiktet, så betongen ikke renner inn i tørrmuren (K-300).

## Endringer mot ISY

- Volum 243 m³ (B) eller 156 m³ (A) mot 115 m³ (05.14), fordi plata er 347 m², og 0,70 m i B.
- Plata er såle (F-01).
- Drenslag og sand er erstattet av renseskikt.

## Åpne punkter

- Fundamentløsningen er samlet 2026-12-06 (`notat_fundamentering.md`, avsnitt 4). Tennene og bortfallet av radon- og fuktsperren under plata er ført inn her. Tegningene (K-101, K-200, K-201, K-300 og K-301) er ikke rettet ennå. Det gjøres sammen med tegningene. Venter på prosjekteringslederen og byggherren (B1).

B11, B12, B14, D11 (heistypen) og AN49.
