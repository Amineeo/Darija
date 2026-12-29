# État du projet

**Phase 10 (recette) fusionnée dans `main` le 26 décembre 2026, avec l'accord de l'utilisateur, et en ligne ; essais sur son iPhone faits le même jour, tout est OK.** Preuves critère par critère et essais : `docs/RECETTE.md`. **La justesse du darija reste non vérifiée** : aucun locuteur n'a relu le contenu. La Phase 9 (tuteur IA) est écartée pour l'instant, à la demande de l'utilisateur. Application en ligne : https://amineeo.github.io/Darija/

**Les versions 1 et 2 de la base sont figées** : l'utilisateur y a sa vraie progression. Tout changement de `src/donnees/base.ts` ajoute une version et un test de migration.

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
- Phase 5, unité 2 « La famille », validée et en ligne depuis le 26 décembre 2026 :
  - 30 mots, 2 verbes (`chaf`, `kan`), 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; contrôlée deux fois par `relecteur-darija` ;
  - plus aucune mention de relecture à l'écran ; tout reste `a_relire` dans les fichiers ;
  - « il » et « elle » dans l'atelier ; un temps s'ouvre verbe par verbe ;
  - une phrase ou un exercice ne sert en révision qu'une fois sa leçon ouverte ;
  - `npm run parcours -- <dossier> a1-02-famille` joue l'unité 2 après avoir ouvert la première par son bilan.
- Phase 5, unités 3 « Au café », 4 « Les nombres et le souk », 5 « En taxi », validées et fusionnées le 26 décembre 2026 :
  - chacune : 28 mots, 2 verbes, 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; contenu contrôlé par `relecteur-darija`, exercices écrits par `concepteur-exercices` puis relus ;
  - verbes : `bgha`, `chreb` ; `chra`, `kla` ; `mcha`, `ja` : tous ceux du contenu initial sont placés ;
  - l'application publiée a un fichier par unité, tous gardés hors ligne ;
  - `npm run parcours` joué en entier sur chacune, aucun défaut mesuré.
- Phase 6, sans changer la structure de la base (toujours version 1) ; sauvegarde en version 3, les versions 1 et 2 se lisent :
  - onglet Lire : 5 dialogues et 5 textes, mots à toucher, traduction masquée, questions de compréhension ;
  - fiche de mot partout où une phrase se touche : sens, exemple, pluriel, mots liés, « À revoir bientôt », « Signaler une erreur » ;
  - situations : réplique à choisir ou à écrire ; toutes les fins des 5 situations contrôlées par un test ;
  - carte des notions avec prérequis, et une page par notion ;
  - recherche en français, en latin ou en arabe, dans les mots, les verbes et les phrases.
- `tests/phase5.json` : progression fictive écrite par la version en ligne avant la Phase 6. Ne pas la régénérer.
- Unité 6 « L'heure et les jours » : 30 mots, 2 verbes (`sala`, `tla9a`), 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; contrôlée par `relecteur-darija`, corrections faites.
- Unité 7 « La maison » : 30 mots, 2 verbes (`sken`, `7ell`), 3 fiches, 5 leçons, 55 exercices. Unité 8 « La nourriture » : 30 mots, 2 verbes (`fTer`, `Tiyyeb`), 3 fiches, 5 leçons, 54 exercices. Chacune : dialogue, texte, mise en situation ; contrôlée par `relecteur-darija`, corrections faites.
- Phase 7, base en version 2 (une table de plus), sauvegarde en version 4, les précédentes se lisent :
  - 245 enregistrements de DODa-audio, dont 204 phrases d'écoute ajoutées (`ecoute.json`) ; 2,2 Mo en tout ;
  - exercices d'écoute, dictée corrigée mot par mot, répétition à voix haute avec comparaison ; aucun en mode silencieux ;
  - écran « Écouter » par unité, boutons d'écoute partout où un son existe, « Entendre dans une phrase » sur la fiche de mot ;
  - sons gardés hors ligne par unité, place affichée, suppression possible ;
  - écran « Enregistrer une voix » dans Moi, archive reprise par `npm run audio:import`.
- Phase 8, sans changer la structure de la base (toujours version 2) ; sauvegarde en version 5, les précédentes se lisent :
  - étoiles de maîtrise, niveaux, dirhams des quêtes, décors, carnet de voyage, badges et records ;
  - statistiques ; test de positionnement de 15 à 20 questions sur les unités A1 rédigées ; bilan des 30 jours avec trois priorités au plus ;
  - « Exporter pour analyse », puis `npm run bilan -- <fichier>` ; essayé sur 60 jours fictifs, la faiblesse simulée ressort en premier ;
  - `npm run simuler -- <dossier> [jours]` : progression fictive ; `npm run parcours:suivi` : test, bilan, export et achat dans le navigateur, sans réseau ;
  - `SAUVEGARDE=<fichier> npm run captures` : écrans photographiés avec une progression.
- `tests/phase7.json` : progression fictive écrite par la version en ligne avant la Phase 8. Ne pas la régénérer.

- Phase 10, sans changer la base ni le contenu :
  - l'accueil s'affiche avec un résumé du contenu, le reste se charge juste après (`src/sommaire.ts`, `src/suite.ts`) ;
  - défauts corrigés : liste dans `docs/RECETTE.md` ;
  - `TAILLE="Très grande"` devant `node scripts/parcours.ts` joue une unité avec ce réglage.

- Unités 9 « Le corps et la santé » (29 mots, verbes `n3es`, `5da`, 54 exercices) et 10 « S'orienter en ville » (30 mots, verbes `3ref`, `sewwel`, 55 exercices), écrites le 26 décembre 2026, validées et fusionnées le même jour avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, dialogue, texte, mise en situation, 30 et 34 enregistrements réels ;
  - contrôlées par `relecteur-darija`, puis de nouveau pour les exercices ; corrections faites ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune.
- « Prêt hors ligne » attend maintenant la fin du chargement des unités, en plus de la mise en cache (`src/pwa/etat.ts`). `npm run parcours:suivi` passe sans attente ajoutée.
- Unités 11 « Les vêtements » (30 mots, verbes `lbes`, `jerreb`, 55 exercices) et 12 « Ma journée » (30 mots, verbes `fa9`, `5dem`, 54 exercices), écrites le 26 décembre 2026, validées et fusionnées le même jour avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, dialogue, texte, mise en situation, 33 et 35 enregistrements réels ;
  - contrôlées par `relecteur-darija`, puis de nouveau pour les exercices et les phrases d'écoute ; corrections faites ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune.
- Unités 13 « Le temps qu'il fait » (30 mots, verbes `5rej`, `Ta7`, 54 exercices) et 14 « Le téléphone » (30 mots, verbes `3eyyeT`, `SifeT`, 54 exercices), écrites le 26 décembre 2026, validées et fusionnées le même jour avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, dialogue, texte, mise en situation, 38 et 40 enregistrements réels ;
  - contrôlées par `relecteur-darija`, puis de nouveau pour les exercices et les phrases d'écoute ; corrections faites ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune.
- Unités 15 « Goûts et envies » (30 mots, verbes `feDDel`, `l3eb`, 54 exercices) et 16 « Bilan A1 » (21 mots, verbes `Tle3`, `wSel`, 54 exercices), écrites le 26 décembre 2026, validées et fusionnées le même jour avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, dialogue, texte, mise en situation, 44 et 37 enregistrements réels ;
  - contrôlées par `relecteur-darija`, puis de nouveau pour les exercices et les phrases d'écoute ; corrections faites ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune ;
  - le niveau A1 est complet : 16 unités, 464 mots, 32 verbes.
- Révision : une phrase ne revient plus deux fois de suite pour une notion ou un temps, même par un exercice qui les vise en plus d'autre chose, ou par le rappel après deux erreurs (`src/domaine/seance.ts`).

- Unités A2 17 « Au restaurant » (33 mots, verbes `Tleb`, `jab`) et 18 « Raconter hier » (34 mots, verbes `rje3`, `gles`), écrites le 26 décembre 2026, validées et fusionnées le 27 décembre 2026 avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation, 41 enregistrements réels ;
  - contenu, puis exercices, contrôlés par `relecteur-darija` ; corrections faites ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, `npm run parcours:suivi` joué avec 18 unités ;
  - test de positionnement : ses textes ne parlent plus du seul niveau A1.

- Unités A2 19 « Achats et négociation » (35 mots, verbes `ba3`, `5tar`) et 20 « Voyager » (32 mots, verbes `7jez`, `wejjed`), écrites, validées et fusionnées le 27 décembre 2026 avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 53 et 52 enregistrements réels, dont une partie fait entendre des mots des unités précédentes restés muets ;
  - contenu, puis exercices, contrôlés par `relecteur-darija` ; corrections faites ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, `npm run parcours:suivi` joué avec 20 unités.

- Unités A2 21 « À l'hôtel » (31 mots, verbes `sedd`, `beddel`) et 22 « Le quartier » (30 mots, verbes `daz`, `l9a`), écrites, validées et fusionnées le 27 décembre 2026 avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 52 et 41 enregistrements réels ;
  - contenu, puis exercices, contrôlés par `relecteur-darija` ; corrections faites ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md`.

- Unités A2 23 « Pharmacie et médecin » (31 mots, verbes `7ess`, `sta3mel`) et 24 « La cuisine marocaine » (31 mots, verbes `9eTTe3`, `7eTT`), écrites, validées et fusionnées le 27 décembre 2026 avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 62 et 48 enregistrements réels, dont une partie fait entendre des mots des unités précédentes ;
  - contenu, puis exercices et écoute, contrôlés par `relecteur-darija` ; corrections faites ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, `npm run parcours:suivi` joué avec 24 unités, aucun défaut mesuré.

- Unités A2 25 « Les invitations » (30 mots, verbes `3reD`, `3awen`) et 26 « Mes projets » (30 mots, verbes `t3ellem`, `7awel`), écrites, fusionnées et en ligne le 27 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 29 et 44 enregistrements réels, dont une partie fait entendre des mots des unités précédentes ;
  - contenu, puis exercices et écoute, contrôlés par `relecteur-darija` ; corrections faites ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, `npm run parcours:suivi` joué avec 26 unités, aucun défaut mesuré ; premier essai de l'unité 25 arrêté sur un délai de 5 secondes, avec les tests lancés en même temps, rejoué en entier ensuite.
- Unités A2 27 « Trouver un logement » (30 mots, verbes `9elleb`, `kra`) et 28 « Le travail » (30 mots, verbes `kteb`, `5elleS`), écrites, fusionnées et en ligne le 27 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 50 et 57 enregistrements réels ;
  - contenu, exercices et écoute contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, `npm run parcours:suivi` joué avec 28 unités, aucun défaut mesuré ; premier essai de l'unité 28 arrêté sur un délai de 5 secondes, avec un autre parcours lancé en même temps, rejoué seul et en entier ensuite.
- Unités A2 29 « Les études » (30 mots, verbes `fhem`, `nje7`) et 30 « Les loisirs » (30 mots, verbes `sme3`, `tferrej`), écrites, fusionnées et en ligne le 27 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 52 et 49 enregistrements réels ;
  - contenu, exercices et écoute contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, `npm run parcours:suivi` joué avec 30 unités : aucun défaut mesuré au dernier essai, après plusieurs essais arrêtés qui ont révélé les deux défauts ci-dessous. Un autre essai de l'unité 29 s'est arrêté parce que le tirage n'avait donné aucune dictée dans une des parties ; rejoué ensuite.
- Deux défauts de l'application corrigés le 27 décembre 2026, avec les unités 29 et 30 :
  - après un bilan manqué, « Revoir mes erreurs » ne faisait rien, et empêchait de repasser le bilan, quand il ne restait que d'anciens verbes sans exercice pour les revoir ; l'écran propose maintenant « Passer le bilan » (test ajouté) ;
  - l'ouverture d'une séance relisait l'historique une fois par élément connu ; une seule lecture suffit, avec le même résultat ;
  - la fabrication des exercices refaisait trois calculs à chaque élément ; ils sont gardés en mémoire, 41 423 exercices comparés avant et après, tous identiques. Deux tests dépassaient 30 secondes à cause de cette lenteur : à surveiller quand le contenu grandira ;
  - `scripts/parcours.ts` attend 20 secondes au lieu de 5, car quatre écrans se jouent à la fois ; en échange, il signale tout calcul de l'application qui fige l'écran plus de 2,5 secondes.
- Unités A2 31 « Le sport » (30 mots, verbes `rbe7`, `5ser`) et 32 « Les fêtes » (30 mots, verbes `3Ta`, `zar`), écrites, fusionnées et en ligne le 27 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 41 et 48 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 32 unités : aucun défaut mesuré.
- Unités A2 33 « À l'administration » (30 mots, verbes `3emmer`, `dfe3`) et 34 « Animaux et campagne » (30 mots, verbes `rkeb`, `bat`), écrites, fusionnées et en ligne le 27 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 41 et 54 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 34 unités : aucun défaut mesuré, sauf que le tirage n'a donné aucune dictée dans certaines parties de l'unité 33 ; rejouée, elle en a donné quatre sur un des deux formats.
- Unités A2 35 « Petits problèmes » (30 mots, verbes `chfer`, `nsa`) et 36 « Bilan A2 » (21 mots, verbes `wellef`, `wella`), écrites, fusionnées et en ligne le 27 décembre 2026, avec l'accord de l'utilisateur. Le niveau A2 est complet :
  - chacune : 3 fiches, 5 leçons, 54 exercices, dialogue, texte, mise en situation ; 54 et 55 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 36 unités : aucun défaut mesuré ; l'unité 35 a été jouée deux fois, le premier tirage n'ayant donné aucune dictée dans un des deux formats.
- Unités B1 37 « Raconter un souvenir » (34 mots, verbes `39el`, `kber`) et 38 « Le récit au passé » (31 mots, verbes `gal`, `3ach`), écrites le 27 décembre 2026, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur ; elles ouvrent le niveau B1 :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 54 et 63 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 38 unités : aucun défaut mesuré, sauf que l'unité 37, jouée deux fois, n'a tiré aucune dictée. Elle en contient bien 27, autant que les autres unités (18 à 44) ; la dictée a été jouée sur l'unité 38. Seule la couleur de six verbes français a été corrigée ensuite, sans rejouer.
- Unités B1 39 « Donner son avis » (30 mots, verbes `Denn`, `ban`) et 40 « Faire des hypothèses » (30 mots, verbes `9der`, `b9a`), écrites, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 58 et 59 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 40 unités : aucun défaut mesuré, sauf que le tirage n'a donné aucune dictée dans l'unité 39, et dans un seul des deux formats de l'unité 40. Même hasard que pour l'unité 37 ; le parcours se termine alors en échec, sans autre signalement.
- Unités B1 41 « Donner des conseils » (30 mots, verbes `7ka`, `bda`) et 42 « Disputes et excuses » (30 mots, verbes `sme7`, `tSale7`), écrites, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 57 et 66 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 42 unités : aucun défaut mesuré, sauf que le tirage n'a donné aucune dictée dans l'unité 41, et dans un seul des deux formats de l'unité 42 (même hasard que pour 37, 39 et 40). Seul le titre « pardonner » du verbe `sme7` a été simplifié ensuite, sans rejouer.
- Unités B1 43 « Les émotions » (30 mots, verbes `5af`, `fre7`) et 44 « L'entretien d'embauche » (30 mots, verbes `jaweb`, `t5errej`), écrites, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 61 et 55 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 44 unités : aucun défaut mesuré, sauf que le tirage n'a donné aucune dictée dans l'unité 43, et dans un seul des deux formats de l'unité 44 (même hasard que pour 37 et 39 à 42). Seuls des espaces en trop après une apostrophe (« J’ ai »), dans quelques traductions, ont été retirés ensuite, sans rejouer.
- Unités B1 45 « L'argent » (30 mots, verbes `redd`, `chedd`) et 46 « Démarches complexes » (30 mots, verbes `t9bel`, `tebbe3`), écrites, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 67 et 43 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 46 unités : aucun défaut mesuré, sauf que le tirage n'a donné aucune dictée dans l'unité 45, et dans un seul des deux formats de l'unité 46 (même hasard que pour 37 et 39 à 44). La photo du cahier des verbes est blanche en bas, au même endroit que pour l'unité 44 : la page est trop longue pour une seule photo, la fin de liste n'a donc pas été regardée.
- Unités B1 47 « Médias et réseaux » (30 mots, verbes `charek`, `3elle9`) et 48 « Les traditions » (30 mots, verbes `7tafel`, `7afeD`), écrites, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 52 et 47 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 48 unités : aucun défaut mesuré, sauf que le tirage n'a donné aucune dictée, ni dans l'une ni dans l'autre (même hasard que pour 37 et 39 à 46) ;
  - `koul` (« chaque ») était coloré comme le verbe « mange » dans l'unité 48 et dans une phrase de l'unité 45 : corrigé dans les deux ;
  - le test « questions sans double réponse » dépassait 30 secondes, même seul, parce que le contenu a grandi : `src/domaine/epreuves.ts` fait moins de passages sur les listes ; 28 518 exercices comparés avant et après, tous identiques ; le test passe de 31 à 15 secondes. Ne pas lancer les tests pendant un parcours.
  - après la fusion, « Vérifier » a échoué sur GitHub : le test des exercices sonores y dépassait 30 secondes. Les phrases enregistrées de chaque mot sont maintenant rangées une fois ; mêmes 28 517 exercices avant et après ; ce test prend 6 secondes ici. Correction fusionnée le 28 décembre 2026, avec l'accord de l'utilisateur.
- Unités B1 49 « Le mariage » (30 mots, verbes `tzewwej`, `7Der`) et 50 « Le ramadan » (30 mots, verbes `Sam`, `Sber`), écrites, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 56 exercices, dialogue, texte, mise en situation ; 48 et 55 enregistrements réels ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; phrases d'écoute seulement comparées à une transcription automatique ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 50 unités : aucun défaut mesuré, sauf que le tirage n'a donné aucune dictée (même hasard que pour les unités précédentes) ;
- Unités B1 51 « L'humour » (29 mots, verbes `bka`, `D7ek`) et 52 « Le voisinage » (29 mots, verbes `tfahem`, `de99`), écrites, fusionnées et mises en ligne le 28 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 52 et 48 enregistrements réels, comparés à leur texte par transcription automatique (4 retirés : le son en disait plus que le texte), dont une vingtaine choisis pour faire entendre des mots d'unités plus anciennes, sans rapport avec le thème ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 52 unités : aucun défaut mesuré, dictée comprise. Seuls la couleur de `7ell` (« solution ») et l'article de `ssTe7` ont été corrigés ensuite, sans rejouer.
- Unités B1 53 « L'éducation » (29 mots, verbes `rebba`, `3ellem`) et 54 « L'environnement » (29 mots, verbes `7ma`, `zre3`), écrites et fusionnées le 29 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 62 et 65 enregistrements réels, comparés à leur texte par transcription automatique, dont une partie sans rapport avec le thème, pour faire entendre des mots plus anciens (241 mots sur 1 613 restent sans enregistrement) ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 54 unités : aucun défaut mesuré, dictée comprise ; écrans regardés en clair et en sombre. Seul le titre de la mise en situation 54 a changé ensuite, sans rejouer.
- Unités B1 55 « La santé en détail » (29 mots, verbes `bra`, `dawa`) et 56 « La technologie » (26 mots, verbes `werrek`, `Tfa`), écrites et fusionnées le 29 décembre 2026, avec l'accord de l'utilisateur :
  - chacune : 3 fiches, 5 leçons, 55 exercices, dialogue, texte, mise en situation ; 55 et 45 enregistrements réels, comparés à leur texte par transcription automatique (2 retirés, 2 textes rapprochés du son), dont une partie sans rapport avec le thème, pour faire entendre des mots plus anciens (250 mots sur 1 668 restent sans enregistrement, soit 15,0 % : la limite est presque atteinte) ;
  - contenu et exercices contrôlés par `relecteur-darija` ; corrections faites, non relues une seconde fois ; choix dans `docs/DECISIONS.md` ;
  - `npm run parcours` joué en entier sur chacune, l'une après l'autre, puis `npm run parcours:suivi` avec 56 unités : aucun défaut mesuré, dictée comprise ; écrans regardés en clair et en sombre. Seuls une explication d'exercice et la couleur d'un mot du dialogue 56 ont changé ensuite, sans rejouer.
- Consignes « J'observe » des unités 1 à 48 comparées une à une aux phrases affichées, le 28 décembre 2026 : 23 réécrites, dans les unités 20, 23, 26, 28, 29, 30, 33, 34, 42 et 48 ; elles demandaient une chose absente de l'écran, souvent tirée du dialogue. Fusionné le 28 décembre 2026, avec l'accord de l'utilisateur.
- Tirage des questions allégé le 28 décembre 2026 : le test « questions sans double réponse » dépassait de nouveau 30 secondes. `tirer`, dans `src/domaine/epreuves.ts`, sort les phrases une à une au lieu de mélanger toute la liste ; même hasard, mais pas les mêmes questions qu'avant pour une graine donnée (deux tests ajoutés). La suite de tests passe de 132 à 54 secondes. Fusionné le 28 décembre 2026, avec l'accord de l'utilisateur.
- Composition des séances, corrigée le 28 décembre 2026 : la même question pouvait être posée deux fois de suite pour deux mots différents (test ajouté).
- Bilan de fin d'unité, corrigé le 27 décembre 2026 : il pouvait reposer la phrase vue la veille pour un verbe ou une notion ; il l'évite tant qu'il en reste d'autres (test ajouté).
- Calcul des exercices allégé le 27 décembre 2026, avec les unités 33 et 34 : un test dépassait 30 secondes parce que le contenu a grandi. `src/domaine/epreuves.ts` range les phrases par mot ; 18 935 exercices comparés avant et après, tous identiques ; le test passe de 25 à 9 secondes.
- Outils de rédaction des unités rangés dans `scripts/redaction/` le 28 décembre 2026 : lire son `README.md` avant d'écrire une unité. Rejoués sur 37 et 38, ils redonnent exactement le même contenu.

- « Mon cahier » découpé par unité le 28 décembre 2026, fusionné le 29 avec l'accord de l'utilisateur : une section repliable par unité dans Règles, Verbes et Mots, toutes fermées à l'ouverture sauf s'il n'y en a qu'une ; environ 4 500 pixels de haut au lieu de 108 000 à 340 000. Fermée, une section s'imprime en entier (texte des PDF comparé avant et après, rien de perdu) et la recherche du navigateur l'ouvre (essayé dans Chromium seulement). L'écran « Chercher » n'a pas changé. Rangement dans `src/domaine/cahier.ts`, composant `Depliant`, tests dans `tests/cahier.test.tsx`.

## Reste
- Phase 9 seulement si l'utilisateur la demande. Contenu suivant : le niveau B1, la suite à partir de `b1-57`, pas encore demandée ; accord avant chaque fusion.
- Plan accepté le 26 décembre 2026, deux unités à la fois, accord avant chaque fusion : 13 « Le temps qu'il fait » (sortir, tomber), 14 « Le téléphone » (appeler, envoyer), 15 « Goûts et envies » (préférer, jouer), 16 « Bilan A1 » (monter, arriver ; une vingtaine de mots nouveaux, trajet Chefchaouen-Casablanca).
- Textes sans enregistrement : `docs/AUDIO_MANQUANT.md`. Surtout les dialogues, les textes et les phrases de leçon.

## Commandes citées dans CLAUDE.md mais pas encore créées
- `relecture:export` et `relecture:import` : reportées sans date.

## Points connus
- Le parcours de l'unité 12 s'est arrêté deux fois sur un délai de 5 secondes (une photo d'écran, puis le retour à l'unité après « Terminer »), avec d'autres contrôles en parallèle ; joué seul, il passe en entier. La photo a de nouveau dépassé 5 secondes sur l'unité 14, deux parcours à la fois : `scripts/parcours.ts` lui laisse maintenant 20 secondes. Cause du second arrêt non établie : si « Terminer » reste sans effet, chercher dans `src/ecrans/Seance.tsx`.
- Les enregistrements des unités 9 à 56 ont été comparés à leur texte par transcription automatique ; personne ne les a écoutés.
- Dictée dans `npm run parcours`, corrigée le 28 décembre 2026 : le scénario sautait des semaines, et les révisions en retard passaient avant les dictées ; il fait maintenant une séance par jour, son activé. Il photographie le début et la fin des pages de plus de 6 000 pixels : le cahier entier bloquait la photo avant d'être découpé par unité.
- `/bilan-progression` enregistre ses bilans dans `docs/bilans/`, donc dans un dépôt public : demander à l'utilisateur avant le premier vrai bilan.
- Le test de positionnement grandira avec les unités : `src/domaine/positionnement.ts` garde 15 à 25 questions jusqu'à 16 unités, vérifié par un test.
- Source de Pages remise sur « GitHub Actions » le 26 décembre 2026. Si une exécution « pages build and deployment » réapparaît après une fusion, le réglage est à refaire : elle peut écraser l'application.
- Réglages GitHub Pages qui ont débloqué la publication : `INSTALLATION.md`, section 2.
- Installation, mode avion, reprise, son, micro, mode silencieux, sauvegarde et choix d'un fichier essayés sur iPhone par l'utilisateur le 26 décembre 2026 : OK. L'impression n'était pas dans la liste. En session cloud, seul Chromium est disponible.
- Formes incertaines : écartées, ou gardées avec une courte note visible. Le champ `doute` reste dans les fichiers.
- `content/essais.json` ne sert qu'à la page des composants : jamais proposé à l'étude.
- Ouvrir directement Parcours ou une unité, sans cache, reste sous 90 en performance (83 à 85) : ces écrans attendent tout le contenu. Une fois l'application installée, tout vient du téléphone.
- `sources/` disparaît avec la machine : `npm run sources:telecharger`.
- Hugging Face est accessible dans l'environnement cloud « Darija », avec un jeton enregistré comme secret réseau ; pas dans les autres.
- Personne n'a écouté les enregistrements : voir `SOURCES.md`. Un fichier remplacé sous le même nom reste dans l'ancienne version sur le téléphone jusqu'à « Libérer la place ».
- Une sauvegarde faite après la Phase 4 (version 2) ne s'ouvre pas dans une version antérieure ; l'inverse fonctionne.
- Ne pas lancer deux `npm run parcours` à la fois. Pour jouer plusieurs unités ensemble : construire une fois (`npx vite build`), puis `PORT=… node scripts/parcours.ts <dossier> <unité>` avec un port différent pour chacune.
- Fermer l'application pendant les questions d'une lecture fait recommencer cette lecture (2 ou 3 questions).
