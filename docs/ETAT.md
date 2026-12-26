# État du projet

**Phase 3 (première version utilisable) terminée, en attente de validation et d'accord pour la mise en ligne.** Prochaine : Phase 4.

## Fait
- Phases 0, 1, 1 bis et 2 validées et fusionnées.
- Unité 1 « Saluer et se présenter » : 30 mots, 2 verbes, 3 notions, 5 leçons, 51 exercices, dialogue, texte, mise en situation. Vérifiée par le sous-agent, **pas par un locuteur** : tout est `a_relire`.
- Séance guidée : Aujourd'hui, leçons avec encadrés et code couleur, 9 types d'exercices, correction expliquée, reprise des erreurs, reprise exacte après fermeture, écran de fin.
- Points, série avec jours de gel, réglages, mode silencieux, sauvegarde.
- Application installable et utilisable hors ligne ; publication automatique prête (`.github/workflows/publier.yml`).
- `npm run parcours` : l'unité entière jouée dans Chromium, sans réseau, à 390 et 360 px, plus 4 séances de révision.

## À faire par l'utilisateur
- Suivre `INSTALLATION.md` : régler Pages, fusionner, installer, essayer en mode avion sur l'iPhone.

## Reste
- Phases 4 à 10 (section 16 de `SPEC.md`).
- Texte et mise en situation de l'unité 1 : rédigés, affichés en Phase 6.
- Exercices d'écoute, de dictée et d'oral : Phase 7, avec l'audio.

## Commandes citées dans CLAUDE.md mais pas encore créées
- `relecture:export` et `relecture:import` : Phase 5.
- `audio:import` : Phase 7. `bilan` : Phase 8.

## Points connus
- Dès la mise en ligne, la version 1 de la base Dexie est figée : tout changement passe par une migration.
- Publication jamais exécutée : elle ne démarre qu'à la première fusion. Le build pour `/Darija/` a été joué en local.
- Partage et choix d'un fichier, installation et mode avion non essayés sur iPhone : seul Chromium est disponible en session cloud.
- Phrases incertaines : champ `doute` dans le contenu, à montrer au relecteur en Phase 5.
- `content/essais.json` ne sert qu'à la page des composants : jamais proposé à l'étude.
- Le fichier JavaScript dépasse 500 ko (194 ko compressés), surtout du contenu : à découper par unité quand le contenu grandira.
- `sources/` disparaît avec la machine : `npm run sources:telecharger`.
- Hugging Face est bloqué dans l'environnement cloud (utile en Phase 7 seulement).
- La règle « 25 exercices possibles par notion » sera contrôlée quand le générateur existera (Phase 4).
