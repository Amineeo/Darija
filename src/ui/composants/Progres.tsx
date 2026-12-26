import { BarreProgression } from './Structure.tsx';
import { Icone } from './Icone.tsx';

/** `court` : le nombre seul à l'écran, pour l'en-tête. */
export function Serie({ jours, court = false }: { jours: number; court?: boolean }) {
  return (
    <p className="flex items-center gap-1.5 font-bold">
      <span className="text-soleil"><Icone nom="serie" pleine /></span>
      {jours}<span className={court ? 'sr-only' : ''}> {jours > 1 ? 'jours' : 'jour'}</span>
    </p>
  );
}

export function Etoiles({ nombre }: { nombre: number }) {
  return (
    <span role="img" aria-label={`${nombre} étoiles sur 5`} className="inline-flex">
      {[1, 2, 3, 4, 5].map((n) => (
        <span key={n} className={n <= nombre ? 'text-soleil' : 'text-contour'}><Icone nom="etoile" pleine={n <= nombre} taille="petite" /></span>
      ))}
    </span>
  );
}

export function Quete({ texte, valeur, total }: { texte: string; valeur: number; total: number }) {
  const finie = valeur >= total;
  return (
    <div className="flex min-h-14 items-center gap-3">
      <span className={finie ? 'text-action' : 'text-doux'}><Icone nom={finie ? 'juste' : 'quete'} pleine={finie} /></span>
      <div className="flex-1">
        <p className="flex justify-between gap-2 font-medium"><span>{texte}</span><span className="whitespace-nowrap text-doux">{finie ? 'Réussie' : `${valeur} / ${total}`}</span></p>
        <div className="mt-1.5 flex"><BarreProgression nom={texte} valeur={Math.min(valeur, total)} total={total} /></div>
      </div>
    </div>
  );
}

/** Lignes de bilan : fin de séance, bilan d'unité. */
export function Releve({ lignes }: { lignes: readonly { nom: string; valeur: string }[] }) {
  return (
    <dl className="divide-y divide-trait">
      {lignes.map((l) => (
        <div key={l.nom} className="flex min-h-13 items-center justify-between gap-3">
          <dt>{l.nom}</dt>
          <dd className="text-right font-bold">{l.valeur}</dd>
        </div>
      ))}
    </dl>
  );
}
