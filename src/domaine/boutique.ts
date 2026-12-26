import { ETAPES_VOYAGE, type Evenement } from '../schemas/index.ts';
import type { UniteSuivie } from './parcours.ts';
import { cleQuete } from './quetes.ts';

export type Theme = 'medina' | 'majorelle' | 'ocre' | 'menthe' | 'nuit';
export type Motif = 'etoiles' | 'losanges' | 'ecailles' | 'vagues';
export type Etape = (typeof ETAPES_VOYAGE)[number];

export interface Article {
  id: string;
  genre: 'theme' | 'motif' | 'tampon';
  nom: string;
  /** 0 : possédé d'office. */
  prix: number;
}
const theme = (id: Theme, nom: string, prix: number): Article => ({ id: `theme-${id}`, genre: 'theme', nom, prix });
const motif = (id: Motif, nom: string, prix: number): Article => ({ id: `motif-${id}`, genre: 'motif', nom, prix });

const PRIX_TAMPON = 60;
const sansAccent = (s: string) => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
export const tamponDe = (etape: Etape) => `tampon-${sansAccent(etape)}`;

/** Uniquement des décors : rien de ce qui aide à apprendre ne s'achète. */
export const ARTICLES: readonly Article[] = [
  theme('medina', 'Médina', 0),
  theme('majorelle', 'Majorelle', 200),
  theme('ocre', 'Ocre', 200),
  theme('menthe', 'Menthe', 250),
  theme('nuit', 'Nuit au désert', 300),
  motif('etoiles', 'Étoiles', 0),
  motif('losanges', 'Losanges', 120),
  motif('ecailles', 'Écailles', 120),
  motif('vagues', 'Vagues', 150),
  ...ETAPES_VOYAGE.map((e): Article => ({ id: tamponDe(e), genre: 'tampon', nom: `Tampon de ${e}`, prix: PRIX_TAMPON })),
];

export interface Bourse {
  solde: number;
  gagnes: number;
  possedes: ReadonlySet<string>;
  theme: Theme;
  motif: Motif;
}

/**
 * Recalculée depuis le journal. Deux appareils fusionnés peuvent avoir gagné ou acheté la même chose :
 * un gain compte une fois, un article se paie une fois, et le solde ne descend jamais sous zéro.
 */
export function bourse(journal: readonly Evenement[]): Bourse {
  const quetes = new Set<string>();
  const possedes = new Set(ARTICLES.filter((a) => a.prix === 0).map((a) => a.id));
  let solde = 0;
  let gagnes = 0;
  const choix = { theme: 'theme-medina', motif: 'motif-etoiles' };
  for (const e of journal) {
    if (e.type === 'quete' && !quetes.has(cleQuete(e))) {
      quetes.add(cleQuete(e));
      solde += e.gain;
      gagnes += e.gain;
    }
    if (e.type === 'achat' && !possedes.has(e.article)) {
      possedes.add(e.article);
      solde = Math.max(0, solde - e.prix);
    }
    if (e.type === 'decor' && possedes.has(e.article) && ARTICLES.some((a) => a.id === e.article && a.genre === e.genre)) choix[e.genre] = e.article;
  }
  return { solde, gagnes, possedes, theme: choix.theme.slice(6) as Theme, motif: choix.motif.slice(6) as Motif };
}

/** Un tampon s'obtient là où l'on est passé : au moins une unité de l'étape terminée. */
export const etapeVisitee = (unites: readonly UniteSuivie[], etape: string) => unites.some((u) => u.entree.etape === etape && u.bilan);

export type Refus = 'inconnu' | 'possede' | 'solde' | 'etape';
export function refusAchat(id: string, b: Bourse, unites: readonly UniteSuivie[]): Refus | null {
  const a = ARTICLES.find((x) => x.id === id);
  if (!a) return 'inconnu';
  if (b.possedes.has(id)) return 'possede';
  const etape = a.genre === 'tampon' ? ETAPES_VOYAGE.find((e) => tamponDe(e) === id) : undefined;
  if (etape && !etapeVisitee(unites, etape)) return 'etape';
  return b.solde < a.prix ? 'solde' : null;
}
