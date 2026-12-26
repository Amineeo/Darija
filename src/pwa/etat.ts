import { useSyncExternalStore } from 'react';

export interface EtatPwa {
  /** Tout est en cache : l'application s'ouvre sans réseau. */
  pret: boolean;
  /** Installe la nouvelle version ; null s'il n'y en a pas. */
  installer: (() => void) | null;
}
let etat: EtatPwa = { pret: false, installer: null };
const abonnes = new Set<() => void>();

export function changerEtatPwa(changement: Partial<EtatPwa>) {
  etat = { ...etat, ...changement };
  for (const a of abonnes) a();
}
const abonner = (a: () => void) => {
  abonnes.add(a);
  return () => abonnes.delete(a);
};
export const useEtatPwa = () => useSyncExternalStore(abonner, () => etat);
