import type { Competence, ElementRef, Etape, Lecon, NatureErreur, TypeExercice } from '../schemas/index.ts';
import { phrasesAudibles, type Contenu, type LeconSituee } from './contenu.ts';
import { associer, depuisExercice, elementsDe, epreuveOrale, estProduction, melanger, possibles, SONORES, type Epreuve } from './epreuves.ts';
import type { FileDuJour } from './file.ts';
import type { Hasard } from './hasard.ts';
import type { ElementSuivi } from './journal.ts';
import { choisirMatiere, type Matiere } from './matiere.ts';
import { cleElement } from './planificateur.ts';
import type { Positionnement } from './positionnement.ts';

/** À augmenter quand une ancienne séance ne pourrait plus être lue ; ajouter un champ facultatif n'y touche pas. Une séance d'une autre version est abandonnée, jamais mal lue. */
export const VERSION_SEANCE = 1;
/** Part maximale de cartes à retourner dans une séance. */
export const PART_CARTES = 0.2;
/** Part d'échauffement quand une leçon attend. */
const PART_ECHAUFFEMENT = 0.4;
/** Une question ratée revient au plus deux fois. */
const REPRISES_MAX = 2;
/** Deux erreurs de même nature déclenchent un rappel, puis deux exercices ciblés. */
const ERREURS_AVANT_RAPPEL = 2;
const EXERCICES_CIBLES = 2;
/** Une révision sur quatre fait travailler l'oreille, quand un enregistrement s'y prête. */
const RYTHME_SONORE = 4;
/** En dessous, la séance est trop courte pour un exercice à voix haute. */
const MINUTES_ORAL = 5;

/** Repère d'une étape de leçon ; `derniere` : la réponse à cette activité termine l'étape. */
export interface Repere {
  lecon_id: string;
  etape: number;
  derniere: boolean;
  fin: boolean;
}
export type Activite =
  | { type: 'ouverture'; repere: Repere }
  | { type: 'dialogue' | 'observation' | 'mots' | 'decouverte' | 'regle' | 'mission'; repere: Repere }
  /** Mini-rappel ; les `cibles` activités suivantes en dépendent. */
  | { type: 'rappel'; repere: null; nature: NatureErreur; notion_id: string | null; cibles: number }
  /** Réplique d'une mise en situation ; `choix` : ce que l'on y a répondu. */
  | { type: 'scene'; repere: null; unite_id: string; noeud: string; choix: number | null }
  | { type: 'epreuve'; epreuve: Epreuve; repere: Repere | null; reprise: number; competence?: Competence };
export type ActiviteLecon = Extract<Activite, { repere: Repere }>;

/** Absent : séance quotidienne. */
export type Genre = 'bilan' | 'defi' | 'atelier' | 'ciblee' | 'positionnement';

export interface Seance {
  id: string;
  version: number;
  debut: string;
  minutes: number;
  activites: Activite[];
  position: number;
  /** Temps passé sur les écrans sans réponse depuis la dernière étape terminée. */
  ms_ecrans: number;
  genre?: Genre;
  unite_id?: string;
  /** Défi chronométré : la question en cours se termine toujours. */
  chrono?: { limite_ms: number; ecoule_ms: number };
  /** Erreurs par nature depuis le dernier rappel. */
  erreurs?: Partial<Record<NatureErreur, number>>;
  /** Bonnes réponses d'affilée. */
  combo?: number;
  /** Test de positionnement : où en est la recherche. */
  test?: Positionnement;
}

const DUREES = { ouverture: 5, dialogue: 45, observation: 30, mots: 40, decouverte: 20, regle: 40, mission: 5, rappel: 20, scene: 20 } as const;
export const secondesActivite = (a: Activite, parRevision: number) => (a.type === 'epreuve' ? parRevision : DUREES[a.type]);
export const estimerMinutes = (activites: readonly Activite[], parRevision: number) =>
  Math.max(1, Math.round(activites.reduce((s, a) => s + secondesActivite(a, parRevision), 0) / 60));

const ECRANS = { situation: 'dialogue', mots: 'mots', observation: 'observation', decouverte: 'decouverte', regle: 'regle' } as const;

/** Activités d'une étape de leçon. L'étape est notée faite après la dernière. */
export function activitesEtape(contenu: Contenu, lecon: Lecon, etape: Etape, rang: number, fin: boolean, hasard: Hasard): Activite[] {
  const epreuves = ('exercices' in etape ? etape.exercices : []).flatMap((id) => {
    const e = contenu.exercices.get(id);
    return (e && depuisExercice(e, hasard, contenu)) ?? [];
  });
  const mots = etape.temps === 'mots' ? etape.mots.flatMap((id) => contenu.mots.get(id) ?? []) : [];
  if (mots.length > 1) epreuves.push(associer(mots, hasard));
  const ecran = etape.temps === 'emploi' ? 'mission' : etape.temps in ECRANS ? ECRANS[etape.temps as keyof typeof ECRANS] : null;
  const total = epreuves.length + (ecran ? 1 : 0);
  const repere = (i: number): Repere => ({ lecon_id: lecon.id, etape: rang, derniere: i === total - 1, fin: fin && i === total - 1 });
  return [
    ...(ecran ? [{ type: ecran, repere: repere(0) } as const] : []),
    ...epreuves.map((epreuve, i): Activite => ({ type: 'epreuve', epreuve, repere: repere(i + (ecran ? 1 : 0)), reprise: 0 })),
  ];
}

export interface DemandeSeance {
  contenu: Contenu;
  connus: ReadonlySet<string>;
  file: FileDuJour;
  suivis: readonly ElementSuivi[];
  /** Leçon à poursuivre, avec ses étapes restantes ; null si elle doit attendre. */
  lecon: { situee: LeconSituee; restantes: { etape: Etape; rang: number }[] } | null;
  minutes: number;
  secondes: number;
  silencieux: boolean;
  /** Sons lisibles maintenant : gardés hors ligne, ou réseau disponible. Absent : aucun exercice sonore. */
  jouable?: (audio: string) => boolean;
  /** Phrases à voix haute déjà faites, de la plus récente à la plus ancienne ; absent : pas de micro. */
  oraux?: readonly { phrase_id: string; reussi: boolean }[];
  passees: (cle: string) => readonly Matiere[];
  hasard: Hasard;
  /** Clés des éléments dispensés de leçon : ils se découvrent en révision. */
  dispenses?: ReadonlySet<string>;
}

/** Un exercice écrit vise plusieurs éléments : vrai s'il est la dernière phrase vue par l'un d'eux. */
const resservie = (contenu: Contenu, id: string, derniere: (cle: string) => string | null | undefined) => {
  const e = contenu.exercices.get(id);
  return e !== undefined && elementsDe(e).some((x) => derniere(cleElement(x)) === id);
};

/** Compose une séance : échauffement, leçon, puis un dernier temps de production. */
export function composerActivites(d: DemandeSeance): Activite[] {
  const budget = d.minutes * 60;
  const dus: ElementRef[] = [...d.file.apprentissage.map((s) => s.element), ...d.file.revisions.map((s) => s.element), ...d.file.nouveaux.filter((e) => e.variante === 'fr_dar' || d.dispenses?.has(cleElement(e)))];
  // Rien à faire de nouveau : on entretient ce qui reviendra le plus tôt.
  const libre = dus.length === 0 && !d.lecon;
  const reserve = libre ? [...d.suivis].sort((a, b) => a.carte.echeance.localeCompare(b.carte.echeance)).map((s) => s.element) : dus;

  const lecon: Activite[] = [];
  let temps = 0;
  const duree = (liste: readonly Activite[]) => liste.reduce((s, a) => s + secondesActivite(a, d.secondes), 0);
  if (d.lecon) {
    const { situee, restantes } = d.lecon;
    const echauffement = Math.min(reserve.length * d.secondes, budget * PART_ECHAUFFEMENT);
    for (const [i, { etape, rang }] of restantes.entries()) {
      const suite = activitesEtape(d.contenu, situee.lecon, etape, rang, i === restantes.length - 1, d.hasard);
      // Au moins une étape par séance, même très courte ; ensuite, seulement ce qui tient.
      if (i > 0 && echauffement + temps + duree(suite) > budget * 1.1) break;
      if (rang === 0) suite.unshift({ type: 'ouverture', repere: { lecon_id: situee.lecon.id, etape: 0, derniere: false, fin: false } });
      lecon.push(...suite);
      temps += duree(suite);
    }
  }

  const oral = choisirOral(d);
  const places = Math.max(lecon.length > 0 ? 0 : 1, Math.floor((budget - temps) / d.secondes) - (oral ? 2 : 0));
  const revisions: Epreuve[] = [];
  const couverts = new Set<string>();
  // Une même question posée deux fois ne compte qu'une fois dans la part des cartes.
  const question = (e: Pick<Epreuve, 'phrase_id' | 'exercice'>) => `${e.phrase_id}|${e.exercice}`;
  const posees = new Set(lecon.flatMap((a) => (a.type === 'epreuve' ? [question(a.epreuve)] : [])));
  let cartes = 0;
  for (const element of reserve) {
    if (revisions.length >= places) break;
    const cle = cleElement(element);
    if (couverts.has(cle)) continue;
    const recents = revisions.slice(-2).map((e) => e.exercice);
    const carteAdmise = cartes + 1 <= PART_CARTES * (posees.size + 1);
    const admis = (type: TypeExercice) => !(d.silencieux && SONORES.includes(type)) && (type !== 'carte' || carteAdmise);
    const admises = possibles(element, d.contenu, d.connus, d.hasard, d.silencieux ? undefined : d.jouable).filter((p) => admis(p.exercice));
    const sonores = revisions.length % RYTHME_SONORE === 1 ? admises.filter((p) => SONORES.includes(p.exercice)) : [];
    const tous = sonores.length > 0 ? sonores : admises;
    const varies = tous.filter((p) => !(recents.length === 2 && recents.every((r) => r === p.exercice)));
    // Un exercice écrit révise aussi ses autres cibles : ne pas leur resservir leur dernière phrase.
    const neuves = varies.filter((p) => !resservie(d.contenu, p.phrase_id, (x) => d.passees(x)[0]?.phrase_id));
    const inedites = neuves.filter((p) => !posees.has(question(p)));
    const choix = choisirMatiere([inedites, neuves, varies, tous].find((l) => l.length > 0) ?? [], d.passees(cle), d.hasard);
    if (!choix) continue;
    const epreuve = choix.creer();
    if (epreuve.exercice === 'carte') cartes++;
    for (const e of epreuve.elements) couverts.add(cleElement(e));
    posees.add(question(epreuve));
    revisions.push(epreuve);
  }
  const activite = (epreuve: Epreuve): Activite => ({ type: 'epreuve', epreuve, repere: null, reprise: 0 });
  const voix = oral ? [activite(oral)] : [];
  if (lecon.length === 0) return [...varier(revisions).map(activite), ...(revisions.length > 0 ? voix : [])];
  // Jusqu'à deux exercices de production attendent la fin, pour quitter la séance en construisant.
  const final = revisions.length > 3 ? revisions.filter((e) => estProduction(e.exercice)).slice(-2) : [];
  return [...varier(revisions.filter((e) => !final.includes(e))).map(activite), ...lecon, ...voix, ...final.map(activite)];
}

/** Une phrase à répéter : d'abord celle qui reste à retravailler, sinon une phrase pas encore dite, sinon la plus ancienne. */
function choisirOral({ oraux, silencieux, jouable, minutes, contenu, connus, hasard }: DemandeSeance): Epreuve | null {
  if (!oraux || silencieux || !jouable || minutes < MINUTES_ORAL) return null;
  const phrases = phrasesAudibles(contenu, connus, jouable).filter(([, p]) => p.segments.length > 1);
  const dernier = new Map([...oraux].reverse().map((o) => [o.phrase_id, o.reussi]));
  const rang = (id: string) => oraux.findIndex((o) => o.phrase_id === id);
  const choix =
    phrases.find(([id]) => dernier.get(id) === false && rang(id) > 0) ??
    melanger(phrases.filter(([id]) => !dernier.has(id)), hasard)[0] ??
    [...phrases].sort(([a], [b]) => rang(b) - rang(a))[0];
  return choix ? epreuveOrale(...choix) : null;
}

/** Retire de la suite les exercices sonores que l'on ne peut pas faire maintenant. */
export function retirerSons(s: Seance, garder: (audio: string) => boolean): Seance {
  const son = (a: Activite) => (a.type === 'epreuve' && 'son' in a.epreuve.forme ? a.epreuve.forme.son : undefined);
  const activites = s.activites.filter((a, i) => {
    const x = son(a);
    return i < s.position || x === undefined || garder(x);
  });
  return activites.length === s.activites.length ? s : { ...s, activites };
}

/** Évite trois exercices du même type à la suite, sans changer l'ordre plus que nécessaire. */
export function varier(epreuves: readonly Epreuve[]): Epreuve[] {
  const reste = [...epreuves];
  const sortie: Epreuve[] = [];
  while (reste.length > 0) {
    const [a, b] = sortie.slice(-2);
    const i = a && b && a.exercice === b.exercice ? reste.findIndex((e) => e.exercice !== b.exercice) : 0;
    sortie.push(...reste.splice(Math.max(0, i), 1));
  }
  return sortie;
}

/** Fait avancer la séance ; une question ratée est ajoutée à la fin. */
export function avancer(s: Seance, reussi: boolean): Seance {
  const a = s.activites[s.position];
  // Un bilan ne se corrige pas en route, un défi chronométré ne revient pas en arrière.
  const reprendre = !reussi && s.genre !== 'bilan' && !s.chrono && a?.type === 'epreuve' && a.reprise < REPRISES_MAX;
  return {
    ...s,
    position: s.position + 1,
    activites: reprendre ? [...s.activites, { ...a, repere: null, reprise: a.reprise + 1 }] : s.activites,
  };
}

export const estFinie = (s: Seance) => s.position >= s.activites.length;

/** Ajoute le temps d'une réponse ; le temps écoulé, les questions restantes tombent. */
export function chronometrer(s: Seance, duree_ms: number): Seance {
  if (!s.chrono) return s;
  const chrono = { ...s.chrono, ecoule_ms: s.chrono.ecoule_ms + Math.max(0, duree_ms) };
  return { ...s, chrono, activites: chrono.ecoule_ms >= chrono.limite_ms ? s.activites.slice(0, s.position) : s.activites };
}

/**
 * Compte une erreur ; à la deuxième de même nature, insère un rappel et deux exercices ciblés juste après.
 * Le vocabulaire n'est pas concerné : ses erreurs reviennent déjà en fin de séance.
 * `derniere` : dernière phrase vue pour un élément, à ne pas resservir quand c'est possible.
 */
export function remedier(s: Seance, epreuve: Epreuve, nature: NatureErreur | null, contenu: Contenu, connus: ReadonlySet<string>, hasard: Hasard, derniere: (cle: string) => string | null | undefined = () => undefined): Seance {
  if (nature === null || nature === 'vocabulaire' || s.genre === 'bilan' || s.chrono) return s;
  const n = (s.erreurs?.[nature] ?? 0) + 1;
  const compte = { ...s, erreurs: { ...s.erreurs, [nature]: n } };
  if (n < ERREURS_AVANT_RAPPEL) return compte;

  const deja = new Set(s.activites.flatMap((a) => (a.type === 'epreuve' ? [a.epreuve.phrase_id] : [])));
  const ecrits = [...contenu.exercices.values()].filter((e) => e.erreur_visee === nature);
  const elements = [...epreuve.elements, ...ecrits.flatMap((e) => e.cibles.flatMap((c): ElementRef[] => (c.sorte === 'notion' ? [{ sorte: 'notion', id: c.id, variante: null }] : [])))].filter((e) => e.sorte !== 'mot');
  const uniques = [...new Map(elements.map((e) => [cleElement(e), e])).values()];
  const vises = new Set(ecrits.map((e) => e.id));
  const candidats = uniques.flatMap((e) => possibles(e, contenu, connus, hasard)).filter((p) => !SONORES.includes(p.exercice) && p.exercice !== 'carte');
  const cibles: Epreuve[] = [];
  // D'abord ce qui vise exactement cette erreur, ensuite la même notion ; de préférence des phrases neuves.
  const neuve = (id: string) => !deja.has(id) && !resservie(contenu, id, derniere);
  const essais = [(id: string) => vises.has(id) && neuve(id), neuve, (id: string) => !deja.has(id), () => true];
  for (const essai of essais) {
    for (const p of melanger(candidats.filter((c) => essai(c.phrase_id)), hasard)) {
      if (cibles.length >= EXERCICES_CIBLES) break;
      if (p.phrase_id === epreuve.phrase_id || cibles.some((c) => c.phrase_id === p.phrase_id)) continue;
      const e = p.creer();
      if (e.nature_erreur === nature || cibles.length > 0 || essai !== essais[0]) cibles.push(e);
    }
  }
  const notion = [...epreuve.elements, ...uniques].find((e) => e.sorte === 'notion' && contenu.fiches.get(e.id)?.erreurs_probables.some((x) => x.nature === nature));
  const insertion: Activite[] = [
    { type: 'rappel', repere: null, nature, notion_id: notion?.id ?? null, cibles: cibles.length },
    ...cibles.map((e): Activite => ({ type: 'epreuve', epreuve: e, repere: null, reprise: 0 })),
  ];
  return { ...compte, erreurs: { ...compte.erreurs, [nature]: 0 }, activites: [...s.activites.slice(0, s.position), ...insertion, ...s.activites.slice(s.position)] };
}

/** Défait les suites d'une erreur contestée : reprise en fin de séance, compte, rappel. */
export function pardonner(s: Seance, phrase_id: string | null, nature: NatureErreur | null): Seance {
  const derniere = s.activites.at(-1);
  const reprise = derniere?.type === 'epreuve' && derniere.reprise > 0 && derniere.epreuve.phrase_id === phrase_id;
  let activites = reprise ? s.activites.slice(0, -1) : s.activites;
  const suivante = activites[s.position];
  const rappel = suivante?.type === 'rappel' && suivante.nature === nature ? suivante : null;
  if (rappel) activites = [...activites.slice(0, s.position), ...activites.slice(s.position + 1 + rappel.cibles)];
  const n = nature && s.erreurs ? (rappel ? ERREURS_AVANT_RAPPEL - 1 : Math.max(0, (s.erreurs[nature] ?? 0) - 1)) : null;
  return { ...s, activites, ...(nature && n !== null ? { erreurs: { ...s.erreurs, [nature]: n } } : {}) };
}

/** Exercices qui peuvent retravailler un élément dans une séance ciblée. */
export const ciblables = (contenu: Contenu, connus: ReadonlySet<string>, e: ElementRef, hasard: Hasard) =>
  possibles(e, contenu, connus, hasard).filter((p) => p.exercice !== 'carte' && !SONORES.includes(p.exercice));

/** Révision ciblée : deux exercices différents par élément, les plus variés possibles. */
export function composerCiblee(contenu: Contenu, connus: ReadonlySet<string>, elements: readonly ElementRef[], nombre: number, passees: (cle: string) => readonly Matiere[], hasard: Hasard): Activite[] {
  const suite: Epreuve[] = [];
  for (let tour = 0; tour < 2; tour++) {
    for (const e of elements) {
      if (suite.length >= nombre) break;
      const libres = ciblables(contenu, connus, e, hasard).filter((p) => !suite.some((x) => x.phrase_id === p.phrase_id));
      const choix = choisirMatiere(libres, passees(cleElement(e)), hasard);
      if (choix) suite.push(choix.creer());
    }
  }
  return varier(suite).map((epreuve) => ({ type: 'epreuve', epreuve, repere: null, reprise: 0 }));
}
