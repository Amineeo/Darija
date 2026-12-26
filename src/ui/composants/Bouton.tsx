import type { ButtonHTMLAttributes, ReactNode } from 'react';
import { Icone, type NomIcone } from './Icone.tsx';

interface Props extends ButtonHTMLAttributes<HTMLButtonElement> {
  variante?: 'principal' | 'secondaire' | 'discret';
  icone?: NomIcone;
  chargement?: boolean;
  children: ReactNode;
}

const VARIANTES = {
  principal: 'min-h-14 w-full rounded-moyen bg-action px-5 text-titre3 font-bold text-sur-action disabled:bg-trait disabled:text-doux',
  secondaire: 'min-h-14 w-full rounded-moyen border-2 border-contour bg-surface px-5 text-corps font-bold disabled:border-trait disabled:text-doux',
  discret: 'min-h-11 px-1 text-corps font-semibold aria-pressed:text-action disabled:text-doux',
} as const;

/** Une seule action « principal » par écran. */
export function Bouton({ variante = 'principal', icone, chargement = false, disabled, children, className = '', ...reste }: Props) {
  return (
    <button
      type="button"
      disabled={disabled || chargement}
      aria-busy={chargement || undefined}
      className={`inline-flex items-center justify-center gap-2 transition-transform duration-150 active:scale-98 disabled:cursor-default disabled:active:scale-100 ${VARIANTES[variante]} ${className}`}
      {...reste}
    >
      {chargement ? (
        <span className="anim-tourne"><Icone nom="chargement" /></span>
      ) : (
        icone && <Icone nom={icone} taille={variante === 'discret' ? 'petite' : 'normale'} />
      )}
      {children}
    </button>
  );
}

export function BoutonIcone({ icone, nom, ...reste }: { icone: NomIcone; nom: string } & ButtonHTMLAttributes<HTMLButtonElement>) {
  return (
    <button type="button" aria-label={nom} className="grid size-11 shrink-0 place-items-center rounded-rond active:bg-trait" {...reste}>
      <Icone nom={icone} />
    </button>
  );
}
