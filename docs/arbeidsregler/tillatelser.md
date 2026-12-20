# Flagg usikkerhet før en kommando som endrer noe

Utdyping av regler i `CLAUDE.md`. Teksten under hver overskrift er flyttet uendret fra `CLAUDE.md` 2026-12-18. Kortversjonen står igjen der.

## Flagg usikkerhet før en kommando som endrer noe

**Flagg usikkerhet før en kommando som endrer noe.** Før en kommando som skriver, sletter eller endrer noe (filer, git-indeks, eksterne tjenester), si hvor sikker du er på hva den gjør. Er du usikker, si hva du er usikker på og hva som skal til for å bli sikker, før kommandoen foreslås eller kjøres. Det gjelder også når en liste med kommandoer legges fram til godkjenning: skill mellom kommandoer du vet virker og kommandoer du er usikker på. Regelen gir ingen tillatelse i seg selv. Tillatelsesreglene over og under gjelder fullt ut, også for kommandoer som bare skal gjøre deg sikker. Git og gh krever fortsatt eksplisitt tillatelse i samtalen for hver kommando, også for lese-kommandoer, prøvekjøringer (`--dry-run`, `-n`) og kjøringer mot en kopi av indeksen. Eksempel (2026-12-07): `git check-ignore` uten `--no-index` melder ikke sporede filer, og `git rm --cached` krever `-f` når filen har en staget versjon som avviker fra både disk og HEAD. Ingen av delene ble flagget før kommandoene ble lagt fram.
