import type { Effet, ElementRef, Evenement, Reglages } from '../schemas/index.ts';
import { estIntroductible, reponsesActives, type ElementSuivi } from './journal.ts';
import { cleElement, estAnticipable, estDue, type Moment, type Planificateur } from './planificateur.ts';
import { jourEtude } from './temps.ts';

export const REGLAGES_DEFAUT: Reglages = {
  retention: 0.9,
  nouveaux_par_jour: 7,
  minutes_par_jour: 30,
  minutes_seance: 10,
  silencieux: true,
  ecriture: 'les_deux',
  vue: 'essentiel',
  taille: 'normale',
  animations_reduites: false,
};

/** Le reste du temps quotidien appartient à la leçon guidée. */
export const PART_REVISIONS = 2 / 3;
/** Un élément nouveau revient deux ou trois fois le jour même. */
export const COUT_NOUVEAU = 3;
/** Première rencontre dans la leçon : environ 7 minutes pour 6 éléments. */
export const SECONDES_DECOUVERTE = 70;
/** Les mots suivent le quota réglable, dans chaque sens ; grammaire et conjugaison, le rythme des unités. */
const NOUVEAUX_MAX = { notion: 1, conjugaison: 2 } as const;

const SECONDES_DEFAUT = 15;
const SECONDES_CORRECTION = 4;
const REPONSES_MIN = 50;

/** Durée d'une révision, correction comprise, d'après les réponses récentes. */
export function secondesParRevision(recentes: readonly Evenement[]): number {
  const reponses = reponsesActives(recentes);
  if (reponses.length < REPONSES_MIN) return SECONDES_DEFAUT;
  const moyenne = reponses.reduce((s, r) => s + r.duree_ms, 0) / reponses.length / 1000;
  return Math.min(40, Math.max(8, moyenne + SECONDES_CORRECTION));
}

export interface DemandeFile extends Moment {
  suivis: readonly ElementSuivi[];
  /** Éléments pas encore commencés, dans l'ordre du parcours. */
  aDecouvrir: readonly ElementRef[];
  /** Entrées du journal de la journée d'étude en cours. */
  journalDuJour: readonly Evenement[];
  reglages: Reglages;
  planificateur: Planificateur;
  secondes: number;
  /** Faux pour un élément retiré du contenu : il est ignoré, jamais effacé. */
  disponible: (e: ElementRef) => boolean;
  /** Clés des cartes demandées par l'utilisateur : elles passent devant les autres. */
  demandes?: ReadonlySet<string>;
}

export interface Suspension {
  raison: 'retard' | 'temps_du_jour';
  dues: number;
  /** Nombre de jours estimé pour absorber les révisions dues. */
  jours: number;
}

export interface FileDuJour {
  apprentissage: ElementSuivi[];
  revisions: ElementSuivi[];
  nouveaux: ElementRef[];
  /** Révisions dues remises aux jours suivants, faute de temps aujourd'hui. */
  reportees: number;
  /** Renseigné quand des mots nouveaux attendent mais que le temps manque. */
  suspension: Suspension | null;
}

export function composerFile(d: DemandeFile): FileDuJour {
  const jour = jourEtude(d.instant, d.fuseau);
  const effets = reponsesActives(d.journalDuJour).flatMap((r) => r.effets);
  const cartes = new Map(d.suivis.map((s) => [s.cle, s.carte]));

  // Les deux sens d'un même mot ne se rencontrent pas le même jour : l'un donnerait l'autre.
  const sensDuJour = new Map<string, string>();
  const reserver = (e: ElementRef): boolean => {
    if (e.sorte !== 'mot') return true;
    const pris = sensDuJour.get(e.id);
    if (pris === undefined) sensDuJour.set(e.id, e.variante);
    return pris === undefined || pris === e.variante;
  };
  for (const { element } of effets) reserver(element);

  const actifs = d.suivis.filter((s) => d.disponible(s.element));
  const enCours = actifs.filter((s) => s.carte.etat !== 'revision');
  const apprentissage = enCours
    .filter((s) => estDue(s.carte, d))
    .sort((a, b) => a.carte.echeance.localeCompare(b.carte.echeance) || a.cle.localeCompare(b.cle));
  for (const s of enCours) reserver(s.element);

  const demandee = (cle: string) => d.demandes?.has(cle) === true;
  const dues = actifs
    .filter((s) => s.carte.etat === 'revision' && (estDue(s.carte, d) || (demandee(s.cle) && estAnticipable(s.carte, d))))
    .map((s) => ({ s, rappel: d.planificateur.rappel(s.carte, jour) }))
    .sort((a, b) => Number(demandee(b.s.cle)) - Number(demandee(a.s.cle)) || a.rappel - b.rappel || a.s.cle.localeCompare(b.s.cle))
    .filter(({ s }) => reserver(s.element))
    .map(({ s }) => s);

  const parJour = Math.floor((d.reglages.minutes_par_jour * 60 * PART_REVISIONS) / d.secondes);
  // Le premier essai de production est une révision : le mot a déjà été enseigné.
  const estDecouverte = (e: Effet) => e.note !== null && e.avant === null && e.element.variante !== 'fr_dar';
  const faites = effets.filter((e) => e.note !== null && !estDecouverte(e)).length;
  const place = Math.max(0, parJour - faites - enCours.length);
  const revisions = dues.slice(0, place);

  const decouverts = effets.filter((e) => e.note !== null && e.avant === null).map((e) => e.element);
  const compter = (test: (e: ElementRef) => boolean) => decouverts.filter(test).length;
  const reste = {
    mot: d.reglages.nouveaux_par_jour - compter((e) => e.variante === 'dar_fr'),
    produire: d.reglages.nouveaux_par_jour - compter((e) => e.variante === 'fr_dar'),
    notion: NOUVEAUX_MAX.notion - compter((e) => e.sorte === 'notion'),
    conjugaison: NOUVEAUX_MAX.conjugaison - compter((e) => e.sorte === 'conjugaison'),
  };
  let libre = place - dues.length;
  const lecon = d.reglages.minutes_par_jour * 60 * (1 - PART_REVISIONS);
  // Au moins une découverte par jour, même avec un temps très court.
  let decouvertes = Math.max(1, Math.floor(lecon / SECONDES_DECOUVERTE)) - effets.filter(estDecouverte).length;
  let motsRefuses = 0;
  let motsAdmis = 0;
  const nouveaux: ElementRef[] = [];
  // Produire un mot déjà compris passe avant d'en découvrir un autre.
  const aProduire = actifs.flatMap(({ element: e }): ElementRef[] => (e.sorte === 'mot' && e.variante === 'dar_fr' ? [{ ...e, variante: 'fr_dar' }] : []));
  for (const e of [...aProduire, ...d.aDecouvrir]) {
    if (cartes.has(cleElement(e)) || !d.disponible(e) || !estIntroductible(e, (cle) => cartes.get(cle))) continue;
    const compteur = e.variante === 'fr_dar' ? 'produire' : e.sorte;
    if (reste[compteur] <= 0) continue;
    if (libre < COUT_NOUVEAU || (compteur !== 'produire' && decouvertes <= 0)) {
      if (compteur === 'mot') motsRefuses++;
      continue;
    }
    if (!reserver(e)) continue;
    reste[compteur]--;
    if (compteur !== 'produire') decouvertes--;
    if (compteur === 'mot') motsAdmis++;
    libre -= COUT_NOUVEAU;
    nouveaux.push(e);
  }

  const enRetard = dues.length > place;
  return {
    apprentissage,
    revisions,
    nouveaux,
    reportees: dues.length - revisions.length,
    suspension:
      motsRefuses > 0 && motsAdmis === 0
        ? { raison: enRetard ? 'retard' : 'temps_du_jour', dues: dues.length, jours: Math.max(1, Math.ceil(dues.length / Math.max(1, parJour))) }
        : null,
  };
}

export function expliquerSuspension({ raison, dues, jours }: Suspension): string {
  if (raison === 'temps_du_jour') return 'Le temps prévu pour aujourd’hui est rempli. Les nouveaux mots reviendront dès qu’il y aura de la place.';
  const duree = jours > 1 ? `Elles sont réparties sur environ ${jours} jours` : 'Elles passent d’abord';
  return `${dues} révisions t’attendent. ${duree}, et les nouveaux mots reprendront ensuite.`;
}
