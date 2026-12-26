import { useEffect, useState } from 'react';
import { ETAPES_VOYAGE } from '../schemas/index.ts';
import type { UniteSuivie } from '../domaine/parcours.ts';
import { typographier } from '../domaine/phrase.ts';
import type { EtoilesUnite } from '../domaine/etoiles.ts';
import { lireSituation } from '../donnees/seances.ts';
import { lireRecompenses } from '../donnees/suivi.ts';
import { Paysage } from '../ui/composants/Voyage.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton, BoutonIcone } from '../ui/composants/Bouton.tsx';
import { Chemin, Etat } from '../ui/composants/Structure.tsx';
import { BandeauZellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';

/** Une ligne sous le nom de l'unité, sur le chemin. */
function note(u: UniteSuivie, precedente: UniteSuivie | undefined): string {
  if (u.etat === 'avenir') return 'À venir';
  if (u.etat === 'verrouillee') return typographier(`Après le bilan de « ${precedente?.entree.titre ?? ''} »`);
  if (u.etat === 'terminee') return 'Terminée';
  if (u.faites < u.lecons.length) return `Leçon ${u.faites + 1} sur ${u.lecons.length}`;
  return u.bilan ? 'Défi final à jouer' : 'Bilan à passer';
}

export function Parcours() {
  const { base, ctx, contenu, decor } = useOutils();
  const [lu, setLu] = useState<{ unites: UniteSuivie[]; etoiles: ReadonlyMap<string, EtoilesUnite>; positionnement: boolean } | 'erreur' | null>(null);
  const [etape, setEtape] = useState<number | null>(null);
  useEffect(() => {
    void Promise.all([lireSituation(base, ctx, contenu), lireRecompenses(base, ctx, contenu)]).then(([s, r]) => setLu({ unites: s.unites, etoiles: r.etoiles, positionnement: s.positionnement }), () => setLu('erreur'));
  }, [base, ctx, contenu]);

  if (lu === null) return <Cadre onglet="parcours" titre="Parcours"><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (lu === 'erreur') return <Cadre onglet="parcours" titre="Parcours"><Etat type="erreur" titre="Parcours illisible" detail="Ta progression n’a pas changé." action="Réessayer" onAction={() => window.location.reload()} /></Cadre>;

  const { unites, etoiles, positionnement } = lu;
  const ici = unites.find((u) => u.etat === 'encours') ?? unites.findLast((u) => u.etat === 'terminee') ?? unites[0];
  const rang = etape ?? ETAPES_VOYAGE.findIndex((e) => e === ici?.entree.etape);
  const nom = ETAPES_VOYAGE[rang] ?? ETAPES_VOYAGE[0];
  const visibles = unites.filter((u) => u.entree.etape === nom);
  return (
    <Cadre onglet="parcours" titre="Parcours">
      <div className="grid grid-cols-2 gap-3">
        <Bouton variante="secondaire" icone="conjugaison" onClick={() => { window.location.hash = '#/atelier'; }}>Conjuguer</Bouton>
        <Bouton variante="secondaire" icone="cahier" onClick={() => { window.location.hash = '#/cahier'; }}>Mon cahier</Bouton>
        <Bouton variante="secondaire" icone="notions" onClick={() => { window.location.hash = '#/notions'; }}>Notions</Bouton>
        <Bouton variante="secondaire" icone="chercher" onClick={() => { window.location.hash = '#/recherche'; }}>Chercher</Bouton>
      </div>
      {positionnement && <a href="#/positionnement" className="flex min-h-11 items-center gap-2 font-semibold text-action"><Icone nom="boussole" taille="petite" /><span className="underline">Me situer avec un test</span></a>}
      <section aria-label={`Étape ${nom}`}>
        <div className="overflow-hidden rounded-carte bg-surface">
          <Paysage etape={nom} />
          <BandeauZellige motif={decor.motif} className="h-7" />
          <div className="flex items-center justify-between p-2">
            <BoutonIcone icone="precedent" nom="Étape précédente" disabled={rang === 0} onClick={() => setEtape(rang - 1)} />
            <div className="text-center">
              <h2 className="text-titre2 font-bold">{nom}</h2>
              <p className="text-petit text-doux">Étape {rang + 1} sur {ETAPES_VOYAGE.length} · niveau {visibles[0]?.entree.niveau}</p>
            </div>
            <BoutonIcone icone="suivant" nom="Étape suivante" disabled={rang === ETAPES_VOYAGE.length - 1} onClick={() => setEtape(rang + 1)} />
          </div>
        </div>
        <div className="mt-4">
          <Chemin
            onOuvrir={(id) => { window.location.hash = `#/unite/${id}`; }}
            unites={visibles.map((u) => ({ id: u.entree.id, nom: typographier(u.entree.titre), note: note(u, unites[unites.indexOf(u) - 1]), etat: u.etat, carreaux: u.carreaux, etoiles: etoiles.get(u.entree.id)?.nombre ?? 0 }))}
          />
        </div>
      </section>
    </Cadre>
  );
}
