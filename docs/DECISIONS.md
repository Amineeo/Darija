# Décisions

Elles priment sur `SPEC.md` en cas d'écart.

## Validées par l'utilisateur (Phase 0, 26 décembre 2026)

| Sujet | Décision |
|---|---|
| Niveau | Sait lire, mais n'a aucun vocabulaire. Remplace « ne lit pas l'arabe ». Lit l'alphabet arabe (confirmé) : l'arabe est mis en avant, le latin en appui |
| Relecteur | Aucun. Tout le contenu reste `a_relire`, aucun enregistrement par un proche prévu. Précisé en Phase 5 |
| Genre | L'application s'adresse à l'utilisateur au masculin ; l'autre forme est aussi enseignée |
| Téléphone | iPhone 16e, dernière version d'iOS |
| Orthographe | `chnou`, `koun`, `3end` ; jamais `o` ; autres formes acceptées à la saisie |
| Verbe `kan` | « il était / elle était » en expressions dans l'unité 2, le reste en A2 |
| Suite du contenu | Unités 6 à 8 écrites juste après la Phase 5 (déplacé après la Phase 6) |
| Autres paramètres | Valeurs `[défaut]` de la section 0 confirmées |
| Révision unique par jour | S'applique aux éléments sortis de l'apprentissage ; les étapes d'apprentissage FSRS restent libres |
| 30 % de mots anciens | Unité 1 dispensée |
| `T/t`, `D/d`, `S/s` | Tolérés, sauf si la saisie est un autre mot du corpus |
| Ordre des unités | Celui de `content/curriculum.json` |

## Prises en Phase 1

| Décision | Raison |
|---|---|
| ts-fsrs 5.4.2 (Phase 2) | la version 6 exige Node 24 |
| TypeScript 6.0.3 | typescript-eslint n'accepte pas la version 7 |
| Dexie, ts-fsrs, PWA et Playwright installés à leur phase | pas de dépendance inutilisée |
| Scripts en TypeScript exécutés par Node | Node 22 le fait seul, sans dépendance |
| Statut d'unité `brouillon` | sinon le hook refuserait toute unité à moitié écrite |
| Temps `forme_courte` | présent sans `ka-`, nécessaire après `bghit` (`nchreb`) |
| `erreur_visee` accepte `vocabulaire` | toutes les erreurs ne sont pas grammaticales |
| Son `g` écrit ڭ en arabe | usage de DODa ; le tableau de la spécification montre گ |
| `npm run verifier` avant chaque envoi Git et sur GitHub | le hook de fin ne voit pas ce qui est déjà validé dans Git |
| `PROMPT.md` déplacé vers `docs/SPEC.md` | un seul exemplaire |
| Titres de notions en `a_relire` | ils contiennent du darija |

## Phase 1 bis

| Décision | Raison |
|---|---|
| Aperçus publiés sur GitHub Pages depuis la branche, dossier `/docs` | accord de l'utilisateur ; aucune fusion nécessaire |
| Mêmes couleurs grammaticales dans les trois directions | le code couleur ne dépend pas du style |
| **Direction Zellige** | choix de l'utilisateur |
| Préposition collée colorée seule, en arabe aussi | liaison des lettres vérifiée sur l'iPhone de l'utilisateur |
| Arabe en Noto Kufi Arabic | Alexandria n'a pas ڭ, qui se serait détaché du mot ; dessin très proche |
| Une partie de segment peut porter `arabe` et `francais_indices` | colorer la même préposition dans les trois lignes |
| Réponse à revoir en bleu | le rouge est réservé au verbe |
| Icônes `@phosphor-icons/core` | un seul jeu, embarqué, sans bibliothèque à l'exécution |
| Playwright 1.63.0 | version du navigateur installé dans la session cloud |

## Phase 2

| Décision | Raison |
|---|---|
| Base version 1 réduite à `journal`, `elements`, `reglages`, `copies_securite` | **écart avec l'architecture validée** : chaque autre table arrive avec la fonction qui l'écrit, sans forme inventée d'avance |
| Une réponse = une entrée de journal, avec un effet par élément travaillé | un exercice porte souvent sur un mot et une notion ; sinon la durée serait comptée deux fois et l'annulation incomplète |
| La sauvegarde contient le journal et les réglages, pas les cartes | les cartes s'y reconstituent exactement ; pas de contradiction possible |
| Restaurer reprend l'état noté dans le journal ; FSRS ne recalcule que les cartes étudiées sur deux appareils | une mise à jour de l'algorithme ne déplace aucune carte |
| Jours comptés de 4 h à 4 h heure locale, y compris dans FSRS | ts-fsrs compte en dates UTC |
| Dispersion propre à chaque carte et reproductible | celle de ts-fsrs dépend de l'heure, donc le recalcul différerait |
| Révisions : 2/3 du temps quotidien ; découvertes : 1/3, à 70 s l'une | la leçon garde sa place ; sans cette borne, la simulation dépassait (36 min pour 30) |
| Au plus 1 notion et 2 conjugaisons nouvelles par jour | rythme d'une unité ; en plus du quota de mots |
| `fr_dar` suit le même quota que `dar_fr` | sinon produire les mots connus bloquerait toute découverte |
| 15 s par révision au départ, puis moyenne des réponses récentes + 4 s | à confirmer avec l'usage réel |
| 5 copies de sécurité locales au plus | place occupée ; la plus ancienne est effacée |

## Phase 3

| Décision | Raison |
|---|---|
| Deux onglets seulement : Aujourd'hui, Moi | Parcours arrive en Phase 4, Lire en Phase 6 ; pas d'onglet vide |
| Verbes de l'unité 1 : `hDer` et `dar` | se présenter et dire ce qu'on fait |
| Temps de leçon `mots` | aucun mot ne doit apparaître dans un exercice avant d'avoir été présenté ; le validateur le contrôle étape par étape |
| Distracteurs des phrases à trou en arabe et en latin | sinon la bonne réponse se reconnaissait à son écriture |
| Première leçon du jour toujours permise, quelle que soit sa taille ; ensuite le quota, ou « Continuer avec la leçon suivante » | une leçon ne se coupe pas pour un mot de trop |
| Une séance en cours au plus, table `seances`, hors sauvegarde | reprise à la question exacte ; tout ce qui compte est dans le journal |
| Jours de gel, points et série recalculés depuis le journal | **écart avec la spécification**, qui prévoyait une entrée « jour de gel » : même résultat, sans contradiction possible |
| Gels appliqués seulement s'ils comblent toute l'absence | aucun gel dépensé pour rien |
| Mode silencieux activé au départ | usage prévu dans les transports ; aucun audio n'existe encore |
| Réglage « contenu validé seulement » absent | rien n'est validé : il viderait l'application |
| Réponse à une découverte non notée | c'est un moment de réflexion, pas un test |
| « Ma réponse était correcte aussi » : compte comme juste et reste signalée dans le journal | la correction automatique peut se tromper |
| Combo, niveaux et quêtes reportés aux Phases 4 et 8 | ils supposent plusieurs unités |
| La publication refait tous les contrôles avant de mettre en ligne | un défaut bloque la mise en ligne |
| Version 1 de la base figée dès la première mise en ligne | ensuite, toute évolution passe par une migration |

## Phase 4

| Décision | Raison |
|---|---|
| Pas de version 2 de la base ; tables `unites` et `maitrise` jamais créées | **écart avec l'architecture validée** : déblocage et maîtrise se recalculent depuis le journal ; aucune migration à risquer |
| Deux événements nouveaux, `test` et `situation` ; sauvegarde en version 2 | une ancienne application doit refuser un fichier qu'elle ne comprend pas ; la version 1 reste lue |
| Ordre : leçons, bilan, défi final | le bilan ouvre la suite, le défi conclut ; le défi ne bloque pas l'unité suivante |
| Mise en situation jouée dès la Phase 4, comme défi final | **avancée depuis la Phase 6** : la condition de sortie exige un défi jouable |
| Bilan : 4 questions par compétence, sans carte, sans indice ni reprise ; note arrondie vers le bas | 15,8 ne doit jamais s'afficher 16 |
| « Je connais déjà » = le bilan lui-même ; les mots dispensés entrent en révision au rythme du quota | une seule épreuve à maintenir, pas d'avalanche de cartes |
| « Revoir mes erreurs » jusqu'à avoir tout réussi, puis « Passer le bilan » ; le bilan reste accessible à tout moment | guider sans enfermer |
| Rappel après 2 erreurs de même nature, sauf vocabulaire, bilan et chrono | un mot oublié n'appelle pas une règle ; la question revient déjà en fin de séance |
| Pas d'explication quand la faute n'est pas reconnue avec certitude | mieux vaut se taire que se tromper |
| Atelier limité aux verbes, temps et personnes déjà étudiés, et aux formes enregistrées | aucune forme calculée, donc aucune forme inventée |
| Défi d'une minute : seul le temps de réponse compte, la correction arrête le chrono | lire l'explication ne coûte rien |
| Une association note chaque mot séparément, et seulement ceux qui sont dus | une paire fausse ne pénalise pas les autres |
| Notion maîtrisée : 85 % sur 3 jours différents, dont une production | section 7 ; les cinq degrés des mots viennent en Phase 8 |
| Quêtes tirées du jour et de l'état de la veille | stables dans la journée, identiques après une restauration ; pas de récompense avant la Phase 8 |
| Une leçon refaite rapporte 1 point par étape | refaire est utile, mais ne doit pas être le moyen le plus rapide de gagner des points |

## Phase 5

Décisions de l'utilisateur, 26 décembre 2026 :

| Sujet | Décision |
|---|---|
| Relecture humaine | Aucune pour l'instant ; ne rien demander à relire |
| Mention « Non relu par un locuteur » | Retirée de tous les écrans, « Moi › À propos » compris |
| Statut `a_relire` | Reste dans les fichiers seulement, jamais `valide` |
| `relecture:export` et `relecture:import` | Reportées, sans date |
| Forme incertaine | Écartée ; si elle est indispensable, gardée avec une courte note dans l'application |
| Rythme | Une unité à la fois, accord avant la suivante ; le même jour, accord donné pour les unités 3, 4 et 5 à la suite |

Prises pendant l'unité 2 :

| Décision | Raison |
|---|---|
| Deux notions ajoutées : `notion-possession-suffixe` et `notion-present-il-elle` | la famille se dit avec la fin du mot (`5ouya`, `5ouk`), pas avec `dyal` ; « il » et « elle » suivent « je » et « tu » |
| `5ouya`, `5ti`, `jeddi`, `3emmi`, `5ali` présentés avec « mon » ou « ma » | la forme nue ne s'emploie presque jamais seule |
| « ta mère » : `lwalida dyalek`, jamais `mok` | la forme courte sert aussi d'insulte |
| `3endi` enseigné comme expression | indispensable pour parler de sa famille ; la règle vient dans l'unité 9 |
| Verbes de l'unité 2 : `chaf` (voir) et `kan` (« il était », « elle était » seulement) | décision de la Phase 0 pour `kan` |
| Un temps s'ouvre verbe par verbe dans l'atelier et le cahier | « il était » ne doit pas faire demander le passé de `hDer` |
| La fiche d'un nouveau verbe montre les formes de ses phrases d'exemple | l'ancienne montrait toujours le présent « je, tu », faux pour `kan` |
| Deux mots de même sens, ou une phrase à deux sens, ne s'opposent jamais dans une question | `baba` et `lwalid` ; `kathDer` : « tu parles » ou « elle parle » |
| Une unité en `brouillon` n'entre pas dans l'application | elle peut être incomplète |
| Une phrase ou un exercice attend la leçon qui l'enseigne, même fait de mots connus | « il parle » apparaissait dès l'unité 1 |
| `dima` traduit par « tout le temps », jamais « toujours » | « toujours » peut se lire « encore », sens que `dima` n'a pas |

Prises pendant les unités 3 à 5 :

| Décision | Raison |
|---|---|
| Six notions ajoutées : `b` et `bla`, forme courte, quantité, prix, destination, lieu | chaque unité en présente trois ; elles servent dès la première commande, au souk et en taxi |
| `bghit` rangé au présent, « je voudrais » en commandant, « je veux » sinon | la forme est celle d'un passé, le sens est présent |
| `limoun` = orange, avec note sur `letchin` | l'usage change selon les régions |
| « quelque chose de froid » : `chi 7aja barda` | `7aja` est féminin |
| `ne99eS liya` affiché, `n9eS liya` accepté à la saisie | « baisser le prix » demande le 9 redoublé |
| De 2 à 10 : `drahem` ; 20, 30, 50… : `derhem` ; 11 à 19 signalés, pas enseignés | un « l » ou un « r » s'ajoute de 11 à 19 : à voir plus tard |
| `aji` et `chri` identiques à un homme et à une femme ; `sir`, `siri` pour « va » | formes de la source |
| Dans un QCM, aucun sens connu de la phrase n'est proposé comme faux | « Et lui, qui est-ce ? » et « qui est-il ? » traduisent la même phrase |
| Un fichier JavaScript par unité dans l'application publiée | un fichier de plus de 2 Mo n'est pas gardé hors ligne |

## Phase 6

Décision de l'utilisateur, 26 décembre 2026 : Phase 6 d'abord, puis unités 6 à 8 avant la Phase 7. Remplace « juste après la Phase 5 ».

| Décision | Raison |
|---|---|
| Une lecture s'ouvre quand toutes les leçons de son unité sont faites ou dispensées | tous ses mots ont alors été présentés |
| Le second bouton de la fiche est « À revoir bientôt », et non « ajouter aux révisions » | les mots des textes viennent des leçons : ils sont déjà en révision |
| Un mot demandé revient avant son échéance, une seule fois, jamais deux fois le même jour ; sa réponse compte | sinon l'oubli constaté n'aurait aucun effet sur la suite |
| Trois événements nouveaux : `lecture`, `demande`, `erreur_contenu` ; sauvegarde en version 3 | rien d'autre à stocker : tout se recalcule |
| Une lecture terminée rapporte 15 points, 2 si elle est refaite, et compte dans le temps du jour (3 minutes au plus) | même règle que les leçons refaites |
| Les questions d'une lecture ne changent aucune carte | elles portent sur le sens du texte, pas sur un mot |
| Réplique écrite : elle doit être l'une des répliques prévues ; « presque » est expliqué et se corrige | aucune analyse libre du darija : elle ne serait pas fiable |
| Les idées à exprimer sont affichées en français en mode « Écrire » | sans elles, il faudrait deviner la phrase attendue |
| Signalement possible sur un mot, un verbe ou une phrase identifiée ; pas sur les répliques des situations | elles n'ont pas d'identifiant propre |
| La recherche couvre tout le contenu rédigé ; ce qui n'est pas étudié porte le numéro de son unité | c'est un dictionnaire, pas un exercice |
| Notion « Prête à étudier » : unité ouverte et prérequis remplis | ne pas annoncer une leçon encore fermée |

## Unité 6

Plan accepté par l'utilisateur le 26 décembre 2026.

| Décision | Raison |
|---|---|
| Deux notions ajoutées : `notion-moment` et `notion-heure` | dire le jour et dire l'heure demandent chacun une règle |
| `imta` enseigné, `fou9ach` et `we9tach` en note et acceptés à la recherche | les trois se disent ; `imta` est le plus fréquent dans DODa |
| « à cinq heures » : `m3a l5emsa` | forme de la source ; note : aussi « vers cinq heures » |
| `llaroub` écrit avec `ou` | la translittération exclut `o` ; note sur « llarob » |
| « Nous » arrive avec `ntla9aw` et `kantla9aw`, sans notion à part | indispensable pour un rendez-vous ; expliqué par la découverte de la leçon 5 |
| `msali` traduit par « disponible » | « libre » est déjà `5awi`, pour un taxi ou une place |
| `l5edma`, « le travail », glosé sans être un mot de l'unité | 30 mots déjà prévus au plan |
| Le passé de `sala` et le futur ne sont pas enseignés | prévus en A2 |

## Unités 7 et 8

Écrites à la demande de l'utilisateur le 26 décembre 2026, sur le modèle de l'unité 6.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées : `notion-description`, `notion-position`, `notion-aimer`, `notion-avis` | « avoir », « ma…ch » et masculin/féminin restent prévus aux unités 9 à 11 |
| `ma kaynch`, `ma 3endich`, `ma kanbghich` vus comme formes utiles, sans règle générale | indispensables ici ; la règle complète reste à l'unité 10 |
| « J'habite » : `ana saken` et `kansken` acceptés tous les deux | les deux se disent ; `saken` est le plus courant, note visible |
| « J'aime » : `kanbghi`, distinct de `bghit` ; `kay3jebni` en note | même verbe déjà connu ; `kay3jebni` demande un pronom complément (A2) |
| `Saloun`, `restoura` écrits avec `ou` | la translittération exclut `o` ; variantes acceptées |
| `fTer` : seuls le passé et `nfTr` sont dans la source | présent formé sur les verbes réguliers, noté dans `doute` |
| Un « À ne pas dire » doit être faux aussi en arabe | l'assimilation de l'article ne se voit pas en écriture arabe |

## Phase 7 : audio

Plan accepté par l'utilisateur le 26 décembre 2026. Aucun proche disponible pour enregistrer : l'audio vient de DODa-audio.

| Décision | Raison |
|---|---|
| Un fichier `ecoute.json` par unité : 204 phrases réellement enregistrées | presque aucune de nos phrases n'existe dans DODa-audio ; ajouter les siennes donne une voix à la plupart des mots |
| Ces phrases ne servent qu'aux exercices sonores, à l'écran « Écouter » et à la fiche de mot | elles n'ouvrent ni temps ni notion ; les exercices écrits restent inchangés |
| Une forme dite autrement que dans nos leçons garde sa propre glose | on n'écrit que ce qui est dit |
| Un mot sans enregistrement propre s'entend dans une phrase ; sinon il reste muet | la synthèse vocale est interdite |
| MP3 et non AAC | lu partout, y compris par le navigateur des tests |
| Sons gardés par unité ; ceux des unités étudiées et de la suivante se téléchargent seuls | utilisable dans les transports ; les révisions reprennent les anciennes unités |
| Un exercice sonore n'existe que si son fichier est gardé ou si le réseau est là, et jamais en mode silencieux | jamais de bouton muet ; « Passer » reste possible |
| Une révision sur quatre fait travailler l'oreille ; une phrase à voix haute par séance de 5 minutes ou plus | assez pour progresser, sans allonger la séance |
| Bilan, atelier et exercices ciblés restent sans son | leur contenu ne doit pas dépendre du mode silencieux |
| Une dictée ne note que le mot révisé ; les autres sont corrigés sans changer de carte | une faute d'écoute ailleurs ne dit rien de ce mot |
| La voix haute s'évalue soi-même, sans carte ; événement `oral`, sauvegarde en version 4 | aucune reconnaissance de la parole n'est fiable en darija |
| La voix de l'apprenant n'est jamais gardée ni envoyée | elle ne sert qu'à se comparer |
| Écran « Enregistrer » : base en version 2, voix hors de la sauvegarde, archive à partager | compléter un jour les textes muets, sans alourdir la sauvegarde |

## Phase 8 : suivi

Plan et trois choix acceptés par l'utilisateur le 26 décembre 2026 : ceux marqués (accord).

| Décision | Raison |
|---|---|
| Base toujours en version 2 ; quêtes payées, achats, décor, test et bilans sont des événements du journal ; sauvegarde en version 5 | rien à migrer ; tout suit la sauvegarde et la fusion de deux appareils |
| Le test de positionnement ouvre les unités acquises, sans créer de révision ni refermer une unité ; facultatif (accord) | il ne doit jamais faire perdre quelque chose |
| Il se limite aux 8 unités A1 rédigées, et l'écran le dit ; il disparaît quand il reste moins de 3 unités à tester | rien d'autre n'est mesurable |
| Bilan du mois calculé sur les réponses des 30 jours, sans examen (accord) | aucune séance de plus, et plus fiable qu'un test isolé |
| Les quêtes réussies avant la mise à jour rapportent leurs dirhams (accord) | l'effort déjà fait compte |
| 10 dirhams par quête du jour, 40 par quête de la semaine ; une quête paie une seule fois, même après fusion | un décor à 200 dirhams demande une semaine environ |
| Les décors changent les fonds et les carreaux, jamais la grammaire ni les actions | le code couleur doit rester identique partout |
| Une étoile baisse quand un mot s'efface, pas quand il est simplement à réviser | une révision du jour n'est pas un recul |
| Un mot est « connu » quand sa mémoire tient 21 jours | seuil courant des cartes espacées |
| Réussite comptée au premier essai seulement | les reprises dans la séance gonfleraient les chiffres |
| Paysages dessinés en SVG avec les couleurs du décor | ni image à télécharger, ni droit d'auteur |
| `npm run simuler` fabrique une progression fictive avec les vraies fonctions | essayer le bilan sans la vraie progression |

## Phase 10 : recette

Plan accepté par l'utilisateur le 26 décembre 2026, corrections comprises. La Phase 9 (tuteur IA) est écartée à sa demande.

| Décision | Raison |
|---|---|
| L'accueil s'affiche avec un résumé du contenu, le reste se charge juste après | performance mesurée de 74 à plus de 90 ; `tests/sommaire.test.ts` prouve que l'accueil dit la même chose avec les deux |
| Une leçon dont la règle porte sur une négation ou un mot interrogatif les encadre aussi en vue « Essentiel » | demandé par la section 4 bis, prévu dans les styles mais jamais activé |
| Délai des tests porté de 5 à 30 secondes | sur une machine chargée, six tests justes échouaient |

## Unités A1 9 et 10

Plan accepté par l'utilisateur le 26 décembre 2026.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : « J'ai mal », « Ce que je ressens », ordinaux, emplacement | chaque unité enseigne trois notions, le plan d'origine n'en prévoyait qu'une |
| « feu rouge » et « grippe » écartés | aucune forme sûre |
| « derrière » enseigné avec `moura`, et non `wra` comme dans le plan | seule forme bien attestée dans DODa ; `wra` reste en note |
| « allergie » sans article après `3end` : `3endi 7essasiya` | forme des phrases de DODa ; l'autre est acceptée et signalée |
| `5emsa d9aye9` sans article | attesté ; `5emsa dyal dd9aye9` en note |
| « marcher » évité dans l'unité 9 | `mchina` veut d'abord dire « nous sommes allés », et `tmechcha` n'est pas encore enseigné |
| Notes visibles sur `9erjouTa`, `9enTra`, `roumpwan`, `moura`, `7sen` | prononciation ou sens variables |
| `farmasyan` sans genre, jamais accordé | genre incertain |
| Conseils à l'impératif | « tu dois » (`5eSSek`) est au programme de l'A2 |

## Unités A1 11 et 12

Plan des unités 11 à 16 accepté par l'utilisateur le 26 décembre 2026.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : couleurs, « ça te va », fréquence, enchaîner | chaque unité enseigne trois notions |
| Couleurs accordées en genre seulement | les pluriels varient ; avec `t9acher`, l'accord est évité |
| Verbes de la journée appris au présent, comme des mots (`kandewwech`, `kanrje3`…) | deux verbes conjugués par unité ; le passé n'est pas présenté |
| « se laver » dit avec la partie du corps (`kanghsel wejhi`) ; « se réveiller » en un seul verbe (`fa9`) | le « se » du français ne se traduit pas ici |
| `3adatan` gardé avec une note visible | mot venu de l'arabe standard, un peu soigné ; `dima` suffit souvent |
| Phrases d'écoute écartées quand la transcription ou la relecture laissait un doute | par exemple `hada ktab dyalha`, `kifach nbda?` |
| Un exercice écrit n'est pas resservi s'il est la dernière phrase vue par l'une de ses cibles | la recette (critère 16-17) a montré le cas en ajoutant ces unités |

## Unités A1 13 et 14

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : « il pleut », `kayn` et le temps, « demain, il va », `liya`/`lik`, dicter un numéro, laisser un message | chaque unité enseigne trois notions |
| « Il va + infinitif » et « à moi, à toi » vus sans la règle complète | la fiche du futur (`notion-futur`) reste au niveau A2 |
| « Dis-lui que… » évité : seul « dis-lui de… » est enseigné | « que » (`belli`) n'est pas encore appris |
| Mots écartés : brouillard, flaque, « windy » ; `maw3id` | sens ou genre incertain ; arabe standard, `randivou` suffit |
| `ghadi` présenté comme « le plus souvent » invariable | `ghadya`, `ghadyin` s'entendent aussi ; la fiche le dit |
| `moumkin`, et non `momkin` | le `o` seul est exclu de la translittération |
| Trois phrases d'écoute changées d'enregistrement ou remplacées | la transcription automatique ne retrouvait pas le texte |

## Unités A1 15 et 16

| Décision | Raison |
|---|---|
| Six notions ajoutées : `kay3jebni`, préférer et comparer, proposer et refuser, puis trois notions de bilan (questions, temps, négation) | l'unité 16 révise au lieu d'ajouter des règles ; les notions d'origine gardent leur identifiant |
| Unité 16 à 21 mots nouveaux seulement | bilan : les exercices reprennent surtout les unités 1 à 15 |
| Trajet en bus jusqu'à Tanger, puis en train jusqu'à Casablanca | Chefchaouen n'a pas de gare ; la note culturelle le dit |
| `Toumoubil`, et non `Tomobil` | le `o` est exclu de la translittération |
| « billet » dit `wer9a`, avec `kan9eTTe3 lwer9a` | formes attestées dans DODa-audio ; « ticket » emprunté au français laissé de côté |
| `machi` devant un adjectif, sans compter `ma b3idch` comme une faute | les deux s'entendent ; l'unité 10 enseigne déjà `ma b3idch` |
| `lgitar` présenté comme « le plus souvent » masculin, avec `kanDreb lgitar` signalé | usage variable |
| `lhiwaya` (« loisir ») écarté | arabe standard |

## Unités A2 17 et 18

Plan accepté par l'utilisateur le 26 décembre 2026.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : « un autre, encore », dire ce qui ne va pas, le passé négatif, raconter | chaque unité enseigne trois notions |
| « autre » au féminin : `ou5ra`, avec `5ra` accepté après un nom et une note visible | la forme courte, dite seule, est un mot grossier |
| Un plat « manque de sel » : `5aSSou`, `5aSSha` | `na9eS` non confirmé dans ce sens |
| « serviette » (`servyita`) et « sauce » (`SalSa`) écartés | formes non trouvées dans les sources |
| `frit` au masculin singulier, avec une note visible | le genre varie selon les locuteurs |
| Anniversaire : `3id milad`, `3id miladi` ; `3id lmilad` accepté à la saisie seulement | avec l'article, on comprend d'abord « Noël » |
| `hadchi lli` et `ssimana lli fatet` appris en bloc | la relative (`lli`) sera expliquée plus tard |
| « jamais » laissé de côté dans la fiche du passé négatif | une notion à part |
| Phrases d'écoute écartées au moindre écart avec la transcription, ou en contradiction avec le contenu | par exemple `5bar 5ayba`, alors que l'unité enseigne `5bar` au masculin |
| Deux tests mis à jour, sans baisser d'exigence : exercice d'association joué avec le contenu, `notion-passe` désormais rédigée | premiers exercices d'association écrits, première notion du passé |

## Unités A2 19 et 20

Plan accepté par l'utilisateur le 27 décembre 2026.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : choisir, négocier, « je ne vais pas », situer un projet | chaque unité enseigne trois notions |
| « Plus cher que » : `ghla men`, avec une note visible, au lieu du `ghali 3la` prévu au plan | aucune des deux tournures n'est attestée dans DODa ; `ghla men` suit `kber men` et `r5eS men`, et `ghali 3la` se confond avec `ghali 3liya`, « cher pour moi » |
| « Aller-retour » écarté | forme non trouvée dans les sources |
| `reb3 mya` gardé, doute noté | formé comme `telt mya` et `5ems mya`, attestés |
| « Prendre des photos » : `na5oud ttSawer`, et non `ndir` | `ndir ttSawer` introuvable ; la source a `na5oud`, `nsewwer` et `Dreb tSawer` |
| Futur court (`ghanmchi`) accepté à chaque saisie, enseigné en exception | courant à l'oral ; les phrases d'écoute l'emploient |
| Phrases d'écoute écartées quand la transcription s'éloigne du texte | même règle que pour les unités 17 et 18 |
| Phrases d'écoute ajoutées pour des mots anciens | sans elles, moins de 85 % des mots s'entendraient, seuil fixé par un test |
| Un test mis à jour, sans baisser d'exigence : `notion-futur` est rédigée, `notion-demonstratifs` sert d'exemple de notion à venir | première notion du futur écrite |

## Unités A2 21 et 22

Plan accepté par l'utilisateur le 27 décembre 2026.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : signaler une panne, demander un service, « il y a dedans », guider avec des repères | chaque unité enseigne trois notions |
| « Chambre double » (`doubl`) écarté | seul le verbe « doubler » est attesté dans DODa |
| « Vite » et « fatigué » ne sont pas des mots nouveaux | déjà enseignés en A1 : `dghya`, `3eyyan` |
| « Voisins » et « dehors » ne sont pas des cartes nouvelles | pluriel de `jar` et variante de `3la berra`, déjà enseignés |
| `sadd` pour un commerce, `mesdoud` pour une porte ou une rue | c'est l'usage relevé dans DODa ; une note visible le dit |
| « Le patron de l'hôtel » : `moul louTil`, doute noté | formé comme `moul ddar` et `moul l7anout` ; « réception » introuvable |
| Aucun accord avec `farmasyan` | son genre n'est pas fixé depuis l'unité 9 |
| Notes visibles pour `siktour`, `merkez` et `jami3a` | attestés, mais un autre mot est courant à l'oral |
| Phrases d'écoute écartées quand la transcription s'éloigne du texte ; d'autres ajoutées pour des mots anciens | même règle que pour les unités 19 et 20, et seuil de 85 % de mots entendus fixé par un test |
| Un test mis à jour, sans baisser d'exigence : `notion-demonstratifs` est rédigée, `notion-obligation` sert d'exemple de notion à venir | première notion de l'unité 21 écrite |

## Unités A2 23 et 24

Écrites sans plan préalable, à la demande de l'utilisateur le 27 décembre 2026 ; l'accord avant chaque fusion reste nécessaire.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : « depuis », déconseiller et mettre en garde, les étapes d'une recette, « jusqu'à ce que » | chaque unité enseigne trois notions |
| « Pansement » (`lasi9`) écarté | trop peu attesté dans DODa |
| `kina` pour « comprimé », `fanida` signalé dans une note | les deux sont attestés dans DODa |
| `klinik` au masculin, avec une note visible, et jamais accordé dans les phrases | la source l'accorde au masculin ; le féminin s'entend aussi |
| « Pas besoin de » : `machi Darouri`, et non `ma 5aSSekch` | `ma 5aSSekch` se comprend comme une interdiction |
| `za3louk` gardé sans référence DODa dans `source` | plat très connu, une seule occurrence, dans une conversation |
| `7ta tkoun 7sen`, `7elwat` et `3endak t9eTTe3 yeddek` écartés | peu naturels selon la relecture |
| Phrase d'écoute « hadchi machi dorigin » écartée | emprunt peu clair pour un débutant |
| Phrases d'écoute ajoutées pour des mots anciens | seuil de 85 % de mots entendus fixé par un test |
| Un test mis à jour, sans baisser d'exigence : `notion-obligation` est rédigée, `notion-pronoms-complements` sert d'exemple de notion à venir | première notion de l'unité 23 écrite |

## Unités A2 25 et 26

Écrites sans plan préalable, comme les unités 23 et 24.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : refuser poliment, féliciter et répondre, dire un projet et un espoir, `melli` et `9bel ma` | chaque unité enseigne trois notions |
| `7oulm` pour un rêve d'avenir, `7elma` signalé dans une note pour la nuit | DODa emploie `7oulm` pour l'ambition et `7elma` pour un mauvais rêve |
| `na5oud lpermi` traduit « avoir le permis » | DODa réserve d'autres verbes à l'examen lui-même |
| `l5arij` gardé, avec une note qui signale `berra` | les deux sont attestés, `berra` est très courant |
| « Ma moumkinch » n'est pas présenté comme faux | forme attestée dans DODa |
| `3wacher mebrouka` employé seul, sans `3likoum` | aucun exemple de cette suite dans DODa |
| `chhiwat` au féminin | le singulier `chhiwa` est accordé au féminin dans DODa |
| Dans l'unité 19, `lmama` analysé « à ma mère » et non « la ma mère » | erreur d'écriture arabe trouvée à la relecture |
| Phrases d'écoute ajoutées pour des mots anciens | seuil de 85 % de mots entendus fixé par un test |
| Un test mis à jour, sans baisser d'exigence : `notion-pronoms-complements` est rédigée, `notion-accord-adjectif` sert d'exemple de notion à venir | première notion de l'unité 25 écrite |

## Unités A2 27 et 28

Écrites sans plan préalable, comme les unités 23 à 26.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : visiter un logement, l'état d'une chose, dire son métier, le duel | chaque unité enseigne trois notions |
| `fiha telt byout` enseigné comme le plus naturel, sans déclarer `3endha` impossible | la seconde forme s'entend aussi |
| `me9Tou3` avec T emphatique, expliqué par `9Te3`, forme simple de `9eTTe3` | l'arabe a un ط ; `9eTTe3` donnerait `m9eTTe3` |
| `l7anout` reste masculin | c'est le choix des unités 5, 21 et 22, attesté dans DODa |
| `Damana` gardé pour la caution, avec une note et un `doute` | sens « garantie » attesté, emploi pour un logement à confirmer |
| `ch7al lkra?` accepté à côté de `bch7al lkra?` | attesté dans DODa |
| Aucun montant donné pour la commission du semsar | non vérifié |
| Féminin de `trisyan`, `ploumbi`, `mikanisyan` présenté comme rare et mal fixé | aucune source |
| Duel limité à `sa3tayn`, `youmayn`, `chehrayn`, `3amayn` ; `jouj` ailleurs | seules formes courantes utiles à ce niveau |
| Enregistrement « mihna w7daniya » écarté pour `Sa7afi`, un plus simple pris à la place | tournure d'arabe standard |
| Phrases des verbes marquées `modele`, seul le verbe garde sa référence DODa | la source atteste le verbe, pas la phrase |
| Un test mis à jour, sans baisser d'exigence : `notion-accord-adjectif` est rédigée, `notion-kan-imparfait` sert d'exemple de notion à venir | première notion de l'unité 27 écrite |

## Unités A2 29 et 30

Écrites sans plan préalable, comme les unités 23 à 28.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : demander un sens, savoir faire, tous et aucun, nommer une activité, déjà et jamais, proposer une sortie | chaque unité enseigne trois notions |
| `Sebboura` écrit avec deux b, identifiant `a2-29-saboura` inchangé | l'arabe porte une chadda, et DODa l'écrit ainsi |
| `m3na` noté « souvent féminin à l'oral », sans exercice sur son genre | DODa donne « kayna lm3na » |
| `tmarin` gardé, `ttamarin` signalé dans une note | les deux formes existent, DODa préfère la seconde |
| `7ta` et `walou` sans -ch | attesté dans DODa |
| `3lach la` enseigné, `3lach lla` accepté et signalé | les deux sont attestés |
| `chnou ban lik` gardé, `ach ban lik` signalé comme plus fréquent | cohérence avec les autres `chnou` du cours |
| `nstamte3`, `moumti3`, `aghani`, `we9t lfaragh` accompagnés d'une note | formes comprises de tous mais un peu soignées |
| Aucun accord avec `lapisin` | genre non fixé dans les sources |
| Notes sur « siri » et « prougram » retirées | aucune source |
| Une erreur de bilan sans exercice pour la revoir n'empêche plus de repasser le bilan | le bouton « Revoir mes erreurs » restait sans effet ; le verbe revient dans les révisions ordinaires |
| Délai du parcours automatique porté de 5 à 20 secondes, avec une alerte au-delà de 2,5 secondes de calcul | quatre écrans se partagent le navigateur ; la lenteur propre à l'application reste surveillée |

## Unités A2 31 et 32

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : pratiquer un sport, donner un score, le superlatif, souhaiter une fête, avant et après une fête, offrir | chaque unité enseigne trois notions |
| `kanl3eb` pour un jeu, `kandir` pour une autre activité ; `kanl3eb rriyaDa` et `kanl3eb lkaraTi` acceptés et signalés | la règle aide à choisir, mais DODa donne aussi `l3eb` pour le sport en général |
| Score : `jouj lwa7ed` enseigné, les variantes sans `l-` ou avec `b-` acceptées | plusieurs usages, aucun n'est faux |
| `9bel l3id` enseigné, `9bel men l3id` signalé et accepté | les deux sont attestés dans DODa |
| `men be3d` en orange devant un nom, neutre quand il signifie « ensuite » | préposition dans un cas, adverbe dans l'autre |
| `3Titou` : deux sens, « je lui ai donné » et « vous avez donné », signalés dans la fiche | la forme est la même |
| `walou` sans -ch : `ma 3Titou walou` | usage dominant dans DODa |
| `koul 3am w nta b5ir` présenté pour le nouvel an, les fêtes et les anniversaires | les trois usages existent |
| `3achoura` présentée comme fête des enfants et jour religieux | rester exact et respectueux |

## Unités A2 33 et 34

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : demander un document, mon papier, pas encore, compter les animaux, le groupe et l'unité, plus de et moins de | chaque unité enseigne trois notions |
| La carte d'identité se demande à `lkoumisariya`, dans le texte et dans la note de `lakart` | c'est la police qui la délivre ; une phrase de DODa le dit aussi |
| Latin `moudda`, identifiant `a2-33-mouda` inchangé, `mouda` accepté | l'arabe porte une chadda, et DODa écrit « lmodda » |
| `bghit wa7ed chahadat ssekna` accepté, jamais présenté comme une faute | tournure naturelle, attestée dans DODa |
| Place de `mazal` : devant la négation, ou en fin de phrase ; seul `ma mazal dfe3tch` est donné comme faux | l'ordre avec `mazal` au milieu s'entend peut-être |
| Aucune liste officielle de pièces ni aucun prix de timbre | non vérifiés, et ils varient |
| `rkeb 3la` enseigné pour un animal, `rkeb f` pour un véhicule ; `rkebt l3awd` sans petit mot signalé | DODa atteste surtout la forme sans petit mot |
| `mhedden` gardé pour un lieu calme | le mot est attesté pour une personne ; emploi pour un lieu à confirmer |
| Deux phrases d'écoute retirées (`kter men 9niya`, `l2a3chab wella l3eTriya`) | la première contredit la fiche, la seconde est proche de l'arabe standard |
| `mkelle5` glosé « bête (insultant) » dans l'écoute | le mot peut blesser |

## Unités A2 35 et 36

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : la malchance (`chefrou liya`, `mcha 3liya`), sans et pas la peine (`bla ma`), la cause (`7it`, `bsbab`, `dakchi 3lach`), venir de (`yallah wSelt`), environ (`chi`, `ta9riban`), ce qui a changé (`wellit kan-`, `ma b9itch kan-`) | chaque unité enseigne trois notions |
| 21 mots seulement dans l'unité 36 | unité de bilan, comme l'unité 16 |
| `wa7ed 3echrin` (« une vingtaine ») accepté et signalé, `chi 3echrin` enseigné | les deux sont attestés dans DODa |
| `3ad wSelt` accepté et signalé, `yallah wSelt` enseigné | même sens |
| `tchfer liya` accepté à côté de `chefrou liya` | tournure passive attestée dans DODa |
| `5asra` pour une roue abîmée ; « à plat » et « crevé » non enseignés | aucun mot attesté dans nos sources |
| « Au secours » à une femme : `3te9ini` ; « prends soin de toi » : `thellay f rasek` | accord attesté dans DODa |
| `sbab` enseigné, `sabab` signalé et présent dans une écoute | les deux s'entendent |
| Une phrase d'écoute retirée (`5aSSni sarout 5ra`) | elle met la clé au féminin, le cours l'emploie au masculin |
| Deux phrases d'écoute gardées malgré une tournure soignée (`3endi amal annak`, `nej3louhoum`) | elles sont réellement dites, et ne servent qu'à l'écoute |

## Unités B1 37 et 38

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : l'enfance, le souvenir, le décor et l'événement, commencer et continuer | chaque unité enseigne trois notions |
| « Se souvenir de » : `39el 3la` et `ba9i 3a9el 3la` ; `tfekkert` signalé, sans `3la` | DODa atteste les deux constructions |
| `ma kountch kanl3eb` enseigné, `kount ma kanl3ebch` signalé et accepté | les deux s'entendent ; la négation sur `kan` est la plus sûre |
| « Il m'a prêté » : `sellefni`, `tsellefni` ; `tsellef liya` seulement accepté à la saisie | DODa ne donne que le pronom collé au verbe |
| Passer un moment : `kandouwwez`, jamais `kandouz` | `daz` veut dire passer quelque part |
| `mfechchcha` au féminin, `mfechcha` accepté | l'arabe porte trois ش |
| `melli`, `fach` et `mnin` pour « quand » dans un récit ; `imta` seulement en question | usage dominant dans DODa |
| `gal` écrit avec ڭ ; `gelt` et `golt` signalés | l'arabe گ est exclu par le projet |
| `tenjra`, `m9elle9` et `batal` retirés de l'unité 38, remplacés par `kan9sed`, `bdde7k` et `7ma9` | les trois premiers sont déjà enseignés en A2 |
| `ma kayn chi 7edd` et `ghadi nebda kanhDer` jamais présentés comme faux | ils s'entendent peut-être |
| Le mot « djinn » expliqué dans la note culturelle : beaucoup évitent de le prononcer | rester exact et respectueux |
| Le bilan évite la dernière phrase vue pour chaque notion ou verbe | un bilan pouvait reposer la phrase de la veille ; trouvé par le test de recette |

## Unités B1 39 et 40

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : donner son avis, être d'accord ou non, supposer, « même si / au cas où / sinon » | chaque unité enseigne trois notions |
| Test de la carte des notions : `notion-connecteurs` devient « bloquée », `notion-lli` sert d'exemple « à venir » | l'unité 39 est rédigée ; l'exigence du test ne change pas |
| Impératif absent pour `Denn`, `ban` et `9der` | il ne s'emploie presque pas |
| `katDennou belli…`, jamais `katDennou f…` | la seconde tournure ressemble à un calque du français |
| `men jiha ou5ra` enseigné, `men jiha 5ra` signalé avec un avertissement | `5ra` seul peut s'entendre comme un mot grossier |
| « Si tu viens demain » : `ila jiti ghedda` ; `ila ghadi…` et `yemken ghadi…` signalés, jamais présentés comme faux | ils s'entendent |
| La condition irréelle (`koun`) seulement annoncée | elle est prévue plus tard |
| `mou7al yji` enseigné, `mou7al wach yji` et `mou7al wach ghadi yji` signalés et acceptés | DODa atteste les trois |
| `l7ousn l7eDD` avec D | `l7edd` est déjà « dimanche » |
| `5tiyar` écrit ختيار, sans alif, comme متحان | l'arabe suit la prononciation |
| `wa5a` en connecteur quand il veut dire « même si », en expression pour « d'accord » | la couleur suit le sens dans la phrase |
| Le jeu du dialogue est un jeu de radio, pas une loterie | éviter les jeux d'argent |
| Quatre enregistrements retirés après relecture : 777, 3691, 4825, 9590 | texte incertain, trop soutenu, ou sans mot enseigné |

## Unités B1 41 et 42

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : conseiller, rassurer, s'excuser, reprocher | chaque unité enseigne trois notions |
| `7sen lik` enseigné, `a7sen lik` signalé et accepté | les deux s'entendent |
| `7ka` (« raconter ») gardé, avec `3awed liya` signalé | verbe courant, presque absent de DODa : ses formes suivent le modèle de `kra` |
| `mekta2eb` noté « un peu soigné » | attesté dans DODa, proche de l'arabe standard |
| « Si j'étais toi » non enseigné | l'irréel (`koun`) est prévu plus tard |
| « Tu peux me prêter » : `tsellfini`, jamais `tsellfi liya` | le pronom se colle au verbe dans DODa et dans l'unité 38 |
| `sme7 liya` enseigné ; `sam7ni` signalé comme venant d'un autre verbe | les deux s'entendent |
| `3Tih liya` : note visible, `3Tih` seul veut dire « donne-lui » | risque de contresens |
| `goulha liya` pour « dis-le-moi » | DODa met ce pronom au féminin |
| `llah ysame7` seulement « peut répondre » dans la note de culture | non attesté dans nos sources, et le ton peut être froid |
| Glose « le nuit, soir » corrigée en « la nuit, le soir » dans cinq unités déjà en ligne | faute de français |

## Unités B1 43 et 44

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : dire une émotion, dire sa cause, raconter son parcours, se présenter au travail | chaque unité enseigne trois notions |
| Test de la carte des notions : `notion-lli` devient « bloquée », `notion-passif` sert d'exemple « à venir » | l'unité 44 est rédigée ; l'exigence du test ne change pas |
| Une séance ne pose plus deux fois la même question pour deux mots différents, et une répétition ne compte pas dans la part des cartes (`src/domaine/seance.ts`, test ajouté) | le nouveau contenu a changé les tirages : une séance montait à 20,5 % de cartes, 20 % au plus sont permis |
| « Avoir peur » et « être content » : les traductions suivent la personne, pas le mot à mot | `5af` et `fre7` sont des verbes en darija |
| `ghDban 3la` enseigné ; `ghDban men` signalé comme erreur dans la fiche, mais jamais proposé en mauvaise réponse | DODa donne `men` avec un verbe voisin |
| `ma kan7melch` accepté à côté de `ma kant7emmelch` | courant dans DODa |
| `kaybtasem`, `mzaj` et `mtfa2el` notés « un peu soigné » | attestés dans DODa, proches de l'arabe standard |
| `lli` enseigné comme relatif principal ; `fin` et `fach` signalés pour un lieu | les trois s'entendent |
| `sivi` sans référence DODa, source « modele » | mot courant, absent de nos sources |
| `antretyan` enseigné, `mou9abala` signalé comme plus soigné | emprunt courant à l'entretien d'embauche |
| `mneDDem` et `waDifa` écrits avec ظ | comme `neDDem` dans l'unité 41 |
| Enregistrements 995 et 8269 retirés | texte incertain ; aucun mot enseigné |

## Unités B1 45 et 46

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : parler d'un prix, dire ce qui reste, suivre un dossier, demander une heure et un délai | chaque unité enseigne trois notions |
| Test de la carte des notions : `notion-passif` devient « bloquée », `notion-verbes-derives` sert d'exemple « à venir » | l'unité 46 est rédigée ; l'exigence du test ne change pas |
| « Devoir de l'argent » (`kantsalek`) n'est pas enseigné | DODa lui donne deux sens contraires |
| `ba9i` enseigné comme fixe devant `3endi` ; `ba9ya` et `ma b9atch` signalés | l'accord avec la chose s'entend aussi |
| `t9bel` sans impératif | on ne l'emploie presque pas |
| `t-` et `tt-` présentés comme deux prononciations du même préfixe | l'usage varie selon les verbes et les personnes |
| Le passif `tsre9` accepté à côté de `chefrou liya`, `ser9ou liya` et `tchefrou` | tous courants pour « on m'a volé » |
| `merfouD` et `Dara2ib` notés « un peu soigné » ; `merfouD` sans référence, source « modele » | aucun exemple sûr dans DODa avec ce sens |
| `kount`, `msouldi`, `lakart bounkir`, `foutoukoupi` | la translittération canonique n'a pas de `o` |
| `kaytsemma` pour une chose ; `chnou smiyt…` signalé comme très courant | les deux s'emploient |
| Enregistrement 9219 retiré | l'arabe et l'anglais de la source se contredisent, et le chiffre est faux |
| Enregistrement 11281 gardé avec `tser9ou` | texte de la source ; la transcription automatique entend `ser9ou`, le `t` s'entend à peine |
| Enregistrement 8124 gardé avec `mektab` | texte de la source ; la transcription automatique entend le pluriel |

## Unités B1 47 et 48

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Cinq notions ajoutées à `content/grammaire.json` : réagir à une information, rapporter une information, expliquer une tradition, dire « on », dire d'où vient une coutume | chaque unité enseigne trois notions ; `notion-verbes-derives` existait déjà |
| Test de la carte des notions : `notion-verbes-derives` devient « bloquée », `notion-mise-en-relief` sert d'exemple « à venir » | l'unité 47 est rédigée ; l'exigence du test ne change pas |
| `5bar` masculin partout ; `sme3tha` et `mnin jat had l5bar?` acceptés à la saisie | le féminin s'entend aussi |
| `jay` sans article pour « il vient » ; `jjay` réservé à « prochain » | signalé par le relecteur, conforme à DODa |
| `kanti9 fik` : « j'ai confiance en toi », pas « je te crois » | conforme à l'unité 38 |
| « On » : `nnas kay…-ou` ou `kan…-ou`, jamais `wa7ed` | `wa7ed` ne traduit pas le « on » général |
| « Vous l'avez hérité » (`wrettouh`) évité dans le dialogue, remplacé par `jakoum men` | forme absente de DODa |
| Pas de phrase « tous les Marocains… » ; note sur l'origine des Gnawa réécrite | éviter les généralisations et l'imprécision historique |
| `d3i` : note sur `d3a 3la`, « maudire » | risque de malentendu |
| `fe55ar` et `b liddin` sans référence, source « modele » | aucun exemple sûr dans DODa avec ce sens |

## Unités B1 49 et 50

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : l'un l'autre, pendant que, dès que, avoir faim et soif, avant et après, bientôt | chaque unité enseigne trois notions |
| `l3doul`, et non `l3adoul` ; l'identifiant reste `3adoul` | forme de DODa ; `l3adoul` accepté en variante |
| `7Der` : « souvent avec l », `7Dert l3ers` accepté | DODa atteste les deux |
| `9rib` + forme courte enseigné ; `9rib ghadi yedden` et `9erreb yedden` acceptés | DODa atteste les trois |
| `ghir` coloré comme connecteur quand il veut dire « dès que », comme adverbe quand il veut dire « seulement » | deux emplois, deux couleurs |
| `3ers sa3id` gardé avec une note : aux mariés, on dit plutôt `mbarek mes3oud` | tournure soignée |
| `lfTour` : note sur ses deux sens, petit-déjeuner et repas du coucher du soleil | risque de confusion |
| Pluriel `mselmin`, et non `mouslimin` | `mouslimin` est la forme standard |
| `zemmita` retiré comme autre nom du sellou | préparation voisine, pas la même |
| `neffar`, `hilal`, `tarawi7`, `lilt l9der` sans référence, source « modele » | aucun exemple dans DODa |
| Consignes « J'observe » réécrites d'après les phrases affichées | elles posaient une question sur le dialogue, absent de l'écran |
| Huit enregistrements : texte rapproché du son (`fin`, `5ellak`, `kana5oud`, `ma charekti`…) | la transcription automatique contredisait le texte latin de la source |
| Six notions ajoutées à `content/grammaire.json` : raconter une blague, rire avec ou de, mourir de rire, demander avec tact, « arrête de », soit… soit… | chaque unité enseigne trois notions |
| Passé « nous » de `mat` : `metna`, et non `moutna` | même série que `mett` et `metti` ; DODa ne donne pas cette forme |
| `kay9eTTer` pour l'eau qui goutte ; `kay9Ter` accepté en variante | seule forme de DODa pour l'eau |
| `9echchabtou was3a` ; l'identifiant reste `9echchabtou-wes3a` | toutes les graphies de DODa ont `was3a` |
| `l3iba` enseigné au sens de « tour », avec une note sur le sens courant, « truc » | DODa emploie surtout le second |
| `imma… wella…` enseigné ; `ya imma` accepté et signalé | DODa atteste les deux |
| `soukkan` et `masmou7` gardés, avec une note sur la forme de tous les jours | mots plutôt soignés |
| `wa7ed ss9ram`, `had SSout`… : article gardé après `wa7ed`, y compris pour un adjectif pris comme nom | règle enseignée dans l'unité |
| Sept écoutes retirées (12381, 5272, 5323, 4076, 4624, 12320, 453) | arabe standard, hors sujet, mot ambigu (`limoun`), ou texte différent du son |
| Le parcours fait une séance par jour, son activé, jusqu'à entendre écoute, dictée et voix haute | des semaines sautées laissaient les révisions en retard repousser les dictées |

## Unités B1 53 et 54

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : laisser faire, pour que, dire son âge, au lieu de, de plus en plus, chacun | chaque unité enseigne trois notions |
| « Trois `3am` » retiré des usages possibles ; note sur le son ajouté de 11 à 19 (`7Dacher 3am`) | DODa ne donne que `snin` après un petit nombre |
| `DaSer` enseigné ; note sur `daser` | DODa atteste les deux |
| « Bénévole » écarté, remplacé par `berkasa` | aucune forme sûre dans DODa |
| `talawwout`, `mouna5`, `fayaDan`, `chemsi`, `kahraba2i` gardés, avec une note : mots soignés ou des médias | pas de mot courant aussi précis |
| `t9eTT3at` pour un sac déchiré, et non `therrset` | `therres` se dit de ce qui casse |
| `kayne9Sou` au pluriel, sur le modèle de `kaykebrou` | forme absente de DODa |
| « Ramasser un peu d'ordures » dans le texte, au lieu de « dix `7wayej` » | `7wayej` appris au sens de « vêtements » |
| `5ra` gardé à l'écoute 1744, alors que l'unité 17 enseigne `ou5ra` | la transcription automatique entend `5ra` |
| Note culturelle : sécheresse et restrictions d'eau datées, khettaras au passé | faits rédigés de mémoire, sans source consultée |
| Écoutes 10967 et 2647 retirées | moqueuse ou blessante hors contexte |

## Unités B1 55 et 56

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : posologie, aller mieux, rapporter une consigne, à quoi ça sert, chaque fois que, tout seul | chaque unité enseigne trois notions |
| « Il m'a dit que » avec `belli`, et non `bila` | forme déjà enseignée partout ; `bila` évoque l'arabe standard « sans » |
| Impératif de `bra` (guérir) retiré, avec une note vers `lah ychafik` | on n'ordonne pas de guérir |
| Note de `3la rri9` sans « ni boire » ; phrase du médecin qui conseille le sel remplacée | aucun conseil de santé risqué à retenir |
| « Un comprimé toutes les huit heures » à la place de « prends ces comprimés » | quantité claire |
| `jedda` gardé pour « ma grand-mère » dans les phrases | employé ainsi dans les unités précédentes |
| `dicharja` classé verbe, « il s'est déchargé » ; pour la tablette, `lbatri 5awya` | DODa l'emploie comme un verbe ; féminin `dicharjat` non attesté |
| `lach kaynfe3` gardé pour « à quoi ça sert » ; `3layach kaynfe3` et `lach kaySle7` signalés dans la fiche | tous se comprennent, fréquence réelle inconnue |
| `we9tma` : passé ou forme courte conseillés, forme en `kan-` signalée | DODa atteste les trois |
| « Programme » n'est pas un mot nouveau | déjà enseigné à l'unité 20 (`prougram`) |
| `briz` écrit بريز | le latin et l'arabe disent la même chose |
| Écoutes 1232 et 2986 retirées ; 1483 et 3064 rapprochées du son | texte différent de l'enregistrement |

## Unités B1 57 et 58

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : ne veut pas marcher, faire réparer, combien faut-il pour ; pareil ou différent, opposer, pas autant que | chaque unité enseigne trois notions |
| « Faire réparer » enseigné par `3Tit… l… ySle7ou`, et non par `dar` | la darija n'a pas de verbe « faire faire » employé seul |
| `jre7t yeddi` dans l'exemple ; `jre7t rasi` signalé dans une note | `rasi` veut dire aussi « ma tête » |
| `lou5ra` écrit pour l'écoute 212 ; `ou5ra`, et non `5ra`, dans les phrases de l'unité 58 | sans le `ou`, on entend un mot grossier |
| « Système » : exemple `nniDam dyal l5edma`, note sur le sens politique | employé seul, le mot peut désigner le régime |
| `ta3aTouf` traduit « compassion, empathie », et non « solidarité » | DODa donne « sympathetic » |
| `me5talef 3la` enseigné ; `men` signalé et accepté | DODa atteste les deux |
| `nta9el` gardé, avec une note : `r7el` est plus courant pour déménager | verbe attesté dans DODa, un peu plus soigné |
| `lavantaj` sans second article | l'enregistrement 1502 dit `lavantaj houwa` |
| Mots soignés gardés avec une note : `bouldan`, `9arra`, `mabadi2`, `2aman`, `moujtama3`, `5ouSouSan` | mots attestés ; registre signalé |
| Dialogue et situation 58 sans « les gens se pressent tout le temps » | comparer sans généraliser à un pays |
| Écoutes 420, 2973, 2627 et 864 retirées | tournure peu sûre, phrase obscure hors contexte, ou moqueuse |

## Unités B1 59 et 60

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : depuis que, manquer à quelqu'un, ne pas savoir si ; celui qui, fais ceci et tu auras cela, placer un proverbe | chaque unité enseigne trois notions |
| `sni` (« signe ») retiré avant publication, remplacé par `3chir` | doublon de `a2-27-nsini` |
| `tkerfeS` marqué familier, avec le sens de `tkerfeS 3la` + personne | « maltraiter » : risque de malentendu |
| Un proverbe est un seul mot-expression dans les exemples et les écoutes, découpé mot à mot dans les fiches | on l'apprend entier, puis on en comprend la construction |
| Dans la fiche, le dernier mot d'un proverbe renvoie à la carte du proverbe | le même enregistrement sert aux deux, et le mot reste audible |
| `smen` traduit « smen », et non « beurre » | le beurre ordinaire se dit `zebda` |
| `koun sbe3 w koulni` écarté | sens incertain |
| `me3za walaw Taret` enseigné ; l'ordre inverse de l'enregistrement est signalé dans la note | DODa atteste les deux |

## Unités B1 61 et 62

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : faire répéter, mots raccourcis, insister avec `rani` ; long récit, `dakchi 3lach`, avis nuancé | chaque unité enseigne trois notions |
| `ach` présenté comme un équivalent courant de `chnou` devant un verbe, pas comme sa forme raccourcie | `ach` est un interrogatif à part entière |
| `rah` peut rester invariable devant une phrase entière : signalé dans la fiche | `rah chta kaTTi7`, employé dans le dialogue |
| `gleb setta tes3oud` accordé : `gelbi` à une femme, `gelbou` à plusieurs | c'est un ordre |
| `wayli` gardé, avec une note | plus fréquent chez les femmes |
| Le bilan 62 a une vingtaine de mots nouveaux et reprend tout le trajet, de Tanger à Essaouira | même modèle que les bilans A1 et A2 |
| `ndemt`, `2i7sas`, `3emmri ma nensa` retirés de la liste de 62 et remplacés par `kifma wa3dtek`, `lli ban lik`, `lmerra jjaya` | déjà enseignés en B1 40, 43 et 37 ; ils restent cités |

## Unités B2 63 et 64

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : annoncer le sujet et le reprendre, `machi ghir…, 7tta…` ; `kount ghadi`, ne pas généraliser | chaque unité enseigne trois notions |
| Une vingtaine de mots par unité, et non 50 comme le prévoit la spécification | suite des dernières unités B1 ; les mots sans enregistrement restent sous 15 % |
| `mwafe9` et `mttafe9` distingués dans la note | accepter une demande, ou partager un avis |
| `3endek SSe77` enseigné à côté de `3endek l7e99` | deux tours courants, le second déjà connu |
| Impératif de `sta7e99` absent | on n'ordonne pas de mériter |
| `ghir ila` enseigné au sens de « seulement si », toujours après `walakin` | le même tour peut vouloir dire « sauf si » |
| `soum3a` (réputation) signalé à côté de `Soum3a` (minaret) | seul le S les distingue |
| « Il est pour » sans complément remplacé par `mwafe9`, ou par `m3a lfikra` | `m3a` seul pourrait être un calque du français |
| `kournich` traité au masculin partout | emprunt sans genre attesté dans la source ; un seul choix dans l'unité |
| Le bilan évite aussi la phrase posée juste avant une reprise, et pas seulement la toute dernière | une question ratée revient en fin de séance et cachait celle d'avant ; repéré par le test des 30 séances |
| L'historique des phrases couvre tous les éléments, et plus seulement ceux à revoir | un exercice révise aussi d'autres éléments, dont la dernière phrase était inconnue |
| `entendreMot` range les phrases sonores par mot | le test « un mot muet s'entend » dépassait 30 secondes avec 64 unités |

## Unités B2 65 et 66

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Cinq notions ajoutées à `content/grammaire.json` : `koun ghir`, dire sa certitude ; poser une condition avec `b charT`, participe passif, chiffrer un accord | chaque unité enseigne trois notions |
| `kent` et `kenti` acceptés à la saisie dans l'unité 65, à côté de `kount` et `kounti` | prononciation courante, entendue dans les enregistrements |
| `koun ghir` + verbe court signalé, mais seul le passé est travaillé | la source atteste les deux ; le souhait encore possible vient en note |
| `9ne3t` seul présenté comme ambigu, et non comme faux | il veut dire aussi « se contenter » |
| `nwafe9` gardé après un autre mot ; seul, pour dire oui : `mwafe9`, `mwaf9a` | c'est l'usage le plus sûr |
| « À moitié convaincu » remplacé par `5emsin f lmya` | `neSS m9tane3` pourrait être un calque du français |
| `7alla` et `me7loul` : aucune des deux présentée comme fautive | la source atteste `7alla` pour un commerce |
| `sett chhour`, `myat derhem`, `koul Sba7` ; « quinze » et « douze » sans `derhem` dans la mise en situation | formes déjà enseignées ; la terminaison en `-er` de onze à dix-neuf n'est pas encore au programme |
| Deux enregistrements écartés de l'unité 66 | traduction contradictoire, ou `3la 7sab` employé dans un sens douteux |

## Unités B2 67 et 68

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : prendre ses distances (`ttgal liya`), commenter une nouvelle ; avoir le droit de, avoir un effet | chaque unité enseigne trois notions |
| `l2inti5abat` affiché, `lnti5abat` et `nnti5abat` acceptés à la saisie | la source garde l'article `l-` ; `nnti5abat` n'y figure pas |
| `moutir lil2ihtimam` écrit comme `lil2asaf` | locution soignée figée ; l'identifiant ne change pas |
| `3endi l7e99 bach…` et `dar dewr` non présentés comme fautifs | peut-être courants à l'oral ; `dar dewr` est attesté |
| « C'est une grande difficulté » dit avec l'adjectif `S3ib`, et non avec `Sou3ouba` | la forme avec le nom semblait calquée du français |
| `tTewwer` écrit avec deux t, `Tewwerna` signalé en note | la source hésite entre les deux |
| `transcrire.py` s'arrête si un son manque | il transcrivait du silence sans le dire |

## Unités B2 69 et 70

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Quatre notions ajoutées à `content/grammaire.json` : appeler quelqu'un, ménager l'autre ; comprendre une image, exagérer | chaque unité enseigne trois notions |
| Formules sèches (`3Tini ttisa3`, `jme3 femmek`) enseignées pour être comprises, avec un avertissement | l'apprenant les entendra ; les employer blesserait |
| `sidi`, `lalla`, `moulay`, `chrif` sans article ; `a l7ajj`, `a lm3ellem` donnés comme exceptions | la règle générale était fausse |
| `bla 2ihana`, `bkoul fara7`, `2i3tidar`, `wa9a7a` marqués soignés, avec l'équivalent de tous les jours | peu attestés à l'oral |
| `lkoura 3endek`, `f l2a7lam dyalek`, `ktab meftou7` signalés comme images récentes, partagées avec le français | attestés dans la source, fréquence réelle incertaine |
| `mcha men bali` pour un nom masculin, `mchat men bali` au sens vague | la source n'a que la seconde forme |
| « Elle est morte » : `matet`, et non la forme calculée | le modèle de conjugaison donnait une forme fausse au féminin |
| Un enregistrement avec `annani` (« que je ») écarté | arabe standard |

## Unités B2 71 et 72

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : vérité de toujours, « tant que » (`ma 7edd`), illustrer par un proverbe ; ironie, faire semblant (`dir b rasek`), fausse question | chaque unité enseigne trois notions |
| Proverbes gardés en un seul bloc, avec le mot à mot en note ; un seul analysé mot par mot | le sens d'un proverbe n'est pas la somme de ses mots |
| `fin ma kayn l7oubb kayn l2iman` signalé comme n'étant pas un proverbe ancien ; `ktab men lghlaf`, `houdou2 / 3aSifa` comme images modernes | présents dans la source, origine populaire non établie |
| `ders` écrit avec s, `derS` accepté | l'arabe a un س ; l'emphase entendue vient du r |
| `dir rasek` sans `b` signalé et non fautif | attesté dans la source |
| `llah y3emmerha dar` traduit par « quel hôte généreux », avec une note : se dit de toute personne serviable | la source l'applique surtout à des personnes |
| `ljanib lmouchri9` marqué soutenu, avec l'équivalent `daba tezyan` | calque de l'arabe standard |
| `moumtaz` affiché, `momtaz` accepté à la saisie | la lettre o n'existe pas dans la transcription |
| Enregistrements écartés : « rak f TTri9 S7i7 » (`TTri9` est féminin dans le cours), « ntmennaw… » (son peu clair), « 3in mika » (le son dit autre chose) | le son ou l'accord contredit le texte |

## Unités B2 73 et 74

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : faire durer (`b9ina kantmchaw 7tta…`), faire rebondir (`sa3a`, `Sde9`), tenir son public ; dire l'effet (`kat5ellini nebki`), relative avec préposition (`lli kanghenni m3aha`), dire ce que l'on préfère | chaque unité enseigne trois notions |
| Aucune parole de chanson, aucune chanteuse réelle : Tilila et Idir sont inventés | demande de `docs/SPEC.md` |
| `meDlem` et `kayDlam` écrits avec D | l'arabe a un ض, comme `Dlam` |
| `jerra` gardé, `jorra` et `latar` signalés ; `tjemmed` gardé, `jmed` signalé | usages régionaux différents |
| `3zef` marqué plus soigné ; `kayDreb` pour le bendir | les deux verbes ne s'emploient pas partout |
| `lhawiya tta9afiya`, `ta9afa 3amma`, `hadi2`, `lmoufeDDel` annoncés comme soignés ou venus de l'arabe standard | présents dans la source, courants dans ce sujet |
| Le violon n'est pas présenté comme un instrument de l'ahwach : le groupe joue juste avant | exactitude culturelle |
| Enregistrement écarté : « kan 3ndha mawhiba lmosi9a… » | la forme du mot n'est pas sûre |
| Mots « serpent » et « effrayé » non recréés | déjà enseignés ou entendus dans l'unité 34 |

## Unités B2 75 et 76

Écrites sans plan préalable, à la demande de l'utilisateur.

| Décision | Raison |
|---|---|
| Six notions ajoutées à `content/grammaire.json` : dire de quoi parle un film (`kayhDer 3la`), dire ce qui a plu (`lli 3jebni houwa…`), recommander (`kaysta7e99`) ; plus-que-parfait (`kan mcha`), parenté enchaînée (`bent weld 3emmi`), écart d'âge (`kber menni b 3amayn`) | chaque unité enseigne trois notions |
| `kaysta7e99` enseigné, `kaystahel` signalé comme courant à l'oral et accepté | les deux existent ; le premier est déjà un verbe de l'unité 64 |
| `kbir 3liya b 3amayn` signalé et accepté à côté de `kber menni b 3amayn` | attesté dans la source, même sens |
| `chbeh` toujours suivi de `l` ; la forme sans `l` reste acceptée à la saisie | règle de l'unité 58 |
| `3gouza` accompagné de `nsibti` et `7mati`, avec une note | le mot veut aussi dire « vieille femme » et peut vexer |
| `7re9ti liya lfilm` gardé, `3liya` signalé | tournure courante, sans attestation dans la source |
| Aucun film, acteur ou réalisateur réel | personnages inventés, comme dans l'unité 74 |
| Enregistrements écartés : « mafih maytchaf », « ba3 o chra », « lwalida o lwalid… », « mnin twladna hna… », « 9dr ngad zaja… » | le son et le texte ne concordent pas, ou le sens est douteux |

## Unités B2 77 et 78

| Décision | Raison |
|---|---|
| « Tu n'es pas obligé » : `machi Darouri`, et non `ma 5aSSekch` | `ma 5aSSekch` se comprend « tu ne dois pas » ; dit à quelqu'un de fragile, ce serait un contresens |
| `ngoulou` : le passé d'abord, le présent signalé et accepté | les deux s'entendent ; seul `ghadi` devant un passé est faux |
| `koul ma…, koul ma…` enseigné, un seul `koul ma` avec `kter` accepté | la tournure double est attestée, l'autre s'entend |
| `ma b9itch` avec `ka-`, le verbe sans `ka-` signalé | l'emploi avec `ka-` domine dans la source, l'autre existe |
| Mots savants (`tawazoun`, `terfih`, `mou9awil`, `mou2assasa`…) avec une note | mots de l'arabe standard ou des médias, passés dans la conversation |
| Le mot `7me9` (« fou ») n'apparaît que pour être démenti ; aucune phrase d'écoute ne propose de médicaments | sujet délicat |
| Numéros d'urgence du Maroc (15 et 141) dans la note culturelle et la fiche | une unité sur la détresse doit dire qui appeler |
| `jouj dyal d9aye9` gardé sans article | graphie déjà employée dans tout le cours |

## Unités B2 79 et 80

| Décision | Raison |
|---|---|
| `Sghir 3la` pour « trop petit pour » ; `Sghir bezzaf 3la` n'est pas donné pour une faute | la source le contient |
| « Tu as droit à » : `mesmou7 lik` et l'article (`ttelfaza`) | cohérent avec `ttilifoun`, `lmeska` |
| `7tta` relu selon la phrase : « jusqu'à ce que », « au point que », « même », « aussi » | une seule glose pour tous contredisait la règle enseignée |
| `l daraja anna` enseigné avec une note, `bezzaf 7tta` à côté | `anna` vient de l'arabe standard ; `7tta` est plus naturel entre amis |
| `b7al` devant un nom, `b7al ila` devant une phrase entière | les deux exemples qui faisaient l'inverse ont été récrits |
| `traks`, `lpark`, `lfilaj` écrits sans `x`, `c` seul ni `v` | translittération du cours ; les graphies françaises sont acceptées en réponse |

## Unités B2 81 et 82

| Décision | Raison |
|---|---|
| `hada we9tou` / `hada we9tha` : `hada` ne change pas, seule la fin change | le démonstratif suit `we9t`, masculin, et non la chose nommée |
| `men ktert ma` + verbe conjugué, avec la précision « ce `ma` ne nie rien » | sinon l'apprenant y lit une négation |
| `rreb3a` pour quatre heures | `larb3a` se comprend « mercredi » |
| `chi zerbiya tkoun Sghira` est le modèle ; la forme avec `lli` n'est pas une faute | la source contient les deux |
| Note sur `zzerri3a` : souvent des graines de tournesol à grignoter | premier sens entendu au café |
| `moubtadi2`, `nadir`, `taSmim` gardés avec leur registre ou une forme plus simple | mots soignés, mais attestés |
| Genre de `SSouf` non affirmé | aucune source ne le tranche |
| Textes d'écoute 3166, 3636, 4553 repris d'après le son | la version arabe de la source s'en écartait ou l'on avait coupé la phrase |

## Unités B2 83 et 84

| Décision | Raison |
|---|---|
| Chaque forme régionale porte sa région et son équivalent de Casablanca-Rabat | on apprend à la reconnaître, pas à la mélanger |
| `win`, `wah`, `mli7` : « surtout dans l'Est » | on les entend aussi ailleurs, aucune source ne trace la limite |
| `merrakchi`, `Tanjawi`… : retenir la forme entière | la terminaison varie, -i ou -awi |
| `tamazight` présentée comme une langue, jamais comme un accent | c'est une langue à part entière |
| Aucun enregistrement pour `zwiwen` | le seul trouvé ne s'accorde pas |
| Emprunts écrits comme on les entend, ت en arabe pour un t ordinaire | cohérence entre les deux écritures |
| `rizerva`, `stressa` conjugués comme `sina` | même modèle déjà enseigné : -a, -i |
| `ana mstressi` conseillé pour l'état du moment | plus courant que `kanstressi` |
| Écoutes 146, 1053, 3426, 7493 et 11411 écartées | son différent du mot visé |

## Unités B2 85 et 86

| Décision | Raison |
|---|---|
| Chaque mot de jeunes a son équivalent neutre et la personne à qui ne pas le dire | l'apprenant est un adulte : comprendre d'abord |
| Aucun mot grossier ; la note culturelle prévient qu'il en existe | usage risqué pour un débutant |
| `sat` écrit سات, `lamoud` écrit لامود | graphies de la source, une lettre pour un son dans les deux écritures |
| `s7ab liya` sans majuscule, سحاب ; `S7ab` (amis) garde صحاب | la source hésite ; deux mots distincts pour l'apprenant |
| `mseTTi` : « souvent » un compliment pour une chose | « une époque folle » s'entend aussi au sens négatif |
| `lbousa` : note sur son second sens, « baiser » | c'est justement un malentendu possible |
| Habitudes présentées avec `ghaliban`, `be3D lmerrat` | des tendances, pas des lois |
| Écoute 962 écartée ; 758 et 1160 écrites `s7abni`, `kays7abni` | le texte suit ce que l'on entend |

## Unités B2 87 et 88

| Décision | Raison |
|---|---|
| `la7eD` et `moula7aDa` écrits avec ظ | graphie de la source, même son `D` |
| `kalima` (discours) signalée comme mot soigné, de même que `mouhtamm`, `kantsa2el`, `ktichaf` | mots d'école et de médias, avec leur équivalent de tous les jours quand il existe |
| `jaweb 3la` une question, mais `njawbek` une personne | les deux emplois sont dans la source |
| `ma 3endou 3ala9a` sans -ch, avec une note | -ch peut tomber ici, pas devant un nom défini |
| `l3eks` = le contraire ; « au contraire ! » se dit `bel3eks`, déjà enseigné | seule forme de la source pour ce sens |
| « C'est ce que je veux dire » : `hadchi lli bghit ngoul` | `hada houwa chnou…` calque le français |
| Une casserole : `kasrouna` | forme de la source, sans le `o` interdit |

## Unités B2 89 et 90

| Décision | Raison |
|---|---|
| Chaque forme entendue (`tanhDer`, `hir`, `hnaya`…) porte une note et sa forme neutre, « pour parler, garde… » | l'utilisateur apprend à les reconnaître, pas à mélanger les parlers |
| Aucune région n'est attribuée à ta- | la source ne le dit pas |
| ta- → ka- limité au verbe au présent | le t de `tSennet` ou de `tefhem` n'est pas ce préfixe |
| `mnin` (quand) : mot séparé de `mnin` (d'où) | deux sens, deux fiches |
| `m3a be3Diyatna` = « ensemble » ; « entre nous » = `binatna` | sens de la source |
| `3lach` suivi de « parler » = « de quoi » | sens de la source, signalé par une note |
| `l7e9 3la` = rejoindre quelqu'un ; `l7e9` + chose = attraper à temps | emplois de la source |
| « Chacun son tour » : `koul wa7ed b noubtou`, avec `w noubtou` et `b nnouba` en note | tour courant ; formule sans source écrite |

## Unités B2 91 et 92

| Décision | Raison |
|---|---|
| `ba9i 3a9el` enseigné au sens « tu te souviens ? » et « il se souvient encore » | la source l'emploie ainsi ; féminin et pluriel en note |
| `fekkertini` traduit au présent, « tu me fais penser » | la darija met le passé, le français le présent |
| `7eDD sa3id`, `f l9arib l3ajil`, `sa3a sa3ida` signalés comme soignés | formules proches de l'arabe standard, avec leur équivalent courant |
| Dernière réplique : un débutant dit « ana jmel » | reprise de la première erreur de Sara ; elle est expliquée dans le même dialogue |

## « Mon cahier » par unité

| Décision | Raison |
|---|---|
| Une section repliable par unité ; le vocabulaire garde ses thèmes à l'intérieur | demande de l'utilisateur ; une unité récente n'a qu'un thème |
| Sections fermées à l'ouverture ; les unités ouvertes le restent en changeant de page | la page tient en quelques écrans |
| Contenu fermé gardé dans la page (`hidden="until-found"`), et non retiré | l'impression reste complète et la recherche du navigateur fonctionne |
