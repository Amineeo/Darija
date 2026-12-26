import { useEffect, useMemo, useState } from 'react';
import { avancement, connus, uniteDe } from '../domaine/contenu.ts';
import { typographier } from '../domaine/phrase.ts';
import { indexerRecherche, rechercher, type Entree } from '../domaine/recherche.ts';
import { lireJournal } from '../donnees/progression.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { PhraseColoree } from '../ui/composants/Phrase.tsx';
import { ChampTexte } from '../ui/composants/Saisies.tsx';
import { Carte } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';
import { LigneMot, PanneauMot } from './mots.tsx';

const RETOUR = { nom: 'Parcours', route: '#/parcours' } as const;

export function Recherche() {
  const { base, contenu, reglages } = useOutils();
  const [saisie, setSaisie] = useState('');
  const [vus, setVus] = useState<ReadonlySet<string>>(new Set());
  const [ouverte, setOuverte] = useState<Entree | null>(null);
  useEffect(() => {
    // En cas d'échec, la recherche marche encore : tout paraît seulement « pas encore étudié ».
    void lireJournal(base).then((j) => setVus(connus(contenu, avancement(j))), () => undefined);
  }, [base, contenu]);
  const index = useMemo(() => indexerRecherche(contenu), [contenu]);
  const { entrees, phrases } = useMemo(() => rechercher(index, saisie, vus), [index, saisie, vus]);
  const vide = saisie.trim() === '';
  const unite = (id: string) => `Unité ${uniteDe(contenu, id)?.numero ?? ''}`;
  return (
    <Cadre onglet="parcours" titre="Chercher" retour={RETOUR}>
      <ChampTexte libelle="Mot ou phrase" aide="En français, en lettres latines ou en arabe" valeur={saisie} onChange={(v) => { setSaisie(v); setOuverte(null); }} arabe={/\p{Script=Arabic}/u.test(saisie)} />
      {vide && <p className="text-doux">{contenu.mots.size + contenu.verbes.size} mots et verbes. L’orthographe est tolérante : 5 ou kh, 9 ou q, ch ou sh.</p>}
      <div aria-live="polite" className="space-y-5">
        {!vide && entrees.length === 0 && phrases.length === 0 && <p className="font-semibold">Rien pour « {saisie.trim()} ». Essaie un mot plus court, ou son sens en français.</p>}
        {entrees.length > 0 && (
          <Carte className="py-1">
            <ul className="divide-y divide-trait">
              {entrees.map((e) => {
                const x = e.sorte === 'mot' ? e.mot : e.verbe;
                return <li key={e.id}><LigneMot arabe={x.arabe} latin={x.latin} francais={x.francais.join(', ')} {...(vus.has(e.id) ? {} : { note: `${unite(e.id)} · pas encore étudié` })} onClick={() => setOuverte(e)} /></li>;
              })}
            </ul>
          </Carte>
        )}
        {phrases.length > 0 && (
          <section>
            <h2 className="mb-2 text-titre3 font-bold">Dans des phrases</h2>
            <Carte>
              <ul className="space-y-4">
                {phrases.map((p) => <li key={p.id}><PhraseColoree phrase={p.phrase} vue={reglages.vue} /><p className="text-petit text-doux">{typographier(unite(p.id))}</p></li>)}
              </ul>
            </Carte>
          </section>
        )}
      </div>
      {ouverte && <PanneauMot key={ouverte.id} ouverte cible={{ entree: { sorte: ouverte.sorte, id: ouverte.id } }} onFermer={() => setOuverte(null)} />}
    </Cadre>
  );
}
