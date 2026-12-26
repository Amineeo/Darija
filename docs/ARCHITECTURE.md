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
| `src/pwa/` | cache hors ligne et mise à jour ; les sons sont gardés par `src/donnees/sons.ts` |
| `scripts/` | validation, sources, puis relecture, audio, bilan |

## Base locale (version 1, figée depuis la mise en ligne du 26 décembre 2026)

| Table | Clé | Index | Contenu |
|---|---|---|---|
| `journal` | rang | id, instant, type, éléments | événements, ajout seul (la base refuse toute modification) |
| `elements` | sorte + id + variante | échéance, état | état FSRS |
| `reglages` | clé | – | préférences, date de dernière sauvegarde |
| `copies_securite` | id | date | copie avant restauration |
| `seances` | id | – | séance en cours, une au plus, hors sauvegarde |
| `enregistrements` (version 2) | identifiant du texte | – | voix enregistrées pour le contenu, hors sauvegarde |

À ajouter avec sa fonction : `bilans` (Phase 8). Déblocage, maîtrise et quêtes n'ont pas de table : ils se recalculent.

Événements du journal : réponse, annulation, réglages, étape de leçon, signalement, test d'unité, mise en situation, lecture, demande de révision, erreur de contenu, phrase à voix haute ; puis dépense. Forme exacte : `src/schemas/progression.ts`.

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
| `src/sommaire.ts` | résumé du contenu, fabriqué à la construction (`scripts/lib/sommaire.ts`) : de quoi afficher l'accueil tout de suite |
| `src/suite.ts` | chargé juste après l'accueil : contenu entier (`src/contenu.ts`) et autres écrans (`src/ui/ecrans.tsx`) |
| `src/domaine/contenu.ts` | leçon suivante, mots connus, phrases accessibles |
| `src/domaine/epreuves.ts` | exercice du contenu ou élément à réviser → question prête à afficher |
| `src/domaine/seance.ts` | composition : échauffement, leçon, production ; reprise des erreurs |
| `src/domaine/comparer.ts` | saisie → exacte, variante, presque, fausse, avec l'explication |
| `src/domaine/recompenses.ts` | points, série, bilan |
| `src/donnees/seances.ts` | réponse, cartes et position écrites d'un bloc, avant l'affichage de la correction |
| `src/ecrans/` | `Aujourdhui`, `Seance` (avec `lecon`, `epreuves`), `Moi`, `Donnees` |

`npm run parcours` joue l'unité entière dans Chromium, coupe le réseau en pleine séance et contrôle chaque écran.

## Parcours et exercices (Phase 4)

| Fichier de `src/domaine/` | Rôle |
|---|---|
| `parcours.ts` | état de chaque unité, dernière étape, erreurs à revoir |
| `bilan.ts` | tirage des 20 questions, note |
| `atelier.ts` | formes étudiées → exercices de conjugaison |
| `diagnostic.ts` | réponse fausse → nature de l'erreur et explication, ou rien |
| `maitrise.ts`, `quetes.ts` | recalculés depuis le journal |
| `natures.ts`, `grammaire.ts` | noms et définitions en français |

Bilan, défi, atelier et rattrapage sont des séances : même table, même reprise, champ `genre`.
Écrans : `Parcours`, `Unite`, `Atelier`, `Cahier`, `Bilan`, `Scene`.

## Lecture, recherche et notions (Phase 6)

| Fichier | Rôle |
|---|---|
| `src/domaine/lecture.ts` | dialogues et textes par unité, ouverture, meilleur résultat |
| `src/domaine/recherche.ts` | index et classement des résultats, avec les graphies de `comparer.ts` |
| `src/domaine/notions.ts` | état de chaque notion, prérequis et suites |
| `src/domaine/replique.ts` | réplique écrite → choix de la situation |
| `src/donnees/lecture.ts` | lecture terminée, demande de révision, erreur signalée |
| `src/ecrans/mots.tsx` | phrases à toucher et fiche de mot, communes aux leçons, au cahier, au lecteur et à la recherche |

Une demande (« À revoir bientôt ») reste active jusqu'à la prochaine réponse comptée de la carte : `demandesEnAttente` dans `journal.ts`.
Écrans : `Lire`, `Lecteur`, `Recherche`, `Notions`.
