# État du projet

**Phase 1 (socle) terminée, en attente de validation.** Prochaine : Phase 1 bis, trois directions visuelles.

## Fait
- Phase 0 validée : voir `DECISIONS.md` et `ARCHITECTURE.md`.
- Projet React, TypeScript strict, Vite, Tailwind, Vitest, ESLint.
- Schémas Zod du contenu et validateur `content:validate`.
- `curriculum.json` (92 unités, aucune rédigée) et `grammaire.json` (44 notions).
- DODa évalué : voir `SOURCES.md`.
- Hooks, sous-agents et skills de la section 14 ; les deux hooks ont été déclenchés en session réelle (JSON invalide refusé, test cassé bloquant une fois sans boucle).

## Reste
- Phase 1 bis, puis phases 2 à 10 (section 16 de `SPEC.md`).

## Commandes citées dans CLAUDE.md mais pas encore créées
- `relecture:export` et `relecture:import` : Phase 5.
- `audio:import` : Phase 7. `bilan` : Phase 8.

## Points connus
- Safari iOS n'est pas testable en session cloud : seul Chromium est installé.
- `sources/` disparaît avec la machine : `npm run sources:telecharger`.
- Sans relecteur, le réglage « contenu validé seulement » n'affichera rien.
- Hugging Face est bloqué dans l'environnement cloud (utile en Phase 7 seulement).
- La règle « 25 exercices possibles par notion » sera contrôlée quand le générateur existera (Phase 4).
