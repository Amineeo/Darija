import { createContext, useContext } from 'react';
import type { Contenu } from '../domaine/contenu.ts';
import type { BaseDarija } from '../donnees/base.ts';
import type { Contexte } from '../donnees/contexte.ts';
import type { Reglages } from '../schemas/index.ts';

export interface Outils {
  base: BaseDarija;
  ctx: Contexte;
  contenu: Contenu;
  reglages: Reglages;
  regler: (changement: Partial<Reglages>) => void;
}
export const ContexteOutils = createContext<Outils | null>(null);

export function useOutils(): Outils {
  const outils = useContext(ContexteOutils);
  if (!outils) throw new Error('Écran affiché hors de l’application');
  return outils;
}

export const aller = (route: string) => { window.location.hash = route; };
