import { z } from 'zod';
import { IdContenu, IdNotion, IdUnite, Niveau, TexteFr, champsRelecture } from './communs.ts';

export const ETAPES_VOYAGE = [
  'Tanger',
  'Chefchaouen',
  'Fès',
  'Rabat',
  'Casablanca',
  'Marrakech',
  'Essaouira',
  'Agadir',
  'Ouarzazate',
  'Merzouga',
] as const;

export const EntreeCurriculum = z
  .object({
    id: IdUnite,
    numero: z.int().positive(),
    niveau: Niveau,
    titre: TexteFr,
    objectif: TexteFr.regex(/^Je peux /),
    etape: z.enum(ETAPES_VOYAGE),
    /** null : unité de consolidation, sans notion nouvelle. */
    notion: IdNotion.nullable(),
    /** brouillon : unité en cours d'écriture, dont les manques sont des avertissements. */
    statut: z.enum(['planifiee', 'brouillon', 'redigee']),
  })
  .strict();

export const Curriculum = z.object({ unites: z.array(EntreeCurriculum).min(1) }).strict();

export const NotionCarte = z
  .object({
    id: IdNotion,
    titre: TexteFr,
    niveau: Niveau,
    prerequis: z.array(IdNotion),
    /** Unités qui travaillent la notion, dans l'ordre. */
    unites: z.array(IdUnite).min(1),
    ...champsRelecture,
  })
  .strict();
export const CarteGrammaire = z.object({ notions: z.array(NotionCarte).min(1) }).strict();

export const Relecture = z
  .object({
    id: z.string().min(1),
    relecteur: TexteFr,
    date: z.iso.date(),
    empreinte: z.string().regex(/^[0-9a-f]{64}$/),
  })
  .strict();
export const Relectures = z.object({ relectures: z.array(Relecture) }).strict();

export const Unite = z
  .object({
    id: IdUnite,
    personnages: z.array(z.object({ nom: TexteFr, role: TexteFr }).strict()).min(1),
    note_culturelle: z
      .object({ id: IdContenu, titre: TexteFr, texte: TexteFr, ...champsRelecture })
      .strict(),
  })
  .strict();

export type NotionCarte = z.infer<typeof NotionCarte>;
export type Unite = z.infer<typeof Unite>;
export type Curriculum = z.infer<typeof Curriculum>;
export type EntreeCurriculum = z.infer<typeof EntreeCurriculum>;
export type CarteGrammaire = z.infer<typeof CarteGrammaire>;
export type Relectures = z.infer<typeof Relectures>;
