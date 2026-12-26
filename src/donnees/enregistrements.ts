import { creerArchive } from '../domaine/archive.ts';
import type { BaseDarija, Enregistrement } from './base.ts';

/** Extension d'après le format choisi par le téléphone : MP4 sur iPhone, WebM ailleurs. */
const extension = (type: string) => (type.includes('mp4') ? 'm4a' : type.includes('ogg') ? 'ogg' : 'webm');

export const lireEnregistres = async (base: BaseDarija): Promise<Set<string>> => new Set(await base.enregistrements.toCollection().primaryKeys());

/** Relire un texte remplace sa version précédente. */
export async function garderEnregistrement(base: BaseDarija, e: Enregistrement): Promise<void> {
  await base.enregistrements.put(e);
}

/** Archive dont chaque fichier porte l'identifiant du texte lu : `npm run audio:import` la reconnaît. */
export async function archiver(base: BaseDarija): Promise<{ archive: Uint8Array<ArrayBuffer>; nombre: number }> {
  const tous = await base.enregistrements.toArray();
  return { archive: creerArchive(tous.map((e) => ({ nom: `${e.cle}.${extension(e.type)}`, donnees: new Uint8Array(e.donnees) }))), nombre: tous.length };
}

export const effacerEnregistrements = (base: BaseDarija) => base.enregistrements.clear();
