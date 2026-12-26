import type { Evenement, Reponse, TypeExercice } from '../schemas/index.ts';
import { estReussi } from './contenu.ts';
import { reponsesActives } from './journal.ts';
import { cleElement } from './planificateur.ts';
import { ajouterJours, jourEtude } from './temps.ts';

/** Barème unique. Produire rapporte plus que reconnaître, et ce qui était dû plus que ce qui est déjà acquis. */
export const BAREME = {
  exercice: {
    carte: 4, qcm: 5, association: 5, analyse: 5, ecoute: 6, trou: 7, ordre: 8, replique: 8, conjugaison: 12, transformation: 12, saisie: 12, dictee: 12, oral: 12,
  } satisfies Record<TypeExercice, number>,
  /** Élément non dû : on répète un acquis. */
  part_acquis: 0.25,
  part_indice: 0.5,
  /** Réussir une question ratée plus tôt dans la même séance. */
  erreur_corrigee: 5,
  etape: 5,
  lecon: 30,
  /** Une étape déjà faite rapporte peu. */
  etape_refaite: 1,
  bilan: 50,
  defi: 30,
  defi_refait: 5,
  lecture: 15,
  lecture_refaite: 2,
  oral_refait: 2,
} as const;
/** Activité utile qui valide une journée. */
export const MS_JOUR_VALIDE = 3 * 60_000;
export const GELS_PAR_MOIS = 2;

export const reussie = (r: Reponse) => r.effets.every((e) => e.resultat === 'exact' || e.resultat === 'variante');
const cleExercice = (r: Reponse) => `${r.seance_id}|${r.phrase_id}|${r.exercice}`;

/** Points de chaque entrée du journal, recalculés à la demande : rien n'est stocké. */
export function points(journal: readonly Evenement[]): Map<string, number> {
  const actives = new Set(reponsesActives(journal).map((r) => r.id));
  const ratees = new Set<string>();
  const sortie = new Map<string, number>();
  const acquis = new Set<string>();
  const premiere = (cle: string) => !acquis.has(cle) && Boolean(acquis.add(cle));
  for (const e of journal) {
    if (e.type === 'etape') sortie.set(e.id, (premiere(`${e.lecon_id}:${e.etape}`) ? BAREME.etape : BAREME.etape_refaite) + (e.fin && premiere(e.lecon_id) ? BAREME.lecon : 0));
    if (e.type === 'test' && estReussi(e) && premiere(e.unite_id)) sortie.set(e.id, BAREME.bilan);
    if (e.type === 'situation' && e.reussie) sortie.set(e.id, premiere(e.situation_id) ? BAREME.defi : BAREME.defi_refait);
    if (e.type === 'lecture') sortie.set(e.id, premiere(e.lecture_id) ? BAREME.lecture : BAREME.lecture_refaite);
    // Répéter compte autant que réussir : l'utilisateur est son propre juge.
    if (e.type === 'oral') sortie.set(e.id, premiere(e.phrase_id) ? BAREME.exercice.oral : BAREME.oral_refait);
    if (e.type !== 'reponse' || !actives.has(e.id)) continue;
    if (!reussie(e)) {
      ratees.add(cleExercice(e));
      continue;
    }
    const corrigee = e.seance_id !== null && ratees.delete(cleExercice(e));
    const du = e.effets.some((x) => x.note !== null);
    const part = (du || corrigee ? 1 : BAREME.part_acquis) * (e.indice ? BAREME.part_indice : 1);
    sortie.set(e.id, Math.max(1, Math.round(BAREME.exercice[e.exercice] * part)) + (corrigee ? BAREME.erreur_corrigee : 0));
  }
  return sortie;
}
export const total = (p: ReadonlyMap<string, number>) => [...p.values()].reduce((a, b) => a + b, 0);

/** Activité utile par journée d'étude. */
export function msParJour(journal: readonly Evenement[]): Map<string, number> {
  const parJour = new Map<string, number>();
  const actives = new Set(reponsesActives(journal).map((r) => r.id));
  for (const e of journal) {
    if (e.type !== 'etape' && e.type !== 'situation' && e.type !== 'lecture' && e.type !== 'oral' && e.type !== 'positionnement' && !(e.type === 'reponse' && actives.has(e.id))) continue;
    const jour = jourEtude(e.instant, e.fuseau);
    parJour.set(jour, (parJour.get(jour) ?? 0) + e.duree_ms);
  }
  return parJour;
}

/** Plus longue suite de bonnes réponses. */
export function meilleurCombo(reponses: readonly Reponse[]): number {
  let suite = 0;
  let record = 0;
  for (const r of reponses) record = Math.max(record, (suite = reussie(r) ? suite + 1 : 0));
  return record;
}

export interface Serie {
  jours: number;
  /** Aujourd'hui compte déjà. */
  validee: boolean;
  /** Minutes d'activité utile aujourd'hui. */
  ms_du_jour: number;
  record: number;
  gels_restants: number;
}

/**
 * Série de jours, recalculée depuis le journal. Les jours de gel s'appliquent seuls, au plus deux par mois
 * civil, et seulement s'ils suffisent à combler l'absence : aucun n'est dépensé pour rien.
 */
export function serie(journal: readonly Evenement[], aujourdhui: string): Serie {
  const parJour = msParJour(journal);
  const valides = [...parJour].filter(([, ms]) => ms >= MS_JOUR_VALIDE).map(([jour]) => jour).filter((j) => j <= aujourdhui).sort();
  const gels = new Map<string, number>();
  const combler = (de: string, a: string): boolean => {
    const essai = new Map(gels);
    for (let j = ajouterJours(de, 1); j < a; j = ajouterJours(j, 1)) {
      const mois = j.slice(0, 7);
      const n = (essai.get(mois) ?? 0) + 1;
      if (n > GELS_PAR_MOIS) return false;
      essai.set(mois, n);
    }
    for (const [m, n] of essai) gels.set(m, n);
    return true;
  };
  let jours = 0;
  let record = 0;
  let precedent: string | null = null;
  for (const jour of valides) {
    jours = precedent !== null && combler(precedent, jour) ? jours + 1 : 1;
    record = Math.max(record, jours);
    precedent = jour;
  }
  const validee = precedent === aujourdhui;
  // Aujourd'hui n'est pas fini : il ne casse jamais la série.
  if (!validee && precedent !== null && !combler(precedent, aujourdhui)) jours = 0;
  return { jours, validee, ms_du_jour: parJour.get(aujourdhui) ?? 0, record, gels_restants: GELS_PAR_MOIS - (gels.get(aujourdhui.slice(0, 7)) ?? 0) };
}

export interface BilanSeance {
  points: number;
  ms: number;
  justes: number;
  reponses: number;
  /** Éléments réussis au moins une fois, sans compter les deux sens d'un mot. */
  mots: number;
  notions: number;
  verbes: number;
  corrigees: number;
  combo: number;
  /** Phrases dites à voix haute. */
  oraux: number;
  lecons: string[];
}

export function bilanSeance(journal: readonly Evenement[], seance_id: string): BilanSeance {
  const siens = journal.filter((e) => ('seance_id' in e && e.seance_id === seance_id) || e.type === 'annulation');
  const reponses = reponsesActives(siens).filter((r) => r.seance_id === seance_id);
  const etapes = siens.flatMap((e) => (e.type === 'etape' ? [e] : []));
  const oraux = siens.flatMap((e) => (e.type === 'oral' ? [e] : []));
  const reussis = new Map(reponses.flatMap((r) => r.effets).filter((e) => e.resultat === 'exact' || e.resultat === 'variante').map((e) => [`${e.element.sorte}:${e.element.id}`, e.element]));
  const compter = (sorte: string) => [...reussis.values()].filter((e) => e.sorte === sorte).length;
  const ratees = new Set(reponses.filter((r) => !reussie(r)).map(cleExercice));
  return {
    points: total(points(siens)),
    ms: [...reponses, ...etapes, ...oraux].reduce((s, e) => s + e.duree_ms, 0),
    justes: reponses.filter(reussie).length,
    reponses: reponses.length,
    mots: compter('mot'),
    notions: compter('notion'),
    verbes: compter('conjugaison'),
    corrigees: new Set(reponses.filter((r) => reussie(r) && ratees.has(cleExercice(r))).map(cleExercice)).size,
    combo: meilleurCombo(reponses),
    oraux: new Set(oraux.map((o) => o.phrase_id)).size,
    lecons: etapes.filter((e) => e.fin).map((e) => e.lecon_id),
  };
}

/** Éléments distincts travaillés un jour donné : sert au quota affiché. */
export const motsDecouverts = (journalDuJour: readonly Evenement[]) =>
  new Set(reponsesActives(journalDuJour).flatMap((r) => r.effets).filter((e) => e.note !== null && e.avant === null && e.element.variante === 'dar_fr').map((e) => cleElement(e.element))).size;
