import { useCallback, useEffect, useState } from 'react';
import { questionsMax, QUESTIONS_MIN, unitesATester, commencerTest } from '../domaine/positionnement.ts';
import { typographier } from '../domaine/phrase.ts';
import type { Seance } from '../domaine/seance.ts';
import { abandonnerSeance, commencerPositionnement, lireSituation, terminerPositionnement } from '../donnees/seances.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { useLecture } from './lecture.ts';
import { EcranSuivi, pluriel } from './suivi.tsx';

const RETOUR = { nom: 'Parcours', route: '#/parcours' } as const;

export function Positionnement() {
  const { base, ctx, contenu } = useOutils();
  const { lu } = useLecture(useCallback(() => lireSituation(base, ctx, contenu), [base, ctx, contenu]));
  const [occupe, setOccupe] = useState(false);
  const [echec, setEchec] = useState(false);
  const lancer = async () => {
    setOccupe(true);
    try {
      if (await commencerPositionnement(base, ctx, contenu)) aller('#/seance');
    } catch {
      setEchec(true);
    } finally {
      setOccupe(false);
    }
  };
  return (
    <EcranSuivi titre="Me situer" lu={lu} onglet="parcours" retour={RETOUR} action={(s) => s.positionnement && <Bouton chargement={occupe} onClick={() => void lancer()}>Commencer le test</Bouton>}>
      {(s) => {
        const unites = unitesATester(contenu, s.avancement);
        const test = commencerTest(unites);
        if (!test) return <Etat type="vide" titre="Presque tout est ouvert" detail="Le bilan de chaque unité suffit pour avancer plus vite." action="Voir le parcours" onAction={() => aller('#/parcours')} />;
        const premiere = contenu.unites.find((u) => u.id === unites[0]);
        return (
          <>
            <p className="text-titre3">Tu as déjà des bases ? Ce test ouvre directement les unités que tu maîtrises.</p>
            <Carte>
              <ul className="space-y-3">
                {[
                  `De ${QUESTIONS_MIN} à ${questionsMax(test)} questions, qui s’adaptent à tes réponses.`,
                  `Il porte sur ${pluriel(unites.length, 'unité')} de niveau A1, à partir de « ${premiere?.titre ?? ''} ». Rien n’est encore rédigé au-delà.`,
                  'Il ne change aucune révision et ne referme aucune unité.',
                  'Une question te bloque ? Réponds « Je ne sais pas » : c’est une réponse utile.',
                ].map((t) => <li key={t} className="flex gap-3"><span className="text-action"><Icone nom="juste" pleine /></span><span>{typographier(t)}</span></li>)}
              </ul>
            </Carte>
            {s.enCours && <p className="text-petit text-doux">Commencer ici remplace ta séance en cours. Tes réponses restent enregistrées.</p>}
            {echec && <p role="alert" className="font-semibold text-revoir">Le test n’a pas pu être préparé. Réessaie.</p>}
          </>
        );
      }}
    </EcranSuivi>
  );
}

export function ResultatPositionnement({ seance }: { seance: Seance }) {
  const { base, ctx, contenu } = useOutils();
  const [acquises, setAcquises] = useState<string[] | 'erreur' | null>(null);
  useEffect(() => {
    void terminerPositionnement(base, ctx, seance).then(setAcquises, () => setAcquises('erreur'));
    // Un test se note une fois, à l'affichage du résultat.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const { test } = seance;
  if (acquises === null || !test) return null;
  if (acquises === 'erreur') return <Etat type="erreur" titre="Résultat non enregistré" detail="Tes réponses sont gardées. Quitte puis rouvre la séance." action="Revenir" onAction={() => aller('#/')} />;
  const depart = contenu.unites.find((u) => u.id === test.unites[acquises.length]);
  const quitter = () => void abandonnerSeance(base).finally(() => aller(depart ? `#/unite/${depart.id}` : '#/parcours'));
  return (
    <>
      <div className="flex-1 space-y-5 text-center">
        <Zellige anime poses={Math.round((acquises.length / test.unites.length) * 8)} className="mx-auto size-32" />
        <div>
          <h1 className="text-titre1 font-bold">{depart ? 'Ton point de départ' : 'Tout est ouvert'}</h1>
          {depart && <p className="text-titre2 font-bold text-action">{typographier(`Unité ${depart.numero} : ${depart.titre}`)}</p>}
        </div>
        <p>{pluriel(test.justes, 'bonne')} réponse{test.justes > 1 ? 's' : ''} sur {test.total}.</p>
        <Carte className="text-left">
          {acquises.length === 0
            ? <p>{typographier('Le test n’ouvre pas d’unité de plus. Les leçons partent de là : tu iras vite sur ce que tu connais.')}</p>
            : <><p className="font-semibold">Unités ouvertes et dispensées de leçon</p><ul className="mt-2 space-y-2">{acquises.map((id) => <li key={id} className="flex gap-2"><span className="text-action"><Icone nom="juste" pleine /></span>{typographier(contenu.unites.find((u) => u.id === id)?.titre ?? '')}</li>)}</ul><p className="mt-3 text-petit text-doux">Leurs mots entreront peu à peu dans tes révisions, et leurs leçons restent accessibles.</p></>}
        </Carte>
        {!depart && <p className="text-doux">Le test ne mesure que le niveau A1 : c’est tout ce qui est rédigé.</p>}
      </div>
      <Bouton onClick={quitter}>{depart ? 'Voir cette unité' : 'Voir le parcours'}</Bouton>
    </>
  );
}
