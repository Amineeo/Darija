import { useEffect, useMemo, useState } from 'react';
import { avancement } from '../domaine/contenu.ts';
import { suivreLectures } from '../domaine/lecture.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireJournal } from '../donnees/progression.ts';
import type { Evenement } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { BoutonIcone } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { aller, useOutils } from '../ui/contexte.ts';

export function Lire() {
  const { base, contenu } = useOutils();
  const [journal, setJournal] = useState<Evenement[] | 'erreur' | null>(null);
  useEffect(() => {
    void lireJournal(base).then(setJournal, () => setJournal('erreur'));
  }, [base]);
  const suivies = useMemo(() => (Array.isArray(journal) ? suivreLectures(contenu, avancement(journal), journal) : []), [contenu, journal]);

  if (journal === null) return <Cadre onglet="lire" titre="Lire"><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (journal === 'erreur') return <Cadre onglet="lire" titre="Lire"><Etat type="erreur" titre="Progression illisible" detail="Ta progression n’a pas changé." action="Réessayer" onAction={() => window.location.reload()} /></Cadre>;
  const unites = contenu.unites.filter((u) => suivies.some((s) => s.lecture.unite_id === u.id));
  const aucune = !suivies.some((s) => s.ouverte);
  return (
    <Cadre onglet="lire" titre="Lire" coin={<BoutonIcone icone="chercher" nom="Chercher un mot" onClick={() => aller('#/recherche')} />}>
      <p>{aucune ? 'Ta première lecture s’ouvre à la fin des leçons de l’unité 1.' : 'Lire, toucher un mot pour l’aide, puis répondre à quelques questions.'}</p>
      {unites.map((u) => {
        const siennes = suivies.filter((s) => s.lecture.unite_id === u.id);
        const ouverte = siennes.some((s) => s.ouverte);
        return (
          <section key={u.id}>
            <h2 className="text-petit font-semibold text-doux">Unité {u.numero} · {typographier(u.titre)}</h2>
            <Carte className="mt-2 py-1">
              {ouverte ? (
                <ul className="divide-y divide-trait">
                  {siennes.map(({ lecture, meilleur }) => (
                    <li key={lecture.id}>
                      <button type="button" onClick={() => aller(`#/lire/${lecture.id}`)} className="flex min-h-18 w-full items-center gap-4 text-left">
                        <span className={meilleur ? 'text-action' : 'text-doux'}><Icone nom={meilleur ? 'juste' : lecture.genre === 'dialogue' ? 'defi' : 'lire'} pleine={meilleur !== null} /></span>
                        <span className="flex-1">
                          <span className="block font-semibold">{typographier(lecture.titre)}</span>
                          <span className="block text-petit text-doux">{lecture.genre === 'dialogue' ? 'Dialogue' : 'Texte'} · {meilleur ? `lu, ${meilleur.justes} sur ${meilleur.total}` : 'à lire'}</span>
                        </span>
                        <span className="text-doux"><Icone nom="suivant" taille="petite" /></span>
                      </button>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="flex min-h-14 items-center gap-4 text-doux"><Icone nom="verrou" /> Un dialogue et un texte, après les leçons</p>
              )}
            </Carte>
          </section>
        );
      })}
    </Cadre>
  );
}
