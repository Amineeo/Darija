import { useEffect, useRef, useState } from 'react';
import { connus, type Avancement, type Contenu } from '../domaine/contenu.ts';
import type { ReponseDonnee } from '../domaine/journal.ts';
import { estFinie, type Activite, type Seance } from '../domaine/seance.ts';
import { typographier } from '../domaine/phrase.ts';
import { questionsMax } from '../domaine/positionnement.ts';
import { diagnostiquer } from '../domaine/diagnostic.ts';
import type { BilanSeance } from '../domaine/recompenses.ts';
import { GAINS } from '../domaine/quetes.ts';
import { abandonnerSeance, adapterSons, contester, lireBilan, lireSituation, noterOral, passerEcran, repondre, repondreTest, seanceEnCours, type FinSeance } from '../donnees/seances.ts';
import { estJouable } from '../donnees/sons.ts';
import type { ElementRef, NatureErreur, Resultat } from '../schemas/index.ts';
import { Bouton, BoutonIcone } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { PanneauCorrection } from '../ui/composants/Panneaux.tsx';
import { PhraseColoree } from '../ui/composants/Phrase.tsx';
import { Quete, Releve, Serie } from '../ui/composants/Progres.tsx';
import { AvecSon } from '../ui/composants/Son.tsx';
import { BarreProgression, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';
import { arreterSon } from '../ui/lecteurSon.ts';
import { jouerSon } from '../ui/sons.ts';
import { JeuEpreuve, type Reponse } from './epreuves.tsx';
import { ResultatBilan } from './Bilan.tsx';
import { EcranLecon, Rappel } from './lecon.tsx';
import { ResultatPositionnement } from './Positionnement.tsx';
import { Scene } from './Scene.tsx';
import { Dirhams } from './suivi.tsx';

const accueil = () => { window.location.hash = '#/'; };
const juste = (r: Resultat) => r === 'exact' || r === 'variante';

/** Résultat d'un élément : une phrase fausse remet chacun de ses éléments à revoir. */
const elementsNotes = (a: Extract<Activite, { type: 'epreuve' }>, r: Reponse, nature: NatureErreur | null): ReponseDonnee['elements'] =>
  a.epreuve.elements.map((element: ElementRef, i) => {
    // Le détail suit les paires : il ne vaut que là où chaque paire est un mot à réviser. Une dictée ne note que le mot révisé.
    const resultat = (a.epreuve.exercice === 'association' || a.epreuve.exercice === 'dictee' ? r.detail?.[i] : undefined) ?? r.resultat;
    return { element, resultat, nature_erreur: juste(resultat) ? null : nature, ...(r.note ? { note: r.note } : {}) };
  });

const finiesDe = (contenu: Contenu, bilan: BilanSeance) => contenu.lecons.filter((l) => bilan.lecons.includes(l.lecon.id));

/** Temps restant d'un défi, rafraîchi chaque seconde. La question en cours va toujours à son terme. */
function Chrono({ restant, arrete }: { restant: number; arrete: boolean }) {
  const [ms, setMs] = useState(restant);
  useEffect(() => {
    if (arrete) return;
    const debut = performance.now();
    const minuterie = setInterval(() => setMs(Math.max(0, restant - (performance.now() - debut))), 250);
    return () => clearInterval(minuterie);
  }, [restant, arrete]);
  return <p role="timer" className="flex items-center gap-1 font-bold"><Icone nom="chrono" taille="petite" />{Math.ceil(ms / 1000)} s</p>;
}

function Fin({ seance }: { seance: Seance }) {
  const { base, ctx, contenu, reglages } = useOutils();
  const [b, setB] = useState<FinSeance | 'erreur' | null>(null);
  useEffect(() => {
    void lireBilan(base, ctx, contenu, seance).then(setB, () => setB('erreur'));
    jouerSon('fin', reglages.silencieux);
    // Le son suit la fin de séance, pas un changement de réglage.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const terminer = () => void abandonnerSeance(base).finally(() => { window.location.hash = seance.genre === 'atelier' ? '#/atelier' : seance.unite_id ? `#/unite/${seance.unite_id}` : '#/'; });
  if (b === null) return null;
  if (b === 'erreur') return <Etat type="erreur" titre="Bilan indisponible" detail="Tes réponses sont bien enregistrées." action="Terminer" onAction={terminer} />;
  const { bilan, serie, quetes, dirhams, niveau, monte, badges } = b;
  const titre = finiesDe(contenu, bilan).length > 0 ? 'Leçon terminée' : seance.chrono ? 'Défi terminé' : seance.genre === 'atelier' ? 'Atelier terminé' : 'Séance terminée';
  const finies = finiesDe(contenu, bilan);
  const suivante = finies.length > 0 ? contenu.lecons[contenu.lecons.indexOf(finies.at(-1) as (typeof finies)[number]) + 1] : undefined;
  const reste = Math.max(1, Math.ceil(3 - serie.ms_du_jour / 60_000));
  return (
    <>
      <div className="flex-1 space-y-5 text-center">
        <Zellige anime poses={bilan.reponses === 0 ? 8 : Math.round((bilan.justes / bilan.reponses) * 8)} className="mx-auto size-40" />
        <div>
          <h1 className="text-titre1 font-bold">{titre}</h1>
          <p className="text-titre3 text-doux">{finies[0]?.lecon.titre ?? (seance.chrono ? `${bilan.justes} bonne${bilan.justes > 1 ? 's' : ''} réponse${bilan.justes > 1 ? 's' : ''} en une minute` : 'Chaque retour renforce la mémoire.')}</p>
        </div>
        <div className="flex justify-center gap-6">
          <p className="text-titre2 font-bold text-action">+ {bilan.points} points</p>
          <Serie jours={serie.jours} />
        </div>
        {dirhams > 0 && <div className="flex justify-center gap-1.5 font-bold"><span>+</span><Dirhams nombre={dirhams} /></div>}
        {(monte || badges.length > 0) && (
          <div className="anim-pose space-y-3 rounded-carte bg-soleil p-5 text-sur-soleil">
            {monte && <div><p className="font-semibold">Niveau {niveau.niveau} atteint</p><p className="text-titre2 font-bold">{niveau.titre}</p></div>}
            {badges.map((x) => <p key={x.id} className="flex items-center justify-center gap-2 font-semibold"><Icone nom="badge" pleine />{typographier(`Badge : ${x.nom}`)}{x.paliers.length > 1 && `, palier ${x.rang}`}</p>)}
          </div>
        )}
        <div className="rounded-carte bg-surface px-5 py-1 text-left">
          <Releve
            lignes={[
              { nom: 'Bonnes réponses', valeur: `${bilan.justes} sur ${bilan.reponses}` },
              ...(bilan.mots > 0 ? [{ nom: 'Mots renforcés', valeur: String(bilan.mots) }] : []),
              ...(bilan.notions + bilan.verbes > 0 ? [{ nom: 'Grammaire et verbes', valeur: String(bilan.notions + bilan.verbes) }] : []),
              ...(bilan.oraux > 0 ? [{ nom: 'Phrases à voix haute', valeur: String(bilan.oraux) }] : []),
              ...(bilan.corrigees > 0 ? [{ nom: 'Erreurs corrigées', valeur: String(bilan.corrigees) }] : []),
              ...(bilan.combo > 2 ? [{ nom: 'Meilleure suite', valeur: `${bilan.combo} d’affilée` }] : []),
              { nom: 'Temps', valeur: `${Math.max(1, Math.round(bilan.ms / 60_000))} min` },
            ]}
          />
        </div>
        <div className="text-left">{quetes.jour.map((q) => <Quete key={q.id} texte={typographier(q.texte)} valeur={q.valeur} total={q.total} gain={GAINS.jour} />)}</div>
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
    void Promise.all([seanceEnCours(base), lireSituation(base, ctx, contenu)]).then(async ([lue, situation]) => {
      const s = lue && await adapterSons(base, lue, (audio) => !situation.reglages.silencieux && estJouable(audio));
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
    return arreterSon;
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
    // Le test ne corrige pas et n'écrit rien dans les révisions : il cherche seulement un point de départ.
    if (seance.genre === 'positionnement') return setSeance(await repondreTest(base, ctx, contenu, seance, juste(reponse.resultat), duree()));
    // Un « presque » est une affaire de prononciation : son explication suffit.
    const diagnostic = reponse.resultat === 'faux' ? diagnostiquer(contenu, a.epreuve, reponse.saisie) : null;
    const detaillee = diagnostic ? { ...reponse, explication: diagnostic.explication } : reponse;
    const donnee = { exercice: a.epreuve.exercice, phrase_id: a.epreuve.phrase_id, saisie: reponse.saisie, indice: reponse.indice, duree_ms: duree(), elements: elementsNotes(a, detaillee, diagnostic ? diagnostic.nature : reponse.resultat === 'presque' ? 'vocabulaire' : a.epreuve.nature_erreur) };
    const { seance: s } = await repondre(base, ctx, seance, donnee, contenu);
    if (juste(reponse.resultat)) jouerSon('juste', reglages.silencieux);
    // Une carte se corrige elle-même.
    if (reponse.note) setSeance(s);
    else setCorrection({ reponse: detaillee, suite: s, donnee });
  });
  const oral = (reussi: boolean) => ecrire(async () => setSeance(await noterOral(base, ctx, seance, reussi, duree())));
  const continuer = () => {
    if (!correction) return;
    setSeance(correction.suite);
    setCorrection(null);
  };

  const lecon = a && a.type !== 'epreuve' && a.repere ? contenu.lecons.find((l) => l.lecon.id === a.repere.lecon_id)?.lecon : undefined;
  const epreuve = a?.type === 'epreuve' ? a.epreuve : null;
  const questions = seance.activites.filter((x) => x.type === 'epreuve' && x.reprise === 0);
  const rang = a ? questions.indexOf(a) + 1 : 0;
  const numero = seance.genre === 'positionnement' ? `Question ${rang}` : seance.genre === 'bilan' ? `Question ${rang} sur ${questions.length}` : seance.chrono ? 'Défi' : `Exercice ${rang}`;
  const combo = seance.combo ?? 0;
  const explications = correction && epreuve ? [correction.reponse.explication, epreuve.explication].filter((x, i, t) => x && t.indexOf(x) === i) : [];

  return (
    <main className={`mx-auto flex min-h-dvh max-w-cadre flex-col gap-5 px-5 pt-[max(0.75rem,env(safe-area-inset-top))] pb-[max(1.25rem,env(safe-area-inset-bottom))] ${correction ? 'pb-110' : ''}`}>
      {!estFinie(seance) && seance.genre !== 'defi' && (
        <div className="flex items-center gap-3">
          <BoutonIcone icone="fermer" nom="Quitter, la séance reste enregistrée" onClick={accueil} />
          <BarreProgression nom="Avancement de la séance" valeur={seance.position + (correction ? 1 : 0)} total={seance.test ? questionsMax(seance.test) : seance.activites.length} />
          {seance.chrono && <Chrono key={seance.position} restant={seance.chrono.limite_ms - seance.chrono.ecoule_ms} arrete={correction !== null} />}
        </div>
      )}
      {echec && <p role="alert" className="font-semibold text-revoir">L’enregistrement a échoué. Réessaie : rien n’a été perdu.</p>}

      {estFinie(seance) && (seance.test ? <ResultatPositionnement seance={seance} /> : seance.genre === 'bilan' ? <ResultatBilan seance={seance} onSeance={setSeance} /> : <Fin seance={seance} />)}
      {a?.type === 'scene' && <Scene seance={seance} onSeance={setSeance} onQuitter={accueil} />}
      {a?.type === 'rappel' && <Rappel key={seance.position} activite={a} vus={connus(contenu, avance)} onSuite={() => void suite()} />}
      {a?.type === 'epreuve' && <JeuEpreuve key={seance.position} epreuve={a.epreuve} numero={numero} sansIndice={seance.genre === 'bilan' || seance.genre === 'positionnement'} reprise={a.reprise > 0} corrigee={correction !== null} onReponse={(r) => void noter(r)} onOral={(r) => void oral(r)} onPasser={() => void suite()} />}
      {a?.type === 'epreuve' && seance.genre === 'positionnement' && <Bouton variante="secondaire" onClick={() => void noter({ resultat: 'faux', saisie: null, indice: false })}>Je ne sais pas</Bouton>}
      {a && a.type !== 'epreuve' && a.repere && (lecon
        ? <EcranLecon key={seance.position} activite={a} lecon={lecon} vus={connus(contenu, avance)} onSuite={() => void suite()} />
        : <Etat type="erreur" titre="Leçon introuvable" detail="Elle a changé depuis le début de la séance." action="Passer" onAction={() => void suite()} />)}

      {correction && epreuve && (
        <PanneauCorrection
          resultat={correction.reponse.resultat}
          combo={juste(correction.reponse.resultat) ? (correction.suite.combo ?? combo) : 0}
          explication={explications.length > 0 && <>{explications.map((x) => <span key={x} className="block">{typographier(x ?? '')}</span>)}</>}
          onContinuer={continuer}
          onContester={correction.reponse.contestable ? () => void ecrire(async () => {
            const s = await contester(base, ctx, correction.suite, correction.donnee);
            setCorrection({ ...correction, suite: s, reponse: { ...correction.reponse, resultat: 'variante', explication: 'Noté. Ta réponse compte comme juste.', contestable: false } });
          }) : undefined}
        >
          {epreuve.correction && <AvecSon phrase={epreuve.correction}><PhraseColoree phrase={epreuve.correction} vue={epreuve.exercice === 'analyse' ? 'analyse' : reglages.vue} /></AvecSon>}
        </PanneauCorrection>
      )}
    </main>
  );
}
