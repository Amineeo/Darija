import type { Phrase } from '../schemas/index.ts';

/** Morceau de phrase : un segment (indice) ou l'espace et la ponctuation qui l'entourent (null). */
export interface Morceau {
  texte: string;
  segment: number | null;
}

const SEPARATEUR = /^[\s.,;:!?…'’«»"()،؛؟-]*$/u;

/**
 * Découpe une ligne selon ses segments, sans rien perdre : la concaténation des
 * morceaux redonne exactement la ligne. Renvoie null si les segments ne la reconstituent pas.
 */
export function decouperLigne(ligne: string, segments: readonly string[]): Morceau[] | null {
  const morceaux: Morceau[] = [];
  let reste = ligne;
  for (const [i, texte] of segments.entries()) {
    const debut = reste.indexOf(texte);
    if (debut < 0) return null;
    const entre = reste.slice(0, debut);
    if (!SEPARATEUR.test(entre) || (i > 0 && entre === '')) return null;
    if (entre) morceaux.push({ texte: entre, segment: null });
    morceaux.push({ texte, segment: i });
    reste = reste.slice(debut + texte.length);
  }
  if (!SEPARATEUR.test(reste)) return null;
  if (reste) morceaux.push({ texte: reste, segment: null });
  return morceaux;
}

/** Apostrophe courbe, et espace insécable : « ? » ne passe jamais seul à la ligne. */
export const typographier = (francais: string) =>
  francais.replace(/ (?=[?!:;»])/g, '\u00a0').replace(/« /g, '«\u00a0').replace(/(?<=\p{L})'(?=\p{L})/gu, '’');

/**
 * Découpe une phrase française en mots numérotés à partir de 0. L'élision compte pour un mot
 * (« l’ » + « eau »), le trait d'union non (« est-ce »), la ponctuation n'est pas numérotée.
 */
export function decouperFrancais(francais: string): Morceau[] {
  const mot = /aujourd['’]hui|[\p{L}\p{N}]+(?:-[\p{L}\p{N}]+)*(?:['’](?=\p{L}))?/giu;
  const morceaux: Morceau[] = [];
  let fin = 0;
  let indice = 0;
  for (const m of francais.matchAll(mot)) {
    if (m.index > fin) morceaux.push({ texte: francais.slice(fin, m.index), segment: null });
    morceaux.push({ texte: m[0], segment: indice++ });
    fin = m.index + m[0].length;
  }
  if (fin < francais.length) morceaux.push({ texte: francais.slice(fin), segment: null });
  return morceaux;
}

export function motsFrancais(francais: string): string[] {
  return decouperFrancais(francais).flatMap((m) => (m.segment === null ? [] : [m.texte]));
}

export function erreursPhrase(p: Phrase): string[] {
  const erreurs: string[] = [];
  for (const ecriture of ['arabe', 'latin'] as const) {
    if (!decouperLigne(p[ecriture], p.segments.map((s) => s[ecriture]))) {
      erreurs.push(`les segments ne reconstituent pas la ligne ${ecriture} « ${p[ecriture]} »`);
    }
  }
  const nombre = motsFrancais(p.francais).length;
  for (const s of p.segments) {
    for (const i of s.francais_indices) {
      if (i >= nombre) erreurs.push(`indice français ${i} inexistant pour « ${s.latin} »`);
    }
  }
  return erreurs;
}
