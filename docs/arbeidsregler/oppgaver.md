# Oppgaver i TASKS.md: estimat, nummerering, indeks og task-IDer

Utdyping av regler i `CLAUDE.md`. Teksten under hver overskrift er flyttet uendret fra `CLAUDE.md` 2026-12-18. Kortversjonen står igjen der.

## Estimat og tidsbruk føres på hver oppgave

**Estimat og tidsbruk føres på hver oppgave:** Skriv «Estimat:» i oppgaven før arbeidet starter, og «Tidsbruk:» når den er ferdig. Gjør det per deloppgave når oppgaven har deloppgaver, og ellers per oppgave. Tidsbruken måles med klokkeslett (`date`) ved start og slutt. Skriv også notat når tidtakingen blir upålitelig: når arbeidet blir avbrutt eller forsinket av diskusjon i chatten, av venting på review-agenter eller av spørsmål til brukeren, og når oppgaven gjenåpnes eller revideres etter at den var ferdig. Notatet sier hva som skjedde og omtrent hvor lang tid det tok, så estimat og faktisk tid kan sammenlignes.

## Task-nummerering

**Task-nummerering:** Før du oppretter en ny task, finn høyeste eksisterende T-nummer på tvers av **begge** `TASKS.md` og `ARCHIVE.md`: `grep -h "^### T" TASKS.md ARCHIVE.md | grep -oP 'T\d+' | sort -t T -k2 -n | tail -1`. Bruk neste ledige nummer.

## Innholdsfortegnelsen i `TASKS.md` og `ARCHIVE.md`

**Innholdsfortegnelsen i `TASKS.md` og `ARCHIVE.md`:** `## Innhold` øverst i begge filene lister alle tasks med T-nummer, status og tittel, sortert på T-nummer. Subtasks står innrykket under hovedtasken. Fortegnelsen lages av `uv run scripts/tasks_index.py` fra `### T`-overskriftene, og redigeres aldri for hånd. Endre overskriften (status, tittel, merknad som «(på vent)»), og kjør scriptet. Det skal gjøres hver gang `TASKS.md` eller `ARCHIVE.md` er endret, før svaret til brukeren. Kjør `uv run scripts/tasks_index.py --check` før en oppgave meldes ferdig. Den skal svare `ok`. Rutinen følges uten hooks eller annen automatikk.

## Task-IDer aldri alene

**Task-IDer aldri alene:** Skriv aldri en task-ID alene i prosa, som «T140-avtalen», «per T145» eller «under T143». Brukeren har over hundre task-IDer og bærer ikke innholdet i hver enkelt i hukommelsen.
  - **I chat:** vis gjerne ID-en i parentes etter et navn som sier hva oppgaven gjelder, f.eks. «felles grunnlag og beregninger (T197.05)».
  - **I varige filer** (beskrivelser i `TASKS.md`, `historikk.md`, `leveranser/`, `bakgrunn/`) hører task-IDer bare hjemme (a) som `### T<n>`-overskrift på selve tasken, (b) i **Berørte filer**- og **Kobling**-blokkene på tasken, (c) i commit-meldinger, og (d) i kodekommentarer der en spesifikk beslutning må siteres. Alle andre steder: navngi konseptet.

## "Nye oppgaver"-seksjonen i TASKS.md

**"Nye oppgaver"-seksjonen i TASKS.md:** Når `TASKS.md` leses, sjekk alltid om `## Nye oppgaver` inneholder uprosesserte punkter (bullet-linjer). Hvis det finnes slike punkter: spør brukeren om de skal prosesseres. Prosessering betyr å konvertere hvert punkt til en nummerert T-task med beskrivelse og slette punktet fra seksjonen. Det gjøres av hovedsesjonen, etter malen i `docs/arbeidsregler/agenter.md`.
