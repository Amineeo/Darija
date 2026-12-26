import type { ReactNode } from 'react';
import type { Phrase } from '../../schemas/index.ts';
import { arreterSon, jouerFichier, useLecteur } from '../lecteurSon.ts';
import { Bouton, BoutonIcone } from './Bouton.tsx';
import { Icone } from './Icone.tsx';

/** Écouter un son, ou l'arrêter. `texte` : ce qui est dit, pour les lecteurs d'écran. */
export function BoutonSon({ audio, texte }: { audio: string; texte: string }) {
  const { cle, echec } = useLecteur();
  const actif = cle === audio;
  return (
    <span className="shrink-0 text-action">
      <BoutonIcone icone={actif ? 'arreter' : echec === audio ? 'erreur' : 'son'} nom={actif ? 'Arrêter' : echec === audio ? 'Son indisponible, réessayer' : `Écouter : ${texte}`} aria-pressed={actif} onClick={() => { if (actif) arreterSon(); else void jouerFichier(audio); }} />
    </span>
  );
}

/** Une phrase, avec son bouton d'écoute quand elle est enregistrée. */
export function AvecSon({ phrase, children }: { phrase: Pick<Phrase, 'audio' | 'latin'>; children: ReactNode }) {
  if (!phrase.audio) return children;
  return (
    <div className="flex items-start gap-2">
      <div className="min-w-0 flex-1">{children}</div>
      <BoutonSon audio={phrase.audio} texte={phrase.latin} />
    </div>
  );
}

/** Grande commande d'écoute d'un exercice : normale, puis lente. Un échec est dit, jamais silencieux. */
export function Ecouteur({ audio }: { audio: string }) {
  const { cle, echec } = useLecteur();
  const actif = cle === audio;
  return (
    <div className="space-y-2 rounded-carte bg-surface p-5 text-center">
      <button type="button" aria-label={actif ? 'Arrêter' : 'Écouter'} onClick={() => { if (actif) arreterSon(); else void jouerFichier(audio); }} className="mx-auto grid size-22 place-items-center rounded-rond bg-action text-sur-action transition-transform duration-150 active:scale-98">
        <Icone nom={actif ? 'arreter' : 'son'} taille="grande" />
      </button>
      <Bouton variante="discret" icone="ecouter" onClick={() => void jouerFichier(audio, true)}>Plus lentement</Bouton>
      {echec === audio && <p role="alert" className="font-semibold text-revoir">Le son n’a pas pu être lu. Vérifie le volume et le réseau, ou passe cet exercice.</p>}
    </div>
  );
}
