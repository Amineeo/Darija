import { useId } from 'react';
import { typographier } from '../../domaine/phrase.ts';
import { Icone } from './Icone.tsx';

/** Choix exclusif sur une ligne : durée de séance, vue des couleurs. */
export function Segments<T extends string | number>({ nom, options, valeur, onChange }: {
  nom: string;
  options: readonly { valeur: T; texte: string }[];
  valeur: T;
  onChange: (v: T) => void;
}) {
  return (
    <div role="group" aria-label={nom} className={`gap-1 rounded-moyen bg-trait p-1 ${options.length > 5 ? 'grid grid-cols-4' : 'flex'}`}>
      {options.map((o) => (
        <button
          key={o.valeur}
          type="button"
          aria-pressed={o.valeur === valeur}
          onClick={() => onChange(o.valeur)}
          className="min-h-11 flex-auto rounded-petit px-1 text-petit font-semibold aria-pressed:bg-surface aria-pressed:text-action"
        >
          {o.texte}
        </button>
      ))}
    </div>
  );
}

/** Choix multiples : toucher ajoute ou retire. */
export function Pastilles<T extends string>({ nom, options, valeurs, onChange }: { nom: string; options: readonly { valeur: T; texte: string }[]; valeurs: readonly T[]; onChange: (v: readonly T[]) => void }) {
  const id = useId();
  return (
    <div role="group" aria-labelledby={id}>
      <h2 id={id} className="mb-2 font-semibold">{nom}</h2>
      <div className="flex flex-wrap gap-2">
        {options.map((o) => {
          const actif = valeurs.includes(o.valeur);
          return (
            <button key={o.valeur} type="button" aria-pressed={actif} onClick={() => onChange(actif ? valeurs.filter((v) => v !== o.valeur) : [...valeurs, o.valeur])} className="inline-flex min-h-11 items-center gap-1.5 rounded-moyen border-2 border-contour bg-surface px-3 font-medium aria-pressed:border-action aria-pressed:text-action">
              {actif && <Icone nom="coche" taille="petite" />}{o.texte}
            </button>
          );
        })}
      </div>
    </div>
  );
}

export function Interrupteur({ nom, detail, actif, onChange }: { nom: string; detail?: string; actif: boolean; onChange: (v: boolean) => void }) {
  return (
    <button type="button" role="switch" aria-checked={actif} onClick={() => onChange(!actif)} className="flex min-h-14 w-full items-center justify-between gap-4 text-left">
      <span>
        <span className="block font-semibold">{nom}</span>
        {detail && <span className="block text-petit text-doux">{detail}</span>}
      </span>
      <span aria-hidden="true" className={`flex h-8 w-13 shrink-0 items-center rounded-rond p-1 transition-colors ${actif ? 'bg-action' : 'bg-contour'}`}>
        <span className={`grid size-6 place-items-center rounded-rond bg-surface text-action transition-transform ${actif ? 'translate-x-5' : ''}`}>
          {actif && <Icone nom="coche" taille="petite" />}
        </span>
      </span>
    </button>
  );
}

export function ChampTexte({ libelle, aide, erreur, valeur, onChange, desactive = false, arabe = false, max }: {
  libelle: string;
  aide?: string;
  erreur?: string;
  valeur: string;
  onChange: (v: string) => void;
  desactive?: boolean;
  /** La saisie en cours est en écriture arabe. */
  arabe?: boolean;
  /** Nombre maximal de caractères. */
  max?: number;
}) {
  const id = useId();
  return (
    <div>
      <label htmlFor={id} className="mb-1 block font-semibold">{libelle}</label>
      {/* Correction et majuscules automatiques coupées : elles abîmeraient la translittération. */}
      <input
        id={id}
        value={valeur}
        dir={arabe ? 'rtl' : 'ltr'}
        enterKeyHint="done"
        disabled={desactive}
        maxLength={max}
        onChange={(e) => onChange(e.target.value)}
        aria-invalid={erreur !== undefined}
        aria-describedby={`${id}-note`}
        autoCapitalize="none"
        autoCorrect="off"
        autoComplete="off"
        spellCheck={false}
        className={`min-h-14 w-full rounded-moyen border-2 border-contour bg-surface px-4 ${arabe ? 'font-arabe text-arabe' : 'text-latin'} aria-invalid:border-revoir disabled:border-trait disabled:text-doux`}
      />
      <p id={`${id}-note`} className={`mt-1 flex items-center gap-1.5 text-petit ${erreur ? 'text-revoir' : 'text-doux'}`}>
        {erreur && <Icone nom="erreur" taille="petite" />}
        {erreur ?? aide}
      </p>
    </div>
  );
}

export type EtatChoix = 'repos' | 'choisi' | 'juste' | 'revoir';
export const CHOIX = {
  repos: 'border-contour bg-surface',
  choisi: 'border-action bg-surface ring-1 ring-action',
  juste: 'border-action bg-action text-sur-action',
  revoir: 'border-revoir bg-surface',
} as const;

export function Choix({ latin, arabe, francais, etat, onClick, desactive = false }: { latin?: string; arabe?: string; francais?: string; etat: EtatChoix; onClick?: () => void; desactive?: boolean }) {
  return (
    <button
      type="button"
      aria-pressed={etat !== 'repos'}
      disabled={desactive}
      onClick={onClick}
      className={`flex min-h-16 w-full items-center gap-3 rounded-grand border-2 px-4 text-left disabled:cursor-default ${CHOIX[etat]}`}
    >
      {etat === 'juste' && <Icone nom="juste" pleine />}
      {etat === 'revoir' && <Icone nom="revoir" pleine />}
      {francais && <span className="flex-1 py-2 font-medium">{typographier(francais)}</span>}
      {(latin || arabe) && (
        <span className="flex flex-1 flex-wrap items-center justify-between gap-x-3 py-1">
          {latin && <span lang="ary-Latn" className="text-latin font-medium">{latin}</span>}
          {arabe && <span lang="ary" dir="rtl" className="ml-auto font-arabe text-arabe font-medium">{arabe}</span>}
        </span>
      )}
      {etat === 'juste' && <span className="sr-only">Bonne réponse</span>}
      {etat === 'revoir' && <span className="sr-only">À revoir</span>}
    </button>
  );
}

const TOUCHES = ['3', '7', '9', '5', 'ch', 'gh'];

/** Lettres de la darija absentes d'un clavier français. */
export function Touches({ desactive = false, onTouche }: { desactive?: boolean; onTouche: (t: string) => void }) {
  return (
    <div role="group" aria-label="Lettres de la darija" className="mt-2 flex gap-1.5">
      {TOUCHES.map((t) => (
        <button key={t} type="button" disabled={desactive} onClick={() => onTouche(t)} className="min-h-11 min-w-0 flex-1 rounded-petit border-2 border-contour bg-surface font-semibold active:bg-trait disabled:text-doux">{t}</button>
      ))}
    </div>
  );
}
