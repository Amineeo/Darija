import type { FormeVerbale, Personne, Phrase, Temps, Verbe } from '../schemas/index.ts';
import { phrasesAccessibles, type Contenu } from './contenu.ts';
import { melanger, possibles, tirer, type Epreuve, type OptionChoix } from './epreuves.ts';
import { NOMS_PERSONNES, NOMS_TEMPS, formesPresentees, memePersonne } from './grammaire.ts';
import type { Hasard } from './hasard.ts';
import { varier } from './seance.ts';

export const TYPES_ATELIER = ['completer', 'personne', 'temps', 'negatif', 'question'] as const;
export type TypeAtelier = (typeof TYPES_ATELIER)[number];
/** Durée du défi chronométré, facultatif. */
export const MS_DEFI = 60_000;
export const QUESTIONS_ATELIER = 10;
const QUESTIONS_DEFI = 40;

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
  const vues = new Set<string>();
  /** Temps déjà rencontrés, verbe par verbe : « il était » n'ouvre pas le passé des autres verbes. */
  const tempsVus = new Set<string>();
  const phrases = phrasesAccessibles(contenu, connus).map(([, p]) => p);
  for (const verbe of verbes) {
    for (const f of formesPresentees(verbe, phrases)) {
      vues.add(cleForme(f));
      tempsVus.add(`${verbe.id}/${f.temps}`);
    }
  }
  const formes = verbes.flatMap((verbe) => verbe.formes.filter((f) => tempsVus.has(`${verbe.id}/${f.temps}`) && vues.has(cleForme(f))).map((forme) => ({ verbe, forme })));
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
  /** Formes étudiées, verbe par verbe : les reparcourir toutes pour chaque question figeait l'écran avec des milliers de formes. */
  const formesDe = new Map<string, Map<string, FormeVerbale>>(e.verbes.map((v) => [v.id, new Map()]));
  for (const { verbe, forme } of e.formes) {
    const siennes = formesDe.get(verbe.id);
    if (siennes && !siennes.has(cleForme(forme))) siennes.set(cleForme(forme), forme);
  }
  const siennes = (verbe: Verbe) => [...(formesDe.get(verbe.id)?.values() ?? [])];
  const soeur = (verbe: Verbe, f: FormeVerbale, plus: Partial<FormeVerbale>) => formesDe.get(verbe.id)?.get(cleForme({ ...f, ...plus }));

  if (choix.defi) {
    const questions = cibles.flatMap(({ verbe, forme }): Epreuve[] => {
      const vues = new Set([forme.latin]);
      const autres = melanger(siennes(verbe), hasard).filter((f) => !vues.has(f.latin) && vues.add(f.latin)).slice(0, 2);
      if (autres.length === 0) return [];
      const options = melanger([forme, ...autres], hasard);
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
    const [source] = tirer(siennes(verbe).filter((f) => f.temps === forme.temps && f.polarite === forme.polarite && f.personne !== forme.personne), hasard);
    if (source) ecrire('personne', verbe, forme, enPhrase(verbe, source), `Passer à « ${NOMS_PERSONNES[forme.personne]} »`);
    for (const temps of e.temps) {
      const autre = temps === forme.temps ? undefined : soeur(verbe, forme, { temps });
      if (autre) ecrire('temps', verbe, forme, enPhrase(verbe, autre), `Mettre au temps suivant : ${NOMS_TEMPS[forme.temps].toLowerCase()}`);
    }
    const affirmative = forme.polarite === 'negatif' ? soeur(verbe, forme, { polarite: 'affirmatif' }) : undefined;
    if (affirmative) ecrire('negatif', verbe, forme, enPhrase(verbe, affirmative), 'Mettre au négatif');
  }
  const ciblesParCle = new Map(cibles.map((x) => [`${x.verbe.id}/${cleForme(x.forme)}`, x]));
  // Répondre à une question : seule la forme du verbe est demandée, elle vient du contenu.
  for (const [, p] of phrasesAccessibles(contenu, connus)) {
    if (!permis.includes('question') || !p.francais.includes('?')) continue;
    for (const s of p.segments) {
      const verbe = s.mot_id && s.glose ? contenu.verbes.get(s.mot_id) : undefined;
      const demande = verbe && siennes(verbe).find((f) => f.latin === s.latin && f.personne.startsWith('2s') && s.glose && memePersonne(f.personne, f.temps, s.glose));
      const reponse = demande && ciblesParCle.get(`${verbe.id}/${cleForme({ ...demande, personne: '1s' })}`);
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
