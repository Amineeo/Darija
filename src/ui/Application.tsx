import { lazy, Suspense, useCallback, useEffect, useMemo, useState, useSyncExternalStore } from 'react';
import type { Contenu } from '../domaine/contenu.ts';
import type { BaseDarija } from '../donnees/base.ts';
import type { Contexte } from '../donnees/contexte.ts';
import { lireReglages, modifierReglages } from '../donnees/progression.ts';
import { Aujourdhui } from '../ecrans/Aujourdhui.tsx';
import { Atelier } from '../ecrans/Atelier.tsx';
import { Cahier } from '../ecrans/Cahier.tsx';
import { Ecoute } from '../ecrans/Ecoute.tsx';
import { Enregistrer } from '../ecrans/Enregistrer.tsx';
import { Donnees } from '../ecrans/Donnees.tsx';
import { EcranSeance } from '../ecrans/Seance.tsx';
import { Lecteur } from '../ecrans/Lecteur.tsx';
import { Lire } from '../ecrans/Lire.tsx';
import { FicheNotion, Notions } from '../ecrans/Notions.tsx';
import { Recherche } from '../ecrans/Recherche.tsx';
import { Moi } from '../ecrans/Moi.tsx';
import { Parcours } from '../ecrans/Parcours.tsx';
import { Unite } from '../ecrans/Unite.tsx';
import type { Reglages } from '../schemas/index.ts';
import { ContexteOutils, type Outils } from './contexte.ts';
import { Etat } from './composants/Structure.tsx';

const Composants = lazy(() => import('../ecrans/Composants.tsx').then((m) => ({ default: m.Composants })));

function abonner(rappel: () => void) {
  window.addEventListener('hashchange', rappel);
  return () => window.removeEventListener('hashchange', rappel);
}
const ECHELLES = { normale: '1', grande: '1.12', tres_grande: '1.25' } as const;

function appliquer(r: Reglages) {
  const html = document.documentElement;
  html.style.setProperty('--echelle', ECHELLES[r.taille]);
  html.dataset.ecriture = r.ecriture;
  if (r.animations_reduites) html.dataset.animations = 'reduites';
  else delete html.dataset.animations;
}

function ecran(route: string) {
  const unite = /^#\/unite\/([a-z0-9-]+)$/.exec(route)?.[1];
  if (unite) return <Unite key={unite} id={unite} />;
  const ecoute = /^#\/ecoute\/([a-z0-9-]+)$/.exec(route)?.[1];
  if (ecoute) return <Ecoute key={ecoute} id={ecoute} />;
  const lecture = /^#\/lire\/([a-z0-9-]+)$/.exec(route)?.[1];
  if (lecture) return <Lecteur key={lecture} id={lecture} />;
  const notion = /^#\/notion\/([a-z0-9-]+)$/.exec(route)?.[1];
  if (notion) return <FicheNotion key={notion} id={notion} />;
  switch (route) {
    case '#/lire': return <Lire />;
    case '#/notions': return <Notions />;
    case '#/recherche': return <Recherche />;
    case '#/enregistrer': return <Enregistrer />;
    case '#/seance': return <EcranSeance />;
    case '#/parcours': return <Parcours />;
    case '#/atelier': return <Atelier />;
    case '#/cahier': return <Cahier />;
    case '#/moi': return <Moi />;
    default: return null;
  }
}

/** Routage par hash : l'application fonctionne dans n'importe quel sous-dossier. */
export function Application({ base, ctx, contenu }: { base: BaseDarija; ctx: Contexte; contenu: Contenu }) {
  const route = useSyncExternalStore(abonner, () => window.location.hash);
  const [reglages, setReglages] = useState<Reglages | 'erreur' | null>(null);

  const recevoir = useCallback((r: Reglages) => {
    appliquer(r);
    setReglages(r);
  }, []);
  const lire = useCallback(() => lireReglages(base).then(recevoir, () => setReglages('erreur')), [base, recevoir]);
  // Relus à chaque écran : une restauration peut les avoir remplacés.
  useEffect(() => {
    void lire();
    window.scrollTo(0, 0);
  }, [lire, route]);

  const outils = useMemo<Outils | null>(
    () =>
      reglages === null || reglages === 'erreur'
        ? null
        : { base, ctx, contenu, reglages, regler: (c) => void modifierReglages(base, ctx, c).then(recevoir, () => setReglages('erreur')) },
    [base, ctx, contenu, reglages, recevoir],
  );

  if (route === '#/composants') return <Suspense fallback={null}><Composants /></Suspense>;
  if (reglages === 'erreur') {
    return <main className="mx-auto max-w-cadre px-5 py-10"><Etat type="erreur" titre="Progression illisible" detail="Le navigateur refuse l’accès au stockage. En navigation privée, c’est normal." action="Réessayer" onAction={() => void lire()} /></main>;
  }
  if (!outils) return null;
  return (
    <ContexteOutils value={outils}>
      {ecran(route) ?? (route === '#/donnees' ? <Donnees base={base} ctx={ctx} /> : <Aujourdhui />)}
    </ContexteOutils>
  );
}
