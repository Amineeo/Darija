import { useEffect, useState } from 'react';
import { lireSituation, type Situation } from '../donnees/seances.ts';
import type { Reglages } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { VUES } from '../ui/composants/Phrase.tsx';
import { Releve } from '../ui/composants/Progres.tsx';
import { Interrupteur, Segments } from '../ui/composants/Saisies.tsx';
import { Carte } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';
import { Dirhams, LienListe, Niveau, pluriel, useRecompenses } from './suivi.tsx';

function Reglage<C extends keyof Reglages>({ cle, nom, detail, options }: { cle: C; nom: string; detail?: string; options: readonly { valeur: Reglages[C] & (string | number); texte: string }[] }) {
  const { reglages, regler } = useOutils();
  return (
    <div>
      <h3 className="font-semibold">{nom}</h3>
      {detail && <p className="mb-1 text-petit text-doux">{detail}</p>}
      <Segments nom={nom} options={options} valeur={reglages[cle] as Reglages[C] & (string | number)} onChange={(v) => regler({ [cle]: v })} />
    </div>
  );
}
const nombres = (liste: readonly number[], suffixe = '') => liste.map((valeur) => ({ valeur, texte: `${valeur}${suffixe}` }));

export function Moi() {
  const { base, ctx, contenu, reglages, regler } = useOutils();
  const [s, setS] = useState<Situation | null>(null);
  const { lu } = useRecompenses();
  const r = lu === 'erreur' ? null : lu;
  useEffect(() => {
    // En cas d'échec, les réglages restent utilisables : seul le relevé manque.
    void lireSituation(base, ctx, contenu).then(setS, () => undefined);
  }, [base, ctx, contenu]);

  return (
    <Cadre onglet="moi" titre="Moi">
      {lu === null && <div data-attente className="h-48 rounded-carte bg-surface" />}
      {r && (
        <Carte>
          <Niveau niveau={r.niveau} />
          <div className="mt-3"><Dirhams nombre={r.bourse.solde} /></div>
        </Carte>
      )}
      <nav aria-label="Mon suivi" className="divide-y divide-trait">
        <LienListe route="#/statistiques" icone="statistiques" nom="Statistiques" detail="Mots connus, souvenir, points faibles" />
        <LienListe route="#/bilan-mois" icone="mois" nom="Bilan du mois" detail={s?.avantBilan === 0 ? 'Prêt à lire' : 'Compétences, priorités et export'} />
        <LienListe route="#/badges" icone="badge" nom="Badges et records" {...(r ? { detail: pluriel([...r.badges.transversaux, ...r.badges.unites].filter((b) => b.rang > 0).length, 'badge') } : {})} />
        <LienListe route="#/carnet" icone="carnet" nom="Carnet de voyage" detail="Étapes, souvenirs et tampons" />
        <LienListe route="#/decors" icone="decor" nom="Décors" detail="Couleurs, motifs et tampons" />
      </nav>
      {s && (
        <Carte>
          <Releve
            lignes={[
              { nom: 'Points', valeur: s.points.toLocaleString('fr-FR') },
              { nom: 'Leçons terminées', valeur: String(s.avancement.terminees.size) },
              { nom: 'Meilleure série', valeur: `${s.serie.record} ${s.serie.record > 1 ? 'jours' : 'jour'}` },
              { nom: 'Jours de gel ce mois-ci', valeur: `${s.serie.gels_restants} sur 2` },
            ]}
          />
          <p className="mt-2 text-petit text-doux">Un jour de gel protège ta série quand tu manques une journée.</p>
        </Carte>
      )}
      <a href="#/donnees" className="flex min-h-14 items-center justify-between rounded-moyen border-2 border-contour bg-surface px-5 font-bold">Sauvegarder ou restaurer</a>
      <a href="#/enregistrer" className="flex min-h-14 items-center justify-between rounded-moyen border-2 border-contour bg-surface px-5 font-bold">Enregistrer une voix</a>

      <section className="space-y-5">
        <h2 className="text-titre2 font-bold">Rythme</h2>
        <Reglage cle="minutes_par_jour" nom="Temps par jour" detail="Limite les révisions proposées." options={nombres([10, 15, 30, 45], ' min')} />
        <Reglage cle="nouveaux_par_jour" nom="Nouveaux mots par jour" options={nombres([3, 5, 7, 10, 14])} />
        <Reglage cle="retention" nom="Niveau de mémorisation visé" detail="Plus il est haut, plus les révisions sont fréquentes." options={[0.8, 0.85, 0.9, 0.95].map((valeur) => ({ valeur, texte: `${Math.round(valeur * 100)} %` }))} />
      </section>

      <section className="space-y-5">
        <h2 className="text-titre2 font-bold">Affichage</h2>
        <Reglage cle="ecriture" nom="Écriture" options={[{ valeur: 'les_deux', texte: 'Les deux' }, { valeur: 'arabe', texte: 'Arabe' }, { valeur: 'latin', texte: 'Latin' }]} />
        <Reglage cle="vue" nom="Couleurs des mots" options={VUES} />
        <Reglage cle="taille" nom="Taille du texte" options={[{ valeur: 'normale', texte: 'Normale' }, { valeur: 'grande', texte: 'Grande' }, { valeur: 'tres_grande', texte: 'Très grande' }]} />
        <div>
          <Interrupteur nom="Mode silencieux" detail="Sans son ni micro" actif={reglages.silencieux} onChange={(silencieux) => regler({ silencieux })} />
          <Interrupteur nom="Réduire les animations" actif={reglages.animations_reduites} onChange={(animations_reduites) => regler({ animations_reduites })} />
        </div>
      </section>

      <section className="space-y-2 text-petit">
        <h2 className="text-titre2 font-bold">À propos</h2>
        <p>Application personnelle, gratuite et sans publicité. Rien n’est envoyé sur Internet : ta progression reste sur cet appareil.</p>
        <p>
          Une partie du contenu est adaptée de DODa (Darija Open Dataset), par Aissam Outchakoucht et Hamza Es-Samaali, sous licence{' '}
          <a className="inline-flex min-h-11 items-center underline" href="https://creativecommons.org/licenses/by-nc/4.0/deed.fr">CC BY-NC 4.0</a>
          {' '}: graphies unifiées, traductions françaises, prénoms et lieux changés.
        </p>
        <p>
          Voix : extraits de DODa-audio (Moroccan Darija Speech Dataset, AtlasIA, 2025), sept voix marocaines, licence MIT. Volume réglé et silences coupés. Merci à Mahmoud Bidry, Youssef Zaidoune et à la communauté AtlasIA.
        </p>
        <p>Polices Alexandria et Noto Kufi Arabic (SIL OFL 1.1). Icônes Phosphor (MIT).</p>
      </section>
    </Cadre>
  );
}
