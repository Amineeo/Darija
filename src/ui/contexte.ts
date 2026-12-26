import { createContext, useContext } from 'react';
import type { Contenu } from '../domaine/contenu.ts';
import type { BaseDarija } from '../donnees/base.ts';
import type { Contexte } from '../donnees/contexte.ts';
import type { Decor } from '../donnees/suivi.ts';
import type { Reglages } from '../schemas/index.ts';

export interface Outils {
  base: BaseDarija;
  ctx: Contexte;
  /** Sur l'accueil, un simple sommaire jusqu'à l'arrivée du contenu entier. */
  contenu: Contenu;
  /** Contenu entier, à demander depuis l'accueil avant de préparer une séance. */
  entier: () => Promise<Contenu>;
  reglages: Reglages;
  decor: Decor;
  /** Relit le décor après un achat ou un choix. */
  redecorer: () => Promise<void>;
  regler: (changement: Partial<Reglages>) => void;
}
export const ContexteOutils = createContext<Outils | null>(null);

export function useOutils(): Outils {
  const outils = useContext(ContexteOutils);
  if (!outils) throw new Error('Écran affiché hors de l’application');
  return outils;
}

export const aller = (route: string) => { window.location.hash = route; };
