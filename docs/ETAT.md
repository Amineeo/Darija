# État du projet

**Phase 4 (parcours et exercices) validée le 26 décembre 2026.** Prochaine : Phase 5. Application en ligne : https://amineeo.github.io/Darija/

**La version 1 de la base est figée** : l'utilisateur y a sa vraie progression. Tout changement de `src/donnees/base.ts` ajoute une version et un test de migration.

## Fait
- Phases 0, 1, 1 bis, 2, 3 et 4 validées et fusionnées.
- Unité 1 « Saluer et se présenter » : 30 mots, 2 verbes, 3 notions, 5 leçons, 51 exercices, dialogue, texte, mise en situation. Vérifiée par le sous-agent, **pas par un locuteur** : tout est `a_relire`.
- Séance guidée : Aujourd'hui, leçons avec encadrés et code couleur, 9 types d'exercices, correction expliquée, reprise des erreurs, reprise exacte après fermeture, écran de fin.
- Points, série avec jours de gel, réglages, mode silencieux, sauvegarde.
- Application installable et utilisable hors ligne ; publiée à chaque fusion dans `main` (`.github/workflows/publier.yml`).
- Phase 4, sans changer la structure de la base (toujours version 1) :
  - onglet Parcours : chemin des étapes, écran d'unité, leçons à refaire, « Je connais déjà » ;
  - bilan sur 20 (5 compétences, questions renouvelées, 16 pour réussir), « Revoir mes erreurs », défi final en conversation ;
  - atelier de conjugaison, avec défi d'une minute ;
  - explication propre à chaque erreur ; après deux erreurs de même nature, rappel et exercices ciblés ;
  - exercices d'analyse et d'association ; quêtes du jour et de la semaine ; suite de bonnes réponses ;
  - « Mon cahier » (règles, verbes, mots), imprimable ;
  - le validateur exige 25 exercices possibles par notion, dans les trois familles.
- `tests/phase3.json` : progression fictive écrite par la version en ligne. Elle prouve qu'une mise à jour ne perd rien ; ne pas la régénérer.
- `npm run parcours` : unité entière, bilan raté puis réussi, défi, atelier et 4 séances de révision, sans réseau, à 390 et 360 px.

## Reste
- Phases 5 à 10 (section 16 de `SPEC.md`).
- Texte de l'unité 1 : rédigé, affiché en Phase 6.
- Dirhams, étoiles, niveaux, badges et récompense des quêtes : Phase 8.
- Exercices d'écoute, de dictée et d'oral : Phase 7, avec l'audio.

## Commandes citées dans CLAUDE.md mais pas encore créées
- `relecture:export` et `relecture:import` : Phase 5.
- `audio:import` : Phase 7. `bilan` : Phase 8.

## Points connus
- Le déploiement classique de GitHub (« pages build and deployment ») tourne encore à chaque fusion, à côté de « Publier » : le dernier fini l'emporte. Remettre Settings › Pages › Source sur « GitHub Actions ».
- Réglages GitHub Pages qui ont débloqué la publication : `INSTALLATION.md`, section 2.
- Partage et choix d'un fichier, installation, impression et mode avion non essayés sur iPhone : seul Chromium est disponible en session cloud.
- Phrases incertaines : champ `doute` dans le contenu, à montrer au relecteur en Phase 5.
- `content/essais.json` ne sert qu'à la page des composants : jamais proposé à l'étude.
- Le fichier JavaScript dépasse 500 ko (212 ko compressés), surtout du contenu : à découper par unité quand le contenu grandira.
- `sources/` disparaît avec la machine : `npm run sources:telecharger`.
- Hugging Face est bloqué dans l'environnement cloud (utile en Phase 7 seulement).
- Une sauvegarde faite après la Phase 4 (version 2) ne s'ouvre pas dans une version antérieure ; l'inverse fonctionne.
- L'atelier ne propose que le présent avec « je » et « tu » : c'est tout ce que l'unité 1 enseigne.
