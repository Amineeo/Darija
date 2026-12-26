# Darija : règles permanentes

PWA personnelle d'apprentissage du darija marocain. Francophone, A1 vers B2, hors ligne, mobile.
Spécification : `docs/SPEC.md`. Avancement : `docs/ETAT.md`. Décisions : `docs/DECISIONS.md`.

## Au début de chaque session
1. Lire `docs/ETAT.md`, puis seulement les sections utiles de `docs/SPEC.md`.
2. Vérifier que `main` contient la phase précédente. Si `node_modules` est absent, exécuter `npm ci`, sans quoi les hooks ne contrôlent rien.
3. Annoncer la phase en cours et la prochaine action.

## Commandes
- `npm run dev` : lancer en local
- `npm test` : tests unitaires, une seule exécution
- `npm run content:validate` : valider tout `/content`
- `npm run verifier` : types, lint, tests, contenu, build
- `npm run captures -- <dossier> [route…]` : photographier et contrôler les écrans du build
- `npm run parcours -- <dossier>` : jouer l'unité entière dans le navigateur, sans réseau
- `npm run parcours:suivi -- <dossier>` : jouer le test de positionnement, le bilan et les décors
- `npm run bilan -- <fichier>` : chiffres d'un export de progression
- `npm run simuler -- <dossier> [jours]` : fabriquer une progression fictive
- `npm run relecture:export` / `npm run relecture:import` : reportées, pas de relecture humaine pour l'instant
- `npm run audio:import -- <dossier ou archive.zip>` : importer des enregistrements nommés par identifiant

## Interdits
- Écrire `"review_status": "valide"` ou modifier `content/relectures.json`.
- Demander une relecture à l'utilisateur, ou afficher le statut de relecture dans l'application.
- Renommer ou réutiliser un identifiant de contenu.
- Modifier une migration Dexie déjà publiée, ou effacer des données de progression.
- Présenter une forme d'arabe standard comme du darija, ou une forme incertaine comme sûre : l'écarter, ou, si elle est indispensable, l'accompagner d'une courte note visible.
- Utiliser une synthèse vocale.
- Écrire du contenu linguistique dans `/src`.
- Désactiver un test ou un hook pour faire passer une étape.
- Fusionner dans `main` ou déployer sans accord explicite.
- Mettre dans Git un export de progression, une sauvegarde ou une clé.

## Qualité
- La leçon guidée prime sur les cartes : au plus 20 % de cartes à retourner par séance.
- Code couleur grammatical identique partout : verbe rouge, préposition orange, connecteur violet, avec un second repère.
- Design : uniquement les variables et composants de `docs/DESIGN.md`. Regarder des captures en clair et en sombre avant de déclarer un écran terminé.
- TypeScript strict, pas de `any`. Logique métier en fonctions pures dans `src/domaine/`, horloge et hasard injectés.
- Interface en français, cibles tactiles de 44 px, arabe en `dir="rtl" lang="ary"`.
- Une information manquante donne lieu à une question, jamais à une supposition silencieuse.

## Session depuis le téléphone (`CLAUDE_CODE_REMOTE=true`)
Appliquer la section 3 bis de `docs/SPEC.md` : pousser la branche avant de s'arrêter, ne jamais demander à l'utilisateur de lancer une commande, montrer des captures, répondre court.

## Fin d'étape
Exécuter `npm run verifier`, mettre à jour `docs/ETAT.md`, puis rendre compte : fait, lien ou commande pour l'essayer, testé (avec résultat), à vérifier par l'utilisateur, reste à faire. Attendre la validation.
