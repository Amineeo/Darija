# Décisions

Elles priment sur `SPEC.md` en cas d'écart.

## Validées par l'utilisateur (Phase 0, 26 décembre 2026)

| Sujet | Décision |
|---|---|
| Niveau | Sait lire, mais n'a aucun vocabulaire. Remplace « ne lit pas l'arabe ». Lit l'alphabet arabe (confirmé) : l'arabe est mis en avant, le latin en appui |
| Relecteur | Aucun. Tout le contenu reste `a_relire`, aucun enregistrement par un proche prévu |
| Genre | L'application s'adresse à l'utilisateur au masculin ; l'autre forme est aussi enseignée |
| Téléphone | iPhone 16e, dernière version d'iOS |
| Orthographe | `chnou`, `koun`, `3end` ; jamais `o` ; autres formes acceptées à la saisie |
| Verbe `kan` | « il était / elle était » en expressions dans l'unité 2, le reste en A2 |
| Suite du contenu | Unités 6 à 8 écrites juste après la Phase 5 |
| Autres paramètres | Valeurs `[défaut]` de la section 0 confirmées |
| Révision unique par jour | S'applique aux éléments sortis de l'apprentissage ; les étapes d'apprentissage FSRS restent libres |
| 30 % de mots anciens | Unité 1 dispensée |
| `T/t`, `D/d`, `S/s` | Tolérés, sauf si la saisie est un autre mot du corpus |
| Ordre des unités | Celui de `content/curriculum.json` |

## Prises en Phase 1

| Décision | Raison |
|---|---|
| ts-fsrs 5.4.2 (Phase 2) | la version 6 exige Node 24 |
| TypeScript 6.0.3 | typescript-eslint n'accepte pas la version 7 |
| Dexie, ts-fsrs, PWA et Playwright installés à leur phase | pas de dépendance inutilisée |
| Scripts en TypeScript exécutés par Node | Node 22 le fait seul, sans dépendance |
| Statut d'unité `brouillon` | sinon le hook refuserait toute unité à moitié écrite |
| Temps `forme_courte` | présent sans `ka-`, nécessaire après `bghit` (`nchreb`) |
| `erreur_visee` accepte `vocabulaire` | toutes les erreurs ne sont pas grammaticales |
| Son `g` écrit ڭ en arabe | usage de DODa ; le tableau de la spécification montre گ |
| `npm run verifier` avant chaque envoi Git et sur GitHub | le hook de fin ne voit pas ce qui est déjà validé dans Git |
| `PROMPT.md` déplacé vers `docs/SPEC.md` | un seul exemplaire |
| Titres de notions en `a_relire` | ils contiennent du darija |

## Phase 1 bis

| Décision | Raison |
|---|---|
| Aperçus publiés sur GitHub Pages depuis la branche, dossier `/docs` | accord de l'utilisateur ; aucune fusion nécessaire |
| Mêmes couleurs grammaticales dans les trois directions | le code couleur ne dépend pas du style |
| **Direction Zellige** | choix de l'utilisateur |
| Préposition collée colorée seule, en arabe aussi | liaison des lettres vérifiée sur l'iPhone de l'utilisateur |
| Arabe en Noto Kufi Arabic | Alexandria n'a pas ڭ, qui se serait détaché du mot ; dessin très proche |
| Une partie de segment peut porter `arabe` et `francais_indices` | colorer la même préposition dans les trois lignes |
| Réponse à revoir en bleu | le rouge est réservé au verbe |
| Icônes `@phosphor-icons/core` | un seul jeu, embarqué, sans bibliothèque à l'exécution |
| Playwright 1.63.0 | version du navigateur installé dans la session cloud |
