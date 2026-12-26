import { Sauvegarde, VERSION_SAUVEGARDE, type Evenement, type Reglages } from '../schemas/index.ts';
import { fusionnerJournaux, reponsesActives } from './journal.ts';
import { cleElement } from './planificateur.ts';
import { jourEtude } from './temps.ts';

export const JOURS_AVANT_RAPPEL = 7;

export const creerSauvegarde = (exporte_le: string, reglages: Reglages, journal: Evenement[]): Sauvegarde => ({
  application: 'darija',
  schema_version: VERSION_SAUVEGARDE,
  exporte_le,
  reglages,
  journal,
});

export const nomFichier = (instant: string, fuseau: string) => `sauvegarde-${jourEtude(instant, fuseau)}.json`;

export type Lecture = { ok: true; sauvegarde: Sauvegarde } | { ok: false; erreur: string };
const refus = (erreur: string): Lecture => ({ ok: false, erreur });

/** Lit un fichier choisi par l'utilisateur. Au moindre doute, rien n'est importé. */
export function lireSauvegarde(texte: string): Lecture {
  let brut: unknown;
  try {
    brut = JSON.parse(texte);
  } catch {
    return refus('Ce fichier n’est pas une sauvegarde Darija, ou il est incomplet.');
  }
  if (typeof brut !== 'object' || brut === null || Reflect.get(brut, 'application') !== 'darija') {
    return refus('Ce fichier n’est pas une sauvegarde Darija.');
  }
  const version: unknown = Reflect.get(brut, 'schema_version');
  if (typeof version === 'number' && version > VERSION_SAUVEGARDE) {
    return refus('Cette sauvegarde vient d’une version plus récente. Mets d’abord l’application à jour.');
  }
  const lu = Sauvegarde.safeParse(brut);
  if (!lu.success) return refus(`Cette sauvegarde est abîmée (${lu.error.issues[0]?.path.join('.') ?? 'structure'}).`);
  const vus = new Set<string>();
  const reponses = new Set<string>();
  for (const e of lu.data.journal) {
    if (vus.has(e.id)) return refus('Cette sauvegarde est abîmée : une entrée y figure deux fois.');
    if (e.type === 'annulation' && !reponses.has(e.reponse_id)) return refus('Cette sauvegarde est abîmée : une réponse annulée manque.');
    vus.add(e.id);
    if (e.type === 'reponse') reponses.add(e.id);
  }
  return { ok: true, sauvegarde: lu.data };
}

export interface Resume {
  reponses: number;
  elements: number;
  jours: number;
  dernier: string | null;
}

export function resumer(journal: readonly Evenement[]): Resume {
  const actives = reponsesActives(journal);
  const jours = [...new Set(actives.map((r) => jourEtude(r.instant, r.fuseau)))].sort();
  const elements = new Set(actives.flatMap((r) => r.effets.filter((e) => e.note !== null).map((e) => cleElement(e.element))));
  return { reponses: actives.length, elements: elements.size, jours: jours.length, dernier: jours.at(-1) ?? null };
}

export interface Apercu {
  exporte_le: string;
  fichier: Resume;
  local: Resume;
  /** Ce que donnerait une fusion ; null si les deux historiques se contredisent. */
  fusion: Resume | null;
}

export function apercevoir(s: Sauvegarde, local: readonly Evenement[]): Apercu {
  let fusion: Resume | null = null;
  try {
    fusion = resumer(fusionnerJournaux(local, s.journal));
  } catch {
    // Même identifiant, contenu différent : seul le remplacement reste proposé.
  }
  return { exporte_le: s.exporte_le, fichier: resumer(s.journal), local: resumer(local), fusion };
}

/** Rappel après sept jours d'étude non sauvegardés, et non sept jours de calendrier. */
export const sauvegardeConseillee = (journalDepuis: readonly Evenement[]) => resumer(journalDepuis).jours >= JOURS_AVANT_RAPPEL;
