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
| `src/donnees/` | Dexie, migrations, sauvegarde (Phase 2) |
| `src/ui/`, `src/ecrans/` | composants, écrans |
| `src/pwa/` | cache, audio, mise à jour (Phase 3) |
| `scripts/` | validation, sources, puis relecture, audio, bilan |

## Base locale (Phase 2, version 1)

| Table | Clé | Index | Contenu |
|---|---|---|---|
| `journal` | id | instant, élément, séance, type | événements, ajout seul |
| `elements` | type + id + variante | échéance, état | état FSRS |
| `maitrise` | type + id | degré | degré 1 à 5, jours réussis |
| `unites` | id | statut | tests, étoiles, déblocage |
| `seances` | id | statut, début | file, position, graine |
| `recompenses` | id | type | points, badges, dirhams |
| `reglages` | clé | – | préférences |
| `signalements` | id | élément, date | erreurs signalées |
| `bilans` | id | date | bilans de 30 jours |
| `enregistrements` | id | élément | audio local |
| `copies_securite` | id | date | copie avant import |

Événements du journal : réponse, annulation, test d'unité, dépense, jour de gel, changement de réglage.
Champs d'une réponse : fin de la section 12 de `SPEC.md`.
