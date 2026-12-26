import type { ReactNode } from 'react';
import { useEtatPwa } from '../pwa/etat.ts';
import { Navigation, type Onglet } from './composants/Structure.tsx';
import { Icone } from './composants/Icone.tsx';
import { Annonce } from './composants/Panneaux.tsx';

const ROUTES = { aujourdhui: '#/', parcours: '#/parcours', moi: '#/moi' } as const;

/** Page avec onglets. Lire s'ajoutera avec son écran. `retour` : écran d'où l'on vient, au-dessus du titre. */
export function Cadre({ onglet, titre, coin, action, retour, children }: { onglet: Onglet; titre: string; retour?: { nom: string; route: string }; coin?: ReactNode; action?: ReactNode; children: ReactNode }) {
  const { installer } = useEtatPwa();
  return (
    <div className="mx-auto flex min-h-dvh max-w-cadre flex-col">
      <main className="flex-1 space-y-5 px-5 pt-[max(1.25rem,env(safe-area-inset-top))] pb-6">
        {installer && <Annonce texte="Mise à jour disponible" action="Installer" onAction={installer} />}
        {retour && <a href={retour.route} className="-mb-2 inline-flex min-h-11 items-center gap-1.5 font-semibold text-action print:hidden"><Icone nom="retour" taille="petite" /> {retour.nom}</a>}
        <div className="flex flex-wrap items-center justify-between gap-x-3">
          <h1 className="text-titre1 font-bold">{titre}</h1>
          {coin}
        </div>
        {children}
      </main>
      <div className="sticky bottom-0 z-10 bg-fond print:hidden">
        {action && <div className="space-y-2 px-5 pt-2 pb-3">{action}</div>}
        <Navigation actif={onglet} visibles={['aujourdhui', 'parcours', 'moi']} onChange={(o) => { if (o !== 'lire') window.location.hash = ROUTES[o]; }} />
      </div>
    </div>
  );
}
