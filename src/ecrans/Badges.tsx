import type { Badge } from '../domaine/badges.ts';
import type { Semaine } from '../domaine/statistiques.ts';
import { Releve } from '../ui/composants/Progres.tsx';
import { Carte } from '../ui/composants/Structure.tsx';
import { duree, EcranSuivi, jourCourt, LigneBadge, nombre, pluriel, useRecompenses } from './suivi.tsx';

const gagnes = (liste: readonly Badge[]) => liste.filter((b) => b.rang > 0).length;
const LIGNES: { nom: string; lire: (s: Semaine) => number; ecrire: (n: number) => string }[] = [
  { nom: 'Points', lire: (s) => s.points, ecrire: nombre },
  { nom: 'Temps', lire: (s) => s.ms, ecrire: duree },
  { nom: 'Bonnes réponses', lire: (s) => s.justes, ecrire: nombre },
  { nom: 'Jours d’étude', lire: (s) => s.jours, ecrire: nombre },
];

export function Badges() {
  const { lu } = useRecompenses();
  return (
    <EcranSuivi titre="Badges et records" lu={lu}>
      {({ badges, records: r }) => (
        <>
          <Carte>
            <h2 className="text-titre3 font-bold">Moi contre moi</h2>
            <p className="text-petit text-doux">Cette semaine, et la précédente au même jour</p>
            <table className="mt-2 w-full">
              <thead className="text-petit text-doux"><tr><th scope="col"><span className="sr-only">Mesure</span></th><th scope="col" className="pb-1 text-right font-semibold">Avant</th><th scope="col" className="pb-1 text-right font-semibold">Maintenant</th></tr></thead>
              <tbody className="divide-y divide-trait">
                {LIGNES.map((l) => (
                  <tr key={l.nom}><th scope="row" className="py-3 text-left font-normal">{l.nom}</th><td className="text-right text-doux">{l.ecrire(l.lire(r.precedente))}</td><td className="text-right font-bold">{l.ecrire(l.lire(r.semaine))}</td></tr>
                ))}
              </tbody>
            </table>
          </Carte>
          <Carte>
            <h2 className="text-titre3 font-bold">Mes records</h2>
            <Releve
              lignes={[
                { nom: 'Plus longue série', valeur: pluriel(r.serie, 'jour') },
                { nom: 'Meilleure suite', valeur: `${nombre(r.combo)} d’affilée` },
                { nom: r.jour ? `Meilleure journée, le ${jourCourt(r.jour.jour)}` : 'Meilleure journée', valeur: pluriel(r.jour?.points ?? 0, 'point') },
                { nom: 'Meilleure semaine', valeur: pluriel(r.meilleureSemaine, 'point') },
              ]}
            />
          </Carte>
          <section>
            <h2 className="text-titre2 font-bold">Compétences</h2>
            <p className="text-doux">{gagnes(badges.transversaux)} sur {badges.transversaux.length} commencés</p>
            <ul className="divide-y divide-trait">{badges.transversaux.map((b) => <LigneBadge key={b.id} badge={b} />)}</ul>
          </section>
          <section>
            <h2 className="text-titre2 font-bold">Situations réelles</h2>
            <p className="text-doux">{gagnes(badges.unites)} sur {badges.unites.length} obtenus</p>
            <ul className="divide-y divide-trait">{badges.unites.map((b) => <LigneBadge key={b.id} badge={b} />)}</ul>
          </section>
        </>
      )}
    </EcranSuivi>
  );
}
