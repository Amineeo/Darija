# État du projet

**Phase 2 (révision espacée) terminée, en attente de validation.** Prochaine : Phase 3, première version utilisable.

## Fait
- Phase 0 validée : voir `DECISIONS.md` et `ARCHITECTURE.md`.
- Projet React, TypeScript strict, Vite, Tailwind, Vitest, ESLint.
- Schémas Zod du contenu et validateur `content:validate`.
- `curriculum.json` (92 unités, aucune rédigée) et `grammaire.json` (44 notions).
- Phases 1 et 1 bis validées et fusionnées.
- Phase 2 : planification FSRS, journal, file du jour, base Dexie, annulation, sauvegarde et restauration, écran `#/donnees`. Aucun mot n'existe encore : le moteur n'est essayé que par les tests.
- Système de design : `DESIGN.md`, variables, composants, page `#/composants`, contrôle par `npm run captures`.
- DODa évalué : voir `SOURCES.md`.
- Hooks, sous-agents et skills de la section 14 ; les deux hooks ont été déclenchés en session réelle (JSON invalide refusé, test cassé bloquant une fois sans boucle).

## Reste
- Phases 3 à 10 (section 16 de `SPEC.md`).

## Commandes citées dans CLAUDE.md mais pas encore créées
- `relecture:export` et `relecture:import` : Phase 5.
- `audio:import` : Phase 7. `bilan` : Phase 8.

## Points connus
- GitHub Pages est réglé sur la branche de travail, dossier `/docs` (aperçus retirés). En Phase 3, passer Pages en mode « GitHub Actions ».
- `content/essais.json` ne sert qu'à la page des composants : jamais proposé à l'étude.
- La base n'est pas encore publiée : sa version 1 peut changer jusqu'au déploiement de la Phase 3, plus après.
- Phase 3 : brancher `lireFile` sur le contenu (`aDecouvrir`, `disponible`), créer la table `seances`, limiter les cartes à 20 %, ajouter `retention`, quota et minutes à l'écran des réglages.
- Partage de fichier et choix d'un fichier non essayés sur iPhone.
- `npm test` dure environ 5 s, dont la simulation de 180 jours.
- Safari iOS n'est pas testable en session cloud : seul Chromium est installé.
- `sources/` disparaît avec la machine : `npm run sources:telecharger`.
- Sans relecteur, le réglage « contenu validé seulement » n'affichera rien.
- Hugging Face est bloqué dans l'environnement cloud (utile en Phase 7 seulement).
- La règle « 25 exercices possibles par notion » sera contrôlée quand le générateur existera (Phase 4).
