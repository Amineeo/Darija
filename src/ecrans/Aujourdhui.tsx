import { useCallback, useEffect, useState } from 'react';
import { expliquerSuspension } from '../domaine/file.ts';
import { MS_JOUR_VALIDE } from '../domaine/recompenses.ts';
import { commencerSeance, lireSituation, type Situation } from '../donnees/seances.ts';
import { demanderStockagePersistant } from '../donnees/fichiers.ts';
import { useEtatPwa } from '../pwa/etat.ts';
import type { Reglages } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Serie } from '../ui/composants/Progres.tsx';
import { Interrupteur, Segments } from '../ui/composants/Saisies.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';

const DUREES = [3, 5, 10, 15].map((valeur) => ({ valeur: valeur as Reglages['minutes_seance'], texte: `${valeur} min` }));
const pluriel = (n: number, mot: string) => `${n} ${mot}${n > 1 ? 's' : ''}`;
const installee = () => window.matchMedia?.('(display-mode: standalone)').matches ?? false;

export function Aujourdhui() {
  const { base, ctx, contenu, reglages, regler } = useOutils();
  const { pret } = useEtatPwa();
  const [s, setS] = useState<Situation | 'erreur' | null>(null);
  const [occupe, setOccupe] = useState(false);
  const [vide, setVide] = useState(false);

  const lire = useCallback(() => lireSituation(base, ctx, contenu).then(setS, () => setS('erreur')), [base, ctx, contenu]);
  // Le quota réglé change ce qui est proposé.
  useEffect(() => void lire(), [lire, reglages]);

  const commencer = async (continuer = false) => {
    setOccupe(true);
    // Demandé au premier geste utile ; la réponse n'empêche jamais d'étudier.
    void demanderStockagePersistant();
    try {
      const seance = await commencerSeance(base, ctx, contenu, { minutes: reglages.minutes_seance, continuer });
      if (seance) window.location.hash = '#/seance';
      else setVide(true);
    } catch {
      setS('erreur');
    } finally {
      setOccupe(false);
    }
  };

  if (s === null) return <Cadre onglet="aujourdhui" titre="Aujourd’hui"><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (s === 'erreur') {
    return <Cadre onglet="aujourdhui" titre="Aujourd’hui"><Etat type="erreur" titre="Séance indisponible" detail="Ta progression n’a pas changé." action="Réessayer" onAction={() => void lire()} /></Cadre>;
  }

  const { enCours, file, lecon, permise } = s;
  const dues = file.apprentissage.length + file.revisions.length + file.nouveaux.filter((e) => e.variante === 'fr_dar').length;
  const derniere = contenu.lecons.at(-1);
  const affichee = lecon ?? derniere;
  const minutes = Math.floor(s.serie.ms_du_jour / 60_000);

  const action = enCours ? (
    <>
      <Bouton onClick={() => { window.location.hash = '#/seance'; }}>Reprendre ma séance</Bouton>
      <Bouton variante="discret" className="w-full" disabled={occupe} onClick={() => void commencer()}>En préparer une nouvelle</Bouton>
    </>
  ) : (
    <>
      <Bouton chargement={occupe} onClick={() => void commencer()}>{permise || dues > 0 || s.elements === 0 ? 'Commencer ma séance' : 'Réviser librement'}</Bouton>
      {lecon && !permise && <Bouton variante="discret" className="w-full" disabled={occupe} onClick={() => void commencer(true)}>Continuer avec la leçon suivante</Bouton>}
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
      {affichee && (
        <Carte>
          <div className="flex items-center gap-4">
            <Zellige poses={Math.round((s.terminees / affichee.total) * 8)} className="size-24 shrink-0" />
            <div className="min-w-0">
              <p className="text-petit font-semibold text-doux">{affichee.unite.etape} · {affichee.unite.titre}</p>
              {lecon ? (
                <>
                  <h2 className="text-titre2 font-bold">{lecon.lecon.titre}</h2>
                  <p className="text-petit text-doux">Leçon {lecon.rang} sur {lecon.total}{s.commencee ? ', commencée' : ''}</p>
                </>
              ) : (
                <h2 className="text-titre2 font-bold">Unité terminée</h2>
              )}
            </div>
          </div>
          <p className="mt-3">
            {!lecon ? 'La suite du parcours arrive. En attendant, tes révisions continuent.' : permise ? lecon.lecon.objectif : 'La leçon suivante t’attend demain, pour laisser le temps de mémoriser.'}
          </p>
        </Carte>
      )}

      <div>
        <p className="font-semibold">{dues > 0 ? `${pluriel(dues, 'élément')} à réviser` : 'Aucune révision en attente'}</p>
        <p className="text-doux">
          {pluriel(s.motsDuJour, 'nouveau mot').replace('nouveau mots', 'nouveaux mots')} sur {reglages.nouveaux_par_jour} aujourd’hui
          {s.serie.validee ? ' · journée validée' : ` · ${minutes} min sur ${MS_JOUR_VALIDE / 60_000} pour ta série`}
        </p>
        {file.suspension?.raison === 'retard' && <p className="mt-1">{expliquerSuspension(file.suspension)}</p>}
        {vide && <p role="status" className="mt-1 font-semibold">Rien à préparer pour l’instant. Commence une leçon.</p>}
      </div>

      {!enCours && (
        <div className="space-y-1">
          <Segments nom="Durée de la séance" options={DUREES} valeur={reglages.minutes_seance} onChange={(minutes_seance) => regler({ minutes_seance })} />
          <Interrupteur nom="Mode silencieux" detail="Sans son ni micro" actif={reglages.silencieux} onChange={(silencieux) => regler({ silencieux })} />
        </div>
      )}

      <div className="space-y-2 text-petit text-doux">
        {s.sauvegarde && <a href="#/donnees" className="flex min-h-11 items-center font-semibold text-action underline">Sauvegarde conseillée : 7 jours d’étude à protéger</a>}
        {pret && <p className="flex items-center gap-1.5"><Icone nom="juste" taille="petite" /> Prêt hors ligne</p>}
        {s.elements === 0 && !installee() && <p>Sur iPhone, installe d’abord l’application : Partager, puis « Sur l’écran d’accueil ». Commence ensuite depuis son icône.</p>}
      </div>
    </Cadre>
  );
}
