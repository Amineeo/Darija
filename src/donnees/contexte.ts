import { creerFabriqueFsrs } from '../domaine/fsrs.ts';
import type { FabriquePlanificateur } from '../domaine/planificateur.ts';

/** Tout ce qui varie d'une exécution à l'autre, injecté pour pouvoir être fixé dans les tests. */
export interface Contexte {
  maintenant: () => string;
  fuseau: () => string;
  nouvelId: () => string;
  fabrique: FabriquePlanificateur;
}

export const contexteReel: Contexte = {
  maintenant: () => new Date().toISOString(),
  fuseau: () => Intl.DateTimeFormat().resolvedOptions().timeZone,
  nouvelId: () => crypto.randomUUID(),
  fabrique: creerFabriqueFsrs({ dispersion: true }),
};
