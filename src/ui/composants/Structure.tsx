import type { ReactNode } from 'react';
import type { EtatUnite } from '../../domaine/parcours.ts';
import { Bouton } from './Bouton.tsx';
import { Icone, type NomIcone } from './Icone.tsx';
import { Etoiles } from './Etoiles.tsx';
import { Zellige } from './Zellige.tsx';

export function Carte({ children, className = '' }: { children: ReactNode; className?: string }) {
  return <div className={`rounded-carte bg-surface p-5 ${className}`}>{children}</div>;
}

export function BarreProgression({ nom, valeur, total }: { nom: string; valeur: number; total: number }) {
  return (
    <div role="progressbar" aria-label={nom} aria-valuenow={valeur} aria-valuemin={0} aria-valuemax={total} className="h-3 flex-1 overflow-hidden rounded-rond bg-trait">
      <div className="h-full origin-left rounded-rond bg-action transition-transform duration-300" style={{ transform: `scaleX(${total === 0 ? 0 : valeur / total})` }} />
    </div>
  );
}

const ONGLETS = [
  { id: 'aujourdhui', nom: 'Aujourd’hui', icone: 'accueil' },
  { id: 'parcours', nom: 'Parcours', icone: 'parcours' },
  { id: 'lire', nom: 'Lire', icone: 'lire' },
  { id: 'moi', nom: 'Moi', icone: 'moi' },
] as const satisfies readonly { id: string; nom: string; icone: NomIcone }[];
export type Onglet = (typeof ONGLETS)[number]['id'];

export function Navigation({ actif, onChange }: { actif: Onglet; onChange: (o: Onglet) => void }) {
  return (
    <nav aria-label="Navigation principale" className="flex border-t border-trait bg-surface print:hidden pb-[env(safe-area-inset-bottom)]">
      {ONGLETS.map((o) => (
        <button key={o.id} type="button" aria-current={o.id === actif ? 'page' : undefined} onClick={() => onChange(o.id)} className={`flex min-h-15 flex-1 flex-col items-center justify-center gap-0.5 text-petit ${o.id === actif ? 'font-bold text-action' : 'text-doux'}`}>
          <Icone nom={o.icone} pleine={o.id === actif} />
          {o.nom}
        </button>
      ))}
    </nav>
  );
}

const COULEURS_ENCADRES = {
  'J’observe': 'bg-bleu',
  'Je comprends': 'bg-soleil',
  'Je retiens': 'bg-vert',
  'Je m’entraîne': 'bg-bleu',
  'J’utilise': 'bg-soleil',
} as const;

/** Encadrés constants des leçons : le carreau et le titre les identifient. */
export function Encadre({ titre, children }: { titre: keyof typeof COULEURS_ENCADRES; children: ReactNode }) {
  return (
    <section className="rounded-carte bg-surface p-5">
      <h3 className="mb-2 flex items-center gap-3 text-titre3 font-bold">
        <span aria-hidden="true" className={`size-3.5 rotate-45 ${COULEURS_ENCADRES[titre]}`} />
        {titre}
      </h3>
      {children}
    </section>
  );
}

const ETATS = {
  chargement: 'chargement',
  vide: 'cahier',
  erreur: 'erreur',
  horsligne: 'horsligne',
} as const satisfies Record<string, NomIcone>;

/** Chargement, vide, erreur, hors ligne. Un état vide propose toujours une action. */
export function Etat({ type, titre, detail, action, onAction }: { type: 'chargement'; titre: string; detail?: string; action?: undefined; onAction?: undefined } | { type: 'vide' | 'erreur' | 'horsligne'; titre: string; detail?: string; action: string; onAction: () => void }) {
  return (
    <div role={type === 'erreur' ? 'alert' : 'status'} className="flex flex-col items-center gap-2 px-4 py-6 text-center">
      <span className={type === 'chargement' ? 'anim-tourne text-action' : 'text-action'}><Icone nom={ETATS[type]} taille="grande" /></span>
      <p className="text-titre3 font-bold">{titre}</p>
      {detail && <p className="text-doux">{detail}</p>}
      {action && <Bouton variante="secondaire" className="mt-2" onClick={onAction}>{action}</Bouton>}
    </div>
  );
}

export interface UniteChemin { id: string; nom: string; note: string; etat: EtatUnite; carreaux: number; /** Maîtrise, de 1 à 5 ; 0 : leçons à finir. */ etoiles?: number }

/** Chemin illustré du Parcours. Les étoiles alternent de gauche à droite. */
export function Chemin({ unites, onOuvrir }: { unites: readonly UniteChemin[]; onOuvrir: (id: string) => void }) {
  const pas = 100 / unites.length;
  const y = (i: number) => (i + 0.5) * pas;
  const x = (i: number) => (i % 2 === 0 ? 24 : 76);
  const trace = unites.slice(1).reduce((d, _, i) => `${d}C${x(i)} ${y(i) + pas / 2} ${x(i + 1)} ${y(i + 1) - pas / 2} ${x(i + 1)} ${y(i + 1)}`, `M${x(0)} ${y(0)}`);
  return (
    <div className="relative">
      <svg aria-hidden="true" viewBox="0 0 100 100" preserveAspectRatio="none" className="absolute inset-0 size-full">
        <path d={trace} fill="none" strokeWidth="10" strokeDasharray="10 5" vectorEffect="non-scaling-stroke" className="stroke-trait" />
      </svg>
      <ol>
        {unites.map((u, i) => {
          const bloquee = u.etat === 'verrouillee' || u.etat === 'avenir';
          return (
            <li key={u.id} className="relative">
              <button type="button" onClick={() => onOuvrir(u.id)} aria-current={u.etat === 'encours' ? 'step' : undefined} className={`flex h-32 w-full items-center gap-3 ${i % 2 === 0 ? 'text-left' : 'flex-row-reverse text-right'}`}>
                <span className="grid w-[48%] shrink-0 place-items-center">
                  <Zellige poses={u.carreaux} eteint={bloquee} className={u.etat === 'encours' ? 'size-30' : 'size-22'} />
                </span>
                <span className="min-w-0 bg-fond p-1">
                  {u.etat === 'encours' && <span className="mb-1 inline-block rounded-petit bg-soleil px-2 py-0.5 text-petit font-bold text-sur-soleil">Tu es ici</span>}
                  <span className={`block text-titre3 font-bold ${bloquee ? 'text-doux' : ''}`}>{u.nom}</span>
                  <span className={`flex items-center gap-1 text-petit text-doux ${i % 2 === 0 ? '' : 'justify-end'}`}>
                    {u.etat === 'verrouillee' && <Icone nom="verrou" taille="petite" />}
                    {u.note}
                  </span>
                  {u.etoiles ? <Etoiles nombre={u.etoiles} /> : null}
                </span>
              </button>
            </li>
          );
        })}
      </ol>
    </div>
  );
}
