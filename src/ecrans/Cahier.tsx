import { useEffect, useMemo, useState } from 'react';
import { etudie } from '../domaine/atelier.ts';
import { accessible, avancement, connus, elementsLecon, estFaite } from '../domaine/contenu.ts';
import { NOMS_MODELES, NOMS_PERSONNES, NOMS_TEMPS } from '../domaine/grammaire.ts';
import { maitrises, NOUVELLE, type Maitrise } from '../domaine/maitrise.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireJournal } from '../donnees/progression.ts';

import type { Evenement, Mot } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { NonRelu, PhraseColoree } from '../ui/composants/Phrase.tsx';
import { Segments } from '../ui/composants/Saisies.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';
import { Forme, Regle } from './lecon.tsx';

const RETOUR = { nom: 'Parcours', route: '#/parcours' } as const;
const PAGES = [{ valeur: 'regles', texte: 'Règles' }, { valeur: 'verbes', texte: 'Verbes' }, { valeur: 'mots', texte: 'Mots' }] as const;
const libelleMaitrise = (m: Maitrise) => (m.etat === 'maitrisee' ? 'Maîtrisé' : m.etat === 'nouvelle' ? 'À travailler' : `En cours : ${Math.min(3, m.jours)} jour${m.jours > 1 ? 's' : ''} réussi${m.jours > 1 ? 's' : ''} sur 3`);
/** Les thèmes sont des clés du contenu, sans accents. */
const nomTheme = (t: string) => ({ metiers: 'métiers', negation: 'négation' })[t] ?? t.replaceAll('-', ' ');

export function Cahier() {
  const { base, contenu, reglages } = useOutils();
  const [journal, setJournal] = useState<Evenement[] | 'erreur' | null>(null);
  const [page, setPage] = useState<(typeof PAGES)[number]['valeur']>('regles');
  useEffect(() => {
    void lireJournal(base).then(setJournal, () => setJournal('erreur'));
  }, [base]);
  const lu = useMemo(() => {
    if (journal === null || journal === 'erreur') return null;
    const a = avancement(journal);
    const vus = connus(contenu, a);
    // Une règle entre dans le cahier une fois son étape faite.
    const regles = new Set(contenu.lecons.flatMap((l) => l.lecon.etapes.flatMap((e, i) => (e.temps === 'regle' && (estFaite(a, l) || a.etapes.get(l.lecon.id)?.has(i)) ? [e.notion_id] : []))));
    for (const l of contenu.lecons) if (estFaite(a, l)) for (const e of elementsLecon(contenu, l.lecon)) if (e.sorte === 'notion') regles.add(e.id);
    const themes = new Map<string, Mot[]>();
    for (const m of contenu.mots.values()) if (!m.retire && vus.has(m.id)) themes.set(m.theme, [...(themes.get(m.theme) ?? []), m]);
    return { vus, regles: [...regles].filter((id) => contenu.fiches.has(id)), themes, etudie: etudie(contenu, vus), maitrise: maitrises(journal) };
  }, [contenu, journal]);

  if (journal === 'erreur') return <Cadre onglet="parcours" titre="Mon cahier" retour={RETOUR}><Etat type="erreur" titre="Cahier illisible" detail="Ta progression n’a pas changé." action="Revenir au parcours" onAction={() => { window.location.hash = '#/parcours'; }} /></Cadre>;
  if (!lu) return <Cadre onglet="parcours" titre="Mon cahier" retour={RETOUR}><Etat type="chargement" titre="Lecture" /></Cadre>;
  const etat = (cle: string) => libelleMaitrise(lu.maitrise.get(cle) ?? NOUVELLE);
  const vide = page === 'regles' ? lu.regles.length === 0 : page === 'verbes' ? lu.etudie.verbes.length === 0 : lu.themes.size === 0;
  return (
    <Cadre onglet="parcours" titre="Mon cahier" retour={RETOUR} coin={!vide && <Bouton variante="discret" icone="imprimer" className="print:hidden" onClick={() => window.print()}>Imprimer</Bouton>}>
      <div className="print:hidden"><Segments nom="Pages du cahier" options={PAGES} valeur={page} onChange={setPage} /></div>
      {vide && <Etat type="vide" titre="Cette page est encore vide" detail="Elle se remplit au fil des leçons." action="Voir le parcours" onAction={() => { window.location.hash = '#/parcours'; }} />}

      {page === 'regles' && lu.regles.map((id) => (
        <section key={id} className="space-y-3">
          <div>
            <h2 className="text-titre2 font-bold">{typographier(contenu.notions.get(id)?.titre ?? '')}</h2>
            <p className="text-petit text-doux">{etat(`notion:${id}:`)}</p>
          </div>
          <Regle notion_id={id} contenu={contenu} vus={lu.vus} />
        </section>
      ))}

      {page === 'verbes' && lu.etudie.verbes.map((v) => (
        <section key={v.id} className="space-y-3">
          <div>
            <h2 className="text-titre2 font-bold">{v.francais.join(', ')}</h2>
            <p className="text-petit text-doux">Verbe {NOMS_MODELES[v.modele]}</p>
          </div>
          {lu.etudie.temps.map((temps) => {
            const formes = lu.etudie.formes.filter((x) => x.verbe === v && x.forme.temps === temps).map((x) => x.forme);
            return formes.length > 0 && (
              <div key={temps} className="fiche rounded-carte bg-surface p-5">
                <h3 className="font-bold">{NOMS_TEMPS[temps]}</h3>
                <p className="text-petit text-doux">{etat(`conjugaison:${v.id}:${temps}`)}</p>
                <dl className="mt-1 divide-y divide-trait">
                  {formes.map((f) => (
                    <div key={`${f.personne}${f.polarite}`} className="flex min-h-14 flex-wrap items-center justify-between gap-x-3">
                      <dt className="text-petit text-doux">{NOMS_PERSONNES[f.personne]}{f.polarite === 'negatif' ? ', négatif' : ''}</dt>
                      <dd className="ml-auto"><Forme forme={f} /></dd>
                    </div>
                  ))}
                </dl>
              </div>
            );
          })}
          <div className="fiche space-y-3 rounded-carte bg-surface p-5">
            <h3 className="font-bold">En phrase</h3>
            {v.phrases.filter((p) => !p.retire && accessible(p, lu.vus)).slice(0, 3).map((p) => <PhraseColoree key={p.id} phrase={p} vue={reglages.vue} />)}
          </div>
        </section>
      ))}
      {page === 'verbes' && !vide && <p className="text-petit text-doux">Les autres personnes et les autres temps s’ajoutent quand une leçon les présente.</p>}

      {page === 'mots' && [...lu.themes].map(([theme, mots]) => (
        <section key={theme} className="fiche">
          <h2 className="mb-2 text-titre3 font-bold first-letter:uppercase">{nomTheme(theme)}</h2>
          <Carte>
            <ul className="divide-y divide-trait">
              {mots.map((m) => (
                <li key={m.id} className="flex min-h-16 items-center justify-between gap-3 py-1">
                  <span className="min-w-0"><span lang="ary-Latn" className="block text-latin font-bold">{m.latin}</span><span className="block text-petit">{m.francais.join(', ')}</span></span>
                  <span lang="ary" dir="rtl" className="font-arabe text-arabe font-medium">{m.arabe}</span>
                </li>
              ))}
            </ul>
          </Carte>
        </section>
      ))}
      {!vide && page !== 'regles' && <NonRelu />}
    </Cadre>
  );
}
