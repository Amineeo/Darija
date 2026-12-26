import { creerFabriqueFsrs } from '../src/domaine/fsrs.ts';
import { composerFile, REGLAGES_DEFAUT, type DemandeFile } from '../src/domaine/file.ts';
import { creerReponse, type ElementSuivi, type ReponseDonnee } from '../src/domaine/journal.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import type { ElementRef, EtatCarte, Note, Resultat } from '../src/schemas/index.ts';
import type { Contexte } from '../src/donnees/contexte.ts';

export const CASA = 'Africa/Casablanca';
export const PARIS = 'Europe/Paris';
export const fabrique = creerFabriqueFsrs({ dispersion: false });
export const planificateur = fabrique(0.9);

export const mot = (n: number, variante: 'dar_fr' | 'fr_dar' = 'dar_fr'): ElementRef => ({ sorte: 'mot', id: `a1-01-mot${n}`, variante });
export const notion = (n = 1): ElementRef => ({ sorte: 'notion', id: `notion-n${n}`, variante: null });
export const conjugaison = (n = 1): ElementRef => ({ sorte: 'conjugaison', id: `a1-01-verbe${n}`, variante: 'present' });

export function donnee(element: ElementRef, resultat: Resultat = 'exact', plus: Partial<ReponseDonnee> = {}): ReponseDonnee {
  return {
    seance_id: null,
    exercice: 'trou',
    phrase_id: null,
    saisie: null,
    indice: false,
    duree_ms: 8000,
    elements: [{ element, resultat, nature_erreur: null }],
    ...plus,
  };
}

/** Carte sortie de l'apprentissage, vue pour la dernière fois le jour donné. */
export function carteRevision(plus: Partial<EtatCarte> = {}): EtatCarte {
  return {
    etat: 'revision', echeance: '2026-03-10T04:00:00.000Z', jour: '2026-03-01', stabilite: 9, difficulte: 5,
    intervalle: 9, etape: 0, repetitions: 4, oublis: 0, ...plus,
  };
}
export const suivi = (element: ElementRef, carte: EtatCarte = carteRevision()): ElementSuivi => ({ cle: cleElement(element), element, carte });

export function file(plus: Partial<DemandeFile> = {}) {
  return composerFile({
    instant: '2026-03-10T09:00:00.000Z', fuseau: 'UTC', suivis: [], aDecouvrir: [], journalDuJour: [],
    reglages: REGLAGES_DEFAUT, planificateur, secondes: 15, disponible: () => true, ...plus,
  });
}

export function noterSerie(notes: readonly Note[], depart: string, fuseau = 'UTC'): EtatCarte {
  let carte: EtatCarte | null = null;
  let instant = depart;
  for (const n of notes) {
    carte = planificateur.noter('x', carte, n, { instant, fuseau });
    instant = carte.echeance;
  }
  if (!carte) throw new Error('aucune note');
  return carte;
}

/** Contexte entièrement fixé : horloge réglable, identifiants prévisibles. */
export function contexteTest(depart = '2026-03-10T09:00:00.000Z', prefixe = 'e') {
  const etat = { instant: depart, fuseau: 'UTC', n: 0 };
  const ctx: Contexte = {
    maintenant: () => etat.instant,
    fuseau: () => etat.fuseau,
    nouvelId: () => `${prefixe}${++etat.n}`,
    fabrique,
  };
  return { ctx, etat, avancer: (minutes: number) => (etat.instant = new Date(Date.parse(etat.instant) + minutes * 60_000).toISOString()) };
}

export const reponse = (d: ReponseDonnee, id: string, instant: string, cartes = new Map<string, EtatCarte>()) =>
  creerReponse(d, (c) => cartes.get(c), { id, instant, fuseau: 'UTC', retention: 0.9, fabrique });
