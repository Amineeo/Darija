import type { ReactNode } from 'react';
import type { Segment } from '../../schemas/index.ts';
import { Bouton, BoutonIcone } from './Bouton.tsx';
import { Icone } from './Icone.tsx';
import { NOMS_NATURES } from './Phrase.tsx';

/** Panneau qui monte du bas. `place` : dans le flux, pour la page des composants. */
export function Panneau({ nom, place = 'fixe', children }: { nom: string; place?: 'fixe' | 'flux'; children: ReactNode }) {
  return (
    <section
      aria-label={nom}
      aria-live="polite"
      className={`rounded-t-carte bg-surface px-5 pt-5 pb-[max(1.25rem,env(safe-area-inset-bottom))] shadow-panneau ${place === 'fixe' ? 'anim-monte fixed inset-x-0 bottom-0 z-20 mx-auto max-w-cadre' : ''}`}
    >
      {children}
    </section>
  );
}

export function FicheMot({ segment, onFermer, ...reste }: { segment: Segment; onFermer: () => void; place?: 'fixe' | 'flux' }) {
  return (
    <Panneau nom="Mot" {...reste}>
      <div className="flex items-start justify-between gap-3">
        <p className="flex flex-wrap items-baseline gap-3">
          <span lang="ary" dir="rtl" className="font-arabe text-arabe-grand font-semibold">{segment.arabe}</span>
          <span lang="ary-Latn" className="text-latin">{segment.latin}</span>
        </p>
        <BoutonIcone icone="fermer" nom="Fermer" onClick={onFermer} />
      </div>
      <p className="text-titre3 font-bold">{segment.glose}</p>
      <p className="text-doux">{NOMS_NATURES[segment.nature]}</p>
    </Panneau>
  );
}

export type Resultat = 'exact' | 'variante' | 'presque' | 'faux';
const TITRES: Record<Resultat, string> = {
  exact: 'Exact',
  variante: 'Exact, autre écriture',
  presque: 'Presque',
  faux: 'À revoir',
};

/** L'erreur est dite par l'icône, le titre et l'explication ; jamais par du rouge. */
export function PanneauCorrection({ resultat, explication, children, onContinuer, onContester, ...reste }: {
  resultat: Resultat;
  explication: ReactNode;
  children?: ReactNode;
  onContinuer: () => void;
  onContester?: () => void;
  place?: 'fixe' | 'flux';
}) {
  const juste = resultat === 'exact' || resultat === 'variante';
  return (
    <Panneau nom="Correction" {...reste}>
      <p className={`flex items-center gap-2 text-titre2 font-bold ${juste ? 'text-action' : 'text-revoir'}`}>
        <Icone nom={juste ? 'juste' : 'revoir'} pleine /> {TITRES[resultat]}
      </p>
      <p className="mt-1">{explication}</p>
      {children && <div className="mt-2">{children}</div>}
      {onContester && !juste && (
        <Bouton variante="discret" icone="signaler" onClick={onContester}>Ma réponse était correcte aussi</Bouton>
      )}
      <Bouton className="mt-3" onClick={onContinuer}>Continuer</Bouton>
    </Panneau>
  );
}

/** Information non bloquante, par exemple une mise à jour. Jamais affichée pendant une séance. */
export function Annonce({ texte, action, onAction }: { texte: string; action: string; onAction: () => void }) {
  return (
    <div role="status" className="flex items-center justify-between gap-3 rounded-moyen bg-encre py-1 pr-1 pl-4 text-fond">
      <span className="font-medium">{texte}</span>
      <button type="button" onClick={onAction} className="min-h-11 rounded-petit px-3 font-bold underline">{action}</button>
    </div>
  );
}
