import { useEffect, useMemo, useRef, useState } from 'react';
import { avancement, ecoutesUnite, estOuverte } from '../domaine/contenu.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireJournal } from '../donnees/progression.ts';
import { supprimerSons, telechargerSons, useSons } from '../donnees/sons.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { BarreProgression, Carte, Etat } from '../ui/composants/Structure.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { arreterSon, jouerFichier } from '../ui/lecteurSon.ts';
import { Phrases } from './mots.tsx';

const tailleLisible = (octets: number) => (octets < 1e6 ? `${Math.max(1, Math.round(octets / 1000))} ko` : `${(octets / 1e6).toLocaleString('fr-FR', { maximumFractionDigits: 1 })} Mo`);

/** Sons d'une unité : téléchargement, place occupée, suppression. */
export function SonsUnite({ id }: { id: string }) {
  const { contenu } = useOutils();
  const { lu, gardes, enCours } = useSons();
  const [echecs, setEchecs] = useState(0);
  const chemins = contenu.sons.get(id) ?? [];
  if (!lu || chemins.length === 0) return null;
  const presents = chemins.filter((c) => gardes.has(c));
  const octets = presents.reduce((s, c) => s + (gardes.get(c) ?? 0), 0);
  const actif = chemins.some((c) => enCours.has(c));
  const complet = presents.length === chemins.length;
  return (
    <Carte>
      <p className="flex items-center gap-2 font-semibold">
        <Icone nom={complet ? 'juste' : 'telecharger'} taille="petite" />
        {complet ? 'Sons gardés hors ligne' : actif ? 'Téléchargement des sons' : 'Sons à télécharger'}
      </p>
      <p className="text-petit text-doux">{presents.length} sur {chemins.length}{octets > 0 ? ` · ${tailleLisible(octets)} sur ce téléphone` : ''}</p>
      {actif && <div className="mt-3 flex"><BarreProgression nom="Téléchargement des sons" valeur={presents.length} total={chemins.length} /></div>}
      {echecs > 0 && !actif && <p role="alert" className="mt-2 font-semibold text-revoir">{echecs > 1 ? `${echecs} sons n’ont pas pu être téléchargés` : 'Un son n’a pas pu être téléchargé'}. Réessaie avec du réseau.</p>}
      {!complet && <Bouton variante="secondaire" className="mt-3" icone="telecharger" chargement={actif} onClick={() => { setEchecs(0); void telechargerSons(chemins).then(setEchecs); }}>Télécharger l’unité</Bouton>}
      {presents.length > 0 && !actif && <Bouton variante="discret" className="mt-1" icone="supprimer" onClick={() => void supprimerSons(chemins)}>Libérer la place</Bouton>}
    </Carte>
  );
}

/** Toutes les phrases enregistrées d'une unité : écouter d'abord, lire ensuite. */
export function Ecoute({ id }: { id: string }) {
  const { base, contenu } = useOutils();
  const [ouverte, setOuverte] = useState<boolean | 'erreur' | null>(null);
  const [francais, setFrancais] = useState(false);
  const [suite, setSuite] = useState(false);
  const enSuite = useRef(false);
  const phrases = useMemo(() => ecoutesUnite(contenu, id).map(([cle, phrase]) => ({ id: cle, phrase })), [contenu, id]);
  const unite = contenu.unites.find((u) => u.id === id);
  useEffect(() => {
    void lireJournal(base).then((j) => setOuverte(estOuverte(contenu, avancement(j), id)), () => setOuverte('erreur'));
    return () => { enSuite.current = false; arreterSon(); };
  }, [base, contenu, id]);
  const retour = { nom: 'Unité', route: `#/unite/${id}` };

  const toutEcouter = async () => {
    if (enSuite.current) {
      enSuite.current = false;
      return arreterSon();
    }
    enSuite.current = true;
    setSuite(true);
    for (const { phrase } of phrases) {
      if (!enSuite.current || !phrase.audio) break;
      // Interrompu, ou un autre son demandé : la lecture suivie s'arrête là.
      if (!(await jouerFichier(phrase.audio))) break;
      await new Promise((r) => setTimeout(r, 900));
    }
    enSuite.current = false;
    setSuite(false);
  };

  if (ouverte === null) return <Cadre onglet="parcours" titre="Écouter" retour={retour}><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (ouverte !== true || !unite || phrases.length === 0) {
    return <Cadre onglet="parcours" titre="Écouter" retour={retour}><Etat type="erreur" titre={ouverte === 'erreur' ? 'Progression illisible' : 'Écoute encore fermée'} detail={ouverte === 'erreur' ? 'Ta progression n’a pas changé.' : 'Elle s’ouvre avec son unité.'} action="Voir l’unité" onAction={() => aller(`#/unite/${id}`)} /></Cadre>;
  }
  return (
    <Cadre onglet="parcours" titre="Écouter" retour={retour} action={<Bouton icone={suite ? 'arreter' : 'son'} onClick={() => void toutEcouter()}>{suite ? 'Arrêter' : 'Tout écouter'}</Bouton>}>
      <p>{typographier(`Unité ${unite.numero} : ${phrases.length} phrases dites par des Marocains. Écoute d’abord, lis ensuite.`)}</p>
      <SonsUnite id={id} />
      <Bouton variante="discret" icone="traduire" aria-pressed={francais} onClick={() => setFrancais(!francais)}>{francais ? 'Masquer le français' : 'Voir le français'}</Bouton>
      <Carte><Phrases francais={francais} phrases={phrases} /></Carte>
    </Cadre>
  );
}
