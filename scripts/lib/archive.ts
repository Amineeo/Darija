import { inflateRawSync } from 'node:zlib';
import { crc32, type FichierArchive } from '../../src/domaine/archive.ts';

const TAILLE_MAX = 200 * 1024 * 1024;

/** Lit une archive ZIP, compressée ou non (un téléphone ou un ordinateur peut l'avoir recréée). */
export function lireArchive(octets: Uint8Array): FichierArchive[] {
  const v = new DataView(octets.buffer, octets.byteOffset, octets.byteLength);
  let fin = octets.length - 22;
  while (fin >= 0 && v.getUint32(fin, true) !== 0x06054b50) fin--;
  if (fin < 0) throw new Error('archive ZIP illisible');
  const sortie: FichierArchive[] = [];
  let total = 0;
  let i = v.getUint32(fin + 16, true);
  for (let n = v.getUint16(fin + 10, true); n > 0; n--) {
    if (v.getUint32(i, true) !== 0x02014b50) throw new Error('archive ZIP abîmée');
    const [methode, somme, compresse, taille] = [v.getUint16(i + 10, true), v.getUint32(i + 16, true), v.getUint32(i + 20, true), v.getUint32(i + 24, true)];
    const [n1, n2, n3] = [v.getUint16(i + 28, true), v.getUint16(i + 30, true), v.getUint16(i + 32, true)];
    const local = v.getUint32(i + 42, true);
    const nom = new TextDecoder().decode(octets.subarray(i + 46, i + 46 + n1));
    i += 46 + n1 + n2 + n3;
    if (nom.endsWith('/')) continue;
    if ((total += taille) > TAILLE_MAX) throw new Error('archive trop grande');
    const debut = local + 30 + v.getUint16(local + 26, true) + v.getUint16(local + 28, true);
    const brut = octets.subarray(debut, debut + compresse);
    if (methode !== 0 && methode !== 8) throw new Error(`${nom} : compression non prise en charge`);
    const donnees = methode === 0 ? brut : new Uint8Array(inflateRawSync(brut, { maxOutputLength: taille + 1 }));
    if (crc32(donnees) !== somme) throw new Error(`${nom} : fichier abîmé`);
    sortie.push({ nom, donnees });
  }
  return sortie;
}
