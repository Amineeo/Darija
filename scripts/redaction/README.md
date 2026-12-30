# Outils de rédaction d'une unité

Ils transforment des fichiers courts en JSON complet (arabe, mot à mot, parties, natures) dans `content/`. L'application ne les utilise pas. Ils demandent Python avec `pyarrow` et les sources (`npm run sources:telecharger`).

## Étapes
1. Prendre `unites/u51[a-d].py` et `unites/u52[a-d].py` comme modèle, et créer `u53a.py` à `u53d.py`. Chaque fichier importe le précédent :
   - `a` : noms (`N`), autres formes (`u.defs`), conjugaisons (`u.verbe`) ;
   - `b` : mots de l'unité (`M`) ;
   - `c` : fiches, dialogue, texte, mise en situation, note culturelle ;
   - `d` : exercices, leçons, formes propres aux écoutes, enregistrements (`ec`).
2. Passer l'unité à `redigee` dans `content/curriculum.json`, ajouter ses notions à `content/grammaire.json`.
3. Chercher avant d'écrire : `python3 scripts/redaction/chercher.py mots` (doublons), `mot <clé>` (forme déjà employée), `doda '<regex>:::20'` (enregistrements libres).
4. `python3 scripts/redaction/ecrire.py --essai 47` : formes inconnues, sans rien écrire.
5. `bash scripts/redaction/generer.sh 47 48` : écrit, importe les sons, valide. Dans cet ordre si la seconde unité réutilise les mots de la première. Ne pas régénérer une unité ancienne : elle se relierait à des mots enseignés plus tard ; corriger son JSON.
6. `python3 scripts/redaction/controler.py b1-47-medias` : mot à mot. `∅` : mot darija sans français ; `!!` : mot français sans darija. Tout relire, pas seulement ces signes.
7. `bash scripts/redaction/muets.sh` : moins de 15 % de mots sans enregistrement.
8. `python3 scripts/redaction/vider.py b1-47-medias > fichier` : texte à donner à `relecteur-darija`.
9. `npm run verifier`, puis les parcours, une unité à la fois, sans toucher au contenu pendant ce temps. `planche.py` assemble les captures.

`formes.py '<regex>'` : formes déjà employées et leur glose. `erreurs.py u81c` : formes inconnues d'un module en cours d'écriture. `sons.py <rangs>`, puis `transcrire.py <rangs>`, lancé depuis `scripts/redaction` : comparer un enregistrement à son texte ; il demande `torch` et `transformers`. Si l'hôte Xet de Hugging Face est bloqué, lancer avec `HF_HUB_DISABLE_XET=1`.

## Écrire une phrase
`"latin || français"`. Le français est coupé par `|`, dans l'ordre des mots darija. Un numéro (à partir de 0) relie un morceau à d'autres mots : `|2,3 me rappelle`, `|-` pour aucun.

- `_` lie un groupe : `koul_nhar`.
- `mot{glose_ici}` change la glose pour cette phrase ; `#nature`, `#nature-` (retire le lien vers le mot), `@id` et `=arabe` changent le reste : `koul{chaque#autre-=كل}`.
- Une forme s'écrit `clé ; arabe ; nature ; id|- ; parties|- ; glose`. Elle doit être définie avant le premier exercice qui la cite comme distracteur.
- Si un connecteur et un verbe ont une seule traduction (« en courant »), ne relier que le verbe, sinon la couleur est fausse.
- Lettres permises : voir la translittération dans `docs/SPEC.md` ; ni `o`, ni `u` seul, ni گ (écrire ڭ).
- Pas de `{…}` dans les textes libres (explications, choix) : il resterait visible.
- « J'observe » n'affiche que sa consigne et les phrases citées, pas le dialogue : la consigne doit porter sur ces phrases.
- Un parcours dure environ 25 minutes avec 82 unités, et s'allonge avec le contenu : le lancer en arrière-plan, sans limite de 10 minutes.
