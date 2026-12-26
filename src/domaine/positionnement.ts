import { composerBilan } from './bilan.ts';
import { estReussi, type Avancement, type Contenu } from './contenu.ts';
import type { Epreuve } from './epreuves.ts';
import type { Hasard } from './hasard.ts';

export const QUESTIONS_MIN = 15;
export const QUESTIONS_MAX = 25;

/** Recherche en cours : les unités jusqu'à `acquis` sont réussies, `rate` est la première manquée. */
export interface Positionnement {
  /** Unités testées, dans l'ordre du parcours. */
  unites: string[];
  acquis: number;
  rate: number;
  /** Unité du bloc en cours, comme rang dans `unites`. */
  cible: number;
  taille: number;
  /** Réponses du bloc en cours. */
  bloc: boolean[];
  justes: number;
  total: number;
}

/** Unités rédigées que l'on n'a pas encore ouvertes par un bilan. */
export function unitesATester(contenu: Contenu, a: Avancement): string[] {
  const redigees = contenu.unites.filter((u) => contenu.lecons.some((l) => l.unite.id === u.id));
  return redigees.slice(redigees.findLastIndex((u) => a.reussies.has(u.id)) + 1).map((u) => u.id);
}

const blocsMin = (n: number) => Math.floor(Math.log2(n + 1));
const blocsMax = (n: number) => Math.ceil(Math.log2(n + 1));
/** Taille des blocs qui garde le test entre 15 et 25 questions ; null : trop peu d'unités, le bilan de l'unité suffit. */
export function tailleBloc(n: number): number | null {
  if (n < 3) return null;
  const taille = Math.ceil(QUESTIONS_MIN / blocsMin(n));
  return Math.min(taille, Math.floor(QUESTIONS_MAX / blocsMax(n)));
}

const milieu = (acquis: number, rate: number) => Math.floor((acquis + rate) / 2);

export function commencerTest(unites: readonly string[]): Positionnement | null {
  const taille = tailleBloc(unites.length);
  if (taille === null) return null;
  return { unites: [...unites], acquis: -1, rate: unites.length, cible: milieu(-1, unites.length), taille, bloc: [], justes: 0, total: 0 };
}

/** Questions d'un bloc : celles du bilan de l'unité visée, compétences mêlées. */
export const questionsBloc = (contenu: Contenu, p: Positionnement, hasard: Hasard, deja: ReadonlySet<string>): Epreuve[] =>
  composerBilan(contenu, p.unites[p.cible] ?? '', hasard, deja).slice(0, p.taille).map((q) => q.epreuve);

/** Note une réponse. À la fin d'un bloc réussi à 80 %, on monte ; sinon, on descend. */
export function noterTest(p: Positionnement, juste: boolean): { test: Positionnement; suite: 'question' | 'bloc' | 'fin' } {
  const bloc = [...p.bloc, juste];
  const test = { ...p, bloc, justes: p.justes + Number(juste), total: p.total + 1 };
  if (bloc.length < p.taille) return { test, suite: 'question' };
  const reussi = estReussi({ justes: bloc.filter(Boolean).length, total: bloc.length });
  const acquis = reussi ? p.cible : p.acquis;
  const rate = reussi ? p.rate : p.cible;
  const fini = rate - acquis <= 1;
  return { test: { ...test, acquis, rate, bloc: [], cible: fini ? p.cible : milieu(acquis, rate) }, suite: fini ? 'fin' : 'bloc' };
}

/** Unités à ouvrir : toutes celles que le test a montrées acquises. */
export const unitesAcquises = (p: Positionnement) => p.unites.slice(0, p.acquis + 1);
export const questionsMax = (p: Positionnement) => p.taille * blocsMax(p.unites.length);
