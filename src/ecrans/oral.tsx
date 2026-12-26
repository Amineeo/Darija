import { useEffect, useRef, useState } from 'react';
import { corrigerDictee, estJuste } from '../domaine/dictee.ts';
import type { Epreuve, Forme } from '../domaine/epreuves.ts';
import type { Resultat } from '../schemas/index.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { PhraseColoree } from '../ui/composants/Phrase.tsx';
import { ChampTexte, Touches } from '../ui/composants/Saisies.tsx';
import { Ecouteur } from '../ui/composants/Son.tsx';
import { Carte } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';
import { arreterSon, jouerBlob, jouerFichier, useLecteur } from '../ui/lecteurSon.ts';
import { microPossible, useMicro, type EtatMicro, type Prise } from '../ui/micro.ts';
import type { Reponse } from './epreuves.tsx';

const REPERES: Record<Resultat, { icone: 'juste' | 'revoir'; texte: string }> = {
  exact: { icone: 'juste', texte: 'Exact' },
  variante: { icone: 'juste', texte: 'Exact, autre écriture' },
  presque: { icone: 'revoir', texte: 'Presque' },
  faux: { icone: 'revoir', texte: 'À revoir' },
};

export function JeuDicter({ epreuve, forme, corrigee, onReponse }: { epreuve: Epreuve; forme: Extract<Forme, { type: 'dicter' }>; corrigee: boolean; onReponse: (r: Reponse) => void }) {
  const [saisie, setSaisie] = useState('');
  const [mots, setMots] = useState<Resultat[] | null>(null);
  const zone = useRef<HTMLFormElement>(null);
  const valider = () => {
    if (saisie.trim() === '' || corrigee) return;
    if (document.activeElement instanceof HTMLElement) document.activeElement.blur();
    const c = corrigerDictee(saisie, forme.phrase);
    setMots(c.mots);
    const rates = forme.phrase.segments.filter((_, i) => !estJuste(c.mots[i]));
    onReponse({
      resultat: c.resultat, saisie: saisie.trim(), indice: false, contestable: true, detail: [c.mots[forme.cible] ?? 'faux'],
      explication: rates.length > 0 ? `À réécouter : ${rates.map((s) => s.latin).join(', ')}.` : c.resultat === 'presque' ? 'Tous les mots y sont, avec quelque chose en trop.' : c.resultat === 'variante' ? `Dans l’application, on écrit : ${forme.phrase.latin}` : undefined,
    });
  };
  return (
    <form ref={zone} className="flex-1 space-y-5" onSubmit={(e) => { e.preventDefault(); valider(); }}>
      <h1 className="text-titre2 font-bold">{epreuve.consigne}</h1>
      <Ecouteur audio={forme.son} />
      <div>
        <ChampTexte libelle="Ce que tu entends" aide={`${forme.phrase.segments.length} mots, en lettres latines ou arabes`} valeur={saisie} onChange={setSaisie} desactive={corrigee} arabe={/\p{Script=Arabic}/u.test(saisie)} />
        <Touches desactive={corrigee} onTouche={(t) => { setSaisie(saisie + t); zone.current?.querySelector('input')?.focus(); }} />
      </div>
      {mots && (
        <ul aria-label="Mot par mot" className="flex flex-wrap gap-2">
          {forme.phrase.segments.map((s, i) => {
            const r = REPERES[mots[i] ?? 'faux'];
            return <li key={i} className={`flex min-h-11 items-center gap-1.5 rounded-moyen bg-surface px-3 text-latin font-medium ${r.icone === 'juste' ? 'text-action' : 'text-revoir'}`}><Icone nom={r.icone} pleine taille="petite" /><span className="sr-only">{r.texte} : </span><span lang="ary-Latn">{s.latin}</span></li>;
          })}
        </ul>
      )}
      <button type="submit" hidden aria-hidden="true" tabIndex={-1} />
      <Bouton disabled={saisie.trim() === '' || corrigee} onClick={valider}>Vérifier</Bouton>
    </form>
  );
}

const MESSAGES: Partial<Record<EtatMicro, string>> = {
  refuse: 'Le micro est refusé. Autorise-le dans les réglages du navigateur, ou répète sans t’enregistrer.',
  erreur: 'L’enregistrement n’a pas fonctionné. Tu peux répéter sans t’enregistrer.',
};
export const MessageMicro = ({ etat }: { etat: EtatMicro }) => (MESSAGES[etat] ? <p role="alert" className="font-semibold text-revoir">{MESSAGES[etat]}</p> : null);

const MA_VOIX = 'ma-voix';

/** Écouter, répéter, comparer. L'enregistrement ne quitte pas l'écran : il disparaît avec l'exercice. */
export function JeuRepeter({ epreuve, forme, onFini }: { epreuve: Epreuve; forme: Extract<Forme, { type: 'repeter' }>; onFini: (reussi: boolean) => void }) {
  const { reglages } = useOutils();
  const { cle } = useLecteur();
  const [prise, setPrise] = useState<Prise | null>(null);
  const micro = useMicro(setPrise);
  useEffect(() => arreterSon, []);
  const comparer = async () => {
    if (!prise) return;
    if (await jouerFichier(forme.son)) await jouerBlob(MA_VOIX, prise.donnees);
  };
  const enregistre = micro.etat === 'enregistre';
  return (
    <>
      <div className="flex-1 space-y-5">
        <h1 className="text-titre2 font-bold">{epreuve.consigne}</h1>
        <Ecouteur audio={forme.son} />
        <Carte><PhraseColoree phrase={forme.phrase} vue={reglages.vue} grande /></Carte>
        {microPossible() && (
          <div className="space-y-2">
            <Bouton variante="secondaire" icone={enregistre ? 'arreter' : 'micro'} chargement={micro.etat === 'demande'} onClick={enregistre ? micro.arreter : micro.demarrer}>{enregistre ? 'Arrêter' : prise ? 'Recommencer' : 'M’enregistrer'}</Bouton>
            {enregistre && <p role="status" className="text-center font-semibold">À toi, parle maintenant.</p>}
            {prise && !enregistre && (
              <div className="flex flex-wrap justify-center gap-x-5">
                <Bouton variante="discret" icone={cle === MA_VOIX ? 'arreter' : 'lecture'} onClick={() => { if (cle === MA_VOIX) arreterSon(); else void jouerBlob(MA_VOIX, prise.donnees); }}>Ma voix</Bouton>
                <Bouton variante="discret" icone="reviser" onClick={() => void comparer()}>Le modèle, puis moi</Bouton>
              </div>
            )}
            <MessageMicro etat={micro.etat} />
          </div>
        )}
        <p className="text-petit text-doux">Ta voix reste sur cet écran, puis disparaît. Toi seul juges le résultat.</p>
      </div>
      <div className="grid grid-cols-2 gap-3">
        <Bouton variante="secondaire" disabled={enregistre} onClick={() => onFini(false)}>À retravailler</Bouton>
        <Bouton disabled={enregistre} onClick={() => onFini(true)}>C’est bon</Bouton>
      </div>
    </>
  );
}
