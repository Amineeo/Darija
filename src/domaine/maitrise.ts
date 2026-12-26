import type { Evenement, TypeExercice } from '../schemas/index.ts';
import { reponsesActives } from './journal.ts';
import { jourEtude } from './temps.ts';

export const TAUX_MAITRISE = 0.85;
export const JOURS_MAITRISE = 3;
/** Exercices où l'on construit soi-même la phrase ou la forme. */
const LIBRES: readonly TypeExercice[] = ['saisie', 'transformation', 'conjugaison', 'dictee', 'oral'];

export interface Maitrise {
  etat: 'nouvelle' | 'en_cours' | 'maitrisee';
  /** Jours où au moins 85 % des réponses étaient justes. */
  jours: number;
  production: boolean;
}

/**
 * Maîtrise d'une notion ou d'un verbe à un temps : 85 % de réussite sur trois jours différents,
 * dont au moins une production. Clé : `sorte:identifiant:variante`.
 */
export function maitrises(journal: readonly Evenement[]): Map<string, Maitrise> {
  const suivis = new Map<string, { jours: Map<string, { justes: number; total: number }>; production: boolean }>();
  for (const r of reponsesActives(journal)) {
    const jour = jourEtude(r.instant, r.fuseau);
    for (const { element: e, resultat } of r.effets) {
      if (e.sorte === 'mot') continue;
      const cle = `${e.sorte}:${e.id}:${e.variante ?? ''}`;
      const s = suivis.get(cle) ?? { jours: new Map(), production: false };
      const j = s.jours.get(jour) ?? { justes: 0, total: 0 };
      const juste = resultat === 'exact' || resultat === 'variante';
      s.jours.set(jour, { justes: j.justes + Number(juste), total: j.total + 1 });
      s.production ||= juste && !r.indice && LIBRES.includes(r.exercice);
      suivis.set(cle, s);
    }
  }
  return new Map([...suivis].map(([cle, s]) => {
    const jours = [...s.jours.values()].filter((j) => j.justes >= TAUX_MAITRISE * j.total).length;
    return [cle, { etat: jours >= JOURS_MAITRISE && s.production ? 'maitrisee' : 'en_cours', jours, production: s.production }];
  }));
}
export const NOUVELLE: Maitrise = { etat: 'nouvelle', jours: 0, production: false };
export const libelleMaitrise = (m: Maitrise) => (m.etat === 'maitrisee' ? 'Maîtrisé' : m.etat === 'nouvelle' ? 'À travailler' : `En cours : ${Math.min(3, m.jours)} jour${m.jours > 1 ? 's' : ''} réussi${m.jours > 1 ? 's' : ''} sur 3`);
