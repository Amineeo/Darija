import { useId } from 'react';
import type { Motif } from '../../domaine/boutique.ts';
import { CARREAUX, CENTRE, ECAILLES, ETOILE_MOTIF, LOSANGES, VAGUES } from '../../domaine/zellige.ts';

interface Props {
  /** Carreaux posés, de 0 à 8. */
  poses: number;
  /** Unité verrouillée : le centre reste vide. */
  eteint?: boolean;
  anime?: boolean;
  className?: string;
}

/** Étoile qui se complète : une étape d'unité réussie pose un carreau. */
export function Zellige({ poses, eteint = false, anime = false, className = '' }: Props) {
  return (
    <svg viewBox="-104 -104 208 208" role="img" aria-label={`${poses} carreaux posés sur 8`} className={className}>
      {CARREAUX.map((d, k) => (
        <path
          key={d}
          d={d}
          strokeWidth="4"
          strokeLinejoin="round"
          className={`stroke-surface ${k >= poses ? 'fill-vide' : k % 2 === 0 ? 'fill-vert' : 'fill-bleu'} ${anime && k < poses ? 'anim-pose' : ''}`}
          style={anime ? { animationDelay: `${k * 45}ms` } : undefined}
        />
      ))}
      <path d={CENTRE} className={eteint ? 'fill-vide' : 'fill-soleil'} />
    </svg>
  );
}

const MOTIFS: Record<Motif, { fond: string; coeur: string }> = { etoiles: { fond: ETOILE_MOTIF, coeur: CENTRE }, losanges: LOSANGES, ecailles: ECAILLES, vagues: VAGUES };

/** Bandeau de zellige répété, réservé aux en-têtes d'étape. */
export function BandeauZellige({ motif = 'etoiles', className = '' }: { motif?: Motif; className?: string }) {
  const id = useId();
  return (
    <svg aria-hidden="true" className={`block w-full bg-vert ${className}`}>
      <defs>
        <pattern id={id} width="56" height="56" patternUnits="userSpaceOnUse">
          <g transform="translate(28 28) scale(0.28)">
            <path d={MOTIFS[motif].fond} className="fill-bleu" />
            <path d={MOTIFS[motif].coeur} className="fill-soleil" />
          </g>
        </pattern>
      </defs>
      <rect width="100%" height="100%" fill={`url(#${id})`} />
    </svg>
  );
}
