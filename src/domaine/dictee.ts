import type { Phrase, Resultat } from '../schemas/index.ts';
import { comparerReponse } from './comparer.ts';

export interface Dictee {
  /** Résultat de chaque mot de la phrase, dans l'ordre. */
  mots: Resultat[];
  resultat: Resultat;
}

const PONCTUATION = /[.,;:!?…«»"()،؛؟]+/gu;
const POIDS: Record<Resultat, number> = { exact: 3, variante: 3, presque: 1.5, faux: 0 };
export const estJuste = (r: Resultat | undefined) => r === 'exact' || r === 'variante';

/**
 * Corrige une dictée mot par mot. Un mot oublié, ajouté ou coupé en deux ne décale pas la suite :
 * on retient l'alignement qui reconnaît le plus de mots.
 */
export function corrigerDictee(saisie: string, phrase: Phrase): Dictee {
  const lus = saisie.replace(PONCTUATION, ' ').trim().split(/\s+/).filter(Boolean);
  const buts = phrase.segments;
  const LARGEUR = 4;
  const memo = new Map<string, { score: number; mots: Resultat[] }>();
  const meilleur = (i: number, j: number): { score: number; mots: Resultat[] } => {
    const but = buts[i];
    if (!but) return { score: 0, mots: [] };
    const cle = `${i}/${j}`;
    const deja = memo.get(cle);
    if (deja) return deja;
    // Mot oublié.
    const oubli = meilleur(i + 1, j);
    let choix = { score: oubli.score, mots: ['faux' as Resultat, ...oubli.mots] };
    for (let debut = j; debut < lus.length; debut++) {
      for (let n = 1; n <= LARGEUR && debut + n <= lus.length; n++) {
        const { resultat } = comparerReponse(lus.slice(debut, debut + n).join(' '), [but]);
        if (resultat === 'faux') continue;
        const suite = meilleur(i + 1, debut + n);
        const score = suite.score + POIDS[resultat];
        if (score > choix.score) choix = { score, mots: [resultat, ...suite.mots] };
      }
    }
    memo.set(cle, choix);
    return choix;
  };
  const { mots } = meilleur(0, 0);
  const complete = comparerReponse(saisie, [phrase]).resultat;
  if (estJuste(complete)) return { mots: mots.map((r) => (estJuste(r) ? r : 'variante')), resultat: complete };
  // Tous les mots sont là, avec un mot de trop : ce n'est plus tout à fait la phrase.
  const reconnus = mots.filter(estJuste).length;
  return { mots, resultat: reconnus * 2 >= mots.length ? 'presque' : 'faux' };
}
