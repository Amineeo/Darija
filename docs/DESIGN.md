# Système de design « Zellige »

Idée : **chaque étape réussie pose un carreau**, et une unité est une étoile à huit carreaux qui se complète.
Catalogue vivant : route `#/composants`. Valeurs : `src/styles/variables.css`, seul fichier contenant des couleurs.

## Principes
- Une seule action principale par écran, en bas, atteignable au pouce.
- Le zellige sert à montrer la progression ou une étape du voyage, jamais à remplir un vide.
- Grands titres, textes courts, fond calme : la phrase en darija est l'élément le plus visible.
- L'arabe d'abord et en grand, le latin en appui, le français en dernier.

## Couleurs (clair / sombre)

| Variable | Clair | Sombre | Emploi |
|---|---|---|---|
| `fond` | `#eef3f1` | `#0c1614` | arrière-plan |
| `surface` | `#ffffff` | `#152420` | cartes, panneaux |
| `encre` | `#10231f` | `#eaf3ef` | texte |
| `doux` | `#4d625c` | `#a2b8b0` | texte secondaire |
| `trait` | `#cddad5` | `#2d413b` | séparateurs, fonds de barre |
| `contour` | `#71877f` | `#6f877e` | bords des champs et boutons |
| `action` | `#0b5d4b` | `#5fd0ae` | action, réussite |
| `revoir` | `#2157a8` | `#97c0ff` | réponse à revoir |
| `craie` | `#ffffff` | `#dfe9e5` | murs, voiles et écume des paysages |
| `vert`, `bleu`, `soleil`, `vide` | | | carreaux, paysages |

**Une erreur n'est jamais rouge :** le rouge désigne le verbe. Elle est dite par une icône, un titre et une explication.

## Décors
- Cinq thèmes : `data-decor` sur `<html>`, ou sur un aperçu. Un thème ne change que `fond`, `surface`, `trait`, `vert`, `bleu`, `soleil`, `vide` ; un test le vérifie, avec les contrastes.
- Quatre motifs pour `BandeauZellige` : étoiles, losanges, écailles, vagues.

## Grammaire

| Nature | Clair | Sombre | Second repère | Vue |
|---|---|---|---|---|
| Verbe | `#b3201a` | `#ff9489` | trait plein | Essentiel |
| Préposition | `#9a4a00` | `#ffb066` | pointillés | Essentiel |
| Connecteur | `#7130bd` | `#cfabff` | double trait | Essentiel |
| Nom | `#1a55b0` | `#97c0ff` | – | Analyse |
| Adjectif | `#1b6e37` | `#86dba0` | – | Analyse |
| Pronom, possessif | `#08696a` | `#6adad4` | – | Analyse |
| Négation, interrogatif | `#74492a` | `#dfbb93` | encadré | Analyse |

- Une préposition collée est colorée seule dans les trois lignes ; liaison des lettres vérifiée par l'utilisateur sur son iPhone.
- En latin, le radical du verbe est gras. En arabe, la graisse reste uniforme.
- `PhraseColoree` coupe toute couleur dès qu'un mot est à trouver.

## Typographie
- Français et latin : **Alexandria**. Arabe : **Noto Kufi Arabic**, car Alexandria n'a pas ڭ.
- Tailles en `rem`, multipliées par `--echelle` (réglage de taille). Arabe : au moins 1,5 fois le latin.
- `titre1` 30, `titre2` 24, `titre3` 19, `latin` 17, `corps` 16, `petit` 14, `arabe` 26, `arabe-grand` 34 px.

## Formes et mouvement
- Espacements : multiples de 4 px. Marge d'écran : 20 px. Largeur maximale : 430 px.
- Rayons : 8, 14, 20, 28 px. Une seule ombre, pour les panneaux.
- Cibles : 44 px au minimum, 56 px pour les actions.
- Durées : 150, 220 et 300 ms, sur `transform` et `opacity`. Coupées par `prefers-reduced-motion` ou `data-animations="reduites"`.
- Thème : celui du système, ou forcé par `data-theme` sur `<html>`.
- Impression : toujours en clair, sans navigation ; une fiche ne se coupe pas entre deux pages.

## Choix
- `Segments` : une valeur parmi quelques-unes. `Pastilles` : plusieurs valeurs, chacune cochée d'un signe, jamais par la couleur seule.
- États d'une unité sur le chemin : terminée, en cours, ouverte, verrouillée, à venir.
- `Depliant` : section repliable d'une longue page. Le titre dit ce qu'elle contient ; fermée, elle s'imprime en entier et la recherche du navigateur l'ouvre.

## Suivi
- `Colonnes` : une série dans le temps ; glisser le doigt lit un jour, « Voir les chiffres » donne le tableau. `Barres` : un taux par ligne, toujours écrit. Une seule couleur : la valeur ne dépend jamais d'une teinte.
- `Paysage` et `Tampon` : une ambiance et un emblème par étape du voyage. `Etoiles` : maîtrise, de 1 à 5.
- Une baisse se dit avec ce qu'il faut faire, jamais comme un reproche.

## Son
- `BoutonSon` : à côté de toute phrase enregistrée, jamais là où un mot est à trouver. Un son illisible change d'icône et de nom.
- `Ecouteur` : grande commande d'un exercice, avec « Plus lentement ». Une phrase sans enregistrement n'a pas de bouton.
- `Segments` passe sur quatre colonnes au-delà de cinq valeurs.

## Icônes
Phosphor, contour au repos, plein pour l'onglet actif et les récompenses. Une icône nouvelle s'ajoute dans `Icone.tsx`.

## Contrôles
- Les valeurs par défaut de Tailwind sont supprimées : seules celles du système existent.
- `tests/design.test.ts` mesure les contrastes et refuse toute couleur, taille ou forme arbitraire dans un écran.
- `npm run captures -- <dossier> [route…]` photographie le build en quatre variantes et signale débordements, cibles trop petites, contrastes insuffisants et requêtes externes. **Regarder les images reste obligatoire.**
