import { lazy, Suspense, useCallback, useEffect, useMemo, useState, useSyncExternalStore, type ReactNode } from 'react';
import type { Contenu } from '../domaine/contenu.ts';
import type { BaseDarija } from '../donnees/base.ts';
import type { Contexte } from '../donnees/contexte.ts';
import { lireReglages, modifierReglages } from '../donnees/progression.ts';
import { Aujourdhui } from '../ecrans/Aujourdhui.tsx';
import { lireDecor, type Decor } from '../donnees/suivi.ts';
import type { Reglages } from '../schemas/index.ts';
import { ContexteOutils, type Outils } from './contexte.ts';
import { Etat } from './composants/Structure.tsx';

const Composants = lazy(() => import('../ecrans/Composants.tsx').then((m) => ({ default: m.Composants })));

function abonner(rappel: () => void) {
  window.addEventListener('hashchange', rappel);
  return () => window.removeEventListener('hashchange', rappel);
}
export interface Suite {
  contenu: Contenu;
  ecran: (route: string, acces: { base: BaseDarija; ctx: Contexte }) => ReactNode;
}

const ECHELLES = { normale: '1', grande: '1.12', tres_grande: '1.25' } as const;

const DECOR_DEFAUT: Decor = { theme: 'medina', motif: 'etoiles' };

function appliquer(r: Reglages) {
  const html = document.documentElement;
  html.style.setProperty('--echelle', ECHELLES[r.taille]);
  html.dataset.ecriture = r.ecriture;
  if (r.animations_reduites) html.dataset.animations = 'reduites';
  else delete html.dataset.animations;
}

/** Routage par hash : l'application fonctionne dans n'importe quel sous-dossier. */
export function Application({ base, ctx, sommaire, charger }: { base: BaseDarija; ctx: Contexte; sommaire: Contenu; charger: () => Promise<Suite> }) {
  const route = useSyncExternalStore(abonner, () => window.location.hash);
  const [reglages, setReglages] = useState<Reglages | 'erreur' | null>(null);

  const [decor, setDecor] = useState<Decor>(DECOR_DEFAUT);
  // Un décor illisible n'empêche jamais d'étudier.
  const redecorer = useCallback(() => lireDecor(base).then((d) => {
    document.documentElement.dataset.decor = d.theme;
    setDecor((actuel) => (actuel.theme === d.theme && actuel.motif === d.motif ? actuel : d));
  }, () => undefined), [base]);
  const recevoir = useCallback((r: Reglages) => {
    appliquer(r);
    setReglages(r);
  }, []);
  const lire = useCallback(() => lireReglages(base).then(recevoir, () => setReglages('erreur')), [base, recevoir]);
  // Relus à chaque écran : une restauration peut les avoir remplacés.
  useEffect(() => {
    void lire();
    void redecorer();
    window.scrollTo(0, 0);
  }, [lire, redecorer, route]);

  const [suite, setSuite] = useState<Suite | 'erreur' | null>(null);
  /** Contenu entier ; le navigateur ne le télécharge qu'une fois, même demandé plusieurs fois. */
  const entier = useCallback(async () => {
    try {
      const x = await charger();
      setSuite(x);
      return x.contenu;
    } catch (e) {
      setSuite('erreur');
      throw e;
    }
  }, [charger]);
  const contenu = suite === null || suite === 'erreur' ? sommaire : suite.contenu;
  const accueil = route === '' || route === '#/';
  useEffect(() => {
    if (!accueil) void charger().then(setSuite, () => setSuite('erreur'));
  }, [accueil, charger]);

  const outils = useMemo<Outils | null>(
    () =>
      reglages === null || reglages === 'erreur'
        ? null
        : { base, ctx, contenu, entier, reglages, decor, redecorer, regler: (c) => void modifierReglages(base, ctx, c).then(recevoir, () => setReglages('erreur')) },
    [base, ctx, contenu, entier, reglages, decor, redecorer, recevoir],
  );

  if (route === '#/composants') return <Suspense fallback={null}><Composants /></Suspense>;
  if (reglages === 'erreur') {
    return <main className="mx-auto max-w-cadre px-5 py-10"><Etat type="erreur" titre="Progression illisible" detail="Le navigateur refuse l’accès au stockage. En navigation privée, c’est normal." action="Réessayer" onAction={() => void lire()} /></main>;
  }
  // L'accueil n'a pas besoin de la suite : il reste affiché, et le bouton de séance retentera.
  if (!accueil && suite === 'erreur') {
    return <main className="mx-auto max-w-cadre px-5 py-10"><Etat type="erreur" titre="Chargement interrompu" detail="Ta progression n’a pas changé. Vérifie la connexion, puis recommence." action="Recommencer" onAction={() => window.location.reload()} /></main>;
  }
  if (!outils) return null;
  if (!accueil && suite === null) return <main className="mx-auto max-w-cadre px-5 py-10"><Etat type="chargement" titre="Préparation" /></main>;
  return <ContexteOutils value={outils}>{(suite === null || suite === 'erreur' ? null : suite.ecran(route, { base, ctx })) ?? <Aujourdhui />}</ContexteOutils>;
}
