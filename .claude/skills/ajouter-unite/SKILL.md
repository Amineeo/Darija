---
name: ajouter-unite
description: Crée une nouvelle unité complète du parcours de darija, prête à être relue.
argument-hint: "[id-unite ou thème] [niveau]"
disable-model-invocation: true
---
Crée l'unité demandée : $ARGUMENTS

1. Lis `docs/TRANSLITTERATION.md`, `docs/SOURCES.md`, `content/curriculum.json` et les deux unités précédentes. Si le thème ou le niveau est ambigu, pose la question.
2. Présente un plan : objectif communicatif, liste des mots (arabe, latin, français, source), point de grammaire, 2 verbes, sujet du dialogue, du texte et de la situation. Vérifie l'absence de doublons avec le contenu existant. **Attends mon accord.**
3. Cherche chaque mot dans `sources/` avant d'utiliser tes connaissances. Renseigne `source` et `doute`.
4. Écris les fichiers de l'unité, tous en `a_relire`.
5. Délègue les exercices au sous-agent `concepteur-exercices`.
6. Fais contrôler l'ensemble par `relecteur-darija`. Corrige les erreurs certaines ; reporte les autres dans `doute`.
7. Exécute `npm run content:validate`, puis `npm run relecture:export -- <id-unite>`.
8. Rends compte : volume, provenance des mots, liste des doutes, audios manquants, fichier à envoyer au relecteur. Ne déploie pas.
