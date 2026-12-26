# Architecture

Contenu en lecture seule, journal comme source de vérité, tout le reste se recalcule.

```
content/ (JSON) → validation Zod → application
réponse → journal + état de carte (même transaction)
journal → cartes, maîtrise, points, série, badges
```

| Dossier | Rôle |
|---|---|
| `content/` | curriculum, notions, relectures, unités |
| `src/schemas/` | schémas Zod, source unique des types |
| `src/domaine/` | fonctions pures, horloge et hasard injectés |
| `src/donnees/` | Dexie, migrations, sauvegarde |
| `src/ui/`, `src/ecrans/` | composants, écrans |
| `src/pwa/` | cache hors ligne et mise à jour ; audio en Phase 7 |
| `scripts/` | validation, sources, puis relecture, audio, bilan |

## Base locale (version 1, figée depuis la mise en ligne du 26 décembre 2026)

| Table | Clé | Index | Contenu |
|---|---|---|---|
| `journal` | rang | id, instant, type, éléments | événements, ajout seul (la base refuse toute modification) |
| `elements` | sorte + id + variante | échéance, état | état FSRS |
| `reglages` | clé | – | préférences, date de dernière sauvegarde |
| `copies_securite` | id | date | copie avant restauration |
| `seances` | id | – | séance en cours, une au plus, hors sauvegarde |

À ajouter avec leur fonction : `unites`, `maitrise` (Phase 4), `enregistrements` (Phase 7), `bilans` (Phase 8).

Événements du journal : réponse, annulation, réglages, étape de leçon, signalement ; puis test d'unité et dépense. Forme exacte : `src/schemas/progression.ts`.

## Révision (Phase 2)

| Fichier de `src/domaine/` | Rôle |
|---|---|
| `temps.ts` | journée d'étude de 4 h à 4 h |
| `planificateur.ts`, `fsrs.ts` | interface, et son unique réalisation avec ts-fsrs |
| `journal.ts` | réponse → effets, recalcul, fusion de deux journaux |
| `file.ts` | priorités, quota, surcharge |
| `matiere.ts` | phrase et exercice différents de la fois précédente |
| `sauvegarde.ts` | lecture prudente d'un fichier, aperçu |

`src/donnees/` écrit dans la base ; l'horloge, le fuseau et les identifiants viennent d'un `Contexte` injecté.

## Séance (Phase 3)

| Fichier | Rôle |
|---|---|
| `src/contenu.ts` | charge `/content` et l'indexe |
| `src/domaine/contenu.ts` | leçon suivante, mots connus, phrases accessibles |
| `src/domaine/epreuves.ts` | exercice du contenu ou élément à réviser → question prête à afficher |
| `src/domaine/seance.ts` | composition : échauffement, leçon, production ; reprise des erreurs |
| `src/domaine/comparer.ts` | saisie → exacte, variante, presque, fausse, avec l'explication |
| `src/domaine/recompenses.ts` | points, série, bilan |
| `src/donnees/seances.ts` | réponse, cartes et position écrites d'un bloc, avant l'affichage de la correction |
| `src/ecrans/` | `Aujourdhui`, `Seance` (avec `lecon`, `epreuves`), `Moi`, `Donnees` |

`npm run parcours` joue l'unité entière dans Chromium, coupe le réseau en pleine séance et contrôle chaque écran.
