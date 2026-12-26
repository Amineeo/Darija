import { z } from 'zod';

export const NIVEAUX = ['A1', 'A2', 'B1', 'B2'] as const;
export const Niveau = z.enum(NIVEAUX);

/** Identifiant d'unité : a1-01-saluer */
export const IdUnite = z.string().regex(/^(a1|a2|b1|b2)-\d{2}-[a-z0-9]+(-[a-z0-9]+)*$/);
/** Identifiant de contenu, préfixé par son unité : a1-03-atay */
export const IdContenu = z.string().regex(/^(a1|a2|b1|b2)-\d{2}-[a-z0-9]+(-[a-z0-9]+)*$/);
/** Identifiant de notion, indépendant de l'unité : notion-bghit */
export const IdNotion = z.string().regex(/^notion-[a-z0-9]+(-[a-z0-9]+)*$/);

const LETTRES_LATINES = "(?:ch|gh|ou|[abdefghijklmnprstvwyzTDS23579])";
const PONCTUATION = "[\\s.,;:!?…'’«»\"()-]";
/** Translittération canonique, voir docs/TRANSLITTERATION.md. */
export const REGEX_LATIN = new RegExp(`^(?:${LETTRES_LATINES}|${PONCTUATION})+$`, 'u');
/** Écriture arabe sans tatweel (U+0640) ni گ persan (on écrit ڭ), avec ponctuation. */
export const REGEX_ARABE = /^(?:(?![\u0640گ])[\p{Script=Arabic}\p{Mn}]|[\s.,;:!?…«»"()،؛؟-])+$/u;

export const Latin = z
  .string()
  .regex(REGEX_LATIN, 'caractère interdit par la translittération canonique');
export const Arabe = z.string().regex(REGEX_ARABE, 'caractère non arabe ou tatweel');
export const TexteFr = z.string().trim().min(1);
/** Chemin relatif à public/audio/, jamais une URL. */
export const Audio = z
  .string()
  .regex(/^[a-z0-9-]+\/[a-z0-9-]+\.(m4a|mp3)$/)
  .nullable();

export const Source = z
  .object({
    type: z.enum(['doda', 'doda-audio', 'locuteur', 'tuteur', 'modele']),
    ref: z.string().min(1).nullable(),
  })
  .strict()
  .refine((s) => s.type === 'modele' || s.type === 'tuteur' || s.ref !== null, {
    message: 'une source externe exige une référence précise',
  });

export const StatutRelecture = z.enum(['a_relire', 'valide', 'rejete']);

/** Champs portés par toute entrée relisible. */
export const champsRelecture = {
  source: Source,
  doute: TexteFr.nullable(),
  review_status: StatutRelecture,
  retire: z.boolean().optional(),
};

export const NATURES = [
  'verbe',
  'nom',
  'adjectif',
  'pronom',
  'preposition',
  'connecteur',
  'negation',
  'interrogatif',
  'adverbe',
  'article',
  'nombre',
  'expression',
  'autre',
] as const;
export const Nature = z.enum(NATURES);

export const Partie = z
  .object({
    latin: Latin,
    /** Facultatif : présent, il permet de colorer aussi la partie en arabe. */
    arabe: Arabe.optional(),
    role: z.enum(['prefixe', 'radical', 'suffixe', 'article', 'preposition', 'pronom', 'negation']),
    nature: Nature.optional(),
    /** Mots français propres à cette partie, parmi ceux du segment. */
    francais_indices: z.array(z.int().nonnegative()).optional(),
  })
  .strict();

export const Segment = z
  .object({
    arabe: Arabe,
    latin: Latin,
    mot_id: IdContenu.nullable(),
    nature: Nature,
    parties: z.array(Partie).optional(),
    glose: TexteFr.nullable(),
    francais_indices: z.array(z.int().nonnegative()),
  })
  .strict()
  .refine((s) => !s.parties || s.parties.map((p) => p.latin).join('') === s.latin, {
    message: 'les parties ne reconstituent pas le segment latin',
  })
  .refine(
    (s) => !s.parties?.some((p) => p.arabe) || s.parties.map((p) => p.arabe ?? '').join('') === s.arabe,
    { message: 'les parties ne reconstituent pas le segment arabe' },
  )
  .refine(
    (s) => (s.parties ?? []).every((p) => (p.francais_indices ?? []).every((i) => s.francais_indices.includes(i))),
    { message: 'indice français d’une partie absent du segment' },
  );

export const Phrase = z
  .object({
    arabe: Arabe,
    latin: Latin,
    francais: TexteFr,
    audio: Audio,
    segments: z.array(Segment).min(1),
  })
  .strict();

/** Phrase autonome : relisible et signalable individuellement. */
export const PhraseIdentifiee = Phrase.extend({ id: IdContenu, ...champsRelecture });

export type Niveau = z.infer<typeof Niveau>;
export type Nature = z.infer<typeof Nature>;
export type Segment = z.infer<typeof Segment>;
/** Phrases de démonstration de la page des composants : jamais proposées à l'étude. */
export const Essais = z.object({ phrases: z.array(PhraseIdentifiee).min(1) }).strict();

export type Phrase = z.infer<typeof Phrase>;
export type PhraseIdentifiee = z.infer<typeof PhraseIdentifiee>;
