import { z } from 'zod';
import { Arabe, Audio, IdContenu, IdNotion, Latin, Nature, Phrase, PhraseIdentifiee, TexteFr, champsRelecture } from './communs.ts';
import { NatureErreur, Personne, Polarite, Temps } from './lexique.ts';

const PhraseAvecAudio = Phrase.extend({ audio: Audio.unwrap() });

/** Banque d'écoute d'une unité : des phrases enregistrées par des locuteurs, jamais muettes. */
export const Ecoutes = z.array(PhraseIdentifiee.extend({ audio: Audio.unwrap() }));

export const Question = z
  .object({
    id: IdContenu,
    question: TexteFr,
    choix: z.array(TexteFr).min(2).max(4),
    bonne: z.int().nonnegative(),
    explication: TexteFr,
  })
  .strict();

/** Élément travaillé par un exercice, au sens du planificateur. */
export const Cible = z.discriminatedUnion('sorte', [
  z.object({ sorte: z.literal('mot'), id: IdContenu }).strict(),
  z.object({ sorte: z.literal('notion'), id: IdNotion }).strict(),
  z.object({ sorte: z.literal('conjugaison'), id: IdContenu, temps: Temps }).strict(),
]);

const base = {
  id: IdContenu,
  consigne: TexteFr,
  explication: TexteFr,
  cibles: z.array(Cible).min(1),
  erreur_visee: NatureErreur.nullable(),
  ...champsRelecture,
};

export const Exercice = z.discriminatedUnion('type', [
  z.object({ ...base, type: z.literal('qcm'), phrase: Phrase.nullable(), choix: z.array(z.string().min(1)).min(2).max(4), bonne: z.int().nonnegative() }).strict(),
  z.object({ ...base, type: z.literal('saisie'), enonce: TexteFr, reponses: z.array(Phrase).min(1) }).strict(),
  z.object({ ...base, type: z.literal('association'), paires: z.array(z.object({ mot_id: IdContenu, francais: TexteFr }).strict()).length(5) }).strict(),
  z.object({ ...base, type: z.literal('ordre'), phrase: Phrase, autres_ordres: z.array(z.array(z.int().nonnegative())) }).strict(),
  z.object({ ...base, type: z.literal('trou'), phrase: Phrase, segment: z.int().nonnegative(), distracteurs: z.array(z.object({ arabe: Arabe, latin: Latin }).strict()).min(1) }).strict(),
  z.object({ ...base, type: z.literal('conjugaison'), verbe_id: IdContenu, temps: Temps, personne: Personne, polarite: Polarite, phrase: Phrase }).strict(),
  z.object({ ...base, type: z.literal('transformation'), depart: Phrase, reponses: z.array(Phrase).min(1) }).strict(),
  z.object({ ...base, type: z.literal('analyse'), phrase: Phrase, nature: Nature }).strict(),
  z.object({ ...base, type: z.literal('replique'), contexte: TexteFr, choix: z.array(z.object({ phrase: Phrase, correcte: z.boolean(), explication: TexteFr }).strict()).min(2) }).strict(),
  z.object({ ...base, type: z.literal('dictee'), phrase: PhraseAvecAudio }).strict(),
  z.object({ ...base, type: z.literal('ecoute'), phrase: PhraseAvecAudio, choix: z.array(TexteFr).min(2).max(4), bonne: z.int().nonnegative() }).strict(),
  z.object({ ...base, type: z.literal('oral'), phrase: PhraseAvecAudio }).strict(),
]);

export const Dialogue = z
  .object({
    id: IdContenu,
    titre: TexteFr,
    contexte: TexteFr,
    repliques: z.array(PhraseIdentifiee.extend({ personnage: TexteFr })).min(3),
    questions: z.array(Question).min(1),
    ...champsRelecture,
  })
  .strict();

export const Texte = z
  .object({
    id: IdContenu,
    titre: TexteFr,
    phrases: z.array(PhraseIdentifiee).min(3),
    questions: z.array(Question).min(1),
    ...champsRelecture,
  })
  .strict();

const IdNoeud = z.string().regex(/^[a-z0-9-]+$/);
export const Situation = z
  .object({
    id: IdContenu,
    titre: TexteFr,
    mission: TexteFr,
    depart: IdNoeud,
    noeuds: z
      .array(
        z
          .object({
            id: IdNoeud,
            personnage: TexteFr,
            replique: Phrase,
            choix: z.array(z.object({ phrase: Phrase, suivant: IdNoeud }).strict()),
            fin: z
              .object({ type: z.enum(['reussie', 'maladroite']), explication: TexteFr })
              .strict()
              .nullable(),
          })
          .strict()
          .refine((n) => (n.fin === null) === n.choix.length > 0, {
            message: 'un nœud a soit des choix, soit une fin',
          }),
      )
      .min(3),
    ...champsRelecture,
  })
  .strict();

/** Les sept temps d'une leçon (section 5 bis), plus la présentation des mots ; l'encadré scolaire s'en déduit. */
export const Etape = z.discriminatedUnion('temps', [
  z.object({ temps: z.literal('situation'), dialogue_id: IdContenu, de: z.int().nonnegative(), a: z.int().nonnegative() }).strict(),
  z.object({ temps: z.literal('mots'), mots: z.array(IdContenu).min(1).max(5) }).strict(),
  z.object({ temps: z.literal('observation'), consigne: TexteFr, phrases: z.array(IdContenu).min(2) }).strict(),
  z.object({ temps: z.literal('decouverte'), question: Question }).strict(),
  z.object({ temps: z.literal('regle'), notion_id: IdNotion }).strict(),
  z.object({ temps: z.literal('pratique'), exercices: z.array(IdContenu).min(1) }).strict(),
  z.object({ temps: z.literal('production'), exercices: z.array(IdContenu).min(1) }).strict(),
  z.object({ temps: z.literal('emploi'), consigne: TexteFr, situation_id: IdContenu.nullable(), exercices: z.array(IdContenu) }).strict(),
]);

export const ENCADRES = {
  situation: 'J’observe',
  mots: 'J’observe',
  observation: 'J’observe',
  decouverte: 'Je comprends',
  regle: 'Je retiens',
  pratique: 'Je m’entraîne',
  production: 'J’utilise',
  emploi: 'J’utilise',
} as const satisfies Record<z.infer<typeof Etape>['temps'], string>;

export const Lecon = z
  .object({
    id: IdContenu,
    titre: TexteFr,
    objectif: z.string().startsWith('À la fin, je sais'),
    duree_min: z.int().min(3).max(8),
    nouveaux: z.array(IdContenu),
    etapes: z.array(Etape).min(2),
  })
  .strict();

export type Exercice = z.infer<typeof Exercice>;
export type Situation = z.infer<typeof Situation>;
export type Etape = z.infer<typeof Etape>;
export type Question = z.infer<typeof Question>;
export type Dialogue = z.infer<typeof Dialogue>;
export type Texte = z.infer<typeof Texte>;
export type Lecon = z.infer<typeof Lecon>;
export type Ecoutes = z.infer<typeof Ecoutes>;
