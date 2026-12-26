import { useState } from 'react';
import { etapeVisitee, tamponDe } from '../domaine/boutique.ts';
import { typographier } from '../domaine/phrase.ts';
import { ETAPES_VOYAGE } from '../schemas/index.ts';
import { BoutonIcone } from '../ui/composants/Bouton.tsx';
import { Etoiles } from '../ui/composants/Etoiles.tsx';
import { Carte } from '../ui/composants/Structure.tsx';
import { Paysage, Tampon } from '../ui/composants/Voyage.tsx';
import { BandeauZellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';
import { EcranSuivi, pluriel, useRecompenses } from './suivi.tsx';

export function Carnet() {
  const { contenu, decor } = useOutils();
  const { lu } = useRecompenses();
  const [page, setPage] = useState<number | null>(null);
  return (
    <EcranSuivi titre="Carnet de voyage" lu={lu}>
      {({ unites, etoiles, bourse }) => {
        const ici = unites.find((u) => u.etat === 'encours') ?? unites.findLast((u) => u.etat === 'terminee') ?? unites[0];
        const rang = page ?? Math.max(0, ETAPES_VOYAGE.findIndex((e) => e === ici?.entree.etape));
        const etape = ETAPES_VOYAGE[rang] ?? ETAPES_VOYAGE[0];
        const siennes = unites.filter((u) => u.entree.etape === etape);
        const faites = siennes.filter((u) => u.bilan);
        const visitee = etapeVisitee(unites, etape);
        const tampon = bourse.possedes.has(tamponDe(etape));
        const mots = faites.flatMap((u) => u.lecons).reduce((n, l) => n + l.lecon.nouveaux.filter((id) => contenu.mots.has(id)).length, 0);
        return (
          <>
            <div className="overflow-hidden rounded-carte bg-surface">
              <Paysage etape={etape} />
              <BandeauZellige motif={decor.motif} className="h-7" />
              <div className="flex items-center justify-between p-2">
                <BoutonIcone icone="precedent" nom="Page précédente" disabled={rang === 0} onClick={() => setPage(rang - 1)} />
                <div className="text-center"><h2 className="text-titre2 font-bold">{etape}</h2><p className="text-petit text-doux">Page {rang + 1} sur {ETAPES_VOYAGE.length}</p></div>
                <BoutonIcone icone="suivant" nom="Page suivante" disabled={rang === ETAPES_VOYAGE.length - 1} onClick={() => setPage(rang + 1)} />
              </div>
            </div>
            <div className="flex items-center gap-5">
              <Tampon etape={etape} obtenu={tampon} />
              <div>
                <p className="text-titre3 font-bold">{pluriel(faites.length, 'unité')} sur {siennes.length}</p>
                <p className="text-doux">{faites.length > 0 ? `${pluriel(mots, 'mot')} appris ici` : 'Cette page t’attend.'}</p>
                {!tampon && <a href="#/decors" className="inline-flex min-h-11 items-center font-semibold text-action underline">{visitee ? 'Faire tamponner la page' : 'Voir les décors'}</a>}
              </div>
            </div>
            {faites.map((u) => {
              const souvenir = contenu.presentations.get(u.entree.id)?.note_culturelle;
              return (
                <Carte key={u.entree.id}>
                  <div className="flex items-center justify-between gap-3">
                    <h3 className="text-titre3 font-bold">{typographier(u.entree.titre)}</h3>
                    <Etoiles nombre={etoiles.get(u.entree.id)?.nombre ?? 0} />
                  </div>
                  <p className="text-petit text-doux">{typographier(u.entree.objectif)}</p>
                  {souvenir && <div className="mt-3 border-l-4 border-soleil pl-3"><p className="font-semibold">{typographier(souvenir.titre)}</p><p>{typographier(souvenir.texte)}</p></div>}
                </Carte>
              );
            })}
          </>
        );
      }}
    </EcranSuivi>
  );
}
