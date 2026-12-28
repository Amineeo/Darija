import { useEffect, useMemo, useState } from 'react';
import { etudie } from '../domaine/atelier.ts';
import { cahierParUnite } from '../domaine/cahier.ts';
import { accessible, avancement, connus } from '../domaine/contenu.ts';
import { NOMS_MODELES, NOMS_TEMPS, nomPersonne } from '../domaine/grammaire.ts';
import { libelleMaitrise, maitrises, NOUVELLE } from '../domaine/maitrise.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireJournal } from '../donnees/progression.ts';
import type { Evenement, Mot, Verbe } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { PhraseColoree } from '../ui/composants/Phrase.tsx';
import { Segments } from '../ui/composants/Saisies.tsx';
import { Carte, Depliant, Etat } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';
import { Forme, Regle } from './lecon.tsx';
import { LigneMot, PanneauMot } from './mots.tsx';

const RETOUR = { nom: 'Parcours', route: '#/parcours' } as const;
const PAGES = [{ valeur: 'regles', texte: 'Règles' }, { valeur: 'verbes', texte: 'Verbes' }, { valeur: 'mots', texte: 'Mots' }] as const;
const compter = (n: number, nom: string) => `${n} ${nom}${n > 1 ? 's' : ''}`;
/** Les thèmes sont des clés du contenu, sans accents. */
const nomTheme = (t: string) => ({ decrire: 'décrire', metiers: 'métiers', negation: 'négation', presenter: 'présenter', quantite: 'quantité' })[t] ?? t.replaceAll('-', ' ');

export function Cahier() {
  const { base, contenu, reglages } = useOutils();
  const [journal, setJournal] = useState<Evenement[] | 'erreur' | null>(null);
  const [choisi, setChoisi] = useState<Mot | null>(null);
  const [page, setPage] = useState<(typeof PAGES)[number]['valeur']>('regles');
  /** Unités dépliées, communes aux trois pages : on garde sa place en passant des règles aux mots. null : rien touché. */
  const [choix, setChoix] = useState<ReadonlySet<string> | null>(null);
  useEffect(() => {
    void lireJournal(base).then(setJournal, () => setJournal('erreur'));
  }, [base]);
  const lu = useMemo(() => {
    if (journal === null || journal === 'erreur') return null;
    const a = avancement(journal);
    const vus = connus(contenu, a);
    const formes = etudie(contenu, vus);
    return { vus, etudie: formes, unites: cahierParUnite(contenu, a, vus, formes.verbes), maitrise: maitrises(journal) };
  }, [contenu, journal]);

  if (journal === 'erreur') return <Cadre onglet="parcours" titre="Mon cahier" retour={RETOUR}><Etat type="erreur" titre="Cahier illisible" detail="Ta progression n’a pas changé." action="Revenir au parcours" onAction={() => { window.location.hash = '#/parcours'; }} /></Cadre>;
  if (!lu) return <Cadre onglet="parcours" titre="Mon cahier" retour={RETOUR}><Etat type="chargement" titre="Lecture" /></Cadre>;
  const etat = (cle: string) => libelleMaitrise(lu.maitrise.get(cle) ?? NOUVELLE);
  const unites = lu.unites.filter((u) => u[page].length > 0);
  const vide = unites.length === 0;
  // Une seule unité : rien à parcourir, elle est déjà ouverte.
  const ouvertes = choix ?? new Set(lu.unites.length === 1 ? lu.unites.map((u) => u.unite.id) : []);
  const basculer = (id: string, ouverte: boolean) => setChoix((avant) => {
    const apres = new Set(avant ?? ouvertes);
    if (ouverte) apres.add(id);
    else apres.delete(id);
    return apres;
  });

  const regle = (id: string) => (
    <section key={id} className="space-y-3">
      <div>
        <h3 className="text-titre3 font-bold">{typographier(contenu.notions.get(id)?.titre ?? '')}</h3>
        <p className="text-petit text-doux">{etat(`notion:${id}:`)}</p>
      </div>
      <Regle notion_id={id} contenu={contenu} vus={lu.vus} />
    </section>
  );
  const verbe = (v: Verbe) => (
    <section key={v.id} className="space-y-3">
      <div>
        <h3 className="text-titre3 font-bold">{v.francais.join(', ')}</h3>
        <p className="text-petit text-doux">Verbe {NOMS_MODELES[v.modele]}</p>
      </div>
      {lu.etudie.temps.map((temps) => {
        const formes = lu.etudie.formes.filter((x) => x.verbe === v && x.forme.temps === temps).map((x) => x.forme);
        return formes.length > 0 && (
          <div key={temps} className="fiche rounded-carte bg-surface p-5">
            <h4 className="font-bold">{NOMS_TEMPS[temps]}</h4>
            <p className="text-petit text-doux">{etat(`conjugaison:${v.id}:${temps}`)}</p>
            <dl className="mt-1 divide-y divide-trait">
              {formes.map((f) => (
                <div key={`${f.personne}${f.polarite}`} className="flex min-h-14 flex-wrap items-center justify-between gap-x-3">
                  <dt className="text-petit text-doux">{nomPersonne(v, f, formes)}{f.polarite === 'negatif' ? ', négatif' : ''}</dt>
                  <dd className="ml-auto"><Forme forme={f} /></dd>
                </div>
              ))}
            </dl>
          </div>
        );
      })}
      <div className="fiche space-y-3 rounded-carte bg-surface p-5">
        <h4 className="font-bold">En phrase</h4>
        {v.phrases.filter((p) => !p.retire && accessible(p, lu.vus)).slice(0, 3).map((p) => <PhraseColoree key={p.id} phrase={p} vue={reglages.vue} />)}
      </div>
    </section>
  );
  const themes = (mots: readonly Mot[]) => [...new Set(mots.map((m) => m.theme))].map((theme, _, tous) => (
    <section key={theme} className="fiche">
      {tous.length > 1 && <h3 className="mb-2 font-bold first-letter:uppercase">{nomTheme(theme)}</h3>}
      <Carte>
        <ul className="divide-y divide-trait">
          {mots.filter((m) => m.theme === theme).map((m) => (
            <li key={m.id}><LigneMot arabe={m.arabe} latin={m.latin} francais={m.francais.join(', ')} onClick={() => setChoisi(m)} /></li>
          ))}
        </ul>
      </Carte>
    </section>
  ));

  return (
    <Cadre onglet="parcours" titre="Mon cahier" retour={RETOUR} coin={!vide && <Bouton variante="discret" icone="imprimer" className="print:hidden" onClick={() => window.print()}>Imprimer</Bouton>}>
      <div className="print:hidden"><Segments nom="Pages du cahier" options={PAGES} valeur={page} onChange={setPage} /></div>
      {vide && <Etat type="vide" titre="Cette page est encore vide" detail="Elle se remplit au fil des leçons." action="Voir le parcours" onAction={() => { window.location.hash = '#/parcours'; }} />}
      <div className="space-y-3">
        {unites.map((u) => (
          <Depliant
            key={`${page}-${u.unite.id}`}
            titre={typographier(u.unite.titre)}
            note={`Unité ${u.unite.numero} · ${page === 'regles' ? compter(u.regles.length, 'règle') : page === 'verbes' ? compter(u.verbes.length, 'verbe') : compter(u.mots.length, 'mot')}`}
            ouvert={ouvertes.has(u.unite.id)}
            onChange={(o) => basculer(u.unite.id, o)}
          >
            {page === 'regles' ? u.regles.map(regle) : page === 'verbes' ? u.verbes.map(verbe) : themes(u.mots)}
          </Depliant>
        ))}
      </div>
      {page === 'verbes' && !vide && <p className="text-petit text-doux">Les autres personnes et les autres temps s’ajoutent quand une leçon les présente.</p>}
      {choisi && <PanneauMot key={choisi.id} cible={{ entree: { sorte: 'mot', id: choisi.id } }} onFermer={() => setChoisi(null)} />}
    </Cadre>
  );
}
