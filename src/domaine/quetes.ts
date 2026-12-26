import type { Effet, Evenement, Reponse } from '../schemas/index.ts';
import { avancement, prochaineLecon, type Contenu } from './contenu.ts';
import { estProduction } from './epreuves.ts';
import { reponsesActives } from './journal.ts';
import { meilleurCombo, MS_JOUR_VALIDE, msParJour, reussie } from './recompenses.ts';
import { ajouterJours, ecartJours, jourEtude } from './temps.ts';

export interface Quete {
  id: string;
  texte: string;
  valeur: number;
  total: number;
}
export interface Quetes {
  jour: Quete[];
  semaine: Quete;
}

/** Objectifs pour une séance de 10 minutes ; ils suivent la durée choisie. */
const OBJECTIFS = { grammaire: 5, faible: 4, revisions: 8, etapes: 2, production: 5, combo: 6 } as const;
const OBJECTIFS_SEMAINE = { jours: 5, grammaire: 35, production: 35 } as const;
/** Dirhams gagnés, une seule fois par quête et par période. */
export const GAINS = { jour: 10, semaine: 40 } as const;
/** Fenêtre d'observation des points faibles. */
const JOURS_OBSERVES = 14;
const REPONSES_MIN = 3;
const TAUX_FAIBLE = 0.85;

const estGrammaire = (e: Effet) => e.element.sorte !== 'mot';
const justes = (reponses: readonly Reponse[], test: (r: Reponse) => boolean) => reponses.filter((r) => reussie(r) && test(r)).length;
export const lundi = (jour: string) => ajouterJours(jour, -((new Date(jour).getUTCDay() + 6) % 7));

/** Notion ou verbe le moins réussi ces deux dernières semaines, s'il y en a un de fragile. */
function pointFaible(contenu: Contenu, reponses: readonly Reponse[]): { cle: string; nom: string } | null {
  const comptes = new Map<string, { nom: string; justes: number; total: number }>();
  for (const { element: e, resultat } of reponses.flatMap((r) => r.effets.filter(estGrammaire))) {
    const nom = e.sorte === 'notion' ? contenu.notions.get(e.id)?.titre : contenu.verbes.get(e.id)?.francais[0];
    if (!nom) continue;
    const c = comptes.get(e.id) ?? { nom: e.sorte === 'notion' ? nom : `le verbe « ${nom} »`, justes: 0, total: 0 };
    comptes.set(e.id, { ...c, justes: c.justes + Number(resultat === 'exact' || resultat === 'variante'), total: c.total + 1 });
  }
  const [pire] = [...comptes]
    .filter(([, c]) => c.total >= REPONSES_MIN && c.justes < TAUX_FAIBLE * c.total)
    .sort(([a, x], [b, y]) => x.justes / x.total - y.justes / y.total || a.localeCompare(b));
  return pire ? { cle: pire[0], nom: pire[1].nom } : null;
}

/**
 * Trois quêtes du jour et une de la semaine, recalculées depuis le journal. Elles ne dépendent que de
 * ce qui précède la journée (ou la semaine) : étudier ne les change donc jamais en cours de route.
 */
export function quetes(journal: readonly Evenement[], jour: string, contenu: Contenu): Quetes {
  const dates = new Map(journal.map((e) => [e.id, jourEtude(e.instant, e.fuseau)]));
  const date = (e: Evenement) => dates.get(e.id) ?? '';
  const actives = reponsesActives(journal);
  const duJour = actives.filter((r) => date(r) === jour);
  const facteurAvant = (limite: string) => {
    const reglages = journal.findLast((e) => e.type === 'reglages' && date(e) < limite);
    return (reglages?.type === 'reglages' ? reglages.reglages.minutes_seance : 10) / 10;
  };
  const objectif = (base: number, facteur: number) => Math.max(2, Math.round(base * facteur));
  const f = facteurAvant(jour);
  const rang = ecartJours('2026-01-05', jour);

  const faible = pointFaible(contenu, actives.filter((r) => date(r) < jour && ecartJours(date(r), jour) <= JOURS_OBSERVES));
  const grammaire: Quete = faible
    ? { id: `faible:${faible.cle}`, texte: `Renforcer : ${faible.nom}`, total: objectif(OBJECTIFS.faible, f), valeur: justes(duJour, (r) => r.effets.some((e) => e.element.id === faible.cle)) }
    : { id: 'grammaire', texte: 'Réussir en grammaire ou conjugaison', total: objectif(OBJECTIFS.grammaire, f), valeur: justes(duJour, (r) => r.effets.some(estGrammaire)) };

  const lecon = prochaineLecon(contenu, avancement(journal.filter((e) => date(e) < jour))) !== null;
  const parcours: Quete = lecon
    ? { id: 'etapes', texte: 'Avancer dans la leçon', total: OBJECTIFS.etapes, valeur: journal.filter((e) => e.type === 'etape' && date(e) === jour).length }
    : { id: 'revisions', texte: 'Réussir des exercices de vocabulaire', total: objectif(OBJECTIFS.revisions, f), valeur: justes(duJour, (r) => r.effets.some((e) => e.element.sorte === 'mot')) };

  const variable: Quete = rang % 2 === 0
    ? { id: 'production', texte: 'Écrire ou construire des phrases', total: objectif(OBJECTIFS.production, f), valeur: justes(duJour, (r) => estProduction(r.exercice)) }
    : { id: 'combo', texte: 'Enchaîner les bonnes réponses', total: objectif(OBJECTIFS.combo, f), valeur: meilleurCombo(duJour) };

  const debut = lundi(jour);
  const semaine = actives.filter((r) => date(r) >= debut && date(r) <= jour);
  const fs = facteurAvant(debut);
  const choix = ((ecartJours('2026-01-05', debut) / 7) % 3 + 3) % 3;
  const hebdo: Quete =
    choix === 0
      ? { id: 'semaine-jours', texte: 'Valider cinq journées', total: OBJECTIFS_SEMAINE.jours, valeur: [...msParJour(journal)].filter(([j, ms]) => j >= debut && j <= jour && ms >= MS_JOUR_VALIDE).length }
      : choix === 1
        ? { id: 'semaine-grammaire', texte: 'Réussir en grammaire ou conjugaison', total: objectif(OBJECTIFS_SEMAINE.grammaire, fs), valeur: justes(semaine, (r) => r.effets.some(estGrammaire)) }
        : { id: 'semaine-production', texte: 'Écrire ou construire des phrases', total: objectif(OBJECTIFS_SEMAINE.production, fs), valeur: justes(semaine, (r) => estProduction(r.exercice)) };

  const borner = (q: Quete): Quete => ({ ...q, valeur: Math.min(q.valeur, q.total) });
  return { jour: [grammaire, parcours, variable].map(borner), semaine: borner(hebdo) };
}

export type QueteReussie = Pick<Extract<Evenement, { type: 'quete' }>, 'periode' | 'date' | 'quete_id' | 'gain'>;
export const cleQuete = (q: Pick<QueteReussie, 'periode' | 'date' | 'quete_id'>) => `${q.periode}|${q.date}|${q.quete_id}`;

/**
 * Quêtes réussies pas encore notées, de la dernière journée notée à aujourd'hui.
 * La première fois, tout l'historique est repris : les quêtes d'avant les dirhams comptent aussi.
 */
export function quetesANoter(journal: readonly Evenement[], jour: string, contenu: Contenu): QueteReussie[] {
  const notees = new Set<string>();
  let depuis = '';
  for (const e of journal) {
    if (e.type !== 'quete') continue;
    notees.add(cleQuete(e));
    if (e.periode === 'jour' && e.date > depuis) depuis = e.date;
  }
  const actifs = [...msParJour(journal).keys()].filter((j) => j >= depuis && j <= jour).sort();
  const sortie: QueteReussie[] = [];
  for (const j of actifs) {
    const q = quetes(journal, j, contenu);
    const candidates = [...q.jour.map((x) => ({ x, periode: 'jour' as const, date: j })), { x: q.semaine, periode: 'semaine' as const, date: lundi(j) }];
    for (const { x, periode, date } of candidates) {
      const r = { periode, date, quete_id: x.id, gain: GAINS[periode] };
      if (x.valeur < x.total || notees.has(cleQuete(r))) continue;
      notees.add(cleQuete(r));
      sortie.push(r);
    }
  }
  return sortie;
}
