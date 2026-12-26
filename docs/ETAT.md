# État du projet

**Phase 1 bis (design) terminée, en attente de validation.** Direction choisie : Zellige. Prochaine : Phase 2, révision espacée.

## Fait
- Phase 0 validée : voir `DECISIONS.md` et `ARCHITECTURE.md`.
- Projet React, TypeScript strict, Vite, Tailwind, Vitest, ESLint.
- Schémas Zod du contenu et validateur `content:validate`.
- `curriculum.json` (92 unités, aucune rédigée) et `grammaire.json` (44 notions).
- Phase 1 validée et fusionnée.
- Système de design : `DESIGN.md`, variables, composants, page `#/composants`, contrôle par `npm run captures`.
- DODa évalué : voir `SOURCES.md`.
- Hooks, sous-agents et skills de la section 14 ; les deux hooks ont été déclenchés en session réelle (JSON invalide refusé, test cassé bloquant une fois sans boucle).

## Reste
- Phases 2 à 10 (section 16 de `SPEC.md`).

## Commandes citées dans CLAUDE.md mais pas encore créées
- `relecture:export` et `relecture:import` : Phase 5.
- `audio:import` : Phase 7. `bilan` : Phase 8.

## Points connus
- GitHub Pages est réglé sur la branche de travail, dossier `/docs` (aperçus retirés). En Phase 3, passer Pages en mode « GitHub Actions ».
- `content/essais.json` ne sert qu'à la page des composants : jamais proposé à l'étude.
- Aucun composant n'est encore branché sur de vraies données.
- Safari iOS n'est pas testable en session cloud : seul Chromium est installé.
- `sources/` disparaît avec la machine : `npm run sources:telecharger`.
- Sans relecteur, le réglage « contenu validé seulement » n'affichera rien.
- Hugging Face est bloqué dans l'environnement cloud (utile en Phase 7 seulement).
- La règle « 25 exercices possibles par notion » sera contrôlée quand le générateur existera (Phase 4).
