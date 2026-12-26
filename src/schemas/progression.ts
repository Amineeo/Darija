import { z } from 'zod';
import { IdContenu, IdNotion } from './communs.ts';
import { NatureErreur, Temps } from './lexique.ts';

/** Instant UTC à la milliseconde : l'ordre alphabétique est l'ordre du temps. */
export const Instant = z.iso.datetime({ precision: 3 });
export const Jour = z.iso.date();

const fuseauConnu = (fuseau: string) => {
  try {
    new Intl.DateTimeFormat('fr', { timeZone: fuseau });
    return true;
  } catch {
    return false;
  }
};
export const Fuseau = z.string().min(1).refine(fuseauConnu, 'fuseau horaire inconnu');

export const Sens = z.enum(['dar_fr', 'fr_dar']);

/** Ce que le planificateur suit. La variante est le sens d'un mot ou le temps d'un verbe. */
export const ElementRef = z.discriminatedUnion('sorte', [
  z.object({ sorte: z.literal('mot'), id: IdContenu, variante: Sens }).strict(),
  z.object({ sorte: z.literal('notion'), id: IdNotion, variante: z.null() }).strict(),
  z.object({ sorte: z.literal('conjugaison'), id: IdContenu, variante: Temps }).strict(),
]);

export const EtatCarte = z
  .object({
    etat: z.enum(['apprentissage', 'revision', 'reapprentissage']),
    echeance: Instant,
    /** Dernière journée d'étude où la planification a changé. */
    jour: Jour,
    stabilite: z.number().positive(),
    difficulte: z.number().min(1).max(10),
    /** En jours ; 0 pendant l'apprentissage. */
    intervalle: z.int().min(0),
    etape: z.int().min(0),
    repetitions: z.int().positive(),
    oublis: z.int().min(0),
  })
  .strict();

export const Resultat = z.enum(['exact', 'variante', 'presque', 'faux']);
/** 1 À revoir, 2 Difficile, 3 Bien, 4 Facile. */
export const Note = z.union([z.literal(1), z.literal(2), z.literal(3), z.literal(4)]);

/** `carte` : carte à retourner, seul exercice où l'utilisateur se note lui-même. */
export const TypeExercice = z.enum([
  'carte', 'qcm', 'saisie', 'association', 'ordre', 'trou', 'conjugaison', 'transformation', 'analyse', 'dictee', 'ecoute', 'replique', 'oral',
]);

export const Effet = z
  .object({
    element: ElementRef,
    resultat: Resultat,
    nature_erreur: NatureErreur.nullable(),
    /** null : l'élément n'était pas dû, sa planification n'a pas bougé. */
    note: Note.nullable(),
    avant: EtatCarte.nullable(),
    apres: EtatCarte.nullable(),
  })
  .strict();

export const DUREE_MAX_MS = 60_000;
export const Reglages = z
  .object({
    retention: z.number().min(0.8).max(0.95),
    nouveaux_par_jour: z.int().min(0).max(30),
    minutes_par_jour: z.int().min(3).max(120),
    /** Durée proposée pour la prochaine séance. */
    minutes_seance: z.union([z.literal(3), z.literal(5), z.literal(10), z.literal(15)]),
    /** Ni exercice sonore, ni son d'interface. */
    silencieux: z.boolean(),
    ecriture: z.enum(['les_deux', 'arabe', 'latin']),
    vue: z.enum(['essentiel', 'analyse', 'aucune']),
    taille: z.enum(['normale', 'grande', 'tres_grande']),
    animations_reduites: z.boolean(),
  })
  .strict();

/** Une étape de leçon peut demander de lire un dialogue entier. */
export const DUREE_ETAPE_MAX_MS = 180_000;

const base = { id: z.string().min(1), instant: Instant, fuseau: Fuseau };

/** Journal : on ajoute, on ne réécrit jamais. Un exercice peut porter sur plusieurs éléments. */
export const Evenement = z.discriminatedUnion('type', [
  z
    .object({
      ...base,
      type: z.literal('reponse'),
      seance_id: z.string().min(1).nullable(),
      exercice: TypeExercice,
      phrase_id: IdContenu.nullable(),
      saisie: z.string().nullable(),
      indice: z.boolean(),
      duree_ms: z.int().min(0).max(DUREE_MAX_MS),
      /** Rétention cible en vigueur, nécessaire pour tout recalculer. */
      retention: Reglages.shape.retention,
      effets: z.array(Effet).min(1),
    })
    .strict(),
  /** Étape de leçon terminée. `fin` : la leçon l'est aussi, et le reste même si son contenu change. */
  z
    .object({
      ...base,
      type: z.literal('etape'),
      seance_id: z.string().min(1),
      lecon_id: IdContenu,
      etape: z.int().min(0),
      fin: z.boolean(),
      duree_ms: z.int().min(0).max(DUREE_ETAPE_MAX_MS),
    })
    .strict(),
  /** « Ma réponse était correcte aussi » : la réponse contestée reste lisible dans le journal. */
  z.object({ ...base, type: z.literal('signalement'), reponse_id: z.string().min(1) }).strict(),
  z.object({ ...base, type: z.literal('annulation'), reponse_id: z.string().min(1) }).strict(),
  z.object({ ...base, type: z.literal('reglages'), reglages: Reglages }).strict(),
]);

export const VERSION_SAUVEGARDE = 1;
/** Les cartes n'y figurent pas : elles se reconstituent exactement depuis le journal. */
export const Sauvegarde = z
  .object({
    application: z.literal('darija'),
    schema_version: z.literal(VERSION_SAUVEGARDE),
    exporte_le: Instant,
    reglages: Reglages,
    journal: z.array(Evenement),
  })
  .strict();

export type ElementRef = z.infer<typeof ElementRef>;
export type EtatCarte = z.infer<typeof EtatCarte>;
export type Resultat = z.infer<typeof Resultat>;
export type Note = z.infer<typeof Note>;
export type TypeExercice = z.infer<typeof TypeExercice>;
export type Effet = z.infer<typeof Effet>;
export type Reglages = z.infer<typeof Reglages>;
export type Evenement = z.infer<typeof Evenement>;
export type EtapeFaite = Extract<Evenement, { type: 'etape' }>;
export type Reponse = Extract<Evenement, { type: 'reponse' }>;
export type Sauvegarde = z.infer<typeof Sauvegarde>;
