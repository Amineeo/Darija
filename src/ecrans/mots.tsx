import { useCallback, useEffect, useRef, useState } from 'react';
import { accessible, entendreMot } from '../domaine/contenu.ts';
import { typographier } from '../domaine/phrase.ts';
import { demanderRevision, lireEntree, signalerErreur, type EtatEntree } from '../donnees/lecture.ts';
import { NOTE_MAX, type MotifErreur, type Mot, type Phrase, type Segment, type Verbe } from '../schemas/index.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { FicheMot } from '../ui/composants/Panneaux.tsx';
import { Bulle, PhraseColoree } from '../ui/composants/Phrase.tsx';
import { AvecSon } from '../ui/composants/Son.tsx';
import { ChampTexte, Segments } from '../ui/composants/Saisies.tsx';
import { useOutils } from '../ui/contexte.ts';

/** Personnage joué par l'apprenant : ses répliques sont à droite. */
const MOI = 'Adam';

export interface CibleMot {
  /** Absent pour un prénom ou un lieu, qui n'a pas de fiche. */
  entree: { sorte: 'mot' | 'verbe'; id: string } | null;
  /** Mot touché dans une phrase : son sens dans cette phrase prime. */
  segment?: Segment;
  phrase_id?: string;
}

/** Phrases réelles où le mot s'entend. */
function Entendre({ id, sauf }: { id: string; sauf?: Phrase }) {
  const { contenu, reglages } = useOutils();
  const phrases = entendreMot(contenu, id).filter(([, p]) => p.latin !== sauf?.latin);
  if (phrases.length === 0) return null;
  return (
    <div>
      <h3 className="font-semibold">{sauf?.audio ? 'Entendre dans d’autres phrases' : 'Entendre dans une phrase'}</h3>
      <div className="mt-1 space-y-3">{phrases.map(([cle, p]) => <AvecSon key={cle} phrase={p}><PhraseColoree phrase={p} vue={reglages.vue} /></AvecSon>)}</div>
    </div>
  );
}

function Details({ mot, verbe, onVoir }: { mot: Mot | undefined; verbe: Verbe | undefined; onVoir: (id: string) => void }) {
  const { contenu, reglages } = useOutils();
  const exemple = mot?.exemple ?? verbe?.phrases.find((p) => !p.retire && accessible(p, new Set([verbe.id, ...contenu.mots.keys()])));
  const liens = (titre: string, ids: readonly string[] | undefined) => {
    const mots = (ids ?? []).flatMap((id) => contenu.mots.get(id) ?? []).filter((m) => !m.retire);
    return mots.length > 0 && (
      <div>
        <h3 className="font-semibold">{titre}</h3>
        <ul>{mots.map((m) => <li key={m.id}><LigneMot arabe={m.arabe} latin={m.latin} francais={m.francais.join(', ')} onClick={() => onVoir(m.id)} /></li>)}</ul>
      </div>
    );
  };
  return (
    <div className="mt-3 space-y-3">
      {verbe && <p className="text-petit text-doux">{verbe.latin} : forme de référence, au passé, avec « il ».</p>}
      {exemple && <div className="rounded-moyen bg-fond p-4"><AvecSon phrase={exemple}><PhraseColoree phrase={exemple} vue={reglages.vue} /></AvecSon></div>}
      {(mot ?? verbe) && <Entendre id={(mot ?? verbe)?.id ?? ''} {...(exemple ? { sauf: exemple } : {})} />}
      {mot?.pluriel && (
        <p className="flex flex-wrap items-baseline gap-x-3"><span className="font-semibold">Pluriel</span><span lang="ary-Latn" className="text-latin">{mot.pluriel.latin}</span><span lang="ary" dir="rtl" className="font-arabe text-arabe">{mot.pluriel.arabe}</span></p>
      )}
      {mot?.notes.usage && <p className="text-petit text-doux">{typographier(mot.notes.usage)}</p>}
      {mot?.notes.region && <p className="text-petit text-doux">{typographier(mot.notes.region)}</p>}
      {liens('Contraire', mot?.contraires)}
      {liens('À ne pas confondre', mot?.confusions)}
      {liens('Souvent ensemble', mot?.associations)}
    </div>
  );
}

const MOTIFS = [{ valeur: 'sens', texte: 'Le sens' }, { valeur: 'ecriture', texte: 'L’écriture' }, { valeur: 'autre', texte: 'Autre' }] as const satisfies readonly { valeur: MotifErreur; texte: string }[];

function Signaler({ mot_id, phrase_id, onFait }: { mot_id?: string; phrase_id?: string; onFait: () => void }) {
  const { base, ctx } = useOutils();
  const [objet, setObjet] = useState<'mot' | 'phrase'>(mot_id ? 'mot' : 'phrase');
  const [motif, setMotif] = useState<MotifErreur>('sens');
  const [note, setNote] = useState('');
  const [etat, setEtat] = useState<'saisie' | 'occupe' | 'erreur'>('saisie');
  const contenu_id = objet === 'mot' ? mot_id : phrase_id;
  const envoyer = () => {
    if (!contenu_id || etat === 'occupe') return;
    setEtat('occupe');
    void signalerErreur(base, ctx, { contenu_id, motif, note }).then(onFait, () => setEtat('erreur'));
  };
  return (
    <div className="mt-3 space-y-3">
      {mot_id && phrase_id && <Segments nom="Ce qui est faux" options={[{ valeur: 'mot', texte: 'Ce mot' }, { valeur: 'phrase', texte: 'Toute la phrase' }]} valeur={objet} onChange={setObjet} />}
      <Segments nom="Type d’erreur" options={MOTIFS} valeur={motif} onChange={setMotif} />
      <ChampTexte libelle="Précision, si tu veux" aide="Gardée dans ta sauvegarde, sans envoi sur Internet." valeur={note} onChange={setNote} max={NOTE_MAX} />
      {etat === 'erreur' && <p role="alert" className="font-semibold text-revoir">L’enregistrement a échoué. Réessaie.</p>}
      <Bouton chargement={etat === 'occupe'} onClick={envoyer}>Signaler</Bouton>
    </div>
  );
}

/** Fiche d'un mot en bas d'écran : sens, détails, révision prochaine, signalement. */
export function PanneauMot({ cible, ouverte = false, onFermer }: { cible: CibleMot; ouverte?: boolean; onFermer: () => void }) {
  const { base, ctx, contenu } = useOutils();
  const [vu, setVu] = useState(cible);
  const [partie, setPartie] = useState<'rien' | 'details' | 'signaler'>(ouverte ? 'details' : 'rien');
  const [etat, setEtat] = useState<EtatEntree | null>(null);
  const [message, setMessage] = useState<{ texte: string; echec?: boolean } | null>(null);
  const { entree, segment, phrase_id } = vu;
  const mot = entree?.sorte === 'mot' ? contenu.mots.get(entree.id) : undefined;
  const verbe = entree?.sorte === 'verbe' ? contenu.verbes.get(entree.id) : undefined;

  const lire = useCallback(async () => (entree ? lireEntree(base, contenu, { sorte: entree.sorte, element_id: entree.id }) : null), [base, contenu, entree]);
  useEffect(() => {
    let actif = true;
    // Sans cette lecture, le sens reste affiché : seul le bouton de révision manque.
    void lire().then((e) => { if (actif) setEtat(e); }, () => undefined);
    return () => { actif = false; };
  }, [lire]);

  const affiche = segment ?? (mot ? { arabe: mot.arabe, latin: mot.latin, glose: mot.francais.join(', '), nature: mot.type } : verbe && { arabe: verbe.arabe, latin: verbe.latin, glose: verbe.francais.join(', '), nature: 'verbe' as const });
  if (!affiche) return null;
  const demander = () => {
    if (!entree) return;
    void demanderRevision(base, ctx, contenu, { sorte: entree.sorte, element_id: entree.id }).then(async () => {
      setEtat(await lire());
      setMessage({ texte: 'Il passera en tête de tes prochaines révisions.' });
    }).catch(() => setMessage({ texte: 'L’enregistrement a échoué. Réessaie.', echec: true }));
  };
  const voir = (id: string) => { setVu({ entree: { sorte: 'mot', id } }); setEtat(null); setMessage(null); };
  const basculer = (p: 'details' | 'signaler') => { setPartie(partie === p ? 'rien' : p); setMessage(null); };
  return (
    <FicheMot segment={affiche} onFermer={onFermer}>
      {partie === 'details' && <Details mot={mot} verbe={verbe} onVoir={voir} />}
      {partie === 'signaler' && <Signaler {...(entree ? { mot_id: entree.id } : {})} {...(phrase_id ? { phrase_id } : {})} onFait={() => { setPartie('rien'); setMessage({ texte: 'Signalé. Merci : la note part avec ta sauvegarde.' }); }} />}
      {message && <p role={message.echec ? 'alert' : 'status'} className={`mt-2 font-semibold ${message.echec ? 'text-revoir' : 'text-action'}`}>{message.texte}</p>}
      <div className="mt-2 flex flex-wrap gap-x-5">
        {(mot ?? verbe) && <Bouton variante="discret" icone="lire" aria-pressed={partie === 'details'} onClick={() => basculer('details')}>{partie === 'details' ? 'Réduire' : 'Voir la fiche'}</Bouton>}
        {etat?.connu && !etat.demande && <Bouton variante="discret" icone="reviser" onClick={demander}>À revoir bientôt</Bouton>}
        {etat?.demande && !message && <p className="inline-flex min-h-11 items-center gap-2 font-semibold text-action"><Icone nom="coche" taille="petite" /> Bientôt en révision</p>}
        {(entree ?? phrase_id) && <Bouton variante="discret" icone="signaler" aria-pressed={partie === 'signaler'} onClick={() => basculer('signaler')}>Signaler une erreur</Bouton>}
      </div>
    </FicheMot>
  );
}

/** Mot dans une liste : le toucher ouvre sa fiche. */
export function LigneMot({ arabe, latin, francais, note, onClick }: { arabe: string; latin: string; francais: string; note?: string; onClick: () => void }) {
  return (
    <button type="button" onClick={onClick} className="flex min-h-16 w-full items-center justify-between gap-3 py-1 text-left">
      <span className="min-w-0">
        <span lang="ary-Latn" className="block text-latin font-bold">{latin}</span>
        <span className="block text-petit">{francais}</span>
        {note && <span className="block text-petit text-doux">{note}</span>}
      </span>
      <span lang="ary" dir="rtl" className="font-arabe text-arabe font-medium">{arabe}</span>
    </button>
  );
}

/** Phrases où chaque mot se touche, avec la fiche du mot en bas d'écran. */
export function Phrases({ phrases, francais, personnages }: { phrases: readonly { id: string; phrase: Phrase; personnage?: string }[]; francais: boolean; personnages?: boolean }) {
  const { contenu, reglages } = useOutils();
  const zone = useRef<HTMLDivElement>(null);
  const [choix, setChoix] = useState<{ id: string; i: number; segment: Segment } | null>(null);
  useEffect(() => {
    // Le mot touché remonte s'il se trouve sous le panneau.
    const bas = choix && zone.current?.querySelector('.mot-choisi')?.getBoundingClientRect().bottom;
    if (bas && bas > window.innerHeight / 2) window.scrollBy({ top: bas - window.innerHeight * 0.4 });
  }, [choix]);
  const ligne = ({ id, phrase }: { id: string; phrase: Phrase }) => (
    <AvecSon phrase={phrase}><PhraseColoree
      phrase={phrase}
      vue={reglages.vue}
      francais={francais}
      choisi={choix?.id === id ? choix.i : null}
      onMot={(i) => { const segment = phrase.segments[i]; if (segment) setChoix({ id, i, segment }); }}
    /></AvecSon>
  );
  const mot_id = choix?.segment.mot_id;
  return (
    <div ref={zone} className={`space-y-3 ${choix ? 'pb-80' : ''}`}>
      {phrases.map((p) => personnages ? <Bulle key={p.id} personnage={p.personnage ?? ''} moi={p.personnage === MOI}>{ligne(p)}</Bulle> : <div key={p.id}>{ligne(p)}</div>)}
      {choix && (
        <PanneauMot
          key={`${choix.id}-${choix.i}`}
          cible={{ segment: choix.segment, phrase_id: choix.id, entree: mot_id ? { sorte: contenu.verbes.has(mot_id) ? 'verbe' : 'mot', id: mot_id } : null }}
          onFermer={() => setChoix(null)}
        />
      )}
    </div>
  );
}
