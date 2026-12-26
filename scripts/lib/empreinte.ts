import { createHash } from 'node:crypto';

/** Champs non linguistiques : les modifier n'annule pas une relecture. */
const IGNORES = new Set(['review_status', 'source', 'doute', 'audio', 'retire']);

function canonique(valeur: unknown): unknown {
  if (Array.isArray(valeur)) return valeur.map(canonique);
  if (valeur !== null && typeof valeur === 'object') {
    return Object.fromEntries(
      Object.entries(valeur)
        .filter(([cle, v]) => !IGNORES.has(cle) && v !== undefined)
        .sort(([a], [b]) => (a < b ? -1 : 1))
        .map(([cle, v]) => [cle, canonique(v)]),
    );
  }
  return typeof valeur === 'string' ? valeur.normalize('NFC') : valeur;
}

/** SHA-256 des champs linguistiques, indépendante de l'ordre des clés. */
export function empreinte(entree: unknown): string {
  return createHash('sha256').update(JSON.stringify(canonique(entree))).digest('hex');
}
