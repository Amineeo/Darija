---
name: valider-contenu
description: Contrôle la validité technique et linguistique du contenu darija et prépare la relecture humaine. À utiliser après une modification de /content ou avant un déploiement.
argument-hint: "[id-unite, facultatif]"
---
Périmètre : $ARGUMENTS (sans argument, tout `/content`).

1. Exécute `npm run content:validate` et corrige les erreurs techniques.
2. Lance `relecteur-darija` sur le périmètre.
3. Corrige uniquement les fautes certaines (référence cassée, faute de frappe, translittération non conforme). Toute question de langue va dans `doute`.
4. Exécute `npm run relecture:export` sur le périmètre.
5. Rends compte : entrées `valide`, `a_relire`, `rejete`, doutes ouverts, audios manquants.

Tu ne peux pas attribuer le statut `valide` : seul l'import d'une relecture humaine le fait.
