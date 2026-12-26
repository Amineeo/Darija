import type { Nature } from '../schemas/index.ts';

export const NOMS_NATURES: Record<Nature, string> = {
  verbe: 'Verbe',
  nom: 'Nom',
  adjectif: 'Adjectif',
  pronom: 'Pronom',
  preposition: 'Préposition',
  connecteur: 'Connecteur',
  negation: 'Négation',
  interrogatif: 'Mot interrogatif',
  adverbe: 'Adverbe',
  article: 'Article',
  nombre: 'Nombre',
  expression: 'Expression',
  autre: 'Autre',
};
