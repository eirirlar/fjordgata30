# Rettinger i ISY-beskrivelsen for kjelleren

Liste 2026-12-20 til den som fører ISY-beskrivelsen. Den sendes ikke nå. ISY-beskrivelsen 19.10.2026 fra HRP (`bakgrunn/kjeller/2026-10-19_fg30_beskrivelse_kjeller.md`, K01) er bare referanse og endres ikke i repoet. Felles grunnlag i denne mappa er fasiten (A7, B8, B1).

**Slik leses listen:**

- **Står i ISY** er sitert eller gjengitt fra posten. **Skal stå** er det gjeldende grunnlaget. Mengdene står i `mengder.md`, og tallene her er hentet derfra. Endres en mengde, gjelder `mengder.md`.
- **B** (plate 0,70 m som såle) gjelder. Punktfundamentene i ISY faller bort (B1, lukket 2026-12-10, beslutningene 2026-12-06 og 2026-12-09 i loggen i `avklaringer.md`).
- **Status:** *besluttet* (beslutningsloggen eller byggherrens svar), *beregnet* (notat eller beregning i grunnlaget) eller **under revisjon 2026-12-20**. Den siste betyr at stabiliteten, pelene ved kanalkanten, trapperommet eller heisgruben regnes om i dag, og at tallet kan endre seg. Sjekk kilden før posten føres.
- Kilder: `beskrivelse/<post>.md`, `mengder.md`, notatene og registrene i denne mappa.

## Kapittel 00 – Generell del

| Nr. | Post | Står i ISY | Skal stå | Kilde | Status |
|---|---|---|---|---|---|
| 1 | 00 A1 | HRPs maltekst: «Dette er å betrakte som alternative forslag til tekst samt ulike sideoppsett .... bearbeid derfor selv innholdet og fjern det du ikke trenger!», og innledningen står to ganger | Arbeidsnotatet strykes, og innledningen står én gang | K01 (status i PDF-en: utkast) | besluttet (B8) |
| 2 | 00 Innledning | «NS3420 ... utgave 4 versjon xxxx» | Gjeldende versjon av NS 3420 oppgis | K01 | besluttet (B8) |
| 3 | Hele beskrivelsen | Ingen omtale av at kjelleren er et vanntett kar i tidevannssonen, med støp i nippperioder | Kort orientering: vanntett kar innenfor natursteinsmuren, gulv +1,70 (NN2000), støp i nipp, arbeid etter tidevann | `README.md`, `beskrivelse/A-01_rigg_og_drift.md`, beregninger § 3 | beregnet |

## Kapittel 01 – Rigg og drift (mangler i ISY)

| Nr. | Post | Står i ISY | Skal stå | Kilde | Status |
|---|---|---|---|---|---|
| 4 | Nytt kapittel 01 | Kapittelet mangler | Kapittel 01 med postene i A-01: arbeidsvarsling og gategrunn, åpning i dekke eller fasade (1–2 stk), transport av masser fra kjelleren, stasjonær betongpumpe (to ved plata), billass, lensing med sedimentering og påslipp, vintertiltak, kontroll (uavhengig kontroll, tetthetskontroll av karet) og setnings- og vibrasjonsmåling hos naboene (8 punkter) | `beskrivelse/A-01_rigg_og_drift.md`, `mengder.md` A-01 | besluttet (B8) |

## Kapittel 03 – Grunnarbeider

| Nr. | Post | Står i ISY | Skal stå | Kilde | Status |
|---|---|---|---|---|---|
| 5 | 03.1 Graving | 130 m³ fast | 447 m³ fast til bunn grop +0,85, fra terreng før høsten 2026. Ca. 200 m³ av dette er gravd ut og ligger i dunge i kjelleren (AN22), og må flyttes og kjøres bort | `mengder.md` G-01, `notat_gravedybde_koter.md` | beregnet |
| 6 | Ny post etter 03.1: grøfter for tenner mot glidning | Mangler | 64 m³ fast, ti grøfter 0,5 m brede til +0,10, graves og støpes i samme tidevannsvindu ved lavvann | `mengder.md` G-01, `notat_glidning.md` | **under revisjon 2026-12-20** |
| 7 | Ny post etter 03.1: heisgrube | Mangler | 3 m³ fast (lav grube 0,5 m) | `mengder.md` G-01, `notat_heis.md` | **under revisjon 2026-12-20** |
| 8 | 03.2 Opplasting | 130 m³ | Hele massen innenfor muren, også dungen: 514 m³ fast (447 + 64 + 3), ca. 642 m³ løs (× 1,25, AN17) | `mengder.md` G-01 | beregnet (tennene under revisjon) |
| 9 | 03.3 Graving under vann | 10 m³ | 22 m³ fast: kantbjelken 8,7 og plastringen 13,1 | `mengder.md` G-01 og F-02, `notat_fundamenter_kanal.md` | **under revisjon 2026-12-20** |
| 10 | 03.4 Transport innenfor anleggsområdet | 10 m³ | 22 m³ fast, som 03.3 | `mengder.md` F-02 | **under revisjon 2026-12-20** |
| 11 | 03.5 Transport ut | 140 m³ fast | 536 m³ fast (hele graveomfanget, dungen også), ca. 670 m³ løs | `mengder.md` G-01 (sum graveomfang). Raden for transport i `mengder.md` har 644 m³ løs fra før tennene ble 0,75 m dype, og rettes | beregnet |
| 12 | 03.6 Avgift for rene masser | 200 tonn | 965–1 072 tonn (536 m³ × 1,8–2,0 t/m³, AN17) | Som 11. `mengder.md` har 930–1 030 fra før tennene ble 0,75 m dype | beregnet |
| 13 | Ny post: miljøprøver av masser | Mangler | 6 stk | `mengder.md` G-01, S22, AN38 | besluttet (S22) |
| 14 | Ny post: prøvesjakt | Mangler | 1 stk, ca. 0,5 × 0,5 m | `mengder.md` G-01, F5 | besluttet (statusmøte 14) |
| 15 | 03.7 Drenslag | 30 m², inntil 200 mm | Utgår. Erstattes av renseskikt av betong 0,10 m, 35 m³ (347,4 m²) | `beskrivelse/G-01_graving_og_masser.md`, `beskrivelse/P-01_bunnplate.md`, AN44 | beregnet |
| 16 | 03.8 Forsterkningslag | 15 m², sand og grus | Utgår (som 15) | Som 15 | beregnet |
| 17 | Ny post: utstøping under plata i E–G | Mangler | Ca. 5 m³ der terrenget ligger under bunn grop | `mengder.md` G-01 | beregnet |
| 18 | 03.9 Tilbakefylling | 10 m³, med betegnelsen «Lengde» | 10 m³, betegnelsen rettes til volum | `mengder.md` G-01 | besluttet (B8) |
| 19 | 03.10 XPS under gulv | 350 m², 50 mm, «Krav til fysiske egenskaper: Valgfritt» | 262 m², XPS 500, 50 mm, uten PE-folie, skjøtene tapet eller falset, ballastert eller festet i gropa. Tennene går gjennom XPS-en og er ikke isolert | `mengder.md` P-01, `notat_xps.md`, AN49 | besluttet (loggen 2026-12-06). Arealet følger tennene, som er under revisjon |

## Kapittel 05 – Betongarbeider

| Nr. | Post | Står i ISY | Skal stå | Kilde | Status |
|---|---|---|---|---|---|
| 20 | 05.1 Forskaling av fundament | 25, med enheten «stk» for areal. 200 × 200 × 40 cm | Utgår. Plata er såle | `beskrivelse/F-01_soylefundamenter.md` | besluttet (B1) |
| 21 | 05.2 Forskaling mot mur | 110 m², «Antatt gjennomsnitt 30cm», ca. 1,7 m fra underkant plate | 113 m² ensidig: 65 mot muren og 48 mot jord ved sydveggen, regnet fra overkant plate fordi plata har egen kantforskaling. Vegg 300 mm. Sydveggen er ensidig i full høyde | `mengder.md` V-01, `beskrivelse/V-01_yttervegg_mot_natursteinsmur.md` | beregnet |
| 22 | 05.3 Forskaling yttervegger | 95 m² | 114 m² vegg (87 over muren og 27 rundt utvidelsen i E–G), tosidig. Måles posten som forskalingsflate, er det ca. 227 m². Vanntette forskalingsstag, 114 m² vegg | `mengder.md` V-02, `beskrivelse/V-02_yttervegg_over_muren.md` | beregnet |
| 23 | 05.4 Steng | 65 m | 54 m (11,6 + 42,5) mot toppen av muren | `mengder.md` V-01 | beregnet |
| 24 | 05.5 | Posten finnes ikke. Nummereringen går fra 05.4 til 05.6 | Nummereringen rettes | K01 | besluttet (B8) |
| 25 | 05.6 Svelleprofil | 65 m, overgangen dekke/vegg | 292 m i alle støpeskjøter: plate/vegg 81, vertikale skjøter 28, heisgruben 10, skjøtene ved bermene ca. 122 og skjøtene mellom feltene i plata ca. 51 | `mengder.md` T-01, `beskrivelse/T-01_fuger_og_gjennomforinger.md` | beregnet (skjøtene ved bermene følger understøpingen, som er under revisjon) |
| 26 | 05.7 Fugeblikk | 65 m | 292 m, som 25 | Som 25 | Som 25 |
| 27 | Ny post etter 05.7: injeksjonsslange | Mangler | 292 m i alle støpeskjøter | `mengder.md` T-01, AN37 | beregnet |
| 28 | 05.8 Søylegjennomføringer | 25 stk. «fundament som ligger under nytt 450mm dekkestøp», «Lokalisering: Ikke relevant» | 25 stk. Plata er 700 mm, og søylene står på plata med fotplate eller støpes inn med dybler (K-301). Den innerste raden er stål og trenger tetning for stålprofil | `beskrivelse/T-01_fuger_og_gjennomforinger.md`, `beskrivelse/F-01_soylefundamenter.md` | besluttet (loggen 2026-12-06) |
| 29 | Ny post: rørgjennomføringer | Mangler | 4 stk gjennom sydveggen over +3,20, uten trykktette mansjetter (avløp, vann, sprinkler, fjernvarme). Føres vann og sprinkler inn der de ligger i dag (ca. +1,3), trengs 2 trykktette med fast flens. `mengder.md` T-01 har 5 med el-inntaket, mens T-01 sier at el ikke går gjennom karet | `beskrivelse/T-01_fuger_og_gjennomforinger.md`, `notat_foringer.md` | beregnet |
| 30 | 05.9 Forskaling delevegger | 90 m², C25/30, XC1. «Gjelder langvegger mot nord og sør.» | 147 m² vegg, 250 mm, tosidig (ca. 295 m² forskalingsflate). Setningen om nord og sør strykes: posten gjelder deleveggene i E-16 (52,6 m). Langveggene i kjelleren vender mot øst og vest. Betong som plata (B45 MF40 Cl 0,10, XS3). Veggene rundt heisen bærer heissjakta, og de andre er permanent ballast mot glidning. Endeveggene på lagerblokkene (44 m²) er en opsjon som lettvegg | `mengder.md` V-03, `notat_fundamentering.md` («Deleveggene»), beregninger § 6, loggen 2026-12-03 (orientering) | himmelretning og betong besluttet (A7, B5). Ballasten **under revisjon 2026-12-20** |
| 31 | 05.10 Armering plate | 17 250 kg | 48 600 kg (243 m³ × 200 kg/m³, AN40). RIB dimensjonerer | `mengder.md` P-01 | beregnet |
| 32 | 05.11 Armering fundamenter | 6 000 kg | Utgår | `beskrivelse/F-01_soylefundamenter.md` | besluttet (B1) |
| 33 | Ny post etter 05.11: armering i tennene | Mangler | 12 200 kg | `mengder.md` P-01 | **under revisjon 2026-12-20** |
| 34 | 05.12 Armering delevegg | «Masse m2 90,00» | Ca. 7 400 kg (37 m³ × 200 kg/m³). Enheten er kg | `mengder.md` V-03 | beregnet. Enheten besluttet (B8) |
| 35 | 05.13 Armering yttervegger | «Masse m2 205,00» | 12 600 kg ((34 + 29) m³ × 200 kg/m³). Enheten er kg | `mengder.md` V-02 | beregnet. Enheten besluttet (B8) |
| 36 | 05.14 Bunnplate | 115 m³, «armert betongplate 450mm tykkelse. Se vedlegg xx skisse fra RiB» | 243 m³, 700 mm, 347 m², som også er såle. B45 MF40 Cl 0,10, XS3, lavvarmebetong. Tetthetsklasse 1, rissvidde ca. 0,2 mm. Ingen dilatasjonsfuger. Én støp i nippperiode. Henvisningen til «vedlegg xx» erstattes av tegningene K-101, K-200, K-201, K-300 og K-301 | `beskrivelse/P-01_bunnplate.md`, `mengder.md` P-01, beregninger § 6, AN37, `tegninger/tegningsliste.md` | besluttet (B1, loggen 2026-10-22). Tetthetsklassen er antakelse (AN37) |
| 37 | Ny post etter 05.14: tenner mot glidning | Mangler | 77 m³, ti tenner 17,05 × 0,5 m, 0,9 m høye fra underkant plate til +0,10, støpt rett mot jorda | `mengder.md` P-01, `notat_glidning.md` | **under revisjon 2026-12-20** |
| 38 | Ny post etter 05.14: kantforskaling av plata | Mangler | 81 m | `mengder.md` P-01 | beregnet |
| 39 | Ny post etter 05.14: heisgrube | Mangler | Ca. 6 m³, vegger 250 mm og bunn, forskaling ca. 10 m², støpt i ett med plata (delen ved gruben først, ved lavvann), med pumpesump 0,4 × 0,4 × 0,2 m uten sluk (AN152) | `mengder.md` P-01, `notat_heis.md` | **under revisjon 2026-12-20** |
| 40 | 05.15 AUV-fundamenter | 40 m³, «Se vedlegg xx skisse fra RiB» | Utgår (betongen til punktfundamentene) | `beskrivelse/F-01_soylefundamenter.md` | besluttet (B1) |
| 41 | 05.16 Yttervegger | 52 m³ | 63 m³: 34 mot muren (300 mm) og 29 over muren og rundt utvidelsen (250 mm). B45 MF40 Cl 0,10, XS3 | `mengder.md` V-01 og V-02 | beregnet |
| 42 | 05.17 Delevegg lengderetning | 9 m³, «betong med tunge tilslag», M40, Cl 1,0 | Deleveggene er samlet i én post med 37 m³ i samme resept som plata (Cl 0,10). Tunge tilslag inngår ikke i grunnlaget. Vekten mot glidning er regnet med vanlig betong | `mengder.md` V-03, beregninger § 6 | besluttet (B5). Vekten **under revisjon 2026-12-20** |
| 43 | 05.18 AUV-betong mot kanalen | 20 m³, «Se vedlegg xx skisse fra RiB» | Ca. 48 m³: plate 0,3 m i landkaret 39,7 og kantbjelke 0,5 × 1,0 m 8,7. Med armering ca. 1 900 kg, innlimt armering i vangene ca. 310 stk, fjerning av slam 132 m², plastring 13,1 m³ med filterlag ca. 27 m², 60 peler (stålrør Ø406×12,5, ca. 22,8 m, åpne, presset, revidert 2026-12-20) med innstøpte pelehoder, og reparasjon av armering i vangene (4 stk) | `mengder.md` F-02, `beskrivelse/F-02_fundamenter_mot_kanalen.md`, `notat_fundamenter_kanal.md` | **under revisjon 2026-12-20** |
| 44 | 05.19 Radonsperre | 350 m² under plata, kombinert radon- og fuktsperre | Ingen sperre under plata (glidesjikt). Karet er radonsperren, og det søkes unntak for tilretteleggingen i grunnen. Posten blir en reserve: membran over plata, 388 m², som utløses bare hvis kommunen ikke godtar karet som sperre | `beskrivelse/P-01_bunnplate.md` («Radon: alternativer og valg»), `mengder.md` P-01, B14 | besluttet (prosjektets valg 2026-12-20) |
| 45 | 05.20 Stålglatting | 0,00 m², «Lokalisering:» tom | 347 m², gulv på grunn i kjelleren | `beskrivelse/P-01_bunnplate.md` | beregnet |
| 46 | 05.21 Overflate søyle | 0,00 m² | Strykes. Grunnlaget har ingen overflatebehandling av søyler | K01, `mengder.md` | besluttet (B8) |
| 47 | 05.22 og 05.23 Overflate vegg | 0,00 m² i to like poster | Strykes, eller slås sammen til én post med mengde hvis veggene skal ha glatt flate (grunnlaget har bare syrevask) | K01, `mengder.md` V-03 | besluttet (B8) |
| 48 | 05.24 Forskaling i vann | 20, med enheten «stk» for areal (1,0 × 1,0 × 0,5 m) | Ca. 29 m², kant mot kanalen og langs langveggene. Enheten er m² | `mengder.md` F-02 | **under revisjon 2026-12-20**. Enheten besluttet (B8) |
| 49 | 05.25 Syrevask gulv | 115 m² | 347 m² | `mengder.md` P-01 | beregnet |
| 50 | 05.26 Syrevask vegger | 295 m² | Ca. 520 m² (yttervegger 81 × 2,80 og deleveggene på begge sider) | `mengder.md` V-03 | beregnet |
| 51 | 05.27 Kantisolasjon mot plata | To mengder i samme post: «30,00» og «110,00» | Ca. 19 m² (26,9 m × 0,70 m langs sydveggen og de frie veggene i E–G). Langs muren dekkes plateranden av den tapte bakforskalingen i nr. 52. `mengder.md` har 57 m² (81 m × 0,70 m) og rettes | `mengder.md` P-01 og V-01, K-300 | beregnet |
| 52 | 05.28 XPS mot natursteinsmuren | Ingen mengde | 111 m² tapt bakforskaling med XPS-glidesjikt mot muren, fra renseskiktet (+0,85) til murtoppen (54,1 × 2,05), og tetting av hulrom i tørrmuren før støp, 65 m² | `mengder.md` V-01, K-300 | beregnet |
| 53 | 05.29 XPS under punktfundament | 25 stk, 3 000 × 3 000 mm | Utgår | `beskrivelse/F-01_soylefundamenter.md` | besluttet (B1) |
| 54 | Ny post: understøping av sydveggen og langveggene | Mangler | Sydveggen ca. 23 m³ til +0,10, langveggene ca. 18 m³ og ca. 8 m³ der tennene møter dem. Uarmert B45 MF40, XS3. Med forbauing (ca. 83 m²), berm, stivere og skråstivere som i G-02 | `mengder.md` G-02, `notat_natursteinsmur.md` | **under revisjon 2026-12-20** |
| 55 | Ny post: trapperom mot nordøst | Mangler | Lett kasse i karet, ca. 29 m³ betong, ca. 5 800 kg armering, XPS, stag mot oppdrift og bevegelsesfuge mot karet, som i `mengder.md` V-04 | `mengder.md` V-04, `beskrivelse/V-04_trappegang.md`, `notat_heis.md` | **under revisjon 2026-12-20** |

## Andre kapitler som mangler i ISY

| Nr. | Post | Står i ISY | Skal stå | Kilde | Status |
|---|---|---|---|---|---|
| 56 | Midlertidig sikring | Ingen poster | Oppstempling av søyler (ca. 30–35 stk), utskifting av støtter, sikring av sydveggen og langveggene i seksjoner, passive flomåpninger (4 stk) og graving i seksjoner langs muren mot elva (11,6 m) | `beskrivelse/G-02_midlertidig_sikring.md`, `mengder.md` G-02 | beregnet. Seksjonene og bermene **under revisjon 2026-12-20** |
| 57 | Riving | Ingen poster | Søylefundamenter som brytes ut (20 målt, ca. 11,3 m³) eller brytes ned under renseskiktet (15, ca. 16 m³, anslag), betongrester og kummen | `beskrivelse/G-03_riving.md`, `mengder.md` G-03 | beregnet |
| 58 | Rør, sluk og lensing | Ingen poster | 3 sluk med tilbakeslagsventil, pumpekum med lensepumpe, gjennomføringer for avløp, vann, sprinkler og fjernvarme, og påvisning av sprinklerledningen | `beskrivelse/R-01_ror_sluk_lensing_fjernvarme.md`, `mengder.md` R-01 | beregnet |
| 59 | El | Bare katodisk beskyttelse (40.2) | Fundamentjord i bunnplata, strøm og alarm til lensepumpe og sluk | `beskrivelse/E-01_el.md`, `mengder.md` E-01 | beregnet |
| 60 | Natursteinsmur | Ingen poster | Demontering eller senking av muren i akse E–G (5,3 m) og gjenoppbygging eller avslutning | `beskrivelse/N-01_natursteinsmur_tommerkasse_bolverk.md`, `mengder.md` N-01 | beregnet |
| 61 | 40.2 Katodisk beskyttelse | Rundsum, gulv og vegger | Ingen endring | `beskrivelse/K-01_katodisk_beskyttelse.md` | – |

## Ikke besluttet, og derfor ikke ført som retting

- **Utførelsesklasse:** ISY har utførelsesklasse 2 for betong og forskaling og 3 for armering og betong i vann (B8). Grunnlaget har ikke tatt stilling (A-01 og V-01 gjengir ISY). Klassen fastsettes av RIB med kontrollplanen. Én klasse for hele karet er naturlig, fordi tettheten avhenger av både betongen og armeringen.
- **Tetthetsklasse 2 eller membran over plata** for tørre lagerceller og teknisk rom (B12, beregninger § 6) er ikke avgjort. Listen fører tetthetsklasse 1 (AN37).
