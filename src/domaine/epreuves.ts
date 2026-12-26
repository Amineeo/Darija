import type { ElementRef, Exercice, Mot, Nature, NatureErreur, Phrase, Segment, TypeExercice } from '../schemas/index.ts';
import type { Attendue } from './comparer.ts';
import { accessible, type Contenu } from './contenu.ts';
import type { Hasard } from './hasard.ts';
import type { Matiere } from './matiere.ts';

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
  | { type: 'choix'; phrase: Phrase | null; texte: string | null; trou: number | null; surligne: number | null; options: OptionChoix[]; bonne: number }
  | { type: 'ordre'; francais: string; jetons: Attendue[]; solutions: string[] }
  | { type: 'ecrire'; question: string | null; phrase: Phrase | null; trou: number | null; attendues: Attendue[] }
  | { type: 'relier'; paires: Paire[]; droite: number[] }
  | { type: 'carte'; phrase: Phrase; segment: number };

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

/** Types où l'on comprend ; tous les autres font produire. */
const COMPRENDRE: readonly TypeExercice[] = ['carte', 'qcm', 'association', 'analyse', 'ecoute'];
export const SONORES: readonly TypeExercice[] = ['ecoute', 'dictee', 'oral'];
export const estProduction = (t: TypeExercice) => !COMPRENDRE.includes(t);

function elementsDe(e: Exercice): ElementRef[] {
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

/** Prépare un exercice écrit dans le contenu. Renvoie null pour un type que l'application ne joue pas encore. */
export function depuisExercice(e: Exercice, hasard: Hasard): Epreuve | null {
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
    default:
      return null;
  }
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

/** Tous les exercices possibles pour un élément, avec les seuls mots déjà présentés. */
export function possibles(element: ElementRef, contenu: Contenu, connus: ReadonlySet<string>, hasard: Hasard): Possible[] {
  const sortie: Possible[] = [];
  const phrases = [...contenu.phrases].filter(([, p]) => accessible(p, connus));

  for (const e of contenu.exercices.values()) {
    const vises = elementsDe(e);
    if (!vises.some((x) => x.sorte === element.sorte && x.id === element.id && x.variante === element.variante)) continue;
    if (!phrasesDe(e).every((p) => accessible(p, connus))) continue;
    const pret = depuisExercice(e, hasard);
    if (pret) sortie.push({ phrase_id: e.id, exercice: e.type, creer: () => pret });
  }

  if (element.sorte === 'notion') {
    const fiche = contenu.fiches.get(element.id);
    for (const p of fiche?.phrases ?? []) {
      if (p.retire || p.segments.length < 3 || !accessible(p, connus)) continue;
      sortie.push({
        phrase_id: p.id,
        exercice: 'ordre',
        creer: () => ({
          phrase_id: p.id, exercice: 'ordre', consigne: 'Remettre la phrase en ordre', elements: [element], nature_erreur: 'ordre',
          explication: fiche?.regle[0] ?? null, correction: p, forme: formeOrdre(p, [], hasard),
        }),
      });
    }
    return sortie;
  }

  // Formes réellement rencontrées : une seule entrée par graphie.
  const formes = new Map<string, Segment>();
  for (const [, p] of phrases) for (const s of p.segments) if (s.mot_id && s.glose) formes.set(s.latin, s);
  const voisins = (s: Segment, nature: Nature, memeMot: boolean) => {
    const autres = melanger([...formes.values()].filter((f) => f.latin !== s.latin && f.glose !== s.glose && (f.mot_id === s.mot_id) === memeMot), hasard);
    return [...autres.filter((f) => f.nature === nature), ...autres.filter((f) => f.nature !== nature)].slice(0, 2);
  };
  const veutDire = (s: Segment): OptionChoix => ({ arabe: s.arabe, latin: s.latin, explication: `« ${s.latin} » veut dire « ${s.glose} ».` });

  for (const [id, phrase] of phrases) {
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
  if (element.sorte === 'mot' && element.variante === 'dar_fr') {
    for (const [id, phrase] of phrases) {
      if (!phrase.segments.some((s) => s.mot_id === element.id) || phrase.segments.length < 2) continue;
      const vus = new Set([sansPrecision(phrase.francais)]);
      const autres = melanger(phrases, hasard).flatMap(([, p]) => {
        const cle = sansPrecision(p.francais);
        if (vus.has(cle)) return [];
        vus.add(cle);
        return [p.francais];
      });
      if (autres.length < 2) continue;
      sortie.push({
        phrase_id: id,
        exercice: 'qcm',
        creer: () => ({
          phrase_id: id, exercice: 'qcm', consigne: 'Choisir la bonne traduction', elements: [element], nature_erreur: 'vocabulaire', explication: null, correction: phrase,
          forme: formeChoix([phrase.francais, ...autres.slice(0, 2)].map((francais) => ({ francais })), hasard, { phrase }),
        }),
      });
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
