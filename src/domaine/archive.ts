/** Fichier d'une archive ZIP. */
export interface FichierArchive {
  nom: string;
  donnees: Uint8Array;
}

const TABLE = Uint32Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xedb88320 : c >>> 1;
  return c;
});
export function crc32(donnees: Uint8Array): number {
  let c = 0xffffffff;
  for (const o of donnees) c = (c >>> 8) ^ (TABLE[(c ^ o) & 0xff] ?? 0);
  return (c ^ 0xffffffff) >>> 0;
}

/** 1er janvier 1980 : la première date permise par le format, identique d'un export à l'autre. */
const DATE = 0x21;
const UTF8 = 0x800;

/** Archive ZIP sans compression : l'audio l'est déjà. */
export function creerArchive(fichiers: readonly FichierArchive[]): Uint8Array<ArrayBuffer> {
  const texte = new TextEncoder();
  const morceaux: Uint8Array[] = [];
  const index: Uint8Array[] = [];
  let position = 0;
  for (const { nom, donnees } of fichiers) {
    const octets = texte.encode(nom);
    const commun = (v: DataView, i: number) => {
      v.setUint16(i, 20, true);
      v.setUint16(i + 2, UTF8, true);
      v.setUint16(i + 8, DATE, true);
      v.setUint32(i + 10, crc32(donnees), true);
      v.setUint32(i + 14, donnees.length, true);
      v.setUint32(i + 18, donnees.length, true);
      v.setUint16(i + 22, octets.length, true);
    };
    const local = new Uint8Array(30 + octets.length);
    const l = new DataView(local.buffer);
    l.setUint32(0, 0x04034b50, true);
    commun(l, 4);
    local.set(octets, 30);
    const entree = new Uint8Array(46 + octets.length);
    const e = new DataView(entree.buffer);
    e.setUint32(0, 0x02014b50, true);
    e.setUint16(4, 20, true);
    commun(e, 6);
    e.setUint32(42, position, true);
    entree.set(octets, 46);
    morceaux.push(local, donnees);
    index.push(entree);
    position += local.length + donnees.length;
  }
  const taille = index.reduce((s, x) => s + x.length, 0);
  const fin = new Uint8Array(22);
  const f = new DataView(fin.buffer);
  f.setUint32(0, 0x06054b50, true);
  f.setUint16(8, fichiers.length, true);
  f.setUint16(10, fichiers.length, true);
  f.setUint32(12, taille, true);
  f.setUint32(16, position, true);
  const sortie = new Uint8Array(position + taille + 22);
  let ou = 0;
  for (const m of [...morceaux, ...index, fin]) {
    sortie.set(m, ou);
    ou += m.length;
  }
  return sortie;
}
