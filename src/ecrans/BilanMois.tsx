import { useCallback, useState } from 'react';
import type { Priorite } from '../domaine/mois.ts';
import { typographier } from '../domaine/phrase.ts';
import { nomProgression } from '../domaine/progression.ts';
import { pourcent } from '../domaine/statistiques.ts';
import { remettreFichier } from '../donnees/fichiers.ts';
import { commencerRenfort } from '../donnees/seances.ts';
import { exporterProgression, lireBilanMois } from '../donnees/suivi.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Releve } from '../ui/composants/Progres.tsx';
import { BarreProgression, Carte, Etat } from '../ui/composants/Structure.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { useLecture } from './lecture.ts';
import { duree, EcranSuivi, jourCourt, nombre, pluriel } from './suivi.tsx';

/** Titre et conseil : chaque priorité dit quoi faire, jamais seulement ce qui manque. */
function conseil(p: Priorite): { titre: string; texte: string } {
  switch (p.type) {
    case 'notion': return { titre: p.nom, texte: `${pourcent(p.taux)} % de réussite. Relis la règle, puis refais des exercices ciblés.` };
    case 'verbe': return { titre: `Le verbe « ${p.nom} »`, texte: `${pourcent(p.taux)} % de réussite. Quelques minutes d’atelier suffisent souvent.` };
    case 'produire': return { titre: 'Écrire et parler davantage', texte: `Tu comprends à ${p.comprendre} %, tu produis à ${p.produire} %. Rejoue une situation en écrivant tes réponses.` };
    case 'retention': return { titre: 'Alléger les nouveautés', texte: `Tu retiens ${p.reelle} % de tes révisions, pour ${p.visee} % visés. Baisse le nombre de nouveaux mots pendant une semaine.` };
    case 'regularite': return { titre: 'Des séances plus régulières', texte: `${pluriel(p.jours, 'jour')} d’étude sur 30. Trois minutes un jour chargé valent mieux qu’une longue séance isolée.` };
  }
}
const ROUTES: Record<Priorite['type'], { route: string; nom: string }> = {
  notion: { route: '#/notion/', nom: 'Relire la règle' }, verbe: { route: '#/atelier', nom: 'Ouvrir l’atelier' }, produire: { route: '#/lire', nom: 'Choisir une situation' }, retention: { route: '#/moi', nom: 'Régler le rythme' }, regularite: { route: '#/', nom: 'Faire une séance courte' },
};

export function BilanDuMois() {
  const { base, ctx, contenu } = useOutils();
  const { lu } = useLecture(useCallback(() => lireBilanMois(base, ctx, contenu), [base, ctx, contenu]));
  const [message, setMessage] = useState<{ texte: string; echec?: boolean } | null>(null);
  const [occupe, setOccupe] = useState(false);
  const agir = async (action: () => Promise<string | null>, echec: string) => {
    setOccupe(true);
    try {
      const texte = await action();
      setMessage(texte ? { texte } : null);
    } catch {
      setMessage({ texte: echec, echec: true });
    } finally {
      setOccupe(false);
    }
  };
  const exporter = () => agir(async () => {
    const p = await exporterProgression(base, ctx, contenu);
    return (await remettreFichier(nomProgression(p.exporte_le, p.fuseau), JSON.stringify(p))) ? 'Fichier prêt. Joins-le à la conversation avec Claude pour une analyse.' : null;
  }, 'L’export a échoué. Ta progression n’a pas changé.');

  return (
    <EcranSuivi titre="Bilan du mois" lu={lu}>
      {({ bilan: b, avant }) => {
        if (b.reponses === 0) return <Etat type="vide" titre="Pas encore de bilan" detail="Il se construit avec tes séances des 30 derniers jours." action="Commencer" onAction={() => aller('#/')} />;
        const elements = b.priorites.flatMap((p) => ('elements' in p ? p.elements : []));
        const travailler = () => agir(async () => {
          if (!(await commencerRenfort(base, ctx, contenu, elements))) return 'Aucun exercice à préparer pour l’instant.';
          aller('#/seance');
          return null;
        }, 'La séance n’a pas pu être préparée.');
        return (
          <>
            <p className="text-doux">Du {jourCourt(b.periode.de)} au {jourCourt(b.periode.a)}, d’après toutes tes réponses.{avant ? ` Prochain bilan dans ${pluriel(avant, 'jour')}.` : ''}</p>
            <Carte>
              <Releve lignes={[
                { nom: 'Jours d’étude', valeur: `${b.jours} sur 30` },
                { nom: 'Temps', valeur: duree(b.ms) },
                { nom: 'Réponses', valeur: nombre(b.reponses) },
                { nom: 'Souvenir réel', valeur: b.retention.total > 0 ? `${pourcent(b.retention)} %` : 'Pas encore' },
              ]} />
            </Carte>
            <Carte>
              <h2 className="text-titre3 font-bold">Compétences</h2>
              {b.competences.some((c) => c.avant) && <p className="text-petit text-doux">Comparées aux 30 jours précédents</p>}
              <ul className="mt-3 space-y-4">
                {b.competences.map((c) => {
                  const ecart = c.avant ? pourcent(c.taux) - pourcent(c.avant) : null;
                  return (
                    <li key={c.cle}>
                      <p className="flex justify-between gap-3 font-medium"><span>{c.taux.nom}</span><span className="font-bold">{c.assez ? `${pourcent(c.taux)} %` : 'Trop peu de réponses'}</span></p>
                      {c.assez && <div className="mt-1.5 flex"><BarreProgression nom={c.taux.nom} valeur={c.taux.justes} total={c.taux.total} /></div>}
                      {c.assez && ecart !== null && <p className="mt-1 text-petit text-doux">{ecart === 0 ? 'Stable' : `${ecart > 0 ? 'En hausse' : 'En baisse'}, ${pourcent(c.taux) - ecart}\u00a0% avant`}</p>}
                    </li>
                  );
                })}
              </ul>
            </Carte>
            <section>
              <h2 className="text-titre2 font-bold">{b.priorites.length > 0 ? 'Mes priorités' : 'Rien d’urgent'}</h2>
              {b.priorites.length === 0 && <p className="text-doux">Continue au même rythme : tes révisions suffisent.</p>}
              <ol className="mt-2 space-y-3">
                {b.priorites.map((p, i) => {
                  const { titre, texte } = conseil(p);
                  const { route, nom } = ROUTES[p.type];
                  const cible = p.type === 'notion' ? `${route}${p.taux.cle}` : route;
                  return <li key={p.type}><Carte><p className="font-bold">{i + 1}. {typographier(titre)}</p><p>{typographier(texte)}</p><a href={cible} className="inline-flex min-h-11 items-center font-semibold text-action underline">{nom}</a></Carte></li>;
                })}
              </ol>
            </section>
            {message && <p role={message.echec ? 'alert' : 'status'} className={`font-semibold ${message.echec ? 'text-revoir' : 'text-action'}`}>{message.texte}</p>}
            <div className="space-y-3">
              {elements.length > 0 && <Bouton disabled={occupe} onClick={() => void travailler()}>Travailler ces points</Bouton>}
              <Bouton variante="secondaire" icone="exporter" disabled={occupe} onClick={() => void exporter()}>Exporter pour analyse</Bouton>
              <p className="text-petit text-doux">L’export contient tes réponses des 60 derniers jours. Il reste chez toi tant que tu ne l’envoies pas. Pour restaurer ta progression, utilise plutôt la sauvegarde.</p>
            </div>
          </>
        );
      }}
    </EcranSuivi>
  );
}
