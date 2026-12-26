import { cheminAudio, cleTexte, visiterAudibles, type TexteAudible } from '../../src/domaine/audio.ts';

/**
 * Relie le contenu aux sons présents dans public/audio/. Un texte prend d'abord son propre fichier,
 * sinon celui d'un texte identique. Modifie `unites` sur place et renvoie ce qui reste muet.
 */
export function relierAudio(unites: ReadonlyMap<string, unknown>, existe: (chemin: string) => boolean): { relies: number; muets: TexteAudible[]; orphelines: string[] } {
  const parTexte = new Map<string, string>();
  const cles = new Set<string>();
  for (const u of unites.values()) {
    visiterAudibles(u, (o, cle) => {
      if (!cle) return;
      cles.add(cle);
      const chemin = cheminAudio(cle);
      if (existe(chemin) && !parTexte.has(cleTexte(o))) parTexte.set(cleTexte(o), chemin);
    });
  }
  let relies = 0;
  const muets = new Map<string, TexteAudible>();
  const orphelines: string[] = [];
  for (const u of unites.values()) {
    visiterAudibles(u, (o, cle) => {
      const propre = cle ? cheminAudio(cle) : null;
      const audio = propre && existe(propre) ? propre : (parTexte.get(cleTexte(o)) ?? null);
      // Un lien vers un fichier retiré ne doit pas rester ; une phrase d'écoute sans son n'a plus de raison d'être.
      if (cle && audio === null && /-ecoute-\d+$/.test(cle)) orphelines.push(cle);
      else o.audio = audio;
      if (audio) relies++;
      else if (cle && !muets.has(cleTexte(o))) muets.set(cleTexte(o), { cle, arabe: o.arabe, latin: o.latin, francais: Array.isArray(o.francais) ? o.francais.join(', ') : String(o.francais ?? '') });
    });
  }
  return { relies, muets: [...muets.values()], orphelines };
}

/** Nom d'un fichier reçu : la clé du texte, ou null. */
export const cleDeFichier = (nom: string): string | null => /^((?:a1|a2|b1|b2)-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*)\.(?:wav|mp3|m4a|mp4|aac|webm|ogg|opus|flac)$/.exec(nom.split('/').at(-1) ?? '')?.[1] ?? null;
