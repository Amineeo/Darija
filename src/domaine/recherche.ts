import type { Mot, Phrase, Verbe } from '../schemas/index.ts';
import { clesRecherche } from './comparer.ts';
import type { Contenu } from './contenu.ts';

export type Entree = { sorte: 'mot'; id: string; mot: Mot } | { sorte: 'verbe'; id: string; verbe: Verbe };
export interface Resultats {
  entrees: Entree[];
  phrases: { id: string; phrase: Phrase }[];
}

const ENTREES_MAX = 30;
const PHRASES_MAX = 8;

interface Cle { proche: string; large: string }
interface Fiche { entree: Entree; francais: string[]; darija: Cle[] }
export interface Index {
  fiches: Fiche[];
  phrases: { id: string; phrase: Phrase; francais: string; darija: Cle[] }[];
}

const enFrancais = (s: string) =>
  s.toLowerCase().normalize('NFD').replace(/\p{Mn}/gu, '').replaceAll('œ', 'oe').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();

/** Prépare la recherche une fois pour toutes : chaque frappe ne fait ensuite que comparer. */
export function indexerRecherche(c: Contenu): Index {
  const fiches: Fiche[] = [];
  for (const mot of c.mots.values()) {
    if (mot.retire) continue;
    const formes = [mot.latin, mot.arabe, ...mot.variantes_latin, ...(mot.pluriel ? [mot.pluriel.latin, mot.pluriel.arabe] : [])];
    fiches.push({ entree: { sorte: 'mot', id: mot.id, mot }, francais: mot.francais.map(enFrancais), darija: formes.map(clesRecherche) });
  }
  for (const verbe of c.verbes.values()) {
    if (verbe.retire) continue;
    const formes = new Set([verbe.latin, verbe.arabe, ...verbe.formes.flatMap((f) => [f.latin, f.arabe])]);
    fiches.push({ entree: { sorte: 'verbe', id: verbe.id, verbe }, francais: verbe.francais.map(enFrancais), darija: [...formes].map(clesRecherche) });
  }
  const phrases = new Map<string, Index['phrases'][number]>();
  for (const [id, phrase] of c.phrases) {
    // La même phrase sert parfois d'exemple à plusieurs endroits.
    const cle = `${phrase.latin}|${phrase.francais}`;
    if (!phrases.has(cle)) phrases.set(cle, { id, phrase, francais: enFrancais(phrase.francais), darija: [phrase.latin, phrase.arabe].map(clesRecherche) });
  }
  return { fiches, phrases: [...phrases.values()] };
}

/** Du plus sûr au plus lointain ; null : rien à voir. */
function rangFrancais(cherche: string, sens: readonly string[]): number | null {
  if (sens.includes(cherche)) return 0;
  if (sens.some((s) => s.split(' ').includes(cherche) || s.startsWith(`${cherche} `))) return 2;
  if (sens.some((s) => ` ${s}`.includes(` ${cherche}`))) return 4;
  return null;
}
function rangDarija(cherche: Cle, formes: readonly Cle[]): number | null {
  if (cherche.proche === '') return null;
  if (formes.some((f) => f.proche === cherche.proche)) return 1;
  if (cherche.large.length >= 2 && formes.some((f) => f.large === cherche.large)) return 3;
  if (formes.some((f) => f.proche.startsWith(cherche.proche))) return 5;
  if (cherche.large.length >= 3 && formes.some((f) => f.large.includes(cherche.large))) return 6;
  return null;
}

/** Cherche en français, en latin (toutes les graphies acceptées à la saisie) ou en arabe. */
export function rechercher(index: Index, saisie: string, connus: ReadonlySet<string>): Resultats {
  const francais = enFrancais(saisie);
  const darija = clesRecherche(saisie);
  if (francais === '') return { entrees: [], phrases: [] };
  const rang = (f: Fiche) => Math.min(rangFrancais(francais, f.francais) ?? 9, rangDarija(darija, f.darija) ?? 9);
  const entrees = index.fiches
    .map((f, i) => ({ f, i, rang: rang(f) }))
    .filter((x) => x.rang < 9)
    // À égalité, ce qui a déjà été appris passe devant.
    .sort((x, y) => x.rang - y.rang || Number(connus.has(y.f.entree.id)) - Number(connus.has(x.f.entree.id)) || x.i - y.i)
    .slice(0, ENTREES_MAX)
    .map((x) => x.f.entree);
  const phrases = francais.length < 3 && darija.large.length < 3 ? [] : index.phrases
    .filter((p) => ` ${p.francais} `.includes(` ${francais}`) || (darija.large.length >= 3 && p.darija.some((d) => d.proche.includes(darija.proche))))
    .slice(0, PHRASES_MAX)
    .map(({ id, phrase }) => ({ id, phrase }));
  return { entrees, phrases };
}
