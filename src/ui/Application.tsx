import { lazy, Suspense, useSyncExternalStore } from 'react';
import { Accueil } from './Accueil.tsx';

const Composants = lazy(() => import('../ecrans/Composants.tsx').then((m) => ({ default: m.Composants })));

function abonner(rappel: () => void) {
  window.addEventListener('hashchange', rappel);
  return () => window.removeEventListener('hashchange', rappel);
}

/** Routage par hash : l'application fonctionne dans n'importe quel sous-dossier. */
export function Application() {
  const route = useSyncExternalStore(abonner, () => window.location.hash);
  if (route === '#/composants') {
    return (
      <Suspense fallback={null}>
        <Composants />
      </Suspense>
    );
  }
  return <Accueil />;
}
