import { useCallback, useEffect, useState } from 'react';
import type { Contenu } from '../domaine/contenu.ts';
import { expliquerSuspension } from '../domaine/file.ts';
import { MS_JOUR_VALIDE } from '../domaine/recompenses.ts';
import { commencerBilan, commencerDefi, commencerSeance, lireSituation, type Situation } from '../donnees/seances.ts';
import { demanderStockagePersistant } from '../donnees/fichiers.ts';
import { validerQuetes } from '../donnees/quetes.ts';
import { GAINS } from '../domaine/quetes.ts';
import { estJouable, telechargerSons, useSons } from '../donnees/sons.ts';
import { pretHorsLigne, useEtatPwa } from '../pwa/etat.ts';
import { typographier } from '../domaine/phrase.ts';
import type { Reglages } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Quete, Serie } from '../ui/composants/Progres.tsx';
import { Interrupteur, Segments } from '../ui/composants/Saisies.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';
import { microPossible } from '../ui/micro.ts';

const DUREES = [3, 5, 10, 15].map((valeur) => ({ valeur: valeur as Reglages['minutes_seance'], texte: `${valeur} min` }));
const pluriel = (n: number, mot: string) => `${n} ${mot}${n > 1 ? 's' : ''}`;
const installee = () => window.matchMedia?.('(display-mode: standalone)').matches ?? false;

/** Une seule tentative par unité et par ouverture de l'application : le bouton de l'unité prend le relais. */
const precharges = new Set<string>();

export function Aujourdhui() {
  const { base, ctx, contenu, entier, reglages, regler } = useOutils();
  const pret = pretHorsLigne(useEtatPwa());
  const { lu: sonsLus, gardes } = useSons();
  const [s, setS] = useState<Situation | 'erreur' | null>(null);
  const [occupe, setOccupe] = useState(false);
  const [vide, setVide] = useState(false);

  const lire = useCallback(() => validerQuetes(base, ctx, contenu).then(() => lireSituation(base, ctx, contenu)).then(setS, () => setS('erreur')), [base, ctx, contenu]);
  // Le quota réglé change ce qui est proposé.
  useEffect(() => void lire(), [lire, reglages]);

  // L'accueil affiché, le reste du contenu arrive : aucun autre écran n'attendra.
  const affiche = s !== null;
  useEffect(() => {
    if (!affiche) return;
    const attente = setTimeout(() => void entier().catch(() => undefined), 200);
    return () => clearTimeout(attente);
  }, [affiche, entier]);

  // Les unités étudiées, que les révisions reprennent, et la suivante : prêtes avant un départ sans réseau.
  const courante = s !== null && s !== 'erreur' ? s.unites.findIndex((u) => u.entree.id === s.unite?.entree.id) : -1;
  const sons = s !== null && s !== 'erreur' && courante >= 0 ? s.unites.slice(0, courante + 2).flatMap((u) => contenu.sons.get(u.entree.id) ?? []) : [];
  const manquants = sons.filter((c) => !gardes.has(c)).length;
  useEffect(() => {
    const unite = contenu.unites[courante]?.id;
    if (!pret || !sonsLus || !unite || precharges.has(unite) || manquants === 0 || !navigator.onLine) return;
    precharges.add(unite);
    void telechargerSons(sons);
  });

  const lancer = async (preparer: (contenu: Contenu) => Promise<unknown>) => {
    setOccupe(true);
    // Demandé au premier geste utile ; la réponse n'empêche jamais d'étudier.
    void demanderStockagePersistant();
    try {
      if (await preparer(await entier())) window.location.hash = '#/seance';
      else setVide(true);
    } catch {
      setS('erreur');
    } finally {
      setOccupe(false);
    }
  };

  const commencer = (continuer = false) => lancer((tout) => commencerSeance(base, ctx, tout, { minutes: reglages.minutes_seance, continuer, jouable: estJouable, micro: microPossible() }));

  if (s === null) return <Cadre onglet="aujourdhui" titre="Aujourd’hui"><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (s === 'erreur') {
    return <Cadre onglet="aujourdhui" titre="Aujourd’hui"><Etat type="erreur" titre="Séance indisponible" detail="Ta progression n’a pas changé." action="Réessayer" onAction={() => void lire()} /></Cadre>;
  }

  const { enCours, file, lecon, permise, dues, unite, finale } = s;
  const lancerFinale = () => void lancer((tout) => (finale === 'bilan' ? commencerBilan : commencerDefi)(base, ctx, tout, unite?.entree.id ?? ''));
  const nomFinale = finale === 'bilan' ? 'Passer le bilan de l’unité' : 'Jouer le défi final';
  const minutes = Math.floor(s.serie.ms_du_jour / 60_000);

  const action = enCours ? (
    <>
      <Bouton onClick={() => { window.location.hash = '#/seance'; }}>Reprendre ma séance</Bouton>
      <Bouton variante="discret" className="w-full" disabled={occupe} onClick={() => void commencer()}>En préparer une nouvelle</Bouton>
    </>
  ) : finale && dues === 0 ? (
    <>
      <Bouton chargement={occupe} onClick={lancerFinale}>{nomFinale}</Bouton>
      <Bouton variante="discret" className="w-full" disabled={occupe} onClick={() => void commencer()}>Réviser librement</Bouton>
    </>
  ) : (
    <>
      <Bouton chargement={occupe} onClick={() => void commencer()}>{permise || dues > 0 || s.elements === 0 ? 'Commencer ma séance' : 'Réviser librement'}</Bouton>
      {lecon && !permise && <Bouton variante="discret" className="w-full" disabled={occupe} onClick={() => void commencer(true)}>Continuer avec la leçon suivante</Bouton>}
      {finale && <Bouton variante="discret" className="w-full" disabled={occupe} onClick={lancerFinale}>{nomFinale}</Bouton>}
    </>
  );

  return (
    <Cadre
      onglet="aujourdhui"
      titre="Aujourd’hui"
      coin={
        <div className="flex items-center gap-3 whitespace-nowrap">
          <Serie court jours={s.serie.jours} />
          <p className="flex items-center gap-1 font-bold"><span className="text-action"><Icone nom="points" pleine /></span>{s.points.toLocaleString('fr-FR')}<span className="sr-only"> points</span></p>
        </div>
      }
      action={action}
    >
      {unite && (
        <Carte>
          <div className="flex items-center gap-4">
            <Zellige poses={unite.carreaux} className="size-24 shrink-0" />
            <div className="min-w-0">
              <p className="text-petit font-semibold text-doux">{unite.entree.etape} · {unite.entree.titre}</p>
              {lecon ? (
                <>
                  <h2 className="text-titre2 font-bold">{lecon.lecon.titre}</h2>
                  <p className="text-petit text-doux">Leçon {lecon.rang} sur {lecon.total}{s.commencee ? ', commencée' : ''}</p>
                </>
              ) : (
                <h2 className="text-titre2 font-bold">{finale === 'bilan' ? 'Bilan de l’unité' : finale === 'defi' ? 'Défi final' : 'Unité terminée'}</h2>
              )}
            </div>
          </div>
          <p className="mt-3">
            {finale === 'bilan' ? 'Les leçons sont faites. 20 questions, et l’unité suivante s’ouvre à partir de 16 sur 20.' : finale === 'defi' ? unite.entree.objectif : !lecon ? 'La suite du parcours arrive. En attendant, tes révisions continuent.' : permise ? lecon.lecon.objectif : 'La leçon suivante t’attend demain, pour laisser le temps de mémoriser.'}
          </p>
        </Carte>
      )}

      {s.elements === 0 && s.positionnement && !enCours && <a href="#/positionnement" className="flex min-h-14 items-center gap-3 rounded-moyen border-2 border-contour bg-surface px-4 font-semibold"><span className="text-action"><Icone nom="boussole" /></span>J’ai déjà des bases : me situer</a>}
      {s.avantBilan === 0 && <a href="#/bilan-mois" className="flex min-h-14 items-center gap-3 rounded-moyen border-2 border-contour bg-surface px-4 font-semibold"><span className="text-action"><Icone nom="mois" /></span>Ton bilan des 30 jours est prêt</a>}

      <div>
        <p className="font-semibold">{dues > 0 ? `${pluriel(dues, 'élément')} à réviser` : 'Aucune révision en attente'}</p>
        <p className="text-doux">
          {pluriel(s.motsDuJour, 'nouveau mot').replace('nouveau mots', 'nouveaux mots')} sur {reglages.nouveaux_par_jour} aujourd’hui
          {s.serie.validee ? ' · journée validée' : ` · ${minutes} min sur ${MS_JOUR_VALIDE / 60_000} pour ta série`}
        </p>
        {file.suspension?.raison === 'retard' && <p className="mt-1">{expliquerSuspension(file.suspension)}</p>}
        {vide && <p role="status" className="mt-1 font-semibold">Rien à préparer pour l’instant. Commence une leçon.</p>}
      </div>

      <section>
        <h2 className="text-titre3 font-bold">Quêtes du jour</h2>
        {s.quetes.jour.map((q) => <Quete key={q.id} texte={typographier(q.texte)} valeur={q.valeur} total={q.total} gain={GAINS.jour} />)}
        <h2 className="mt-3 text-titre3 font-bold">Cette semaine</h2>
        <Quete texte={typographier(s.quetes.semaine.texte)} valeur={s.quetes.semaine.valeur} total={s.quetes.semaine.total} gain={GAINS.semaine} />
      </section>

      {!enCours && (
        <div className="space-y-1">
          <Segments nom="Durée de la séance" options={DUREES} valeur={reglages.minutes_seance} onChange={(minutes_seance) => regler({ minutes_seance })} />
          <Interrupteur nom="Mode silencieux" detail={reglages.silencieux ? 'Sans son ni micro. Coupe-le pour écouter et parler.' : 'Écoute, dictée et voix haute au programme'} actif={reglages.silencieux} onChange={(silencieux) => regler({ silencieux })} />
        </div>
      )}

      <div className="space-y-2 text-petit text-doux">
        {s.sauvegarde && <a href="#/donnees" className="flex min-h-11 items-center font-semibold text-action underline">Sauvegarde conseillée : 7 jours d’étude à protéger</a>}
        {pret && <p className="flex items-center gap-1.5"><Icone nom="juste" taille="petite" /> Prêt hors ligne{sonsLus && sons.length > 0 && (manquants === 0 ? ', sons compris' : `, sauf ${pluriel(manquants, 'son')}`)}</p>}
        {s.elements === 0 && !installee() && <p>Sur iPhone, installe d’abord l’application : Partager, puis « Sur l’écran d’accueil ». Commence ensuite depuis son icône.</p>}
      </div>
    </Cadre>
  );
}
