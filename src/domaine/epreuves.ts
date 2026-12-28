import type { ElementRef, Exercice, Mot, Nature, NatureErreur, Phrase, Segment, TypeExercice } from '../schemas/index.ts';
import { NOMS_NATURES } from './natures.ts';
import type { Attendue } from './comparer.ts';
import { DEFINITIONS } from './grammaire.ts';
import { accessible, phrasesAccessibles, phrasesAudibles, presente, type Contenu } from './contenu.ts';
import type { Hasard } from './hasard.ts';
import type { Matiere } from './matiere.ts';
import { cleElement } from './planificateur.ts';

export interface OptionChoix {
  arabe?: string;
  latin?: string;
  francais?: string;
  /** Pourquoi ce choix ne convient pas, ou convient. */
  explication?: string;
}
export interface Paire {
  id: string;
  arabe: string;
  latin: string;
  francais: string;
}

/** Ce que l'écran affiche. Plusieurs types d'exercices partagent la même forme. */
export type Forme =
  | { type: 'choix'; phrase: Phrase | null; texte: string | null; trou: number | null; surligne: number | null; /** À écouter ; le texte ne paraît qu'à la correction. */ son?: string; options: OptionChoix[]; bonne: number }
  | { type: 'ordre'; francais: string; jetons: Attendue[]; solutions: string[] }
  | { type: 'ecrire'; question: string | null; phrase: Phrase | null; trou: number | null; attendues: Attendue[] }
  | { type: 'relier'; paires: Paire[]; droite: number[]; phrase?: Phrase }
  /** Désigner dans la phrase tous les mots d'une nature. */
  | { type: 'reperer'; phrase: Phrase; nature: Nature; bonnes: number[] }
  | { type: 'carte'; phrase: Phrase; segment: number }
  /** Écrire ce que l'on entend ; `cible` : le mot révisé, seul à changer de carte. */
  | { type: 'dicter'; phrase: Phrase; son: string; cible: number }
  /** Écouter, répéter, se comparer, puis se juger soi-même. */
  | { type: 'repeter'; phrase: Phrase; son: string };

/** Exercice prêt à jouer, entièrement décrit : il s'enregistre et se reprend tel quel. */
export interface Epreuve extends Matiere {
  phrase_id: string;
  consigne: string;
  elements: ElementRef[];
  nature_erreur: NatureErreur | null;
  explication: string | null;
  correction: Phrase | null;
  forme: Forme;
}

export function melanger<T>(liste: readonly T[], hasard: Hasard): T[] {
  const t = [...liste];
  for (let i = t.length - 1; i > 0; i--) {
    const j = Math.floor(hasard() * (i + 1));
    [t[i], t[j]] = [t[j] as T, t[i] as T];
  }
  return t;
}

/** Comme `melanger`, un élément à la fois : s'arrêter après deux ne coûte que deux tirages, même sur des milliers de phrases. */
export function* tirer<T>(liste: readonly T[], hasard: Hasard): Generator<T> {
  /** Rangs échangés, sans recopier la liste. */
  const places = new Map<number, number>();
  for (let i = 0; i < liste.length; i++) {
    const j = i + Math.floor(hasard() * (liste.length - i));
    const choisi = places.get(j) ?? j;
    places.set(j, places.get(i) ?? i);
    yield liste[choisi] as T;
  }
}

/** Types où l'on comprend ; tous les autres font produire. */
const COMPRENDRE: readonly TypeExercice[] = ['carte', 'qcm', 'association', 'analyse', 'ecoute'];
export const SONORES: readonly TypeExercice[] = ['ecoute', 'dictee', 'oral'];
export const estProduction = (t: TypeExercice) => !COMPRENDRE.includes(t);

export function elementsDe(e: Exercice): ElementRef[] {
  // Chaque paire est notée séparément : les éléments suivent l'ordre des paires.
  if (e.type === 'association') return e.paires.map((p) => ({ sorte: 'mot', id: p.mot_id, variante: 'dar_fr' }));
  return e.cibles.map((c): ElementRef => {
    if (c.sorte === 'mot') return { sorte: 'mot', id: c.id, variante: estProduction(e.type) ? 'fr_dar' : 'dar_fr' };
    if (c.sorte === 'notion') return { sorte: 'notion', id: c.id, variante: null };
    return { sorte: 'conjugaison', id: c.id, variante: c.temps };
  });
}

export const cleJetons = (jetons: readonly Attendue[]) => jetons.map((j) => j.latin).join(' ');

function formeOrdre(phrase: Phrase, autres: readonly (readonly number[])[], hasard: Hasard): Forme {
  const jetons = phrase.segments.map(({ arabe, latin }) => ({ arabe, latin }));
  const dans = (o: readonly number[]) => cleJetons(o.flatMap((i) => jetons[i] ?? []));
  const solutions = [cleJetons(jetons), ...autres.map(dans)];
  let melange = melanger(jetons, hasard);
  // Une phrase déjà dans l'ordre ne serait plus un exercice.
  for (let i = 0; i < 5 && solutions.includes(cleJetons(melange)); i++) melange = melanger(jetons, hasard);
  if (solutions.includes(cleJetons(melange))) melange = [...jetons].reverse();
  return { type: 'ordre', francais: phrase.francais, jetons: melange, solutions };
}

function formeChoix(options: readonly OptionChoix[], hasard: Hasard, plus: Partial<Extract<Forme, { type: 'choix' }>>): Forme {
  // Par convention, la bonne réponse arrive en premier ; elle est ensuite mélangée.
  const ordre = melanger(options.map((_, i) => i), hasard);
  return { type: 'choix', phrase: null, texte: null, trou: null, surligne: null, options: ordre.flatMap((i) => options[i] ?? []), bonne: ordre.indexOf(0), ...plus };
}

/** Segments d'une nature, y compris quand elle n'est portée que par une partie du mot (préposition collée). */
export const segmentsDe = (phrase: Phrase, nature: Nature): number[] =>
  phrase.segments.flatMap((s, i) => (s.parties?.some((p) => p.nature) ? s.parties.some((p) => (p.nature ?? s.nature) === nature) : s.nature === nature) ? [i] : []);

/** Prépare un exercice écrit dans le contenu. Renvoie null pour un type sonore : ceux-là se composent depuis les phrases enregistrées. */
export function depuisExercice(e: Exercice, hasard: Hasard, contenu?: Contenu): Epreuve | null {
  const base = { phrase_id: e.id, exercice: e.type, consigne: e.consigne, elements: elementsDe(e), nature_erreur: e.erreur_visee, explication: e.explication };
  switch (e.type) {
    case 'qcm': {
      const bonne = e.choix[e.bonne];
      if (bonne === undefined) return null;
      const options = [bonne, ...e.choix.filter((_, i) => i !== e.bonne)].map((francais) => ({ francais }));
      return { ...base, correction: e.phrase, forme: formeChoix(options, hasard, { phrase: e.phrase }) };
    }
    case 'trou': {
      const juste = e.phrase.segments[e.segment];
      if (!juste) return null;
      const options = [{ arabe: juste.arabe, latin: juste.latin }, ...e.distracteurs];
      return { ...base, correction: e.phrase, forme: formeChoix(options, hasard, { phrase: e.phrase, trou: e.segment }) };
    }
    case 'replique': {
      const juste = e.choix.find((c) => c.correcte);
      if (!juste) return null;
      const options = [juste, ...e.choix.filter((c) => c !== juste)].map((c) => ({ arabe: c.phrase.arabe, latin: c.phrase.latin, explication: c.explication }));
      return { ...base, correction: juste.phrase, forme: formeChoix(options, hasard, { texte: e.contexte }) };
    }
    case 'ordre':
      return { ...base, correction: e.phrase, forme: formeOrdre(e.phrase, e.autres_ordres, hasard) };
    case 'saisie':
      return { ...base, correction: e.reponses[0] ?? null, forme: { type: 'ecrire', question: e.enonce, phrase: null, trou: null, attendues: e.reponses.map(({ arabe, latin }) => ({ arabe, latin })) } };
    case 'transformation':
      return { ...base, correction: e.reponses[0] ?? null, forme: { type: 'ecrire', question: null, phrase: e.depart, trou: null, attendues: e.reponses.map(({ arabe, latin }) => ({ arabe, latin })) } };
    case 'conjugaison': {
      const trou = e.phrase.segments.findIndex((s) => s.mot_id === e.verbe_id);
      const s = e.phrase.segments[trou];
      if (!s) return null;
      return { ...base, correction: e.phrase, forme: { type: 'ecrire', question: s.glose, phrase: e.phrase, trou, attendues: [{ arabe: s.arabe, latin: s.latin }] } };
    }
    case 'analyse':
      return { ...base, correction: e.phrase, forme: { type: 'reperer', phrase: e.phrase, nature: e.nature, bonnes: segmentsDe(e.phrase, e.nature) } };
    case 'association': {
      const paires = e.paires.flatMap(({ mot_id, francais }) => {
        const m = contenu?.mots.get(mot_id);
        return m ? [{ id: m.id, arabe: m.arabe, latin: m.latin, francais }] : [];
      });
      if (paires.length !== e.paires.length) return null;
      return { ...base, correction: null, forme: { type: 'relier', paires, droite: melanger(paires.map((_, i) => i), hasard) } };
    }
    default:
      return null;
  }
}

/** Natures que l'on demande de repérer, et celles que l'on relie à leur nom. */
const REPERABLES = ['verbe', 'preposition', 'connecteur'] as const satisfies readonly Nature[];
const RELIABLES: readonly Nature[] = [...REPERABLES, 'nom', 'adjectif', 'pronom', 'negation', 'interrogatif', 'adverbe'];
const PLURIELS = { verbe: 'verbes', preposition: 'prépositions', connecteur: 'connecteurs' } as const;
const SINGULIERS = { verbe: 'le verbe', preposition: 'la préposition', connecteur: 'le connecteur' } as const;

/** Exercices d'analyse d'une phrase : repérer une nature, ou relier chaque mot à la sienne. */
function analyses(id: string, phrase: Phrase, elements: ElementRef[], explication: string | null, hasard: Hasard): Possible[] {
  const sortie: Possible[] = [];
  const base = { phrase_id: id, exercice: 'analyse' as const, elements, nature_erreur: null, correction: phrase };
  if (phrase.segments.length >= 3) {
    for (const nature of REPERABLES) {
      const bonnes = segmentsDe(phrase, nature);
      if (bonnes.length === 0) continue;
      const consigne = bonnes.length > 1 ? `Trouver les ${bonnes.length} ${PLURIELS[nature]}` : `Trouver ${SINGULIERS[nature]}`;
      sortie.push({ phrase_id: id, exercice: 'analyse', creer: () => ({ ...base, consigne, explication, forme: { type: 'reperer', phrase, nature, bonnes } }) });
    }
  }
  const natures = new Map<Nature, Segment>();
  for (const s of phrase.segments) if (RELIABLES.includes(s.nature) && !s.parties?.some((p) => p.nature) && !natures.has(s.nature)) natures.set(s.nature, s);
  if (natures.size >= 3) {
    const paires = [...natures].map(([nature, s]): Paire => ({ id: nature, arabe: s.arabe, latin: s.latin, francais: NOMS_NATURES[nature] }));
    sortie.push({
      phrase_id: id, exercice: 'analyse',
      creer: () => ({ ...base, consigne: 'Relier chaque mot à sa nature', explication: null, forme: { type: 'relier', phrase, paires, droite: melanger(paires.map((_, i) => i), hasard) } }),
    });
  }
  return sortie;
}

/** Relier les mots qui viennent d'être présentés : c'est leur première révision. */
export function associer(mots: readonly Mot[], hasard: Hasard): Epreuve {
  return {
    phrase_id: mots[0]?.id ?? '',
    exercice: 'association',
    consigne: 'Relier chaque mot à son sens',
    elements: mots.map((m) => ({ sorte: 'mot', id: m.id, variante: 'dar_fr' })),
    nature_erreur: 'vocabulaire',
    explication: null,
    correction: null,
    forme: {
      type: 'relier',
      paires: mots.map((m) => ({ id: m.id, arabe: m.arabe, latin: m.latin, francais: m.francais[0] ?? '' })),
      droite: melanger(mots.map((_, i) => i), hasard),
    },
  };
}

/** Exercice possible pour réviser un élément ; il n'est construit que s'il est choisi. */
export interface Possible extends Matiere {
  phrase_id: string;
  creer: () => Epreuve;
}

const sansPrecision = (francais: string) => francais.replace(/\([^)]*\)/g, '').replace(/[.?!\s]+$/, '').toLowerCase();
const phrasesDe = (e: Exercice): Phrase[] => {
  if (e.type === 'saisie') return e.reponses;
  if (e.type === 'transformation') return [e.depart, ...e.reponses];
  if (e.type === 'replique') return e.choix.map((c) => c.phrase);
  return 'phrase' in e && e.phrase ? [e.phrase] : [];
};

/** Le texte et le sens d'une phrase ne changent pas : les comparer des milliers de fois ne demande de les écrire qu'une. */
const textes = new WeakMap<Phrase, string>();
const memeTexte = (p: Phrase): string => {
  let t = textes.get(p);
  if (t === undefined) textes.set(p, (t = p.segments.map((s) => s.latin).join(' ')));
  return t;
};

/** Tous les sens connus de chaque phrase, calculés une fois par contenu. */
const sensParContenu = new WeakMap<Contenu, Map<string, Set<string>>>();
function sensDe(contenu: Contenu, phrase: Phrase): Set<string> {
  let table = sensParContenu.get(contenu);
  if (!table) {
    table = new Map();
    for (const p of contenu.phrases.values()) table.set(memeTexte(p), (table.get(memeTexte(p)) ?? new Set()).add(sansPrecision(p.francais)));
    sensParContenu.set(contenu, table);
  }
  return new Set([sansPrecision(phrase.francais), ...(table.get(memeTexte(phrase)) ?? [])]);
}

/** Une phrase à répéter à voix haute. Aucun élément : on ne note pas une prononciation. */
export const epreuveOrale = (id: string, phrase: Phrase & { audio: string }): Epreuve => ({
  phrase_id: id, exercice: 'oral', consigne: 'Répéter à voix haute', elements: [], nature_erreur: null, explication: null, correction: phrase,
  forme: { type: 'repeter', phrase, son: phrase.audio },
});

/** Une dictée plus longue ferait travailler la mémoire plus que l'oreille. */
const DICTEE_MAX = 5;

/** Exercices écrits qui visent chaque élément, dans l'ordre du contenu, calculés une fois par contenu. */
const exercicesParContenu = new WeakMap<Contenu, Map<string, Exercice[]>>();
function exercicesVisant(contenu: Contenu, element: ElementRef): readonly Exercice[] {
  let table = exercicesParContenu.get(contenu);
  if (!table) {
    table = new Map();
    for (const e of contenu.exercices.values()) {
      for (const cle of new Set(elementsDe(e).map(cleElement))) {
        const liste = table.get(cle);
        if (liste) liste.push(e);
        else table.set(cle, [e]);
      }
    }
    exercicesParContenu.set(contenu, table);
  }
  return table.get(cleElement(element)) ?? [];
}

interface Acquis {
  contenu: Contenu;
  taille: number;
  phrases: ReturnType<typeof phrasesAccessibles>;
  /** Formes réellement rencontrées : une seule entrée par graphie. */
  formes: Segment[];
  /** Rang, dans `phrases`, de celles qui emploient chaque mot. */
  rangs: Map<string, number[]>;
  /** Phrases enregistrées qui emploient chaque mot, dans l'ordre du contenu ; préparées à la première question sonore. */
  audibles?: Map<string, ReturnType<typeof phrasesAudibles>>;
}
/** Ce que les mots connus rendent lisible. Une séance interroge des centaines d'éléments avec le même ensemble de mots. */
const acquisParConnus = new WeakMap<ReadonlySet<string>, Acquis>();
function acquisDe(contenu: Contenu, connus: ReadonlySet<string>): Acquis {
  const garde = acquisParConnus.get(connus);
  if (garde && garde.contenu === contenu && garde.taille === connus.size) return garde;
  const phrases = phrasesAccessibles(contenu, connus);
  const formes = new Map<string, Segment>();
  for (const [, p] of phrases) for (const s of p.segments) if (s.mot_id && s.glose) formes.set(s.latin, s);
  const rangs = new Map<string, number[]>();
  phrases.forEach(([, p], i) => {
    for (const mot of new Set(p.segments.flatMap((s) => s.mot_id ?? []))) {
      const liste = rangs.get(mot);
      if (liste) liste.push(i);
      else rangs.set(mot, [i]);
    }
  });
  const acquis = { contenu, taille: connus.size, phrases, formes: [...formes.values()], rangs };
  acquisParConnus.set(connus, acquis);
  return acquis;
}

function audiblesDe(acquis: Acquis, connus: ReadonlySet<string>, mot_id: string): ReturnType<typeof phrasesAudibles> {
  if (!acquis.audibles) {
    acquis.audibles = new Map();
    for (const paire of phrasesAudibles(acquis.contenu, connus)) {
      for (const mot of new Set(paire[1].segments.flatMap((s) => s.mot_id ?? []))) {
        const liste = acquis.audibles.get(mot);
        if (liste) liste.push(paire);
        else acquis.audibles.set(mot, [paire]);
      }
    }
  }
  return acquis.audibles.get(mot_id) ?? [];
}

/**
 * Tous les exercices possibles pour un élément, avec les seuls mots déjà présentés.
 * Les exercices sonores n'y figurent que si `jouable` est donné : il dit quel son peut être lu maintenant.
 */
export function possibles(element: ElementRef, contenu: Contenu, connus: ReadonlySet<string>, hasard: Hasard, jouable?: (audio: string) => boolean): Possible[] {
  const sortie: Possible[] = [];
  const acquis = acquisDe(contenu, connus);
  const { phrases, formes, rangs } = acquis;
  /** Phrases qui emploient le mot demandé, dans l'ordre du contenu. */
  const siennes = (rangs.get(element.id) ?? []).flatMap((i) => { const p = phrases[i]; return p ? [p] : []; });

  for (const e of exercicesVisant(contenu, element)) {
    if (!presente(contenu, e.id, connus) || !phrasesDe(e).every((p) => accessible(p, connus))) continue;
    const pret = depuisExercice(e, hasard, contenu);
    if (pret) sortie.push({ phrase_id: e.id, exercice: e.type, creer: () => pret });
  }

  /** Choisir la traduction, parmi celles d'autres phrases connues. `son` : la phrase s'écoute au lieu de se lire. */
  const traduction = (id: string, phrase: Phrase, explication: string | null, son?: string) => {
    // Tous les sens connus de la phrase seraient justes, même portés aussi par une autre phrase.
    const vus = sensDe(contenu, phrase);
    const lui = memeTexte(phrase);
    const autres: string[] = [];
    for (const [, p] of tirer(phrases, hasard)) {
      if (autres.length === 2) break;
      const cle = sansPrecision(p.francais);
      // Une même phrase peut avoir deux sens (« kat- » : tu ou elle) : les deux seraient justes.
      if (vus.has(cle) || memeTexte(p) === lui) continue;
      vus.add(cle);
      autres.push(p.francais);
    }
    if (autres.length < 2) return;
    sortie.push({
      phrase_id: id,
      exercice: son ? 'ecoute' : 'qcm',
      creer: () => ({
        phrase_id: id, exercice: son ? 'ecoute' : 'qcm', consigne: son ? 'Écouter et choisir le sens' : 'Choisir la bonne traduction', elements: [element], nature_erreur: 'vocabulaire', explication, correction: phrase,
        forme: formeChoix([phrase.francais, ...autres].map((francais) => ({ francais })), hasard, son ? { son } : { phrase }),
      }),
    });
  };

  if (element.sorte === 'notion') {
    const fiche = contenu.fiches.get(element.id);
    // La règle entière : sa première ligne seule parlerait de « il » devant une phrase avec « elle ».
    const regle = fiche ? fiche.regle.join(' ') : null;
    for (const p of fiche?.phrases ?? []) {
      if (p.retire || p.segments.length < 2 || !accessible(p, connus) || !presente(contenu, p.id, connus)) continue;
      traduction(p.id, p, regle);
      sortie.push(...analyses(p.id, p, [element], regle, hasard));
      // Une même phrase française peut avoir plusieurs traductions dans le contenu : toutes sont acceptées.
      const attendues = [p, ...phrases.flatMap(([, x]) => (x.latin !== p.latin && x.francais === p.francais ? [x] : []))].map(({ arabe, latin }) => ({ arabe, latin }));
      sortie.push({
        phrase_id: p.id,
        exercice: 'saisie',
        creer: () => ({
          phrase_id: p.id, exercice: 'saisie', consigne: 'Écrire en darija', elements: [element], nature_erreur: 'vocabulaire', explication: regle, correction: p,
          forme: { type: 'ecrire', question: p.francais, phrase: null, trou: null, attendues },
        }),
      });
    }
    for (const p of fiche?.phrases ?? []) {
      if (p.retire || p.segments.length < 3 || !accessible(p, connus) || !presente(contenu, p.id, connus)) continue;
      sortie.push({
        phrase_id: p.id,
        exercice: 'ordre',
        creer: () => ({
          phrase_id: p.id, exercice: 'ordre', consigne: 'Remettre la phrase en ordre', elements: [element], nature_erreur: 'ordre',
          explication: regle, correction: p, forme: formeOrdre(p, [], hasard),
        }),
      });
    }
    return sortie;
  }

  // Toutes les questions portent sur le même mot : le tri par mot se fait une fois.
  const memes = formes.filter((f) => f.mot_id === element.id);
  // Deux mots de même sens (« mon père ») ne s'opposent jamais dans une question.
  const sens = new Set(contenu.mots.get(element.id)?.francais);
  const differentes = formes.filter((f) => f.mot_id !== element.id && !contenu.mots.get(f.mot_id ?? '')?.francais.some((x) => sens.has(x)));
  /** Formes rangées par nature : un mot peut avoir des dizaines de phrases. */
  const parNature = new Map<readonly Segment[], Map<Nature, Segment[]>>();
  const voisins = (s: Segment, nature: Nature, memeMot: boolean) => {
    const liste = memeMot ? memes : differentes;
    const deux = (dans: readonly Segment[]) => {
      const trouvees: Segment[] = [];
      for (const f of tirer(dans, hasard)) {
        if (f.latin !== s.latin && f.glose !== s.glose && trouvees.push(f) === 2) break;
      }
      return trouvees;
    };
    let pareilles = parNature.get(liste)?.get(nature);
    if (!pareilles) {
      pareilles = liste.filter((f) => f.nature === nature);
      parNature.set(liste, (parNature.get(liste) ?? new Map<Nature, Segment[]>()).set(nature, pareilles));
    }
    const proches = deux(pareilles);
    // Faute de mieux, une forme d'une autre nature.
    return proches.length === 2 ? proches : [...proches, ...deux(liste.filter((f) => f.nature !== nature))].slice(0, 2);
  };
  const veutDire = (s: Segment): OptionChoix => ({ arabe: s.arabe, latin: s.latin, explication: `« ${s.latin} » veut dire « ${s.glose} ».` });

  for (const [id, phrase] of siennes) {
    const i = phrase.segments.findIndex((s) => s.mot_id === element.id);
    const s = phrase.segments[i];
    if (!s?.glose) continue;
    const base = { phrase_id: id, elements: [element], correction: phrase, explication: `« ${s.latin} » veut dire « ${s.glose} ».` };
    const ajouter = (exercice: TypeExercice, creer: () => Omit<Epreuve, 'phrase_id' | 'exercice' | 'elements' | 'correction' | 'explication'>) =>
      sortie.push({ phrase_id: id, exercice, creer: () => ({ ...base, exercice, ...creer() }) });

    if (element.sorte === 'conjugaison') {
      const verbe = contenu.verbes.get(element.id);
      if (!verbe?.formes.some((f) => f.temps === element.variante && f.latin === s.latin)) continue;
      const autres = voisins(s, 'verbe', true);
      if (autres.length > 0) {
        ajouter('trou', () => ({ consigne: 'Choisir la bonne forme', nature_erreur: 'personne', forme: formeChoix([veutDire(s), ...autres.map(veutDire)], hasard, { phrase, trou: i, texte: s.glose }) }));
      }
      ajouter('conjugaison', () => ({ consigne: `Conjuguer « ${verbe.francais[0] ?? ''} »`, nature_erreur: 'personne', forme: { type: 'ecrire', question: s.glose, phrase, trou: i, attendues: [{ arabe: s.arabe, latin: s.latin }] } }));
      continue;
    }

    if (element.variante === 'dar_fr' && DEFINITIONS[s.nature]) sortie.push(...analyses(id, phrase, [element], base.explication, hasard));
    const autres = voisins(s, s.nature, false);
    if (element.variante === 'dar_fr') {
      if (autres.length === 2) {
        ajouter('qcm', () => ({ consigne: 'Trouver le sens du mot surligné', nature_erreur: 'vocabulaire', forme: formeChoix([s, ...autres].map((x) => ({ francais: x.glose ?? '' })), hasard, { phrase, surligne: i }) }));
      }
      ajouter('carte', () => ({ consigne: 'Se rappeler le sens du mot surligné', nature_erreur: null, forme: { type: 'carte', phrase, segment: i } }));
    } else {
      if (autres.length === 2) {
        ajouter('trou', () => ({ consigne: 'Compléter la phrase', nature_erreur: 'vocabulaire', forme: formeChoix([s, ...autres].map(veutDire), hasard, { phrase, trou: i, texte: s.glose }) }));
      }
      ajouter('saisie', () => ({ consigne: 'Écrire le mot qui manque', nature_erreur: 'vocabulaire', forme: { type: 'ecrire', question: s.glose, phrase, trou: i, attendues: [{ arabe: s.arabe, latin: s.latin }] } }));
    }
  }
  if (element.sorte === 'mot' && jouable) {
    for (const [id, phrase] of audiblesDe(acquis, connus, element.id)) {
      if (!jouable(phrase.audio)) continue;
      const cible = phrase.segments.findIndex((s) => s.mot_id === element.id);
      if (element.variante === 'dar_fr') traduction(id, phrase, null, phrase.audio);
      else if (phrase.segments.length <= DICTEE_MAX) {
        sortie.push({
          phrase_id: id, exercice: 'dictee',
          creer: () => ({ phrase_id: id, exercice: 'dictee', consigne: 'Écrire ce que tu entends', elements: [element], nature_erreur: 'vocabulaire', explication: null, correction: phrase, forme: { type: 'dicter', phrase, son: phrase.audio, cible } }),
        });
      }
    }
  }
  if (element.sorte === 'mot' && element.variante === 'dar_fr') {
    for (const [id, phrase] of siennes) if (phrase.segments.length > 1) traduction(id, phrase, null);
    const mot = contenu.mots.get(element.id);
    const sens = new Set([mot?.francais[0]]);
    const compagnons: Mot[] = [];
    for (const m of tirer([...contenu.mots.values()], hasard)) {
      if (compagnons.length === 4) break;
      if (m.retire || !connus.has(m.id)) continue;
      if (m.francais.some((f) => mot?.francais.includes(f)) || sens.has(m.francais[0])) continue;
      sens.add(m.francais[0]);
      compagnons.push(m);
    }
    if (mot && connus.has(mot.id) && compagnons.length === 4) {
      // Seul le mot à réviser est noté : les quatre autres l'accompagnent.
      sortie.push({ phrase_id: mot.id, exercice: 'association', creer: () => ({ ...associer([mot, ...compagnons], hasard), elements: [element] }) });
    }
  }
  return sortie;
}

/** Toutes les formes du contenu, pour reconnaître un autre mot dans une saisie. */
export function formesConnues(contenu: Contenu): (Attendue & { glose: string })[] {
  const formes = new Map<string, Attendue & { glose: string }>();
  for (const m of contenu.mots.values()) formes.set(m.latin, { arabe: m.arabe, latin: m.latin, glose: m.francais[0] ?? '' });
  for (const p of contenu.phrases.values()) for (const s of p.segments) if (s.mot_id && s.glose) formes.set(s.latin, { arabe: s.arabe, latin: s.latin, glose: s.glose });
  return [...formes.values()];
}
