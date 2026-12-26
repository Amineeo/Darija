import type { FormeVerbale, Personne, Phrase, Temps, Verbe } from '../schemas/index.ts';
import { accessible, type Contenu } from './contenu.ts';
import { melanger, possibles, type Epreuve, type OptionChoix } from './epreuves.ts';
import { NOMS_PERSONNES, NOMS_TEMPS } from './grammaire.ts';
import type { Hasard } from './hasard.ts';
import { varier } from './seance.ts';

export const TYPES_ATELIER = ['completer', 'personne', 'temps', 'negatif', 'question'] as const;
export type TypeAtelier = (typeof TYPES_ATELIER)[number];
/** Durée du défi chronométré, facultatif. */
export const MS_DEFI = 60_000;
export const QUESTIONS_ATELIER = 10;
const QUESTIONS_DEFI = 40;

/** Reconnaît la personne d'après la glose : deux personnes partagent souvent la même forme. */
function memePersonne(personne: Personne, temps: Temps, glose: string): boolean {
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

export interface Etudie {
  verbes: Verbe[];
  temps: Temps[];
  personnes: Personne[];
  /** Au moins une forme négative a été rencontrée. */
  negatif: boolean;
  /** Formes des verbes connus, aux seuls temps, personnes et polarités déjà rencontrés en phrase. */
  formes: { verbe: Verbe; forme: FormeVerbale }[];
}

const cleForme = (f: FormeVerbale) => `${f.temps}/${f.personne}/${f.polarite}`;

/** Ce que l'on peut montrer et demander : jamais un temps ni une personne que les leçons n'ont pas présentés. */
export function etudie(contenu: Contenu, connus: ReadonlySet<string>): Etudie {
  const verbes = [...contenu.verbes.values()].filter((v) => !v.retire && connus.has(v.id));
  const vues = new Map<string, FormeVerbale>();
  for (const p of contenu.phrases.values()) {
    if (!accessible(p, connus)) continue;
    for (const s of p.segments) {
      const verbe = s.mot_id ? contenu.verbes.get(s.mot_id) : undefined;
      for (const f of verbe?.formes ?? []) if (f.latin === s.latin && s.glose && memePersonne(f.personne, f.temps, s.glose)) vues.set(cleForme(f), f);
    }
  }
  const formes = verbes.flatMap((verbe) => verbe.formes.filter((f) => vues.has(cleForme(f))).map((forme) => ({ verbe, forme })));
  const uniques = <T>(liste: T[]) => [...new Set(liste)];
  return {
    verbes, formes,
    temps: uniques(formes.map((x) => x.forme.temps)),
    personnes: uniques(formes.map((x) => x.forme.personne)),
    negatif: formes.some((x) => x.forme.polarite === 'negatif'),
  };
}

/** Exercices réellement possibles avec ce qui a été étudié. */
export function typesPossibles(e: Etudie): TypeAtelier[] {
  return TYPES_ATELIER.filter((t) => {
    if (t === 'personne') return e.personnes.length > 1;
    if (t === 'temps') return e.temps.length > 1;
    if (t === 'negatif') return e.negatif;
    if (t === 'question') return e.personnes.includes('1s') && e.personnes.some((p) => p.startsWith('2s'));
    return e.formes.length > 0;
  });
}

export interface ChoixAtelier {
  verbes: readonly string[];
  temps: readonly Temps[];
  personnes: readonly Personne[];
  types: readonly TypeAtelier[];
  defi: boolean;
}

const nomDe = (v: Verbe) => v.francais[0] ?? '';
/** Une forme stockée, présentée comme une phrase d'un mot pour garder les couleurs. */
const enPhrase = (verbe: Verbe, f: FormeVerbale): Phrase => ({
  arabe: f.arabe, latin: f.latin, francais: `${nomDe(verbe)} · ${NOMS_PERSONNES[f.personne]}`, audio: null,
  segments: [{ arabe: f.arabe, latin: f.latin, mot_id: verbe.id, nature: 'verbe', glose: nomDe(verbe), francais_indices: [], ...(f.parties.map((p) => p.latin).join('') === f.latin ? { parties: f.parties } : {}) }],
});
const cle = (verbe: Verbe, type: string, f: FormeVerbale) => [verbe.id, type, f.temps, f.personne, f.polarite].join('-').replaceAll('_', '-').toLowerCase();

export function composerAtelier(contenu: Contenu, connus: ReadonlySet<string>, choix: ChoixAtelier, hasard: Hasard): Epreuve[] {
  const e = etudie(contenu, connus);
  const permis = typesPossibles(e).filter((t) => choix.types.includes(t));
  const cibles = e.formes.filter(({ verbe, forme }) => choix.verbes.includes(verbe.id) && choix.temps.includes(forme.temps) && choix.personnes.includes(forme.personne));
  const element = (verbe: Verbe, f: FormeVerbale) => [{ sorte: 'conjugaison' as const, id: verbe.id, variante: f.temps }];
  const soeur = (verbe: Verbe, f: FormeVerbale, plus: Partial<FormeVerbale>) => {
    const but = cleForme({ ...f, ...plus });
    return e.formes.find((x) => x.verbe === verbe && cleForme(x.forme) === but)?.forme;
  };

  if (choix.defi) {
    const questions = cibles.flatMap(({ verbe, forme }): Epreuve[] => {
      const vues = new Set([forme.latin]);
      const autres = melanger(e.formes, hasard).filter((x) => x.verbe === verbe && !vues.has(x.forme.latin) && vues.add(x.forme.latin)).slice(0, 2);
      if (autres.length === 0) return [];
      const options = melanger([forme, ...autres.map((x) => x.forme)], hasard);
      return [{
        phrase_id: cle(verbe, 'defi', forme), exercice: 'conjugaison', consigne: 'Choisir la bonne forme', elements: element(verbe, forme), nature_erreur: 'personne', explication: null, correction: enPhrase(verbe, forme),
        forme: {
          type: 'choix', phrase: null, trou: null, surligne: null, bonne: options.indexOf(forme),
          texte: `${nomDe(verbe)}, ${NOMS_TEMPS[forme.temps].toLowerCase()} : ${NOMS_PERSONNES[forme.personne]}`,
          options: options.map((f): OptionChoix => ({ arabe: f.arabe, latin: f.latin })),
        },
      }];
    });
    if (questions.length === 0) return [];
    const suite: Epreuve[] = [];
    while (suite.length < QUESTIONS_DEFI) suite.push(...melanger(questions, hasard));
    return suite.slice(0, QUESTIONS_DEFI);
  }

  const parType = new Map<TypeAtelier, Epreuve[]>(permis.map((t) => [t, []]));
  const ecrire = (type: TypeAtelier, verbe: Verbe, but: FormeVerbale, depart: Phrase, consigne: string) =>
    parType.get(type)?.push({
      phrase_id: cle(verbe, type, but), exercice: 'transformation', consigne, elements: element(verbe, but), nature_erreur: 'personne', explication: null, correction: enPhrase(verbe, but),
      forme: { type: 'ecrire', question: null, phrase: depart, trou: null, attendues: [{ arabe: but.arabe, latin: but.latin }] },
    });

  for (const { verbe, forme } of cibles) {
    const source = melanger(e.formes, hasard).find((x) => x.verbe === verbe && x.forme.temps === forme.temps && x.forme.polarite === forme.polarite && x.forme.personne !== forme.personne)?.forme;
    if (source) ecrire('personne', verbe, forme, enPhrase(verbe, source), `Passer à « ${NOMS_PERSONNES[forme.personne]} »`);
    for (const temps of e.temps) {
      const autre = temps === forme.temps ? undefined : soeur(verbe, forme, { temps });
      if (autre) ecrire('temps', verbe, forme, enPhrase(verbe, autre), `Mettre au temps suivant : ${NOMS_TEMPS[forme.temps].toLowerCase()}`);
    }
    const affirmative = forme.polarite === 'negatif' ? soeur(verbe, forme, { polarite: 'affirmatif' }) : undefined;
    if (affirmative) ecrire('negatif', verbe, forme, enPhrase(verbe, affirmative), 'Mettre au négatif');
  }
  // Répondre à une question : seule la forme du verbe est demandée, elle vient du contenu.
  for (const p of contenu.phrases.values()) {
    if (!permis.includes('question') || !accessible(p, connus) || !p.francais.includes('?')) continue;
    for (const s of p.segments) {
      const demande = e.formes.find((x) => x.verbe.id === s.mot_id && x.forme.latin === s.latin && x.forme.personne.startsWith('2s') && s.glose && memePersonne(x.forme.personne, x.forme.temps, s.glose));
      const reponse = demande && cibles.find((x) => x.verbe === demande.verbe && cleForme(x.forme) === cleForme({ ...demande.forme, personne: '1s' }));
      if (reponse) ecrire('question', reponse.verbe, reponse.forme, p, 'Répondre avec « je » : écrire le verbe seul');
    }
  }
  if (permis.includes('completer')) {
    const formes = new Set(cibles.map((x) => `${x.verbe.id}/${x.forme.latin}`));
    for (const verbe of e.verbes) {
      for (const temps of choix.temps) {
        for (const p of possibles({ sorte: 'conjugaison', id: verbe.id, variante: temps }, contenu, connus, hasard)) {
          if (p.exercice !== 'conjugaison' && p.exercice !== 'trou') continue;
          const epreuve = p.creer();
          const { forme } = epreuve;
          const latin = forme.type === 'ecrire' ? forme.attendues[0]?.latin : forme.type === 'choix' ? forme.options[forme.bonne]?.latin : undefined;
          if (formes.has(`${verbe.id}/${latin}`)) parType.get('completer')?.push(epreuve);
        }
      }
    }
  }

  // Un type après l'autre, sans répéter une question.
  const files = [...parType.values()].map((liste) => melanger(liste, hasard));
  const suite: Epreuve[] = [];
  const vues = new Set<string>();
  while (suite.length < QUESTIONS_ATELIER && files.some((f) => f.length > 0)) {
    for (const f of files) {
      const q = f.shift();
      const id = q && `${q.phrase_id}|${q.exercice}|${q.forme.type === 'ecrire' ? q.forme.phrase?.latin : ''}`;
      if (!q || !id || vues.has(id) || suite.length >= QUESTIONS_ATELIER) continue;
      vues.add(id);
      suite.push(q);
    }
  }
  return varier(suite);
}
