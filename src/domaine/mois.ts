import type { ElementRef, Evenement, Reglages } from '../schemas/index.ts';
import type { Contenu } from './contenu.ts';
import { estProduction } from './epreuves.ts';
import { reponsesActives } from './journal.ts';
import { cleElement } from './planificateur.ts';
import { msParJour, reussie } from './recompenses.ts';
import { dans, duPlusFaible, parNotion, parSens, parVerbe, part, periode, pourcent, premieresReponses, retention, vues, type Periode, type Taux } from './statistiques.ts';
import { ajouterJours, ecartJours, jourEtude } from './temps.ts';

export const JOURS_BILAN = 30;
/** En dessous, une compétence n'est pas notée. */
const REPONSES_MIN = 10;
const PRIORITES_MAX = 3;
const TAUX_FAIBLE = 0.85;
/** Écart entre comprendre et produire à partir duquel il faut parler et écrire davantage. */
const ECART_SENS = 0.15;
const JOURS_REGULIERS = 15;

export const COMPETENCES_MOIS = { vocabulaire: 'Vocabulaire', comprehension: 'Compréhension', grammaire: 'Grammaire', production: 'Production' } as const;
export type CompetenceMois = keyof typeof COMPETENCES_MOIS;

export type Priorite =
  | { type: 'notion' | 'verbe'; nom: string; taux: Taux; elements: ElementRef[] }
  | { type: 'produire'; comprendre: number; produire: number }
  | { type: 'retention'; reelle: number; visee: number }
  | { type: 'regularite'; jours: number };

export interface BilanMois {
  periode: Periode;
  jours: number;
  ms: number;
  reponses: number;
  /** Souvenir réel sur la période. */
  retention: Pick<Taux, 'justes' | 'total'>;
  /** null : trop peu de réponses pour conclure. */
  competences: { cle: CompetenceMois; taux: Taux; avant: Taux | null; assez: boolean }[];
  priorites: Priorite[];
}

function competences(journal: readonly Evenement[], p: Periode): Record<CompetenceMois, Taux> {
  const reponses = premieresReponses(journal).filter(dans(p));
  const lectures = journal.filter(dans(p)).flatMap((e) => (e.type === 'lecture' ? [e] : []));
  const v = vues(reponses);
  const taux = (cle: CompetenceMois, justes: number, total: number): Taux => ({ cle, nom: COMPETENCES_MOIS[cle], justes, total });
  const mots = v.filter((x) => x.element.sorte === 'mot');
  const regles = v.filter((x) => x.element.sorte !== 'mot');
  const compris = reponses.filter((r) => !estProduction(r.exercice));
  const produits = reponses.filter((r) => estProduction(r.exercice));
  const lu = (champ: 'justes' | 'total') => lectures.reduce((s, l) => s + l[champ], 0);
  return {
    vocabulaire: taux('vocabulaire', mots.filter((x) => x.juste).length, mots.length),
    comprehension: taux('comprehension', compris.filter(reussie).length + lu('justes'), compris.length + lu('total')),
    grammaire: taux('grammaire', regles.filter((x) => x.juste).length, regles.length),
    production: taux('production', produits.filter(reussie).length, produits.length),
  };
}

/** Au plus trois priorités, de la plus précise à la plus générale. */
export function priorites(contenu: Contenu, journal: readonly Evenement[], p: Periode, reglages: Reglages): Priorite[] {
  const reponses = premieresReponses(journal).filter(dans(p));
  const v = vues(reponses);
  const refs = new Map(v.map(({ element: e }) => [e.sorte === 'notion' ? e.id : cleElement(e), e]));
  const faibles = (liste: readonly Taux[], type: 'notion' | 'verbe') =>
    duPlusFaible(liste.filter((t) => t.total >= 5 && part(t) < TAUX_FAIBLE)).map((t): Priorite => ({ type, nom: t.nom, taux: t, elements: [refs.get(t.cle)].flatMap((e) => e ?? []) }));
  const [notion] = faibles(parNotion(contenu, v), 'notion');
  const [verbe] = faibles(parVerbe(contenu, v), 'verbe');
  const sortie: Priorite[] = [notion, verbe].flatMap((x) => x ?? []);

  const sens = new Map(parSens(reponses).map((t) => [t.cle, t]));
  const [c, d] = [sens.get('comprendre'), sens.get('produire')];
  if (c && d && c.total >= REPONSES_MIN && d.total >= REPONSES_MIN && part(c) - part(d) >= ECART_SENS) sortie.push({ type: 'produire', comprendre: pourcent(c), produire: pourcent(d) });
  const r = retention(journal, p);
  if (r.total >= REPONSES_MIN && part(r) < reglages.retention - 0.05) sortie.push({ type: 'retention', reelle: pourcent(r), visee: Math.round(reglages.retention * 100) });
  const jours = [...msParJour(journal).keys()].filter((j) => j >= p.de && j <= p.a).length;
  if (jours < JOURS_REGULIERS) sortie.push({ type: 'regularite', jours });
  return sortie.slice(0, PRIORITES_MAX);
}

export function bilanMois(contenu: Contenu, journal: readonly Evenement[], jour: string, reglages: Reglages): BilanMois {
  const p = periode(jour, JOURS_BILAN);
  // Un bilan plus récent recouvrirait la période en cours : la comparaison n'aurait pas de sens.
  const precedent = journal.findLast((e) => e.type === 'bilan_mois' && e.jour < p.de);
  const avant = competences(journal, periode(precedent?.type === 'bilan_mois' ? precedent.jour : ajouterJours(p.de, -1), JOURS_BILAN));
  const actuel = competences(journal, p);
  const ms = [...msParJour(journal)].filter(([j]) => j >= p.de && j <= p.a);
  return {
    periode: p,
    jours: ms.length,
    ms: ms.reduce((s, [, n]) => s + n, 0),
    reponses: reponsesActives(journal).filter(dans(p)).length,
    retention: retention(journal, p),
    competences: (Object.keys(COMPETENCES_MOIS) as CompetenceMois[]).map((cle) => ({ cle, taux: actuel[cle], assez: actuel[cle].total >= REPONSES_MIN, avant: avant[cle].total >= REPONSES_MIN ? avant[cle] : null })),
    priorites: priorites(contenu, journal, p, reglages),
  };
}

/** Jours avant le prochain bilan : 30 après le premier jour d'étude, puis 30 après chaque bilan ; 0 quand il est prêt, null sans historique. */
export function joursAvantBilan(journal: readonly Evenement[], jour: string): number | null {
  const dernier = journal.findLast((e) => e.type === 'bilan_mois');
  const premiere = reponsesActives(journal)[0];
  const depart = dernier?.type === 'bilan_mois' ? dernier.jour : premiere && jourEtude(premiere.instant, premiere.fuseau);
  return depart ? Math.max(0, JOURS_BILAN - ecartJours(depart, jour)) : null;
}
