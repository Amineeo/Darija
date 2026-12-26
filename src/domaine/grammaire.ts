import type { FormeVerbale, Nature, NatureErreur, Personne, Phrase, Temps, Verbe } from '../schemas/index.ts';

/** Vocabulaire grammatical français : noms et définitions simples. Aucune forme de darija ici. */
export const NOMS_PERSONNES: Record<Personne, string> = {
  '1s': 'je', '2sm': 'tu, à un homme', '2sf': 'tu, à une femme', '3sm': 'il', '3sf': 'elle', '1p': 'nous', '2p': 'vous', '3p': 'ils ou elles',
};
export const NOMS_TEMPS: Record<Temps, string> = { passe: 'Passé', present: 'Présent', forme_courte: 'Forme courte', futur: 'Futur', imperatif: 'Impératif' };
export const NOMS_MODELES = { regulier: 'régulier', creux: 'creux', defectueux: 'défectueux', double: 'doublé', irregulier: 'irrégulier' } as const;

export const DEFINITIONS: Partial<Record<Nature, string>> = {
  verbe: 'Le verbe dit ce que l’on fait ou ce qui se passe.',
  preposition: 'La préposition introduit un lieu, une origine, un accompagnement : à, de, avec.',
  connecteur: 'Le connecteur relie deux mots ou deux idées : et, mais, parce que.',
};

export const ERREURS: Record<NatureErreur, { nom: string; rappel: string }> = {
  personne: { nom: 'La personne', rappel: 'Qui agit ? Je, tu, il ou elle : le verbe et le pronom changent avec la personne.' },
  temps: { nom: 'Le temps', rappel: 'Quand cela se passe-t-il ? Chaque temps a ses propres formes.' },
  radical: { nom: 'Le radical', rappel: 'Le radical est le cœur du verbe, celui qui porte le sens.' },
  affixe: { nom: 'Le début et la fin du verbe', rappel: 'Autour du radical, le début dit le temps et la personne ; la fin complète la personne.' },
  accord: { nom: 'Masculin ou féminin', rappel: 'Demande-toi à qui, ou de qui, tu parles : un homme ou une femme.' },
  ordre: { nom: 'L’ordre des mots', rappel: 'Les mots étaient les bons. Leur place compte aussi.' },
  negation: { nom: 'La négation', rappel: 'Sans le mot ou la marque de négation, la phrase dit le contraire.' },
  vocabulaire: { nom: 'Le vocabulaire', rappel: 'Le sens du mot est à revoir.' },
};

/** Reconnaît la personne d'après la glose : deux personnes partagent souvent la même forme. */
export function memePersonne(personne: Personne, temps: Temps, glose: string): boolean {
  const femme = glose.includes('à une femme');
  if (temps === 'imperatif') return personne === (femme ? '2sf' : glose.includes('à plusieurs') ? '2p' : '2sm');
  switch (personne) {
    case '1s': return /^j(e |['’])/.test(glose);
    case '2sm': return /^tu /.test(glose) && !femme;
    case '2sf': return /^tu /.test(glose) && femme;
    case '3sm': return /^il /.test(glose);
    case '3sf': return /^elle /.test(glose);
    case '1p': return /^nous /.test(glose);
    case '2p': return /^vous /.test(glose);
    case '3p': return /^(ils|elles) /.test(glose);
  }
}

/** Formes d'un verbe rencontrées dans ces phrases, dans l'ordre du tableau. */
export function formesPresentees(verbe: Verbe, phrases: readonly Phrase[]): FormeVerbale[] {
  const segments = phrases.flatMap((p) => p.segments.filter((s) => s.mot_id === verbe.id));
  return verbe.formes.filter((f) => segments.some((s) => s.latin === f.latin && s.glose && memePersonne(f.personne, f.temps, s.glose)));
}

/** « tu » tout court quand la forme est la même pour un homme et une femme, et qu'une seule des deux est montrée. */
export function nomPersonne(verbe: Verbe, f: FormeVerbale, montrees: readonly FormeVerbale[]): string {
  const autre = f.personne === '2sm' ? '2sf' : f.personne === '2sf' ? '2sm' : null;
  const jumelle = (x: FormeVerbale) => x.personne === autre && x.temps === f.temps && x.polarite === f.polarite && x.latin === f.latin;
  return verbe.formes.some(jumelle) && !montrees.some(jumelle) ? 'tu' : NOMS_PERSONNES[f.personne];
}
