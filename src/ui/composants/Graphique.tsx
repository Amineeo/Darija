import { useState, type PointerEvent } from 'react';
import { BarreProgression } from './Structure.tsx';

export interface Colonne {
  cle: string;
  /** Sous la colonne ; vide quand la place manque. */
  repere: string;
  /** « lundi 4 janvier » */
  nom: string;
  valeur: number;
  /** Valeur écrite, avec son unité. */
  texte: string;
}

/** Colonnes d'une seule série. Glisser le doigt lit chaque jour ; le tableau donne les mêmes chiffres. */
export function Colonnes({ titre, colonnes, depart }: { titre: string; colonnes: readonly Colonne[]; depart: number }) {
  const [choix, setChoix] = useState(depart);
  const max = Math.max(1, ...colonnes.map((c) => c.valeur));
  const lue = colonnes[choix];
  const lire = (e: PointerEvent<HTMLDivElement>) => {
    const r = e.currentTarget.getBoundingClientRect();
    setChoix(Math.min(colonnes.length - 1, Math.max(0, Math.floor(((e.clientX - r.left) / r.width) * colonnes.length))));
  };
  return (
    <figure>
      <figcaption className="text-titre3 font-bold">{titre}</figcaption>
      <p aria-hidden="true" className="mt-1 flex justify-between gap-2"><span className="text-doux">{lue?.nom}</span><span className="font-bold whitespace-nowrap">{lue?.texte}</span></p>
      <div aria-hidden="true" onPointerDown={lire} onPointerMove={lire} className="mt-2 flex touch-pan-y items-end">
        {colonnes.map((c, i) => (
          <div key={c.cle} className="flex-1 px-px text-center">
            <div className="flex h-28 items-end border-b border-contour">
              <div className={`w-full rounded-t-petit ${i === choix ? 'bg-action' : 'bg-contour'}`} style={{ height: `${c.valeur === 0 ? 0 : Math.max(3, (c.valeur / max) * 100)}%` }} />
            </div>
            <span className={`block text-petit ${i === choix ? 'font-bold' : 'text-doux'}`}>{c.repere || '\u00a0'}</span>
          </div>
        ))}
      </div>
      <details className="text-petit">
        <summary className="flex min-h-11 cursor-pointer items-center font-semibold text-action">Voir les chiffres</summary>
        <table className="w-full">
          <tbody>{colonnes.map((c) => <tr key={c.cle} className="border-t border-trait"><th scope="row" className="py-1.5 text-left font-normal">{c.nom}</th><td className="text-right font-bold">{c.texte}</td></tr>)}</tbody>
        </table>
      </details>
    </figure>
  );
}

export interface LigneBarre {
  cle: string;
  nom: string;
  valeur: number;
  total: number;
  texte: string;
}
const VISIBLES = 5;
/** Barres horizontales, une par ligne, chacune avec sa valeur. */
export function Barres({ lignes }: { lignes: readonly LigneBarre[] }) {
  const [tout, setTout] = useState(false);
  return (
    <>
      <ul className="space-y-3">
        {(tout ? lignes : lignes.slice(0, VISIBLES)).map((l) => (
          <li key={l.cle}>
            <p className="flex justify-between gap-3"><span>{l.nom}</span><span className="font-bold whitespace-nowrap">{l.texte}</span></p>
            <div className="mt-1 flex"><BarreProgression nom={l.nom} valeur={l.valeur} total={l.total} /></div>
          </li>
        ))}
      </ul>
      {lignes.length > VISIBLES && <button type="button" aria-expanded={tout} onClick={() => setTout(!tout)} className="mt-1 block min-h-11 font-semibold">{tout ? 'Réduire' : `Tout voir (${lignes.length})`}</button>}
    </>
  );
}
