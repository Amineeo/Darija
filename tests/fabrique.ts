import type { z } from 'zod';
import type { Curriculum, Mot, Phrase, Segment, Situation } from '../src/schemas/index.ts';

/** Contenu fictif pour les tests, repris de l'exemple de la section 12 de docs/SPEC.md. */
export const relecture = {
  source: { type: 'modele', ref: null },
  doute: null,
  review_status: 'a_relire',
} as const;

export function segment(latin: string, arabe: string, plus: Partial<Segment> = {}): Segment {
  return { arabe, latin, mot_id: null, nature: 'nom', glose: 'glose', francais_indices: [], ...plus };
}

export function phrase(plus: Partial<Phrase> = {}): Phrase {
  return {
    arabe: 'بغيت نشرب أتاي.',
    latin: 'bghit nchreb atay.',
    francais: 'Je veux boire du thé.',
    audio: null,
    segments: [
      segment('bghit', 'بغيت', { nature: 'verbe', francais_indices: [0, 1] }),
      segment('nchreb', 'نشرب', {
        nature: 'verbe',
        francais_indices: [2],
        parties: [
          { latin: 'n', role: 'prefixe' },
          { latin: 'chreb', role: 'radical' },
        ],
      }),
      segment('atay', 'أتاي', { mot_id: 'a1-01-atay', glose: null, francais_indices: [4] }),
    ],
    ...plus,
  };
}

export function mot(plus: Partial<z.infer<typeof Mot>> = {}): z.infer<typeof Mot> {
  return {
    id: 'a1-01-atay',
    arabe: 'أتاي',
    latin: 'atay',
    variantes_latin: ['atey'],
    francais: ['thé'],
    type: 'nom',
    genre: 'm',
    pluriel: null,
    theme: 'cafe',
    niveau: 'A1',
    exemple: phrase(),
    audio: null,
    notes: { region: null, registre: 'courant', arabe_standard: null, usage: null },
    emprunt: null,
    ...relecture,
    ...plus,
  };
}

export function situation(plus: Partial<Situation> = {}): Situation {
  const noeud = { personnage: 'Serveur', replique: phrase() };
  return {
    id: 'a1-01-situation',
    titre: 'Au café',
    mission: 'Commander un thé',
    depart: 'debut',
    noeuds: [
      {
        ...noeud,
        id: 'debut',
        fin: null,
        choix: [
          { phrase: phrase(), suivant: 'bien' },
          { phrase: phrase(), suivant: 'rate' },
        ],
      },
      { ...noeud, id: 'bien', choix: [], fin: { type: 'reussie', explication: 'Commande claire.' } },
      { ...noeud, id: 'rate', choix: [], fin: { type: 'maladroite', explication: 'Trop abrupt.' } },
    ],
    ...relecture,
    ...plus,
  };
}

export function curriculum(statut: 'planifiee' | 'brouillon' | 'redigee' = 'brouillon'): Curriculum {
  const commun = { niveau: 'A1', titre: 'Titre', objectif: 'Je peux tester.', etape: 'Tanger' } as const;
  return {
    unites: [
      { ...commun, id: 'a1-01-un', numero: 1, notion: 'notion-a', statut },
      { ...commun, id: 'a1-02-deux', numero: 2, notion: 'notion-b', statut: 'planifiee' },
    ],
  };
}

export function base(statut?: 'planifiee' | 'brouillon' | 'redigee'): Map<string, unknown> {
  const notion = { titre: 'Notion', niveau: 'A1', ...relecture };
  return new Map<string, unknown>([
    ['curriculum.json', curriculum(statut)],
    [
      'grammaire.json',
      {
        notions: [
          { ...notion, id: 'notion-a', prerequis: [], unites: ['a1-01-un'] },
          { ...notion, id: 'notion-b', prerequis: ['notion-a'], unites: ['a1-02-deux'] },
        ],
      },
    ],
    ['relectures.json', { relectures: [] }],
  ]);
}
