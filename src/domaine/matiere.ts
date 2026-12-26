import type { TypeExercice } from '../schemas/index.ts';
import type { Hasard } from './hasard.ts';

export interface Matiere {
  phrase_id: string | null;
  exercice: TypeExercice;
}

/**
 * Choisit de quoi réviser un élément : jamais la phrase ni l'exercice de la fois précédente
 * quand c'est possible, et de préférence la phrase vue il y a le plus longtemps.
 * `passees` : de la plus récente à la plus ancienne.
 */
export function choisirMatiere<T extends Matiere>(possibles: readonly T[], passees: readonly Matiere[], hasard: Hasard): T | null {
  const derniere = passees[0];
  const autrePhrase = possibles.filter((m) => m.phrase_id !== derniere?.phrase_id);
  const autreExercice = (liste: readonly T[]) => liste.filter((m) => m.exercice !== derniere?.exercice);
  // Une phrase nouvelle compte plus qu'un exercice nouveau.
  const retenues = [autreExercice(autrePhrase), autrePhrase, autreExercice(possibles), possibles].find((l) => l.length > 0) ?? [];
  const anciennete = (m: T) => {
    const i = passees.findIndex((p) => p.phrase_id === m.phrase_id);
    return i < 0 ? Infinity : i;
  };
  const maximum = Math.max(...retenues.map(anciennete));
  const meilleures = retenues.filter((m) => anciennete(m) === maximum);
  return meilleures[Math.floor(hasard() * meilleures.length)] ?? null;
}
