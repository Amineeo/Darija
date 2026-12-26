import type { Resultat } from '../schemas/index.ts';

export type Confusion = 'h' | 'k' | '3' | 'double';
export interface Attendue {
  arabe: string;
  latin: string;
}
export interface Comparaison<T extends Attendue = Attendue> {
  resultat: Resultat;
  /** Pour « presque » : ce qui change le sens. */
  confusion: Confusion | null;
  /** Autre mot du corpus réellement écrit, quand la réponse est fausse. */
  autre: T | null;
}

const PONCTUATION = /[.,;:!?…'’«»"()\-–،؛؟]+/gu;
const EST_ARABE = /\p{Script=Arabic}/u;

const nettoyer = (s: string) => s.normalize('NFC').replace(PONCTUATION, ' ').trim().replace(/\s+/g, ' ');
const LETTRE = /[\p{L}\p{N}]/u;

/** Graphies équivalentes ramenées à une seule. `huit` : le chiffre 8 note غ ou ه selon les gens. */
function plierLatin(s: string, huit: 'G' | 'h'): string {
  return (
    s
      .toLowerCase()
      .normalize('NFD')
      .replace(/\p{Mn}/gu, (_, i: number, t: string) => (t[i - 1] === 'e' ? 'i' : ''))
      // « é » vaut « i » : la lettre e de base disparaît avec les e brefs.
      .replaceAll('ei', 'i')
      .replaceAll('kh', '5').replaceAll('x', '5').replaceAll('q', '9')
      .replaceAll('sh', 'C').replaceAll('ch', 'C')
      .replaceAll('gh', 'G').replaceAll('4', 'G').replaceAll('8', huit)
      .replaceAll('2', '')
      // ta- et ka- marquent le même présent, en tête de mot et devant n, t ou y.
      .replace(/(^| |ma ?)ta(?=[nty][^ ])/g, '$1ka')
      .replaceAll('e', '')
      .replace(/[ouw]+/g, 'U')
      .replace(/[iy]+/g, 'I')
      .replace(/a+/g, 'a')
      .replaceAll(' ', '')
  );
}

function plierArabe(s: string): string {
  return s
    .replace(/[\p{Mn}\u0640]/gu, '')
    .replace(/[أإآٱ]/g, 'ا').replaceAll('ى', 'ي').replaceAll('ة', 'ه').replace(/[گݣ]/g, 'ڭ')
    .replace(/(^| |ما ?)[تك]ا?(?=[نتي][^ ])/g, '$1ك')
    .replaceAll(' ', '');
}
const exactArabe = (s: string) => nettoyer(s).replace(/[\p{Mn}\u0640]/gu, '').replace(/[أإآٱ]/g, 'ا');

const CONFUSIONS: readonly [Confusion, (s: string) => string][] = [
  ['h', (s) => s.replace(/[7ح]/g, (l) => (l === '7' ? 'h' : 'ه'))],
  ['k', (s) => s.replace(/[9ق]/g, (l) => (l === '9' ? 'k' : 'ك'))],
  ['3', (s) => s.replace(/[3ع]/g, '')],
  ['double', (s) => s.replace(/([^UIa])\1+/gu, '$1')],
];
const toutPlier = (s: string) => CONFUSIONS.reduce((t, [, f]) => f(t), s);

/** Formes de recherche d'un mot : la stricte, puis la tolérante, sans les différences de prononciation. */
export function clesRecherche(s: string): { proche: string; large: string } {
  const net = nettoyer(s);
  const proche = EST_ARABE.test(net) ? plierArabe(net) : plierLatin(net, 'G');
  return { proche, large: toutPlier(proche) };
}

/** Lectures possibles d'une réponse : deux en latin, à cause du chiffre 8. */
const lectures = (s: string, arabe: boolean) => (arabe ? [plierArabe(s)] : [plierLatin(s, 'G'), plierLatin(s, 'h')]);

/**
 * Compare une saisie aux réponses attendues. `corpus` : les autres mots connus de l'application ;
 * écrire l'un d'eux à la place de la réponse est une vraie confusion, jamais une variante.
 */
export function comparerReponse<T extends Attendue>(saisie: string, attendues: readonly Attendue[], corpus: readonly T[] = []): Comparaison<T> {
  const net = nettoyer(saisie);
  const rendre = (resultat: Resultat, plus: Partial<Comparaison<T>> = {}): Comparaison<T> => ({ resultat, confusion: null, autre: null, ...plus });
  if (!LETTRE.test(net)) return rendre('faux');
  const arabe = EST_ARABE.test(net);
  const ecrit = (a: Attendue) => nettoyer(arabe ? a.arabe : a.latin);
  const strict = (s: string) => (arabe ? exactArabe(s) : s);

  if (attendues.some((a) => strict(ecrit(a)) === strict(net))) return rendre('exact');
  const lues = lectures(net, arabe);
  const cible = (a: Attendue) => lectures(ecrit(a), arabe)[0] ?? '';
  const memeForme = (a: Attendue) => lues.includes(cible(a));

  const autres = corpus.filter((m) => !attendues.some((a) => ecrit(a) === ecrit(m)));
  // Écrit exactement un autre mot : T et t, tolérés d'ordinaire, comptent ici.
  const identique = autres.find((m) => strict(ecrit(m)) === strict(net));
  if (identique) return rendre('faux', { autre: identique });
  if (attendues.some(memeForme)) return rendre('variante');
  const voisin = autres.find(memeForme);
  if (voisin) return rendre('faux', { autre: voisin });

  for (const a of attendues) {
    const but = cible(a);
    for (const lue of lues) {
      if (toutPlier(lue) !== toutPlier(but) || toutPlier(but) === '') continue;
      return rendre('presque', { confusion: CONFUSIONS.find(([, plier]) => plier(lue) !== lue || plier(but) !== but ? plier(lue) === plier(but) : false)?.[0] ?? 'double' });
    }
  }
  return rendre('faux');
}

export const EXPLICATIONS: Record<Confusion, string> = {
  h: 'Le h simple (ه) et le 7 (ح), soufflé depuis la gorge, sont deux sons différents.',
  k: 'Le k (ك) et le 9 (ق), prononcé plus au fond, sont deux sons différents.',
  3: 'Il manque le son 3 (ع), serré dans la gorge.',
  double: 'Une consonne double se prononce plus longtemps : elle change le mot.',
};
