# Arbeidsdeling mellom modeller og agenter

Utdyping av regelen om agenter i `CLAUDE.md`. Gjelder fra 2026-12-17. Filen er førende for arbeidsdeling, lesing, bruk av agenter og kontroll. Er `CLAUDE.md` uenig om dette, gjelder denne filen, og `CLAUDE.md` rettes. Reglene om tillatelser (git, Google Drive, sletting, installasjon og filer utenfor prosjektet) står i `CLAUDE.md` og gjelder fullt ut.

**Avvik:** Brukeren kan når som helst avvike fra oppsettet, for eksempel la Fable løse en oppgave, hoppe over kontrollen eller bruke andre modeller. En beskjed i samtalen er nok, og den går foran denne filen. Claude avviker ikke på eget initiativ, men foreslår det når oppsettet passer dårlig til oppgaven. Avvik fra kontrollnivået noteres i løsningen. Oppsettet håndheves ikke teknisk.

## Kort oversikt

| Trinn | Hvem | Resultat |
|---|---|---|
| 1. Lage oppgaven | Fable, egen sesjon. Sonnet gjør brede søk | Ferdig beskrevet oppgave i `TASKS.md` |
| 2. Godkjenne | Brukeren | Ber om at oppgaven løses |
| 3. Løse | Opus, ny sesjon. Sonnet gjør avgrenset rutinearbeid | Ferdig utkast, beregning eller kode |
| 4. Kontrollere | Én ny Opus-agent og normalt to Sonnet-agenter | Liste med funn, ingen endringer |
| 5. Avslutte | Opus-sesjonen | Løsning og tidsbruk ført, indeksen kontrollert |

Fire prinsipper styrer resten:

1. **Den dyreste modellen leser minst.** Fable får sammendrag og leser selv bare det som avgjør oppgaven.
2. **Hovedsesjonen bestemmer.** Agentene leverer funn og avgrensede filer. De tar ingen beslutninger for prosjektet.
3. **Hver fil har én som skriver.**
4. **Ingen agent uten grunn.** Det hovedsesjonen klarer med noen få oppslag, gjør den selv.

## Trinn 1: Fable lager oppgaven

1. Les indeksen i `TASKS.md` og søk i `ARCHIVE.md` etter tidligere arbeid med samme tema.
2. Trengs et bredt søk i mange eller store filer, gjør en `worker` (Sonnet) det. Den svarer med fil, linje og ett kort sammendrag per treff. Den innebygde `Explore`-agenten brukes ikke til dette fra en Fable-sesjon, fordi den da kjører på Opus eller Fable.
3. Les selv de få kildene som avgjør hva oppgaven går ut på.
4. Still åpne spørsmål til brukeren i chatten, med anbefaling.
5. Skriv oppgaven etter malen under, kjør `uv run scripts/tasks_index.py`, og stopp. Fable løser ikke oppgaven.

Oppgaver som bygger på de samme kildene, lages i samme Fable-sesjon. Da leses kildene bare én gang.

### Mal for oppgaven

```markdown
### T<nr> `[ ]` <Tittel som sier hva oppgaven gjelder>

**Mål:** <resultatet, i én eller to setninger>
**Bakgrunn:** <bare det som trengs for å løse oppgaven>
**Avklart med brukeren:** <beslutninger, med dato>
**Les:** <filer og avsnitt, og hva hver av dem brukes til>
**Fremgangsmåte:** <nummererte steg>
**Arbeidsdeling:** <hva Sonnet gjør, og hvilke filer hver agent skriver til>
**Kontroll:** <kontrollnivå 0–3, roller og hva hver rolle sjekker>
**Stopp og spør:** <trinn som ikke kan angres, og valg som er brukerens>
**Ferdig når:** <krav som kan etterprøves>
**Estimat:** <tid, ut fra «Tidsbruk» på lignende oppgaver>
**Kobling:** <oppgaver den avhenger av eller leverer til>
**Berørte filer:** <filer som skal endres>
```

Små oppgaver trenger bare mål, les, ferdig når og estimat.

Oppgaven er god nok når Opus kan løse den uten samtalen den ble til i. Sletting, migrering og masseendring skal alltid stå under «Stopp og spør», med krav om prøvekjøring eller kopi først.

## Trinn 2: Brukeren godkjenner

Brukeren leser oppgaven og starter en ny sesjon:

```bash
claude --model opus
```

Deretter: «Løs T<nr>». Estimatet står i oppgaven, så bestillingen gjelder også som bekreftelse på tidsbruken. Opus spør på nytt bare hvis estimatet må økes vesentlig.

## Trinn 3: Opus løser oppgaven

1. Noter starttid med `date`.
2. Les oppgaven og filene under «Les», ikke hele `TASKS.md`.
3. Sett i gang Sonnet-agentene som oppgaven beskriver. Uavhengige agenter startes i samme melding.
4. Gjør vurderingene, beregningene og teksten selv.
5. Se over det agentene leverer, før det brukes.
6. Stemmer ikke en forutsetning i oppgaven, og endrer det målet eller fremgangsmåten: stopp, skriv hva som er funnet, og si fra til brukeren. Oppgaven rettes i en Fable-sesjon. Mindre avvik retter Opus selv og noterer i løsningen.

### Hva Sonnet kan gjøre

| Passer for Sonnet | Blir hos Opus |
|---|---|
| Hente krav, tall og sitater fra oppgitte filer | Avgjøre hvilken kilde som gjelder når kilder er uenige |
| Konvertere PDF og laste ned lovtekst med prosjektets skills | Tolke lovtekst og tilskuddsvilkår |
| Sortere bilder etter faste kriterier | Velge bilder til en rapport |
| Finne alle steder et gammelt tall eller filnavn står | Bestemme forutsetninger og konklusjoner i beregninger |
| Kjøre tester og scripts og melde resultatet | Tekst til tilskuddsgivere, myndigheter, bank og andre eksterne |
| Oppdatere dokumentasjon etter nøyaktig beskrivelse | Oppgavelista og de andre fellesfilene |

Tegntelling, summer, lenkesjekk og søk etter tekst gjøres med script eller `grep`, uten agent.

### Når en agent lønner seg

Bruk en agent når minst ett av disse stemmer:

- Arbeidet gir mye tekst som hovedsesjonen ikke trenger etterpå, som testlogger og søk i store filer.
- To eller flere deler er uavhengige og kan gå samtidig.
- Kontrollen skal gjøres av noen som ikke har laget resultatet.

Små, like jobber samles hos én agent. Normalt er to til tre agenter i gang samtidig, og flere bare når oppgaven har flere klart adskilte deler.

### Bestilling til en agent

En ny agent kjenner ikke samtalen. Bestillingen må derfor inneholde alt den trenger:

```markdown
**Oppgave:** <ett avgrenset resultat>
**Les bare:** <filer og avsnitt>
**Skriv bare til:** <fil, eller «ingen filer»>
**Svar:** <form og maks lengde, med fil og linje for hvert funn>
**Ferdig når:** <krav>
```

Lange resultater skrives til `temp/<oppgave>/`, og agenten svarer bare med stien og en kort konklusjon.

## Trinn 4: Kontroll

Kontrollen starter når skrivingen er ferdig. Filene endres ikke mens den pågår. Kontrollnivået følger av hva en feil vil koste:

| Nivå | Gjelder | Opus `reviewer` | Sonnet `checker` |
|---|---|---|---|
| 0 | Oppslag, små rettelser, oppdatering av indeks | Ingen | Ingen, hovedsesjonen kontrollerer selv |
| 1 | Konvertering, uttrekk av data, dokumentasjon | Ingen | Én, mot originalen |
| 2 | Beregninger og scripts | Én | To |
| 3 | Det som sendes til eksterne, eller ikke kan angres | Én | To til tre |

### Roller

| Type arbeid | `reviewer` vurderer som | `checker` sjekker hver sin del |
|---|---|---|
| Konstruksjon og grunn | RIB eller geotekniker: metode, forutsetninger, konklusjon | Tall mot inndata og notater. Følgefeil i andre filer |
| Rapport til tilskuddsgiver | Saksbehandler hos mottakeren | Tall mot regnskapet. Påstander mot kildene. Ved PDF: layout og manglende innhold |
| Brev til myndighet | Mottakeren, med juridisk blikk | Sitater mot lagret lovtekst. Datoer og saksnumre |
| Anbud og arbeidsbeskrivelse | Entreprenøren som skal prise eller bygge | Mengder mot beregningene. Tegninger mot teksten |
| Script | Utvikler: logikk og risiko for tap av data | Tester og grensetilfeller. Dokumentasjon mot kode |

Er det to fag som begge er avgjørende, for eksempel RIB og entreprenør, kan oppgaven bestille to `reviewer`-agenter. Det skal begrunnes i oppgaven.

### Gjennomføring

1. Start alle kontrollagentene samtidig. De får oppgaven, filene og kravene, men ikke hovedsesjonens egen begrunnelse for at løsningen er riktig.
2. Hvert funn har alvorlighet (VESENTLIG eller SMÅTING), fil og linje, hva som er galt, og et kort forslag. «Ingen funn» er et gyldig svar.
3. Hovedsesjonen kontrollerer hvert vesentlige funn mot kilden, og retter det eller avviser det med begrunnelse. Påstander fra prosjektets egne folk svekkes ikke uten at brukeren er spurt.
4. Runde 2 tas bare når vesentlige funn er rettet, og gjelder bare rettelsene. En `checker` holder for tall og tekst. `reviewer` brukes igjen når metoden eller konklusjonen er endret.
5. Stopp etter to runder. Det som fortsatt er uavklart, legges fram for brukeren.

I runde 2 fortsetter de samme agentene med `SendMessage`, så de slipper å lese alt på nytt.

## Trinn 5: Avslutning

Opus-sesjonen fører løsningen, tidsbruken og status på oppgaven, vurderer om `README.md` og `docs/` må oppdateres, og kjører `uv run scripts/tasks_index.py` og deretter `--check`. Er det brukt agenter, kontrolleres også `.claude/worktrees/` (se [Worktrees](#worktrees)). Brukeren tar seg av git.

Løsningen får én linje om agentbruken, så det går an å se hva som lønner seg:

```markdown
**Agenter:** 1 worker, 1 reviewer, 2 checkere. Vesentlige funn: 2 tatt inn, 1 avvist. Runder: 1. Ingen worktrees igjen.
```

En rolle som gjentatte ganger ikke finner noe vesentlig i en type oppgave, tas ut av kontrollen for den typen.

## Lese minst mulig

`TASKS.md` er på ca. 1 MB og `ARCHIVE.md` på ca. 0,3 MB (2026-12-17). De leses aldri i sin helhet.

Indeksen i `TASKS.md` (ca. 16 KB):

```bash
awk '/^## Oppgaver/{exit} {print}' TASKS.md
```

Én oppgave, her T123.04 (punktum skrives `\.`):

```bash
awk '/^### T123\.04 /{p=1;print;next} /^### T/{p=0} p' TASKS.md
```

Søk med avkortede linjer, fordi linjene kan være svært lange:

```bash
grep -n "søkeord" TASKS.md ARCHIVE.md | cut -c1-300
```

Også andre store filer, som `kilder.md` og `avklaringer.md` for kjelleren, slås det opp i. En fil som er lest i sesjonen og ikke er endret, leses ikke på nytt.

## Hindre at agentene kommer i veien for hverandre

- **Fellesfiler skrives bare av hovedsesjonen:** `TASKS.md`, `ARCHIVE.md`, `historikk.md`, `README.md`, `CLAUDE.md` og registrene `antakelser.md`, `avklaringer.md` og `kilder.md`.
- **Nye numre deles bare ut av hovedsesjonen.** Det gjelder oppgaver (T), spørsmål og svar (S), antakelser (AN) og fotnoter.
- **Scripts som skriver mange filer, kjøres av én om gangen.** Det gjelder blant annet `build_figures.py` og `score_all.py`.
- **Det som bygger på hverandre, går i rekkefølge.** Laster regnes før stabilitet og setninger. Adskilte støtteordninger og dokumenter kan gå samtidig.
- **Trenger to agenter samme fil,** kjøres de etter hverandre, eller de leverer tekst som hovedsesjonen setter inn.
- **Bare én sesjon skriver til `TASKS.md` om gangen.** Er en Opus-sesjon i gang, lagrer Fable utkastet i `temp/oppgaver/<navn>.md`. Det får T-nummer og settes inn når Opus er ferdig.
- **Ingen worktree som standard.** Se [Worktrees](#worktrees).
- **Agentene bruker ikke git, gh eller Google Drive,** og skriver aldri utenfor prosjektmappen. De starter heller ikke egne agenter.

## Kostnad og hurtiglager

Priser i USD per million tokens, fra [Anthropics prisliste](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) 2026-12-17:

| Modell | Vanlig inndata | Skrive til lager, 5 min | Skrive til lager, 1 time | Lese fra lager | Svar |
|---|---:|---:|---:|---:|---:|
| Fable 5.2 | 8,00 | 10,00 | 16,00 | 0,20 | 40,00 |
| Opus 5.5 | 4,00 | 5,00 | 8,00 | 0,20 | 20,00 |
| Sonnet 5.5 | 2,00 | 2,50 | 4,00 | 0,10 | 10,00 |

Dette er API-priser. Med abonnement brukes de her bare til å sammenligne valgene.

**Regneeksempel.** Mengdene er antatt, ikke målt:

| Valg | Dyrere variant | Valgt variant |
|---|---|---|
| Lage oppgaven | Fable leser alt selv: 1,84 | Fable leser det viktigste, Sonnet søker: 1,19 |
| Kontrollere | Fire Opus-agenter: 1,35 | Én Opus og to Sonnet: 0,55 |

Forutsetninger (kontekst / kall / svar i tusen tokens): Fable 80/25/8 og 35/25/8, Sonnet-søk 50/15/3, `reviewer` 40/12/4, `checker` 25/10/3. Hovedsesjonen har lager på 1 time og agentene på 5 minutter. Hvert kall leser i snitt 60 % av konteksten fra lageret.

### Regler som følger av hurtiglageret

Lageret gjenbruker bare en **lik begynnelse** på samtalen. At én agent har lest en fil, gjør den ikke billigere for en ny agent.

- **Ikke bytt modell midt i en sesjon.** Da må hele samtalen behandles på nytt.
- **Bruk én sesjon per oppgave.** Deloppgaver med samme kilder kan tas etter hverandre i samme sesjon.
- **Ta runde 2 raskt.** Lageret til en agent varer som standard i 5 minutter etter siste bruk. Agenten husker samtalen også etterpå, men den må behandles på nytt til full pris.
- **Bruk fork bare unntaksvis.** En fork arver hele samtalen og leser den fra lageret, men kjører på samme modell som hovedsesjonen. Den passer når en sidejobb trenger det meste av det som allerede er lest. Den brukes aldri til kontroll, fordi den arver resonnementet som skal kontrolleres.

Kilde: [Claude Code om hurtiglager](https://code.claude.com/docs/en/prompt-caching) og [om agenter](https://code.claude.com/docs/en/sub-agents).

## Worktrees

Start `Agent` **uten** `isolation: "worktree"`, med mindre agenten skal gjøre endringer som må holdes adskilt fra hovedmappen. Uten `isolation` jobber agenten direkte i prosjektmappen, og ingen git-kopi lages. En worktree krever git, og filene i `temp/` følger ikke med.

**Merk:** En eldre versjon av Claude Code ble observert å lage worktree per agent uansett. Sjekk derfor alltid etter agentkjøringer med `ls .claude/worktrees/` (ikke git) at det ikke ligger igjen `agent-*`-mapper, og noter resultatet i løsningen på oppgaven.

### Opprydding (kun ved behov)

Finnes det `agent-*`-mapper i `.claude/worktrees/` etter en oppgave, stopp og spør brukeren. Oppryddingen krever git, og git er bare tillatt med eksplisitt tillatelse i samtalen.

Med tillatelse, og etter at sesjonen som laget dem er avsluttet:

1. `git worktree repair`
2. `git worktree unlock`
3. `git worktree remove --force`
4. `git branch -D`
5. `git worktree prune` til slutt

Kjør oppryddingen i Git Bash, ikke Cygwin.

## Agentfilene

Modell, verktøy og faste regler for hver agent står i `.claude/agents/`, og bare der:

| Fil | Modell | Kan endre filer |
|---|---|---|
| `worker.md` | Sonnet | Ja, filene den får oppgitt |
| `checker.md` | Sonnet | Nei. Den har ikke redigeringsverktøy, men har Bash for å kjøre tester, så der er det instruksen som gjelder |
| `reviewer.md` | Opus | Nei, den har bare leseverktøy |

Rollen til en `reviewer` (RIB, saksbehandler, entreprenør osv.) oppgis i bestillingen.

Agentene laster ikke `CLAUDE.md` (`omitClaudeMd`), som er skrevet for hovedsesjonen. Trenger de en regel derfra, må den stå i bestillingen. Feltet krever Claude Code 2.1.271 eller nyere.
