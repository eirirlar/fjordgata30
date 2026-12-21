# Arbeidsdeling mellom modeller og agenter

Utdyping av regelen om agenter i `CLAUDE.md`. Gjelder fra 2026-12-17. Filen er førende for arbeidsdeling, lesing, bruk av agenter og kontroll. Er `CLAUDE.md` uenig om dette, gjelder denne filen, og `CLAUDE.md` rettes. Reglene om tillatelser (git, Google Drive, sletting, installasjon og filer utenfor prosjektet) står i `CLAUDE.md` og gjelder fullt ut.

**Avvik:** Brukeren kan når som helst avvike fra oppsettet, for eksempel hoppe over kontrollen, bruke andre modeller eller la hovedsesjonen gjøre alt selv. En beskjed i samtalen er nok, og den går foran denne filen. Claude avviker ikke på eget initiativ, men foreslår det når oppsettet passer dårlig til oppgaven. Avvik fra kontrollnivået noteres i løsningen. Oppsettet håndheves ikke teknisk.

## Slik brukes det

Alt skjer i **én samtale**. Brukeren skriver med vanlige ord hva som skal gjøres. Hovedsesjonen foreslår hvem som gjør hva, tar imot endringer og setter i gang agentene selv.

**Brukeren skal aldri måtte** starte Claude på nytt, bytte modell, velge agenttype eller skrive kommandoer. Claude ber heller ikke om det.

> **Brukeren:** Jeg tenker å løse T<nr>. Beskriv hvordan du vil løse den.
>
> **Claude:** Jeg anbefaler én Opus-agent til å skrive redegjørelsene, tre Sonnet-agenter til å hente krav og tall fra hver ordning, og én Opus og to Sonnet til kontrollen. Estimat: 10 minutter. Skal SkatteFUNN være med?
>
> **Brukeren:** Ja. I kontrollen vil jeg bare ha to Sonnet. Gjør ellers som du foreslo, og løs oppgaven.
>
> **Claude:** *(setter i gang agentene, og melder fra når oppgaven er løst)*

| Trinn | Hvem | Resultat |
|---|---|---|
| 1. Lage oppgaven | Hovedsesjonen, med Sonnet til brede søk | Beskrevet oppgave i `TASKS.md` |
| 2. Foreslå | Hovedsesjonen | Kort plan med agenter, kontroll og estimat |
| 3. Løse | `implementer` (Opus), med `worker` (Sonnet) til rutinearbeid | Ferdig utkast, beregning eller kode |
| 4. Kontrollere | `reviewer` (Opus) og `checker` (Sonnet) | Liste med funn, ingen endringer |
| 5. Avslutte | Hovedsesjonen | Oppgaven ført og lukket, kort svar til brukeren |

Hovedsesjonen er den samtalen brukeren sitter i. Fra 2026-12-18 er Opus med medium effort standard, og brukeren velger Fable ved oppstart når en oppgave er tung. Oppsettet virker likt uansett hvilken modell den kjører på.

Fire prinsipper styrer resten:

1. **Hovedsesjonen planlegger, fordeler og avgjør.** Det tunge arbeidet gjøres av agentene. Da leser den dyreste modellen minst, og samtalen holdes kort.
2. **Brukeren bestemmer oppsettet.** Antall, modell og kontroll i forslaget er anbefalinger.
3. **Hver fil har én som skriver.**
4. **Ingen agent uten grunn.** Det hovedsesjonen klarer med tre–fire oppslag, gjør den selv. Trengs det mer lesing, søk eller henting av nettsider, går det til en `worker`.

## Trinn 1: Lage oppgaven

1. Les indeksen i `TASKS.md` og søk i `ARCHIVE.md` etter tidligere arbeid med samme tema.
2. Trengs et bredt søk i mange eller store filer, gjør en `worker` det. Den svarer med fil, linje og ett kort sammendrag per treff. Den innebygde `Explore`-agenten brukes ikke til dette, fordi den kan kjøre på en dyrere modell.
3. Les selv de få kildene som avgjør hva oppgaven går ut på.
4. Still åpne spørsmål til brukeren i chatten, med anbefaling.
5. Skriv oppgaven etter malen under, og kjør `uv run scripts/tasks_index.py`. Oppgaven løses ikke før brukeren ber om det.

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

**Kjellergrunnlaget har egen regel for valg** (byggherren 2026-12-20, S45 i `prosjektering/kjeller/avklaringer.md`): valg mellom løsninger stanser ikke arbeidet. Prosjektet velger selv, skaffer selv det som trengs for å velge, gjør hele planen ferdig, og skriver alternativene, konsekvensene og begrunnelsen i notatet under «Alternativer og valg». «Stopp og spør» brukes der bare når ingen løsning holder, når noe ikke kan angres, eller når noe skal sendes eller kjøpes.

**Prosjektet regner selv, også geoteknikk** (byggherren, S39 for RIB og S48 for geoteknikk i samme fil): en oppgave, et notat eller en kontrollplan skriver ikke at RIB eller geotekniker «bekrefter», «setter grensen» eller «må engasjeres». I stedet står spørsmålet prosjektet faktisk lurer på, og hva som skal til for å svare (data, utstyr, beregning eller kilde). `reviewer` kan fortsatt vurdere i rollen som RIB eller geotekniker, men funn som ender i «la en geotekniker gjøre det», skrives om til spørsmålet før de sendes til retting.

## Trinn 2: Foreslå hvordan oppgaven løses

Når brukeren spør hvordan en oppgave kan løses, leser hovedsesjonen oppgaven og svarer med et kort forslag. Ingenting settes i gang. Forslaget har:

- **hvordan** oppgaven løses, i noen få steg
- **hvem** som gjør hva: antall agenter, modell, hva hver av dem leser og leverer
- **kontrollen:** hvor mange, hvilken modell og hva de ser etter
- **estimatet,** ut fra «Tidsbruk» på lignende oppgaver
- **spørsmål og valg** som er brukerens, med anbefaling

Agentene omtales med modell og oppgave («to Sonnet-agenter som sjekker tallene»), så brukeren slipper å kjenne navnene på agentfilene.

**Endringer fra brukeren** gjelder uten ny runde. Bare det brukeren nevner, endres, og resten av forslaget står. Er en endring uheldig, sies det i én setning før arbeidet starter, men brukerens valg følges.

**«Løs oppgaven»** er godkjenning av planen og estimatet. Spør på nytt bare hvis estimatet må økes vesentlig. Ber brukeren om å få en oppgave løst uten å ha sett et forslag, vises planen i to–tre linjer, og arbeidet starter med en gang, med mindre noe i «Stopp og spør» må avklares først.

Velger brukeren en annen modell enn den som står i agentfilen, settes `model` i bestillingen til agenten.

## Trinn 3: Løse oppgaven

1. Hovedsesjonen noterer starttid med `date` og starter agentene etter planen. Uavhengige agenter startes i samme melding.
2. `worker`-agentene gjør ferdig det `implementer` trenger, først.
3. `implementer` gjør vurderingene, beregningene og teksten, og skriver løsningsteksten til `temp/<oppgave>/losning.md`.
4. Hovedsesjonen ser over resultatet før kontrollen. Den gjør ikke arbeidet på nytt.
5. Stemmer ikke en forutsetning, eller trengs et valg: agenten stopper, og hovedsesjonen spør brukeren i chatten. Svaret sendes til samme agent med `SendMessage`.

Små oppgaver uten behov for kontroll løser hovedsesjonen selv.

### Hva Sonnet og Opus gjør

| Passer for Sonnet (`worker`) | Krever Opus (`implementer`) |
|---|---|
| Hente krav, tall og sitater fra oppgitte filer | Avgjøre hvilken kilde som gjelder når kilder er uenige |
| Konvertere PDF og laste ned lovtekst med prosjektets skills | Tolke lovtekst og tilskuddsvilkår |
| Sortere bilder etter faste kriterier | Velge bilder til en rapport |
| Finne alle steder et gammelt tall eller filnavn står | Bestemme forutsetninger og konklusjoner i beregninger |
| Kjøre tester og scripts og melde resultatet | Tekst til tilskuddsgivere, myndigheter, bank og andre eksterne |
| Oppdatere dokumentasjon etter nøyaktig beskrivelse | Fellesfilene i grunnlaget, når de er tildelt i planen |

Tegntelling, summer, lenkesjekk og søk etter tekst gjøres med script eller `grep`, uten agent.

### Når en agent lønner seg

Bruk en agent når minst ett av disse stemmer:

- Arbeidet gir mye tekst som hovedsesjonen ikke trenger etterpå, som testlogger og søk i store filer.
- Det trengs mer enn tre–fire oppslag for å finne ut av noe. Målingen i `docs/tokenforbruk.md` viste at hovedsesjonens egne kommandoer og utdataene fra dem var nær halvparten av det som fylte den største samtalen, mens svarene fra agentene var under 1 %.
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

**Ikke be en agent vente til et klokkeslett.** Den lager da gjerne et ventescript. 2026-12-19 stoppet ikke et slikt script ved midnatt, og arbeidet sto stille i elleve timer. Skal to agenter ikke kjøre det samme samtidig, startes de etter hverandre, eller den ene får beskjed om å la være og melde fra. Bestillingen sier «ingen ventescript eller `sleep`».

**En agent retter ikke fakta på egen hånd.** Finner den at en tegning, et bilde eller en tekst sier noe annet enn prosjektets kilder eller det brukeren har sagt, melder den avviket og lar faktum stå. Hovedsesjonen ser i kilden før påstanden tas videre. 2026-12-20 endret en agent nabobygget fra Fjordgata 28 til «28B» etter en etikett på situasjonsplanen, og hovedsesjonen meldte det til brukeren som en rettet feil. Bestillingen sier «meld avvik mot kildene, ikke rett dem».

**Si hvilke filer agenten ikke skal røre,** også filer fra brukerens arbeid i andre samtaler. En henvisning som «der grunnlaget har ønskene til …» er ikke presis nok. 2026-12-19 skrev en agent i et notat fra en annen samtale fordi bestillingen ikke unntok det.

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
| Rapport til tilskuddsgiver | En leser på vår side: en erfaren prosjektleder som kjenner arbeidet. Viser rapporten alt som er gjort, står vurderingene som fagfolkenes, og er det stoff som bare gir mottakeren spørsmål? Ikke en kritisk saksbehandler (se under) | Tall mot regnskapet og grunnlaget. Utsagn om myndigheter og rådgivere mot kildene. En leser som bare får teksten fra PDF-en, uten repoet, lister alt som ikke er forklart der det står. Ved PDF: layout og manglende innhold |
| Brev til myndighet | Mottakeren, med juridisk blikk | Sitater mot lagret lovtekst. Datoer og saksnumre |
| Anbud og arbeidsbeskrivelse | Entreprenøren som skal prise eller bygge | Mengder mot beregningene. Tegninger mot teksten |
| Script | Utvikler: logikk og risiko for tap av data | Tester og grensetilfeller. Dokumentasjon mot kode |

Er det to fag som begge er avgjørende, for eksempel RIB og entreprenør, kan oppgaven bestille to `reviewer`-agenter. Det skal begrunnes i oppgaven.

**Rapporter til tilskuddsgivere kontrolleres ikke av en kritisk saksbehandler-rolle.** I mulighetsstudien for ombruk (2026-12-20) ble funnene fra en slik rolle tatt inn i teksten som forbehold, og brukeren forkastet rapporten som «et støtteverktøy for en Enova-ansatt som skal skyte i filler rapporten». Det en kritisk saksbehandler ville spurt om, er nyttig, men det går til brukeren i chatten og til oppgaven om sluttrapporten, ikke inn i leveransen. Beskrivelser av arbeid ut over det kildene ordrett sier, strykes ikke i kontrollen. De samles i en liste brukeren kan bekrefte eller tone ned. Se `docs/arbeidsregler/vinkling-tilskuddsrapporter.md`.

### Gjennomføring

1. Start alle kontrollagentene samtidig. De får oppgaven, filene og kravene, men ikke begrunnelsen fra den som laget resultatet for at løsningen er riktig.
2. Hvert funn har alvorlighet (VESENTLIG eller SMÅTING), fil og linje, hva som er galt, og et kort forslag. «Ingen funn» er et gyldig svar.
3. Hovedsesjonen kontrollerer hvert vesentlige funn mot kilden. Det som stemmer, sendes til den samme `implementer`-agenten for retting. Resten avvises med begrunnelse. Påstander fra prosjektets egne folk svekkes ikke uten at brukeren er spurt.
4. Runde 2 tas bare når vesentlige funn er rettet, og gjelder bare rettelsene. En `checker` holder for tall og tekst. `reviewer` brukes igjen når metoden eller konklusjonen er endret.
5. Stopp etter to runder. Det som fortsatt er uavklart, legges fram for brukeren.

I runde 2 fortsetter de samme agentene med `SendMessage`, så de slipper å lese alt på nytt.

## Trinn 5: Avslutning

Hovedsesjonen setter løsningsteksten inn i oppgaven, fører tidsbruk og status, vurderer om `README.md` og `docs/` må oppdateres, og kjører `uv run scripts/tasks_index.py` og deretter `--check`. Er det brukt agenter, kontrolleres også `.claude/worktrees/` (se [Worktrees](#worktrees)). Brukeren tar seg av git.

**Rydding hører med til oppgaven.** Før oppgaven meldes ferdig, sørger hovedsesjonen for at:

- ingen agenter, shell eller scripts fra oppgaven kjører lenger. Meldingen om at en agent er ferdig, kan si at den fortsatt har arbeid i bakgrunnen. Da undersøkes det med en gang, og det som henger, stoppes
- sandkasser, kladdescripts og mellomresultater fra oppgaven er slettet fra `temp/`. En sikkerhetskopi beholdes til brukeren har committet, og slettes deretter
- det som med vilje blir liggende, er nevnt i svaret til brukeren

Bare det som er laget i oppgaven, slettes. Mapper sjekkes for lenker til ekte data først.

Brukeren får et kort svar: hva resultatet er, hva kontrollen fant, og hva som gjenstår.

Løsningen får én linje om agentbruken, så det går an å se hva som lønner seg:

```markdown
**Agenter:** 1 implementer, 2 workere, 1 reviewer, 2 checkere. Vesentlige funn: 2 tatt inn, 1 avvist. Runder: 1. Ingen worktrees igjen.
```

En rolle som gjentatte ganger ikke finner noe vesentlig i en type oppgave, tas ut av forslaget for den typen.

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

Utdata fra kommandoer går til fil, og scripts skrives til fil. Begge reglene står i `CLAUDE.md`.

Også andre store filer, som `kilder.md` og `avklaringer.md` for kjelleren, slås det opp i. En fil som er lest i sesjonen og ikke er endret, leses ikke på nytt.

## Hindre at agentene kommer i veien for hverandre

- **Fellesfiler skrives bare av hovedsesjonen:** `TASKS.md`, `ARCHIVE.md`, `historikk.md`, `README.md` og `CLAUDE.md`. Registrene `antakelser.md`, `avklaringer.md` og `kilder.md` skrives av hovedsesjonen eller av én `implementer` som har fått dem tildelt.
- **Nye numre deles ut av den som skriver filen.** Arbeider flere `implementer`-agenter samtidig, deler hovedsesjonen ut numrene på forhånd. Det gjelder spørsmål og svar (S), antakelser (AN) og kilder (K). Oppgavenumre (T) deles bare ut av hovedsesjonen. Seriene skal ikke overlappe, og «neste ledige» gis aldri til én agent mens en annen har en fast serie. 2026-12-20 fikk to antakelser samme nummer på den måten. Etter kjøringen sjekkes det at ingen numre er doble.
- **Scripts som skriver mange filer, kjøres av én om gangen.** Det gjelder blant annet `build_figures.py` og `score_all.py`.
- **Det som bygger på hverandre, går i rekkefølge.** Laster regnes før stabilitet og setninger. Adskilte støtteordninger og dokumenter kan gå samtidig.
- **Trenger to agenter samme fil,** kjøres de etter hverandre, eller de leverer tekst som hovedsesjonen setter inn.
- **Bare én sesjon skriver til `TASKS.md` om gangen.** Er flere samtaler åpne samtidig, lagres nye oppgaver i `temp/oppgaver/<navn>.md` til den andre er ferdig.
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

**Målt forbruk.** Døgnet 2026-12-17 til 2026-12-18 er målt, se `docs/tokenforbruk.md`. Hovedsesjonene sto for 89 % av kostnaden og agentene for 11 %.

**Regneeksempel.** Eksempelet er eldre enn målingen, og mengdene er antatt, ikke målt:

| Valg | Dyrere variant | Valgt variant |
|---|---|---|
| Lage oppgaven | Hovedsesjonen på Fable leser alt selv: 1,84 | Den leser det viktigste, og Sonnet søker: 1,19 |
| Kontrollere | Fire Opus-agenter: 1,35 | Én Opus og to Sonnet: 0,55 |

Forutsetninger (kontekst / kall / svar i tusen tokens): Fable 80/25/8 og 35/25/8, Sonnet-søk 50/15/3, `reviewer` 40/12/4, `checker` 25/10/3. Hovedsesjonen har lager på 1 time og agentene på 5 minutter. Hvert kall leser i snitt 60 % av konteksten fra lageret.

### Regler som følger av hurtiglageret

Lageret gjenbruker bare en **lik begynnelse** på samtalen. At én agent har lest en fil, gjør den ikke billigere for en ny agent.

- **Hovedsesjonen bytter ikke modell.** Da må hele samtalen behandles på nytt. Andre modeller brukes gjennom agenter.
- **Flere oppgaver kan tas i samme samtale, men samtalen vokser med alt hovedsesjonen selv leser og kjører.** Hvert kall leser hele samtalen på nytt. I målingen startet samtalene på ca. 57 000 tokens og vokste til 240 000–560 000.
- **En pause på over en time er dyr i en stor samtale.** Lageret til hovedsesjonen varer i en time. Etter det skrives hele samtalen til lageret på nytt ved neste melding. I målingen kostet det ca. 8 USD etter API-priser for en samtale på 500 000 tokens på Fable.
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

## Erfaringer fra kjøringen 2026-12-20

Femten åpne kjelleroppgaver ble tatt samlet i én samtale, autonomt etter byggherrens bestilling, med rundt femti agentkjøringer. Dette er erfaringene som bør styre neste kjøring av samme slag.

- **Kontrollen fant vesentlige feil i samtlige oppgaver.** `reviewer` fant feil i metode og forutsetninger i alle, også der tallkontrollen var feilfri. `checker` fant vesentlige feil i noen få (følgefeil mellom filer, et tall brukt på feil grunnlag). Ingen av rollene bør tas ut for konstruksjon og grunn.
- **En rettingsrunde lager ofte en ny løsning, ikke en rettet.** Flere rettinger endret løsningen vesentlig (fugen flyttet, utkragede bjelker, peler under hele karet). Det nye er da ikke kontrollert, og runde 2 fant vesentlige feil i det nesten hver gang. Regelen om stopp etter to runder holder, men det som er nytt etter siste runde, skal stå under «Ikke kontrollert» i løsningen.
- **Oppgaver som bygger på hverandre, må samkjøres til slutt.** En sen retting i trapperommet la til peler etter at stabiliteten var ført, og lasten fra trapperommet sto med to ulike tall i to beregninger. Når en rettingsrunde endrer et tall eller et valg som en annen oppgave bygger på, sendes endringen til den som har den andre oppgaven, og kjøringen avsluttes med en samkjøring av tallene og et søk etter gamle tall.
- **Registerrader via bestillingsfiler virket.** Agenter som ikke hadde registrene tildelt, skrev ferdige rader med numre fra egen serie til `temp/<oppgave>/register.md`, og en `worker` førte dem inn mellom bølgene. Ingen numre ble doble. Ulempen er at beregninger og notater viser til numre som ikke finnes i registeret før innføringen, og kontrollen melder det som funn. Bestillingen til kontrollen må si at radene er ventende.
- **Felles regler i én fil sparer bestillinger.** Reglene alle agentene trengte (valg etter S45, forbud, registrene, numrene, leveransen), lå i én fil i `temp/`, og hver bestilling viste dit.
- **Kontrollagenter må få beskjed om ikke å kjøre scripts som overskriver resultatfiler.** De kopierer script og inndata til en kladdemappe og kjører kopien. Uten den beskjeden lar noen være å etterregne, og andre overskriver filen som kontrolleres.
- **Hovedsesjonen kontrollerte ikke hvert vesentlige funn mot kilden selv,** slik trinn 4 sier. Funnene ble sendt til agenten som rettet, med krav om å kontrollere mot kilden først og avvise med begrunnelse. Det holdt samtalen kort nok til å koordinere femten oppgaver, men er et avvik som skal nevnes for brukeren.
- **To samtaler skrev til `TASKS.md` samme dag,** i strid med regelen om én sesjon om gangen. Det gikk bra fordi hver innføring var kort og ble fulgt av `tasks_index.py --check`, men regelen står. Er en annen samtale åpen, lages det en kopi av `TASKS.md` i `temp/` før første innføring.
- **Status settes etter målet, ikke etter innsatsen.** To oppgaver ble regnet ferdig uten å nå målet (ingen løsning ga nok sikkerhet). De står som påbegynt, med teksten «regnet, ikke løst», og det åpne valget er ført som åpent punkt i avklaringsregisteret.
- **Klokka var upålitelig.** Flere agenter målte tider som var for korte for arbeidet. Tidsbruken er ført som usikker.
- **Små avvik hos agentene:** én brukte `sleep 1`, én lot `uv` hente en pakke i et midlertidig miljø for å lage kontaktark, og én `checker` etterlot en kommando som hang og måtte stoppes av hovedsesjonen.

## Agentfilene

Modell, verktøy og faste regler for hver agent står i `.claude/agents/`, og bare der:

| Fil | Modell | Kan endre filer |
|---|---|---|
| `implementer.md` | Opus | Ja, filene den får tildelt |
| `worker.md` | Sonnet | Ja, filene den får oppgitt |
| `checker.md` | Sonnet | Nei. Den har ikke redigeringsverktøy, men har Bash for å kjøre tester, så der er det instruksen som gjelder |
| `reviewer.md` | Opus | Nei, den har bare leseverktøy |

Rollen til en `reviewer` (RIB, saksbehandler, entreprenør osv.) oppgis i bestillingen.

`implementer` laster `CLAUDE.md`, fordi den skriver tekst og kode som skal følge prosjektreglene. De tre andre gjør det ikke (`omitClaudeMd`). Trenger de en regel derfra, må den stå i bestillingen. Feltet krever Claude Code 2.1.271 eller nyere.
