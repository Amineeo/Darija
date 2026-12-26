import { useEffect, useRef, useState } from 'react';
import { typographier } from '../domaine/phrase.ts';
import { reconnaitreReplique } from '../domaine/replique.ts';
import type { Seance } from '../domaine/seance.ts';
import { abandonnerSeance, choisirReplique, commencerDefi, terminerDefi } from '../donnees/seances.ts';
import { Bouton, BoutonIcone } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Bulle, PhraseColoree } from '../ui/composants/Phrase.tsx';
import { ChampTexte, Choix, Segments, Touches } from '../ui/composants/Saisies.tsx';
import { Encadre, Etat } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';

const FACONS = [{ valeur: 'choisir', texte: 'Choisir' }, { valeur: 'ecrire', texte: 'Écrire' }] as const;

/** Mise en situation : l'échange défile, chaque réplique choisie change la suite. */
export function Scene({ seance, onSeance, onQuitter }: { seance: Seance; onSeance: (s: Seance) => void; onQuitter: () => void }) {
  const { base, ctx, contenu, reglages } = useOutils();
  const [choisi, setChoisi] = useState<number | null>(null);
  const [aide, setAide] = useState(false);
  const [echec, setEchec] = useState(false);
  const [facon, setFacon] = useState<'choisir' | 'ecrire'>('choisir');
  const [saisie, setSaisie] = useState('');
  const [remarque, setRemarque] = useState<string | null>(null);
  const [confirmee, setConfirmee] = useState<string | null>(null);
  const zone = useRef<HTMLDivElement>(null);
  const occupe = useRef(false);
  const debut = useRef(0);
  const bas = useRef<HTMLDivElement>(null);
  const position = seance.position;
  useEffect(() => {
    debut.current = performance.now();
    if (position > 0) bas.current?.scrollIntoView?.({ block: 'end' });
  }, [position]);

  const scenes = seance.activites.flatMap((a) => (a.type === 'scene' ? [a] : []));
  const actuelle = scenes.at(-1);
  const situation = actuelle && contenu.situations.get(actuelle.unite_id);
  const noeud = situation?.noeuds.find((n) => n.id === actuelle?.noeud);
  const unite = `#/unite/${actuelle?.unite_id ?? ''}`;
  const agir = async (action: () => Promise<void>) => {
    if (occupe.current) return;
    occupe.current = true;
    setEchec(false);
    try { await action(); } catch { setEchec(true); } finally { occupe.current = false; }
  };
  if (!situation || !noeud || !actuelle) {
    return <Etat type="erreur" titre="Défi introuvable" detail="Il a changé depuis le début de la partie." action="Revenir" onAction={() => void abandonnerSeance(base).finally(onQuitter)} />;
  }

  const { fin } = noeud;
  const envoyer = (choix: number, ecriture: string | null) => agir(async () => {
    const suite = await choisirReplique(base, contenu, seance, choix, performance.now() - debut.current);
    setChoisi(null);
    setSaisie('');
    setRemarque(null);
    setConfirmee(ecriture);
    onSeance(suite);
  });
  /** Une réplique écrite doit être l'une de celles que la situation prévoit : sinon, on dit pourquoi et on recommence. */
  const ecrire = () => {
    if (saisie.trim() === '') return;
    if (document.activeElement instanceof HTMLElement) document.activeElement.blur();
    const r = reconnaitreReplique(saisie, noeud.choix);
    if (r.type === 'reconnue') return void envoyer(r.choix, r.variante ? `Compris. Dans l’application, on écrit : ${r.phrase.latin}` : null);
    setRemarque(r.type === 'presque' ? `Presque. ${r.explication}` : 'Je ne reconnais pas cette réponse. Vérifie les mots, ou passe par « Choisir ».');
  };
  const repondre = () => (facon === 'ecrire' ? ecrire() : choisi !== null && void envoyer(choisi, null));
  const terminer = (rejouer: boolean) => agir(async () => {
    await terminerDefi(base, ctx, contenu, seance);
    const suite = rejouer ? await commencerDefi(base, ctx, contenu, actuelle.unite_id) : null;
    if (suite) onSeance(suite);
    else window.location.hash = unite;
  });

  return (
    <>
      <div className="flex items-center justify-between gap-3">
        <BoutonIcone icone="fermer" nom="Quitter, le défi reste enregistré" onClick={onQuitter} />
        <Bouton variante="discret" icone="traduire" aria-pressed={aide} onClick={() => setAide(!aide)}>{aide ? 'Masquer le français' : 'Voir le français'}</Bouton>
      </div>
      <div className="flex-1 space-y-3">
        <div>
          <p className="font-semibold text-doux">Défi final</p>
          <h1 className="text-titre2 font-bold">{typographier(situation.titre)}</h1>
          <p className="mt-1">{typographier(situation.mission)}</p>
        </div>
        {scenes.map((s, i) => {
          const n = situation.noeuds.find((x) => x.id === s.noeud);
          const reponse = s.choix === null ? undefined : n?.choix[s.choix];
          return n && (
            <div key={i} className="space-y-3">
              <Bulle personnage={n.personnage}><PhraseColoree phrase={n.replique} vue={reglages.vue} francais={aide} /></Bulle>
              {reponse && <Bulle moi personnage="Toi"><PhraseColoree phrase={reponse.phrase} vue={reglages.vue} francais={aide} /></Bulle>}
            </div>
          );
        })}
        {fin ? (
          <Encadre titre="J’utilise">
            <p role="status" className={`flex items-center gap-2 text-titre3 font-bold ${fin.type === 'reussie' ? 'text-action' : 'text-revoir'}`}>
              <Icone nom={fin.type === 'reussie' ? 'juste' : 'revoir'} pleine />{fin.type === 'reussie' ? 'Mission réussie' : 'Mission à reprendre'}
            </p>
            <p className="mt-2">{typographier(fin.explication)}</p>
          </Encadre>
        ) : (
          <div className="space-y-3 pt-2">
            {confirmee && <p role="status" className="font-semibold text-action">{typographier(confirmee)}</p>}
            <Segments nom="Façon de répondre" options={FACONS} valeur={facon} onChange={(f) => { setFacon(f); setRemarque(null); }} />
            {facon === 'ecrire' && (
              <form className="space-y-3" onSubmit={(e) => { e.preventDefault(); ecrire(); }}>
                <p className="font-semibold">Dire l’une de ces idées en darija</p>
                <ul className="space-y-2">{noeud.choix.map((c, i) => <li key={`${noeud.id}-${i}`} className="rounded-moyen bg-surface px-4 py-3">{typographier(c.phrase.francais)}</li>)}</ul>
                <div ref={zone}>
                  <ChampTexte libelle="Ta réponse" aide="En lettres latines ou arabes" {...(remarque ? { erreur: remarque } : {})} valeur={saisie} onChange={(v) => { setSaisie(v); setRemarque(null); }} arabe={/\p{Script=Arabic}/u.test(saisie)} />
                  <Touches onTouche={(t) => { setSaisie(saisie + t); zone.current?.querySelector('input')?.focus(); }} />
                </div>
              </form>
            )}
            {facon === 'choisir' && noeud.choix.map((c, i) => (
              <Choix key={`${noeud.id}-${i}`} arabe={c.phrase.arabe} latin={c.phrase.latin} etat={choisi === i ? 'choisi' : 'repos'} onClick={() => setChoisi(i)} />
            ))}
          </div>
        )}
        {echec && <p role="alert" className="font-semibold text-revoir">L’enregistrement a échoué. Réessaie : rien n’a été perdu.</p>}
      </div>
      {fin ? (
        <div className="space-y-2">
          {fin.type === 'maladroite' && <Bouton onClick={() => void terminer(true)}>Rejouer</Bouton>}
          <Bouton variante={fin.type === 'reussie' ? 'principal' : 'discret'} className="w-full" onClick={() => void terminer(false)}>Terminer</Bouton>
        </div>
      ) : (
        <Bouton disabled={facon === 'ecrire' ? saisie.trim() === '' : choisi === null} onClick={repondre}>Répondre</Bouton>
      )}
      <div ref={bas} />
    </>
  );
}
