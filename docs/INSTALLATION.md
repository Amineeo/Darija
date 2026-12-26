# Mettre en ligne et installer

Le dépôt et le site sont publics. La progression reste sur le téléphone : elle n'est jamais envoyée.

## 1. Régler la publication (une seule fois, avant la fusion)
Dans Safari, connecté à GitHub :
1. Ouvrir https://github.com/Amineeo/Darija/settings/pages (depuis le dépôt : **Settings**, puis **Pages**).
2. Sous **Build and deployment**, ouvrir le menu **Source** et choisir **GitHub Actions**. Rien d'autre à enregistrer.

## 2. Fusionner
**Fusionner dans `main` met l'application en ligne.** Ouvrir la pull request, toucher **Merge pull request**, puis **Confirm merge**. Compter quelques minutes ; l'avancement est dans l'onglet **Actions**, ligne « Publier ».

### Si « Publier » échoue à l'étape « deployer »
Le contenu n'est pas en cause : ce sont deux réglages de GitHub. Voici ce qui a débloqué la première mise en ligne, le 26 décembre 2026. À faire une seule fois.

1. **Autoriser la publication.** **Settings › Environments › github-pages**. Sous **Deployment branches and tags**, choisir **No restriction**.
2. **Réinitialiser la source de Pages.** **Settings › Pages**, sous **Build and deployment** :
   - menu **Source** : choisir **Deploy from a branch**, puis la branche **main**, puis **Save** ;
   - attendre que « pages build and deployment » soit terminé dans l'onglet **Actions** ;
   - revenir au menu **Source** et choisir **GitHub Actions**.
3. **Relancer « Publier » en dernier.** Onglet **Actions**, dernière ligne « Publier », puis **Re-run all jobs**. L'étape 2 met en ligne les fichiers bruts du dépôt, qui ne s'affichent pas : c'est « Publier » qui remet la vraie application.

## 3. Installer sur l'iPhone, avant de commencer
1. Ouvrir https://amineeo.github.io/Darija/ dans Safari.
2. Toucher **Partager**, puis **Sur l'écran d'accueil**, puis **Ajouter**.
3. Fermer Safari et ouvrir **Darija** depuis son icône. Toujours étudier depuis cette icône : Safari et l'application peuvent garder deux progressions séparées.

## 4. Essayer en mode avion
1. Ouvrir l'application et attendre « Prêt hors ligne » sur Aujourd'hui.
2. Fermer l'application, activer le mode avion, la rouvrir, faire une séance.
3. La fermer au milieu d'une question et la rouvrir : « Reprendre ma séance » doit revenir à la même question.

## 5. Sauvegarder
**Moi › Sauvegarder ou restaurer**. L'application le propose après 7 jours d'étude. Garder le fichier dans Fichiers ou iCloud Drive, jamais dans le dépôt.

## 6. Se le rappeler
Dans l'application **Rappels** d'Apple : nouveau rappel « Darija, 10 minutes », avec une heure et une répétition quotidienne.

## Mises à jour
« Mise à jour disponible » s'affiche sur Aujourd'hui, jamais pendant une séance. Toucher **Installer** : la progression est conservée.
