import type { Demande, Effet, ElementRef, EtatCarte, Evenement, Note, Reponse, Resultat } from '../schemas/index.ts';
import { DUREE_MAX_MS, TEMPS } from '../schemas/index.ts';
import { cleElement, estAnticipable, estDue, type FabriquePlanificateur, type Moment } from './planificateur.ts';

export interface ElementSuivi {
  cle: string;
  element: ElementRef;
  carte: EtatCarte;
}

/** Ce qu'un exercice transmet, avant tout calcul de planification. */
export interface ReponseDonnee extends Pick<Reponse, 'seance_id' | 'exercice' | 'phrase_id' | 'saisie' | 'indice' | 'duree_ms'> {
  elements: (Pick<Effet, 'element' | 'resultat' | 'nature_erreur'> & {
    /** Mode cartes seulement : le bouton choisi. */
    note?: Note;
  })[];
}

export function noteDeduite(resultat: Resultat, indice: boolean): Note {
  if (resultat === 'faux' || resultat === 'presque') return 1;
  return indice ? 2 : 3;
}

/** Produire (`fr_dar`) ne commence qu'une fois le mot compris, c'est-à-dire sorti de l'apprentissage. */
export function estIntroductible(element: ElementRef, lire: (cle: string) => EtatCarte | undefined): boolean {
  if (element.sorte !== 'mot' || element.variante === 'dar_fr') return true;
  const comprendre = lire(cleElement({ ...element, variante: 'dar_fr' }));
  return comprendre !== undefined && comprendre.etat !== 'apprentissage';
}

/** Transforme une réponse en entrée de journal. Un élément non dû est noté sans être replanifié. */
export function creerReponse(
  donnee: ReponseDonnee,
  lire: (cle: string) => EtatCarte | undefined,
  { id, retention, fabrique, demandes, ...moment }: Moment & { id: string; retention: number; fabrique: FabriquePlanificateur; demandes?: ReadonlySet<string> },
): Reponse {
  const { elements, duree_ms, ...reste } = donnee;
  if (new Set(elements.map((e) => cleElement(e.element))).size !== elements.length) {
    throw new Error('Un élément figure deux fois dans la même réponse');
  }
  const effets = elements.map(({ element, resultat, nature_erreur, note: choisie }): Effet => {
    const cle = cleElement(element);
    const avant = lire(cle) ?? null;
    const compte = avant ? estDue(avant, moment) || (demandes?.has(cle) === true && estAnticipable(avant, moment)) : estIntroductible(element, lire);
    const note = compte ? (choisie ?? noteDeduite(resultat, donnee.indice)) : null;
    const apres = note === null ? avant : fabrique(retention).noter(cle, avant, note, moment);
    return { element, resultat, nature_erreur, note, avant, apres };
  });
  return {
    ...reste,
    type: 'reponse',
    id,
    instant: moment.instant,
    fuseau: moment.fuseau,
    duree_ms: Math.min(DUREE_MAX_MS, Math.max(0, Math.round(duree_ms))),
    retention,
    effets,
  };
}

/** Réponses qui comptent, c'est-à-dire sans celles qui ont été annulées. */
export function reponsesActives(journal: readonly Evenement[]): Reponse[] {
  const annulees = new Set(journal.flatMap((e) => (e.type === 'annulation' ? [e.reponse_id] : [])));
  return journal.filter((e): e is Reponse => e.type === 'reponse' && !annulees.has(e.id));
}

/** Cartes visées par une demande : les deux sens d'un mot, ou tous les temps d'un verbe. */
export const clesDemande = ({ sorte, element_id: id }: Pick<Demande, 'sorte' | 'element_id'>): string[] =>
  sorte === 'mot'
    ? (['dar_fr', 'fr_dar'] as const).map((variante) => cleElement({ sorte: 'mot', id, variante }))
    : TEMPS.map((variante) => cleElement({ sorte: 'conjugaison', id, variante }));

/** Cartes que l'utilisateur a demandé à revoir bientôt, et qu'aucune réponse comptée n'a revues depuis. */
export function demandesEnAttente(journal: readonly Evenement[]): Set<string> {
  const attente = new Set<string>();
  if (!journal.some((e) => e.type === 'demande')) return attente;
  const actives = new Set(reponsesActives(journal).map((r) => r.id));
  for (const e of journal) {
    if (e.type === 'demande') for (const cle of clesDemande(e)) attente.add(cle);
    if (e.type === 'reponse' && actives.has(e.id)) for (const x of e.effets) if (x.note !== null) attente.delete(cleElement(x.element));
  }
  return attente;
}

/** Comparaison par valeur, insensible à l'ordre des champs. */
export function memeValeur(a: unknown, b: unknown): boolean {
  if (Object.is(a, b)) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null) return false;
  const cles = Object.keys(a);
  return cles.length === Object.keys(b).length && cles.every((c) => Object.hasOwn(b, c) && memeValeur(Reflect.get(a, c), Reflect.get(b, c)));
}

/**
 * Reconstitue les cartes depuis le journal. Tant que l'historique s'enchaîne, l'état enregistré
 * est repris tel quel : une nouvelle version de l'algorithme ne déplace donc aucune carte.
 * Il n'est recalculé que là où deux historiques ont été fusionnés, ou partout avec `toutRecalculer`.
 */
export function rejouer(journal: readonly Evenement[], fabrique: FabriquePlanificateur, toutRecalculer = false): Map<string, ElementSuivi> {
  const suivis = new Map<string, ElementSuivi>();
  for (const r of reponsesActives(journal)) {
    for (const { element, note, avant, apres } of r.effets) {
      if (note === null) continue;
      const cle = cleElement(element);
      const courante = suivis.get(cle)?.carte ?? null;
      const carte = !toutRecalculer && apres && memeValeur(courante, avant) ? apres : fabrique(r.retention).noter(cle, courante, note, r);
      suivis.set(cle, { cle, element, carte });
    }
  }
  return suivis;
}

/** Réunit deux journaux par date, sans doublon et sans changer l'ordre interne de chacun. */
export function fusionnerJournaux(local: readonly Evenement[], autre: readonly Evenement[]): Evenement[] {
  const connus = new Map(local.map((e) => [e.id, e]));
  const ajouts = autre.filter((e) => {
    const connu = connus.get(e.id);
    if (connu && !memeValeur(connu, e)) throw new Error(`L'entrée ${e.id} diffère entre les deux journaux`);
    return !connu;
  });
  const sortie: Evenement[] = [];
  let i = 0;
  for (const e of local) {
    for (let a = ajouts[i]; a && a.instant < e.instant; a = ajouts[++i]) sortie.push(a);
    sortie.push(e);
  }
  return [...sortie, ...ajouts.slice(i)];
}
