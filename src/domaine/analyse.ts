import type { Evenement, Progression, Reponse } from '../schemas/index.ts';
import { disponible, type Contenu } from './contenu.ts';
import { reponsesActives } from './journal.ts';
import { priorites, type Priorite } from './mois.ts';
import { msParJour, reussie } from './recompenses.ts';
import * as stats from './statistiques.ts';
import { ecartJours, jourEtude } from './temps.ts';
import { comparerReponse } from './comparer.ts';

export const JOURS_FIABLES = 7;
export const REPONSES_FIABLES = 200;
const LISTE_MAX = 10;
/** Un mot presque toujours raté est peut-être mal traduit : il se vérifie avant de s'apprendre. */
const SUSPECT = { essais: 5, taux: 0.25 } as const;

export interface Confusion {
  attendu: string;
  saisi: string;
  /** Ce que veut dire ce qui a été écrit, quand c'est un mot du contenu. */
  sens: string | null;
  nombre: number;
}
export interface Analyse {
  jour: string;
  fragile: boolean;
  jours: number;
  /** Journées d'étude possibles depuis la première réponse de l'export. */
  etendue: number;
  minutes: number;
  reponses: number;
  plusLongueAbsence: number;
  retention: { jours: number; taux: Pick<stats.Taux, 'justes' | 'total'> }[];
  visee: number;
  mots: (stats.MotDifficile & { latin: string; francais: string })[];
  notions: stats.Taux[];
  verbes: stats.Taux[];
  exercices: stats.Taux[];
  sens: stats.Taux[];
  erreurs: stats.Erreurs[];
  confusions: Confusion[];
  suspects: { id: string; texte: string; raison: string }[];
  priorites: Priorite[];
}

function confusions(contenu: Contenu, reponses: readonly Reponse[]): Confusion[] {
  const n = new Map<string, Confusion>();
  for (const r of reponses) {
    if (reussie(r) || !r.saisie) continue;
    const e = r.effets[0]?.element;
    const attendu = e?.sorte === 'mot' ? contenu.mots.get(e.id)?.latin : e?.sorte === 'conjugaison' ? contenu.verbes.get(e.id)?.latin : undefined;
    if (!attendu) continue;
    const saisi = r.saisie.trim().toLowerCase();
    const cle = `${attendu}|${saisi}`;
    const autre = n.has(cle) ? undefined : [...contenu.mots.values()].find((m) => ['exact', 'variante'].includes(comparerReponse(saisi, [m]).resultat));
    const c = n.get(cle) ?? { attendu, saisi, sens: autre?.francais.join(', ') ?? null, nombre: 0 };
    n.set(cle, { ...c, nombre: c.nombre + 1 });
  }
  return [...n.values()].filter((c) => c.nombre >= 2).sort((a, b) => b.nombre - a.nombre || a.attendu.localeCompare(b.attendu)).slice(0, LISTE_MAX);
}

function suspects(contenu: Contenu, journal: readonly Evenement[], v: ReturnType<typeof stats.vues>): Analyse['suspects'] {
  const nom = (id: string) => {
    const m = contenu.mots.get(id) ?? contenu.verbes.get(id);
    return m ? `${m.latin}, « ${m.francais.join(', ')} »` : (contenu.phrases.get(id)?.latin ?? id);
  };
  const reponses = new Map(journal.flatMap((e) => (e.type === 'reponse' ? [[e.id, e] as const] : [])));
  return journal
    .flatMap((e): Analyse['suspects'] => {
      if (e.type === 'erreur_contenu') return [{ id: e.contenu_id, texte: nom(e.contenu_id), raison: `erreur signalée (${e.motif})${e.note ? ` : ${e.note}` : ''}` }];
      const r = e.type === 'signalement' ? reponses.get(e.reponse_id) : undefined;
      return r ? [{ id: r.phrase_id ?? '', texte: nom(r.phrase_id ?? ''), raison: `réponse contestée : ${r.saisie ?? 'choix'}` }] : [];
    })
    .concat(stats.motsDifficiles(contenu, v, Infinity).filter((m) => m.total >= SUSPECT.essais && m.total - m.rates <= SUSPECT.taux * m.total).map((m) => ({ id: m.id, texte: nom(m.id), raison: `raté ${m.rates} fois sur ${m.total}` })));
}

/** Tous les chiffres de `npm run bilan`, tirés de l'export et du contenu. */
export function analyser(contenu: Contenu, p: Progression): Analyse {
  const jour = jourEtude(p.exporte_le, p.fuseau);
  const { journal } = p;
  const reponses = stats.premieresReponses(journal);
  // Un mot retiré du contenu depuis n'a plus à être travaillé.
  const v = stats.vues(reponses).filter((x) => disponible(contenu, x.element));
  const ms = msParJour(journal);
  const jours = [...ms.keys()].sort();
  const faibles = (t: readonly stats.Taux[]) => stats.duPlusFaible(t.filter((x) => x.total >= 5)).slice(0, LISTE_MAX);
  const toutes = reponsesActives(journal).length;
  return {
    jour,
    fragile: jours.length < JOURS_FIABLES || toutes < REPONSES_FIABLES,
    jours: jours.length,
    etendue: jours[0] ? ecartJours(jours[0], jour) + 1 : 0,
    minutes: Math.round([...ms.values()].reduce((s, n) => s + n, 0) / 60_000),
    reponses: toutes,
    plusLongueAbsence: Math.max(0, ...[...jours.slice(1), jour].map((j, i) => ecartJours(jours[i] ?? j, j) - (i === jours.length - 1 ? 0 : 1))),
    retention: [7, 30, 60].map((n) => ({ jours: n, taux: stats.retention(journal, stats.periode(jour, n)) })),
    visee: p.reglages.retention,
    mots: stats.motsDifficiles(contenu, v, LISTE_MAX).map((m) => ({ ...m, latin: contenu.mots.get(m.id)?.latin ?? m.id, francais: contenu.mots.get(m.id)?.francais.join(', ') ?? '' })),
    notions: faibles(stats.parNotion(contenu, v)),
    verbes: faibles(stats.parVerbe(contenu, v)),
    exercices: faibles(stats.parExercice(reponses)),
    sens: stats.parSens(reponses),
    erreurs: stats.erreursParNature(reponses),
    confusions: confusions(contenu, reponses),
    suspects: suspects(contenu, journal, v),
    priorites: priorites(contenu, journal, stats.periode(jour, 30), p.reglages),
  };
}
