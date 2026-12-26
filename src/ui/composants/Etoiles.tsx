import { Icone } from './Icone.tsx';

/** Maîtrise d'une unité, de 1 à 5. */
export function Etoiles({ nombre }: { nombre: number }) {
  return (
    <span role="img" aria-label={`${nombre} étoiles sur 5`} className="inline-flex">
      {[1, 2, 3, 4, 5].map((n) => (
        <span key={n} className={n <= nombre ? 'text-soleil' : 'text-contour'}><Icone nom="etoile" pleine={n <= nombre} taille="petite" /></span>
      ))}
    </span>
  );
}
