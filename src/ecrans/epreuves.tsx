import { useEffect, useId, useMemo, useRef, useState } from 'react';
import { comparerReponse, EXPLICATIONS } from '../domaine/comparer.ts';
import { DEFINITIONS } from '../domaine/grammaire.ts';
import { cleJetons, formesConnues, type Epreuve, type Forme } from '../domaine/epreuves.ts';
import { apercu, cleElement, libelleDelai, NOMS_NOTES, NOTES } from '../domaine/planificateur.ts';
import { typographier } from '../domaine/phrase.ts';
import type { EtatCarte, Note, Resultat } from '../schemas/index.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { PhraseColoree } from '../ui/composants/Phrase.tsx';
import { ChampTexte, CHOIX, Choix, Touches } from '../ui/composants/Saisies.tsx';
import { Ecouteur } from '../ui/composants/Son.tsx';
import { Carte } from '../ui/composants/Structure.tsx';
import { useOutils } from '../ui/contexte.ts';
import { JeuDicter, JeuRepeter } from './oral.tsx';

export interface Reponse {
  resultat: Resultat;
  saisie: string | null;
  indice: boolean;
  /** Explication propre à cette réponse, avant celle de l'exercice. */
  explication?: string;
  /** Résultat par élément, dans l'ordre de l'épreuve, quand ils diffèrent. */
  detail?: Resultat[];
  note?: Note;
  /** La correction automatique peut se tromper : l'utilisateur peut le dire. */
  contestable?: boolean;
}
interface Props<T extends Forme['type']> {
  epreuve: Epreuve;
  forme: Extract<Forme, { type: T }>;
  corrigee: boolean;
  onReponse: (r: Reponse) => void;
  /** Un bilan se passe sans indice. */
  sansIndice?: boolean;
}

function Consigne({ epreuve }: { epreuve: Epreuve }) {
  return <h1 className="text-titre2 font-bold">{epreuve.consigne}</h1>;
}

function JeuChoix({ epreuve, forme, corrigee, onReponse }: Props<'choix'>) {
  const { reglages } = useOutils();
  const [choisi, setChoisi] = useState<number | null>(null);
  const valider = () => {
    if (choisi === null) return;
    const option = forme.options[choisi];
    onReponse({ resultat: choisi === forme.bonne ? 'exact' : 'faux', saisie: option?.latin ?? option?.francais ?? null, indice: false, explication: option?.explication });
  };
  return (
    <>
      <div className="flex-1 space-y-5">
        <Consigne epreuve={epreuve} />
        {forme.son && <Ecouteur audio={forme.son} />}
        {forme.phrase && (
          <Carte>
            <PhraseColoree phrase={forme.phrase} vue={reglages.vue} trou={forme.trou ?? undefined} choisi={forme.surligne} francais={forme.trou !== null} grande />
          </Carte>
        )}
        {forme.texte && <p className={forme.trou === null ? 'text-titre3' : 'font-semibold'}>{forme.trou === null ? '' : 'À trouver : '}{typographier(forme.texte)}</p>}
        <div className="space-y-3">
          {forme.options.map(({ arabe, latin, francais }, i) => (
            <Choix
              key={i}
              {...{ arabe, latin, francais }}
              desactive={corrigee}
              etat={corrigee ? (i === forme.bonne ? 'juste' : i === choisi ? 'revoir' : 'repos') : i === choisi ? 'choisi' : 'repos'}
              onClick={() => setChoisi(i)}
            />
          ))}
        </div>
      </div>
      <Bouton disabled={choisi === null || corrigee} onClick={valider}>Vérifier</Bouton>
    </>
  );
}

function JeuOrdre({ epreuve, forme, corrigee, onReponse }: Props<'ordre'>) {
  const [suite, setSuite] = useState<number[]>([]);
  const poses = suite.flatMap((i) => forme.jetons[i] ?? []);
  const valider = () => onReponse({ resultat: forme.solutions.includes(cleJetons(poses)) ? 'exact' : 'faux', saisie: cleJetons(poses), indice: false, contestable: true });
  return (
    <>
      <div className="flex-1 space-y-5">
        <Consigne epreuve={epreuve} />
        <p className="text-titre3">{typographier(forme.francais)}</p>
        <div aria-live="polite" className="min-h-32 rounded-carte border-2 border-trait bg-surface p-4">
          {poses.length === 0 && <p className="text-doux">Toucher les mots dans l’ordre.</p>}
          <p lang="ary" dir="rtl" className="font-arabe text-arabe-grand font-medium">{poses.map((p) => p.arabe).join(' ')}</p>
          <p lang="ary-Latn" className="text-latin font-medium">{poses.map((p) => p.latin).join(' ')}</p>
        </div>
        <div className="flex flex-wrap gap-2">
          {forme.jetons.map((j, i) => (
            <button
              key={i}
              type="button"
              disabled={corrigee || suite.includes(i)}
              onClick={() => setSuite([...suite, i])}
              className="min-h-14 rounded-moyen border-2 border-contour bg-surface px-4 py-1 text-center font-medium active:scale-98 disabled:border-trait disabled:bg-trait disabled:text-doux"
            >
              <span lang="ary" dir="rtl" className="block font-arabe text-arabe">{j.arabe}</span>
              <span lang="ary-Latn" className="block text-latin">{j.latin}</span>
            </button>
          ))}
        </div>
        <Bouton variante="discret" icone="effacer" disabled={suite.length === 0 || corrigee} onClick={() => setSuite(suite.slice(0, -1))}>Retirer le dernier mot</Bouton>
      </div>
      <Bouton disabled={suite.length < forme.jetons.length || corrigee} onClick={valider}>Vérifier</Bouton>
    </>
  );
}

function JeuEcrire({ epreuve, forme, corrigee, onReponse, sansIndice = false }: Props<'ecrire'>) {
  const { contenu, reglages } = useOutils();
  const [saisie, setSaisie] = useState('');
  const [indice, setIndice] = useState(false);
  const zone = useRef<HTMLFormElement>(null);
  const corpus = useMemo(() => formesConnues(contenu), [contenu]);
  const premiere = forme.attendues[0];

  const valider = () => {
    if (saisie.trim() === '' || corrigee) return;
    // Referme le clavier, qui cacherait la correction.
    if (document.activeElement instanceof HTMLElement) document.activeElement.blur();
    const { resultat, confusion, autre } = comparerReponse(saisie, forme.attendues, corpus);
    const explication = confusion
      ? EXPLICATIONS[confusion]
      : autre
        ? `« ${autre.latin} » veut dire « ${autre.glose} ».`
        : resultat === 'variante' && premiere
          ? `Dans l’application, on écrit : ${premiere.latin}`
          : undefined;
    onReponse({ resultat, saisie: saisie.trim(), indice, explication, contestable: true });
  };
  const ajouter = (touche: string) => {
    setSaisie(saisie + touche);
    zone.current?.querySelector('input')?.focus();
  };

  return (
    <form ref={zone} className="flex-1 space-y-5" onSubmit={(e) => { e.preventDefault(); valider(); }}>
      <Consigne epreuve={epreuve} />
      {forme.phrase && (
        <Carte><PhraseColoree phrase={forme.phrase} vue={reglages.vue} trou={forme.trou ?? undefined} grande /></Carte>
      )}
      {forme.question && <p className={forme.trou === null ? 'text-titre3' : 'font-semibold'}>{forme.trou === null ? '' : 'À trouver : '}{typographier(forme.question)}</p>}
      <div>
        <ChampTexte
          libelle="Ta réponse"
          aide={indice && premiere ? `Commence par ${premiere.latin.slice(0, 2)}… (${premiere.arabe.slice(0, 1)})` : 'En lettres latines ou arabes'}
          valeur={saisie}
          onChange={setSaisie}
          desactive={corrigee}
          arabe={/\p{Script=Arabic}/u.test(saisie)}
        />
        <Touches desactive={corrigee} onTouche={ajouter} />
      </div>
      {/* Sous le champ, et non en bas d'écran : le clavier ne le cache pas. */}
      <button type="submit" hidden aria-hidden="true" tabIndex={-1} />
      <Bouton disabled={saisie.trim() === '' || corrigee} onClick={valider}>Vérifier</Bouton>
      {!sansIndice && <Bouton variante="discret" icone="indice" disabled={indice || corrigee} onClick={() => setIndice(true)}>Voir un indice</Bouton>}
    </form>
  );
}

function JeuRelier({ epreuve, forme, corrigee, onReponse }: Props<'relier'>) {
  const [gauche, setGauche] = useState<number | null>(null);
  const [trouves, setTrouves] = useState<ReadonlySet<number>>(new Set());
  const [ratees, setRatees] = useState<ReadonlySet<number>>(new Set());
  const [message, setMessage] = useState('');
  const fini = useRef(false);

  const essayer = (i: number) => {
    if (gauche === null) {
      setMessage('Choisis d’abord un mot en darija.');
      return;
    }
    if (i !== gauche) {
      setRatees(new Set([...ratees, gauche]));
      setMessage('Pas encore. Essaie un autre sens.');
      return;
    }
    const suite = new Set([...trouves, i]);
    setTrouves(suite);
    setGauche(null);
    setMessage('');
    if (suite.size === forme.paires.length && !fini.current) {
      fini.current = true;
      const detail = forme.paires.map((_, k): Resultat => (ratees.has(k) ? 'faux' : 'exact'));
      const rates = forme.paires.filter((_, k) => ratees.has(k));
      onReponse({
        resultat: rates.length > 0 ? 'faux' : 'exact', saisie: null, indice: false, detail,
        explication: rates.length > 0 ? rates.map((p) => `${p.latin} : ${p.francais}`).join(' · ') : undefined,
      });
    }
  };
  const classe = 'flex min-h-20 w-full flex-col items-center justify-center rounded-moyen border-2 border-contour bg-surface px-2 py-1 text-center font-medium active:scale-98 aria-pressed:border-action aria-pressed:ring-1 aria-pressed:ring-action disabled:border-trait disabled:bg-trait disabled:text-doux';
  return (
    <div className="flex-1 space-y-5">
      <Consigne epreuve={epreuve} />
      {forme.phrase && <Carte><PhraseColoree phrase={forme.phrase} vue="aucune" /></Carte>}
      <div className="grid grid-cols-2 gap-3">
        <div className="space-y-3">
          {forme.paires.map((p, i) => (
            <button key={p.id} type="button" aria-pressed={gauche === i} disabled={trouves.has(i) || corrigee} onClick={() => { setGauche(i); setMessage(''); }} className={classe}>
              <span lang="ary" dir="rtl" className="font-arabe text-arabe">{p.arabe}</span>
              <span lang="ary-Latn" className="text-petit">{p.latin}</span>
            </button>
          ))}
        </div>
        <div className="space-y-3">
          {forme.droite.map((i) => (
            <button key={i} type="button" disabled={trouves.has(i) || corrigee} onClick={() => essayer(i)} className={classe}>{typographier(forme.paires[i]?.francais ?? '')}</button>
          ))}
        </div>
      </div>
      <p role="status" className="min-h-6 text-doux">{message}</p>
    </div>
  );
}

/** Désigner dans la phrase les mots d'une nature. Les couleurs, qui donneraient la réponse, sont coupées. */
function JeuReperer({ epreuve, forme, corrigee, onReponse }: Props<'reperer'>) {
  const [choisis, setChoisis] = useState<readonly number[]>([]);
  const unique = forme.bonnes.length === 1;
  const basculer = (i: number) => setChoisis(choisis.includes(i) ? choisis.filter((x) => x !== i) : unique ? [i] : [...choisis, i]);
  const valider = () => {
    const juste = choisis.length === forme.bonnes.length && forme.bonnes.every((i) => choisis.includes(i));
    const rates = forme.bonnes.flatMap((i) => (choisis.includes(i) ? [] : (forme.phrase.segments[i]?.latin ?? [])));
    onReponse({
      resultat: juste ? 'exact' : 'faux', saisie: choisis.map((i) => forme.phrase.segments[i]?.latin ?? '').join(' '), indice: false,
      explication: juste || rates.length === 0 ? undefined : `Il fallait : ${rates.join(', ')}.`,
    });
  };
  return (
    <>
      <div className="flex-1 space-y-5">
        <Consigne epreuve={epreuve} />
        {DEFINITIONS[forme.nature] && <p className="text-doux">{DEFINITIONS[forme.nature]}</p>}
        <Carte><PhraseColoree phrase={forme.phrase} vue="aucune" grande /></Carte>
        <div className="flex flex-wrap gap-2">
          {forme.phrase.segments.map((s, i) => {
            const etat = corrigee ? (forme.bonnes.includes(i) ? 'juste' : choisis.includes(i) ? 'revoir' : 'repos') : choisis.includes(i) ? 'choisi' : 'repos';
            return (
              <button key={i} type="button" aria-pressed={choisis.includes(i)} disabled={corrigee} onClick={() => basculer(i)} className={`flex min-h-14 items-center gap-2 rounded-moyen border-2 px-4 py-1 font-medium active:scale-98 ${CHOIX[etat]}`}>
                {(etat === 'juste' || etat === 'revoir') && <><Icone nom={etat} pleine taille="petite" /><span className="sr-only">{etat === 'juste' ? 'À trouver' : 'À revoir'}</span></>}
                <span className="text-center">
                  <span lang="ary" dir="rtl" className="block font-arabe text-arabe">{s.arabe}</span>
                  <span lang="ary-Latn" className="block text-latin">{s.latin}</span>
                </span>
              </button>
            );
          })}
        </div>
      </div>
      <Bouton disabled={choisis.length === 0 || corrigee} onClick={valider}>Vérifier</Bouton>
    </>
  );
}

function JeuCarte({ epreuve, forme, onReponse }: Props<'carte'>) {
  const { base, ctx, reglages } = useOutils();
  const [vue, setVue] = useState(false);
  const [carte, setCarte] = useState<EtatCarte | null>(null);
  const element = epreuve.elements[0];
  const cle = element ? cleElement(element) : '';
  useEffect(() => {
    let actif = true;
    void base.elements.get(cle).then((e) => { if (actif) setCarte(e?.carte ?? null); }, () => undefined);
    return () => { actif = false; };
  }, [base, cle]);
  const instant = ctx.maintenant();
  const delais = apercu(ctx.fabrique(reglages.retention), cle, carte, { instant, fuseau: ctx.fuseau() });
  return (
    <>
      <div className="flex-1 space-y-5">
        <Consigne epreuve={epreuve} />
        <Carte>
          <PhraseColoree phrase={forme.phrase} vue={reglages.vue} choisi={forme.segment} francais={vue} grande />
          {vue && <p className="mt-3 text-titre3 font-bold">{forme.phrase.segments[forme.segment]?.glose}</p>}
        </Carte>
      </div>
      {vue ? (
        <div role="group" aria-label="T’en souvenais-tu ?" className="grid grid-cols-4 gap-2">
          {NOTES.map((n) => (
            <button key={n} type="button" onClick={() => onReponse({ resultat: n === 1 ? 'faux' : 'exact', saisie: null, indice: false, note: n })} className="min-h-16 rounded-moyen border-2 border-contour bg-surface px-1 text-petit font-bold active:scale-98">
              {NOMS_NOTES[n]}
              <span className="block font-normal text-doux">{libelleDelai(delais[n], instant)}</span>
            </button>
          ))}
        </div>
      ) : (
        <Bouton onClick={() => setVue(true)}>Voir la réponse</Bouton>
      )}
    </>
  );
}

export function JeuEpreuve({ epreuve, numero, reprise, corrigee, sansIndice, onReponse, onOral, onPasser }: { epreuve: Epreuve; numero: string; reprise: boolean; corrigee: boolean; sansIndice: boolean; onReponse: (r: Reponse) => void; onOral: (reussi: boolean) => void; onPasser: () => void }) {
  const id = useId();
  const commun = { epreuve, corrigee, onReponse };
  const { forme } = epreuve;
  return (
    <section aria-labelledby={id} className="flex flex-1 flex-col gap-5">
      <div className="flex items-center justify-between gap-3">
        <p id={id} className="flex items-center gap-1.5 text-petit font-semibold text-doux">
          {reprise ? <><Icone nom="reviser" taille="petite" /> On y revient</> : numero}
        </p>
        {'son' in forme && forme.son && !corrigee && <Bouton variante="discret" onClick={onPasser}>Passer</Bouton>}
      </div>
      {forme.type === 'choix' && <JeuChoix {...commun} forme={forme} />}
      {forme.type === 'ordre' && <JeuOrdre {...commun} forme={forme} />}
      {forme.type === 'ecrire' && <JeuEcrire {...commun} sansIndice={sansIndice} forme={forme} />}
      {forme.type === 'reperer' && <JeuReperer {...commun} forme={forme} />}
      {forme.type === 'relier' && <JeuRelier {...commun} forme={forme} />}
      {forme.type === 'dicter' && <JeuDicter {...commun} forme={forme} />}
      {forme.type === 'repeter' && <JeuRepeter epreuve={epreuve} forme={forme} onFini={onOral} />}
      {forme.type === 'carte' && <JeuCarte {...commun} forme={forme} />}
    </section>
  );
}
