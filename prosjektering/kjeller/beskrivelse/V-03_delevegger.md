# V-03 Delevegger

Del av felles grunnlag for kjelleren, versjon 3 (2026-12-03, funksjonen avklart 2026-12-19). Kilde-ID-ene (K…) står i `../kilder.md`, antakelsene (AN…) i `../antakelser.md`, beregningene i `../beregninger/beregninger.md` og mengdene i `../mengder.md`. Gulvet er +1,70 (E-25). **B** er plate 0,70 m som såle (anbefalt), og **A** er ISY-løsningen (prosjekteringslederen) med plate 0,45 m og punktfundamenter. Valget av fundamentering er ikke tatt (B1). Koter i NN2000.

## Omfang

Delevegger av betong inne i kjelleren (ISY 05.9) og delevegg i lengderetningen (ISY 05.17).

## Løsning og krav

- **Omfang etter E-16:** 52,6 m vegg à 2,80 m høyde, til sammen 147 m² (147,4), 37 m³, tosidig forskaling. Med er:
  - endeveggene på lagerblokkene
  - den langsgående veggen i akse C («delevegg lengderetning», ISY 05.17)
  - veggen i akse B
  - tverrveggene ved gang, trapp, heis og teknisk rom mot Fjordgata, også veggen mellom heis og trapp (lagt til 2026-12-19)
  - sjakten i E–G

  Lagercellene er lettvegger og er ikke med (AN53). Se `../mengder.md`.
- **Funksjon** (`../notat_fundamentering.md`, avsnittet «Deleveggene: bærende, avstivende eller ballast?»):
  - **Veggene rundt heisen** (9,1 m, 25,5 m²) i akse B og C og på v ≈ 9,6 og 12,1 er **bærende**. Heissjakta i betong fra 1. etasje og opp står på dem (AN77). De er betong uansett.
  - **De andre veggene** (43,5 m, 121,9 m², 762 kN) bærer ikke dekket og avstiver ikke ytterveggene. Søylene fører lasten ned i plata, og ytterveggene holder uten dem. En del av vekten trengs mot glidning av karet ved stormflo. Marginen i glidningen er ca. 404 kN, så ca. 358 kN av de 762 kN må stå. Veggene er **permanent ballast**. De er skravert på K-100 og føres i FDV med teksten «Permanent ballast mot glidning av karet. Skal ikke rives, åpnes vesentlig eller byttes til lettere vegg uten ny beregning av glidningen.»
- **Valg (2026-12-20, S45):** alle deleveggene er i betong, med vektveggene som permanent ballast. Ballastveggene krever ingen endring i resten av planen.
- **Opsjon:** endeveggene på lagerblokkene (44 m², 276 kN) kan bli lettvegger. Det er da ca. 128 kN margin igjen. Opsjonen forutsetter at de andre vektveggene står som ballast. Den faller bort hvis ψ0 = 1,0.
- **Hovedalternativet** er en plate som støpes 5 cm tykkere oppover, i ett med plata. Da blir gulvet +1,75, og plata får ca. 17 m³ betong mer. Til gjengjeld kan veggtypen velges fritt. Alternativet flytter gulvet, heisen, dørene og fugen mot trapperommet, og det tar ca. 5 cm takhøyde.
- Alternativene, konsekvensene og begrunnelsen står i `../notat_fundamentering.md`, avsnittet «Alternativer og valg».
- **Mot dekket:** veggene trenger ikke kiles mot dekket for bæring, unntatt heissjakta, som går videre opp. Om fugen mot dekket må være tett av hensyn til brann, avgjør brannrådgiveren. Kildene i grunnlaget sier ingenting om det.
- **Søylene i akse C** står i veggen etter IFC og oppmålingen. De støpes inn i veggen, eller veggen brytes rundt dem. Avgjøres når søyleposisjonene er målt.
- **Betong:** samme resept som plata, B45 MF40 Cl 0,10, i stedet for C25/30 XC1 (05.9) og Cl 1,0 (05.17). Én resept forenkler leveransen og fjerner motstriden i B5 (beregninger § 6).
- **Tykkelse:** 250 mm (ISY). E-16 tegner 200 mm.
- **«Langvegger mot nord og sør»** i ISY 05.9 er feil. Langveggene vender mot øst og vest (S11, A7).

## Endringer mot ISY

147 m² mot ca. 126 m² (05.9 + 05.17). Mengden er lest av E-16 i stedet for anslått.

## Åpne punkter

- Lagercellene i E-16 dekker hele kjelleren uten hensyn til søylene i rekke C, D og E (K-102). Det løses når søyleposisjonene er målt. Det endrer ikke deleveggene, fordi plata bærer søylene.
- Brannkrav til deleveggene og fugen mot dekket: brannrådgiveren.
- B5.
