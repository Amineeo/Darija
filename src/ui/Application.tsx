import { lazy, Suspense, useSyncExternalStore } from 'react';
import { Accueil } from './Accueil.tsx';

const Composants = lazy(() => import('../ecrans/Composants.tsx').then((m) => ({ default: m.Composants })));
const Donnees = lazy(async () => {
  const [{ Donnees: Ecran }, { baseLocale }, { contexteReel }] = await Promise.all([
    import('../ecrans/Donnees.tsx'),
    import('../donnees/locale.ts'),
    import('../donnees/contexte.ts'),
  ]);
  return { default: () => <Ecran base={baseLocale} ctx={contexteReel} /> };
});

function abonner(rappel: () => void) {
  window.addEventListener('hashchange', rappel);
  return () => window.removeEventListener('hashchange', rappel);
}

/** Routage par hash : l'application fonctionne dans n'importe quel sous-dossier. */
export function Application() {
  const route = useSyncExternalStore(abonner, () => window.location.hash);
  if (route === '#/composants' || route === '#/donnees') {
    return <Suspense fallback={null}>{route === '#/donnees' ? <Donnees /> : <Composants />}</Suspense>;
  }
  return <Accueil />;
}
