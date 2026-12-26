/** Fichier audio d'un identifiant : `a1-03-atay-exemple` donne `a1-03/atay-exemple.mp3`. */
export function cheminAudio(cle: string): string {
  return `${cle.slice(0, 5)}/${cle.slice(6)}.mp3`;
}
/** Clé de l'exemple d'un mot, qui n'a pas d'identifiant propre. */
export const cleExemple = (mot_id: string) => `${mot_id}-exemple`;

/** Deux lignes identiques à la ponctuation près se prononcent pareil : un seul enregistrement suffit. */
export const cleTexte = ({ arabe, latin }: { arabe: string; latin: string }) =>
  [arabe.replace(/[\p{Mn}]/gu, '').replace(/[أإآ]/g, 'ا'), latin].map((s) => s.replace(/[.,;:!?…«»"()،؛؟]/g, ' ').trim().replace(/\s+/g, ' ')).join('|');

export interface TexteAudible {
  /** Nom du fichier attendu, sans extension. */
  cle: string;
  arabe: string;
  latin: string;
  francais: string;
}

type Objet = Record<string, unknown>;
const estObjet = (v: unknown): v is Objet => typeof v === 'object' && v !== null && !Array.isArray(v);

/** Appelle `visiter` sur chaque objet qui porte un champ `audio`, avec sa clé quand il en a une. */
export function visiterAudibles(valeur: unknown, visiter: (o: Objet & { audio: string | null; arabe: string; latin: string }, cle: string | null) => void, cle: string | null = null): void {
  if (Array.isArray(valeur)) {
    for (const v of valeur) visiterAudibles(v, visiter);
    return;
  }
  if (!estObjet(valeur)) return;
  const id = typeof valeur.id === 'string' ? valeur.id : cle;
  if ('audio' in valeur && typeof valeur.arabe === 'string' && typeof valeur.latin === 'string') visiter(valeur as Parameters<typeof visiter>[0], id);
  for (const [nom, v] of Object.entries(valeur)) {
    visiterAudibles(v, visiter, nom === 'exemple' && id ? cleExemple(id) : null);
  }
}

/** Tous les fichiers audio cités dans une partie du contenu, sans doublon. */
export function sonsDe(valeur: unknown): string[] {
  const sons = new Set<string>();
  visiterAudibles(valeur, (o) => { if (o.audio) sons.add(o.audio); });
  return [...sons];
}
