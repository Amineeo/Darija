import type { BaseDarija } from '../donnees/base.ts';
import type { Contexte } from '../donnees/contexte.ts';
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
import { Badges } from '../ecrans/Badges.tsx';
import { BilanDuMois } from '../ecrans/BilanMois.tsx';
import { Carnet } from '../ecrans/Carnet.tsx';
import { Decors } from '../ecrans/Decors.tsx';
import { Positionnement } from '../ecrans/Positionnement.tsx';
import { Statistiques } from '../ecrans/Statistiques.tsx';

/** Écran d'une adresse ; null : l'accueil. */
export function ecran(route: string, { base, ctx }: { base: BaseDarija; ctx: Contexte }) {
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
    case '#/badges': return <Badges />;
    case '#/bilan-mois': return <BilanDuMois />;
    case '#/carnet': return <Carnet />;
    case '#/decors': return <Decors />;
    case '#/positionnement': return <Positionnement />;
    case '#/statistiques': return <Statistiques />;
    case '#/moi': return <Moi />;
    case '#/donnees': return <Donnees base={base} ctx={ctx} />;
    default: return null;
  }
}
