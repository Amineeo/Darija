import { useSyncExternalStore } from 'react';
import { adresseSon, sonGarde } from '../donnees/sons.ts';

export interface EtatLecteur {
  /** Son en cours : chemin d'un fichier du contenu, ou clé d'un enregistrement. */
  cle: string | null;
  /** Dernier son qui n'a pas pu être lu. */
  echec: string | null;
}
let etat: EtatLecteur = { cle: null, echec: null };
const abonnes = new Set<() => void>();
function changer(c: Partial<EtatLecteur>) {
  etat = { ...etat, ...c };
  for (const a of abonnes) a();
}
const abonner = (a: () => void) => {
  abonnes.add(a);
  return () => abonnes.delete(a);
};
export const useLecteur = () => useSyncExternalStore(abonner, () => etat);

/** Un seul élément pour toute l'application : deux voix ne se superposent jamais. */
let audio: HTMLAudioElement | null = null;
let blob: string | null = null;
let finir: ((termine: boolean) => void) | null = null;

export const VITESSE_LENTE = 0.7;

export function arreterSon() {
  audio?.pause();
  const f = finir;
  finir = null;
  if (etat.cle !== null) changer({ cle: null });
  f?.(false);
}

/** `source` : adresse à lire. Se résout à la fin du son ; faux s'il est interrompu ou illisible. */
function lancer(cle: string, source: string, vitesse: number, secours?: () => Promise<Blob | null>): Promise<boolean> {
  arreterSon();
  const a = (audio ??= new Audio());
  return new Promise((resoudre) => {
    const terminer = (ok: boolean, echec: string | null) => {
      if (finir !== resoudre) return;
      finir = null;
      changer({ cle: null, echec });
      resoudre(ok);
    };
    finir = resoudre;
    changer({ cle, echec: null });
    let essaye = false;
    const rater = () => {
      if (finir !== resoudre) return;
      if (essaye || !secours) return terminer(false, cle);
      // Lecture directe refusée : on passe par la copie gardée sur le téléphone.
      essaye = true;
      void secours().then((b) => {
        if (finir !== resoudre) return;
        if (!b) return terminer(false, cle);
        if (blob) URL.revokeObjectURL(blob);
        blob = URL.createObjectURL(b);
        demarrer(blob);
      }, () => terminer(false, cle));
    };
    const demarrer = (adresse: string) => {
      a.src = adresse;
      a.defaultPlaybackRate = vitesse;
      a.playbackRate = vitesse;
      a.play().catch(rater);
    };
    a.onended = () => terminer(true, null);
    a.onerror = rater;
    demarrer(source);
  });
}

export const jouerFichier = (chemin: string, lent = false) => lancer(chemin, adresseSon(chemin), lent ? VITESSE_LENTE : 1, () => sonGarde(chemin));

export async function jouerBlob(cle: string, donnees: Blob): Promise<boolean> {
  const adresse = URL.createObjectURL(donnees);
  try {
    return await lancer(cle, adresse, 1);
  } finally {
    URL.revokeObjectURL(adresse);
  }
}
