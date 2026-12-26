import { z } from 'zod';
import {
  Arabe,
  Audio,
  IdContenu,
  IdNotion,
  Latin,
  Nature,
  Niveau,
  Phrase,
  PhraseIdentifiee,
  TexteFr,
  champsRelecture,
} from './communs.ts';

export const Mot = z
  .object({
    id: IdContenu,
    arabe: Arabe,
    latin: Latin,
    /** Formes rencontrées ailleurs : orthographe libre, donc non canonique. */
    variantes_latin: z.array(z.string().min(1)),
    francais: z.array(TexteFr).min(1),
    type: Nature,
    genre: z.enum(['m', 'f']).nullable(),
    pluriel: z.object({ arabe: Arabe, latin: Latin }).strict().nullable(),
    racine: Arabe.nullable().optional(),
    contraires: z.array(IdContenu).optional(),
    confusions: z.array(IdContenu).optional(),
    associations: z.array(IdContenu).optional(),
    theme: z.string().min(1),
    niveau: Niveau,
    exemple: Phrase,
    audio: Audio,
    notes: z
      .object({
        region: TexteFr.nullable(),
        registre: z.enum(['courant', 'familier', 'soutenu', 'vulgaire']),
        arabe_standard: TexteFr.nullable(),
        usage: TexteFr.nullable(),
      })
      .strict(),
    emprunt: z.enum(['francais', 'espagnol', 'amazigh', 'autre']).nullable(),
    ...champsRelecture,
  })
  .strict();

/** `forme_courte` : présent sans ka-, employé après bghit (« nchreb »). */
export const TEMPS = ['passe', 'present', 'forme_courte', 'futur', 'imperatif'] as const;
export const Temps = z.enum(TEMPS);
/** 2sm / 2sf : toi masculin / féminin ; 3sm / 3sf : il / elle. */
export const PERSONNES = ['1s', '2sm', '2sf', '3sm', '3sf', '1p', '2p', '3p'] as const;
export const Personne = z.enum(PERSONNES);
export const PERSONNES_IMPERATIF: readonly (typeof PERSONNES)[number][] = ['2sm', '2sf', '2p'];
export const Polarite = z.enum(['affirmatif', 'negatif']);

export const FormeVerbale = z
  .object({
    temps: Temps,
    personne: Personne,
    polarite: Polarite,
    arabe: Arabe,
    latin: Latin,
    parties: z
      .array(
        z
          .object({ latin: Latin, role: z.enum(['prefixe', 'radical', 'suffixe', 'negation']) })
          .strict(),
      )
      .min(1),
    audio: Audio,
  })
  .strict()
  // L'espace de « ma … ch » et de « ghadi … » appartient à la forme, pas aux parties.
  .refine((f) => f.parties.map((p) => p.latin).join('').replaceAll(' ', '') === f.latin.replaceAll(' ', ''), {
    message: 'les parties ne reconstituent pas la forme verbale',
  });

export const Verbe = z
  .object({
    id: IdContenu,
    francais: z.array(TexteFr).min(1),
    /** Forme de citation : passé, « il ». */
    arabe: Arabe,
    latin: Latin,
    modele: z.enum(['regulier', 'creux', 'defectueux', 'double', 'irregulier']),
    /** Temps que ce verbe n'emploie pas, avec la raison. */
    temps_absents: z.array(z.object({ temps: Temps, raison: TexteFr }).strict()),
    formes: z.array(FormeVerbale).min(1),
    phrases: z.array(PhraseIdentifiee).min(3),
    ...champsRelecture,
  })
  .strict();

export const NATURES_ERREUR = [
  'personne',
  'temps',
  'radical',
  'affixe',
  'accord',
  'ordre',
  'negation',
  'vocabulaire',
] as const;
export const NatureErreur = z.enum(NATURES_ERREUR);

/** Contenu enseigné d'une notion ; sa place dans le parcours est dans content/grammaire.json. */
export const NotionEnseignee = z
  .object({
    id: IdContenu,
    notion_id: IdNotion,
    regle: z.array(TexteFr).min(1).max(3),
    schema: Phrase,
    contraste_francais: TexteFr,
    phrases: z.array(PhraseIdentifiee).min(12),
    contre_exemple: z.object({ incorrect: Phrase, explication: TexteFr }).strict(),
    exception: TexteFr.nullable(),
    erreurs_probables: z
      .array(z.object({ nature: NatureErreur, erreur: TexteFr, explication: TexteFr }).strict())
      .min(3),
    ...champsRelecture,
  })
  .strict();

export type Temps = z.infer<typeof Temps>;
export type Personne = z.infer<typeof Personne>;
export type FormeVerbale = z.infer<typeof FormeVerbale>;
export type NatureErreur = z.infer<typeof NatureErreur>;
export type Mot = z.infer<typeof Mot>;
export type Verbe = z.infer<typeof Verbe>;
export type NotionEnseignee = z.infer<typeof NotionEnseignee>;
