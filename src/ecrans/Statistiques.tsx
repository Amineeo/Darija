import { useCallback, useState } from 'react';
import { pourcent, type Taux } from '../domaine/statistiques.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireStatistiques } from '../donnees/suivi.ts';
import { Barres, Colonnes, type LigneBarre } from '../ui/composants/Graphique.tsx';
import { Segments } from '../ui/composants/Saisies.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { LigneMot, PanneauMot } from './mots.tsx';
import { useLecture } from './lecture.ts';
import { duree, EcranSuivi, jourLong, nombre, pluriel } from './suivi.tsx';

const REUSSITES = [{ valeur: 'themes', texte: 'Thème' }, { valeur: 'notions', texte: 'Notion' }, { valeur: 'verbes', texte: 'Verbe' }, { valeur: 'exercices', texte: 'Exercice' }] as const;
const lignes = (taux: readonly Taux[]): LigneBarre[] => taux.map((t) => ({ cle: t.cle, nom: typographier(t.nom), valeur: t.justes, total: t.total, texte: `${pourcent(t)} %` }));
const MOTS_VISIBLES = 5;

export function Statistiques() {
  const { base, ctx, contenu } = useOutils();
  const { lu } = useLecture(useCallback(() => lireStatistiques(base, ctx, contenu), [base, ctx, contenu]));
  const [vue, setVue] = useState<(typeof REUSSITES)[number]['valeur']>('themes');
  const [mot, setMot] = useState<string | null>(null);
  const [tous, setTous] = useState(false);
  return (
    <EcranSuivi titre="Statistiques" lu={lu}>
      {(s) => {
        if (s.reponses === 0) return <Etat type="vide" titre="Rien à mesurer pour l’instant" detail="Tes statistiques se rempliront dès la première séance." action="Commencer" onAction={() => aller('#/')} />;
        const vus = s.degres.apprentissage + s.degres.fragiles + s.degres.solides + s.degres.connus;
        const degre = (cle: string, nom: string, n: number): LigneBarre => ({ cle, nom, valeur: n, total: Math.max(1, vus), texte: nombre(n) });
        const souvenir = (t: typeof s.retention7) => (t.total === 0 ? 'Pas encore' : `${pourcent(t)} %`);
        const semaines = (j: string, i: number) => (i % 2 === 0 ? String(Number(j.slice(8))) : '');
        const details = s.difficiles.slice(0, tous ? undefined : MOTS_VISIBLES);
        return (
          <div className={`space-y-5 ${mot ? 'pb-80' : ''}`}>
            <dl className="grid grid-cols-3 gap-2 text-center">
              {[['Jours', nombre(s.jours)], ['Temps', duree(s.ms)], ['Réponses', nombre(s.reponses)]].map(([nom, valeur]) => (
                <div key={nom} className="flex flex-col-reverse rounded-grand bg-surface px-1 py-3"><dt className="text-petit text-doux">{nom}</dt><dd className="text-titre3 font-bold">{valeur}</dd></div>
              ))}
            </dl>

            <Carte>
              <h2 className="text-titre3 font-bold">{pluriel(s.degres.connus, 'mot')} connu{s.degres.connus > 1 ? 's' : ''}</h2>
              <p className="mb-3 text-petit text-doux">Un mot est connu quand sa mémoire tient trois semaines. {pluriel(vus, 'mot')} commencé{vus > 1 ? 's' : ''}, {nombre(s.degres.a_decouvrir)} à découvrir.</p>
              <Barres lignes={[degre('connus', 'Connus', s.degres.connus), degre('solides', 'Solides, plus d’une semaine', s.degres.solides), degre('fragiles', 'Fragiles, moins d’une semaine', s.degres.fragiles), degre('apprentissage', 'En apprentissage', s.degres.apprentissage)]} />
            </Carte>

            <Carte>
              <h2 className="text-titre3 font-bold">Souvenir réel</h2>
              <p className="mb-2 text-petit text-doux">Révisions réussies du premier coup. Objectif{'\u00a0'}: {Math.round(s.visee * 100)}{'\u00a0'}%.</p>
              <dl className="grid grid-cols-2 divide-x divide-trait text-center">
                {([['7 jours', s.retention7], ['30 jours', s.retention30]] as const).map(([nom, t]) => (
                  <div key={nom} className="flex flex-col-reverse"><dt className="text-petit text-doux">{nom}<span className="block">{t.total > 0 ? pluriel(t.total, 'révision') : 'Aucune révision'}</span></dt><dd className="text-titre2 font-bold">{souvenir(t)}</dd></div>
                ))}
              </dl>
            </Carte>

            <Carte><Colonnes titre="Temps d’étude, 14 jours" depart={s.temps.length - 1} colonnes={s.temps.map((t, i) => ({ cle: t.jour, repere: semaines(t.jour, i + 1), nom: jourLong(t.jour), valeur: t.ms, texte: duree(t.ms) }))} /></Carte>
            <Carte><Colonnes titre="Révisions prévues, 14 jours" depart={0} colonnes={s.charge.map((c, i) => ({ cle: c.jour, repere: semaines(c.jour, i), nom: i === 0 ? 'Aujourd’hui, retards compris' : jourLong(c.jour), valeur: c.nombre, texte: pluriel(c.nombre, 'révision') }))} /></Carte>

            <Carte className="space-y-4">
              <h2 className="text-titre3 font-bold">Réussite au premier essai</h2>
              <Barres lignes={lignes(s.sens)} />
              <Segments nom="Classer par" options={REUSSITES} valeur={vue} onChange={setVue} />
              {s[vue].length === 0
                ? <p className="text-doux">Pas encore de réponse ici.</p>
                : <Barres key={vue} lignes={vue === 'verbes' ? s.verbes.map((v) => ({ cle: v.cle, nom: typographier(v.nom), valeur: v.justes, total: v.total, texte: v.maitrise ? `Maîtrisé, ${pourcent(v)} %` : `${pourcent(v)} %` })) : lignes(s[vue])} />}
              <a href="#/notions" className="inline-flex min-h-11 items-center font-semibold text-action underline">Voir la carte des notions</a>
            </Carte>

            {s.erreurs.length > 0 && (
              <Carte>
                <h2 className="mb-3 text-titre3 font-bold">Ce qui te fait trébucher</h2>
                <Barres lignes={s.erreurs.map((e) => ({ cle: e.nature, nom: e.nom, valeur: e.nombre, total: s.erreurs[0]?.nombre ?? 1, texte: pluriel(e.nombre, 'erreur') }))} />
              </Carte>
            )}
            {s.difficiles.length > 0 && (
              <Carte>
                <h2 className="text-titre3 font-bold">Mots difficiles</h2>
                <ul className="divide-y divide-trait">
                  {details.map((d) => {
                    const m = contenu.mots.get(d.id);
                    return m && <li key={d.id}><LigneMot arabe={m.arabe} latin={m.latin} francais={m.francais.join(', ')} note={`${pluriel(d.rates, 'erreur')} sur ${d.total}`} onClick={() => setMot(d.id)} /></li>;
                  })}
                </ul>
                {s.difficiles.length > MOTS_VISIBLES && <button type="button" aria-expanded={tous} onClick={() => setTous(!tous)} className="min-h-11 font-semibold">{tous ? 'Réduire' : `Tout voir (${s.difficiles.length})`}</button>}
              </Carte>
            )}
            {mot && <PanneauMot key={mot} cible={{ entree: { sorte: 'mot', id: mot } }} ouverte onFermer={() => setMot(null)} />}
          </div>
        );
      }}
    </EcranSuivi>
  );
}
