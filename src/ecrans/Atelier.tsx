import { useEffect, useMemo, useState } from 'react';
import { etudie, QUESTIONS_ATELIER, typesPossibles, type TypeAtelier } from '../domaine/atelier.ts';
import { connus } from '../domaine/contenu.ts';
import { NOMS_PERSONNES, NOMS_TEMPS } from '../domaine/grammaire.ts';
import { commencerAtelier, lireSituation, type Situation } from '../donnees/seances.ts';
import type { Personne, Temps } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Pastilles } from '../ui/composants/Saisies.tsx';
import { Etat } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';

const RETOUR = { nom: 'Parcours', route: '#/parcours' } as const;
const NOMS_TYPES: Record<TypeAtelier, string> = {
  completer: 'Compléter une phrase', personne: 'Changer de personne', temps: 'Changer de temps', negatif: 'Mettre au négatif', question: 'Répondre à une question',
};

export function Atelier() {
  const { base, ctx, contenu } = useOutils();
  const [s, setS] = useState<Situation | 'erreur' | null>(null);
  const [verbes, setVerbes] = useState<readonly string[] | null>(null);
  const [temps, setTemps] = useState<readonly Temps[] | null>(null);
  const [personnes, setPersonnes] = useState<readonly Personne[] | null>(null);
  const [types, setTypes] = useState<readonly TypeAtelier[] | null>(null);
  const [occupe, setOccupe] = useState(false);
  const [vide, setVide] = useState(false);
  useEffect(() => {
    void lireSituation(base, ctx, contenu).then(setS, () => setS('erreur'));
  }, [base, ctx, contenu]);
  const e = useMemo(() => (s === null || s === 'erreur' ? null : etudie(contenu, connus(contenu, s.avancement))), [contenu, s]);

  if (s === 'erreur') return <Cadre onglet="parcours" titre="Conjuguer" retour={RETOUR}><Etat type="erreur" titre="Atelier indisponible" detail="Ta progression n’a pas changé." action="Revenir au parcours" onAction={() => { window.location.hash = '#/parcours'; }} /></Cadre>;
  if (s === null || !e) return <Cadre onglet="parcours" titre="Conjuguer" retour={RETOUR}><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (e.formes.length === 0) {
    return <Cadre onglet="parcours" titre="Conjuguer" retour={RETOUR}><Etat type="vide" titre="Aucun verbe pour l’instant" detail="L’atelier s’ouvre avec les premiers verbes, à la leçon 5 de la première unité." action="Voir mes leçons" onAction={() => { window.location.hash = `#/unite/${s.unite?.entree.id ?? ''}`; }} /></Cadre>;
  }

  const possibles = typesPossibles(e);
  const choix = { verbes: verbes ?? e.verbes.map((v) => v.id), temps: temps ?? e.temps, personnes: personnes ?? e.personnes, types: types ?? possibles };
  const complet = Object.values(choix).every((l) => l.length > 0);
  const lancer = async (defi: boolean) => {
    setOccupe(true);
    setVide(false);
    try {
      if (await commencerAtelier(base, ctx, contenu, { ...choix, defi })) window.location.hash = '#/seance';
      else setVide(true);
    } catch {
      setS('erreur');
    } finally {
      setOccupe(false);
    }
  };
  return (
    <Cadre
      onglet="parcours" titre="Conjuguer" retour={RETOUR}
      action={
        <>
          <Bouton chargement={occupe} disabled={!complet} onClick={() => void lancer(false)}>Commencer</Bouton>
          <Bouton variante="discret" icone="chrono" className="w-full" disabled={occupe || !complet} onClick={() => void lancer(true)}>Défi : une minute chrono</Bouton>
        </>
      }
    >
      <p>{QUESTIONS_ATELIER} exercices au plus, sur ce que tu as déjà étudié.</p>
      <Pastilles nom="Verbes" options={e.verbes.map((v) => ({ valeur: v.id, texte: v.francais[0] ?? '' }))} valeurs={choix.verbes} onChange={setVerbes} />
      {e.temps.length > 1 && <Pastilles nom="Temps" options={e.temps.map((t) => ({ valeur: t, texte: NOMS_TEMPS[t] }))} valeurs={choix.temps} onChange={setTemps} />}
      <Pastilles nom="Personnes" options={e.personnes.map((p) => ({ valeur: p, texte: NOMS_PERSONNES[p] }))} valeurs={choix.personnes} onChange={setPersonnes} />
      <Pastilles nom="Exercices" options={possibles.map((t) => ({ valeur: t, texte: NOMS_TYPES[t] }))} valeurs={choix.types} onChange={setTypes} />
      <div className="space-y-1 text-petit text-doux">
        {!e.negatif && <p>Le négatif et les autres temps s’ajouteront ici avec leurs leçons.</p>}
        {s.enCours && <p>Commencer ici remplace ta séance en cours. Tes réponses restent enregistrées.</p>}
      </div>
      {!complet && <p role="status" className="font-semibold">Garde au moins un choix par ligne.</p>}
      {vide && <p role="status" className="font-semibold">Aucun exercice avec ces choix. Ajoute un verbe ou une personne.</p>}
    </Cadre>
  );
}
