import curriculumBrut from '../content/curriculum.json';
import notionsBrutes from '../content/grammaire.json';
import { indexer, type ContenuUnite } from './domaine/contenu.ts';
import type { CarteGrammaire, Curriculum } from './schemas/index.ts';

/**
 * Contenu embarqué. Il n'est pas revalidé au démarrage : `content:validate` bloque déjà le build,
 * les envois Git et la publication.
 */
const fichiers = import.meta.glob<unknown>('../content/unites/*/*.json', { eager: true, import: 'default' });

/** Une unité en cours d'écriture peut être incomplète : elle n'entre dans l'application qu'une fois rédigée. */
const redigees = new Set((curriculumBrut as Curriculum).unites.filter((u) => u.statut === 'redigee').map((u) => u.id));
const unites = new Map<string, Partial<Record<string, unknown>>>();
for (const [chemin, donnees] of Object.entries(fichiers)) {
  const [nom = '', unite = ''] = chemin.split('/').reverse();
  if (redigees.has(unite)) unites.set(unite, { ...unites.get(unite), [nom.replace('.json', '')]: donnees });
}

export const contenu = indexer((curriculumBrut as Curriculum).unites, unites as unknown as Map<string, ContenuUnite>, (notionsBrutes as CarteGrammaire).notions);
