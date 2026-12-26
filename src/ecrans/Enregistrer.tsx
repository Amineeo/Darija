import { useCallback, useEffect, useMemo, useState } from 'react';
import { textesMuets } from '../domaine/contenu.ts';
import { typographier } from '../domaine/phrase.ts';
import { jourEtude } from '../domaine/temps.ts';
import { archiver, effacerEnregistrements, garderEnregistrement, lireEnregistres } from '../donnees/enregistrements.ts';
import { remettreFichier } from '../donnees/fichiers.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Panneau } from '../ui/composants/Panneaux.tsx';
import { Segments } from '../ui/composants/Saisies.tsx';
import { BarreProgression, Carte, Etat } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';
import { arreterSon, jouerBlob, useLecteur } from '../ui/lecteurSon.ts';
import { microPossible, useMicro } from '../ui/micro.ts';
import { MessageMicro } from './oral.tsx';

const RETOUR = { nom: 'Moi', route: '#/moi' } as const;

/** Un proche lit les textes muets l'un après l'autre ; les enregistrements partent ensuite dans une archive. */
export function Enregistrer() {
  const { base, ctx, contenu } = useOutils();
  const { cle: enLecture } = useLecteur();
  const [unite, setUnite] = useState(contenu.lecons[0]?.unite.id ?? '');
  const [genre, setGenre] = useState<'mots' | 'phrases'>('mots');
  const [faits, setFaits] = useState<ReadonlySet<string> | 'erreur' | null>(null);
  const [rang, setRang] = useState<number | null>(null);
  const [message, setMessage] = useState<{ texte: string; echec?: boolean } | null>(null);
  const [effacer, setEffacer] = useState(false);
  const [occupe, setOccupe] = useState(false);

  const relire = useCallback(() => lireEnregistres(base).then(setFaits, () => setFaits('erreur')), [base]);
  useEffect(() => {
    void relire();
    return arreterSon;
  }, [relire]);
  const liste = useMemo(() => textesMuets(contenu, unite)[genre], [contenu, unite, genre]);
  const numeros = [...new Set(contenu.lecons.map((l) => l.unite))].map((u) => ({ valeur: u.id, texte: String(u.numero) }));
  const lus = faits instanceof Set ? faits : new Set<string>();
  // Reprise au premier texte pas encore lu.
  const premier = liste.findIndex((t) => !lus.has(t.cle));
  const i = rang ?? Math.max(0, premier);
  const texte = liste[i];
  const fait = texte !== undefined && lus.has(texte.cle);
  const micro = useMicro(({ donnees, duree_ms }) => {
    if (!texte) return;
    void donnees.arrayBuffer().then((octets) => garderEnregistrement(base, { cle: texte.cle, type: donnees.type, donnees: octets, duree_ms: Math.round(duree_ms), date: ctx.maintenant() })).then(() => {
      setRang(i);
      return relire();
    }).catch(() => setMessage({ texte: 'L’enregistrement n’a pas pu être gardé. Vérifie la place disponible.', echec: true }));
  });
  const enregistre = micro.etat === 'enregistre';
  const choisir = (faire: () => void) => { arreterSon(); setMessage(null); setRang(null); faire(); };
  const bouger = (pas: number) => { arreterSon(); setMessage(null); setRang(Math.min(liste.length - 1, Math.max(0, i + pas))); };
  const reecouter = async () => {
    if (!texte) return;
    if (enLecture === texte.cle) return arreterSon();
    const e = await base.enregistrements.get(texte.cle);
    if (e) await jouerBlob(texte.cle, new Blob([e.donnees], { type: e.type }));
  };
  const exporter = async () => {
    setOccupe(true);
    setMessage(null);
    try {
      const { archive, nombre } = await archiver(base);
      if (await remettreFichier(`enregistrements-${jourEtude(ctx.maintenant(), ctx.fuseau())}.zip`, archive, 'application/zip')) setMessage({ texte: `Archive de ${nombre} enregistrement${nombre > 1 ? 's' : ''} prête. Joins-la à une conversation avec Claude pour l’ajouter à l’application.` });
    } catch {
      setMessage({ texte: 'L’archive n’a pas pu être créée. Rien n’est perdu.', echec: true });
    } finally {
      setOccupe(false);
    }
  };

  if (faits === null) return <Cadre onglet="moi" titre="Enregistrer" retour={RETOUR}><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (faits === 'erreur') return <Cadre onglet="moi" titre="Enregistrer" retour={RETOUR}><Etat type="erreur" titre="Enregistrements illisibles" detail="Le navigateur refuse l’accès au stockage." action="Réessayer" onAction={() => void relire()} /></Cadre>;
  return (
    <Cadre
      onglet="moi" titre="Enregistrer" retour={RETOUR}
      action={texte && microPossible() ? <Bouton icone={enregistre ? 'arreter' : 'micro'} chargement={micro.etat === 'demande'} onClick={enregistre ? micro.arreter : micro.demarrer}>{enregistre ? 'Arrêter' : fait ? 'Recommencer' : 'Enregistrer'}</Bouton> : undefined}
    >
      <p>Pour une personne qui parle le darija : lire chaque texte à voix haute, dans un endroit calme.</p>
      <div className="space-y-3">
        <div>
          <h2 className="mb-1 font-semibold">Unité</h2>
          <Segments nom="Unité" options={numeros} valeur={unite} onChange={(u) => choisir(() => setUnite(u))} />
        </div>
        <Segments nom="Textes" options={[{ valeur: 'mots', texte: 'Mots' }, { valeur: 'phrases', texte: 'Phrases' }]} valeur={genre} onChange={(g) => choisir(() => setGenre(g))} />
      </div>
      {!microPossible() && <Etat type="erreur" titre="Micro indisponible" detail="Ce navigateur ne permet pas d’enregistrer." action="Revenir" onAction={() => { window.location.hash = '#/moi'; }} />}
      {texte && microPossible() && (
        <>
          <div className="flex items-center gap-3">
            <BarreProgression nom="Textes enregistrés" valeur={liste.filter((t) => lus.has(t.cle)).length} total={liste.length} />
            <p className="text-petit font-semibold text-doux">{i + 1} sur {liste.length}</p>
          </div>
          <Carte className="text-center">
            <p lang="ary" dir="rtl" className="font-arabe text-arabe-grand font-semibold">{texte.arabe}</p>
            <p lang="ary-Latn" className="text-titre3 font-bold">{texte.latin}</p>
            <p className="mt-1 text-doux">{typographier(texte.francais)}</p>
            <p role="status" className="mt-3 min-h-6 font-semibold text-action">{enregistre ? 'Parle maintenant.' : fait ? 'Enregistré' : ''}</p>
            {fait && !enregistre && <Bouton variante="discret" icone={enLecture === texte.cle ? 'arreter' : 'lecture'} onClick={() => void reecouter()}>Réécouter</Bouton>}
          </Carte>
          <div className="flex justify-between">
            <Bouton variante="discret" icone="precedent" disabled={i === 0 || enregistre} onClick={() => bouger(-1)}>Précédent</Bouton>
            <Bouton variante="discret" icone="suivant" disabled={i >= liste.length - 1 || enregistre} onClick={() => bouger(1)}>{fait ? 'Suivant' : 'Passer'}</Bouton>
          </div>
        </>
      )}
      <MessageMicro etat={micro.etat} />
      {message && <p role={message.echec ? 'alert' : 'status'} className={`font-semibold ${message.echec ? 'text-revoir' : 'text-action'}`}>{message.texte}</p>}
      {lus.size > 0 && (
        <section className="space-y-2">
          <h2 className="text-titre3 font-bold">{lus.size} enregistrement{lus.size > 1 ? 's' : ''} sur ce téléphone</h2>
          <Bouton variante="secondaire" icone="exporter" chargement={occupe} disabled={enregistre} onClick={() => void exporter()}>Partager l’archive</Bouton>
          <Bouton variante="discret" icone="supprimer" disabled={enregistre} onClick={() => setEffacer(true)}>Tout effacer</Bouton>
          <p className="text-petit text-doux">Ils ne sont pas dans ta sauvegarde : seule l’archive les garde.</p>
        </section>
      )}
      {effacer && (
        <Panneau nom="Effacer les enregistrements">
          <h2 className="text-titre2 font-bold">Effacer {lus.size} enregistrement{lus.size > 1 ? 's' : ''} ?</h2>
          <p className="mt-1">Sans archive partagée, ils seront perdus. Ta progression n’est pas concernée.</p>
          <div className="mt-4 space-y-2">
            <Bouton onClick={() => setEffacer(false)}>Garder</Bouton>
            <Bouton variante="secondaire" icone="supprimer" onClick={() => void effacerEnregistrements(base).then(() => { setEffacer(false); setRang(null); return relire(); })}>Tout effacer</Bouton>
          </div>
        </Panneau>
      )}
    </Cadre>
  );
}
