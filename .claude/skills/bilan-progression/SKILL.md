---
name: bilan-progression
description: Analyse un export progression.json de l'application, identifie les points faibles et propose des exercices ciblés.
argument-hint: "[chemin du fichier progression]"
disable-model-invocation: true
---
Analyse : $ARGUMENTS (sans argument, prends le fichier joint à la conversation, à copier dans `progression/`, sinon le plus récent de ce dossier).

1. Exécute `npm run bilan -- <fichier>`. Le script valide le fichier et calcule les chiffres. N'estime aucun chiffre toi-même.
2. Si l'historique contient moins de 7 jours ou de 200 réponses, dis que les conclusions sont fragiles.
3. Présente en une page : régularité, rétention réelle comparée à la cible, 10 mots les plus ratés, notions et types d'exercices faibles, écart entre comprendre et produire, confusions récurrentes visibles dans les réponses saisies.
4. Distingue une vraie lacune d'un contenu défectueux : un mot toujours raté ou souvent signalé peut être mal traduit. Liste ces cas à part.
5. Propose au plus 3 priorités, avec pour chacune une action : exercices ciblés, réglage du quota, ou prochaine unité. **Attends mon accord.**
6. Après accord, fais créer les exercices par `concepteur-exercices`, contrôle avec `relecteur-darija`, puis exécute `npm run content:validate`.
7. Enregistre le bilan dans `docs/bilans/AAAA-MM-JJ.md` et compare-le au précédent. Ne déploie pas.
