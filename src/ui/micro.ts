import { useCallback, useEffect, useRef, useState } from 'react';
import { arreterSon } from './lecteurSon.ts';

export const microPossible = () => typeof MediaRecorder !== 'undefined' && typeof navigator.mediaDevices?.getUserMedia === 'function';

const FORMATS = ['audio/mp4', 'audio/webm;codecs=opus', 'audio/webm', 'audio/ogg;codecs=opus'];
/** Une phrase dure quelques secondes : au-delà, le micro a été oublié. */
const DUREE_MAX_MS = 20_000;

export interface Prise {
  donnees: Blob;
  duree_ms: number;
}
export type EtatMicro = 'repos' | 'demande' | 'enregistre' | 'refuse' | 'erreur';

/** Micro ouvert seulement pendant l'enregistrement, et refermé dès la fin. */
export function useMicro(onPrise: (p: Prise) => void): { etat: EtatMicro; demarrer: () => void; arreter: () => void } {
  const [etat, setEtat] = useState<EtatMicro>('repos');
  const enregistreur = useRef<MediaRecorder | null>(null);
  const present = useRef(true);
  const recevoir = useRef(onPrise);
  useEffect(() => { recevoir.current = onPrise; });

  const arreter = useCallback(() => {
    if (enregistreur.current?.state === 'recording') enregistreur.current.stop();
  }, []);
  useEffect(() => {
    present.current = true;
    return () => {
      present.current = false;
      arreter();
    };
  }, [arreter]);

  const demarrer = useCallback(() => {
    if (!microPossible()) return setEtat('erreur');
    arreterSon();
    setEtat('demande');
    void navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: true } }).then((flux) => {
      const fermer = () => { for (const piste of flux.getTracks()) piste.stop(); };
      if (!present.current) return fermer();
      try {
        const type = FORMATS.find((f) => MediaRecorder.isTypeSupported(f));
        const r = new MediaRecorder(flux, type ? { mimeType: type } : {});
        enregistreur.current = r;
        const morceaux: Blob[] = [];
        const debut = performance.now();
        const minuterie = setTimeout(arreter, DUREE_MAX_MS);
        r.ondataavailable = (e) => { if (e.data.size > 0) morceaux.push(e.data); };
        r.onstop = () => {
          clearTimeout(minuterie);
          fermer();
          if (!present.current) return;
          setEtat(morceaux.length > 0 ? 'repos' : 'erreur');
          if (morceaux.length > 0) recevoir.current({ donnees: new Blob(morceaux, { type: r.mimeType || type || 'audio/mp4' }), duree_ms: performance.now() - debut });
        };
        r.start();
        setEtat('enregistre');
      } catch {
        fermer();
        setEtat('erreur');
      }
    }, () => { if (present.current) setEtat('refuse'); });
  }, [arreter]);
  return { etat, demarrer, arreter };
}
