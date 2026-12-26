import type { ElementRef, Evenement, NatureErreur, Reponse, TypeExercice } from '../schemas/index.ts';
import { uniteDe, type Contenu } from './contenu.ts';
import { estProduction } from './epreuves.ts';
import { JOURS_CONNU } from './etoiles.ts';
import { ERREURS, NOMS_TEMPS } from './grammaire.ts';
import { reponsesActives, type ElementSuivi } from './journal.ts';
import { cleElement } from './planificateur.ts';
import { meilleurCombo, msParJour, points, reussie, serie } from './recompenses.ts';
import { ajouterJours, jourEtude } from './temps.ts';
import { lundi } from './quetes.ts';

export const NOMS_EXERCICES: Record<TypeExercice, string> = {
  carte: 'Cartes', qcm: 'Choisir', association: 'Relier', analyse: 'Repérer', ecoute: 'Écouter', trou: 'Compléter', ordre: 'Remettre en ordre', replique: 'Répondre',
  conjugaison: 'Conjuguer', transformation: 'Transformer', saisie: 'Écrire', dictee: 'Dictée', oral: 'Voix haute',
};
export const JOURS_CHARGE = 14;
const DIFFICILES_MAX = 20;

export interface Periode {
  de: string;
  a: string;
}
/** Période de `jours` journées qui se termine à `jour` compris. */
export const periode = (jour: string, jours: number): Periode => ({ de: ajouterJours(jour, 1 - jours), a: jour });
export const dans = (p: Periode) => (e: Pick<Evenement, 'instant' | 'fuseau'>) => {
  const j = jourEtude(e.instant, e.fuseau);
  return j >= p.de && j <= p.a;
};

export interface Taux {
  cle: string;
  nom: string;
  justes: number;
  total: number;
}
export const part = ({ justes, total }: Pick<Taux, 'justes' | 'total'>) => (total === 0 ? 0 : justes / total);
export const pourcent = (t: Pick<Taux, 'justes' | 'total'>) => Math.round(part(t) * 100);

/** Première réponse à chaque question d'une séance : une reprise réussie juste après l'erreur ne dit rien de la mémoire. */
export function premieresReponses(journal: readonly Evenement[]): Reponse[] {
  const vues = new Set<string>();
  return reponsesActives(journal).filter((r) => {
    if (r.seance_id === null) return true;
    const cle = `${r.seance_id}|${r.phrase_id}|${r.exercice}`;
    return !vues.has(cle) && Boolean(vues.add(cle));
  });
}

type Vue = { element: ElementRef; juste: boolean; reponse: Reponse };
export const vues = (reponses: readonly Reponse[]): Vue[] =>
  reponses.flatMap((reponse) => reponse.effets.map(({ element, resultat }) => ({ element, juste: resultat === 'exact' || resultat === 'variante', reponse })));

function compter<T>(liste: readonly T[], classer: (x: T) => { cle: string; nom: string } | null, juste: (x: T) => boolean): Taux[] {
  const comptes = new Map<string, Taux>();
  for (const x of liste) {
    const c = classer(x);
    if (!c) continue;
    const t = comptes.get(c.cle) ?? { ...c, justes: 0, total: 0 };
    comptes.set(c.cle, { ...t, justes: t.justes + Number(juste(x)), total: t.total + 1 });
  }
  return [...comptes.values()];
}
/** Du plus fragile au plus sûr. */
export const duPlusFaible = (liste: readonly Taux[]) => [...liste].sort((a, b) => part(a) - part(b) || b.total - a.total || a.cle.localeCompare(b.cle));

const estJuste = (v: Vue) => v.juste;
export const parExercice = (reponses: readonly Reponse[]) => compter(reponses, (r) => ({ cle: r.exercice, nom: NOMS_EXERCICES[r.exercice] }), reussie);
export const parSens = (reponses: readonly Reponse[]): Taux[] => compter(reponses, (r) => (estProduction(r.exercice) ? { cle: 'produire', nom: 'Produire' } : { cle: 'comprendre', nom: 'Comprendre' }), reussie);
export const parNotion = (contenu: Contenu, v: readonly Vue[]) => compter(v, ({ element: e }) => (e.sorte === 'notion' ? { cle: e.id, nom: contenu.notions.get(e.id)?.titre ?? e.id } : null), estJuste);
export const parVerbe = (contenu: Contenu, v: readonly Vue[]) =>
  compter(v, ({ element: e }) => (e.sorte === 'conjugaison' ? { cle: cleElement(e), nom: `${contenu.verbes.get(e.id)?.francais[0] ?? e.id}, ${NOMS_TEMPS[e.variante].toLowerCase()}` } : null), estJuste);
/** Un thème est une unité : c'est ainsi que le parcours les nomme. */
export const parTheme = (contenu: Contenu, v: readonly Vue[]) =>
  compter(v, ({ element: e }) => {
    const u = e.sorte === 'mot' ? uniteDe(contenu, e.id) : undefined;
    return u ? { cle: u.id, nom: u.titre } : null;
  }, estJuste);

export interface Erreurs {
  nature: NatureErreur;
  nom: string;
  nombre: number;
}
export function erreursParNature(reponses: readonly Reponse[]): Erreurs[] {
  const n = new Map<NatureErreur, number>();
  for (const r of reponses) {
    // Une réponse est une erreur, même quand elle porte sur plusieurs éléments.
    const nature = r.effets.find((e) => e.nature_erreur !== null)?.nature_erreur;
    if (nature) n.set(nature, (n.get(nature) ?? 0) + 1);
  }
  return [...n].map(([nature, nombre]) => ({ nature, nom: ERREURS[nature].nom, nombre })).sort((a, b) => b.nombre - a.nombre);
}

/** Souvenir réel : part des révisions arrivées à échéance et réussies du premier coup. */
export function retention(journal: readonly Evenement[], p: Periode): Pick<Taux, 'justes' | 'total'> {
  const effets = reponsesActives(journal.filter(dans(p)).concat(journal.filter((e) => e.type === 'annulation'))).flatMap((r) => r.effets).filter((e) => e.note !== null && e.avant?.etat === 'revision');
  return { justes: effets.filter((e) => e.note !== 1).length, total: effets.length };
}

export interface Degres {
  a_decouvrir: number;
  apprentissage: number;
  fragiles: number;
  solides: number;
  connus: number;
}
/** Mots par degré de mémoire, d'après le sens « comprendre » : c'est le premier appris. */
export function degres(contenu: Contenu, suivis: readonly ElementSuivi[]): Degres {
  const cartes = new Map(suivis.map((s) => [s.cle, s.carte]));
  const d: Degres = { a_decouvrir: 0, apprentissage: 0, fragiles: 0, solides: 0, connus: 0 };
  for (const m of contenu.mots.values()) {
    if (m.retire) continue;
    const c = cartes.get(cleElement({ sorte: 'mot', id: m.id, variante: 'dar_fr' }));
    if (!c) d.a_decouvrir++;
    else if (c.etat === 'apprentissage') d.apprentissage++;
    else if (c.stabilite >= JOURS_CONNU) d.connus++;
    else if (c.stabilite >= 7) d.solides++;
    else d.fragiles++;
  }
  return d;
}

/** Révisions attendues par jour ; ce qui est en retard compte pour aujourd'hui. */
export function charge(suivis: readonly ElementSuivi[], jour: string, fuseau: string, disponible: (e: ElementRef) => boolean): { jour: string; nombre: number }[] {
  const jours = Array.from({ length: JOURS_CHARGE }, (_, i) => ({ jour: ajouterJours(jour, i), nombre: 0 }));
  for (const s of suivis) {
    if (!disponible(s.element)) continue;
    const du = jourEtude(s.carte.echeance, fuseau);
    const cible = du <= jour ? jours[0] : jours.find((x) => x.jour === du);
    if (cible) cible.nombre++;
  }
  return jours;
}

export interface MotDifficile {
  id: string;
  rates: number;
  total: number;
}
/** Mots les plus ratés : au moins deux erreurs, les plus fréquentes d'abord. */
export function motsDifficiles(contenu: Contenu, v: readonly Vue[], nombre = DIFFICILES_MAX): MotDifficile[] {
  return compter(v, ({ element: e }) => (e.sorte === 'mot' && contenu.mots.has(e.id) ? { cle: e.id, nom: '' } : null), estJuste)
    .map((t) => ({ id: t.cle, rates: t.total - t.justes, total: t.total }))
    .filter((m) => m.rates >= 2)
    // Une réussite ajoutée évite qu'un mot vu deux fois passe devant un mot raté dix fois.
    .sort((a, b) => b.rates / (b.total + 2) - a.rates / (a.total + 2) || b.rates - a.rates || a.id.localeCompare(b.id))
    .slice(0, nombre);
}

export function tempsParJour(journal: readonly Evenement[], p: Periode): { jour: string; ms: number }[] {
  const ms = msParJour(journal);
  const sortie = [];
  for (let j = p.de; j <= p.a; j = ajouterJours(j, 1)) sortie.push({ jour: j, ms: ms.get(j) ?? 0 });
  return sortie;
}

export interface Semaine {
  points: number;
  ms: number;
  justes: number;
  jours: number;
}
export interface Records {
  /** Du lundi à aujourd'hui, comparé aux mêmes jours de la semaine d'avant. */
  semaine: Semaine;
  precedente: Semaine;
  jour: { points: number; jour: string } | null;
  combo: number;
  serie: number;
  /** Plus grand nombre de points en une semaine complète ou en cours. */
  meilleureSemaine: number;
}

/** Compétition contre soi-même : jamais de faux joueurs. */
export function records(journal: readonly Evenement[], aujourdhui: string): Records {
  const pts = points(journal);
  const dates = new Map(journal.map((e) => [e.id, jourEtude(e.instant, e.fuseau)]));
  const parJour = new Map<string, number>();
  const parSemaine = new Map<string, number>();
  for (const [id, n] of pts) {
    const j = dates.get(id) ?? '';
    parJour.set(j, (parJour.get(j) ?? 0) + n);
    parSemaine.set(lundi(j), (parSemaine.get(lundi(j)) ?? 0) + n);
  }
  const ms = msParJour(journal);
  const actives = reponsesActives(journal);
  const resumer = (de: string, a: string): Semaine => {
    const dedans = (j: string) => j >= de && j <= a;
    const temps = [...ms].filter(([j]) => dedans(j));
    return {
      points: [...parJour].reduce((s, [j, n]) => s + (dedans(j) ? n : 0), 0),
      ms: temps.reduce((s, [, n]) => s + n, 0),
      justes: actives.filter((r) => reussie(r) && dedans(dates.get(r.id) ?? '')).length,
      jours: temps.length,
    };
  };
  const debut = lundi(aujourdhui);
  const [meilleur] = [...parJour].sort(([a, x], [b, y]) => y - x || a.localeCompare(b));
  return {
    semaine: resumer(debut, aujourdhui),
    precedente: resumer(ajouterJours(debut, -7), ajouterJours(aujourdhui, -7)),
    jour: meilleur ? { jour: meilleur[0], points: meilleur[1] } : null,
    combo: meilleurCombo(actives),
    serie: serie(journal, aujourdhui).record,
    meilleureSemaine: Math.max(0, ...parSemaine.values()),
  };
}
