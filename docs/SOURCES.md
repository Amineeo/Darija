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

## DODa-audio

- https://huggingface.co/datasets/atlasia/DODa-audio-dataset (« Moroccan Darija Speech Dataset », AtlasIA, 2025). Accès par compte, conditions acceptées par l'utilisateur.
- Licence **MIT**, lue à la source le 26 décembre 2026. Les textes viennent de DODa : la règle CC BY-NC 4.0 reste appliquée.
- 12 743 phrases, 9 h 46, sept voix (quatre femmes, trois hommes), 16 kHz. Crédits : Mahmoud Bidry, Youssef Zaidoune, communauté AtlasIA. Attribution dans « Moi › À propos ».
- Utilisé : 3085 enregistrements. `scripts/audio/doda.json` donne le rang de chacun ; dans `ecoute.json`, `source.ref` vaut `train <rang>`. Volume réglé, silences coupés, MP3 mono.
- Refaire l'extraction : télécharger les `.parquet` dans `sources/doda-audio/`, puis `python3 -I scripts/audio/extraire-doda.py <dossier>` et `npm run audio:import -- <dossier>`.
- **Personne n'a écouté ces extraits.** Ils ont été comparés à une transcription automatique (`ychafiqui/whisper-small-darija`, puis `medium` pour les doutes) : 5 écartés pour cela, 5 autres pour leur sens ou leur forme. Unités 9 et 10 : 64 gardés, 6 écartés pour un doute ou un texte ambigu.

## Modèle

Entrées rédigées sans source externe : `source.type = "modele"`. Les 181 titres de notions de `content/grammaire.json` sont dans ce cas.

## Logiciels

React, Zod, Vite, Tailwind CSS, Vitest, ESLint : licence MIT. TypeScript : Apache 2.0.

## Design

- Polices Alexandria et Noto Kufi Arabic : SIL OFL 1.1, à citer dans « Moi › À propos ».
- Icônes Phosphor : MIT. Motifs de zellige : originaux.
