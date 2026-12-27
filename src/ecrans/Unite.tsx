import { useEffect, useState } from 'react';
import { ecrireNote, noteSur20, resteARattraper } from '../domaine/bilan.ts';
import { ecoutesUnite, estFaite, type LeconSituee } from '../domaine/contenu.ts';
import { testsDe } from '../domaine/parcours.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireRecompenses, type Recompenses } from '../donnees/suivi.ts';
import { Etoiles } from '../ui/composants/Etoiles.tsx';
import { estJouable } from '../donnees/sons.ts';
import { lireJournal } from '../donnees/progression.ts';
import { commencerBilan, commencerDefi, commencerRattrapage, commencerRenfort, commencerSeance, lireSituation, type Situation } from '../donnees/seances.ts';
import type { Evenement } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone, type NomIcone } from '../ui/composants/Icone.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { microPossible } from '../ui/micro.ts';

const RETOUR = { nom: 'Parcours', route: '#/parcours' } as const;

function Ligne({ icone, pleine = false, titre, detail, onClick }: { icone: NomIcone; pleine?: boolean; titre: string; detail: string; onClick?: () => void }) {
  return (
    <li>
      <button type="button" disabled={!onClick} onClick={onClick} className="flex min-h-16 w-full items-center gap-4 text-left disabled:cursor-default">
        <span className={pleine ? 'text-action' : 'text-doux'}><Icone nom={icone} pleine={pleine} /></span>
        <span className="flex-1">
          <span className="block font-semibold">{typographier(titre)}</span>
          <span className="block text-petit text-doux">{detail}</span>
        </span>
        {onClick && <span className="text-doux"><Icone nom="suivant" taille="petite" /></span>}
      </button>
    </li>
  );
}

export function Unite({ id }: { id: string }) {
  const { base, ctx, contenu, reglages } = useOutils();
  const [lu, setLu] = useState<{ s: Situation; journal: Evenement[]; r: Recompenses } | 'erreur' | null>(null);
  const [occupe, setOccupe] = useState(false);
  useEffect(() => {
    void Promise.all([lireSituation(base, ctx, contenu), lireJournal(base), lireRecompenses(base, ctx, contenu)]).then(([s, journal, r]) => setLu({ s, journal, r }), () => setLu('erreur'));
  }, [base, ctx, contenu]);

  if (lu === null) return <Cadre onglet="parcours" titre="Unité" retour={RETOUR}><Etat type="chargement" titre="Préparation" /></Cadre>;
  const u = lu === 'erreur' ? undefined : lu.s.unites.find((x) => x.entree.id === id);
  if (lu === 'erreur' || !u) return <Cadre onglet="parcours" titre="Unité" retour={RETOUR}><Etat type="erreur" titre="Unité illisible" detail="Ta progression n’a pas changé." action="Revenir au parcours" onAction={() => { aller('#/parcours'); }} /></Cadre>;

  const { s, journal, r } = lu;
  const maitrise = r.etoiles.get(id);
  const fragiles = maitrise?.fragiles ?? [];
  const tests = testsDe(journal, id);
  const meilleure = Math.max(...tests.map(noteSur20));
  const aRattraper = resteARattraper(contenu, journal, id);
  const audibles = ecoutesUnite(contenu, id).length;
  const culture = contenu.presentations.get(id)?.note_culturelle;
  const situation = contenu.situations.get(id);
  const accessible = u.etat !== 'avenir' && u.etat !== 'verrouillee';
  const finie = u.faites === u.lecons.length;
  const lancer = async (preparer: () => Promise<unknown>) => {
    setOccupe(true);
    try {
      if (await preparer()) aller('#/seance');
    } catch {
      setLu('erreur');
    } finally {
      setOccupe(false);
    }
  };
  const bilan = () => void lancer(() => commencerBilan(base, ctx, contenu, id));
  const defi = () => void lancer(() => commencerDefi(base, ctx, contenu, id));
  const suivante = s.lecon?.unite.id === id ? s.lecon : null;
  const ouvrirLecon = (l: LeconSituee) =>
    s.avancement.terminees.has(l.lecon.id) || estFaite(s.avancement, l)
      ? () => void lancer(() => commencerSeance(base, ctx, contenu, { minutes: 15, lecon_id: l.lecon.id, jouable: estJouable, micro: microPossible() }))
      : l === suivante ? () => void lancer(() => commencerSeance(base, ctx, contenu, { minutes: reglages.minutes_seance, continuer: true, jouable: estJouable, micro: microPossible() })) : undefined;

  const principale = !accessible ? null
    : suivante ? <Bouton chargement={occupe} onClick={ouvrirLecon(suivante)}>{s.commencee ? 'Continuer la leçon' : `Commencer la leçon ${suivante.rang}`}</Bouton>
    : aRattraper ? <Bouton chargement={occupe} onClick={() => void lancer(() => commencerRattrapage(base, ctx, contenu, id))}>Revoir mes erreurs</Bouton>
    : !u.bilan ? <Bouton chargement={occupe} onClick={bilan}>Passer le bilan</Bouton>
    : u.defi === false ? <Bouton chargement={occupe} onClick={defi}>Jouer le défi final</Bouton> : null;

  return (
    <Cadre onglet="parcours" titre={typographier(u.entree.titre)} retour={RETOUR} action={principale}>
      <div className="flex items-center gap-4">
        <Zellige poses={u.carreaux} eteint={!accessible} className="size-24 shrink-0" />
        <div>
          <p className="text-petit font-semibold text-doux">{u.entree.etape} · unité {u.entree.numero}</p>
          <p className="text-titre3">{typographier(u.entree.objectif)}</p>
          {maitrise && maitrise.nombre > 0 && <Etoiles nombre={maitrise.nombre} />}
        </div>
      </div>

      {u.etat === 'avenir' && <Carte><p className="font-semibold">Cette unité est encore en préparation.</p><p className="text-doux">Elle apparaîtra ici avec une mise à jour, sans toucher à ta progression.</p></Carte>}
      {u.etat === 'verrouillee' && <Carte><p className="flex items-center gap-2 font-semibold"><Icone nom="verrou" taille="petite" /> Unité verrouillée</p><p className="text-doux">Elle s’ouvre avec 16 sur 20 au bilan de l’unité précédente.</p></Carte>}

      {accessible && (
        <>
          {fragiles.length > 0 && (
            <Carte>
              <p className="font-semibold">{fragiles.length} élément{fragiles.length > 1 ? 's' : ''} s’efface{fragiles.length > 1 ? 'nt' : ''} de ta mémoire</p>
              <p className="text-doux">Une courte révision fera remonter tes étoiles.</p>
              <Bouton variante="secondaire" icone="reviser" className="mt-3" disabled={occupe} onClick={() => void lancer(() => commencerRenfort(base, ctx, contenu, fragiles, id))}>Raviver cette unité</Bouton>
            </Carte>
          )}
          <section>
            <h2 className="text-titre3 font-bold">Leçons</h2>
            <ol className="divide-y divide-trait">
              {u.lecons.map((l) => {
                const suivie = s.avancement.terminees.has(l.lecon.id);
                const detail = suivie ? 'Terminée · toucher pour la refaire' : u.bilan ? 'Déjà connue · toucher pour la suivre' : l === suivante ? `${l.lecon.duree_min} min environ` : 'Après la leçon précédente';
                return <Ligne key={l.lecon.id} icone={suivie || u.bilan ? 'juste' : l === suivante ? 'lire' : 'verrou'} pleine={suivie || u.bilan} titre={`${l.rang}. ${l.lecon.titre}`} detail={detail} onClick={occupe ? undefined : ouvrirLecon(l)} />;
              })}
            </ol>
          </section>
          {audibles > 0 && (
            <section>
              <h2 className="text-titre3 font-bold">Pour l’oreille</h2>
              <ul><Ligne icone="ecouter" titre={`Écouter ${audibles} phrases`} detail="Dites par des Marocains" onClick={() => aller(`#/ecoute/${id}`)} /></ul>
            </section>
          )}
          <section>
            <h2 className="text-titre3 font-bold">Pour finir</h2>
            <ul className="divide-y divide-trait">
              <Ligne
                icone={u.bilan ? 'juste' : 'bilan'} pleine={u.bilan} titre={finie ? 'Bilan sur 20' : 'Je connais déjà : passer le bilan'}
                detail={tests.length > 0 ? `Meilleure note : ${ecrireNote(meilleure)} sur 20` : u.bilan ? 'Acquis avec le test de positionnement' : finie ? '20 questions, réussi à partir de 16' : 'Avec 16 sur 20, les leçons sont dispensées'}
                onClick={occupe ? undefined : bilan}
              />
              {situation && <Ligne icone={u.defi ? 'juste' : finie ? 'defi' : 'verrou'} pleine={u.defi === true} titre={`Défi final : ${situation.titre}`} detail={u.defi ? 'Réussi · toucher pour rejouer' : finie ? 'Une conversation où tes réponses comptent' : 'Après les leçons'} onClick={finie && !occupe ? defi : undefined} />}
            </ul>
            {s.enCours && <p className="mt-2 text-petit text-doux">Commencer ici remplace ta séance en cours. Tes réponses restent enregistrées.</p>}
          </section>
          {finie && culture && <Carte><h2 className="mb-1 text-titre3 font-bold">{typographier(culture.titre)}</h2><p>{typographier(culture.texte)}</p></Carte>}
        </>
      )}
    </Cadre>
  );
}
