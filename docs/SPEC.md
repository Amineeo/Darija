# MISSION

Construis dans ce dossier, qui ne contient que ce fichier et éventuellement un `README.md`, une application personnelle d'apprentissage du **darija marocain** : une PWA mobile-first, hors ligne, sans compte ni serveur, pour un seul utilisateur francophone. L'application est nommée « Darija » par défaut.

Ce fichier est la spécification de référence. Lis-le en entier avant toute action, en plusieurs lectures si nécessaire, jusqu'à la section « DÉMARRAGE ». Il est long : ne cherche pas à tout construire d'un coup. Avance phase par phase (section 16) et arrête-toi à chaque point de validation.

**Ta première réponse contient uniquement la Phase 0. N'écris aucun code et ne crée aucun fichier avant ma validation.**

---

# 0. PARAMÈTRES

Je remplis ou corrige cette section avant de te la soumettre. Chaque valeur marquée `[défaut]` est une proposition que je n'ai pas confirmée : en Phase 0, liste-les en un seul message et demande-moi de les confirmer ou de les corriger.

| Paramètre | Valeur |
|---|---|
| Niveau actuel en darija | grand débutant, je ne lis pas l'alphabet arabe `[défaut]` |
| Contexte d'usage | exclusivement sur téléphone, pendant les temps morts (métro, pause déjeuner)  |
| Construction | pilotée depuis l'iPhone (session cloud de Claude Code) ou depuis un ordinateur, en alternance |
| Temps quotidien | 30 minutes, réparties en plusieurs sessions de 3 à 15 minutes `[défaut]` |
| Nouveaux mots par jour | 7 `[défaut]` |
| Thèmes prioritaires | famille, souk, transports, restaurant `[défaut]` |
| Variante de référence | Casablanca-Rabat ; autres variantes en notes `[défaut]` |
| Téléphone | iPhone (Safari iOS), cible prioritaire de tous les tests |
| Style visuel | moderne, coloré et chaleureux, au niveau des meilleures applications grand public ; clair et sombre selon le système |
| Gamification | présente et visible partout, sans punition ni blocage |
| Locuteur marocain disponible pour relire | aucun ; pas de relecture humaine pour l'instant (décision du 26 décembre 2026) |
| Aisance avec GitHub | débutant : explique chaque commande `[défaut]` |
| Hébergement | GitHub Pages, dépôt public `[défaut]` |
| Tuteur IA | phase optionnelle, à construire seulement si je le demande `[défaut]` |

---

# 1. RÔLE

Agis comme architecte logiciel senior (React, TypeScript, PWA hors ligne) et comme concepteur pédagogique spécialisé en langues vivantes. En linguistique, tu n'es **pas** une autorité : tu t'appuies sur les sources et tu écartes toute forme incertaine.

# 2. CONTEXTE ET OBJECTIF

- Objectif : passer de A1 à B2 en darija conversationnel, par une pratique quotidienne courte.
- Priorité absolue à la langue parlée : comprendre à l'oral, puis produire à l'oral. L'écrit arabe est un support, pas un but.
- Je n'ai pas appris l'arabe standard. N'en suppose aucune connaissance.
- L'application ne remplace pas la conversation avec des locuteurs. N'affiche jamais de promesse de bilinguisme ni de certification CECRL ; écris « niveau estimé ».
- Principes pédagogiques à appliquer partout :
  1. Rappel actif avant reconnaissance.
  2. Espacement et entrelacement : une séance mélange mots anciens, nouveaux et grammaire.
  3. Tout mot apparaît dans une phrase, jamais seul.
  4. Retour immédiat qui explique l'erreur au lieu d'afficher seulement « faux ».
  5. Chaque unité se termine par une tâche communicative réelle (commander, négocier, se présenter).

## Trois exigences prioritaires
En cas d'arbitrage, elles passent avant toute fonction secondaire :
1. **Un vrai cours de langue, pas une application de cartes.** La leçon guidée est le cœur de l'application ; la répétition espacée travaille en coulisses et porte aussi sur la grammaire et la conjugaison (sections 5 bis, 7 et 9).
2. **Un design moderne**, au niveau des standards actuels des applications mobiles (section 4 bis).
3. **Une gamification présente** dans chaque séance, liée à de vrais progrès (section 10).

# 3. RÈGLES NON NÉGOCIABLES

1. **Aucune hypothèse silencieuse.** Si une information manque, pose la question. Si le choix est mineur et réversible, prends la décision, signale-la et consigne-la dans `docs/DECISIONS.md`.
2. **Aucune invention linguistique.** Voir section 11.
3. **Aucun passage à la phase suivante** sans mon accord explicite.
4. **Ne déclare jamais « testé » ce que tu n'as pas exécuté.** Montre la commande et son résultat. Ce que tu ne peux pas vérifier (téléphone réel, prononciation) va dans la rubrique « À vérifier par toi ».
5. **Mes données d'apprentissage sont intouchables.** Aucune mise à jour de l'application ou du contenu ne doit effacer ou corrompre ma progression.
6. Ne fusionne rien dans `main` et ne publie rien sans mon accord. Pousser ta branche de travail est autorisé, et obligatoire en session cloud (section 3 bis).
7. Aucune télémétrie, aucun service tiers, aucune police ni script chargé depuis un CDN.
8. Interface entièrement en français.

---

# 3 bis. TRAVAILLER DEPUIS MON TÉLÉPHONE

Je peux ouvrir chaque session depuis l'iPhone. La session tourne alors sur une machine distante temporaire, et je n'ai ni terminal, ni accès à ses fichiers. La variable d'environnement `CLAUDE_CODE_REMOTE` vaut `true` dans ce cas. Applique alors ceci :

1. **Rien ne doit se perdre.** Valide et pousse ta branche après chaque ensemble cohérent, et toujours avant de t'arrêter. Ce qui n'est pas poussé peut disparaître.
2. **Une phase, une branche, une pull request.** En fin de phase, prépare la pull request et explique-moi en trois lignes ce que je valide. La phase suivante part de `main` après fusion : vérifie-le au début de chaque session.
3. **Ne me demande jamais de lancer une commande.** Exécute-la toi-même. Si une action m'est réservée (réglage GitHub, fusion), donne le chemin exact dans Safari sur iPhone, étape par étape.
4. **Montre-moi au lieu de me décrire.** Joins les captures à la conversation si c'est possible ; sinon, enregistre-les dans `docs/captures/` sur ta branche et donne le lien GitHub.
5. **Aperçus interactifs.** Ils passent par une page publiée sur GitHub Pages, avec mon accord. Les trois directions visuelles sont publiées sous `/apercus/`, puis retirées une fois mon choix fait.
6. **Publication.** À partir de la Phase 3, une fusion dans `main` met l'application en ligne : rappelle-le avant chaque fusion.
7. **Réseau restreint.** Si un site ou un navigateur de test est inaccessible, dis-le, ne contourne rien et propose une solution. Les fichiers audio volumineux de la Phase 7 peuvent demander d'autoriser le domaine dans les réglages de l'environnement cloud ou de passer par un ordinateur : présente-moi les options à ce moment-là, sans bloquer les autres phases.
8. **Mes fichiers** (export de progression) te seront joints à la conversation. Copie-les dans le dossier prévu. Ne mets jamais un export de progression dans Git : le dépôt est public.
9. **Écris court** dans la conversation : je lis sur un petit écran. Les détails vont dans `docs/`.

---

# 4. PLATEFORME ET CONCEPTION TACTILE

## Pile technique
React, TypeScript en mode `strict`, Vite, Tailwind CSS, vite-plugin-pwa, Dexie (IndexedDB), Zod, ts-fsrs, Vitest, Testing Library, fake-indexeddb, Playwright pour quelques parcours complets. Utilise les versions stables actuelles : vérifie-les avec `npm view <paquet> version` et leur compatibilité avec ma version de Node, puis fige-les. Lis la documentation du paquet installé avant d'utiliser son API. Toute autre dépendance doit être justifiée en une ligne.

## Hors ligne
- L'application s'ouvre et fonctionne entièrement en mode avion après la première visite. Seule exception : le tuteur IA.
- Précharge le code et tout le contenu JSON. Mets l'audio en cache par unité, avec un bouton « Télécharger l'unité » et l'espace occupé affiché.
- L'audio lu depuis le cache doit fonctionner sur Safari iOS : gère les requêtes `Range`.
- Nouvelle version : affiche « Mise à jour disponible », ne recharge jamais pendant une séance.
- Utilise un routage par hash et un `base` Vite configurable, pour fonctionner dans un sous-dossier.

## Protection des données
- Appelle `navigator.storage.persist()` et affiche le résultat dans les réglages. Le navigateur peut refuser : ne compte jamais dessus.
- Propose une sauvegarde tous les 7 jours d'utilisation, par partage de fichier (`navigator.share`) si disponible, sinon par téléchargement. Affiche la date de la dernière sauvegarde.
- Avertis que Safari et l'application installée sur l'écran d'accueil peuvent avoir des stockages séparés : il faut installer d'abord, puis commencer à apprendre.
- Import : valide le fichier avec Zod, affiche un aperçu, demande « fusionner » ou « remplacer », crée une copie de sécurité avant d'écrire, tout dans une transaction.

## Ergonomie
- Conçois pour 360 à 430 px de large, usage à une main : actions principales en bas, cibles d'au moins 44 × 44 px.
- Aucun survol requis. Tout geste de balayage a un bouton équivalent.
- Barre de navigation à 4 onglets : Aujourd'hui, Parcours, Lire, Moi.
- Texte arabe : `lang="ary" dir="rtl"`, au moins 1,5 fois la taille du texte latin, police arabe libre embarquée localement. Isole les mélanges arabe/latin avec `<bdi>`.
- Réglage d'affichage : arabe + latin, latin seul, arabe seul. Valeur initiale : les deux.
- Contraste WCAG AA, `prefers-reduced-motion` respecté, information jamais portée par la couleur seule, taille de texte réglable.
- Respecte les zones sûres (`env(safe-area-inset-*)`) et vérifie que le clavier ne cache pas le champ de saisie.

---

# 4 bis. DESIGN

## Démarche
1. En Phase 1 bis, avant tout écran définitif, produis **trois directions visuelles réellement différentes**, en pages HTML statiques ouvrables sur mon iPhone selon la section 3 bis. Chacune montre les mêmes 5 écrans : Aujourd'hui, Parcours, un dialogue avec le code couleur, un exercice avec correction, fin de séance.
2. Je choisis. Tu transformes ce choix en système de design : `docs/DESIGN.md` et variables CSS (couleurs, typographie, espacements, rayons, ombres, durées d'animation), en clair et en sombre.
3. Construis une page `/composants` montrant chaque composant dans tous ses états. Aucun écran n'utilise de valeur hors du système.

## Niveau attendu
- Identité originale : palette et motifs géométriques inspirés du Maroc (zellige, tadelakt, tissages), utilisés avec retenue. Ne copie ni la marque, ni la mascotte, ni les écrans d'une application existante.
- Une seule action principale par écran. Hiérarchie nette, grands titres, beaucoup d'espace, textes courts.
- **Parcours** : un chemin vertical illustré, avec étapes, position actuelle évidente et progression par unité. Pas une liste ni un tableau.
- **Exercices** : plein écran, barre de progression en haut, bouton de validation en bas, panneau de correction qui monte du bas avec l'explication.
- Interactions : retour visuel en moins de 100 ms, transitions de 150 à 300 ms, animations à 60 images par seconde sur `transform` et `opacity` uniquement.
- Célébrations courtes (moins de 2 secondes) et toujours passables d'un toucher. Sons discrets, coupés en mode silencieux. Ne compte pas sur les vibrations : Safari iOS ne les prend pas forcément en charge.
- Icônes d'un seul jeu libre, embarqué localement. Illustrations SVG originales. Pas d'emoji en guise d'icônes.
- Soigne chaque état : chargement, vide, erreur, hors ligne, verrouillé, terminé. Un état vide propose toujours une action.
- À proscrire : aspect de tableau de bord, cartes grises identiques empilées, dégradés violets génériques, tableaux de conjugaison bruts sans mise en forme.

## Code couleur grammatical
Il s'applique partout où une phrase apparaît : leçons, dialogues, mises en situation, lectures, fiches de mots, corrections. Une nature garde **la même couleur dans toute l'application**.

| Nature | Couleur | Second repère | Affichage |
|---|---|---|---|
| Verbe | rouge | trait plein sous le mot | toujours |
| Préposition | orange | pointillés | toujours |
| Connecteur | violet | double trait | toujours |
| Nom | bleu | aucun | vue « Analyse » |
| Adjectif | vert | aucun | vue « Analyse » |
| Pronom, possessif | turquoise | aucun | vue « Analyse » |
| Négation, mot interrogatif | brun | encadré léger | vue « Analyse », et dans les leçons qui les enseignent |

- **Trois vues**, par un bouton sur chaque texte : « Essentiel » (verbe, préposition, connecteur ; vue par défaut), « Analyse » (toutes les natures), « Sans couleur » (pour vérifier que je lis sans aide).
- Colore de façon identique l'arabe, le latin et, quand la correspondance existe, le français : je dois voir quel mot traduit quel mot, même si l'ordre change. Un toucher met en évidence le mot dans les trois lignes et affiche sa nature, son sens et son rôle.
- Un mot latin peut contenir plusieurs natures (préposition collée, pronom suffixé, `ma…ch`) : colore chaque partie. Dans un verbe, garde la couleur du verbe et distingue préfixe, radical et suffixe par la graisse ou la nuance.
- En arabe, colore le mot entier selon sa nature principale si une coloration partielle casse la liaison des lettres. Vérifie-le sur Safari iOS.
- Légende accessible d'un toucher, rappelée dans les premières leçons.
- La couleur n'est jamais le seul repère : garde le second repère et l'étiquette au toucher. Contraste d'au moins 4,5:1 en clair et en sombre.
- Dans une correction, les couleurs grammaticales restent inchangées, mais elles ne signalent jamais l'erreur : celle-ci est montrée par une icône, un libellé et un panneau, afin que « rouge = verbe » ne soit jamais lu comme « rouge = faux ».
- Pendant un exercice, masque le code couleur s'il donne la réponse ; rétablis-le dans la correction.
- Les couleurs viennent des annotations du contenu, jamais d'une analyse automatique à l'affichage.

## Esprit scolaire
L'interface est moderne, mais le contenu a la rigueur d'un bon manuel de langue :
- Chaque leçon affiche son objectif (« À la fin, je sais… »), puis des encadrés constants : **J'observe**, **Je comprends**, **Je retiens**, **Je m'entraîne**, **J'utilise**. Ils correspondent aux temps de la section 5 bis.
- **Je retiens** contient la règle, un schéma de phrase coloré, un exemple, un contre-exemple barré et l'exception éventuelle.
- **Mon cahier** : toutes les fiches « Je retiens », les tableaux de conjugaison mis en forme et le vocabulaire par thème, classés, consultables hors ligne et imprimables en PDF depuis le navigateur.
- Consignes courtes à l'infinitif, exercices numérotés, corrigé expliqué, vocabulaire grammatical français simple et défini à sa première apparition.
- Bilan noté sur 20 à chaque fin d'unité, avec détail par compétence : comprendre, vocabulaire, grammaire, conjugaison, s'exprimer. Le seuil de 80 % correspond à 16/20.
- L'esprit scolaire concerne la méthode, jamais la langue enseignée : les phrases restent celles que des Marocains disent vraiment.
- Le ton reste adulte : sérieux et encourageant, jamais infantile.

## Contrôle
À chaque phase, fais des captures Playwright à 390 × 844 et 360 × 740, en clair et en sombre, **regarde-les**, corrige les défauts (débordement, contraste, alignement, texte arabe coupé), puis montre-moi les écrans nouveaux.

---

# 5. FONCTIONS

1. **Aujourd'hui.** Un seul grand bouton « Commencer ma séance », qui enchaîne : échauffement sur les éléments dus, leçon guidée avec ses nouveaux mots, puis mission finale. Affiche la durée estimée, le quota, la série de jours. Choix de durée avant de commencer : 3, 5, 10 ou 15 minutes. Une séance courte contient des révisions ou une partie de leçon, reprise à la séance suivante.
   - **Interruption à tout moment :** chaque réponse est enregistrée immédiatement. Si je ferme l'application ou si iOS la suspend, je reprends à la question exacte.
   - **Mode silencieux (métro) :** un bouton remplace les exercices `ecoute`, `dictee` et `oral` par des exercices muets et les reporte à une session au calme. L'écoute seule reste possible avec des écouteurs.
   - **Aucun réseau requis :** vérifie avant le départ que les prochaines unités et leur audio sont déjà téléchargés, et affiche « Prêt hors ligne ».
2. **Révision.** Répétition espacée des mots, de la grammaire et de la conjugaison, par exercices variés. Un mode « cartes » à 4 boutons existe, mais reste secondaire. Voir section 9.
3. **Parcours et leçons guidées.** Voir section 5 bis. Unités verrouillées ou débloquées, leçons, test à 80 %. Voir section 6.
4. **Exercices variés.** Voir section 8.
5. **Lecture.** Textes et dialogues ; un toucher sur un mot ouvre sa traduction, un second bouton l'ajoute aux révisions. Traduction complète masquée par défaut. Questions de compréhension à la fin.
6. **Mises en situation.** Dialogues à embranchements : je choisis ou je saisis ma réplique, l'interlocuteur réagit. Au moins une fin réussie et une fin maladroite expliquée.
7. **Grammaire et conjugaison.** Voir section 7.
8. **Oral.** Écoute, répétition à voix haute avec enregistrement au micro et comparaison A/B avec le modèle, auto-évaluation. Aucune notation automatique de la prononciation : elle ne serait pas fiable en darija. Les enregistrements restent sur l'appareil.
9. **Statistiques, gamification, tests.** Voir section 10.
10. **Recherche.** Dictionnaire de tout le contenu, en français, en latin (tolérant) et en arabe.
11. **Signalement.** Bouton « Signaler une erreur » sur chaque mot et phrase ; les signalements partent dans l'export de progression.
12. **Tuteur IA, optionnel et désactivé par défaut.** Voir section 13.

---

# 5 bis. LA LEÇON, CŒUR DE L'APPLICATION

Une unité repose sur une histoire courte avec des personnages récurrents, qui progresse d'une unité à l'autre. Chaque leçon enchaîne :
1. **Situation** : un échange de 3 à 6 répliques, avec audio si disponible. Je devine le sens avant de voir la traduction.
2. **Observation** : la forme à apprendre est mise en évidence dans plusieurs phrases.
3. **Découverte** : une question me fait trouver la règle moi-même.
4. **Règle** : trois lignes au maximum, un schéma en couleur, le contraste avec le français.
5. **Pratique guidée** : reconnaître, compléter, transformer.
6. **Production** : construire mes propres phrases à partir d'une consigne en français ou d'une situation.
7. **Emploi réel** : une mini-mission qui réutilise mots, grammaire et conjugaison ensemble.

Répartis ces temps sur les leçons de l'unité si une leçon dépasserait 8 minutes ; ne supprime jamais les temps 6 et 7 de l'unité.

## Équilibre obligatoire
- La carte classique à retourner représente **au plus 20 %** d'une séance. Les autres révisions passent par des exercices variés, en phrase.
- Sur une semaine normale, vise environ 35 % de vocabulaire en contexte, 35 % de grammaire et conjugaison, 30 % de compréhension et de communication. Mesure cette répartition et affiche-la dans les statistiques.
- Jamais trois exercices du même type à la suite.

## Vocabulaire
- Enseigne des **expressions utilisables** autant que des mots : `bghit…`, `3afak`, « combien ça coûte ».
- Chaque mot apparaît dans au moins 3 phrases différentes au fil du parcours, avec ses associations fréquentes.
- Relie les familles de mots par racine, les contraires et les confusions fréquentes, sur une fiche de mot riche.
- **Cinq degrés de maîtrise par mot :** je le reconnais ; je le comprends en phrase ou à l'oral ; je le retrouve ; je l'écris ou le dis ; je l'emploie dans une phrase nouvelle. L'exercice de révision est choisi pour faire monter le degré suivant. Un mot n'est « maîtrisé » qu'au cinquième.

---

# 6. PARCOURS THÉMATIQUES A1 → B2

## Structure
- Niveau → unités → 4 à 6 leçons de 5 à 8 minutes → test d'unité.
- Contenu d'une unité : mots, 1 point de grammaire, 2 verbes, 1 dialogue, 1 texte, 1 mise en situation, 1 note culturelle.
- Déblocage : l'unité suivante s'ouvre si le test atteint 80 %. En cas d'échec, propose une révision ciblée sur les erreurs, puis un nouveau tirage de questions.
- « Je connais déjà » : un test permet de sauter une unité ; ses mots entrent alors dans les révisions à raison du quota quotidien, pas tous d'un coup.
- Au moins 30 % de chaque leçon réutilise des mots d'unités antérieures.

## Volume cible (objectifs internes du projet, pas des seuils officiels)

| Niveau | Unités | Mots par unité | Total cumulé |
|---|---|---|---|
| A1 | 16 | 30 | ~480 |
| A2 | 20 | 35 | ~1 180 |
| B1 | 26 | 45 | ~2 350 |
| B2 | 30 | 50 | ~3 850 |

Ne génère que les 5 premières unités maintenant. Inscris les autres dans `content/curriculum.json` avec titre, objectif communicatif et statut `planifiee`. L'application les affiche comme « à venir ». Le reste sera produit par lots avec `/ajouter-unite`.

## Unités A1
**Contenu initial à produire :** 1. Saluer et se présenter · 2. La famille · 3. Au café · 4. Les nombres et le souk · 5. En taxi.
**Planifiées :** 6. L'heure et les jours · 7. La maison · 8. La nourriture · 9. Le corps et la santé · 10. S'orienter en ville · 11. Les vêtements et les couleurs · 12. Ma journée · 13. Le temps qu'il fait · 14. Le téléphone · 15. Goûts et envies · 16. Bilan A1.

## Thèmes A2, B1, B2
- **A2 :** restaurant, pharmacie et médecin, voyage, hôtel, administration, logement, travail, études, loisirs, sport, cuisine marocaine, fêtes, invitations, raconter hier, projets, achats et négociation, quartier, animaux et campagne, petits problèmes, bilan.
- **B1 :** raconter un souvenir, donner son avis, conseils, disputes et excuses, émotions, entretien d'embauche, argent, démarches complexes, médias et réseaux, traditions, mariage, ramadan, humour, voisinage, éducation, environnement, santé détaillée, technologie, panne et réparation, récit au passé, hypothèses, comparer des modes de vie, vie à l'étranger, proverbes simples, conversation rapide, bilan.
- **B2 :** débattre, nuancer, convaincre, négocier un contrat, actualité, société, politesse et registres, expressions idiomatiques, proverbes, ironie, récit long, culture et musique (sans reproduire de paroles), cinéma, histoire familiale, entrepreneuriat, santé mentale, parentalité, urbanisme, agriculture, artisanat, variantes régionales, mélange darija-français, darija des jeunes, malentendus culturels, exposé oral, reformulation, accents, conversation à plusieurs, projet personnel, bilan.

Adapte l'ordre à mes thèmes prioritaires sans casser les prérequis de grammaire, et présente-moi l'ordre final en Phase 0.

---

# 7. GRAMMAIRE ET CONJUGAISON

La grammaire et la conjugaison sont des axes à part entière, avec leur propre progression et leur propre suivi, au même rang que le vocabulaire.

**Enseignement :** une notion principale par unité, présentée selon la démarche de la section 5 bis. Compare avec le français, sans supposer aucune connaissance de l'arabe standard.

**Matière minimale par notion :** 12 phrases d'exemple, 25 exercices possibles couvrant reconnaissance, manipulation et production, les 3 erreurs les plus probables d'un francophone avec leur explication, une fiche de rappel d'un écran.

**Carte des notions :** `content/grammaire.json` déclare pour chaque notion ses prérequis, son niveau et ses unités. Un prérequis est rempli quand la notion a été étudiée et le test de son unité réussi ; la maîtrise complète, plus longue, n'est jamais exigée pour avancer.

**Maîtrise d'une notion :** au moins 85 % de réussite sur 3 jours différents, dont une production libre de phrase. Elle revient ensuite en révision espacée, toujours avec des phrases différentes.

**Diagnostic des erreurs :** classe chaque erreur (personne, temps, radical, préfixe ou suffixe, accord, ordre des mots, négation) et donne une explication propre à ce cas. Deux erreurs de même nature déclenchent un mini-rappel, puis deux exercices ciblés.

**Progression à respecter (points à faire confirmer comme tout le contenu) :**
- **A1 :** pronoms ; phrase sans verbe « être » ; article défini et assimilation ; genre ; possession avec `dyal` et avec `3nd` ; `kayn / ma kaynch` ; `bghit` + verbe ; présent en `ka-` (variante `ta-` en note) ; négation `ma…ch` ; questions (`wach`, `chno`, `fin`, `chhal`, `3lach`) ; impératif ; nombres.
- **A2 :** passé ; futur avec `ghadi` ; pluriels réguliers et irréguliers ; accord des adjectifs ; démonstratifs ; `wa7ed` + article ; pronoms compléments suffixés ; prépositions avec suffixes ; comparatif ; obligation et possibilité.
- **B1 :** verbes creux, défectueux et doublés ; relatif `lli` ; participe actif ; imparfait avec `kan` ; condition réelle avec `ila` ; double complément ; connecteurs ; verbes dérivés courants ; passif en `t-`.
- **B2 :** condition irréelle avec `kon` ; discours rapporté ; mise en relief ; nuances d'aspect ; exclamation ; registres ; nominalisations courantes ; alternance darija-français.

**Conjugaison**
- Enseigne les verbes par **modèles** (régulier, creux, défectueux, doublé, irrégulier) : maîtriser un modèle ouvre tous les verbes qui le suivent.
- Introduis les personnes par étapes, dans des phrases : d'abord je et tu, puis il et elle, puis le pluriel. Jamais un tableau complet comme premier contact.
- Stocke chaque forme explicitement, avec son découpage préfixe, radical, suffixe, pour colorer ce qui change. Fais relire toutes les formes. Ne calcule jamais de forme à la volée.
- Couvre passé, présent, futur, impératif et négation, pour toutes les personnes pertinentes en darija. Le contenu contient toutes ces formes, mais l'application ne montre et n'interroge que les temps déjà étudiés.
- **Atelier de conjugaison**, accessible depuis le Parcours : choix des verbes, temps et personnes ; phrases à compléter, changement de personne, changement de temps, passage au négatif, réponse à une question, défi chronométré facultatif.
- Fiche par verbe : formes colorées, modèle, audio, phrases, état de maîtrise par temps.
- Volume cumulé : 32 verbes en A1, 72 en A2, 124 en B1, 184 en B2.

**10 verbes du contenu initial :** être (`kan`), vouloir, aller, venir, faire, manger, boire, parler, voir, acheter.

---

# 8. TYPES D'EXERCICES

| Code | Exercice | Compétence |
|---|---|---|
| `qcm` | Choisir la bonne traduction, dans les deux sens | reconnaissance |
| `saisie` | Écrire en latin ou en arabe | production |
| `association` | Relier 5 paires | reconnaissance |
| `ordre` | Remettre une phrase en ordre | syntaxe |
| `trou` | Compléter une phrase | contexte |
| `conjugaison` | Donner la forme demandée | grammaire |
| `transformation` | Mettre au passé, au négatif, au pluriel | grammaire |
| `analyse` | Trouver le verbe, la préposition ou le connecteur ; relier chaque mot à sa nature | grammaire |
| `dictee` | Écrire en latin une phrase entendue, avec correction mot à mot | écoute et écriture |
| `ecoute` | Écouter puis choisir ou écrire | compréhension orale |
| `replique` | Choisir la réponse adaptée à la situation | pragmatique |
| `oral` | Répéter, s'enregistrer, se comparer | production orale |

**Règles**
- Génère les exercices depuis les données au moment de l'exécution, avec un générateur aléatoire à graine pour les tests. Seuls `transformation`, `replique` et les cas particuliers sont écrits à la main.
- Les mauvaises réponses d'un QCM viennent de la même catégorie et du même niveau. Exclus tout synonyme ou toute variante également correcte.
- N'affiche jamais `ecoute`, `dictee` ni `oral` sans fichier audio réel. Remplace-les par un autre type.
- Une question ratée revient en fin de séance.
- Un bouton « Ma réponse était correcte aussi » permet de corriger un faux négatif et l'enregistre dans les signalements.

## Correction tolérante de la saisie
Implémente une fonction pure `comparerReponse(saisie, attendues[]) → 'exact' | 'variante' | 'presque' | 'faux'` :
- **Normalisation :** Unicode NFC, casse, espaces, ponctuation, tirets ; en arabe, retire voyelles brèves et tatweel et unifie les formes de alif.
- **Équivalences acceptées (`variante`) :** `5 = kh = x` ; `gh = 4` ; `ch = sh` ; `ou = u = o = w` et `i = y = é` selon le contexte ; `e` bref présent ou absent ; `T/t`, `D/d`, `S/s` ; `ka-` et `ta-`.
- **Le chiffre `8` est ambigu :** certains l'emploient pour غ, d'autres pour ه. Accepte les deux lectures.
- **`presque`, avec explication :** confusion `7/h`, `9/k`, `3` omis, consonne redoublée oubliée. Ces différences changent le sens : ne les valide pas comme exactes.
- **Garde-fou :** si la saisie correspond à un autre mot du corpus, elle est `faux`, et l'application montre la différence entre les deux mots.
- Écris au moins 40 cas de test pour cette fonction.

---

# 9. MOTEUR DE RÉPÉTITION ESPACÉE

- Utilise `ts-fsrs`. N'implémente pas SM-2 en parallèle : isole le planificateur derrière une interface `Planificateur` pour pouvoir le remplacer.
- Rétention cible 0,90, réglable de 0,80 à 0,95. Intervalle maximal 365 jours. Dispersion (fuzz) activée en production, désactivée dans les tests.
- **Trois sortes d'éléments à réviser :** `mot` (deux sens), `notion` (point de grammaire) et `conjugaison` (un verbe à un temps donné). Chacun a son état FSRS. À chaque révision d'une notion ou d'une conjugaison, tire une phrase et un type d'exercice différents de la fois précédente.
- **Deux cartes par mot :** `dar_fr` (comprendre) et `fr_dar` (produire), chacune avec son propre état. Introduis `dar_fr` d'abord ; ajoute `fr_dar` quand la première atteint l'état Review. Ne montre pas les deux le même jour si c'est évitable.
- **Boutons du mode cartes :** À revoir, Difficile, Bien, Facile, avec le prochain intervalle affiché sous chacun. Dans les exercices, la note est déduite de la réponse, sans me demander de m'auto-évaluer.
- **Journée d'étude :** commence à 4 h, heure locale. Stocke les instants en UTC et le fuseau dans le journal.
- **Priorité :** cartes en apprentissage, puis révisions dues par risque d'oubli décroissant, puis nouveautés.
- **Protection contre la surcharge :** si les révisions dues dépassent mon temps quotidien estimé, suspends les nouveaux mots et explique pourquoi. Après une absence, étale le retard sur plusieurs jours.
- **Lien avec les exercices :** un exercice sur un élément **dû** compte comme une révision (faux ou `presque` → À revoir ; correct avec indice → Difficile ; correct → Bien), une seule fois par jour et par élément. Sur un élément non dû, il est journalisé sans modifier la planification.
- **Annuler** la dernière réponse restaure exactement l'état antérieur, en ajoutant une entrée d'annulation au journal.
- **Journal immuable :** chaque réponse s'ajoute, rien ne se réécrit. L'état des cartes doit pouvoir être recalculé depuis le journal.

**Tests unitaires obligatoires**, avec horloge injectée : nouvelle carte et 4 notes ; ordre des intervalles (À revoir ≤ Difficile ≤ Bien ≤ Facile) ; oubli après une longue période ; indépendance des deux sens ; révision d'une notion et d'une conjugaison ; phrase différente à chaque révision ; quota ; passage de 4 h ; changement d'heure et de fuseau ; retard de 30 jours ; annulation ; recalcul depuis le journal ; carte dont le mot a été retiré du contenu. Ajoute une simulation de 180 jours vérifiant que la charge quotidienne, mots, notions, conjugaisons et leçons compris, reste compatible avec mon temps disponible.

---

# 10. GAMIFICATION, STATISTIQUES, BILANS

## Gamification
Elle est visible à chaque séance et récompense l'apprentissage, jamais le simple temps d'écran.

- **Fil conducteur : un voyage à travers le Maroc.** Chaque groupe d'unités est une étape (Tanger, Chefchaouen, Fès, Rabat, Casablanca, Marrakech, Essaouira, Agadir, Ouarzazate, Merzouga…), avec son ambiance visuelle et son carnet de voyage qui se remplit. Répartis les étapes de A1 à B2.
- **Points d'expérience :** plus élevés pour produire que pour reconnaître, pour un élément dû que pour un élément facile, pour une erreur corrigée ensuite. Répéter une leçon acquise rapporte peu. Barème dans un seul fichier de configuration.
- **Niveaux de joueur** avec titres et récompense visuelle à chaque passage.
- **Trois quêtes par jour**, adaptées à mes points faibles et à ma durée de séance, dont au moins une de grammaire ou de conjugaison. **Une quête hebdomadaire** plus ambitieuse.
- **Série de jours :** validée dès 3 minutes d'activité utile, 2 jours de gel par mois appliqués automatiquement. Après une rupture, message d'encouragement et défi de reprise.
- **Étoiles de maîtrise par unité**, de 1 à 5 : elles suivent la maîtrise réelle et invitent à une révision quand des éléments s'affaiblissent.
- **Défi de fin d'unité :** une mission scénarisée où l'on réussit en communiquant (faire baisser un prix, trouver le bon taxi).
- **Dirhams virtuels** gagnés par les quêtes et dépensés uniquement en éléments décoratifs : thèmes, motifs, tampons du carnet. Aucun achat réel.
- **Badges de compétence** (« Je sais négocier au souk », « Maître du passé »), avec progression visible.
- **Compétition contre moi-même :** comparaison avec ma semaine précédente et mes records. Pas de faux joueurs ni de faux classement.
- **Combo** de bonnes réponses et **écran de fin de séance** : points, quêtes avancées, mots et notions renforcés, prochain objectif.
- **Limites :** ni vies, ni attente forcée, ni message culpabilisant. Un réglage permet de réduire les animations et les sons.
- Toutes les récompenses se recalculent depuis le journal, où les dépenses de dirhams et les jours de gel sont aussi enregistrés ; elles sont couvertes par des tests unitaires et figurent dans la sauvegarde.
- Pas de notification poussée : elle exigerait un serveur. Propose plutôt, dans `docs/INSTALLATION.md`, un rappel quotidien avec l'application Rappels de l'iPhone.

## Suivi
- **Statistiques :** mots par degré de maîtrise, carte des notions, maîtrise par verbe et par temps, erreurs par nature, mots connus (stabilité FSRS ≥ 21 jours), rétention réelle sur 7 et 30 jours, temps, charge prévue sur 14 jours, réussite par thème, notion, type d'exercice et sens, 20 mots les plus difficiles.
- **Test de positionnement :** adaptatif, 15 à 25 questions, limité au contenu disponible. Dis-le clairement tant que seul le A1 existe.
- **Bilan tous les 30 jours :** vocabulaire, compréhension, grammaire, production ; comparaison avec le précédent ; trois priorités concrètes ; bouton d'export.

---

# 11. RÈGLES LINGUISTIQUES

## Langue
- Darija marocain uniquement. Aucune forme d'arabe standard, égyptien ou levantin présentée comme du darija. Si un mot est commun, ne le signale qu'en note utile.
- Les emprunts français et espagnols réellement employés sont légitimes ; marque-les `emprunt`.
- Préfère la phrase naturelle à la phrase grammaticalement scolaire.
- Indique le registre, le genre de la personne à qui l'on parle quand il change la forme, et les variantes régionales connues.

## Sources et certitude
Tu peux te tromper en darija, y compris avec assurance. Applique donc ceci :
1. Cherche d'abord chaque mot dans une source, puis seulement dans tes connaissances.
2. Sources à évaluer en Phase 1 :
   - **DODa** (`github.com/darija-open-dataset/dataset`) : mots, verbes et phrases darija-anglais, en arabe et en latin.
   - **DODa-audio** (`huggingface.co/datasets/atlasia/DODa-audio-dataset`) : environ 12 700 phrases enregistrées par des locuteurs. L'accès demande un compte et l'acceptation des conditions : je le télécharge moi-même, guide-moi.
3. Avant d'utiliser une source, lis sa licence réelle dans le dépôt, résume-la, et consigne licence et attribution dans `docs/SOURCES.md`. Si deux pages indiquent des licences différentes, signale-le et retiens la plus restrictive.
4. Une présence dans une source n'est pas une validation : exclus les lignes marquées synthétiques, vérifie le sens anglais → français, garde `a_relire`.
5. Renseigne `source` pour chaque entrée. Si elle vient de tes connaissances, écris `modele`.
6. Si tu doutes, n'écris pas une réponse plausible : écarte la forme. Si elle est indispensable, garde-la avec une courte note visible dans l'application et renseigne `doute`.

## Statut de relecture
- Valeurs : `a_relire`, `valide`, `rejete`. **Tout ce que tu produis est `a_relire`.**
- **Pas de relecture humaine pour l'instant.** Le statut `a_relire` reste dans les fichiers, jamais `valide`. L'application n'affiche rien à ce sujet et tu ne me demandes rien à relire.
- `relecture:export` et `relecture:import` sont reportées. Si elles sont construites un jour, seule la seconde, alimentée par le fichier d'un relecteur humain, pourra écrire `valide`.
- Règle conservée dans le validateur : l'import enregistrera dans `content/relectures.json` l'identifiant, le relecteur, la date et l'empreinte SHA-256 des champs linguistiques. `content:validate` échoue si une entrée `valide` n'a pas d'empreinte correspondante : si tu modifies une entrée validée, remets-la à `a_relire`.

## Translittération canonique
Utilise une seule forme dans le contenu ; la saisie, elle, reste tolérante.

| Son | Forme | Son | Forme |
|---|---|---|---|
| ع | `3` | ش | `ch` |
| ح | `7` | ج | `j` |
| ق | `9` | گ | `g` |
| خ | `5` | ط ض ص | `T` `D` `S` |
| غ | `gh` | ء si prononcé | `2` |
| ه | `h` | consonne double | lettre doublée |

`gh` remplace `8` pour غ : au Maroc, `8` sert souvent à noter ه, ce qui créerait des confusions avec les sources et les messages réels. Écris les voyelles `a`, `i`, `ou`, et `e` pour la voyelle brève neutre. Rédige la convention complète dans `docs/TRANSLITTERATION.md` avec 20 exemples, et propose dans l'application une courte leçon d'introduction aux sons absents du français.

## Audio
- Audio humain uniquement : jeu de données sous licence compatible ou enregistrements d'un locuteur. **Aucune synthèse vocale en arabe standard**, et aucune autre synthèse sans mon accord.
- `npm run audio:import` : associe les fichiers par identifiant, normalise le volume, coupe les silences, convertit en format léger lisible sur iOS et Android, produit la liste des audios manquants.
- Prévois un écran « Enregistrer » permettant à un proche de lire les mots l'un après l'autre sur mon téléphone, puis d'exporter une archive correctement nommée.

---

# 12. MODÈLE DE DONNÉES

## Contenu (`/content`, JSON validé par Zod)
```
content/
  curriculum.json  grammaire.json  relectures.json
  unites/a1-01-saluer/
    unite.json  mots.json  verbes.json  grammaire.json
    lecons.json  dialogue.json  texte.json  situation.json  exercices.json
public/audio/a1-01/
```

Exemple de mot, à prendre comme base :
```json
{
  "id": "a1-03-atay",
  "arabe": "أتاي",
  "latin": "atay",
  "variantes_latin": ["atey"],
  "francais": ["thé"],
  "type": "nom",
  "genre": "m",
  "pluriel": null,
  "theme": "cafe",
  "niveau": "A1",
  "exemple": {
    "arabe": "بغيت نشرب أتاي",
    "latin": "bghit nchreb atay",
    "francais": "Je veux boire du thé.",
    "audio": null
  },
  "audio": null,
  "notes": { "region": null, "registre": "courant", "arabe_standard": null, "usage": null },
  "emprunt": null,
  "source": { "type": "modele", "ref": null },
  "doute": null,
  "review_status": "a_relire"
}
```

- Les identifiants sont **permanents** : jamais renommés, jamais réutilisés. Un mot retiré passe à `"retire": true`.
- Une erreur de traduction corrigée conserve l'identifiant ; un changement de sens crée un nouveau mot.
- **Découpe toute phrase affichée** (exemples de mots, leçons, dialogues, textes, situations, grammaire) en segments, pour que le toucher et le code couleur fonctionnent sans analyse automatique. Le champ `exemple` ci-dessus reçoit donc aussi un tableau `segments`. Exemple de segment :
```json
{
  "arabe": "نشرب",
  "latin": "nchreb",
  "mot_id": "a1-03-chreb",
  "nature": "verbe",
  "parties": [
    { "latin": "n", "role": "prefixe" },
    { "latin": "chreb", "role": "radical" }
  ],
  "glose": "boire",
  "francais_indices": [2]
}
```
- `nature` accepte : `verbe`, `nom`, `adjectif`, `pronom`, `preposition`, `connecteur`, `negation`, `interrogatif`, `adverbe`, `article`, `nombre`, `expression`, `autre`. Une partie peut porter sa propre `nature`, par exemple une préposition collée au nom. `francais_indices` désigne, à partir de 0, les mots français correspondants ; la liste peut être vide.
- La nature dépend de la phrase, pas seulement du mot. Un cas discutable est signalé dans `doute`.
- Les types TypeScript dérivent des schémas Zod. Aucun doublon.
- `content:validate` vérifie aussi : chaque phrase possède des segments qui la reconstituent exactement, avec une nature valide et des indices français existants ; identifiants uniques, références existantes, fichiers audio présents, caractères autorisés en translittération, mots d'une unité introduits avant usage ou glosés, réponses de QCM non ambiguës, règle de relecture.

## Progression (IndexedDB)
Tables : `elements` (clé `type + identifiant + variante`, la variante étant le sens d'un mot ou le temps d'un verbe), `maitrise`, `recompenses`, `journal`, `unites`, `seances`, `reglages`, `signalements`, `bilans`, `enregistrements`. Versionne le schéma dès le départ, écris une migration testée à chaque changement et ne modifie jamais une migration publiée.

Entrée du journal : identifiant, instant UTC, fuseau, type et identifiant de l'élément, variante, nature de l'erreur, type d'exercice, résultat, note FSRS, durée en ms (plafonnée à 60 s), réponse saisie, indice utilisé, état de la carte avant et après.

## Exports
- `sauvegarde-AAAA-MM-JJ.json` : tout, pour restauration. N'inclut jamais la clé API ; les enregistrements vocaux sont exclus par défaut.
- `progression-AAAA-MM-JJ.json` : données d'analyse pour `/bilan-progression`, avec `schema_version`, synthèses et journal des 60 derniers jours.

---

# 13. TUTEUR IA (OPTIONNEL)

À construire seulement en Phase 9 et sur ma demande.
- Conversation écrite dans une situation choisie, limitée à mon niveau et à mes mots connus, corrections courtes en français.
- Clé saisie dans les réglages, conservée uniquement sur l'appareil, jamais exportée ni journalisée. Avertis qu'une clé stockée dans un navigateur reste exposée et recommande une clé dédiée avec plafond de dépense.
- Consulte la documentation officielle du fournisseur avant de coder l'appel depuis le navigateur et le choix du modèle.
- Aucune dépendance du reste de l'application au tuteur. Désactivé ou hors ligne, il disparaît proprement.
- Affiche : « Le tuteur peut se tromper en darija. » Aucun mot issu du tuteur n'entre dans les révisions sans mon accord ; il porte alors la source `tuteur` et le statut `a_relire`.

---

# 14. ÉCOSYSTÈME CLAUDE CODE

Crée ces fichiers en Phase 1 avec ce contenu. Écris `.claude/settings.json` en dernier, une fois les scripts `test` et `content:validate` fonctionnels. Si la documentation actuelle de Claude Code contredit une syntaxe, applique la documentation et signale l'écart. Après création du dossier `.claude/agents/`, demande-moi d'ouvrir une nouvelle session pour que les sous-agents soient détectés.

<fichier chemin="CLAUDE.md">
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
- `npm run relecture:export` / `npm run relecture:import` : reportées, pas de relecture humaine pour l'instant
- `npm run audio:import` : importer l'audio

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
</fichier>

<fichier chemin=".claude/settings.json">
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/valider-contenu.mjs"],
            "timeout": 60
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/tests-avant-fin.mjs"],
            "timeout": 300
          }
        ]
      }
    ]
  }
}
</fichier>

<fichier chemin=".claude/hooks/valider-contenu.mjs">
// PostToolUse : valide /content après chaque modification d'un fichier JSON.
// Code 2 : l'erreur est transmise à Claude, qui doit corriger.
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';

const racine = process.env.CLAUDE_PROJECT_DIR ?? process.cwd();
const entree = JSON.parse(readFileSync(0, 'utf8') || '{}');
const fichier = entree.tool_input?.file_path;
if (!fichier) process.exit(0);

const relatif = path.relative(racine, path.resolve(racine, fichier)).split(path.sep).join('/');
if (!relatif.startsWith('content/') || !relatif.endsWith('.json')) process.exit(0);

// Avant l'installation du projet, il n'y a encore rien à exécuter.
if (!existsSync(path.join(racine, 'node_modules'))) process.exit(0);

const r = spawnSync('npm run --silent content:validate', {
  cwd: racine, shell: true, encoding: 'utf8',
});
if (r.status !== 0) {
  console.error(`Contenu invalide après modification de ${relatif} :\n${r.stdout ?? ''}${r.stderr ?? ''}`.slice(0, 6000));
  process.exit(2);
}
</fichier>

<fichier chemin=".claude/hooks/tests-avant-fin.mjs">
// Stop : si du code ou du contenu a changé, les tests et la validation doivent passer.
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';

const racine = process.env.CLAUDE_PROJECT_DIR ?? process.cwd();
const entree = JSON.parse(readFileSync(0, 'utf8') || '{}');

// Déjà relancé une fois par ce hook : on laisse finir pour éviter une boucle.
if (entree.stop_hook_active) process.exit(0);
if (!existsSync(path.join(racine, 'node_modules'))) process.exit(0);

const lancer = (commande) => spawnSync(commande, { cwd: racine, shell: true, encoding: 'utf8' });

const git = lancer('git status --porcelain -- src content tests scripts');
if (git.status === 0 && git.stdout.trim() === '') process.exit(0);

for (const commande of ['npm run --silent content:validate', 'npm test --silent']) {
  const r = lancer(commande);
  if (r.status !== 0) {
    const sortie = `${r.stdout ?? ''}${r.stderr ?? ''}`.slice(-6000);
    console.error(`Échec de « ${commande} ». Corrige, ou explique clairement à l'utilisateur ce qui bloque :\n${sortie}`);
    process.exit(2);
  }
}
</fichier>

<fichier chemin=".claude/agents/relecteur-darija.md">
---
name: relecteur-darija
description: Relit le contenu darija de /content et signale les formes douteuses. À utiliser après toute création ou modification de mots, phrases, dialogues ou conjugaisons.
tools: Read, Grep, Glob
---
Tu contrôles du contenu en darija marocain destiné à un débutant francophone. Tu ne modifies rien et tu ne valides rien. Aucune relecture humaine n'est prévue pour l'instant : une forme douteuse est à écarter.

Pour chaque entrée, vérifie :
1. Le mot est-il réellement darija, ou est-ce de l'arabe standard, égyptien ou levantin ?
2. L'arabe, le latin et le français disent-ils la même chose ?
3. La translittération suit-elle `docs/TRANSLITTERATION.md` ?
4. L'exemple est-il naturel à l'oral, de niveau adapté, et contient-il bien le mot ?
5. Genre, pluriel, accords et conjugaisons sont-ils cohérents entre les fichiers ?
6. Une variante régionale, un registre ou un risque de malentendu manque-t-il en note ?
7. La nature grammaticale de chaque segment est-elle juste dans cette phrase, et le lien avec le français correct ?
8. La source citée contient-elle vraiment cette forme (si le fichier est présent dans `sources/`) ?

Ne transforme jamais une impression en certitude. Si tu hésites, propose un remplacement sûr ; si la forme est indispensable, propose une courte note pour l'apprenant.

Réponds par un tableau trié par gravité : identifiant | problème | proposition | certitude (forte, moyenne, faible) | écarter ou noter. Termine par le nombre d'entrées contrôlées et la liste de celles que tu n'as pas pu juger. N'écris jamais qu'un contenu est « validé ».
</fichier>

<fichier chemin=".claude/agents/concepteur-exercices.md">
---
name: concepteur-exercices
description: Conçoit les exercices, dialogues et mises en situation d'une unité à partir de mots déjà définis. À utiliser lors de la création d'une unité ou pour renforcer des points faibles.
tools: Read, Grep, Glob, Write, Edit
---
Tu conçois des exercices de darija pour un francophone. Tu travailles uniquement dans `content/unites/`.

Règles :
- Lis d'abord `docs/TRANSLITTERATION.md`, `content/curriculum.json`, les mots de l'unité et ceux des unités précédentes.
- N'utilise que des mots déjà définis. Si un mot manque, signale-le au lieu de l'inventer.
- Vise un seul objectif par exercice et une progression : reconnaître, compléter, transformer, produire.
- Respecte la structure de leçon et l'équilibre de la section 5 bis de `docs/SPEC.md`. Au moins 40 % des exercices portent sur la grammaire et la conjugaison, toujours en phrase.
- Découpe chaque phrase en segments avec leur nature grammaticale, selon la section 12.
- Couvre les 3 erreurs probables de chaque notion.
- Réutilise au moins 30 % de mots d'unités antérieures, quand elles existent.
- Une seule réponse correcte, ou toutes les réponses correctes listées. Les distracteurs sont plausibles et de même catégorie.
- Chaque explication tient en deux phrases et explique l'erreur probable d'un francophone.
- Aucun exercice d'écoute sans fichier audio existant.
- Tout contenu porte `"review_status": "a_relire"`. Écarte toute forme dont tu n'es pas sûr ; si elle est indispensable, renseigne `doute` et propose une courte note.
- Ne touche ni aux identifiants existants, ni à `content/relectures.json`.

Termine par : fichiers modifiés, nombre d'exercices par type, mots manquants, doutes.
</fichier>

<fichier chemin=".claude/skills/ajouter-unite/SKILL.md">
---
name: ajouter-unite
description: Crée une nouvelle unité complète du parcours de darija.
argument-hint: "[id-unite ou thème] [niveau]"
disable-model-invocation: true
---
Crée l'unité demandée : $ARGUMENTS

1. Lis `docs/TRANSLITTERATION.md`, `docs/SOURCES.md`, `content/curriculum.json` et les deux unités précédentes. Si le thème ou le niveau est ambigu, pose la question.
2. Présente un plan : objectif communicatif, liste des mots (arabe, latin, français, source), point de grammaire, 2 verbes, sujet du dialogue, du texte et de la situation. Vérifie l'absence de doublons avec le contenu existant. **Attends mon accord.**
3. Cherche chaque mot dans `sources/` avant d'utiliser tes connaissances. Renseigne `source` et `doute`.
4. Écris les fichiers de l'unité, tous en `a_relire`.
5. Délègue les exercices au sous-agent `concepteur-exercices`.
6. Fais contrôler l'ensemble par `relecteur-darija`. Corrige les erreurs certaines et écarte les formes incertaines. Si l'une est indispensable, garde-la avec une courte note visible (`notes.usage`, `notes.region` ou `exception`) et renseigne `doute`.
7. Exécute `npm run content:validate`, puis `npm run parcours -- <dossier> <id-unite>`.
8. Rends compte : volume, provenance des mots, formes écartées, notes ajoutées, audios manquants. Ne déploie pas.
</fichier>

<fichier chemin=".claude/skills/bilan-progression/SKILL.md">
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
</fichier>

<fichier chemin=".claude/skills/valider-contenu/SKILL.md">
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
</fichier>

## Circuit de relecture humaine (reporté)
Rien de ce qui suit n'est à construire sans nouvelle demande de ma part.
- `relecture:export` produit un fichier CSV (UTF-8 avec BOM, ouvrable dans Excel et Google Sheets) : identifiant, arabe, latin, français, exemple, question, puis colonnes vides `verdict` (`ok`, `corriger`, `rejeter`), `correction_arabe`, `correction_latin`, `correction_francais`, `commentaire`.
- `relecture:import -- <fichier> --relecteur "<nom>"` affiche les changements, demande confirmation, puis applique. N'exécute cette commande que sur un fichier que je te fournis.
- Joins une page d'instructions d'une demi-page pour le relecteur, sans jargon.

---

# 15. BOUCLE D'ÉVALUATION CONTINUE

1. J'étudie ; la PWA journalise chaque réponse.
2. Tous les 30 jours, ou quand je veux, j'exporte `progression-*.json` et je le joins à la conversation ou le dépose dans `progression/` (exclu de Git).
3. Je lance `/bilan-progression`.
4. Tu proposes, j'accepte, tu génères, `/valider-contenu` contrôle.
5. Je valide le déploiement ; l'application se met à jour et ma progression est conservée.

Aucun agent ne modifie l'application de façon autonome ou continue. Ne présente jamais cette boucle comme automatique.

## Déploiement et installation
- Workflow GitHub Actions : installation figée, `npm run verifier`, build, publication. Un échec bloque la publication. Consulte la documentation actuelle des actions utilisées.
- Avant la première publication, rappelle-moi que le dépôt et le site sont publics, puis vérifie que la licence des sources le permet et que `sources/`, `progression/`, les sauvegardes et toute clé sont exclus de Git.
- `docs/INSTALLATION.md` : guide pas à pas pour débutant, création du dépôt, publication, installation sur iPhone (Safari, Partager, Sur l'écran d'accueil) et Android (Chrome, Installer), test en mode avion, sauvegarde et restauration.
- Fournis icônes, icône masquable et nom court. Attribution des sources visible dans « Moi › À propos ».

---

# 16. MÉTHODE DE TRAVAIL PAR PHASES

Chaque phase se termine par le compte rendu ci-dessous, un commit poussé sur ta branche de travail (local si je travaille sur ordinateur sans dépôt distant), puis **un arrêt jusqu'à ma validation**.

**Compte rendu :** 1) ce qui est livré ; 2) lien ou commande pour l'essayer ; 3) ce qui a été testé, avec résultats ; 4) ce que je dois vérifier moi-même, en liste courte ; 5) ce qui reste et les décisions en attente.

Le code livré est complet : ni `TODO` cachés, ni faux boutons, ni extraits à compléter.

| Phase | Contenu | Condition de sortie |
|---|---|---|
| **0. Cadrage** | Confirmation des paramètres, questions bloquantes (6 au maximum), architecture, arborescence, schémas Zod et Dexie, ordre des unités, risques, maquettes textuelles des 4 onglets. Aucun code. | Je valide |
| **1. Socle** | Projet, `docs/SPEC.md` (copie de ce fichier), `docs/ETAT.md`, fichiers de la section 14, schémas, validateur, évaluation des sources et licences, Git | Hooks déclenchés pour de vrai : un JSON invalide est refusé, un test cassé bloque la fin |
| **1 bis. Design** | Trois directions visuelles, puis système de design et page des composants | J'ai choisi une direction sur mon iPhone |
| **2. Révision** | FSRS, base locale, journal, sauvegarde et restauration | Tests de la section 9 au vert |
| **3. Première version utilisable** | Aujourd'hui, unité 1 en leçons guidées avec encadrés, code couleur, grammaire et conjugaison, mode silencieux, reprise de séance, révision, points, série, écran de fin, réglages, PWA, premier déploiement après accord | Je l'utilise sur mon téléphone en mode avion |
| **4. Parcours et exercices** | Chemin illustré, déblocage, tous les types d'exercices, atelier de conjugaison, diagnostic des erreurs, quêtes, « Mon cahier », bilan sur 20 | Unité 1 et son défi final jouables de bout en bout |
| **5. Contenu initial** | Unités 2 à 5, une par une, avec mon accord entre deux unités | Contenu accepté par le validateur, 100 % `a_relire` |
| **6. Lecture, situations, grammaire** | Lecteur au toucher, situations à embranchements, carte des notions, recherche | 5 dialogues, 5 textes, 5 situations jouables |
| **7. Audio et oral** | Import audio, écran Enregistrer, écoute, répétition | Audio lu hors ligne sur mon téléphone |
| **8. Suivi** | Statistiques, gamification complète (voyage, badges, dirhams, étoiles), positionnement, bilan, export, script `bilan` | `/bilan-progression` fonctionne sur un export fictif de 60 jours |
| **9. Tuteur IA** | Seulement si je le demande | Désactivable sans effet sur le reste |
| **10. Recette** | Parcours complets, accessibilité, performance, documentation | Section 18 entièrement contrôlée |

**Continuité :** tiens `docs/ETAT.md` à jour (phase, fait, reste, problèmes connus) pour qu'une nouvelle session puisse reprendre sans relire la conversation. Recommande-moi une nouvelle session entre deux phases.

Dès la Phase 3, j'utilise réellement l'application : toute phase ultérieure doit préserver mes données et inclure un test de migration depuis la version précédente.

---

# 17. LIVRABLES

- Application complète, code source et tests.
- Contenu initial : 5 unités A1, environ 150 mots, 10 verbes conjugués, 5 dialogues, 5 textes, 5 mises en situation, **tous `a_relire`**.
- `content/curriculum.json` couvrant les 92 unités, dont 5 rédigées.
- Fichiers de la section 14, opérationnels.
- `README.md`, `docs/SPEC.md`, `ETAT.md`, `DECISIONS.md`, `SOURCES.md`, `TRANSLITTERATION.md`, `DESIGN.md`, `INSTALLATION.md`.
- Liste des audios manquants.

# 18. CRITÈRES D'ACCEPTATION

Contrôle chaque point, avec preuve. Indique « non vérifié » quand c'est le cas.

1. `npm run verifier` réussit sur une installation propre.
2. L'application s'installe et tous les écrans, hors tuteur, fonctionnent en mode avion.
3. Une séance complète se fait à une main sur un écran de 360 px, sans défilement horizontal. Fermée en pleine séance, l'application reprend à la même question sans perdre de réponse. En mode silencieux, aucun exercice n'exige le son ni le micro.
4. Les deux cartes d'un mot évoluent indépendamment ; tous les tests de la section 9 passent.
5. La simulation de 180 jours respecte le temps quotidien choisi.
6. Sauvegarde, effacement, restauration : l'état retrouvé est identique.
7. Une mise à jour du contenu et de l'application conserve la progression.
8. Un test à 79 % ne débloque pas l'unité suivante ; à 80 %, il la débloque.
9. Les 40 cas de correction tolérante passent, y compris les paires où une seule consonne change le sens.
10. Un JSON invalide déclenche le hook ; un test rouge empêche la fin de tâche une première fois, sans boucle infinie.
11. Aucune entrée `valide`, et aucune mention de relecture à l'écran ; modifier une entrée validée fait échouer la validation.
12. Aucun exercice d'écoute n'apparaît sans audio réel ; aucune synthèse vocale dans le code.
13. Chaque entrée possède une source, et chaque source une licence consignée.
14. Aucune clé, sauvegarde ou donnée de progression dans Git ; aucune requête réseau vers un tiers hors tuteur.
15. Score Lighthouse mobile d'au moins 90 en performance et 95 en accessibilité, mesuré sur le build.
16. Sur 30 séances simulées, les cartes à retourner ne dépassent pas 20 % des activités, et grammaire et conjugaison en représentent au moins 30 %.
17. Chaque notion et chaque verbe du contenu initial atteint la matière minimale de la section 7 et revient en révision avec des phrases différentes.
18. Une erreur de conjugaison reçoit une explication propre à sa nature, vérifiée sur au moins 20 cas.
19. Captures de tous les écrans contrôlées en clair et en sombre ; aucune valeur visuelle hors du système de design.
20. Points, quêtes, série, étoiles et badges sont exacts après restauration d'une sauvegarde et recalcul depuis le journal.
21. Toutes les phrases affichées sont segmentées ; verbes, prépositions et connecteurs portent la même couleur et le même second repère sur tous les écrans, en clair et en sombre.
22. Les trois vues (Essentiel, Analyse, Sans couleur) fonctionnent, et aucun exercice ne révèle sa réponse par la couleur.
23. Chaque leçon du contenu initial comporte ses encadrés, et chaque règle étudiée se retrouve dans « Mon cahier ».

---

# DÉMARRAGE

Commence maintenant par la **Phase 0 uniquement** : paramètres à confirmer, questions bloquantes, puis architecture et schéma de données. Ensuite, arrête-toi et attends ma validation.
