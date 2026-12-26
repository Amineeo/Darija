import { useEffect, useMemo, useState } from 'react';
import { avancement, connus } from '../domaine/contenu.ts';
import { libelleMaitrise, maitrises, NOUVELLE } from '../domaine/maitrise.ts';
import { carteNotions, type EtatNotion, type NotionSuivie } from '../domaine/notions.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireJournal } from '../donnees/progression.ts';
import { NIVEAUX, type Evenement, type Niveau } from '../schemas/index.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Icone, type NomIcone } from '../ui/composants/Icone.tsx';
import { Segments } from '../ui/composants/Saisies.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { Regle } from './lecon.tsx';

const ETATS: Record<EtatNotion, { nom: string; icone: NomIcone; pleine: boolean; classe: string }> = {
  maitrisee: { nom: 'Maîtrisée', icone: 'etoile', pleine: true, classe: 'text-action' },
  etudiee: { nom: 'Étudiée', icone: 'juste', pleine: true, classe: 'text-action' },
  prete: { nom: 'Prête à étudier', icone: 'lire', pleine: false, classe: 'text-encre' },
  bloquee: { nom: 'Plus tard', icone: 'verrou', pleine: false, classe: 'text-doux' },
  avenir: { nom: 'À venir', icone: 'chrono', pleine: false, classe: 'text-doux' },
};

/** Journal et carte, communs aux deux écrans. */
function useCarte() {
  const { base, contenu } = useOutils();
  const [journal, setJournal] = useState<Evenement[] | 'erreur' | null>(null);
  useEffect(() => {
    void lireJournal(base).then(setJournal, () => setJournal('erreur'));
  }, [base]);
  return useMemo(() => {
    if (!Array.isArray(journal)) return journal;
    const a = avancement(journal);
    const maitrise = maitrises(journal);
    return { carte: carteNotions(contenu, a, maitrise), maitrise, vus: connus(contenu, a) };
  }, [contenu, journal]);
}

export function Notions() {
  const lu = useCarte();
  const [niveau, setNiveau] = useState<Niveau>('A1');
  const RETOUR = { nom: 'Parcours', route: '#/parcours' };
  if (lu === null) return <Cadre onglet="parcours" titre="Notions" retour={RETOUR}><Etat type="chargement" titre="Lecture" /></Cadre>;
  if (lu === 'erreur') return <Cadre onglet="parcours" titre="Notions" retour={RETOUR}><Etat type="erreur" titre="Carte illisible" detail="Ta progression n’a pas changé." action="Revenir au parcours" onAction={() => aller('#/parcours')} /></Cadre>;
  const visibles = lu.carte.filter((n) => n.notion.niveau === niveau);
  const vues = visibles.filter((n) => n.etat === 'etudiee' || n.etat === 'maitrisee').length;
  return (
    <Cadre onglet="parcours" titre="Notions" retour={RETOUR}>
      <Segments nom="Niveau" options={NIVEAUX.map((valeur) => ({ valeur, texte: valeur }))} valeur={niveau} onChange={setNiveau} />
      <p className="font-semibold">{vues} notion{vues > 1 ? 's' : ''} étudiée{vues > 1 ? 's' : ''} sur {visibles.length}</p>
      <ol className="relative">
        <span aria-hidden="true" className="absolute inset-y-8 left-5.5 w-0.5 bg-trait" />
        {visibles.map((n) => <Noeud key={n.notion.id} n={n} />)}
      </ol>
    </Cadre>
  );
}

function Noeud({ n }: { n: NotionSuivie }) {
  const { contenu } = useOutils();
  const e = ETATS[n.etat];
  const attend = n.etat === 'bloquee' || n.etat === 'avenir';
  const manquants = n.prerequis.filter((p) => !p.rempli);
  return (
    <li className="relative">
      <button type="button" onClick={() => aller(`#/notion/${n.notion.id}`)} className="flex min-h-18 w-full items-center gap-4 py-2 text-left">
        <span className={`grid size-11 shrink-0 place-items-center rounded-rond bg-surface ${e.classe}`}><Icone nom={e.icone} pleine={e.pleine} /></span>
        <span className="flex-1">
          <span className="block font-semibold">{typographier(n.notion.titre)}</span>
          <span className="block text-petit text-doux">{e.nom}{attend && ` · unité ${contenu.unites.find((u) => u.id === n.unite_id)?.numero ?? ''}`}</span>
          {n.etat === 'bloquee' && manquants.length > 0 && <span className="block text-petit text-doux">Après : {manquants.map((p) => typographier(p.notion.titre)).join(' ; ')}</span>}
        </span>
        <span className="text-doux"><Icone nom="suivant" taille="petite" /></span>
      </button>
    </li>
  );
}

export function FicheNotion({ id }: { id: string }) {
  const { contenu } = useOutils();
  const lu = useCarte();
  const RETOUR = { nom: 'Notions', route: '#/notions' };
  if (lu === null) return <Cadre onglet="parcours" titre="Notion" retour={RETOUR}><Etat type="chargement" titre="Lecture" /></Cadre>;
  const n = lu === 'erreur' ? undefined : lu.carte.find((x) => x.notion.id === id);
  if (lu === 'erreur' || !n) return <Cadre onglet="parcours" titre="Notion" retour={RETOUR}><Etat type="erreur" titre="Notion introuvable" detail="Ta progression n’a pas changé." action="Voir les notions" onAction={() => aller('#/notions')} /></Cadre>;
  const etudiee = n.etat === 'etudiee' || n.etat === 'maitrisee';
  const unite = contenu.unites.find((u) => u.id === n.unite_id);
  const etat = ETATS[n.etat];
  const lien = (cle: string, titre: string, icone?: boolean) => (
    <li key={cle}>
      <a href={`#/notion/${cle}`} className="flex min-h-12 items-center gap-3 font-medium">
        {icone !== undefined && <span className={icone ? 'text-action' : 'text-doux'}><Icone nom={icone ? 'juste' : 'verrou'} pleine={icone} taille="petite" /><span className="sr-only">{icone ? 'Rempli' : 'Pas encore'}</span></span>}
        <span className="flex-1">{typographier(titre)}</span>
        <span className="text-doux"><Icone nom="suivant" taille="petite" /></span>
      </a>
    </li>
  );
  return (
    <Cadre onglet="parcours" titre={typographier(n.notion.titre)} retour={RETOUR}>
      <p className={`flex items-center gap-2 font-semibold ${etat.classe}`}><Icone nom={etat.icone} pleine={etat.pleine} taille="petite" />{etudiee ? libelleMaitrise(lu.maitrise.get(`notion:${id}:`) ?? NOUVELLE) : etat.nom}</p>
      {etudiee
        ? <><h2 className="sr-only">La règle</h2><Regle notion_id={id} contenu={contenu} vus={lu.vus} /></>
        : unite && (
          <Carte>
            <p>{typographier(`Tu l’étudieras dans l’unité ${unite.numero}, « ${unite.titre} ».`)}</p>
            <a href={`#/unite/${unite.id}`} className="inline-flex min-h-11 items-center font-semibold text-action underline">Voir l’unité</a>
          </Carte>
        )}
      {n.prerequis.length > 0 && <Carte><h2 className="text-titre3 font-bold">S’appuie sur</h2><ul className="divide-y divide-trait">{n.prerequis.map((p) => lien(p.notion.id, p.notion.titre, p.rempli))}</ul></Carte>}
      {n.suites.length > 0 && <Carte><h2 className="text-titre3 font-bold">Prépare à</h2><ul className="divide-y divide-trait">{n.suites.map((s) => lien(s.id, s.titre))}</ul></Carte>}
    </Cadre>
  );
}
