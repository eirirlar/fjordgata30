# Samarbeid med `../stotte` om rapporter til tilskuddsgivere

Utdyping av regelen i `CLAUDE.md`. Reglene er gitt av brukeren 2026-12-19 og 2026-12-20, under arbeidet med sluttrapporten og revisorpakken til Stiftelsen UNI.

`../stotte` er et eget prosjekt med sin egen Claude-sesjon. Der fordeles kostnader og timer på tilskuddene, og der lages prosjektregnskap og bankbevis. `fjordgata30` leser derfra, også filene under `out/`, men skriver ikke dit og kjører ingen kommandoer der. Brukeren er bindeleddet og limer meldinger mellom de to sesjonene.

## Spørsmål til `../stotte` skrives som tekst brukeren kan lime inn

Er det tvil om noe `../stotte` har ansvaret for, for eksempel om et beløp er riktig, hvordan merverdiavgiften er ført, eller om en fil er oppdatert, skal spørsmålet stilles til `../stotte`. Brukeren skal ikke svare på det selv, og det skal ikke gjettes.

- Skriv spørsmålene i en kodeblokk som brukeren kan kopiere uendret.
- Be om korte svar, så brukeren kan lime dem tilbake.
- Si hva som skjer i `fjordgata30` når svaret kommer.

## Meldinger til `../stotte` skal være korte

En melding sier hva `../stotte` skal gjøre nå, i en nummerert liste, og hvilke beslutninger fra brukeren som gjelder. Tall som står i filene, gjentas ikke i meldingen. Det holder å vise til filen. Et tall tas bare med når det er selve spørsmålet.

## Rapportene lages ferdig før brukeren godkjenner

Brukeren leser rapport, prosjektregnskap og vedlegg samlet, og kan først da gi tilbakemelding. Det er derfor ikke en forutsetning at tall eller tekster er godkjent før rapportene lages.

- Lag PDF-er og pakker så snart grunnlaget finnes, og legg dem samlet i én mappe i `temp/`.
- Si tydelig hva som ikke er godkjent ennå, og hva brukeren bør se særlig på.
- Rett etter tilbakemeldingen og bygg på nytt.

Regelen gjelder det som lages for at brukeren skal lese det. Ingenting sendes til tilskuddsgiver, revisor eller andre eksterne før brukeren har sagt fra.

## Filer som er kopiert fra `../stotte`

Regneark og bankbevis kopieres uendret. Må en kopi rettes her, for eksempel kolonnebredder i et regneark, føres det i oppgaven, og brukeren får en tekst til `../stotte` slik at feilen rettes i generatoren. Ellers kommer feilen tilbake neste gang filen lages.
