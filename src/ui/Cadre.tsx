import type { ReactNode } from 'react';
import { useEtatPwa } from '../pwa/etat.ts';
import { Navigation, type Onglet } from './composants/Structure.tsx';
import { Annonce } from './composants/Panneaux.tsx';

/** Page avec onglets. Parcours et Lire s'ajouteront avec leurs écrans. */
export function Cadre({ onglet, titre, coin, action, children }: { onglet: Onglet; titre: string; coin?: ReactNode; action?: ReactNode; children: ReactNode }) {
  const { installer } = useEtatPwa();
  return (
    <div className="mx-auto flex min-h-dvh max-w-cadre flex-col">
      <main className="flex-1 space-y-5 px-5 pt-[max(1.25rem,env(safe-area-inset-top))] pb-6">
        {installer && <Annonce texte="Mise à jour disponible" action="Installer" onAction={installer} />}
        <div className="flex flex-wrap items-center justify-between gap-x-3">
          <h1 className="text-titre1 font-bold">{titre}</h1>
          {coin}
        </div>
        {children}
      </main>
      <div className="sticky bottom-0 z-10 bg-fond">
        {action && <div className="space-y-2 px-5 pt-2 pb-3">{action}</div>}
        <Navigation actif={onglet} visibles={['aujourdhui', 'moi']} onChange={(o) => { window.location.hash = o === 'moi' ? '#/moi' : '#/'; }} />
      </div>
    </div>
  );
}
