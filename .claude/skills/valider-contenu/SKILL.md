---
name: valider-contenu
description: Contrôle la validité technique et linguistique du contenu darija. À utiliser après une modification de /content ou avant un déploiement.
argument-hint: "[id-unite, facultatif]"
---
Périmètre : $ARGUMENTS (sans argument, tout `/content`).

1. Exécute `npm run content:validate` et corrige les erreurs techniques.
2. Lance `relecteur-darija` sur le périmètre.
3. Corrige uniquement les fautes certaines (référence cassée, faute de frappe, translittération non conforme). Une forme incertaine est écartée ou, si elle est indispensable, accompagnée d'une courte note visible.
4. Rends compte : formes écartées, notes ajoutées, audios manquants. Ne demande aucune relecture à l'utilisateur.

Tu ne peux pas attribuer le statut `valide` : tout le contenu reste `a_relire`.
