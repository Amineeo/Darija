# Recette (Phase 10, 26 décembre 2026)

Les 23 critères de la section 18 de `SPEC.md`. « Navigateur » veut dire Chromium en taille de téléphone : aucun iPhone n'a servi en session cloud. « iPhone » veut dire les essais faits par l'utilisateur sur le sien le 26 décembre 2026 : **tout est OK**.

| # | Critère | Résultat | Preuve |
|---|---|---|---|
| 1 | Installation propre | Vérifié | dépôt cloné à neuf, `npm ci`, `npm run verifier` réussi |
| 2 | Mode avion | Vérifié, navigateur et iPhone | 8 unités jouées et 30 écrans rechargés, réseau coupé ; installation et mode avion réels : essais 1 et 2 |
| 3 | Une main, 360 px, reprise, mode silencieux | Vérifié, navigateur et iPhone | aucun défilement horizontal à 360 px, y compris en « Très grande » ; reprise à la même question, hors ligne ; `phase7.test.ts` pour le mode silencieux ; à une main, reprise et mode silencieux réels : essais 2, 3 et 5 |
| 4 | Deux cartes par mot, tests de la section 9 | Vérifié | `journal`, `fsrs`, `file`, `matiere`, `donnees` (`.test.ts`) |
| 5 | Simulation de 180 jours | Vérifié | `simulation.test.ts` |
| 6 | Sauvegarde, effacement, restauration | Vérifié | `donnees.test.ts` : état identique ; sauvegarde dans Fichiers et choix du fichier sur iPhone : essai 6 |
| 7 | Mise à jour sans perte | Vérifié dans le navigateur | de la version en ligne à celle-ci : 2 138 réponses et 356 cartes identiques, séance reprise hors ligne ; sauvegardes des Phases 3, 5 et 7 relues par les tests |
| 8 | 79 % ferme, 80 % ouvre | Vérifié | `phase4.test.ts` |
| 9 | Correction tolérante | Vérifié | `comparer.test.ts` : 58 tests, paires d'une seule consonne comprises |
| 10 | Hooks | Vérifié | essayé dans une copie : JSON invalide signalé ; test rouge bloquant une fois, sans boucle |
| 11 | Aucune entrée `valide`, aucune mention de relecture | Vérifié | recherche dans `content/` et `src/` ; `valider.test.ts` refuse une entrée validée puis modifiée |
| 12 | Pas d'écoute sans audio, pas de synthèse vocale | Vérifié | validateur, `phase7.test.ts`, recherche dans le code |
| 13 | Source et licence | Vérifié | les 1 708 entrées ont une source, exigée par le validateur ; licences dans `SOURCES.md` |
| 14 | Ni clé ni progression dans Git, aucun tiers | Vérifié | tout l'historique parcouru : seules des progressions fictives de test ; aucune requête externe pendant les parcours |
| 15 | Lighthouse mobile : 90 et 95 | Vérifié sur l'accueil seulement | accueil : performance 93 à 96 (74 à 76 avant correction), accessibilité 100. **Sous 90 en ouverture directe et sans cache** : Parcours 84 à 85, unité 83 à 85 |
| 16 | 30 séances : cartes ≤ 20 %, grammaire ≥ 30 % | Vérifié | `recette.test.ts` : cartes 4 à 9,5 %, grammaire et conjugaison 33 à 39 %. C'est un total : une séance courte isolée peut avoir moins de grammaire |
| 17 | Matière minimale, phrases différentes | Vérifié, avec une limite | `recette.test.ts` : 12 phrases, 3 erreurs et 25 exercices par notion ; 10 phrases ou plus par verbe initial. Limite : dans l'unité 8, le passé de `fTer`, le passé et l'impératif de `Tiyyeb` n'ont qu'une phrase chacun |
| 18 | Erreurs de conjugaison expliquées | Vérifié | `diagnostic.test.ts` : 26 tests |
| 19 | Captures, système de design | Vérifié | écrans contrôlés par mesure en clair et en sombre, planches regardées ; `design.test.ts` |
| 20 | Récompenses exactes après restauration | Vérifié | `bilan.test.ts` |
| 21 | Phrases segmentées, mêmes repères | Vérifié | validateur ; couleur et trait mesurés sur 30 écrans, clair et sombre |
| 22 | Trois vues, couleur jamais révélatrice | Vérifié | navigateur et `recette.test.ts` |
| 23 | Encadrés et cahier | Vérifié | `recette.test.ts` |

**Hors critères, non vérifié : la justesse du darija.** Aucun locuteur n'a relu le contenu ni écouté les enregistrements.

## Défauts trouvés et corrigés
- Accueil lent à la première ouverture : il s'affiche maintenant avant le reste du contenu. Contrepartie, mesurée avec 2 138 réponses et un processeur ralenti quatre fois, application déjà installée : accueil en 1,1 s comme avant, mais première question en 2,9 s au lieu de 2,4 s si l'on touche « Commencer » aussitôt.
- Les leçons sur la négation ne l'encadraient pas en vue « Essentiel ».
- « il n'y a pas » s'affichait en quatre petits cadres au lieu d'un.
- En taille « Très grande », les touches « 3 7 9 5 ch gh » dépassaient de l'écran.
- En révision, la correction citait toujours la première ligne de la règle, parfois hors sujet (« il » pour une phrase avec « elle ») : elle cite la règle entière.
- Titres mal emboîtés sur les pages de notion, pour un lecteur d'écran.
- Des tests justes échouaient quand la machine était chargée.

## Essais sur l'iPhone
Faits par l'utilisateur le 26 décembre 2026 : tout est OK.

1. Installer depuis Safari, ouvrir depuis l'icône.
2. Mode avion, puis une séance entière, à une main.
3. Fermer au milieu d'une question, rouvrir : même question.
4. Écouter une phrase, puis s'enregistrer.
5. Activer le mode silencieux : plus aucun exercice de son.
6. Sauvegarder dans Fichiers, puis toucher « Restaurer une sauvegarde » et vérifier que le fichier se choisit. Ne pas confirmer.
