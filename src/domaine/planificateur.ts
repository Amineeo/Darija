import type { ElementRef, EtatCarte, Note } from '../schemas/index.ts';
import { jourEtude } from './temps.ts';

export interface Moment {
  instant: string;
  fuseau: string;
}

/** Seule porte vers l'algorithme d'espacement : le remplacer ne touche rien d'autre. */
export interface Planificateur {
  /** `carte` null : premier contact avec l'élément. */
  noter(cle: string, carte: EtatCarte | null, note: Note, moment: Moment): EtatCarte;
  /** Probabilité de se souvenir pendant une journée donnée, de 0 à 1. */
  rappel(carte: EtatCarte, jour: string): number;
}
export type FabriquePlanificateur = (retention: number) => Planificateur;

export const NOTES = [1, 2, 3, 4] as const satisfies readonly Note[];
export const NOMS_NOTES: Record<Note, string> = { 1: 'À revoir', 2: 'Difficile', 3: 'Bien', 4: 'Facile' };

export const cleElement = (e: ElementRef) => `${e.sorte}:${e.id}:${e.variante ?? ''}`;

/** Une carte sortie de l'apprentissage ne se révise qu'une fois par journée d'étude. */
export function estDue(carte: EtatCarte, { instant, fuseau }: Moment): boolean {
  if (carte.echeance > instant) return false;
  return carte.etat !== 'revision' || carte.jour < jourEtude(instant, fuseau);
}

/** Demandée par l'utilisateur : elle peut revenir avant son échéance, mais jamais deux fois le même jour. */
export const estAnticipable = (carte: EtatCarte, { instant, fuseau }: Moment) => carte.etat === 'revision' && carte.jour < jourEtude(instant, fuseau);

export function apercu(p: Planificateur, cle: string, carte: EtatCarte | null, moment: Moment): Record<Note, EtatCarte> {
  const noter = (note: Note) => p.noter(cle, carte, note, moment);
  return { 1: noter(1), 2: noter(2), 3: noter(3), 4: noter(4) };
}

/** Délai affiché sous un bouton : « 10 min », « 4 j », « 3 mois ». */
export function libelleDelai(carte: EtatCarte, instant: string): string {
  const jours = carte.intervalle;
  if (jours === 0) return `${Math.max(1, Math.round((Date.parse(carte.echeance) - Date.parse(instant)) / 60_000))} min`;
  if (jours < 31) return `${jours} j`;
  return jours < 360 ? `${Math.round(jours / 30.4)} mois` : '1 an';
}
