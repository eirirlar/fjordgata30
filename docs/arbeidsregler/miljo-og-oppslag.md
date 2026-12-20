# Python, plattform og oppslag av orgnr

Utdyping av regler i `CLAUDE.md`. Teksten under hver overskrift er flyttet uendret fra `CLAUDE.md` 2026-12-18. Kortversjonen står igjen der.

## Python-kommando (plattformavhengig)

**Python-kommando (plattformavhengig):** På **Windows**: bruk alltid `uv run python` – aldri `python3` eller `uv run python3` (disse feiler med «Python ble ikke funnet»). På **Linux/macOS**: `python3` fungerer direkte. `uv run python` fungerer på begge plattformer og er trygt å bruke uansett. Bruk Bash-verktøyet, ikke PowerShell, for Python-kjøring.

## Plattform og skallmiljø varierer

**Plattform og skallmiljø varierer:** Brukeren jobber på tvers av Windows (Git Bash, Cygwin, WSL2) og Linux på ulike maskiner. Anta aldri et bestemt operativsystem, skallmiljø eller filsti. Unngå Cygwin-spesifikke stier (`/cygdrive/c/...`). Bash-verktøyet er satt til prosjektmappen — bruk `cd` kun når strengt nødvendig, og bruk da relative stier eller stier som fungerer i Git Bash/Linux (`/c/dev/...` el. absolutte Linux-stier).

## Orgnr hentes fra proff.no

**Orgnr hentes fra proff.no:** Når du trenger et selskaps organisasjonsnummer, slå opp på **proff.no** først (f.eks. `https://www.proff.no/selskap/<firmanavn>/...`). Hvis proff.no ikke er tilgjengelig (WebFetch feiler pga. JavaScript-rendring, anti-bot eller lignende), bruk **Brønnøysundregisteret** som fallback via `https://data.brreg.no/enhetsregisteret/api/enheter?navn=<firmanavn>`. Hvis heller ikke Brreg gir treff, rapportér til brukeren i chat i stedet for å gjette eller la feltet stå tomt.
