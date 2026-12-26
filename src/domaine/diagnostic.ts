import type { FormeVerbale, Mot, NatureErreur, Segment, Verbe } from '../schemas/index.ts';
import { comparerReponse } from './comparer.ts';
import type { Contenu } from './contenu.ts';
import type { Epreuve } from './epreuves.ts';
import { NOMS_PERSONNES, NOMS_TEMPS, memePersonne } from './grammaire.ts';

export interface Diagnostic {
  nature: NatureErreur;
  explication: string;
}

const PONCTUATION = /[.,;:!?…«»"()،؛؟]+/gu;
const mots = (s: string) => s.replace(PONCTUATION, ' ').trim().split(/\s+/).filter(Boolean);
const arabe = (s: string) => /\p{Script=Arabic}/u.test(s);
/** Deux graphies du même mot, avec la même tolérance que la correction. */
const memeMot = (saisie: string, attendu: { arabe: string; latin: string }) => ['exact', 'variante'].includes(comparerReponse(saisie, [attendu]).resultat);

const GENRES: readonly (readonly string[])[] = [['2sm', '2sf'], ['3sm', '3sf']];
const memeSaufGenre = (a: string, b: string) => GENRES.some((g) => g.includes(a) && g.includes(b));
const aspect = (t: string) => t === 'present' || t === 'forme_courte';

/** Compare la forme écrite à la forme attendue, d'après les formes enregistrées dans le contenu. */
export function diagnostiquerForme(verbe: Verbe, attendue: string, saisie: string, verbes: readonly Verbe[] = [], personne?: string): Diagnostic | null {
  const buts = verbe.formes.filter((f) => f.latin === attendue && (personne === undefined || f.personne === personne));
  const lues = verbe.formes.filter((f) => memeMot(saisie, f));
  const ecart = (a: FormeVerbale, b: FormeVerbale) => Number(a.temps !== b.temps) * 4 + Number(a.polarite !== b.polarite) * 2 + (a.personne === b.personne ? 0 : memeSaufGenre(a.personne, b.personne) ? 0.5 : 1);
  // Une même forme sert à plusieurs personnes : on retient la lecture la plus proche.
  const paire = buts.flatMap((but) => lues.map((lue) => ({ but, lue, ecart: ecart(but, lue) }))).sort((a, b) => a.ecart - b.ecart)[0];
  const but = paire?.but ?? buts[0];
  if (!but) return null;
  const qui = NOMS_PERSONNES[but.personne];
  const quand = NOMS_TEMPS[but.temps].toLowerCase();
  if (paire) {
    const { lue } = paire;
    if (lue.temps !== but.temps) {
      if (aspect(lue.temps) && aspect(but.temps)) return { nature: 'affixe', explication: `Le début du verbe change avec le temps. Ici, au temps « ${quand} » : ${but.latin}.` };
      return { nature: 'temps', explication: `« ${lue.latin} » : ${NOMS_TEMPS[lue.temps].toLowerCase()}. Ici, on attend : ${quand}, ${but.latin}.` };
    }
    if (lue.polarite !== but.polarite) return { nature: 'negation', explication: `« ${lue.latin} » est la forme ${lue.polarite === 'negatif' ? 'négative' : 'affirmative'}. Ici : ${but.latin}.` };
    if (lue.personne !== but.personne) {
      return { nature: memeSaufGenre(lue.personne, but.personne) ? 'accord' : 'personne', explication: `« ${lue.latin} » se dit avec « ${NOMS_PERSONNES[lue.personne]} ». Avec « ${qui} » : ${but.latin}.` };
    }
    return null;
  }
  const autre = verbes.find((v) => v !== verbe && v.formes.some((f) => memeMot(saisie, f)));
  if (autre) return { nature: 'radical', explication: `Tu as conjugué « ${autre.francais[0]} ». Ici, le verbe est « ${verbe.francais[0]} » : ${but.latin}.` };
  if (arabe(saisie)) return null;

  const lettres = (s: string) => s.replace(/[eaiou\s]/g, '').toLowerCase();
  const joindre = (roles: readonly string[]) => lettres(but.parties.filter((p) => roles.includes(p.role)).map((p) => p.latin).join(''));
  const radical = joindre(['radical']);
  const debut = joindre(['prefixe']);
  const lu = lettres(saisie);
  if (radical.length > 1 && lu.includes(radical)) return { nature: 'affixe', explication: `Le cœur du verbe est juste, pas ce qui l’entoure. Avec « ${qui} », ${quand} : ${but.latin}.` };
  if (debut !== '' && lu.startsWith(debut) && lu.length > debut.length) return { nature: 'radical', explication: `Le début est juste. Le cœur du verbe « ${verbe.francais[0]} » est à revoir : ${but.latin}.` };
  return null;
}

/** 1 : celui qui parle, 2 : à qui l'on parle, 3 : de qui l'on parle. */
function personneDe(m: Mot): number {
  const sens = (m.francais[0] ?? '').split(/[ ,]/)[0] ?? '';
  return ['moi', 'je', 'nous'].includes(sens) ? 1 : ['toi', 'tu', 'vous'].includes(sens) ? 2 : 3;
}

function diagnostiquerPronom(but: Mot, lu: Mot): Diagnostic {
  const meme = personneDe(but) === personneDe(lu);
  return { nature: meme ? 'accord' : 'personne', explication: `« ${lu.latin} » : ${lu.francais[0]}. Ici, on attend « ${but.latin} » : ${but.francais[0]}.` };
}

/** Retire d'une liste de mots ceux du segment, s'ils s'y suivent. */
function retirer(reste: string[], s: Segment): boolean {
  const n = mots(s.latin).length;
  for (let i = 0; i + n <= reste.length; i++) {
    if (!memeMot(reste.slice(i, i + n).join(' '), s)) continue;
    reste.splice(i, n);
    return true;
  }
  return false;
}

/** Nature d'une erreur et explication propre à ce cas ; null quand rien de sûr ne peut être dit. */
export function diagnostiquer(contenu: Contenu, epreuve: Epreuve, saisie: string | null): Diagnostic | null {
  const { forme, correction } = epreuve;
  if (!saisie || !correction) return null;
  if (forme.type === 'ordre') return { nature: 'ordre', explication: 'Les mots sont les bons : c’est leur place qui change.' };
  if (forme.type !== 'ecrire' && forme.type !== 'choix') return null;
  if (forme.type === 'choix' && !forme.options[forme.bonne]?.latin) return null;
  const verbes = [...contenu.verbes.values()];

  const mot = (s: Segment, lu: string): Diagnostic | null => {
    const verbe = s.mot_id ? contenu.verbes.get(s.mot_id) : undefined;
    if (verbe) {
      // « kat- » sert à « tu » et à « elle » : seule la glose dit laquelle des deux est attendue.
      const personne = verbe.formes.find((f) => f.latin === s.latin && memePersonne(f.personne, f.temps, s.glose ?? ''))?.personne;
      return diagnostiquerForme(verbe, s.latin, lu, verbes, personne);
    }
    const but = s.mot_id ? contenu.mots.get(s.mot_id) : undefined;
    const autre = but?.type === 'pronom' ? [...contenu.mots.values()].find((m) => m.type === 'pronom' && m !== but && memeMot(lu, m)) : undefined;
    return but && autre ? diagnostiquerPronom(but, autre) : null;
  };

  const trou = forme.trou === null ? undefined : correction.segments[forme.trou];
  if (trou) return mot(trou, saisie);
  // Une forme verbale seule peut compter plusieurs mots (« ma … ch »).
  const seul = correction.segments.length === 1 ? correction.segments[0] : undefined;
  if (seul) return mot(seul, saisie);

  const reste = mots(saisie);
  const manquants = correction.segments.filter((s) => !retirer(reste, s));
  if (manquants.length === 0) return reste.length === 0 ? { nature: 'ordre', explication: 'Les mots sont les bons : c’est leur place qui change.' } : null;
  for (const s of manquants) for (const lu of reste) {
    const d = mot(s, lu);
    if (d) return d;
  }
  const negation = manquants.find((s) => s.nature === 'negation');
  if (negation) return { nature: 'negation', explication: `Il manque « ${negation.latin} », qui rend la phrase négative.` };
  const seulManquant = manquants.length === 1 && reste.length === 0 ? manquants[0] : undefined;
  return seulManquant ? { nature: 'vocabulaire', explication: `Il manque « ${seulManquant.latin} »${seulManquant.glose ? ` : ${seulManquant.glose}` : ''}.` } : null;
}
