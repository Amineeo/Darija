import type { ElementRef, EntreeCurriculum, Evenement, TestFait } from '../schemas/index.ts';
import { estFaite, estOuverte, estReussi, type Avancement, type Contenu, type LeconSituee } from './contenu.ts';
import { reponsesActives } from './journal.ts';
import { cleElement } from './planificateur.ts';
import { reussie } from './recompenses.ts';

/** `ouverte` : accessible, mais ce n'est pas là que se trouve la suite. */
export type EtatUnite = 'terminee' | 'encours' | 'ouverte' | 'verrouillee' | 'avenir';
export interface UniteSuivie {
  entree: EntreeCurriculum;
  etat: EtatUnite;
  lecons: LeconSituee[];
  /** Leçons suivies ou dispensées. */
  faites: number;
  bilan: boolean;
  /** null : l'unité n'a pas de défi rédigé. */
  defi: boolean | null;
  /** Carreaux posés, sur huit : leçons, bilan et défi. */
  carreaux: number;
}

const redigee = (c: Contenu, u: EntreeCurriculum) => u.statut !== 'planifiee' && c.lecons.some((l) => l.unite.id === u.id);

/** Unité où se trouve la suite : la plus avancée des unités ouvertes. */
export function uniteCourante(c: Contenu, a: Avancement): EntreeCurriculum | null {
  return c.unites.findLast((u) => redigee(c, u) && estOuverte(c, a, u.id)) ?? null;
}

export function suivreUnites(c: Contenu, a: Avancement): UniteSuivie[] {
  const courante = uniteCourante(c, a);
  return c.unites.map((entree) => {
    const lecons = c.lecons.filter((l) => l.unite.id === entree.id);
    const faites = lecons.filter((l) => estFaite(a, l)).length;
    const bilan = a.reussies.has(entree.id);
    const situation = c.situations.get(entree.id);
    const defi = situation ? a.defis.has(situation.id) : null;
    const parts = lecons.length + 1 + (defi === null ? 0 : 1);
    const poses = faites + Number(bilan) + Number(defi === true);
    const finie = lecons.length > 0 && poses === parts;
    const etat: EtatUnite = !redigee(c, entree) ? 'avenir' : !estOuverte(c, a, entree.id) ? 'verrouillee' : finie ? 'terminee' : entree === courante ? 'encours' : 'ouverte';
    return { entree, etat, lecons, faites, bilan, defi, carreaux: finie ? 8 : Math.min(7, Math.round((poses / parts) * 8)) };
  });
}

/** Ce qui reste dans l'unité une fois ses leçons terminées. */
export function etapeFinale(u: UniteSuivie | undefined): 'bilan' | 'defi' | null {
  if (!u || u.lecons.length === 0 || u.faites < u.lecons.length) return null;
  return !u.bilan ? 'bilan' : u.defi === false ? 'defi' : null;
}

export const testsDe = (journal: readonly Evenement[], unite_id: string): TestFait[] => journal.flatMap((e) => (e.type === 'test' && e.unite_id === unite_id ? [e] : []));
/** Éléments ratés au dernier bilan manqué, et pas réussis depuis. Vide : l'heure est à un nouvel essai. */
export function erreursARevoir(journal: readonly Evenement[], unite_id: string): ElementRef[] {
  const tests = testsDe(journal, unite_id);
  const dernier = tests.at(-1);
  if (!dernier || tests.some(estReussi)) return [];
  const reponses = reponsesActives(journal);
  const debut = journal.indexOf(dernier);
  const reussis = new Set(reponses.filter((r) => journal.indexOf(r) > debut && reussie(r)).flatMap((r) => r.effets.map((e) => cleElement(e.element))));
  const rates = reponses.filter((r) => r.seance_id === dernier.seance_id && !reussie(r)).flatMap((r) => r.effets.map((e) => e.element));
  return [...new Map(rates.map((e) => [cleElement(e), e])).values()].filter((e) => !reussis.has(cleElement(e)));
}
