import type { ElementRef, Etape, Lecon, TypeExercice } from '../schemas/index.ts';
import type { Contenu, LeconSituee } from './contenu.ts';
import { associer, depuisExercice, estProduction, possibles, SONORES, type Epreuve } from './epreuves.ts';
import type { FileDuJour } from './file.ts';
import type { Hasard } from './hasard.ts';
import type { ElementSuivi } from './journal.ts';
import { choisirMatiere, type Matiere } from './matiere.ts';
import { cleElement } from './planificateur.ts';

/** À augmenter quand la forme des activités change : une séance d'une autre version est abandonnée, jamais mal lue. */
export const VERSION_SEANCE = 1;
/** Part maximale de cartes à retourner dans une séance. */
export const PART_CARTES = 0.2;
/** Part d'échauffement quand une leçon attend. */
const PART_ECHAUFFEMENT = 0.4;
/** Une question ratée revient au plus deux fois. */
const REPRISES_MAX = 2;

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
  | { type: 'epreuve'; epreuve: Epreuve; repere: Repere | null; reprise: number };

export interface Seance {
  id: string;
  version: number;
  debut: string;
  minutes: number;
  activites: Activite[];
  position: number;
  /** Temps passé sur les écrans sans réponse depuis la dernière étape terminée. */
  ms_ecrans: number;
}

const DUREES = { ouverture: 5, dialogue: 45, observation: 30, mots: 40, decouverte: 20, regle: 40, mission: 5 } as const;
export const secondesActivite = (a: Activite, parRevision: number) => (a.type === 'epreuve' ? parRevision : DUREES[a.type]);
export const estimerMinutes = (activites: readonly Activite[], parRevision: number) =>
  Math.max(1, Math.round(activites.reduce((s, a) => s + secondesActivite(a, parRevision), 0) / 60));

const ECRANS = { situation: 'dialogue', mots: 'mots', observation: 'observation', decouverte: 'decouverte', regle: 'regle' } as const;

/** Activités d'une étape de leçon. L'étape est notée faite après la dernière. */
export function activitesEtape(contenu: Contenu, lecon: Lecon, etape: Etape, rang: number, fin: boolean, hasard: Hasard): Activite[] {
  const epreuves = ('exercices' in etape ? etape.exercices : []).flatMap((id) => {
    const e = contenu.exercices.get(id);
    return (e && depuisExercice(e, hasard)) ?? [];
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
  passees: (cle: string) => readonly Matiere[];
  hasard: Hasard;
}

/** Compose une séance : échauffement, leçon, puis un dernier temps de production. */
export function composerActivites(d: DemandeSeance): Activite[] {
  const budget = d.minutes * 60;
  const dus: ElementRef[] = [...d.file.apprentissage.map((s) => s.element), ...d.file.revisions.map((s) => s.element), ...d.file.nouveaux.filter((e) => e.variante === 'fr_dar')];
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

  const places = Math.max(lecon.length > 0 ? 0 : 1, Math.floor((budget - temps) / d.secondes));
  const revisions: Epreuve[] = [];
  const couverts = new Set<string>();
  const epreuvesLecon = lecon.filter((a) => a.type === 'epreuve').length;
  let cartes = 0;
  for (const element of reserve) {
    if (revisions.length >= places) break;
    const cle = cleElement(element);
    if (couverts.has(cle)) continue;
    const recents = revisions.slice(-2).map((e) => e.exercice);
    const carteAdmise = cartes + 1 <= PART_CARTES * (revisions.length + 1 + epreuvesLecon);
    const admis = (type: TypeExercice) => !(d.silencieux && SONORES.includes(type)) && (type !== 'carte' || carteAdmise);
    const tous = possibles(element, d.contenu, d.connus, d.hasard).filter((p) => admis(p.exercice));
    const varies = tous.filter((p) => !(recents.length === 2 && recents.every((r) => r === p.exercice)));
    const choix = choisirMatiere(varies.length > 0 ? varies : tous, d.passees(cle), d.hasard);
    if (!choix) continue;
    const epreuve = choix.creer();
    if (epreuve.exercice === 'carte') cartes++;
    for (const e of epreuve.elements) couverts.add(cleElement(e));
    revisions.push(epreuve);
  }
  const activite = (epreuve: Epreuve): Activite => ({ type: 'epreuve', epreuve, repere: null, reprise: 0 });
  if (lecon.length === 0) return varier(revisions).map(activite);
  // Jusqu'à deux exercices de production attendent la fin, pour quitter la séance en construisant.
  const final = revisions.length > 3 ? revisions.filter((e) => estProduction(e.exercice)).slice(-2) : [];
  return [...varier(revisions.filter((e) => !final.includes(e))).map(activite), ...lecon, ...final.map(activite)];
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
  const reprendre = !reussi && a?.type === 'epreuve' && a.reprise < REPRISES_MAX;
  return {
    ...s,
    position: s.position + 1,
    activites: reprendre ? [...s.activites, { ...a, repere: null, reprise: a.reprise + 1 }] : s.activites,
  };
}

export const estFinie = (s: Seance) => s.position >= s.activites.length;
