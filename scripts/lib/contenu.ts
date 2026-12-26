import { existsSync, readFileSync } from 'node:fs';
import { indexer, type Contenu, type ContenuUnite } from '../../src/domaine/contenu.ts';
import type { CarteGrammaire, Curriculum } from '../../src/schemas/index.ts';

const lire = <T>(chemin: string) => JSON.parse(readFileSync(chemin, 'utf8')) as T;
/** Ordre alphabétique, comme dans l'application. */
const FICHIERS = ['dialogue', 'ecoute', 'exercices', 'grammaire', 'lecons', 'mots', 'situation', 'texte', 'unite', 'verbes'] as const;

/** Le même contenu que l'application, lu depuis /content. */
export function chargerContenu(dossier = 'content'): Contenu {
  const { unites } = lire<Curriculum>(`${dossier}/curriculum.json`);
  const contenus = new Map<string, ContenuUnite>();
  for (const u of unites) {
    if (u.statut !== 'redigee') continue;
    const presents = FICHIERS.filter((f) => existsSync(`${dossier}/unites/${u.id}/${f}.json`));
    contenus.set(u.id, Object.fromEntries(presents.map((f) => [f, lire(`${dossier}/unites/${u.id}/${f}.json`)])) as unknown as ContenuUnite);
  }
  return indexer(unites, contenus, lire<CarteGrammaire>(`${dossier}/grammaire.json`).notions);
}
