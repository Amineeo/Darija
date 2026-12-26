# Sources linguistiques et licences

Évaluées le 26 décembre 2026.

## DODa (texte) : retenue

- Dépôt : https://github.com/darija-open-dataset/dataset, version figée `feb88ff23153283c47d83dd677b432fe0cbac15a`.
- Auteurs : Aissam Outchakoucht et Hamza Es-Samaali.
- **Licence lue dans le dépôt : CC BY-NC 4.0.** Partage et adaptation permis, avec attribution, lien vers la licence et mention des modifications ; **aucun usage commercial**. Le `README` autorise explicitement les projets personnels et éducatifs.
- **Divergence :** l'article de 2021 et la fiche de DODa-audio annoncent MIT. La plus restrictive est retenue : CC BY-NC 4.0.
- Conséquence : l'application et son contenu dérivé doivent rester gratuits et non commerciaux.

| Fichier | Contenu | Usage |
|---|---|---|
| `syntactic categories/verbs.csv` | 1 031 lignes, verbes au passé « il » | sens et graphies |
| `conjug_past`, `conjug_present`, `imperatives` | environ 840 verbes chacun | comparaison des formes |
| `nouns`, `adjectives`, `semantic categories/` | mots par nature et par thème | vocabulaire |
| `sentences/sentences.csv` | environ 48 800 phrases humaines relues | exemples naturels |
| `ongoing/` | contributions en cours de relecture | non utilisé |
| `doda-500k/` | 452 000 lignes synthétiques sur 500 350 | **exclu**, non téléchargé |

Limites constatées :
- Traductions en anglais : passer au français demande une vérification du sens.
- Graphies latines variables (`chno` et `chnou`, `9` et `8`) : tout est réécrit selon `TRANSLITTERATION.md`.
- Aucun futur, aucune négation ni forme courte dans les tableaux : ces formes viendront du modèle, avec `source: modele`.
- Certaines graphies arabes sont inhabituelles, et quelques phrases sentent la traduction. Une présence dans DODa ne vaut pas validation.

`npm run sources:telecharger` recrée `sources/doda/`, exclu de Git.

Unité 1 : quand `source.type` vaut `doda`, la référence donne la ligne d'origine. La phrase a pu être adaptée : graphie unifiée, traduction française, prénoms et lieux changés. L'attribution figure dans « Moi › À propos ».

## DODa-audio : à évaluer en Phase 7

- https://huggingface.co/datasets/atlasia/DODa-audio-dataset : environ 12 700 phrases enregistrées, selon la spécification.
- Licence annoncée : MIT, d'après un résultat de recherche. **Non vérifiée à la source** : le site est bloqué dans la session cloud et l'accès demande un compte.
- Sans locuteur disponible, c'est la seule piste d'audio humain. Pour en profiter, les phrases du contenu sont choisies de préférence dans `sentences.csv`.

## Modèle

Entrées rédigées sans source externe : `source.type = "modele"`. Les 44 titres de notions de `content/grammaire.json` sont dans ce cas.

## Logiciels

React, Zod, Vite, Tailwind CSS, Vitest, ESLint : licence MIT. TypeScript : Apache 2.0.

## Design

- Polices Alexandria et Noto Kufi Arabic : SIL OFL 1.1, à citer dans « Moi › À propos ».
- Icônes Phosphor : MIT. Motifs de zellige : originaux.
