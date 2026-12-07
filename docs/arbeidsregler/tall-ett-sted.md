# Et tall står ett sted

Gjelder prosjekteringsgrunnlag med notater, beregninger og oppgaver, f.eks. `prosjektering/kjeller/`.

## Regelen

- **Kilden er notatet eller beregningen.** Tallet, vurderingen og konklusjonen står der, med inndata og kilde.
- **Løsningsnotatet i `TASKS.md`** gir konklusjonen kort og peker til kilden (fil og paragraf). Det kan gjengi hovedtallet, men kilden gjelder.
- **Revisjon:** tallet rettes i kilden. Løsningsnotatet får en linje «Revidert <dato>: …» med hva som endret seg. Eldre løsningsnotater beholdes som historikk og rettes ikke.
- **Erstattede beregninger** flyttes til et vedlegg om erstattede beregninger i samme fil, med dato og hva som erstattet dem. De slettes ikke.
- **Alle tall som er regnet, har et script** i `scripts/`, med inndata og kilde i en JSON-fil. Beregninger gjøres ikke bare i samtalen, fordi de da ikke kan gjentas eller kontrolleres.
- **Ingenting skal være kjent bare fra en samtale.** Byggherrens svar og beslutninger føres i avklaringsregisteret (for kjelleren `prosjektering/kjeller/avklaringer.md`, S-nummer og beslutningslogg). Kilder som limes inn i samtalen (e-poster o.l.), lagres i `bakgrunn/` med dato-prefiks og føres i kilderegisteret.

## Hvorfor

Ved revisjon er det lett å glemme ett av stedene et tall er gjentatt. Da står det motstridende tall i dokumentasjonen, og en ny leser eller en ny samtale vet ikke hvilket som gjelder.
