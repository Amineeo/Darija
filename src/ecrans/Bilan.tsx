import { useEffect, useState } from 'react';
import { ecrireNote, NOMS_COMPETENCES, noteSur20 } from '../domaine/bilan.ts';
import { estReussi } from '../domaine/contenu.ts';
import { typographier } from '../domaine/phrase.ts';
import type { Seance } from '../domaine/seance.ts';
import { abandonnerSeance, commencerRattrapage, terminerBilan } from '../donnees/seances.ts';
import type { TestFait } from '../schemas/index.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { BarreProgression, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';
import { jouerSon } from '../ui/sons.ts';

/** Note sur 20 et détail par compétence. */
export function DetailBilan({ test }: { test: Pick<TestFait, 'details'> }) {
  return (
    <ul className="space-y-3 rounded-carte bg-surface p-5 text-left">
      {test.details.map((d) => (
        <li key={d.competence}>
          <p className="flex justify-between font-medium"><span>{NOMS_COMPETENCES[d.competence]}</span><span className="font-bold">{d.justes} sur {d.total}</span></p>
          <div className="mt-1.5 flex"><BarreProgression nom={NOMS_COMPETENCES[d.competence]} valeur={d.justes} total={d.total} /></div>
        </li>
      ))}
    </ul>
  );
}

export function ResultatBilan({ seance, onSeance }: { seance: Seance; onSeance: (s: Seance) => void }) {
  const { base, ctx, contenu, reglages } = useOutils();
  const [r, setR] = useState<{ test: TestFait; premiere: boolean } | 'erreur' | null>(null);
  const [occupe, setOccupe] = useState(false);
  useEffect(() => {
    void terminerBilan(base, ctx, seance).then((x) => {
      setR(x);
      if (estReussi(x.test)) jouerSon('fin', reglages.silencieux);
    }, () => setR('erreur'));
    // Un bilan se note une fois, à l'affichage du résultat.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const quitter = () => void abandonnerSeance(base).finally(() => { window.location.hash = `#/unite/${seance.unite_id ?? ''}`; });
  if (r === null) return null;
  if (r === 'erreur') return <Etat type="erreur" titre="Note indisponible" detail="Tes réponses sont bien enregistrées. Quitte puis rouvre la séance." action="Revenir" onAction={() => { window.location.hash = '#/'; }} />;

  const { test, premiere } = r;
  const reussi = estReussi(test);
  const suivante = contenu.unites[contenu.unites.findIndex((u) => u.id === test.unite_id) + 1];
  const situation = contenu.situations.get(test.unite_id);
  const revoir = async () => {
    setOccupe(true);
    const s = await commencerRattrapage(base, ctx, contenu, test.unite_id).catch(() => null);
    if (s) onSeance(s);
    else quitter();
  };
  return (
    <>
      <div className="flex-1 space-y-5 text-center">
        <Zellige anime poses={Math.floor((test.justes / test.total) * 8)} className="mx-auto size-32" />
        <div>
          <h1 className="text-titre1 font-bold">{reussi ? 'Bilan réussi' : 'Encore un effort'}</h1>
          <p className="text-titre1 font-bold text-action">{ecrireNote(noteSur20(test))} sur 20</p>
        </div>
        <DetailBilan test={test} />
        <p className="font-semibold">
          {typographier(
            !reussi
              ? 'Il faut 16 sur 20 pour ouvrir l’unité suivante. Revois d’abord ce qui a été raté, puis retente : les questions changeront.'
              : premiere && suivante
                ? `${suivante.statut === 'planifiee' ? `Prochaine unité : ${suivante.titre}. Elle est encore en préparation.` : `Unité ouverte : ${suivante.titre}.`}${situation ? ' Il te reste aussi le défi final.' : ''}`
                : situation ? 'Il te reste le défi final, si tu ne l’as pas encore joué.' : 'Unité acquise.',
          )}
        </p>
      </div>
      <div className="space-y-2">
        {!reussi && <Bouton chargement={occupe} onClick={() => void revoir()}>Revoir mes erreurs</Bouton>}
        <Bouton variante={reussi ? 'principal' : 'discret'} className="w-full" disabled={occupe} onClick={quitter}>{reussi ? 'Terminer' : 'Plus tard'}</Bouton>
      </div>
    </>
  );
}
