import { useEffect, useRef, useState } from 'react';
import { connus, type Avancement } from '../domaine/contenu.ts';
import type { ReponseDonnee } from '../domaine/journal.ts';
import { estFinie, type Activite, type Seance } from '../domaine/seance.ts';
import { typographier } from '../domaine/phrase.ts';
import type { BilanSeance, Serie as EtatSerie } from '../domaine/recompenses.ts';
import { abandonnerSeance, contester, lireBilan, lireSituation, passerEcran, repondre, seanceEnCours } from '../donnees/seances.ts';
import type { ElementRef, Resultat } from '../schemas/index.ts';
import { Bouton, BoutonIcone } from '../ui/composants/Bouton.tsx';
import { PanneauCorrection } from '../ui/composants/Panneaux.tsx';
import { PhraseColoree } from '../ui/composants/Phrase.tsx';
import { Releve, Serie } from '../ui/composants/Progres.tsx';
import { BarreProgression, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';
import { jouerSon } from '../ui/sons.ts';
import { JeuEpreuve, type Reponse } from './epreuves.tsx';
import { EcranLecon } from './lecon.tsx';

const accueil = () => { window.location.hash = '#/'; };
const juste = (r: Resultat) => r === 'exact' || r === 'variante';

/** Résultat d'un élément : une phrase fausse remet chacun de ses éléments à revoir. */
const elementsNotes = (a: Extract<Activite, { type: 'epreuve' }>, r: Reponse): ReponseDonnee['elements'] =>
  a.epreuve.elements.map((element: ElementRef, i) => {
    const resultat = r.detail?.[i] ?? r.resultat;
    return { element, resultat, nature_erreur: juste(resultat) ? null : a.epreuve.nature_erreur, ...(r.note ? { note: r.note } : {}) };
  });

function Fin({ seance }: { seance: Seance }) {
  const { base, ctx, contenu, reglages } = useOutils();
  const [b, setB] = useState<{ bilan: BilanSeance; serie: EtatSerie } | 'erreur' | null>(null);
  useEffect(() => {
    void lireBilan(base, ctx, seance).then(setB, () => setB('erreur'));
    jouerSon('fin', reglages.silencieux);
    // Le son suit la fin de séance, pas un changement de réglage.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const terminer = () => void abandonnerSeance(base).finally(accueil);
  if (b === null) return null;
  if (b === 'erreur') return <Etat type="erreur" titre="Bilan indisponible" detail="Tes réponses sont bien enregistrées." action="Terminer" onAction={terminer} />;
  const { bilan, serie } = b;
  const finies = contenu.lecons.filter((l) => bilan.lecons.includes(l.lecon.id));
  const suivante = finies.length > 0 ? contenu.lecons[contenu.lecons.indexOf(finies.at(-1) as (typeof finies)[number]) + 1] : undefined;
  const reste = Math.max(1, Math.ceil(3 - serie.ms_du_jour / 60_000));
  return (
    <>
      <div className="flex-1 space-y-5 text-center">
        <Zellige anime poses={bilan.reponses === 0 ? 8 : Math.round((bilan.justes / bilan.reponses) * 8)} className="mx-auto size-40" />
        <div>
          <h1 className="text-titre1 font-bold">{finies[0] ? 'Leçon terminée' : 'Séance terminée'}</h1>
          <p className="text-titre3 text-doux">{finies[0]?.lecon.titre ?? 'Chaque retour renforce la mémoire.'}</p>
        </div>
        <div className="flex justify-center gap-6">
          <p className="text-titre2 font-bold text-action">+ {bilan.points} points</p>
          <Serie jours={serie.jours} />
        </div>
        <div className="rounded-carte bg-surface px-5 py-1 text-left">
          <Releve
            lignes={[
              { nom: 'Bonnes réponses', valeur: `${bilan.justes} sur ${bilan.reponses}` },
              ...(bilan.mots > 0 ? [{ nom: 'Mots renforcés', valeur: String(bilan.mots) }] : []),
              ...(bilan.notions + bilan.verbes > 0 ? [{ nom: 'Grammaire et verbes', valeur: String(bilan.notions + bilan.verbes) }] : []),
              ...(bilan.corrigees > 0 ? [{ nom: 'Erreurs corrigées', valeur: String(bilan.corrigees) }] : []),
              { nom: 'Temps', valeur: `${Math.max(1, Math.round(bilan.ms / 60_000))} min` },
            ]}
          />
        </div>
        <div className="font-semibold">
          <p>{serie.validee ? 'Journée validée.' : `Encore ${reste} min pour valider ta journée.`}</p>
          {suivante && <p>{typographier(`Prochain objectif : ${suivante.lecon.titre}`)}</p>}
        </div>
      </div>
      <Bouton onClick={terminer}>Terminer</Bouton>
    </>
  );
}

export function EcranSeance() {
  const { base, ctx, contenu, reglages } = useOutils();
  const [seance, setSeance] = useState<Seance | null>(null);
  const [avance, setAvance] = useState<Avancement | null>(null);
  const [etat, setEtat] = useState<'lecture' | 'erreur' | 'pret'>('lecture');
  /** Réponse affichée : la séance enregistrée a déjà avancé, l'écran attend « Continuer ». */
  const [correction, setCorrection] = useState<{ reponse: Reponse; suite: Seance; donnee: Omit<ReponseDonnee, 'seance_id'> } | null>(null);
  const [echec, setEchec] = useState(false);
  const debut = useRef(0);
  const occupe = useRef(false);

  useEffect(() => {
    let actif = true;
    void Promise.all([seanceEnCours(base), lireSituation(base, ctx, contenu)]).then(([s, situation]) => {
      if (!actif) return;
      if (!s) return accueil();
      setAvance(situation.avancement);
      setSeance(s);
      setEtat('pret');
    }, () => { if (actif) setEtat('erreur'); });
    return () => { actif = false; };
  }, [base, ctx, contenu]);
  const position = seance?.position;
  useEffect(() => {
    debut.current = performance.now();
    window.scrollTo(0, 0);
  }, [position]);

  /** Une écriture à la fois : un double toucher ne compte pas deux réponses. */
  const ecrire = async (action: () => Promise<void>) => {
    if (occupe.current) return;
    occupe.current = true;
    setEchec(false);
    try {
      await action();
    } catch {
      setEchec(true);
    } finally {
      occupe.current = false;
    }
  };

  if (etat === 'erreur') return <main className="mx-auto max-w-cadre p-5"><Etat type="erreur" titre="Séance illisible" detail="Ta progression n’a pas changé." action="Revenir" onAction={accueil} /></main>;
  if (!seance || !avance) return null;

  const a = seance.activites[seance.position];
  const duree = () => performance.now() - debut.current;
  const suite = () => ecrire(async () => {
    const s = await passerEcran(base, ctx, seance, duree());
    setAvance((await lireSituation(base, ctx, contenu)).avancement);
    setSeance(s);
  });
  const noter = (reponse: Reponse) => ecrire(async () => {
    if (a?.type !== 'epreuve') return;
    const donnee = { exercice: a.epreuve.exercice, phrase_id: a.epreuve.phrase_id, saisie: reponse.saisie, indice: reponse.indice, duree_ms: duree(), elements: elementsNotes(a, reponse) };
    const { seance: s } = await repondre(base, ctx, seance, donnee);
    if (juste(reponse.resultat)) jouerSon('juste', reglages.silencieux);
    // Une carte se corrige elle-même.
    if (reponse.note) setSeance(s);
    else setCorrection({ reponse, suite: s, donnee });
  });
  const continuer = () => {
    if (!correction) return;
    setSeance(correction.suite);
    setCorrection(null);
  };

  const lecon = a && a.type !== 'epreuve' ? contenu.lecons.find((l) => l.lecon.id === a.repere.lecon_id)?.lecon : undefined;
  const epreuve = a?.type === 'epreuve' ? a.epreuve : null;
  const explications = correction && epreuve ? [correction.reponse.explication, epreuve.explication].filter((x, i, t) => x && t.indexOf(x) === i) : [];

  return (
    <main className={`mx-auto flex min-h-dvh max-w-cadre flex-col gap-5 px-5 pt-[max(0.75rem,env(safe-area-inset-top))] pb-[max(1.25rem,env(safe-area-inset-bottom))] ${correction ? 'pb-110' : ''}`}>
      {!estFinie(seance) && (
        <div className="flex items-center gap-3">
          <BoutonIcone icone="fermer" nom="Quitter, la séance reste enregistrée" onClick={accueil} />
          <BarreProgression nom="Avancement de la séance" valeur={seance.position + (correction ? 1 : 0)} total={seance.activites.length} />
        </div>
      )}
      {echec && <p role="alert" className="font-semibold text-revoir">L’enregistrement a échoué. Réessaie : rien n’a été perdu.</p>}

      {estFinie(seance) && <Fin seance={seance} />}
      {a?.type === 'epreuve' && <JeuEpreuve key={seance.position} epreuve={a.epreuve} reprise={a.reprise > 0} corrigee={correction !== null} onReponse={(r) => void noter(r)} />}
      {a && a.type !== 'epreuve' && (lecon
        ? <EcranLecon key={seance.position} activite={a} lecon={lecon} vus={connus(contenu, avance)} onSuite={() => void suite()} />
        : <Etat type="erreur" titre="Leçon introuvable" detail="Elle a changé depuis le début de la séance." action="Passer" onAction={() => void suite()} />)}

      {correction && epreuve && (
        <PanneauCorrection
          resultat={correction.reponse.resultat}
          explication={explications.length > 0 && <>{explications.map((x) => <span key={x} className="block">{typographier(x ?? '')}</span>)}</>}
          onContinuer={continuer}
          onContester={correction.reponse.contestable ? () => void ecrire(async () => {
            const s = await contester(base, ctx, correction.suite, correction.donnee);
            setCorrection({ ...correction, suite: s, reponse: { ...correction.reponse, resultat: 'variante', explication: 'Noté. Ta réponse compte comme juste.', contestable: false } });
          }) : undefined}
        >
          {epreuve.correction && <PhraseColoree phrase={epreuve.correction} vue={reglages.vue} />}
        </PanneauCorrection>
      )}
    </main>
  );
}
