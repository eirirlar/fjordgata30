# Tokenforbruk: måling, årsaker og tiltak

Skrevet 2026-12-18. Gjelder Claude Code på tvers av alle prosjektene på maskinen, ikke bare Fjordgata 30. Målet er 25–40 % lavere forbruk, uten å miste muligheten til å bruke mer på tunge oppgaver.

Tallene er regnet etter API-priser (tabellen i `docs/arbeidsregler/agenter.md`). Det er ikke kjent om abonnementet vekter modeller og lesing fra hurtiglageret i samme forhold.

## Måling 2026-12-17 til 2026-12-18

Ett døgn, lest ut av sesjonsloggene i `~/.claude/projects/`: 947 kall i 9 samtaler fordelt på 4 prosjekter, tilsvarende ca. 139 USD.

| Fordeling | Andel |
|---|---:|
| Hovedsesjoner på Fable | 67 % |
| Hovedsesjoner på Opus | 22 % |
| Alle agenter til sammen | 11 % |

| Type tokens | Andel |
|---|---:|
| Skrive til hurtiglageret | 43 % |
| Lese samtalen fra hurtiglageret ved hvert kall | 30 % |
| Svar, inkludert tenking | 27 % |
| Herav tenking | 10 % |

Per prosjekt: fjordgata30 51 %, stotte 31 %, sure-d61 15 %, tenet 3 %.

## Hvorfor forbruket ble høyt

1. **Samtalene ble svært lange.** Hver samtale startet på ca. 57 000 tokens og vokste til 240 000–560 000. To tredeler av kostnaden kom fra kall der samtalen var over 200 000 tokens. Hvert kall leser hele samtalen på nytt.
2. **Hovedsesjonen gjorde arbeidet selv.** Den største samtalen (fjordgata30, 56 000 til 560 000 tokens, 117 kall) hadde 104 Bash-kall og 3 agenter. Utdata fra Bash var ca. 184 000 tokens, og kommandoene selv, med scripts skrevet rett i kommandoen, ca. 57 000. Meldingene fra brukeren var ca. 22 000 og svarene fra agentene ca. 1 000.
3. **Pauser over en time.** Hurtiglageret til hovedsesjonen varer i en time. Fem ganger ble en hel samtale skrevet til lageret på nytt, til sammen ca. 19 USD (14 %). De to dyreste var samtaler som ble tatt opp igjen morgenen etter.
4. **Fable som hovedsesjon.** Fable koster det dobbelte av Opus for skriving til lageret og for svar.

Effort betydde lite: tenking var 10 % av kostnaden. Agentene og kontrollen betydde også lite: 11 % til sammen.

## Oppstarten på 57 000 tokens

| Del | Ca. tokens |
|---|---:|
| Claude Codes innebygde verktøy (15 stk) | 18 500 |
| `CLAUDE.md` | 9 000 |
| Skill-listen (15 fra claude.ai-kontoen, 19 som fulgte med, 5 egne) | 8 000 |
| Verktøyene til claude-artifacts | 7 000 |
| Systemprompten (en tredel var om auto-memory) | 5 000 |
| Instruksjoner fra fire MCP-servere | 3 600 |
| Agentlisten, liste over utsatte verktøy, miljø | 4 300 |

Å lese oppstarten ved hvert kall utgjorde ca. 5 % av døgnet.

## Tiltak innført 2026-12-18

### I repoet

- `CLAUDE.md` slanket fra 25 til 19 KB. 17 lange regler er flyttet ordrett til `docs/arbeidsregler/` (`oppgaver.md`, `filer-og-konvertering.md`, `miljo-og-oppslag.md`, `navngiving.md`, `tillatelser.md`), med kortversjon og peker igjen. Reglene om git, Drive, sletting, installasjon og tillatelser står i full tekst.
- Tre nye regler i `CLAUDE.md`: utdata fra kommandoer går til fil, scripts skrives til fil, og hovedsesjonen leser og utforsker lite selv. De to første står også i `.claude/agents/worker.md` og `checker.md`. `reviewer` har ikke Bash og trenger dem ikke.
- `docs/arbeidsregler/agenter.md` rettet: standardmodell, grensen på tre–fire oppslag, målte tall, og avsnittene om lange samtaler og pauser.
- `scripts/token_usage.py` leser ut forbruket.

### Utenfor repoet (ikke i git)

`~/.claude/settings.json`, gjelder alle prosjekter. Verdien før endringen står i parentes.

| Innstilling | Ny verdi | Virkning |
|---|---|---|
| `model` | `opus` (`fable`) | Opus er standard hovedsesjon |
| `modelSettings.claude-opus-5-5.effortLevel` | `medium` (`high`) | Fable står fortsatt på `high` |
| `syncClaudeAiSkills` | `false` (ikke satt) | Skills fra claude.ai-kontoen lastes ikke |
| `skillOverrides` | 19 medfølgende skills satt til `user-invocable-only` (ikke satt) | Modellen ser dem ikke, men `/navn` virker |
| `autoMemoryEnabled` | `false` (ikke satt) | Auto-memory av |
| `disableClaudeAiConnectors` | `true` (ikke satt) | Claude Docs, Google Drive og Claude Code Remote fra claude.ai av |
| `enableArtifact` | `false` (ikke satt) | Publisering av sider til claude.ai av |
| `permissions.deny` | `AskUserQuestion`, `ReportFindings` (ikke satt) | De to verktøyene fjernes |
| `env.CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS` | `1` (ikke satt) | De innebygde agentene `Explore` og `Plan` av |
| `env.CLAUDE_CODE_USE_POWERSHELL_TOOL` | `0` (ikke satt) | PowerShell-verktøyet av, Bash blir igjen |
| `bashOutputMaxChars` | `15000` (ikke satt, standard 30 000) | Lengre utdata lagres i fil, og modellen får 2 000 tegn og stien |

Andre endringer utenfor repoet:

- **solidcraft** er fjernet fra brukernivå med `claude mcp remove solidcraft -s user`. Den hadde 0 kall på 30 dager. Den legges inn i prosjektet som skal bruke den med `claude mcp add --scope local solidcraft -- "C:\Program Files\SolidCraft\solidcraft-cli.exe" mcp`.
- **`~/.claude/CLAUDE.md`** er opprettet med de tre nye reglene (utdata til fil, scripts til fil, hovedsesjonen leser lite selv), så de gjelder alle prosjektene.
- **PowerShell-verktøyet** er slått av for alle prosjekter etter ønske fra brukeren. Det hadde 228 kall på 30 dager i andre prosjekter (cam, sure-d61, pc, enersky-market). Der brukes Bash i stedet.

Virkningen ble bekreftet i samtalen der endringene ble gjort: verktøyene til claude-artifacts og koblingene fra claude.ai forsvant, de to verktøyene ble nektet, og auto-memory ble slått av. Skill-listen, `Explore`/`Plan` og PowerShell er ikke kontrollert. Det gjøres med `/context` i en ny samtale.

### I andre prosjekter (2026-12-18)

| Prosjekt | Hva som ble gjort | `CLAUDE.md` før og etter |
|---|---|---|
| `C:/dev/src/3dscan` | De to reglene om kommandoer i `worker.md` og `checker.md`, og rettelsene i agentdokumentet | uendret, 11 KB |
| `C:/dev/src/stotte` | Samme, og 12 lange regler flyttet til `docs/rules_*.md` | 42 til 32 KB |
| `C:/dev/src/sure-d61` | Samme, og 25 lange regler flyttet til `docs/rules/` | 46 til 36 KB |
| `C:/dev/src/Inte-ALS` | Nytt agentoppsett (norsk), og fire regler flyttet til `docs/arbeidsregler/` | 17,7 til 17,1 KB |
| `C:/dev/src/enersky/market` | Nytt agentoppsett (engelsk), agentdokument i `docs/agents.md` | 9,9 til 10,3 KB |
| `C:/dev/src/kodeworks/docs` | Nytt agentoppsett (engelsk), agentdokument i `.claude/agents.md` | 10,6 til 11,0 KB |
| `C:/dev/src/slsppa` | Nytt agentoppsett (engelsk), agentdokument i `doc/agents.md` | 1,6 til 2,1 KB |

Hvert prosjekt ble kontrollert av en egen agent mot kopien fra før endringen. `C:/dev/src/enersky-test` fantes ikke. I slsppa ignorerer git hele `.claude/`, så agentfilene der ligger ikke i git.

## Vurdert og valgt bort

- **Lavere grense for automatisk komprimering.** `autoCompactWindow` står på 1 000 000 for alle modeller, og `idleCompaction` er `false`. Begge er valgt av brukeren og beholdes. Komprimering erstatter det som ble sagt, med et sammendrag, og det som ikke er lagret i en fil, kan gå tapt.
- **Kutt i agentene og kontrollen.** Gir 1–3 %.
- **Å slå av ScheduleWakeup og Workflow.** De er i bruk: ScheduleWakeup gjennom `/loop`, og Workflow i et annet prosjekt.

## Slik brukes oppsettet

- **Tung oppgave:** start samtalen med Fable (`claude --model fable`). Modellen byttes ikke underveis, fordi hele samtalen da må skrives til lageret på nytt.
- **Effort:** `/effort high` lagres som ny standard for modellen som er i bruk. Sett den tilbake med `/effort medium` etterpå.
- **Lange samtaler:** en samtale på 500 000 tokens koster ca. 0,10 USD per kall bare i lesing, og ca. 8 USD på Fable (4 USD på Opus) hver gang den tas opp igjen etter over en times pause.
- **En MCP-server ved behov:** `/mcp` i samtalen slår en server av eller på for prosjektet.

## Ny måling

```bash
uv run scripts/token_usage.py                # siste døgn, alle prosjekter
uv run scripts/token_usage.py --hours 72
uv run scripts/token_usage.py --session <id> # hva som fylte én samtale
```

Scriptet leser loggene i `~/.claude/projects/`, utenfor prosjektmappen, og krever derfor tillatelse fra brukeren hver gang. Det leser modell, tidspunkt, effort og tokentall, og i `--session` størrelsen på hver post, men skriver aldri ut innhold.

Sammenlign med tallene over: andelen fra hovedsesjonene, største samtale, antall ganger en samtale er skrevet til lageret på nytt, og summen i USD.

## Ikke avklart

- Hva som skjer når en samtale blir full med `autoCompactEnabled: false`. I dag komprimeres samtalen automatisk når den nærmer seg 1 000 000 tokens.
- Om abonnementet vekter forbruket som API-prisene.
- Om `bashOutputMaxChars` på 15 000 skjuler feilmeldinger sist i lange logger. Innstillingen styrer også hvor mye som leses tilbake når en kommando feiler.
