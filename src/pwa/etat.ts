import { useSyncExternalStore } from 'react';

export interface EtatPwa {
  /** Tout est en cache : la prochaine ouverture se passe de réseau. */
  garde: boolean;
  /** L'ouverture en cours a fini de lire le contenu : elle aussi se passe de réseau. */
  charge: boolean;
  /** Installe la nouvelle version ; null s'il n'y en a pas. */
  installer: (() => void) | null;
}
let etat: EtatPwa = { garde: false, charge: false, installer: null };
const abonnes = new Set<() => void>();

export function changerEtatPwa(changement: Partial<EtatPwa>) {
  etat = { ...etat, ...changement };
  for (const a of abonnes) a();
}
const abonner = (a: () => void) => {
  abonnes.add(a);
  return () => abonnes.delete(a);
};
/** Couper le réseau ne gêne plus rien, ni maintenant ni à la prochaine ouverture. */
export const pretHorsLigne = (e: Pick<EtatPwa, 'garde' | 'charge'>) => e.garde && e.charge;
export const lireEtatPwa = () => etat;
export const useEtatPwa = () => useSyncExternalStore(abonner, lireEtatPwa);
