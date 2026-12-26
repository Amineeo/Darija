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
| `src/pwa/` | cache, audio, mise à jour (Phase 3) |
| `scripts/` | validation, sources, puis relecture, audio, bilan |

## Base locale (version 1, non publiée)

| Table | Clé | Index | Contenu |
|---|---|---|---|
| `journal` | rang | id, instant, type, éléments | événements, ajout seul (la base refuse toute modification) |
| `elements` | sorte + id + variante | échéance, état | état FSRS |
| `reglages` | clé | – | préférences, date de dernière sauvegarde |
| `copies_securite` | id | date | copie avant restauration |

À ajouter avec leur fonction : `seances`, `unites`, `maitrise`, `recompenses`, `signalements` (Phases 3 et 4), `enregistrements` (Phase 7), `bilans` (Phase 8).

Événements du journal : réponse, annulation, réglages ; puis test d'unité, dépense et jour de gel. Forme exacte : `src/schemas/progression.ts`.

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
