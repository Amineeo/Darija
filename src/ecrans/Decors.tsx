import { useState } from 'react';
import { ARTICLES, refusAchat, tamponDe, type Article, type Motif } from '../domaine/boutique.ts';
import { acheter, choisirDecor, type Recompenses } from '../donnees/suivi.ts';
import { ETAPES_VOYAGE } from '../schemas/index.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Panneau } from '../ui/composants/Panneaux.tsx';
import { Tampon } from '../ui/composants/Voyage.tsx';
import { BandeauZellige, Zellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';
import { Dirhams, EcranSuivi, nombre, useRecompenses } from './suivi.tsx';

const GENRES = [
  { genre: 'theme', titre: 'Couleurs', detail: 'Les fonds et les carreaux. Les couleurs de grammaire ne changent pas.' },
  { genre: 'motif', titre: 'Motifs', detail: 'Le bandeau des étapes et du carnet.' },
  { genre: 'tampon', titre: 'Tampons du carnet', detail: 'Un par étape, une fois une unité de l’étape réussie.' },
] as const;

function Apercu({ a, obtenu }: { a: Article; obtenu: boolean }) {
  // `data-decor` sur l'aperçu seul : il montre les vraies couleurs du thème.
  if (a.genre === 'theme') return <span data-decor={a.id.slice(6)} className="grid h-24 w-full place-items-center rounded-moyen bg-fond"><Zellige poses={8} className="size-18" /></span>;
  if (a.genre === 'motif') return <span className="block w-full overflow-hidden rounded-moyen"><BandeauZellige motif={a.id.slice(6) as Motif} className="h-24" /></span>;
  const etape = ETAPES_VOYAGE.find((e) => tamponDe(e) === a.id) ?? ETAPES_VOYAGE[0];
  return <Tampon etape={etape} obtenu={obtenu} />;
}

export function Decors() {
  const { base, ctx, contenu, redecorer } = useOutils();
  const { lu, relire } = useRecompenses();
  const [choisi, setChoisi] = useState<Article | null>(null);
  const [message, setMessage] = useState<{ texte: string; echec?: boolean } | null>(null);
  const [occupe, setOccupe] = useState(false);

  const agir = async (action: () => Promise<string | null>) => {
    setOccupe(true);
    try {
      const texte = await action();
      setMessage(texte ? { texte } : null);
      setChoisi(null);
      await Promise.all([relire(), redecorer()]);
    } catch {
      setMessage({ texte: 'L’enregistrement a échoué. Rien n’a été dépensé.', echec: true });
    } finally {
      setOccupe(false);
    }
  };
  const payer = (a: Article) => agir(async () => ((await acheter(base, ctx, contenu, a.id)) ? 'Cet achat n’est plus possible.' : `« ${a.nom} » est à toi.`));

  const etat = (a: Article, { bourse: b, unites }: Recompenses) => {
    const actif = a.id === `theme-${b.theme}` || a.id === `motif-${b.motif}`;
    if (actif) return { texte: 'Choisi', actif, action: undefined };
    if (b.possedes.has(a.id)) return a.genre === 'tampon' ? { texte: 'Dans le carnet', actif: false, action: undefined } : { texte: 'Choisir', actif: false, action: () => void agir(async () => { await choisirDecor(base, ctx, a.id); return null; }) };
    const refus = refusAchat(a.id, b, unites);
    return { texte: refus === 'etape' ? 'Étape à venir' : `${a.prix} dirhams`, actif: false, action: refus === 'etape' ? undefined : () => { setMessage(null); setChoisi(a); } };
  };

  return (
    <EcranSuivi titre="Décors" lu={lu} coin={(r) => <Dirhams nombre={r.bourse.solde} />}>
      {(r) => (
        <>
          <p className="text-doux">Les dirhams viennent des quêtes : 10 pour une quête du jour, 40 pour celle de la semaine. Ils n’achètent que des décors.</p>
          {message && <p role={message.echec ? 'alert' : 'status'} className={`font-semibold ${message.echec ? 'text-revoir' : 'text-action'}`}>{message.texte}</p>}
          {GENRES.map((g) => (
            <section key={g.genre}>
              <h2 className="text-titre2 font-bold">{g.titre}</h2>
              <p className="mb-3 text-petit text-doux">{g.detail}</p>
              <ul className="grid grid-cols-2 gap-3">
                {ARTICLES.filter((a) => a.genre === g.genre).map((a) => {
                  const e = etat(a, r);
                  return (
                    <li key={a.id}>
                      <button type="button" disabled={!e.action || occupe} aria-pressed={a.genre === 'tampon' ? undefined : e.actif} onClick={e.action} className={`flex h-full w-full flex-col items-center gap-1 rounded-grand border-2 bg-surface p-3 text-center disabled:cursor-default ${e.actif ? 'border-action' : 'border-trait'}`}>
                        <span aria-hidden="true" className="grid w-full place-items-center"><Apercu a={a} obtenu={r.bourse.possedes.has(a.id)} /></span>
                        <span className="mt-1 font-semibold">{a.genre === 'tampon' ? a.nom.replace('Tampon de ', '') : a.nom}</span>
                        <span className={`flex items-center gap-1 text-petit ${e.actif ? 'font-bold text-action' : 'text-doux'}`}>{e.actif && <Icone nom="coche" taille="petite" />}{e.texte}</span>
                      </button>
                    </li>
                  );
                })}
              </ul>
            </section>
          ))}
          {choisi && (
            <Panneau nom="Achat">
              <h2 className="text-titre2 font-bold">{choisi.nom}</h2>
              {r.bourse.solde >= choisi.prix
                ? <p className="mt-1">{nombre(choisi.prix)} dirhams. Il t’en restera {nombre(r.bourse.solde - choisi.prix)}.</p>
                : <p className="mt-1">Il te manque {nombre(choisi.prix - r.bourse.solde)} dirhams. Tes prochaines quêtes les rapporteront.</p>}
              <div className="mt-4 space-y-2">
                {r.bourse.solde >= choisi.prix && <Bouton chargement={occupe} onClick={() => void payer(choisi)}>Obtenir</Bouton>}
                <Bouton variante="discret" className="w-full" onClick={() => setChoisi(null)}>Fermer</Bouton>
              </div>
            </Panneau>
          )}
        </>
      )}
    </EcranSuivi>
  );
}
